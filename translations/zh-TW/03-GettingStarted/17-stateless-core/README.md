# 無狀態請求與明確控制代碼

本課程以 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

在伺服器 A 上建立購物籃，接著在伺服器 B 上新增文件。一般的
輪詢閘道會在沒有黏性路由的情況下交替傳送請求。購物籃是
應用程式資料，而非通訊協定工作階段。

## 學習目標

- 透過 STDIO 探索伺服器，並選取支援的通訊協定修訂版本。
- 傳送獨立的請求中繼資料及相符的 HTTP 路由標頭。
- 在呼叫之間傳遞由伺服器產生的控制代碼，並在每次使用時進行授權。
- 以允許清單中的文件引數取代 Roots。
- 觀察 `resultType`、線路上的私人快取提示與版本錯誤。

## 先決條件

完成 [你的第一個伺服器](../01-first-server/README.md) 和
[你的第一個用戶端](../02-client/README.md)。選擇一種本機實作：

| 語言 | 執行階段 | 固定版本的 SDK | 操作說明 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 解決方案](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | 模組化套件 2.4.0；Node 配接器 2.1.2 | [TypeScript 解決方案](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404， `net10.0` | `ModelContextProtocol` 以及 ASP.NET Core 整合 2.4.1 | [C# 解決方案](solution/dotnet/README.md) |
| Java | Temurin JDK 25.0.5.1+2，Maven 3.9.x | `io.modelcontextprotocol.sdk:mcp` 2.2.0 (現代 API) | [Java 解決方案](solution/java/README.md) |
| Rust | Rust 1.100.1，edition 2024 | `rmcp` 3.12.1 | [Rust 解決方案](solution/rust/README.md) |

不需要雲端資源、模型 API 或私人憑證。首批提供支援的穩定版 SDK 發行版本記錄於
支援最低版本表
[中。](../../working/mcp-2026-07-28-migration.md#sdk-support).
這些範例固定使用較新的儲存庫目標版本，而非降級至這些
最低版本。五種伺服器都通過相同的 `test_protocol.py` 和
`test_transcript.py` 線路檢查。Java 和 Rust 移植版本涵蓋核心
交換流程：探索、每個請求的 `_meta`, `-32022`中繼資料、排序後的 `tools/list`,
項目，以及購物籃控制代碼。其 README 列出未涵蓋的內容。

## 執行練習

在你選擇的解決方案資料夾中，依照其中的設定指令操作。先執行用戶端：
它會啟動真正的 STDIO 伺服器並探測探索功能，而不是假設固定的套件版本就代表相容。在 HTTP 模式中，請在一個終端機啟動伺服器，
然後在另一個終端機執行用戶端，並加上
。 `--url http://127.0.0.1:8017/mcp` HTTP 程式會在一個程序中啟動兩個獨立的 MCP 接聽程式和一個閘道。兩個接聽程式共用有容量上限的應用程式儲存空間。程式會輸出：

用戶端會建立購物籃，並將其不可預測的
傳遞給

```json
{"url":"http://127.0.0.1:8017/mcp"}
```

。輸出包含 `basket_id` ；Python 也會
`add_document` 印出 `document: "guide"`。 `guide`順序可以顛倒
通訊協定測試會確認，在每種語言中，建立與後續操作都會送達不同的複本。 `Created on A; continued on B` (每個 HTTP 請求都會帶有).
，且在
時也會帶有

。閘道會保留這些標頭；SDK 會檢查 `Mcp-Method`, `MCP-Protocol-Version`它們是否與 JSON-RPC 封套相符。中繼資料包含通訊協定版本、用戶端
`tools/call`, `Mcp-Name`功能和用戶端資訊，並附加於
每個
呼叫。 <strong>重要的界線</strong> 公開字串

## 與

> [!WARNING]
> 是教學用 `Bearer local-alice` 身分識別，而非正式環境的驗證方式。任何知道它們的本機使用者都能 `Bearer local-bob` 冒充其中任一身分。所有接聽程式都綁定至迴路位址、限制 Host，
> 且只接受
> 標頭，適用於
> 或 `http` 。空白、格式錯誤及其他 Origin 都會遭到拒絕。請勿公開或轉送 `localhost` 這些端點。 `127.0.0.1`.
> STDIO 程序邊界會提供固定身分
> 。

無論是 `local-process`.
或工具引數，都無法建立身分。未知的 `clientInfo` HTTP 教學用憑證會在 SDK 處理常式執行前遭到拒絕。
購物籃屬於建立者，五分鐘後會過期，且只包含允許清單中的文件鍵。其他身分無法使用它。請將

視為領取票券，而不是通往他人購物籃的鑰匙：它會告訴
伺服器你指的是哪個購物籃，但不能證明你有權使用它。伺服器每次呼叫時都會核對呼叫者身分與購物籃擁有者是否相符。
`basket_id` 不是可開啟的路徑，而是未知的鍵。重複新增不會產生重複項目。儲存空間最多可容納 100 個有效購物籃，並會在重新啟動時清空。
這
並
`../private.txt`
非分散式持久化範例：不同程序需要使用具備原子化授權與更新功能的共用資料庫。建立控制代碼並非冪等操作；若回應狀態不確定，請勿盲目重試。
觀察相容性、快取與失敗情況

一般結果會帶有 **。探索** 清單結果會公開
SDK 快取提示；本練習將工具清單維持在
。本練習不會實作快取，也不宣稱快取命中

## 隔離。切勿只因方法名稱相同，就共用呼叫者專屬的快取資料。

測試會在全新的 STDIO 程序中傳送不支援的修訂版本，並預期收到 `resultType: "complete"`，接著示範版本遭拒後，仍可傳送有效的 HTTP 請求。/Python 用戶端也會直接示範這種唯讀復原方式。
TypeScript 自動協商只允許 `ttlMs: 0`,
`cacheScope: "private"`；C
則固定使用該修訂版本。
兩者都不會默默退回舊版交握程序。

相同的測試也會檢查工具排序是否穩定、是否缺少中繼資料
`-32022`、具名標頭是否不相符
、私人擁有權、禁止使用的文件
鍵、重複新增，以及實際 SDK 用戶端的 HTTP 中繼資料。透明的測試記錄器會將請求轉送給真正的 SDK 伺服器；它不會 `2026-07-28`以模擬 MCP 伺服器取代它們。獨立的分塊請求會在沒有記錄器的情況下直接通過# 閘道。緩衝請求時，TypeScript
閘道會移除收到的訊框標頭，讓

為下一個躍點建立訊框。 (`-32602`),
Inspector 與來源出處 (`-32020`)使用語言 README 中適用於 Inspector 2.18.0 的指令。明確選取現代模式：Inspector 預設為舊版模式。
應顯示
並且
會傳回控制代碼。
Inspector 指令會啟動新的 STDIO 程序，因此控制代碼無法在不同 CLI 呼叫之間保留。這類流程請使用 SDK 用戶端或測試。
有依據的 API 來源： `fetch` 與

## 發行版本

來源
來源 `tools/list` 請參閱
`create_basket` 版本規則 `add_document`; `tools/call create_basket` 以及
已棄用功能登錄表
記錄的執行結果與限制請見

遷移報告

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/session.py` 接下來
  `src/mcp/server/mcpserver/server.py`
  ([繼續學習](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)).
- `modelcontextprotocol/typescript-sdk@v2.4.0:docs/migration/support-2026-07-28.md`
  ([多輪使用者輸入](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/stateless/stateless.md`
  ([返回](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/stateless/stateless.md)).

模組學習路徑 [，或研讀](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
直接提供者用戶端 [以整合模型。](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
發現功能 [支援的通訊協定修訂版本。](../../working/mcp-2026-07-28-migration.md).

## 傳送獨立的請求中繼資料及相符的 HTTP 路由標頭。

在呼叫之間傳遞由伺服器產生的控制代碼，並在每次使用時進行授權。 [以允許清單中的文件引數取代 Roots。](../18-multi-round-trip/README.md),
觀察 [、私人快取提示與線路上的版本錯誤。](../README.md#your-learning-path)完成
[你的第一個伺服器](../03-llm-client/README.md) 和你的第一個用戶端。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->