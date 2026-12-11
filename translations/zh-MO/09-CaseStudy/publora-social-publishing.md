# 案例研究：使用遠端 MCP 伺服器，透過代理程式發佈至社交網絡

> **免責聲明:** 有多種服務和開源專案可用於發佈至社交網絡，團隊亦可以直接整合各個網絡的 API。以下情境只是一個實例，展示如何設計和使用具備寫入能力的 **遠端 MCP 伺服器** 。Publora 是一項設有免費方案的商業服務；本文所述的模式適用於任何代表使用者執行不可逆操作的 MCP 伺服器。

## 概覽

本課程以 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **時間:** 20–40 分鐘，不包括設定帳戶的時間。
完成 [文件案例](./docs-mcp/README.md) 並檢視
[安全性](../02-Security/README.md)。這是一項紙上練習；
毋須 Publora 帳戶或社交網絡存取權。

具備 <em>寫入能力的</em> 工具會更改資料或執行外部操作。草稿
並不等同於強制執行的審批關卡。 <em>冪等性</em> 是指在有文件說明的合約下，重複
同一個請求只會產生一次預期效果。
OAuth 是一種讓使用者授予應用程式有限存取權、而毋須
分享密碼的方法。PKCE (（Proof Key for Code Exchange，程式碼交換證明金鑰）) 有助保護 OAuth
授權碼免遭截取。

## 學習目標

- 分辨草稿與伺服器強制執行的審批界線。
- 識別發佈請求結果不確定時的安全處理方式。

以下產品功能是根據供應商的
[README（修訂版 baa17aa7）](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/README.md).
來源快照與託管服務有所不同。此處未有核實託管服務的協定、發佈、
重試及測試行為；亦未確認
任何一個版本符合 MCP 2026-07-28 規範。

代理程式可能會為多個網絡草擬貼文，而各網絡都有自己的 API 和
媒體規則。發佈工具可以執行下一步，但錯誤呼叫
可能會令內容公開。本案例聚焦於這項寫入操作的防護措施。

## 情境

一支小型開發者關係團隊會在代理程式中草擬貼文 (（Claude、VS Code、Cursor——用哪個用戶端並不重要）)。他們希望代理程式能夠：

- 查看團隊已連接哪些社交帳戶，
- 草擬貼文並將其保留為草稿，待人手審批，
- 附加圖片，
- 在指定時間安排發佈至多個網絡，
- 並在稍後匯報成效。

最重要的是，他們希望在試用期間，代理程式 <em>無法</em> 意外發佈內容。

## 所用工具

