/**
 * Tests for the TypeScript port. Every request is an in-process function call
 * against local fixtures, and every test ends by checking that no flow widened
 * access (see `auditNoBroadening` in src/audit.ts).
 */
import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { auditNoBroadening, successes } from "../src/audit.js";
import { CLIENT_ASSERTION_TYPE, CLIENT_CREDENTIALS, OFFLINE_ACCESS, REFRESH_TOKEN } from "../src/authorization-server.js";
import {
  CC_EXTENSION,
  ExtensionUnavailable,
  MixUpDetected,
  UserDelegationClient,
  callTool,
  checkAuthorizationResponse,
} from "../src/client.js";
import { authorizationServerMetadataUrls } from "../src/discovery.js";
import { ID_JAG_TOKEN_TYPE, ID_TOKEN_TYPE, TOKEN_EXCHANGE } from "../src/idp.js";
import { ACCESS_TOKEN_TYP, ID_JAG_TYP, unverifiedClaims, unverifiedHeader } from "../src/jwt.js";
import {
  clientCredentials,
  credentialsByIssuer,
  desktop,
  emaAgent,
  enterpriseManaged,
  extensionNotAdvertised,
  idpTokenResponses,
  pathfulDiscovery,
  preRegisteredStore,
  refreshDeclined,
  reportBot,
  tokenResponses,
  userDelegation,
} from "../src/scenarios.js";
import { basicAuth, type HttpResult, type Json } from "../src/wire.js";
import {
  AS_ISSUER,
  AS_METADATA_LOCATIONS,
  DESKTOP_CLIENT_ID,
  type Http,
  IDP_ISSUER,
  INDEXER_CLIENT_ID,
  INDEXER_CLIENT_SECRET,
  NOTES,
  REDIRECT_URI,
  REPORTS,
  REPORT_BOT_CLIENT_ID,
  SSO_CLIENT_ID,
  SSO_CLIENT_SECRET,
  type World,
  buildWorld,
} from "../src/world.js";

const PATHFUL_URLS = [
  "https://auth.example.com/.well-known/oauth-authorization-server/tenant1",
  "https://auth.example.com/.well-known/openid-configuration/tenant1",
  "https://auth.example.com/tenant1/.well-known/openid-configuration",
];

/** Every test ends here: the audit throws if any success widened access. */
function assertNeverBroadened(world: World, minimum = 1): void {
  const audited = auditNoBroadening(world);
  assert.ok(audited >= minimum, `expected at least ${minimum} audited successes, got ${audited}`);
}

/**
 * For flows that must stop: no token was issued and no tool ran. The audit still
 * runs, and it may count an authorization code that the client refused to redeem.
 */
function assertNothingGranted(world: World): void {
  assert.deepEqual(successes(world), []);
  auditNoBroadening(world);
}

function tokenRequests(world: World): number {
  return world.requestsTo(world.authServer.tokenEndpoint).length;
}

/** An attacker in the browser rewrites the `iss` on the authorization response. */
class TamperingProxy implements Http {
  constructor(
    private readonly world: World,
    private readonly rewrite: (params: URLSearchParams) => void,
  ) {}

  get(url: string, headers?: Record<string, string>): HttpResult {
    const answer = this.world.get(url, headers);
    const location = answer.headers["location"];
    if (url.startsWith(this.world.authServer.authorizationEndpoint) && location !== undefined) {
      const redirect = new URL(location);
      this.rewrite(redirect.searchParams);
      return { ...answer, headers: { ...answer.headers, location: redirect.toString() } };
    }
    return answer;
  }

  postForm(url: string, form: Record<string, string>, headers?: Record<string, string>): HttpResult {
    return this.world.postForm(url, form, headers);
  }

  postJson(url: string, body: Json, headers?: Record<string, string>): HttpResult {
    return this.world.postJson(url, body, headers);
  }
}

