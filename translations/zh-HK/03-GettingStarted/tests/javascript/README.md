# JavaScript 和 TypeScript 協定檢查

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## 你將學到的內容

將這份可選的中級參考資料與
[測試和除錯](../../08-testing/README.md).
這部分計入該課程預計的 45–90 分鐘時長，不包括設定時間。
你會執行範例測試，然後檢查伺服器是否能正確回應
真實的 MCP 用戶端。

## 先決條件

完成 [TypeScript 第一個伺服器](../../01-first-server/solution/typescript/README.md).
如要重溫工具、資源和提示，請參閱
[核心概念](../../../01-CoreConcepts/README.md).
使用 Node.js 26.14.0 LTS 和 npm。以下指令使用 Bash (Windows 上的 Git Bash
Windows) 在儲存庫根目錄中。請先閱讀 [Module 02](../../../02-Security/README.md)
再處理驗證範例。這些測試不需要真實憑證。

## 檢查的運作方式

每個範例都有自己的相依項目。共用執行器會從 first-server 範例匯入 SDK 2.4.0
而不是另外安裝一份。Node
介面卡為 2.1.2；使用 MCP Apps 擴充功能的範例會固定使用 2.0.4。

## 步驟 1：安裝並建置

建置前，先安裝每個 lockfile 中指定的確切套件。父層
[MCP Apps](../../15-mcp-apps/README.md) 啟動器也會建置 `my-app` 因此兩者
都要先安裝套件。在 Bash 中執行此區塊：

```bash
(
set -e
cd 03-GettingStarted
projects=(
01-first-server/solution/typescript
02-client/solution/typescript
03-llm-client/solution/typescript
05-stdio-server/solution/typescript
10-advanced/code/typescript
11-simple-auth/code/basic/typescript
11-simple-auth/code/jwt-lab/typescript
11-simple-auth/solution/typescript
15-mcp-apps/assignment/typescript/my-app
15-mcp-apps/code/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" ci
done
for project in "${projects[@]}"; do
  if [ "$project" = samples/javascript ]; then
    node --check "$project/index.js"
  else
    npm --prefix "$project" run build
  fi
done
)
```

## 步驟 2：測試個別範例

在儲存庫根目錄執行各範例自己的測試：

```bash
(
set -e
cd 03-GettingStarted
projects=(
03-llm-client/solution/typescript
10-advanced/code/typescript
11-simple-auth/solution/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" test
done
)
```

## 步驟 3：一併測試伺服器

在儲存庫根目錄執行一次共用協定測試套件：

```sh
node --test 03-GettingStarted/tests/javascript/protocol.test.mjs
```

查看 Node 最後的測試摘要，確認失敗數為零。如果執行器回報
缺少 SDK 套件或 `build/index.js`，請查看錯誤中提及的是哪個範例。
重新執行步驟 3 前，先完成步驟 1 的兩個迴圈。

執行器會啟動九個使用標準輸入和輸出的伺服器 (stdio),
三個 HTTP 目標，以及一個 MCP Apps 測試主機。其用戶端會使用該
`2026-07-28` 修訂版本，不會退回較舊版本。它們會探索
功能、列出和呼叫工具，並在適用時讀取資源、範本和提示
其他檢查則會直接檢視訊息：例如，
不支援的版本會傳回 `-32022` 而找不到資源時會傳回 `-32602`.

同一個測試套件也會轉譯並執行實際的獨立
`02-client/client_example_typescript.ts`，以及執行已建置的基本
用戶端。

HTTP 檢查涵蓋路由標頭、本機 Host 和 Origin 檢查、
驗證失敗，以及以下項目的權杖檢查：
[簡易驗證](../../11-simple-auth/README.md):
範圍、使用者、簽發者、受眾和到期時間。測試也會檢查是否
沒有協定工作階段標頭，並確認沒有獨立的
GET 串流。
JWT 練習使用明確提供的檔案名稱，而非連線狀態。
獨立的 JWT 實驗是權杖簽署練習，並非 MCP 伺服器。

模型用戶端測試會模擬供應商，同時執行真正的 MCP
伺服器。無需雲端憑證、部署或付費服務。
瀏覽器呈現、即時供應商呼叫、外部編輯器整合，以及
容器/雲端部署都需要另行驗證。

## Inspector

使用 Inspector 2.18.0，並搭配 `--protocol-era modern`。如果套件登錄檔對此版本回傳 404
請改為建置
[官方版本](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
而不要改用較舊的套件。SDK 測試並非 Inspector 執行。

Inspector 會簡化所顯示的輸出。共用測試也會檢查
原始協定訊息中的欄位。

## 檢查你是否理解

模型用戶端測試通過，是否代表你的即時供應商已設定妥當？
不是。模型回應是模擬的；用戶端仍會呼叫真正的本機
MCP 伺服器。

## 總結和下一步

針對性測試會檢查個別範例。共用測試套件則會檢查用戶端與伺服器交換的
訊息。返回
[測試和除錯](../../08-testing/README.md) 規劃你自己的測試。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->