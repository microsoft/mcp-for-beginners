# JavaScript 和 TypeScript 協定檢查

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## 你將學到的內容

將這份可選的中階參考資料與
[測試及除錯](../../08-testing/README.md).
一同使用。這部分計入該課程 45 至 90 分鐘的預計時間，不包括環境設定。
你將執行範例測試，然後檢查伺服器能否正確回應
真正的 MCP 用戶端。

## 先決條件

請先完成 [TypeScript 第一個伺服器](../../01-first-server/solution/typescript/README.md).
如要重溫工具、資源和提示詞，請參閱
[核心概念](../../../01-CoreConcepts/README.md).
請使用 Node.js 26.14.0 LTS 和 npm。以下指令使用 Bash (Windows 上的
Git Bash) 並從儲存庫根目錄執行。開始處理驗證範例前，請先閱讀 [模組 02](../../../02-Security/README.md)
。測試不需要真實憑證。

## 檢查的運作方式

每個範例都有自己的相依項目。共用執行程式會從 first-server 範例匯入 SDK 2.4.0
，而不是另外安裝一份。Node
轉接器版本為 2.1.2；使用 MCP Apps 擴充功能的範例會固定使用 2.0.4。

## 步驟 1：安裝並建置

建置前，請先安裝每個鎖定檔中指定的確切套件。父層
[MCP Apps](../../15-mcp-apps/README.md) 啟動程式也需要建置 `my-app` ，因此兩者都
必須先安裝套件。請在 Bash 中執行以下區塊：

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

請在儲存庫根目錄執行各範例本身的測試：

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

請在儲存庫根目錄執行一次共用協定測試套件：

```sh
node --test 03-GettingStarted/tests/javascript/protocol.test.mjs
```

請查看 Node 最後的測試摘要，確認失敗數為零。如果執行程式回報
缺少 SDK 套件或 `build/index.js`，請檢查錯誤
中指出的是哪個範例。重新執行步驟 3 前，請先完成步驟 1 中的兩個迴圈。

執行程式會啟動九個使用標準輸入和輸出的伺服器 (stdio),
、三個 HTTP 目標，以及一個 MCP Apps 測試主機。其用戶端會使用該
`2026-07-28` 修訂版本，不會退回較舊版本。它們會探索
功能、列出及呼叫工具，並在有提供的情況下讀取資源、範本和提示詞
。其他檢查會直接檢視訊息：例如，
不支援的版本會傳回 `-32022` ，而找不到的資源會傳回 `-32602`.

。同一測試套件也會轉譯並執行實際的獨立
`02-client/client_example_typescript.ts`，亦會執行已建置的基本
用戶端。

HTTP 檢查涵蓋路由標頭、本機 Host 和 Origin 檢查、
驗證失敗，以及來自
[簡單驗證](../../11-simple-auth/README.md):
的權限範圍、使用者、簽發者、受眾和到期時間檢查。測試也會檢查是否
沒有協定工作階段標頭，並確認沒有獨立的
GET 串流。
JWT 練習會使用明確提供的檔名，而不是連線狀態。
獨立 JWT 實驗是簽署權杖的練習，並非 MCP 伺服器。

模型用戶端測試會模擬服務供應商，同時執行真正的 MCP
伺服器。無須雲端憑證、部署或付費服務。
瀏覽器算繪、即時服務供應商呼叫、外部編輯器整合，以及
容器/／雲端部署則需要另外驗證。

## Inspector

請使用 Inspector 2.18.0 搭配 `--protocol-era modern`。如果套件登錄站對此版本回傳 404
，請建置
[官方發佈版本](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
，不要改用較舊的套件。SDK 測試並不是 Inspector 執行。

Inspector 會簡化其顯示的輸出。共用測試也會檢查
原始協定訊息中的欄位。

## 檢查你是否理解

模型用戶端測試通過，是否代表你的即時服務供應商已設定妥當？
不是。模型回應是模擬的；用戶端仍會呼叫真正的本機
MCP 伺服器。

## 摘要及下一步

專項測試會檢查個別範例。共用測試套件則會檢查用戶端和伺服器交換的
訊息。請返回
[測試及除錯](../../08-testing/README.md) ，規劃你自己的測試。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->