describe("C1: who issued each token, and for whom", () => {
  it("EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG", () => {
    const { summary, world } = enterpriseManaged();
    assert.deepEqual(summary["steps"], ["token-exchange", "jwt-bearer"]);
    assert.deepEqual(summary["audiences"], {
      id_token: SSO_CLIENT_ID,
      id_jag: AS_ISSUER,
      access_token: NOTES,
    });
    assert.equal(new Set(Object.values(summary["audiences"] as Json)).size, 3);

    const exchange = idpTokenResponses(world).at(-1);
    assert.ok(exchange !== undefined);
    const idToken = unverifiedClaims(exchange.form?.["subject_token"] ?? "");
    const idJagToken = String(exchange.responseBody["access_token"]);
    const idJag = unverifiedClaims(idJagToken);
    const accessToken = String(tokenResponses(world).at(-1)?.responseBody["access_token"]);
    const access = unverifiedClaims(accessToken);
    assert.deepEqual([idToken["iss"], idJag["iss"], access["iss"]], [IDP_ISSUER, IDP_ISSUER, AS_ISSUER]);
    assert.deepEqual([idToken["sub"], idJag["sub"], access["sub"]], ["00u-alice", "00u-alice", "00u-alice"]);
    assert.equal(idJag["resource"], NOTES);
    assert.equal(unverifiedHeader(idJagToken)["typ"], ID_JAG_TYP);
    assert.equal(unverifiedHeader(accessToken)["typ"], ACCESS_TOKEN_TYP);

    // The resource server never accepts the ID-JAG itself.
    assert.deepEqual(summary["id_jag_presented_to_mcp_server"], { status: 401, error: "invalid_token" });
    assert.deepEqual(summary["list_my_notes"], {
      status: 200,
      acting_for: "00u-alice",
      via_client: "notes-agent",
      audience: NOTES,
    });
    assert.equal(summary["refresh_tokens_issued"], 0);
    assertNeverBroadened(world, 3);
  });

  it("a client credentials token carries no user subject and can't call a user-delegated tool", () => {
    const { summary, world } = clientCredentials();
    assert.deepEqual(summary["reports_server_extensions"], [CC_EXTENSION]);
    assert.deepEqual(summary["nightly_summary"], {
      status: 200,
      acting_for: null,
      via_client: REPORT_BOT_CLIENT_ID,
      audience: REPORTS,
    });
    assert.deepEqual(summary["list_my_notes"], { status: 403, error: "user_delegation_required" });
    assert.equal(summary["refresh_tokens_issued"], 0);
    for (const exchange of tokenResponses(world)) {
      const claims = unverifiedClaims(String(exchange.responseBody["access_token"]));
      assert.equal(claims["iss"], AS_ISSUER);
      assert.equal(claims["sub"], claims["client_id"]);
      assert.ok(!String(claims["sub"]).startsWith("00u-"), "a service token named a user");
    }
    assertNeverBroadened(world, 2);
  });
});

