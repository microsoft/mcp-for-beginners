# 無狀態請求與明確控制代碼

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

在伺服器 A 建立購物籃，然後在伺服器 B 新增文件。普通的
輪詢閘道會在沒有黏性路由的情況下交替傳送請求。購物籃是
應用程式資料，而非協定工作階段。

## 學習目標

- 透過 STDIO 探索伺服器，並選擇受支援的協定修訂版本。
- 傳送獨立的請求中繼資料及相符的 HTTP 路由標頭。
- 在呼叫之間傳遞由伺服器簽發的控制代碼，並在每次使用時進行授權。
- 以列入允許清單的文件引數取代 Roots。
- 觀察 `resultType`、私有快取提示及線路上的版本錯誤。

## 先備條件

完成 [你的第一個伺服器](../01-first-server/README.md) 以及
[你的第一個用戶端](../02-client/README.md)。選擇一個本機實作：

| 語言 | 執行環境 | 固定版本的 SDK | 操作說明 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 解決方案](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | 模組化套件 2.4.0；Node 配接器 2.1.2 | [TypeScript 解決方案](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404， `net10.0` | `ModelContextProtocol` 以及 ASP.NET Core 整合 2.4.1 | [C# 解決方案](solution/dotnet/README.md) |
| Java | Temurin JDK 25.0.5.1+2、Maven 3.9.x | `io.modelcontextprotocol.sdk:mcp` 2.2.0 (現代 API) | [Java 解決方案](solution/java/README.md) |
| Rust | Rust 1.100.1，edition 2024 | `rmcp` 3.12.1 | [Rust 解決方案](solution/rust/README.md) |

無需雲端資源、模型 API 或私人憑證。首批
穩定版支援 SDK 的版本記錄於
[支援版本下限表](../../working/mcp-2026-07-28-migration.md#sdk-support).
這些範例固定使用較新的儲存庫目標版本，而非降級至上述
下限版本。五個伺服器均通過相同的 `test_protocol.py` 及
`test_transcript.py` 線路檢查。Java 和 Rust 移植版涵蓋核心
互動而已：探索、每個請求的 `_meta`, `-32022`、排序後的 `tools/list`,
以及購物籃控制代碼。其 README 列出未涵蓋的內容。

## 執行練習

在你選擇的解決方案資料夾中，按照其中的設定指令操作。先執行用戶端：
它會啟動一個真正的 STDIO 伺服器並探測探索功能，而非假設
固定的套件版本就能證明相容性。在 HTTP 模式下，先在一個終端機啟動伺服器，
並在另一個終端機以 `--url http://127.0.0.1:8017/mcp` 執行用戶端。

HTTP 程式會在同一個程序中啟動兩個獨立的 MCP 接聽器及一個閘道。
兩個接聽器共用有容量上限的應用程式儲存區。程式會輸出：

```json
{"url":"http://127.0.0.1:8017/mcp"}
```

用戶端會建立購物籃，並將不可預測的 `basket_id` 傳遞至
`add_document` ，並帶上 `document: "guide"`。輸出包括 `guide`；Python 亦會
輸出 `Created on A; continued on B` (操作順序可以互換).
協定測試會確認，在每種語言中，建立及延續操作都會送達不同
的複本。

每個 HTTP 請求都會附帶 `Mcp-Method`, `MCP-Protocol-Version`，而且在
`tools/call`, `Mcp-Name`時亦會附帶。閘道會保留這些標頭；SDK 會檢查
它們是否與 JSON-RPC 封套相符。中繼資料包含協定版本、用戶端
功能及用戶端資訊，並附於 <strong>每次</strong> 呼叫。

## 重要的界線

> [!WARNING]
> 公開字串 `Bearer local-alice` 及 `Bearer local-bob` 只是教學用途的
> 身分識別，並非用於正式環境的驗證。任何知道這些字串的本機使用者都可以
> 冒充其中任何一種身分。所有接聽器都只繫結至 loopback、限制 Host，
> 並只接受來自 `http` 或 `localhost` 的 Origin 標頭。空白、格式錯誤及其他 Origin 都會被拒絕。切勿對外公開或透過通道轉發 `127.0.0.1`.
> 這些端點。
> （無）

STDIO 程序邊界會提供固定身分 `local-process`.
身分既不會由 `clientInfo` 決定，也不會由工具引數決定。未知的
HTTP 教學憑證會在 SDK 處理常式執行前遭到拒絕。

購物籃屬於建立者，五分鐘後便會過期，而且只包含列入允許清單的文件鍵。其他身分不能使用它。可以把
視作認領票，而不是開啟他人購物籃的鑰匙：它會告訴
`basket_id` 伺服器你指的是哪個購物籃，但不能證明你有權使用它。
伺服器會在每次呼叫時，檢查呼叫者的身分是否與購物籃擁有者相符。
（空白）
`../private.txt`
不是可開啟的路徑，而是一個未知的鍵。重複新增不會產生
重複項目。儲存區最多可保存 100 個仍有效的購物籃，並會在重新啟動時清空。

這 <strong>並</strong> 非分散式持久化範例：不同程序需要共用資料庫，以原子方式進行授權及更新。控制代碼的建立
並非冪等操作；若回應狀態不明，切勿不加判斷地重試。
（空白）

## 觀察相容性、快取及錯誤

一般結果會帶有 `resultType: "complete"`探索/清單結果會顯示
SDK 快取提示；本練習將工具清單設為 `ttlMs: 0`,
`cacheScope: "private"`。本練習不會實作快取，也不會聲稱有快取命中
隔離。切勿僅因方法
名稱相同，就共用呼叫者專屬的快取資料。

測試會在全新的 STDIO 程序中傳送不受支援的修訂版本，並預期收到
`-32022`，然後示範在版本遭拒後，仍可傳送有效的 HTTP 請求。
Python 用戶端亦會直接示範這種唯讀復原方式。
TypeScript 自動協商只允許 `2026-07-28`；C# 則固定使用該修訂版本。
兩者都不會靜默退回舊版交握。

相同的測試亦會檢查穩定的工具排序、缺少中繼資料 (`-32602`),
、不相符的具名標頭 (`-32020`)、私有擁有權、不允許的文件
鍵、重複新增，以及實際 SDK 用戶端的 HTTP 中繼資料。透明的
測試記錄器會轉送至真正的 SDK 伺服器，而不會
以模擬 MCP 伺服器取代它們。獨立的分塊請求會直接經由閘道傳送，
不會經過記錄器。緩衝請求時，TypeScript
閘道會移除傳入的訊框標頭，讓 `fetch` 負責為下一跳建立訊框。

## Inspector 與來源資料

使用各語言 README 中的 Inspector 2.18.0 指令。請明確
選取現代模式：Inspector 預設使用舊版模式。 `tools/list` 應顯示
`create_basket` 及 `add_document`; `tools/call create_basket` 會傳回一個控制代碼。
Inspector 指令會啟動新的 STDIO 程序，因此控制代碼無法在
不同 CLI 呼叫之間保留。此流程請使用 SDK 用戶端或測試。

有根據的 API 來源：

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/session.py` 及
  `src/mcp/server/mcpserver/server.py`
  ([版本](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)).
- `modelcontextprotocol/typescript-sdk@v2.4.0:docs/migration/support-2026-07-28.md`
  ([來源](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/stateless/stateless.md`
  ([來源](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/stateless/stateless.md)).

請參閱 [版本規則](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
及 [已棄用功能登記冊](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
記錄的執行結果及限制載於 [遷移報告](../../working/mcp-2026-07-28-migration.md).

## 下一步

繼續學習 [多輪使用者輸入](../18-multi-round-trip/README.md),
返回 [模組學習路徑](../README.md#your-learning-path)，或研習
[直接提供者用戶端](../03-llm-client/README.md) 以整合模型。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->