# Python 中的 Gateway policy

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

在 loopback 上執行 policy gateway、MCP 伺服器和 provider stub，接著
觀察 host 用戶端如何鏡像標頭、提升權限範圍、傳遞追蹤資訊，並安全地重試
遺失的寫入操作。請先閱讀 [課程概覽](../../README.md) 。

## 先決條件與設定

使用 Python 3.13.17。在此目錄中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

在 macOS/Linux 上，請使用 `source .venv/bin/activate` 取代。
唯一固定版本的是 MCP SDK 2.3.0。此實驗也會匯入 `mcp-types`, `httpx2`,
`uvicorn`, `starlette`, `pydantic`, `pyjwt`，以及 `opentelemetry-api`，這些套件
由該 SDK 版本安裝。

## 執行

```powershell
python -W error client.py
```

用戶端會在可用的 loopback 連接埠上啟動 provider、MCP 伺服器和 gateway，
執行一次操作流程，並輸出五行 JSON。請將它們與
進行比較 [預期輸出](../../README.md#run-the-lab).

若要讓堆疊持續執行，以便自行傳送請求，請執行
`python gateway.py --port 8765`。它會輸出 gateway URL 和實驗用 issuer，
並持續執行，直到你按下 Ctrl+C。在此目錄的另一個終端機中，為該 gateway 簽發一個
實驗用 token：

```powershell
python -c "import tokens; print(tokens.mint('alice', ['forecast:read'], audience='http://127.0.0.1:8765/mcp'))"
```

將它作為 `Authorization: Bearer <token>` 傳送，並附上課程中
說明的路由標頭。gateway 會拒絕任何帶有 `Origin` 標頭的請求，
因此請使用非瀏覽器用戶端，例如 `curl`.

## 檔案

| 檔案 | 內容 |
| --- | --- |
| `gateway.py` | Policy gateway、 `running_stack()` 輔助程式和遺失回應故障。 |
| `server.py` | `MCPServer` 含有 `get_forecast` 和 `book_slot`，冪等 `BookingStore`，以及 `ProviderStub`. |
| `client.py` | `HostClient`：標頭鏡像、有限度的權限提升、追蹤內容和安全重試。 |
| `tokens.py` | 實驗用 issuer：HS256 token、scope 階層、同意，以及與 `iss`. |
| `tracing.py` | W3C `traceparent` 剖析、baggage 篩選和記憶體內的 span 記錄。 |
| `test_gateway.py` | 依準則分組的 44 項測試。 |

## 驗證

```powershell
python -W error -m unittest -v test_gateway
```

預期 44 項測試全部通過。這些測試不需連線，且只會繫結至 `127.0.0.1` 上的
暫時連接埠。 `python -m pytest -q` 會執行相同的測試。

| 測試類別 | 準則 |
| --- | --- |
| `RoutingHeaderTests` | `Mcp-Method`, `Mcp-Name`、且協定版本與本文相符； `tools/list` 不含 `Mcp-Name` 通過。 |
| `McpParamTests` | 有效的 `Region` 註記、無效註記，以及標頭/本文不相符。 |
| `AuthorizationTests` | Issuer、audience、到期時間和簽章失敗 (401) 會與 scope 失敗分開處理 (403)；標頭永遠不會授權。 |
| `StepUpTests` | 挑戰、同意、scope 聯集、一次重試、拒絕、有限次重試，以及 RFC 9207 `iss`. |
| `TraceTests` | 相同的 trace ID 和 parent link 會一路傳遞至 provider，並保留 `tracestate`、移除敏感的 baggage。 |
| `DroppedResponseTests` | 以相同的操作鍵發出新請求，只會建立一筆預約。 |
| `DemoTests` | `client.py` 會輸出課程中記載的結果。 |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->