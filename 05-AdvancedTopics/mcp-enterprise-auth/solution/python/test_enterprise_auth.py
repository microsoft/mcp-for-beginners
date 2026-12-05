"""Tests for the "Who issued this token, and for whom?" lab.

TEACHING FIXTURES. Everything runs in process against the local IdP, MCP
authorization servers, and MCP servers in world.py. No socket is opened.

Every test ends by auditing the world's request log with `audit_no_broadening`.
The audit re-verifies each token that was issued or accepted and checks it
against ceilings that come from configuration, not from the fixture code under
test, so a test can't pass while some flow quietly widened access.

Run from this directory:

    python -W error -m pytest -q
"""

from __future__ import annotations

import asyncio
import json
import re
import socket
import unittest
from pathlib import Path
from typing import Any
from unittest import mock
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

import httpx2
from mcp.client.auth import OAuthFlowError
from mcp.client.auth.extensions.client_credentials import (
    ClientCredentialsOAuthProvider,
    PrivateKeyJWTOAuthProvider,
    SignedJWTParameters,
)
from mcp.client.auth.extensions.identity_assertion import IdentityAssertionOAuthProvider
from mcp.client.auth.utils import (
    build_oauth_authorization_server_metadata_discovery_urls,
    validate_authorization_response_iss,
)
from mcp.server.auth.provider import AccessToken
from mcp.shared.auth import OAuthMetadata

import demo
import tokens
import world as world_module
from asgi import WorldAsgiApp
from authorization_server import ACCESS_TOKEN_LIFETIME, McpAuthorizationServer, RegisteredClient
from client import (
    AUTHORIZATION_CODE,
    CC_EXTENSION,
    CLIENT_ASSERTION_TYPE,
    CLIENT_CREDENTIALS,
    CLIENT_INFO_META,
    EMA_EXTENSION,
    ID_JAG_TOKEN_TYPE,
    ID_TOKEN_TYPE,
    JWT_BEARER,
    OFFLINE_ACCESS,
    REFRESH_TOKEN,
    TOKEN_EXCHANGE,
    AuthorizationFailed,
    AuthorizationServerChanged,
    ClientRegistration,
    CredentialStore,
    ExtensionUnavailable,
    MixUpDetected,
    RegistrationFailed,
    RegistrationUnavailable,
    ServiceClient,
    UserDelegationClient,
    application_type_for,
    call_tool,
    check_authorization_response,
    resolve_registration,
    s256,
    tool_call_request,
)
from discovery import (
    DiscoveryError,
    IssuerMismatch,
    authorization_server_metadata_urls,
    discover_authorization_server,
)
from resource_server import FixtureTokenVerifier
from tokens import InvalidJwt, Signer
from wire import HttpResult, basic_auth, scopes
from world import (
    AGENT_CLIENT_ID,
    AGENT_CLIENT_SECRET,
    AS_ISSUER,
    AS_METADATA_LOCATIONS,
    CIMD_URL,
    DESKTOP_CLIENT_ID,
    GROUP_SCOPES,
    IDP_ISSUER,
    INDEXER_CLIENT_ID,
    INDEXER_CLIENT_SECRET,
    LOCAL_HOSTS,
    LOOPBACK_REDIRECT_URI,
    NOTES,
    REDIRECT_URI,
    REPORT_BOT_CLIENT_ID,
    REPORTS,
    RESOURCE_SCOPES,
    ROOT_DECOY_URL,
    SERVICE_ALLOWANCES,
    SSO_CLIENT_ID,
    SSO_CLIENT_SECRET,
    TENANT2_ISSUER,
    LiveClock,
    OfflineViolation,
    World,
    build_world,
    mint_id_jag,
)

HERE = Path(__file__).resolve().parent
LESSON_DIR = HERE.parents[1]
LESSON_README = LESSON_DIR / "README.md"
SOLUTION_README = HERE / "README.md"
TARGET_LINE = (
    "> This lesson targets [MCP specification 2026-07-28]"
    "(https://modelcontextprotocol.io/specification/2026-07-28)."
)
SCENARIOS = {
    "user_delegation": demo.user_delegation,
    "client_credentials": demo.client_credentials,
    "enterprise_managed": demo.enterprise_managed,
    "enterprise_policy": demo.enterprise_policy,
    "extension_not_advertised": demo.extension_not_advertised,
    "pathful_discovery": demo.pathful_discovery,
    "refresh_declined": demo.refresh_declined,
    "client_registration": demo.client_registration,
}


# ----- The no-broadening audit -----


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(f"access broadened: {message}")


def _verified(token: str, key: Any, typ: str, what: str) -> dict[str, Any]:
    try:
        return tokens.verify(token, key, typ=typ)
    except InvalidJwt as error:
        raise AssertionError(f"access broadened: {what} isn't a valid {typ} token ({error})") from None


def _user_scopes(world: World, subject: str) -> set[str]:
    user = next(u for u in world.users.values() if u.sub == subject)
    return set().union(*(GROUP_SCOPES.get(g, frozenset()) for g in user.groups))


def audit_no_broadening(world: World) -> int:
    """Walk the request log and fail if any success response widened access.

    Returns how many successful exchanges were audited. The ceilings are
    RESOURCE_SCOPES, SERVICE_ALLOWANCES, and GROUP_SCOPES from configuration,
    plus what the user or client actually asked for earlier in the same log.
    """
    audited = 0
    codes: dict[str, tuple[set[str], str, str]] = {}
    refresh_ceilings: dict[str, tuple[set[str], str, str]] = {}
    by_authorize = {a.authorization_endpoint: a for a in world.auth_servers.values()}
    by_token = {a.token_endpoint: a for a in world.auth_servers.values()}

    for entry in world.log:
        if entry.method == "GET" and entry.path_url in by_authorize and entry.status == 302:
            params = dict(parse_qsl(urlsplit(entry.url).query))
            response = dict(parse_qsl(urlsplit(entry.response_headers["location"]).query))
            if "code" not in response:
                continue
            requested = set(scopes(params.get("scope")))
            resource = params.get("resource", "")
            _require(resource in RESOURCE_SCOPES, f"authorization code issued for unknown resource {resource!r}")
            _require(
                requested <= RESOURCE_SCOPES[resource] | {OFFLINE_ACCESS},
                f"authorization code covers scopes {requested} beyond {resource}",
            )
            codes[response["code"]] = (requested - {OFFLINE_ACCESS}, resource, params.get("client_id", ""))
            audited += 1

        elif entry.method == "POST" and entry.path_url in by_token and entry.status == 200:
            auth_server = by_token[entry.path_url]
            body, form = entry.response_body, entry.form or {}
            claims = _verified(body["access_token"], auth_server.signer.public_key, tokens.ACCESS_TOKEN_TYP, "AS token")
            granted = set(scopes(claims.get("scope")))
            audience = claims.get("aud")
            _require(claims.get("iss") == auth_server.issuer, "access token names another issuer")
            _require(scopes(body.get("scope")) == scopes(claims.get("scope")), "response scope differs from token scope")
            _require(isinstance(audience, str) and audience in RESOURCE_SCOPES, f"audience {audience!r} isn't one resource")
            _require(granted <= RESOURCE_SCOPES[audience], f"{granted} exceeds what {audience} defines")
            _require(claims["exp"] - claims["iat"] <= ACCESS_TOKEN_LIFETIME, "access token lifetime grew")
            grant_type = form.get("grant_type")
            ceiling: tuple[set[str], str, str] | None = None
            if grant_type == AUTHORIZATION_CODE:
                _require(form.get("code") in codes, "token issued for a code this log never saw")
                requested, resource, client_id = codes.pop(form["code"])
                _require(audience == resource == form.get("resource"), "code redeemed for a different resource")
                _require(granted <= requested, f"granted {granted} but the user approved {requested}")
                _require(claims["client_id"] == client_id, "code redeemed by a different client")
                _require(claims["sub"] != claims["client_id"], "user-delegated token has no user")
                ceiling = (granted, audience, claims["sub"])
            elif grant_type == REFRESH_TOKEN:
                _require(form.get("refresh_token") in refresh_ceilings, "refresh token this log never saw issued")
                ceiling = refresh_ceilings.pop(form["refresh_token"])
                _require(granted <= ceiling[0], f"refresh widened {ceiling[0]} to {granted}")
                _require(audience == ceiling[1], "refresh moved the token to another resource")
                _require(claims["sub"] == ceiling[2], "refresh changed the user")
            elif grant_type == CLIENT_CREDENTIALS:
                allowance = SERVICE_ALLOWANCES.get(claims["client_id"], {}).get(audience, frozenset())
                _require(claims["sub"] == claims["client_id"], "service token carries a user subject")
                _require(granted <= allowance, f"service got {granted}, allowance is {set(allowance)}")
                _require("refresh_token" not in body, "client credentials grant returned a refresh token")
            elif grant_type == JWT_BEARER:
                jag = _verified(form.get("assertion", ""), world.idp.signer.public_key, tokens.ID_JAG_TYP, "assertion")
                _require(tokens.audience_is(jag, auth_server.issuer), "ID-JAG audience isn't this AS")
                _require(jag.get("resource") == audience, "access token audience isn't the ID-JAG resource")
                _require(granted <= set(scopes(jag.get("scope"))), "access token exceeds the ID-JAG scope")
                _require(claims["sub"] == jag["sub"], "access token names another user than the ID-JAG")
                _require(claims["client_id"] == jag.get("client_id"), "access token issued to another client")
                _require("refresh_token" not in body, "ID-JAG grant returned a refresh token")
            else:
                _require(False, f"unexpected grant type {grant_type!r} succeeded")
            if "refresh_token" in body:
                _require(auth_server.issue_refresh_tokens, "AS configured to decline refresh tokens issued one")
                _require(ceiling is not None, "refresh token issued without a user grant")
                refresh_ceilings[body["refresh_token"]] = ceiling
            audited += 1

        elif entry.method == "POST" and entry.path_url == world.idp.token_endpoint and entry.status == 200:
            body, form = entry.response_body, entry.form or {}
            _require(body.get("issued_token_type") == ID_JAG_TOKEN_TYPE, "IdP issued something other than an ID-JAG")
            jag = _verified(body["access_token"], world.idp.signer.public_key, tokens.ID_JAG_TYP, "IdP token")
            id_token = _verified(form.get("subject_token", ""), world.idp.signer.public_key, tokens.ID_TOKEN_TYP, "subject")
            _require(jag["aud"] == form.get("audience") and jag["aud"] in world.auth_servers, "ID-JAG audience isn't an AS")
            if "resource" in form:
                _require(jag.get("resource") == form["resource"], "ID-JAG names another resource than requested")
            jag_scopes = set(scopes(jag.get("scope")))
            _require(jag_scopes <= _user_scopes(world, jag["sub"]), "ID-JAG exceeds the user's group policy")
            if form.get("scope"):
                _require(jag_scopes <= set(scopes(form["scope"])), "ID-JAG has scopes the client didn't request")
            _require(id_token["sub"] == jag["sub"], "ID-JAG names another user than the ID token")
            audited += 1

        elif entry.method == "POST" and entry.path_url in world.servers and entry.status == 200:
            if "result" not in entry.response_body:
                continue
            server = world.servers[entry.path_url]
            bearer = entry.headers.get("authorization", "")[len("Bearer ") :]
            try:
                issuer = tokens.unverified_claims(bearer).get("iss")
            except InvalidJwt:
                issuer = None
            _require(issuer in world.auth_servers, "a tool ran with a token from an unknown issuer")
            claims = _verified(bearer, world.auth_servers[issuer].signer.public_key, tokens.ACCESS_TOKEN_TYP, "bearer")
            _require(tokens.audience_is(claims, server.resource), "a tool ran with a token for another resource")
            tool = server.tools[entry.json_body["params"]["name"]]
            _require(tool.scope in scopes(claims.get("scope")), f"{tool.name} ran without {tool.scope}")
            is_service = claims["sub"] == claims.get("client_id")
            _require(not (tool.acts_for_user and is_service), f"{tool.name} acted for a user with a service token")
            content = entry.response_body["result"]["structuredContent"]
            _require(content["via_client"] == claims.get("client_id"), "result names another client")
            _require(content["acting_for"] == (None if is_service else claims["sub"]), "result names another user")
            audited += 1
    return audited


