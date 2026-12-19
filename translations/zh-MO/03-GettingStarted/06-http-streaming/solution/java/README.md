# 透過 HTTP 串流傳送 MCP 計算進度

本課程針對 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

執行一個 Java 伺服器和用戶端，透過 HTTP 串流傳送計算進度。

## 先決條件

使用 Java 25 LTS (Temurin 25.0.5.1+2)、Maven 3.9.16、Spring Boot 4.1.2、
Spring AI 2.1.0 和 MCP Java SDK 2.2.0。
請先閱讀 [可串流 HTTP 課程](../../README.md) 。

## 你將學到

- 透過可串流 HTTP 將算術運算公開為真正的 MCP 工具。
- 在計算完成前傳送進度通知。
- 使用官方 SDK 接收串流進度及最終結果。
- 對無效運算傳回明確的工具錯誤。

**舊版說明:** 較早期臨時的 `GET /calculate` SSE 示範已
被取代為 `POST /mcp`。SSE 仍會為串流 POST 回應設定框架；它
並非獨立的舊版傳輸方式，也不是可恢復的 GET 連線。

## 設定

在 `calculator-server` 目錄中：

```powershell
mvn clean verify
java -jar target\calculator-server-0.0.1-SNAPSHOT.jar
```

伺服器會繫結至 `127.0.0.1:8080` ，並只允許 loopback 的 Host 和 Origin
標頭。它不需要工作階段或初始化握手。
這個本機範例沒有驗證機制；請勿公開提供服務。

在另一個終端機中，從 `calculator-client`:

```powershell
mvn clean verify
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

在 macOS 和 Linux 上，請在 JAR 路徑中使用 `/` 。

## 串流如何運作

`CalculatorController.calculate` 是一個 `@McpTool` 方法。其
`McpSyncNotifier` 參數會指示 Spring AI 串流傳送回應。
`notifier.progress` 會在工具傳回
最終 MCP 結果之前發出進度通知。SDK 會處理 HTTP 框架及請求中繼資料。

用戶端會探索伺服器並呼叫：

```java
static CallToolResult calculate(McpSyncClient client) {
    return client.tool("calculate")
        .arguments(Map.of("a", 7, "b", 5, "op", "mul"))
        .progress(progress -> System.out.println(progress.message()))
        .call();
}
```

你會看到 `Calculating: 7.0 mul 5.0`, `Calculation complete`，以及最終的
工具結果，其中包含 `35.0`。每個結果都包含 `resultType`.

## 運算及錯誤

此 `calculate` 工具需要數值型的 `a`、數值型的 `b`以及一個 `op` 字串：
`add`, `sub`, `mul`，或 `div`。
會產生工具錯誤，而非成功的 `NaN`.

## 測試

`mvn clean verify` 伺服器中的
會在伺服器啟動隨機本機連接埠，並執行官方 SDK 用戶端。它會檢查探索、工具清單、全部四種運算、
依序排列的進度事件、錯誤情況，以及空的資源/提示清單。
不需要憑證或外部服務。

伺服器執行期間，請從命令列檢查工具：

```powershell
npx @modelcontextprotocol/inspector@2.18.0 `
  --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern `
  --connect-timeout 15000 --method tools/call --tool-name calculate `
  --tool-arg a=7 b=5 op=mul
```

明確指定協定版本，可避免 Inspector 對臨時
目標使用較舊的預設值。最終工具內容為 `35.0`.

用戶端使用 `127.0.0.1:8080` 作為固定端點。如果連接埠 8080 已
被佔用，若該服務由你管理，請先停止它，然後啟動伺服器。請在各應用程式所屬的終端機中按 Ctrl+C 停止
應用程式。

## 疑難排解

如果用戶端無法連線，請確認伺服器正在
`127.0.0.1:8080`上執行。如果找不到 Maven 指令，請安裝 Maven 3.9.16，並
確認它位於 PATH 中。

## 檢查你是否理解

用戶端何時會收到進度通知？在請求處理期間，
並且在最終工具結果之前。

## 摘要

伺服器會在傳回工具結果之前串流傳送進度通知。

## 下一步

繼續學習 [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->