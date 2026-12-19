# TypeScript 中的無狀態核心

本課程以 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

了解現代協商、逐次呼叫中繼資料、明確控制代碼及輪循
路由。執行 HTTP 模式前，請先閱讀 [課程及僅限本機的身分警告](../../README.md)
。

## 先決條件及設定

標準程式庫測試執行器使用 Node.js 26.14.0 和 Python 3.13.17。
在此目錄中：

```powershell
npm ci
npm run build
```

模組化用戶端/伺服器/核心套件固定為 2.4.0，Node adapter 固定為
2.1.2，Zod 固定為 4.6.7，而 TypeScript 固定為 6.0.3。模組化 SDK 的最低支援版本
為 2.0.0；此範例使用較新的儲存庫目標版本。

此 `cross-spawn` override 會將上游 7.1.1 發行版的 commit 固定為指定版本
`f408280b07671b1c24d22c7282259016da80403a`，遵循儲存庫的慣例
，以套用經修補的 Windows 程序啟動相依項。npm 會驗證
lockfile 的封存檔完整性；無需繞過 TLS。

## 執行

```powershell
npm run client
```

用戶端會使用僅限現代版本的自動協商，探測真正的 STDIO 伺服器。
預期會看到探索結果、兩個工具名稱，以及包含 `guide`.

如要使用 HTTP，請讓此伺服器保持執行：

```powershell
npm start -- --http
```

在另一個終端機中：

```powershell
npm run client -- --url http://127.0.0.1:8017/mcp
```

預期會看到 `guide` 出現在結果中。測試會驗證回傳的副本與建立時的副本不同。
使用 Ctrl+C 停止伺服器。

## 驗證

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket node build\server.js
```

預期會有五項測試通過，來自 `test_protocol.py`，接着來自
共用 `test_transcript.py`的一項測試通過，並列出兩個工具。測試會自行啟動及停止
伺服器。API 來源及證據限制詳見 [課程](../../README.md#inspector-and-source-provenance).

## 為何伺服器要包裝 STDIO 傳輸層

規範指出，伺服器 <strong>必須</strong> 以其
未實作的協定版本所對應的錯誤回應， `UnsupportedProtocolVersionError` (`-32022`)而且
會獨立接受或拒絕每項請求
([協定版本協商](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).
SDK 2.4.0 的 `serveStdio` 只會在連線開啟時檢查版本。
第一個現代版本的請求之後，它便會略過檢查，直接轉送後續請求。

`server.ts` 因此會將一個小型 `VersionCheckedStdio` 傳輸層傳遞至
`serveStdio`。它會回傳 `-32022` 給任何聲稱使用不支援版本的請求，並轉送其餘所有請求。共用逐字稿中的
步驟若沒有它便會失敗。HTTP 處理常式已會檢查每項
`unsupported-version` 請求，因此無需包裝層。
TypeScript 遷移指南
[TypeScript 遷移卡](../../../20-migrate-legacy-peer/cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
載有詳細資料。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->