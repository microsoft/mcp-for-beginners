# JavaScript 與 TypeScript 協定檢查

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## 你將學到什麼

請將這份選讀的進階參考資料搭配
[測試與偵錯](../../08-testing/README.md).
一起使用。這部分包含在該課程估計的 45–90 分鐘內，不含環境設定時間。
你將執行範例測試，接著確認伺服器是否能正確回應
真實的 MCP 用戶端。

## 先備條件

請先完成 [TypeScript 第一個伺服器](../../01-first-server/solution/typescript/README.md).
如需複習工具、資源和提示詞，請參閱
[核心概念](../../../01-CoreConcepts/README.md).
請使用 Node.js 26.14.0 LTS 和 npm。以下指令使用 Bash (Windows 上的
Git Bash) ，並從儲存庫根目錄執行。開始處理驗證範例前，請先閱讀 [模組 02](../../../02-Security/README.md)
。測試不需要真實憑證。

## 檢查的運作方式

每個範例都有自己的相依項目。共用執行器會從 first-server 範例匯入 SDK 2.4.0
，而不是另外安裝一份。Node
介接器為 2.1.2；使用 MCP Apps 擴充功能的範例會固定使用 2.0.4。

## 步驟 1：安裝並建置

建置前，請先安裝各個 lockfile 中指定的確切套件。父層的
[MCP Apps](../../15-mcp-apps/README.md) 啟動器也會建置 `my-app` ，因此兩者
都必須先安裝套件。請在 Bash 中執行這個區塊：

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

請從儲存庫根目錄執行各範例自己的測試：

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

## 步驟 3：一起測試伺服器

請從儲存庫根目錄執行一次共用協定測試套件：

```sh
node --test 03-GettingStarted/tests/javascript/protocol.test.mjs
```

請確認 Node 最後的測試摘要顯示失敗數為零。如果執行器回報找不到 SDK 套件，或
缺少 SDK 套件，或 `build/index.js`，請檢查錯誤指出的是哪個範例。請先完成步驟 1 中的兩個迴圈，再重新執行步驟 3。
執行器會啟動九個使用標準輸入和輸出的伺服器

stdio (、三個 HTTP 目標，以及一個 MCP Apps 測試主機。其用戶端會使用),
該版本，不會退回使用較舊版本。它們會探索
`2026-07-28` 功能、列出並呼叫工具，以及在可用時讀取資源、範本和提示詞
。其他檢查會直接檢視訊息：例如，
不支援的版本會回傳
，而找不到的資源會回傳 `-32022` 。 `-32602`.

同一套測試也會轉譯並執行實際的獨立
`02-client/client_example_typescript.ts`，並執行建置後的基本
用戶端。

HTTP 檢查涵蓋路由標頭、本機 Host 和 Origin 檢查、
驗證失敗，以及來自
[簡易驗證](../../11-simple-auth/README.md):
的權限範圍、使用者、簽發者、受眾和到期時間檢查。也會檢查是否沒有協定工作階段標頭，並確認沒有獨立的
GET 串流。
JWT 練習使用明確提供的檔名，而非連線狀態。
獨立的 JWT 實驗是權杖簽署練習，不是 MCP 伺服器。
模型用戶端測試會模擬服務提供者，同時執行真實的 MCP

伺服器。不需要雲端憑證、部署或付費服務。
瀏覽器呈現、即時服務提供者呼叫、外部編輯器整合，以及
容器
雲端部署都需要另外驗證。/Inspector

## 請搭配

使用 Inspector 2.18.0。如果套件登錄站對此版本回傳 404， `--protocol-era modern`請建置
官方發行版本
[，不要改用較舊的套件。SDK 測試並不是 Inspector 執行結果。](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
Inspector 會簡化它顯示的輸出。共用測試也會檢查

原始協定訊息中的欄位。
確認你是否理解

## 模型用戶端測試通過，是否代表你的即時服務提供者已設定完成？

不代表。模型回應是模擬的；用戶端仍會呼叫真實的本機
MCP 伺服器。
摘要與下一步

## 個別測試會檢查單一範例。共用測試套件則會檢查用戶端和伺服器交換的

訊息。請返回
測試與偵錯
[，規劃你自己的測試。](../../08-testing/README.md) 以規劃你自己的測試。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->