# 透過 HTTP 串流傳送 MCP 計算進度

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

執行會透過 HTTP 串流傳送計算進度的 Java 伺服器與用戶端。

## 先備條件

使用 Java 25 LTS (Temurin 25.0.5.1+2)、Maven 3.9.16、Spring Boot 4.1.2，
Spring AI 2.1.0 和 MCP Java SDK 2.2.0。
請先閱讀 [Streamable HTTP 課程](../../README.md) 。

## 你將學到

- 透過 Streamable HTTP 將算術運算公開為真正的 MCP 工具。
- 在計算完成前傳送進度通知。
- 使用官方 SDK 接收串流進度與最終結果。
- 針對無效的操作傳回明確的工具錯誤。

**舊版說明:** 先前臨時製作的 `GET /calculate` SSE 示範已
由 `POST /mcp`取代。SSE 仍會用來框定串流 POST 回應；它
不是獨立的舊版傳輸方式，也不是可恢復的 GET 連線。

## 設定

在 `calculator-server` 目錄中：

```powershell
mvn clean verify
java -jar target\calculator-server-0.0.1-SNAPSHOT.jar
```

伺服器會繫結至 `127.0.0.1:8080` ，並且只允許 loopback Host 和 Origin
標頭。它不需要工作階段或初始化交握。
這個本機範例沒有驗證機制；請勿公開對外。

在另一個終端機中，從 `calculator-client`:

```powershell
mvn clean verify
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

在 macOS 和 Linux 上，請在 JAR 路徑中使用 `/` 。

## 串流的運作方式

`CalculatorController.calculate` 是 `@McpTool` 方法。其
`McpSyncNotifier` 參數會告知 Spring AI 以串流方式傳送回應。
`notifier.progress` 會在工具傳回
最終 MCP 結果之前發出進度通知。SDK 會處理 HTTP 框定與請求中繼資料。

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
工具結果，其中包含 `35.0`。每個結果都會帶有 `resultType`.

## 操作與錯誤

此 `calculate` 工具需要數值 `a`、數值 `b`以及一個 `op` 字串：
`add`, `sub`, `mul`，或 `div`。除以零和未知操作會產生
工具錯誤，而非成功的 `NaN`.

## 測試

`mvn clean verify` 伺服器中的會在隨機本機連接埠啟動，並執行
官方 SDK 用戶端。它會檢查探索功能、工具清單、全部四種操作、
依序排列的進度事件、錯誤案例，以及空的資源/提示清單。
不需要憑證或外部服務。

伺服器執行中時，請從命令列檢查工具：

```powershell
npx @modelcontextprotocol/inspector@2.18.0 `
  --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern `
  --connect-timeout 15000 --method tools/call --tool-name calculate `
  --tool-arg a=7 b=5 op=mul
```

明確指定通訊協定時期，可避免 Inspector 對臨時
目標使用較舊的預設值。最終工具內容為 `35.0`.

用戶端使用 `127.0.0.1:8080` 作為固定端點。如果連接埠 8080
已被占用，若該服務是由你管理，請先停止它，再啟動伺服器。請在執行應用程式的終端機中按 Ctrl+C 停止
應用程式。

## 疑難排解

如果用戶端無法連線，請確認伺服器正在
`127.0.0.1:8080`上執行。如果找不到 Maven 指令，請安裝 Maven 3.9.16，並
確認它位於你的路徑中。

## 確認你是否理解

用戶端何時會收到進度通知？在請求期間，
且在最終工具結果之前。

## 摘要

伺服器會在傳回工具結果前串流傳送進度通知。

## 接下來

繼續閱讀 [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->