# Python 中的無狀態核心

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

學習探索、每次呼叫的中繼資料、明確控制代碼，以及跨副本
授權。執行 HTTP 模式前，請先閱讀 [課程與僅限本機的身分識別警告](../../README.md)
。

## 先決條件與設定

使用 Python 3.13.17。在此目錄中建立並啟用虛擬環境，
然後安裝指定的精確版本：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

在 macOS 上/Linux 上，請改用 `source .venv/bin/activate` 來啟用。
固定版本為 MCP SDK 2.3.0、Uvicorn 0.54.0 和 httpx2 2.17.0。
SDK 支援的最低版本為 2.0.0；此儲存庫的目標版本為 2.3.0。

## 執行

```powershell
python -W error client.py
```

預期會探索到 `2026-07-28`，並拒絕刻意設定的不支援
版本 (`-32022`), `Cache hints: ttlMs=0, cacheScope=private`，以及
`Documents: guide`。兩次 STDIO 呼叫都會回報副本 `stdio`.

若要使用 HTTP，請讓此伺服器持續執行：

```powershell
python -W error server.py --http
```

在另一個使用相同環境的終端機中：

```powershell
python -W error client.py --url http://127.0.0.1:8017/mcp
```

預期建立和續接時會使用不同副本，另外還有 `Documents: guide`.
使用 Ctrl+C 停止伺服器。

閘道會立即轉送回應區塊，包括訂閱
確認訊息。只有 `subscriptions/listen` 沒有讀取逾時；一般
呼叫仍保留五秒的上游逾時。下游串流結束時，它會關閉上游回應。請參閱
課程 3.19 [課程 3.19](../../../19-subscriptions/README.md)
以了解變更事件和重新監聽；本組範例的目錄不會變更。
明確指定的伺服器版本會提供建議的回應身分
中繼資料。該身分絕不會取代教學用憑證。

## 驗證

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket python server.py
```

預期會有五個測試通過，並列出兩個工具。測試會啟動並停止各自的
伺服器。API 來源與證據限制請見 [課程](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->