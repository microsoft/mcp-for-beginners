# 個案研究：透過具備遠端 MCP 伺服器的代理程式發佈至社交網絡

> **免責聲明:** 多項服務及開源項目都可用來發佈至社交網絡，團隊亦可直接整合各網絡的 API。以下情境是其中一個完整示例，展示如何設計及使用一個 **可寫入的遠端 MCP 伺服器** 。Publora 是提供免費方案的商業服務；此處描述的模式適用於任何代表使用者執行不可逆操作的 MCP 伺服器。

## 概覽

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **時間:** 20–40 分鐘，不包括設定帳戶所需時間。
完成 [文件個案](./docs-mcp/README.md) 並檢視
[安全性](../02-Security/README.md)。這是一項紙上練習，
毋須 Publora 帳戶或社交網絡存取權。

可 <em>寫入</em> 的工具會變更資料或執行外部操作。草稿
並不等同於強制執行的審批關卡。 <em>冪等性</em> 是指在有文件記錄的合約下，重複
相同要求只會產生預期效果一次。
OAuth 是一種讓使用者在不
分享密碼的情況下，向應用程式授予有限存取權的方法。PKCE (Proof Key for Code Exchange) 有助保護 OAuth
授權碼免遭截取。

## 學習目標

- 分辨草稿與由伺服器強制執行的審批界線。
- 識別發佈要求結果不確定時的安全做法。

以下產品功能資料均引述自供應商的
[README（修訂版本 baa17aa7）](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/README.md).
原始碼快照與託管服務有所不同。此處未有核實託管服務的通訊協定、發佈、
重試及測試行為；亦未確認任何一個
版本符合 MCP 2026-07-28。

代理程式可能會為多個網絡撰寫貼文，而每個網絡都有自己的 API 和
媒體規則。發佈工具可以執行下一步，但錯誤的呼叫
可能會令內容公開。本個案聚焦於這項寫入操作的防護措施。

## 情境

一支小型開發者關係團隊在代理程式內撰寫貼文 (Claude、VS Code、Cursor——用哪個用戶端都無關緊要)。他們希望代理程式能夠：

- 查看團隊已連接的社交帳戶，
- 撰寫貼文並保留為草稿，等候人手審批，
- 附加圖片，
- 在指定時間排程至多個網絡，
- 並在稍後報告成效。

關鍵是，他們希望代理程式 <em>無法</em> 在測試期間意外發佈內容。

## 所用工具

