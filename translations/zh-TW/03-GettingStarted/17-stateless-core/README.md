# 無狀態請求與明確控制代碼

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

在伺服器 A 建立一個籃子，接著在伺服器 B 新增一份文件。一般的
輪替式閘道會在沒有黏性路由的情況下交替傳送請求。籃子是
應用程式資料，不是通訊協定工作階段。

## 學習目標

- 透過 STDIO 探索伺服器，並選取支援的通訊協定修訂版本。
- 傳送獨立的請求中繼資料與相符的 HTTP 路由標頭。
- 在呼叫之間傳遞由伺服器簽發的控制代碼，並在每次使用時進行授權。
- 以加入允許清單的文件引數取代 Roots。
- 觀察 `resultType`、私人快取提示，以及線路上的版本錯誤。

## 先決條件

完成 [您的第一個伺服器](../01-first-server/README.md) 和
[您的第一個用戶端](../02-client/README.md)。選擇一種本機實作：

| 語言 | 執行環境 | 固定版本的 SDK | 操作說明 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 解決方案](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | 模組化套件 2.4.0；Node 配接器 2.1.2 | [TypeScript 解決方案](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404， `net10.0` | `ModelContextProtocol` 以及 ASP.NET Core 整合 2.4.1 | [C# 解決方案](solution/dotnet/README.md) |
| Java | Temurin JDK 25.0.5.1+2、Maven 3.9.x | `io.modelcontextprotocol.sdk:mcp` 2.2.0 (現代 API) | [Java 解決方案](solution/java/README.md) |
| Rust | Rust 1.100.1，2024 版 | `rmcp` 3.12.1 | [Rust 解決方案](solution/rust/README.md) |

不需要雲端資源、模型 API 或私人憑證。首批
穩定且支援的 SDK 版本記錄於
[支援最低版本表](../../working/mcp-2026-07-28-migration.md#sdk-support).
這些範例固定使用較新的儲存庫目標版本，而非降級至這些
最低版本。五個伺服器都通過相同的 `test_protocol.py` 以及
`test_transcript.py` 線路檢查。Java 和 Rust 移植版僅涵蓋核心
交換：探索、每個請求的 `_meta`, `-32022`、有序的 `tools/list`,
以及籃子控制代碼。其 README 列出未涵蓋的項目。

## 執行練習

在您選擇的解決方案資料夾中，依照其中的設定指令操作。先執行用戶端：
它會啟動真正的 STDIO 伺服器並探測探索功能，而不是假設固定的套件版本就能證明相容性。在 HTTP 模式下，先在一個終端機中啟動伺服器
並在另一個終端機中執行用戶端，使用
。 `--url http://127.0.0.1:8017/mcp` 另一個終端機中。

HTTP 程式會在單一程序中啟動兩個獨立的 MCP 接聽程式與一個閘道。
兩個接聽程式共用一個有容量限制的應用程式儲存區。它會輸出：

```json
{"url":"http://127.0.0.1:8017/mcp"}
```

用戶端會建立一個籃子，並將其不可預測的 `basket_id` 傳遞給
`add_document` 搭配 `document: "guide"`。輸出包含 `guide`；Python 也會
輸出 `Created on A; continued on B` (（順序可以相反）。).
通訊協定測試會斷言，在每種語言中，建立與後續操作都會送達不同的
複本。

每個 HTTP 請求都會帶上 `Mcp-Method`, `MCP-Protocol-Version`，而對於
`tools/call`, `Mcp-Name`則還會帶上。閘道會保留這些標頭；SDK 會檢查
它們是否與 JSON-RPC 封套相符。中繼資料包含通訊協定版本、用戶端
能力與用戶端資訊，並套用於 <strong>每一次</strong> 呼叫。

## 重要的界線

> [!WARNING]
> 公開字串 `Bearer local-alice` 與 `Bearer local-bob` 是教學用的
> 身分識別，不是正式環境的驗證機制。任何知道這些字串的本機使用者都能冒充任一身分識別。所有接聽程式都繫結至迴路位置回送位址、限制 Host，
> 且只接受
> 適用於 `http` 或 `localhost` 的 Origin 標頭。 `127.0.0.1`.
> 空白、格式錯誤及其他 Origin 都會遭到拒絕。請勿公開或透過通道轉送這些端點。
> 這些端點。

STDIO 程序邊界會提供固定的身分識別 `local-process`.
既不會 `clientInfo` ，工具引數也不會建立身分識別。未知的
HTTP 教學憑證會在 SDK 處理常式執行前遭到拒絕。

籃子屬於建立者，五分鐘後到期，且只包含允許清單中的文件索引鍵。其他身分識別無法使用它。請將
視為領取憑證，而不是進入他人籃子的鑰匙：它會告訴
`basket_id` 伺服器您指的是哪個籃子，但不能證明您有權使用它。伺服器會在每次呼叫時，檢查呼叫者的身分識別是否與籃子擁有者相符。
不是可開啟的路徑，而是未知的索引鍵。重複新增不會建立
重複項目。儲存區最多可存放 100 個有效籃子，並會在重新啟動時清空。
`../private.txt`
不是可開啟的路徑，而是未知的索引鍵。重複新增不會建立
重複項目。儲存區最多可存放 100 個有效籃子，並會在重新啟動時清空。

這 <strong>不是</strong> 分散式持久化範例：不同程序需要使用共用資料庫，並以原子方式進行授權與更新。建立控制代碼
並非冪等；如果回應狀態不確定，請勿盲目重試。
建立控制代碼並非冪等；如果回應狀態不確定，請勿盲目重試。

## 觀察相容性、快取與失敗

一般結果會帶有 `resultType: "complete"`。探索/清單結果會公開
SDK 快取提示；本練習將工具清單設為 `ttlMs: 0`,
`cacheScope: "private"`。本練習不會實作快取，也不會宣稱快取命中
隔離。切勿只因方法名稱相同，就共用呼叫者專屬的快取資料。
隔離。切勿只因方法名稱相同，就共用呼叫者專屬的快取資料。

測試會在全新的 STDIO 程序中傳送不支援的修訂版本，並預期收到
`-32022`，接著示範版本遭拒後仍能傳送有效的 HTTP 請求。
此外，Python 用戶端會直接示範這種唯讀復原方式。
TypeScript 自動協商僅允許 `2026-07-28`；C# 則固定使用該修訂版本。
兩者都不會默默退回舊版交握方式。

相同的測試也會檢查穩定的工具排序、缺少的中繼資料 (`-32602`),
、不相符的命名標頭 (`-32020`)、私人擁有權、不允許的文件
索引鍵、重複新增，以及實際 SDK 用戶端的 HTTP 中繼資料。
透明的測試記錄器會轉送至真正的 SDK 伺服器；它並未
以模擬的 MCP 伺服器取代真實伺服器。個別分塊的請求會不經記錄器，直接通過
閘道。緩衝請求時，TypeScript
閘道會移除傳入的訊框標頭，讓 `fetch` 能為下一個躍點加上訊框。

## Inspector 與來源依據

使用各語言 README 中 Inspector 2.18.0 的指令。明確選取現代模式
：Inspector 預設使用舊版模式。 `tools/list` 應會顯示
`create_basket` 並且 `add_document`; `tools/call create_basket` 會傳回控制代碼。
Inspector 指令會啟動新的 STDIO 程序，因此控制代碼無法在分開的 CLI 呼叫之間保留。請使用 SDK 用戶端或測試來執行此流程。
請使用 SDK 用戶端或測試來執行此流程。

API 依據來源：

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/session.py` 與
  `src/mcp/server/mcpserver/server.py`
  ([版本](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)).
- `modelcontextprotocol/typescript-sdk@v2.4.0:docs/migration/support-2026-07-28.md`
  ([原始碼](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/stateless/stateless.md`
  ([原始碼](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/stateless/stateless.md)).

請參閱 [版本規則](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
與 [已棄用功能登錄表](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
記錄的執行結果與限制請見 [遷移報告](../../working/mcp-2026-07-28-migration.md).

## 接下來

繼續學習 [多輪使用者輸入](../18-multi-round-trip/README.md),
、返回 [模組學習路徑](../README.md#your-learning-path)，或研讀
[直接連接提供者的用戶端](../03-llm-client/README.md) 以整合模型。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->