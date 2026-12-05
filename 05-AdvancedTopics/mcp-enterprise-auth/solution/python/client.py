"""Client-side logic for the three ways an MCP client gets an access token.

TEACHING CODE. It talks to the local fixtures through any object with
`get`, `post_form`, and `post_json` methods (the in-memory `World`).

1. User delegation: authorization code + PKCE + resource indicator (MCP core).
2. Service identity: OAuth client credentials extension (SEP-1046).
3. Enterprise-managed user delegation: ID-JAG exchange (SEP-990).

Normative sources are cited inline. Comments marked "practice" are this lab's
choices, not protocol requirements.
"""

from __future__ import annotations

import base64
import hashlib
import re
import secrets
from collections.abc import Callable
from dataclasses import dataclass
from typing import Any, Protocol
from urllib.parse import parse_qsl, urlencode, urlsplit

from discovery import DiscoveryError, discover_authorization_server, protected_resource_metadata_urls
from tokens import Signer
from wire import HttpResult, basic_auth, join_scopes, scopes

EMA_EXTENSION = "io.modelcontextprotocol/enterprise-managed-authorization"
CC_EXTENSION = "io.modelcontextprotocol/oauth-client-credentials"
CLIENT_CAPABILITIES_META = "io.modelcontextprotocol/clientCapabilities"
CLIENT_INFO_META = "io.modelcontextprotocol/clientInfo"
PROTOCOL_VERSION_META = "io.modelcontextprotocol/protocolVersion"
PROTOCOL_VERSION = "2026-07-28"
CLIENT_INFO = {"name": "enterprise-auth-lab", "version": "1.0.0"}

AUTHORIZATION_CODE = "authorization_code"
REFRESH_TOKEN = "refresh_token"
CLIENT_CREDENTIALS = "client_credentials"
JWT_BEARER = "urn:ietf:params:oauth:grant-type:jwt-bearer"
ID_JAG_PROFILE = "urn:ietf:params:oauth:grant-profile:id-jag"
TOKEN_EXCHANGE = "urn:ietf:params:oauth:grant-type:token-exchange"
ID_JAG_TOKEN_TYPE = "urn:ietf:params:oauth:token-type:id-jag"
ID_TOKEN_TYPE = "urn:ietf:params:oauth:token-type:id_token"
CLIENT_ASSERTION_TYPE = "urn:ietf:params:oauth:client-assertion-type:jwt-bearer"
CLIENT_ASSERTION_TYP = "client-authentication+jwt"
OFFLINE_ACCESS = "offline_access"
LOOPBACK_HOSTS = frozenset({"localhost", "127.0.0.1", "::1"})
EXPIRY_MARGIN = 30


class Http(Protocol):
    def get(self, url: str, headers: dict[str, str] | None = None) -> HttpResult: ...

    def post_form(self, url: str, form: dict[str, str], headers: dict[str, str] | None = None) -> HttpResult: ...

    def post_json(self, url: str, body: dict[str, Any], headers: dict[str, str] | None = None) -> HttpResult: ...


class AuthError(Exception):
    """Base class for client-side authorization failures."""


class ExtensionUnavailable(AuthError):
    """The authorization server doesn't advertise what this flow needs."""


class MixUpDetected(AuthError):
    """RFC 9207: the authorization response didn't come from the expected issuer.

    The message never repeats `error_description` or other values from the
    response, because an attacker may control them.
    """


class AuthorizationFailed(AuthError):
    """The authorization endpoint didn't return a usable code."""


class TokenRequestFailed(AuthError):
    def __init__(self, result: HttpResult) -> None:
        self.status = result.status
        self.error = result.body.get("error")
        super().__init__(f"token request failed: HTTP {result.status} {self.error}")


class RegistrationFailed(AuthError):
    """Dynamic client registration was rejected."""


class RegistrationUnavailable(AuthError):
    """No registration option applies, so the user must enter client details."""


class AuthorizationServerChanged(AuthError):
    """Credentials exist only for a different authorization server than the one now in use."""