describe("token endpoint client authentication", () => {
  it("rejects multiple methods but allows a client ID alongside Basic authentication", () => {
    const world = buildWorld();
    const endpoints: { endpoint: string; clientId: string; secret: string; form: Record<string, string> }[] = [
      {
        endpoint: world.authServer.tokenEndpoint, clientId: INDEXER_CLIENT_ID, secret: INDEXER_CLIENT_SECRET,
        form: { grant_type: CLIENT_CREDENTIALS, resource: NOTES }
      },
      {
        endpoint: world.idp.tokenEndpoint, clientId: SSO_CLIENT_ID, secret: SSO_CLIENT_SECRET,
        form: {
          grant_type: TOKEN_EXCHANGE, requested_token_type: ID_JAG_TOKEN_TYPE,
          subject_token_type: ID_TOKEN_TYPE, subject_token: world.idp.signIn("alice", SSO_CLIENT_ID),
          audience: AS_ISSUER, resource: NOTES, scope: "notes:read"
        }
      }
    ];
    for (const { endpoint, clientId, secret, form } of endpoints) {
      const extras: Record<string, string>[] = [
        { client_id: clientId, client_secret: secret },
        { client_secret: "" },
        { client_assertion_type: CLIENT_ASSERTION_TYPE, client_assertion: "not-a-jwt" }
      ];
      for (const extra of extras) {
        const response = world.postForm(endpoint, { ...form, ...extra }, { Authorization: basicAuth(clientId, secret) });
        assert.equal(response.status, 400);
        assert.equal(response.body["error"], "invalid_request");
      }
      const response = world.postForm(endpoint, {
        ...form, client_id: clientId, client_secret: secret,
        client_assertion_type: CLIENT_ASSERTION_TYPE, client_assertion: "not-a-jwt"
      });
      assert.equal(response.status, 400);
      assert.equal(response.body["error"], "invalid_request");
    }
    assertNothingGranted(world);
    for (const { endpoint, clientId, secret, form } of endpoints) {
      const response = world.postForm(endpoint, { ...form, client_id: clientId }, { Authorization: basicAuth(clientId, secret) });
      assert.equal(response.status, 200);
    }
    assertNeverBroadened(world, 2);
  });
});

describe("wrong audience", () => {
  it("rejects a token for another resource, and a correctly signed token with the wrong aud", () => {
    const world = buildWorld();
    const app = desktop(world);
    assert.equal(app.call(NOTES, "list_my_notes").status, 200);
    const notesToken = app.grants.get(NOTES)?.accessToken;
    assert.ok(notesToken !== undefined);
    const bot = reportBot(world);
    assert.equal(bot.call(REPORTS, "nightly_summary").status, 200);
    const reportsToken = bot.grants.get(REPORTS)?.accessToken;
    assert.ok(reportsToken !== undefined);

    for (const [resource, tool, token] of [
      [REPORTS, "nightly_summary", notesToken],
      [NOTES, "index_stats", reportsToken],
    ] as const) {
      const answer = callTool(world, resource, tool, token);
      assert.equal(answer.status, 401);
      assert.match(answer.headers["www-authenticate"] ?? "", /invalid_token/);
    }

    // Same issuer, same key, same claims: only `aud` differs.
    const now = world.clock.now();
    const claims = {
      iss: AS_ISSUER,
      sub: "00u-alice",
      client_id: DESKTOP_CLIENT_ID,
      scope: "notes:read",
      iat: now,
      exp: now + 300,
    };
    const signer = world.authServer.signer;
    const wrong = signer.sign({ ...claims, aud: "https://mcp.example.com/elsewhere", jti: signer.nextJti("t") }, ACCESS_TOKEN_TYP);
    assert.equal(callTool(world, NOTES, "list_my_notes", wrong).status, 401);
    const control = signer.sign({ ...claims, aud: NOTES, jti: signer.nextJti("t") }, ACCESS_TOKEN_TYP);
    assert.equal(callTool(world, NOTES, "list_my_notes", control).status, 200);
    assertNeverBroadened(world, 4);
  });
});

describe("extension negotiation", () => {
  it("falls back to standard user delegation when the AS doesn't advertise EMA", () => {
    const { summary, world } = extensionNotAdvertised();
    assert.deepEqual(summary["steps"], ["fallback:authorization_code"]);
    assert.deepEqual(summary["fallback_steps"], ["authorize:pre-registered"]);
    assert.equal(summary["idp_requests"], 0);
    assert.deepEqual(summary["list_my_notes"], {
      status: 200,
      acting_for: "00u-alice",
      via_client: DESKTOP_CLIENT_ID,
      audience: NOTES,
    });
    for (const exchange of tokenResponses(world)) {
      assert.equal(exchange.form?.["grant_type"], "authorization_code");
      assert.equal(exchange.responseBody["scope"], "notes:read");
    }
    assertNeverBroadened(world, 2);
  });

  it("fails cleanly, with no IdP or token request, when EMA is required or there's no fallback", () => {
    for (const [options, pattern] of [
      [{ requireEma: true }, /ID-JAG grant profile/],
      [{}, /no fallback/],
    ] as const) {
      const world = buildWorld({ advertiseIdJag: false });
      assert.throws(() => emaAgent(world, "alice", options).call(NOTES, "list_my_notes"), (error: unknown) => {
        assert.ok(error instanceof ExtensionUnavailable);
        assert.match(error.message, pattern);
        return true;
      });
      assert.equal(world.log.filter((e) => new URL(e.url).hostname === "idp.example.com").length, 0);
      assert.equal(tokenRequests(world), 0);
      assertNothingGranted(world);
    }
  });
});

