"""Wire the local IdP, MCP authorization servers, and two MCP servers into one in-memory world.

TEACHING FIXTURE. Every "HTTP" request is a function call routed by host and
path. Nothing opens a socket. A request for any host this module doesn't own
raises `OfflineViolation`, so a test can prove no metadata came from outside.

| Party                              | Identifier                                          |
| ---------------------------------- | --------------------------------------------------- |
| Enterprise IdP (root issuer)       | https://idp.example.com                             |
| MCP AS, tenant 1 (pathful issuer)  | https://auth.example.com/tenant1                    |
| MCP AS, tenant 2 (optional)        | https://auth.example.com/tenant2                    |
| MCP server A                       | https://mcp.example.com/notes                       |
| MCP server B                       | https://mcp.example.com/reports                     |
| Client ID Metadata Document        | https://client.example.com/oauth/client-metadata.json |
"""

from __future__ import annotations

import time
from dataclasses import dataclass, field
from typing import Any
from urllib.parse import parse_qsl, urlsplit

from authorization_server import (
    AUTHORIZATION_CODE,
    CLIENT_CREDENTIALS,
    JWT_BEARER,
    REFRESH_TOKEN,
    McpAuthorizationServer,
    RegisteredClient,
)
from idp import EnterpriseIdP, IdJagPolicy, IdpClient, User
from resource_server import McpResourceServer, Tool
from tokens import FixedClock, Signer
from wire import HttpResult

IDP_ISSUER = "https://idp.example.com"
AS_ISSUER = "https://auth.example.com/tenant1"
TENANT2_ISSUER = "https://auth.example.com/tenant2"
NOTES = "https://mcp.example.com/notes"
REPORTS = "https://mcp.example.com/reports"
REDIRECT_URI = "https://client.example.com/callback"
LOOPBACK_REDIRECT_URI = "http://127.0.0.1:33418/callback"
CIMD_URL = "https://client.example.com/oauth/client-metadata.json"
LOCAL_HOSTS = frozenset({"idp.example.com", "auth.example.com", "mcp.example.com", "client.example.com"})

# Teaching-only credentials. They exist only in this process.
SSO_CLIENT_ID = "notes-agent-sso"
SSO_CLIENT_SECRET = "teaching-only-sso-secret"
DESKTOP_CLIENT_ID = "notes-desktop"
AGENT_CLIENT_ID = "notes-agent"
AGENT_CLIENT_SECRET = "teaching-only-agent-secret"
INDEXER_CLIENT_ID = "notes-indexer"
INDEXER_CLIENT_SECRET = "teaching-only-indexer-secret"
REPORT_BOT_CLIENT_ID = "nightly-report-bot"

# Configuration the tests use as independent ceilings when they audit for broadening.
RESOURCE_SCOPES = {
    NOTES: frozenset({"notes:read", "notes:write"}),
    REPORTS: frozenset({"reports:read"}),
}
SERVICE_ALLOWANCES = {
    INDEXER_CLIENT_ID: {NOTES: frozenset({"notes:read"})},
    REPORT_BOT_CLIENT_ID: {REPORTS: frozenset({"reports:read"})},
}
GROUP_SCOPES = {
    "finance": frozenset({"notes:read", "notes:write"}),
    "sales": frozenset({"notes:read"}),
}

# Where tenant 1 serves its metadata. These literal strings are the three
# SEP-2351 candidates for AS_ISSUER, in the order a client tries them.
AS_METADATA_LOCATIONS = {
    "oauth-insert": "https://auth.example.com/.well-known/oauth-authorization-server/tenant1",
    "oidc-insert": "https://auth.example.com/.well-known/openid-configuration/tenant1",
    "oidc-append": "https://auth.example.com/tenant1/.well-known/openid-configuration",
}
TENANT2_METADATA_URL = "https://auth.example.com/.well-known/oauth-authorization-server/tenant2"
ROOT_DECOY_URL = "https://auth.example.com/.well-known/oauth-authorization-server"
IDP_METADATA_URL = "https://idp.example.com/.well-known/openid-configuration"

