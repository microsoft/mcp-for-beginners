"""A local stand-in for an OAuth authorization server.

The signing key below is public on purpose. It protects nothing outside this
lab's loopback listeners, so never reuse it or this module in production.
"""

from __future__ import annotations

import secrets
import time
from collections.abc import Callable, Iterable
from dataclasses import dataclass, field

import jwt
from mcp.shared.auth import OAuthMetadata
from pydantic import AnyHttpUrl

ISSUER = "http://127.0.0.1/lab-issuer"
# Public teaching key, valid only for this lab's loopback listeners.
SIGNING_KEY = "mcp-for-beginners-gateway-policy-lab-public-teaching-key"
ALGORITHM = "HS256"
# A broader scope implies narrower ones. Servers must account for hierarchies.
IMPLIED_SCOPES: dict[str, frozenset[str]] = {"slots:admin": frozenset({"slots:book"})}


class TokenError(Exception):
    """A token failed validation. The message is safe to return to the caller."""


@dataclass(frozen=True)
class Principal:
    """The verified identity and permissions carried by an access token."""

    subject: str
    issuer: str
    audience: str
    scopes: frozenset[str]
    expires_at: int


def mint(
    subject: str,
    scopes: Iterable[str],
    *,
    audience: str,
    issuer: str = ISSUER,
    lifetime: int = 300,
    key: str = SIGNING_KEY,
) -> str:
    """Return a signed access token. Tests use the keyword overrides to forge bad tokens."""
    now = int(time.time())
    claims = {
        "iss": issuer,
        "sub": subject,
        "aud": audience,
        "iat": now,
        "exp": now + lifetime,
        "scope": " ".join(scopes),
    }
    return jwt.encode(claims, key, algorithm=ALGORITHM)


def verify(token: str, *, audience: str) -> Principal:
    """Check signature, issuer, audience, and expiry. Scopes are checked separately."""
    try:
        claims = jwt.decode(
            token,
            SIGNING_KEY,
            algorithms=[ALGORITHM],
            audience=audience,
            issuer=ISSUER,
            options={"require": ["iss", "sub", "aud", "iat", "exp"]},
        )
    except jwt.ExpiredSignatureError:
        raise TokenError("The access token has expired") from None
    except jwt.InvalidIssuerError:
        raise TokenError("The access token comes from an untrusted issuer") from None
    except jwt.InvalidAudienceError:
        raise TokenError("The access token was issued for a different resource") from None
    except jwt.PyJWTError:
        raise TokenError("The access token is malformed or its signature is invalid") from None
    return Principal(
        subject=claims["sub"],
        issuer=claims["iss"],
        audience=claims["aud"],
        scopes=frozenset(str(claims.get("scope", "")).split()),
        expires_at=claims["exp"],
    )


def missing_scopes(granted: Iterable[str], required: Iterable[str]) -> list[str]:
    """Return the required scopes that `granted` doesn't satisfy, honoring IMPLIED_SCOPES."""
    effective = set(granted)
    for scope in list(effective):
        effective |= IMPLIED_SCOPES.get(scope, frozenset())
    return [scope for scope in required if scope not in effective]


@dataclass(frozen=True)
class AuthorizationResponse:
    """What the redirect back to the client carries: a code or an error, plus the RFC 9207 `iss`."""

    code: str | None
    iss: str | None
    error: str | None = None


@dataclass
class FakeAuthorizationServer:
    """An in-process authorization server: consent screen, authorization code, and token endpoint.

    It skips the browser redirect, PKCE, and discovery so the lab can focus on scopes.
    `response_issuer` lets tests simulate a mix-up attack or a missing RFC 9207 `iss`.
    """

    subject: str = "alice"
    consent: Callable[[list[str]], bool] = lambda scopes: True
    grantable: frozenset[str] | None = None
    response_issuer: str | None = ISSUER
    consent_prompts: list[list[str]] = field(default_factory=list)
    token_requests: list[tuple[list[str], str]] = field(default_factory=list)
    _codes: dict[str, tuple[list[str], str]] = field(default_factory=dict)

    @property
    def metadata(self) -> OAuthMetadata:
        return OAuthMetadata(
            issuer=AnyHttpUrl(ISSUER),
            authorization_endpoint=AnyHttpUrl(f"{ISSUER}/authorize"),
            token_endpoint=AnyHttpUrl(f"{ISSUER}/token"),
            response_types_supported=["code"],
            authorization_response_iss_parameter_supported=True,
        )

    def authorize(self, scopes: Iterable[str], *, resource: str) -> AuthorizationResponse:
        """Show the consent screen for `scopes` and return the redirect parameters."""
        requested = list(scopes)
        self.consent_prompts.append(requested)
        if not self.consent(requested):
            return AuthorizationResponse(code=None, iss=self.response_issuer, error="access_denied")
        code = secrets.token_urlsafe(16)
        self._codes[code] = (requested, resource)
        return AuthorizationResponse(code=code, iss=self.response_issuer)

    def exchange(self, code: str, *, resource: str) -> str:
        """Redeem a single-use code. The RFC 8707 `resource` must match the authorization request."""
        requested, authorized_resource = self._codes.pop(code)
        if resource != authorized_resource:
            raise TokenError("The resource doesn't match the authorization request")
        self.token_requests.append((requested, resource))
        granted = [s for s in requested if self.grantable is None or s in self.grantable]
        return mint(self.subject, granted, audience=resource)
