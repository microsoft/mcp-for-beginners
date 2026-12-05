"""Run every flow in the lab against the local fixtures and print what happened.

TEACHING FIXTURE. Nothing leaves this process: the "network" is the in-memory
`World` in world.py, and the printed summary never contains a token.

    python -W error demo.py                      # print a JSON summary
    python -W error demo.py --write-transcripts  # also rewrite ../../transcripts/*.md
"""

from __future__ import annotations

import argparse
import base64
import json
import re
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any
from urllib.parse import parse_qsl, unquote_plus, urlsplit

import tokens
from client import (
    AUTHORIZATION_CODE,
    CLIENT_CREDENTIALS,
    EMA_EXTENSION,
    JWT_BEARER,
    REFRESH_TOKEN,
    ClientRegistration,
    CredentialStore,
    EmaClient,
    RegistrationFailed,
    ServiceClient,
    UserDelegationClient,
    call_tool,
    parse_www_authenticate,
)
from wire import HttpResult
from world import (
    AGENT_CLIENT_ID,
    AGENT_CLIENT_SECRET,
    AS_ISSUER,
    CIMD_URL,
    DESKTOP_CLIENT_ID,
    IDP_ISSUER,
    IDP_METADATA_URL,
    INDEXER_CLIENT_ID,
    INDEXER_CLIENT_SECRET,
    LOOPBACK_REDIRECT_URI,
    NOTES,
    REDIRECT_URI,
    REPORT_BOT_CLIENT_ID,
    REPORTS,
    ROOT_DECOY_URL,
    SSO_CLIENT_ID,
    SSO_CLIENT_SECRET,
    TENANT2_ISSUER,
    LoggedExchange,
    World,
    build_world,
)

TRANSCRIPTS_DIR = Path(__file__).resolve().parents[2] / "transcripts"


# ----- Clients used by the demo and the tests -----


def pre_registered_store() -> CredentialStore:
    """The desktop app ships with a client ID that tenant 1 issued to it."""
    return CredentialStore((ClientRegistration(AS_ISSUER, DESKTOP_CLIENT_ID, "pre-registered"),))


def desktop(world: World, *, username: str = "alice", want_refresh: bool = False, **kwargs: Any) -> UserDelegationClient:
    kwargs.setdefault("redirect_uri", REDIRECT_URI)
    kwargs.setdefault("store", pre_registered_store())
    return UserDelegationClient(world, world.clock, username=username, want_refresh=want_refresh, **kwargs)


def ema_agent(world: World, username: str = "alice", **kwargs: Any) -> EmaClient:
    return EmaClient(
        world,
        world.clock,
        idp_issuer=IDP_ISSUER,
        sso_client_id=SSO_CLIENT_ID,
        sso_client_secret=SSO_CLIENT_SECRET,
        client_id=AGENT_CLIENT_ID,
        client_secret=AGENT_CLIENT_SECRET,
        # Fixture shortcut: the user already signed in to the agent with single sign-on.
        id_token=lambda: world.idp.sign_in(username, SSO_CLIENT_ID),
        **kwargs,
    )


def report_bot(world: World) -> ServiceClient:
    return ServiceClient(
        world, world.clock, client_id=REPORT_BOT_CLIENT_ID, expected_issuer=AS_ISSUER, signer=world.report_bot_key
    )


def indexer(world: World) -> ServiceClient:
    return ServiceClient(
        world, world.clock, client_id=INDEXER_CLIENT_ID, expected_issuer=AS_ISSUER, secret=INDEXER_CLIENT_SECRET
    )


def outcome(result: HttpResult) -> dict[str, Any]:
    """What a tool call achieved, without any token."""
    body = result.body
    if result.status == 200 and "result" in body:
        content = body["result"]["structuredContent"]
        return {
            "status": 200,
            "acting_for": content["acting_for"],
            "via_client": content["via_client"],
            "audience": content["audience"],
        }
    error = body.get("error")
    if isinstance(error, dict):
        error = error.get("message")
    if error is None:
        error = parse_www_authenticate(result.headers.get("www-authenticate")).get("error")
    return {"status": result.status, "error": error}


def token_responses(world: World) -> list[LoggedExchange]:
    endpoints = {a.token_endpoint for a in world.auth_servers.values()}
    return [e for e in world.log if e.path_url in endpoints and e.status == 200]


