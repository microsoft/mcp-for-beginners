import assert from "node:assert/strict";
import { execFile } from "node:child_process";
import { mkdtemp, rm } from "node:fs/promises";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { test } from "node:test";
import { promisify } from "node:util";

import { startFixture } from "./fixture.js";

test("Inspector lists and calls every tool against the JWT-protected HTTP endpoint", async (context) => {
  const cli = process.env.INSPECTOR_CLI;
  assert(cli, "Set INSPECTOR_CLI to the installed Inspector 2.17.0 CLI entry point");
  const fixture = await startFixture();
  context.after(() => fixture.close());
  const directory = await mkdtemp(join(tmpdir(), "mcp-auth-inspector-"));
  context.after(() => rm(directory, { recursive: true, force: true }));
  const token = await fixture.issueToken();
  const run = async (method: string, args: string[] = []) => {
    const { stdout, stderr } = await promisify(execFile)(process.execPath, [
      cli, fixture.resource,
      "--transport", "http",
      "--method", method,
      "--protocol-era", "modern",
      "--connect-timeout", "15000",
      "--client-config", join(directory, "client.json"),
      "--stored-auth-only",
      "--header", `Authorization: Bearer ${token}`,
      ...args
    ], {
      timeout: 30_000,
      maxBuffer: 1024 * 1024,
      env: { ...process.env, MCP_CATALOG_PATH: join(directory, "catalog.json") }
    }).catch((error: unknown) => {
      throw new Error(error instanceof Error
        ? error.message.replaceAll(token, "[redacted]")
        : "Inspector invocation failed");
    });
    assert(!stdout.includes(token) && !stderr.includes(token), "Inspector output must not contain credentials");
    context.diagnostic(`${method}: ${stdout.trim()}`);
    return JSON.parse(stdout);
  };
  const listed = await run("tools/list");
  assert.deepEqual(listed.tools.map((tool: { name: string }) => tool.name).sort(),
    ["greet", "registration-info"]);
  const registration = await run("tools/call", ["--tool-name", "registration-info"]);
  assert.equal(registration.structuredContent.mechanism, "cimd");
  const greeting = await run("tools/call", ["--tool-name", "greet", "--tool-arg", "name=Learner"]);
  assert.deepEqual(greeting.content, [{ type: "text", text: "Hello, Learner." }]);
});