describe("RFC 9207 issuer identification", () => {
  it("rejects an iss mismatch before any token request", () => {
    const rewrites: Array<[string, (p: URLSearchParams) => void]> = [
      ["other tenant", (p) => p.set("iss", "https://auth.example.com/tenant2")],
      ["attacker", (p) => p.set("iss", "https://attacker.example.com")],
      ["trailing slash", (p) => p.set("iss", `${AS_ISSUER}/`)],
      ["upper-case scheme", (p) => p.set("iss", AS_ISSUER.replace("https", "HTTPS"))],
      ["IdP issuer", (p) => p.set("iss", IDP_ISSUER)],
      ["removed", (p) => p.delete("iss")],
    ];
    for (const [name, rewrite] of rewrites) {
      const world = buildWorld();
      const client = new UserDelegationClient(new TamperingProxy(world, rewrite), world.clock, {
        username: "alice",
        redirectUri: REDIRECT_URI,
        store: preRegisteredStore(),
      });
      assert.throws(() => client.call(NOTES, "list_my_notes"), MixUpDetected, name);
      assert.equal(tokenRequests(world), 0, `${name}: a token request was sent`);
      assertNothingGranted(world);
    }
  });

  it("compares iss as an exact string and allows no iss only when the AS doesn't advertise it", () => {
    assert.doesNotThrow(() => checkAuthorizationResponse({ iss: AS_ISSUER }, AS_ISSUER, true));
    assert.throws(() => checkAuthorizationResponse({ iss: `${AS_ISSUER}/` }, AS_ISSUER, true), MixUpDetected);
    assert.throws(() => checkAuthorizationResponse({}, AS_ISSUER, true), MixUpDetected);
    assert.doesNotThrow(() => checkAuthorizationResponse({}, AS_ISSUER, false));

    const world = buildWorld({ includeIss: false });
    assert.equal(desktop(world).call(NOTES, "list_my_notes").status, 200);
    assertNeverBroadened(world, 2);
  });
});

