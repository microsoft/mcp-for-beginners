# Java 遷移指南

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用本指南，將 Java MCP 對等端由 2025-11-25 修訂版遷移至
2026-07-28。內容只涵蓋核心功能對等，不包括擴充功能練習。

## 選擇程式庫

- **官方 SDK.** 使用 MCP Java SDK 2.2.0 (`io.modelcontextprotocol.sdk:mcp`).
  2026-07-28 API 位於 `io.modelcontextprotocol.modern.server` (入口
  點 `McpServer`) 以及 `io.modelcontextprotocol.modern.client` (入口點
  `McpClient`)。舊版 `io.modelcontextprotocol.server` 和
  `io.modelcontextprotocol.client` 套件維持不變，仍使用
  較舊的修訂版。選擇套件，即可選擇協定。請參閱
  [2.2.0 版本說明](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  和
  [現代伺服器指南](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** 明確選擇現代協定。若未設定
  設定，伺服器或連線會繼續使用舊版協定：
  - 伺服器： `spring.ai.mcp.server.protocol=MODERN`。請參閱
    [MCP 2026-07-28 (「現代」) 伺服器](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - 客戶端：為每個 `protocol: MODERN` 設定
    `spring.ai.mcp.client.streamable-http.connections.<name>` 入口。請參閱
    [MCP 2026-07-28 (「現代」) 連線](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** 並非官方 MCP SDK。
  [SDK 清單](https://modelcontextprotocol.io/docs/sdk) 列出
  `modelcontextprotocol/java-sdk` Java 的 SDK。LangChain4j 範例並不能證明符合
  2026-07-28 規範。

## 舊版無狀態並非 7 月版無狀態

SDK 的舊版無狀態伺服器 (`McpStatelessSyncServer` 搭配
`HttpServletStatelessServerTransport`) 使用時，支援 2025-11-25 及更早的
修訂版。不使用工作階段執行，並不會令它成為 2026-07-28 伺服器。
2.2.0 版本說明指出，新協定獨立置於專屬套件中，「以
區分這種『現代、無狀態』協定與『舊版、無狀態』
實作」。

## 有哪些變更

- 沒有 `initialize` 握手。現代伺服器會以不支援版本錯誤拒絕 `initialize`
  。客戶端會呼叫 `server/discover`，或直接傳送
  請求。
- 每個請求都會帶有協定版本、客戶端功能，以及客戶端
  資訊，置於 `_meta`中。缺少封套會回傳 Invalid Params (`-32602`)，而
  不支援的版本會回傳 `-32022`.
- 沒有 `Mcp-Session-Id` 標頭。狀態會儲存在伺服器簽發的控制代碼中
  ，並與呼叫者綁定。
- HTTP 客戶端會傳送 `Mcp-Method` 和 `Mcp-Name`，伺服器會將它們
  與本文 (`-32020` 比對，不符時).
- 伺服器發起的請求會由多輪往返請求取代：伺服器會傳回包含
  的結果 `resultType: "input_required"`。Roots、
  取樣和記錄功能已
  [棄用](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  請參閱
  [變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## 級別與擴充功能

Java 在 [SDK 清單](https://modelcontextprotocol.io/docs/sdk).
上的級別為 Tier 2。 [SDK 級別頁面](https://modelcontextprotocol.io/community/sdk-tiers) 指出
Tier 2 SDK「會積極維護，並正逐步提供完整的規範
支援」。級別不會保證支援擴充功能：同一頁面指出，
Tasks 等協定擴充功能「並非任何級別的必要條件」。Java SDK
2.2.0 將 Tasks 列於「尚未支援」項下，適用於
[伺服器](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
；而「包括 Tasks 在內的擴充功能」則列於
[客戶端](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
請勿根據本指南聲稱 Java 支援擴充功能。

## 執行對等性檢查

Java 移植版的
[無狀態核心課程](../../17-stateless-core/solution/java/README.md) 會執行
與 Python、TypeScript 和 C 語言解決方案相同、與語言無關的測試。# 解決方案。
使用 Temurin JDK 25.0.5.1+2、Maven 3.9.x 和 Python 3.13.17。在
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

預期結果：

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **協定測試:** `Ran 5 tests` 和 `OK`.
- **逐字稿測試:** `Ran 1 test` 和 `OK`。測試會重播共用線路逐字稿中的全部九個步驟
  。

這些檢查涵蓋探索、每個請求的封套與版本錯誤、採用固定工具順序的
快取提示，以及在兩個副本之間與呼叫者綁定的控制代碼。它們不涵蓋多輪往返請求、
資源或任何擴充功能。
`subscriptions/listen`。

## 執行舊版對等端練習

此 [Java 舊版對等端練習](../solution/java/README.md) 會將 SDK 2.2.0 的現代及舊版客戶端連線至與 Python 解決方案相同、已凍結的 Python 對等端，並檢查線路。
請使用相同的 JDK 和 Maven，以及 Python 3.10 或
更新版本，作為
。在 `python`預期結果
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

。測試 `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`對 SDK 2.2.0 的觀察結果如下：
：

- **沒有自動回退.** 現代客戶端絕不會傳送
  `initialize`，而舊版客戶端則一定會傳送。選擇套件就是
  選擇所屬版本，因此只有在你選擇啟用時，解決方案才會回退。
- **現代客戶端不會自行探測.** 請先呼叫 `discover()` 。
  若不呼叫，對 2025-11-25 對等端的 `tools/call` 請求會成功，且不會出現錯誤，
  因為客戶端會將缺少的 `resultType` 視為已完成。只有追蹤
  防護才能捕捉到這種情況。
- **現代客戶端不會驗證 `structuredContent`** 是否符合
  `outputSchema`。解決方案會使用 SDK 的
  `JsonSchemaValidator`進行驗證。舊版客戶端則只有在你呼叫
  `enableCallToolSchemaCaching(true)`.
- **HTTP 401 和 403 會作為 `McpHttpStatusException`** 回傳，並附有狀態、
  標頭和本文，因此 `WWW-Authenticate` 挑戰資訊得以保留。
  解決方案不會在收到這些回應後傳送 `initialize` 。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->