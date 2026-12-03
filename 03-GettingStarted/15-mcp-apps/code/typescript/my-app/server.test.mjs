import assert from "node:assert/strict";
import { test } from "node:test";
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

test("app tools and bundled resources work through an official SDK client", { timeout: 20000 }, async (t) => {
  const client = new Client({ name: "app-test", version: "1.0.0" }, {
    versionNegotiation: { mode: { pin: "2026-07-28" } },
  });
  t.after(() => client.close());
  await client.connect(new StdioClientTransport({
    command: process.execPath,
    args: ["--import", "tsx", "main.ts", "--stdio"],
  }));
  const listing = await client.listTools();
  const cases = {
    ping: [{}, /^pong$/],
    "play-rps": [{ choice: "rock" }, /chose rock/],
    "get-app-info": [{}, /sample MCP app/],
    "get-faq": [{ query: "shipping" }, /3-5 business days/],
    "get-time": [{}, /^\d{4}-\d{2}-\d{2}T/],
    "simple-click": [{}, /clicked the button/],
  };
  assert.deepEqual(listing.tools.map(({ name }) => name).sort(), Object.keys(cases).sort());
  for (const [name, [args, expected]] of Object.entries(cases)) {
    const result = await client.callTool({ name, arguments: args });
    assert.notEqual(result.isError, true, name);
    assert.match(result.content[0].text, expected, name);
  }
  const invalid = await client.callTool({ name: "play-rps", arguments: { choice: "invalid" } });
  assert.equal(invalid.isError, true);
  const resources = await client.listResources();
  assert.ok(resources.resources.length > 0);
  for (const { uri } of resources.resources) {
    const result = await client.readResource({ uri });
    assert.ok(result.contents.length > 0, uri);
    assert.ok(result.contents[0].text.length > 0, uri);
  }
  const faq = await client.readResource({ uri: "ui://get-faq/mcp-faq.html" });
  assert.match(faq.contents[0].text, /<label\s+for=(?:"faq-query"|'faq-query'|faq-query)>FAQ query<\/label>/);
  assert.match(faq.contents[0].text, /<input\b[^>]*\bid=(?:"faq-query"|'faq-query'|faq-query)(?:\s|\/?>)/);
  assert.match(faq.contents[0].text, /<label\s+for=(?:"rps-options"|'rps-options'|rps-options)>Your choice<\/label>/);
  assert.match(faq.contents[0].text, /<select\b[^>]*\bid=(?:"rps-options"|'rps-options'|rps-options)(?:\s|\/?>)/);
});
