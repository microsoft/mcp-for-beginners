# TypeScript 中的多輪往返輸入

本課程針對 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

了解具型別的引導輸入輔助函式、簽署狀態、明確的使用者輸入，以及使用新 ID
重試。閱讀 [身份識別與重播界線](../../README.md#protect-continuation-state).

## 先決條件與設定

使用 Node.js 26.14.0 和 Python 3.13.17 執行標準程式庫測試執行程式。
在此目錄中：

```powershell
npm ci
npm run build
```

模組化用戶端/伺服器/核心套件固定為 2.4.0，Node 配接器固定為
2.1.2、Zod 固定為 4.6.7，而 TypeScript 固定為 6.0.3。模組化 SDK 的最低支援版本
為 2.0.0；此範例採用較新的儲存庫目標版本。

這個 `cross-spawn` override 固定使用上游 7.1.1 發佈版本的提交
`f408280b07671b1c24d22c7282259016da80403a`，依照儲存庫慣例
處理經修補的 Windows 程序啟動相依項目。npm 會驗證
lockfile 的封存完整性；無需略過 TLS 驗證。

## 執行

```powershell
npm run client
```

預期 `input_required: original request has ended`。在 `brief` 時
提示時。該 `complete:` 內容陣列包含 `brief note about MCP`.
改用 `decline` 或 `cancel`重試；預期會收到沒有備註的錯誤結果。

使用 HTTP 時，請讓此伺服器保持執行：

```powershell
npm start -- --http
```

在另一個終端機中：

```powershell
npm run client -- --url http://127.0.0.1:8018/mcp
```

互動方式相同。按 Ctrl+C 停止伺服器。

## 驗證

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
```

預期五項測試全部通過，並且有 `preview_note` 工具。測試會啟動及停止
各自的伺服器。Inspector 會檢查探索功能；SDK 用戶端測試則會驗證
整個往返流程。請參閱 [API 原始碼與佐證資料](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->