- [Publora MCP Server](https://github.com/publora/mcp-server) ——供應商
  提供文件說明，指其託管的 Streamable HTTP 服務具備發佈、排程、
  媒體及帳戶工具。其目前的 README 指出，LinkedIn 分析功能
  可透過其 REST API 使用， <strong>而非</strong> 託管 MCP。登錄項目及
  工具名稱都不能證明通訊協定符合規範，亦不能證明授權安全。

## 概念工作流程

以下步驟說明的是預期工作流程，並非已核實的託管服務
執行流程。依賴任何操作前，請先查看目前的工具結構描述及權限。
本課程中，請勿連接帳戶或發佈貼文。

1. **連接伺服器.** 供應商的文件說明指出，受支援的 OAuth 用戶端可透過瀏覽器登入，
   其他環境則可使用 API 金鑰。無頭執行本身
   並不代表不支援 OAuth。請核實用戶端及
   伺服器的實際功能；切勿將憑證放入已提交的設定中。
2. **列出連線.** 代理程式呼叫 `list_connections` ，並取得已連接帳戶及其識別碼。
3. **撰寫草稿.** 代理程式呼叫 `create_post` <em>時不指定</em> 排程時間。貼文會儲存為草稿——不會發佈任何內容。
4. **附加媒體.** 在同一呼叫中傳入公開圖片 URL；伺服器會下載並驗證圖片。
5. **排程.** 人手審批後， `update_post` 會將狀態設為已排程，並設定 ISO 8601 時間。
6. **衡量成效.** 探索網絡可用的統計工具。
   供應商的文件說明指出， `post_stats` 適用於受支援的 Mastodon 和 Bluesky 帳戶；
   LinkedIn 分析請參閱其 REST API 文件，不要假設
   較舊的 `linkedin_post_stats` MCP 工具仍在託管服務上提供。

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

以下課程內容是評估可寫入
整合方案時應遵守的設計要求，並非聲稱已核實未執行的供應商行為。

### 開放探索、驗證後執行

實作方案可以公開工具結構描述，但要求執行時必須授權，
亦可以同時保護兩者。不要假設 Publora 允許
匿名存取 `tools/list`：已發佈的原始碼快照會先檢查 API 金鑰，才處理
MCP 要求
([原始碼](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/src/index.js#L411-L434)).

如要實作目前的通訊協定，請使用每個要求的中繼資料，
`server/discover`而非 `initialize` 握手。對受 OAuth 保護的操作，
請遵循目前規格中的 `401` 挑戰、受保護資源中繼資料，
以及授權伺服器探索要求。開放探索是部署
上的選擇，並不代表獲准呼叫工具。

### 註冊：動態用戶端註冊，以及取代方案

供應商的文件說明支援瀏覽器 OAuth 登入，但此處未核實託管中繼資料、PKCE、
重新整理權杖行為及註冊機制。
選擇註冊流程前，請檢查實際的受保護資源中繼資料及相關
授權伺服器。

動態用戶端註冊 (DCR) 可讓用戶端向授權
伺服器註冊。在 MCP 2026-07-28 中，應將其視為已棄用的相容性功能。
建議的替代方案是用戶端 ID 中繼資料文件 (CIMD)：用戶端會
將中繼資料放在作為其 `client_id`的 HTTPS URL 上。亦
支援預先註冊。用戶端會驗證授權回應的發行者、使用 PKCE，
並為預期資源要求權杖。假設伺服器支援 CIMD 前，請先
檢查實際伺服器。

### 工具註釋並非裝飾

在你的實作中，請為工具提供實用標題及適用的提示：
`readOnlyHint`, `destructiveHint`, `idempotentHint`、以及 `openWorldHint`.

用戶端可能會在顯示確認選項時使用這些提示。它們是
不可信的提示，並非授權或審批強制措施；伺服器必須自行執行
規則。請查看各連接器目錄目前的審查要求，
不要假設有通用政策。

### 令識別碼無法憑空捏造

請從 `list_connections` 複製平台識別碼，不要猜測。
在你的伺服器中，變更或發佈貼文前，請驗證這些識別碼及其擁有權。
此處未核實供應商端的拒絕行為。

遇到未知或未獲授權的識別碼時，應予以拒絕，不要按猜測值執行操作。

### 在發佈前失敗，並提供可採取行動的訊息

部分網絡要求媒體。排程前，請驗證平台特定要求，並傳回能指出
缺少哪項要求的錯誤。

例如，「Instagram 需要媒體——請附加圖片或影片」比泛泛的
錯誤更 `400` 具體可行。

### 確保重試安全

不要假設 `create_post` 或 `update_post` 會接受或強制執行
冪等性金鑰：其託管服務行為未經核實。請探索目前的
結構描述並閱讀供應商的重試合約。若逾時令發佈結果
變得不確定，應先檢查現有貼文再重試，而不是再建立
一則貼文。

如使用你自行管理的伺服器，請接受冪等性金鑰，將其與呼叫者及
要求綁定，拒絕互相衝突的重複使用，並在相同要求重試時重播已記錄的結果。
依賴此保證前，請使用注入的發佈
供應商測試重複及並行要求。

### 提供不會發佈任何內容的測試方式

測試寫入流程時，請使用供應商文件說明的沙盒，或注入的發佈器。
自行編造的目標字串並非安全界線；不要假設它能
防止發佈。

如使用你自行管理的伺服器，請將測試憑證及目的地與
正式環境隔離，測試審批及重複要求處理，並確認
發佈器沒有收到任何真實帳戶要求。不要只為了
查明是否存在未有文件說明的無操作功能而執行變更測試。

## 練習及檢查

根據上述情境，撰寫一份三步驟方案：向人手審批者展示草稿及
目的地，記錄審批，然後排程已批准的內容。
現在假設排程呼叫逾時。不要盲目再次寫入：
先檢查現有貼文及供應商的重試合約。單靠提示
無法強制執行審批；必須透過政策層或獨立憑證
強制執行。

若唯讀探索要求失敗，請查看供應商的驗證及
通訊協定文件。不要透過向真實
帳戶發佈內容來測試權限。若沒有文件說明的沙盒，請只在紙上完成練習。

## 摘要

- 發佈步驟從瀏覽器移至撰寫內容時使用的同一段對話，而先起草稿的習慣則讓人手審批者參與其中。請準確理解其意義：草稿只是一種慣例，並非界線。同一組憑證可以排程或發佈，因此任何需要真正審批關卡的人，都必須在工具介面以外強制執行——使用獨立憑證，或在伺服器前置政策層。
- 各網絡之間的差異——媒體要求、串文、回覆控制——只需在伺服器處理一次，不必由每個與其通訊的代理程式分別處理。
- 供應商的文件說明支援多種用戶端整合。個別
  整合是否支援目前的通訊協定探索或 CIMD，必須
  另行核實；此處兩者均未經核實。

## 參考資料

- [Publora MCP Server (原始碼)](https://github.com/publora/mcp-server)
- [Publora API 及 MCP 文件](https://docs.publora.com)
- [MCP Registry 項目： `com.publora/mcp-server`](https://registry.modelcontextprotocol.io/v0/servers?search=com.publora/mcp-server)
- [MCP 規格——授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP 規格——工具及註釋](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)

## 下一步

- 上一個選修個案： [API Management](./apimsample.md)
- 返回： [個案研究概覽](./README.md)
- 完成個案後： [進階主題](../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->