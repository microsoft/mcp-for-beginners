# MCP Java 計算機用戶端

本課程適用於 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
本課程使用官方 MCP Java SDK 2.2.0，透過 Spring AI 2.1.0 管理，
並執行於 Spring Boot 4.1.2。

## 你將學到什麼

- 探索伺服器並列出其工具。
- 使用具型別的 SDK 請求建構器呼叫各個計算機工具。
- 傳送不需要工作階段或啟動交握的獨立 HTTP 請求。

## 前置需求

- Java 25 LTS，例如 Temurin 25.0.5.1+2。
- Maven 3.9.16，或隨附的 Maven 包裝程式。
- 讓 [第 1 章的計算機伺服器](../../../01-first-server/solution/java/README.md)
  在 `http://127.0.0.1:8080/mcp` 執行中 `spring.ai.mcp.server.protocol=MODERN`.
- 請參閱 [第一個用戶端課程](../../README.md).

## 建置與測試

在此目錄中執行：

```powershell
.\mvnw.cmd clean verify
```

在 macOS 或 Linux 上，請使用 `./mvnw clean verify`.

## 執行

在另一個終端機中讓計算機伺服器保持執行：

```powershell
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

用戶端會印出探索結果、工具清單，以及加法、
減法、乘法、除法、次方、平方根、取餘數、
絕對值和說明的結果。例如，加法會傳回 `5.00 + 3.00 = 8.00`.
小數分隔符號會依照你的地區設定而定。

## 請求的運作方式

`SDKClient.java` 使用官方 SDK 的現代化套件：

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

SDK 會提供每個請求的版本和功能中繼資料，以及
`MCP-Protocol-Version`, `Mcp-Method` 和 `Mcp-Name` HTTP 標頭。
伺服器會傳回包含 `resultType: "complete"` 和快取中繼資料的結果
供探索與清單使用。

## 疑難排解

如果連線遭拒，請先啟動第 1 章的伺服器。如果探索
失敗，請確認它使用 Spring AI 2.1.0 和 `MODERN`，而非舊版的工作階段式
傳輸方式。此用戶端不會啟動內嵌伺服器。

## 確認你是否理解

為什麼要分開啟動計算機伺服器？此用戶端會連線至其
Streamable HTTP 端點，而不是啟動伺服器程序。

## 摘要

此用戶端會探索正在執行的 HTTP 伺服器，並呼叫其計算機工具。

## 接下來

繼續閱讀 [LLM 用戶端課程](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->