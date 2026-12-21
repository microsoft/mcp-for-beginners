# 使用 Java 的無狀態核心

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

學習探索、每個請求的中繼資料、明確控制代碼，以及跨副本的
授權，使用官方 MCP Java SDK。請閱讀
[課程與僅限本機的身分警告](../../README.md) 在執行 HTTP
模式前。

此移植版本僅使用 SDK 的現代 API， `io.modelcontextprotocol.modern`。它
不使用舊版 `io.modelcontextprotocol.server` 和
`io.modelcontextprotocol.client` 套件或 Spring。其行為與 Python、
TypeScript 和 C# 解決方案相同，並通過相同的語言中立測試。

## 先決條件與設定

請使用 Eclipse Temurin JDK 25.0.5.1+2、Apache Maven 3.9.x，以及 Python 3.13.17，以執行
標準程式庫測試執行器。在此目錄中：

```powershell
mvn -B -ntp clean verify
```

這會使用 `--release 25`進行編譯、執行三個 JUnit 測試，並建置兩個
可執行的 JAR 檔： `target\server.jar` 以及 `target\client.jar`。編譯時會將
警告視為錯誤。

指定的版本如下：

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` 以及 Jackson 3 JSON
  對映器).
- `tomcat-embed-core` 11.0.29，也就是執行 SDK 的 Servlet 容器
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20，它會將記錄寫入 stderr，讓 STDIO 保持乾淨。
- JUnit 6.1.3。

SDK 本身會引入 `reactor-core` 3.9.0-RC1，這是
`mcp-core` 所宣告的版本。此範例不會覆寫此版本。

原始程式檔位於 `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` 包含兩個工具和共用的購物籃儲存區：
  由伺服器發行並綁定至呼叫者的控制代碼、300 秒的有效期限，以及
  最多 100 個購物籃。
- `StatelessServer.java` 會在 STDIO 上執行一個 SDK `McpServer` ，或使用 `--http`
  在閘道後方執行兩個 Tomcat 副本。
- `LocalBoundary.java` 是 Servlet 篩選器，會檢查 Origin、Host 和
  教學用權杖。它會透過傳輸
  內容將呼叫者傳遞給 SDK。
- `Gateway.java` 是輪詢式 HTTP 閘道，會在每個回應中加入 `X-Replica` 標頭
  。
- `StatelessClient.java` 是 SDK 用戶端，負責探索、不支援版本的
  探測、快取提示，以及可在另一個副本上繼續使用的控制代碼。

## 執行

```powershell
java -jar target\client.jar
```

用戶端會啟動 `target\server.jar` 並透過 STDIO 輸出：

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

用戶端會固定規格修訂版本並執行實際探索，不會使用舊版
回退機制。

若要使用 HTTP，請讓此伺服器保持執行：

```powershell
java -jar target\server.jar --http
```

它會輸出 `{"url":"http://127.0.0.1:8017/mcp"}`。使用 `--port 0` 來選擇
可用連接埠。在另一個終端機中：

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

預期會看到 `Created on A; continued on B` (或 `B` 接著 `A`) 以及
`Documents: guide`。按 Ctrl+C 停止伺服器。

## 驗證

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
$inspector = "@modelcontextprotocol/inspector@2.18.0"
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/list java -jar target\server.jar
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/call --tool-name create_basket java -jar target\server.jar
```

預期結果：

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **協定測試:** 五個測試通過。
- **逐字稿測試:** 一個測試通過，重播了
  共用線路逐字稿中的全部九個步驟。
- **檢視器:** 依序列出兩個工具： `create_basket` 接著
  `add_document`.

