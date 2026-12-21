# 無狀態請求及明確控制代碼

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

在伺服器 A 建立購物籃，然後在伺服器 B 加入文件。純粹的
輪替閘道會交替轉送請求，沒有黏性路由。購物籃是
應用程式資料，而非通訊協定工作階段。

## 學習目標

- 透過 STDIO 探索伺服器，並選取支援的通訊協定修訂版本。
- 傳送獨立的請求中繼資料及相符的 HTTP 路由標頭。
- 在呼叫之間傳遞由伺服器簽發的控制代碼，並授權每次使用。
- 以允許清單中的文件引數取代 Roots。
- 查看 `resultType`、私有快取提示及線上版本錯誤。

## 先決條件

完成 [你的第一個伺服器](../01-first-server/README.md) 及
[你的第一個用戶端](../02-client/README.md)。選擇一個本機實作：

| 語言 | 執行環境 | 固定版本的 SDK | 操作指引 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 解決方案](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | 模組化套件 2.4.0；Node 配接器 2.1.2 | [TypeScript 解決方案](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404， `net10.0` | `ModelContextProtocol` 以及 ASP.NET Core 整合 2.4.1 | [C# 解決方案](solution/dotnet/README.md) |
| Java | Temurin JDK 25.0.5.1+2、Maven 3.9.x | `io.modelcontextprotocol.sdk:mcp` 2.2.0 (現代 API) | [Java 解決方案](solution/java/README.md) |
| Rust | Rust 1.100.1，edition 2024 | `rmcp` 3.12.1 | [Rust 解決方案](solution/rust/README.md) |

無需雲端資源、模型 API 或私有憑證。首批
穩定支援的 SDK 版本已記錄於
[支援版本表](../../working/mcp-2026-07-28-migration.md#sdk-support).
這些範例固定使用較新的程式碼庫目標版本，而非降級至上述
最低版本。全部五個伺服器均通過相同的 `test_protocol.py` 及
`test_transcript.py` 線上檢查。Java 和 Rust 移植版只涵蓋核心
交換：探索、每個請求的 `_meta`, `-32022`、有序的 `tools/list`,
以及購物籃控制代碼。各自的 README 列出未涵蓋的內容。

## 執行練習

在你選擇的解決方案資料夾中，按照其中的設定指令操作。先執行用戶端：
它會啟動真正的 STDIO 伺服器並探測探索功能，而非假設固定套件版本便代表相容。在 HTTP 模式下，於一個終端機啟動伺服器，
然後在另一個終端機執行用戶端，
並在另一個終端機執行用戶端，指令為 `--url http://127.0.0.1:8017/mcp` 。

HTTP 程式會在同一個程序中啟動兩個獨立的 MCP 監聽器及一個閘道。兩個監聽器共用一個有容量上限的應用程式儲存區。程式會輸出：
用戶端會建立購物籃，並將不可預測的

```json
{"url":"http://127.0.0.1:8017/mcp"}
```

用戶端會建立購物籃，並將不可預測的 `basket_id` 傳送至
`add_document` ，並附上 `document: "guide"`。輸出包含 `guide`；Python 亦會
輸出 `Created on A; continued on B` (操作次序可以互換).
通訊協定測試會確認，所有語言中，建立及後續操作都會送達不同的複本。
通訊協定測試會確認，所有語言中，建立及後續操作都會送達不同的複本。

每個 HTTP 請求都會帶有 `Mcp-Method`, `MCP-Protocol-Version`，以及在
`tools/call`, `Mcp-Name`的情況下。閘道會保留這些標頭；SDK 會檢查
它們是否與 JSON-RPC 封套相符。中繼資料包含通訊協定版本、用戶端能力及用戶端資訊，並會在
上提供 <strong>每個</strong> 呼叫。

## 重要限制

> [!WARNING]
> 公開字串 `Bearer local-alice` 及 `Bearer local-bob` 只是教學用的
> 身分識別，並非用於正式環境的驗證方式。任何知道這些字串的本機使用者都可以冒充任一身分。所有監聽器都繫結至 loopback、限制 Host，
> 而且只接受
> 用於 `http` 或 `localhost` 的 Origin 標頭。 `127.0.0.1`.
> 空白、格式錯誤及其他 Origin 都會遭拒。請勿公開或透過通道轉送這些端點。
> 空白、格式錯誤及其他 Origin 都會遭拒。請勿公開或透過通道轉送這些端點。

STDIO 程序邊界會提供固定身分 `local-process`.
無論是 `clientInfo` 還是工具引數，都無法確立身分。未知的 HTTP 教學憑證會在 SDK 處理常式執行前遭拒。
未知的 HTTP 教學憑證會在 SDK 處理常式執行前遭拒。

購物籃屬於建立者，五分鐘後過期，而且只包含允許清單中的文件鍵。其他身分無法使用該購物籃。你可以把
想成領取票，而非開啟他人購物籃的鑰匙：它會告訴
`basket_id` 伺服器你指的是哪個購物籃，但不能證明你有權使用它。
伺服器會在每次呼叫時檢查呼叫者的身分是否與購物籃擁有人相符。
伺服器會在每次呼叫時檢查呼叫者的身分是否與購物籃擁有人相符。
`../private.txt`
並非可供開啟的路徑，而是未知的鍵。重複加入不會建立重複項目。儲存區最多可容納 100 個仍有效的購物籃，並會在重新啟動時清空。
儲存區最多可容納 100 個仍有效的購物籃，並會在重新啟動時清空。

這 <strong>並非</strong> 分散式持久性範例：不同程序需要共用資料庫，以原子方式進行授權及更新。控制代碼建立操作
並非冪等操作；若回應狀態不明，請勿盲目重試。
並非冪等操作；若回應狀態不明，請勿盲目重試。

## 觀察相容性、快取及失敗情況

正常結果會帶有 `resultType: "complete"`。探索/清單結果會顯示
SDK 快取提示；本練習會將工具清單維持在 `ttlMs: 0`,
`cacheScope: "private"`。本練習不會實作快取，亦不會聲稱快取命中
具有隔離性。切勿只因方法
名稱相同，就共用呼叫者專屬的快取資料。

測試會在全新的 STDIO 程序中傳送不支援的修訂版本，並預期收到
`-32022`，然後示範在版本遭拒後傳送有效的 HTTP 請求。
Python 用戶端亦會直接示範這種唯讀復原方式。
TypeScript 自動協商只允許 `2026-07-28`；C# 則固定使用該修訂版本。
沒有任何實作會靜默退回舊式交握。

相同的測試亦會檢查工具順序是否穩定、缺少中繼資料 (`-32602`),
命名標頭不相符 (`-32020`)、擁有權是否保密、不允許的文件
鍵、重複加入，以及實際 SDK 用戶端的 HTTP 中繼資料。透明的測試記錄器會轉送至真正的 SDK 伺服器；它並不
會以模擬 MCP 伺服器取代真正伺服器。分開的分塊請求會在不經記錄器的情況下直接通過閘道。緩衝請求時，TypeScript
閘道會移除傳入的分框標頭，讓
閘道會移除傳入的分框標頭，讓
下一個躍點使用 `fetch` 下一個躍點使用

## Inspector 及來源依據

使用各語言 README 中的 Inspector 2.18.0 指令。明確選擇現代模式，
因為 Inspector 預設使用舊式模式。 `tools/list` 應會顯示
`create_basket` 及 `add_document`; `tools/call create_basket` 會傳回控制代碼。
Inspector 指令會啟動新的 STDIO 程序，因此控制代碼不會在不同 CLI 呼叫之間保留。要執行該流程，請使用 SDK 用戶端或測試。
要執行該流程，請使用 SDK 用戶端或測試。

有根據的 API 來源：

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/session.py` 以及
  `src/mcp/server/mcpserver/server.py`
  ([版本](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)).
- `modelcontextprotocol/typescript-sdk@v2.4.0:docs/migration/support-2026-07-28.md`
  ([原始碼](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/stateless/stateless.md`
  ([原始碼](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/stateless/stateless.md)).

請參閱 [版本規則](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
及 [已棄用功能登記冊](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
已記錄的執行結果及限制載於 [遷移報告](../../working/mcp-2026-07-28-migration.md).

## 下一步

繼續學習 [多輪使用者輸入](../18-multi-round-trip/README.md),
返回 [模組學習路徑](../README.md#your-learning-path)，或研習
[直接供應商用戶端](../03-llm-client/README.md) 以整合模型。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->