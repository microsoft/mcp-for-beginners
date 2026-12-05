import assert from "node:assert/strict";
import { request as httpRequest } from "node:http";
import { after, before, describe, test } from "node:test";

import { Client, StreamableHTTPClientTransport } from "@modelcontextprotocol/client";

import { AccessDenied, HostClient, ResponseLost, StepUpDeclined } from "../src/client.js";
import { startStack, type Stack } from "../src/gateway.js";
import { scanDeclarations } from "../src/mcpParams.js";
import { PROVIDER_CREDENTIAL } from "../src/server.js";
import { FakeAuthorizationServer, mint } from "../src/tokens.js";
import { formatTraceparent, type SpanContext } from "../src/tracing.js";

const VERSION = "2026-07-28";
const ROOT: SpanContext = { traceId: "4bf92f3577b34da6a3ce929d0e0e4736", spanId: "00f067aa0ba902b7", flags: "01" };
const KEY = "op-key-0123456789abcdef";

let stack: Stack;
before(async () => {
  stack = await startStack();
});
after(async () => {
  await stack.close();
});

function rpc(method: string, params: Record<string, unknown> = {}, id: number | string = 1) {
  return {
    jsonrpc: "2.0",
    id,
    method,
    params: {
      ...params,
      _meta: {
        "io.modelcontextprotocol/protocolVersion": VERSION,
        "io.modelcontextprotocol/clientInfo": { name: "gateway-lab-test", version: "1.0.0" },
        "io.modelcontextprotocol/clientCapabilities": {},
        ...((params._meta as object | undefined) ?? {})
      }
    }
  };
}

function headers(method: string, token: string, name?: string, extra: Record<string, string> = {}): Record<string, string> {
  return {
    "content-type": "application/json",
    accept: "application/json, text/event-stream",
    authorization: `Bearer ${token}`,
    "mcp-protocol-version": VERSION,
    "mcp-method": method,
    ...(name === undefined ? {} : { "mcp-name": name }),
    ...extra
  };
}

async function post(body: unknown, sent: Record<string, string>): Promise<{ status: number; json: any; challenge: string | null }> {
  const response = await fetch(stack.url, { method: "POST", headers: sent, body: JSON.stringify(body) });
  const text = await response.text();
  return { status: response.status, json: text ? JSON.parse(text) : undefined, challenge: response.headers.get("www-authenticate") };
}

const token = (scopes: string[], options: Partial<Parameters<typeof mint>[2]> = {}) =>
  mint("alice", scopes, { audience: stack.url, ...options });

const forecastCall = (region: string) => rpc("tools/call", { name: "get_forecast", arguments: { region } });

function bookings(): number {
  return stack.store.sideEffects;
}

