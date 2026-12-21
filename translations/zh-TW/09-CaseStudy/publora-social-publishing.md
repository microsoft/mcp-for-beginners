# 案例研究：透過遠端 MCP 伺服器從代理程式發布至社群網路

> **免責聲明:** 有多種服務與開源專案可用於發布至社群網路，團隊也可以直接整合各社群網路的 API。以下情境提供一個完整範例，說明如何設計並使用一個 **可寫入的遠端 MCP 伺服器** 。Publora 是提供免費方案的商業服務；此處描述的模式適用於任何代表使用者執行不可逆操作的 MCP 伺服器。

## 概觀

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **所需時間:** 20–40 分鐘，不含帳戶設定時間。
完成 [文件中的案例](./docs-mcp/README.md) 並檢視
[安全性](../02-Security/README.md)。這是一項紙上練習，
不需要 Publora 帳戶或社群網路的存取權。

一個 <em>可寫入的</em> 工具會變更資料或執行外部操作。草稿
不等同於強制執行的核准關卡。 <em>冪等性</em> 表示重複
相同的請求時，依照已記錄的契約，預期效果只會發生一次。
OAuth 是一種讓使用者授予應用程式有限存取權的方式，而不必
共用密碼。PKCE (Proof Key for Code Exchange) 有助於保護 OAuth
授權碼不被攔截。

## 學習目標

- 區分草稿與伺服器強制執行的核准界線。
- 辨識發布請求結果不確定時的安全處理方式。

以下產品功能資訊摘錄自供應商的
[README（修訂版本 baa17aa7）](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/README.md).
來源快照與代管服務並不相同。此處尚未驗證代管服務的通訊協定、發布、
重試及測試行為；也尚未確認
任一版本符合 MCP 2026-07-28 規格。

代理程式可能會為數個社群網路擬寫貼文，而每個網路都有自己的 API 與
媒體規則。發布工具可以執行下一個步驟，但錯誤的呼叫
可能會讓內容公開。本案例著重於這項寫入操作的防護措施。

## 情境

一個小型開發者關係團隊在代理程式 (Claude、VS Code、Cursor——用哪個用戶端並不重要)中擬寫貼文。他們希望代理程式能夠：

- 查看團隊已連結哪些社群帳戶；
- 擬寫貼文並保留為草稿，供人員核准；
- 附加圖片；
- 在指定時間排程發布至多個社群網路；
- 之後回報貼文成效。

重要的是，他們希望在試用期間，代理程式 <em>無法</em> 意外發布貼文。

## 使用的工具

