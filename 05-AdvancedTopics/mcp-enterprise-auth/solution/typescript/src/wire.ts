/** Small HTTP-shaped types shared by the fixtures and the clients. */

// JSON bodies are untyped on the wire; each reader checks the fields it uses.
export type Json = Record<string, any>;

export interface HttpResult {
  status: number;
  body: Json;
  headers: Record<string, string>;
}

export function result(status: number, body: Json = {}, headers: Record<string, string> = {}): HttpResult {
  return { status, body, headers };
}

/** An RFC 6749 section 5.2 style error response. */
export function oauthError(status: number, error: string, description: string): HttpResult {
  return result(status, { error, error_description: description });
}

/** RFC 6749 section 5.1: token responses must not be cached. */
export function tokenResponse(body: Json): HttpResult {
  return result(200, body, { "cache-control": "no-store" });
}

function formEncode(value: string): string {
  return new URLSearchParams({ v: value }).toString().slice(2);
}

function formDecode(value: string): string | undefined {
  try {
    return decodeURIComponent(value.replace(/\+/g, " "));
  } catch {
    return undefined;
  }
}

export interface PresentedCredentials {
  clientId: string | undefined;
  secret: string | undefined;
  method: "client_secret_basic" | "client_secret_post" | "none" | "invalid" | "conflicting";
}

/**
 * Read the client ID and secret from HTTP Basic or the form body.
 *
 * RFC 6749 section 2.3.1: with HTTP Basic, the client ID and secret are
 * form-urlencoded before being joined and base64-encoded, so decode both.
 */
export function clientCredentialsFrom(form: Record<string, string>, authorization?: string): PresentedCredentials {
  const basic = authorization !== undefined && authorization.toLowerCase().startsWith("basic ");
  if (Number(basic) + Number(form["client_secret"] !== undefined) + Number(form["client_assertion"] !== undefined) > 1) {
    return { clientId: undefined, secret: undefined, method: "conflicting" };
  }
  if (authorization !== undefined && authorization.toLowerCase().startsWith("basic ")) {
    const decoded = Buffer.from(authorization.slice(6).trim(), "base64").toString("utf8");
    const colon = decoded.indexOf(":");
    const clientId = colon < 0 ? undefined : formDecode(decoded.slice(0, colon));
    const secret = colon < 0 ? undefined : formDecode(decoded.slice(colon + 1));
    if (clientId === undefined || secret === undefined) {
      return { clientId: undefined, secret: undefined, method: "invalid" };
    }
    return { clientId, secret, method: "client_secret_basic" };
  }
  if (form["client_secret"] !== undefined) {
    return { clientId: form["client_id"], secret: form["client_secret"], method: "client_secret_post" };
  }
  return { clientId: form["client_id"], secret: undefined, method: "none" };
}

export function basicAuth(clientId: string, clientSecret: string): string {
  const pair = `${formEncode(clientId)}:${formEncode(clientSecret)}`;
  return `Basic ${Buffer.from(pair).toString("base64")}`;
}

export function scopes(value: unknown): string[] {
  return typeof value === "string" && value.length > 0 ? value.split(/\s+/).filter(Boolean) : [];
}

export function joinScopes(values: readonly string[]): string {
  return values.join(" ");
}

export function isSubset(values: Iterable<string>, ceiling: ReadonlySet<string> | readonly string[]): boolean {
  const allowed = ceiling instanceof Set ? ceiling : new Set(ceiling as readonly string[]);
  for (const value of values) {
    if (!allowed.has(value)) {
      return false;
    }
  }
  return true;
}
