"""Small HTTP-shaped types shared by the fixtures, the client, and the ASGI adapter."""

from __future__ import annotations

import base64
import json
from dataclasses import dataclass, field
from typing import Any
from urllib.parse import quote_plus, unquote_plus


@dataclass
class HttpResult:
    status: int
    body: dict[str, Any] = field(default_factory=dict)
    headers: dict[str, str] = field(default_factory=dict)

    def json_bytes(self) -> bytes:
        return json.dumps(self.body).encode()


def oauth_error(status: int, error: str, description: str, **headers: str) -> HttpResult:
    """An RFC 6749 section 5.2 style error response."""
    return HttpResult(status, {"error": error, "error_description": description}, dict(headers))


def token_response(body: dict[str, Any]) -> HttpResult:
    # RFC 6749 section 5.1: token responses must not be cached.
    return HttpResult(200, body, {"cache-control": "no-store"})


def client_credentials_from(form: dict[str, str], authorization: str | None) -> tuple[str | None, str | None, str]:
    """Return (client_id, client_secret, method) from Basic auth or the form body.

    RFC 6749 section 2.3.1: with HTTP Basic, the client ID and secret are
    form-urlencoded before being joined and base64-encoded, so decode both.
    """
    basic = bool(authorization and authorization.lower().startswith("basic "))
    if basic + ("client_secret" in form) + ("client_assertion" in form) > 1:
        return None, None, "conflicting"
    if basic:
        assert authorization is not None
        try:
            decoded = base64.b64decode(authorization[6:].strip()).decode()
            raw_id, raw_secret = decoded.split(":", 1)
        except (ValueError, UnicodeDecodeError):
            return None, None, "invalid"
        return unquote_plus(raw_id), unquote_plus(raw_secret), "client_secret_basic"
    if "client_secret" in form:
        return form.get("client_id"), form["client_secret"], "client_secret_post"
    return form.get("client_id"), None, "none"


def basic_auth(client_id: str, client_secret: str) -> str:
    pair = f"{quote_plus(client_id)}:{quote_plus(client_secret)}"
    return "Basic " + base64.b64encode(pair.encode()).decode()


def scopes(value: str | None) -> list[str]:
    return value.split() if value else []


def join_scopes(values: list[str]) -> str:
    return " ".join(values)
