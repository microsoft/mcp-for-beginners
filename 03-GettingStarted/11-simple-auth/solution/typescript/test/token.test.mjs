import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { chmodSync, mkdirSync, mkdtempSync, readFileSync, rmSync, statSync, writeFileSync } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { test } from "node:test";
import jwt from "jsonwebtoken";

test("token generation preserves .env and does not print the token", (t) => {
  const dir = mkdtempSync(fileURLToPath(new URL("../.token-test-", import.meta.url)));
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

test("token generation restricts new and existing files on POSIX", {
  skip: process.platform === "win32" ? "POSIX mode bits do not verify Windows ACL protection" : false,
}, (t) => {
  const dir = mkdtempSync(fileURLToPath(new URL("../.token-test-", import.meta.url)));
  t.after(() => rmSync(dir, { recursive: true, force: true }));
  const script = fileURLToPath(new URL("../build/util.js", import.meta.url));
  const tokenPath = path.join(dir, ".env.token");
  const generate = () => execFileSync(process.execPath, [script], {
    cwd: dir,
    env: { ...process.env, JWT_SECRET: "local-test-secret-with-at-least-32-bytes" },
  });
  generate();
  assert.equal(statSync(tokenPath).mode & 0o777, 0o600);
  chmodSync(tokenPath, 0o644);
  assert.equal(statSync(tokenPath).mode & 0o777, 0o644);
  generate();
  assert.equal(statSync(tokenPath).mode & 0o777, 0o600);
});

for (const { name, prepare, expected } of [
  {
    name: "missing token file reports the generation command",
    prepare: () => {},
    expected: { message: "Run npm run generate first to create a local JWT" },
  },
  {
    name: "token file without a token reports the generation command",
    prepare: (dir) => writeFileSync(path.join(dir, ".env.token"), "OTHER_SETTING=keep\n"),
    expected: { message: "Run npm run generate first to create a local JWT" },
  },
  {
    name: "token reader preserves other filesystem errors",
    prepare: (dir) => mkdirSync(path.join(dir, ".env.token")),
    expected: { code: "EISDIR" },
  },
]) {
  test(name, (t) => {
    const dir = mkdtempSync(fileURLToPath(new URL("../.token-test-", import.meta.url)));
    t.after(() => rmSync(dir, { recursive: true, force: true }));
    prepare(dir);
    const reader = new URL("../build/token-file.js", import.meta.url).href;
    execFileSync(process.execPath, ["--input-type=module", "-e", `
      import assert from "node:assert/strict";
      import { readGeneratedToken } from ${JSON.stringify(reader)};
      assert.throws(readGeneratedToken, ${JSON.stringify(expected)});
    `], { cwd: dir, encoding: "utf8" });
  });
}
