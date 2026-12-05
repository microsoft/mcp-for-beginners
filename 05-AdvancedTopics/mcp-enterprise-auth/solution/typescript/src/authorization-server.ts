/**
 * A local MCP authorization server (AS) fixture with a pathful issuer.
 *
 * TEACHING FIXTURE, NOT A PRODUCTION AUTHORIZATION SERVER. It issues RFC 9068
 * JWT access tokens for MCP servers and supports four grants:
 *
 * - `authorization_code` with PKCE S256 and a resource indicator: a user delegates
 *   access to a desktop app (MCP core authorization).
 * - `refresh_token`: only when `issueRefreshTokens` is true. The default fixture
 *   advertises `offline_access` and the refresh grant but declines to issue one.
 * - `client_credentials`: a service acts as itself (OAuth client credentials
 *   extension, SEP-1046), with a client secret or `private_key_jwt`.
 * - `urn:ietf:params:oauth:grant-type:jwt-bearer` with an ID-JAG: an enterprise
 *   IdP vouches for a user (Enterprise-Managed Authorization, SEP-990).
 *
 * Clients are pre-registered. The Python fixture also shows Client ID Metadata
 * Documents and deprecated Dynamic Client Registration; this port doesn't.
 *
 * Sources are cited next to each check. Comments marked "practice" are this
 * lab's choices, not protocol requirements.
 */
import { createHash, type KeyObject } from "node:crypto";
import {
  ACCESS_TOKEN_TYP,
  ALGORITHM,
  CLIENT_ASSERTION_TYPS,
  type Claims,
  type Clock,
  ID_JAG_TYP,
  InvalidJwt,
  Signer,
  audienceIs,
  isCurrent,
  unverifiedClaims,
  verifyJwt,
} from "./jwt.js";
import {
  type HttpResult,
  type Json,
  clientCredentialsFrom,
  isSubset,
  joinScopes,
  oauthError,
  result,
  scopes,
  tokenResponse,
} from "./wire.js";

export const AUTHORIZATION_CODE = "authorization_code";
export const REFRESH_TOKEN = "refresh_token";
export const CLIENT_CREDENTIALS = "client_credentials";
export const JWT_BEARER = "urn:ietf:params:oauth:grant-type:jwt-bearer";
export const ID_JAG_PROFILE = "urn:ietf:params:oauth:grant-profile:id-jag";
export const CLIENT_ASSERTION_TYPE = "urn:ietf:params:oauth:client-assertion-type:jwt-bearer";
export const OFFLINE_ACCESS = "offline_access";

export const ACCESS_TOKEN_LIFETIME = 600;
export const CODE_LIFETIME = 60;
export const CLIENT_ASSERTION_MAX_LIFETIME = 300;

/** A pre-registered client. */
export interface RegisteredClient {
  clientId: string;
  grantTypes: readonly string[];
  auth: "none" | "client_secret" | "private_key_jwt";
  secret?: string;
  publicKey?: KeyObject;
  redirectUris?: readonly string[];
  /** For client_credentials only: resource -> scopes the service may hold for itself. */
  serviceAllowance?: Record<string, readonly string[]>;
}

interface PendingCode {
  clientId: string;
  redirectUri: string;
  codeChallenge: string;
  resource: string;
  scopes: string[];
  subject: string;
  expiresAt: number;
}

interface RefreshGrant {
  clientId: string;
  subject: string;
  resource: string;
  // The ceiling for every refresh: RFC 6749 section 6 forbids adding scopes.
  scopes: string[];
}

export function s256(verifier: string): string {
  return createHash("sha256").update(verifier).digest("base64url");
}

export interface AuthorizationServerOptions {
  issuer: string;
  clock: Clock;
  clients: RegisteredClient[];
  resources: Record<string, readonly string[]>;
  trustedIdps: Record<string, KeyObject>;
  userSubjects: readonly string[];
  advertiseIdJag?: boolean;
  supportClientCredentials?: boolean;
  issueRefreshTokens?: boolean;
  includeIss?: boolean;
}

type Authenticated = { client: RegisteredClient; failure?: undefined } | { client?: undefined; failure: HttpResult };

