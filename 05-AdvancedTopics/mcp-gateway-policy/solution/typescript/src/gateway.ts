// A policy gateway that authorizes the MCP request it actually forwards.
// It checks that the routing headers tell the truth about the JSON body,
// authenticates the bearer token, authorizes from the body (never from a
// header), and then forwards the exact bytes it validated.
import { createServer, type IncomingMessage, type Server, type ServerResponse } from "node:http";

import {
  bearerAuthChallengeResponse,
  classifyInboundRequest,
  createMcpHandler,
  OAuthError,
  OAuthErrorCode,
  requireBearerAuth,
  UnsupportedProtocolVersionError,
  verifyBearerToken,
  type AuthInfo
} from "@modelcontextprotocol/server";

import { decodeValue, scanDeclarations, validateParamHeaders, type Declaration } from "./mcpParams.js";
import { BookingStore, buildServer, ProviderStub, TOOL_INPUTS } from "./server.js";
import { createVerifier, ISSUER } from "./tokens.js";
import { childOf, parseTraceparent, SpanLog } from "./tracing.js";

export const VERSION = "2026-07-28";
const MAX_BODY_BYTES = 64 * 1024;
const PRM_PATH = "/.well-known/oauth-protected-resource/mcp";
// Methods that never name a tool. Anything missing from both tables is denied.
const METHOD_SCOPES: Readonly<Record<string, readonly string[]>> = {
  "server/discover": [],
  "tools/list": []
};
export const TOOL_SCOPES: Readonly<Record<string, readonly string[]>> = {
  get_forecast: ["forecast:read"],
  book_slot: ["slots:book"]
};
const ROUTING_HEADERS = ["mcp-protocol-version", "mcp-method", "mcp-name"];
// Methods whose Mcp-Name header mirrors a body field (2026-07-28 Streamable HTTP, standard headers).
const NAME_SOURCES: Readonly<Record<string, string>> = {
  "tools/call": "name",
  "prompts/get": "name",
  "resources/read": "uri"
};
// Only these request headers reach the server. Mcp-Param-* headers are added separately.
const FORWARDED_HEADERS = new Set(["content-type", "accept", "authorization", ...ROUTING_HEADERS]);

interface ToolPolicy {
  declarations: Declaration[];
  scopes: readonly string[];
}

/** What the gateway sent upstream, for tests and audit logs. It never stores the token. */
export interface ForwardRecord {
  requestId: string | number;
  method: string;
  name?: string;
  arguments?: Record<string, unknown>;
  subject: string;
  headers: Record<string, string>;
}

type Upstream = (request: Request) => Promise<Response>;
type Message = { jsonrpc?: unknown; id?: unknown; method?: unknown; params?: Record<string, unknown> };

/** Pair each tool's listed input schema with its scopes. Tools without a valid policy stay hidden. */
export function buildPolicy(): Map<string, ToolPolicy> {
  const tools = new Map<string, ToolPolicy>();
  for (const [name, input] of Object.entries(TOOL_INPUTS)) {
    // The same conversion the SDK uses when it lists the tool.
    const scan = scanDeclarations(input["~standard"].jsonSchema.input({ target: "draft-2020-12" }));
    const scopes = TOOL_SCOPES[name];
    if (scan.valid && scopes) tools.set(name, { declarations: scan.declarations, scopes });
  }
  return tools;
}

function json(status: number, body: unknown, headers: Record<string, string> = {}): Response {
  return new Response(JSON.stringify(body), { status, headers: { "content-type": "application/json", ...headers } });
}

function rpcError(id: unknown, status: number, code: number, message: string, data?: unknown): Response {
  return json(status, { jsonrpc: "2.0", id: id ?? null, error: { code, message, ...(data === undefined ? {} : { data }) } });
}

async function readBody(request: IncomingMessage): Promise<Buffer | undefined> {
  const chunks: Buffer[] = [];
  let size = 0;
  for await (const chunk of request as AsyncIterable<Buffer>) {
    size += chunk.length;
    if (size > MAX_BODY_BYTES) return undefined;
    chunks.push(chunk);
  }
  return Buffer.concat(chunks);
}

export class Gateway {
  readonly forwarded: ForwardRecord[] = [];
  readonly dropped: Array<string | number> = [];
  private drop?: (message: Message) => boolean;
  private readonly verifier;
  private readonly metadataUrl: string;

  constructor(
    readonly resourceUrl: string,
    private readonly upstream: Upstream,
    private readonly policy: Map<string, ToolPolicy>,
    private readonly spans: SpanLog
  ) {
    this.verifier = createVerifier(resourceUrl);
    this.metadataUrl = resourceUrl.replace("/mcp", PRM_PATH);
  }

  /** Fault injection: forward the next matching request, then lose the server's reply. */
  dropResponseOnce(predicate: (message: Message) => boolean): void {
    this.drop = predicate;
  }

