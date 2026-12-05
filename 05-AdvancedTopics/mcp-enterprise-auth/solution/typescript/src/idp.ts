/**
 * A local enterprise identity provider (IdP) fixture.
 *
 * TEACHING FIXTURE. It stands in for an enterprise IdP such as Microsoft Entra ID
 * or Okta. It signs users in (a shortcut for OpenID Connect single sign-on) and
 * runs the first leg of Enterprise-Managed Authorization: an RFC 8693 token
 * exchange that turns the user's ID token into an Identity Assertion JWT
 * Authorization Grant (ID-JAG) for one MCP authorization server.
 *
 * Sources:
 * - EMA extension (stable, SEP-990):
 *   https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization
 * - ID-JAG draft 04:
 *   https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html
 */
import {
  type Clock,
  ID_JAG_TYP,
  ID_TOKEN_TYP,
  InvalidJwt,
  Signer,
  audienceIs,
  isCurrent,
  verifyJwt,
  type Claims,
} from "./jwt.js";
import { type HttpResult, type Json, clientCredentialsFrom, joinScopes, oauthError, scopes, tokenResponse } from "./wire.js";

export const TOKEN_EXCHANGE = "urn:ietf:params:oauth:grant-type:token-exchange";
export const ID_JAG_TOKEN_TYPE = "urn:ietf:params:oauth:token-type:id-jag";
export const ID_TOKEN_TYPE = "urn:ietf:params:oauth:token-type:id_token";
export const ID_JAG_LIFETIME = 300;
export const ID_TOKEN_LIFETIME = 3600;

export interface User {
  sub: string;
  email: string;
  groups: readonly string[];
}

export interface IdpClient {
  clientId: string;
  clientSecret: string;
}

/**
 * Which MCP authorization server a client may get ID-JAGs for, and with what scopes.
 *
 * This is the enterprise control point that SEP-990 adds: an administrator
 * decides here, in the IdP, which users can reach which MCP servers.
 */
export interface IdJagPolicy {
  idpClientId: string;
  audience: string;
  resources: readonly string[];
  clientIdAtResourceAs: string;
  scopesByGroup: Record<string, readonly string[]>;
}

export function allowedScopes(policy: IdJagPolicy, user: User): Set<string> {
  const allowed = new Set<string>();
  for (const group of user.groups) {
    for (const scope of policy.scopesByGroup[group] ?? []) {
      allowed.add(scope);
    }
  }
  return allowed;
}

export interface EnterpriseIdpOptions {
  issuer: string;
  clock: Clock;
  users: Record<string, User>;
  clients: Record<string, IdpClient>;
  policies: IdJagPolicy[];
}

export class EnterpriseIdp {
  readonly issuer: string;
  readonly signer: Signer;
  readonly users: Record<string, User>;
  private readonly clock: Clock;
  private readonly clients: Record<string, IdpClient>;
  private readonly policies: IdJagPolicy[];

  constructor(options: EnterpriseIdpOptions) {
    this.issuer = options.issuer;
    this.clock = options.clock;
    this.signer = new Signer(options.issuer, "idp-teaching-key");
    this.users = options.users;
    this.clients = options.clients;
    this.policies = options.policies;
  }

  get tokenEndpoint(): string {
    return `${this.issuer}/token`;
  }

  metadata(): Json {
    return {
      issuer: this.issuer,
      authorization_endpoint: `${this.issuer}/authorize`,
      token_endpoint: this.tokenEndpoint,
      grant_types_supported: ["authorization_code", TOKEN_EXCHANGE],
      token_endpoint_auth_methods_supported: ["client_secret_basic", "client_secret_post"],
      // ID-JAG draft section 7.1: the IdP advertises that it can issue ID-JAGs.
      identity_chaining_requested_token_types_supported: [ID_JAG_TOKEN_TYPE],
    };
  }

