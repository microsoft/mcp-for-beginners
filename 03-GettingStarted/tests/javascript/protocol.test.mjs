import assert from "node:assert/strict";
import { spawn } from "node:child_process";
import { createRequire } from "node:module";
import { createServer } from "node:net";
import { once } from "node:events";
import { fileURLToPath } from "node:url";
import { resolve } from "node:path";
import { createInterface } from "node:readline";
import { test } from "node:test";
import { request as httpRequest } from "node:http";
import { readFileSync } from "node:fs";

const root = fileURLToPath(new URL("../../", import.meta.url));
const require = createRequire(resolve(root, "01-first-server/solution/typescript/package.json"));
const { Client, StreamableHTTPClientTransport } = require("@modelcontextprotocol/client");
const { StdioClientTransport } = require("@modelcontextprotocol/client/stdio");
const typescript = require("typescript");
const pin = { versionNegotiation: { mode: { pin: "2026-07-28" } } };
const envelope = (version = "2026-07-28") => ({
  "io.modelcontextprotocol/protocolVersion": version,
  "io.modelcontextprotocol/clientCapabilities": {},
  "io.modelcontextprotocol/clientInfo": { name: "module03-protocol-test", version: "1.0.0" },
});
const targets = [
  ["01-first-server/solution/typescript", ["build/index.js"]],
  ["02-client/solution/typescript", ["build/index.js"]],
  ["03-llm-client/solution/typescript", ["build/index.js"]],
  ["05-stdio-server/solution/typescript", ["build/index.js"]],
  ["10-advanced/code/typescript", ["build/app.js"]],
  ["samples/javascript", ["index.js"]],
  ["samples/typescript", ["build/index.js"]],
  ["15-mcp-apps/code/typescript/my-app", ["--import", "tsx", "main.ts", "--stdio"]],
  ["15-mcp-apps/assignment/typescript/my-app", ["--import", "tsx", "main.ts"]],
];
const argumentsFor = {
  add: { a: 8, b: 4 }, subtract: { a: 8, b: 4 }, multiply: { a: 8, b: 4 }, divide: { a: 8, b: 4 },
  get_greeting: { name: "Ada" }, get_server_info: {}, ping: {}, "play-rps": { choice: "rock" },
  "get-app-info": {}, "get-faq": { query: "shipping" }, "get-time": {}, "simple-click": {},
};

function complete(result, cacheable = false) {
  assert.equal(result.resultType, "complete");
  if (cacheable) {
    assert.equal(typeof result.ttlMs, "number");
    assert.equal(result.cacheScope, "private");
  }
}

