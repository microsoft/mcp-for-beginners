/**
 * Client-side logic for the three ways an MCP client gets an access token.
 *
 * TEACHING CODE. It talks to the local fixtures through the in-memory `Http`
 * interface in world.ts.
 *
 * 1. User delegation: authorization code + PKCE + resource indicator (MCP core).
 * 2. Service identity: OAuth client credentials extension (SEP-1046).
 * 3. Enterprise-managed user delegation: ID-JAG exchange (SEP-990).
 *
 * Normative sources are cited inline. Comments marked "practice" are this lab's
 * choices, not protocol requirements.
 */
import { randomBytes } from "node:crypto";
import {
  AUTHORIZATION_CODE,
  CLIENT_ASSERTION_TYPE,
  CLIENT_CREDENTIALS,
  ID_JAG_PROFILE,
  JWT_BEARER,
  OFFLINE_ACCESS,
  REFRESH_TOKEN,
  s256,
} from "./authorization-server.js";
import { DiscoveryError, discoverAuthorizationServer, protectedResourceMetadataUrls } from "./discovery.js";
import { ID_JAG_TOKEN_TYPE, ID_TOKEN_TYPE, TOKEN_EXCHANGE } from "./idp.js";
import { CLIENT_ASSERTION_TYP, type Clock, type Signer } from "./jwt.js";
import type { Http } from "./world.js";
import { type HttpResult, type Json, basicAuth, isSubset, joinScopes, scopes } from "./wire.js";

export const EMA_EXTENSION = "io.modelcontextprotocol/enterprise-managed-authorization";
export const CC_EXTENSION = "io.modelcontextprotocol/oauth-client-credentials";
export const CLIENT_CAPABILITIES_META = "io.modelcontextprotocol/clientCapabilities";
export const CLIENT_INFO_META = "io.modelcontextprotocol/clientInfo";
export const PROTOCOL_VERSION_META = "io.modelcontextprotocol/protocolVersion";
export const PROTOCOL_VERSION = "2026-07-28";
export const CLIENT_INFO = { name: "enterprise-auth-lab", version: "1.0.0" };
export const EXPIRY_MARGIN = 30;

export class AuthError extends Error {
  override name = "AuthError";
}

/** The authorization server doesn't advertise what this flow needs. */
export class ExtensionUnavailable extends AuthError {
  override name = "ExtensionUnavailable";
}

/**
 * RFC 9207: the authorization response didn't come from the expected issuer.
 * The message never repeats values from the response, because an attacker may control them.
 */
export class MixUpDetected extends AuthError {
  override name = "MixUpDetected";
}

/** The authorization endpoint didn't return a usable code. */
export class AuthorizationFailed extends AuthError {
  override name = "AuthorizationFailed";
}

export class TokenRequestFailed extends AuthError {
  override name = "TokenRequestFailed";
  readonly status: number;
  readonly error: unknown;

  constructor(answer: HttpResult) {
    super(`token request failed: HTTP ${answer.status} ${String(answer.body["error"])}`);
    this.status = answer.status;
    this.error = answer.body["error"];
  }
}

/** Credentials exist only for a different authorization server than the one now in use. */
export class AuthorizationServerChanged extends AuthError {
  override name = "AuthorizationServerChanged";
}

/** No registration option applies, so the user must enter client details. */
export class RegistrationUnavailable extends AuthError {
  override name = "RegistrationUnavailable";
}

// ----- Shared helpers -----

export function parseWwwAuthenticate(header: string | undefined): Record<string, string> {
  const params: Record<string, string> = {};
  for (const match of (header ?? "").matchAll(/(\w+)="([^"]*)"/g)) {
    params[match[1] as string] = match[2] as string;
  }
  return params;
}

/** MCP step-up (SEP-2350): request what you asked for before plus what's challenged. */
export function unionScopes(previous: readonly string[], extra: readonly string[]): string[] {
  return [...previous, ...extra.filter((s) => !previous.includes(s))];
}

/**
 * Headers and body for a self-contained `tools/call` over Streamable HTTP.
 *
 * MCP 2026-07-28 has no initialize handshake: each request carries its protocol
 * version, client info, and client capabilities in `_meta`, and the transport
 * mirrors the version, method, and tool name into headers.
 * https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#request-metadata
 */
