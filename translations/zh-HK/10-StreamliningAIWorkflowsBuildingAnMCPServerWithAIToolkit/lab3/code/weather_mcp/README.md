# 天氣 MCP 伺服器

了解具型別的工具、資源及提示。
本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 CPython **3.13.17**, MCP SDK **2.3.0**, 選用的 debugpy **1.8.22**,
及選用的 Inspector **2.18.0**. 天氣資料是確定性的測試資料，
並非即時預報；毋須外部天氣帳戶。

這是可執行的配套內容，對應 [實驗 3](../../README.md)。工具會執行
天氣查詢，資源會說明測試資料，而提示會提供一個
可重複使用的模型請求。

## 安裝及執行

在 PowerShell 中從此目錄執行：

```powershell
python -m venv "$env:TEMP\mcp10-weather"
$python = "$env:TEMP\mcp10-weather\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

保持伺服器執行。其端點為 `http://127.0.0.1:3001/mcp`.
如要改用 stdio，請執行 `& $python .\src\__init__.py stdio` 透過 MCP
用戶端；stdout 專用於協定訊息。完成後按
Ctrl+C 停止 HTTP 伺服器。

如使用 uv，請將 `UV_PROJECT_ENVIRONMENT` 設為簡短且專用的路徑，例如
`$env:TEMP\mcp10-weather-uv`如要使用已提交的傳遞相依性解析結果，請執行
`uv sync --frozen --extra dev
--python 3.13.17`然後執行 `uv run --frozen python src/__init__.py http`.
請參閱 [模組的設定及平台注意事項](../../../README.md#install-and-test-the-complete-module).

## 測試所有功能

按照 [共用的 Inspector 設定](../../../inspector/README.md) 而非
安裝舊版 Inspector 2.0 相依套件組。這是可選項目，並非
伺服器的執行階段相依項目。

| 操作 | 輸入 | 預期結果 |
| --- | --- | --- |
| `server/discover` | 無引數 | 包括 `2026-07-28` 及伺服器識別資料 |
| `tools/list` | 無引數 | `get_weather` 包含輸入及輸出結構描述 |
| `tools/call` | `get_weather`、Seattle | `temperature_c: 21`, `condition: Sunny`，以及合成資料來源 |
| `resources/read` | `weather://guide` | 說明測試資料 |
| `prompts/get` | `weather_report`、Seattle | 合成資料注意事項 |

讀取前先列出資源及提示。空白位置會產生
含有 `isError: true`的工具結果；找不到的資源會使用 JSON-RPC 錯誤
`-32602`。SDK 會提供必要的 `resultType`、識別資料中繼資料，以及
快取提示，無須自訂協定序列化。

如要使用 Agent Builder，請手動新增本機 Streamable HTTP 端點，並
選取你自行可用的部署項目。不會提供 `.aitk` 設定或自動
連線。雲端代管的代理程式無法存取你的 loopback 伺服器。

## 偵錯及測試

停止現有的監聽器，在 VS Code 中選取此環境，然後啟動：

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

將 Python Debugger 附加至 `127.0.0.1:5678`，在 `get_weather`,
設定中設定中斷點，並另外連接 Inspector。沒有預先設定的複合啟動
設定檔。如要自動化驗證，請安裝
[模組根目錄的測試環境](../../../README.md#install-and-test-the-complete-module),
然後從模組目錄執行：

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

測試會透過真正的 SDK 測試天氣工具、資源及提示。
視覺化偵錯及 Agent Builder 連線需要互動式檢查。

## 安全地設定 HTTP

設定 `PORT` 於啟動前選取其他連接埠，並更新用戶端 URL。
伺服器只接受相應的 loopback Host/和 Origin。它沒有
驗證機制：不要透過通道公開它，也不要公開繫結。
有關正式環境的授權、TLS、隔離及每位使用者權限，請參閱
以下的 [部署界線](../../../README.md#connect-and-deploy-safely).

## 疑難排解

- 如果連接埠 3001 已被佔用而無法啟動監聽器，請停止另一個
  伺服器，或設定 `PORT` 並更新用戶端 URL。
- 如果 Inspector 無法連線，請檢查伺服器是否正在執行，以及你是否
  對 loopback URL 選取 HTTP，或對 Python 命令選取 stdio。
- 如果工具回報位置無效，請提供非空白且不超過
  120 個字元的字串。找不到資源屬於協定錯誤，並非天氣資料。

返回 [實驗 3](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->