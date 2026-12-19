# 無狀態核心，採用 Java

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

了解探索、每個請求的中繼資料、明確控制代碼，以及跨副本
授權，並使用官方 MCP Java SDK。請先閱讀
[課程及僅限本機的身分警告](../../README.md) 再執行 HTTP
模式。

此移植版本只使用 SDK 的現代 API， `io.modelcontextprotocol.modern`。它
不使用舊版 `io.modelcontextprotocol.server` 和
`io.modelcontextprotocol.client` 套件或 Spring。它與 Python、
TypeScript 和 C# 方案行為一致，並通過相同的語言中立測試。

## 先決條件和設定

使用 Eclipse Temurin JDK 25.0.5.1+2、Apache Maven 3.9.x，以及 Python 3.13.17 來執行
標準程式庫測試執行器。在此目錄中：

```powershell
mvn -B -ntp clean verify
```

這會使用 `--release 25`編譯、執行三個 JUnit 測試，並建置兩個
可執行 JAR： `target\server.jar` 以及 `target\client.jar`。編譯會將
警告視為錯誤。

版本固定如下：

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` 加上 Jackson 3 JSON
  對應程式).
- `tomcat-embed-core` 11.0.29，即執行 SDK 的 servlet 容器
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20，會將記錄寫到 stderr，確保 STDIO 保持乾淨。
- JUnit 6.1.3。

SDK 本身會引入 `reactor-core` 3.9.0-RC1，這是
`mcp-core` 2.2.0 宣告的版本。此範例不會覆寫它。

原始程式檔位於 `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` 有兩個工具及共用的 basket store：
  由伺服器簽發並綁定呼叫者的控制代碼、300 秒到期時間，以及
  100 個 basket 的上限。
- `StatelessServer.java` 會在 STDIO 上執行一個 SDK `McpServer` ，或使用 `--http`
  在閘道後方執行兩個 Tomcat 副本。
- `LocalBoundary.java` 是 servlet 篩選器，會檢查 Origin、Host 及
  教學用 token。它會透過傳輸
  context 將呼叫者傳給 SDK。
- `Gateway.java` 是輪詢式 HTTP 閘道，會為每個回應加入一個 `X-Replica` 標頭
  。
- `StatelessClient.java` 是 SDK 用戶端：探索、不支援版本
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

用戶端會固定修訂版本並進行實際探索，不設舊版
備用方案。

如要使用 HTTP，請讓此伺服器保持執行：

```powershell
java -jar target\server.jar --http
```

它會輸出 `{"url":"http://127.0.0.1:8017/mcp"}`。使用 `--port 0` 來選擇一個
可用連接埠。在另一個終端機中：

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

預期會看到 `Created on A; continued on B` (或 `B` 然後 `A`) 以及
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
- **對話紀錄測試:** 一個測試通過，重播
  共用線上對話紀錄的全部九個步驟。
- **檢查器:** 列出兩個工具，順序如下： `create_basket` 然後
  `add_document`.

測試會自行啟動及停止伺服器。API 來源及證據
限制載於 [課程](../../README.md#inspector-and-source-provenance).

## Java SDK 在此處能做和不能做的事

SDK 負責協定核心。此範例依賴它來處理：

- `server/discover` 以及每個請求的 `_meta` 封套。沒有
  `_meta` 的請求會得到 Invalid Params (`-32602`)。不支援的版本會得到
  `-32022`，並列出支援的版本 `data.supported`.
- 快取提示。 `ToolsFeature.ofSync` 預設為 `tools/list` 至 `ttlMs=0` 及
  `cacheScope=private`。存放庫會以固定順序傳回工具。
- 檢查 `Mcp-Method` 和 `Mcp-Name` 標頭是否與本文相符，如不相符則
  `-32020` 。
- 根據每個工具的輸入
  和輸出結構描述進行驗證。
- 透過 `DefaultServerTransportSecurityValidator`.
- 進行 Host 標頭檢查。使用 HTTP 時不設工作階段標頭。每個請求都會獨立處理，因此
  閘道可將其傳送至任何一個副本。

範例本身會額外實作一些功能，而某些部分則尚未實作：

- **Origin 驗證.** 課程只接受 `http` 用於
  `localhost` 或 `127.0.0.1`；空白及非迴圈本機 Origin 會收到 403。
- **呼叫者身分.** Bearer token 至呼叫者的對應是範例程式碼，而且
  只接受兩個有文件說明的本機教學 token。SDK 提供
  `contextExtractor` 將呼叫者傳給工具的掛鈎。使用 STDIO 時，
  沒有標頭，因此呼叫者為 `local-process`.
- **不支援版本探測.** SDK 用戶端一律會傳送其本身的協定
  版本。用戶端會手動建構 `1900-01-01` 請求封套，並
  透過 SDK 傳輸的 `exchange` 方法傳送。
- **副本和閘道.** 兩個副本在同一個 JVM 中執行，並共用 basket
  儲存區，以及用來封存多輪請求狀態的金鑰。由多個獨立程序組成的
  叢集需要資料庫及已設定的共用金鑰。
  閘道是範例程式碼，並非 SDK 的一部分。
- **未有測試.** 多輪請求 (`input_required`),
  `subscriptions/listen`，以及 SDK 支援的資源，但本
  課程沒有使用，因此測試不會檢查它們。
- **不支援.** Java SDK 2.2.0 不支援 Tasks 擴充功能
  ([伺服器](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [用戶端](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  此範例不聲稱支援擴充功能。
- **API 穩定性.** 現代 API 在 3.0 之前可能會於次要版本中變更。
- **暫存目錄.** Tomcat 會在
  `%TEMP%\mcp-for-beginners-17-java`。執行後可將它們刪除。

## 遷移差異

以下是使用 2025-11-25 修訂版本編寫的 Java 伺服器所需作出的變更。
來源：
[Java SDK 2.2.0 版本資訊](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[CHANGELOG](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[MCP Server (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[MCP Client (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
以及 [規格變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
如需 2.x 系列內部的 API 變更，請參閱
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **選擇 API.** 以 2025-11-25 時期 API 編寫的伺服器會使用舊版
  `io.modelcontextprotocol.server.McpServer`。此伺服器使用
  `io.modelcontextprotocol.modern.server.McpServer`。你要透過
  選擇套件來選擇協定；不會自動切換。
- **握手.** 這項 `initialize` 及 `notifications/initialized` 交換已
  移除。現代伺服器會以不支援版本 `initialize` 錯誤拒絕
  。用戶端會呼叫 `server/discover`，或直接傳送請求。
- **功能和版本.** 這些項目以前會在每個連線中協商一次。現在
  每個請求都會在 `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`中攜帶它們，以及
  `clientInfo`).
- **工作階段.** 已沒有 `Mcp-Session-Id` 標頭，也沒有每個工作階段的狀態。
  伺服器不會傳送工作階段標頭。狀態儲存在由伺服器簽發、
  並綁定呼叫者的控制代碼中。
- **HTTP 標頭.** 用戶端會傳送 `Mcp-Method` 及 `Mcp-Name`，而伺服器會
  檢查它們是否與本文相符。
- **目錄.** 在伺服器上註冊的規格已由
  你實作的存放庫取代，例如 `McpSyncToolRepository`，並附有快取
  提示。
- **伺服器至用戶端請求.** Sampling、elicitation、roots 和 ping 已
  由 `input_required` 結果取代。Roots、sampling 和 logging 已
  棄用。

舊版無狀態選項 (`McpStatelessSyncServer` 配合
`HttpServletStatelessServerTransport`) 並非 2026-07-28 協定。它仍然
使用 2025-11-25 及更早的修訂版本。2.2.0 版本資訊指出，現代
套件的存在「是為了區分這個『現代、無狀態』協定與
『舊版、無狀態』實作」。如果你使用 Spring AI 2.1.0，請明確選取
`MODERN` 模式；舊版預設值不會令伺服器符合
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->