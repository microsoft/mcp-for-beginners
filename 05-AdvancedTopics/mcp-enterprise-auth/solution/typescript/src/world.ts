/**
 * Wire the local IdP, MCP authorization servers, and two MCP servers into one in-memory world.
 *
 * TEACHING FIXTURE. Every "HTTP" request is a function call routed by host and
 * path. Nothing opens a socket. A request for any host this module doesn't own
 * throws `OfflineViolation`, so a test can prove no metadata came from outside.
 *
 * | Party                              | Identifier                        |
 * | ---------------------------------- | --------------------------------- |
 * | Enterprise IdP (root issuer)       | https://idp.example.com           |
 * | MCP AS, tenant 1 (pathful issuer)  | https://auth.example.com/tenant1  |
 * | MCP AS, tenant 2 (optional)        | https://auth.example.com/tenant2  |
 * | MCP server A                       | https://mcp.example.com/notes     |
 * | MCP server B                       | https://mcp.example.com/reports   |
 *
 * The identifiers, client IDs, and scopes match the Python fixtures, so the
 * committed HTTP transcripts describe both ports.
 */
import {
  AUTHORIZATION_CODE,
  CLIENT_CREDENTIALS,
  JWT_BEARER,
  McpAuthorizationServer,
  REFRESH_TOKEN,
} from "./authorization-server.js";
import { EnterpriseIdp, type User } from "./idp.js";
import { type Claims, FixedClock, ID_JAG_TYP, Signer } from "./jwt.js";
import { McpResourceServer } from "./resource-server.js";
import { type HttpResult, type Json, result } from "./wire.js";

export const IDP_ISSUER = "https://idp.example.com";
export const AS_ISSUER = "https://auth.example.com/tenant1";
export const TENANT2_ISSUER = "https://auth.example.com/tenant2";
export const NOTES = "https://mcp.example.com/notes";
export const REPORTS = "https://mcp.example.com/reports";
export const REDIRECT_URI = "https://client.example.com/callback";
export const LOCAL_HOSTS: ReadonlySet<string> = new Set([
  "idp.example.com",
  "auth.example.com",
  "mcp.example.com",
  "client.example.com",
]);

// Teaching-only credentials. They exist only in this process.
export const SSO_CLIENT_ID = "notes-agent-sso";
export const SSO_CLIENT_SECRET = "teaching-only-sso-secret";
export const DESKTOP_CLIENT_ID = "notes-desktop";
export const AGENT_CLIENT_ID = "notes-agent";
export const AGENT_CLIENT_SECRET = "teaching-only-agent-secret";
export const INDEXER_CLIENT_ID = "notes-indexer";
export const INDEXER_CLIENT_SECRET = "teaching-only-indexer-secret";
export const REPORT_BOT_CLIENT_ID = "nightly-report-bot";

// Configuration the tests use as independent ceilings when they audit for broadening.
export const RESOURCE_SCOPES: Readonly<Record<string, readonly string[]>> = {
  [NOTES]: ["notes:read", "notes:write"],
  [REPORTS]: ["reports:read"],
};
export const SERVICE_ALLOWANCES: Readonly<Record<string, Record<string, readonly string[]>>> = {
  [INDEXER_CLIENT_ID]: { [NOTES]: ["notes:read"] },
  [REPORT_BOT_CLIENT_ID]: { [REPORTS]: ["reports:read"] },
};
export const GROUP_SCOPES: Readonly<Record<string, readonly string[]>> = {
  finance: ["notes:read", "notes:write"],
  sales: ["notes:read"],
};

// Where tenant 1 serves its metadata. These literal strings are the three
// SEP-2351 candidates for AS_ISSUER, in the order a client tries them.
export const AS_METADATA_LOCATIONS = {
  "oauth-insert": "https://auth.example.com/.well-known/oauth-authorization-server/tenant1",
  "oidc-insert": "https://auth.example.com/.well-known/openid-configuration/tenant1",
  "oidc-append": "https://auth.example.com/tenant1/.well-known/openid-configuration",
} as const;
export type MetadataLocation = keyof typeof AS_METADATA_LOCATIONS;
export const TENANT2_METADATA_URL = "https://auth.example.com/.well-known/oauth-authorization-server/tenant2";
export const ROOT_DECOY_URL = "https://auth.example.com/.well-known/oauth-authorization-server";
export const IDP_METADATA_URL = "https://idp.example.com/.well-known/openid-configuration";