export function toolCallRequest(name: string, extensions: readonly string[] = []): { headers: Record<string, string>; body: Json } {
  const capabilities: Json = {};
  if (extensions.length > 0) {
    // Clients declare the extensions they use in their capabilities.
    capabilities["extensions"] = Object.fromEntries(extensions.map((e) => [e, {}]));
  }
  return {
    headers: {
      Accept: "application/json, text/event-stream",
      "MCP-Protocol-Version": PROTOCOL_VERSION,
      "Mcp-Method": "tools/call",
      "Mcp-Name": name,
    },
    body: {
      jsonrpc: "2.0",
      id: 1,
      method: "tools/call",
      params: {
        name,
        arguments: {},
        _meta: {
          [PROTOCOL_VERSION_META]: PROTOCOL_VERSION,
          [CLIENT_INFO_META]: CLIENT_INFO,
          [CLIENT_CAPABILITIES_META]: capabilities,
        },
      },
    },
  };
}

export function callTool(
  http: Http,
  resource: string,
  name: string,
  accessToken?: string,
  extensions: readonly string[] = [],
): HttpResult {
  const { headers, body } = toolCallRequest(name, extensions);
  if (accessToken) {
    headers["Authorization"] = `Bearer ${accessToken}`;
  }
  return http.postJson(resource, body, headers);
}

export interface Discovery {
  resource: string;
  challengeScopes: string[];
  resourceMetadata: Json;
  issuer: string;
  metadataUrl: string;
  metadata: Json;
}

/** 401 challenge -> protected resource metadata (RFC 9728) -> AS metadata (SEP-2351). */
export function discover(http: Http, resource: string, challenge: HttpResult): Discovery {
  const params = parseWwwAuthenticate(challenge.headers["www-authenticate"]);
  let resourceMetadata: Json | undefined;
  for (const url of protectedResourceMetadataUrls(resource, params["resource_metadata"])) {
    const answer = http.get(url);
    if (answer.status === 200) {
      resourceMetadata = answer.body;
      break;
    }
  }
  if (resourceMetadata === undefined) {
    throw new DiscoveryError(`no protected resource metadata for ${resource}`);
  }
  // RFC 9728 section 3.3: `resource` MUST be the resource the client called.
  if (resourceMetadata["resource"] !== resource) {
    throw new DiscoveryError("protected resource metadata names a different resource");
  }
  const servers = resourceMetadata["authorization_servers"];
  const issuer = Array.isArray(servers) && typeof servers[0] === "string" ? servers[0] : undefined;
  if (issuer === undefined) {
    throw new DiscoveryError("protected resource metadata names no authorization server");
  }
  const { url, metadata } = discoverAuthorizationServer(issuer, (u) => http.get(u));
  return { resource, challengeScopes: scopes(params["scope"]), resourceMetadata, issuer, metadataUrl: url, metadata };
}

function list(value: unknown): string[] {
  return Array.isArray(value) ? value.filter((v): v is string => typeof v === "string") : [];
}

/** Pick scopes like the MCP SDKs: challenge first, then resource metadata. */
export function selectScopes(discovery: Discovery, wantRefresh: boolean): string[] {
  let chosen = discovery.challengeScopes.length > 0 ? discovery.challengeScopes : list(discovery.resourceMetadata["scopes_supported"]);
  // MCP 2026-07-28 (SEP-2207): a client MAY add offline_access when the AS
  // lists it in scopes_supported. That's a request, not a guarantee.
  if (wantRefresh && list(discovery.metadata["scopes_supported"]).includes(OFFLINE_ACCESS)) {
    chosen = unionScopes(chosen, [OFFLINE_ACCESS]);
  }
  return chosen;
}

/** RFC 9207 section 2.4. Run this before acting on any other response value, including `error`. */
export function checkAuthorizationResponse(
  params: Record<string, string>,
  expectedIssuer: string,
  issParameterSupported: boolean,
): void {
  const iss = params["iss"];
  if (iss === undefined) {
    if (issParameterSupported) {
      throw new MixUpDetected("the authorization server advertises `iss`, but the response has none");
    }
    return;
  }
  // Simple string comparison, with no normalization (RFC 9207 section 2.4).
  if (iss !== expectedIssuer) {
    throw new MixUpDetected("`iss` doesn't match the authorization server this request was sent to");
  }
}

/**
 * Use EMA when the AS advertises the ID-JAG profile, else fall back to core user delegation.
 * Extensions are opt-in. When one isn't supported, a client falls back to core
 * protocol behavior, or fails with an error if the extension is mandatory.
 */
