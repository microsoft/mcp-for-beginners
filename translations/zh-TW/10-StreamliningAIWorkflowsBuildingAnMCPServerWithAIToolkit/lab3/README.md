# 實驗 3：建置並偵錯天氣伺服器

使用 MCP SDK 發布具型別的天氣工具、資源和提示 **2.3.0**,
然後透過 stdio 與 Streamable HTTP 檢視其行為。
本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**程度:** 中級。 **時間:** 45–90 分鐘，不含設定、下載
和雲端佈建。

## 學習目標

- 宣告輸入限制與結構化工具輸出。
- 區分工具執行錯誤與 JSON-RPC 協定錯誤。
- 除了工具之外，也公開資源和提示。
- 在不使用舊版交握的情況下，偵錯目前協定的伺服器。
- 連線至相容的桌面主機，而不假設存在自動產生的 Toolkit 檔案。

## 先備條件

請先完成 [實驗 2](../lab2/README.md)。使用 CPython **3.13.17**, （選用）
debugpy **1.8.22**, 和選用的 Inspector **2.18.0** 搭配 Node.js **26.14.0 LTS**.
所有安裝與/執行命令都列於 [weather 範例 README](code/weather_mcp/README.md).

## 檢視伺服器

MCP 的 <strong>工具</strong> 會執行操作， <strong>資源</strong> 則提供由 URI 識別的資料，
而 <strong>提示</strong> 則是可重複使用的訊息範本。結構描述會說明
用戶端在呼叫工具前可以檢視的欄位與限制。

開啟 [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/src/server.py).
`MCPServer` 是 SDK 2.x 中的高階伺服器類別；它取代 1.x 的
`FastMCP` 名稱。 `get_weather` 函式接受有界限且非空的
地點，並傳回 Pydantic `Weather` 模型。SDK 會產生輸入與輸出結構描述，並產生
工具會傳回確定性的教學資料，而非隨機天氣預報。 `structuredContent`.

工具會傳回確定性的教學資料，而非隨機天氣預報。
其 `source` 欄位表示結果並非即時天氣資料。空白或僅含空格的
地點會引發錯誤；錯誤不會以成功字串的形式傳回。

此 `weather://guide` 資源會說明這項限制。提示會要求模型揭露此限制。 `weather_report`
使用 Inspector 列出並呼叫這三種能力類型；
不要把提示範本和自動執行
工具的指示混為一談。

## 執行與連線

請依照 [範例設定](code/weather_mcp/README.md#install-and-run).
入口點支援 `stdio`, `http`以及 `streamable-http` 別名。
HTTP 會在 `http://127.0.0.1:3001/mcp`上接聽，並明確檢查 Host/與 Origin 標頭，
使用 JSON 回應與無狀態要求。

在使用目前協定的 Toolkit Agent Builder 中，將此端點新增為自訂的
Streamable HTTP MCP 伺服器，並選取可用的模型部署。請詢問：
`What does the Seattle weather fixture say, and is it a live forecast?`
確認回答有揭露這是合成資料。

如果你沒有核准的模型部署，請略過 Agent Builder，改用
Inspector 或下方的自動化測試。此範例不提供
自動啟動 Agent Builder 的設定檔。

## 偵錯與驗證

使用 [Inspector 的來源設定與 CLI 命令](../inspector/README.md).
探索伺服器、列出工具/、資源/與提示，呼叫 `get_weather`、讀取
`weather://guide`，並使用地點引數擷取 `weather_report` 。
檢視結構化工具內容與可用的快取提示。Inspector 的
CLI 可能會省略線路封套中的 `resultType: "complete"`.
以西雅圖為例，預期會有 `temperature_c` 21, `condition` `Sunny`，以及一個用來指出結果是教學用範例資料的 `source`
。相同的數值並不是任何城市的
天氣預報。

此 [範例的偵錯說明](code/weather_mcp/README.md#debug-and-test)
只會在迴路介面上啟動 debugpy。在 `get_weather`中設定中斷點，連接
VS Code，然後從用戶端呼叫它。偵錯工具程序已啟動，並不代表
圖形化主機已連線。

在模組根目錄的驗證環境中執行：

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

這些是實際的 SDK 路由，而非單純呼叫 Python 函式。測試涵蓋
目前的中繼資料與路由標頭、資源/、提示、無效輸入、
資源不存在錯誤 `-32602`，以及不需
初始化或工作階段 ID 的獨立 HTTP 要求。

## 檢查與疑難排解

為什麼同時公開工具和資源？工具會傳回某個地點的結構化
觀測結果；資源則說明如何解讀。
提示是範本，本身不會呼叫工具。空白地點是
錯誤，而不是天氣預報。

如果 HTTP 連接埠忙碌，或 Inspector 無法連線，請停止其他接聽程式，
並在以下位置檢查 URL 和傳輸方式：
[範例疑難排解](code/weather_mcp/README.md#troubleshooting).

你已探索三種能力類型及其限制。返回
[上一課：實驗 2](../lab2/README.md)，或繼續前往
[實驗 4：自動化開發工作流程](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->