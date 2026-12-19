# Python 中的閘道政策

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

在 loopback 上執行政策閘道、MCP 伺服器和 provider stub，接著
觀察主機用戶端如何鏡像標頭、提升 scope 權限、傳遞追蹤資訊，並安全地重試
遺失的寫入。請先閱讀 [課程概覽](../../README.md) 。

## 先決條件與設定

使用 Python 3.13.17。在此目錄中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

在 macOS/Linux 上，使用 `source .venv/bin/activate` 啟用。
唯一固定的版本是 MCP SDK 2.3.0。此實驗也會匯入 `mcp-types`, `httpx2`,
`uvicorn`, `starlette`, `pydantic`, `pyjwt`和 `opentelemetry-api`，這兩個套件
會由該 SDK 版本安裝。

## 執行

```powershell
python -W error client.py
```

用戶端會啟動 provider、MCP 伺服器和閘道，並使用可用的
loopback 埠，執行一次操作示範，並輸出五行 JSON。請將它們與
預期輸出 [進行比較。](../../README.md#run-the-lab).

若要讓整個堆疊持續執行，以便自行傳送要求，請執行
`python gateway.py --port 8765`。它會印出閘道 URL 和實驗用的簽發者，
並持續執行，直到你按下 Ctrl+C。在此目錄中開啟另一個終端機，為該閘道簽發
實驗用權杖：

```powershell
python -c "import tokens; print(tokens.mint('alice', ['forecast:read'], audience='http://127.0.0.1:8765/mcp'))"
```

將它以 `Authorization: Bearer <token>` 形式傳送，並附上
課程所述的路由標頭。閘道會拒絕任何帶有 `Origin` 標頭的要求，
因此請使用非瀏覽器用戶端，例如 `curl`.

## 檔案

| 檔案 | 內容 |
| --- | --- |
| `gateway.py` | 政策閘道、 `running_stack()` 輔助工具，以及丟棄回應的故障。 |
| `server.py` | `MCPServer` 和 `get_forecast` 以及 `book_slot`、具冪等性的 `BookingStore`，以及 `ProviderStub`. |
| `client.py` | `HostClient`：標頭鏡像、有界的權限提升、追蹤脈絡和安全重試。 |
| `tokens.py` | 實驗用簽發者：HS256 權杖、scope 階層、同意，以及與 `iss`. |
| `tracing.py` | W3C `traceparent` 解析、baggage 篩選，以及記憶體內的 span 記錄。 |
| `test_gateway.py` | 依準則分組的 44 個測試。 |

## 驗證

```powershell
python -W error -m unittest -v test_gateway
```

預期 44 個測試全部通過。測試離線執行，且只會繫結至 `127.0.0.1` 上的
臨時埠。 `python -m pytest -q` 會執行相同的測試。

| 測試類別 | 準則 |
| --- | --- |
| `RoutingHeaderTests` | `Mcp-Method`, `Mcp-Name`和通訊協定版本與本文相符； `tools/list` 不含 `Mcp-Name` 就會通過。 |
| `McpParamTests` | 有效的 `Region` 註記、無效註記，以及標頭/本文不相符。 |
| `AuthorizationTests` | 簽發者、受眾、到期時間和簽章驗證失敗 (401) 與 scope 驗證失敗分開處理 (403)；標頭永遠不具授權效力。 |
| `StepUpTests` | 挑戰、同意、scope 聯集、一次重試、拒絕、有界重試，以及 RFC 9207 `iss`. |
| `TraceTests` | 透過 provider 傳遞相同的追蹤 ID 和父項連結，並保留 `tracestate`，丟棄敏感的 baggage。 |
| `DroppedResponseTests` | 使用相同作業鍵的新要求只會建立一筆預約。 |
| `DemoTests` | `client.py` 會印出課程文件中記錄的輸出。 |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->