export class McpAuthorizationServer {
  readonly issuer: string;
  readonly signer: Signer;
  readonly resources: Record<string, readonly string[]>;
  readonly advertiseIdJag: boolean;
  readonly supportClientCredentials: boolean;
  readonly issueRefreshTokens: boolean;
  readonly includeIss: boolean;
  private readonly clock: Clock;
  private readonly clients: Map<string, RegisteredClient>;
  private readonly trustedIdps: Record<string, KeyObject>;
  private readonly codes = new Map<string, PendingCode>();
  private readonly refreshGrants = new Map<string, RefreshGrant>();
  private readonly seenAssertionIds = new Set<string>();

  constructor(options: AuthorizationServerOptions) {
    const collisions = options.clients.map((c) => c.clientId).filter((id) => options.userSubjects.includes(id));
    if (collisions.length > 0) {
      // RFC 9068 section 5: when `sub` can be a client_id, the AS should stop a
      // client_id from colliding with a user's subject.
      throw new Error(`client_id values collide with user subjects: ${collisions.join(", ")}`);
    }
    this.issuer = options.issuer;
    this.clock = options.clock;
    this.signer = new Signer(options.issuer, "as-teaching-key");
    this.clients = new Map(options.clients.map((c) => [c.clientId, c]));
    this.resources = options.resources;
    this.trustedIdps = options.trustedIdps;
    this.advertiseIdJag = options.advertiseIdJag ?? true;
    this.supportClientCredentials = options.supportClientCredentials ?? true;
    this.issueRefreshTokens = options.issueRefreshTokens ?? false;
    this.includeIss = options.includeIss ?? true;
  }

  get tokenEndpoint(): string {
    return `${this.issuer}/token`;
  }

  get authorizationEndpoint(): string {
    return `${this.issuer}/authorize`;
  }

  /** RFC 8414 metadata. `issuer` is the pathful identifier, not the host root. */
  metadata(): Json {
    // Advertising the refresh grant and offline_access doesn't promise a
    // refresh token. MCP 2026-07-28 says clients MUST NOT assume one (SEP-2207).
    const grants = [AUTHORIZATION_CODE, REFRESH_TOKEN];
    if (this.supportClientCredentials) {
      grants.push(CLIENT_CREDENTIALS);
    }
    if (this.advertiseIdJag) {
      grants.push(JWT_BEARER);
    }
    const allScopes = [...new Set(Object.values(this.resources).flat())].sort();
    const metadata: Json = {
      issuer: this.issuer,
      authorization_endpoint: this.authorizationEndpoint,
      token_endpoint: this.tokenEndpoint,
      response_types_supported: ["code"],
      grant_types_supported: grants,
      token_endpoint_auth_methods_supported: ["none", "client_secret_basic", "client_secret_post", "private_key_jwt"],
      token_endpoint_auth_signing_alg_values_supported: [ALGORITHM],
      code_challenge_methods_supported: ["S256"],
      scopes_supported: [...allScopes, OFFLINE_ACCESS],
      authorization_response_iss_parameter_supported: this.includeIss,
    };
    if (this.advertiseIdJag) {
      // ID-JAG draft section 7.2: the AS advertises the ID-JAG grant profile.
      metadata["authorization_grant_profiles_supported"] = [ID_JAG_PROFILE];
    }
    return metadata;
  }

  // ----- Authorization endpoint (user delegation) -----

  /** Fixture authorization endpoint. `userSub` stands in for the signed-in user. */
  authorize(params: Record<string, string>, userSub: string): HttpResult {
    const client = this.clients.get(params["client_id"] ?? "");
    const redirectUri = params["redirect_uri"] ?? "";
    if (client === undefined || !(client.redirectUris ?? []).includes(redirectUri)) {
      // Never redirect to an unverified URI; answer the user agent directly.
      return oauthError(400, "invalid_request", "unknown client or unregistered redirect URI");
    }

    const back = (values: Record<string, string>): HttpResult => {
      if (params["state"] !== undefined) {
        values["state"] = params["state"];
      }
      if (this.includeIss) {
        // RFC 9207 section 2: identify this AS in the authorization response.
        values["iss"] = this.issuer;
      }
      return result(302, {}, { location: `${redirectUri}?${new URLSearchParams(values).toString()}` });
    };

    if (params["response_type"] !== "code") {
      return back({ error: "unsupported_response_type" });
    }
    if (!client.grantTypes.includes(AUTHORIZATION_CODE)) {
      return back({ error: "unauthorized_client" });
    }
    const codeChallenge = params["code_challenge"];
    if (params["code_challenge_method"] !== "S256" || !codeChallenge) {
      return back({ error: "invalid_request", error_description: "PKCE S256 is required" });
    }
    const resource = params["resource"] ?? "";
    // MCP core: clients MUST send `resource` (RFC 8707) in authorization requests.
    const resourceScopes = this.resources[resource];
    if (resourceScopes === undefined) {
      return back({ error: "invalid_target" });
    }
    const requested = scopes(params["scope"]);
    if (requested.length === 0 || !isSubset(requested, [...resourceScopes, OFFLINE_ACCESS])) {
      return back({ error: "invalid_scope" });
    }

    const code = this.signer.nextJti("code");
    this.codes.set(code, {
      clientId: client.clientId,
      redirectUri,
      codeChallenge,
      resource,
      scopes: requested,
      subject: userSub,
      expiresAt: this.clock.now() + CODE_LIFETIME,
    });
    return back({ code });
  }

