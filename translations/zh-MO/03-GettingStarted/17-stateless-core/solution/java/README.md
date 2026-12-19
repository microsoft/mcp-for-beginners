# 使用 Java 的無狀態核心

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

學習探索、每個請求的中繼資料、明確控制代碼，以及跨副本
授權，並使用官方 MCP Java SDK。請閱讀
[課程及僅限本機的身份警告](../../README.md) 然後再執行 HTTP
模式。

此移植版本只使用 SDK 的現代 API， `io.modelcontextprotocol.modern`。它
不使用舊版 `io.modelcontextprotocol.server` 及
`io.modelcontextprotocol.client` 套件或 Spring。其行為與 Python、
TypeScript 和 C# 解決方案一致，並通過相同的語言中立測試。

## 先決條件及設定

使用 Eclipse Temurin JDK 25.0.5.1+2、Apache Maven 3.9.x，以及 Python 3.13.17 來執行
標準程式庫測試執行器。在此目錄中：

```powershell
mvn -B -ntp clean verify
```

這會使用 `--release 25`進行編譯、執行三項 JUnit 測試，並建立兩個
可執行 JAR： `target\server.jar` 及 `target\client.jar`。編譯會將
警告視為錯誤。

指定版本如下：

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` 以及 Jackson 3 JSON
  映射器).
- `tomcat-embed-core` 11.0.29，這是執行 SDK 的 servlet 容器
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20，它會將日誌寫入 stderr，確保 STDIO 保持乾淨。
- JUnit 6.1.3。

SDK 本身會引入 `reactor-core` 3.9.0-RC1，這是
`mcp-core` 2.2.0 所指定的版本。此範例不會覆寫此版本。

原始程式檔位於 `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` 包含兩個工具及共用的籃子儲存區：
  由伺服器發出並綁定至呼叫者的控制代碼、300 秒的有效期，以及
  最多 100 個籃子的限制。
- `StatelessServer.java` 會在 STDIO 上執行一個 SDK `McpServer` ，或透過 `--http`
  在閘道後方執行兩個 Tomcat 副本。
- `LocalBoundary.java` 是一個 servlet 篩選器，會檢查 Origin、Host 及
  教學用權杖。它會透過傳輸
  內容將呼叫者傳遞給 SDK。
- `Gateway.java` 是一個輪詢式 HTTP 閘道，會在每個回應中加入 `X-Replica` 標頭
  。
- `StatelessClient.java` 是 SDK 用戶端：探索、不支援版本
  探測、快取提示，以及可在另一個副本上繼續使用的控制代碼。

## 執行

```powershell
java -jar target\client.jar
```

用戶端會透過 STDIO 啟動 `target\server.jar` 並輸出：

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

用戶端會固定使用該修訂版本並執行實際探索，不會採用舊版
回退方案。

如要使用 HTTP，請讓此伺服器保持執行：

```powershell
java -jar target\server.jar --http
```

它會輸出 `{"url":"http://127.0.0.1:8017/mcp"}`。使用 `--port 0` 選擇一個
可用連接埠。在另一個終端機中：

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

預期會看到 `Created on A; continued on B` (或 `B` 然後 `A`) 及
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
- **通訊協定測試:** 五項測試全部通過。
- **對話記錄測試:** 一項測試通過，重播
  共用線上對話記錄的全部九個步驟。
- **檢查器:** 列出兩個工具，順序如下： `create_basket` 然後
  `add_document`.

測試會自行啟動及停止伺服器。API 來源及證據
限制請參閱 [課程](../../README.md#inspector-and-source-provenance).

## Java SDK 在此處的功能與限制

SDK 負責通訊協定核心。此範例依賴 SDK 處理以下項目：

- `server/discover` 以及每個請求的 `_meta` 封套。沒有
  `_meta` 的請求會收到 Invalid Params (`-32602`)。不支援的版本會收到
  `-32022`，並在其中列出支援的版本 `data.supported`.
- 快取提示。 `ToolsFeature.ofSync` 預設 `tools/list` 為 `ttlMs=0` 及
  `cacheScope=private`。儲存庫會按固定順序傳回工具。
- 檢查 `Mcp-Method` 及 `Mcp-Name` 標頭是否與本文相符；若
  `-32020` 不相符則會回報錯誤。
- 根據各工具的輸入及輸出結構描述，驗證工具引數及結構化結果。
  及輸出結構描述。
- 透過 `DefaultServerTransportSecurityValidator`.
- 檢查 Host 標頭。使用 HTTP 時，不會有工作階段標頭。每個請求都會獨立處理，因此
  閘道可以將請求傳送至任一副本。

此範例自行加入部分功能，亦有部分功能尚未實作：

- **Origin 驗證.** 本課程只接受 `http` 用於
  `localhost` 或 `127.0.0.1`的 Origin；空白及非迴送位址的 Origin 會收到 403。
- **呼叫者身份.** 將 bearer 權杖對應至呼叫者的程式碼屬於範例程式碼，並且
  只接受兩個已說明的本機教學用權杖。SDK 提供
  `contextExtractor` 將呼叫者傳遞給工具的掛接點。使用 STDIO 時
  沒有標頭，因此呼叫者會是 `local-process`.
- **不支援版本的探測.** SDK 用戶端一律會傳送自己的通訊協定
  版本。用戶端會手動建立 `1900-01-01` 請求封套，並
  透過 SDK 傳輸的 `exchange` 方法傳送。
- **副本及閘道.** 兩個副本在同一個 JVM 中執行，並共用籃子
  儲存區，以及用於封裝多次往返請求狀態的金鑰。若要使用多個
  獨立程序，則需要資料庫及已設定的共用金鑰。此閘道是範例程式碼，並非 SDK 的一部分。
  閘道是範例程式碼，並非 SDK 的一部分。
- **未測試.** 多次往返請求 (`input_required`),
  `subscriptions/listen`，而 SDK 支援資源，但本課程不會使用這些功能，
  因此測試不會檢查它們。
- **不支援.** Java SDK 2.2.0 不支援 Tasks 擴充功能
  ([伺服器](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [用戶端](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  此範例不聲稱支援擴充功能。
- **API 穩定性.** 在 3.0 版推出之前，現代 API 可能會在次要版本中變更。
- **暫存目錄.** Tomcat 會在
  `%TEMP%\mcp-for-beginners-17-java`下建立空白暫存目錄。執行後可以將它們刪除。

## 遷移差異

以下列出從使用 2025-11-25 修訂版本編寫的 Java 伺服器所作的變更。
資料來源：
[Java SDK 2.2.0 版本說明](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[變更記錄](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[MCP 伺服器 (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[MCP 用戶端 (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
以及 [規格變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
如需 2.x 系列中的 API 變更，請參閱
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **選擇 API.** 使用 2025-11-25 時期伺服器的版本會採用舊版
  `io.modelcontextprotocol.server.McpServer`。此伺服器則使用
  `io.modelcontextprotocol.modern.server.McpServer`。選擇通訊協定時，
  要選擇套件；不會自動切換。
- **交握.** 和 `initialize` 的 `notifications/initialized` 交換已
  刪除。現代伺服器會拒絕 `initialize` 並回報不支援版本
  錯誤。用戶端會呼叫 `server/discover`，或直接傳送請求。
- **功能及版本.** 這些項目過去會在每個連線中協商一次。現在
  每個請求都會在 `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`及
  `clientInfo`).
- **工作階段.** 不再有 `Mcp-Session-Id` 標頭，也沒有工作階段狀態。
  伺服器不會傳送工作階段標頭。狀態會儲存在由伺服器發出、
  並綁定至呼叫者的控制代碼中。
- **HTTP 標頭.** 用戶端會傳送 `Mcp-Method` 及 `Mcp-Name`，而伺服器會
  將它們與本文內容核對。
- **目錄.** 在伺服器上註冊的規格會改為使用
  由你實作的儲存庫，例如 `McpSyncToolRepository`，並提供快取
  提示。
- **伺服器至用戶端的請求.** 取樣、引導、根目錄及 ping 會
  改為使用 `input_required` 結果。根目錄、取樣及記錄功能已
  棄用。

舊版無狀態選項 (`McpStatelessSyncServer` 配合
`HttpServletStatelessServerTransport`) 並非 2026-07-28 通訊協定。它仍然
支援 2025-11-25 及更早的修訂版本。2.2.0 版本說明指出，現代
套件的存在是「為了區分這個『現代無狀態』通訊協定與
『舊版無狀態』實作」。如果你使用 Spring AI 2.1.0，請明確選擇
`MODERN` 模式；舊版預設值並不會令伺服器符合
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->