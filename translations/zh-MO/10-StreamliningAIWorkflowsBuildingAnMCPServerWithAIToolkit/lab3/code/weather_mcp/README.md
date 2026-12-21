# 天氣 MCP 伺服器

了解具型別的工具、資源和提示。
本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 CPython **3.13.17**, MCP SDK **2.3.0**, 可選的 debugpy **1.8.22**,
和可選的 Inspector **2.18.0**. 天氣資料是確定性的固定資料，
並非即時預報；不需要外部天氣帳戶。

這是 [實驗 3](../../README.md)的可執行配套。工具會執行
天氣查詢，資源會說明固定資料，而提示會提供
可供模型重複使用的請求。

## 安裝及執行

在此目錄中使用 PowerShell：

```powershell
python -m venv "$env:TEMP\mcp10-weather"
$python = "$env:TEMP\mcp10-weather\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

讓伺服器持續執行。其端點為 `http://127.0.0.1:3001/mcp`.
如要改用 stdio，請執行 `& $python .\src\__init__.py stdio` 並透過 MCP
用戶端；stdout 專供協定訊息使用。完成後，使用
Ctrl+C 停止 HTTP 伺服器。

如要使用 uv，請設定 `UV_PROJECT_ENVIRONMENT` 為簡短且專用的路徑，例如
`$env:TEMP\mcp10-weather-uv`如要使用已提交的傳遞相依項解析結果，請執行
`uv sync --frozen --extra dev
--python 3.13.17`，然後 `uv run --frozen python src/__init__.py http`.
請參閱 [模組的設定和平台注意事項](../../../README.md#install-and-test-the-complete-module).

## 測試所有功能

按照 [共用的 Inspector 設定](../../../inspector/README.md) 而不要
安裝舊版 Inspector 2.0 相依項套件。它是可選項目，並非
伺服器執行階段相依項的一部分。

| 操作 | 輸入 | 預期結果 |
| --- | --- | --- |
| `server/discover` | 無引數 | 包括 `2026-07-28` 及伺服器識別資訊 |
| `tools/list` | 無引數 | `get_weather` 連同輸入及輸出結構描述 |
| `tools/call` | `get_weather`，西雅圖 | `temperature_c: 21`, `condition: Sunny`，以及合成資料來源 |
| `resources/read` | `weather://guide` | 說明固定資料 |
| `prompts/get` | `weather_report`，西雅圖 | 合成資料注意事項 |

閱讀前先列出資源和提示。空白地點會產生
包含 `isError: true`的工具結果；找不到的資源則會使用 JSON-RPC 錯誤
`-32602`。SDK 會提供必要的 `resultType`、識別中繼資料及
快取提示，無須自訂協定序列化。

在 Agent Builder 中，手動新增本機 Streamable HTTP 端點，並
選擇自己可用的部署項目。不提供 `.aitk` 設定或自動
連線。雲端代管的代理程式無法存取你的 loopback 伺服器。

## 除錯及測試

停止現有的監聽器，在 VS Code 中選取此環境，然後啟動：

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

將 Python Debugger 附加至 `127.0.0.1:5678`，並在 `get_weather`,
中設定中斷點，然後另外連接 Inspector。沒有預先設定的複合啟動設定檔。若要自動化驗證，請安裝
模組根目錄的測試環境
[然後在模組目錄中執行：](../../../README.md#install-and-test-the-complete-module),
測試會透過正式 SDK 涵蓋天氣工具、資源和提示。

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

視覺化除錯和 Agent Builder 連線需要進行互動式檢查。
安全設定 HTTP

## 設定

以便在啟動前選取其他連接埠，並更新用戶端 URL。 `PORT` 伺服器只接受相應的 loopback Host
Origin。它沒有/認證：不要透過隧道公開它，也不要繫結至公開介面。
如需正式環境的授權、TLS、隔離和每位使用者的權限，請參閱
以下的
部署界線 [故障排除](../../../README.md#connect-and-deploy-safely).

## 如果連接埠 3001 已被佔用而無法啟動監聽器，請停止另一個

- 伺服器或設定
  並更新用戶端 URL。 `PORT` 如果 Inspector 無法連線，請檢查伺服器是否正在執行，以及你是否
- 為 loopback URL 選取 HTTP，或為 Python 命令選取 stdio。
  如果工具回報地點無效，請提供不超過
- 120 個字元的非空白字串。找不到資源屬於協定錯誤，並非天氣資料。
  返回

實驗 3 [實驗 3](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->