  // ----- Token endpoint -----

  token(form: Record<string, string>, authorization?: string): HttpResult {
    const grantType = form["grant_type"] ?? "";
    const handlers: Record<string, (client: RegisteredClient, form: Record<string, string>) => HttpResult> = {
      [AUTHORIZATION_CODE]: (c, f) => this.grantAuthorizationCode(c, f),
      [REFRESH_TOKEN]: (c, f) => this.grantRefreshToken(c, f),
      [CLIENT_CREDENTIALS]: (c, f) => this.grantClientCredentials(c, f),
      [JWT_BEARER]: (c, f) => this.grantJwtBearer(c, f),
    };
    const unsupported =
      (grantType === JWT_BEARER && !this.advertiseIdJag) ||
      (grantType === CLIENT_CREDENTIALS && !this.supportClientCredentials);
    const handler = handlers[grantType];
    if (handler === undefined || unsupported) {
      return oauthError(400, "unsupported_grant_type", `${grantType || "missing grant_type"} isn't supported`);
    }

    const authenticated = this.authenticate(form, authorization);
    if (authenticated.failure !== undefined) {
      return authenticated.failure;
    }
    const client = authenticated.client;
    if (!client.grantTypes.includes(grantType)) {
      return oauthError(400, "unauthorized_client", `${client.clientId} may not use ${grantType}`);
    }
    return handler(client, form);
  }

  private authenticate(form: Record<string, string>, authorization?: string): Authenticated {
    const presented = clientCredentialsFrom(form, authorization);
    if (presented.method === "conflicting") {
      return { failure: oauthError(400, "invalid_request", "use only one client authentication method") };
    }
    if (form["client_assertion_type"] === CLIENT_ASSERTION_TYPE) {
      return this.authenticatePrivateKeyJwt(form);
    }
    const client = this.clients.get(presented.clientId ?? "");
    if (client === undefined) {
      return { failure: oauthError(401, "invalid_client", "unknown client") };
    }
    if (client.auth === "none" && presented.method === "none") {
      return { client };
    }
    if (client.auth === "client_secret" && presented.secret !== undefined && presented.secret === client.secret) {
      return { client };
    }
    return { failure: oauthError(401, "invalid_client", "client authentication failed") };
  }