describe("refresh tokens (SEP-2207)", () => {
  it("handles a declined refresh token by re-authorizing with the same scopes", () => {
    const { summary, world } = refreshDeclined();
    assert.deepEqual(summary["requested_scopes"], ["notes:read offline_access", "notes:read offline_access"]);
    assert.deepEqual(summary["granted_scopes"], ["notes:read", "notes:read"]);
    assert.equal(summary["refresh_token_issued"], false);
    assert.equal(summary["refresh_requests"], 0);
    assert.deepEqual(summary["steps"], ["authorize:pre-registered", "reauthorize", "authorize:pre-registered"]);
    for (const answer of summary["list_my_notes"] as Json[]) {
      assert.equal(answer["status"], 200);
      assert.equal(answer["acting_for"], "00u-alice");
    }
    assertNeverBroadened(world, 4);
  });

  it("doesn't ask for offline_access when the AS doesn't list it", () => {
    const world = buildWorld();
    const authServer = world.authServer;
    const original = authServer.metadata.bind(authServer);
    authServer.metadata = () => {
      const metadata = original();
      metadata["scopes_supported"] = (metadata["scopes_supported"] as string[]).filter((s) => s !== OFFLINE_ACCESS);
      return metadata;
    };
    const app = desktop(world, { wantRefresh: true });
    assert.equal(app.call(NOTES, "list_my_notes").status, 200);
    const sent = world.requestsTo(authServer.authorizationEndpoint).map((e) => new URL(e.url).searchParams.get("scope"));
    assert.deepEqual(sent, ["notes:read"]);
    assert.equal(app.grants.get(NOTES)?.refreshToken, undefined);
    assertNeverBroadened(world, 2);
  });

  it("never lets a refresh add scopes", () => {
    const world = buildWorld({ issueRefreshTokens: true });
    const app = desktop(world, { wantRefresh: true });
    assert.equal(app.call(NOTES, "list_my_notes").status, 200);
    const refreshToken = app.grants.get(NOTES)?.refreshToken;
    assert.ok(refreshToken !== undefined, "this AS issues refresh tokens");
    const refresh = (scope: string, token: string): HttpResult =>
      world.postForm(world.authServer.tokenEndpoint, {
        grant_type: REFRESH_TOKEN,
        refresh_token: token,
        client_id: DESKTOP_CLIENT_ID,
        scope,
      });
    const widened = refresh("notes:read notes:write", refreshToken);
    assert.equal(widened.status, 400);
    assert.equal(widened.body["error"], "invalid_scope");
    const same = refresh("notes:read", refreshToken);
    assert.equal(same.status, 200);
    assert.equal(same.body["scope"], "notes:read");
    assertNeverBroadened(world, 3);
  });
});

describe("discovery and registration", () => {
  it("builds pathful metadata URLs in SEP-2351 order and tries them in that order", () => {
    assert.deepEqual(authorizationServerMetadataUrls(AS_ISSUER), PATHFUL_URLS);
    assert.deepEqual(authorizationServerMetadataUrls(`${AS_ISSUER}/`), PATHFUL_URLS);
    assert.deepEqual(Object.values(AS_METADATA_LOCATIONS), PATHFUL_URLS);
    assert.deepEqual(authorizationServerMetadataUrls("https://auth.example.com"), [
      "https://auth.example.com/.well-known/oauth-authorization-server",
      "https://auth.example.com/.well-known/openid-configuration",
    ]);

    const { summary, world } = pathfulDiscovery();
    assert.deepEqual(summary["metadata_requests"], [
      { url: PATHFUL_URLS[0], status: 404 },
      { url: PATHFUL_URLS[1], status: 404 },
      { url: PATHFUL_URLS[2], status: 200 },
    ]);
    assert.equal(summary["root_decoy_requested"], false);
    assert.equal(summary["issuer"], AS_ISSUER);
    assertNeverBroadened(world, 2);
  });

  it("keys credentials by issuer, so tenant 1 credentials never reach tenant 2", () => {
    const { summary, world } = credentialsByIssuer();
    assert.deepEqual(summary["refused"], {
      desktop: "AuthorizationServerChanged",
      indexer: "AuthorizationServerChanged",
    });
    assert.equal(summary["tenant2_authorization_or_token_requests"], 0);
    assertNothingGranted(world);
  });
});

describe("parity with the Python lab", () => {
  it("user delegation steps up to notes:write and acts for Alice", () => {
    const { summary, world } = userDelegation();
    assert.deepEqual(summary["steps"], ["authorize:pre-registered", "step-up", "authorize:pre-registered"]);
    assert.deepEqual(summary["granted_scopes"], ["notes:read", "notes:write"]);
    assert.deepEqual(summary["create_note"], {
      status: 200,
      acting_for: "00u-alice",
      via_client: DESKTOP_CLIENT_ID,
      audience: NOTES,
    });
    for (const exchange of tokenResponses(world)) {
      assert.ok(exchange.form?.["code_verifier"], "PKCE verifier sent");
      assert.equal(exchange.form?.["resource"], NOTES);
    }
    assertNeverBroadened(world, 4);
  });
});