for (const [directory, args] of targets) {
  test(`${directory}: official SDK discovery and every exposed feature`, { timeout: 20000 }, async t => {
    const cwd = resolve(root, directory);
    const client = new Client({ name: "module03-test", version: "1.0.0" }, pin);
    t.after(() => client.close());
    await client.connect(new StdioClientTransport({ command: process.execPath, args, cwd }));
    assert.equal(client.getProtocolEra(), "modern");
    const discovery = await client.discover();
    assert.ok(discovery.supportedVersions.includes("2026-07-28"));
    const listing = await client.listTools();
    assert.deepEqual((await client.listTools({}, { cache: "bypass" })).tools, listing.tools);
    for (const tool of listing.tools) {
      assert.ok(Object.hasOwn(argumentsFor, tool.name), `Uncovered tool ${tool.name}`);
      const result = await client.callTool({ name: tool.name, arguments: argumentsFor[tool.name] });
      assert.notEqual(result.isError, true, tool.name);
      assert.ok(result.content.length > 0);
    }
    if (discovery.capabilities.resources) {
      const resources = await client.listResources();
      assert.deepEqual((await client.listResources({}, { cache: "bypass" })).resources, resources.resources);
      for (const resource of resources.resources) assert.ok((await client.readResource({ uri: resource.uri })).contents.length > 0);
      const templates = await client.listResourceTemplates();
      for (const template of templates.resourceTemplates) {
        assert.equal(template.uriTemplate, "greeting://{name}");
        const resource = await client.readResource({ uri: "greeting://Ada" });
        assert.equal(resource.contents[0].text, "Hello, Ada!");
      }
      await assert.rejects(client.readResource({ uri: "missing://resource" }), error => error.code === -32602);
    }
    if (discovery.capabilities.prompts) {
      const prompts = await client.listPrompts();
      for (const prompt of prompts.prompts) {
        const result = await client.getPrompt({ name: prompt.name, arguments: { code: "const x = 1;" } });
        assert.match(result.messages[0].content.text, /const x = 1;/);
      }
    }
    await client.close();

    // Raw requests prove wire error/metadata behavior independently of SDK result parsing.
    const child = spawn(process.execPath, args, { cwd, stdio: ["pipe", "pipe", "pipe"] });
    t.after(() => child.kill());
    const output = createInterface({ input: child.stdout });
    t.after(() => output.close());
    const iterator = output[Symbol.asyncIterator]();
    let id = 0;
    async function raw(method, params = {}, version = "2026-07-28", expectedError) {
      id++;
      child.stdin.write(JSON.stringify({
        jsonrpc: "2.0", id, method, params: { ...params, _meta: envelope(version) },
      }) + "\n");
      const line = await iterator.next();
      assert.equal(line.done, false);
      const response = JSON.parse(line.value);
      assert.equal(response.id, id);
      if (expectedError) { assert.equal(response.error?.code, expectedError); return; }
      assert.equal(response.error, undefined, JSON.stringify(response.error));
      complete(response.result, ["server/discover", "tools/list", "resources/list", "resources/templates/list", "resources/read", "prompts/list"].includes(method));
      return response.result;
    }
    await raw("tools/list", {}, "1900-01-01", -32022);
    await raw("server/discover");
    const rawTools = await raw("tools/list");
    assert.deepEqual((await raw("tools/list")).tools, rawTools.tools);
    for (const tool of rawTools.tools) await raw("tools/call", { name: tool.name, arguments: argumentsFor[tool.name] });
    if (discovery.capabilities.resources) {
      const resources = await raw("resources/list");
      for (const resource of resources.resources) await raw("resources/read", { uri: resource.uri });
      const templates = await raw("resources/templates/list");
      for (const template of templates.resourceTemplates) await raw("resources/read", { uri: template.uriTemplate.replace("{name}", "Ada") });
    }
    if (discovery.capabilities.prompts) {
      const prompts = await raw("prompts/list");
      for (const prompt of prompts.prompts) await raw("prompts/get", { name: prompt.name, arguments: { code: "const x = 1;" } });
    }
  });
}

async function unusedPort() {
  const server = createServer();
  server.listen(0, "127.0.0.1");
  await once(server, "listening");
  const port = server.address().port;
  await new Promise(resolve => server.close(resolve));
  return port;
}

