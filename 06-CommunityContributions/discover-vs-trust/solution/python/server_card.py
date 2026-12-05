"""Elective (Beta extension): fetch a Server Card and check it against the live connection.

This follows the client discovery procedure in the ext-server-card repository's
docs/discovery.md: read the AI Catalog at the well-known URI, pick the entry
whose type is the Server Card media type, fetch the card with that media type
in ``Accept``, validate it against the pinned schema, then connect and compare
it with ``server/discover``. Where the two disagree, the live values win.

A Server Card is advisory. Passing every check here proves only that the card
is well formed and agrees with what the server said about itself. It grants no
permission and approves no tool.
"""

from __future__ import annotations

import asyncio
import ipaddress
import json
import urllib.error
import urllib.request
from collections.abc import Mapping
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

from jsonschema import Draft202012Validator
from mcp import Client

from trust_gate import verify_pinned_bytes

HERE = Path(__file__).resolve().parent
CARD_SCHEMA_PATH = HERE / "schema" / "server-card.schema.v1.json"
# SHA-256 of schema.json in modelcontextprotocol/ext-server-card at commit
# 28db12c9b4a379489d46e49bf1bd4a991f05c9b7, with LF line endings.
CARD_SCHEMA_SHA256 = "8d17e2236f975a55d06ec2e6ff38f888fe656d51550e0ee4714ead8c3f610128"
CARD_MEDIA_TYPE = "application/mcp-server-card+json"
CATALOG_MEDIA_TYPE = "application/ai-catalog+json"
CATALOG_PATH = "/.well-known/ai-catalog.json"
MAX_DOCUMENT_BYTES = 64 * 1024
TIMEOUT_SECONDS = 5.0


class CardFetchError(RuntimeError):
    """The host refused a URL or response before trusting any of its content."""


@dataclass
class CardReport:
    catalog_url: str
    card_url: str = ""
    card_content_type: str = ""
    same_origin: bool = False
    schema_problems: list[str] = field(default_factory=list)
    mismatches: list[str] = field(default_factory=list)
    effective: dict[str, Any] = field(default_factory=dict)
    grants: str = "nothing: a Server Card is advisory and never approves a tool"

    @property
    def card_valid(self) -> bool:
        return not self.schema_problems

    def as_dict(self) -> dict[str, Any]:
        return {
            "catalog_url": self.catalog_url,
            "card_url": self.card_url,
            "card_content_type": self.card_content_type,
            "same_origin": self.same_origin,
            "card_valid": self.card_valid,
            "schema_problems": self.schema_problems,
            "mismatches": self.mismatches,
            "effective": self.effective,
            "grants": self.grants,
        }


def _is_loopback(host: str) -> bool:
    if host == "localhost":
        return True
    try:
        return ipaddress.ip_address(host).is_loopback
    except ValueError:
        return False


def require_https_or_loopback(url: str) -> None:
    """HTTPS in production; plain HTTP only for local development on a loopback host."""
    parts = urlsplit(url)
    if parts.scheme == "https" and parts.hostname:
        return
    if parts.scheme == "http" and parts.hostname and _is_loopback(parts.hostname):
        return
    raise CardFetchError(f"refusing {url!r}: use HTTPS, or plain HTTP only on a loopback host")


class _NoRedirects(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args: Any, **kwargs: Any) -> None:
        return None


def _fetch_json(url: str, accept: str) -> tuple[str, dict[str, Any]]:
    require_https_or_loopback(url)
    # No proxies, so a loopback request stays on this machine. No redirects, so the origin can't change.
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), _NoRedirects())
    request = urllib.request.Request(url, headers={"Accept": accept})
    try:
        with opener.open(request, timeout=TIMEOUT_SECONDS) as response:
            content_type = response.headers.get("Content-Type", "")
            body = response.read(MAX_DOCUMENT_BYTES + 1)
    except urllib.error.HTTPError as error:
        raise CardFetchError(f"GET {url} returned HTTP {error.code}; redirects aren't followed") from None
    if len(body) > MAX_DOCUMENT_BYTES:
        raise CardFetchError(f"GET {url} returned more than {MAX_DOCUMENT_BYTES} bytes")
    document = json.loads(body)
    if not isinstance(document, dict):
        raise CardFetchError(f"GET {url} didn't return a JSON object")
    return content_type, document


async def fetch_json(url: str, accept: str) -> tuple[str, dict[str, Any]]:
    return await asyncio.to_thread(_fetch_json, url, accept)


