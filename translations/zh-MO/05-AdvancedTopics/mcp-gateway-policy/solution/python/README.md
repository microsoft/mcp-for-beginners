# Python 中的閘道政策

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

在 loopback 上運行政策閘道、MCP 伺服器及提供者 stub，然後
觀察主機用戶端如何鏡像標頭、提升權限範圍、傳遞追蹤資料，並安全地重試
已遺失的寫入操作。請先閱讀 [課程概覽](../../README.md) 。

## 先決條件及設定

使用 Python 3.13.17。在此目錄中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

在 macOS 上/在 Linux 上，請使用 `source .venv/bin/activate` 代替。
唯一固定的版本是 MCP SDK 2.3.0。實驗亦會匯入 `mcp-types`, `httpx2`,
`uvicorn`, `starlette`, `pydantic`, `pyjwt`，以及 `opentelemetry-api`，而
這些套件會由該 SDK 版本安裝。

## 執行

```powershell
python -W error client.py
```

用戶端會在可用的 loopback 埠上啟動提供者、MCP 伺服器及閘道
執行一次操作示範，並輸出五行 JSON。請將它們與
對照 [預期輸出](../../README.md#run-the-lab).

若要讓整個堆疊持續運行，以便自行傳送請求，請執行
`python gateway.py --port 8765`。它會列印閘道 URL 及實驗室簽發者，
並持續運行，直至你按下 Ctrl+C。在此目錄中的另一個終端機，為該閘道簽發一個
實驗室權杖：

```powershell
python -c "import tokens; print(tokens.mint('alice', ['forecast:read'], audience='http://127.0.0.1:8765/mcp'))"
```

將它作為 `Authorization: Bearer <token>` 並使用課程所述的路由標頭。
所述的方式傳送。閘道會拒絕任何帶有 `Origin` 標頭的請求，
因此請使用非瀏覽器用戶端，例如 `curl`.

## 檔案

| 檔案 | 內容 |
| --- | --- |
| `gateway.py` | 政策閘道、 `running_stack()` 輔助工具，以及故意丟棄回應的故障情境。 |
| `server.py` | `MCPServer` 以及 `get_forecast` 和 `book_slot`、具冪等性的 `BookingStore`，以及 `ProviderStub`. |
| `client.py` | `HostClient`：標頭鏡像、有界的權限提升、追蹤上下文及安全重試。 |
| `tokens.py` | 實驗室簽發者：HS256 權杖、權限範圍層級、同意，以及與 `iss`. |
| `tracing.py` | W3C `traceparent` 解析、baggage 篩選，以及記憶體內的 span 記錄。 |
| `test_gateway.py` | 按準則分類的 44 項測試。 |

## 驗證

```powershell
python -W error -m unittest -v test_gateway
```

預期 44 項測試全部通過。測試在離線環境下運行，且只會綁定至 `127.0.0.1` 上的
臨時埠。 `python -m pytest -q` 會執行相同的測試。

| 測試類別 | 準則 |
| --- | --- |
| `RoutingHeaderTests` | `Mcp-Method`, `Mcp-Name`，以及協定版本與本文相符； `tools/list` 不使用 `Mcp-Name` 亦會通過。 |
| `McpParamTests` | 有效的 `Region` 註解、無效註解，以及標頭/本文不符。 |
| `AuthorizationTests` | 簽發者、受眾、到期時間及簽章驗證失敗 (401) 與權限範圍驗證失敗分開處理 (403)；標頭絕不會授權。 |
| `StepUpTests` | 挑戰、同意、權限範圍聯集、一次重試、拒絕、有界重試，以及 RFC 9207 `iss`. |
| `TraceTests` | 透過提供者傳遞相同的追蹤 ID 及父連結，並保留 `tracestate`，同時丟棄敏感的 baggage 資料。 |
| `DroppedResponseTests` | 使用相同操作鍵的新請求 ID 只會建立一筆預訂。 |
| `DemoTests` | `client.py` 會列印課程中記載的輸出。 |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->