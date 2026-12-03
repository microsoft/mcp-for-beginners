import assert from "node:assert/strict";
import { test } from "node:test";
import { request } from "node:http";

import { Client, StreamableHTTPClientTransport } from "@modelcontextprotocol/client";
import { createMcpHandler, type AuthInfo } from "@modelcontextprotocol/server";

import { mcpRoutePath, parsePort } from "../src/config.js";
import { buildServer } from "../src/mcp.js";
import { rpcHeaders, rpcRequest, startFixture } from "./fixture.js";

test("parses only a complete integer port", () => {
  assert.equal(parsePort("3001"), 3001);
  assert.throws(() => parsePort("3001abc"), /PORT must be an integer/);
  assert.throws(() => parsePort("3001.5"), /PORT must be an integer/);
});

test("serves every tool over authenticated modern HTTP without a session", async (context) => {
  const fixture = await startFixture();
  context.after(() => fixture.close());
  const token = await fixture.issueToken();
  const invoke = async (method: string, params: Record<string, unknown> = {}, name?: string) => {
    const response = await fetch(fixture.resource, {
      method: "POST",
      headers: rpcHeaders(method, token, name),
      body: JSON.stringify(rpcRequest(method, params))
    });
    assert.equal(response.status, 200);
    assert.equal(response.headers.get("mcp-session-id"), null);
    return response.json();
  };
  const discovered = await invoke("server/discover");
  assert.deepEqual(discovered.result.supportedVersions, ["2026-07-28"]);
  const listed = await invoke("tools/list");
  assert.deepEqual(listed.result.tools.map((tool: { name: string }) => tool.name).sort(),
    ["greet", "registration-info"]);
  assert.equal(listed.result.ttlMs, 0);
  assert.equal(listed.result.cacheScope, "private");
  const registration = await invoke("tools/call",
    { name: "registration-info", arguments: {} }, "registration-info");
  assert.equal(registration.result.resultType, "complete");
  assert.equal(registration.result.structuredContent.mechanism, "cimd");
  const greeting = await invoke("tools/call",
    { name: "greet", arguments: { name: "Learner" } }, "greet");
  assert.equal(greeting.result.resultType, "complete");
  assert.deepEqual(greeting.result.content, [{ type: "text", text: "Hello, Learner." }]);
  for (const method of ["GET", "DELETE"]) {
    const response = await fetch(fixture.resource, {
      method, headers: { authorization: `Bearer ${token}` }
    });
    assert.equal(response.status, 405);
  }
});

test("enforces version and mirrored request headers before tool dispatch", async (context) => {
  const fixture = await startFixture();
  context.after(() => fixture.close());
  const token = await fixture.issueToken();
  const body = rpcRequest("tools/call", { name: "greet", arguments: { name: "Learner" } });
  const cases = [
    { header: "Mcp-Method", value: undefined },
    { header: "Mcp-Method", value: "tools/list" },
    { header: "Mcp-Name", value: undefined },
    { header: "Mcp-Name", value: "registration-info" },
    { header: "MCP-Protocol-Version", value: undefined },
    { header: "MCP-Protocol-Version", value: "1900-01-01" }
  ];
  for (const { header, value } of cases) {
    const headers = rpcHeaders("tools/call", token, "greet");
    if (value) headers.set(header, value);
    else headers.delete(header);
    const response = await fetch(fixture.resource, {
      method: "POST", headers, body: JSON.stringify(body)
    });
    assert.equal(response.status, 400, header);
    assert((await response.json()).error, header);
  }
  const unsupported = rpcRequest("tools/list");
  unsupported.params._meta["io.modelcontextprotocol/protocolVersion"] = "1900-01-01";
  const headers = rpcHeaders("tools/list", token);
  headers.set("MCP-Protocol-Version", "1900-01-01");
  const response = await fetch(fixture.resource, {
    method: "POST", headers, body: JSON.stringify(unsupported)
  });
  assert.equal(response.status, 400);
  const error = (await response.json()).error;
  assert.equal(error.code, -32022);
  assert.deepEqual(error.data.supported, ["2026-07-28"]);
  const legacy = await fetch(fixture.resource, {
    method: "POST",
    headers: { authorization: `Bearer ${token}`, "content-type": "application/json" },
    body: JSON.stringify({ jsonrpc: "2.0", id: 1, method: "initialize", params: {} })
  });
  assert.equal(legacy.status, 400);
  assert.equal((await legacy.json()).error.code, -32022);
});