for (const [directory, args, kind] of [
  ["11-simple-auth/code/basic/typescript", ["build/server.js"], "bearer"],
  ["11-simple-auth/solution/typescript", ["build/server.js"], "jwt"],
  ["15-mcp-apps/code/typescript/my-app", ["--import", "tsx", "main.ts"], "app"],
]) {
  test(`${directory}: authenticated per-request HTTP and transport guards`, { timeout: 20000 }, async t => {
    const port = await unusedPort();
    const cwd = resolve(root, directory);
    const secret = "local-protocol-test-placeholder-not-a-credential";
    const localRequire = createRequire(resolve(cwd, "package.json"));
    const token = kind === "jwt" ? localRequire("jsonwebtoken").sign({
      name: "User usersson", scopes: ["User.Read"],
    }, secret, { algorithm: "HS256", issuer: "local-mcp-lesson", audience: "http://127.0.0.1:8000/mcp", expiresIn: "5m" }) : secret;
    const child = spawn(process.execPath, args, {
      cwd, env: { ...process.env, PORT: String(port), MCP_TOKEN: secret, JWT_SECRET: secret },
      stdio: ["ignore", "pipe", "pipe"],
    });
    t.after(() => child.kill());
    let diagnostics = "";
    child.stderr.on("data", chunk => { diagnostics += chunk; });
    const url = `http://127.0.0.1:${port}/mcp`;
    let ready = false;
    for (let attempt = 0; attempt < 100; attempt++) {
      try { await fetch(url); ready = true; break; }
      catch { await new Promise(resolve => setTimeout(resolve, 50)); }
    }

    assert.ok(ready, diagnostics);
    const auth = kind === "app" ? {} : { Authorization: `Bearer ${token}` };
    if (kind !== "app") {
      assert.equal((await fetch(url)).status, 401);
      assert.equal((await fetch(url, { headers: { Authorization: "Bearer incorrect" } })).status, 401);
    }
    if (kind === "jwt") {
      const jwt = localRequire("jsonwebtoken");
      for (const [claims, options, status] of [
        [{ name: "User usersson", scopes: [] }, {}, 403],
        [{ name: "unknown", scopes: ["User.Read"] }, {}, 403],
        [{ name: "User usersson", scopes: ["User.Read"] }, { audience: "another-service" }, 401],
        [{ name: "User usersson", scopes: ["User.Read"] }, { issuer: "another-issuer" }, 401],
        [{ name: "User usersson", scopes: ["User.Read"] }, { expiresIn: -1 }, 401],
      ]) {
        const rejected = jwt.sign(claims, secret, {
          algorithm: "HS256", issuer: "local-mcp-lesson",
          audience: "http://127.0.0.1:8000/mcp", expiresIn: "5m", ...options,
        });
        assert.equal((await fetch(url, { headers: { Authorization: `Bearer ${rejected}` } })).status, status);
      }
    }
    assert.equal((await fetch(url, { headers: { ...auth, Origin: "https://evil.example" } })).status, 403);
    const badHostStatus = await new Promise((resolve, reject) => {
      const request = httpRequest(url, { headers: { ...auth, Host: "evil.example" } }, response => {
        response.resume();
        resolve(response.statusCode);
      });
      request.on("error", reject);
      request.end();
    });
    assert.equal(badHostStatus, 403);
    const modernHeaders = { ...auth, "MCP-Protocol-Version": "2026-07-28" };
    assert.equal((await fetch(url, { headers: modernHeaders })).status, 405);
    const client = new Client({ name: "http-protocol-test", version: "1.0.0" }, pin);
    t.after(() => client.close());
    const sent = [];
    const transport = new StreamableHTTPClientTransport(new URL(url), {
      requestInit: { headers: auth },
      fetch: async (input, init) => {
        const response = await fetch(input, init);
        if (init?.body) sent.push({ body: JSON.parse(init.body), headers: new Headers(init.headers), response: response.clone() });
        assert.equal(response.headers.get("mcp-session-id"), null);
        return response;
      },
    });
    await client.connect(transport);
    assert.equal(client.getProtocolEra(), "modern");
    const discovery = await client.discover();
    const tools = await client.listTools();
    assert.ok(tools.tools.length > 0);
    assert.deepEqual((await client.listTools({}, { cache: "bypass" })).tools, tools.tools);
    for (const tool of tools.tools) {
      const args = tool.name === "process-files" ? { files: ["sales1.csv"] }
        : tool.name === "get-current-time" ? {} : argumentsFor[tool.name];
      assert.ok(args, `Uncovered HTTP tool ${tool.name}`);
      assert.notEqual((await client.callTool({ name: tool.name, arguments: args })).isError, true);
    }
    if (discovery.capabilities.resources) {
      const resources = await client.listResources();
      for (const resource of resources.resources) {
        assert.ok((await client.readResource({ uri: resource.uri })).contents.length > 0);
      }
    }
    const name = kind === "bearer" ? "get-current-time" : kind === "jwt" ? "process-files" : "get-time";
    const result = await client.callTool({ name, arguments: kind === "jwt" ? { files: ["sales1.csv"] } : {} });
    assert.notEqual(result.isError, true);
    const call = sent.find(request => request.body.method === "tools/call" && request.body.params.name === name);
    assert.ok(call);
    assert.equal(call.headers.get("Mcp-Method"), "tools/call");
    assert.equal(call.headers.get("Mcp-Name"), name);
    assert.equal(call.headers.get("MCP-Protocol-Version"), "2026-07-28");
    assert.equal(call.body.params._meta["io.modelcontextprotocol/protocolVersion"], "2026-07-28");
    complete((await call.response.clone().json()).result);
    for (const exchange of sent) {
      const response = await exchange.response.clone().json();
      assert.equal(response.error, undefined);
      complete(response.result, ["server/discover", "tools/list", "resources/list", "resources/read"].includes(exchange.body.method));
    }
    const badVersion = await fetch(url, {
      method: "POST",
      headers: { ...auth, "Content-Type": "application/json", Accept: "application/json, text/event-stream",
        "MCP-Protocol-Version": "1900-01-01", "Mcp-Method": "tools/list" },
      body: JSON.stringify({ jsonrpc: "2.0", id: 1, method: "tools/list", params: { _meta: envelope("1900-01-01") } }),
    });
    assert.equal((await badVersion.json()).error.code, -32022);
    const mismatch = await fetch(url, {
      method: "POST",
      headers: { ...modernHeaders, "Content-Type": "application/json", Accept: "application/json, text/event-stream",
        "Mcp-Method": "tools/call", "Mcp-Name": "wrong-name" },
      body: JSON.stringify({ jsonrpc: "2.0", id: 2, method: "tools/call", params: { name, arguments: {}, _meta: envelope() } }),
    });
    assert.equal(mismatch.status, 400);
  });
}

