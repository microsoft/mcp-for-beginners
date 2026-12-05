/**
 * Scenarios shared by the demo and the tests. Each one runs a flow against a
 * fresh in-memory world and returns a token-free summary plus the world, so a
 * test can audit the request log.
 *
 * The scenario names and summary keys match `demo.py` in the Python port.
 */
import { REFRESH_TOKEN } from "./authorization-server.js";
import {
  AuthorizationServerChanged,
  CredentialStore,
  EMA_EXTENSION,
  EmaClient,
  type EmaClientOptions,
  ServiceClient,
  UserDelegationClient,
  callTool,
  parseWwwAuthenticate,
} from "./client.js";
import { unverifiedClaims } from "./jwt.js";
import type { HttpResult, Json } from "./wire.js";
import {
  AGENT_CLIENT_ID,
  AGENT_CLIENT_SECRET,
  AS_ISSUER,
  DESKTOP_CLIENT_ID,
  IDP_ISSUER,
  INDEXER_CLIENT_ID,
  INDEXER_CLIENT_SECRET,
  type LoggedExchange,
  NOTES,
  REDIRECT_URI,
  REPORTS,
  REPORT_BOT_CLIENT_ID,
  ROOT_DECOY_URL,
  SSO_CLIENT_ID,
  SSO_CLIENT_SECRET,
  TENANT2_ISSUER,
  type World,
  buildWorld,
} from "./world.js";

// ----- Clients used by the demo and the tests -----

/** The desktop app ships with a client ID that tenant 1 issued to it. */
export function preRegisteredStore(): CredentialStore {
  return new CredentialStore([{ issuer: AS_ISSUER, clientId: DESKTOP_CLIENT_ID, source: "pre-registered" }]);
}

export function desktop(world: World, options: { username?: string; wantRefresh?: boolean } = {}): UserDelegationClient {
  return new UserDelegationClient(world, world.clock, {
    username: options.username ?? "alice",
    redirectUri: REDIRECT_URI,
    store: preRegisteredStore(),
    wantRefresh: options.wantRefresh ?? false,
  });
}

export function emaAgent(
  world: World,
  username = "alice",
  options: Pick<EmaClientOptions, "fallback" | "requireEma"> = {},
): EmaClient {
  return new EmaClient(world, world.clock, {
    idpIssuer: IDP_ISSUER,
    ssoClientId: SSO_CLIENT_ID,
    ssoClientSecret: SSO_CLIENT_SECRET,
    clientId: AGENT_CLIENT_ID,
    clientSecret: AGENT_CLIENT_SECRET,
    // Fixture shortcut: the user already signed in to the agent with single sign-on.
    idToken: () => world.idp.signIn(username, SSO_CLIENT_ID),
    ...options,
  });
}

export function reportBot(world: World): ServiceClient {
  return new ServiceClient(world, world.clock, {
    clientId: REPORT_BOT_CLIENT_ID,
    expectedIssuer: AS_ISSUER,
    signer: world.reportBotKey,
  });
}

export function indexer(world: World): ServiceClient {
  return new ServiceClient(world, world.clock, {
    clientId: INDEXER_CLIENT_ID,
    expectedIssuer: AS_ISSUER,
    secret: INDEXER_CLIENT_SECRET,
  });
}

export type Outcome =
  | { status: number; acting_for: unknown; via_client: unknown; audience: unknown }
  | { status: number; error: unknown };

/** What a tool call achieved, without any token. */
export function outcome(answer: HttpResult): Outcome {
  const body = answer.body;
  if (answer.status === 200 && "result" in body) {
    const content = body["result"]["structuredContent"];
    return {
      status: 200,
      acting_for: content["acting_for"],
      via_client: content["via_client"],
      audience: content["audience"],
    };
  }
  let error: unknown = body["error"];
  if (error !== null && typeof error === "object") {
    error = (error as Json)["message"];
  }
  if (error === undefined) {
    error = parseWwwAuthenticate(answer.headers["www-authenticate"])["error"];
  }
  return { status: answer.status, error };
}