  /** RFC 7523 section 3 as updated by RFC 10070 section 4. */
  private authenticatePrivateKeyJwt(form: Record<string, string>): Authenticated {
    const fail = (description: string): Authenticated => ({ failure: oauthError(401, "invalid_client", description) });
    const assertion = form["client_assertion"] ?? "";
    let clientId: unknown;
    try {
      clientId = unverifiedClaims(assertion)["sub"];
    } catch {
      return fail("client assertion isn't a JWT");
    }
    const client = typeof clientId === "string" ? this.clients.get(clientId) : undefined;
    if (client === undefined || client.auth !== "private_key_jwt" || client.publicKey === undefined) {
      return fail("unknown client or wrong authentication method");
    }
    if (form["client_id"] !== undefined && form["client_id"] !== client.clientId) {
      return fail("client_id doesn't match the assertion");
    }
    let claims: Claims;
    try {
      claims = verifyJwt(assertion, client.publicKey, CLIENT_ASSERTION_TYPS);
    } catch (error) {
      if (error instanceof InvalidJwt) {
        return fail(`client assertion rejected: ${error.message}`);
      }
      throw error;
    }
    // OpenID Connect Core section 9: `iss` and `sub` are both the client_id.
    if (claims["iss"] !== client.clientId) {
      return fail("assertion iss must be the client_id");
    }
    // RFC 10070 section 4: `aud` MUST be this AS's issuer identifier as its
    // sole value; the token endpoint URL MUST NOT be used.
    if (!audienceIs(claims, this.issuer)) {
      return fail("assertion aud must be exactly this AS issuer");
    }
    const now = this.clock.now();
    if (!isCurrent(claims, now, 30) || (claims["exp"] as number) - (claims["iat"] as number) > CLIENT_ASSERTION_MAX_LIFETIME) {
      return fail("assertion expired or too long-lived");
    }
    const jti = claims["jti"];
    // Practice: refuse a replayed client assertion (RFC 7523 section 3 lets the AS do this).
    if (typeof jti !== "string" || this.seenAssertionIds.has(jti)) {
      return fail("assertion jti missing or replayed");
    }
    this.seenAssertionIds.add(jti);
    return { client };
  }

  private grantAuthorizationCode(client: RegisteredClient, form: Record<string, string>): HttpResult {
    const key = form["code"] ?? "";
    const code = this.codes.get(key);
    this.codes.delete(key); // codes are single use
    if (code === undefined || code.clientId !== client.clientId || code.expiresAt <= this.clock.now()) {
      return oauthError(400, "invalid_grant", "unknown, reused, or expired code");
    }
    if (form["redirect_uri"] !== code.redirectUri) {
      return oauthError(400, "invalid_grant", "redirect_uri doesn't match the authorization request");
    }
    if (s256(form["code_verifier"] ?? "") !== code.codeChallenge) {
      return oauthError(400, "invalid_grant", "PKCE verification failed");
    }
    // MCP core: `resource` MUST also be sent in the token request.
    if (form["resource"] !== code.resource) {
      return oauthError(400, "invalid_target", "resource must match the authorization request");
    }
    const granted = code.scopes.filter((s) => s !== OFFLINE_ACCESS);
    let refreshToken: string | undefined;
    if (code.scopes.includes(OFFLINE_ACCESS) && this.issueRefreshTokens && client.grantTypes.includes(REFRESH_TOKEN)) {
      refreshToken = this.storeRefresh(client.clientId, code.subject, code.resource, granted);
    }
    // When `issueRefreshTokens` is false the AS quietly drops offline_access:
    // the response `scope` shows what was granted (RFC 6749 section 5.1).
    return this.issue(client, code.subject, code.resource, granted, refreshToken);
  }

  private grantRefreshToken(client: RegisteredClient, form: Record<string, string>): HttpResult {
    const presented = form["refresh_token"] ?? "";
    const grant = this.refreshGrants.get(presented);
    if (grant === undefined || grant.clientId !== client.clientId) {
      return oauthError(400, "invalid_grant", "unknown or revoked refresh token");
    }
    if ((form["resource"] ?? grant.resource) !== grant.resource) {
      return oauthError(400, "invalid_target", "a refresh token can't move to another resource");
    }
    const asked = scopes(form["scope"]);
    const requested = asked.length > 0 ? asked : [...grant.scopes];
    // RFC 6749 section 6: the requested scope MUST NOT include any scope not
    // originally granted. Narrowing is allowed; widening isn't.
    if (!isSubset(requested, grant.scopes)) {
      return oauthError(400, "invalid_scope", "refresh can't add scopes that weren't granted");
    }
    this.refreshGrants.delete(presented); // practice: rotate refresh tokens for public clients
    const rotated = this.storeRefresh(client.clientId, grant.subject, grant.resource, grant.scopes);
    return this.issue(client, grant.subject, grant.resource, requested, rotated);
  }

  private grantClientCredentials(client: RegisteredClient, form: Record<string, string>): HttpResult {
    const resource = form["resource"] ?? "";
    const allowance = client.serviceAllowance?.[resource];
    if (allowance === undefined) {
      return oauthError(400, "invalid_target", "this service isn't allowed to call that resource");
    }
    const asked = scopes(form["scope"]);
    const requested = asked.length > 0 ? asked : [...allowance].sort();
    if (!isSubset(requested, allowance)) {
      return oauthError(400, "invalid_scope", "scope exceeds what this service is allowed");
    }
    // RFC 9068 section 2.2: with no user, `sub` identifies the client itself.
    // RFC 6749 section 4.4.3: a refresh token SHOULD NOT be included.
    return this.issue(client, client.clientId, resource, requested, undefined);
  }

