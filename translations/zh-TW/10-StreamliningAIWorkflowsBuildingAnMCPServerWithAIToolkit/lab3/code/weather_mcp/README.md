# Weather MCP 伺服器

了解具型別的工具、資源與提示詞。
本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 CPython **3.13.17**, MCP SDK **2.3.0**, 選用的 debugpy **1.8.22**,
以及選用的 Inspector **2.18.0**. 天氣資料是確定性的測試資料，
不是即時預報；不需要外部天氣帳戶。

這是可執行的配套內容，對應 [實驗 3](../../README.md)。工具會執行
天氣查詢，資源會說明測試資料，而提示詞會提供
可重複使用、供模型使用的請求。

## 安裝並執行

在此目錄中使用 PowerShell：

```powershell
python -m venv "$env:TEMP\mcp10-weather"
$python = "$env:TEMP\mcp10-weather\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

讓伺服器保持執行。其端點為 `http://127.0.0.1:3001/mcp`.
若要改用 stdio，請執行 `& $python .\src\__init__.py stdio` ，並透過 MCP
用戶端；stdout 僅保留給通訊協定訊息使用。完成後，使用
Ctrl+C

若使用 uv，請將 `UV_PROJECT_ENVIRONMENT` 設為簡短且專用的路徑，例如
`$env:TEMP\mcp10-weather-uv`。若要使用已提交的傳遞相依性解析結果，請執行
`uv sync --frozen --extra dev
--python 3.13.17`，然後 `uv run --frozen python src/__init__.py http`.
請參閱 [模組的設定與平台注意事項](../../../README.md#install-and-test-the-complete-module).

## 練習所有功能

請依照 [共用的 Inspector 設定方式](../../../inspector/README.md) 而不要
安裝舊版 Inspector 2.0 相依套件組。它是選用項目，並非
伺服器的執行階段相依項目。

| 操作 | 輸入 | 預期結果 |
| --- | --- | --- |
| `server/discover` | 無引數 | 包含 `2026-07-28` 以及伺服器識別資訊 |
| `tools/list` | 無引數 | `get_weather` 包含輸入與輸出結構描述 |
| `tools/call` | `get_weather`，Seattle | `temperature_c: 21`, `condition: Sunny`，以及合成資料來源 |
| `resources/read` | `weather://guide` | 說明測試資料 |
| `prompts/get` | `weather_report`，Seattle | 合成資料注意事項 |

讀取資源和提示詞之前，請先列出它們。空白位置會產生
包含 `isError: true`；找不到的資源會使用 JSON-RPC 錯誤
`-32602`。SDK 會提供必要的 `resultType`、識別中繼資料，以及
快取提示，無需自訂協定序列化。

若要使用 Agent Builder，請手動新增本機 Streamable HTTP 端點，並
選取自己可用的部署項目。系統不會提供 `.aitk` 設定或自動
連線。雲端代管的代理程式無法存取您的本機迴送伺服器。

## 偵錯與測試

停止現有的接聽程序，在 VS Code 中選取此環境，然後啟動：

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

將 Python 偵錯工具附加至 `127.0.0.1:5678`，在 `get_weather`,
中設定中斷點，並另外連線至 Inspector。沒有預先設定的複合啟動
設定檔。若要進行自動驗證，請安裝
[模組根目錄的測試環境](../../../README.md#install-and-test-the-complete-module),
然後從模組目錄執行：

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

測試會透過實際的 SDK，涵蓋天氣工具、資源與提示詞。
視覺化偵錯和 Agent Builder 連線需要互動式檢查。

## 安全地設定 HTTP

設定 `PORT` 於啟動前選取其他連接埠，並更新用戶端 URL。
伺服器只接受相符的迴圈回送 Host/Origin
。它沒有驗證機制：請勿透過隧道公開它，也不要將它繫結至公開介面。
如需正式環境的授權、TLS、隔離與個別使用者權限，請參閱
「 [部署界線」](../../../README.md#connect-and-deploy-safely).

## 疑難排解

- 如果連接埠 3001 已被占用而導致接聽程序無法啟動，請停止另一個
  伺服器，或設定 `PORT` 並更新用戶端 URL。
- 如果 Inspector 無法連線，請確認伺服器正在執行，並確認您
  已為迴圈回送 URL 選取 HTTP，或為 Python 命令選取 stdio。
- 如果工具回報位置無效，請提供最多
  120 個字元且非空白的字串。找不到資源屬於協定錯誤，不是天氣資料。

返回 [實驗 3](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->