export function tokenResponses(world: World): LoggedExchange[] {
  const endpoints = new Set([...world.authServers.values()].map((a) => a.tokenEndpoint));
  return world.log.filter((e) => endpoints.has(e.pathUrl) && e.status === 200);
}

export function idpTokenResponses(world: World): LoggedExchange[] {
  return world.log.filter((e) => e.pathUrl === world.idp.tokenEndpoint && e.status === 200);
}

function refreshTokensIssued(world: World): number {
  return tokenResponses(world).filter((e) => "refresh_token" in e.responseBody).length;
}

function scopesOf(client: { grants: Map<string, { scopes: string[] }> }, resource: string): string[] {
  return client.grants.get(resource)?.scopes ?? [];
}

// ----- Scenarios -----

export interface Scenario {
  summary: Json;
  world: World;
}

export function userDelegation(): Scenario {
  const world = buildWorld();
  const app = desktop(world);
  const first = app.call(NOTES, "list_my_notes");
  const second = app.call(NOTES, "create_note");
  return {
    summary: {
      list_my_notes: outcome(first),
      create_note: outcome(second),
      steps: app.steps,
      granted_scopes: scopesOf(app, NOTES),
    },
    world,
  };
}

export function clientCredentials(): Scenario {
  const world = buildWorld();
  const bot = reportBot(world);
  const extensions = (world.servers.get(REPORTS)?.discoverCapabilities()["capabilities"]["extensions"] ?? {}) as Json;
  const summary: Json = {
    reports_server_extensions: Object.keys(extensions).sort(),
    nightly_summary: outcome(bot.call(REPORTS, "nightly_summary")),
  };
  const service = indexer(world);
  summary["index_stats"] = outcome(service.call(NOTES, "index_stats"));
  summary["list_my_notes"] = outcome(service.call(NOTES, "list_my_notes"));
  summary["refresh_tokens_issued"] = refreshTokensIssued(world);
  return { summary, world };
}

export function enterpriseManaged(): Scenario {
  const world = buildWorld();
  const agent = emaAgent(world);
  const answer = agent.call(NOTES, "list_my_notes");
  const exchange = idpTokenResponses(world).at(-1) as LoggedExchange;
  const idJag = String(exchange.responseBody["access_token"]);
  const accessToken = String((tokenResponses(world).at(-1) as LoggedExchange).responseBody["access_token"]);
  // Present the ID-JAG itself as a bearer token: the MCP server must reject it.
  const direct = callTool(world, NOTES, "list_my_notes", idJag, [EMA_EXTENSION]);
  return {
    summary: {
      list_my_notes: outcome(answer),
      steps: agent.steps,
      audiences: {
        id_token: unverifiedClaims(exchange.form?.["subject_token"] ?? "")["aud"],
        id_jag: unverifiedClaims(idJag)["aud"],
        access_token: unverifiedClaims(accessToken)["aud"],
      },
      id_jag_presented_to_mcp_server: outcome(direct),
      refresh_tokens_issued: refreshTokensIssued(world),
    },
    world,
  };
}

/** The IdP, not the agent, decides how far each user can go. */
export function enterprisePolicy(): Scenario {
  const world = buildWorld();
  const alice = emaAgent(world, "alice");
  const bob = emaAgent(world, "bob");
  const aliceResult = alice.call(NOTES, "create_note");
  const bobResult = bob.call(NOTES, "create_note");
  return {
    summary: {
      alice_create_note: outcome(aliceResult),
      alice_scopes: scopesOf(alice, NOTES),
      bob_create_note: outcome(bobResult),
      bob_scopes: scopesOf(bob, NOTES),
      bob_steps: bob.steps,
    },
    world,
  };
}

