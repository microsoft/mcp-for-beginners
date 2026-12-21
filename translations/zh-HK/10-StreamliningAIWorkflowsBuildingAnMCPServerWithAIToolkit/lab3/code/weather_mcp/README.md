# Weather MCP 伺服器

了解具型別的工具、資源及提示詞。
本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 CPython **3.13.17**, MCP SDK **2.3.0**, 可選的 debugpy **1.8.22**,
及可選的 Inspector **2.18.0**. 天氣資料是確定性的測試資料，
並非即時天氣預報；無需外部天氣帳戶。

這是 [實驗 3](../../README.md)的可執行配套。工具會執行
天氣查詢，資源會說明測試資料，而提示詞會提供
可重複使用的模型請求。

## 安裝及執行

在 PowerShell 中，從此目錄執行：

```powershell
python -m venv "$env:TEMP\mcp10-weather"
$python = "$env:TEMP\mcp10-weather\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

讓伺服器保持運行。其端點為 `http://127.0.0.1:3001/mcp`.
如要改用 stdio，請執行 `& $python .\src\__init__.py stdio` 並透過 MCP
用戶端連線；stdout 只用於傳送通訊協定訊息。完成後，按
Ctrl+C 停止 HTTP 伺服器。

如要使用 uv，請將 `UV_PROJECT_ENVIRONMENT` 設定為較短且專用的路徑，例如
`$env:TEMP\mcp10-weather-uv`。如要使用已提交的傳遞相依性解析結果，請執行
`uv sync --frozen --extra dev
--python 3.13.17`，然後 `uv run --frozen python src/__init__.py http`.
請參閱 [模組的設定及平台注意事項](../../../README.md#install-and-test-the-complete-module).

## 試用所有功能

請按照 [共用的 Inspector 設定](../../../inspector/README.md) 操作，而不要
安裝舊版 Inspector 2.0 相依套件組。它是可選項目，並非
伺服器的執行階段相依項目。

| 操作 | 輸入 | 預期結果 |
| --- | --- | --- |
| `server/discover` | 不需引數 | 包括 `2026-07-28` 及伺服器識別資料 |
| `tools/list` | 不需引數 | `get_weather` 以及輸入和輸出結構描述 |
| `tools/call` | `get_weather`，西雅圖 | `temperature_c: 21`, `condition: Sunny`，以及合成資料來源 |
| `resources/read` | `weather://guide` | 說明測試資料 |
| `prompts/get` | `weather_report`，西雅圖 | 合成資料注意事項 |

讀取前，請先列出資源和提示詞。位置為空時，會產生
工具結果，並附有 `isError: true`；找不到資源時，則會使用 JSON-RPC 錯誤
`-32602`。SDK 會提供必要的 `resultType`、識別中繼資料及
快取提示，無需自訂通訊協定序列化。

如要使用 Agent Builder，請手動新增本機 Streamable HTTP 端點，並
選取你可以使用的部署項目。此處不會提供 `.aitk` 設定或自動
連線。以雲端託管的代理程式無法存取你的 loopback 伺服器。

## 偵錯及測試

停止現有的監聽程序，在 VS Code 中選取此環境，然後啟動：

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

將 Python Debugger 附加至 `127.0.0.1:5678`，並在 `get_weather`,
中設定中斷點，然後另外連接 Inspector。此處沒有預先設定的複合啟動
設定檔。如要進行自動驗證，請安裝
[模組根目錄的測試環境](../../../README.md#install-and-test-the-complete-module),
然後從模組目錄執行：

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

測試會透過真正的 SDK 測試天氣工具、資源及提示詞。
視覺化偵錯及 Agent Builder 連線需要互動式檢查。

## 安全地設定 HTTP

設定 `PORT` 以便在啟動前選擇其他連接埠，並更新用戶端 URL。
伺服器只接受相應的 loopback Host/Origin
。伺服器沒有驗證機制：請勿透過通道公開，亦不要將其繫結至公開介面。
如需了解正式環境的授權、TLS、隔離及每位使用者的權限，請參閱
「 [部署邊界](../../../README.md#connect-and-deploy-safely).

## 」。

- 如果連接埠 3001 已被佔用，導致監聽程序無法啟動，請停止另一個
  伺服器，或設定 `PORT` 並更新用戶端 URL。
- 如果 Inspector 無法連線，請檢查伺服器是否正在運行，以及你是否
  已為 loopback URL 選取 HTTP，或為 Python 指令選取 stdio。
- 如果工具回報位置無效，請提供不多於
  120 個字元的非空字串。找不到資源屬於通訊協定錯誤，並非天氣資料。

返回 [實驗 3](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->