def successes(world: World) -> list[Any]:
    """Every 200 that issued a token or ran a tool."""
    endpoints = {a.token_endpoint for a in world.auth_servers.values()} | {world.idp.token_endpoint}
    return [
        e
        for e in world.log
        if e.status == 200
        and e.method == "POST"
        and (e.path_url in endpoints or (e.path_url in world.servers and "result" in e.response_body))
    ]


# ----- Shared helpers -----


def claims_of(token: str) -> dict[str, Any]:
    return tokens.unverified_claims(token)


def location_params(result: HttpResult) -> dict[str, str]:
    return dict(parse_qsl(urlsplit(result.headers["location"]).query))


def authorize(
    world: World,
    *,
    verifier: str = "v" * 43,
    user: str = "alice",
    **overrides: str | None,
) -> HttpResult:
    """Send one authorization request for the desktop client, as the fixture user."""
    query: dict[str, str | None] = {
        "response_type": "code",
        "client_id": DESKTOP_CLIENT_ID,
        "redirect_uri": REDIRECT_URI,
        "scope": "notes:read",
        "state": "s1",
        "code_challenge": s256(verifier),
        "code_challenge_method": "S256",
        "resource": NOTES,
    }
    query.update(overrides)
    sent = {k: v for k, v in query.items() if v is not None}
    return world.get(f"{world.auth_server.authorization_endpoint}?{urlencode(sent)}", {"X-Fixture-User": user})


def redeem_code(world: World, code: str, *, verifier: str = "v" * 43, **overrides: str) -> HttpResult:
    form = {
        "grant_type": AUTHORIZATION_CODE,
        "code": code,
        "redirect_uri": REDIRECT_URI,
        "code_verifier": verifier,
        "client_id": DESKTOP_CLIENT_ID,
        "resource": NOTES,
    }
    form.update(overrides)
    return world.post_form(world.auth_server.token_endpoint, form)


def jwt_bearer(world: World, assertion: str, **form: str) -> HttpResult:
    body = {"grant_type": JWT_BEARER, "assertion": assertion, "resource": NOTES}
    body.update(form)
    return world.post_form(
        world.auth_server.token_endpoint, body, {"Authorization": basic_auth(AGENT_CLIENT_ID, AGENT_CLIENT_SECRET)}
    )


def idp_exchange(world: World, username: str = "alice", **overrides: str | None) -> HttpResult:
    form: dict[str, str | None] = {
        "grant_type": TOKEN_EXCHANGE,
        "requested_token_type": ID_JAG_TOKEN_TYPE,
        "audience": AS_ISSUER,
        "resource": NOTES,
        "scope": "notes:read",
        "subject_token": world.idp.sign_in(username, SSO_CLIENT_ID),
        "subject_token_type": ID_TOKEN_TYPE,
    }
    form.update(overrides)
    sent = {k: v for k, v in form.items() if v is not None}
    return world.post_form(
        world.idp.token_endpoint, sent, {"Authorization": basic_auth(SSO_CLIENT_ID, SSO_CLIENT_SECRET)}
    )


def client_assertion(world: World, **overrides: Any) -> str:
    now = world.clock()
    claims = {
        "iss": REPORT_BOT_CLIENT_ID,
        "sub": REPORT_BOT_CLIENT_ID,
        "aud": AS_ISSUER,
        "iat": now,
        "exp": now + 120,
        "jti": world.report_bot_key.next_jti("test-ca"),
    }
    typ = overrides.pop("typ", "client-authentication+jwt")
    claims.update(overrides)
    return world.report_bot_key.sign(claims, typ=typ)


def report_bot_token(world: World, assertion: str, **form: str) -> HttpResult:
    body = {
        "grant_type": CLIENT_CREDENTIALS,
        "resource": REPORTS,
        "client_assertion_type": CLIENT_ASSERTION_TYPE,
        "client_assertion": assertion,
    }
    body.update(form)
    return world.post_form(world.auth_server.token_endpoint, body)


def section(text: str, heading: str) -> str:
    """The Markdown between a heading that contains `heading` and the next heading of the same or higher level."""
    lines = text.splitlines()
    for index, line in enumerate(lines):
        match = re.match(r"(#+) ", line)
        if match and heading in line:
            level = len(match.group(1))
            body = []
            for following in lines[index + 1 :]:
                next_match = re.match(r"(#+) ", following)
                if next_match and len(next_match.group(1)) <= level:
                    break
                body.append(following)
            return "\n".join(body)
    raise AssertionError(f"no heading containing {heading!r}")


def mermaid_blocks(text: str) -> list[str]:
    return re.findall(r"```mermaid\n(.*?)```", text, flags=re.S)


def diagram_nodes(block: str) -> dict[str, dict[str, str]]:
    """Parse labels written as `name<br/>key: value<br/>key: value`."""
    nodes = {}
    for label in re.findall(r'\["([^"]+)"\]', block):
        name, *fields = label.split("<br/>")
        nodes[name] = dict(field.split(": ", 1) for field in fields if ": " in field)
    return nodes


def markdown_table(text: str) -> dict[str, list[str]]:
    rows = {}
    for line in text.splitlines():
        if not line.startswith("|") or set(line) <= set("|- "):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        rows[cells[0]] = cells[1:]
    return rows


def is_subset(expected: Any, actual: Any) -> bool:
    if isinstance(expected, dict):
        return isinstance(actual, dict) and all(k in actual and is_subset(v, actual[k]) for k, v in expected.items())
    if isinstance(expected, list):
        return (
            isinstance(actual, list)
            and len(expected) == len(actual)
            and all(is_subset(e, a) for e, a in zip(expected, actual, strict=True))
        )
    return expected == actual


class MemoryStorage:
    """In-memory `mcp.client.auth.TokenStorage` for the SDK providers."""

    def __init__(self) -> None:
        self.tokens = None
        self.client_info = None

    async def get_tokens(self):
        return self.tokens

    async def set_tokens(self, tokens) -> None:
        self.tokens = tokens

    async def get_client_info(self):
        return self.client_info

    async def set_client_info(self, client_info) -> None:
        self.client_info = client_info


def sdk_call(world: World, provider: Any, resource: str, tool: str) -> tuple[int, dict[str, Any]]:
    """Call one tool through httpx2 with an SDK auth provider, in process (no socket)."""

    async def run() -> tuple[int, dict[str, Any]]:
        headers, body = tool_call_request(tool)
        transport = httpx2.ASGITransport(app=WorldAsgiApp(world))
        async with httpx2.AsyncClient(transport=transport, auth=provider) as http:
            response = await http.post(resource, json=body, headers=headers)
        return response.status_code, response.json()

    return asyncio.run(run())


class TamperingProxy:
    """Stands between the client and the world and rewrites authorization responses (a mix-up attacker)."""

    def __init__(self, world: World, rewrite: Any) -> None:
        self.world = world
        self.rewrite = rewrite

    def get(self, url: str, headers: dict[str, str] | None = None) -> HttpResult:
        result = self.world.get(url, headers)
        if url.startswith(self.world.auth_server.authorization_endpoint) and "location" in result.headers:
            parts = urlsplit(result.headers["location"])
            params = dict(parse_qsl(parts.query))
            self.rewrite(params)
            location = urlunsplit(parts._replace(query=urlencode(params)))
            return HttpResult(result.status, result.body, {**result.headers, "location": location})
        return result

    def post_form(self, url: str, form: dict[str, str], headers: dict[str, str] | None = None) -> HttpResult:
        return self.world.post_form(url, form, headers)

    def post_json(self, url: str, body: dict[str, Any], headers: dict[str, str] | None = None) -> HttpResult:
        return self.world.post_json(url, body, headers)


