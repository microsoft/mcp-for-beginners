/**
 * A local MCP resource server fixture that models the HTTP authorization layer.
 *
 * TEACHING FIXTURE. It's not a full MCP server: it accepts a JSON-RPC `tools/call`
 * over HTTP, checks the bearer token and the mirrored request headers, and returns
 * a small result that shows who the call acted for.
 *
 * What it checks, per MCP 2026-07-28 authorization:
 * https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
 *
 * - The token's audience MUST be this server (RFC 8707 and RFC 9068). A token for
 *   another MCP server is rejected even when the same AS issued it.
 * - The token type is `at+jwt` (RFC 9068 section 4), so an ID token or an ID-JAG
 *   can't be used as an access token.
 * - 401 responses point at protected resource metadata (RFC 9728) and 403
 *   `insufficient_scope` responses name the scope needed.
 */
import type { KeyObject } from "node:crypto";
import { PRM_SUFFIX } from "./discovery.js";
import { ACCESS_TOKEN_TYP, type Claims, type Clock, audienceIs, isCurrent, verifyJwt } from "./jwt.js";
import { type HttpResult, type Json, result, scopes } from "./wire.js";

export const CLIENT_CREDENTIALS_EXTENSION = "io.modelcontextprotocol/oauth-client-credentials";
export const PROTOCOL_VERSION_META = "io.modelcontextprotocol/protocolVersion";
export const HEADER_MISMATCH = -32020;

export interface Tool {
  name: string;
  scope: string;
  /** True: the tool reads or changes one user's data, so it needs a user-delegated token. */
  actsForUser: boolean;
}

export interface ResourceServerOptions {
  resource: string;
  asIssuer: string;
  asPublicKey: KeyObject;
  clock: Clock;
  tools: Tool[];
  challengeScope: string;
  advertiseClientCredentials?: boolean;
}

export class McpResourceServer {
  readonly resource: string;
  asIssuer: string;
  asPublicKey: KeyObject;
  readonly tools: Map<string, Tool>;
  private readonly clock: Clock;
  private readonly challengeScope: string;
  private readonly advertiseClientCredentials: boolean;

  constructor(options: ResourceServerOptions) {
    this.resource = options.resource;
    this.asIssuer = options.asIssuer;
    this.asPublicKey = options.asPublicKey;
    this.clock = options.clock;
    this.tools = new Map(options.tools.map((t) => [t.name, t]));
    this.challengeScope = options.challengeScope;
    this.advertiseClientCredentials = options.advertiseClientCredentials ?? false;
  }

  get metadataUrl(): string {
    const url = new URL(this.resource);
    return `${url.protocol}//${url.host}${PRM_SUFFIX}${url.pathname}`;
  }

  protectedResourceMetadata(): Json {
    // MCP 2026-07-28 (SEP-2207): servers SHOULD NOT list offline_access here.
    return {
      resource: this.resource,
      authorization_servers: [this.asIssuer],
      scopes_supported: [...new Set([...this.tools.values()].map((t) => t.scope))].sort(),
      bearer_methods_supported: ["header"],
    };
  }

  /**
   * The `capabilities` fragment this server would return from `server/discover`.
   * The client credentials extension says advertising it is optional but
   * recommended for discoverability.
   */
  discoverCapabilities(): Json {
    const extensions = this.advertiseClientCredentials ? { [CLIENT_CREDENTIALS_EXTENSION]: {} } : {};
    return { capabilities: { extensions } };
  }

  verifyAccessToken(token: string): Claims | undefined {
    let claims: Claims;
    try {
      claims = verifyJwt(token, this.asPublicKey, ACCESS_TOKEN_TYP);
    } catch {
      return undefined;
    }
    if (claims["iss"] !== this.asIssuer || !audienceIs(claims, this.resource) || !isCurrent(claims, this.clock.now())) {
      return undefined;
    }
    return claims;
  }

