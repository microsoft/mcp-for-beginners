import assert from "node:assert/strict";
import { test } from "node:test";
import { createRequire } from "node:module";
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";
const require = createRequire(import.meta.url);
const add = require("../build/tools/add.js").default;
const subtract = require("../build/tools/subtract.js").default;

test("arithmetic callbacks and Zod 4 JSON schemas agree", async () => {
  for (const [tool, expected] of [[add, "12"], [subtract, "4"]]) {
    assert.equal((await tool.callback({ a: 8, b: 4 })).content[0].text, expected);
    assert.equal(tool.inputSchema.type, "object");
    assert.deepEqual(tool.inputSchema.required, ["a", "b"]);
    assert.equal(tool.rawSchema.safeParse({ a: "8", b: 4 }).success, false);
  }
});

test("official SDK client discovers and calls arithmetic tools over stdio", { timeout: 10000 }, async (t) => {
  const client = new Client({ name: "arithmetic-test", version: "1.0.0" }, {
    versionNegotiation: { mode: { pin: "2026-07-28" } },
  });
  t.after(() => client.close());
  await client.connect(new StdioClientTransport({
    command: process.execPath,
    args: ["build/app.js"],
  }));
  const listing = await client.listTools();
  assert.deepEqual(listing.tools.map(({ name }) => name).sort(), ["add", "subtract"]);
  for (const [name, expected] of [["add", "12"], ["subtract", "4"]]) {
    const result = await client.callTool({ name, arguments: { a: 8, b: 4 } });
    assert.notEqual(result.isError, true);
    const callbackResult = JSON.parse(result.content[0].text.split(", result: ")[1]);
    assert.equal(callbackResult.content[0].text, expected);
  }
  const invalid = await client.callTool({ name: "add", arguments: { a: "8", b: 4 } });
  assert.equal(invalid.isError, true);
});