export function chooseUserFlow(asMetadata: Json, requireEma = false): "id-jag" | typeof AUTHORIZATION_CODE {
  const grants = list(asMetadata["grant_types_supported"]);
  const profiles = list(asMetadata["authorization_grant_profiles_supported"]);
  if (grants.includes(JWT_BEARER) && profiles.includes(ID_JAG_PROFILE)) {
    return "id-jag";
  }
  if (requireEma) {
    throw new ExtensionUnavailable("the authorization server doesn't advertise the ID-JAG grant profile");
  }
  return AUTHORIZATION_CODE;
}

// ----- Client registration, keyed by authorization server issuer -----

export interface ClientRegistration {
  issuer: string;
  clientId: string;
  source: "pre-registered";
}

/**
 * Client registrations keyed by the AS `issuer` (MCP client registration).
 * A client MUST NOT reuse credentials from a different authorization server.
 */
export class CredentialStore {
  private readonly byIssuer = new Map<string, ClientRegistration>();

  constructor(registrations: readonly ClientRegistration[] = []) {
    for (const registration of registrations) {
      this.byIssuer.set(registration.issuer, registration);
    }
  }

  get(issuer: string): ClientRegistration | undefined {
    return this.byIssuer.get(issuer);
  }

  entries(): ClientRegistration[] {
    return [...this.byIssuer.values()];
  }
}

/**
 * Pick a client ID for this authorization server. This port only has
 * pre-registered clients; the Python port also shows CIMD and deprecated DCR.
 */
export function resolveRegistration(asMetadata: Json, store: CredentialStore): ClientRegistration {
  const issuer = String(asMetadata["issuer"]);
  const existing = store.get(issuer);
  if (existing !== undefined) {
    return existing;
  }
  const stale = store.entries()[0];
  if (stale !== undefined) {
    // SHOULD surface an error rather than try mismatched pre-registered credentials.
    throw new AuthorizationServerChanged(
      `client credentials are registered with ${stale.issuer}, but this MCP server now uses ${issuer}`,
    );
  }
  throw new RegistrationUnavailable(`no way to register with ${issuer}; ask the user for client information`);
}

// ----- Tokens the client holds -----

export interface Grant {
  discovery: Discovery;
  clientId: string;
  accessToken: string;
  scopes: string[];
  requested: string[];
  expiresAt: number;
  refreshToken?: string;
}

function insufficientScope(answer: HttpResult): string[] | undefined {
  if (answer.status !== 403) {
    return undefined;
  }
  const params = parseWwwAuthenticate(answer.headers["www-authenticate"]);
  return params["error"] === "insufficient_scope" ? scopes(params["scope"]) : undefined;
}

function randomToken(bytes: number): string {
  return randomBytes(bytes).toString("base64url");
}

export interface UserDelegationOptions {
  username: string;
  redirectUri: string;
  store: CredentialStore;
  wantRefresh?: boolean;
}

/** A desktop app that a user signs in to (authorization code + PKCE). */
export class UserDelegationClient {
  readonly grants = new Map<string, Grant>();
  readonly steps: string[] = [];
  readonly username: string;
  readonly redirectUri: string;
  readonly store: CredentialStore;
  private readonly wantRefresh: boolean;

  constructor(
    private readonly http: Http,
    private readonly clock: Clock,
    options: UserDelegationOptions,
  ) {
    this.username = options.username;
    this.redirectUri = options.redirectUri;
    this.store = options.store;
    this.wantRefresh = options.wantRefresh ?? false;
  }

  call(resource: string, tool: string): HttpResult {
    let grant = this.grants.has(resource) ? this.ensureAccess(resource) : undefined;
    let answer = callTool(this.http, resource, tool, grant?.accessToken);
    if (answer.status === 401) {
      this.grants.delete(resource);
      const discovery = discover(this.http, resource, answer);
      grant = this.authorize(discovery, selectScopes(discovery, this.wantRefresh));
      answer = callTool(this.http, resource, tool, grant.accessToken);
    }
    const needed = insufficientScope(answer);
    if (needed !== undefined && grant !== undefined) {
      this.steps.push("step-up");
      grant = this.authorize(grant.discovery, unionScopes(grant.requested, needed));
      answer = callTool(this.http, resource, tool, grant.accessToken);
    }
    return answer;
  }

