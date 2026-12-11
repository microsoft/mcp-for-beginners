# 天氣 MCP 伺服器

了解具型別的工具、資源及提示詞。
本課程針對 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 CPython **3.13.17**, MCP SDK **2.3.0**, 可選的 debugpy **1.8.22**,
及可選的 Inspector **2.18.0**. 天氣資料是確定性的固定測試資料，
並非即時預報；無需外部天氣帳戶。

這是可執行的配套內容，對應 [實驗 3](../../README.md)。工具會執行
資源會說明固定測試資料，而提示詞會提供一個
可重複使用的模型請求。

## 安裝並執行

在 PowerShell 中從此目錄執行：

```powershell
python -m venv "$env:TEMP\mcp10-weather"
$python = "$env:TEMP\mcp10-weather\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

讓伺服器保持執行。其端點為 `http://127.0.0.1:3001/mcp`.
如要改用 stdio，請透過 `& $python .\src\__init__.py stdio` 執行，並使用 MCP
用戶端；stdout 僅用於協定訊息。完成後按
Ctrl+C。

使用 uv 時，請將 `UV_PROJECT_ENVIRONMENT` 設為簡短且專用的路徑，例如
`$env:TEMP\mcp10-weather-uv`。若要使用已提交的傳遞依賴解析結果，請執行
`uv sync --frozen --extra dev
--python 3.13.17`，然後 `uv run --frozen python src/__init__.py http`.
請參閱 [模組的設定與平台注意事項](../../../README.md#install-and-test-the-complete-module).

## 試用所有功能

按照 [共用的 Inspector 設定步驟](../../../inspector/README.md) 而非
安裝舊版 Inspector 2.0 依賴項套件。這是可選項目，並非
伺服器的執行階段依賴項。

| 操作 | 輸入 | 預期結果 |
| --- | --- | --- |
| `server/discover` | 無引數 | 包括 `2026-07-28` 及伺服器身分 |
| `tools/list` | 無引數 | `get_weather` 包括輸入和輸出結構描述 |
| `tools/call` | `get_weather`、西雅圖 | `temperature_c: 21`, `condition: Sunny`，以及合成資料來源 |
| `resources/read` | `weather://guide` | 說明固定測試資料 |
| `prompts/get` | `weather_report`、西雅圖 | 合成資料注意事項 |

讀取前先列出資源和提示詞。空白位置會產生
工具結果，內含 `isError: true`；遺失的資源會使用 JSON-RPC 錯誤
`-32602`。SDK 會提供必要的 `resultType`、身分中繼資料，以及
快取提示，無需自行序列化協定。

在 Agent Builder 中，手動新增本機 Streamable HTTP 端點，並
選擇自己可用的部署。沒有提供 `.aitk` 設定或自動
連線。雲端代管的代理程式無法存取你的迴環伺服器。

## 偵錯及測試

停止現有的監聽程式，在 VS Code 中選取此環境，然後啟動：

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

將 Python Debugger 附加至 `127.0.0.1:5678`，並在 `get_weather`,
中設定中斷點，然後另外連接 Inspector。沒有預先設定的複合啟動
設定檔。如要自動化驗證，請安裝
[模組根目錄的測試環境](../../../README.md#install-and-test-the-complete-module),
然後在模組目錄中執行：

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

測試會透過真正的 SDK 測試天氣工具、資源及提示詞。
視覺化偵錯及 Agent Builder 連線需要互動式檢查。

## 安全地設定 HTTP

設定 `PORT` ，在啟動前選擇其他連接埠，並更新用戶端 URL。
伺服器只接受相應的迴環 Host/Origin。伺服器沒有
驗證：請勿透過通道公開伺服器，亦不要將其繫結至公開介面。
有關正式環境的授權、TLS、隔離及按使用者設定的權限，請參閱
此 [部署界限](../../../README.md#connect-and-deploy-safely).

## 疑難排解

- 如果連接埠 3001 已被佔用而無法啟動監聽程式，請停止另一個
  伺服器，或設定 `PORT` 並更新用戶端 URL。
- 如果 Inspector 無法連線，請檢查伺服器是否正在執行，以及你是否
  為迴環 URL 選取 HTTP，或為 Python 指令選取 stdio。
- 如果工具回報位置無效，請提供不超過
  120 個字元的非空白字串。遺失的資源屬於協定錯誤，並非天氣資料。

返回 [實驗 3](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->