  private challenge(status: 401 | 403, error: string | undefined, description: string, scope?: string): Response {
    const parts = error ? [`error="${error}"`, `error_description="${description}"`] : [];
    if (scope) parts.push(`scope="${scope}"`);
    parts.push(`resource_metadata="${this.metadataUrl}"`);
    return json(status, { ...(error ? { error } : {}), error_description: description }, {
      "www-authenticate": `Bearer ${parts.join(", ")}`
    });
  }

  async handle(request: IncomingMessage): Promise<Response> {
    const path = new URL(request.url ?? "/", "http://gateway").pathname;
    if (path === PRM_PATH && request.method === "GET") {
      return json(200, {
        resource: this.resourceUrl,
        authorization_servers: [ISSUER],
        scopes_supported: ["forecast:read"],
        bearer_methods_supported: ["header"]
      });
    }
    if (path !== "/mcp") return new Response("Not found", { status: 404 });
    if (request.method !== "POST") return new Response(null, { status: 405, headers: { allow: "POST" } });
    // This gateway serves non-browser hosts only, so any Origin is invalid.
    if (request.headers.origin !== undefined) return new Response("Browser origins aren't allowed", { status: 403 });
    if ((request.headers["content-type"] ?? "").split(";")[0]!.trim() !== "application/json") {
      return new Response("Send application/json", { status: 415 });
    }
    const body = await readBody(request);
    if (body === undefined) return new Response("Request body too large", { status: 413 });

    // 1. Who is calling? Identity comes only from the validated token.
    const authorization = request.headers.authorization;
    if (!authorization?.trim()) return this.challenge(401, undefined, "Send a bearer token", "forecast:read");
    let principal: AuthInfo;
    try {
      principal = await verifyBearerToken(authorization, {
        verifier: this.verifier,
        expectedResource: new URL(this.resourceUrl),
        resourceMetadataUrl: this.metadataUrl
      });
    } catch (error) {
      return bearerAuthChallengeResponse(error, { resourceMetadataUrl: this.metadataUrl });
    }

    // 2. Do the routing headers tell the truth about the body?
    let message: Message;
    try {
      message = JSON.parse(body.toString("utf8")) as Message;
    } catch {
      return rpcError(null, 400, -32700, "Parse error");
    }
    if (message === null || typeof message !== "object" || message.jsonrpc !== "2.0" || typeof message.method !== "string") {
      return rpcError(null, 400, -32600, "Send one JSON-RPC request object");
    }
    const id = message.id;
    if (typeof id !== "string" && !(typeof id === "number" && Number.isInteger(id))) {
      return rpcError(null, 400, -32600, "Request id must be a string or an integer");
    }
    for (const header of ROUTING_HEADERS) {
      if ((request.headersDistinct[header]?.length ?? 0) > 1) {
        return rpcError(id, 400, -32020, `${header} header appears more than once`);
      }
    }
    const single = (name: string) => request.headersDistinct[name]?.[0];
    const version = single("mcp-protocol-version");
    if (version === undefined) return rpcError(id, 400, -32020, "MCP-Protocol-Version header is required");
    if (version !== VERSION) {
      const unsupported = new UnsupportedProtocolVersionError({ supported: [VERSION], requested: version });
      return rpcError(id, 400, unsupported.code, unsupported.message, unsupported.data);
    }
    const verdict = classifyInboundRequest({
      httpMethod: "POST",
      protocolVersionHeader: version,
      mcpMethodHeader: single("mcp-method"),
      mcpNameHeader: single("mcp-name"),
      body: message
    });
    if (verdict.kind === "reject") return rpcError(id, verdict.httpStatus, verdict.code, verdict.message, verdict.data);
    if (verdict.kind === "legacy") return rpcError(id, 400, -32600, "Send a 2026-07-28 request envelope");
    // The SDK classifier only cross-checks headers that are present. Presence and
    // Mcp-Name are a separate server rung the SDK doesn't export, so check them here.
    const params = message.params ?? {};
    const method = message.method;
    const sentMethod = single("mcp-method");
    if (sentMethod === undefined) return rpcError(id, 400, -32020, `The body names method ${method} but the Mcp-Method header is absent`);
    const nameField = NAME_SOURCES[method];
    const bodyName = nameField === undefined ? undefined : params[nameField];
    if (typeof bodyName === "string") {
      const sentName = single("mcp-name");
      if (sentName === undefined) return rpcError(id, 400, -32020, `The body carries params.${nameField} but the Mcp-Name header is absent`);
      if (decodeValue(sentName.trim()) !== bodyName) {
        return rpcError(id, 400, -32020, `The Mcp-Name header doesn't match params.${nameField} in the body`);
      }
    }

    let name: string | undefined;
    let args: Record<string, unknown> | undefined;
    let required: readonly string[];
    if (method === "tools/call") {
      name = typeof params.name === "string" ? params.name : undefined;
      const tool = name === undefined ? undefined : this.policy.get(name);
      if (!tool) return json(403, { error: "access_denied", error_description: "No gateway policy allows this tool" });
      const rawArgs = params.arguments ?? {};
      if (rawArgs === null || typeof rawArgs !== "object" || Array.isArray(rawArgs)) {
        return rpcError(id, 400, -32602, "arguments must be an object");
      }
      args = rawArgs as Record<string, unknown>;
      const mismatch = validateParamHeaders(tool.declarations, args, single);
      if (mismatch) return rpcError(id, 400, mismatch.code, mismatch.message, mismatch.data);
      required = tool.scopes;
    } else if (METHOD_SCOPES[method]) {
      required = METHOD_SCOPES[method];
    } else {
      return json(403, { error: "access_denied", error_description: "No gateway policy allows this method" });
    }

    // 3. May this caller do what the body asks? Headers never grant anything.
    if (required.some((scope) => !principal.scopes.includes(scope))) {
      return bearerAuthChallengeResponse(
        new OAuthError(OAuthErrorCode.InsufficientScope, "The token lacks a scope this request needs"),
        { requiredScopes: [...required], resourceMetadataUrl: this.metadataUrl }
      );
    }

    // 4. Record a span, then forward the exact bytes that passed validation.
    const meta = (params._meta ?? {}) as Record<string, unknown>;
    const parent = parseTraceparent(meta.traceparent);
    this.spans.record("gateway", `POST /mcp ${method}`, childOf(parent), parent);
    const forward = new Headers();
    for (const [key, values] of Object.entries(request.headersDistinct)) {
      if (values && (FORWARDED_HEADERS.has(key) || key.startsWith("mcp-param-"))) {
        for (const value of values) forward.append(key, value);
      }
    }
    const upstream = await this.upstream(
      new Request(this.resourceUrl, { method: "POST", headers: forward, body: new Uint8Array(body) })
    );
    const audit: Record<string, string> = {};
    forward.forEach((value, key) => {
      if (key !== "authorization") audit[key] = value;
    });
    this.forwarded.push({
      requestId: id,
      method,
      name,
      arguments: args,
      subject: String(principal.extra?.subject ?? ""),
      headers: audit
    });
    const reply = await upstream.arrayBuffer();
    if (this.drop?.(message)) {
      // The server already did the work. The client sees a stream that ends with no response.
      this.drop = undefined;
      this.dropped.push(id);
      return new Response("", { status: 200, headers: { "content-type": "text/event-stream" } });
    }
    const headers: Record<string, string> = { "content-type": upstream.headers.get("content-type") ?? "application/json" };
    const challenge = upstream.headers.get("www-authenticate");
    if (challenge) headers["www-authenticate"] = challenge;
    return new Response(reply, { status: upstream.status, headers });
  }

