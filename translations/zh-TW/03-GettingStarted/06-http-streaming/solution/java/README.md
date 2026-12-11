# 透過 HTTP 串流傳送 MCP 計算進度

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

執行一個透過 HTTP 串流傳送資料的 Java 伺服器和用戶端。

## 先決條件

使用 Java 25 LTS (Temurin 25.0.5.1+2)、Maven 3.9.16、Spring Boot 4.1.2，
Spring AI 2.1.0 和 MCP Java SDK 2.2.0。
請先閱讀 [Streamable HTTP 課程](../../README.md) 。

## 你將學到什麼

- 透過 Streamable HTTP 將算術運算公開為真正的 MCP 工具。
- 在計算完成前傳送進度通知。
- 使用官方 SDK 接收串流中的進度和最終結果。
- 為無效的運算傳回明確的工具錯誤。

**舊版說明:** 先前臨時製作的 `GET /calculate` SSE 示範已
由 `POST /mcp`取代。SSE 仍會為串流 POST 回應加上訊框；它
並非獨立的舊版傳輸方式，也不是可恢復的 GET 連線。

## 設定

在 `calculator-server` 目錄中：

```powershell
mvn clean verify
java -jar target\calculator-server-0.0.1-SNAPSHOT.jar
```

伺服器會繫結至 `127.0.0.1:8080` ，並且只允許 loopback Host 和 Origin
標頭。它不需要工作階段或初始化交握。
此本機範例沒有驗證機制；請勿公開對外。

在另一個終端機中，從 `calculator-client`:

```powershell
mvn clean verify
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

在 macOS 和 Linux 上，請在 JAR 路徑中使用 `/` 。

## 串流的運作方式

`CalculatorController.calculate` 是個 `@McpTool` 方法。其
`McpSyncNotifier` 參數會告訴 Spring AI 以串流方式傳送回應。
`notifier.progress` 會在工具傳回
最終 MCP 結果之前發出進度通知。SDK 會處理 HTTP 訊框和請求中繼資料。

用戶端會探索伺服器並呼叫：

```java
static CallToolResult calculate(McpSyncClient client) {
    return client.tool("calculate")
        .arguments(Map.of("a", 7, "b", 5, "op", "mul"))
        .progress(progress -> System.out.println(progress.message()))
        .call();
}
```

你會看到 `Calculating: 7.0 mul 5.0`, `Calculation complete`，以及一個最終的
工具結果，其中包含 `35.0`。每個結果都帶有 `resultType`.

## 運算與錯誤

此 `calculate` 工具需要數值 `a`、數值 `b`，以及一個 `op` 字串：
`add`, `sub`, `mul`、或 `div`。除以零和未知的運算會產生
工具錯誤，而不是成功的 `NaN`.

## 測試

`mvn clean verify` 中的伺服器會使用隨機本機連接埠啟動，並執行一個
官方 SDK 用戶端。測試涵蓋探索、工具清單、四種運算、
依序排列的進度事件、錯誤情況，以及空的資源/提示清單。
不需要認證資料或外部服務。

伺服器執行時，請從命令列檢查工具：

```powershell
npx @modelcontextprotocol/inspector@2.18.0 `
  --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern `
  --connect-timeout 15000 --method tools/call --tool-name calculate `
  --tool-arg a=7 b=5 op=mul
```

明確指定通訊協定時代可避免 Inspector 對臨時
目標採用較舊的預設值。最終工具內容為 `35.0`.

用戶端使用 `127.0.0.1:8080` 作為固定端點。如果連接埠 8080
已被佔用，且你有權管理該服務，請將其停止，然後啟動伺服器。請在執行應用程式的終端機中按 Ctrl+C 停止
應用程式。

## 疑難排解

如果用戶端無法連線，請確認伺服器正在
`127.0.0.1:8080`執行。如果找不到 Maven 命令，請安裝 Maven 3.9.16，並
確認 Maven 位於你的路徑中。

## 確認你是否理解

用戶端何時會收到進度通知？在請求處理期間，
也就是最終工具結果傳回之前。

## 摘要

伺服器會在傳回工具結果之前串流傳送進度通知。

## 接下來

接著閱讀 [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->