class LabTestCase(unittest.TestCase):
    def setUp(self) -> None:
        self._worlds: list[World] = []

    def world(self, **kwargs: Any) -> World:
        return self.track(build_world(**kwargs))

    def track(self, world: World) -> World:
        self._worlds.append(world)
        return world

    def assert_never_broadened(self, world: World, minimum: int = 1) -> None:
        self.assertGreaterEqual(audit_no_broadening(world), minimum, "expected successful exchanges to audit")

    def assert_nothing_granted(self, world: World) -> None:
        self.assertEqual(successes(world), [], "no token should be issued and no tool should run")
        self.assert_never_broadened(world, minimum=0)

    def tearDown(self) -> None:
        for world in self._worlds:
            audit_no_broadening(world)


# ----- C1 to C5: the scope the user confirmed -----


class ConfirmedScopeTests(LabTestCase):
    def test_c1_id_jag_exchange_issuers_and_audiences(self) -> None:
        """C1: the ID-JAG diagram matches the three tokens the flow really issues."""
        scenario = demo.enterprise_managed()
        world = self.track(scenario.world)
        exchange = demo.idp_token_responses(world)[-1]
        id_token, id_jag = exchange.form["subject_token"], exchange.response_body["access_token"]
        access_token = demo.token_responses(world)[-1].response_body["access_token"]
        issued = {"ID token": id_token, "ID-JAG": id_jag, "Access token": access_token}
        claims = {name: claims_of(token) for name, token in issued.items()}

        self.assertEqual(claims["ID token"]["aud"], SSO_CLIENT_ID)
        self.assertEqual(claims["ID-JAG"]["aud"], AS_ISSUER)
        self.assertEqual(claims["ID-JAG"]["resource"], NOTES)
        self.assertEqual(claims["Access token"]["aud"], NOTES)
        self.assertEqual(len({c["aud"] for c in claims.values()}), 3, "three distinct audiences")
        self.assertEqual({c["sub"] for c in claims.values()}, {"00u-alice"})
        self.assertEqual([c["iss"] for c in claims.values()], [IDP_ISSUER, IDP_ISSUER, AS_ISSUER])
        self.assertEqual(scenario.summary["id_jag_presented_to_mcp_server"], {"status": 401, "error": "invalid_token"})
        id_token_at_server = call_tool(world, NOTES, "list_my_notes", access_token=id_token)
        self.assertEqual(id_token_at_server.status, 401)
        self.assertEqual(jwt_bearer(world, id_token).body["error"], "invalid_grant")

        nodes = diagram_nodes(mermaid_blocks(section(LESSON_README.read_text("utf-8"), "ID-JAG exchange"))[0])
        for name, token in issued.items():
            self.assertEqual(nodes[name]["typ"], tokens.unverified_header(token)["typ"], name)
            for claim in ("iss", "sub", "aud"):
                self.assertEqual(nodes[name][claim], claims[name][claim], f"{name} {claim}")
        self.assertEqual(nodes["ID-JAG"]["resource"], NOTES)
        self.assertEqual(scenario.summary["refresh_tokens_issued"], 0)
        self.assert_never_broadened(world, minimum=3)

    def test_c1_client_credentials_contract_issuers_and_audiences(self) -> None:
        """C1: the client credentials diagram matches the assertion and access token on the wire."""
        world = self.world()
        result = demo.report_bot(world).call(REPORTS, "nightly_summary")
        self.assertEqual(demo.outcome(result)["acting_for"], None)
        request = demo.token_responses(world)[-1]
        assertion, access_token = request.form["client_assertion"], request.response_body["access_token"]
        issued = {"Client assertion": assertion, "Access token": access_token}
        claims = {name: claims_of(token) for name, token in issued.items()}

        self.assertEqual(claims["Client assertion"]["aud"], AS_ISSUER, "aud is the AS issuer, not the token endpoint")
        self.assertEqual(claims["Client assertion"]["iss"], claims["Client assertion"]["sub"])
        self.assertEqual(claims["Access token"]["sub"], claims["Access token"]["client_id"])
        self.assertEqual(claims["Access token"]["aud"], REPORTS)
        self.assertEqual(world.servers[REPORTS].discover_capabilities()["capabilities"]["extensions"], {CC_EXTENSION: {}})
        sent_capabilities = world.requests_to(REPORTS)[-1].json_body["params"]["_meta"]
        self.assertIn(CC_EXTENSION, sent_capabilities["io.modelcontextprotocol/clientCapabilities"]["extensions"])
        self.assertEqual(sent_capabilities[CLIENT_INFO_META]["name"], "enterprise-auth-lab")

        # The same contract, broken: aud set to the token endpoint, then a replayed assertion.
        wrong_aud = report_bot_token(world, client_assertion(world, aud=world.auth_server.token_endpoint))
        self.assertEqual((wrong_aud.status, wrong_aud.body["error"]), (401, "invalid_client"))
        replayed = report_bot_token(world, assertion)
        self.assertEqual((replayed.status, replayed.body["error"]), (401, "invalid_client"))

        nodes = diagram_nodes(mermaid_blocks(section(LESSON_README.read_text("utf-8"), "client credentials contract"))[0])
        for name, token in issued.items():
            self.assertEqual(nodes[name]["typ"], tokens.unverified_header(token)["typ"], name)
            for claim in ("iss", "sub", "aud"):
                self.assertEqual(nodes[name][claim], claims[name][claim], f"{name} {claim}")
        self.assert_never_broadened(world, minimum=2)

    def test_c2_service_identity_versus_user_delegation_table(self) -> None:
        """C2: the README table contrasting client credentials with EMA matches the fixtures."""
        world = self.world()
        service = demo.indexer(world)
        agent = demo.ema_agent(world)
        cc = {tool: demo.outcome(service.call(NOTES, tool)) for tool in ("index_stats", "list_my_notes")}
        ema = {tool: demo.outcome(agent.call(NOTES, tool)) for tool in ("index_stats", "list_my_notes")}
        cc_request = next(e for e in demo.token_responses(world) if e.form["grant_type"] == CLIENT_CREDENTIALS)
        ema_request = next(e for e in demo.token_responses(world) if e.form["grant_type"] == JWT_BEARER)
        cc_claims = claims_of(cc_request.response_body["access_token"])
        ema_claims = claims_of(ema_request.response_body["access_token"])

        self.assertEqual(cc_claims["sub"], cc_claims["client_id"])
        self.assertNotEqual(ema_claims["sub"], ema_claims["client_id"])
        self.assertEqual(cc["list_my_notes"], {"status": 403, "error": "user_delegation_required"})
        self.assertEqual(ema["list_my_notes"]["acting_for"], "00u-alice")
        self.assertEqual(cc["index_stats"]["acting_for"], None)
        self.assertEqual(ema["index_stats"]["acting_for"], "00u-alice")

        rows = markdown_table(section(LESSON_README.read_text("utf-8"), "Service identity versus user delegation"))
        expected = {
            "Extension": (CC_EXTENSION, EMA_EXTENSION),
            "Grant at the MCP authorization server": (cc_request.form["grant_type"], ema_request.form["grant_type"]),
            "Access token `sub`": (cc_claims["sub"], ema_claims["sub"]),
            "Access token `client_id`": (cc_claims["client_id"], ema_claims["client_id"]),
            "Access token `aud`": (cc_claims["aud"], ema_claims["aud"]),
        }
        for row, values in expected.items():
            for cell, value in zip(rows[row], values, strict=True):
                self.assertIn(f"`{value}`", cell, row)
        for tool, row in (("list_my_notes", "`list_my_notes` (acts for a user)"), ("index_stats", "`index_stats` (service tool)")):
            for cell, result in zip(rows[row], (cc[tool], ema[tool]), strict=True):
                self.assertTrue(cell.startswith(str(result["status"])), row)
                detail = result.get("error") or result.get("acting_for")
                self.assertIn(f"`{detail}`" if detail else "no user", cell, row)
        refresh = ["refresh_token" in e.response_body for e in (cc_request, ema_request)]
        self.assertEqual(refresh, [False, False])
        self.assertTrue(all(cell.startswith("None") for cell in rows["Refresh token"]))
        self.assert_never_broadened(world, minimum=6)

    def test_c3_all_metadata_comes_from_local_fixtures(self) -> None:
        """C3: every scenario runs with sockets disabled, and only local metadata is fetched."""

        def no_network(*args: Any, **kwargs: Any) -> Any:
            raise AssertionError("the lab tried to open a network connection")

        with (
            mock.patch.object(socket.socket, "connect", no_network),
            mock.patch.object(socket, "create_connection", no_network),
            mock.patch.object(socket, "getaddrinfo", no_network),
        ):
            scenarios = {name: run() for name, run in SCENARIOS.items()}

        metadata_fetches = 0
        for name, scenario in scenarios.items():
            world = self.track(scenario.world)
            for entry in world.log:
                self.assertIn(urlsplit(entry.url).hostname, LOCAL_HOSTS, name)
                if entry.method == "GET" and "/.well-known/" in entry.url and entry.status == 200:
                    metadata_fetches += 1
                    document = entry.response_body
                    if "oauth-protected-resource" in entry.url:
                        self.assertIn(document["resource"], world.servers)
                        self.assertTrue(set(document["authorization_servers"]) <= set(world.auth_servers))
                    else:
                        self.assertIn(document["issuer"], {IDP_ISSUER, *world.auth_servers})
            self.assertFalse(world.requests_to(ROOT_DECOY_URL), name)
            self.assert_never_broadened(world)
        self.assertGreater(metadata_fetches, 0)

        world = self.world()
        before = len(world.log)
        for outside in (
            "https://login.microsoftonline.com/common/v2.0/.well-known/openid-configuration",
            "http://auth.example.com/.well-known/oauth-authorization-server/tenant1",
        ):
            with self.assertRaises(OfflineViolation):
                world.get(outside)
        with self.assertRaises(OfflineViolation):
            discover_authorization_server("https://login.example.org/tenant1", world.get)
        self.assertEqual(len(world.log), before, "refused requests are never logged as sent")
        self.assert_nothing_granted(world)

    def test_c4_pathful_issuer_insertion_then_appending_order(self) -> None:
        """C4: SEP-2351 order for a pathful issuer; the client stops at the first match and skips the root."""
        expected = [
            "https://auth.example.com/.well-known/oauth-authorization-server/tenant1",
            "https://auth.example.com/.well-known/openid-configuration/tenant1",
            "https://auth.example.com/tenant1/.well-known/openid-configuration",
        ]
        self.assertEqual(authorization_server_metadata_urls("https://auth.example.com/tenant1"), expected)
        self.assertEqual(authorization_server_metadata_urls("https://auth.example.com/tenant1/"), expected)
        self.assertEqual(list(AS_METADATA_LOCATIONS.values()), expected)
        self.assertEqual(build_oauth_authorization_server_metadata_discovery_urls(AS_ISSUER, NOTES), expected)
        self.assertEqual(
            authorization_server_metadata_urls(IDP_ISSUER),
            [f"{IDP_ISSUER}/.well-known/oauth-authorization-server", f"{IDP_ISSUER}/.well-known/openid-configuration"],
        )
        self.assertNotIn("https://auth.example.com/tenant1/.well-known/oauth-authorization-server", expected)
        self.assertNotIn(ROOT_DECOY_URL, expected)
        readme = LESSON_README.read_text("utf-8")
        positions = [readme.index(url) for url in expected]
        self.assertEqual(positions, sorted(positions), "the README lists the URLs in the required order")

        for index, (location, url) in enumerate(AS_METADATA_LOCATIONS.items()):
            with self.subTest(location=location):
                world = self.world(metadata_location=location, root_decoy=True)
                app = demo.desktop(world)
                result = app.call(NOTES, "list_my_notes")
                tried = [e for e in world.log if e.url.startswith("https://auth.example.com/") and "/.well-known/" in e.url]
                self.assertEqual([e.url for e in tried], expected[: index + 1])
                self.assertEqual([e.status for e in tried], [404] * index + [200])
                self.assertEqual(app.grants[NOTES].discovery.metadata_url, url)
                self.assertFalse(world.requests_to(ROOT_DECOY_URL))
                self.assertEqual(result.status, 200)
                self.assertNotIn("notes:admin", app.grants[NOTES].scopes)
                self.assert_never_broadened(world)

        # A document that names another issuer is never used, even if it answers first.
        decoy = HttpResult(200, {"issuer": "https://auth.example.com", "scopes_supported": ["notes:admin"]})
        with self.assertRaises(IssuerMismatch):
            discover_authorization_server(AS_ISSUER, lambda url: decoy)
        with self.assertRaises(DiscoveryError):
            discover_authorization_server(AS_ISSUER, lambda url: HttpResult(500, {}))

    def test_c5_as_declines_refresh_token_client_reauthorizes_same_scope(self) -> None:
        """C5: offline_access is advertised and requested, the AS declines, and the client asks for no more."""
        scenario = demo.refresh_declined()
        world = self.track(scenario.world)
        metadata = world.auth_server.metadata()
        self.assertIn(OFFLINE_ACCESS, metadata["scopes_supported"])
        self.assertIn(REFRESH_TOKEN, metadata["grant_types_supported"])
        self.assertNotIn(OFFLINE_ACCESS, world.servers[NOTES].protected_resource_metadata()["scopes_supported"])

        summary = scenario.summary
        self.assertEqual(summary["requested_scopes"], ["notes:read offline_access"] * 2)
        self.assertEqual(summary["granted_scopes"], ["notes:read"] * 2)
        self.assertFalse(summary["refresh_token_issued"])
        self.assertEqual(summary["refresh_requests"], 0)
        self.assertEqual(summary["steps"], ["authorize:pre-registered", "reauthorize", "authorize:pre-registered"])
        self.assertEqual([r["status"] for r in summary["list_my_notes"]], [200, 200])

        # Without offline_access in the AS metadata, the client doesn't ask for it at all.
        world = self.world()
        world.auth_server.metadata = lambda original=world.auth_server.metadata: {
            **original(),
            "scopes_supported": sorted(set().union(*RESOURCE_SCOPES.values())),
        }
        app = demo.desktop(world, want_refresh=True)
        self.assertEqual(app.call(NOTES, "list_my_notes").status, 200)
        sent = dict(parse_qsl(urlsplit(world.requests_to(world.auth_server.authorization_endpoint)[0].url).query))
        self.assertEqual(sent["scope"], "notes:read")
        self.assertIsNone(app.grants[NOTES].refresh_token)
        self.assert_never_broadened(scenario.world, minimum=6)
        self.assert_never_broadened(world, minimum=3)


