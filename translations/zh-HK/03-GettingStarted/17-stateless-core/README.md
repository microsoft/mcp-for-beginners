# 無狀態請求與明確控制代號

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

在伺服器 A 建立購物籃，然後在伺服器 B 新增文件。一般的
輪詢閘道會在沒有黏性路由的情況下交替傳送請求。購物籃是
應用程式資料，而非通訊協定工作階段。

## 學習目標

- 透過 STDIO 探索伺服器，並選擇支援的通訊協定修訂版本。
- 傳送獨立的請求中繼資料及相符的 HTTP 路由標頭。
- 在呼叫之間傳遞由伺服器產生的控制代號，並在每次使用時進行授權。
- 以允許清單中的文件引數取代 Roots。
- 觀察 `resultType`、私密快取提示，以及線上的版本錯誤。

## 先決條件

完成 [你的第一個伺服器](../01-first-server/README.md) 及
[你的第一個用戶端](../02-client/README.md)。選擇一個本機實作：

| 語言 | 執行環境 | 指定版本的 SDK | 操作指引 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 解決方案](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | 模組化套件 2.4.0；Node 配接器 2.1.2 | [TypeScript 解決方案](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404， `net10.0` | `ModelContextProtocol` 以及 ASP.NET Core 整合 2.4.1 | [C# 解決方案](solution/dotnet/README.md) |
| Java | Temurin JDK 25.0.5.1+2、Maven 3.9.x | `io.modelcontextprotocol.sdk:mcp` 2.2.0 (現代 API) | [Java 解決方案](solution/java/README.md) |
| Rust | Rust 1.100.1，edition 2024 | `rmcp` 3.12.1 | [Rust 解決方案](solution/rust/README.md) |

不需要雲端資源、模型 API 或私人憑證。首批
穩定且提供支援的 SDK 版本記錄於
[支援版本下限表](../../working/mcp-2026-07-28-migration.md#sdk-support).
這些範例指定使用較新的儲存庫目標版本，而非降級至這些
最低版本。五個伺服器均通過相同的 `test_protocol.py` 及
`test_transcript.py` 線上檢查。Java 和 Rust 移植版只涵蓋核心
交換流程：探索、每個請求的 `_meta`, `-32022`、有序的 `tools/list`,
及購物籃控制代號。其 README 列出未涵蓋的內容。

## 執行練習

在你選擇的解決方案資料夾中，按照其設定指令操作。先執行用戶端：
它會啟動真正的 STDIO 伺服器並探測探索功能，而非假設指定套件版本就能證明相容性。在 HTTP 模式下，在一個終端機中啟動伺服器，
然後在另一個終端機中執行用戶端
並在另一個終端機執行用戶端 `--url http://127.0.0.1:8017/mcp` 。

HTTP 程式會在一個程序中啟動兩個獨立的 MCP 監聽器和一個閘道。
兩個監聽器共用一個有容量上限的應用程式儲存區。程式會輸出：

```json
{"url":"http://127.0.0.1:8017/mcp"}
```

用戶端會建立購物籃，並將不可預測的 `basket_id` 傳遞至
`add_document` 並附有 `document: "guide"`。輸出包含 `guide`；Python 亦會
輸出 `Created on A; continued on B` (可以反轉順序).
通訊協定測試會確認，在每種語言中，建立和延續操作都會到達不同的
複本。

每個 HTTP 請求都會帶有 `Mcp-Method`, `MCP-Protocol-Version`，而且在
`tools/call`, `Mcp-Name`的情況下亦會帶有。閘道會保留這些標頭；SDK 會檢查
它們是否與 JSON-RPC 封套相符。中繼資料包含通訊協定版本、用戶端
能力，以及用戶端資訊；這些資料會隨每個 <strong>每一個</strong> 呼叫一同傳送。

## 重要界線

> [!WARNING]
> 公開字串 `Bearer local-alice` 和 `Bearer local-bob` 只是教學用的
> 身分識別，並非正式環境的驗證資料。任何知道這些字串的本機使用者都可以冒充任一身分。所有監聽器只會綁定至迴圈位址、限制 Host，
> 並只接受
> 的 Origin 標頭，適用於 `http` 或 `localhost` 。 `127.0.0.1`.
> 空白、格式錯誤及其他 Origin 都會被拒絕。請勿公開或轉送
> 這些端點。

STDIO 程序邊界會提供固定身分 `local-process`.
既非 `clientInfo` 亦非工具引數可以確立身分。未知的
HTTP 教學憑證會在 SDK 處理常式執行前遭到拒絕。

購物籃屬於其建立者，五分鐘後到期，而且只包含允許清單中的文件索引鍵。其他身分無法使用它。請將
視為領取票，而非通往他人購物籃的鑰匙：它會告訴
`basket_id` 伺服器你指的是哪個購物籃，但不能證明你有權使用它。
伺服器每次呼叫時都會檢查呼叫者的身分是否為購物籃擁有者。
並非可開啟的路徑，而是未知索引鍵。重複新增不會產生
`../private.txt`
重複項目。儲存區最多容納 100 個有效購物籃，並會在重新啟動時清空。
此範例

並 <strong>非</strong> 分散式持久性範例：不同程序需要使用具備原子授權和更新功能的共用資料庫。控制代號建立操作
並非冪等；如果回應狀態不明，請勿盲目重試。
觀察相容性、快取與失敗

## 正常結果會帶有

。探索 `resultType: "complete"`清單結果會公開/SDK 快取提示；本練習將工具清單維持在
。本練習不會實作快取，也不會聲稱快取命中 `ttlMs: 0`,
`cacheScope: "private"`具有隔離性。切勿只因方法
名稱相同，就共用呼叫者專屬的快取資料。
測試會在全新的 STDIO 程序中傳送不支援的修訂版本，並預期收到

，然後示範版本遭拒後仍可傳送有效的 HTTP 請求。
`-32022`Python 用戶端亦會直接示範這種唯讀復原方式。
TypeScript 自動協商只允許
；C `2026-07-28`會指定該修訂版本。# 兩者都不會在無提示的情況下退回舊版交握方式。
相同的測試亦會檢查工具排序是否穩定、是否缺少中繼資料

或標頭名稱不相符 (`-32602`),
、私有擁有權、不允許的文件 (`-32020`)索引鍵、重複新增，以及實際 SDK 用戶端的 HTTP 中繼資料。透明的
測試記錄器會轉送至真正的 SDK 伺服器；它不會以模擬 MCP 伺服器取代實際伺服器。分開傳送的分塊請求會直接經由
閘道，而不經過記錄器。緩衝請求時，TypeScript
閘道會移除傳入的訊框標頭，讓
為下一個躍點建立訊框。
Inspector 與來源資料 `fetch` 使用各語言 README 中 Inspector 2.18.0 的指令。明確選擇現代模式

## ：Inspector 預設使用舊版模式。

應顯示
並且 `tools/list` 會傳回控制代號。
`create_basket` Inspector 指令會啟動新的 STDIO 程序，因此控制代號不會在不同 CLI 呼叫之間保留。此流程請使用 SDK 用戶端或測試。 `add_document`; `tools/call create_basket` 有依據的 API 來源：
及
版本

來源

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/session.py` 來源
  `src/mcp/server/mcpserver/server.py`
  ([請參閱](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)).
- `modelcontextprotocol/typescript-sdk@v2.4.0:docs/migration/support-2026-07-28.md`
  ([版本規則](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/stateless/stateless.md`
  ([及](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/stateless/stateless.md)).

已棄用功能登記冊 [記錄的執行結果及限制載於](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
遷移報告 [下一步](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
繼續學習 [多輪使用者輸入](../../working/mcp-2026-07-28-migration.md).

## 、返回

模組學習路徑 [，或研究](../18-multi-round-trip/README.md),
直接連接供應商的用戶端 [以整合模型。](../README.md#your-learning-path)完成
[你的第一個用戶端](../03-llm-client/README.md) 。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->