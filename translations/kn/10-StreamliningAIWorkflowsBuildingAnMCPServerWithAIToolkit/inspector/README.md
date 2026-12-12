# ಕಾರ್ಯಾಗಾರದ ಸರ್ವರ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಿ

ಈ ಪಾಠವು ಗುರಿಯಾಗಿರಿಸುವುದು [MCP ನಿರ್ದಿಷ್ಟತೆ 2026&#45;07&#45;28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector ಎನ್ನುವುದು ಸರ್ವರ್‌ನ ಪಟ್ಟಿ ಮಾಡಲು ಮತ್ತು ಕರೆ ಮಾಡಲು ಐಚ್ಛಿಕ ಕ್ಲೈಂಟ್
ಸಾಮರ್ಥ್ಯಗಳು&#46; ಇದನ್ನು ಬಳಸಿ [ಪ್ರಯೋಗಾಲಯಗಳು 2–4](../README.md#learning-path) ನಂತರ
ಮಾಡ್ಯೂಲ್‌ನ Python ಪರಿಸರವನ್ನು ಸ್ಥಾಪಿಸಿ&#46; ನಿಮಗೆ Inspector ಅಗತ್ಯವಿದೆ **2.18.0**,
Node.js **&#42;&#42;26&#46;14&#46;0 LTS&#42;&#42;**, Git, ಮತ್ತು ಮೂಲ ರೆಪೊಸಿಟರಿ ಹಾಗೂ npm‌ಗೆ ಪ್ರವೇಶ&#46;
Inspector ಅನ್ನು Python ಸರ್ವರ್‌ಗಳ ರನ್‌ಟೈಮ್ ಅವಲಂಬನೆಗಳಿಂದ ಪ್ರತ್ಯೇಕವಾಗಿರಿಸಿ&#46;
ಈ ವಿಧಾನವು ಬದಲಾಯಿಸಲಾಗದ ಪರಿಷ್ಕರಣೆಯಲ್ಲಿರುವ ಅಧಿಕೃತ ಮೂಲವನ್ನು ಬಳಸುತ್ತದೆ
`20660ba5501e9a2637f46301782fdb4c595cad7e`, ಟ್ಯಾಗ್ ಮಾಡಲಾಗಿದೆ `2.18.0`.

ಈ ಮೂಲದಿಂದ ನಿರ್ಮಿಸುವುದರಿಂದ ಹೊಂದಾಣಿಕೆಯ Inspector ಪ್ಯಾಕೇಜ್ ರಿಜಿಸ್ಟ್ರಿಯಲ್ಲಿ ಲಭ್ಯವಿರುವುದನ್ನು ಅವಲಂಬಿಸುವ ಅಗತ್ಯವಿಲ್ಲ&#46; ಅವಲಂಬನೆ ಪರಿಶೀಲನೆ ಅಥವಾ ಸ್ಥಾಪನೆ ವಿಫಲವಾದರೆ, ಹಳೆಯ Inspector ಬದಲಿಗೆ ಬಳಸದೆ, ಮುಂದುವರಿಯುವ ಮೊದಲು ಆ ಸಮಸ್ಯೆಯನ್ನು ಪರಿಹರಿಸಿ&#46;
Inspector ಪ್ಯಾಕೇಜ್&#46; ಅವಲಂಬನೆ ಪರಿಶೀಲನೆ ಅಥವಾ ಸ್ಥಾಪನೆ ವಿಫಲವಾದರೆ, ಆ ಸಮಸ್ಯೆಯನ್ನು ಪರಿಹರಿಸಿ
ಮುಂದುವರಿಯುವ ಮೊದಲು; ಹಳೆಯ Inspector ಅನ್ನು ಬದಲಿಯಾಗಿ ಬಳಸಬೇಡಿ&#46;

## ಅಧಿಕೃತ CLI ಅನ್ನು ನಿರ್ಮಿಸಿ

PowerShell‌ನಲ್ಲಿ Module 10 ಡೈರೆಕ್ಟರಿಯಿಂದ ಚಲಾಯಿಸಿ&#46; ನಿಮ್ಮ Windows ಚೆಕ್‌ಔಟ್
ಗರಿಷ್ಠ ಪಾತ್ ಮಿತಿಯನ್ನು ತಲುಪುವಂತಿದ್ದರೆ, ಬದಲಾಗಿ ಚಿಕ್ಕ ಚೆಕ್‌ಔಟ್ ಪಾತ್ ಬಳಸಿ&#58;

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

ನಿರೀಕ್ಷಿಸಿ `2.18.0`&#46; ಮೂಲ ಪರಿಷ್ಕರಣೆ ಸ್ಥಿರವಾಗಿಯೇ ಉಳಿಯುತ್ತದೆ&#46; ಸ್ಪಷ್ಟವಾಗಿ ನಿರ್ದಿಷ್ಟಪಡಿಸಿದ ಸ್ಥಳೀಯ
ಅವಲಂಬನೆ ಓವರ್‌ರೈಡ್‌ಗಳು ಕಾರ್ಯಾಗಾರದ ಬದಲಾಯಿಸಲಾಗದ ಅಧಿಕೃತ cross&#45;spawn ಮೂಲದ
7&#46;1&#46;1 ಪಿನ್ ಮತ್ತು shell&#45;quote ಪಿನ್ ಅನ್ನು ಉಳಿಸಿಕೊಂಡು, minimatch ಅನ್ನು ನವೀಕರಿಸುತ್ತವೆ&#46; ಸೀಮಿತ ವ್ಯಾಪ್ತಿಯ
ಲಾಕ್ ನವೀಕರಣವು ಅವುಗಳ ಆರ್ಟಿಫ್ಯಾಕ್ಟ್ ಸಮಗ್ರತೆಯನ್ನು ದಾಖಲಿಸಿದ ನಂತರ `npm ci`; ಉಳಿಸಿಕೊಳ್ಳಿ
ರಚನೆಯಾದ ಸ್ಥಳೀಯ ಲಾಕ್‌ಫೈಲ್ ಅನ್ನು&#46; ಸ್ಥಾಪನೆಗಳು ಲೈಫ್‌ಸೈಕಲ್ ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳನ್ನು ನಿಗ್ರಹಿಸುತ್ತವೆ; ನಿರ್ಮಾಣವು
ಪರಿಶೀಲಿಸಿದ ಸ್ಪಷ್ಟ ಹಂತವಾಗಿದೆ&#46; ಚಲಾಯಿಸಬೇಡಿ `npm audit fix` ಅಥವಾ ಸಮಗ್ರತೆ ಪರಿಶೀಲನೆಗಳನ್ನು ಸಡಿಲಿಸಬೇಡಿ
ಸೆಟಪ್ ಯಶಸ್ವಿಯಾಗುವಂತೆ ಮಾಡಲು&#46; ವಿಫಲವಾದ ಅಥವಾ ಲಭ್ಯವಿಲ್ಲದ ಆಡಿಟ್‌ಗೆ ಪರಿಶೀಲನೆ ಅಗತ್ಯ, ಸ್ವಚ್ಛ ಫಲಿತಾಂಶದ
ಹೇಳಿಕೆ ಅಲ್ಲ&#46; ಅಧಿಕೃತ ರಿಜಿಸ್ಟ್ರಿ ತಲುಪಲಾಗದಿದ್ದರೆ, ಅನುಮೋದಿತ npm ರಿಜಿಸ್ಟ್ರಿ ಬಳಸಿ&#46;
ತಲುಪಲಾಗದಿದ್ದರೆ&#46;

## stdio ಮೂಲಕ ಮೂರು ಪ್ರಯೋಗಾಲಯಗಳನ್ನೂ ಪರೀಕ್ಷಿಸಿ

ಹೊಂದಿಸಿ `$python` ಗೆ [ಮಾಡ್ಯೂಲ್ ಪರಿಶೀಲನಾ ಪರಿಸರ](../README.md#install-and-test-the-complete-module).
ಈ `inspector` ದಸ್ತಾವೇಜೀಕರಣ ಡೈರೆಕ್ಟರಿಯಿಂದಲ್ಲ, Module 10‌ನಿಂದ ಚಲಾಯಿಸಿ&#58;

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

ಆಧುನಿಕ ಯುಗವು ಬಳಸುವುದು `server/discover`, ಬಳಸುವುದಿಲ್ಲ `initialize`&#46; ಬ್ರೌಸರ್‌ನ
ಫಲಿತಾಂಶದಲ್ಲಿ ಇವು ಇರಬೇಕು `MCP browser lesson`, ಮತ್ತು ಹವಾಮಾನ ಫಲಿತಾಂಶವು ಗುರುತಿಸಬೇಕು
ಸಿಯಾಟಲ್‌ಗಾಗಿ ಕೃತಕ ಹವಾಮಾನವನ್ನು&#46; Inspector CLI ಫಲಿತಾಂಶಗಳನ್ನು ಸಾಮಾನ್ಯೀಕರಿಸುತ್ತದೆ ಮತ್ತು ವೈರ್ ಎನ್ವಲಪ್‌ನ
`resultType: "complete"`ಅನ್ನು ಬಿಡಬಹುದು; ನೈಜ&#45;SDK ಪರೀಕ್ಷೆಗಳು ಆ ಮೂಲ ಕ್ಷೇತ್ರವನ್ನು ಪರಿಶೀಲಿಸುತ್ತವೆ&#46; ಈ
Git/ಎಡಿಟರ್ ಉದಾಹರಣೆ
ಪರಿಣಾಮಕಾರಿ ಕ್ರಿಯೆಗಳಿಗೆ ಅನುಮತಿ ನೀಡದೆ, ಉದ್ದೇಶಪೂರ್ವಕವಾಗಿ ಸಾಧನಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡುತ್ತದೆ&#46; ಇದರ
[ಪ್ರತ್ಯೇಕಿತ ಪರೀಕ್ಷೆಗಳು](../lab4/code/github_mcp_server/README.md#debug-and-test)
ತಾತ್ಕಾಲಿಕ ಫಿಕ್ಚರ್ ಅನ್ನು ನಿಜವಾಗಿಯೇ ಕ್ಲೋನ್ ಮಾಡುವುದನ್ನೂ ಎಡಿಟರ್ ಆರಂಭವನ್ನು ದಾಖಲಿಸುವುದನ್ನೂ ಪರೀಕ್ಷಿಸುತ್ತವೆ&#46;

## Streamable HTTP ಅನ್ನು ಪರೀಕ್ಷಿಸಿ

ದಾಖಲಿಸಿರುವ ಅದರ `http` ಆಜ್ಞೆಯನ್ನು ಬಳಸಿ, ಒಂದೇ ಸಮಯದಲ್ಲಿ ಒಂದು ಸರ್ವರ್ ಪ್ರಾರಂಭಿಸಿ&#46; ಮತ್ತೊಂದು
ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ, Module 10‌ಗೆ ಮರಳಿ ಹೋಗಿ ಹೊಂದಿಸಿ `$inspector` ಮತ್ತು `$modern` ಮತ್ತೆ, ನಂತರ
ಚಲಾಯಿಸಿ&#58;

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

ಬ್ರೌಸರ್, ಹವಾಮಾನ ಮತ್ತು Git/ಎಡಿಟರ್ ಸರ್ವರ್‌ಗಳಿಗೆ ಇದೇ ರೀತಿ ಮಾಡಿ&#46; ಪ್ರತಿಯೊಂದು ಲಿಸನರ್ ಅನ್ನು ನಿಲ್ಲಿಸಿ
ಅದರ ಪೋರ್ಟ್ ಅನ್ನು ಮತ್ತೆ ಬಳಸುವ ಮೊದಲು&#46; ರೂಟಿಂಗ್ ಹೆಡರ್‌ಗಳು ಮತ್ತು ಮೆಟಾಡೇಟಾವನ್ನು
[ನೈಜ&#45;SDK HTTP ಪರೀಕ್ಷೆಗಳಲ್ಲಿ ಪರಿಶೀಲಿಸಿ](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py); HTTP 200 ಪ್ರತಿಕ್ರಿಯೆ ಮಾತ್ರವೇ
ಪ್ರೋಟೋಕಾಲ್ ಅನುಸರಣೆಯನ್ನು ಸಾಬೀತುಪಡಿಸುವುದಿಲ್ಲ&#46;

## ಐಚ್ಛಿಕ ವೆಬ್ UI ಮತ್ತು ದೃಶ್ಯ ಡೀಬಗ್ ಮಾಡುವಿಕೆ

ಮೇಲಿನ CLI&#45;ಮಾತ್ರ ನಿರ್ಮಾಣದಲ್ಲಿ ವೆಬ್ UI ಅಥವಾ ಲಾಂಚರ್ ಸೇರಿಲ್ಲ&#46; ಅವುಗಳನ್ನು ನಿರ್ಮಿಸಲು
ಅದೇ ಪರಿಶೀಲಿಸಿದ ಮೂಲದಿಂದ, ಅವುಗಳ ಉಪಪ್ರಾಜೆಕ್ಟ್‌ಗಳನ್ನು ಸ್ಥಾಪಿಸಿ ಮತ್ತು ಅಪ್‌ಸ್ಟ್ರೀಮ್ ಅನ್ನು ಚಲಾಯಿಸಿ
ಬಿಲ್ಡ್ ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳು:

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

Inspector ಮುದ್ರಿಸಿದ ಪೂರ್ಣ ಸ್ಥಳೀಯ URL ಅನ್ನು, ಯಾವುದೇ ಟೋಕನ್ ಇದ್ದರೂ ಅದನ್ನು ಸೇರಿಸಿ, ತೆರೆಯಿರಿ. ಟೋಕನ್
ಮತ್ತು ಪ್ರಾಕ್ಸಿಯನ್ನು ಖಾಸಗಿಯಾಗಿ ಇರಿಸಿ, ಲೂಪ್‌ಬ್ಯಾಕ್ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗೆ ಸಂಪರ್ಕಿಸಿ
ಸಾಮರ್ಥ್ಯಗಳ ಪಟ್ಟಿಯನ್ನು ಪಡೆಯಿರಿ ಮತ್ತು ಫಿಕ್ಸ್ಚರ್ ಉಪಕರಣವನ್ನು ಬಳಸಿ. Inspector ದೃಢೀಕರಣವನ್ನು ನಿಷ್ಕ್ರಿಯಗೊಳಿಸಬೇಡಿ
ಅಥವಾ ಪ್ರಾಕ್ಸಿಯನ್ನು ಸಾರ್ವಜನಿಕವಾಗಿ ಲಭ್ಯವಾಗಿಸಬೇಡಿ.

npm ಆ ಡೈರೆಕ್ಟರಿಯನ್ನು ಪ್ರತ್ಯೇಕ ಪ್ರಾಜೆಕ್ಟ್ ಎಂದು ಪರಿಗಣಿಸುವುದರಿಂದ ವೆಬ್ ಓವರ್‌ರೈಡ್‌ಗಳು ರೂಟ್ ಓವರ್‌ರೈಡ್‌ಗಳಿಂದ ಸ್ವತಂತ್ರವಾಗಿವೆ. ಐಚ್ಛಿಕ UI ಲಭ್ಯವಿಲ್ಲದಿದ್ದರೆ,
ಮೇಲಿನ CLI ಆಜ್ಞೆಗಳನ್ನು ಬಳಸಿ. ಮುಗಿದ ನಂತರ ಲಾಂಚರ್ ಮತ್ತು ಸರ್ವರ್ ಅನ್ನು ನಿಲ್ಲಿಸಿ.
ನಿವಾರಣೆ

## ಮೂಲ ರಿವಿಷನ್ ಭಿನ್ನವಾಗಿದ್ದರೆ, ನಿಲ್ಲಿಸಿ ಮತ್ತು ಟ್ಯಾಗ್ ಹಾಗೂ ನೆಟ್‌ವರ್ಕ್ ಮೂಲವನ್ನು ಪರಿಶೀಲಿಸಿ.

- ಇನ್‌ಸ್ಟಾಲ್ ಅಥವಾ ಆಡಿಟ್ ವಿಫಲವಾದರೆ, ವರದಿಯಾದ ಅವಲಂಬನೆ ಅಥವಾ ರಿಜಿಸ್ಟ್ರಿ
- ದೋಷವನ್ನು ಪರಿಶೀಲಿಸಿ; ಪರಿಶೀಲನೆಗಳನ್ನು ತಪ್ಪಿಸಬೇಡಿ.
  ಕ್ಲೈಂಟ್‌ಗೆ HTTP ಮೂಲಕ ಸಂಪರ್ಕಿಸಲು ಸಾಧ್ಯವಾಗದಿದ್ದರೆ, ಸರ್ವರ್ ತೋರಿಸಿರುವ URL ನಲ್ಲಿ ಚಾಲನೆಯಲ್ಲಿದೆಯೇ ಮತ್ತು ಪೋರ್ಟ್ ಅನ್ನು ಬೇರೆ ಯಾವುದೇ ಪ್ರಕ್ರಿಯೆ ಬಳಸುತ್ತಿಲ್ಲವೇ ಎಂದು ಪರಿಶೀಲಿಸಿ.
- ಮರಳಿ ಹೋಗಿ
  ಲ್ಯಾಬ್ 2

ಲ್ಯಾಬ್ 3 [, ಅಥವಾ](../lab2/README.md), [ಲ್ಯಾಬ್ 4](../lab3/README.md)ಮೂಲ ರಿವಿಷನ್ ಭಿನ್ನವಾಗಿದ್ದರೆ, ನಿಲ್ಲಿಸಿ ಮತ್ತು ಟ್ಯಾಗ್ ಹಾಗೂ ನೆಟ್‌ವರ್ಕ್ ಮೂಲವನ್ನು ಪರಿಶೀಲಿಸಿ.
[ನಿವಾರಣೆ](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->