def idp_token_responses(world: World) -> list[LoggedExchange]:
    return [e for e in world.log if e.path_url == world.idp.token_endpoint and e.status == 200]


# ----- Scenarios -----


@dataclass
class Scenario:
    summary: dict[str, Any]
    world: World
    # Commentary for the transcript, keyed by the index of the exchange it precedes.
    notes: dict[int, str] = field(default_factory=dict)


def user_delegation() -> Scenario:
    world = build_world()
    app = desktop(world)
    first = app.call(NOTES, "list_my_notes")
    notes = {
        len(world.log): "The user now asks for `create_note`, which needs `notes:write`. "
        "The server answers 403 `insufficient_scope`, and the client authorizes again with "
        "the union of the scopes it asked for before and the challenged scope (SEP-2350)."
    }
    second = app.call(NOTES, "create_note")
    return Scenario(
        {
            "list_my_notes": outcome(first),
            "create_note": outcome(second),
            "steps": app.steps,
            "granted_scopes": app.grants[NOTES].scopes,
        },
        world,
        notes,
    )


def client_credentials() -> Scenario:
    world = build_world()
    notes = {0: "The nightly report bot authenticates with `private_key_jwt`: a short-lived JWT it signs itself."}
    bot = report_bot(world)
    summary: dict[str, Any] = {
        "reports_server_extensions": sorted(world.servers[REPORTS].discover_capabilities()["capabilities"]["extensions"]),
        "nightly_summary": outcome(bot.call(REPORTS, "nightly_summary")),
    }
    notes[len(world.log)] = (
        "The notes indexer authenticates with a client secret (HTTP Basic). It then tries a tool "
        "that acts for a user. Its token has the right scope, but no user, so the server refuses."
    )
    service = indexer(world)
    summary["index_stats"] = outcome(service.call(NOTES, "index_stats"))
    summary["list_my_notes"] = outcome(service.call(NOTES, "list_my_notes"))
    summary["refresh_tokens_issued"] = sum("refresh_token" in e.response_body for e in token_responses(world))
    return Scenario(summary, world, notes)


def enterprise_managed() -> Scenario:
    world = build_world()
    agent = ema_agent(world)
    result = agent.call(NOTES, "list_my_notes")
    exchange = idp_token_responses(world)[-1]
    id_jag = exchange.response_body["access_token"]
    access_token = token_responses(world)[-1].response_body["access_token"]
    notes = {
        len(world.log): "To prove the MCP server never accepts an ID-JAG, the agent presents the "
        "ID-JAG itself as a bearer token. The server expects an `at+jwt` access token from its "
        "authorization server, so it rejects the call."
    }
    direct = call_tool(world, NOTES, "list_my_notes", access_token=id_jag, extensions=(EMA_EXTENSION,))
    return Scenario(
        {
            "list_my_notes": outcome(result),
            "steps": agent.steps,
            "audiences": {
                "id_token": tokens.unverified_claims(exchange.form["subject_token"])["aud"],
                "id_jag": tokens.unverified_claims(id_jag)["aud"],
                "access_token": tokens.unverified_claims(access_token)["aud"],
            },
            "id_jag_presented_to_mcp_server": outcome(direct),
            "refresh_tokens_issued": sum("refresh_token" in e.response_body for e in token_responses(world)),
        },
        world,
        notes,
    )


def enterprise_policy() -> Scenario:
    """The IdP, not the agent, decides how far each user can go."""
    world = build_world()
    alice = ema_agent(world, "alice")
    bob = ema_agent(world, "bob")
    alice_result = alice.call(NOTES, "create_note")
    bob_result = bob.call(NOTES, "create_note")
    return Scenario(
        {
            "alice_create_note": outcome(alice_result),
            "alice_scopes": alice.grants[NOTES].scopes,
            "bob_create_note": outcome(bob_result),
            "bob_scopes": bob.grants[NOTES].scopes,
            "bob_steps": bob.steps,
        },
        world,
    )


