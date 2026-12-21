# Check di workshop servers

Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector na optional client wey you fit use list and call wetin server
fit do. Use am wit [Labs 2–4](../README.md#learning-path) after
you don install di module Python environment. You need Inspector **2.18.0**,
Node.js **26.14.0 LTS**, Git, and access to di source repository and npm.
Keep Inspector separate from di Python servers runtime dependencies.
Dis procedure use di official source for di immutable revision
`20660ba5501e9a2637f46301782fdb4c595cad7e`, wey dem tag `2.18.0`.

Dis source build no depend on whether di matching
Inspector package dey available for di registry. If dependency review or install fail, fix dat
problem before you continue, instead of using older Inspector.

## Build di official CLI

Run am from di Module 10 directory for PowerShell. If your Windows checkout
dey near di maximum-path limit, use short checkout path instead:

```powershell
node --version
git clone --branch 2.18.0 --depth 1 `
    https://github.com/modelcontextprotocol/inspector.git .inspector
$revision = git -C .inspector rev-parse HEAD
if ($revision -ne "20660ba5501e9a2637f46301782fdb4c595cad7e") {
    throw "Unexpected Inspector source revision"
}
Push-Location .inspector
$crossSpawn = "https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$crossSpawn" `
    overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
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

Expect `2.18.0`. Di source revision still dey fixed. Di explicit local
dependency overrides keep di workshop immutable official cross-spawn
7.1.1 source pin and shell-quote pin, and update minimatch. Di narrow-scope
lock update record dia artifact integrity before `npm ci`; keep di
local lockfile wey result. Installs suppress lifecycle scripts; di build na
explicit step wey dem don review. No run `npm audit fix` or make integrity checks less strict
make setup pass. If audit fail or no dey available, e need review; no be clean
result claim. Use approved npm registry if di official registry no
dey reachable.

## Test all three labs over stdio

Set `$python` to di [module validation environment](../README.md#install-and-test-the-complete-module).
Run am from Module 10, no be dis `inspector` documentation directory:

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

Di modern era use `server/discover`, no be `initialize`. Expect di browser
result to get `MCP browser lesson`, and di weather result to show say e na
synthetic weather for Seattle. Inspector normalize CLI results and fit leave out di wire envelope
`resultType: "complete"`; di real-SDK tests verify dat raw field. Di
Git/editor example
list tools on purpose, but e no give dem power to cause side effects. Di
[isolated tests](../lab4/code/github_mcp_server/README.md#debug-and-test)
test actual cloning of temporary fixture and capture di editor launch.

## Test Streamable HTTP

Start one server each time, using di documented `http` command. For another
terminal, go back to Module 10 and set `$inspector` and `$modern` again, den
run:

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

Repeat am for di browser, weather, and Git/editor servers. Stop each listener
before you use its port again. Check routing headers and metadata inside di
[real-SDK HTTP tests](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py); HTTP 200 response by itself
no show say e follow di protocol correctly.

## Optional web UI and visual debugging

Di CLI-only build above no include di web UI or launcher. To build dem
from di same verified source, install dia subprojects and run di upstream
build scripts:

```powershell
Push-Location .inspector
Push-Location .\clients\web
npm pkg set "overrides.cross-spawn=$crossSpawn" overrides.minimatch=11.0.10 `
    overrides.glob=14.0.7 overrides.ws=8.23.0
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

Open di full local URL wey Inspector print, including any token. Keep di
token and proxy private, connect to di loopback
endpoint, list capabilities, and call di fixture tool. No disable
Inspector authentication or expose di proxy publicly.

Di web overrides no depend on di root overrides, because npm treat
dat directory as separate project. If optional UI no dey available,
use di CLI commands above. Stop di launcher and server wen you finish.

## Troubleshooting

- If di source revision no match, stop and check di tag and network source.
- If install or audit fail, review di dependency or registry
  error wey dem report; no bypass di checks.
- If di client no fit connect over HTTP, check say di server dey run at di
  URL wey dem show and say no oda process dey use di port.

Go back to [Lab 2](../lab2/README.md), [Lab 3](../lab3/README.md), or
[Lab 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->