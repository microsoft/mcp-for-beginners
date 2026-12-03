import assert from "node:assert/strict";
import { spawn } from "node:child_process";
import { resolve } from "node:path";
import { createInterface } from "node:readline";
import { test } from "node:test";

test("calculator serves valid stdio messages and every arithmetic tool", { timeout: 10000 }, async (t) => {
  const server = spawn(process.execPath, [resolve(process.argv[2])], {
    stdio: ["pipe", "pipe", "pipe"]
  });
  const output = createInterface({ input: server.stdout });
  const lines = output[Symbol.asyncIterator]();
  t.after(() => {
    output.close();
    server.kill();
  });
  let id = 0;
  async function request(method, params = {}) {
    const requestId = ++id;
    server.stdin.write(JSON.stringify({ jsonrpc: "2.0", id: requestId, method, params }) + "\n");
    while (true) {
      const { value: line, done } = await lines.next();
      assert.equal(done, false, `Server closed before responding to ${method}`);
      const response = JSON.parse(line);
      if (response.id === requestId) {
        assert.equal(response.error, undefined, JSON.stringify(response.error));
        return response.result;
      }
    }
  }
  const initialized = await request("initialize", {
    protocolVersion: "2025-11-25",
    capabilities: {},
    clientInfo: { name: "calculator-smoke-test", version: "1.0.0" }
  });
  assert.ok(initialized.capabilities.tools);
  server.stdin.write(JSON.stringify({ jsonrpc: "2.0", method: "notifications/initialized" }) + "\n");
  const listing = await request("tools/list");
  assert.deepEqual(listing.tools.map((tool) => tool.name).sort(), ["add", "divide", "multiply", "subtract"]);
  for (const [name, expected] of [["add", 12], ["subtract", 4], ["multiply", 32], ["divide", 2]]) {
    const result = await request("tools/call", { name, arguments: { a: 8, b: 4 } });
    assert.notEqual(result.isError, true);
    assert.equal(result.content[0].text, String(expected));
  }
  const divisionByZero = await request("tools/call", { name: "divide", arguments: { a: 8, b: 0 } });
  assert.equal(divisionByZero.isError, true);
});
