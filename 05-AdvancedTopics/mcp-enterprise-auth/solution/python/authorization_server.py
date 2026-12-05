"""A local MCP authorization server (AS) fixture with a pathful issuer.

TEACHING FIXTURE, NOT A PRODUCTION AUTHORIZATION SERVER. It issues RFC 9068
JWT access tokens for two MCP servers and supports four grants:

- `authorization_code` with PKCE S256 and a resource indicator: a user delegates
  access to a desktop app (MCP core authorization).
- `refresh_token`: only when `issue_refresh_tokens=True`. The default fixture
  advertises `offline_access` and the refresh grant but declines to issue one.
- `client_credentials`: a service acts as itself (OAuth client credentials
  extension, SEP-1046), with a client secret or `private_key_jwt`.
- `urn:ietf:params:oauth:grant-type:jwt-bearer` with an ID-JAG: an enterprise
  IdP vouches for a user (Enterprise-Managed Authorization, SEP-990).

Clients are pre-registered by default. Optionally the AS also accepts Client
ID Metadata Documents (CIMD) and deprecated Dynamic Client Registration (DCR),
so the lab can show the registration priority order:
https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration

Sources are cited next to each check. Comments marked "practice" are this
lab's choices, not protocol requirements.
"""

from __future__ import annotations

import base64
import hashlib
import itertools
from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Any
from urllib.parse import urlencode, urlsplit

import tokens
from tokens import FixedClock, InvalidJwt, Signer
from wire import HttpResult, client_credentials_from, join_scopes, oauth_error, scopes, token_response

AUTHORIZATION_CODE = "authorization_code"
REFRESH_TOKEN = "refresh_token"
CLIENT_CREDENTIALS = "client_credentials"
JWT_BEARER = "urn:ietf:params:oauth:grant-type:jwt-bearer"
ID_JAG_PROFILE = "urn:ietf:params:oauth:grant-profile:id-jag"
CLIENT_ASSERTION_TYPE = "urn:ietf:params:oauth:client-assertion-type:jwt-bearer"
OFFLINE_ACCESS = "offline_access"

ACCESS_TOKEN_LIFETIME = 600
CODE_LIFETIME = 60
CLIENT_ASSERTION_MAX_LIFETIME = 300
# Practice: clients that register themselves (CIMD or DCR) can only act for a
# signed-in user. They can't give themselves a service identity or an ID-JAG grant.
SELF_REGISTERED_GRANTS = frozenset({AUTHORIZATION_CODE, REFRESH_TOKEN})
LOOPBACK_HOSTS = frozenset({"localhost", "127.0.0.1", "::1"})


@dataclass(frozen=True)
class RegisteredClient:
    """A pre-registered client. `auth` is "none", "client_secret", or "private_key_jwt"."""

    client_id: str
    grant_types: frozenset[str]
    auth: str
    secret: str | None = None
    public_key: Any = None
    redirect_uris: tuple[str, ...] = ()
    # For client_credentials only: resource -> scopes the service may hold for itself.
    service_allowance: dict[str, frozenset[str]] = field(default_factory=dict, hash=False)


@dataclass
class PendingCode:
    client_id: str
    redirect_uri: str
    code_challenge: str
    resource: str
    scopes: list[str]
    subject: str
    expires_at: int


@dataclass
class RefreshGrant:
    client_id: str
    subject: str
    resource: str
    # The ceiling for every refresh: RFC 6749 section 6 forbids adding scopes.
    scopes: list[str]


def s256(verifier: str) -> str:
    digest = hashlib.sha256(verifier.encode()).digest()
    return base64.urlsafe_b64encode(digest).rstrip(b"=").decode()