- [Publora MCP Server](https://github.com/publora/mcp-server) ——供應商
  文件說明這是一項託管的 Streamable HTTP 服務，提供發佈、排程、
  媒體和帳戶工具。其目前的 README 指出，LinkedIn 分析功能
  可透過其 REST API 使用， <strong>而非</strong> 託管 MCP。登錄檔項目和
  工具名稱都不能證明其符合協定或具備安全的授權機制。

## 概念工作流程

以下步驟描述的是預期工作流程，並非經核實的託管服務
操作流程。依賴任何操作前，請先檢查目前的工具結構描述和權限。
本課程中請勿連接帳戶或發佈貼文。

1. **連接伺服器.** 供應商文件說明，支援的 OAuth 用戶端可透過瀏覽器登入，
   其他環境則可使用 API 金鑰。無頭執行並不
   代表 OAuth 必然不受支援。請核實用戶端和伺服器的
   實際功能；勿將憑證放入已提交的設定檔。
2. **列出連線.** 代理程式會呼叫 `list_connections` 並取得已連接帳戶及其識別碼。
3. **草擬.** 代理程式會呼叫 `create_post` <em>而不提供</em> 排程時間。貼文會以草稿形式儲存——不會發佈任何內容。
4. **附加媒體.** 在同一個呼叫中傳入公開圖片網址；伺服器會下載並驗證圖片。
5. **安排發佈.** 人手審批後， `update_post` 會以 ISO 8601 時間將狀態設為已排程。
6. **衡量成效.** 找出適用於該網絡的統計資料工具。
   供應商文件說明， `post_stats` 適用於受支援的 Mastodon 和 Bluesky 帳戶；
   LinkedIn 分析則應參閱其 REST API 文件，而不要假設
   較舊的 `linkedin_post_stats` MCP 工具仍存在於託管服務中。

## 提示範例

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

以下課程內容是評估具備寫入能力整合方案時的設計要求，
並非聲稱已核實未執行過的供應商行為。

### 開放探索、執行時須驗證

實作可以讓工具結構描述公開，同時要求執行時進行授權，
亦可以同時保護兩者。不要假設 Publora 允許
匿名 `tools/list`：已發佈的來源快照會在處理
MCP 請求前檢查 API 金鑰
([來源](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/src/index.js#L411-L434)).

如要實作符合現行協定的系統，請使用每個請求的中繼資料和
`server/discover`，而非 `initialize` 握手。對於受 OAuth 保護的操作，
請遵循現行規範的 `401` 挑戰、受保護資源中繼資料
及授權伺服器探索要求。開放探索是部署
選擇，不代表有權呼叫工具。

### 註冊：動態用戶端註冊及其替代方案

供應商文件說明瀏覽器 OAuth 登入，但此處未有核實託管服務的中繼資料、PKCE、
重新整理權杖行為及註冊機制。
選擇註冊流程前，請檢查實際的受保護資源中繼資料及相關
授權伺服器。

動態用戶端註冊 (DCR) 可讓用戶端向授權
伺服器註冊。在 MCP 2026-07-28 中，應將其視為已棄用的相容性機制。
建議的替代方案是用戶端 ID 中繼資料文件 (CIMD)：用戶端會
在 HTTPS 網址託管其作為 `client_id`的中繼資料。亦
支援預先註冊。用戶端會驗證授權回應簽發者、使用 PKCE，
並為預期資源請求權杖。假設伺服器支援 CIMD 前，請先
核實實際情況。

### 工具註解並非裝飾

在你的實作中，為工具提供合適的標題及適用提示：
`readOnlyHint`, `destructiveHint`, `idempotentHint`，以及 `openWorldHint`.

用戶端可在顯示確認選項時使用這些提示。這些提示
是不可信的提示，並非授權或審批強制機制；伺服器必須自行執行
相關規則。請檢查各連接器目錄目前的審核要求，
不要假設存在通用政策。

### 避免臆造識別碼

從 `list_connections` 複製平台識別碼，而不要自行猜測。
在你的伺服器中，更改或發佈貼文前，請驗證這些識別碼及其所屬權限。
此處未有核實供應商端的拒絕行為。

遇到未知或未經授權的識別碼時應拒絕操作，不要根據猜測值採取行動。

### 發佈前先失敗，並提供可採取行動的訊息

部分網絡要求媒體。排程前請先驗證各平台的要求，並回傳指出
缺少哪項要求的錯誤。

例如，「Instagram 要求附加媒體——請附上圖片或影片」比籠統的
錯誤訊息 `400` 更能提供實際指引。

### 確保重試安全

不要假設 `create_post` 或 `update_post` 會接受或強制執行
冪等性金鑰：其託管服務行為尚未經核實。請查閱目前的結構描述，
並閱讀供應商的重試合約。若逾時令發佈結果變得不確定，請先檢查現有貼文，
再決定是否重試，而非直接建立
另一則貼文。

對於你控制的伺服器，請接受冪等性金鑰，並將其綁定至呼叫者及
請求；拒絕衝突的重複使用，並對內容相同的重試重播已記錄的結果。
在依賴此保證前，請使用注入式發佈
供應商測試重複及並行請求。

### 提供不會實際發佈內容的測試方式

測試寫入路徑時，請使用供應商文件說明的沙盒或注入式發佈器。
虛構的目標字串並非安全界線；不要假設它能
阻止內容發佈。

對於你控制的伺服器，請將測試憑證和目標位置與
正式環境隔離，測試審批及重複請求處理，並斷言
發佈器沒有收到任何真實帳戶的請求。不要只為了探測未有文件說明的無操作功能，
而執行會修改資料的測試。

## 練習與檢查

根據上述情境，撰寫一份三步驟方案：向人員展示草稿和
目標位置、記錄審批，然後安排發佈已批准的內容。
現在假設排程呼叫逾時。不要盲目再次傳送寫入請求：
先檢查現有貼文及供應商的重試合約。單靠提示
無法強制執行審批；必須透過政策層或獨立憑證
來強制執行。

如果唯讀探索請求失敗，請查閱供應商的驗證方式及
協定文件。不要嘗試向真實帳戶發佈內容來探測權限。
若沒有文件說明的沙盒，請只在紙上進行本練習。

## 摘要

- 發佈步驟從瀏覽器移至撰寫內容時使用的同一段對話中，而先草擬的習慣則讓人員參與其中。請準確理解這代表甚麼：草稿只是一種慣例，並非界線。同一組憑證可以安排或發佈內容，因此任何需要真正審批關卡的人，都必須在工具介面之外強制執行——使用獨立憑證，或在伺服器前設置政策層。
- 各網絡之間的差異——媒體要求、串文、回覆控制——只需在伺服器中處理一次，而非由每個連接該伺服器的代理程式各自處理。
- 供應商文件說明支援多種用戶端整合。特定
  整合是否支援現行協定探索或 CIMD，必須另行
  核實；此處兩者均未經核實。

## 參考資料

- [Publora MCP Server (來源)](https://github.com/publora/mcp-server)
- [Publora API 和 MCP 文件](https://docs.publora.com)
- [MCP Registry 項目： `com.publora/mcp-server`](https://registry.modelcontextprotocol.io/v0/servers?search=com.publora/mcp-server)
- [MCP 規範——授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP 規範——工具與註解](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)

## 下一步

- 上一個選修案例： [API 管理](./apimsample.md)
- 返回： [案例研究概覽](./README.md)
- 完成案例後： [進階主題](../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->