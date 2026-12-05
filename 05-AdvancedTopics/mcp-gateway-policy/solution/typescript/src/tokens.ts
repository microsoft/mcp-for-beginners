// A local issuer and token verifier for the gateway lab.
// The signing key below is public on purpose. It protects nothing outside this
// lab's loopback listener, so never reuse it or this module in production.
import { randomUUID } from "node:crypto";

import {
  OAuthError,
  OAuthErrorCode,
  type AuthInfo,
  type OAuthTokenVerifier
} from "@modelcontextprotocol/server";
import { errors, jwtVerify, SignJWT } from "jose";

export const ISSUER = "http://127.0.0.1/lab-issuer";
const SIGNING_KEY = new TextEncoder().encode("mcp-for-beginners-gateway-policy-lab-public-teaching-key");
// A broader scope that implies a narrower one, so the scope check isn't a plain string compare.
export const IMPLIED_SCOPES: Readonly<Record<string, readonly string[]>> = { "slots:admin": ["slots:book"] };

export interface MintOptions {
  audience: string;
  issuer?: string;
  lifetimeSeconds?: number;
  key?: Uint8Array;
  clientId?: string;
}

/** Return a signed access token. Tests use the overrides to forge bad tokens. */
export async function mint(subject: string, scopes: readonly string[], options: MintOptions): Promise<string> {
  const now = Math.floor(Date.now() / 1000);
  return new SignJWT({ scope: scopes.join(" "), client_id: options.clientId ?? "gateway-lab-host" })
    .setProtectedHeader({ alg: "HS256" })
    .setIssuer(options.issuer ?? ISSUER)
    .setAudience(options.audience)
    .setSubject(subject)
    .setIssuedAt(now)
    .setExpirationTime(now + (options.lifetimeSeconds ?? 300))
    .sign(options.key ?? SIGNING_KEY);
}

export function expandScopes(granted: Iterable<string>): string[] {
  const scopes = new Set<string>();
  for (const scope of granted) {
    scopes.add(scope);
    for (const implied of IMPLIED_SCOPES[scope] ?? []) scopes.add(implied);
  }
  return [...scopes];
}

function describe(error: unknown): string {
  if (error instanceof errors.JWTExpired) return "The token has expired";
  if (error instanceof errors.JWTClaimValidationFailed) {
    if (error.claim === "iss") return "The token comes from an untrusted issuer";
    if (error.claim === "aud") return "The token was issued for a different resource";
  }
  return "The token is malformed or its signature is invalid";
}

/** Check signature, issuer, audience, and expiry. The subject becomes the caller's identity. */
export function createVerifier(audience: string): OAuthTokenVerifier {
  return {
    async verifyAccessToken(token: string): Promise<AuthInfo> {
      try {
        const { payload } = await jwtVerify(token, SIGNING_KEY, {
          issuer: ISSUER,
          audience,
          algorithms: ["HS256"],
          requiredClaims: ["sub", "exp"]
        });
        return {
          token,
          clientId: String(payload.client_id ?? ""),
          scopes: expandScopes(String(payload.scope ?? "").split(" ").filter(Boolean)),
          expiresAt: payload.exp,
          resource: new URL(audience),
          extra: { subject: payload.sub }
        };
      } catch (error) {
        throw new OAuthError(OAuthErrorCode.InvalidToken, describe(error));
      }
    }
  };
}

export interface AuthorizationResponse {
  code?: string;
  iss?: string;
  error?: string;
}

export interface FakeAuthorizationServerOptions {
  subject?: string;
  /** Stand-in for the consent screen. Return false to model a user who declines. */
  consent?: (scopes: readonly string[]) => boolean;
  /** Scopes this issuer will grant. Anything else is silently left out of the token. */
  grantable?: readonly string[];
  /** The `iss` value put on authorization responses. `null` omits it. */
  responseIssuer?: string | null;
}

/**
 * An in-process authorization server with no browser, PKCE, or discovery.
 * It exists so tests can count consent prompts and token requests.
 */
export class FakeAuthorizationServer {
  readonly consentPrompts: string[][] = [];
  readonly tokenRequests: Array<{ scopes: string[]; resource: string }> = [];
  private readonly codes = new Map<string, { scopes: string[]; resource: string }>();

  constructor(private readonly options: FakeAuthorizationServerOptions = {}) {}

  get metadata() {
    return { issuer: ISSUER, authorization_response_iss_parameter_supported: true };
  }

  authorize(scopes: readonly string[], resource: string): AuthorizationResponse {
    this.consentPrompts.push([...scopes]);
    const iss = this.options.responseIssuer === null ? undefined : (this.options.responseIssuer ?? ISSUER);
    if (!(this.options.consent ?? (() => true))(scopes)) return { error: "access_denied", iss };
    const code = randomUUID();
    this.codes.set(code, { scopes: [...scopes], resource });
    return { code, iss };
  }

  async exchange(code: string, resource: string): Promise<{ access_token: string; scope: string }> {
    const grant = this.codes.get(code);
    this.codes.delete(code);
    if (!grant || grant.resource !== resource) throw new Error("invalid_grant");
    this.tokenRequests.push({ scopes: grant.scopes, resource });
    const granted = grant.scopes.filter((scope) => !this.options.grantable || this.options.grantable.includes(scope));
    const accessToken = await mint(this.options.subject ?? "alice", granted, { audience: resource });
    return { access_token: accessToken, scope: granted.join(" ") };
  }
}
