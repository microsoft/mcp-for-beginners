# Inspect the workshop servers

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector is an optional client for listing and calling a server's
capabilities. Use it with [Labs 2–4](../README.md#learning-path) after
installing the module's Python environment. You need Inspector **2.17.0**,
Node.js **26.14.0 LTS**, Git, and access to the source repository and npm.
Keep Inspector separate from the Python servers' runtime dependencies.
This procedure uses the official source at the immutable revision
`2069a1a4d8c777360621f4c90c04017012bd5fae`, tagged `2.17.0`.

This source build avoids depending on registry availability of the matching
Inspector package. If a dependency review or install fails, resolve that
problem before continuing rather than substituting an older Inspector.

## Build the official CLI

Run from the Module 10 directory in PowerShell. If your Windows checkout
approaches the maximum-path limit, use a short checkout path instead:

```powershell
node --version
git clone --branch 2.17.0 --depth 1 `
    https://github.com/modelcontextprotocol/inspector.git .inspector
$revision = git -C .inspector rev-parse HEAD
if ($revision -ne "2069a1a4d8c777360621f4c90c04017012bd5fae") {
    throw "Unexpected Inspector source revision"
}
Push-Location .inspector
$crossSpawn = "https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$crossSpawn" `
    overrides.shell-quote=1.8.4 overrides.minimatch=11.0.9
if ($LASTEXITCODE -ne 0) { throw "Inspector overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector root install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector dependency review required" }
Push-Location .\clients\cli
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI install failed" }
npm run build
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI build failed" }
Pop-Location
Pop-Location
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
node $inspector --version
```

Expect `2.17.0`. The source revision remains fixed. The explicit local
dependency overrides retain the workshop's immutable official cross-spawn
7.1.1 source pin and shell-quote pin, and update minimatch. The narrowly scoped
lock update records their artifact integrity before `npm ci`; retain the
resulting local lockfile. Installs suppress lifecycle scripts; the build is
an explicit reviewed step. Don't run `npm audit fix` or relax integrity checks
to make setup pass. A failed or unavailable audit requires review, not a clean
result claim. Use an approved npm registry if the official registry isn't
reachable.

## Exercise all three labs over stdio

Set `$python` to the [module validation environment](../README.md#install-and-test-the-complete-module).
Run from Module 10, not this `inspector` documentation directory:

```powershell
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
$browser = ".\lab2\code\browser_server.py"
$weather = ".\lab3\code\weather_mcp\src\__init__.py"
$github = ".\lab4\code\github_mcp_server\src\__init__.py"
node $inspector $python $browser stdio --method tools/list @modern
node $inspector $python $browser stdio --method tools/call `
    --tool-name inspect_lesson_page @modern
node $inspector $python $weather stdio --method tools/call `
    --tool-name get_weather --tool-arg location=Seattle @modern
node $inspector $python $weather stdio --method resources/list @modern
node $inspector $python $weather stdio --method resources/read `
    --uri weather://guide @modern
node $inspector $python $weather stdio --method prompts/list @modern
node $inspector $python $weather stdio --method prompts/get `
    --prompt-name weather_report --prompt-args location=Seattle @modern
node $inspector $python $github stdio --method tools/list @modern
```

The modern era uses `server/discover`, not `initialize`. Expect the browser
result to include `MCP browser lesson`, and the weather result to identify
synthetic weather for Seattle. Inspector normalizes CLI results and can omit the wire envelope's
`resultType: "complete"`; the real-SDK tests verify that raw field. The
Git/editor example
intentionally lists tools without granting side effects. Its
[isolated tests](../lab4/code/github_mcp_server/README.md#debug-and-test)
exercise actual cloning of a temporary fixture and capture the editor launch.

## Exercise Streamable HTTP

Start one server at a time using its documented `http` command. In another
terminal, return to Module 10 and set `$inspector` and `$modern` again, then
run:

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

Repeat for the browser, weather, and Git/editor servers. Stop each listener
before reusing its port. Inspect routing headers and metadata in the
[real-SDK HTTP tests](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py); an HTTP 200 response by itself
doesn't establish protocol conformance.

## Optional web UI and visual debugging

The CLI-only build above doesn't include the web UI or launcher. To build those
from the same verified source, install their subprojects and run the upstream
build scripts:

```powershell
Push-Location .inspector
Push-Location .\clients\web
npm pkg set "overrides.cross-spawn=$crossSpawn" overrides.minimatch=11.0.9 `
    overrides.glob=14.0.6 overrides.ws=8.23.0
if ($LASTEXITCODE -ne 0) { throw "Inspector web overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector web dependency review required" }
Pop-Location
npm --prefix .\clients\launcher ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher install failed" }
npm run build:web
if ($LASTEXITCODE -ne 0) { throw "Inspector web build failed" }
npm run build:launcher
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher build failed" }
node .\clients\launcher\build\index.js --web --protocol-era modern `
    --transport http --server-url http://127.0.0.1:3001/mcp
Pop-Location
```

Open the full local URL printed by Inspector, including any token. Keep the
token and proxy private, connect to the loopback
endpoint, list capabilities, and invoke the fixture tool. Don't disable
Inspector authentication or expose the proxy publicly.

The web overrides are independent of the root overrides because npm treats
that directory as a separate project. If the optional UI isn't available,
use the CLI commands above. Stop the launcher and server when finished.

## Troubleshooting

- If the source revision differs, stop and check the tag and network source.
- If an install or audit fails, review the reported dependency or registry
  error; don't bypass the checks.
- If the client can't connect over HTTP, verify the server is running at the
  URL shown and that no other process is occupying the port.

Return to [Lab 2](../lab2/README.md), [Lab 3](../lab3/README.md), or
[Lab 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->