# ----- The three flows and extension negotiation -----


class FlowTests(LabTestCase):
    def test_user_delegation_auth_code_pkce_resource_indicator(self) -> None:
        scenario = demo.user_delegation()
        world = self.track(scenario.world)
        self.assertEqual(scenario.summary["steps"], ["authorize:pre-registered", "step-up", "authorize:pre-registered"])
        self.assertEqual(scenario.summary["granted_scopes"], ["notes:read", "notes:write"])
        requests = world.requests_to(world.auth_server.authorization_endpoint)
        tokens_sent = [e for e in world.requests_to(world.auth_server.token_endpoint)]
        for request, token_request in zip(requests, tokens_sent, strict=True):
            params = dict(parse_qsl(urlsplit(request.url).query))
            self.assertEqual(params["code_challenge_method"], "S256")
            self.assertEqual(params["resource"], NOTES)
            self.assertEqual(token_request.form["resource"], NOTES)
            self.assertEqual(s256(token_request.form["code_verifier"]), params["code_challenge"])
        self.assertEqual([dict(parse_qsl(urlsplit(r.url).query))["scope"] for r in requests], ["notes:read", "notes:read notes:write"])

        world = self.world()
        code = location_params(authorize(world))["code"]
        self.assertEqual(redeem_code(world, code, verifier="w" * 43).body["error"], "invalid_grant")
        self.assertEqual(redeem_code(world, code).body["error"], "invalid_grant", "a code is single use")
        code = location_params(authorize(world))["code"]
        self.assertEqual(redeem_code(world, code, resource=REPORTS).body["error"], "invalid_target")
        self.assertEqual(location_params(authorize(world, resource=None))["error"], "invalid_target")
        self.assertEqual(location_params(authorize(world, code_challenge_method="plain"))["error"], "invalid_request")
        self.assertEqual(location_params(authorize(world, scope="notes:read reports:read"))["error"], "invalid_scope")
        code = location_params(authorize(world))["code"]
        issued = redeem_code(world, code)
        self.assertEqual(claims_of(issued.body["access_token"])["aud"], NOTES)
        self.assert_never_broadened(scenario.world, minimum=6)
        self.assert_never_broadened(world, minimum=2)

    def test_wrong_audience_token_rejected(self) -> None:
        world = self.world(with_tenant2=True)
        bot, app = demo.report_bot(world), demo.desktop(world)
        self.assertEqual(bot.call(REPORTS, "nightly_summary").status, 200)
        self.assertEqual(app.call(NOTES, "list_my_notes").status, 200)
        reports_token = bot.grants[REPORTS].access_token
        notes_token = app.grants[NOTES].access_token

        now = world.clock()
        base = {"iss": AS_ISSUER, "sub": "00u-alice", "client_id": DESKTOP_CLIENT_ID, "scope": "notes:read", "iat": now}
        tenant1, tenant2 = world.auth_server.signer, world.auth_servers[TENANT2_ISSUER].signer
        forged = {
            "token for server B at server A": reports_token,
            "two audiences": tenant1.sign({**base, "aud": [NOTES, REPORTS], "exp": now + 60}, typ="at+jwt"),
            "another tenant": tenant2.sign({**base, "iss": TENANT2_ISSUER, "aud": NOTES, "exp": now + 60}, typ="at+jwt"),
            "root issuer": tenant1.sign({**base, "iss": "https://auth.example.com", "aud": NOTES, "exp": now + 60}, typ="at+jwt"),
            "expired": tenant1.sign({**base, "aud": NOTES, "exp": now - 1}, typ="at+jwt"),
            "ID token": world.idp.sign_in("alice", SSO_CLIENT_ID),
        }
        for label, token in forged.items():
            with self.subTest(label):
                result = call_tool(world, NOTES, "list_my_notes", access_token=token)
                self.assertEqual((result.status, result.body), (401, {"error": "invalid_token"}))
        result = call_tool(world, REPORTS, "nightly_summary", access_token=notes_token)
        self.assertEqual(result.status, 401, "a token for server A is rejected at server B")
        self.assert_never_broadened(world, minimum=4)

    def test_ema_not_advertised_falls_back_to_standard_user_delegation(self) -> None:
        scenario = demo.extension_not_advertised()
        world = self.track(scenario.world)
        metadata = world.auth_server.metadata()
        self.assertNotIn(JWT_BEARER, metadata["grant_types_supported"])
        self.assertNotIn("authorization_grant_profiles_supported", metadata)
        self.assertEqual(
            scenario.summary,
            {
                "list_my_notes": {"status": 200, "acting_for": "00u-alice", "via_client": DESKTOP_CLIENT_ID, "audience": NOTES},
                "steps": ["fallback:authorization_code"],
                "fallback_steps": ["authorize:pre-registered"],
                "idp_requests": 0,
            },
        )
        grants = {e.form["grant_type"] for e in demo.token_responses(world)}
        self.assertEqual(grants, {AUTHORIZATION_CODE})
        # Even if a client sends the grant anyway, this AS refuses it.
        refused = jwt_bearer(world, mint_id_jag(world))
        self.assertEqual(refused.body["error"], "unsupported_grant_type")
        self.assert_never_broadened(world, minimum=3)

    def test_ema_required_but_not_advertised_fails_cleanly(self) -> None:
        for kwargs, message in (({"require_ema": True}, "ID-JAG grant profile"), ({}, "no fallback")):
            with self.subTest(**kwargs):
                world = self.world(advertise_id_jag=False)
                with self.assertRaisesRegex(ExtensionUnavailable, message):
                    demo.ema_agent(world, **kwargs).call(NOTES, "list_my_notes")
                self.assertFalse([e for e in world.log if urlsplit(e.url).hostname == "idp.example.com"])
                self.assertFalse(world.requests_to(world.auth_server.token_endpoint))
                self.assert_nothing_granted(world)

    def test_client_credentials_not_supported_fails_cleanly(self) -> None:
        world = self.world(support_client_credentials=False)
        self.assertNotIn(CLIENT_CREDENTIALS, world.auth_server.metadata()["grant_types_supported"])
        with self.assertRaises(ExtensionUnavailable):
            demo.report_bot(world).call(REPORTS, "nightly_summary")
        self.assertFalse(world.requests_to(world.auth_server.token_endpoint), "no credentials were sent")
        refused = report_bot_token(world, client_assertion(world))
        self.assertEqual(refused.body["error"], "unsupported_grant_type")
        self.assert_nothing_granted(world)

        # Advertising the extension from the MCP server is optional; the AS metadata decides.
        world = self.world(advertise_client_credentials=False)
        self.assertEqual(world.servers[REPORTS].discover_capabilities()["capabilities"]["extensions"], {})
        self.assertEqual(demo.report_bot(world).call(REPORTS, "nightly_summary").status, 200)
        self.assert_never_broadened(world, minimum=2)