class McpAuthorizationServer:
    def __init__(
        self,
        *,
        issuer: str,
        clock: FixedClock,
        clients: list[RegisteredClient],
        resources: dict[str, frozenset[str]],
        trusted_idps: dict[str, Any],
        user_subjects: set[str],
        advertise_id_jag: bool = True,
        support_client_credentials: bool = True,
        issue_refresh_tokens: bool = False,
        include_iss: bool = True,
        client_id_metadata_documents: bool = False,
        dynamic_registration: bool = False,
    ) -> None:
        collisions = {c.client_id for c in clients} & user_subjects
        if collisions:
            # RFC 9068 section 5: when `sub` can be a client_id, the AS should
            # stop a client_id from colliding with a user's subject.
            raise ValueError(f"client_id values collide with user subjects: {sorted(collisions)}")
        self.issuer = issuer
        self.clock = clock
        self.signer = Signer(issuer, kid="as-teaching-key")
        self.clients = {c.client_id: c for c in clients}
        self.resources = resources
        self.trusted_idps = trusted_idps
        self.user_subjects = set(user_subjects)
        self.advertise_id_jag = advertise_id_jag
        self.support_client_credentials = support_client_credentials
        self.issue_refresh_tokens = issue_refresh_tokens
        self.include_iss = include_iss
        self.client_id_metadata_documents = client_id_metadata_documents
        self.dynamic_registration = dynamic_registration
        # Set by the world so the AS can fetch Client ID Metadata Documents.
        self.fetch_document: Callable[[str], HttpResult] | None = None
        self.codes: dict[str, PendingCode] = {}
        self.refresh_grants: dict[str, RefreshGrant] = {}
        self.seen_assertion_ids: set[str] = set()
        self._label = urlsplit(issuer).path.rstrip("/").rsplit("/", 1)[-1] or "root"
        self._registrations = itertools.count(1)

    @property
    def token_endpoint(self) -> str:
        return f"{self.issuer}/token"

    @property
    def authorization_endpoint(self) -> str:
        return f"{self.issuer}/authorize"

    @property
    def registration_endpoint(self) -> str:
        return f"{self.issuer}/register"

    def metadata(self) -> dict[str, Any]:
        """RFC 8414 metadata. `issuer` is the pathful identifier, not the host root."""
        # Advertising the refresh grant and offline_access doesn't promise a
        # refresh token. MCP 2026-07-28 says clients MUST NOT assume one (SEP-2207).
        grants = [AUTHORIZATION_CODE, REFRESH_TOKEN]
        if self.support_client_credentials:
            grants.append(CLIENT_CREDENTIALS)
        if self.advertise_id_jag:
            grants.append(JWT_BEARER)
        all_scopes = sorted(set().union(*self.resources.values()))
        metadata: dict[str, Any] = {
            "issuer": self.issuer,
            "authorization_endpoint": self.authorization_endpoint,
            "token_endpoint": self.token_endpoint,
            "response_types_supported": ["code"],
            "grant_types_supported": grants,
            "token_endpoint_auth_methods_supported": [
                "none",
                "client_secret_basic",
                "client_secret_post",
                "private_key_jwt",
            ],
            "token_endpoint_auth_signing_alg_values_supported": [tokens.ALGORITHM],
            "code_challenge_methods_supported": ["S256"],
            "scopes_supported": [*all_scopes, OFFLINE_ACCESS],
            "authorization_response_iss_parameter_supported": self.include_iss,
        }
        if self.advertise_id_jag:
            # ID-JAG draft section 7.2: the AS advertises the ID-JAG grant profile.
            metadata["authorization_grant_profiles_supported"] = [ID_JAG_PROFILE]
        if self.client_id_metadata_documents:
            metadata["client_id_metadata_document_supported"] = True
        if self.dynamic_registration:
            metadata["registration_endpoint"] = self.registration_endpoint
        return metadata

    # ----- Client registration -----

    def _client(self, client_id: str) -> RegisteredClient | None:
        """Look up a pre-registered or dynamically registered client, or resolve a CIMD URL."""
        if client_id in self.clients:
            return self.clients[client_id]
        if self.client_id_metadata_documents and client_id.startswith("https://"):
            return self._client_from_metadata_document(client_id)
        return None

    def _client_from_metadata_document(self, url: str) -> RegisteredClient | None:
        """MCP client registration, "For Authorization Servers" (CIMD)."""
        parts = urlsplit(url)
        # The client_id URL MUST use https and contain a path component.
        if parts.scheme != "https" or parts.path in ("", "/") or self.fetch_document is None:
            return None
        result = self.fetch_document(url)
        document = result.body if result.status == 200 else None
        if not isinstance(document, dict):
            return None
        # MUST validate that the document's client_id matches the URL exactly,
        # and that it's valid JSON with the required fields.
        if document.get("client_id") != url or not document.get("client_name"):
            return None
        redirect_uris = document.get("redirect_uris")
        if not isinstance(redirect_uris, list) or not all(isinstance(u, str) for u in redirect_uris):
            return None
        if document.get("token_endpoint_auth_method", "none") != "none":
            return None  # practice: this fixture accepts public CIMD clients only
        grants = frozenset(document.get("grant_types", [AUTHORIZATION_CODE])) & SELF_REGISTERED_GRANTS
        # CIMD client IDs are self-hosted URLs, so nothing is stored per AS.
        return RegisteredClient(url, grants, auth="none", redirect_uris=tuple(redirect_uris))

    def register(self, body: dict[str, Any]) -> HttpResult:
        """Deprecated RFC 7591 Dynamic Client Registration, for backward compatibility only.

        MCP 2026-07-28 deprecates DCR (PR #2858). OpenID Connect Dynamic Client
        Registration 1.0 section 2 makes `application_type` default to "web";
        this fixture enforces the redirect URI rules for each type, as an OIDC
        provider may.
        """

        def reject(error: str, description: str) -> HttpResult:
            return oauth_error(400, error, description)  # RFC 7591 section 3.2.2

        redirect_uris = body.get("redirect_uris")
        if not isinstance(redirect_uris, list) or not redirect_uris:
            return reject("invalid_redirect_uri", "redirect_uris is required")
        application_type = body.get("application_type", "web")
        if application_type not in ("web", "native"):
            return reject("invalid_client_metadata", "application_type must be web or native")
        for uri in redirect_uris:
            parts = urlsplit(uri)
            loopback = parts.hostname in LOOPBACK_HOSTS
            if application_type == "web" and (parts.scheme != "https" or loopback):
                return reject(
                    "invalid_redirect_uri",
                    f"{uri} isn't allowed for application_type web; native apps register as native",
                )
            if application_type == "native" and not (
                (parts.scheme == "http" and loopback) or parts.scheme not in ("http", "https")
            ):
                return reject("invalid_redirect_uri", f"{uri} isn't a loopback or custom-scheme redirect URI")
        grant_types = body.get("grant_types", [AUTHORIZATION_CODE])
        if not set(grant_types) <= SELF_REGISTERED_GRANTS:
            return reject("invalid_client_metadata", "self-registered clients may only use authorization_code")
        if body.get("token_endpoint_auth_method", "client_secret_basic") != "none":
            return reject("invalid_client_metadata", "this fixture registers public clients only")

        client_id = f"{self._label}-dcr-{next(self._registrations)}"
        self.clients[client_id] = RegisteredClient(
            client_id, frozenset(grant_types), auth="none", redirect_uris=tuple(redirect_uris)
        )
        return HttpResult(
            201,
            {
                "client_id": client_id,
                "client_id_issued_at": self.clock(),
                "application_type": application_type,
                "redirect_uris": redirect_uris,
                "grant_types": grant_types,
                "token_endpoint_auth_method": "none",
            },
        )

    # ----- Authorization endpoint (user delegation) -----

    def authorize(self, params: dict[str, str], user_sub: str) -> HttpResult:
        """Fixture authorization endpoint. `user_sub` stands in for the signed-in user."""
        client = self._client(params.get("client_id", ""))
        redirect_uri = params.get("redirect_uri", "")
        if client is None or redirect_uri not in client.redirect_uris:
            # Never redirect to an unverified URI; answer the user agent directly.
            return oauth_error(400, "invalid_request", "unknown client or unregistered redirect URI")

        def back(**values: str) -> HttpResult:
            if "state" in params:
                values["state"] = params["state"]
            if self.include_iss:
                # RFC 9207 section 2: identify this AS in the authorization response.
                values["iss"] = self.issuer
            return HttpResult(302, {}, {"location": f"{redirect_uri}?{urlencode(values)}"})

        if params.get("response_type") != "code":
            return back(error="unsupported_response_type")
        if AUTHORIZATION_CODE not in client.grant_types:
            return back(error="unauthorized_client")
        if params.get("code_challenge_method") != "S256" or not params.get("code_challenge"):
            return back(error="invalid_request", error_description="PKCE S256 is required")
        resource = params.get("resource", "")
        # MCP core: clients MUST send `resource` (RFC 8707) in authorization requests.
        if resource not in self.resources:
            return back(error="invalid_target")
        requested = scopes(params.get("scope"))
        if not requested or not set(requested) <= self.resources[resource] | {OFFLINE_ACCESS}:
            return back(error="invalid_scope")

        code = self.signer.next_jti("code")
        self.codes[code] = PendingCode(
            client_id=client.client_id,
            redirect_uri=redirect_uri,
            code_challenge=params["code_challenge"],
            resource=resource,
            scopes=requested,
            subject=user_sub,
            expires_at=self.clock() + CODE_LIFETIME,
        )
        return back(code=code)

    # ----- Token endpoint -----

    def token(self, form: dict[str, str], authorization: str | None = None) -> HttpResult:
        grant_type = form.get("grant_type", "")
        handlers = {
            AUTHORIZATION_CODE: self._grant_authorization_code,
            REFRESH_TOKEN: self._grant_refresh_token,
            CLIENT_CREDENTIALS: self._grant_client_credentials,
            JWT_BEARER: self._grant_jwt_bearer,
        }
        unsupported = (grant_type == JWT_BEARER and not self.advertise_id_jag) or (
            grant_type == CLIENT_CREDENTIALS and not self.support_client_credentials
        )
        if grant_type not in handlers or unsupported:
            return oauth_error(400, "unsupported_grant_type", f"{grant_type or 'missing grant_type'} isn't supported")

        client, failure = self._authenticate(form, authorization)
        if failure is not None:
            return failure
        assert client is not None
        if grant_type not in client.grant_types:
            return oauth_error(400, "unauthorized_client", f"{client.client_id} may not use {grant_type}")
        return handlers[grant_type](client, form)

    def _authenticate(
        self, form: dict[str, str], authorization: str | None
    ) -> tuple[RegisteredClient | None, HttpResult | None]:
        client_id, secret, method = client_credentials_from(form, authorization)
        if method == "conflicting":
            return None, oauth_error(400, "invalid_request", "use only one client authentication method")
        if form.get("client_assertion_type") == CLIENT_ASSERTION_TYPE:
            return self._authenticate_private_key_jwt(form)
        client = self._client(client_id or "")
        if client is None:
            return None, oauth_error(401, "invalid_client", "unknown client")
        if client.auth == "none" and method == "none":
            return client, None
        if client.auth == "client_secret" and secret is not None and secret == client.secret:
            return client, None
        return None, oauth_error(401, "invalid_client", "client authentication failed")

    def _authenticate_private_key_jwt(self, form: dict[str, str]) -> tuple[RegisteredClient | None, HttpResult | None]:
        """RFC 7523 section 3 as updated by RFC 10070 section 4."""
        assertion = form.get("client_assertion", "")
        try:
            client_id = tokens.unverified_claims(assertion).get("sub")
        except InvalidJwt:
            return None, oauth_error(401, "invalid_client", "client assertion isn't a JWT")
        client = self.clients.get(client_id or "")
        if client is None or client.auth != "private_key_jwt":
            return None, oauth_error(401, "invalid_client", "unknown client or wrong authentication method")
        if form.get("client_id") not in (None, client.client_id):
            return None, oauth_error(401, "invalid_client", "client_id doesn't match the assertion")
        try:
            claims = tokens.verify(assertion, client.public_key, typ=tokens.CLIENT_ASSERTION_TYPS)
        except InvalidJwt as error:
            return None, oauth_error(401, "invalid_client", f"client assertion rejected: {error}")
        # OpenID Connect Core section 9: `iss` and `sub` are both the client_id.
        if claims.get("iss") != client.client_id:
            return None, oauth_error(401, "invalid_client", "assertion iss must be the client_id")
        # RFC 10070 section 4: `aud` MUST be this AS's issuer identifier as its
        # sole value; the token endpoint URL MUST NOT be used.
        if not tokens.audience_is(claims, self.issuer):
            return None, oauth_error(401, "invalid_client", "assertion aud must be exactly this AS issuer")
        now = self.clock()
        if not tokens.is_current(claims, now, skew=30) or claims["exp"] - claims["iat"] > CLIENT_ASSERTION_MAX_LIFETIME:
            return None, oauth_error(401, "invalid_client", "assertion expired or too long-lived")
        jti = claims.get("jti")
        # Practice: refuse a replayed client assertion (RFC 7523 section 3 lets the AS do this).
        if not isinstance(jti, str) or jti in self.seen_assertion_ids:
            return None, oauth_error(401, "invalid_client", "assertion jti missing or replayed")
        self.seen_assertion_ids.add(jti)
        return client, None

    def _grant_authorization_code(self, client: RegisteredClient, form: dict[str, str]) -> HttpResult:
        code = self.codes.pop(form.get("code", ""), None)  # codes are single use
        if code is None or code.client_id != client.client_id or code.expires_at <= self.clock():
            return oauth_error(400, "invalid_grant", "unknown, reused, or expired code")
        if form.get("redirect_uri") != code.redirect_uri:
            return oauth_error(400, "invalid_grant", "redirect_uri doesn't match the authorization request")
        if s256(form.get("code_verifier", "")) != code.code_challenge:
            return oauth_error(400, "invalid_grant", "PKCE verification failed")
        # MCP core: `resource` MUST also be sent in the token request.
        if form.get("resource") != code.resource:
            return oauth_error(400, "invalid_target", "resource must match the authorization request")
        granted = [s for s in code.scopes if s != OFFLINE_ACCESS]
        refresh_token = None
        if OFFLINE_ACCESS in code.scopes and self.issue_refresh_tokens and REFRESH_TOKEN in client.grant_types:
            refresh_token = self._store_refresh(client.client_id, code.subject, code.resource, granted)
        # When `issue_refresh_tokens` is False the AS quietly drops offline_access:
        # the response `scope` shows what was granted (RFC 6749 section 5.1).
        return self._issue(client, code.subject, code.resource, granted, refresh_token)

    def _grant_refresh_token(self, client: RegisteredClient, form: dict[str, str]) -> HttpResult:
        presented = form.get("refresh_token", "")
        grant = self.refresh_grants.get(presented)
        if grant is None or grant.client_id != client.client_id:
            return oauth_error(400, "invalid_grant", "unknown or revoked refresh token")
        if form.get("resource", grant.resource) != grant.resource:
            return oauth_error(400, "invalid_target", "a refresh token can't move to another resource")
        requested = scopes(form.get("scope")) or list(grant.scopes)
        # RFC 6749 section 6: the requested scope MUST NOT include any scope not
        # originally granted. Narrowing is allowed; widening isn't.
        if not set(requested) <= set(grant.scopes):
            return oauth_error(400, "invalid_scope", "refresh can't add scopes that weren't granted")
        del self.refresh_grants[presented]  # practice: rotate refresh tokens for public clients
        rotated = self._store_refresh(client.client_id, grant.subject, grant.resource, grant.scopes)
        return self._issue(client, grant.subject, grant.resource, requested, rotated)

    def _grant_client_credentials(self, client: RegisteredClient, form: dict[str, str]) -> HttpResult:
        resource = form.get("resource")
        allowance = client.service_allowance.get(resource or "")
        if allowance is None:
            return oauth_error(400, "invalid_target", "this service isn't allowed to call that resource")
        requested = scopes(form.get("scope")) or sorted(allowance)
        if not set(requested) <= allowance:
            return oauth_error(400, "invalid_scope", "scope exceeds what this service is allowed")
        # RFC 9068 section 2.2: with no user, `sub` identifies the client itself.
        # RFC 6749 section 4.4.3: a refresh token SHOULD NOT be included.
        return self._issue(client, client.client_id, resource or "", requested, None)

    def _grant_jwt_bearer(self, client: RegisteredClient, form: dict[str, str]) -> HttpResult:
        """EMA section 5 and ID-JAG draft section 4.4: redeem an ID-JAG for an access token."""
        assertion = form.get("assertion", "")
        try:
            idp_issuer = tokens.unverified_claims(assertion).get("iss")
        except InvalidJwt:
            return oauth_error(400, "invalid_grant", "assertion isn't a JWT")
        idp_key = self.trusted_idps.get(idp_issuer)
        if idp_key is None:
            return oauth_error(400, "invalid_grant", "assertion issuer isn't a trusted enterprise IdP")
        try:
            claims = tokens.verify(assertion, idp_key, typ=tokens.ID_JAG_TYP)
        except InvalidJwt as error:
            return oauth_error(400, "invalid_grant", f"ID-JAG rejected: {error}")
        # ID-JAG section 4.4.1: `aud` MUST be this AS's issuer identifier.
        if not tokens.audience_is(claims, self.issuer):
            return oauth_error(400, "invalid_grant", "ID-JAG aud isn't this authorization server")
        # The ID-JAG names the client it was minted for; it must be the caller.
        if claims.get("client_id") != client.client_id:
            return oauth_error(400, "invalid_grant", "ID-JAG was issued for a different client")
        if not tokens.is_current(claims, self.clock()) or not claims.get("sub"):
            return oauth_error(400, "invalid_grant", "ID-JAG expired or has no subject")

        jag_resource = claims.get("resource")
        resource = form.get("resource", jag_resource)
        # EMA section 5.1: the access token MUST be audience-restricted to the
        # ID-JAG `resource`. This fixture rejects a missing or different one.
        if jag_resource is None or resource != jag_resource or resource not in self.resources:
            return oauth_error(400, "invalid_target", "resource must match the ID-JAG resource claim")
        jag_scopes = scopes(claims.get("scope"))
        requested = scopes(form.get("scope")) or jag_scopes
        if not set(requested) <= set(jag_scopes) or not set(requested) <= self.resources[resource]:
            return oauth_error(400, "invalid_scope", "scope exceeds what the enterprise IdP granted")
        # ID-JAG section 4.4.3: the AS SHOULD NOT return a refresh token. When the
        # access token expires, the client gets a new ID-JAG instead.
        return self._issue(client, claims["sub"], resource or "", requested, None)

    # ----- Helpers -----

    def _store_refresh(self, client_id: str, subject: str, resource: str, granted: list[str]) -> str:
        handle = self.signer.next_jti("rt")
        self.refresh_grants[handle] = RefreshGrant(client_id, subject, resource, list(granted))
        return handle

    def _issue(
        self,
        client: RegisteredClient,
        subject: str,
        resource: str,
        granted: list[str],
        refresh_token: str | None,
    ) -> HttpResult:
        now = self.clock()
        claims = {
            "iss": self.issuer,
            "sub": subject,
            "aud": resource,
            "client_id": client.client_id,
            "scope": join_scopes(granted),
            "iat": now,
            "exp": now + ACCESS_TOKEN_LIFETIME,
            "jti": self.signer.next_jti("at"),
        }
        body: dict[str, Any] = {
            "access_token": self.signer.sign(claims, typ=tokens.ACCESS_TOKEN_TYP),
            "token_type": "Bearer",
            "expires_in": ACCESS_TOKEN_LIFETIME,
            "scope": join_scopes(granted),
        }
        if refresh_token is not None:
            body["refresh_token"] = refresh_token
        return token_response(body)
