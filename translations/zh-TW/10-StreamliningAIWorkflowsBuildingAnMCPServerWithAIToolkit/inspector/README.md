# 檢查工作坊伺服器

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector 是可選用的用戶端，可用來列出並呼叫伺服器的
功能。請搭配 [實驗 2–4](../README.md#learning-path) 使用，並在
安裝模組的 Python 環境後。您需要 Inspector **2.18.0**,
Node.js **26.14.0 LTS**, Git，以及來源儲存庫和 npm 的存取權。
請將 Inspector 與 Python 伺服器的執行階段相依項目分開。
本程序使用官方來源中固定不變的修訂版本
`20660ba5501e9a2637f46301782fdb4c595cad7e`，標記為 `2.18.0`.

此來源建置不必仰賴登錄檔是否提供相符的
Inspector 套件。如果相依項目審查或安裝失敗，請先解決問題，
再繼續；不要改用較舊版本的 Inspector。

## 建置官方 CLI

請在 PowerShell 中從 Module 10 目錄執行。如果 Windows 檢出目錄
路徑接近長度上限，請改用較短的檢出路徑：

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

預期會看到 `2.18.0`。來源修訂版本維持固定。明確指定的本機
相依項目覆寫會保留工作坊中固定不變的官方 cross-spawn
7.1.1 來源鎖定版本與 shell-quote 鎖定版本，並更新 minimatch。這項範圍明確的
鎖定檔更新會記錄其成品完整性，然後再 `npm ci`；請保留
產生的本機鎖定檔。安裝時會停用生命週期指令碼；建置則是
明確審查過的步驟。請勿執行 `npm audit fix` 或放寬完整性檢查
來讓設定通過。稽核失敗或無法使用時，必須進行審查，不能宣稱結果乾淨。
如果無法連線至官方登錄檔，請使用核准的 npm 登錄檔。
即可。

## 透過 stdio 執行全部三個實驗

將 `$python` 設為 [模組驗證環境](../README.md#install-and-test-the-complete-module).
請從 Module 10 執行，而不是從這個 `inspector` 文件目錄執行：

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

新版使用 `server/discover`，而非 `initialize`。預期瀏覽器
結果會包含 `MCP browser lesson`，而天氣結果會指出
西雅圖的合成天氣。Inspector 會正規化 CLI 結果，且可能省略線路封套中的
`resultType: "complete"`；使用真實 SDK 的測試會驗證該原始欄位。
Git/編輯器範例
會刻意列出工具，但不授予任何副作用。其
[隔離測試](../lab4/code/github_mcp_server/README.md#debug-and-test)
會實際複製暫存的測試範例，並擷取編輯器啟動程序。

## 透過 Streamable HTTP 執行

一次啟動一個伺服器，並使用文件中記載的 `http` 指令。在另一個
終端機中，返回 Module 10，並再次設定 `$inspector` 和 `$modern` ，然後
執行：

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

對瀏覽器、天氣和 Git/編輯器伺服器重複上述步驟。重新使用連接埠前，請先停止各個監聽程序。
請在以下位置檢查路由標頭和中繼資料：
[真實 SDK 的 HTTP 測試](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py)；僅有 HTTP 200 回應
並不能證明符合通訊協定。

## 可選的 Web UI 與視覺化除錯

上述僅含 CLI 的建置不包含 Web UI 或啟動器。若要從相同的
已驗證來源建置這些項目，請安裝其子專案並執行上游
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

開啟 Inspector 顯示的完整本機 URL，包括任何權杖。請妥善保管
權杖和 Proxy，並連線至迴圈位址
端點、列出功能並呼叫測試工具。請勿停用
Inspector 驗證或將 Proxy 公開至公用網路。

Web 覆寫設定與根目錄的覆寫設定彼此獨立，因為 npm 會將
該目錄視為個別專案。如果無法使用可選的 UI，
請使用上述 CLI 指令。完成後，請停止啟動器和伺服器。

## 疑難排解

- 如果來源修訂版本不同，請停止並檢查標籤和網路來源。
- 如果安裝或稽核失敗，請檢查回報的相依項目或登錄檔
  錯誤；不要繞過檢查。
- 如果用戶端無法透過 HTTP 連線，請確認伺服器正在顯示的
  URL 上執行，且沒有其他程序占用該連接埠。

返回 [實驗 2](../lab2/README.md), [實驗 3](../lab3/README.md)，或
[實驗 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->