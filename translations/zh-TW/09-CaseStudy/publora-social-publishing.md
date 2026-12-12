# 案例研究：透過遠端 MCP 伺服器，從代理程式發布到社群網路

> **免責聲明:** 有許多服務和開源專案可以發布到社群網路，團隊也可以直接整合各社群網路的 API。以下情境提供一個完整範例，說明如何設計並使用一個 **可寫入的遠端 MCP 伺服器** 。Publora 是提供免費方案的商業服務；此處描述的模式適用於任何代表使用者執行不可逆操作的 MCP 伺服器。

## 概覽

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **時間:** 20–40 分鐘，不含帳戶設定時間。
完成 [文件案例](./docs-mcp/README.md) 並檢閱
[安全性](../02-Security/README.md)。這是紙上練習；
不需要 Publora 帳戶或社群網路的存取權。

可 <em>寫入的</em> 工具會變更資料或執行外部操作。草稿
不等同於強制執行的核准關卡。 <em>冪等性</em> 表示重複
相同請求時，依據有文件記錄的契約，預期效果只會發生一次。
OAuth 可讓使用者授予應用程式有限的存取權，而不必
分享密碼。PKCE (Proof Key for Code Exchange) 有助於保護 OAuth
授權碼不被攔截。

## 學習目標

- 區分草稿與由伺服器強制執行的核准界線。
- 在發布請求結果不確定時，判斷安全的處理方式。

以下產品功能資訊引述自供應商的
[README（修訂版本 baa17aa7）](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/README.md).
原始碼快照與託管服務並不相同。此處尚未驗證託管服務的協定、發布、
重試和測試行為；也未確認任何一個版本是 MCP 2026-07-28 的實作。
。

代理程式可能會為多個社群網路擬定貼文，而每個網路都有自己的 API 和
媒體規則。發布工具可以執行下一個步驟，但錯誤的呼叫
可能會讓內容公開。本案例著重於此類寫入操作的防護措施。

## 情境

某個小型開發者關係團隊在代理程式 (Claude、VS Code、Cursor——用哪個用戶端並不重要)中擬定貼文。他們希望代理程式能：

- 查看團隊已連結哪些社群帳戶，
- 擬定貼文並保留為草稿，供人員核准，
- 附加圖片，
- 在指定時間排程發布到多個社群網路，
- 之後回報貼文成效。

重要的是，他們希望代理程式在實驗期間 <em>無法</em> 意外發布內容。

## 使用的工具

