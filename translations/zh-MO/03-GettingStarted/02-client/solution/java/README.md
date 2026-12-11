# MCP Java 計算器用戶端

此課程適用於 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
本課程使用官方 MCP Java SDK 2.2.0，並透過 Spring AI 2.1.0 管理，
並以 Spring Boot 4.1.2 執行。

## 你將學到什麼

- 探索伺服器並列出其工具。
- 使用具型別的 SDK 請求建構器呼叫每個計算器工具。
- 不使用工作階段或啟動交握程序，直接傳送獨立的 HTTP 請求。

## 先決條件

- Java 25 LTS，例如 Temurin 25.0.5.1+2。
- Maven 3.9.16，或隨附的 Maven 包裝程式。
- 該 [第 1 章計算器伺服器](../../../01-first-server/solution/java/README.md)
  正在以下位置執行 `http://127.0.0.1:8080/mcp` 並使用 `spring.ai.mcp.server.protocol=MODERN`.
- 請重溫 [第一個用戶端課程](../../README.md).

## 建置及測試

在此目錄中執行：

```powershell
.\mvnw.cmd clean verify
```

在 macOS 或 Linux 上，請使用 `./mvnw clean verify`.

## 執行

在另一個終端機中保持計算器伺服器執行：

```powershell
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

用戶端會輸出探索結果、工具清單，以及加法、
減法、乘法、除法、乘方、平方根、取模的結果，
絕對值和說明。例如，加法會傳回 `5.00 + 3.00 = 8.00`.
小數分隔符號會依照你的地區設定而定。

## 請求的運作方式

`SDKClient.java` 使用官方 SDK 的新式套件：

```java
var transport = HttpClientMcpTransport.builder("http://127.0.0.1:8080/mcp").build();
```

建立同步用戶端並探索伺服器：

```java
var client = McpClient.sync(this.transport).build();
System.out.println("Server = " + client.discover());
```

呼叫工具：

```java
CallToolResult resultAdd = client.tool("add").arguments(Map.of("a", 5.0, "b", 3.0)).call();
```

SDK 會提供每個請求所需的版本和功能中繼資料，以及
`MCP-Protocol-Version`, `Mcp-Method` 和 `Mcp-Name` HTTP 標頭。
伺服器會傳回結果，並附上 `resultType: "complete"` 和快取中繼資料
供探索及清單使用。

## 疑難排解

如果連線遭拒，請先啟動第 1 章的伺服器。如果探索
失敗，請確保使用 Spring AI 2.1.0 及 `MODERN`，而非舊式以工作階段為基礎的傳輸方式。此用戶端不會啟動內嵌伺服器。
此用戶端不會啟動內嵌伺服器。

## 檢查你是否理解

為甚麼要分開啟動計算器伺服器？此用戶端會連線至伺服器的
Streamable HTTP 端點，而不是啟動伺服器程序。

## 摘要

用戶端會探索正在執行的 HTTP 伺服器，並呼叫其計算器工具。

## 下一步

繼續閱讀 [LLM 用戶端課程](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->