# ----- Shared helpers -----


def s256(verifier: str) -> str:
    return base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).rstrip(b"=").decode()


_CHALLENGE_PARAM = re.compile(r'(\w+)="([^"]*)"')


def parse_www_authenticate(header: str | None) -> dict[str, str]:
    return dict(_CHALLENGE_PARAM.findall(header or ""))


def union_scopes(previous: list[str], extra: list[str]) -> list[str]:
    """MCP step-up (SEP-2350): request what you asked for before plus what's challenged."""
    return [*previous, *(s for s in extra if s not in previous)]


def tool_call_request(name: str, extensions: tuple[str, ...] = ()) -> tuple[dict[str, str], dict[str, Any]]:
    """Headers and body for a self-contained `tools/call` over Streamable HTTP.

    MCP 2026-07-28 has no initialize handshake: each request carries its protocol
    version, client info, and client capabilities in `_meta`, and the transport
    mirrors the version, method, and tool name into headers.
    https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#request-metadata
    """
    capabilities: dict[str, Any] = {}
    if extensions:
        # Clients declare the extensions they use in their capabilities.
        capabilities["extensions"] = {e: {} for e in extensions}
    body = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {
            "name": name,
            "arguments": {},
            "_meta": {
                PROTOCOL_VERSION_META: PROTOCOL_VERSION,
                CLIENT_INFO_META: CLIENT_INFO,
                CLIENT_CAPABILITIES_META: capabilities,
            },
        },
    }
    headers = {
        "Accept": "application/json, text/event-stream",
        "MCP-Protocol-Version": PROTOCOL_VERSION,
        "Mcp-Method": "tools/call",
        "Mcp-Name": name,
    }
    return headers, body


def call_tool(
    http: Http,
    resource: str,
    name: str,
    *,
    access_token: str | None = None,
    extensions: tuple[str, ...] = (),
) -> HttpResult:
    headers, body = tool_call_request(name, extensions)
    if access_token:
        headers["Authorization"] = f"Bearer {access_token}"
    return http.post_json(resource, body, headers)


@dataclass
class Discovery:
    resource: str
    challenge_scopes: list[str]
    resource_metadata: dict[str, Any]
    issuer: str
    metadata_url: str
    metadata: dict[str, Any]


def discover(http: Http, resource: str, challenge: HttpResult) -> Discovery:
    """401 challenge -> protected resource metadata (RFC 9728) -> AS metadata (SEP-2351)."""
    params = parse_www_authenticate(challenge.headers.get("www-authenticate"))
    resource_metadata = None
    for url in protected_resource_metadata_urls(resource, params.get("resource_metadata")):
        result = http.get(url)
        if result.status == 200:
            resource_metadata = result.body
            break
    if resource_metadata is None:
        raise DiscoveryError(f"no protected resource metadata for {resource}")
    # RFC 9728 section 3.3: `resource` MUST be the resource the client called.
    if resource_metadata.get("resource") != resource:
        raise DiscoveryError("protected resource metadata names a different resource")
    servers = resource_metadata.get("authorization_servers") or []
    if not servers:
        raise DiscoveryError("protected resource metadata names no authorization server")
    url, metadata = discover_authorization_server(servers[0], http.get)
    return Discovery(resource, scopes(params.get("scope")), resource_metadata, servers[0], url, metadata)


def select_scopes(discovery: Discovery, *, want_refresh: bool) -> list[str]:
    """Pick scopes like the MCP Python SDK: challenge, then resource metadata."""
    chosen = discovery.challenge_scopes or list(discovery.resource_metadata.get("scopes_supported", []))
    # MCP 2026-07-28 (SEP-2207): a client MAY add offline_access when the AS
    # lists it in scopes_supported. That's a request, not a guarantee.
    if want_refresh and OFFLINE_ACCESS in discovery.metadata.get("scopes_supported", []):
        chosen = union_scopes(chosen, [OFFLINE_ACCESS])
    return chosen


