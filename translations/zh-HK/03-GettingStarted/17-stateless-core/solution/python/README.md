# Python 中的無狀態核心

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

學習探索、每次呼叫中繼資料、明確控制代碼，以及跨副本
授權。執行 HTTP 模式前，請閱讀 [課程及僅限本機的身分警告](../../README.md)
。

## 先決條件及設定

使用 Python 3.13.17。在此目錄中建立並啟用虛擬環境，
然後安裝指定版本：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

在 macOS 上/在 Linux 上，使用 `source .venv/bin/activate` 啟用。
指定版本為 MCP SDK 2.3.0、Uvicorn 0.54.0 及 httpx2 2.17.0。
SDK 支援版本下限為 2.0.0；此儲存庫指定使用 2.3.0。

## 執行

```powershell
python -W error client.py
```

預期會探索到 `2026-07-28`，並拒絕刻意提供的不支援
版本 (`-32022`), `Cache hints: ttlMs=0, cacheScope=private`，以及
`Documents: guide`。兩個 STDIO 呼叫都會回報副本 `stdio`.

使用 HTTP 時，請讓此伺服器保持執行：

```powershell
python -W error server.py --http
```

在另一個使用相同環境的終端機中：

```powershell
python -W error client.py --url http://127.0.0.1:8017/mcp
```

預期建立和續傳時會使用不同副本，另外 `Documents: guide`.
使用 Ctrl+C 停止伺服器。

閘道會即時轉送回應區塊，包括訂閱
確認。只有 `subscriptions/listen` 沒有讀取逾時；一般
呼叫仍保留五秒的上游逾時。當下游串流結束時，它會關閉上游回應。詳情請參閱
，了解變更事件及重新監聽；此示例的目錄不會變更。 [課程 3.19](../../../19-subscriptions/README.md)
，了解變更事件及重新監聽；此示例的目錄不會變更。
明確指定的伺服器版本會提供建議的回應身分
中繼資料。該身分絕不會取代教學用憑證。

## 驗證

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket python server.py
```

預期五項測試全部通過，並列出兩個工具。測試會啟動及停止各自的
伺服器。API 來源及證據限制請參閱 [課程](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->