export function extensionNotAdvertised(): Scenario {
  const world = buildWorld({ advertiseIdJag: false });
  const fallback = desktop(world);
  const agent = emaAgent(world, "alice", { fallback });
  const answer = agent.call(NOTES, "list_my_notes");
  return {
    summary: {
      list_my_notes: outcome(answer),
      steps: agent.steps,
      fallback_steps: fallback.steps,
      idp_requests: world.log.filter((e) => new URL(e.url).hostname === "idp.example.com").length,
    },
    world,
  };
}

export function asMetadataRequests(world: World): LoggedExchange[] {
  return world.log.filter((e) => e.url.startsWith("https://auth.example.com/") && e.url.includes("/.well-known/"));
}

export function pathfulDiscovery(): Scenario {
  const world = buildWorld({ metadataLocation: "oidc-append", rootDecoy: true });
  const app = desktop(world);
  const answer = app.call(NOTES, "list_my_notes");
  return {
    summary: {
      metadata_requests: asMetadataRequests(world).map((e) => ({ url: e.url, status: e.status })),
      root_decoy_requested: world.requestsTo(ROOT_DECOY_URL).length > 0,
      issuer: app.grants.get(NOTES)?.discovery.issuer,
      list_my_notes: outcome(answer),
    },
    world,
  };
}

export function refreshDeclined(): Scenario {
  const world = buildWorld(); // issueRefreshTokens is false by default
  const app = desktop(world, { wantRefresh: true });
  const first = app.call(NOTES, "list_my_notes");
  world.clock.advance(600);
  const second = app.call(NOTES, "list_my_notes");
  const responses = tokenResponses(world);
  return {
    summary: {
      requested_scopes: world
        .requestsTo(world.authServer.authorizationEndpoint)
        .map((e) => new URL(e.url).searchParams.get("scope")),
      granted_scopes: responses.map((e) => e.responseBody["scope"]),
      refresh_token_issued: responses.some((e) => "refresh_token" in e.responseBody),
      refresh_requests: world.log.filter((e) => e.form?.["grant_type"] === REFRESH_TOKEN).length,
      steps: app.steps,
      list_my_notes: [outcome(first), outcome(second)],
    },
    world,
  };
}

/**
 * TypeScript-only scenario: the notes server moves to tenant 2. Credentials are
 * keyed by issuer, so neither client sends tenant 1 credentials to tenant 2.
 * (The Python port goes on to register with CIMD and DCR.)
 */
export function credentialsByIssuer(): Scenario {
  const world = buildWorld({ withTenant2: true });
  world.moveResource(NOTES, TENANT2_ISSUER);
  const refused: Record<string, string> = {};
  for (const [name, run] of [
    ["desktop", () => desktop(world).call(NOTES, "list_my_notes")],
    ["indexer", () => indexer(world).call(NOTES, "index_stats")],
  ] as const) {
    try {
      run();
      refused[name] = "not refused";
    } catch (error) {
      refused[name] = error instanceof AuthorizationServerChanged ? error.name : String(error);
    }
  }
  const tenant2 = world.authServers.get(TENANT2_ISSUER);
  const touched = world.log.filter(
    (e) => e.pathUrl === tenant2?.authorizationEndpoint || e.pathUrl === tenant2?.tokenEndpoint,
  ).length;
  return { summary: { refused, tenant2_authorization_or_token_requests: touched }, world };
}

export const SCENARIOS: Record<string, () => Scenario> = {
  user_delegation: userDelegation,
  client_credentials: clientCredentials,
  enterprise_managed: enterpriseManaged,
  enterprise_policy: enterprisePolicy,
  extension_not_advertised: extensionNotAdvertised,
  pathful_discovery: pathfulDiscovery,
  refresh_declined: refreshDeclined,
  credentials_by_issuer: credentialsByIssuer,
};

export function buildSummary(): Json {
  return Object.fromEntries(Object.entries(SCENARIOS).map(([name, run]) => [name, run().summary]));
}