def check_authorization_response(
    params: dict[str, str], *, expected_issuer: str, iss_parameter_supported: bool
) -> None:
    """RFC 9207 section 2.4. Run this before acting on any other response value, including `error`."""
    iss = params.get("iss")
    if iss is None:
        if iss_parameter_supported:
            raise MixUpDetected("the authorization server advertises `iss`, but the response has none")
        return
    # Simple string comparison, with no normalization (RFC 9207 section 2.4).
    if iss != expected_issuer:
        raise MixUpDetected("`iss` doesn't match the authorization server this request was sent to")


def choose_user_flow(as_metadata: dict[str, Any], *, require_ema: bool = False) -> str:
    """Use EMA when the AS advertises the ID-JAG profile, else fall back to core user delegation.

    Extensions are opt-in. When one isn't supported, a client falls back to
    core protocol behavior, or fails with an error if the extension is mandatory.
    """
    grants = as_metadata.get("grant_types_supported", [])
    profiles = as_metadata.get("authorization_grant_profiles_supported", [])
    if JWT_BEARER in grants and ID_JAG_PROFILE in profiles:
        return "id-jag"
    if require_ema:
        raise ExtensionUnavailable("the authorization server doesn't advertise the ID-JAG grant profile")
    return AUTHORIZATION_CODE


# ----- Client registration, keyed by authorization server issuer -----


@dataclass(frozen=True)
class ClientRegistration:
    issuer: str
    client_id: str
    source: str  # "pre-registered", "cimd", or "dcr"


class CredentialStore:
    """Client registrations keyed by the AS `issuer` (MCP client registration, SEP-2352).

    A client MUST NOT reuse credentials from a different authorization server.
    """

    def __init__(self, registrations: tuple[ClientRegistration, ...] = ()) -> None:
        self._by_issuer = {r.issuer: r for r in registrations}

    def get(self, issuer: str) -> ClientRegistration | None:
        return self._by_issuer.get(issuer)

    def put(self, registration: ClientRegistration) -> None:
        self._by_issuer[registration.issuer] = registration

    def entries(self) -> list[ClientRegistration]:
        return list(self._by_issuer.values())


def application_type_for(redirect_uri: str) -> str:
    """MCP client registration: native and localhost apps SHOULD use "native", remote web apps "web"."""
    parts = urlsplit(redirect_uri)
    if parts.hostname in LOOPBACK_HOSTS or parts.scheme not in ("http", "https"):
        return "native"
    return "web"


def resolve_registration(
    http: Http,
    as_metadata: dict[str, Any],
    store: CredentialStore,
    *,
    redirect_uri: str,
    cimd_url: str | None = None,
    allow_dcr: bool = False,
    application_type: str | None = "auto",
) -> ClientRegistration:
    """Pick a client ID in the order MCP recommends (SHOULD):

    1. Pre-registered client information for this authorization server.
    2. A Client ID Metadata Document, if the AS advertises support.
    3. Dynamic Client Registration (deprecated), if the AS supports it.
    4. Otherwise, ask the user for client information.
    """
    issuer = as_metadata["issuer"]
    existing = store.get(issuer)
    if existing is not None:
        return existing
    if cimd_url and as_metadata.get("client_id_metadata_document_supported") is True:
        # CIMD client IDs are portable across authorization servers.
        return ClientRegistration(issuer, cimd_url, "cimd")
    if allow_dcr and as_metadata.get("registration_endpoint"):
        registration = register_dynamically(http, as_metadata, redirect_uri, application_type)
        store.put(registration)
        return registration
    stale = [r for r in store.entries() if r.source == "pre-registered"]
    if stale:
        # SHOULD surface an error rather than try mismatched pre-registered credentials.
        raise AuthorizationServerChanged(
            f"client credentials are registered with {stale[0].issuer}, but this MCP server now uses {issuer}"
        )
    raise RegistrationUnavailable(f"no way to register with {issuer}; ask the user for client information")