  async serve(request: IncomingMessage, response: ServerResponse): Promise<void> {
    const reply = await this.handle(request);
    response.writeHead(reply.status, Object.fromEntries(reply.headers));
    response.end(Buffer.from(await reply.arrayBuffer()));
  }
}

export interface Stack {
  url: string;
  gateway: Gateway;
  /** The server's own HTTP entry. Tests call it directly to prove the server re-checks scopes. */
  upstream: Upstream;
  provider: ProviderStub;
  store: BookingStore;
  spans: SpanLog;
  close: () => Promise<void>;
}

/** Start the gateway on a loopback port, with the MCP server and provider stub in process. */
export async function startStack(port = 0): Promise<Stack> {
  const listener: Server = createServer();
  await new Promise<void>((resolve) => listener.listen(port, "127.0.0.1", resolve));
  const address = listener.address();
  if (address === null || typeof address === "string") throw new Error("The gateway didn't bind a TCP port");
  const url = `http://127.0.0.1:${address.port}/mcp`;
  const spans = new SpanLog();
  const store = new BookingStore();
  const provider = new ProviderStub(spans);
  const handler = createMcpHandler(({ authInfo }) => buildServer(authInfo, { provider, store, spans }), {
    legacy: "reject",
    responseMode: "json"
  });
  // The server validates the token again. A gateway is one layer, not the only one.
  const authenticate = requireBearerAuth({
    verifier: createVerifier(url),
    expectedResource: new URL(url),
    resourceMetadataUrl: url.replace("/mcp", PRM_PATH)
  });
  const upstream: Upstream = async (request) => {
    const authInfo = await authenticate(request);
    return authInfo instanceof Response ? authInfo : handler.fetch(request, { authInfo });
  };
  const gateway = new Gateway(url, upstream, buildPolicy(), spans);
  listener.on("request", (request: IncomingMessage, response: ServerResponse) => {
    gateway.serve(request, response).catch((error: unknown) => {
      response.writeHead(500).end(String(error));
    });
  });
  return {
    url,
    gateway,
    upstream,
    provider,
    store,
    spans,
    close: async () => {
      listener.closeAllConnections();
      await new Promise<void>((resolve, reject) => listener.close((error) => (error ? reject(error) : resolve())));
      await handler.close();
    }
  };
}