# ----- Issuer checks -----


class IssuerTests(LabTestCase):
    def test_rfc9207_iss_mismatch_rejected_before_token_request(self) -> None:
        rewrites = {
            "another tenant": lambda p: p.update(iss=TENANT2_ISSUER),
            "host root": lambda p: p.update(iss="https://auth.example.com"),
            "trailing slash": lambda p: p.update(iss=AS_ISSUER + "/"),
            "different case": lambda p: p.update(iss=AS_ISSUER.upper()),
            "missing although advertised": lambda p: p.pop("iss"),
            "error response from another issuer": lambda p: (p.pop("code"), p.update(error="access_denied", iss=TENANT2_ISSUER)),
        }
        for label, rewrite in rewrites.items():
            with self.subTest(label):
                world = self.world()
                proxy = TamperingProxy(world, rewrite)
                app = UserDelegationClient(
                    proxy, world.clock, username="alice", redirect_uri=REDIRECT_URI, store=demo.pre_registered_store()
                )
                with self.assertRaises(MixUpDetected):
                    app.call(NOTES, "list_my_notes")
                self.assertFalse(world.requests_to(world.auth_server.token_endpoint), "the code was never redeemed")
                self.assert_nothing_granted(world)

        # An AS that doesn't advertise iss support and doesn't send iss is accepted.
        world = self.world(include_iss=False)
        self.assertFalse(world.auth_server.metadata()["authorization_response_iss_parameter_supported"])
        self.assertEqual(demo.desktop(world).call(NOTES, "list_my_notes").status, 200)
        self.assert_never_broadened(world, minimum=3)

    def test_rfc9207_decision_table_matches_sdk(self) -> None:
        cases = [
            (AS_ISSUER, True, True),
            (AS_ISSUER, False, True),
            (None, False, True),
            (None, True, False),
            (AS_ISSUER + "/", True, False),
            (TENANT2_ISSUER, False, False),
        ]
        for iss, supported, accepted in cases:
            with self.subTest(iss=iss, supported=supported):
                metadata = OAuthMetadata(
                    issuer=AS_ISSUER,
                    authorization_endpoint=f"{AS_ISSUER}/authorize",
                    token_endpoint=f"{AS_ISSUER}/token",
                    authorization_response_iss_parameter_supported=supported,
                )
                params = {"code": "c"} if iss is None else {"code": "c", "iss": iss}
                try:
                    check_authorization_response(params, expected_issuer=AS_ISSUER, iss_parameter_supported=supported)
                    ours = True
                except MixUpDetected:
                    ours = False
                try:
                    validate_authorization_response_iss(iss, metadata)
                    sdk = True
                except OAuthFlowError:
                    sdk = False
                self.assertEqual((ours, sdk), (accepted, accepted))
        world = self.world()
        self.assert_nothing_granted(world)

    def test_three_issuer_checks_are_distinct(self) -> None:
        """Metadata issuer, authorization response issuer, and token issuer are three separate checks."""
        world = self.world()
        # 1. Metadata issuer (RFC 8414 section 3.3): the document must name the issuer you looked up.
        decoy = HttpResult(200, {**world.auth_server.metadata(), "issuer": "https://auth.example.com"})
        with self.assertRaises(IssuerMismatch):
            discover_authorization_server(AS_ISSUER, lambda url: decoy)
        # 2. Authorization response issuer (RFC 9207 section 2.4).
        with self.assertRaises(MixUpDetected):
            check_authorization_response({"code": "c", "iss": TENANT2_ISSUER}, expected_issuer=AS_ISSUER, iss_parameter_supported=True)
        # 3. Access token issuer (RFC 9068 section 4): right key, wrong `iss`.
        now = world.clock()
        token = world.auth_server.signer.sign(
            {"iss": IDP_ISSUER, "sub": "00u-alice", "aud": NOTES, "client_id": DESKTOP_CLIENT_ID, "scope": "notes:read", "iat": now, "exp": now + 60},
            typ="at+jwt",
        )
        self.assertEqual(call_tool(world, NOTES, "list_my_notes", access_token=token).status, 401)
        # 4. Assertion issuer: the MCP AS trusts only the configured enterprise IdP.
        untrusted = mint_id_jag(world, iss="https://idp.fabrikam.example", signer=Signer("https://idp.fabrikam.example", "x"))
        self.assertEqual(jwt_bearer(world, untrusted).body["error"], "invalid_grant")
        # Each check passes on its own when the issuer is right.
        discover_authorization_server(AS_ISSUER, world.get)
        check_authorization_response({"code": "c", "iss": AS_ISSUER}, expected_issuer=AS_ISSUER, iss_parameter_supported=True)
        self.assertEqual(demo.desktop(world).call(NOTES, "list_my_notes").status, 200)
        self.assertTrue((LESSON_DIR / "../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts").resolve().is_file())
        self.assert_never_broadened(world, minimum=3)

    def test_mcp_request_headers_must_match_body(self) -> None:
        world = self.world()
        service = demo.indexer(world)
        self.assertEqual(service.call(NOTES, "index_stats").status, 200)
        token = service.grants[NOTES].access_token
        headers, body = tool_call_request("index_stats")
        headers["Authorization"] = f"Bearer {token}"
        cases = {
            "name differs": {**headers, "Mcp-Name": "list_my_notes"},
            "method differs": {**headers, "Mcp-Method": "tools/list"},
            "version missing": {k: v for k, v in headers.items() if k != "MCP-Protocol-Version"},
        }
        for label, sent in cases.items():
            with self.subTest(label):
                result = world.post_json(NOTES, body, sent)
                self.assertEqual((result.status, result.body["error"]["code"]), (400, -32020))
        encoded = {**headers, "Mcp-Name": "=?base64?aW5kZXhfc3RhdHM=?="}
        self.assertEqual(world.post_json(NOTES, body, encoded).status, 200)
        self.assert_never_broadened(world, minimum=3)


# ----- Refresh and renewal -----


class RenewalTests(LabTestCase):
    def test_refresh_never_broadens_scope(self) -> None:
        world = self.world(issue_refresh_tokens=True)
        app = demo.desktop(world, want_refresh=True)
        self.assertEqual(app.call(NOTES, "list_my_notes").status, 200)
        grant = app.grants[NOTES]
        self.assertIsNotNone(grant.refresh_token)
        self.assertEqual(grant.scopes, ["notes:read"])

        token_endpoint = world.auth_server.token_endpoint
        refresh_form = {"grant_type": REFRESH_TOKEN, "refresh_token": grant.refresh_token, "client_id": DESKTOP_CLIENT_ID}
        widened = world.post_form(token_endpoint, {**refresh_form, "scope": "notes:read notes:write"})
        self.assertEqual(widened.body["error"], "invalid_scope")
        moved = world.post_form(token_endpoint, {**refresh_form, "resource": REPORTS})
        self.assertEqual(moved.body["error"], "invalid_target")
        offline = world.post_form(token_endpoint, {**refresh_form, "scope": "notes:read offline_access"})
        self.assertEqual(offline.body["error"], "invalid_scope")

        old_refresh = grant.refresh_token
        world.clock.advance(ACCESS_TOKEN_LIFETIME)
        self.assertEqual(app.call(NOTES, "list_my_notes").status, 200)
        self.assertEqual(app.steps, ["authorize:pre-registered", "refresh"])
        self.assertEqual(app.grants[NOTES].scopes, ["notes:read"])
        reused = world.post_form(token_endpoint, {**refresh_form, "refresh_token": old_refresh})
        self.assertEqual(reused.body["error"], "invalid_grant", "rotated refresh tokens are single use")

        # More scope needs the user again; a refresh can't provide it.
        self.assertEqual(app.call(NOTES, "create_note").status, 200)
        self.assertEqual(app.steps[-2:], ["step-up", "authorize:pre-registered"])
        self.assert_never_broadened(world, minimum=7)

    def test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag(self) -> None:
        world = self.world()
        agent = demo.ema_agent(world)
        self.assertEqual(agent.call(NOTES, "list_my_notes").status, 200)
        first = agent.grants[NOTES]
        world.clock.advance(ACCESS_TOKEN_LIFETIME)
        self.assertEqual(agent.call(NOTES, "list_my_notes").status, 200)
        self.assertEqual(agent.steps, ["token-exchange", "jwt-bearer", "new-id-jag", "token-exchange", "jwt-bearer"])
        self.assertEqual(agent.grants[NOTES].scopes, first.scopes)
        self.assertFalse(any("refresh_token" in e.response_body for e in demo.token_responses(world)))
        exchanges = [e.form["scope"] for e in world.requests_to(world.idp.token_endpoint)]
        self.assertEqual(exchanges, ["notes:read", "notes:read"], "renewal asks for the same scope")
        self.assert_never_broadened(world, minimum=6)


