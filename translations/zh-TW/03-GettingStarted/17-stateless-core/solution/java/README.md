# 使用 Java 的無狀態核心

> 本課程適用於 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

了解探索、每個要求的中繼資料、明確的控制代碼，以及跨複本的
授權方式，並使用官方 MCP Java SDK。請先閱讀
[課程與僅限本機的身分警告](../../README.md) 再執行 HTTP
模式。

此移植版僅使用 SDK 的新式 API， `io.modelcontextprotocol.modern`。它
不使用舊版的 `io.modelcontextprotocol.server` 和
`io.modelcontextprotocol.client` 套件或 Spring。其行為與 Python、
TypeScript 和 C# 解決方案相同，並通過相同的語言中立測試。

## 先決條件與設定

請使用 Eclipse Temurin JDK 25.0.5.1+2、Apache Maven 3.9.x，以及 Python 3.13.17，供
標準函式庫測試執行器使用。在此目錄中：

```powershell
mvn -B -ntp clean verify
```

這會使用 `--release 25`進行編譯、執行三個 JUnit 測試，並建置兩個
可執行 JAR： `target\server.jar` 和 `target\client.jar`編譯時會將
警告視為錯誤。

固定版本如下：

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` 以及 Jackson 3 JSON
  映射器).
- `tomcat-embed-core` 11.0.29，SDK 執行所用的 Servlet 容器
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20，會將日誌寫入 stderr，確保 STDIO 保持乾淨。
- JUnit 6.1.3。

SDK 本身會引入 `reactor-core` 3.9.0-RC1，這是
`mcp-core` 2.2.0 宣告的版本。此範例不會覆寫它。

來源檔位於 `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` 包含兩個工具和共用購物籃儲存區：
  由伺服器核發並與呼叫端綁定的控制代碼、300 秒的有效期限，以及
  100 個購物籃的上限。
- `StatelessServer.java` 會在 STDIO 上執行一個 SDK `McpServer` ，或使用 `--http`
  在閘道後方執行兩個 Tomcat 複本。
- `LocalBoundary.java` 是具有 Origin、Host 和
  教學用權杖檢查的 Servlet 篩選器。它會透過傳輸
  內容將呼叫端傳給 SDK。
- `Gateway.java` 是輪詢式 HTTP 閘道，會在每個回應中加入 `X-Replica` 標頭
  。
- `StatelessClient.java` 是 SDK 用戶端：探索、不支援版本的
  探測、快取提示，以及可在另一個複本上繼續使用的控制代碼。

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

用戶端會固定使用該修訂版並執行實際探索，不會使用舊版
回退機制。

如要使用 HTTP，請讓此伺服器保持執行：

```powershell
java -jar target\server.jar --http
```

它會輸出 `{"url":"http://127.0.0.1:8017/mcp"}`。使用 `--port 0` 選擇一個
可用連接埠。在另一個終端機中：

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

預期會看到 `Created on A; continued on B` (或 `B` 接著 `A`) 和
`Documents: guide`。使用 Ctrl+C 停止伺服器。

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
- **通訊協定測試:** 五項測試通過。
- **對話記錄測試:** 一項測試通過，重播了
  共用線路對話記錄中的全部九個步驟。
- **檢視器:** 依序列出兩個工具： `create_basket` 接著
  `add_document`.

測試會自行啟動並停止伺服器。API 來源資訊與證據
限制請參閱 [課程](../../README.md#inspector-and-source-provenance).

## Java SDK 在此處的功能與限制

SDK 負責通訊協定核心。此範例依賴它處理：

- `server/discover` 以及每個要求的 `_meta` 封套。缺少
  `_meta` 的要求會收到 Invalid Params (`-32602`)。不支援的版本則會收到
  `-32022`，並列出支援的版本 `data.supported`.
- 快取提示。 `ToolsFeature.ofSync` 預設值 `tools/list` 為 `ttlMs=0` 和
  `cacheScope=private`。此儲存庫會依固定順序傳回工具。
- 檢查 `Mcp-Method` 和 `Mcp-Name` 標頭是否與本文相符；若
  `-32020` 不相符則
- 根據各工具的輸入和輸出結構描述，驗證工具引數與結構化結果。
  和輸出結構描述。
- 透過 `DefaultServerTransportSecurityValidator`.
- 進行 Host 標頭檢查。
  使用 HTTP 時，不會有工作階段標頭。每個要求皆獨立處理，因此

閘道可以將要求傳送至任一複本。

- **此範例自行加入了一些功能，也有一些部分尚未實作：.** Origin 驗證 `http` 本課程僅接受
  `localhost` Origin，用於 `127.0.0.1`或
- **；空白及非迴路位址的 Origin 會收到 403。.** 呼叫端身分
  Bearer 權杖至呼叫端的對應是範例程式碼，而且
  `contextExtractor` 只接受文件所述的兩個本機教學用權杖。SDK 提供了將呼叫端傳給工具的
  掛鉤。STDIO 沒有 `local-process`.
- **標頭，因此呼叫端會是.** 不支援版本的探測
  SDK 用戶端一律會傳送自己的通訊協定 `1900-01-01` 版本。用戶端會手動建構
  要求封套，並 `exchange` 透過 SDK 傳輸的
- **方法傳送。.** 複本與閘道
  兩個複本在同一個 JVM 中執行，並共用購物籃
  儲存區，以及用來封裝多輪要求狀態的金鑰。若是由
  獨立程序組成的叢集，就需要資料庫和設定好的共用金鑰。
- **閘道是範例程式碼，不屬於 SDK。.** 未涵蓋的項目 (`input_required`),
  `subscriptions/listen`多輪要求
  以及資源雖受 SDK 支援，但本課程並未使用
- **，因此測試不會檢查它們。.** 不支援
  ([Java SDK 2.2.0 不支援 Tasks 擴充功能](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [伺服器](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  用戶端
- **此範例不宣稱支援擴充功能。.** API 穩定性
- **在 3.0 版之前，新式 API 可能會在次要版本中變更。.** 暫存目錄
  `%TEMP%\mcp-for-beginners-17-java`Tomcat 會在

## 下建立空的暫存目錄。執行後可將其刪除。

遷移差異
以下是相較於採用 2025-11-25 修訂版的 Java 伺服器所做的變更。
[來源：](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[Java SDK 2.2.0 版本資訊](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[變更記錄 (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[MCP Server (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
MCP Client [以及](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
規格變更記錄
[如需 2.x 系列內部的 API 變更，請參閱](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **MIGRATION-2.0.md.** 選擇 API
  `io.modelcontextprotocol.server.McpServer`採用 2025-11-25 時期 API 的伺服器會使用舊版
  `io.modelcontextprotocol.modern.server.McpServer`。此伺服器使用
  。選擇通訊協定的方式是
- **選擇套件；不會自動切換。.** 交握 `initialize` 這些 `notifications/initialized` 與
  交換已取消。新式伺服器會以不支援版本 `initialize` 錯誤拒絕
  。用戶端會呼叫 `server/discover`，或直接傳送要求。
- **能力與版本.** 這些項目先前會在每個連線中協商一次。現在
  每個要求都會在 `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`中攜帶這些項目，以及
  `clientInfo`).
- **工作階段.** 不再有 `Mcp-Session-Id` 標頭，也沒有逐工作階段的狀態。
  伺服器不會傳送工作階段標頭。狀態會存放在由伺服器核發、
  並與呼叫端綁定的控制代碼中。
- **HTTP 標頭.** 用戶端會傳送 `Mcp-Method` 和 `Mcp-Name`，而伺服器會
  檢查它們是否與本文相符。
- **目錄.** 在伺服器上註冊的規格已由
  您實作的儲存庫取代，例如 `McpSyncToolRepository`，並附有快取
  提示。
- **伺服器對用戶端的要求.** 取樣、引出、roots 和 ping 已
  由 `input_required` 結果取代。Roots、取樣和記錄功能已
  棄用。

舊版無狀態選項 (`McpStatelessSyncServer` 搭配
`HttpServletStatelessServerTransport`) 並非 2026-07-28 通訊協定。它仍會
使用 2025-11-25 及更早的修訂版。2.2.0 版本資訊指出，新式
套件之所以存在，是「為了區分此『新式、無狀態』通訊協定與
『舊版、無狀態』實作」。若您使用 Spring AI 2.1.0，請明確選擇
`MODERN` 模式；舊版預設值不會讓伺服器符合
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->