# Java 移植指南

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用本指南，將 Java MCP 對等端由 2025-11-25 修訂版遷移至
2026-07-28。本指南只涵蓋核心功能對等，不包含擴充功能練習。

## 選擇程式庫

- **官方 SDK.** 使用 MCP Java SDK 2.2.0 (`io.modelcontextprotocol.sdk:mcp`).
  2026-07-28 API 位於 `io.modelcontextprotocol.modern.server` (入口
  點 `McpServer`) 以及 `io.modelcontextprotocol.modern.client` (入口點
  `McpClient`)。舊版 `io.modelcontextprotocol.server` 以及
  `io.modelcontextprotocol.client` 套件維持不變，仍使用
  較舊修訂版。你可以透過選擇套件來選擇協定。請參閱
  [2.2.0 版本資訊](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  以及
  [現代伺服器指南](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** 明確選取現代協定。若沒有
  設定，伺服器或連線會維持使用舊版協定：
  - Server: `spring.ai.mcp.server.protocol=MODERN`。請參閱
    [MCP 2026-07-28 (「Modern」) 伺服器](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - Client: 設定 `protocol: MODERN` 每個
    `spring.ai.mcp.client.streamable-http.connections.<name>` 入口。請參閱
    [MCP 2026-07-28 (「Modern」) 連線](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** 並非官方 MCP SDK。該
  [SDK 清單](https://modelcontextprotocol.io/docs/sdk) 列出
  `modelcontextprotocol/java-sdk` Java 適用的 SDK。LangChain4j 範例並不能證明
  符合 2026-07-28 規格。

## 舊版無狀態並非七月版無狀態

SDK 的舊版無狀態伺服器 (`McpStatelessSyncServer` 使用
`HttpServletStatelessServerTransport`) 支援 2025-11-25 及更早的
修訂版。即使不使用工作階段執行，也不會令它成為 2026-07-28 伺服器。
2.2.0 版本資訊指出，新協定置於獨立套件中，「以便
區分這個『現代、無狀態』協定與『舊版、無狀態』
實作」。

## 變更內容

- 沒有 `initialize` 交握。現代伺服器會拒絕 `initialize`
  並回報不支援版本錯誤。用戶端呼叫 `server/discover`，或直接傳送
  請求。
- 每個請求都會在
  中包含協定版本、用戶端功能及用戶端資訊，位於 `_meta`缺少封套會回傳 Invalid Params (`-32602`)，而
  不支援的版本會回傳 `-32022`.
- 沒有 `Mcp-Session-Id` 標頭。狀態儲存在伺服器發出的控制代碼中
  並綁定至呼叫者。
- HTTP 用戶端會傳送 `Mcp-Method` 及 `Mcp-Name`，伺服器會檢查它們
  是否與本文相符 (`-32020` 不符時).
- 伺服器發起的請求改為多輪往返請求：伺服器會傳回結果，並附上
  。Roots、 `resultType: "input_required"`取樣及記錄功能已
  棄用
  [請參閱](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  變更記錄
  [等級與擴充功能](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Java 在

SDK 清單 [上屬於](https://modelcontextprotocol.io/docs/sdk).
該 [SDK 等級頁面](https://modelcontextprotocol.io/community/sdk-tiers) 指出
第二級 SDK「正積極維護，並致力於全面支援規格」。
SDK 等級不保證支援擴充功能：同一頁指出
Tasks 等協定擴充功能「並非任何等級的必要條件」。Java SDK
2.2.0 將 Tasks 列於「尚未支援」項目下，適用於
[伺服器](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
並將「擴充功能，包括 Tasks」列於
[用戶端](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
請勿根據本指南聲稱 Java 支援擴充功能。

## 執行對等性檢查

Java 移植版的
[無狀態核心課程](../../17-stateless-core/solution/java/README.md) 會執行
與 Python、TypeScript 及 C# 解決方案相同、與語言無關的測試。
使用 Temurin JDK 25.0.5.1+2、Maven 3.9.x 及 Python 3.13.17。在
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

預期結果：

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **協定測試:** `Ran 5 tests` 及 `OK`.
- **轉錄測試:** `Ran 1 test` 及 `OK`。測試會重播共用線路轉錄中的全部九個步驟
  。

這些檢查涵蓋探索、每個請求的封套及版本錯誤、
使用固定工具次序的快取提示，以及跨越兩個複本、與呼叫者綁定的控制代碼。它們不涵蓋多輪往返請求、
、資源或任何擴充功能。
`subscriptions/listen`執行舊版對等端練習

## 該

Java 舊版對等端練習 [會將 SDK 2.2.0 的](../solution/java/README.md) 現代及舊版用戶端連線至與 Python
解決方案相同的凍結 Python 對等端，並檢查線路資料。使用相同的 JDK 和 Maven，以及 Python 3.10 或
更新版本作為
。在 `python`預期
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

。測試 `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`觀察到 SDK 2.2.0 的以下情況：
不會自動回退

- **現代用戶端從不傳送.** ，而舊版用戶端則一定會傳送。選擇套件就是選擇時代，因此解決方案只會在你選擇啟用時才回退。
  `initialize`現代用戶端不會自行探測
  先呼叫
- **。.** 若不先呼叫，傳送 `discover()` 至 2025-11-25 對等端的請求會成功，而且不會報錯，
  因為用戶端會將缺少的 `tools/call` 視為已完成。只有追蹤
  防護會偵測到這種情況。 `resultType` 現代用戶端不會驗證
  是否符合
- **。解決方案會使用 SDK 的 `structuredContent`** 進行驗證。舊版用戶端只會在你呼叫
  `outputSchema`HTTP 401 和 403 會以
  `JsonSchemaValidator`形式傳回，並附有狀態、
  `enableCallToolSchemaCaching(true)`.
- **標頭及本文，因此 `McpHttpStatusException`** 挑戰仍會保留。該
  解決方案不會在它們之後傳送 `WWW-Authenticate` 。
  解決方案絕不會傳送 `initialize` 它們之後。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->