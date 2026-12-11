# Java 移轉速查卡

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用此速查卡，將 Java MCP 對等端從 2025-11-25 修訂版移轉至
2026-07-28。本卡僅涵蓋核心功能對等性，不包含擴充功能練習。

## 選擇程式庫

- **官方 SDK.** 使用 MCP Java SDK 2.2.0 (`io.modelcontextprotocol.sdk:mcp`).
  2026-07-28 API 位於 `io.modelcontextprotocol.modern.server` (進入
  點 `McpServer`) 以及 `io.modelcontextprotocol.modern.client` (進入點
  `McpClient`)。舊版 `io.modelcontextprotocol.server` 與
  `io.modelcontextprotocol.client` 套件維持不變，仍使用
  較舊的修訂版。您可以透過選擇套件來選擇通訊協定。請參閱
  [2.2.0 版本說明](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  以及
  [現代伺服器指南](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** 明確選取現代通訊協定。若未設定
  伺服器或連線會維持使用舊版通訊協定：
  - 伺服器： `spring.ai.mcp.server.protocol=MODERN`。請參閱
    [MCP 2026-07-28 (「現代」) 伺服器](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - 用戶端：在每個 `protocol: MODERN` 上設定
    `spring.ai.mcp.client.streamable-http.connections.<name>` 項目。請參閱
    [MCP 2026-07-28 (「現代」) 連線](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** 不是官方 MCP SDK。
  [SDK 清單](https://modelcontextprotocol.io/docs/sdk) 列出
  `modelcontextprotocol/java-sdk` Java 使用的項目。LangChain4j 範例無法證明符合
  2026-07-28 規範。

## 舊版無狀態不等於七月版無狀態

SDK 的舊版無狀態伺服器 (`McpStatelessSyncServer` 搭配
`HttpServletStatelessServerTransport`) 使用時，支援 2025-11-25 及更早的修訂版
。不使用工作階段執行，並不會讓它成為 2026-07-28 伺服器。
2.2.0 版本說明指出，新通訊協定會放在自己的套件中，「以
區別此『現代無狀態』通訊協定與『舊版無狀態』
實作」。

## 變更內容

- 沒有 `initialize` 交握程序。現代伺服器會以不支援的版本錯誤拒絕 `initialize`
  的請求。用戶端會呼叫 `server/discover`，或直接傳送
  請求。
- 每個請求都會攜帶通訊協定版本、用戶端能力和用戶端
  資訊，位於 `_meta`中。缺少信封會產生 Invalid Params (`-32602`)錯誤，而
  不支援的版本會產生 `-32022`.
- 沒有 `Mcp-Session-Id` 標頭。狀態儲存在伺服器發出的控制代碼中
  ，並與呼叫端綁定。
- HTTP 用戶端會傳送 `Mcp-Method` 和 `Mcp-Name`，伺服器會檢查它們
  是否與本文中的值相符 (`-32020` ，不符時).
- 由伺服器發起的請求改為多次往返請求：伺服器會傳回包含
  的結果。根目錄、 `resultType: "input_required"`取樣
  和記錄功能已
  [淘汰](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  請參閱
  [變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## 層級與擴充功能

Java 在 [SDK 清單](https://modelcontextprotocol.io/docs/sdk).
中的層級為 Tier 2。 [SDK 層級頁面](https://modelcontextprotocol.io/community/sdk-tiers) 指出
Tier 2 SDK「積極維護中，並致力於完整支援規格」。
層級不會保證支援擴充功能：同一頁面指出，
任何層級都「不要求支援」Tasks 等通訊協定擴充功能。Java SDK
2.2.0 將 Tasks 列於「尚未支援」項目中，適用於
[伺服器](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
；而「擴充功能，包括 Tasks」則列於
[用戶端](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
請勿根據本卡宣稱 Java 支援擴充功能。

## 執行對等性檢查

Java 版的
[無狀態核心課程](../../17-stateless-core/solution/java/README.md) 會執行
與 Python、TypeScript 和 C 解決方案相同的語言中立測試。# 解決方案。
請使用 Temurin JDK 25.0.5.1+2、Maven 3.9.x 和 Python 3.13.17。請從
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

預期結果：

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **通訊協定測試:** `Ran 5 tests` 和 `OK`.
- **逐字稿測試:** `Ran 1 test` 和 `OK`。此測試會重播共用線路逐字稿中的全部九個步驟
  。

這些檢查涵蓋探索、每個請求的信封與版本錯誤、使用固定工具順序的
快取提示，以及在兩個複本間與呼叫端綁定的控制代碼。它們不涵蓋多次往返請求、
資源或任何擴充功能。
`subscriptions/listen`、資源或任何擴充功能。

## 執行舊版對等端練習

這項 [Java 舊版對等端練習](../solution/java/README.md) 會將 SDK 2.2.0 的現代與舊版用戶端連線至
與 Python 解決方案相同、固定不變的 Python 對等端，並檢查線路資料。使用相同的 JDK 和 Maven，以及 Python 3.10 或
更新版本，作為
的執行環境。從 `python`開始。
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

預期結果 `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`。測試
觀察到 SDK 2.2.0 有以下情況：

- **不會自動回退.** 現代用戶端不會傳送
  `initialize`，而舊版用戶端一律會傳送。選擇套件就是
  選擇使用的世代，因此只有在您選擇啟用時，解決方案才會回退。
- **現代用戶端不會自行探測.** 請先呼叫 `discover()` 。
  若未呼叫，向 2025-11-25 對等端傳送 `tools/call` 會成功且不產生錯誤，
  因為用戶端會將缺少的 `resultType` 視為已完成。只有追蹤
  防護才能偵測到這種情況。
- **現代用戶端不會驗證 `structuredContent`** 是否符合
  `outputSchema`。解決方案會使用 SDK 的
  `JsonSchemaValidator`進行驗證。舊版用戶端則只有在您呼叫
  `enableCallToolSchemaCaching(true)`.
- **HTTP 401 和 403 會以 `McpHttpStatusException`** 的形式傳回，並附上狀態、
  標頭和本文，因此會保留 `WWW-Authenticate` 挑戰。
  解決方案在收到這些回應後，絕不會傳送 `initialize` 。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->