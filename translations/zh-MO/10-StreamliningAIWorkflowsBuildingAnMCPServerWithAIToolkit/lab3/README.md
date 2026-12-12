# 實驗 3：建置及除錯天氣伺服器

使用 MCP SDK 發佈具型別的天氣工具、資源及提示詞 **2.3.0**,
然後透過 stdio 和 Streamable HTTP 檢視其行為。
本課程以 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**程度:** 中級。 **時間:** 45–90 分鐘，不包括設定、下載
及雲端資源配置。

## 學習目標

- 宣告輸入限制和結構化工具輸出。
- 區分工具執行錯誤與 JSON-RPC 通訊協定錯誤。
- 除了工具之外，亦提供資源和提示詞。
- 在沒有舊版握手程序的情況下，除錯目前通訊協定的伺服器。
- 連接相容的桌面主機，而不假設存在產生的 Toolkit 檔案。

## 先決條件

完成 [實驗 2](../lab2/README.md)。使用 CPython **3.13.17**, （可選）
debugpy **1.8.22**, 和可選的 Inspector **2.18.0** 搭配 Node.js **26.14.0 LTS**.
所有安裝及/執行指令都在 [天氣範例 README](code/weather_mcp/README.md).

## 檢視伺服器

MCP <strong>工具</strong> 會執行操作； <strong>資源</strong> 會提供由 URI 識別的資料；而
提示詞 <strong>則是</strong> 可重複使用的訊息範本。結構描述會描述
用戶端在呼叫工具前可檢視的欄位和限制。

開啟 [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/src/server.py).
`MCPServer` 是 SDK 2.x 中的高階伺服器類別；它取代了 1.x 的
`FastMCP` 名稱。此 `get_weather` 函式接受有界且非空的
地點，並傳回 Pydantic `Weather` 模型。SDK 會產生輸入和
輸出結構描述，並提供 `structuredContent`.

此工具會傳回確定性的教學資料，而非隨機天氣預報。
其 `source` 欄位會說明結果並非即時天氣資料。空白或只包含空格的
地點會引發錯誤；錯誤不會以成功字串的形式傳回。

此 `weather://guide` 資源會說明這項限制。此 `weather_report`
提示詞會要求模型披露這項限制。使用 Inspector 列出並呼叫全部三種功能類型；不要將提示詞範本誤當成自動執行
工具的指示。
自動執行工具。

## 執行及連接

按照 [範例設定](code/weather_mcp/README.md#install-and-run).
進入點支援 `stdio`, `http`，以及 `streamable-http` 別名。
HTTP 會在 `http://127.0.0.1:3001/mcp`上接聽，並明確檢查 Host/和 Origin，
使用 JSON 回應及無狀態請求。

在目前通訊協定的 Toolkit Agent Builder 中，將此端點新增為自訂
Streamable HTTP MCP 伺服器，並選取可用的模型部署。提出以下問題：
`What does the Seattle weather fixture say, and is it a live forecast?`
確認答案有說明資料是合成資料。

如果你沒有獲批准的部署，請略過 Agent Builder，改用
Inspector 或以下自動化測試。此範例不提供
自動啟動 Agent Builder 的設定檔。

## 除錯及驗證

使用 [Inspector 來源設定和 CLI 指令](../inspector/README.md).
探索伺服器，列出工具、/資源、/提示詞，呼叫 `get_weather`，讀取
`weather://guide`，並使用地點引數擷取 `weather_report` 。
檢視結構化工具內容和可用的快取提示。Inspector 的
CLI 可能不會顯示線上封套的 `resultType: "complete"`.
西雅圖的預期結果為 `temperature_c` 21, `condition` `Sunny`，以及一項 `source`
指出結果是教學用測試資料的資料。相同數值並非任何城市的
天氣預報。

這些 [範例除錯指示](code/weather_mcp/README.md#debug-and-test)
只會在迴路位址上啟動 debugpy。在 `get_weather`中設定中斷點，連接
VS Code，並從用戶端呼叫該工具。除錯工具程序已啟動，並不
代表圖形介面主機已連接。

在模組根目錄的驗證環境中，執行：

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

這些是實際的 SDK 路由，而非只呼叫 Python 函式。測試涵蓋
目前的中繼資料和路由標頭、資源、/提示詞、無效輸入、
資源不存在錯誤 `-32602`，以及彼此獨立、無須
初始化或工作階段 ID 的 HTTP 請求。

## 檢查及疑難排解

為甚麼同時提供工具和資源？工具會傳回某個地點的結構化
觀測結果；資源則會說明如何解讀結果。
提示詞是範本，本身不會呼叫工具。空白地點屬於
錯誤，而非天氣預報。

如果 HTTP 埠正忙碌，或 Inspector 無法連接，請停止其他接聽程序，
並在
[範例疑難排解](code/weather_mcp/README.md#troubleshooting).

中檢查 URL 和傳輸方式。
[你已探索全部三種功能類型及其限制。返回](../lab2/README.md)上一課：實驗 2
[，或繼續前往實驗 4：自動化開發工作流程](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->