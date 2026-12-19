# 案例研究：透過遠端 MCP 伺服器將內容發佈至社交網絡

> **免責聲明:** 有多種服務和開源專案可用於向社交網絡發佈內容，團隊亦可直接整合各個網絡的 API。以下情境僅作為一個完整示例，展示如何設計及使用具備 **寫入功能的遠端 MCP 伺服器** 。Publora 是一項設有免費方案的商業服務；本文所述模式適用於任何代表使用者執行不可逆操作的 MCP 伺服器。

## 概覽

本課程以 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **所需時間:** 20–40 分鐘，不包括帳戶設定。
完成 [文件案例](./docs-mcp/README.md) 並閱讀
[安全性](../02-Security/README.md)。這是一項紙上練習；
毋須 Publora 帳戶或社交網絡存取權限。

具備 <em>寫入功能的</em> 工具會更改資料或執行外部操作。草稿
並不等同於強制執行的審批關卡。 <em>冪等性</em> 是指重複
相同請求時，在有文件說明的合約下，預期效果只會發生一次。
OAuth 是一種讓使用者授予應用程式有限存取權限、而毋須
分享密碼的方法。PKCE (Proof Key for Code Exchange（授權碼交換證明金鑰）) 有助保護 OAuth
授權碼不被截取。

## 學習目標

- 分辨草稿與伺服器強制執行的審批界線。
- 識別發佈請求結果不確定時的安全處理方式。

以下產品功能資訊取自供應商的
[README（修訂版 baa17aa7）](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/README.md).
原始碼快照與託管服務有所不同。此處尚未核實託管服務的協定、發佈、
重試及測試行為；亦未確認
任何一個版本符合 MCP 2026-07-28 規範。

代理程式可能會為多個網絡撰寫貼文，而每個網絡都有自己的 API 和
媒體規則。發佈工具可以執行下一步，但錯誤呼叫
可能會令內容公開。本案例着重探討這項寫入操作的安全措施。

## 情境

一支小型開發者關係團隊在代理程式中撰寫貼文 (Claude、VS Code、Cursor——用哪個用戶端並不重要)。他們希望代理程式能夠：

- 查看團隊已連接的社交帳戶，
- 撰寫貼文並保留為草稿，供人手審批，
- 附加圖片，
- 在指定時間排程至多個網絡，
- 並在之後匯報成效。

最重要的是，他們希望代理程式 <em>無法</em> 在他們仍在試驗期間意外發佈內容。

## 所用工具