def register_dynamically(
    http: Http, as_metadata: dict[str, Any], redirect_uri: str, application_type: str | None
) -> ClientRegistration:
    """RFC 7591 registration, kept only for compatibility. MCP 2026-07-28 deprecates it."""
    body: dict[str, Any] = {
        "client_name": "Notes Desktop",
        "redirect_uris": [redirect_uri],
        "grant_types": [AUTHORIZATION_CODE, REFRESH_TOKEN],
        "response_types": ["code"],
        "token_endpoint_auth_method": "none",
    }
    if application_type == "auto":
        application_type = application_type_for(redirect_uri)
    if application_type is not None:
        # MCP client registration: clients MUST specify an appropriate application_type.
        body["application_type"] = application_type
    result = http.post_json(as_metadata["registration_endpoint"], body)
    client_id = result.body.get("client_id")
    if result.status != 201 or not isinstance(client_id, str):
        # MUST be prepared for rejection; SHOULD surface a meaningful error.
        sent = application_type or "omitted, which OIDC treats as web"
        raise RegistrationFailed(
            f"{as_metadata['issuer']} rejected registration ({result.body.get('error')}). "
            f"application_type was {sent}; check it matches redirect URI {redirect_uri}."
        )
    return ClientRegistration(as_metadata["issuer"], client_id, "dcr")


# ----- Tokens the client holds -----


@dataclass
class Grant:
    discovery: Discovery
    client_id: str
    access_token: str
    scopes: list[str]
    requested: list[str]
    expires_at: int
    refresh_token: str | None = None


def _is_insufficient_scope(result: HttpResult) -> list[str] | None:
    if result.status != 403:
        return None
    params = parse_www_authenticate(result.headers.get("www-authenticate"))
    return scopes(params.get("scope")) if params.get("error") == "insufficient_scope" else None