- [Publora MCP Server](https://github.com/publora/mcp-server) ——供應商
  文件說明其提供代管的 Streamable HTTP 服務，包含發布、排程、
  媒體與帳戶工具。其目前的 README 指出，LinkedIn 分析功能
  可透過其 REST API 使用， <strong>而非</strong> 代管 MCP。登錄項目與
  工具名稱都不能證明其符合通訊協定或具備安全的授權機制。

## 概念性工作流程

以下流程描述的是預期的工作流程，並非已驗證的代管服務
執行結果。使用任何操作前，請先確認目前的工具結構描述與權限。
本課程中，請勿連結帳戶或發布貼文。

1. **連結伺服器.** 供應商文件說明，受支援的
   OAuth 用戶端可透過瀏覽器登入，其他環境則可使用 API 金鑰。無人值守執行
   本身並不代表不支援 OAuth。請確認用戶端與
   伺服器的實際功能；請勿將憑證放入已提交的設定檔中。
2. **列出連線.** 代理程式呼叫 `list_connections` ，並取得已連結帳戶及其識別碼。
3. **擬寫草稿.** 代理程式呼叫 `create_post` <em>時不指定</em> 排程時間。貼文會以草稿形式儲存——不會發布任何內容。
4. **附加媒體.** 在同一呼叫中傳入公開圖片 URL；伺服器會下載並驗證圖片。
5. **排程.** 人員核准後， `update_post` 會將狀態設為已排程，並指定 ISO 8601 時間。
6. **衡量成效.** 探索社群網路可用的統計資料工具。
   供應商文件說明 `post_stats` 適用於受支援的 Mastodon 與 Bluesky 帳戶；
   LinkedIn 分析則應使用其 REST API 文件，不要假設
   較舊的 `linkedin_post_stats` MCP 工具仍存在於代管服務中。

## 範例提示

```text
Which social accounts do I have connected?
Draft a post announcing our new changelog page, attach the screenshot at
https://example.com/changelog.png, and keep it as a draft — do not publish it.
Once I approve, schedule it to LinkedIn and Bluesky for tomorrow at 09:00 UTC.
```

## Mermaid 流程圖

```mermaid
flowchart TD
    A[User prompt in an MCP client] --> B[Client authenticates with the server]
    B --> C[list_connections]
    C --> D{Target networks connected?}
    D -- No --> E[Agent reports which ones are missing]
    D -- Yes --> F[create_post without scheduledTime -> draft]
    F --> G[Human reviews the draft]
    G -- Approved --> H[update_post: status=scheduled]
    G -- Rejected --> I[Stop without scheduling]
    H --> J[Server publishes at the scheduled time]
    J --> K[Use supported statistics tool or documented REST API]
```

## 技術實作

以下課程內容是評估可寫入整合時應採用的設計要求，
並非宣稱未執行的供應商行為已經過驗證。

### 開放探索、驗證後執行

實作可以公開工具結構描述，同時要求執行時進行授權，
也可以同時保護兩者。不要假設 Publora 允許
匿名存取 `tools/list`：已發布的來源快照會在處理
MCP 請求
([來源](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/src/index.js#L411-L434)).

目前通訊協定的實作應使用每個請求的中繼資料與
`server/discover`，而非 `initialize` 握手。對於受 OAuth 保護的操作，
請遵循目前規格的 `401` 挑戰、受保護資源中繼資料，
以及授權伺服器探索要求。開放探索是部署
選擇，不代表可以呼叫工具。

### 註冊：動態用戶端註冊及其替代方式

供應商文件說明可透過瀏覽器進行 OAuth 登入，但此處尚未驗證代管服務的中繼資料、PKCE、
重新整理權杖行為與註冊機制。
請檢查實際的受保護資源中繼資料，以及相關的
授權伺服器，再選擇註冊流程。

動態用戶端註冊 (DCR) 可讓用戶端向授權
伺服器註冊。在 MCP 2026-07-28 中，應將其視為已棄用的相容性行為。
建議的替代方案是用戶端 ID 中繼資料文件 (CIMD)：用戶端
會將中繼資料託管於 HTTPS URL，並以該 URL 作為其 `client_id`。也支援預先註冊。
用戶端應驗證授權回應的簽發者、使用 PKCE，
並為預定的資源要求權杖。請先檢查實際伺服器，
不要假設其支援 CIMD。

### 工具註解不是裝飾

在你的實作中，為工具提供實用標題與適用的提示：
`readOnlyHint`, `destructiveHint`, `idempotentHint`，以及 `openWorldHint`.

用戶端可能會在顯示確認選項時參考這些提示。這些提示
並不受信任，也不是授權或核准的強制機制；伺服器必須強制執行
自己的規則。請確認各連接器目錄目前的審查要求，
不要假設政策一體適用。

### 讓識別碼無法憑空杜撰

從 `list_connections` 複製平台識別碼，不要自行猜測。
在你的伺服器中，變更
或發布貼文前，請先驗證這些識別碼及其所有權。此處尚未驗證供應商端的拒絕行為。

拒絕未知或未經授權的識別碼，不要依據猜測值採取行動。

### 在發布前失敗，並提供可採取行動的訊息

有些社群網路要求附加媒體。排程前請先驗證平台特定的要求，
並回報指出缺少哪項要求的錯誤。

例如，「Instagram 需要媒體——請附加圖片或影片」比
籠統的 `400` 錯誤更能協助使用者採取行動。

### 確保重試安全

不要假設 `create_post` 或 `update_post` 會接受或強制要求
冪等性金鑰：其代管服務行為尚未驗證。請探索目前的
結構描述並閱讀供應商的重試契約。若逾時導致發布結果不確定，
請先檢查現有貼文再重試，避免重複建立
另一篇貼文。

若是你控制的伺服器，請接受冪等性金鑰，並將其繫結至呼叫端與
請求；拒絕衝突的重複使用，並在相同請求重試時重播已記錄的結果。
在依賴此保證前，先使用注入的發布
供應商測試重複與並行請求。

### 提供不會發布任何內容的測試方式

測試寫入路徑時，請使用供應商文件說明的沙箱，或注入的發布器。
自行捏造的目標字串不是安全界線；不要假設它能
阻止發布。

若是你控制的伺服器，請將測試憑證與目的地和
正式環境隔離，測試核准與重複請求處理，並確認
發布器沒有收到任何真實帳戶的請求。請勿僅為了
確認未記載的無操作功能是否存在而執行變更測試。

## 練習與檢查

根據上述情境，撰寫一份三步驟提案：向人員展示草稿與
發布目的地、記錄核准，然後排程發布已核准的內容。
現在假設排程呼叫逾時。不要盲目地再次送出寫入請求：
先檢查現有貼文與供應商的重試契約。單靠提示
無法強制執行核准；必須透過政策層或獨立憑證
來強制執行。

如果唯讀探索請求失敗，請檢查供應商的驗證與
通訊協定文件。請勿透過向真實帳戶發布內容來測試權限。
若沒有文件說明的沙箱，請僅以紙上方式進行本練習。

## 摘要

- 發布步驟從瀏覽器移至撰寫內容的同一段對話中，而先擬草稿的習慣則讓人員仍參與其中。請明確理解這代表什麼：草稿是一種慣例，不是界線。同一組憑證可用於排程或發布，因此任何需要真正核准關卡的人，都必須在工具介面之外強制執行——使用獨立憑證，或在伺服器前方設置政策層。
- 各社群網路的差異——媒體要求、串文、回覆控制——由伺服器統一處理，而不必由每個與其通訊的代理程式各自處理。
- 供應商文件說明支援多種用戶端整合。特定
  整合是否支援目前通訊協定的探索或 CIMD，必須
  個別確認；此處兩者皆未經驗證。

## 參考資料

- [Publora MCP Server (來源)](https://github.com/publora/mcp-server)
- [Publora API 與 MCP 文件](https://docs.publora.com)
- [MCP Registry 項目： `com.publora/mcp-server`](https://registry.modelcontextprotocol.io/v0/servers?search=com.publora/mcp-server)
- [MCP 規格——授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP 規格——工具與註解](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)

## 接下來

- 上一個選修案例： [API 管理](./apimsample.md)
- 返回： [案例研究總覽](./README.md)
- 案例之後： [進階主題](../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->