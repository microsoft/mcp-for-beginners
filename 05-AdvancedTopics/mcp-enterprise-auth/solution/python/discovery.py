"""Authorization server and protected resource discovery URLs.

MCP 2026-07-28, Authorization Server Discovery (SEP-2351):
https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery

For an issuer with a path, such as `https://auth.example.com/tenant1`, clients
MUST try, in order:

1. OAuth 2.0 metadata with path insertion:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. OpenID Connect discovery with path insertion:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. OpenID Connect discovery with path appending:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

For an issuer without a path, clients try
`/.well-known/oauth-authorization-server`, then `/.well-known/openid-configuration`.

RFC 8414 section 3.1 removes any terminating "/" before inserting the
well-known segment; OpenID Connect Discovery 1.0 section 4 removes it before
appending. The `issuer` in the returned document MUST be identical to the issuer
the URL was built from (RFC 8414 section 3.3), or the client MUST NOT use it.
"""

from __future__ import annotations

from collections.abc import Callable
from typing import Any
from urllib.parse import urlsplit

from wire import HttpResult

OAUTH_SUFFIX = "/.well-known/oauth-authorization-server"
OIDC_SUFFIX = "/.well-known/openid-configuration"
PRM_SUFFIX = "/.well-known/oauth-protected-resource"

Fetch = Callable[[str], HttpResult]


class DiscoveryError(Exception):
    """No usable metadata was found."""


class IssuerMismatch(DiscoveryError):
    """A metadata document named a different issuer than the one the client looked up."""


def _split_issuer(issuer: str) -> tuple[str, str]:
    parts = urlsplit(issuer)
    # RFC 8414 section 2: an issuer is an https URL with no query or fragment.
    if parts.scheme != "https" or not parts.netloc or parts.query or parts.fragment:
        raise ValueError(f"not a valid issuer identifier: {issuer!r}")
    return f"{parts.scheme}://{parts.netloc}", parts.path.rstrip("/")


def authorization_server_metadata_urls(issuer: str) -> list[str]:
    """Return the well-known URLs to try for `issuer`, in the SEP-2351 order."""
    origin, path = _split_issuer(issuer)
    if not path:
        return [origin + OAUTH_SUFFIX, origin + OIDC_SUFFIX]
    return [
        origin + OAUTH_SUFFIX + path,
        origin + OIDC_SUFFIX + path,
        origin + path + OIDC_SUFFIX,
    ]


def protected_resource_metadata_urls(resource: str, resource_metadata: str | None = None) -> list[str]:
    """RFC 9728 lookup order used by MCP clients.

    Use the `resource_metadata` URL from a `WWW-Authenticate` challenge when
    present, then the path-inserted well-known URL, then the root one.
    """
    parts = urlsplit(resource)
    origin = f"{parts.scheme}://{parts.netloc}"
    path = parts.path.rstrip("/")
    urls = [resource_metadata] if resource_metadata else []
    if path:
        urls.append(origin + PRM_SUFFIX + path)
    urls.append(origin + PRM_SUFFIX)
    return urls


def check_metadata_issuer(metadata: dict[str, Any], expected_issuer: str) -> None:
    """Exact string comparison: no case folding, port, or trailing-slash normalization."""
    if metadata.get("issuer") != expected_issuer:
        raise IssuerMismatch(
            f"metadata names issuer {metadata.get('issuer')!r}, but the client looked up {expected_issuer!r}"
        )


def discover_authorization_server(issuer: str, fetch: Fetch) -> tuple[str, dict[str, Any]]:
    """Walk the ordered URLs. Return the URL that answered and the validated metadata.

    A 4xx answer means "not here, try the next URL". Anything else that isn't a
    200 stops discovery, as does a document that names another issuer.
    """
    for url in authorization_server_metadata_urls(issuer):
        result = fetch(url)
        if result.status == 200:
            check_metadata_issuer(result.body, issuer)
            return url, result.body
        if 400 <= result.status < 500:
            continue
        raise DiscoveryError(f"{url} answered HTTP {result.status}")
    raise DiscoveryError(f"no authorization server metadata found for {issuer}")
