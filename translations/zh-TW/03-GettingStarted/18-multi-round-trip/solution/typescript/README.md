# TypeScript 中的多輪往返輸入

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

學習型別化的徵詢輔助函式、簽署狀態、明確的使用者輸入，以及使用新 ID
重試。請閱讀 [身分與重播界線](../../README.md#protect-continuation-state).

## 先決條件與設定

標準程式庫測試執行器請使用 Node.js 26.14.0 和 Python 3.13.17。
在此目錄中：

```powershell
npm ci
npm run build
```

模組化用戶端/伺服器/核心套件固定為 2.4.0，Node 配接器則固定為
2.1.2，Zod 固定為 4.6.7，TypeScript 固定為 6.0.3。模組化 SDK 的最低支援版本
為 2.0.0；此範例使用較新的儲存庫目標版本。

此 `cross-spawn` 覆寫設定會固定使用上游 7.1.1 版的發布 commit
`f408280b07671b1c24d22c7282259016da80403a`，遵循儲存庫慣例
來處理修補過的 Windows 程序啟動相依套件。npm 會驗證
lockfile 的封存檔完整性；不需要略過 TLS 驗證。

## 執行

```powershell
npm run client
```

預期 `input_required: original request has ended`。輸入 `brief` ，當系統提示
時。此 `complete:` content 陣列包含 `brief note about MCP`.
改用 `decline` 或 `cancel`；預期會得到不含註記的錯誤結果。

對於 HTTP，請讓此伺服器保持執行：

```powershell
npm start -- --http
```

在另一個終端機中：

```powershell
npm run client -- --url http://127.0.0.1:8018/mcp
```

互動方式相同。使用 Ctrl+C 停止伺服器。

## 驗證

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
```

預期會有五個通過的測試，以及 `preview_note` 工具。測試會啟動並停止
各自的伺服器。Inspector 會檢查探索功能；SDK 用戶端測試會驗證
完整的往返流程。請參閱 [API 原始碼與佐證](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->