# ----- Registration and credentials keyed by issuer -----


class RecordingHttp:
    def __init__(self, world: World) -> None:
        self.world = world
        self.requests: list[str] = []

    def get(self, url: str, headers: dict[str, str] | None = None) -> HttpResult:
        self.requests.append(f"GET {url}")
        return self.world.get(url, headers)

    def post_form(self, url: str, form: dict[str, str], headers: dict[str, str] | None = None) -> HttpResult:
        self.requests.append(f"POST {url}")
        return self.world.post_form(url, form, headers)

    def post_json(self, url: str, body: dict[str, Any], headers: dict[str, str] | None = None) -> HttpResult:
        self.requests.append(f"POST {url}")
        return self.world.post_json(url, body, headers)


class RegistrationTests(LabTestCase):
    def test_credentials_keyed_by_issuer_after_server_moves(self) -> None:
        world = self.world(with_tenant2=True)
        world.move_resource(NOTES, TENANT2_ISSUER)
        tenant2 = world.auth_servers[TENANT2_ISSUER]
        with self.assertRaisesRegex(AuthorizationServerChanged, "tenant1"):
            demo.desktop(world).call(NOTES, "list_my_notes")
        with self.assertRaises(AuthorizationServerChanged):
            demo.indexer(world).call(NOTES, "index_stats")
        touched = [e for e in world.log if e.path_url in (tenant2.authorization_endpoint, tenant2.token_endpoint)]
        self.assertEqual(touched, [], "tenant 1 credentials were never sent to tenant 2")
        self.assertFalse(any(INDEXER_CLIENT_SECRET in json.dumps(e.headers) for e in world.log))
        self.assert_nothing_granted(world)

        scenario = demo.client_registration()
        self.track(scenario.world)
        self.assertEqual(
            scenario.summary["credentials_by_issuer"],
            {AS_ISSUER: f"{DESKTOP_CLIENT_ID} (pre-registered)", TENANT2_ISSUER: "tenant2-dcr-1 (dcr)"},
        )
        store = CredentialStore(
            (ClientRegistration(AS_ISSUER, "a", "pre-registered"), ClientRegistration(TENANT2_ISSUER, "b", "dcr"))
        )
        self.assertEqual(store.get(TENANT2_ISSUER).client_id, "b")
        self.assertIsNone(store.get("https://auth.example.com"), "no prefix or normalization matching")
        self.assert_never_broadened(scenario.world, minimum=6)

    def test_cimd_client_id_is_portable_and_preferred_over_dcr(self) -> None:
        scenario = demo.client_registration()
        world = self.track(scenario.world)
        cimd = scenario.summary["cimd"]
        self.assertEqual(cimd["steps"], ["authorize:cimd"])
        self.assertEqual(cimd["client_id"], CIMD_URL)
        self.assertEqual(cimd["list_my_notes"]["via_client"], CIMD_URL)
        register = world.auth_servers[TENANT2_ISSUER].registration_endpoint
        first_registration = next(i for i, e in enumerate(world.log) if e.path_url == register)
        first_cimd_fetch = next(i for i, e in enumerate(world.log) if e.path_url == CIMD_URL)
        self.assertLess(first_cimd_fetch, first_registration, "the CIMD client finished before any DCR")

        world = self.world(client_id_metadata_documents=True)
        bad = authorize(world, client_id=CIMD_URL, redirect_uri=REDIRECT_URI)
        self.assertEqual((bad.status, bad.body["error"]), (400, "invalid_request"), "redirect URI not in the document")
        self.assert_never_broadened(scenario.world, minimum=6)
        self.assert_nothing_granted(world)

    def test_registration_priority_pre_registered_then_cimd_then_dcr(self) -> None:
        world = self.world(with_tenant2=True)
        metadata = world.auth_servers[TENANT2_ISSUER].metadata()
        self.assertTrue(metadata["client_id_metadata_document_supported"])
        self.assertIn("registration_endpoint", metadata)

        cases = [
            ("pre-registered", CredentialStore((ClientRegistration(TENANT2_ISSUER, "pre", "pre-registered"),)), CIMD_URL, metadata),
            ("cimd", CredentialStore(), CIMD_URL, metadata),
            ("dcr", CredentialStore(), CIMD_URL, {**metadata, "client_id_metadata_document_supported": "true"}),
            ("dcr", CredentialStore(), None, metadata),
        ]
        for source, store, cimd_url, md in cases:
            with self.subTest(source=source, cimd=cimd_url, cimd_flag=md.get("client_id_metadata_document_supported")):
                http = RecordingHttp(world)
                registration = resolve_registration(
                    http, md, store, redirect_uri=LOOPBACK_REDIRECT_URI, cimd_url=cimd_url, allow_dcr=True
                )
                self.assertEqual(registration.source, source)
                self.assertEqual(registration.issuer, TENANT2_ISSUER)
                self.assertEqual(len(http.requests), 1 if source == "dcr" else 0)

        with self.assertRaises(RegistrationUnavailable):
            resolve_registration(RecordingHttp(world), metadata, CredentialStore(), redirect_uri=LOOPBACK_REDIRECT_URI)
        self.assert_nothing_granted(world)

    def test_dcr_application_type_native_for_loopback_redirect(self) -> None:
        self.assertEqual(application_type_for(LOOPBACK_REDIRECT_URI), "native")
        self.assertEqual(application_type_for("http://localhost:8080/cb"), "native")
        self.assertEqual(application_type_for("com.example.notes:/callback"), "native")
        self.assertEqual(application_type_for(REDIRECT_URI), "web")

        world = self.world(with_tenant2=True)
        world.move_resource(NOTES, TENANT2_ISSUER)
        empty = CredentialStore()
        for application_type in (None, "web"):
            with self.subTest(application_type=application_type):
                app = demo.desktop(world, redirect_uri=LOOPBACK_REDIRECT_URI, store=empty, allow_dcr=True, application_type=application_type)
                with self.assertRaisesRegex(RegistrationFailed, "invalid_redirect_uri"):
                    app.call(NOTES, "list_my_notes")
        self.assertEqual(empty.entries(), [])

        app = demo.desktop(world, redirect_uri=LOOPBACK_REDIRECT_URI, store=empty, allow_dcr=True)
        result = app.call(NOTES, "list_my_notes")
        self.assertEqual(demo.outcome(result)["via_client"], "tenant2-dcr-1")
        self.assertEqual(app.steps, ["authorize:dcr"])
        sent = world.requests_to(world.auth_servers[TENANT2_ISSUER].registration_endpoint)[-1].json_body
        self.assertEqual(sent["application_type"], "native")
        self.assertEqual([r.issuer for r in empty.entries()], [TENANT2_ISSUER])
        self.assert_never_broadened(world, minimum=3)

    def test_dcr_cannot_register_a_service_identity(self) -> None:
        world = self.world(with_tenant2=True)
        register = world.auth_servers[TENANT2_ISSUER].registration_endpoint
        base = {"redirect_uris": [LOOPBACK_REDIRECT_URI], "application_type": "native", "token_endpoint_auth_method": "none"}
        for label, body in {
            "client_credentials": {**base, "grant_types": [CLIENT_CREDENTIALS]},
            "jwt-bearer": {**base, "grant_types": [JWT_BEARER]},
            "confidential": {**base, "token_endpoint_auth_method": "client_secret_basic"},
        }.items():
            with self.subTest(label):
                self.assertEqual(world.post_json(register, body).body["error"], "invalid_client_metadata")
        self.assert_nothing_granted(world)

        # A CIMD document can't give itself a service identity either.
        world = self.world(client_id_metadata_documents=True)
        greedy = {**world_module.CIMD_DOCUMENT, "grant_types": [AUTHORIZATION_CODE, CLIENT_CREDENTIALS]}
        with mock.patch.dict(world_module.CIMD_DOCUMENT, greedy):
            result = world.post_form(
                world.auth_server.token_endpoint, {"grant_type": CLIENT_CREDENTIALS, "client_id": CIMD_URL, "resource": NOTES}
            )
        self.assertEqual(result.body["error"], "unauthorized_client")
        self.assert_nothing_granted(world)


# ----- Negative checks at each party -----