- [Publora MCP 伺服器](https://github.com/publora/mcp-server) ——供應商
  有文件說明其託管式 Streamable HTTP 服務，提供發佈、排程、
  媒體及帳戶工具。其最新 README 指出，LinkedIn 分析功能
  可透過其 REST API 使用， <strong>而非</strong> 託管 MCP。登錄目錄資料及
  工具名稱都不能證明符合協定或具備安全的授權機制。

## 概念工作流程

以下流程描述的是預期工作流程，並非已核實的託管服務
執行情況。依賴任何操作前，請先檢查最新工具結構描述及權限。
本課程不要求連接帳戶或發佈貼文。

1. **連接伺服器.** 供應商有文件說明，支援的
   OAuth 用戶端可透過瀏覽器登入，其他環境則可使用 API 金鑰。無頭執行
   本身並不表示不支援 OAuth。請核實用戶端和
   伺服器的實際功能；不要將憑證放入已提交的設定檔。
2. **列出連線.** 代理程式呼叫 `list_connections` 並取得已連接帳戶及其識別碼。
3. **撰寫草稿.** 代理程式呼叫 `create_post` <em>而不提供</em> 排程時間。貼文會儲存為草稿——不會發佈任何內容。
4. **附加媒體.** 在同一次呼叫中傳入公開圖片網址；伺服器會下載並驗證圖片。
5. **排程.** 在人手審批後， `update_post` 將狀態設為已排程，並指定 ISO 8601 時間。
6. **衡量成效.** 找出適用於該網絡的可用統計工具。
   供應商有文件說明 `post_stats` 適用於支援的 Mastodon 和 Bluesky 帳戶；
   查閱其 REST API 文件以取得 LinkedIn 分析資訊，不要假設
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

以下各項是評估具備寫入功能的整合時應遵循的設計要求，
並非聲稱已核實供應商未經執行的行為。

### 公開探索、經認證後執行

實作可以公開工具結構描述，同時要求執行時通過授權，
也可以同時保護兩者。不要假設 Publora 允許
匿名存取 `tools/list`：已發佈的原始碼快照會先檢查 API 金鑰，才處理
MCP 請求
([原始碼](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/src/index.js#L411-L434)).

如要實作目前版本的協定，請使用每個請求的中繼資料，
`server/discover`而非 `initialize` 握手。對受 OAuth 保護的操作，
請遵循目前規範的 `401` 挑戰、受保護資源中繼資料
及授權伺服器探索要求。公開探索是部署
選擇，並不代表獲准呼叫工具。

### 註冊：動態用戶端註冊及其替代方案

供應商有文件說明瀏覽器 OAuth 登入，但此處尚未核實託管服務的中繼資料、PKCE、
更新令牌行為及註冊機制。
選擇註冊流程前，請檢查實際的受保護資源中繼資料及相關
授權伺服器。

動態用戶端註冊 (DCR) 可讓用戶端向授權
伺服器註冊。在 MCP 2026-07-28 中，應將其視為已棄用的相容性功能。
建議的替代方案是用戶端 ID 中繼資料文件 (CIMD)：用戶端會
在 HTTPS 網址上託管其元資料，並以該網址作為 `client_id`。亦支援預先註冊。
用戶端須驗證授權回應的發行者、使用 PKCE，並
取得適用於指定資源的令牌。不要假設伺服器支援 CIMD，請先核實。
。

### 工具註解並非裝飾

在你的實作中，為工具提供有用的標題及適用提示：
`readOnlyHint`, `destructiveHint`, `idempotentHint`，以及 `openWorldHint`.

用戶端可能會在顯示確認選項時使用這些提示。這些提示
並不可信，也不能代替授權或審批強制措施；伺服器必須自行執行
規則。請檢查各連接器目錄的最新審核要求，
不要假設有適用於所有目錄的統一政策。

### 避免使用臆造的識別碼

從 `list_connections` 複製平台識別碼，不要自行猜測。
在你的伺服器中，變更或發佈貼文前，須先驗證這些識別碼及其所有權。
此處尚未核實供應商端的拒絕處理方式。

遇到未知或未獲授權的識別碼時，應拒絕操作，而非依據猜測值採取行動。

### 在發佈前出錯，並提供可採取行動的訊息

部分網絡要求附加媒體。排程前請先驗證各平台的特定要求，
並回傳指出缺少項目的錯誤訊息。

例如，「Instagram 要求附加媒體——請附加圖片或影片」比
籠統的 `400` 錯誤更具可操作性。

### 讓重試更安全

不要假設 `create_post` 或 `update_post` 會接受或強制執行
冪等性金鑰：其託管服務的行為尚未核實。請查閱最新
結構描述及供應商的重試合約。如果逾時令發佈結果變得不確定，
應先檢查現有貼文再重試，避免建立
另一則貼文。

對於你自行管理的伺服器，應接受冪等性金鑰，並將其繫結至呼叫者和
請求；拒絕互相衝突的重複使用，並在完全相同的
重試時重播已記錄的結果。依賴此保證前，請使用注入的發佈
供應商測試重複及並行請求。

### 提供不會發佈任何內容的測試方法

測試寫入路徑時，請使用供應商文件說明的沙盒或注入式發佈器。
自行編造的目標字串並非安全界線；不要假設它會
阻止內容發佈。

對於你自行管理的伺服器，請將測試憑證及目的地與
正式環境隔離，測試審批及重複請求處理，並確認
發佈器沒有收到來自真實帳戶的請求。不要只為了查明是否存在未記錄的無操作功能，
而進行修改性探測。

## 練習與檢查

根據上述情境，撰寫一份三步提案：向人員展示草稿和
目的地、記錄審批，然後排程已審批的內容。
現在假設排程呼叫逾時。不要盲目地再次寫入：
先檢查現有貼文及供應商的重試合約。單靠提示
並不能強制執行審批；必須由政策層或分開的憑證
加以強制。

如果唯讀探索請求失敗，請檢查供應商的認證和
協定文件。不要透過向真實帳戶發佈內容來探測權限。
若沒有文件說明的沙盒，請只在紙上進行本練習。

## 摘要

- 發佈步驟由瀏覽器移至撰寫內容的同一段對話中，而先撰寫草稿的習慣可讓人員參與其中。請準確理解這代表甚麼：草稿只是一種慣例，並非安全界線。同一組憑證可以用來排程或發佈，因此任何需要真正審批關卡的人，都必須在工具介面之外強制執行——使用分開的憑證，或在伺服器前置入政策層。
- 各網絡的差異——媒體要求、串文、回覆控制——由伺服器集中處理，而非由每個與之互動的代理程式各自處理。
- 供應商有文件說明多種用戶端整合。某個特定
  整合是否支援目前版本的協定探索或 CIMD，必須
  另行核實；此處兩者均未經核實。

## 參考資料

- [Publora MCP 伺服器 (原始碼)](https://github.com/publora/mcp-server)
- [Publora API 和 MCP 文件](https://docs.publora.com)
- [MCP 登錄目錄項目： `com.publora/mcp-server`](https://registry.modelcontextprotocol.io/v0/servers?search=com.publora/mcp-server)
- [MCP 規範——授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP 規範——工具與註解](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)

## 下一步

- 上一個可選案例： [API 管理](./apimsample.md)
- 返回： [案例研究概覽](./README.md)
- 完成案例後： [進階主題](../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->