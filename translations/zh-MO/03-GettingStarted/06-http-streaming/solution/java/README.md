# 透過 HTTP 串流傳送 MCP 計算進度

本課程對應 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

執行可透過 HTTP 串流傳送計算進度的 Java 伺服器和用戶端。

## 先決條件

使用 Java 25 LTS (Temurin 25.0.5.1+2)、Maven 3.9.16、Spring Boot 4.1.2、
Spring AI 2.1.0 和 MCP Java SDK 2.2.0。
請先閱讀 [Streamable HTTP 課程](../../README.md) 。

## 你將會學到

- 透過 Streamable HTTP 將算術運算公開為真正的 MCP 工具。
- 在計算完成前傳送進度通知。
- 使用官方 SDK 接收串流進度和最終結果。
- 在操作無效時傳回明確的工具錯誤。

**舊版說明:** 早前臨時採用的 `GET /calculate` 示範已
改為使用 `POST /mcp`。SSE 仍會為串流 POST 回應提供框架；它
並非獨立的舊式傳輸方式，也不是可恢復的 GET 連線。

## 設定

在 `calculator-server` 目錄中：

```powershell
mvn clean verify
java -jar target\calculator-server-0.0.1-SNAPSHOT.jar
```

伺服器會繫結至 `127.0.0.1:8080` ，並只允許 loopback Host 和 Origin 標頭。它不需要工作階段或初始化交握。
這個本機範例沒有身份驗證；請勿將它公開。
在另一個終端機中，從

在 macOS 和 Linux 上，請在 JAR 路徑中使用 `calculator-client`:

```powershell
mvn clean verify
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

。 `/` 串流的運作方式

## 是一個

`CalculatorController.calculate` 方法。其 `@McpTool` 參數會指示 Spring AI 串流傳送回應。
`McpSyncNotifier` 會在工具傳回
`notifier.progress` 最終 MCP 結果之前發出進度通知。SDK 會處理 HTTP 框架和請求中繼資料。
用戶端會探索伺服器並呼叫：

你會看到

```java
static CallToolResult calculate(McpSyncClient client) {
    return client.tool("calculate")
        .arguments(Map.of("a", 7, "b", 5, "op", "mul"))
        .progress(progress -> System.out.println(progress.message()))
        .call();
}
```

，以及包含 `Calculating: 7.0 mul 5.0`, `Calculation complete`的最終
工具結果。每個結果都帶有 `35.0`操作和錯誤 `resultType`.

## 此

工具需要數值 `calculate` 、數值 `a`以及一個 `b`字串： `op` 、或
`add`, `sub`, `mul`。除以零和未知操作會產生 `div`工具錯誤，而非成功的
測試 `NaN`.

## 中的伺服器會啟動一個隨機本機連接埠，並執行一個

`mvn clean verify` 官方 SDK 用戶端。它會檢查探索功能、工具清單、全部四種操作、
按順序排列的進度事件、錯誤情況，以及空的資源
／/提示清單。
不需要憑證或外部服務。

在伺服器執行時，從命令列檢查工具：

```powershell
npx @modelcontextprotocol/inspector@2.18.0 `
  --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern `
  --connect-timeout 15000 --method tools/call --tool-name calculate `
  --tool-arg a=7 b=5 op=mul
```

明確指定協定版本，可避免 Inspector 對臨時
目標採用較舊的預設值。最終工具內容為 `35.0`.

用戶端會使用 `127.0.0.1:8080` 作為固定端點。如果連接埠 8080 已被佔用，若你有權限，請停止其他服務，然後啟動伺服器。請在所屬的終端機中按 Ctrl+C，停止
應用程式。
疑難排解

## 如果用戶端無法連線，請檢查伺服器是否在

上執行。如果找不到 Maven 指令，請安裝 Maven 3.9.16，並
`127.0.0.1:8080`確認它已加入 PATH。
檢查你是否理解

## 用戶端何時會收到進度通知？在請求期間、

最終工具結果傳回之前。
摘要

## 伺服器會在傳回工具結果前串流傳送進度通知。

下一步

## 繼續閱讀

MCP Inspector [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->