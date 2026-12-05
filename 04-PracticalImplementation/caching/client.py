"""Show which reads the client serves from its response cache."""

import asyncio
import hashlib
import json
import sys
from dataclasses import dataclass
from pathlib import Path

from mcp import Client, StdioServerParameters, types

SPEC = "2026-07-28"


@dataclass(frozen=True)
class AuthorizationContext:
    """Scope-based context supplied by trusted middleware, not a token validator."""

    issuer: str
    subject: str
    tenant: str
    audience: str
    scopes: frozenset[str]
    credential_id: str
    policy_revision: str

    def cache_partition(self) -> str:
        """Separate credentials and effective permissions, even for one subject."""
        fields = [
            self.issuer, self.subject, self.tenant, self.audience,
            sorted(self.scopes), self.credential_id, self.policy_revision,
        ]
        return hashlib.sha256(json.dumps(fields).encode("utf-8")).hexdigest()


async def text(client: Client, uri: str, **options: str) -> str:
    """Read one resource and return its text."""
    result = await client.read_resource(uri, **options)
    return result.contents[0].text


async def full_catalog(client: Client) -> list[types.Resource]:
    """Walk every page; only the cursor-less first page can come from the cache."""
    page = await client.list_resources()
    resources = list(page.resources)
    while page.next_cursor is not None:
        page = await client.list_resources(cursor=page.next_cursor)
        resources.extend(page.resources)
    return resources


def catalog_prompt_prefix(resources: list[types.Resource]) -> str:
    """Render the catalog for a model prompt, byte-identical whenever the catalog is.

    Keep the server's order and leave out anything that changes per fetch, such
    as a timestamp or a request ID, so a model provider's prompt cache can reuse
    the prefix even after the MCP response cache misses.
    """
    entries = [
        {"uri": str(resource.uri), "name": resource.name, "mimeType": resource.mime_type}
        for resource in resources
    ]
    return "Catalog resources:\n" + json.dumps(entries, sort_keys=True, separators=(",", ":"))


async def main() -> None:
    """Read each resource more than once and report what the server sent."""
    parameters = StdioServerParameters(
        command=sys.executable, args=[str(Path(__file__).with_name("server.py"))]
    )
    async with Client(parameters, mode=SPEC, raise_exceptions=True) as client:
        discovery = types.DiscoverResult.model_validate(
            await client.session.send_discover(SPEC)
        )
        if SPEC not in discovery.supported_versions:
            raise RuntimeError(f"The server does not offer {SPEC}")
        client.session.adopt(discovery)
        page = await client.list_resources()
        item = "catalog://items/001"
        print(json.dumps({
            "supported_versions": discovery.supported_versions,
            "catalog": {"ttl_ms": page.ttl_ms, "cache_scope": page.cache_scope},
            "item_reads": [await text(client, item), await text(client, item)],
            "live_reads": [
                await text(client, "status://live"),
                await text(client, "status://live"),
            ],
            "profile_reads": [
                await text(client, "account://profile"),
                await text(client, "account://profile"),
                await text(client, "account://profile", cache_mode="refresh"),
                await text(client, "account://profile"),
            ],
        }, indent=2))


if __name__ == "__main__":
    asyncio.run(main())
