// A host-side MCP client that mirrors headers, steps up scopes, and retries safely.
// It speaks raw Streamable HTTP so you can see every header. A test shows the
// SDK's own Client working through the same gateway.
import { randomBytes } from "node:crypto";

import {
  computeScopeUnion,
  extractWWWAuthenticateParams,
  validateAuthorizationResponseIssuer
} from "@modelcontextprotocol/client";

import { buildParamHeaders, encodeValue, scanDeclarations, type Declaration } from "./mcpParams.js";
import type { FakeAuthorizationServer } from "./tokens.js";
import { childOf, formatTraceparent, type SpanContext, type SpanLog } from "./tracing.js";

export const VERSION = "2026-07-28";
const NAME_KEYS: Readonly<Record<string, string>> = { "tools/call": "name", "prompts/get": "name", "resources/read": "uri" };

export class AccessDenied extends Error {
  constructor(readonly status: number, readonly error?: string, readonly scope?: string) {
    super(`HTTP ${status}: ${error ?? "access_denied"}`);
  }
}

/** The user refused the extra scopes. The client keeps its existing token. */
export class StepUpDeclined extends Error {}

/** The request may have run, but its response never arrived. */
export class ResponseLost extends Error {}

export class RpcError extends Error {
  constructor(readonly status: number, readonly code: number, message: string, readonly data?: unknown) {
    super(`HTTP ${status}: ${code} ${message}`);
  }
}

export interface HostClientOptions {
  authorizationServer: FakeAuthorizationServer;
  scopes: string[];
  maxStepUps?: number;
  trace?: SpanContext;
  tracestate?: string;
  baggage?: string;
  spans?: SpanLog;
}

type Json = Record<string, unknown>;

export class HostClient {
  token?: string;
  requestedScopes: string;
  readonly sentIds: number[] = [];
  readonly sentHeaders: Array<Record<string, string>> = [];
  private readonly stepUps = new Map<string, number>();
  private declarations = new Map<string, Declaration[]>();
  private nextId = 1;

  constructor(readonly url: string, private readonly options: HostClientOptions) {
    this.requestedScopes = options.scopes.join(" ");
  }

  /** Run consent and the code exchange. Throw before the exchange if anything looks wrong. */
  private async authorize(scopes: string): Promise<string> {
    const server = this.options.authorizationServer;
    const response = server.authorize(scopes.split(" "), this.url);
    // RFC 9207: compare `iss` before using the code, so a mixed-up server can't phish it.
    validateAuthorizationResponseIssuer({
      iss: response.iss,
      expectedIssuer: server.metadata.issuer,
      issParameterSupported: server.metadata.authorization_response_iss_parameter_supported
    });
    if (response.error === "access_denied" || response.code === undefined) throw new StepUpDeclined(scopes);
    return (await server.exchange(response.code, this.url)).access_token;
  }

  async signIn(): Promise<void> {
    this.token = await this.authorize(this.requestedScopes);
  }

  /** Return true when the caller should retry with a broader token. */
  private async stepUp(operation: string, challenged: string | undefined): Promise<boolean> {
    const attempts = this.stepUps.get(operation) ?? 0;
    if (attempts >= (this.options.maxStepUps ?? 1)) return false;
    this.stepUps.set(operation, attempts + 1);
    const wanted = computeScopeUnion(this.requestedScopes, challenged) ?? "";
    // A refusal throws here, before the existing token is replaced.
    this.token = await this.authorize(wanted);
    this.requestedScopes = wanted;
    return true;
  }

  private envelope(method: string, params: Json): { id: number; body: Json } {
    const id = this.nextId++;
    const meta: Json = {
      "io.modelcontextprotocol/protocolVersion": VERSION,
      "io.modelcontextprotocol/clientInfo": { name: "gateway-lab-host", version: "1.0.0" },
      "io.modelcontextprotocol/clientCapabilities": {}
    };
    const { trace, tracestate, baggage, spans } = this.options;
    if (trace) {
      const span = childOf(trace);
      spans?.record("host", method, span, trace);
      meta.traceparent = formatTraceparent(span);
      if (tracestate) meta.tracestate = tracestate;
      if (baggage) meta.baggage = baggage;
    }
    return { id, body: { jsonrpc: "2.0", id, method, params: { ...params, _meta: meta } } };
  }