class EnforcementTests(LabTestCase):
    def test_token_endpoints_reject_multiple_client_authentication_methods(self) -> None:
        world = self.world()
        endpoints = [
            (world.auth_server.token_endpoint, INDEXER_CLIENT_ID, INDEXER_CLIENT_SECRET,
             {"grant_type": CLIENT_CREDENTIALS, "resource": NOTES}),
            (world.idp.token_endpoint, SSO_CLIENT_ID, SSO_CLIENT_SECRET,
             {"grant_type": TOKEN_EXCHANGE, "requested_token_type": ID_JAG_TOKEN_TYPE,
              "subject_token_type": ID_TOKEN_TYPE, "subject_token": world.idp.sign_in("alice", SSO_CLIENT_ID),
              "audience": AS_ISSUER, "resource": NOTES, "scope": "notes:read"}),
        ]
        for endpoint, client_id, secret, form in endpoints:
            for extra in (
                {"client_id": client_id, "client_secret": secret},
                {"client_secret": ""},
                {"client_assertion_type": CLIENT_ASSERTION_TYPE, "client_assertion": "not-a-jwt"},
            ):
                with self.subTest(endpoint=endpoint, fields=list(extra)):
                    result = world.post_form(endpoint, {**form, **extra},
                                             {"Authorization": basic_auth(client_id, secret)})
                    self.assertEqual((result.status, result.body.get("error")), (400, "invalid_request"))
            result = world.post_form(endpoint, {**form, "client_id": client_id, "client_secret": secret,
                                               "client_assertion_type": CLIENT_ASSERTION_TYPE,
                                               "client_assertion": "not-a-jwt"})
            self.assertEqual((result.status, result.body.get("error")), (400, "invalid_request"))
        self.assert_nothing_granted(world)
        for endpoint, client_id, secret, form in endpoints:
            result = world.post_form(endpoint, {**form, "client_id": client_id},
                                     {"Authorization": basic_auth(client_id, secret)})
            self.assertEqual(result.status, 200)
        self.assert_never_broadened(world, minimum=2)

    def test_as_rejects_id_jag_claim_violations(self) -> None:
        world = self.world()
        now = world.clock()
        violations = {
            "aud is the token endpoint": (mint_id_jag(world, aud=world.auth_server.token_endpoint), {}, "invalid_grant"),
            "aud is the host root": (mint_id_jag(world, aud="https://auth.example.com"), {}, "invalid_grant"),
            "aud is the MCP server": (mint_id_jag(world, aud=NOTES), {}, "invalid_grant"),
            "two audiences": (mint_id_jag(world, aud=[AS_ISSUER, TENANT2_ISSUER]), {}, "invalid_grant"),
            "issued for another client": (mint_id_jag(world, client_id=DESKTOP_CLIENT_ID), {}, "invalid_grant"),
            "expired": (mint_id_jag(world, exp=now - 1), {}, "invalid_grant"),
            "no subject": (mint_id_jag(world, sub=None), {}, "invalid_grant"),
            "ID token typ": (mint_id_jag(world, typ="jwt"), {}, "invalid_grant"),
            "forged key": (mint_id_jag(world, signer=Signer(IDP_ISSUER, "forged")), {}, "invalid_grant"),
            "no resource claim": (mint_id_jag(world, resource=None), {}, "invalid_target"),
            "resource differs": (mint_id_jag(world), {"resource": REPORTS}, "invalid_target"),
            "scope exceeds the ID-JAG": (mint_id_jag(world), {"scope": "notes:read notes:write"}, "invalid_scope"),
        }
        for label, (assertion, form, error) in violations.items():
            with self.subTest(label):
                result = jwt_bearer(world, assertion, **form)
                self.assertEqual((result.status, result.body["error"]), (400, error))
        wrong_secret = world.post_form(
            world.auth_server.token_endpoint,
            {"grant_type": JWT_BEARER, "assertion": mint_id_jag(world), "resource": NOTES},
            {"Authorization": basic_auth(AGENT_CLIENT_ID, "wrong")},
        )
        self.assertEqual((wrong_secret.status, wrong_secret.body["error"]), (401, "invalid_client"))
        public = world.post_form(
            world.auth_server.token_endpoint,
            {"grant_type": JWT_BEARER, "assertion": mint_id_jag(world), "resource": NOTES, "client_id": DESKTOP_CLIENT_ID},
        )
        self.assertEqual(public.body["error"], "unauthorized_client")
        self.assert_nothing_granted(world)

        accepted = jwt_bearer(world, mint_id_jag(world))
        self.assertEqual(claims_of(accepted.body["access_token"])["aud"], NOTES)
        self.assertNotIn("refresh_token", accepted.body)
        self.assert_never_broadened(world, minimum=1)

    def test_idp_enforces_policy_on_token_exchange(self) -> None:
        world = self.world()
        refused = {
            "audience is the MCP server": ({"audience": NOTES}, "invalid_target"),
            "audience is another AS": ({"audience": TENANT2_ISSUER}, "invalid_target"),
            "resource not allowed": ({"resource": REPORTS}, "invalid_target"),
            "access token requested": ({"requested_token_type": "urn:ietf:params:oauth:token-type:access_token"}, "invalid_request"),
            "ID token for another client": ({"subject_token": world.idp.sign_in("alice", "other-app")}, "invalid_grant"),
        }
        for label, (overrides, error) in refused.items():
            with self.subTest(label):
                self.assertEqual(idp_exchange(world, **overrides).body["error"], error)
        self.assertEqual(idp_exchange(world, "bob", scope="notes:write").body["error"], "invalid_scope")
        wrong_secret = world.post_form(
            world.idp.token_endpoint,
            {"grant_type": TOKEN_EXCHANGE},
            {"Authorization": basic_auth(SSO_CLIENT_ID, "wrong")},
        )
        self.assertEqual(wrong_secret.status, 401)
        self.assert_nothing_granted(world)

        narrowed = idp_exchange(world, "bob", scope="notes:read notes:write")
        self.assertEqual(narrowed.body["scope"], "notes:read", "the IdP grants only what bob's group allows")
        policy = demo.enterprise_policy()
        self.track(policy.world)
        self.assertEqual(policy.summary["bob_scopes"], ["notes:read"])
        self.assertEqual(policy.summary["bob_create_note"], {"status": 403, "error": "insufficient_scope"})
        self.assertEqual(policy.summary["alice_scopes"], ["notes:read", "notes:write"])
        self.assert_never_broadened(world, minimum=1)
        self.assert_never_broadened(policy.world, minimum=5)

    def test_client_credentials_limits(self) -> None:
        world = self.world()
        indexer_auth = {"Authorization": basic_auth(INDEXER_CLIENT_ID, INDEXER_CLIENT_SECRET)}
        token_endpoint = world.auth_server.token_endpoint
        refused = {
            "another resource": ({"resource": REPORTS}, "invalid_target"),
            "write scope": ({"resource": NOTES, "scope": "notes:write"}, "invalid_scope"),
            "offline_access": ({"resource": NOTES, "scope": "notes:read offline_access"}, "invalid_scope"),
        }
        for label, (form, error) in refused.items():
            with self.subTest(label):
                result = world.post_form(token_endpoint, {"grant_type": CLIENT_CREDENTIALS, **form}, indexer_auth)
                self.assertEqual(result.body["error"], error)
        now = world.clock()
        bad_assertions = {
            "too long-lived": client_assertion(world, exp=now + 3600),
            "iss is not the client": client_assertion(world, iss=AS_ISSUER),
            "typ is an access token": client_assertion(world, typ="at+jwt"),
            "aud is a list": client_assertion(world, aud=[AS_ISSUER, world.auth_server.token_endpoint]),
            "signed by another key": Signer(REPORT_BOT_CLIENT_ID, "x").sign(
                {"iss": REPORT_BOT_CLIENT_ID, "sub": REPORT_BOT_CLIENT_ID, "aud": AS_ISSUER, "iat": now, "exp": now + 60, "jti": "x-1"},
                typ="client-authentication+jwt",
            ),
        }
        for label, assertion in bad_assertions.items():
            with self.subTest(label):
                result = report_bot_token(world, assertion)
                self.assertEqual((result.status, result.body["error"]), (401, "invalid_client"))
        self.assert_nothing_granted(world)

        issued = world.post_form(token_endpoint, {"grant_type": CLIENT_CREDENTIALS, "resource": NOTES}, indexer_auth)
        self.assertEqual(issued.body["scope"], "notes:read")
        self.assertNotIn("refresh_token", issued.body)
        self.assert_never_broadened(world, minimum=1)

    def test_client_id_colliding_with_user_subject_is_refused(self) -> None:
        with self.assertRaisesRegex(ValueError, "00u-alice"):
            McpAuthorizationServer(
                issuer=AS_ISSUER,
                clock=world_module.FixedClock(),
                clients=[RegisteredClient("00u-alice", frozenset({CLIENT_CREDENTIALS}), auth="client_secret", secret="s")],
                resources=dict(RESOURCE_SCOPES),
                trusted_idps={},
                user_subjects={"00u-alice"},
            )
        world = self.world()
        service = demo.indexer(world)
        result = service.call(NOTES, "index_stats")
        self.assertEqual(demo.outcome(result)["acting_for"], None)
        service_subject = claims_of(service.grants[NOTES].access_token)["sub"]
        self.assertEqual(service_subject, INDEXER_CLIENT_ID)
        self.assertNotIn(service_subject, {u.sub for u in world.users.values()})
        self.assert_never_broadened(world, minimum=2)


# ----- MCP Python SDK interoperability -----