測試會自行啟動並停止伺服器。API 來源與證據
限制說明請見 [課程](../../README.md#inspector-and-source-provenance).

## Java SDK 在此處的功能與限制

SDK 負責協定核心。此範例依賴 SDK 處理以下事項：

- `server/discover` 以及每個請求的 `_meta` 封套。未包含
  `_meta` 的請求會得到 Invalid Params (`-32602`)。不支援的版本會得到
  `-32022`，支援的版本則列於 `data.supported`.
- 快取提示。 `ToolsFeature.ofSync` 預設為 `tools/list` 至 `ttlMs=0` 和
  `cacheScope=private`。此儲存庫會依固定順序傳回工具。
- 檢查 `Mcp-Method` 與 `Mcp-Name` 標頭是否與本文相符，不相符時會
  `-32020` 。
- 根據各工具的輸入
  與輸出結構描述驗證工具引數及結構化結果。
- 透過 `DefaultServerTransportSecurityValidator`.
- 檢查 Host 標頭。
  使用 HTTP 時不會有工作階段標頭。每個請求都會各自處理，因此

閘道可以將請求傳送至任一副本。

- **此範例自行加入部分功能，且有些部分尚未實作：.** Origin 驗證 `http` 本課程只接受
  `localhost` 來源，用於 `127.0.0.1`；空白來源和非迴路來源會收到 403。
- **呼叫者身分.** 將 bearer 權杖對應至呼叫者的程式碼屬於範例程式碼，並且
  只接受兩個文件說明的本機教學用權杖。SDK 提供
  `contextExtractor` 將呼叫者傳遞給工具的掛鉤。在 STDIO 上
  沒有標頭，因此呼叫者會是 `local-process`.
- **不支援版本的探測.** SDK 用戶端一律會傳送自己的協定
  版本。用戶端會手動建構 `1900-01-01` 請求封套，並
  透過 SDK 傳輸的 `exchange` 方法傳送。
- **副本與閘道.** 兩個副本都在同一個 JVM 中執行，並共用購物籃
  儲存區，以及用來密封多輪請求狀態的金鑰。若要使用多個
  個別程序組成的伺服器群集，則需要資料庫和設定好的共用金鑰。
  閘道是範例程式碼，並非 SDK 的一部分。
- **未涵蓋的項目.** 多輪請求 (`input_required`),
  `subscriptions/listen`和資源均受 SDK 支援，但本課程未使用，
  因此測試不會檢查這些項目。
- **不支援.** Java SDK 2.2.0 不支援 Tasks 擴充功能
  ([伺服器](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [用戶端](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  此範例不宣稱支援擴充功能。
- **API 穩定性.** 在 3.0 版之前，現代 API 可能會在次要版本中變更。
- **暫存目錄.** Tomcat 會在
  `%TEMP%\mcp-for-beginners-17-java`下建立空的暫存目錄。執行後可以將其刪除。

## 遷移差異

以下說明以 Java 撰寫、支援 2025-11-25 修訂版的伺服器有哪些變更。
來源：
[Java SDK 2.2.0 版本資訊](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[變更記錄](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[MCP Server (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[MCP Client (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
以及 [規格變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
如需 2.x 系列內的 API 變更，請參閱
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **選擇 API.** 使用 2025-11-25 時代 API 的伺服器會使用舊版
  `io.modelcontextprotocol.server.McpServer`。此伺服器使用
  `io.modelcontextprotocol.modern.server.McpServer`。選擇協定的方式是
  選擇套件；不會自動切換。
- **交握.** 此 `initialize` 和 `notifications/initialized` 交換已
  移除。現代伺服器會拒絕 `initialize` 並回報不支援版本
  錯誤。用戶端會呼叫 `server/discover`，或直接傳送請求。
- **功能與版本.** 過去會在每個連線中協商一次。現在
  每個請求都會在 `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`中攜帶這些資訊，以及
  `clientInfo`).
- **工作階段.** 不再有 `Mcp-Session-Id` 標頭，也沒有每個工作階段的狀態。
  伺服器不會傳送工作階段標頭。狀態會儲存在伺服器發行、
  並綁定至呼叫者的控制代碼中。
- **HTTP 標頭.** 用戶端會傳送 `Mcp-Method` 和 `Mcp-Name`，伺服器則會
  檢查這些標頭是否與本文相符。
- **目錄.** 在伺服器上註冊的規格已由
  你實作的儲存庫取代，例如 `McpSyncToolRepository`，並附有快取
  提示。
- **伺服器對用戶端的請求.** 取樣、引導、根目錄和 ping 已
  由 `input_required` 結果取代。根目錄、取樣和記錄功能已
  淘汰。

舊版無狀態選項 (`McpStatelessSyncServer` 搭配
`HttpServletStatelessServerTransport`) 並非 2026-07-28 協定。它仍會使用
2025-11-25 及更早的修訂版。2.2.0 版本資訊指出，現代
套件的存在，是「為了區分這個『現代、無狀態』協定與
『舊版、無狀態』實作」。如果使用 Spring AI 2.1.0，請明確選擇
`MODERN` 模式；舊版預設值不會讓伺服器符合
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->