test("basic and standalone TypeScript clients execute their documented features", { timeout: 30000 }, async t => {
  const standalone = typescript.transpileModule(
    readFileSync(resolve(root, "02-client/client_example_typescript.ts"), "utf8"),
    { compilerOptions: { module: typescript.ModuleKind.ESNext, target: typescript.ScriptTarget.ES2022 } },
  ).outputText;
  for (const [directory, args, expected] of [
    ["02-client/solution/typescript", ["build/client.js"], [/text: '9'/, /Hello, hello!/, /Please review this code/]],
    ["01-first-server/solution/typescript", ["--input-type=module", "-e", standalone], [/Add 5 \+ 3 = 8/, /Hello, World!/, /review-code/]],
  ]) {
    const child = spawn(process.execPath, args, { cwd: resolve(root, directory), stdio: ["ignore", "pipe", "pipe"] });
    t.after(() => child.kill());
    let stdout = "", stderr = "";
    child.stdout.on("data", chunk => { stdout += chunk; });
    child.stderr.on("data", chunk => { stderr += chunk; });
    const [code] = await once(child, "exit");
    assert.equal(code, 0, stderr);
    for (const pattern of expected) assert.match(stdout, pattern);
  }
});

test("App host serves its sandbox from a dot-directory worktree", { timeout: 30000 }, async t => {
  const hostPort = await unusedPort();
  const sandboxPort = await unusedPort();
  const origin = `http://127.0.0.1:${hostPort}`;
  const sandbox = `http://127.0.0.1:${sandboxPort}`;
  const child = spawn(process.execPath, ["--import", "tsx", "serve.ts"], {
    cwd: resolve(root, "15-mcp-apps/ext-apps/examples/basic-host"),
    env: { ...process.env, HOST_PORT: String(hostPort), SANDBOX_PORT: String(sandboxPort),
      CORS_ORIGINS: JSON.stringify([origin, sandbox]) },
    stdio: ["ignore", "ignore", "pipe"],
  });

  t.after(() => child.kill());
  let diagnostics = "";
  child.stderr.on("data", chunk => { diagnostics += chunk; });
  let ready = false;
  for (let attempt = 0; attempt < 300; attempt++) {
    try { await fetch(sandbox); ready = true; break; }
    catch { await new Promise(resolve => setTimeout(resolve, 50)); }
  }
  assert.ok(ready, diagnostics);
  const page = await fetch(origin);
  assert.equal(page.status, 200);
  assert.match(await page.text(), /MCP Apps Host/);
  const proxy = await fetch(`${sandbox}/sandbox.html`, { headers: { Origin: origin } });
  assert.equal(proxy.status, 200, diagnostics);
  assert.match(proxy.headers.get("content-security-policy"), /object-src 'none'/);
  assert.match(await proxy.text(), /ui\/notifications\/sandbox-proxy-ready/);
  assert.equal((await fetch(`${sandbox}/sandbox.html`, { headers: { Origin: "https://evil.example" } })).status, 403);
  assert.equal((await fetch(`${origin}/sandbox.html`)).status, 404);
});