  /** Fixture shortcut for OIDC single sign-on: return an ID token for `clientId`. */
  signIn(username: string, clientId: string): string {
    const user = this.users[username];
    if (user === undefined) {
      throw new Error(`unknown fixture user ${username}`);
    }
    const now = this.clock.now();
    return this.signer.sign(
      {
        iss: this.issuer,
        sub: user.sub,
        aud: clientId,
        email: user.email,
        iat: now,
        exp: now + ID_TOKEN_LIFETIME,
        jti: this.signer.nextJti("idt"),
      },
      ID_TOKEN_TYP,
    );
  }

  token(form: Record<string, string>, authorization?: string): HttpResult {
    const presented = clientCredentialsFrom(form, authorization);
    if (presented.method === "conflicting") {
      return oauthError(400, "invalid_request", "use only one client authentication method");
    }
    const client = this.clients[presented.clientId ?? ""];
    if (client === undefined || presented.secret !== client.clientSecret) {
      return oauthError(401, "invalid_client", "client authentication failed");
    }
    if (form["grant_type"] !== TOKEN_EXCHANGE) {
      return oauthError(400, "unsupported_grant_type", "this fixture only runs token exchange");
    }
    if (form["requested_token_type"] !== ID_JAG_TOKEN_TYPE) {
      return oauthError(400, "invalid_request", "requested_token_type must be the ID-JAG type");
    }
    if (form["subject_token_type"] !== ID_TOKEN_TYPE) {
      return oauthError(400, "invalid_request", "subject_token_type must be an ID token");
    }

    let idToken: Claims;
    try {
      idToken = verifyJwt(form["subject_token"] ?? "", this.signer.publicKey, ID_TOKEN_TYP);
    } catch (error) {
      if (error instanceof InvalidJwt) {
        return oauthError(400, "invalid_grant", `subject token rejected: ${error.message}`);
      }
      throw error;
    }
    if (idToken["iss"] !== this.issuer || !isCurrent(idToken, this.clock.now())) {
      return oauthError(400, "invalid_grant", "subject token is from another issuer or expired");
    }
    // ID-JAG draft section 4.3.3: the ID token must have been issued to the
    // client that is now asking for the exchange.
    if (!audienceIs(idToken, client.clientId)) {
      return oauthError(400, "invalid_grant", "subject token was issued to a different client");
    }
    const user = Object.values(this.users).find((u) => u.sub === idToken["sub"]);
    if (user === undefined) {
      return oauthError(400, "invalid_grant", "unknown subject");
    }

    // EMA section 4: `audience` MUST be the MCP authorization server's issuer.
    const audience = form["audience"];
    const resource = form["resource"];
    const policy = this.policies.find((p) => p.idpClientId === client.clientId && p.audience === audience);
    if (policy === undefined || audience === undefined) {
      return oauthError(400, "invalid_target", "enterprise policy doesn't allow this audience");
    }
    if (resource !== undefined && !policy.resources.includes(resource)) {
      return oauthError(400, "invalid_target", "enterprise policy doesn't allow this resource");
    }

    const allowed = allowedScopes(policy, user);
    const asked = scopes(form["scope"]);
    const requested = asked.length > 0 ? asked : [...allowed].sort();
    const granted = requested.filter((s) => allowed.has(s));
    if (granted.length === 0) {
      return oauthError(400, "invalid_scope", "no requested scope is allowed for this user");
    }

    const now = this.clock.now();
    const claims: Claims = {
      iss: this.issuer,
      sub: user.sub,
      aud: audience,
      client_id: policy.clientIdAtResourceAs,
      jti: this.signer.nextJti("idjag"),
      iat: now,
      exp: now + ID_JAG_LIFETIME,
      scope: joinScopes(granted),
      email: user.email,
    };
    if (resource !== undefined) {
      claims["resource"] = resource;
    }
    return tokenResponse({
      issued_token_type: ID_JAG_TOKEN_TYPE,
      access_token: this.signer.sign(claims, ID_JAG_TYP),
      token_type: "N_A",
      scope: joinScopes(granted),
      expires_in: ID_JAG_LIFETIME,
    });
  }
}