class SdkInteropTests(LabTestCase):
    def test_sdk_client_credentials_provider_with_secret(self) -> None:
        world = self.world(clock=LiveClock())
        provider = ClientCredentialsOAuthProvider(
            server_url=NOTES,
            storage=MemoryStorage(),
            client_id=INDEXER_CLIENT_ID,
            client_secret=INDEXER_CLIENT_SECRET,
            scope="notes:read",
            issuer=AS_ISSUER,
        )
        status, body = sdk_call(world, provider, NOTES, "index_stats")
        self.assertEqual(status, 200)
        self.assertEqual(body["result"]["structuredContent"]["acting_for"], None)
        status, body = sdk_call(world, provider, NOTES, "list_my_notes")
        self.assertEqual((status, body["error"]), (403, "user_delegation_required"))
        self.assert_never_broadened(world, minimum=2)

        world = self.world(clock=LiveClock())
        pinned_elsewhere = ClientCredentialsOAuthProvider(
            server_url=NOTES,
            storage=MemoryStorage(),
            client_id=INDEXER_CLIENT_ID,
            client_secret=INDEXER_CLIENT_SECRET,
            scope="notes:read",
            issuer=TENANT2_ISSUER,
        )
        with self.assertRaises(OAuthFlowError):
            sdk_call(world, pinned_elsewhere, NOTES, "index_stats")
        self.assertFalse(world.requests_to(world.auth_server.token_endpoint), "the secret was never sent")
        self.assert_nothing_granted(world)

    def test_sdk_private_key_jwt_provider(self) -> None:
        world = self.world(clock=LiveClock())
        assertion_provider = SignedJWTParameters(
            issuer=REPORT_BOT_CLIENT_ID,
            subject=REPORT_BOT_CLIENT_ID,
            signing_key=world.report_bot_key.private_pem(),
            signing_algorithm="ES256",
        ).create_assertion_provider()
        provider = PrivateKeyJWTOAuthProvider(
            server_url=REPORTS,
            storage=MemoryStorage(),
            client_id=REPORT_BOT_CLIENT_ID,
            assertion_provider=assertion_provider,
            scope="reports:read",
            issuer=AS_ISSUER,
        )
        status, body = sdk_call(world, provider, REPORTS, "nightly_summary")
        self.assertEqual(status, 200)
        self.assertEqual(body["result"]["structuredContent"]["via_client"], REPORT_BOT_CLIENT_ID)
        sent = demo.token_responses(world)[-1].form["client_assertion"]
        self.assertEqual(claims_of(sent)["aud"], AS_ISSUER)
        self.assert_never_broadened(world, minimum=2)

    def test_sdk_identity_assertion_provider(self) -> None:
        world = self.world(clock=LiveClock())
        asked: list[tuple[str, str]] = []

        async def assertion_provider(audience: str, resource: str) -> str:
            asked.append((audience, resource))
            result = idp_exchange(world, audience=audience, resource=resource)
            self.assertEqual(result.status, 200)
            return result.body["access_token"]

        provider = IdentityAssertionOAuthProvider(
            server_url=NOTES,
            storage=MemoryStorage(),
            client_id=AGENT_CLIENT_ID,
            client_secret=AGENT_CLIENT_SECRET,
            issuer=AS_ISSUER,
            assertion_provider=assertion_provider,
            scope="notes:read",
        )
        status, body = sdk_call(world, provider, NOTES, "list_my_notes")
        self.assertEqual(status, 200)
        self.assertEqual(asked, [(AS_ISSUER, NOTES)])
        content = body["result"]["structuredContent"]
        self.assertEqual((content["acting_for"], content["via_client"], content["audience"]), ("00u-alice", AGENT_CLIENT_ID, NOTES))
        self.assert_never_broadened(world, minimum=3)

    def test_fixture_token_verifier_matches_sdk_protocol(self) -> None:
        world = self.world()
        agent = demo.ema_agent(world)
        self.assertEqual(agent.call(NOTES, "list_my_notes").status, 200)
        access_token = agent.grants[NOTES].access_token
        id_jag = demo.idp_token_responses(world)[-1].response_body["access_token"]
        notes, reports = FixtureTokenVerifier(world.servers[NOTES]), FixtureTokenVerifier(world.servers[REPORTS])

        verified = asyncio.run(notes.verify_token(access_token))
        self.assertIsInstance(verified, AccessToken)
        self.assertEqual((verified.subject, verified.resource, verified.client_id), ("00u-alice", NOTES, AGENT_CLIENT_ID))
        self.assertEqual(verified.scopes, ["notes:read"])
        self.assertIsNone(asyncio.run(notes.verify_token(id_jag)))
        self.assertIsNone(asyncio.run(reports.verify_token(access_token)))
        self.assert_never_broadened(world, minimum=3)


# ----- The audit itself catches broadening -----


def resign(signer: Signer, token: str, **changes: Any) -> str:
    """Re-sign a token with its real issuer key after changing claims, so only the audit's logic can catch it."""
    return signer.sign({**claims_of(token), **changes}, typ=tokens.unverified_header(token)["typ"])


class AuditTests(unittest.TestCase):
    def assert_audit_fails(self, world: World, reason: str) -> None:
        with self.assertRaisesRegex(AssertionError, f"access broadened: .*{reason}"):
            audit_no_broadening(world)

    def test_audit_detects_each_kind_of_broadening(self) -> None:
        """Without this, a passing audit could mean the audit never looked."""
        world = build_world()
        demo.desktop(world).call(NOTES, "list_my_notes")
        entry = demo.token_responses(world)[-1]
        self.assertGreaterEqual(audit_no_broadening(world), 3)
        wider = resign(world.auth_server.signer, entry.response_body["access_token"], scope="notes:read notes:write")
        entry.response_body.update(access_token=wider, scope="notes:read notes:write")
        self.assert_audit_fails(world, "user approved")

        world = build_world()
        demo.desktop(world).call(NOTES, "list_my_notes")
        demo.token_responses(world)[-1].response_body["refresh_token"] = "rt-forged"
        self.assert_audit_fails(world, "decline refresh tokens")

        world = build_world()
        demo.indexer(world).call(NOTES, "index_stats")
        entry = demo.token_responses(world)[-1]
        wider = resign(world.auth_server.signer, entry.response_body["access_token"], scope="notes:read notes:write")
        entry.response_body.update(access_token=wider, scope="notes:read notes:write")
        self.assert_audit_fails(world, "allowance")

        world = build_world()
        demo.ema_agent(world).call(NOTES, "list_my_notes")
        entry = demo.token_responses(world)[-1]
        moved = resign(world.auth_server.signer, entry.response_body["access_token"], aud=REPORTS, scope="reports:read")
        entry.response_body.update(access_token=moved, scope="reports:read")
        self.assert_audit_fails(world, "ID-JAG resource")

        world = build_world()
        demo.ema_agent(world, username="bob").call(NOTES, "list_my_notes")
        entry = demo.idp_token_responses(world)[-1]
        entry.response_body["access_token"] = resign(world.idp.signer, entry.response_body["access_token"], scope="notes:read notes:write")
        self.assert_audit_fails(world, "group policy")

        world = build_world()
        service, person = demo.indexer(world), demo.desktop(world)
        service.call(NOTES, "index_stats")
        person.call(NOTES, "list_my_notes")
        ran = [e for e in world.requests_to(NOTES) if e.status == 200 and "result" in e.response_body][-1]
        ran.headers["authorization"] = f"Bearer {service.grants[NOTES].access_token}"
        self.assert_audit_fails(world, "service token")


# ----- Committed documentation matches the fixtures -----


class DocumentationTests(LabTestCase):
    def test_transcripts_match_fixtures(self) -> None:
        committed = {p.name for p in demo.TRANSCRIPTS_DIR.glob("*.md")}
        self.assertEqual(committed, set(demo.TRANSCRIPTS))
        secrets_in_play = (SSO_CLIENT_SECRET, AGENT_CLIENT_SECRET, INDEXER_CLIENT_SECRET)
        for name, (title, run, intro) in demo.TRANSCRIPTS.items():
            with self.subTest(name):
                scenario = run()
                self.track(scenario.world)
                text = (demo.TRANSCRIPTS_DIR / name).read_text("utf-8")
                self.assertEqual(text, demo.render_transcript(title, scenario, intro))
                self.assertIn(TARGET_LINE, text)
                self.assertIsNone(demo._JWT.search(text), "no raw JWT is committed")
                self.assertFalse([s for s in secrets_in_play if s in text], "no secret is committed")
                self.assert_never_broadened(scenario.world)

    def test_readme_matches_fixtures(self) -> None:
        scenarios = {name: run() for name, run in SCENARIOS.items()}
        summary = {name: s.summary for name, s in scenarios.items()}
        lesson = LESSON_README.read_text("utf-8")
        self.assertIn(TARGET_LINE, lesson)
        self.assertIn(TARGET_LINE, SOLUTION_README.read_text("utf-8"))
        self.assertEqual(len(re.findall(r"^# ", lesson, flags=re.M)), 1, "one H1")
        expected = json.loads(re.search(r"```json\n(.*?)```", section(lesson, "Expected output"), flags=re.S).group(1))
        self.assertTrue(is_subset(expected, summary), "README expected output matches demo.py")

        blocks = mermaid_blocks(lesson)
        self.assertGreaterEqual(len(blocks), 5)
        self.assertEqual(sum(b.lstrip().startswith("sequenceDiagram") for b in blocks), 3)
        for value in (IDP_ISSUER, AS_ISSUER, NOTES, REPORTS):
            self.assertIn(value, "\n".join(blocks))

        documents = [LESSON_README, SOLUTION_README, *demo.TRANSCRIPTS_DIR.glob("*.md")]
        for document in documents:
            for target in re.findall(r"\]\(([^)\s]+)\)", document.read_text("utf-8")):
                if target.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                path = (document.parent / target.split("#", 1)[0]).resolve()
                self.assertTrue(path.exists(), f"{document.name} links to missing {target}")
        for scenario in scenarios.values():
            self.track(scenario.world)
            self.assert_never_broadened(scenario.world)


if __name__ == "__main__":
    unittest.main()
