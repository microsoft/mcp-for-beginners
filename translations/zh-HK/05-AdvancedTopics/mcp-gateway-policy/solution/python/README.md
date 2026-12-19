# Python 中的閘道政策

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

在 loopback 上執行政策閘道、MCP 伺服器和 provider stub，然後
觀察 host 用戶端如何鏡像標頭、提升權限範圍、傳遞追蹤資料，並在
寫入遺失時安全地重試。先閱讀 [課程概覽](../../README.md) 。

## 先決條件和設定

使用 Python 3.13.17。在此目錄中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

在 macOS/Linux 上，請使用 `source .venv/bin/activate` 啟用。
唯一固定版本的是 MCP SDK 2.3.0。實驗亦會匯入 `mcp-types`, `httpx2`,
`uvicorn`, `starlette`, `pydantic`, `pyjwt`和 `opentelemetry-api`，而
則由該 SDK 版本安裝。

## 執行

```powershell
python -W error client.py
```

用戶端會在可用的 loopback 連接埠上啟動 provider、MCP 伺服器和閘道，
執行一次操作示範，並輸出五行 JSON。請將它們與
比較 [預期輸出](../../README.md#run-the-lab).

若要讓整個堆疊持續執行，以便自行傳送請求，請執行
`python gateway.py --port 8765`。它會輸出閘道 URL 和實驗室簽發者，
並持續執行，直到你按下 Ctrl+C。在此目錄的另一個終端機中，為該閘道簽發
實驗室權杖：

```powershell
python -c "import tokens; print(tokens.mint('alice', ['forecast:read'], audience='http://127.0.0.1:8765/mcp'))"
```

將它作為 `Authorization: Bearer <token>` 傳送，並附上課程中
說明的路由標頭。閘道會拒絕任何帶有 `Origin` 標頭的請求，
因此請使用非瀏覽器用戶端，例如 `curl`.

## 檔案

| 檔案 | 內容 |
| --- | --- |
| `gateway.py` | 政策閘道、 `running_stack()` 輔助程式，以及已丟棄回應的故障。 |
| `server.py` | `MCPServer` 包括 `get_forecast` 和 `book_slot`、冪等 `BookingStore`，以及 `ProviderStub`. |
| `client.py` | `HostClient`：標頭鏡像、有界權限提升、追蹤內容，以及安全重試。 |
| `tokens.py` | 實驗室簽發者：HS256 權杖、權限範圍階層、同意，以及與 `iss`. |
| `tracing.py` | W3C `traceparent` 剖析、baggage 篩選，以及記憶體內的 span 記錄。 |
| `test_gateway.py` | 按準則分組的 44 項測試。 |

## 驗證

```powershell
python -W error -m unittest -v test_gateway
```

預期 44 項測試全部通過。測試不需連線，而且只會綁定至 `127.0.0.1` 上的
臨時連接埠。 `python -m pytest -q` 會執行相同的測試。

| 測試類別 | 準則 |
| --- | --- |
| `RoutingHeaderTests` | `Mcp-Method`, `Mcp-Name`和協定版本均與內文相符； `tools/list` 不含 `Mcp-Name` 亦會通過。 |
| `McpParamTests` | 有效的 `Region` 註解、無效註解，以及標頭/內文不相符。 |
| `AuthorizationTests` | 簽發者、受眾、有效期和簽章錯誤 (401) 與權限範圍錯誤分開處理 (403)；標頭絕不會授予權限。 |
| `StepUpTests` | 挑戰、同意、權限範圍聯集、一次重試、拒絕、有界重試，以及 RFC 9207 `iss`. |
| `TraceTests` | 經 provider 傳遞時，追蹤 ID 和父項連結保持不變； `tracestate`已丟棄敏感 baggage。 |
| `DroppedResponseTests` | 使用相同操作索引鍵的新請求只會建立一筆預約。 |
| `DemoTests` | `client.py` 會輸出課程中記錄的結果。 |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->