def extension_not_advertised() -> Scenario:
    world = build_world(advertise_id_jag=False)
    fallback = desktop(world)
    agent = ema_agent(world, fallback=fallback)
    result = agent.call(NOTES, "list_my_notes")
    notes = {
        3: "The metadata lists no `jwt-bearer` grant and no ID-JAG grant profile. The agent "
        "doesn't contact the enterprise IdP. It hands over to its standard user-delegation flow."
    }
    return Scenario(
        {
            "list_my_notes": outcome(result),
            "steps": agent.steps,
            "fallback_steps": fallback.steps,
            "idp_requests": sum(urlsplit(e.url).hostname == "idp.example.com" for e in world.log),
        },
        world,
        notes,
    )


def pathful_discovery() -> Scenario:
    world = build_world(metadata_location="oidc-append", root_decoy=True)
    app = desktop(world)
    result = app.call(NOTES, "list_my_notes")
    tried = [e for e in world.log if e.url.startswith("https://auth.example.com/") and "/.well-known/" in e.url]
    return Scenario(
        {
            "metadata_requests": [{"url": e.url, "status": e.status} for e in tried],
            "root_decoy_requested": bool(world.requests_to(ROOT_DECOY_URL)),
            "issuer": app.grants[NOTES].discovery.issuer,
            "list_my_notes": outcome(result),
        },
        world,
    )


def refresh_declined() -> Scenario:
    world = build_world()  # issue_refresh_tokens=False is the default
    app = desktop(world, want_refresh=True)
    first = app.call(NOTES, "list_my_notes")
    notes = {
        len(world.log): "The access token lasts 600 seconds. The fixture clock moves forward "
        "600 seconds. The client holds no refresh token, so it authorizes again with exactly "
        "the scopes it requested the first time."
    }
    world.clock.advance(600)
    second = app.call(NOTES, "list_my_notes")
    authorize = world.auth_server.authorization_endpoint
    responses = token_responses(world)
    return Scenario(
        {
            "requested_scopes": [dict(parse_qsl(urlsplit(e.url).query))["scope"] for e in world.requests_to(authorize)],
            "granted_scopes": [e.response_body["scope"] for e in responses],
            "refresh_token_issued": any("refresh_token" in e.response_body for e in responses),
            "refresh_requests": sum((e.form or {}).get("grant_type") == REFRESH_TOKEN for e in world.log),
            "steps": app.steps,
            "list_my_notes": [outcome(first), outcome(second)],
        },
        world,
        notes,
    )


def client_registration() -> Scenario:
    world = build_world(with_tenant2=True)
    world.move_resource(NOTES, TENANT2_ISSUER)

    def loopback_client(**kwargs: Any) -> UserDelegationClient:
        return desktop(world, redirect_uri=LOOPBACK_REDIRECT_URI, **kwargs)

    notes = {
        0: "The notes server now uses tenant 2. Each client holds a client ID that tenant 1 issued, "
        "keyed by tenant 1's issuer, so none of them sends it to tenant 2. Client 1 has a Client ID "
        "Metadata Document (CIMD), which tenant 2 supports, so it never calls the registration endpoint."
    }
    cimd = loopback_client(cimd_url=CIMD_URL, allow_dcr=True)
    cimd_result = cimd.call(NOTES, "list_my_notes")
    notes[len(world.log)] = (
        "Client 2 has no CIMD, so it falls back to deprecated Dynamic Client Registration. It omits "
        "`application_type`, which OpenID Connect treats as `web`, and a web client can't use a "
        "loopback redirect URI."
    )
    legacy = loopback_client(allow_dcr=True, application_type=None)
    legacy_error = None
    try:
        legacy.call(NOTES, "list_my_notes")
    except RegistrationFailed as error:
        legacy_error = str(error)
    notes[len(world.log)] = "Client 3 sends `application_type` `native` for its loopback redirect URI."
    native = loopback_client(allow_dcr=True)
    native_result = native.call(NOTES, "list_my_notes")
    return Scenario(
        {
            "cimd": {
                "steps": cimd.steps,
                "client_id": cimd.grants[NOTES].client_id,
                "list_my_notes": outcome(cimd_result),
            },
            "dcr_without_application_type": legacy_error,
            "dcr_native": {"steps": native.steps, "list_my_notes": outcome(native_result)},
            "credentials_by_issuer": {r.issuer: f"{r.client_id} ({r.source})" for r in native.store.entries()},
            "registration_requests": len(world.requests_to(world.auth_servers[TENANT2_ISSUER].registration_endpoint)),
        },
        world,
        notes,
    )


