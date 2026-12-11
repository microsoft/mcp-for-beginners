# JavaScript 同 TypeScript 協定檢查

本課程針對 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## 你將學到甚麼

將呢份可選嘅中級參考資料配合
[測試及除錯](../../08-testing/README.md).
佢計入該課程嘅 45–90 分鐘估算時間，但不包括設定時間。
你會執行範例測試，然後檢查伺服器是否正確回應
真正嘅 MCP 用戶端。

## 先決條件

完成 [TypeScript 第一個伺服器](../../01-first-server/solution/typescript/README.md).
如要重溫工具、資源及提示詞，請參閱
[核心概念](../../../01-CoreConcepts/README.md).
使用 Node.js 26.14.0 LTS 同 npm。以下指令使用 Bash (Windows 上嘅
Windows) 從儲存庫根目錄執行。處理驗證範例前，請先閱讀 [模組 02](../../../02-Security/README.md)
測試唔需要真實憑證。

## 檢查嘅運作方式

每個範例都有自己嘅相依項目。共用執行器會從 first-server 範例匯入 SDK 2.4.0
而唔係另行安裝一份。Node
adapter 版本為 2.1.2；使用 MCP Apps 擴充功能嘅範例會固定使用 2.0.4。

## 步驟 1：安裝及建置

建置前，先安裝每個 lockfile 中指定嘅確切套件。父層
[MCP Apps](../../15-mcp-apps/README.md) 啟動器亦會建置 `my-app` 所以兩者都
要先安裝套件。請喺 Bash 執行呢段：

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

從儲存庫根目錄執行範例本身嘅測試：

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

## 步驟 3：一齊測試伺服器

從儲存庫根目錄執行一次共用協定測試套件：

```sh
node --test 03-GettingStarted/tests/javascript/protocol.test.mjs
```

喺 Node 最後嘅測試摘要中確認失敗數為零。如果執行器回報
缺少 SDK 套件或 `build/index.js`，請檢查錯誤所指嘅範例
重新執行步驟 3 前，先完成步驟 1 中嘅兩個迴圈。

執行器會啟動九個使用標準輸入及輸出嘅伺服器 (stdio),
三個 HTTP 目標，以及一個 MCP Apps 測試主機。其用戶端會使用
`2026-07-28` 該修訂版本，不會退回使用較舊版本。佢哋會探索
功能、列出及呼叫工具，並讀取可用嘅資源、範本及提示詞
。其他檢查會直接檢視訊息：例如，
不支援嘅版本會回傳 `-32022` 而不存在嘅資源會回傳 `-32602`.

同一測試套件會轉譯並執行實際嘅獨立
`02-client/client_example_typescript.ts`，亦會執行已建置嘅基本
用戶端。

HTTP 檢查涵蓋路由標頭、本機 Host 及 Origin 檢查、
驗證失敗，以及來自
[簡單驗證](../../11-simple-auth/README.md):
嘅 scope、user、issuer、audience 及 expiry。亦會檢查
協定工作階段標頭是否不存在，並確認沒有獨立嘅
GET 串流。
JWT 練習使用明確提供嘅檔案名稱，而非連線狀態。
獨立 JWT 實驗係 token 簽署練習，並非 MCP 伺服器。

模型用戶端測試會模擬供應商，同時執行真正嘅 MCP
伺服器。無需雲端憑證、部署或需付費服務。
瀏覽器轉譯、即時供應商呼叫、外部編輯器整合，以及
容器/雲端部署需要另行驗證。

## Inspector

使用 Inspector 2.18.0 配合 `--protocol-era modern`如果 registry 對此版本回傳 404
請建置
[官方版本](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
而唔係改用較舊套件。SDK 測試並非 Inspector 執行。

Inspector 會簡化所顯示嘅輸出。共用測試亦會檢查
原始協定訊息中嘅欄位。

## 檢查你理解得點

模型用戶端測試通過，是否代表你已設定好即時供應商？
唔係。模型回應係模擬嘅；用戶端仍會呼叫真正嘅本機
MCP 伺服器。

## 摘要及下一步

針對性測試會檢查個別範例。共用測試套件會檢查用戶端同伺服器交換嘅
訊息。返回
[測試及除錯](../../08-testing/README.md) 以規劃你自己嘅測試。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->