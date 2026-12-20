# ಕಾರ್ಯಾಗಾರದ ಸರ್ವರ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಿ

ಈ ಪಾಠವು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector ಎಂಬುದು ಸರ್ವರ್‌ನ
ಸಾಮರ್ಥ್ಯಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡಲು ಮತ್ತು ಕರೆಯಲು ಬಳಸುವ ಐಚ್ಛಿಕ ಕ್ಲೈಂಟ್. ಇದನ್ನು ಬಳಸಿ [ಪ್ರಯೋಗಾಲಯಗಳು 2–4](../README.md#learning-path) ನಂತರ
ಮಾಡ್ಯೂಲ್‌ನ Python ಪರಿಸರವನ್ನು ಸ್ಥಾಪಿಸಿದ ನಂತರ. ನಿಮಗೆ Inspector ಅಗತ್ಯವಿದೆ **2.18.0**,
Node.js **26.14.0 LTS**, Git ಮತ್ತು ಮೂಲ ರೆಪೊಸಿಟರಿಗೆ ಹಾಗೂ npm‌ಗೆ ಪ್ರವೇಶ.
Inspector ಅನ್ನು Python ಸರ್ವರ್‌ಗಳ ರನ್‌ಟೈಮ್ ಅವಲಂಬನೆಗಳಿಂದ ಪ್ರತ್ಯೇಕವಾಗಿರಿಸಿ.
ಈ ಪ್ರಕ್ರಿಯೆಯು ಅಧಿಕೃತ ಮೂಲದ ಬದಲಾಯಿಸಲಾಗದ ಈ ಪರಿಷ್ಕರಣೆಯನ್ನು ಬಳಸುತ್ತದೆ
`20660ba5501e9a2637f46301782fdb4c595cad7e`, ಟ್ಯಾಗ್ ಮಾಡಲ್ಪಟ್ಟ `2.18.0`.

ಹೊಂದಾಣಿಕೆಯ Inspector ಪ್ಯಾಕೇಜ್ ರಿಜಿಸ್ಟ್ರಿಯಲ್ಲಿ ಲಭ್ಯವಿರುವುದನ್ನು ಅವಲಂಬಿಸುವುದನ್ನು ಈ ಮೂಲ-ಬಿಲ್ಡ್ ತಪ್ಪಿಸುತ್ತದೆ. ಅವಲಂಬನೆ ಪರಿಶೀಲನೆ ಅಥವಾ ಸ್ಥಾಪನೆ ವಿಫಲವಾದರೆ, ಹಳೆಯ Inspector ಅನ್ನು ಬದಲಿಯಾಗಿ ಬಳಸುವ ಬದಲು ಮುಂದುವರಿಯುವ ಮೊದಲು ಆ ಸಮಸ್ಯೆಯನ್ನು ಪರಿಹರಿಸಿ.
ಅವಲಂಬನೆ ಪರಿಶೀಲನೆ ಅಥವಾ ಸ್ಥಾಪನೆ ವಿಫಲವಾದರೆ, ಹಳೆಯ Inspector ಅನ್ನು ಬದಲಿಯಾಗಿ ಬಳಸುವ ಬದಲು ಮುಂದುವರಿಯುವ ಮೊದಲು ಆ ಸಮಸ್ಯೆಯನ್ನು ಪರಿಹರಿಸಿ.
ಹಳೆಯ Inspector ಅನ್ನು ಬದಲಿಯಾಗಿ ಬಳಸುವ ಬದಲು, ಮುಂದುವರಿಯುವ ಮೊದಲು ಆ ಸಮಸ್ಯೆಯನ್ನು ಪರಿಹರಿಸಿ.

## ಅಧಿಕೃತ CLI ಅನ್ನು ಬಿಲ್ಡ್ ಮಾಡಿ

PowerShell‌ನಲ್ಲಿ Module 10 ಡೈರೆಕ್ಟರಿಯಿಂದ ರನ್ ಮಾಡಿ. ನಿಮ್ಮ Windows checkout
ಗರಿಷ್ಠ ಪಾತ್ ಮಿತಿಯನ್ನು ಸಮೀಪಿಸಿದರೆ, ಬದಲಿಗೆ ಚಿಕ್ಕ checkout ಪಾತ್ ಬಳಸಿ:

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

ಇದನ್ನು ನಿರೀಕ್ಷಿಸಿ `2.18.0`. ಮೂಲ ಪರಿಷ್ಕರಣೆ ಸ್ಥಿರವಾಗಿರುತ್ತದೆ. ಸ್ಪಷ್ಟವಾದ ಸ್ಥಳೀಯ
ಅವಲಂಬನೆ ಓವರ್‌ರೈಡ್‌ಗಳು ಕಾರ್ಯಾಗಾರದ ಬದಲಾಯಿಸಲಾಗದ ಅಧಿಕೃತ cross-spawn
7.1.1 ಮೂಲ ಪಿನ್ ಮತ್ತು shell-quote ಪಿನ್ ಅನ್ನು ಉಳಿಸಿಕೊಂಡು, minimatch ಅನ್ನು ನವೀಕರಿಸುತ್ತವೆ. ಸೀಮಿತ ವ್ಯಾಪ್ತಿಯ
ಲಾಕ್ ನವೀಕರಣವು ಅವುಗಳ ಆರ್ಟಿಫ್ಯಾಕ್ಟ್ ಸಮಗ್ರತೆಯನ್ನು ದಾಖಲಿಸುತ್ತದೆ `npm ci`; ಪರಿಣಾಮವಾಗಿ ಬಂದ
ಸ್ಥಳೀಯ ಲಾಕ್‌ಫೈಲ್ ಅನ್ನು ಉಳಿಸಿಕೊಳ್ಳಿ. ಸ್ಥಾಪನೆಗಳು ಲೈಫ್‌ಸೈಕಲ್ ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳನ್ನು ನಿಷ್ಕ್ರಿಯಗೊಳಿಸುತ್ತವೆ; ಬಿಲ್ಡ್ ಮಾಡುವುದು
ಪರಿಶೀಲನೆಗೊಳಪಡಿಸಿದ ಸ್ಪಷ್ಟ ಹಂತವಾಗಿದೆ. ಸೆಟಪ್ ಯಶಸ್ವಿಯಾಗುವಂತೆ ಮಾಡಲು `npm audit fix` ಅಥವಾ ಸಮಗ್ರತಾ ಪರಿಶೀಲನೆಗಳನ್ನು ಸಡಿಲಗೊಳಿಸಬೇಡಿ
ವಿಫಲವಾದ ಅಥವಾ ಲಭ್ಯವಿಲ್ಲದ ಆಡಿಟ್‌ಗೆ ಪರಿಶೀಲನೆ ಅಗತ್ಯ; ಯಶಸ್ವಿ ಫಲಿತಾಂಶ ಎಂದು ಹೇಳಬೇಡಿ. ಅಧಿಕೃತ ರಿಜಿಸ್ಟ್ರಿ
ತಲುಪಲಾಗದಿದ್ದರೆ, ಅನುಮೋದಿತ npm ರಿಜಿಸ್ಟ್ರಿ ಬಳಸಿ.
ತಲುಪಲಾಗದಿದ್ದರೆ, ಅನುಮೋದಿತ npm ರಿಜಿಸ್ಟ್ರಿ ಬಳಸಿ.

## stdio ಮೂಲಕ ಮೂರೂ ಪ್ರಯೋಗಾಲಯಗಳನ್ನು ಪರೀಕ್ಷಿಸಿ

ಇದನ್ನು ಹೊಂದಿಸಿ `$python` ಗೆ [ಮಾಡ್ಯೂಲ್‌ನ ಮೌಲ್ಯೀಕರಣ ಪರಿಸರ](../README.md#install-and-test-the-complete-module).
ಈ `inspector` ದಾಖಲೆಗಳ ಡೈರೆಕ್ಟರಿಯಿಂದಲ್ಲ, Module 10 ನಿಂದ ರನ್ ಮಾಡಿ:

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

ಆಧುನಿಕ ರೂಪವು ಬಳಸುವುದು `server/discover`, ಇದಲ್ಲ `initialize`. ಬ್ರೌಸರ್ ಫಲಿತಾಂಶದಲ್ಲಿ
ಇವು ಸೇರಿರಬೇಕೆಂದು ನಿರೀಕ್ಷಿಸಿ `MCP browser lesson`, ಮತ್ತು ಹವಾಮಾನ ಫಲಿತಾಂಶವು ಇದನ್ನು ಗುರುತಿಸಬೇಕು
ಸಿಯಾಟಲ್‌ನ ಕೃತಕ ಹವಾಮಾನ ಎಂದು. Inspector CLI ಫಲಿತಾಂಶಗಳನ್ನು ಸಾಮಾನ್ಯೀಕರಿಸುತ್ತದೆ ಮತ್ತು ವೈರ್ ಎನ್ವಲಪ್‌ನ
`resultType: "complete"`ಅನ್ನು ಕೈಬಿಡಬಹುದು; ನೈಜ-SDK ಪರೀಕ್ಷೆಗಳು ಆ ಕಚ್ಚಾ ಕ್ಷೇತ್ರವನ್ನು ಪರಿಶೀಲಿಸುತ್ತವೆ.
Git/ಎಡಿಟರ್ ಉದಾಹರಣೆಯು
ಪರಿಣಾಮಗಳನ್ನು ಉಂಟುಮಾಡದ ಸಾಧನಗಳನ್ನು ಉದ್ದೇಶಪೂರ್ವಕವಾಗಿ ಮಾತ್ರ ಪಟ್ಟಿ ಮಾಡುತ್ತದೆ. ಅದರ
[ಪ್ರತ್ಯೇಕಿತ ಪರೀಕ್ಷೆಗಳು](../lab4/code/github_mcp_server/README.md#debug-and-test)
ತಾತ್ಕಾಲಿಕ ಫಿಕ್ಚರ್‌ನ ನಿಜವಾದ ಕ್ಲೋನಿಂಗ್ ಅನ್ನು ಪರೀಕ್ಷಿಸುತ್ತವೆ ಮತ್ತು ಎಡಿಟರ್ ಪ್ರಾರಂಭವನ್ನು ದಾಖಲಿಸುತ್ತವೆ.

## Streamable HTTP ಅನ್ನು ಪರೀಕ್ಷಿಸಿ

ದಾಖಲಿತ `http` ಕಮಾಂಡ್ ಬಳಸಿ ಒಂದೇ ಸಮಯದಲ್ಲಿ ಒಂದು ಸರ್ವರ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸಿ. ಮತ್ತೊಂದು
ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ, Module 10 ಗೆ ಮರಳಿ ಹೋಗಿ ಹೊಂದಿಸಿ `$inspector` ಮತ್ತು `$modern` ಮತ್ತೆ, ನಂತರ
ರನ್ ಮಾಡಿ:

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

ಬ್ರೌಸರ್, ಹವಾಮಾನ ಮತ್ತು Git/ಎಡಿಟರ್ ಸರ್ವರ್‌ಗಳಿಗೂ ಪುನರಾವರ್ತಿಸಿ. ಪ್ರತಿ ಲಿಸನರ್ ಅನ್ನು ನಿಲ್ಲಿಸಿ
ಅದರ ಪೋರ್ಟ್ ಅನ್ನು ಮತ್ತೆ ಬಳಸುವ ಮೊದಲು. ರೂಟಿಂಗ್ ಹೆಡರ್‌ಗಳು ಮತ್ತು ಮೆಟಾಡೇಟಾವನ್ನು ಪರಿಶೀಲಿಸಿ
[ನೈಜ-SDK HTTP ಪರೀಕ್ಷೆಗಳಲ್ಲಿ](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py); HTTP 200 ಪ್ರತಿಕ್ರಿಯೆ ಮಾತ್ರವೇ
ಪ್ರೋಟೋಕಾಲ್‌ಗೆ ಅನುಗುಣವಾಗಿದೆ ಎಂದು ಸಾಬೀತುಪಡಿಸುವುದಿಲ್ಲ.

## ಐಚ್ಛಿಕ ವೆಬ್ UI ಮತ್ತು ದೃಶ್ಯ ಡೀಬಗ್ಗಿಂಗ್

ಮೇಲಿನ CLI-ಮಾತ್ರ ಬಿಲ್ಡ್‌ನಲ್ಲಿ ವೆಬ್ UI ಅಥವಾ ಲಾಂಚರ್ ಸೇರಿಲ್ಲ. ಅದೇ ಪರಿಶೀಲಿಸಿದ ಮೂಲದಿಂದ ಅವುಗಳನ್ನು
ಬಿಲ್ಡ್ ಮಾಡಲು, ಅವುಗಳ ಉಪಪ್ರಾಜೆಕ್ಟ್‌ಗಳನ್ನು ಸ್ಥಾಪಿಸಿ ಮತ್ತು ಅಪ್‌ಸ್ಟ್ರೀಮ್
ಬಿಲ್ಡ್ ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳನ್ನು ರನ್ ಮಾಡಿ:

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

Inspector ಮುದ್ರಿಸಿದ ಸಂಪೂರ್ಣ ಸ್ಥಳೀಯ URL ಅನ್ನು ತೆರೆಯಿರಿ; ಅದರಲ್ಲಿ ಯಾವುದೇ ಟೋಕನ್ ಇದ್ದರೂ ಸೇರಿಸಿ. ಟೋಕನ್ ಮತ್ತು
ಪ್ರಾಕ್ಸಿಯನ್ನು ಖಾಸಗಿಯಾಗಿರಿಸಿ, loopback
ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗೆ ಸಂಪರ್ಕಿಸಿ, ಸಾಮರ್ಥ್ಯಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡಿ ಮತ್ತು ಫಿಕ್ಚರ್ ಟೂಲ್ ಅನ್ನು ಕರೆ ಮಾಡಿ. Inspector ದೃಢೀಕರಣವನ್ನು ನಿಷ್ಕ್ರಿಯಗೊಳಿಸಬೇಡಿ ಅಥವಾ ಪ್ರಾಕ್ಸಿಯನ್ನು ಸಾರ್ವಜನಿಕವಾಗಿ ಬಹಿರಂಗಪಡಿಸಬೇಡಿ.
Inspector ದೃಢೀಕರಣವನ್ನು ನಿಷ್ಕ್ರಿಯಗೊಳಿಸಬೇಡಿ ಅಥವಾ ಪ್ರಾಕ್ಸಿಯನ್ನು ಸಾರ್ವಜನಿಕವಾಗಿ ಬಹಿರಂಗಪಡಿಸಬೇಡಿ.

ವೆಬ್ ಓವರ್‌ರೈಡ್‌ಗಳು ರೂಟ್ ಓವರ್‌ರೈಡ್‌ಗಳಿಂದ ಸ್ವತಂತ್ರವಾಗಿವೆ, ಏಕೆಂದರೆ npm ಆ ಡೈರೆಕ್ಟರಿಯನ್ನು
ಪ್ರತ್ಯೇಕ ಪ್ರಾಜೆಕ್ಟ್ ಎಂದು ಪರಿಗಣಿಸುತ್ತದೆ. ಐಚ್ಛಿಕ UI ಲಭ್ಯವಿಲ್ಲದಿದ್ದರೆ, ಮೇಲಿನ CLI ಕಮಾಂಡ್‌ಗಳನ್ನು ಬಳಸಿ.
ಮುಗಿದಾಗ ಲಾಂಚರ್ ಮತ್ತು ಸರ್ವರ್ ಅನ್ನು ನಿಲ್ಲಿಸಿ.

## ದೋಷನಿವಾರಣೆ

- ಮೂಲ ಪರಿಷ್ಕರಣೆ ಭಿನ್ನವಾಗಿದ್ದರೆ, ನಿಲ್ಲಿಸಿ ಟ್ಯಾಗ್ ಮತ್ತು ನೆಟ್‌ವರ್ಕ್ ಮೂಲವನ್ನು ಪರಿಶೀಲಿಸಿ.
- ಸ್ಥಾಪನೆ ಅಥವಾ ಆಡಿಟ್ ವಿಫಲವಾದರೆ, ವರದಿಯಾದ ಅವಲಂಬನೆ ಅಥವಾ ರಿಜಿಸ್ಟ್ರಿ
  ದೋಷವನ್ನು ಪರಿಶೀಲಿಸಿ; ಪರಿಶೀಲನೆಗಳನ್ನು ತಪ್ಪಿಸಬೇಡಿ.
- HTTP ಮೂಲಕ ಕ್ಲೈಂಟ್ ಸಂಪರ್ಕಿಸಲಾಗದಿದ್ದರೆ, ಸರ್ವರ್ ತೋರಿಸಿರುವ
  URL‌ನಲ್ಲಿ ಚಾಲನೆಯಲ್ಲಿದೆಯೇ ಮತ್ತು ಬೇರೆ ಯಾವುದೇ ಪ್ರಕ್ರಿಯೆ ಆ ಪೋರ್ಟ್ ಬಳಸುತ್ತಿಲ್ಲವೇ ಎಂದು ಪರಿಶೀಲಿಸಿ.

ಮರಳಿ ಹೋಗಿ [ಪ್ರಯೋಗಾಲಯ 2](../lab2/README.md), [ಪ್ರಯೋಗಾಲಯ 3](../lab3/README.md)ಅಥವಾ
[ಪ್ರಯೋಗಾಲಯ 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->