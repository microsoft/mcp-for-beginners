# ਵਰਕਸ਼ਾਪ ਦੇ ਸਰਵਰਾਂ ਦੀ ਜਾਂਚ ਕਰੋ

ਇਹ ਪਾਠ ਇਸ ਉੱਤੇ ਕੇਂਦਰਿਤ ਹੈ: [MCP ਨਿਰਧਾਰਨ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector ਸਰਵਰ ਦੀਆਂ ਸਮਰੱਥਾਵਾਂ ਦੀ ਸੂਚੀ ਬਣਾਉਣ ਅਤੇ ਉਨ੍ਹਾਂ ਨੂੰ ਕਾਲ ਕਰਨ ਲਈ ਇੱਕ ਵਿਕਲਪਿਕ ਕਲਾਇੰਟ ਹੈ।
ਇਸਨੂੰ [ਲੈਬ 2–4](../README.md#learning-path) ਨਾਲ ਵਰਤੋ,
ਮੋਡੀਊਲ ਦਾ Python ਵਾਤਾਵਰਣ ਇੰਸਟਾਲ ਕਰਨ ਤੋਂ ਬਾਅਦ। ਤੁਹਾਨੂੰ Inspector **2.18.0**,
Node.js **26.14.0 LTS**, Git, ਅਤੇ ਸਰੋਤ ਰਿਪੋਜ਼ਟਰੀ ਅਤੇ npm ਤੱਕ ਪਹੁੰਚ ਦੀ ਲੋੜ ਹੈ।
Inspector ਨੂੰ Python ਸਰਵਰਾਂ ਦੀਆਂ ਰਨਟਾਈਮ ਨਿਰਭਰਤਾਵਾਂ ਤੋਂ ਵੱਖ ਰੱਖੋ।
ਇਹ ਪ੍ਰਕਿਰਿਆ ਅਟੱਲ ਰਿਵੀਜ਼ਨ ਉੱਤੇ ਅਧਿਕਾਰਤ ਸਰੋਤ ਵਰਤਦੀ ਹੈ
`20660ba5501e9a2637f46301782fdb4c595cad7e`, ਜਿਸਦਾ ਟੈਗ ਹੈ `2.18.0`.

ਇਹ ਸਰੋਤ ਬਿਲਡ ਸੰਬੰਧਿਤ Inspector ਪੈਕੇਜ ਲਈ ਰਜਿਸਟਰੀ ਦੀ ਉਪਲਬਧਤਾ ਉੱਤੇ ਨਿਰਭਰਤਾ ਤੋਂ ਬਚਾਉਂਦਾ ਹੈ।
ਜੇ ਨਿਰਭਰਤਾ ਦੀ ਸਮੀਖਿਆ ਜਾਂ ਇੰਸਟਾਲੇਸ਼ਨ ਅਸਫਲ ਹੋਵੇ, ਤਾਂ ਅੱਗੇ ਵਧਣ ਤੋਂ ਪਹਿਲਾਂ
ਪੁਰਾਣਾ Inspector ਵਰਤਣ ਦੀ ਬਜਾਏ ਉਸ ਸਮੱਸਿਆ ਨੂੰ ਹੱਲ ਕਰੋ।

## ਅਧਿਕਾਰਤ CLI ਬਿਲਡ ਕਰੋ

PowerShell ਵਿੱਚ Module 10 ਡਾਇਰੈਕਟਰੀ ਤੋਂ ਚਲਾਓ। ਜੇ ਤੁਹਾਡਾ Windows ਚੈੱਕਆਉਟ
ਵੱਧ ਤੋਂ ਵੱਧ ਪਾਥ ਦੀ ਸੀਮਾ ਦੇ ਨੇੜੇ ਪਹੁੰਚਦਾ ਹੈ, ਤਾਂ ਇਸ ਦੀ ਬਜਾਏ ਛੋਟਾ ਚੈੱਕਆਉਟ ਪਾਥ ਵਰਤੋ:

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

ਇਹ ਉਮੀਦ ਕਰੋ: `2.18.0`। ਸਰੋਤ ਰਿਵੀਜ਼ਨ ਨਿਸ਼ਚਿਤ ਰਹਿੰਦਾ ਹੈ। ਸਪੱਸ਼ਟ ਲੋਕਲ
ਨਿਰਭਰਤਾ ਓਵਰਰਾਈਡ ਵਰਕਸ਼ਾਪ ਦੇ ਅਟੱਲ ਅਧਿਕਾਰਤ cross-spawn
7.1.1 ਸਰੋਤ ਪਿੰਨ ਅਤੇ shell-quote ਪਿੰਨ ਨੂੰ ਬਰਕਰਾਰ ਰੱਖਦੇ ਹਨ ਅਤੇ minimatch ਨੂੰ ਅੱਪਡੇਟ ਕਰਦੇ ਹਨ। ਸੀਮਤ ਦਾਇਰੇ ਵਾਲਾ
ਲੌਕ ਅੱਪਡੇਟ ਇਨ੍ਹਾਂ ਦੀ ਆਰਟੀਫੈਕਟ ਇੰਟੀਗ੍ਰਿਟੀ ਨੂੰ ਇਸ ਤੋਂ ਪਹਿਲਾਂ ਦਰਜ ਕਰਦਾ ਹੈ: `npm ci`; ਨਤੀਜੇ ਵਜੋਂ ਬਣੀ
ਲੋਕਲ ਲੌਕਫਾਈਲ ਰੱਖੋ। ਇੰਸਟਾਲੇਸ਼ਨਾਂ ਲਾਈਫਸਾਈਕਲ ਸਕ੍ਰਿਪਟਾਂ ਨੂੰ ਰੋਕਦੀਆਂ ਹਨ; ਬਿਲਡ
ਇੱਕ ਸਪੱਸ਼ਟ, ਸਮੀਖਿਆ ਕੀਤਾ ਕਦਮ ਹੈ। ਸੈੱਟਅੱਪ ਪਾਸ ਕਰਵਾਉਣ ਲਈ `npm audit fix` ਨਾ ਚਲਾਓ ਅਤੇ ਨਾ ਹੀ ਇੰਟੀਗ੍ਰਿਟੀ ਜਾਂਚਾਂ ਢਿੱਲੀਆਂ ਕਰੋ।
ਅਸਫਲ ਜਾਂ ਅਣਉਪਲਬਧ ਆਡਿਟ ਲਈ ਸਮੀਖਿਆ ਲੋੜੀਂਦੀ ਹੈ, ਨਾ ਕਿ ਸਾਫ਼ ਨਤੀਜੇ ਦਾ ਦਾਅਵਾ। ਜੇ ਅਧਿਕਾਰਤ ਰਜਿਸਟਰੀ
ਤੱਕ ਪਹੁੰਚ ਨਹੀਂ ਹੈ, ਤਾਂ ਮਨਜ਼ੂਰਸ਼ੁਦਾ npm ਰਜਿਸਟਰੀ
ਵਰਤੋ।

## stdio ਰਾਹੀਂ ਤਿੰਨੋਂ ਲੈਬਾਂ ਦੀ ਜਾਂਚ ਕਰੋ

ਸੈੱਟ ਕਰੋ `$python` ਨੂੰ ਇਸ ਉੱਤੇ: [ਮੋਡੀਊਲ ਵੈਲੀਡੇਸ਼ਨ ਵਾਤਾਵਰਣ](../README.md#install-and-test-the-complete-module).
ਇਸ ਦਸਤਾਵੇਜ਼ੀਕਰਨ ਡਾਇਰੈਕਟਰੀ ਦੀ ਬਜਾਏ Module 10 ਤੋਂ `inspector` ਚਲਾਓ:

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

ਆਧੁਨਿਕ ਯੁੱਗ ਵਰਤਦਾ ਹੈ `server/discover`, ਨਾ ਕਿ `initialize`। ਬ੍ਰਾਊਜ਼ਰ ਦੇ
ਨਤੀਜੇ ਵਿੱਚ ਇਹ ਸ਼ਾਮਲ ਹੋਣ ਦੀ ਉਮੀਦ ਕਰੋ: `MCP browser lesson`, ਅਤੇ ਮੌਸਮ ਦੇ ਨਤੀਜੇ ਵਿੱਚ
Seattle ਲਈ ਸਿੰਥੈਟਿਕ ਮੌਸਮ ਦੀ ਪਛਾਣ ਹੋਣ ਦੀ ਉਮੀਦ ਕਰੋ। Inspector CLI ਨਤੀਜਿਆਂ ਨੂੰ ਨਾਰਮਲਾਈਜ਼ ਕਰਦਾ ਹੈ ਅਤੇ ਵਾਇਰ ਐਨਵਲਪ ਦਾ ਇਹ ਖੇਤਰ ਛੱਡ ਸਕਦਾ ਹੈ:
`resultType: "complete"`; real-SDK ਟੈਸਟ ਉਸ ਅਸਲ ਖੇਤਰ ਦੀ ਪੁਸ਼ਟੀ ਕਰਦੇ ਹਨ।
Git/ਸੰਪਾਦਕ ਉਦਾਹਰਨ
ਜਾਣਬੁੱਝ ਕੇ ਸਾਈਡ ਇਫੈਕਟ ਦੀ ਇਜਾਜ਼ਤ ਦਿੱਤੇ ਬਿਨਾਂ ਟੂਲਾਂ ਦੀ ਸੂਚੀ ਦਿੰਦੀ ਹੈ। ਇਸ ਦੇ
[ਅਲੱਗ-ਥਲੱਗ ਟੈਸਟ](../lab4/code/github_mcp_server/README.md#debug-and-test)
ਇੱਕ ਅਸਥਾਈ ਫਿਕਸਚਰ ਦੀ ਅਸਲ ਕਲੋਨਿੰਗ ਦੀ ਜਾਂਚ ਕਰਦੇ ਹਨ ਅਤੇ ਸੰਪਾਦਕ ਦੇ ਲਾਂਚ ਨੂੰ ਕੈਪਚਰ ਕਰਦੇ ਹਨ।

## Streamable HTTP ਦੀ ਜਾਂਚ ਕਰੋ

ਇੱਕ ਸਮੇਂ ਵਿੱਚ ਇੱਕ ਸਰਵਰ ਨੂੰ ਉਸ ਦੀ ਦਸਤਾਵੇਜ਼ਬੱਧ `http` ਕਮਾਂਡ ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ। ਕਿਸੇ ਹੋਰ
ਟਰਮੀਨਲ ਵਿੱਚ Module 10 ਉੱਤੇ ਵਾਪਸ ਜਾਓ ਅਤੇ `$inspector` ਅਤੇ `$modern` ਨੂੰ ਮੁੜ ਸੈੱਟ ਕਰੋ, ਫਿਰ
ਚਲਾਓ:

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

ਬ੍ਰਾਊਜ਼ਰ, ਮੌਸਮ ਅਤੇ Git/ਸੰਪਾਦਕ ਸਰਵਰਾਂ ਲਈ ਦੁਹਰਾਓ। ਕਿਸੇ ਪੋਰਟ ਨੂੰ ਮੁੜ ਵਰਤਣ ਤੋਂ ਪਹਿਲਾਂ
ਹਰੇਕ ਲਿਸਨਰ ਨੂੰ ਰੋਕੋ। ਰੂਟਿੰਗ ਹੈਡਰਾਂ ਅਤੇ ਮੈਟਾਡੇਟਾ ਦੀ ਜਾਂਚ ਕਰੋ
[real-SDK HTTP ਟੈਸਟਾਂ ਵਿੱਚ](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py); ਸਿਰਫ਼ HTTP 200 ਜਵਾਬ
ਪ੍ਰੋਟੋਕੋਲ ਦੀ ਪਾਲਣਾ ਨੂੰ ਸਾਬਤ ਨਹੀਂ ਕਰਦਾ।

## ਵਿਕਲਪਿਕ ਵੈੱਬ UI ਅਤੇ ਵਿਜ਼ੂਅਲ ਡੀਬੱਗਿੰਗ

ਉੱਪਰ ਦਿੱਤੇ ਸਿਰਫ਼ CLI ਵਾਲੇ ਬਿਲਡ ਵਿੱਚ ਵੈੱਬ UI ਜਾਂ ਲਾਂਚਰ ਸ਼ਾਮਲ ਨਹੀਂ ਹੈ। ਇਨ੍ਹਾਂ ਨੂੰ
ਉਸੇ ਪ੍ਰਮਾਣਿਤ ਸਰੋਤ ਤੋਂ ਬਿਲਡ ਕਰਨ ਲਈ, ਇਨ੍ਹਾਂ ਦੇ ਸਬਪ੍ਰੋਜੈਕਟ ਇੰਸਟਾਲ ਕਰੋ ਅਤੇ ਅੱਪਸਟ੍ਰੀਮ
ਬਿਲਡ ਸਕ੍ਰਿਪਟਾਂ ਚਲਾਓ:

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

Inspector ਵੱਲੋਂ ਦਿਖਾਇਆ ਗਿਆ ਪੂਰਾ ਲੋਕਲ URL ਖੋਲ੍ਹੋ, ਜਿਸ ਵਿੱਚ ਕੋਈ ਵੀ ਟੋਕਨ ਸ਼ਾਮਲ ਹੋਵੇ।
ਟੋਕਨ ਅਤੇ ਪ੍ਰੌਕਸੀ ਨੂੰ ਨਿੱਜੀ ਰੱਖੋ, loopback
ਐਂਡਪੌਇੰਟ ਨਾਲ ਕਨੈਕਟ ਕਰੋ, ਸਮਰੱਥਾਵਾਂ ਦੀ ਸੂਚੀ ਬਣਾਓ ਅਤੇ ਫਿਕਸਚਰ ਟੂਲ ਨੂੰ ਚਲਾਓ।
Inspector ਪ੍ਰਮਾਣੀਕਰਨ ਨੂੰ ਬੰਦ ਨਾ ਕਰੋ ਅਤੇ ਪ੍ਰੌਕਸੀ ਨੂੰ ਜਨਤਕ ਤੌਰ ਉੱਤੇ ਉਪਲਬਧ ਨਾ ਕਰਵਾਓ।

ਵੈੱਬ ਓਵਰਰਾਈਡ ਰੂਟ ਓਵਰਰਾਈਡ ਤੋਂ ਸੁਤੰਤਰ ਹਨ ਕਿਉਂਕਿ npm
ਉਸ ਡਾਇਰੈਕਟਰੀ ਨੂੰ ਵੱਖਰੇ ਪ੍ਰੋਜੈਕਟ ਵਜੋਂ ਮੰਨਦਾ ਹੈ। ਜੇ ਵਿਕਲਪਿਕ UI ਉਪਲਬਧ ਨਹੀਂ ਹੈ,
ਤਾਂ ਉੱਪਰ ਦਿੱਤੀਆਂ CLI ਕਮਾਂਡਾਂ ਵਰਤੋ। ਕੰਮ ਪੂਰਾ ਹੋਣ ਉੱਤੇ ਲਾਂਚਰ ਅਤੇ ਸਰਵਰ ਨੂੰ ਰੋਕੋ।

## ਸਮੱਸਿਆ ਨਿਵਾਰਨ

- ਜੇ ਸਰੋਤ ਰਿਵੀਜ਼ਨ ਵੱਖਰਾ ਹੈ, ਤਾਂ ਰੁਕੋ ਅਤੇ ਟੈਗ ਅਤੇ ਨੈੱਟਵਰਕ ਸਰੋਤ ਦੀ ਜਾਂਚ ਕਰੋ।
- ਜੇ ਇੰਸਟਾਲੇਸ਼ਨ ਜਾਂ ਆਡਿਟ ਅਸਫਲ ਹੁੰਦਾ ਹੈ, ਤਾਂ ਦੱਸੀ ਗਈ ਨਿਰਭਰਤਾ ਜਾਂ ਰਜਿਸਟਰੀ
  ਗਲਤੀ ਦੀ ਸਮੀਖਿਆ ਕਰੋ; ਜਾਂਚਾਂ ਨੂੰ ਬਾਈਪਾਸ ਨਾ ਕਰੋ।
- ਜੇ ਕਲਾਇੰਟ HTTP ਰਾਹੀਂ ਕਨੈਕਟ ਨਹੀਂ ਕਰ ਸਕਦਾ, ਤਾਂ ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ ਸਰਵਰ ਦਿਖਾਏ ਗਏ
  URL ਉੱਤੇ ਚੱਲ ਰਿਹਾ ਹੈ ਅਤੇ ਕੋਈ ਹੋਰ ਪ੍ਰਕਿਰਿਆ ਪੋਰਟ ਦੀ ਵਰਤੋਂ ਨਹੀਂ ਕਰ ਰਹੀ।

ਵਾਪਸ ਜਾਓ: [ਲੈਬ 2](../lab2/README.md), [ਲੈਬ 3](../lab3/README.md), ਜਾਂ
[ਲੈਬ 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->