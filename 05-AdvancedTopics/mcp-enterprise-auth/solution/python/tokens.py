"""Teaching-only JWT helpers shared by the lab fixtures.

TEACHING FIXTURE, NOT PRODUCTION CRYPTO. Each fixture generates a throwaway
ES256 key pair in memory when it starts. Nothing is persisted, rotated, or
published as a JWKS. A real identity provider or authorization server manages
its keys, publishes them through `jwks_uri`, and rotates them.

The helpers use PyJWT and `cryptography`, which `mcp==2.3.0` already installs
(`pyjwt[crypto]`). Time checks use an injected clock so tests are
deterministic, which is why PyJWT's own `exp`/`iat`/`aud` checks are disabled
and done explicitly in the fixtures instead.
"""

from __future__ import annotations

import itertools
from dataclasses import dataclass, field
from typing import Any

import jwt
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import ec

ALGORITHM = "ES256"

# Media types carried in the JWT `typ` header (compared in lowercase).
ID_TOKEN_TYP = "jwt"
ID_JAG_TYP = "oauth-id-jag+jwt"
ACCESS_TOKEN_TYP = "at+jwt"
# RFC 10070 section 4: client authentication JWTs SHOULD carry this type, but
# servers are NOT RECOMMENDED to reject untyped ones, so `None` and the generic
# "jwt" stay acceptable.
CLIENT_ASSERTION_TYPS: tuple[str | None, ...] = (None, "jwt", "client-authentication+jwt")


class InvalidJwt(Exception):
    """The token isn't a well-formed, correctly signed JWT of the expected type."""


@dataclass
class FixedClock:
    """A deterministic clock. Tests move time forward with `advance`."""

    now: int = 1_800_000_000

    def __call__(self) -> int:
        return self.now

    def advance(self, seconds: int) -> None:
        self.now += seconds


@dataclass
class Signer:
    """An in-memory ES256 signing key for one issuer (throwaway, per process)."""

    issuer: str
    kid: str
    _key: ec.EllipticCurvePrivateKey = field(
        default_factory=lambda: ec.generate_private_key(ec.SECP256R1()), repr=False
    )
    _counter: itertools.count = field(default_factory=lambda: itertools.count(1), repr=False)

    @property
    def public_key(self) -> ec.EllipticCurvePublicKey:
        return self._key.public_key()

    def next_jti(self, prefix: str) -> str:
        """Deterministic token IDs keep the demo output stable."""
        return f"{prefix}-{next(self._counter)}"

    def sign(self, claims: dict[str, Any], *, typ: str) -> str:
        return jwt.encode(claims, self._key, algorithm=ALGORITHM, headers={"typ": typ, "kid": self.kid})

    def private_pem(self) -> str:
        """PEM export so the SDK's `SignedJWTParameters` can sign with the same throwaway key."""
        return self._key.private_bytes(
            serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8, serialization.NoEncryption()
        ).decode()


def unverified_header(token: str) -> dict[str, Any]:
    try:
        return jwt.get_unverified_header(token)
    except jwt.PyJWTError as error:
        raise InvalidJwt(f"not a JWT: {error}") from error


def unverified_claims(token: str) -> dict[str, Any]:
    """Read claims without checking the signature. Use only to pick a verification key."""
    try:
        return jwt.decode(token, options={"verify_signature": False})
    except jwt.PyJWTError as error:
        raise InvalidJwt(f"not a JWT: {error}") from error


def verify(
    token: str, public_key: ec.EllipticCurvePublicKey, *, typ: str | tuple[str | None, ...]
) -> dict[str, Any]:
    """Check `typ` and the signature, pinning the algorithm. Claims are checked by the caller.

    Pass a tuple to accept several `typ` values; include `None` to accept a token with no `typ`.
    """
    allowed = (typ,) if isinstance(typ, str) else typ
    header = unverified_header(token)
    raw_typ = header.get("typ")
    actual = raw_typ.lower() if isinstance(raw_typ, str) else None
    if actual not in allowed:
        raise InvalidJwt(f"typ is {raw_typ!r}, expected one of {allowed!r}")
    try:
        return jwt.decode(
            token,
            public_key,
            algorithms=[ALGORITHM],
            options={"verify_aud": False, "verify_exp": False, "verify_iat": False, "verify_nbf": False},
        )
    except jwt.PyJWTError as error:
        raise InvalidJwt(f"signature check failed: {error}") from error


def audience_is(claims: dict[str, Any], expected: str) -> bool:
    """True when `aud` is exactly `expected`, as a string or a one-element array.

    RFC 7519 section 2 compares StringOrURI values as case-sensitive strings
    with no normalization, so a trailing slash or a missing path segment is a
    different audience.
    """
    aud = claims.get("aud")
    if isinstance(aud, str):
        return aud == expected
    return isinstance(aud, list) and aud == [expected]


def is_current(claims: dict[str, Any], now: int, *, skew: int = 0) -> bool:
    exp, iat = claims.get("exp"), claims.get("iat")
    if not isinstance(exp, int) or not isinstance(iat, int):
        return False
    return iat <= now + skew and now < exp
