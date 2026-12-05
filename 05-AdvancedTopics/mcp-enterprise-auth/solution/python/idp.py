"""A local enterprise identity provider (IdP) fixture.

TEACHING FIXTURE. It stands in for an enterprise IdP such as Microsoft Entra ID
or Okta. It signs users in (a shortcut for OpenID Connect single sign-on) and
runs the first leg of Enterprise-Managed Authorization: an RFC 8693 token
exchange that turns the user's ID token into an Identity Assertion JWT
Authorization Grant (ID-JAG) for one MCP authorization server.

Sources:
- EMA extension (stable, SEP-990):
  https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx
- ID-JAG draft 04:
  https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html
"""

from __future__ import annotations

from dataclasses import dataclass, field

import tokens
from tokens import FixedClock, InvalidJwt, Signer
from wire import HttpResult, client_credentials_from, join_scopes, oauth_error, scopes, token_response

TOKEN_EXCHANGE = "urn:ietf:params:oauth:grant-type:token-exchange"
ID_JAG_TOKEN_TYPE = "urn:ietf:params:oauth:token-type:id-jag"
ID_TOKEN_TYPE = "urn:ietf:params:oauth:token-type:id_token"
ID_JAG_LIFETIME = 300
ID_TOKEN_LIFETIME = 3600


@dataclass(frozen=True)
class User:
    sub: str
    email: str
    groups: frozenset[str]


@dataclass(frozen=True)
class IdpClient:
    client_id: str
    client_secret: str


@dataclass(frozen=True)
class IdJagPolicy:
    """Which MCP authorization server a client may get ID-JAGs for, and with what scopes.

    This is the enterprise control point that SEP-990 adds: an administrator
    decides here, in the IdP, which users can reach which MCP servers.
    """

    idp_client_id: str
    audience: str
    resources: frozenset[str]
    client_id_at_resource_as: str
    scopes_by_group: dict[str, frozenset[str]] = field(hash=False)

    def allowed_scopes(self, user: User) -> set[str]:
        allowed: set[str] = set()
        for group in user.groups:
            allowed |= self.scopes_by_group.get(group, frozenset())
        return allowed


class EnterpriseIdP:
    def __init__(
        self,
        *,
        issuer: str,
        clock: FixedClock,
        users: dict[str, User],
        clients: dict[str, IdpClient],
        policies: list[IdJagPolicy],
    ) -> None:
        self.issuer = issuer
        self.clock = clock
        self.signer = Signer(issuer, kid="idp-teaching-key")
        self.users = users
        self.clients = clients
        self.policies = policies

    @property
    def token_endpoint(self) -> str:
        return f"{self.issuer}/token"

    def metadata(self) -> dict:
        return {
            "issuer": self.issuer,
            "authorization_endpoint": f"{self.issuer}/authorize",
            "token_endpoint": self.token_endpoint,
            "grant_types_supported": ["authorization_code", TOKEN_EXCHANGE],
            "token_endpoint_auth_methods_supported": ["client_secret_basic", "client_secret_post"],
            # ID-JAG draft section 7.1: the IdP advertises that it can issue ID-JAGs.
            "identity_chaining_requested_token_types_supported": [ID_JAG_TOKEN_TYPE],
        }

    def sign_in(self, username: str, client_id: str) -> str:
        """Fixture shortcut for OIDC single sign-on: return an ID token for `client_id`."""
        user = self.users[username]
        now = self.clock()
        return self.signer.sign(
            {
                "iss": self.issuer,
                "sub": user.sub,
                "aud": client_id,
                "email": user.email,
                "iat": now,
                "exp": now + ID_TOKEN_LIFETIME,
                "jti": self.signer.next_jti("idt"),
            },
            typ=tokens.ID_TOKEN_TYP,
        )

    def token(self, form: dict[str, str], authorization: str | None = None) -> HttpResult:
        client_id, secret, method = client_credentials_from(form, authorization)
        if method == "conflicting":
            return oauth_error(400, "invalid_request", "use only one client authentication method")
        client = self.clients.get(client_id or "")
        if client is None or secret != client.client_secret:
            return oauth_error(401, "invalid_client", "client authentication failed")
        if form.get("grant_type") != TOKEN_EXCHANGE:
            return oauth_error(400, "unsupported_grant_type", "this fixture only runs token exchange")
        if form.get("requested_token_type") != ID_JAG_TOKEN_TYPE:
            return oauth_error(400, "invalid_request", "requested_token_type must be the ID-JAG type")
        if form.get("subject_token_type") != ID_TOKEN_TYPE:
            return oauth_error(400, "invalid_request", "subject_token_type must be an ID token")

        try:
            id_token = tokens.verify(form.get("subject_token", ""), self.signer.public_key, typ=tokens.ID_TOKEN_TYP)
        except InvalidJwt as error:
            return oauth_error(400, "invalid_grant", f"subject token rejected: {error}")
        if id_token.get("iss") != self.issuer or not tokens.is_current(id_token, self.clock()):
            return oauth_error(400, "invalid_grant", "subject token is from another issuer or expired")
        # ID-JAG draft section 4.3.3: the ID token must have been issued to the
        # client that is now asking for the exchange.
        if not tokens.audience_is(id_token, client.client_id):
            return oauth_error(400, "invalid_grant", "subject token was issued to a different client")
        user = next((u for u in self.users.values() if u.sub == id_token["sub"]), None)
        if user is None:
            return oauth_error(400, "invalid_grant", "unknown subject")

        # EMA section 4: `audience` MUST be the MCP authorization server's issuer.
        audience = form.get("audience")
        resource = form.get("resource")
        policy = next(
            (p for p in self.policies if p.idp_client_id == client.client_id and p.audience == audience), None
        )
        if policy is None:
            return oauth_error(400, "invalid_target", "enterprise policy doesn't allow this audience")
        if resource is not None and resource not in policy.resources:
            return oauth_error(400, "invalid_target", "enterprise policy doesn't allow this resource")

        allowed = policy.allowed_scopes(user)
        requested = scopes(form.get("scope")) or sorted(allowed)
        granted = [s for s in requested if s in allowed]
        if not granted:
            return oauth_error(400, "invalid_scope", "no requested scope is allowed for this user")

        now = self.clock()
        claims = {
            "iss": self.issuer,
            "sub": user.sub,
            "aud": audience,
            "client_id": policy.client_id_at_resource_as,
            "jti": self.signer.next_jti("idjag"),
            "iat": now,
            "exp": now + ID_JAG_LIFETIME,
            "scope": join_scopes(granted),
            "email": user.email,
        }
        if resource is not None:
            claims["resource"] = resource
        id_jag = self.signer.sign(claims, typ=tokens.ID_JAG_TYP)
        return token_response(
            {
                "issued_token_type": ID_JAG_TOKEN_TYPE,
                "access_token": id_jag,
                "token_type": "N_A",
                "scope": join_scopes(granted),
                "expires_in": ID_JAG_LIFETIME,
            }
        )
