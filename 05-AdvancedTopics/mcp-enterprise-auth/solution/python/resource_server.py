"""A local MCP resource server fixture that models the HTTP authorization layer.

TEACHING FIXTURE. It's not a full MCP server: it accepts a JSON-RPC `tools/call`
over HTTP, checks the bearer token and the mirrored request headers, and returns
a small result that shows who the call acted for. `server/discover`, protocol
version negotiation, and other methods are out of scope here; see the other
lessons for a complete server.

What it checks, per MCP 2026-07-28 authorization:
https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization

- The token's audience MUST be this server (RFC 8707 and RFC 9068). A token for
  another MCP server is rejected even when the same AS issued it.
- The token type is `at+jwt` (RFC 9068 section 4), so an ID token or an ID-JAG
  can't be used as an access token.
- 401 responses point at protected resource metadata (RFC 9728) and 403
  `insufficient_scope` responses name the scope needed.
"""

from __future__ import annotations

import base64
from dataclasses import dataclass
from typing import Any
from urllib.parse import urlsplit

import tokens
from discovery import PRM_SUFFIX
from tokens import FixedClock, InvalidJwt
from wire import HttpResult, scopes

CLIENT_CREDENTIALS_EXTENSION = "io.modelcontextprotocol/oauth-client-credentials"
PROTOCOL_VERSION_META = "io.modelcontextprotocol/protocolVersion"
HEADER_MISMATCH = -32020


@dataclass(frozen=True)
class Tool:
    name: str
    scope: str
    # True: the tool reads or changes one user's data, so it needs a user-delegated token.
    acts_for_user: bool


class McpResourceServer:
    def __init__(
        self,
        *,
        resource: str,
        as_issuer: str,
        as_public_key: Any,
        clock: FixedClock,
        tools: list[Tool],
        challenge_scope: str,
        advertise_client_credentials: bool = False,
    ) -> None:
        self.resource = resource
        self.as_issuer = as_issuer
        self.as_public_key = as_public_key
        self.clock = clock
        self.tools = {t.name: t for t in tools}
        self.challenge_scope = challenge_scope
        self.advertise_client_credentials = advertise_client_credentials

    @property
    def metadata_url(self) -> str:
        parts = urlsplit(self.resource)
        return f"{parts.scheme}://{parts.netloc}{PRM_SUFFIX}{parts.path}"

    def protected_resource_metadata(self) -> dict[str, Any]:
        # MCP 2026-07-28 (SEP-2207): servers SHOULD NOT list offline_access here.
        return {
            "resource": self.resource,
            "authorization_servers": [self.as_issuer],
            "scopes_supported": sorted({t.scope for t in self.tools.values()}),
            "bearer_methods_supported": ["header"],
        }

    def discover_capabilities(self) -> dict[str, Any]:
        """The `capabilities` fragment this server would return from `server/discover`.

        The client credentials extension page says advertising it is optional
        but recommended for discoverability.
        """
        extensions = {CLIENT_CREDENTIALS_EXTENSION: {}} if self.advertise_client_credentials else {}
        return {"capabilities": {"extensions": extensions}}

    def verify_access_token(self, token: str) -> dict[str, Any] | None:
        try:
            claims = tokens.verify(token, self.as_public_key, typ=tokens.ACCESS_TOKEN_TYP)
        except InvalidJwt:
            return None
        if claims.get("iss") != self.as_issuer:
            return None
        if not tokens.audience_is(claims, self.resource):
            return None
        if not tokens.is_current(claims, self.clock()):
            return None
        return claims

    def _challenge(self, status: int, *, error: str | None = None, scope: str | None = None) -> HttpResult:
        parts = []
        if error:
            parts.append(f'error="{error}"')
        if scope:
            parts.append(f'scope="{scope}"')
        parts.append(f'resource_metadata="{self.metadata_url}"')
        body = {"error": error} if error else {}
        return HttpResult(status, body, {"www-authenticate": "Bearer " + ", ".join(parts)})

    def handle(self, headers: dict[str, str], request: dict[str, Any]) -> HttpResult:
        """Handle one POST to the MCP endpoint. `headers` have lowercase names."""
        authorization = headers.get("authorization")
        if not authorization or not authorization.startswith("Bearer "):
            return self._challenge(401, scope=self.challenge_scope)
        claims = self.verify_access_token(authorization[len("Bearer ") :])
        if claims is None:
            return self._challenge(401, error="invalid_token")

        request_id = request.get("id")
        mismatch = _header_mismatch(headers, request)
        if mismatch:
            return HttpResult(400, _rpc_error(request_id, HEADER_MISMATCH, f"Header mismatch: {mismatch}"))
        if request.get("method") != "tools/call":
            return HttpResult(200, _rpc_error(request_id, -32601, "this fixture only handles tools/call"))
        params = request.get("params") or {}
        tool = self.tools.get(params.get("name", ""))
        if tool is None:
            return HttpResult(200, _rpc_error(request_id, -32602, f"unknown tool: {params.get('name')!r}"))

        if tool.scope not in scopes(claims.get("scope")):
            return self._challenge(403, error="insufficient_scope", scope=tool.scope)

        # RFC 9068 section 2.2: with no user involved, `sub` identifies the client.
        is_service_token = claims["sub"] == claims.get("client_id")
        if tool.acts_for_user and is_service_token:
            # Practice, not protocol: more scope can't fix this, so don't send a
            # step-up challenge. The caller needs a user-delegated token instead.
            return HttpResult(
                403,
                {
                    "error": "user_delegation_required",
                    "error_description": f"{tool.name} acts for a user; a service token has no user",
                },
            )

        acting_for = None if is_service_token else claims["sub"]
        summary = f"{tool.name} ran for {acting_for or 'no user'} via {claims.get('client_id')}"
        return HttpResult(
            200,
            {
                "jsonrpc": "2.0",
                "id": request_id,
                "result": {
                    "content": [{"type": "text", "text": summary}],
                    "structuredContent": {
                        "tool": tool.name,
                        "acting_for": acting_for,
                        "via_client": claims.get("client_id"),
                        "audience": claims.get("aud"),
                    },
                },
            },
        )


