# 無狀態請求與明確控制代碼

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

在伺服器 A 建立購物籃，然後在伺服器 B 新增文件。普通的
輪詢閘道會在沒有黏性路由的情況下交替傳送請求。購物籃是
應用程式資料，而非協定工作階段。

## 學習目標

- 透過 STDIO 探索伺服器，並選擇支援的協定修訂版本。
- 傳送獨立的請求中繼資料及相符的 HTTP 路由標頭。
- 在呼叫之間傳遞由伺服器建立的控制代碼，並在每次使用時進行授權。
- 以允許清單中的文件參數取代 Roots。
- 觀察 `resultType`、私人快取提示，以及線上的版本錯誤。

## 先決條件

完成 [你的第一個伺服器](../01-first-server/README.md) 和
[你的第一個用戶端](../02-client/README.md)。選擇一種本機實作：

| 語言 | 執行階段 | 鎖定版本的 SDK | 指引 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 解決方案](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | 模組化套件 2.4.0；Node adapter 2.1.2 | [TypeScript 解決方案](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404， `net10.0` | `ModelContextProtocol` 以及 ASP.NET Core 整合 2.4.1 | [C# 解決方案](solution/dotnet/README.md) |
| Java | Temurin JDK 25.0.5.1+2、Maven 3.9.x | `io.modelcontextprotocol.sdk:mcp` 2.2.0 (現代 API) | [Java 解決方案](solution/java/README.md) |
| Rust | Rust 1.100.1，edition 2024 | `rmcp` 3.12.1 | [Rust 解決方案](solution/rust/README.md) |

無需雲端資源、模型 API 或私人憑證。首批
穩定支援的 SDK 版本記錄於
[支援版本底線表](../../working/mcp-2026-07-28-migration.md#sdk-support).
這些範例鎖定較新的程式碼儲存庫目標版本，而非降級至上述
底線版本。五個伺服器都通過相同的 `test_protocol.py` 及
`test_transcript.py` 線上檢查。Java 和 Rust 移植版本涵蓋核心
交換流程：探索、每個請求的 `_meta`, `-32022`、有序的 `tools/list`,
以及購物籃控制代碼。其 README 列出未涵蓋的內容。

## 執行練習

在你選擇的解決方案資料夾中，按照其中的設定指令操作。先執行用戶端：
它會啟動真正的 STDIO 伺服器並測試探索功能，而不是假設鎖定套件版本就代表相容。使用 HTTP 模式時，請在一個終端機啟動伺服器，
然後在另一個終端機執行用戶端，並加上
。 `--url http://127.0.0.1:8017/mcp` 在另一個終端機中。

HTTP 程式會在同一個程序中啟動兩個獨立的 MCP 監聽器和一個閘道。
兩個監聽器共用一個有容量上限的應用程式儲存區。程式會輸出：

```json
{"url":"http://127.0.0.1:8017/mcp"}
```

用戶端會建立一個購物籃，並將其不可預測的 `basket_id` 傳送至
`add_document` 並附上 `document: "guide"`。輸出包括 `guide`；Python 亦會
輸出 `Created on A; continued on B` (（呼叫次序可以互換）).
協定測試會驗證每種語言中的建立和後續呼叫都會到達不同的
副本。

每個 HTTP 請求都會攜帶 `Mcp-Method`, `MCP-Protocol-Version`，而在
`tools/call`, `Mcp-Name`時亦會攜帶。閘道會保留這些標頭；SDK 會檢查
它們是否與 JSON-RPC 封套相符。中繼資料包含協定版本、用戶端
能力及用戶端資訊，並隨 <strong>每一次</strong> 呼叫傳送。

## 重要的界線

> [!WARNING]
> 公開字串 `Bearer local-alice` 和 `Bearer local-bob` 是教學用途的
> 身份識別，而非正式環境的驗證資料。任何知道它們的本機用戶都可以冒充其中一種身份。所有監聽器都繫結至 loopback、限制 Host，
> 並且只接受
> 的 Origin 標頭，適用於 `http` 或 `localhost` 。 `127.0.0.1`.
> 空白、格式錯誤及其他 Origin 均會遭拒。請勿公開或透過隧道轉發這些端點。
> 請勿公開這些端點。

STDIO 程序邊界會提供固定身份識別 `local-process`.
無論是 `clientInfo` 還是工具參數，都不能建立身份識別。未知的
HTTP 教學憑證會在 SDK 處理常式執行前遭拒。

購物籃屬於建立它的使用者，五分鐘後便會過期，而且只包含允許清單中的文件鍵。其他身份不能使用它。
請把
`basket_id` 視為認領票據，而非開啟他人購物籃的鑰匙：它會告訴伺服器你指的是哪個購物籃，但不能證明你有權使用它。
伺服器會在每次呼叫時，檢查呼叫者的身份是否與購物籃擁有者相符。
伺服器會在每次呼叫時檢查呼叫者身份是否符合購物籃擁有者。
`../private.txt`
不是可開啟的路徑，而是一個未知鍵。重複新增不會產生重複項目。
儲存區最多可存放 100 個尚未過期的購物籃，並會在重新啟動時清空。

這 <strong>並非</strong> 分散式持久化範例：不同程序需要使用具備原子化授權和更新功能的共用資料庫。控制代碼的建立
並非冪等操作；若回應狀態不明，請勿盲目重試。
若回應狀態不明，請勿盲目重試建立控制代碼。

## 觀察相容性、快取和失敗情況

一般結果會帶有 `resultType: "complete"`。探索/清單結果會顯示
SDK 快取提示；本練習會將工具清單維持在 `ttlMs: 0`,
`cacheScope: "private"`。本練習不會實作快取，也不會聲稱可隔離快取命中。
切勿僅因方法名稱相同，就共用專屬於特定呼叫者的快取資料。
切勿僅因方法名稱相同，就共用呼叫者專屬的快取資料。

測試會在全新的 STDIO 程序中傳送不支援的修訂版本，並預期
`-32022`，然後示範版本遭拒後仍可傳送有效的 HTTP 請求。
此外，Python 用戶端會直接示範此唯讀復原方式。
TypeScript 自動協商只允許 `2026-07-28`；C# 會固定使用該修訂版本。
沒有任何實作會悄悄退回舊版交握方式。

相同的測試亦會檢查工具排序是否穩定、缺少中繼資料 (`-32602`),
名稱標頭不相符 (`-32020`)、私人擁有權、不允許的文件鍵、重複新增，以及實際 SDK 用戶端的 HTTP 中繼資料。
透明的測試記錄器會轉發至真正的 SDK 伺服器；它並非以模擬 MCP 伺服器取代實際伺服器。
透明的測試記錄器會轉發至真正的 SDK 伺服器，不會以模擬 MCP 伺服器取代實際伺服器。
分開傳送的分塊請求會直接經過閘道，不會經過記錄器。
緩衝請求時，TypeScript 閘道會移除收到的訊息框架標頭，讓
能為下一個連接階段建立框架。 `fetch` 能為下一個連接階段建立框架。

## Inspector 與來源依據

按照各語言 README 中 Inspector 2.18.0 的指令操作。
明確選擇現代模式：Inspector 預設使用舊版模式。 `tools/list` 應會顯示
`create_basket` ，而 `add_document`; `tools/call create_basket` 會傳回一個控制代碼。
Inspector 指令會啟動新的 STDIO 程序，因此控制代碼無法在不同 CLI 呼叫之間保留。
如需此流程，請使用 SDK 用戶端或測試。

有依據的 API 來源：

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/session.py` 及
  `src/mcp/server/mcpserver/server.py`
  ([版本](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)).
- `modelcontextprotocol/typescript-sdk@v2.4.0:docs/migration/support-2026-07-28.md`
  ([原始碼](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/stateless/stateless.md`
  ([原始碼](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/stateless/stateless.md)).

請參閱 [版本管理規則](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
及 [已棄用功能登記冊](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
記錄的執行結果和限制載於 [遷移報告](../../working/mcp-2026-07-28-migration.md).

## 下一步

繼續學習 [多輪用戶輸入](../18-multi-round-trip/README.md),
返回 [模組學習路徑](../README.md#your-learning-path)，或研習
[直接提供者用戶端](../03-llm-client/README.md) 以整合模型。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->