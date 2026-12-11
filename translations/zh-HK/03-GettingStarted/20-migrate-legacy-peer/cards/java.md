# Java 遷移指南

> 本課程針對 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用本指南，將 Java MCP 對等端由 2025-11-25 版本遷移至
2026-07-28。本指南只涵蓋核心功能的對等支援，沒有擴充功能練習。

## 選擇程式庫

- **官方 SDK.** 使用 MCP Java SDK 2.2.0 (`io.modelcontextprotocol.sdk:mcp`).
  2026-07-28 API 位於 `io.modelcontextprotocol.modern.server` (入口
  點 `McpServer`) 以及 `io.modelcontextprotocol.modern.client` (入口點
  `McpClient`)。舊版 `io.modelcontextprotocol.server` 和
  `io.modelcontextprotocol.client` 套件保持不變，仍使用
  較舊版本。選擇套件即可選擇協定。請參閱
  [2.2.0 版本說明](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  及
  [現代伺服器指南](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** 明確選擇現代協定。若沒有設定
  ，伺服器或連線會繼續使用舊版協定：
  - 伺服器： `spring.ai.mcp.server.protocol=MODERN`。請參閱
    [MCP 2026-07-28 (「現代」) 伺服器](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - 用戶端：為每個 `protocol: MODERN` 設定
    `spring.ai.mcp.client.streamable-http.connections.<name>` 。請參閱
    [MCP 2026-07-28 (「現代」) 連線](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** 並非官方 MCP SDK。
  [SDK 清單](https://modelcontextprotocol.io/docs/sdk) 列出
  `modelcontextprotocol/java-sdk` Java 的 SDK。LangChain4j 範例並不能證明符合
  2026-07-28 規格。

## 舊版無狀態並非七月版無狀態

SDK 的舊版無狀態伺服器 (`McpStatelessSyncServer` 搭配
`HttpServletStatelessServerTransport`) 使用時，支援 2025-11-25 及更早的
版本。不使用工作階段執行它，並不會令它成為 2026-07-28 伺服器。
2.2.0 版本說明指出，新協定使用獨立套件，「以
區分這個『現代、無狀態』協定與『舊版、無狀態』
實作」。

## 變更內容

- 沒有 `initialize` 握手。現代伺服器會以不支援的版本錯誤拒絕 `initialize`
  。用戶端會呼叫 `server/discover`，或直接傳送
  要求。
- 每個要求都會帶有協定版本、用戶端功能及用戶端
  資訊，放在 `_meta`中。若缺少封套，會收到 Invalid Params (`-32602`)錯誤；而
  不支援的版本會收到 `-32022`.
- 。沒有 `Mcp-Session-Id` 標頭。狀態會儲存在伺服器簽發的控制代碼中
  ，並與呼叫者綁定。
- HTTP 用戶端會傳送 `Mcp-Method` 及 `Mcp-Name`，而伺服器會將它們
  與本文中的 (`-32020` 比對；若不相符).
- 伺服器發起的要求會改為多輪往返要求：伺服器會傳回包含
  的結果。根目錄、 `resultType: "input_required"`抽樣
  及記錄功能已
  [棄用](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  。請參閱
  [變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## 級別與擴充功能

Java 在 [SDK 清單](https://modelcontextprotocol.io/docs/sdk).
上的級別為 Tier 2。 [SDK 級別頁面](https://modelcontextprotocol.io/community/sdk-tiers) 指出
Tier 2 SDK「會積極維護，並致力於全面支援規格」。級別不會保證支援擴充功能：同一頁亦指出，
協定擴充功能（例如 Tasks）「並非任何級別的必要要求」。Java SDK
2.2.0 將 Tasks 列於「尚未支援」之下，適用於
伺服器
[；而用戶端則列出「擴充功能，包括 Tasks」](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
。
[不要根據本指南聲稱 Java 支援擴充功能。](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
執行對等支援檢查

## Java 版

無狀態核心課程
[會執行](../../17-stateless-core/solution/java/README.md) 與 Python、TypeScript 及 C
解決方案相同、與語言無關的測試。# 使用 Temurin JDK 25.0.5.1+2、Maven 3.9.x 及 Python 3.13.17。從
預期結果：
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

Maven

- **通訊協定測試:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **及:** `Ran 5 tests` 逐字稿測試 `OK`.
- **及:** `Ran 1 test` 。測試會重播共用線路逐字稿中的全部九個步驟 `OK`。
  這些檢查涵蓋探索、每個要求的封套及版本錯誤、採用固定工具次序的快取提示，以及在兩個複本之間與呼叫者綁定的控制代碼。它們不涵蓋多輪往返要求、

資源或任何擴充功能。
執行舊版對等端練習
這項
`subscriptions/listen`Java 舊版對等端練習

## 會將 SDK 2.2.0 的現代及舊版用戶端連線至與 Python 解決方案相同、固定不變的 Python 對等端，並檢查線路資料。使用相同的 JDK 和 Maven，以及 Python 3.10 或更新版本，作為

。從 [預期結果](../solution/java/README.md) 。測試
觀察到 SDK 2.2.0 有以下情況：
不會自動回退
現代用戶端從不傳送 `python`，而舊版用戶端則一定會傳送。選擇套件就是
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

選擇所用的協定時代，因此只有在你選擇啟用時，解決方案才會回退。 `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`現代用戶端不會自行探測
請先呼叫

- **。如果沒有呼叫，對 2025-11-25 對等端的.** 要求會成功，且不會出現錯誤，
  `initialize`因為用戶端會將缺少的
  視為已完成。只有追蹤
- **保護措施能偵測到這種情況。.** 現代用戶端不會驗證 `discover()` 是否符合
  。解決方案會使用 SDK 的 `tools/call` 進行驗證。只有在你呼叫時，舊版用戶端才會驗證
  。 `resultType` HTTP 401 和 403 會連同狀態、
  標頭及本文一併傳回，因此
- **挑戰內容得以保留。 `structuredContent`** 解決方案不會在收到這些回應後傳送
  `outputSchema`。
  `JsonSchemaValidator`HTTP 401 和 403 會以
  `enableCallToolSchemaCaching(true)`.
- **形式傳回，並附有狀態、 `McpHttpStatusException`** 標頭和本文，因此
  挑戰內容得以保留。 `WWW-Authenticate` 解決方案不會在收到這些回應後傳送
  。 `initialize` 。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->