  private challenge(status: number, error?: string, scope?: string): HttpResult {
    const parts: string[] = [];
    if (error) {
      parts.push(`error="${error}"`);
    }
    if (scope) {
      parts.push(`scope="${scope}"`);
    }
    parts.push(`resource_metadata="${this.metadataUrl}"`);
    return result(status, error ? { error } : {}, { "www-authenticate": `Bearer ${parts.join(", ")}` });
  }

  /** Handle one POST to the MCP endpoint. `headers` have lowercase names. */
  handle(headers: Record<string, string>, request: Json): HttpResult {
    const authorization = headers["authorization"];
    if (!authorization || !authorization.startsWith("Bearer ")) {
      return this.challenge(401, undefined, this.challengeScope);
    }
    const claims = this.verifyAccessToken(authorization.slice("Bearer ".length));
    if (claims === undefined) {
      return this.challenge(401, "invalid_token");
    }

    const requestId = request["id"];
    const mismatch = headerMismatch(headers, request);
    if (mismatch !== undefined) {
      return result(400, rpcError(requestId, HEADER_MISMATCH, `Header mismatch: ${mismatch}`));
    }
    if (request["method"] !== "tools/call") {
      return result(200, rpcError(requestId, -32601, "this fixture only handles tools/call"));
    }
    const params: Json = request["params"] ?? {};
    const tool = this.tools.get(typeof params["name"] === "string" ? params["name"] : "");
    if (tool === undefined) {
      return result(200, rpcError(requestId, -32602, `unknown tool: ${JSON.stringify(params["name"])}`));
    }

    if (!scopes(claims["scope"]).includes(tool.scope)) {
      return this.challenge(403, "insufficient_scope", tool.scope);
    }

    // RFC 9068 section 2.2: with no user involved, `sub` identifies the client.
    const isServiceToken = claims["sub"] === claims["client_id"];
    if (tool.actsForUser && isServiceToken) {
      // Practice, not protocol: more scope can't fix this, so don't send a
      // step-up challenge. The caller needs a user-delegated token instead.
      return result(403, {
        error: "user_delegation_required",
        error_description: `${tool.name} acts for a user; a service token has no user`,
      });
    }

    const actingFor = isServiceToken ? null : claims["sub"];
    return result(200, {
      jsonrpc: "2.0",
      id: requestId,
      result: {
        content: [{ type: "text", text: `${tool.name} ran for ${actingFor ?? "no user"} via ${String(claims["client_id"])}` }],
        structuredContent: {
          tool: tool.name,
          acting_for: actingFor,
          via_client: claims["client_id"],
          audience: claims["aud"],
        },
      },
    });
  }
}

function rpcError(requestId: unknown, code: number, message: string): Json {
  return { jsonrpc: "2.0", id: requestId, error: { code, message } };
}

/** Undo the `=?base64?...?=` sentinel encoding used for non-ASCII names. */
function decodeHeaderValue(value: string): string {
  const match = /^=\?base64\?([A-Za-z0-9+/]*={0,2})\?=$/.exec(value);
  return match ? Buffer.from(match[1] ?? "", "base64").toString("utf8") : value;
}

/**
 * Streamable HTTP server validation: mirrored headers MUST match the body.
 * https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation
 */
function headerMismatch(headers: Record<string, string>, request: Json): string | undefined {
  const params: Json = request["params"] ?? {};
  const meta: Json = params["_meta"] ?? {};
  const expected: [string, unknown][] = [
    ["MCP-Protocol-Version", meta[PROTOCOL_VERSION_META]],
    ["Mcp-Method", request["method"]],
  ];
  if (request["method"] === "tools/call") {
    expected.push(["Mcp-Name", params["name"]]);
  }
  for (const [name, bodyValue] of expected) {
    let value = headers[name.toLowerCase()];
    if (value === undefined) {
      return `${name} header is missing`;
    }
    if (name === "Mcp-Name") {
      value = decodeHeaderValue(value);
    }
    if (value !== bodyValue) {
      return `${name} header value ${JSON.stringify(value)} does not match body value ${JSON.stringify(bodyValue)}`;
    }
  }
  return undefined;
}
