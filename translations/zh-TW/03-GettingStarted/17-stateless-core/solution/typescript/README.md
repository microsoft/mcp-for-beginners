# TypeScript 中的無狀態核心

本課程以 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

了解現代協商、每次呼叫的中繼資料、明確控制代碼與輪詢
路由。請先閱讀 [課程與僅限本機的身分識別警告](../../README.md)
再執行 HTTP 模式。

## 先決條件與設定

標準函式庫測試執行器使用 Node.js 26.14.0 和 Python 3.13.17。
在此目錄中：

```powershell
npm ci
npm run build
```

模組化用戶端/伺服器/核心套件固定為 2.4.0，Node 配接器固定為
2.1.2、Zod 固定為 4.6.7，而 TypeScript 固定為 6.0.3。模組化 SDK 的最低支援版本
為 2.0.0；此範例使用較新的儲存庫目標版本。

此 `cross-spawn` 覆寫會固定使用上游 7.1.1 發行版的提交
`f408280b07671b1c24d22c7282259016da80403a`，遵循儲存庫慣例
來處理修補過的 Windows 程序啟動相依套件。npm 會驗證
鎖定檔的封存完整性；不需要略過 TLS 驗證。

## 執行

```powershell
npm run client
```

用戶端會以現代限定的自動協商方式，探測真正的 STDIO 伺服器。
預期會看到探索結果、兩個工具名稱，以及包含 `guide`.

使用 HTTP 時，請讓此伺服器保持執行：

```powershell
npm start -- --http
```

在另一個終端機中：

```powershell
npm run client -- --url http://127.0.0.1:8017/mcp
```

預期結果中會包含 `guide` 結果中的副本與建立時的副本不同。測試會驗證這一點。
按 Ctrl+C 停止伺服器。

## 驗證

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket node build\server.js
```

預期 `test_protocol.py`會有五個測試通過，接著
共用 `test_transcript.py`會有一個測試通過，並列出兩個工具。測試會啟動並停止
各自的伺服器。API 來源與證據限制詳見 [課程](../../README.md#inspector-and-source-provenance).

## 為什麼伺服器要包裝 STDIO 傳輸

規範指出，伺服器 **MUST** 必須回應協定版本
未實作的請求，並回覆 `UnsupportedProtocolVersionError` (`-32022`)，而且
會個別接受或拒絕每個請求
([協定版本協商](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).
SDK 2.4.0 的 `serveStdio` 只會在連線開啟時檢查版本。
第一個現代請求之後，它會不經檢查地傳遞後續請求。

`server.ts` 因此會傳遞一個小型 `VersionCheckedStdio` 傳輸包裝器給
`serveStdio`。它會對 `-32022` 任何宣稱使用不支援
版本的請求傳回結果，並轉送其他所有請求。沒有它，共用逐字稿中的
`unsupported-version` 步驟就會失敗。HTTP 處理常式已會檢查每個
請求，因此不需要包裝器。
[TypeScript 遷移卡](../../../20-migrate-legacy-peer/cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
中有詳細說明。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->