import assert from "node:assert/strict";
import { spawn } from "node:child_process";
import { createServer } from "node:http";
import { once } from "node:events";
import { test } from "node:test";

test("OpenAI client calls an MCP tool using a local model response", { timeout: 20000 }, async (t) => {
  const requests = [];
  const model = createServer(async (req, res) => {
    let body = "";
    for await (const chunk of req) body += chunk;
    requests.push({ path: req.url, body: JSON.parse(body) });
    res.writeHead(200, { "Content-Type": "application/json" });
    res.end(JSON.stringify({
      id: "local-test",
      object: "chat.completion",
      created: 0,
      model: "test-deployment",
      choices: [{
        index: 0,
        finish_reason: "tool_calls",
        message: {
          role: "assistant",
          content: null,
          tool_calls: [{
            id: "call-add",
            type: "function",
            function: { name: "add", arguments: '{"a":2,"b":3}' },
          }],
        },
      }],
    }));
  });
  t.after(() => new Promise((resolve) => model.close(resolve)));
  model.listen(0, "127.0.0.1");
  await once(model, "listening");
  const client = spawn(process.execPath, ["build/client.js"], {
    env: {
      ...process.env,
      AZURE_OPENAI_ENDPOINT: `http://127.0.0.1:${model.address().port}`,
      AZURE_OPENAI_API_KEY: "local-test-placeholder",
      AZURE_OPENAI_DEPLOYMENT: "test-deployment",
    },
    stdio: ["ignore", "pipe", "pipe"],
  });
  t.after(() => client.kill());
  let stdout = "";
  let stderr = "";
  client.stdout.on("data", (chunk) => { stdout += chunk; });
  client.stderr.on("data", (chunk) => { stderr += chunk; });
  const [code] = await once(client, "exit");
  assert.equal(code, 0, stderr);
  assert.equal(requests.length, 1);
  assert.equal(requests[0].path, "/openai/v1/chat/completions");
  assert.equal(requests[0].body.model, "test-deployment");
  const add = requests[0].body.tools.find(tool => tool.function.name === "add");
  assert.ok(add);
  assert.equal(add.function.parameters.type, "object");
  assert.deepEqual(add.function.parameters.required, ["a", "b"]);
  assert.equal(add.function.parameters.properties.a.type, "number");
  assert.equal(add.function.parameters.properties.b.type, "number");
  assert.match(stdout, /Calling tool add/);
  assert.match(stdout, /text: '5'/);
});