  authorize(discovery: Discovery, requested: string[]): Grant {
    const metadata = discovery.metadata;
    const registration = resolveRegistration(metadata, this.store);
    this.steps.push(`authorize:${registration.source}`);
    const verifier = randomToken(48);
    const state = randomToken(16);
    const query = new URLSearchParams({
      response_type: "code",
      client_id: registration.clientId,
      redirect_uri: this.redirectUri,
      scope: joinScopes(requested),
      state,
      code_challenge: s256(verifier),
      code_challenge_method: "S256",
      // MCP core: clients MUST include the resource parameter (RFC 8707).
      resource: discovery.resource,
    });
    const answer = this.http.get(`${String(metadata["authorization_endpoint"])}?${query.toString()}`, {
      "X-Fixture-User": this.username,
    });
    const location = answer.headers["location"] ?? "";
    if (answer.status !== 302 || location.split("?", 1)[0] !== this.redirectUri) {
      throw new AuthorizationFailed(`authorization endpoint answered HTTP ${answer.status}`);
    }
    const response = Object.fromEntries(new URL(location).searchParams);
    return this.finish(discovery, registration, response, state, verifier, requested);
  }

  finish(
    discovery: Discovery,
    registration: ClientRegistration,
    response: Record<string, string>,
    state: string,
    verifier: string,
    requested: string[],
  ): Grant {
    if (response["state"] !== state) {
      throw new AuthorizationFailed("state doesn't match this authorization request");
    }
    checkAuthorizationResponse(
      response,
      String(discovery.metadata["issuer"]),
      discovery.metadata["authorization_response_iss_parameter_supported"] === true,
    );
    const code = response["code"];
    if (response["error"] !== undefined || code === undefined) {
      throw new AuthorizationFailed(`authorization failed: ${response["error"] ?? "no code"}`);
    }
    const answer = this.http.postForm(String(discovery.metadata["token_endpoint"]), {
      grant_type: AUTHORIZATION_CODE,
      code,
      redirect_uri: this.redirectUri,
      code_verifier: verifier,
      client_id: registration.clientId,
      resource: discovery.resource,
    });
    return this.keep(discovery, registration.clientId, answer, requested);
  }

  ensureAccess(resource: string): Grant {
    const grant = this.grants.get(resource) as Grant;
    if (this.clock.now() < grant.expiresAt - EXPIRY_MARGIN) {
      return grant;
    }
    if (grant.refreshToken !== undefined) {
      try {
        return this.refresh(resource);
      } catch (error) {
        if (!(error instanceof TokenRequestFailed)) {
          throw error;
        }
      }
    }
    // MCP 2026-07-28 (SEP-2207): clients MUST NOT assume a refresh token.
    // Without one, authorize again with the scopes first requested: no more.
    this.steps.push("reauthorize");
    return this.authorize(grant.discovery, grant.requested);
  }

  refresh(resource: string, scope?: string[]): Grant {
    const grant = this.grants.get(resource);
    if (grant?.refreshToken === undefined) {
      throw new AuthError("no refresh token was issued");
    }
    this.steps.push("refresh");
    const form: Record<string, string> = {
      grant_type: REFRESH_TOKEN,
      refresh_token: grant.refreshToken,
      client_id: grant.clientId,
      resource,
    };
    if (scope !== undefined) {
      form["scope"] = joinScopes(scope);
    }
    const answer = this.http.postForm(String(grant.discovery.metadata["token_endpoint"]), form);
    return this.keep(grant.discovery, grant.clientId, answer, grant.requested);
  }

  private keep(discovery: Discovery, clientId: string, answer: HttpResult, requested: string[]): Grant {
    if (answer.status !== 200) {
      throw new TokenRequestFailed(answer);
    }
    const body = answer.body;
    const granted = scopes(body["scope"]);
    const grant: Grant = {
      discovery,
      clientId,
      accessToken: String(body["access_token"]),
      scopes: granted.length > 0 ? granted : requested.filter((s) => s !== OFFLINE_ACCESS),
      requested: [...requested],
      expiresAt: this.clock.now() + Number(body["expires_in"] ?? 0),
    };
    if (typeof body["refresh_token"] === "string") {
      grant.refreshToken = body["refresh_token"];
    }
    this.grants.set(discovery.resource, grant);
    return grant;
  }
}

export interface ServiceClientOptions {
  clientId: string;
  expectedIssuer: string;
  secret?: string;
  signer?: Signer;
}

/** A background service that acts as itself (client credentials extension). */
export class ServiceClient {
  readonly grants = new Map<string, Grant>();
  private readonly clientId: string;
  private readonly expectedIssuer: string;
  private readonly secret: string | undefined;
  private readonly signer: Signer | undefined;

