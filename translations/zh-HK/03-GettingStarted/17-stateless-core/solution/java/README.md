# 以 Java 實作的無狀態核心

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

探索服務探索、每個請求的中繼資料、明確控制代碼，以及跨副本
授權，並使用官方 MCP Java SDK。請閱讀
[課程及僅限本機使用的身分識別警告](../../README.md) 再執行 HTTP
模式。

此移植只使用 SDK 的現代 API， `io.modelcontextprotocol.modern`。它
不使用舊版 `io.modelcontextprotocol.server` 和
`io.modelcontextprotocol.client` 套件或 Spring。其行為與 Python、
TypeScript 和 C# 解決方案相同，並通過相同的語言中立測試。

## 先決條件和設定

使用 Eclipse Temurin JDK 25.0.5.1+2、Apache Maven 3.9.x，以及 Python 3.13.17 作為
標準程式庫測試執行器。在此目錄中：

```powershell
mvn -B -ntp clean verify
```

這會以 `--release 25`編譯、執行三個 JUnit 測試，並建置兩個
可執行 JAR： `target\server.jar` 及 `target\client.jar`。編譯會將
警告視為錯誤。

固定版本如下：

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` 以及 Jackson 3 JSON
  映射器).
- `tomcat-embed-core` 11.0.29，執行 SDK 的 servlet 容器
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20，會記錄到 stderr，確保 STDIO 保持乾淨。
- JUnit 6.1.3。

SDK 本身會引入 `reactor-core` 3.9.0-RC1，這是
`mcp-core` 2.2.0 宣告的版本。此範例不會覆寫它。

原始程式檔位於 `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` 包含兩個工具和共用籃子儲存區：
  由伺服器發出並繫結至呼叫者的控制代碼、300 秒到期時間，以及
  最多 100 個籃子。
- `StatelessServer.java` 會在 STDIO 上執行一個 SDK `McpServer` ，或使用 `--http`
  執行兩個 Tomcat 副本，並置於閘道後方。
- `LocalBoundary.java` 是一個 servlet 篩選器，會檢查 Origin、Host 和
  教學用 token。它會透過傳輸
  context 將呼叫者傳給 SDK。
- `Gateway.java` 是一個 round-robin HTTP 閘道，會在每個回應加入 `X-Replica` 標頭
  。
- `StatelessClient.java` 是 SDK 用戶端：服務探索、不支援版本的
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

用戶端固定指定修訂版本並執行真正的服務探索，不設舊版
後備方案。

如要使用 HTTP，請讓此伺服器保持執行：

```powershell
java -jar target\server.jar --http
```

它會輸出 `{"url":"http://127.0.0.1:8017/mcp"}`。使用 `--port 0` 以選擇
可用連接埠。在另一個終端機中：

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

預期 `Created on A; continued on B` (或 `B` 然後 `A`) 和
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

預期：

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **協定測試:** 五個測試全部通過。
- **記錄測試:** 一個測試通過，重播
  共用線路記錄的全部九個步驟。
- **Inspector:** 列出兩個工具，順序如下： `create_basket` 然後
  `add_document`.

測試會自行啟動及停止伺服器。API 來源及證據
限制詳見 [課程](../../README.md#inspector-and-source-provenance).

## Java SDK 在此處的功能與限制

SDK 負責協定核心。此範例依賴它處理：

- `server/discover` 及每個請求的 `_meta` 封套。沒有
  `_meta` 的請求會得到 Invalid Params (`-32602`)。不支援的版本會得到
  `-32022`，並列出支援的版本 `data.supported`.
- 快取提示。 `ToolsFeature.ofSync` 預設值 `tools/list` 為 `ttlMs=0` 及
  `cacheScope=private`。此儲存庫會以固定順序傳回工具。
- 檢查 `Mcp-Method` 及 `Mcp-Name` 標頭是否與本文相符，不符時會以
  `-32020` 回應。
- 根據各工具的輸入
  及輸出結構描述驗證工具引數和結構化結果。
- 透過 `DefaultServerTransportSecurityValidator`.
- 檢查 Host 標頭。
  使用 HTTP 時不設工作階段標頭。每個請求都會獨立處理，因此

閘道可將請求傳送至任何一個副本。

- **Origin 驗證.** 本課程只接受 `http` 作為
  `localhost` 或 `127.0.0.1`來源；空白及非回送位址的來源會收到 403。
- **呼叫者身分識別.** Bearer token 至呼叫者的對應是範例程式碼，而且
  只接受文件所述的兩個本機教學用 token。SDK 提供
  `contextExtractor` hook，將呼叫者傳給工具。使用 STDIO 時
  沒有標頭，因此呼叫者是 `local-process`.
- **不支援版本探測.** SDK 用戶端總是傳送自己的協定
  版本。用戶端會手動建構 `1900-01-01` 請求封套，並
  透過 SDK 傳輸的 `exchange` 方法傳送。
- **副本和閘道.** 兩個副本在同一個 JVM 中執行，並共用籃子
  儲存區及用來密封多次往返請求狀態的金鑰。若要部署由
  獨立程序組成的叢集，則需要資料庫和已設定的共用金鑰。
  閘道是範例程式碼，並非 SDK 的一部分。
- **未測試.** 多次往返請求 (`input_required`),
  `subscriptions/listen`，SDK 支援資源，但本課程並未使用
  ，因此測試不會檢查它們。
- **不支援.** Java SDK 2.2.0 不支援 Tasks 擴充功能
  ([伺服器](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [用戶端](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  此範例不宣稱支援擴充功能。
- **API 穩定性.** 在 3.0 之前，現代 API 可能會在次要版本中變更。
- **暫存目錄.** Tomcat 會在
  `%TEMP%\mcp-for-beginners-17-java`下建立空的暫存目錄。執行後可將其刪除。

## 遷移差異

以下是相較於以 2025-11-25 修訂版本編寫的 Java 伺服器所作的變更。
來源：
[Java SDK 2.2.0 版本說明](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[CHANGELOG](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[MCP 伺服器 (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[MCP 用戶端 (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
以及 [規格變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
如需 2.x 系列內部的 API 變更，請參閱
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **選擇 API.** 以 2025-11-25 修訂版本為基礎的伺服器會使用舊版
  `io.modelcontextprotocol.server.McpServer`。此伺服器使用
  `io.modelcontextprotocol.modern.server.McpServer`。你可透過
  選擇套件來選擇協定；不會自動切換。
- **握手.** 此 `initialize` 和 `notifications/initialized` 交換已
  移除。現代伺服器會以不支援版本 `initialize` 錯誤拒絕
  。用戶端會呼叫 `server/discover`，或直接傳送請求。
- **功能和版本.** 這些內容以前會在每個連線中協商一次。現在
  每個請求都會在 `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`中攜帶它們，並且
  `clientInfo`).
- **工作階段.** 不再有 `Mcp-Session-Id` 標頭，也沒有每個工作階段的狀態。
  伺服器不會傳送工作階段標頭。狀態儲存在伺服器發出並繫結至呼叫者的控制代碼中。
  HTTP 標頭
- **用戶端會傳送.** 及 `Mcp-Method` ，而伺服器會 `Mcp-Name`根據本文進行檢查。
  目錄
- **在伺服器上註冊的規格，現在由.** 你實作的儲存庫取代，例如
  ，並帶有快取 `McpSyncToolRepository`提示。
  伺服器至用戶端請求
- **Sampling、elicitation、roots 和 ping 現在由.** 取代
  結果。Roots、sampling 和 logging 已 `input_required` 棄用。
  舊版無狀態選項

搭配 (`McpStatelessSyncServer` 並非 2026-07-28 協定。它仍然
`HttpServletStatelessServerTransport`) 使用 2025-11-25 及更早的修訂版本。2.2.0 版本說明指出，現代
套件存在的目的，是「將此『現代、無狀態』協定與
『舊版、無狀態』實作區分」。如果你使用 Spring AI 2.1.0，請明確選擇
模式；舊版預設值不會令伺服器符合
`MODERN` 2026-07-28。
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->