def build_summary() -> dict[str, Any]:
    return {
        "user_delegation": user_delegation().summary,
        "client_credentials": client_credentials().summary,
        "enterprise_managed": enterprise_managed().summary,
        "enterprise_policy": enterprise_policy().summary,
        "extension_not_advertised": extension_not_advertised().summary,
        "pathful_discovery": pathful_discovery().summary,
        "refresh_declined": refresh_declined().summary,
        "client_registration": client_registration().summary,
    }


# ----- Transcripts -----

TRANSCRIPTS: dict[str, tuple[str, Callable[[], Scenario], str]] = {
    "01-user-delegation.md": (
        "User delegation: authorization code with PKCE",
        user_delegation,
        "Alice signs in to a desktop app, which calls the notes MCP server for her. The app uses the "
        "MCP core flow: protected resource metadata, authorization server metadata, an authorization "
        "code with PKCE, and a `resource` indicator in both the authorization and token requests.",
    ),
    "02-client-credentials.md": (
        "Service identity: OAuth client credentials extension",
        client_credentials,
        "Two background services call MCP servers as themselves, with no user, using the OAuth "
        "client credentials extension (`io.modelcontextprotocol/oauth-client-credentials`). Each "
        "access token's `sub` is the service's own `client_id`.",
    ),
    "03-enterprise-managed-authorization.md": (
        "Enterprise-managed authorization: ID-JAG exchange",
        enterprise_managed,
        "An AI agent acts for Alice without a browser redirect. The enterprise IdP exchanges Alice's "
        "ID token for an ID-JAG whose audience is the MCP authorization server. That server checks it "
        "and issues an access token whose audience is the MCP server. Three tokens, three audiences.",
    ),
    "04-extension-not-advertised.md": (
        "Fallback when the authorization server doesn't advertise ID-JAG",
        extension_not_advertised,
        "The agent supports Enterprise-Managed Authorization, but this authorization server doesn't "
        "advertise it. Extensions are opt-in, so the agent falls back to the core user-delegation "
        "flow instead of guessing.",
    ),
    "05-pathful-issuer-discovery.md": (
        "Pathful issuer discovery order",
        pathful_discovery,
        "The authorization server's issuer is `https://auth.example.com/tenant1`, and it publishes "
        "metadata only at the third SEP-2351 location. A decoy at the host root names a different "
        "issuer. The client tries the locations in the required order and never fetches the decoy.",
    ),
    "06-refresh-token-declined.md": (
        "Authorization server declines to issue a refresh token",
        refresh_declined,
        "The authorization server lists `offline_access` and the `refresh_token` grant, so the client "
        "asks for `offline_access`. The server quietly grants only `notes:read` and returns no refresh "
        "token. When the access token expires, the client authorizes again with the same scopes.",
    ),
    "07-client-registration.md": (
        "Client registration after the MCP server moves",
        client_registration,
        "The notes MCP server moves to a second tenant. Three desktop clients each find a client ID "
        "for the new issuer in the order MCP recommends: pre-registered, then CIMD, then deprecated "
        "Dynamic Client Registration with the right `application_type`.",
    ),
}

_JWT = re.compile(r"eyJ[A-Za-z0-9_-]+\.eyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+")
_JWT_KINDS = {
    "at+jwt": "access_token",
    "oauth-id-jag+jwt": "id_jag",
    "client-authentication+jwt": "client_assertion",
    "jwt": "id_token",
}
_REASONS = {200: "OK", 201: "Created", 302: "Found", 400: "Bad Request", 401: "Unauthorized", 403: "Forbidden", 404: "Not Found"}
_HEADER_NAMES = {
    "www-authenticate": "WWW-Authenticate",
    "x-fixture-user": "X-Fixture-User",
    "mcp-protocol-version": "MCP-Protocol-Version",
}
_PREAMBLE = """\
This transcript was generated by `solution/python/demo.py --write-transcripts`
from the local teaching fixtures. Don't edit it by hand: a test regenerates it
and compares.

- Line breaks in request targets and form bodies are for display only. Values
  are shown decoded; on the wire they're percent-encoded.
- `{{name_n}}` placeholders replace JWTs and random values. The decoded tokens
  are listed at the end.
- `{{basic:client_id}}` stands for the Base64-encoded `client_id:client_secret`
  pair in an HTTP Basic `Authorization` header.
- `X-Fixture-User` stands in for the user's browser session at the fixture
  authorization server."""