  /** EMA section 5 and ID-JAG draft section 4.4: redeem an ID-JAG for an access token. */
  private grantJwtBearer(client: RegisteredClient, form: Record<string, string>): HttpResult {
    const assertion = form["assertion"] ?? "";
    let idpIssuer: unknown;
    try {
      idpIssuer = unverifiedClaims(assertion)["iss"];
    } catch {
      return oauthError(400, "invalid_grant", "assertion isn't a JWT");
    }
    const idpKey = typeof idpIssuer === "string" ? this.trustedIdps[idpIssuer] : undefined;
    if (idpKey === undefined) {
      return oauthError(400, "invalid_grant", "assertion issuer isn't a trusted enterprise IdP");
    }
    let claims: Claims;
    try {
      claims = verifyJwt(assertion, idpKey, ID_JAG_TYP);
    } catch (error) {
      if (error instanceof InvalidJwt) {
        return oauthError(400, "invalid_grant", `ID-JAG rejected: ${error.message}`);
      }
      throw error;
    }
    // ID-JAG section 4.4.1: `aud` MUST be this AS's issuer identifier.
    if (!audienceIs(claims, this.issuer)) {
      return oauthError(400, "invalid_grant", "ID-JAG aud isn't this authorization server");
    }
    // The ID-JAG names the client it was minted for; it must be the caller.
    if (claims["client_id"] !== client.clientId) {
      return oauthError(400, "invalid_grant", "ID-JAG was issued for a different client");
    }
    const subject = claims["sub"];
    if (!isCurrent(claims, this.clock.now()) || typeof subject !== "string" || subject === "") {
      return oauthError(400, "invalid_grant", "ID-JAG expired or has no subject");
    }

    const jagResource = claims["resource"];
    const resource = form["resource"] ?? jagResource;
    // EMA section 5.1: the access token MUST be audience-restricted to the
    // ID-JAG `resource`. This fixture rejects a missing or different one.
    const resourceScopes = typeof resource === "string" ? this.resources[resource] : undefined;
    if (typeof jagResource !== "string" || resource !== jagResource || resourceScopes === undefined) {
      return oauthError(400, "invalid_target", "resource must match the ID-JAG resource claim");
    }
    const jagScopes = scopes(claims["scope"]);
    const asked = scopes(form["scope"]);
    const requested = asked.length > 0 ? asked : jagScopes;
    if (!isSubset(requested, jagScopes) || !isSubset(requested, resourceScopes)) {
      return oauthError(400, "invalid_scope", "scope exceeds what the enterprise IdP granted");
    }
    // ID-JAG section 4.4.3: the AS SHOULD NOT return a refresh token. When the
    // access token expires, the client gets a new ID-JAG instead.
    return this.issue(client, subject, jagResource, requested, undefined);
  }

  // ----- Helpers -----

  private storeRefresh(clientId: string, subject: string, resource: string, granted: string[]): string {
    const handle = this.signer.nextJti("rt");
    this.refreshGrants.set(handle, { clientId, subject, resource, scopes: [...granted] });
    return handle;
  }

  private issue(
    client: RegisteredClient,
    subject: string,
    resource: string,
    granted: string[],
    refreshToken: string | undefined,
  ): HttpResult {
    const now = this.clock.now();
    const claims: Claims = {
      iss: this.issuer,
      sub: subject,
      aud: resource,
      client_id: client.clientId,
      scope: joinScopes(granted),
      iat: now,
      exp: now + ACCESS_TOKEN_LIFETIME,
      jti: this.signer.nextJti("at"),
    };
    const body: Json = {
      access_token: this.signer.sign(claims, ACCESS_TOKEN_TYP),
      token_type: "Bearer",
      expires_in: ACCESS_TOKEN_LIFETIME,
      scope: joinScopes(granted),
    };
    if (refreshToken !== undefined) {
      body["refresh_token"] = refreshToken;
    }
    return tokenResponse(body);
  }
}
