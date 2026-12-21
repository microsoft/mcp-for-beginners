# 檢查工作坊伺服器

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector 是一個選用用戶端，可用來列出及呼叫伺服器的
功能。請在 [實驗課 2–4](../README.md#learning-path) 中使用，並先
安裝模組的 Python 環境。你需要 Inspector **2.18.0**,
Node.js **26.14.0 LTS**, Git，以及存取來源存放庫和 npm 的權限。
請勿將 Inspector 加入 Python 伺服器的執行階段相依項目。
此程序使用官方來源中不可變的修訂版本
`20660ba5501e9a2637f46301782fdb4c595cad7e`，標記為 `2.18.0`.

此來源建置可避免依賴登錄檔是否提供相符的
Inspector 套件。如果相依項目審查或安裝失敗，請先解決問題，
再繼續，而不要改用較舊的 Inspector。

## 建置官方 CLI

在 PowerShell 中從 Module 10 目錄執行。如果 Windows 檢出目錄
接近路徑長度上限，請改用較短的檢出路徑：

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

預期會看到 `2.18.0`。來源修訂版本保持固定。明確的本機
相依項目覆寫會保留工作坊不可變的官方 cross-spawn
7.1.1 來源固定版本和 shell-quote 固定版本，並更新 minimatch。範圍狹窄的
鎖定檔更新會在 `npm ci`之前記錄其成品完整性；請保留
產生的本機鎖定檔。安裝時會停用生命週期指令碼；建置則是
明確審查過的步驟。請勿執行 `npm audit fix` 或放寬完整性檢查
來令設定成功。如果審核失敗或無法使用，必須進行審查，而不能聲稱審查
結果良好。如果無法連線至官方登錄檔，請使用核准的 npm 登錄檔。
。

## 透過 stdio 測試全部三個實驗課

將 `$python` 設為 [模組驗證環境](../README.md#install-and-test-the-complete-module).
請從 Module 10 執行，而非從此 `inspector` 說明文件目錄執行：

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

現代版本使用 `server/discover`，而非 `initialize`。預期瀏覽器
結果會包含 `MCP browser lesson`，而天氣結果會指出
西雅圖的合成天氣資料。Inspector 會正規化 CLI 結果，並可能省略線路封套的
`resultType: "complete"`；真實 SDK 測試會驗證該原始欄位。
Git/編輯器範例
刻意只列出工具，不授予任何副作用。其
[隔離測試](../lab4/code/github_mcp_server/README.md#debug-and-test)
會實際複製暫存測試資料，並擷取編輯器的啟動過程。

## 測試 Streamable HTTP

使用其文件所述的 `http` 指令，每次啟動一個伺服器。在另一個
終端機中，返回 Module 10 並設定 `$inspector` 和 `$modern` ，然後再次
執行：

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

對瀏覽器、天氣和 Git/編輯器伺服器重複以上步驟。重新使用連接埠前，先停止每個監聽器
。在
[真實 SDK HTTP 測試](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py)中檢查路由標頭和中繼資料；單憑 HTTP 200 回應
並不能證明符合通訊協定。

## 選用網頁 UI 和視覺化除錯

上述僅 CLI 建置不包含網頁 UI 或啟動器。如要從相同的已驗證來源
建置這些項目，請安裝其子專案並執行上游
建置指令碼：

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

開啟 Inspector 顯示的完整本機 URL，包括任何權杖。請保密
權杖和 Proxy，連接至迴路位址
端點，列出功能並呼叫測試工具。請勿停用
Inspector 驗證或將 Proxy 公開至公眾網絡。

網頁覆寫與根目錄覆寫互相獨立，因為 npm 會將
該目錄視為個別專案。如果無法使用選用 UI，
請使用上述 CLI 指令。完成後，請停止啟動器和伺服器。

## 疑難排解

- 如果來源修訂版本不同，請停止操作並檢查標籤及網絡來源。
- 如果安裝或審核失敗，請檢查所回報的相依項目或登錄檔
  錯誤；請勿略過檢查。
- 如果用戶端無法透過 HTTP 連線，請確認伺服器正在所示的
  URL 上執行，而且沒有其他程序佔用該連接埠。

返回 [實驗課 2](../lab2/README.md), [實驗課 3](../lab3/README.md)，或
[實驗課 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->