export class OfflineViolation extends Error {
  override name = "OfflineViolation";
}

export interface LoggedExchange {
  method: "GET" | "POST";
  url: string;
  pathUrl: string;
  headers: Record<string, string>;
  form: Record<string, string> | undefined;
  jsonBody: Json | undefined;
  status: number;
  responseBody: Json;
  responseHeaders: Record<string, string>;
}

/** What the clients need from the world: three HTTP-shaped calls. */
export interface Http {
  get(url: string, headers?: Record<string, string>): HttpResult;
  postForm(url: string, form: Record<string, string>, headers?: Record<string, string>): HttpResult;
  postJson(url: string, body: Json, headers?: Record<string, string>): HttpResult;
}

export interface WorldOptions {
  clock?: FixedClock;
  advertiseIdJag?: boolean;
  supportClientCredentials?: boolean;
  issueRefreshTokens?: boolean;
  includeIss?: boolean;
  metadataLocation?: MetadataLocation;
  rootDecoy?: boolean;
  advertiseClientCredentials?: boolean;
  withTenant2?: boolean;
}

function lowerCaseKeys(headers: Record<string, string> | undefined): Record<string, string> {
  return Object.fromEntries(Object.entries(headers ?? {}).map(([k, v]) => [k.toLowerCase(), v]));
}

/** Metadata for a different issuer at the host root. A client looking up the
 * pathful issuer must never fetch or use this document. */
function rootDecoyMetadata(): Json {
  return {
    issuer: "https://auth.example.com",
    authorization_endpoint: "https://auth.example.com/authorize",
    token_endpoint: "https://auth.example.com/token",
    response_types_supported: ["code"],
    scopes_supported: ["notes:read", "notes:write", "notes:admin"],
  };
}

export class World implements Http {
  readonly log: LoggedExchange[] = [];

  constructor(
    readonly clock: FixedClock,
    readonly idp: EnterpriseIdp,
    readonly authServers: Map<string, McpAuthorizationServer>,
    readonly servers: Map<string, McpResourceServer>,
    readonly reportBotKey: Signer,
    private readonly metadataLocation: MetadataLocation,
    private readonly rootDecoy: boolean,
  ) {}

  get authServer(): McpAuthorizationServer {
    return this.authServers.get(AS_ISSUER) as McpAuthorizationServer;
  }

  get users(): Record<string, User> {
    return this.idp.users;
  }

  metadataUrl(issuer: string): string {
    return issuer === AS_ISSUER ? AS_METADATA_LOCATIONS[this.metadataLocation] : TENANT2_METADATA_URL;
  }

  /**
   * Simulate an MCP server moving to another authorization server. Its
   * protected resource metadata then names the new issuer, and it only trusts
   * tokens from that issuer.
   */
  moveResource(resource: string, issuer: string): void {
    const server = this.servers.get(resource);
    const target = this.authServers.get(issuer);
    if (server === undefined || target === undefined) {
      throw new Error(`unknown resource ${resource} or issuer ${issuer}`);
    }
    server.asIssuer = issuer;
    server.asPublicKey = target.signer.publicKey;
  }

  requestsTo(url: string): LoggedExchange[] {
    return this.log.filter((entry) => entry.pathUrl === url);
  }

  get(url: string, headers?: Record<string, string>): HttpResult {
    return this.dispatch("GET", url, headers);
  }

  postForm(url: string, form: Record<string, string>, headers?: Record<string, string>): HttpResult {
    return this.dispatch("POST", url, headers, form);
  }

  postJson(url: string, body: Json, headers?: Record<string, string>): HttpResult {
    return this.dispatch("POST", url, headers, undefined, body);
  }