CIMD_DOCUMENT = {
    "client_id": CIMD_URL,
    "client_name": "Notes Desktop (CIMD)",
    "redirect_uris": [LOOPBACK_REDIRECT_URI],
    "grant_types": [AUTHORIZATION_CODE, REFRESH_TOKEN],
    "response_types": ["code"],
    "token_endpoint_auth_method": "none",
}


class OfflineViolation(Exception):
    """A request tried to leave the local fixtures."""


class LiveClock:
    """Wall-clock time, for SDK providers that stamp assertions with `time.time()`."""

    def __call__(self) -> int:
        return int(time.time())


@dataclass
class LoggedExchange:
    method: str
    url: str
    headers: dict[str, str]
    form: dict[str, str] | None
    json_body: dict[str, Any] | None
    status: int = 0
    response_body: dict[str, Any] = field(default_factory=dict)
    response_headers: dict[str, str] = field(default_factory=dict)

    @property
    def path_url(self) -> str:
        return self.url.split("?", 1)[0]


@dataclass
class World:
    clock: Any
    idp: EnterpriseIdP
    auth_servers: dict[str, McpAuthorizationServer]
    servers: dict[str, McpResourceServer]
    report_bot_key: Signer
    metadata_location: str
    root_decoy: bool
    log: list[LoggedExchange] = field(default_factory=list)

    @property
    def auth_server(self) -> McpAuthorizationServer:
        return self.auth_servers[AS_ISSUER]

    @property
    def users(self) -> dict[str, User]:
        return self.idp.users

    def metadata_url(self, issuer: str) -> str:
        return AS_METADATA_LOCATIONS[self.metadata_location] if issuer == AS_ISSUER else TENANT2_METADATA_URL

    def move_resource(self, resource: str, issuer: str) -> None:
        """Simulate an MCP server moving to another authorization server.

        Its protected resource metadata then names the new issuer, and it only
        trusts tokens from that issuer.
        """
        server = self.servers[resource]
        server.as_issuer = issuer
        server.as_public_key = self.auth_servers[issuer].signer.public_key

    def requests_to(self, url: str) -> list[LoggedExchange]:
        return [r for r in self.log if r.path_url == url]

    def get(self, url: str, headers: dict[str, str] | None = None) -> HttpResult:
        return self.dispatch("GET", url, headers=headers)

    def post_form(self, url: str, form: dict[str, str], headers: dict[str, str] | None = None) -> HttpResult:
        return self.dispatch("POST", url, headers=headers, form=form)

    def post_json(self, url: str, body: dict[str, Any], headers: dict[str, str] | None = None) -> HttpResult:
        return self.dispatch("POST", url, headers=headers, json_body=body)

    def dispatch(
        self,
        method: str,
        url: str,
        *,
        headers: dict[str, str] | None = None,
        form: dict[str, str] | None = None,
        json_body: dict[str, Any] | None = None,
    ) -> HttpResult:
        parts = urlsplit(url)
        if parts.scheme != "https" or parts.hostname not in LOCAL_HOSTS:
            raise OfflineViolation(f"refusing to leave the local fixtures: {url}")
        headers = {k.lower(): v for k, v in (headers or {}).items()}
        entry = LoggedExchange(
            method,
            url,
            dict(headers),
            dict(form) if form is not None else None,
            json_body,
        )
        self.log.append(entry)
        result = self._route(method, parts, headers, form or {}, json_body or {})
        entry.status, entry.response_body, entry.response_headers = result.status, result.body, result.headers
        return result

    def _route(
        self, method: str, parts: Any, headers: dict[str, str], form: dict[str, str], json_body: dict[str, Any]
    ) -> HttpResult:
        target = f"{parts.scheme}://{parts.netloc}{parts.path}"
        authorization = headers.get("authorization")
        if method == "GET":
            if target == IDP_METADATA_URL:
                return HttpResult(200, self.idp.metadata())
            if target == CIMD_URL:
                return HttpResult(200, dict(CIMD_DOCUMENT))
            if self.root_decoy and target == ROOT_DECOY_URL:
                return HttpResult(200, _root_decoy_metadata())
            for issuer, auth_server in self.auth_servers.items():
                if target == self.metadata_url(issuer):
                    return HttpResult(200, auth_server.metadata())
                if target == auth_server.authorization_endpoint:
                    user = self.users.get(headers.get("x-fixture-user", ""))
                    if user is None:
                        return HttpResult(401, {"error": "login_required"})
                    return auth_server.authorize(dict(parse_qsl(parts.query)), user.sub)
            for server in self.servers.values():
                if target == server.metadata_url:
                    return HttpResult(200, server.protected_resource_metadata())
        elif method == "POST":
            if target == self.idp.token_endpoint:
                return self.idp.token(form, authorization)
            for auth_server in self.auth_servers.values():
                if target == auth_server.token_endpoint:
                    return auth_server.token(form, authorization)
                if target == auth_server.registration_endpoint and auth_server.dynamic_registration:
                    return auth_server.register(json_body)
            if target in self.servers:
                return self.servers[target].handle(headers, json_body)
        return HttpResult(404, {"error": "not_found"})


