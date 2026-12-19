# 實驗 3：建置及偵錯天氣伺服器

使用 MCP SDK 發佈具型別的天氣工具、資源及提示 **2.3.0**,
然後透過 stdio 和 Streamable HTTP 檢視其行為。
本課程以 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**程度:** 中級。 **時間:** 45–90 分鐘，不包括設定、下載
及雲端佈建。

## 學習目標

- 宣告輸入限制及結構化工具輸出。
- 區分工具執行錯誤與 JSON-RPC 通訊協定錯誤。
- 除了工具，亦公開資源及提示。
- 在不使用舊版交握的情況下，偵錯目前通訊協定的伺服器。
- 連線至相容的桌面主機，但不假設已產生 Toolkit 檔案。

## 先決條件

完成 [實驗 2](../lab2/README.md)。使用 CPython **3.13.17**, （選用）
debugpy **1.8.22**, 及（選用）Inspector **2.18.0** 與 Node.js **26.14.0 LTS**.
所有安裝/及執行指令均列於 [天氣範例 README](code/weather_mcp/README.md).

## 檢視伺服器

MCP <strong>工具</strong> 會執行操作； <strong>資源</strong> 會提供由 URI 識別的資料；
而 <strong>提示</strong> 則是可重複使用的訊息範本。結構描述會描述
用戶端在呼叫工具前可檢視的欄位及限制。

開啟 [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/src/server.py).
`MCPServer` 是 SDK 2.x 中的高階伺服器類別；它取代 1.x 的
`FastMCP` 名稱。該 `get_weather` 函式接受有界限且非空的
位置，並傳回 Pydantic `Weather` 模型。SDK 會產生輸入
及輸出結構描述，並產生 `structuredContent`.

此工具會傳回確定性的教學資料，而非隨機天氣預報。
其 `source` 欄位表示結果並非即時天氣資料。空白或只含空格的
位置會引發錯誤；錯誤不會以成功字串的形式傳回。

該 `weather://guide` 資源會說明此限制。提示會要求模型披露這一點。使用 Inspector 列出並呼叫這三種能力類型；不要將提示範本誤當成會自動執行 `weather_report`
工具的指示。
工具的指示。
工具。

## 執行及連線

按照 [範例設定](code/weather_mcp/README.md#install-and-run).
入口點支援 `stdio`, `http`，以及 `streamable-http` 別名。
HTTP 會在 `http://127.0.0.1:3001/mcp`上監聽，並明確檢查 Host/及 Origin，提供 JSON 回應，並使用無狀態請求。
在目前通訊協定的 Toolkit Agent Builder 中，將此端點新增為自訂的 Streamable HTTP MCP 伺服器，並選擇可用的模型部署。提出以下問題：

在目前通訊協定的 Toolkit Agent Builder 中，將此端點新增為自訂的 Streamable HTTP MCP 伺服器，並選擇可用的模型部署。提出以下問題：
在目前通訊協定的 Toolkit Agent Builder 中，將此端點新增為自訂的 Streamable HTTP MCP 伺服器，並選擇可用的模型部署。提出以下問題：
`What does the Seattle weather fixture say, and is it a live forecast?`
確認答案有披露資料是合成資料。

如果你沒有獲准使用的部署，請略過 Agent Builder，改用
Inspector 或以下的自動化測試。此範例不提供
自動啟動 Agent Builder 的設定檔。

## 偵錯及驗證

使用 [Inspector 來源設定及 CLI 指令](../inspector/README.md).
探索伺服器、列出工具、/資源/及提示，呼叫 `get_weather`、讀取
`weather://guide`，並以位置引數擷取 `weather_report` 。
檢視結構化工具內容及可用的快取提示。Inspector 的
CLI 可能會省略線上封套中的 `resultType: "complete"`.
西雅圖的預期結果為 `temperature_c` 21, `condition` `Sunny`，以及一個 `source`
指出結果是教學用測試資料的內容。同一組數值並非任何城市的
天氣預報。

此 [範例偵錯指示](code/weather_mcp/README.md#debug-and-test)
只會在 loopback 上啟動 debugpy。在 `get_weather`中設定中斷點，連接
VS Code，然後從用戶端呼叫它。偵錯工具程序已啟動，並不
代表視覺化主機已連線。

在模組根目錄的驗證環境中，執行：

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

這些是實際的 SDK 路由，而非僅呼叫 Python 函式。測試涵蓋
目前的中繼資料及路由標頭、資源、/提示、無效輸入、
資源不存在錯誤 `-32602`，以及在沒有
初始化或工作階段 ID 的情況下發出的獨立 HTTP 請求。

## 檢查及疑難排解

為何同時公開工具及資源？工具會傳回某個位置的結構化
觀察結果；資源則會說明如何解讀該結果。
提示是範本，本身不會呼叫工具。空白位置會
導致錯誤，而非天氣預報。

如果 HTTP 連接埠正被使用，或 Inspector 無法連線，請停止其他監聽程序，
並檢查
[範例疑難排解](code/weather_mcp/README.md#troubleshooting).

你已探索全部三種能力類型及其限制。返回
[上一課：實驗 2](../lab2/README.md)，或繼續
[實驗 4：自動化開發工作流程](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->