def _header_name(name: str) -> str:
    return _HEADER_NAMES.get(name, "-".join(part.capitalize() for part in name.split("-")))


def _describe(world: World, entry: LoggedExchange) -> str:
    url, form = entry.path_url, entry.form or {}
    if url in world.servers and entry.method == "POST":
        name = (entry.json_body or {}).get("params", {}).get("name")
        bearer = entry.headers.get("authorization", "")[len("Bearer ") :]
        if not bearer:
            return f"Call `{name}` without a token"
        if tokens.unverified_header(bearer).get("typ") == tokens.ID_JAG_TYP:
            return f"Call `{name}` with the ID-JAG as a bearer token"
        return f"Call `{name}` with an access token"
    if any(url == s.metadata_url for s in world.servers.values()):
        return "Fetch protected resource metadata (RFC 9728)"
    if url == IDP_METADATA_URL or (url.startswith(IDP_ISSUER) and "/.well-known/" in url):
        return "Look for the enterprise IdP's metadata"
    if url == CIMD_URL:
        return "The authorization server fetches the Client ID Metadata Document"
    if "/.well-known/" in url:
        return "Look for authorization server metadata (SEP-2351 order)"
    if url == world.idp.token_endpoint:
        return "Exchange the ID token for an ID-JAG at the enterprise IdP (RFC 8693)"
    for auth_server in world.auth_servers.values():
        if url == auth_server.authorization_endpoint:
            return "Authorization request (the user signs in and consents)"
        if url == auth_server.registration_endpoint:
            return "Dynamic Client Registration (deprecated)"
        if url == auth_server.token_endpoint:
            return {
                AUTHORIZATION_CODE: "Redeem the authorization code",
                REFRESH_TOKEN: "Refresh the access token",
                CLIENT_CREDENTIALS: "Request a token as the service itself",
                JWT_BEARER: "Redeem the ID-JAG at the MCP authorization server (RFC 7523)",
            }.get(form.get("grant_type", ""), "Token request")
    return f"{entry.method} {url}"


def _target(url: str) -> str:
    parts = urlsplit(url)
    params = parse_qsl(parts.query)
    if not params:
        return parts.path
    lines = [f"{parts.path}?{params[0][0]}={params[0][1]}"]
    lines += [f"    &{k}={v}" for k, v in params[1:]]
    return "\n".join(lines)


def _decoded_location(value: str) -> str:
    base, _, query = value.partition("?")
    return f"{base}?{unquote_plus(query)}" if query else base


def _render_exchange(number: int, world: World, entry: LoggedExchange) -> str:
    parts = urlsplit(entry.url)
    request = [f"{entry.method} {_target(entry.url)} HTTP/1.1", f"Host: {parts.netloc}"]
    body = ""
    if entry.form is not None:
        request.append("Content-Type: application/x-www-form-urlencoded")
        body = "\n&".join(f"{k}={v}" for k, v in entry.form.items())
    elif entry.json_body is not None:
        request.append("Content-Type: application/json")
        body = json.dumps(entry.json_body, indent=2)
    request += [f"{_header_name(k)}: {v}" for k, v in entry.headers.items() if k not in ("host", "content-type")]
    if body:
        request += ["", body]

    response = [f"HTTP/1.1 {entry.status} {_REASONS.get(entry.status, '')}".rstrip()]
    if entry.response_body:
        response.append("Content-Type: application/json")
    for key, value in entry.response_headers.items():
        response.append(f"{_header_name(key)}: {_decoded_location(value) if key == 'location' else value}")
    if entry.response_body:
        response += ["", json.dumps(entry.response_body, indent=2)]

    return "\n".join(
        [
            f"## {number}. {_describe(world, entry)}",
            "",
            "```http",
            *request,
            "```",
            "",
            "```http",
            *response,
            "```",
        ]
    )