describe("routing headers must match the body", () => {
  test("tools/list without Mcp-Name passes", async () => {
    const reply = await post(rpc("tools/list"), headers("tools/list", await token([])));
    assert.equal(reply.status, 200);
    assert.deepEqual(reply.json.result.tools.map((tool: { name: string }) => tool.name).sort(), ["book_slot", "get_forecast"]);
  });

  test("missing Mcp-Method is rejected with 400 and -32020", async () => {
    const sent = headers("tools/list", await token([]));
    delete sent["mcp-method"];
    const reply = await post(rpc("tools/list"), sent);
    assert.equal(reply.status, 400);
    assert.equal(reply.json.error.code, -32020);
  });

  test("Mcp-Method that disagrees with the body is rejected", async () => {
    const reply = await post(rpc("tools/list"), headers("server/discover", await token([])));
    assert.equal(reply.status, 400);
    assert.equal(reply.json.error.code, -32020);
  });

  test("Mcp-Name that disagrees with the body is rejected and not forwarded", async () => {
    const before = stack.gateway.forwarded.length;
    const reply = await post(forecastCall("north"), headers("tools/call", await token(["forecast:read"]), "book_slot", { "mcp-param-region": "north" }));
    assert.equal(reply.status, 400);
    assert.equal(reply.json.error.code, -32020);
    assert.equal(stack.gateway.forwarded.length, before);
  });

  test("a tools/call without Mcp-Name is rejected and not forwarded", async () => {
    const before = stack.gateway.forwarded.length;
    const reply = await post(forecastCall("north"), headers("tools/call", await token(["forecast:read"]), undefined, { "mcp-param-region": "north" }));
    assert.equal(reply.status, 400);
    assert.equal(reply.json.error.code, -32020);
    assert.equal(stack.gateway.forwarded.length, before);
  });

  test("missing protocol version is -32020 and an older one is -32022", async () => {
    const sent = headers("tools/list", await token([]));
    delete sent["mcp-protocol-version"];
    const missing = await post(rpc("tools/list"), sent);
    assert.equal(missing.status, 400);
    assert.equal(missing.json.error.code, -32020);
    const older = await post(rpc("tools/list"), { ...sent, "mcp-protocol-version": "2025-11-25" });
    assert.equal(older.status, 400);
    assert.equal(older.json.error.code, -32022);
    assert.deepEqual(older.json.error.data.supported, [VERSION]);
  });

  test("a repeated routing header is rejected", async () => {
    const body = JSON.stringify(rpc("tools/list"));
    const { status, text } = await new Promise<{ status: number; text: string }>((resolve, reject) => {
      const outgoing = httpRequest(stack.url, { method: "POST", headers: {} }, (incoming) => {
        let text = "";
        incoming.on("data", (chunk) => (text += chunk));
        incoming.on("end", () => resolve({ status: incoming.statusCode ?? 0, text }));
      });
      outgoing.on("error", reject);
      void token([]).then((value) => {
        const sent = headers("tools/list", value);
        for (const [key, header] of Object.entries(sent)) outgoing.setHeader(key, header);
        outgoing.setHeader("mcp-method", ["tools/list", "tools/list"]);
        outgoing.end(body);
      });
    });
    assert.equal(status, 400);
    assert.equal(JSON.parse(text).error.code, -32020);
  });
});

describe("Mcp-Param-Region mirrors the annotated region argument", () => {
  test("the listed schema carries x-mcp-header and the SDK client mirrors it", async () => {
    const client = new Client({ name: "sdk-host", version: "1.0.0" }, { versionNegotiation: { mode: { pin: VERSION } } });
    const transport = new StreamableHTTPClientTransport(new URL(stack.url), {
      requestInit: { headers: { authorization: `Bearer ${await token(["forecast:read"])}` } }
    });
    await client.connect(transport);
    try {
      const { tools } = await client.listTools();
      const forecast = tools.find((tool) => tool.name === "get_forecast");
      assert.equal((forecast?.inputSchema.properties?.region as Record<string, unknown>)["x-mcp-header"], "Region");
      const result = await client.callTool({ name: "get_forecast", arguments: { region: "south" } });
      assert.equal((result.structuredContent as { summary: string }).summary, "Warm, light wind");
      assert.equal(stack.gateway.forwarded.at(-1)?.headers["mcp-param-region"], "south");
    } finally {
      await client.close();
    }
  });

  test("a Region header that disagrees with the body is rejected and not forwarded", async () => {
    const before = stack.gateway.forwarded.length;
    const reply = await post(forecastCall("north"), headers("tools/call", await token(["forecast:read"]), "get_forecast", { "mcp-param-region": "south" }));
    assert.equal(reply.status, 400);
    assert.equal(reply.json.error.code, -32020);
    assert.equal(reply.json.error.data.mismatch.header, "Mcp-Param-Region");
    assert.equal(stack.gateway.forwarded.length, before);
  });

  test("a missing Region header is rejected", async () => {
    const reply = await post(forecastCall("north"), headers("tools/call", await token(["forecast:read"]), "get_forecast"));
    assert.equal(reply.status, 400);
    assert.equal(reply.json.error.code, -32020);
  });

  test("valid and invalid x-mcp-header annotations", () => {
    const property = (extra: Record<string, unknown>) => ({ type: "object", properties: { region: { type: "string", ...extra } } });
    assert.deepEqual(scanDeclarations(property({ "x-mcp-header": "Region" })), {
      valid: true,
      declarations: [{ path: ["region"], header: "Region", type: "string" }]
    });
    assert.equal(scanDeclarations(property({ "x-mcp-header": "Re gion" })).valid, false, "not an RFC 9110 token");
    assert.equal(scanDeclarations(property({ "x-mcp-header": "" })).valid, false, "empty");
    assert.equal(scanDeclarations({ type: "object", properties: { size: { type: "number", "x-mcp-header": "Size" } } }).valid, false, "number");
    assert.equal(
      scanDeclarations({ type: "object", properties: { a: { type: "string", "x-mcp-header": "Zone" }, b: { type: "string", "x-mcp-header": "zone" } } }).valid,
      false,
      "case-insensitive duplicate"
    );
    assert.equal(
      scanDeclarations({ type: "object", properties: { tags: { type: "array", items: { type: "string", "x-mcp-header": "Tag" } } } }).valid,
      false,
      "under items"
    );
  });
});