def _root_decoy_metadata() -> dict[str, Any]:
    """Metadata for a different issuer at the host root. A client looking up the
    pathful issuer must never fetch or use this document."""
    return {
        "issuer": "https://auth.example.com",
        "authorization_endpoint": "https://auth.example.com/authorize",
        "token_endpoint": "https://auth.example.com/token",
        "response_types_supported": ["code"],
        "scopes_supported": ["notes:read", "notes:write", "notes:admin"],
    }


def build_world(
    *,
    clock: Any = None,
    advertise_id_jag: bool = True,
    support_client_credentials: bool = True,
    issue_refresh_tokens: bool = False,
    include_iss: bool = True,
    metadata_location: str = "oauth-insert",
    root_decoy: bool = False,
    advertise_client_credentials: bool = True,
    client_id_metadata_documents: bool = False,
    dynamic_registration: bool = False,
    with_tenant2: bool = False,
) -> World:
    clock = clock or FixedClock()
    users = {
        "alice": User("00u-alice", "alice@contoso.example", frozenset({"finance"})),
        "bob": User("00u-bob", "bob@contoso.example", frozenset({"sales"})),
    }
    idp = EnterpriseIdP(
        issuer=IDP_ISSUER,
        clock=clock,
        users=users,
        clients={SSO_CLIENT_ID: IdpClient(SSO_CLIENT_ID, SSO_CLIENT_SECRET)},
        policies=[
            IdJagPolicy(
                idp_client_id=SSO_CLIENT_ID,
                audience=AS_ISSUER,
                resources=frozenset({NOTES}),
                client_id_at_resource_as=AGENT_CLIENT_ID,
                scopes_by_group=dict(GROUP_SCOPES),
            )
        ],
    )
    report_bot_key = Signer(REPORT_BOT_CLIENT_ID, kid="report-bot-teaching-key")
    user_subjects = {u.sub for u in users.values()}
    tenant1 = McpAuthorizationServer(
        issuer=AS_ISSUER,
        clock=clock,
        clients=[
            RegisteredClient(
                DESKTOP_CLIENT_ID,
                frozenset({AUTHORIZATION_CODE, REFRESH_TOKEN}),
                auth="none",
                redirect_uris=(REDIRECT_URI,),
            ),
            RegisteredClient(AGENT_CLIENT_ID, frozenset({JWT_BEARER}), auth="client_secret", secret=AGENT_CLIENT_SECRET),
            RegisteredClient(
                INDEXER_CLIENT_ID,
                frozenset({CLIENT_CREDENTIALS}),
                auth="client_secret",
                secret=INDEXER_CLIENT_SECRET,
                service_allowance=dict(SERVICE_ALLOWANCES[INDEXER_CLIENT_ID]),
            ),
            RegisteredClient(
                REPORT_BOT_CLIENT_ID,
                frozenset({CLIENT_CREDENTIALS}),
                auth="private_key_jwt",
                public_key=report_bot_key.public_key,
                service_allowance=dict(SERVICE_ALLOWANCES[REPORT_BOT_CLIENT_ID]),
            ),
        ],
        resources=dict(RESOURCE_SCOPES),
        trusted_idps={IDP_ISSUER: idp.signer.public_key},
        user_subjects=user_subjects,
        advertise_id_jag=advertise_id_jag,
        support_client_credentials=support_client_credentials,
        issue_refresh_tokens=issue_refresh_tokens,
        include_iss=include_iss,
        client_id_metadata_documents=client_id_metadata_documents,
        dynamic_registration=dynamic_registration,
    )
    auth_servers = {AS_ISSUER: tenant1}
    if with_tenant2:
        # A second tenant with no pre-registered clients. It accepts CIMD and
        # (deprecated) DCR, and doesn't trust the enterprise IdP.
        auth_servers[TENANT2_ISSUER] = McpAuthorizationServer(
            issuer=TENANT2_ISSUER,
            clock=clock,
            clients=[],
            resources=dict(RESOURCE_SCOPES),
            trusted_idps={},
            user_subjects=user_subjects,
            advertise_id_jag=False,
            support_client_credentials=False,
            client_id_metadata_documents=True,
            dynamic_registration=True,
        )
    servers = {
        NOTES: McpResourceServer(
            resource=NOTES,
            as_issuer=AS_ISSUER,
            as_public_key=tenant1.signer.public_key,
            clock=clock,
            tools=[
                Tool("list_my_notes", "notes:read", acts_for_user=True),
                Tool("create_note", "notes:write", acts_for_user=True),
                Tool("index_stats", "notes:read", acts_for_user=False),
            ],
            challenge_scope="notes:read",
        ),
        REPORTS: McpResourceServer(
            resource=REPORTS,
            as_issuer=AS_ISSUER,
            as_public_key=tenant1.signer.public_key,
            clock=clock,
            tools=[Tool("nightly_summary", "reports:read", acts_for_user=False)],
            challenge_scope="reports:read",
            advertise_client_credentials=advertise_client_credentials,
        ),
    }
    world = World(
        clock=clock,
        idp=idp,
        auth_servers=auth_servers,
        servers=servers,
        report_bot_key=report_bot_key,
        metadata_location=metadata_location,
        root_decoy=root_decoy,
    )
    for auth_server in auth_servers.values():
        auth_server.fetch_document = world.get
    return world


def mint_id_jag(
    world: World,
    *,
    username: str = "alice",
    signer: Signer | None = None,
    typ: str = "oauth-id-jag+jwt",
    **overrides: Any,
) -> str:
    """Negative-test helper: sign an ID-JAG directly with the IdP's key.

    This simulates a misconfigured (or compromised) IdP so tests can prove the
    MCP authorization server checks each claim itself. Pass a claim with the
    value `None` to omit it.
    """
    user = world.users[username]
    now = world.clock()
    claims: dict[str, Any] = {
        "iss": IDP_ISSUER,
        "sub": user.sub,
        "aud": AS_ISSUER,
        "client_id": AGENT_CLIENT_ID,
        "jti": world.idp.signer.next_jti("forged"),
        "iat": now,
        "exp": now + 300,
        "scope": "notes:read",
        "resource": NOTES,
    }
    claims.update(overrides)
    claims = {k: v for k, v in claims.items() if v is not None}
    return (signer or world.idp.signer).sign(claims, typ=typ)