  constructor(
    private readonly http: Http,
    private readonly clock: Clock,
    options: ServiceClientOptions,
  ) {
    if ((options.secret === undefined) === (options.signer === undefined)) {
      throw new Error("pass exactly one of secret or signer");
    }
    this.clientId = options.clientId;
    // Credentials belong to one authorization server, so pin its issuer.
    this.expectedIssuer = options.expectedIssuer;
    this.secret = options.secret;
    this.signer = options.signer;
  }

  call(resource: string, tool: string): HttpResult {
    const grant = this.grants.get(resource);
    if (grant !== undefined && this.clock.now() < grant.expiresAt - EXPIRY_MARGIN) {
      const answer = callTool(this.http, resource, tool, grant.accessToken, [CC_EXTENSION]);
      if (answer.status !== 401) {
        return answer;
      }
    }
    const probe = callTool(this.http, resource, tool, undefined, [CC_EXTENSION]);
    if (probe.status !== 401) {
      return probe;
    }
    const fresh = this.requestToken(discover(this.http, resource, probe));
    return callTool(this.http, resource, tool, fresh.accessToken, [CC_EXTENSION]);
  }

  requestToken(discovery: Discovery): Grant {
    const metadata = discovery.metadata;
    if (metadata["issuer"] !== this.expectedIssuer) {
      throw new AuthorizationServerChanged(
        `${this.clientId} is registered with ${this.expectedIssuer}, not ${String(metadata["issuer"])}`,
      );
    }
    if (!list(metadata["grant_types_supported"]).includes(CLIENT_CREDENTIALS)) {
      // A service has no user, so there's no core flow to fall back to.
      throw new ExtensionUnavailable("the authorization server doesn't support client_credentials");
    }
    const requested = discovery.challengeScopes;
    const form: Record<string, string> = { grant_type: CLIENT_CREDENTIALS, resource: discovery.resource };
    if (requested.length > 0) {
      form["scope"] = joinScopes(requested);
    }
    const headers: Record<string, string> = {};
    if (this.signer !== undefined) {
      const now = this.clock.now();
      // Client credentials extension and RFC 10070 section 4: iss and sub are
      // the client ID, and aud is the AS issuer identifier as its only value.
      form["client_assertion_type"] = CLIENT_ASSERTION_TYPE;
      form["client_assertion"] = this.signer.sign(
        {
          iss: this.clientId,
          sub: this.clientId,
          aud: metadata["issuer"],
          iat: now,
          exp: now + 120,
          jti: this.signer.nextJti("ca"),
        },
        CLIENT_ASSERTION_TYP,
      );
    } else {
      headers["Authorization"] = basicAuth(this.clientId, this.secret as string);
    }
    const answer = this.http.postForm(String(metadata["token_endpoint"]), form, headers);
    if (answer.status !== 200) {
      throw new TokenRequestFailed(answer);
    }
    const grant: Grant = {
      discovery,
      clientId: this.clientId,
      accessToken: String(answer.body["access_token"]),
      scopes: scopes(answer.body["scope"]),
      requested: [...requested],
      expiresAt: this.clock.now() + Number(answer.body["expires_in"] ?? 0),
    };
    this.grants.set(discovery.resource, grant);
    return grant;
  }
}

export interface EmaClientOptions {
  idpIssuer: string;
  ssoClientId: string;
  ssoClientSecret: string;
  clientId: string;
  clientSecret: string;
  idToken: () => string;
  fallback?: UserDelegationClient;
  requireEma?: boolean;
}

/** An AI agent that the enterprise IdP vouches for (Enterprise-Managed Authorization). */
export class EmaClient {
  readonly grants = new Map<string, Grant>();
  readonly steps: string[] = [];
  private idpMetadata: Json | undefined;

  constructor(
    private readonly http: Http,
    private readonly clock: Clock,
    private readonly options: EmaClientOptions,
  ) {}