  private async send(method: string, params: Json, extra: Record<string, string>): Promise<Json> {
    if (this.token === undefined) await this.signIn();
    const { id, body } = this.envelope(method, params);
    const headers: Record<string, string> = {
      "content-type": "application/json",
      accept: "application/json, text/event-stream",
      "mcp-protocol-version": VERSION,
      "mcp-method": method,
      ...extra
    };
    const nameKey = NAME_KEYS[method];
    if (nameKey) headers["mcp-name"] = encodeValue(String(params[nameKey]));
    this.sentIds.push(id);
    this.sentHeaders.push({ ...headers });
    let reply: Response;
    try {
      reply = await fetch(this.url, {
        method: "POST",
        headers: { ...headers, authorization: `Bearer ${this.token}` },
        body: JSON.stringify(body)
      });
    } catch (error) {
      throw new ResponseLost(`request ${id}: ${(error as Error).message}`);
    }
    if (reply.status === 401 || reply.status === 403) {
      if (reply.headers.has("www-authenticate")) {
        const challenge = extractWWWAuthenticateParams(reply);
        throw new AccessDenied(reply.status, challenge.error, challenge.scope);
      }
      const denial = (await reply.json().catch(() => ({}))) as Json;
      throw new AccessDenied(reply.status, typeof denial.error === "string" ? denial.error : undefined);
    }
    const message = await HostClient.read(reply, id);
    const error = message.error as { code: number; message: string; data?: unknown } | undefined;
    if (error) throw new RpcError(reply.status, error.code, error.message, error.data);
    return message.result as Json;
  }

  private static async read(reply: Response, id: number): Promise<Json> {
    const type = reply.headers.get("content-type") ?? "";
    if (type.startsWith("application/json")) return (await reply.json()) as Json;
    if (type.startsWith("text/event-stream")) {
      for (const line of (await reply.text()).split(/\r?\n/)) {
        if (!line.startsWith("data:")) continue;
        const event = JSON.parse(line.slice(5)) as Json;
        if (event.id === id && ("result" in event || "error" in event)) return event;
      }
    }
    throw new ResponseLost(`request ${id}: the stream ended without a response`);
  }

  async request(method: string, params: Json = {}, headers: Record<string, string> = {}): Promise<Json> {
    const operation = `${method}:${String(params.name ?? params.uri ?? "")}`;
    for (;;) {
      try {
        return await this.send(method, params, headers);
      } catch (error) {
        if (!(error instanceof AccessDenied) || error.status !== 403 || error.error !== "insufficient_scope") throw error;
        if (!(await this.stepUp(operation, error.scope))) throw error;
      }
    }
  }

  async listTools(): Promise<Json[]> {
    const kept: Json[] = [];
    this.declarations = new Map();
    for (const tool of (await this.request("tools/list")).tools as Json[]) {
      const scan = scanDeclarations(tool.inputSchema);
      // Clients MUST exclude a tool whose x-mcp-header annotations are invalid.
      if (!scan.valid) continue;
      this.declarations.set(String(tool.name), scan.declarations);
      kept.push(tool);
    }
    return kept;
  }

  async callTool(name: string, args: Json): Promise<Json> {
    if (!this.declarations.has(name)) await this.listTools();
    const mirrored = buildParamHeaders(this.declarations.get(name) ?? [], args);
    const result = await this.request("tools/call", { name, arguments: args }, mirrored);
    if (result.isError) throw new Error(JSON.stringify(result.content));
    return result.structuredContent as Json;
  }

  /** Retry a lost response as a new request with a new ID, reusing one operation key. */
  async bookSlot(region: string, slot: string, attempts = 2): Promise<Json> {
    const operationKey = randomBytes(24).toString("base64url");
    for (let attempt = 1; ; attempt++) {
      try {
        return await this.callTool("book_slot", { operation_key: operationKey, region, slot });
      } catch (error) {
        if (!(error instanceof ResponseLost) || attempt >= attempts) throw error;
      }
    }
  }
}
