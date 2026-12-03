import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { mkdtempSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { test } from "node:test";
import jwt from "jsonwebtoken";

test("token generation preserves .env and does not print the token", (t) => {
  const dir = mkdtempSync(path.join(tmpdir(), "mcp-token-test-"));
  t.after(() => rmSync(dir, { recursive: true, force: true }));
  const script = fileURLToPath(new URL("../build/util.js", import.meta.url));
  const secret = "local-test-secret-with-at-least-32-bytes";
  writeFileSync(path.join(dir, ".env"), "OTHER_SETTING=keep\n");
  writeFileSync(path.join(dir, ".env.token"), "token=old-token\n");
  const output = execFileSync(process.execPath, [script], {
    cwd: dir,
    env: { ...process.env, JWT_SECRET: secret },
    encoding: "utf8",
  });
  const token = readFileSync(path.join(dir, ".env.token"), "utf8").trim().slice("token=".length);
  assert.equal(readFileSync(path.join(dir, ".env"), "utf8"), "OTHER_SETTING=keep\n");
  assert.ok(token);
  assert.ok(!output.includes(token));
  assert.equal(jwt.verify(token, secret, {
    algorithms: ["HS256"],
    issuer: "local-mcp-lesson",
    audience: "http://127.0.0.1:8000/mcp",
  }).name, "User usersson");
  const reader = new URL("../build/token-file.js", import.meta.url).href;
  const readOutput = execFileSync(process.execPath, ["--input-type=module", "-e",
    `import { readGeneratedToken } from ${JSON.stringify(reader)}; if (!readGeneratedToken().startsWith("ey")) process.exit(1);`], {
    cwd: dir,
    env: { ...process.env, token: "inherited-invalid-token" },
    encoding: "utf8",
  });
  assert.equal(readOutput, "");
});