test("publishes discovery, rejects invalid tokens, and challenges insufficient scope", async (context) => {
  const fixture = await startFixture();
  context.after(() => fixture.close());
  const missing = await fetch(fixture.resource, { method: "POST" });
  assert.equal(missing.status, 401);
  const metadataUrl = `${new URL(fixture.resource).origin}/.well-known/oauth-protected-resource/mcp`;
  assert(missing.headers.get("www-authenticate")?.includes(metadataUrl));
  const metadata = await (await fetch(metadataUrl)).json();
  assert.equal(metadata.resource, fixture.resource);
  assert.deepEqual(metadata.authorization_servers, [fixture.issuer]);
  assert.deepEqual(metadata.scopes_supported, ["tool:greet"]);
  for (const claims of [
    { exp: Math.floor(Date.now() / 1000) - 30 },
    { aud: "https://other.example.com/mcp" },
    { iss: "https://other.example.com/" },
    { client_id: "" },
    { exp: undefined }
  ]) {
    const response = await fetch(fixture.resource, {
      method: "POST", headers: rpcHeaders("tools/list", await fixture.issueToken(claims)),
      body: JSON.stringify(rpcRequest("tools/list"))
    });
    assert.equal(response.status, 401, JSON.stringify(claims));
    assert.equal((await response.json()).error, "invalid_token");
  }
  const token = await fixture.issueToken();
  const [protectedHeader, payload] = token.split(".");
  const invalidSignature = `${protectedHeader}.${payload}.${Buffer.alloc(256).toString("base64url")}`;
  for (const authorization of ["Basic abc", "Bearer", "Bearer invalid", `Bearer ${invalidSignature}`, `Bearer ${token} extra`]) {
    const headers = rpcHeaders("tools/list", token);
    headers.set("authorization", authorization);
    const response = await fetch(fixture.resource, {
      method: "POST", headers, body: JSON.stringify(rpcRequest("tools/list"))
    });
    assert.equal(response.status, 401, authorization.split(" ")[0]);
  }
  const lowerCaseBearer = rpcHeaders("tools/list", token);
  lowerCaseBearer.set("authorization", `bearer  ${token}`);
  const accepted = await fetch(fixture.resource, {
    method: "POST", headers: lowerCaseBearer, body: JSON.stringify(rpcRequest("tools/list"))
  });
  assert.equal(accepted.status, 200);
  const scopeToken = await fixture.issueToken({ scope: "profile" });
  const denied = await fetch(fixture.resource, {
    method: "POST", headers: rpcHeaders("tools/call", scopeToken, "greet"),
    body: JSON.stringify(rpcRequest("tools/call", { name: "greet", arguments: { name: "Learner" } }))
  });
  assert.equal(denied.status, 403);
  assert.equal((await denied.json()).error, "insufficient_scope");
  assert(denied.headers.get("www-authenticate")?.includes('scope="tool:greet"'));
  assert(denied.headers.get("www-authenticate")?.includes(metadataUrl));
  const allowed = await fetch(fixture.resource, {
    method: "POST", headers: rpcHeaders("tools/call", scopeToken, "registration-info"),
    body: JSON.stringify(rpcRequest("tools/call", { name: "registration-info", arguments: {} }))
  });
  assert.equal(allowed.status, 200);
});

test("rejects unexpected Host and Origin values even with a valid token", async (context) => {
  const fixture = await startFixture();
  context.after(() => fixture.close());
  const token = await fixture.issueToken();
  const hostStatus = await new Promise<number | undefined>((resolve, reject) => {
    const req = request(fixture.resource, {
      method: "POST",
      headers: { ...Object.fromEntries(rpcHeaders("tools/list", token)), host: "unexpected.example" }
    }, response => {
      response.resume();
      response.on("end", () => resolve(response.statusCode));
    });
    req.on("error", reject);
    req.end(JSON.stringify(rpcRequest("tools/list")));
  });
  assert.equal(hostStatus, 403);
  for (const value of ["https://unexpected.example", "null"]) {
    const headers = rpcHeaders("tools/list", token);
    headers.set("Origin", value);
    const response = await fetch(fixture.resource, {
      method: "POST", headers, body: JSON.stringify(rpcRequest("tools/list"))
    });
    assert.equal(response.status, 403);
  }
});

test("uses the configured MCP server pathname", () => {
  assert.equal(mcpRoutePath(new URL("https://server.example.com/api/mcp")), "/api/mcp");
});

test("serves registration information over MCP 2026-07-28", async () => {
  const authInfo: AuthInfo = {
    token: "verified-in-test",
    clientId: "https://client.example.com/oauth/metadata.json",
    scopes: ["tool:greet"],
    expiresAt: Math.floor(Date.now() / 1000) + 300
  };
  const handler = createMcpHandler(({ authInfo: requestAuth }) =>
    buildServer(requestAuth),
    { legacy: "reject" }
  );
  const transport = new StreamableHTTPClientTransport(new URL("http://test.local/mcp"), {
    fetch: (url, init) => handler.fetch(new Request(url, init), { authInfo })
  });
  const client = new Client(
    { name: "course-test-client", version: "1.0.0" },
    { versionNegotiation: { mode: { pin: "2026-07-28" } } }
  );

  try {
    await client.connect(transport);
    const result = await client.callTool({ name: "registration-info", arguments: {} });
    assert.deepEqual(result.structuredContent, {
      mechanism: "cimd",
      clientId: authInfo.clientId,
      explanation: "The client_id is an HTTPS URL with a path, matching the CIMD identifier shape."
    });
  } finally {
    await client.close();
    await handler.close();
  }
});