def load_card_schema(path: Path = CARD_SCHEMA_PATH) -> dict[str, Any]:
    schema = json.loads(verify_pinned_bytes(path.read_bytes(), CARD_SCHEMA_SHA256))
    Draft202012Validator.check_schema(schema)
    return schema


def card_schema_problems(card: Mapping[str, Any]) -> list[str]:
    """Validate against $defs/ServerCard. The published schema has definitions but no root $ref."""
    schema = load_card_schema()
    validator = Draft202012Validator({**schema, "$ref": "#/$defs/ServerCard"})
    errors = sorted(
        validator.iter_errors(card),
        key=lambda error: ([str(part) for part in error.absolute_path], error.message),
    )
    return [f"{'/'.join(str(part) for part in error.absolute_path) or '(root)'}: {error.message}" for error in errors]


def select_card_entry(catalog: Mapping[str, Any]) -> dict[str, Any]:
    entries = [
        entry for entry in catalog.get("entries", [])
        if isinstance(entry, dict) and entry.get("type") == CARD_MEDIA_TYPE
    ]
    if len(entries) != 1:
        raise CardFetchError(f"expected one Server Card entry in the catalog, found {len(entries)}")
    entry = entries[0]
    if ("url" in entry) == ("data" in entry):
        raise CardFetchError("a catalog entry must carry exactly one of url or data")
    return entry


def _origin(url: str) -> tuple[str, str, int | None]:
    parts = urlsplit(url)
    return parts.scheme, parts.hostname or "", parts.port


def compare_with_discover(card: Mapping[str, Any], client: Client, endpoint: str) -> tuple[list[str], dict[str, Any]]:
    """List every card claim the live connection contradicts, and the values the host should use."""
    info = client.server_info
    discover = client.session.discover_result
    live = {
        "name": info.name if info else None,
        "title": info.title if info else None,
        "description": info.description if info else None,
        "version": info.version if info else None,
        "supportedProtocolVersions": sorted(discover.supported_versions) if discover else None,
        "transport": "streamable-http",
        "url": endpoint,
    }
    remotes = [remote for remote in card.get("remotes", []) if remote.get("url") == endpoint]
    remote = remotes[0] if remotes else {}
    claimed = {
        "name": card.get("name"),
        "title": card.get("title"),
        "description": card.get("description"),
        "version": card.get("version"),
        "supportedProtocolVersions": sorted(remote.get("supportedProtocolVersions", []))
        if "supportedProtocolVersions" in remote else None,
        "transport": remote.get("type"),
        "url": remote.get("url"),
    }
    mismatches = [
        f"{key}: card says {claimed[key]!r}, server/discover says {live[key]!r}"
        for key in live
        if claimed[key] is not None and claimed[key] != live[key]
    ]
    if not remote:
        mismatches.append(f"remotes: the card lists no remote at {endpoint}")
    return mismatches, live


async def check_server_card(origin_url: str) -> CardReport:
    """Run the discovery procedure against one origin and compare the card with server/discover."""
    catalog_url = origin_url.rstrip("/") + CATALOG_PATH
    report = CardReport(catalog_url=catalog_url)
    _, catalog = await fetch_json(catalog_url, CATALOG_MEDIA_TYPE)
    entry = select_card_entry(catalog)
    if "data" in entry:
        card = entry["data"]
        report.card_url = "(inline in the catalog)"
    else:
        report.card_url = entry["url"]
        report.card_content_type, card = await fetch_json(entry["url"], CARD_MEDIA_TYPE)
        if report.card_content_type.split(";")[0].strip().lower() != CARD_MEDIA_TYPE:
            raise CardFetchError(f"the card came back as {report.card_content_type!r}, not {CARD_MEDIA_TYPE}")
        report.same_origin = _origin(entry["url"]) == _origin(origin_url)
    report.schema_problems = card_schema_problems(card)
    if not report.card_valid:
        return report
    endpoints = [remote["url"] for remote in card.get("remotes", []) if remote.get("type") == "streamable-http"]
    if not endpoints:
        report.mismatches.append("remotes: the card lists no streamable-http endpoint to connect to")
        return report
    endpoint = endpoints[0]
    # Connecting is still the host's decision. Here the endpoint is checked the same way as the card URL.
    require_https_or_loopback(endpoint)
    async with Client(endpoint, mode="auto") as client:
        report.mismatches, report.effective = compare_with_discover(card, client, endpoint)
    return report
