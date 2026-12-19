# Python 中的多輪往返輸入

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

學習如何傳回 `input_required`，保護狀態、取得使用者決策，並
在精確回顯狀態後重試。請閱讀
[課程的身分識別與重播界線](../../README.md#protect-continuation-state).

## 先決條件與設定

使用 Python 3.13.17。在此目錄中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

在 macOS/Linux 上，請使用 `source .venv/bin/activate` 取代。
固定版本為 MCP SDK 2.3.0、Uvicorn 0.54.0 和 httpx2 2.17.0。
SDK 支援的最低版本為 2.0.0；此範例使用較新的儲存庫目標版本。

## 執行

```powershell
python -W error client.py
```

預期會看到 `input_required: original request has ended`輸入 `brief` 時
輸入提示後，預期會看到 `complete: brief note about MCP`。使用 `decline`
或 `cancel`重複操作；預期不會有提示。用戶端不會自動提供同意。

對於 HTTP，請讓此伺服器保持執行：

```powershell
python -W error server.py --http
```

在另一個使用相同環境的終端機中：

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

互動方式相同。按 Ctrl+C 停止伺服器。

## 執行 URL 模式實驗

`url_server.py` 提供 `demo_forecast`，它會在
自己的 loopback 頁面上收集虛構的 API 金鑰。 `url_client.py` 會顯示確切 URL，並在
開啟瀏覽器前先詢問，絕不自行擷取該 URL，並會重試原始呼叫
以取得結果。請先閱讀
[課程逐步解說](../../README.md#ask-in-the-browser-without-exposing-credentials)
。

```powershell
python -W error url_client.py
```

輸入 `open`，使用 `local-process`身分登入頁面，輸入例如
`demo-key-12345`，然後在終端機按 Enter。預期會看到
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
輸入 `decline` 改為查看
`error: decline: the demo service isn't connected, so no forecast was fetched`.
加上 `--no-browser` 即可列印 URL，而不是開啟瀏覽器。

對於 HTTP，請保持 `python -W error url_server.py --http` 執行，然後執行：

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

以 `local-alice`身分登入頁面，這是此用戶端傳送的身分。

兩個用戶端都會拒絕一個 `resultType` ，即使它們不認得，也不會將其視為
已完成；請參閱
[採取動作前檢查 resultType](../../README.md#check-resulttype-before-you-act).

## 驗證

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

預期五個通訊協定測試皆通過， `Ran 27 tests` 其中 `OK` 適用於 URL 模式的
以及 `resultType` 測試，以及 `preview_note` 工具。測試會啟動並停止
各自的伺服器，並在開始前等待每個 HTTP 伺服器回應。
Inspector 會檢查探索功能；SDK 用戶端測試則會測試完整往返流程。
請參閱 [API 原始碼與佐證資料](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->