  dispatch(
    method: "GET" | "POST",
    url: string,
    headers?: Record<string, string>,
    form?: Record<string, string>,
    jsonBody?: Json,
  ): HttpResult {
    let parsed: URL;
    try {
      parsed = new URL(url);
    } catch {
      throw new OfflineViolation(`refusing to leave the local fixtures: ${url}`);
    }
    if (parsed.protocol !== "https:" || !LOCAL_HOSTS.has(parsed.hostname)) {
      throw new OfflineViolation(`refusing to leave the local fixtures: ${url}`);
    }
    const lowered = lowerCaseKeys(headers);
    const entry: LoggedExchange = {
      method,
      url,
      pathUrl: url.split("?", 1)[0] ?? url,
      headers: { ...lowered },
      form: form ? { ...form } : undefined,
      jsonBody,
      status: 0,
      responseBody: {},
      responseHeaders: {},
    };
    this.log.push(entry);
    const answer = this.route(method, parsed, lowered, form ?? {}, jsonBody ?? {});
    entry.status = answer.status;
    entry.responseBody = answer.body;
    entry.responseHeaders = answer.headers;
    return answer;
  }

  private route(
    method: "GET" | "POST",
    url: URL,
    headers: Record<string, string>,
    form: Record<string, string>,
    jsonBody: Json,
  ): HttpResult {
    const target = `${url.protocol}//${url.host}${url.pathname}`;
    const authorization = headers["authorization"];
    if (method === "GET") {
      if (target === IDP_METADATA_URL) {
        return result(200, this.idp.metadata());
      }
      if (this.rootDecoy && target === ROOT_DECOY_URL) {
        return result(200, rootDecoyMetadata());
      }
      for (const [issuer, authServer] of this.authServers) {
        if (target === this.metadataUrl(issuer)) {
          return result(200, authServer.metadata());
        }
        if (target === authServer.authorizationEndpoint) {
          const user = this.users[headers["x-fixture-user"] ?? ""];
          if (user === undefined) {
            return result(401, { error: "login_required" });
          }
          return authServer.authorize(Object.fromEntries(url.searchParams), user.sub);
        }
      }
      for (const server of this.servers.values()) {
        if (target === server.metadataUrl) {
          return result(200, server.protectedResourceMetadata());
        }
      }
    } else {
      if (target === this.idp.tokenEndpoint) {
        return this.idp.token(form, authorization);
      }
      for (const authServer of this.authServers.values()) {
        if (target === authServer.tokenEndpoint) {
          return authServer.token(form, authorization);
        }
      }
      const server = this.servers.get(target);
      if (server !== undefined) {
        return server.handle(headers, jsonBody);
      }
    }
    return result(404, { error: "not_found" });
  }
}

