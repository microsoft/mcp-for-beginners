# Python 中的閘道政策

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

在 loopback 上執行政策閘道、MCP 伺服器及 provider stub，然後
觀察 host 用戶端如何鏡像標頭、提升 scope 權限、攜帶 trace，並安全地重試
遺失的寫入。請先閱讀 [課程概覽](../../README.md) 。

## 先決條件及設定

使用 Python 3.13.17。在此目錄中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS/Linux 上，請使用 `source .venv/bin/activate` 代替。
唯一固定版本是 MCP SDK 2.3.0。實驗亦會匯入 `mcp-types`, `httpx2`,
`uvicorn`, `starlette`, `pydantic`, `pyjwt`和 `opentelemetry-api`，而
該 SDK 版本會安裝這些套件。

## 執行

```powershell
python -W error client.py
```

用戶端會在可用的 loopback 埠上啟動 provider、MCP 伺服器及閘道，
執行一次操作示範，並輸出五行 JSON。請將它們與
比較 [預期輸出](../../README.md#run-the-lab).

如要讓整個堆疊持續執行，以便你傳送自己的請求，請執行
`python gateway.py --port 8765`。它會輸出閘道 URL 及實驗室 issuer，
並持續執行，直至你按 Ctrl+C。在此目錄中的另一個終端機，為該閘道
簽發實驗室 token：

```powershell
python -c "import tokens; print(tokens.mint('alice', ['forecast:read'], audience='http://127.0.0.1:8765/mcp'))"
```

將它作為 `Authorization: Bearer <token>` 傳送，並附上課程所述的路由標頭。
閘道會拒絕任何帶有 `Origin` 標頭的請求，
因此請使用非瀏覽器用戶端，例如 `curl`.

## 檔案

| 檔案 | 內容 |
| --- | --- |
| `gateway.py` | 政策閘道、 `running_stack()` 輔助程式，以及丟棄回應故障。 |
| `server.py` | `MCPServer` 與 `get_forecast` 及 `book_slot`、冪等的 `BookingStore`，以及 `ProviderStub`. |
| `client.py` | `HostClient`：標頭鏡像、有界提升權限、trace context 及安全重試。 |
| `tokens.py` | 實驗室 issuer：HS256 token、scope 階層、同意，以及與 `iss`. |
| `tracing.py` | W3C `traceparent` 解析、baggage 篩選及記憶體內 span 記錄。 |
| `test_gateway.py` | 按準則分組的 44 項測試。 |

## 驗證

```powershell
python -W error -m unittest -v test_gateway
```

預期 44 項測試全部通過。它們無需連線，且只會綁定至 `127.0.0.1` 上的
臨時埠。 `python -m pytest -q` 會執行相同測試。

| 測試類別 | 準則 |
| --- | --- |
| `RoutingHeaderTests` | `Mcp-Method`, `Mcp-Name`，而協定版本與本文相符； `tools/list` 不含 `Mcp-Name` 即可通過。 |
| `McpParamTests` | 有效的 `Region` 註解、無效註解及標頭/本文不匹配。 |
| `AuthorizationTests` | Issuer、audience、到期時間及簽章失敗 (401) 與 scope 失敗分開處理 (403)；標頭永遠不會授權。 |
| `StepUpTests` | 挑戰、同意、scope 聯集、一次重試、拒絕、有界重試及 RFC 9207 `iss`. |
| `TraceTests` | 經 provider 傳遞的相同 trace ID 及 parent links，並保留 `tracestate`，丟棄敏感 baggage。 |
| `DroppedResponseTests` | 使用相同 operation key 的新請求 ID 只會建立一項預訂。 |
| `DemoTests` | `client.py` 會輸出課程中記錄的輸出。 |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->