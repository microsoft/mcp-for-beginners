/**
 * Authorization server and protected resource discovery URLs.
 *
 * MCP 2026-07-28, Authorization Server Discovery (SEP-2351):
 * https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery
 *
 * For an issuer with a path, such as `https://auth.example.com/tenant1`, clients
 * MUST try, in order:
 *
 * 1. OAuth 2.0 metadata with path insertion:
 *    `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
 * 2. OpenID Connect discovery with path insertion:
 *    `https://auth.example.com/.well-known/openid-configuration/tenant1`
 * 3. OpenID Connect discovery with path appending:
 *    `https://auth.example.com/tenant1/.well-known/openid-configuration`
 *
 * For an issuer without a path, clients try
 * `/.well-known/oauth-authorization-server`, then `/.well-known/openid-configuration`.
 *
 * The `issuer` in the returned document MUST be identical to the issuer the URL
 * was built from (RFC 8414 section 3.3), or the client MUST NOT use it.
 */
import type { HttpResult, Json } from "./wire.js";

export const OAUTH_SUFFIX = "/.well-known/oauth-authorization-server";
export const OIDC_SUFFIX = "/.well-known/openid-configuration";
export const PRM_SUFFIX = "/.well-known/oauth-protected-resource";

export type Fetch = (url: string) => HttpResult;

export class DiscoveryError extends Error {
  override name = "DiscoveryError";
}

export class IssuerMismatch extends DiscoveryError {
  override name = "IssuerMismatch";
}

// A regular expression rather than `new URL()`, which would normalize the host
// and path. Discovery has to keep the issuer exactly as published.
const ISSUER = /^https:\/\/([^/?#]+)([^?#]*)$/i;

function splitIssuer(issuer: string): { origin: string; path: string } {
  const match = ISSUER.exec(issuer);
  // RFC 8414 section 2: an issuer is an https URL with no query or fragment.
  if (match === null) {
    throw new Error(`not a valid issuer identifier: ${JSON.stringify(issuer)}`);
  }
  // RFC 8414 section 3.1 removes a terminating "/" before inserting the
  // well-known segment; OpenID Connect Discovery section 4 does the same before appending.
  return { origin: `https://${match[1]}`, path: (match[2] ?? "").replace(/\/+$/, "") };
}

/** Return the well-known URLs to try for `issuer`, in the SEP-2351 order. */
export function authorizationServerMetadataUrls(issuer: string): string[] {
  const { origin, path } = splitIssuer(issuer);
  if (path === "") {
    return [origin + OAUTH_SUFFIX, origin + OIDC_SUFFIX];
  }
  return [origin + OAUTH_SUFFIX + path, origin + OIDC_SUFFIX + path, origin + path + OIDC_SUFFIX];
}

/**
 * RFC 9728 lookup order used by MCP clients: the `resource_metadata` URL from a
 * `WWW-Authenticate` challenge when present, then the path-inserted
 * well-known URL, then the root one.
 */
export function protectedResourceMetadataUrls(resource: string, resourceMetadata?: string): string[] {
  const { origin, path } = splitIssuer(resource);
  const urls = resourceMetadata ? [resourceMetadata] : [];
  if (path !== "") {
    urls.push(origin + PRM_SUFFIX + path);
  }
  urls.push(origin + PRM_SUFFIX);
  return urls;
}

/** Exact string comparison: no case folding, port, or trailing-slash normalization. */
export function checkMetadataIssuer(metadata: Json, expectedIssuer: string): void {
  if (metadata["issuer"] !== expectedIssuer) {
    throw new IssuerMismatch(
      `metadata names issuer ${JSON.stringify(metadata["issuer"])}, but the client looked up ${JSON.stringify(expectedIssuer)}`,
    );
  }
}

/**
 * Walk the ordered URLs. Return the URL that answered and the validated metadata.
 *
 * A 4xx answer means "not here, try the next URL". Anything else that isn't a
 * 200 stops discovery, as does a document that names another issuer.
 */
export function discoverAuthorizationServer(issuer: string, fetch: Fetch): { url: string; metadata: Json } {
  for (const url of authorizationServerMetadataUrls(issuer)) {
    const answer = fetch(url);
    if (answer.status === 200) {
      checkMetadataIssuer(answer.body, issuer);
      return { url, metadata: answer.body };
    }
    if (answer.status >= 400 && answer.status < 500) {
      continue;
    }
    throw new DiscoveryError(`${url} answered HTTP ${answer.status}`);
  }
  throw new DiscoveryError(`no authorization server metadata found for ${issuer}`);
}