def _rpc_error(request_id: Any, code: int, message: str) -> dict[str, Any]:
    return {"jsonrpc": "2.0", "id": request_id, "error": {"code": code, "message": message}}


def _decode_header_value(value: str) -> str:
    """Undo the `=?base64?...?=` sentinel encoding used for non-ASCII names."""
    if value.startswith("=?base64?") and value.endswith("?="):
        try:
            return base64.b64decode(value[len("=?base64?") : -len("?=")], validate=True).decode()
        except ValueError:
            return value
    return value


def _header_mismatch(headers: dict[str, str], request: dict[str, Any]) -> str | None:
    """Streamable HTTP server validation: mirrored headers MUST match the body.

    https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation
    """
    params = request.get("params") or {}
    meta = params.get("_meta") or {}
    expected = {
        "MCP-Protocol-Version": meta.get(PROTOCOL_VERSION_META),
        "Mcp-Method": request.get("method"),
    }
    if request.get("method") == "tools/call":
        expected["Mcp-Name"] = params.get("name")
    for name, body_value in expected.items():
        value = headers.get(name.lower())
        if value is None:
            return f"{name} header is missing"
        if name == "Mcp-Name":
            value = _decode_header_value(value)
        if value != body_value:
            return f"{name} header value {value!r} does not match body value {body_value!r}"
    return None


class FixtureTokenVerifier:
    """Adapts the fixture's checks to the SDK `TokenVerifier` protocol.

    `mcp.server.auth.provider.TokenVerifier` expects
    `async verify_token(token) -> AccessToken | None`, which is what an
    `MCPServer(token_verifier=...)` calls on each request.
    """

    def __init__(self, server: McpResourceServer) -> None:
        self.server = server

    async def verify_token(self, token: str):  # -> mcp.server.auth.provider.AccessToken | None
        from mcp.server.auth.provider import AccessToken

        claims = self.server.verify_access_token(token)
        if claims is None:
            return None
        return AccessToken(
            token=token,
            client_id=claims["client_id"],
            scopes=scopes(claims.get("scope")),
            expires_at=claims["exp"],
            resource=claims["aud"],
            subject=claims["sub"],
            claims=claims,
        )
