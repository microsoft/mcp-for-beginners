# Python 中的多輪往返輸入

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

學習如何傳回 `input_required`、保護狀態、取得使用者決定，並
以準確回顯的狀態重試。請閱讀
[課程的身分識別及重播界限](../../README.md#protect-continuation-state).

## 先備條件及設定

使用 Python 3.13.17。在此目錄中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

在 macOS/Linux 上，使用 `source .venv/bin/activate` 代替。
固定版本為 MCP SDK 2.3.0、Uvicorn 0.54.0 及 httpx2 2.17.0。
SDK 支援的最低版本為 2.0.0；此範例使用較新的儲存庫目標版本。

## 執行

```powershell
python -W error client.py
```

預期會看到 `input_required: original request has ended`。輸入 `brief` 時
出現提示時，然後預期會看到 `complete: brief note about MCP`。再使用 `decline`
或 `cancel`；預期不會有提示。用戶端不會自動提供同意。

使用 HTTP 時，請保持此伺服器運行：

```powershell
python -W error server.py --http
```

在另一個使用相同環境的終端機中：

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

互動方式相同。按 Ctrl+C 停止伺服器。

## 執行 URL 模式實驗

`url_server.py` 會提供 `demo_forecast`，用以在
自己的迴環頁面上收集虛構的 API 金鑰。 `url_client.py` 會顯示確切的 URL，並在
開啟瀏覽器前先詢問，絕不自行擷取該 URL，並會重試原始呼叫
以取得結果。請先閱讀
[課程逐步講解](../../README.md#ask-in-the-browser-without-exposing-credentials)
。

```powershell
python -W error url_client.py
```

輸入 `open`，以 `local-process`身分登入頁面，然後輸入例如
`demo-key-12345`的金鑰，再在終端機中按 Enter。預期會看到
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
輸入 `decline` 代替，以查看
`error: decline: the demo service isn't connected, so no forecast was fetched`.
加入 `--no-browser` 以列印 URL，而非開啟瀏覽器。

使用 HTTP 時，請保持 `python -W error url_server.py --http` 運行，然後執行：

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

以 `local-alice`身分登入頁面；這是此用戶端傳送的身分。

兩個用戶端都會拒絕不認識的 `resultType` ，而不會將其視為
已完成；請參閱
[採取行動前先檢查 resultType](../../README.md#check-resulttype-before-you-act).

## 驗證

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

預期五項通訊協定測試全部通過， `Ran 27 tests` 其中 `OK` 適用於 URL 模式
及 `resultType` 測試，以及 `preview_note` 工具。測試會啟動並停止
自己的伺服器，並在每個 HTTP 伺服器回應後才開始測試。
Inspector 用於檢查探索功能；SDK 用戶端測試則會測試完整的往返流程。
請參閱 [API 原始碼及證據](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->