export function buildWorld(options: WorldOptions = {}): World {
  const clock = options.clock ?? new FixedClock();
  const users: Record<string, User> = {
    alice: { sub: "00u-alice", email: "alice@contoso.example", groups: ["finance"] },
    bob: { sub: "00u-bob", email: "bob@contoso.example", groups: ["sales"] },
  };
  const idp = new EnterpriseIdp({
    issuer: IDP_ISSUER,
    clock,
    users,
    clients: { [SSO_CLIENT_ID]: { clientId: SSO_CLIENT_ID, clientSecret: SSO_CLIENT_SECRET } },
    policies: [
      {
        idpClientId: SSO_CLIENT_ID,
        audience: AS_ISSUER,
        resources: [NOTES],
        clientIdAtResourceAs: AGENT_CLIENT_ID,
        scopesByGroup: { ...GROUP_SCOPES },
      },
    ],
  });
  const reportBotKey = new Signer(REPORT_BOT_CLIENT_ID, "report-bot-teaching-key");
  const userSubjects = Object.values(users).map((u) => u.sub);
  const tenant1 = new McpAuthorizationServer({
    issuer: AS_ISSUER,
    clock,
    clients: [
      {
        clientId: DESKTOP_CLIENT_ID,
        grantTypes: [AUTHORIZATION_CODE, REFRESH_TOKEN],
        auth: "none",
        redirectUris: [REDIRECT_URI],
      },
      { clientId: AGENT_CLIENT_ID, grantTypes: [JWT_BEARER], auth: "client_secret", secret: AGENT_CLIENT_SECRET },
      {
        clientId: INDEXER_CLIENT_ID,
        grantTypes: [CLIENT_CREDENTIALS],
        auth: "client_secret",
        secret: INDEXER_CLIENT_SECRET,
        serviceAllowance: { ...SERVICE_ALLOWANCES[INDEXER_CLIENT_ID] },
      },
      {
        clientId: REPORT_BOT_CLIENT_ID,
        grantTypes: [CLIENT_CREDENTIALS],
        auth: "private_key_jwt",
        publicKey: reportBotKey.publicKey,
        serviceAllowance: { ...SERVICE_ALLOWANCES[REPORT_BOT_CLIENT_ID] },
      },
    ],
    resources: { ...RESOURCE_SCOPES },
    trustedIdps: { [IDP_ISSUER]: idp.signer.publicKey },
    userSubjects,
    advertiseIdJag: options.advertiseIdJag ?? true,
    supportClientCredentials: options.supportClientCredentials ?? true,
    issueRefreshTokens: options.issueRefreshTokens ?? false,
    includeIss: options.includeIss ?? true,
  });
  const authServers = new Map([[AS_ISSUER, tenant1]]);
  if (options.withTenant2) {
    // A second tenant with no pre-registered clients that doesn't trust the
    // enterprise IdP. The Python port also gives it CIMD and DCR.
    authServers.set(
      TENANT2_ISSUER,
      new McpAuthorizationServer({
        issuer: TENANT2_ISSUER,
        clock,
        clients: [],
        resources: { ...RESOURCE_SCOPES },
        trustedIdps: {},
        userSubjects,
        advertiseIdJag: false,
        supportClientCredentials: false,
      }),
    );
  }
  const servers = new Map([
    [
      NOTES,
      new McpResourceServer({
        resource: NOTES,
        asIssuer: AS_ISSUER,
        asPublicKey: tenant1.signer.publicKey,
        clock,
        tools: [
          { name: "list_my_notes", scope: "notes:read", actsForUser: true },
          { name: "create_note", scope: "notes:write", actsForUser: true },
          { name: "index_stats", scope: "notes:read", actsForUser: false },
        ],
        challengeScope: "notes:read",
      }),
    ],
    [
      REPORTS,
      new McpResourceServer({
        resource: REPORTS,
        asIssuer: AS_ISSUER,
        asPublicKey: tenant1.signer.publicKey,
        clock,
        tools: [{ name: "nightly_summary", scope: "reports:read", actsForUser: false }],
        challengeScope: "reports:read",
        advertiseClientCredentials: options.advertiseClientCredentials ?? true,
      }),
    ],
  ]);
  return new World(
    clock,
    idp,
    authServers,
    servers,
    reportBotKey,
    options.metadataLocation ?? "oauth-insert",
    options.rootDecoy ?? false,
  );
}

/**
 * Negative-test helper: sign an ID-JAG directly with the IdP's key.
 *
 * This simulates a misconfigured (or compromised) IdP so tests can prove the MCP
 * authorization server checks each claim itself. Pass `null` to omit a claim.
 */
export function mintIdJag(
  world: World,
  overrides: Record<string, unknown> = {},
  options: { username?: string; signer?: Signer; typ?: string } = {},
): string {
  const user = world.users[options.username ?? "alice"];
  if (user === undefined) {
    throw new Error("unknown fixture user");
  }
  const now = world.clock.now();
  const claims: Claims = {
    iss: IDP_ISSUER,
    sub: user.sub,
    aud: AS_ISSUER,
    client_id: AGENT_CLIENT_ID,
    jti: world.idp.signer.nextJti("forged"),
    iat: now,
    exp: now + 300,
    scope: "notes:read",
    resource: NOTES,
    ...overrides,
  };
  const kept = Object.fromEntries(Object.entries(claims).filter(([, value]) => value !== null));
  return (options.signer ?? world.idp.signer).sign(kept, options.typ ?? ID_JAG_TYP);
}