class UserDelegationClient:
    """A desktop app that a user signs in to (authorization code + PKCE)."""

    def __init__(
        self,
        http: Http,
        clock: Callable[[], int],
        *,
        username: str,
        redirect_uri: str,
        store: CredentialStore,
        cimd_url: str | None = None,
        allow_dcr: bool = False,
        application_type: str | None = "auto",
        want_refresh: bool = True,
    ) -> None:
        self.http = http
        self.clock = clock
        self.username = username
        self.redirect_uri = redirect_uri
        self.store = store
        self.cimd_url = cimd_url
        self.allow_dcr = allow_dcr
        self.application_type = application_type
        self.want_refresh = want_refresh
        self.grants: dict[str, Grant] = {}
        self.steps: list[str] = []

    def call(self, resource: str, tool: str) -> HttpResult:
        grant = self.grants.get(resource)
        if grant is not None:
            grant = self.ensure_access(resource)
        result = call_tool(self.http, resource, tool, access_token=grant.access_token if grant else None)
        if result.status == 401:
            self.grants.pop(resource, None)
            discovery = discover(self.http, resource, result)
            grant = self.authorize(discovery, select_scopes(discovery, want_refresh=self.want_refresh))
            result = call_tool(self.http, resource, tool, access_token=grant.access_token)
        needed = _is_insufficient_scope(result)
        if needed and grant is not None:
            self.steps.append("step-up")
            grant = self.authorize(grant.discovery, union_scopes(grant.requested, needed))
            result = call_tool(self.http, resource, tool, access_token=grant.access_token)
        return result

    def authorize(self, discovery: Discovery, requested: list[str]) -> Grant:
        metadata = discovery.metadata
        registration = resolve_registration(
            self.http,
            metadata,
            self.store,
            redirect_uri=self.redirect_uri,
            cimd_url=self.cimd_url,
            allow_dcr=self.allow_dcr,
            application_type=self.application_type,
        )
        self.steps.append(f"authorize:{registration.source}")
        verifier, state = secrets.token_urlsafe(48), secrets.token_urlsafe(16)
        query = {
            "response_type": "code",
            "client_id": registration.client_id,
            "redirect_uri": self.redirect_uri,
            "scope": join_scopes(requested),
            "state": state,
            "code_challenge": s256(verifier),
            "code_challenge_method": "S256",
            # MCP core: clients MUST include the resource parameter (RFC 8707).
            "resource": discovery.resource,
        }
        result = self.http.get(
            f"{metadata['authorization_endpoint']}?{urlencode(query)}", {"X-Fixture-User": self.username}
        )
        location = result.headers.get("location", "")
        if result.status != 302 or location.split("?", 1)[0] != self.redirect_uri:
            raise AuthorizationFailed(f"authorization endpoint answered HTTP {result.status}")
        response = dict(parse_qsl(urlsplit(location).query))
        return self.finish(discovery, registration, response, state=state, verifier=verifier, requested=requested)

    def finish(
        self,
        discovery: Discovery,
        registration: ClientRegistration,
        response: dict[str, str],
        *,
        state: str,
        verifier: str,
        requested: list[str],
    ) -> Grant:
        if response.get("state") != state:
            raise AuthorizationFailed("state doesn't match this authorization request")
        check_authorization_response(
            response,
            expected_issuer=discovery.metadata["issuer"],
            iss_parameter_supported=discovery.metadata.get("authorization_response_iss_parameter_supported") is True,
        )
        if "error" in response or "code" not in response:
            raise AuthorizationFailed(f"authorization failed: {response.get('error', 'no code')}")
        result = self.http.post_form(
            discovery.metadata["token_endpoint"],
            {
                "grant_type": AUTHORIZATION_CODE,
                "code": response["code"],
                "redirect_uri": self.redirect_uri,
                "code_verifier": verifier,
                "client_id": registration.client_id,
                "resource": discovery.resource,
            },
        )
        return self._keep(discovery, registration.client_id, result, requested)

    def ensure_access(self, resource: str) -> Grant:
        grant = self.grants[resource]
        if self.clock() < grant.expires_at - EXPIRY_MARGIN:
            return grant
        if grant.refresh_token:
            try:
                return self.refresh(resource)
            except TokenRequestFailed:
                pass
        # MCP 2026-07-28 (SEP-2207): clients MUST NOT assume a refresh token.
        # Without one, authorize again with the scopes first requested: no more.
        self.steps.append("reauthorize")
        return self.authorize(grant.discovery, grant.requested)

    def refresh(self, resource: str, scope: list[str] | None = None) -> Grant:
        grant = self.grants[resource]
        if grant.refresh_token is None:
            raise AuthError("no refresh token was issued")
        self.steps.append("refresh")
        form = {
            "grant_type": REFRESH_TOKEN,
            "refresh_token": grant.refresh_token,
            "client_id": grant.client_id,
            "resource": resource,
        }
        if scope is not None:
            form["scope"] = join_scopes(scope)
        result = self.http.post_form(grant.discovery.metadata["token_endpoint"], form)
        return self._keep(grant.discovery, grant.client_id, result, grant.requested)

    def _keep(self, discovery: Discovery, client_id: str, result: HttpResult, requested: list[str]) -> Grant:
        if result.status != 200:
            raise TokenRequestFailed(result)
        body = result.body
        grant = Grant(
            discovery=discovery,
            client_id=client_id,
            access_token=body["access_token"],
            scopes=scopes(body.get("scope")) or [s for s in requested if s != OFFLINE_ACCESS],
            requested=list(requested),
            expires_at=self.clock() + int(body.get("expires_in", 0)),
            refresh_token=body.get("refresh_token"),
        )
        self.grants[discovery.resource] = grant
        return grant