  call(resource: string, tool: string): HttpResult {
    const ext = [EMA_EXTENSION];
    let grant = this.grants.has(resource) ? this.ensureAccess(resource) : undefined;
    let answer = callTool(this.http, resource, tool, grant?.accessToken, ext);
    if (answer.status === 401) {
      this.grants.delete(resource);
      const discovery = discover(this.http, resource, answer);
      if (chooseUserFlow(discovery.metadata, this.options.requireEma ?? false) !== "id-jag") {
        if (this.options.fallback === undefined) {
          throw new ExtensionUnavailable("no ID-JAG support and no fallback client configured");
        }
        this.steps.push("fallback:authorization_code");
        return this.options.fallback.call(resource, tool);
      }
      const requested =
        discovery.challengeScopes.length > 0 ? discovery.challengeScopes : list(discovery.resourceMetadata["scopes_supported"]);
      grant = this.obtain(discovery, requested);
      answer = callTool(this.http, resource, tool, grant.accessToken, ext);
    }
    const needed = insufficientScope(answer);
    if (needed !== undefined && grant !== undefined) {
      this.steps.push("step-up");
      grant = this.obtain(grant.discovery, unionScopes(grant.requested, needed));
      if (!isSubset(needed, grant.scopes)) {
        // Enterprise policy didn't grant it. Stop; asking again won't help.
        return answer;
      }
      answer = callTool(this.http, resource, tool, grant.accessToken, ext);
    }
    return answer;
  }

  ensureAccess(resource: string): Grant {
    const grant = this.grants.get(resource) as Grant;
    if (this.clock.now() < grant.expiresAt - EXPIRY_MARGIN) {
      return grant;
    }
    // ID-JAG section 4.4.3: no refresh token; get a fresh ID-JAG instead.
    this.steps.push("new-id-jag");
    return this.obtain(grant.discovery, grant.requested);
  }

  obtain(discovery: Discovery, requested: string[]): Grant {
    const { idJag, jagScopes } = this.exchange(discovery, requested);
    return this.redeem(discovery, idJag, jagScopes, requested);
  }

  /** Leg 1, at the enterprise IdP: RFC 8693 token exchange for an ID-JAG. */
  exchange(discovery: Discovery, requested: string[]): { idJag: string; jagScopes: string[] } {
    this.steps.push("token-exchange");
    if (this.idpMetadata === undefined) {
      // The IdP issuer is configuration (the enterprise's own IdP), not discovered from the MCP server.
      this.idpMetadata = discoverAuthorizationServer(this.options.idpIssuer, (u) => this.http.get(u)).metadata;
    }
    const idpMetadata = this.idpMetadata;
    if (!list(idpMetadata["identity_chaining_requested_token_types_supported"]).includes(ID_JAG_TOKEN_TYPE)) {
      throw new ExtensionUnavailable("the enterprise IdP doesn't advertise ID-JAG issuance");
    }
    const answer = this.http.postForm(
      String(idpMetadata["token_endpoint"]),
      {
        grant_type: TOKEN_EXCHANGE,
        requested_token_type: ID_JAG_TOKEN_TYPE,
        // EMA: audience MUST be the MCP authorization server's issuer.
        audience: String(discovery.metadata["issuer"]),
        resource: discovery.resource,
        scope: joinScopes(requested),
        subject_token: this.options.idToken(),
        subject_token_type: ID_TOKEN_TYPE,
      },
      { Authorization: basicAuth(this.options.ssoClientId, this.options.ssoClientSecret) },
    );
    if (answer.status !== 200 || answer.body["issued_token_type"] !== ID_JAG_TOKEN_TYPE) {
      throw new TokenRequestFailed(answer);
    }
    const granted = scopes(answer.body["scope"]);
    return { idJag: String(answer.body["access_token"]), jagScopes: granted.length > 0 ? granted : requested };
  }

  /** Leg 2, at the MCP authorization server: RFC 7523 JWT bearer grant. */
  redeem(discovery: Discovery, idJag: string, jagScopes: string[], requested: string[]): Grant {
    this.steps.push("jwt-bearer");
    const answer = this.http.postForm(
      String(discovery.metadata["token_endpoint"]),
      { grant_type: JWT_BEARER, assertion: idJag, resource: discovery.resource, scope: joinScopes(jagScopes) },
      { Authorization: basicAuth(this.options.clientId, this.options.clientSecret) },
    );
    if (answer.status !== 200) {
      throw new TokenRequestFailed(answer);
    }
    const grant: Grant = {
      discovery,
      clientId: this.options.clientId,
      accessToken: String(answer.body["access_token"]),
      scopes: scopes(answer.body["scope"]),
      requested: [...requested],
      expiresAt: this.clock.now() + Number(answer.body["expires_in"] ?? 0),
    };
    this.grants.set(discovery.resource, grant);
    return grant;
  }
}