def _secrets(world: World) -> dict[str, str]:
    """Raw random or secret values in the log, mapped to a placeholder kind."""
    found: dict[str, str] = {}
    for entry in world.log:
        if entry.method == "GET":
            query = dict(parse_qsl(urlsplit(entry.url).query))
            for name in ("state", "code_challenge"):
                if name in query:
                    found[query[name]] = name
        if entry.form and "code_verifier" in entry.form:
            found[entry.form["code_verifier"]] = "code_verifier"
        authorization = entry.headers.get("authorization", "")
        if authorization.startswith("Basic "):
            encoded = authorization[len("Basic ") :]
            client_id = unquote_plus(base64.b64decode(encoded).decode().split(":", 1)[0])
            found[encoded] = f"basic:{client_id}"
    return found


def _redact(text: str, world: World) -> tuple[str, list[tuple[str, str]]]:
    kinds = _secrets(world)
    for token in _JWT.findall(text):
        typ = str(tokens.unverified_header(token).get("typ", "")).lower()
        kinds[token] = _JWT_KINDS.get(typ, "jwt")
    counters: dict[str, int] = {}
    names: dict[str, str] = {}
    jwts: list[tuple[str, str]] = []
    for raw in sorted((r for r in kinds if r in text), key=text.find):
        kind = kinds[raw]
        if kind.startswith("basic:"):
            names[raw] = "{{" + kind + "}}"
            continue
        counters[kind] = counters.get(kind, 0) + 1
        names[raw] = "{{" + f"{kind}_{counters[kind]}" + "}}"
        if _JWT.fullmatch(raw):
            jwts.append((names[raw], raw))
    for raw in sorted(names, key=len, reverse=True):
        text = text.replace(raw, names[raw])
    return text, jwts


def _render_tokens(jwts: list[tuple[str, str]]) -> str:
    if not jwts:
        return ""
    lines = [
        "## Decoded tokens",
        "",
        "Every token is signed with a throwaway key generated when the fixture starts.",
        "",
        "| Token | `typ` | `iss` | `sub` | `aud` |",
        "| --- | --- | --- | --- | --- |",
    ]
    for name, raw in jwts:
        header, claims = tokens.unverified_header(raw), tokens.unverified_claims(raw)
        lines.append(f"| `{name}` | `{header.get('typ')}` | `{claims.get('iss')}` | `{claims.get('sub')}` | `{claims.get('aud')}` |")
    for name, raw in jwts:
        lines += [
            "",
            f"### `{name}`",
            "",
            f"Header: `{json.dumps(tokens.unverified_header(raw), sort_keys=True)}`",
            "",
            "```json",
            json.dumps(tokens.unverified_claims(raw), indent=2),
            "```",
        ]
    return "\n".join(lines)


def render_transcript(title: str, scenario: Scenario, intro: str) -> str:
    world = scenario.world
    blocks = []
    for index, entry in enumerate(world.log):
        if index in scenario.notes:
            blocks.append(_wrap(scenario.notes[index]))
        blocks.append(_render_exchange(index + 1, world, entry))
    body, jwts = _redact("\n\n".join(blocks), world)
    header = "\n\n".join(
        [
            f"# {title}",
            "> This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).",
            _wrap(intro),
            _PREAMBLE,
            "Return to the [lesson](../README.md).",
        ]
    )
    parts = [header, body]
    decoded = _render_tokens(jwts)
    if decoded:
        parts.append(decoded)
    return "\n\n".join(parts) + "\n"


def _wrap(text: str, width: int = 80) -> str:
    lines: list[str] = []
    current = ""
    for word in text.split():
        if current and len(current) + 1 + len(word) > width:
            lines.append(current)
            current = word
        else:
            current = f"{current} {word}" if current else word
    lines.append(current)
    return "\n".join(lines)


def build_transcripts() -> dict[str, str]:
    return {name: render_transcript(title, run(), intro) for name, (title, run, intro) in TRANSCRIPTS.items()}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--write-transcripts", action="store_true", help="rewrite the committed transcripts")
    args = parser.parse_args()
    print(json.dumps(build_summary(), indent=2))
    if args.write_transcripts:
        TRANSCRIPTS_DIR.mkdir(exist_ok=True)
        for name, text in build_transcripts().items():
            (TRANSCRIPTS_DIR / name).write_text(text, encoding="utf-8", newline="\n")
            print(f"wrote {TRANSCRIPTS_DIR / name}")


if __name__ == "__main__":
    main()