class ServiceClient:
    """A background service that acts as itself (client credentials extension)."""

    def __init__(
        self,
        http: Http,
        clock: Callable[[], int],
        *,
        client_id: str,
        expected_issuer: str,
        secret: str | None = None,
        signer: Signer | None = None,
    ) -> None:
        if (secret is None) == (signer is None):
            raise ValueError("pass exactly one of secret or signer")
        self.http = http
        self.clock = clock
        self.client_id = client_id
        # Credentials belong to one authorization server (SEP-2352), so pin its issuer.
        self.expected_issuer = expected_issuer
        self.secret = secret
        self.signer = signer
        self.grants: dict[str, Grant] = {}

    def call(self, resource: str, tool: str) -> HttpResult:
        grant = self.grants.get(resource)
        if grant is not None and self.clock() < grant.expires_at - EXPIRY_MARGIN:
            result = call_tool(self.http, resource, tool, access_token=grant.access_token, extensions=(CC_EXTENSION,))
            if result.status != 401:
                return result
        probe = call_tool(self.http, resource, tool, extensions=(CC_EXTENSION,))
        if probe.status != 401:
            return probe
        grant = self.request_token(discover(self.http, resource, probe))
        return call_tool(self.http, resource, tool, access_token=grant.access_token, extensions=(CC_EXTENSION,))

    def request_token(self, discovery: Discovery) -> Grant:
        metadata = discovery.metadata
        if metadata["issuer"] != self.expected_issuer:
            raise AuthorizationServerChanged(
                f"{self.client_id} is registered with {self.expected_issuer}, not {metadata['issuer']}"
            )
        if CLIENT_CREDENTIALS not in metadata.get("grant_types_supported", []):
            # A service has no user, so there's no core flow to fall back to.
            raise ExtensionUnavailable("the authorization server doesn't support client_credentials")
        requested = discovery.challenge_scopes
        form = {"grant_type": CLIENT_CREDENTIALS, "resource": discovery.resource}
        if requested:
            form["scope"] = join_scopes(requested)
        headers: dict[str, str] = {}
        if self.signer is not None:
            now = self.clock()
            # Client credentials extension and RFC 10070 section 4: iss and sub are
            # the client ID, and aud is the AS issuer identifier as its only value.
            claims = {
                "iss": self.client_id,
                "sub": self.client_id,
                "aud": metadata["issuer"],
                "iat": now,
                "exp": now + 120,
                "jti": self.signer.next_jti("ca"),
            }
            form["client_assertion_type"] = CLIENT_ASSERTION_TYPE
            form["client_assertion"] = self.signer.sign(claims, typ=CLIENT_ASSERTION_TYP)
        else:
            assert self.secret is not None
            headers["Authorization"] = basic_auth(self.client_id, self.secret)
        result = self.http.post_form(metadata["token_endpoint"], form, headers)
        if result.status != 200:
            raise TokenRequestFailed(result)
        grant = Grant(
            discovery=discovery,
            client_id=self.client_id,
            access_token=result.body["access_token"],
            scopes=scopes(result.body.get("scope")),
            requested=list(requested),
            expires_at=self.clock() + int(result.body.get("expires_in", 0)),
        )
        self.grants[discovery.resource] = grant
        return grant


