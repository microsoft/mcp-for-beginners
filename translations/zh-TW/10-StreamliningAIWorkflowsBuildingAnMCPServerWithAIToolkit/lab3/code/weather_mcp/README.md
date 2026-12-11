# Weather MCP 伺服器

了解具型別的工具、資源與提示。
本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 CPython **3.13.17**, MCP SDK **2.3.0**, 選用的 debugpy **1.8.22**,
以及選用的 Inspector **2.18.0**. 天氣資料是確定性的測試資料，
並非即時預報；不需要外部天氣帳戶。

這是可執行的配套內容，對應 [實驗 3](../../README.md)。工具會執行
天氣查詢，資源會說明測試資料，而提示則提供一個可
重複使用的模型請求。

## 安裝並執行

在 PowerShell 中從此目錄執行：

```powershell
python -m venv "$env:TEMP\mcp10-weather"
$python = "$env:TEMP\mcp10-weather\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

讓伺服器保持執行。其端點為 `http://127.0.0.1:3001/mcp`.
若要改用 stdio，請執行 `& $python .\src\__init__.py stdio` 並透過 MCP
用戶端連線；stdout 僅供協定訊息使用。完成後，按下
Ctrl+C 停止 HTTP 伺服器。

若使用 uv，請將 `UV_PROJECT_ENVIRONMENT` 設為較短的專用路徑，例如
`$env:TEMP\mcp10-weather-uv`。若要使用已提交的傳遞相依性解析結果，請執行
`uv sync --frozen --extra dev
--python 3.13.17`，然後 `uv run --frozen python src/__init__.py http`.
請參閱 [模組的設定與平台注意事項](../../../README.md#install-and-test-the-complete-module).

## 練習所有功能

請依照 [共用的 Inspector 設定](../../../inspector/README.md) 而不要
安裝舊版 Inspector 2.0 相依性套件。這是選用項目，並非
伺服器的執行階段相依性。

| 操作 | 輸入 | 預期結果 |
| --- | --- | --- |
| `server/discover` | 無引數 | 包含 `2026-07-28` 與伺服器識別資訊 |
| `tools/list` | 無引數 | `get_weather` 包含輸入與輸出結構描述 |
| `tools/call` | `get_weather`，Seattle | `temperature_c: 21`, `condition: Sunny`，以及合成資料來源 |
| `resources/read` | `weather://guide` | 說明測試資料 |
| `prompts/get` | `weather_report`，Seattle | 合成資料注意事項 |

讀取前請先列出資源與提示。位置為空時會產生
工具結果，其中包含 `isError: true`；找不到資源時則使用 JSON-RPC 錯誤
`-32602`。SDK 會提供必要的 `resultType`、識別中繼資料，以及
快取提示，無須自訂協定序列化。

若要用於 Agent Builder，請手動新增本機 Streamable HTTP 端點，並
選取您可使用的部署項目。不會提供 `.aitk` 設定或自動
連線。雲端代管的代理程式無法存取您的迴圈本機伺服器。

## 偵錯與測試

停止現有的監聽程式，在 VS Code 中選取此環境，然後啟動：

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

將 Python Debugger 附加至 `127.0.0.1:5678`，並在 `get_weather`,
設定中斷點，再另外連線 Inspector。沒有預先設定的複合啟動
設定檔。若要自動驗證，請安裝
[模組根目錄的測試環境](../../../README.md#install-and-test-the-complete-module),
然後從模組目錄執行：

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

測試會透過實際的 SDK 涵蓋天氣工具、資源與提示。
視覺化偵錯與 Agent Builder 連線需要互動式檢查。

## 安全地設定 HTTP

設定 `PORT` 以便在啟動前選取其他連接埠，並更新用戶端 URL。
伺服器只接受相應的迴圈本機 Host/與 Origin。它沒有
驗證機制：請勿透過通道公開它，也不要將它繫結至公開介面。
如需正式環境的授權、TLS、隔離與個別使用者權限，請參閱
「 [部署界線](../../../README.md#connect-and-deploy-safely).

## 疑難排解

- 如果連接埠 3001 已被佔用，導致監聽程式無法啟動，請停止其他
  伺服器，或設定 `PORT` 並更新用戶端 URL。
- 如果 Inspector 無法連線，請確認伺服器正在執行，並確認您已
  為迴圈本機 URL 選取 HTTP，或為 Python 命令選取 stdio。
- 如果工具回報位置無效，請提供不超過
  120 個字元的非空白字串。找不到資源是協定錯誤，不是天氣資料。

返回 [實驗 3](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->