- [Publora MCP Server](https://github.com/publora/mcp-server) ——供應商
  記載了提供發布、排程、
  媒體和帳戶工具的託管 Streamable HTTP 服務。其目前的 README 指出，LinkedIn 分析
  可透過其 REST API 取得， <strong>而</strong> 非託管 MCP。登錄檔項目和
  工具名稱都不能證明符合協定或授權安全。

## 概念工作流程

以下順序描述的是預期工作流程，而非經驗證的託管服務
執行流程。使用任何操作前，請先檢查目前的工具結構描述和權限。
本課程中，請勿連結帳戶或發布貼文。

1. **連結伺服器.** 供應商記載，支援的
   OAuth 用戶端可透過瀏覽器登入，其他環境則可使用 API 金鑰。無人值守執行
   並不代表不支援 OAuth。請確認用戶端和
   伺服器的實際功能；勿將憑證放入已提交的設定中。
2. **列出連線.** 代理程式呼叫 `list_connections` ，並取得已連結帳戶及其識別碼。
3. **建立草稿.** 代理程式呼叫 `create_post` <em>時不帶</em> 排程時間。貼文會儲存為草稿——不會發布任何內容。
4. **附加媒體.** 在同一次呼叫中傳入公開圖片網址；伺服器會下載並驗證圖片。
5. **排程.** 在取得人員核准後， `update_post` 會將狀態設為已排程，並指定 ISO 8601 時間。
6. **衡量成效.** 探索社群網路可用的統計資料工具。
   供應商記載， `post_stats` 適用於支援的 Mastodon 和 Bluesky 帳戶；
   LinkedIn 分析則請參閱其 REST API 文件，不要假設較舊的
   MCP `linkedin_post_stats` 工具仍存在於託管服務中。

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

以下課程內容是評估具備寫入能力的整合時應採用的設計要求，
而非宣稱已驗證未執行過的供應商行為。

### 開放探索、經驗證的執行

實作可以公開工具結構描述，同時要求執行時進行授權，
也可以同時保護兩者。不要假設 Publora 允許
匿名存取 `tools/list`：已發布的原始碼快照會在處理 MCP 請求前檢查 API 金鑰
。
([原始碼](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/src/index.js#L411-L434)).

若要實作目前的協定，請使用每個請求的中繼資料，
`server/discover`而非 `initialize` 握手。對受 OAuth 保護的操作，
請遵循目前規格中的 `401` 挑戰、受保護資源中繼資料，
以及授權伺服器探索要求。開放探索是部署
選擇，不代表可以呼叫工具。

### 註冊：動態用戶端註冊，以及取代它的方式

供應商記載了透過瀏覽器進行 OAuth 登入，但此處尚未驗證託管中繼資料、PKCE、
重新整理權杖行為及註冊機制。
請檢查實際的受保護資源中繼資料，以及相關的授權
伺服器，再選擇註冊流程。

動態用戶端註冊 (DCR) 可讓用戶端向授權
伺服器註冊。在 MCP 2026-07-28 中，應將其視為已棄用的相容性行為。
建議的替代方案是用戶端 ID 中繼資料文件 (CIMD)：用戶端
會將其中繼資料託管於 HTTPS 網址，並將該網址用作其 `client_id`用戶端 ID。也支援預先註冊。
用戶端會驗證授權回應的簽發者、使用 PKCE，
並要求取得適用於預期資源的權杖。不要假設伺服器支援 CIMD，
請先確認實際情況。

### 工具註解不是裝飾

在你的實作中，請為工具提供實用標題和適用的提示：
`readOnlyHint`, `destructiveHint`, `idempotentHint`，以及 `openWorldHint`.

用戶端可在呈現確認選項時使用這些提示。它們是
不可信的提示，並非授權或核准強制機制；伺服器必須強制執行
自身規則。請檢查各連接器目錄目前的審查要求，
不要假設存在通用政策。

### 讓識別碼無法憑空猜造

請從 `list_connections` 複製平台識別碼，不要自行猜測。
在你的伺服器中，變更
或發布貼文前，請驗證這些識別碼及其所有權。此處尚未驗證供應商端的拒絕行為。

遇到未知或未經授權的識別碼時，應拒絕操作，而不是依據猜測的值採取行動。

### 在發布前失敗，並提供可採取行動的訊息

部分社群網路要求附帶媒體。請在排程前驗證各平台的特定要求，
並回傳指出缺少項目的錯誤。

例如，「Instagram 需要媒體——請附加圖片或影片」比籠統的
錯誤訊息 `400` 更能讓人採取行動。

### 確保重試安全

不要假設 `create_post` 或 `update_post` 會接受或強制執行
冪等性金鑰：其託管服務行為尚未驗證。請探索目前的結構描述，
並閱讀供應商的重試契約。如果逾時導致發布結果不確定，
請先檢查既有貼文再重試，避免另建
一則貼文。

若是你自行管理的伺服器，請接受冪等性金鑰，並將其綁定至呼叫者和
請求；拒絕互相衝突的重複使用，並對相同的
重試重播已記錄的結果。在依賴此保證前，請使用注入的發布
供應商測試重複及並行請求。

### 提供不會發布任何內容的測試方式

測試寫入流程時，請使用供應商文件記載的沙箱，或注入的發布器。
虛構的目標字串不是安全界線；不要假設它能
防止發布。

若是你自行管理的伺服器，請將測試憑證和目的地與
正式環境隔離，測試核准及重複請求的處理方式，並確認
發布器沒有收到任何針對真實帳戶的請求。不要為了
探查是否存在未記載的無操作功能而執行變更探測。

## 練習與檢查

根據上述情境，撰寫一份三步驟提案：向人員顯示草稿和
發布目的地、記錄核准，然後排程發布已核准的內容。
現在假設排程呼叫逾時。不要盲目地再次寫入：
先檢查既有貼文和供應商的重試契約。單靠提示
無法強制執行核准；必須透過政策層或獨立憑證
來強制執行。

如果唯讀探索請求失敗，請檢查供應商的驗證和
協定文件。不要透過向真實帳戶發布內容來探測權限。
若沒有文件記載的沙箱，請只在紙上進行本練習。

## 摘要

- 發布步驟從瀏覽器移至撰寫內容的同一段對話中，而先建立草稿的習慣則讓人員能參與其中。請準確理解這代表什麼：草稿是一種慣例，不是界線。同一組憑證可以排程或發布，因此任何需要真正核准關卡的人，都必須在工具介面之外強制執行——使用獨立憑證，或在伺服器前方設置政策層。
- 各社群網路的差異——媒體要求、串文、回覆控制——由伺服器統一處理，而非由每個與伺服器通訊的代理程式各自處理。
- 供應商記載支援多種用戶端整合。特定
  整合是否支援目前協定的探索或 CIMD，必須
  另行確認；此處兩者都未經驗證。

## 參考資料

- [Publora MCP Server (原始碼)](https://github.com/publora/mcp-server)
- [Publora API 與 MCP 文件](https://docs.publora.com)
- [MCP Registry 項目： `com.publora/mcp-server`](https://registry.modelcontextprotocol.io/v0/servers?search=com.publora/mcp-server)
- [MCP 規格——授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP 規格——工具與註解](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)

## 接下來

- 前一個選修案例： [API 管理](./apimsample.md)
- 返回： [案例研究總覽](./README.md)
- 案例之後： [進階主題](../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->