class EmaClient:
    """An AI agent that the enterprise IdP vouches for (Enterprise-Managed Authorization)."""

    def __init__(
        self,
        http: Http,
        clock: Callable[[], int],
        *,
        idp_issuer: str,
        sso_client_id: str,
        sso_client_secret: str,
        client_id: str,
        client_secret: str,
        id_token: Callable[[], str],
        fallback: UserDelegationClient | None = None,
        require_ema: bool = False,
    ) -> None:
        self.http = http
        self.clock = clock
        self.idp_issuer = idp_issuer
        self.sso_client_id = sso_client_id
        self.sso_client_secret = sso_client_secret
        self.client_id = client_id
        self.client_secret = client_secret
        self.id_token = id_token
        self.fallback = fallback
        self.require_ema = require_ema
        self.grants: dict[str, Grant] = {}
        self.steps: list[str] = []
        self._idp_metadata: dict[str, Any] | None = None

    def call(self, resource: str, tool: str) -> HttpResult:
        ext = (EMA_EXTENSION,)
        grant = self.grants.get(resource)
        if grant is not None:
            grant = self.ensure_access(resource)
        result = call_tool(self.http, resource, tool, access_token=grant.access_token if grant else None, extensions=ext)
        if result.status == 401:
            self.grants.pop(resource, None)
            discovery = discover(self.http, resource, result)
            if choose_user_flow(discovery.metadata, require_ema=self.require_ema) != "id-jag":
                if self.fallback is None:
                    raise ExtensionUnavailable("no ID-JAG support and no fallback client configured")
                self.steps.append("fallback:authorization_code")
                return self.fallback.call(resource, tool)
            requested = discovery.challenge_scopes or list(discovery.resource_metadata.get("scopes_supported", []))
            grant = self.obtain(discovery, requested)
            result = call_tool(self.http, resource, tool, access_token=grant.access_token, extensions=ext)
        needed = _is_insufficient_scope(result)
        if needed and grant is not None:
            self.steps.append("step-up")
            grant = self.obtain(grant.discovery, union_scopes(grant.requested, needed))
            if not set(needed) <= set(grant.scopes):
                # Enterprise policy didn't grant it. Stop; asking again won't help.
                return result
            result = call_tool(self.http, resource, tool, access_token=grant.access_token, extensions=ext)
        return result

    def ensure_access(self, resource: str) -> Grant:
        grant = self.grants[resource]
        if self.clock() < grant.expires_at - EXPIRY_MARGIN:
            return grant
        # ID-JAG section 4.4.3: no refresh token; get a fresh ID-JAG instead.
        self.steps.append("new-id-jag")
        return self.obtain(grant.discovery, grant.requested)

    def obtain(self, discovery: Discovery, requested: list[str]) -> Grant:
        id_jag, jag_scopes = self.exchange(discovery, requested)
        return self.redeem(discovery, id_jag, jag_scopes, requested)

    def exchange(self, discovery: Discovery, requested: list[str]) -> tuple[str, list[str]]:
        """Leg 1, at the enterprise IdP: RFC 8693 token exchange for an ID-JAG."""
        self.steps.append("token-exchange")
        if self._idp_metadata is None:
            # The IdP issuer is configuration (the enterprise's own IdP), not discovered from the MCP server.
            _, self._idp_metadata = discover_authorization_server(self.idp_issuer, self.http.get)
        idp_metadata = self._idp_metadata
        if ID_JAG_TOKEN_TYPE not in idp_metadata.get("identity_chaining_requested_token_types_supported", []):
            raise ExtensionUnavailable("the enterprise IdP doesn't advertise ID-JAG issuance")
        result = self.http.post_form(
            idp_metadata["token_endpoint"],
            {
                "grant_type": TOKEN_EXCHANGE,
                "requested_token_type": ID_JAG_TOKEN_TYPE,
                # EMA: audience MUST be the MCP authorization server's issuer.
                "audience": discovery.metadata["issuer"],
                "resource": discovery.resource,
                "scope": join_scopes(requested),
                "subject_token": self.id_token(),
                "subject_token_type": ID_TOKEN_TYPE,
            },
            {"Authorization": basic_auth(self.sso_client_id, self.sso_client_secret)},
        )
        if result.status != 200 or result.body.get("issued_token_type") != ID_JAG_TOKEN_TYPE:
            raise TokenRequestFailed(result)
        return result.body["access_token"], scopes(result.body.get("scope")) or requested

    def redeem(self, discovery: Discovery, id_jag: str, jag_scopes: list[str], requested: list[str]) -> Grant:
        """Leg 2, at the MCP authorization server: RFC 7523 JWT bearer grant."""
        self.steps.append("jwt-bearer")
        result = self.http.post_form(
            discovery.metadata["token_endpoint"],
            {
                "grant_type": JWT_BEARER,
                "assertion": id_jag,
                "resource": discovery.resource,
                "scope": join_scopes(jag_scopes),
            },
            {"Authorization": basic_auth(self.client_id, self.client_secret)},
        )
        if result.status != 200:
            raise TokenRequestFailed(result)
        grant = Grant(
            discovery=discovery,
            client_id=self.client_id,
            access_token=result.body["access_token"],
            scopes=scopes(result.body.get("scope")),
            requested=list(requested),
            expires_at=self.clock() + int(result.body.get("expires_in", 0)),
        )
        self.grants[discovery.resource] = grant
        return grant
