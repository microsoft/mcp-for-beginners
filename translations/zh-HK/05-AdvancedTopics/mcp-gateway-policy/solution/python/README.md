# 以 Python 編寫的閘道政策

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

執行政策閘道、MCP 伺服器及供應商 stub，全部使用 loopback，然後
觀察主機用戶端如何鏡像標頭、逐步提升 scope、傳遞追蹤資料，並安全地重試
遺失的寫入操作。請先閱讀 [課程概覽](../../README.md) 。

## 先決條件及設定

使用 Python 3.13.17。在此目錄中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

在 macOS/Linux 上，使用 `source .venv/bin/activate` 啟用。
唯一固定的套件版本是 MCP SDK 2.3.0。實驗亦會匯入 `mcp-types`, `httpx2`,
`uvicorn`, `starlette`, `pydantic`, `pyjwt`及 `opentelemetry-api`，這些套件由
該 SDK 版本安裝。

## 執行

```powershell
python -W error client.py
```

用戶端會在可用的 loopback 連接埠上啟動供應商、MCP 伺服器及閘道，
執行一次操作示範，並輸出五行 JSON。請將它們與
預期輸出 [比較。](../../README.md#run-the-lab).

若要讓整個堆疊持續執行，以便傳送自己的請求，請執行
`python gateway.py --port 8765`。它會輸出閘道 URL 及實驗用的簽發者，
並持續執行，直到你按下 Ctrl+C。在此目錄的另一個終端機中，為該閘道簽發
實驗用 token：

```powershell
python -c "import tokens; print(tokens.mint('alice', ['forecast:read'], audience='http://127.0.0.1:8765/mcp'))"
```

將它以 `Authorization: Bearer <token>` 傳送，並附上課程
所述的路由標頭。閘道會拒絕任何帶有 `Origin` 標頭的請求，
因此請使用非瀏覽器用戶端，例如 `curl`.

## 檔案

| 檔案 | 內容 |
| --- | --- |
| `gateway.py` | 政策閘道、 `running_stack()` 輔助程式及丟棄回應的故障。 |
| `server.py` | `MCPServer` 及 `get_forecast` 以及 `book_slot`冪等的 `BookingStore`和 `ProviderStub`. |
| `client.py` | `HostClient`：標頭鏡像、有限度的逐步提升、追蹤脈絡及安全重試。 |
| `tokens.py` | 實驗用簽發者：HS256 token、scope 階層、同意，以及使用 `iss`. |
| `tracing.py` | W3C `traceparent` 剖析、baggage 篩選及記憶體內的 span 記錄。 |
| `test_gateway.py` | 按準則分組的 44 項測試。 |

## 驗證

```powershell
python -W error -m unittest -v test_gateway
```

預期有 44 項測試通過。這些測試可離線執行，且只會繫結至 `127.0.0.1` 上的
臨時連接埠。 `python -m pytest -q` 會執行相同的測試。

| 測試類別 | 準則 |
| --- | --- |
| `RoutingHeaderTests` | `Mcp-Method`, `Mcp-Name`、協定版本與本文相符； `tools/list` 在沒有 `Mcp-Name` 的情況下通過。 |
| `McpParamTests` | 有效的 `Region` 註解、無效註解，以及標頭/本文不相符。 |
| `AuthorizationTests` | 簽發者、受眾、到期時間及簽署失敗 (401) 與 scope 失敗分開處理 (403)；標頭絕不會授權。 |
| `StepUpTests` | Challenge、同意、scope 聯集、重試一次、拒絕、有限次重試，以及 RFC 9207 `iss`. |
| `TraceTests` | 供應商各處的追蹤 ID 及 parent links 相同，並保留 `tracestate`，敏感的 baggage 則會丟棄。 |
| `DroppedResponseTests` | 使用相同操作鍵的新請求只會建立一項預訂。 |
| `DemoTests` | `client.py` 會輸出課程中記錄的結果。 |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->