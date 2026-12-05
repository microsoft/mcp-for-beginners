/**
 * Teaching-only JWT helpers shared by the lab fixtures.
 *
 * TEACHING FIXTURE, NOT PRODUCTION CRYPTO. Each fixture generates a throwaway
 * ES256 key pair in memory when it starts. Nothing is persisted, rotated, or
 * published as a JWKS. A real identity provider or authorization server manages
 * its keys, publishes them through `jwks_uri`, and rotates them.
 *
 * Time checks use an injected clock so tests are deterministic.
 */
import { generateKeyPairSync, sign, verify as verifySignature, type KeyObject } from "node:crypto";

export const ALGORITHM = "ES256";

// Media types carried in the JWT `typ` header (compared in lowercase).
export const ID_TOKEN_TYP = "jwt";
export const ID_JAG_TYP = "oauth-id-jag+jwt";
export const ACCESS_TOKEN_TYP = "at+jwt";
export const CLIENT_ASSERTION_TYP = "client-authentication+jwt";
// RFC 10070 section 4: client authentication JWTs SHOULD carry this type, but
// servers are NOT RECOMMENDED to reject untyped ones.
export const CLIENT_ASSERTION_TYPS: readonly (string | null)[] = [null, "jwt", CLIENT_ASSERTION_TYP];

export type Claims = Record<string, unknown>;

export class InvalidJwt extends Error {
  override name = "InvalidJwt";
}

export interface Clock {
  now(): number;
}

/** A deterministic clock. Tests move time forward with `advance`. */
export class FixedClock implements Clock {
  constructor(private current = 1_800_000_000) {}

  now(): number {
    return this.current;
  }

  advance(seconds: number): void {
    this.current += seconds;
  }
}

function encodeSegment(value: unknown): string {
  return Buffer.from(JSON.stringify(value)).toString("base64url");
}

function decodeSegment(segment: string | undefined): Claims {
  if (segment === undefined || !/^[A-Za-z0-9_-]*$/.test(segment)) {
    throw new InvalidJwt("not a JWT: bad segment");
  }
  let parsed: unknown;
  try {
    parsed = JSON.parse(Buffer.from(segment, "base64url").toString("utf8"));
  } catch {
    throw new InvalidJwt("not a JWT: segment isn't JSON");
  }
  if (parsed === null || typeof parsed !== "object" || Array.isArray(parsed)) {
    throw new InvalidJwt("not a JWT: segment isn't an object");
  }
  return parsed as Claims;
}

function split(token: string): [string, string, string] {
  const parts = token.split(".");
  if (parts.length !== 3) {
    throw new InvalidJwt("not a JWT: expected three segments");
  }
  return parts as [string, string, string];
}

/** An in-memory ES256 signing key for one issuer (throwaway, per process). */
export class Signer {
  readonly publicKey: KeyObject;
  private readonly privateKey: KeyObject;
  private counter = 0;

  constructor(
    readonly issuer: string,
    readonly kid: string,
  ) {
    const pair = generateKeyPairSync("ec", { namedCurve: "P-256" });
    this.publicKey = pair.publicKey;
    this.privateKey = pair.privateKey;
  }

  /** Deterministic token IDs keep the demo output stable. */
  nextJti(prefix: string): string {
    this.counter += 1;
    return `${prefix}-${this.counter}`;
  }

  sign(claims: Claims, typ: string): string {
    const input = `${encodeSegment({ alg: ALGORITHM, typ, kid: this.kid })}.${encodeSegment(claims)}`;
    // JWS (RFC 7518 section 3.4) uses the raw R || S form, not DER.
    const signature = sign("sha256", Buffer.from(input), { key: this.privateKey, dsaEncoding: "ieee-p1363" });
    return `${input}.${signature.toString("base64url")}`;
  }
}

export function unverifiedHeader(token: string): Claims {
  return decodeSegment(split(token)[0]);
}

/** Read claims without checking the signature. Use only to pick a verification key. */
export function unverifiedClaims(token: string): Claims {
  return decodeSegment(split(token)[1]);
}

/**
 * Check `typ` and the signature, pinning the algorithm. Claims are checked by the caller.
 * Pass an array to accept several `typ` values; include `null` to accept a token with no `typ`.
 */
export function verifyJwt(token: string, publicKey: KeyObject, typ: string | readonly (string | null)[]): Claims {
  const allowed: readonly (string | null)[] = typeof typ === "string" ? [typ] : typ;
  const [headerSegment, claimsSegment, signatureSegment] = split(token);
  const header = decodeSegment(headerSegment);
  const rawTyp = header["typ"];
  const actual = typeof rawTyp === "string" ? rawTyp.toLowerCase() : null;
  if (!allowed.includes(actual)) {
    throw new InvalidJwt(`typ is ${JSON.stringify(rawTyp)}, expected one of ${JSON.stringify(allowed)}`);
  }
  if (header["alg"] !== ALGORITHM) {
    throw new InvalidJwt(`alg must be ${ALGORITHM}`);
  }
  const claims = decodeSegment(claimsSegment);
  const valid = verifySignature(
    "sha256",
    Buffer.from(`${headerSegment}.${claimsSegment}`),
    { key: publicKey, dsaEncoding: "ieee-p1363" },
    Buffer.from(signatureSegment, "base64url"),
  );
  if (!valid) {
    throw new InvalidJwt("signature check failed");
  }
  return claims;
}

/**
 * True when `aud` is exactly `expected`, as a string or a one-element array.
 *
 * RFC 7519 section 2 compares StringOrURI values as case-sensitive strings
 * with no normalization, so a trailing slash or a missing path segment is a
 * different audience.
 */
export function audienceIs(claims: Claims, expected: string): boolean {
  const aud = claims["aud"];
  if (typeof aud === "string") {
    return aud === expected;
  }
  return Array.isArray(aud) && aud.length === 1 && aud[0] === expected;
}

export function isCurrent(claims: Claims, now: number, skew = 0): boolean {
  const exp = claims["exp"];
  const iat = claims["iat"];
  if (!Number.isInteger(exp) || !Number.isInteger(iat)) {
    return false;
  }
  return (iat as number) <= now + skew && now < (exp as number);
}

export function stringClaim(claims: Claims, name: string): string | undefined {
  const value = claims[name];
  return typeof value === "string" ? value : undefined;
}