describe("authorization comes from the token, never from headers", () => {
  test("a missing token gets 401 with resource metadata and no error code", async () => {
    const sent = headers("tools/list", "x");
    delete sent.authorization;
    const reply = await post(rpc("tools/list"), sent);
    assert.equal(reply.status, 401);
    assert.match(reply.challenge ?? "", /resource_metadata="http:\/\/127\.0\.0\.1:\d+\/\.well-known\/oauth-protected-resource\/mcp"/);
    assert.doesNotMatch(reply.challenge ?? "", /error=/);
  });

  test("a token from the wrong issuer gets 401 even with every scope", async () => {
    const forged = await token(["forecast:read", "slots:admin"], { issuer: "http://127.0.0.1/other-issuer" });
    const reply = await post(rpc("tools/list"), headers("tools/list", forged));
    assert.equal(reply.status, 401);
    assert.match(reply.challenge ?? "", /error="invalid_token"/);
    assert.match(reply.json.error_description, /untrusted issuer/);
  });

  test("a token for another resource gets 401", async () => {
    const reply = await post(rpc("tools/list"), headers("tools/list", await token(["forecast:read"], { audience: "http://127.0.0.1:1/mcp" })));
    assert.equal(reply.status, 401);
    assert.match(reply.json.error_description, /different resource/);
  });

  test("an expired token gets 401", async () => {
    const reply = await post(rpc("tools/list"), headers("tools/list", await token(["forecast:read"], { lifetimeSeconds: -60 })));
    assert.equal(reply.status, 401);
    assert.match(reply.json.error_description, /expired/);
  });

  test("a missing scope gets 403 insufficient_scope with the scope to request", async () => {
    const reply = await post(
      rpc("tools/call", { name: "book_slot", arguments: { operation_key: KEY, region: "north", slot: "09:30" } }),
      headers("tools/call", await token(["forecast:read"]), "book_slot", { "mcp-param-admin": "true" })
    );
    assert.equal(reply.status, 403);
    assert.match(reply.challenge ?? "", /error="insufficient_scope"/);
    assert.match(reply.challenge ?? "", /scope="slots:book"/);
    assert.match(reply.challenge ?? "", /resource_metadata="/);
  });

  test("projected headers don't authorize: headers name an allowed tool, the body names another", async () => {
    const before = bookings();
    const reply = await post(
      rpc("tools/call", { name: "book_slot", arguments: { operation_key: KEY, region: "north", slot: "09:30" } }),
      headers("tools/call", await token(["forecast:read"]), "get_forecast", { "mcp-param-region": "north" })
    );
    assert.equal(reply.status, 400);
    assert.equal(reply.json.error.code, -32020);
    assert.equal(bookings(), before);
  });

  test("identity comes from the token, not clientInfo or a header", async () => {
    const body = rpc("tools/call", {
      name: "book_slot",
      arguments: { operation_key: "identity-key-0123456789", region: "east", slot: "10:00" },
      _meta: { "io.modelcontextprotocol/clientInfo": { name: "mallory", version: "1.0.0" } }
    });
    const reply = await post(body, headers("tools/call", await token(["slots:admin"]), "book_slot", { "mcp-param-region": "east", "x-user": "mallory" }));
    assert.equal(reply.status, 200);
    assert.equal(reply.json.result.structuredContent.booked_for, "alice");
    assert.equal(stack.gateway.forwarded.at(-1)?.subject, "alice");
    assert.equal(stack.gateway.forwarded.at(-1)?.headers["x-user"], undefined);
  });

  test("the server re-checks scopes when the gateway is bypassed", async () => {
    const before = bookings();
    const reply = await stack.upstream(
      new Request(stack.url, {
        method: "POST",
        headers: headers("tools/call", await token(["forecast:read"]), "book_slot", { "mcp-param-region": "north" }),
        body: JSON.stringify(rpc("tools/call", { name: "book_slot", arguments: { operation_key: KEY, region: "north", slot: "09:30" } }))
      })
    );
    assert.equal(reply.status, 403);
    assert.match(reply.headers.get("www-authenticate") ?? "", /insufficient_scope/);
    assert.equal(bookings(), before);
  });
});

describe("step-up authorization", () => {
  test("challenge, consent, union of scopes, and one retry", async () => {
    const issuer = new FakeAuthorizationServer();
    const client = new HostClient(stack.url, { authorizationServer: issuer, scopes: ["forecast:read"] });
    await client.callTool("get_forecast", { region: "north" });
    const booking = await client.bookSlot("west", "11:00");
    assert.equal(booking.replayed, false);
    assert.deepEqual(issuer.consentPrompts, [["forecast:read"], ["forecast:read", "slots:book"]]);
    assert.equal(issuer.tokenRequests.length, 2);
    assert.equal(client.requestedScopes, "forecast:read slots:book");
    const bookingIds = client.sentIds.slice(-2);
    assert.notEqual(bookingIds[0], bookingIds[1], "the retry is a new JSON-RPC request");
    await client.callTool("get_forecast", { region: "east" });
  });

  test("a refusal keeps existing access and doesn't loop", async () => {
    const issuer = new FakeAuthorizationServer({ consent: (scopes) => !scopes.includes("slots:book") });
    const client = new HostClient(stack.url, { authorizationServer: issuer, scopes: ["forecast:read"] });
    await client.callTool("get_forecast", { region: "north" });
    const original = client.token;
    const before = bookings();
    await assert.rejects(client.bookSlot("north", "12:00"), StepUpDeclined);
    await assert.rejects(client.bookSlot("north", "12:00"), AccessDenied);
    assert.equal(issuer.consentPrompts.length, 2, "one sign-in and one declined step-up");
    assert.equal(issuer.tokenRequests.length, 1);
    assert.equal(client.token, original);
    assert.equal(bookings(), before);
    await client.callTool("get_forecast", { region: "south" });
  });

  test("retries are bounded when the issuer grants only a subset", async () => {
    const issuer = new FakeAuthorizationServer({ grantable: ["forecast:read"] });
    const client = new HostClient(stack.url, { authorizationServer: issuer, scopes: ["forecast:read"] });
    await assert.rejects(client.bookSlot("north", "13:00"), (error: unknown) => error instanceof AccessDenied && error.status === 403);
    assert.equal(issuer.tokenRequests.length, 2);
  });

  test("RFC 9207: a wrong or missing iss stops before the token exchange", async () => {
    for (const responseIssuer of ["http://127.0.0.1/evil", null]) {
      const issuer = new FakeAuthorizationServer({ responseIssuer });
      const client = new HostClient(stack.url, { authorizationServer: issuer, scopes: ["forecast:read"] });
      await assert.rejects(client.signIn());
      assert.equal(issuer.tokenRequests.length, 0);
      assert.equal(client.token, undefined);
    }
  });
});

describe("W3C trace context crosses the MCP hop", () => {
  test("same trace ID, new span IDs, tracestate kept, sensitive baggage dropped", async () => {
    const client = new HostClient(stack.url, {
      authorizationServer: new FakeAuthorizationServer(),
      scopes: ["forecast:read"],
      trace: ROOT,
      tracestate: "lab=gateway",
      baggage: "tenant=contoso ; user.email=alice@example.com;private,user.email=alice@example.com",
      spans: stack.spans
    });
    const forecast = await client.callTool("get_forecast", { region: "north" });
    assert.equal(forecast.trace_id, ROOT.traceId);
    const host = stack.spans.spans.filter((span) => span.service === "host" && span.name === "tools/call").at(-1)!;
    const gateway = stack.spans.spans.filter((span) => span.service === "gateway" && span.parentSpanId === host.spanId);
    const server = stack.spans.spans.filter((span) => span.service === "server" && span.parentSpanId === host.spanId);
    assert.equal(host.parentSpanId, ROOT.spanId);
    assert.equal(gateway.length, 1);
    assert.equal(server.length, 1);
    const provider = stack.spans.spans.filter((span) => span.service === "provider" && span.parentSpanId === server[0]!.spanId);
    assert.equal(provider.length, 1);
    const chain = [host, gateway[0]!, server[0]!, provider[0]!];
    assert.ok(chain.every((span) => span.traceId === ROOT.traceId));
    assert.equal(new Set([ROOT.spanId, ...chain.map((span) => span.spanId)]).size, 5, "every hop has its own span ID");
    const seen = stack.provider.requests.at(-1)!;
    assert.equal(seen.traceparent, formatTraceparent({ ...ROOT, spanId: server[0]!.spanId }));
    assert.equal(seen.tracestate, "lab=gateway");
    assert.equal(seen.baggage, "tenant=contoso");
    assert.equal(seen.authorization, PROVIDER_CREDENTIAL, "the user's token never reaches the provider");
  });

  test("an encoded semicolon in an allowed baggage value is preserved", async () => {
    const client = new HostClient(stack.url, {
      authorizationServer: new FakeAuthorizationServer(),
      scopes: ["forecast:read"],
      trace: ROOT,
      baggage: "tenant=contoso%3Bwest;private"
    });
    await client.callTool("get_forecast", { region: "west" });
    assert.equal(stack.provider.requests.at(-1)!.baggage, "tenant=contoso%3Bwest");
  });

  test("a malformed traceparent starts a new trace instead of failing the call", async () => {
    const body = rpc("tools/call", { name: "get_forecast", arguments: { region: "west" }, _meta: { traceparent: "00-not-a-trace" } });
    const reply = await post(body, headers("tools/call", await token(["forecast:read"]), "get_forecast", { "mcp-param-region": "west" }));
    assert.equal(reply.status, 200);
    const seen = stack.provider.requests.at(-1)!;
    assert.match(seen.traceparent ?? "", /^00-[0-9a-f]{32}-[0-9a-f]{16}-01$/);
    assert.equal(seen.tracestate, null);
  });
});

describe("a dropped response is retried without a second side effect", () => {
  test("new request ID, same operation key, one booking", async () => {
    const client = new HostClient(stack.url, { authorizationServer: new FakeAuthorizationServer(), scopes: ["forecast:read", "slots:book"] });
    await client.listTools();
    const before = bookings();
    stack.gateway.dropResponseOnce((message) => message.params?.name === "book_slot");
    const booking = await client.bookSlot("south", "14:30");
    assert.equal(booking.replayed, true);
    assert.equal(bookings(), before + 1);
    assert.equal(stack.gateway.dropped.length, 1);
    const attempts = stack.gateway.forwarded.filter((record) => record.name === "book_slot").slice(-2);
    assert.notEqual(attempts[0]!.requestId, attempts[1]!.requestId);
    assert.equal(attempts[0]!.arguments!.operation_key, attempts[1]!.arguments!.operation_key);
    assert.ok(client.sentHeaders.every((sent) => !("last-event-id" in sent)));
  });

  test("a lost response surfaces as ResponseLost when retries run out", async () => {
    const client = new HostClient(stack.url, { authorizationServer: new FakeAuthorizationServer(), scopes: ["forecast:read", "slots:book"] });
    await client.listTools();
    stack.gateway.dropResponseOnce((message) => message.params?.name === "book_slot");
    await assert.rejects(client.bookSlot("east", "15:00", 1), ResponseLost);
  });
});
