# 案例研究：使用遠端 MCP 伺服器從代理程式發佈至社交網絡

> **免責聲明:** 多項服務和開源專案都可以發佈至社交網絡，團隊亦可以直接整合各個網絡的 API。以下情境是一個具體例子，說明如何設計和使用 **具備寫入能力的遠端 MCP 伺服器** 。Publora 是一項設有免費方案的商業服務；本文所述的模式適用於任何代表用戶執行不可逆操作的 MCP 伺服器。

## 概覽

本課程以 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **所需時間:** 20 至 40 分鐘，不包括設定帳戶的時間。
請完成 [文件案例](./docs-mcp/README.md) 並重溫
[安全性](../02-Security/README.md)。這是一項紙上練習，
毋須 Publora 帳戶或社交網絡的存取權限。

一個 <em>具備寫入能力的</em> 工具會更改資料或執行外部操作。草稿
不等同於強制執行的審批關卡。 <em>冪等性</em> 是指根據已記錄的約定，重複提出
相同請求只會產生一次預期效果。
OAuth 讓用戶無須
分享密碼，便能授予應用程式有限的存取權限。PKCE (Proof Key for Code Exchange) 有助防止 OAuth
授權碼被截取。

## 學習目標

- 區分草稿與由伺服器強制執行的審批界線。
- 識別在發佈請求結果不明時的安全做法。

以下產品功能說明來自供應商的
[修訂版本 baa17aa7 的 README](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/README.md).
原始碼快照與託管服務有所不同。本文並未驗證託管服務的協定、發佈、
重試及測試行為；亦未確認
任何一個版本實作了 MCP 2026-07-28。

代理程式可能會為多個網絡草擬帖文，而各網絡都有自己的 API 和
媒體規則。發佈工具可以執行下一步，但錯誤呼叫
可能會令內容公開。本案例着重保障該寫入操作的措施。

## 情境

一個小型開發者關係團隊在代理程式內草擬帖文 (Claude、VS Code、Cursor——使用哪個用戶端並不重要)。他們希望代理程式能夠：

- 查看團隊已連接哪些社交帳戶；
- 草擬帖文並保留為草稿，供人手審批；
- 附加圖片；
- 在選定時間排程發佈至多個網絡；
- 以及日後報告帖文的表現。

最重要的是，他們希望在仍然進行實驗時，代理程式 <em>無法</em> 意外發佈內容。

## 使用的工具

- [Publora MCP Server](https://github.com/publora/mcp-server) ——供應商
  記載了一項託管的 Streamable HTTP 服務，提供發佈、排程、
  媒體及帳戶工具。其目前的 README 指出，LinkedIn 分析功能
  可透過其 REST API 使用， <strong>而非</strong> 透過託管 MCP 使用。登錄目錄中的條目和
  工具名稱並不能證明符合協定或授權安全。

## 概念工作流程

以下步驟描述的是預期工作流程，而非經驗證的託管服務
執行情況。依賴任何操作前，請檢查目前的工具結構定義及權限。
本課程中，請勿連接帳戶或發佈帖文。

1. **連接伺服器.** 供應商記載，受支援的
   OAuth 用戶端可使用瀏覽器登入，其他環境則可使用 API 金鑰。無介面執行
   本身並不代表不支援 OAuth。請確認用戶端和
   伺服器的實際功能；切勿將憑證放入提交的設定檔。
2. **列出連接.** 代理程式呼叫 `list_connections` 並取得已連接的帳戶及其識別碼。
3. **草擬.** 代理程式呼叫 `create_post` <em>而不指定</em> 排程時間。帖文會儲存為草稿，不會發佈任何內容。
4. **附加媒體.** 在同一次呼叫中傳入公開圖片的 URL；伺服器會下載並驗證圖片。
5. **排程.** 經人手批准後， `update_post` 會將狀態設為已排程，並使用 ISO 8601 時間。
6. **量度.** 查找適用於該網絡的可用統計工具。
   供應商記載 `post_stats` 適用於受支援的 Mastodon 和 Bluesky 帳戶；
   至於 LinkedIn 分析，請參閱其 REST API 文件，切勿假設
   較舊的 `linkedin_post_stats` MCP 工具仍然存在於託管服務上。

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

以下內容是在評估具備寫入能力的整合時應考慮的設計要求，
並非聲稱已驗證未經執行的供應商行為。

### 開放探索，經驗證後執行

實作可以公開工具的結構定義，同時要求執行時取得授權，
亦可以同時保護兩者。不要假設 Publora 容許
匿名 `tools/list`：已公開的原始碼快照會在處理
MCP 請求前檢查 API 金鑰
([原始碼](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/src/index.js#L411-L434)).

對於實作目前協定的系統，請使用每個請求的中繼資料和
`server/discover`，而非 `initialize` 握手。對於受 OAuth 保護的操作，
請遵循目前規範有關 `401` 質詢、受保護資源中繼資料，
以及授權伺服器探索的要求。開放探索是部署
選擇，不代表有權呼叫工具。

### 註冊：動態用戶端註冊及其替代方案

供應商記載了瀏覽器 OAuth 登入，但本文未驗證託管服務的中繼資料、PKCE、
重新整理權杖的行為及註冊機制。
選擇註冊流程前，請檢查實際的受保護資源中繼資料及相關
授權伺服器。

動態用戶端註冊 (DCR) 讓用戶端向授權
伺服器註冊。在 MCP 2026-07-28 中，應將其視為已棄用的相容性機制。
建議的替代方案是用戶端 ID 中繼資料文件 (CIMD)：用戶端
在一個 HTTPS URL 託管其中繼資料，並將該 URL 用作其 `client_id`。亦支援
預先註冊。用戶端會驗證授權回應的發行者、使用 PKCE，
並為目標資源請求權杖。假設伺服器支援 CIMD 前，
請先檢查實際伺服器。

### 工具註解並非裝飾

在實作中，為工具提供有用的標題和適用的提示：
`readOnlyHint`, `destructiveHint`, `idempotentHint`和 `openWorldHint`.

用戶端可以在顯示確認選項時使用這些提示。它們是
不可信的提示，不能用來強制執行授權或審批；伺服器必須執行
自己的規則。請檢查每個連接器目錄目前的審核要求，
切勿假設存在通用政策。

### 避免憑空編造識別碼

從 `list_connections` 複製平台識別碼，而非猜測。
在你的伺服器中，更改或發佈帖文前，請驗證這些識別碼及其
擁有權。本文未驗證供應商端的拒絕行為。

應拒絕未知或未獲授權的識別碼，而非根據猜測的值執行操作。

### 在發佈前報錯，並提供可採取行動的訊息

部分網絡要求附加媒體。排程前，請驗證各平台的特定要求，
並回傳指出缺少哪項要求的錯誤。

例如，「Instagram 要求附加媒體——請附加圖片或影片」比一般的
通用 `400` 錯誤更能讓用戶採取行動。

### 確保重試安全

不要假設 `create_post` 或 `update_post` 接受或強制執行
冪等性金鑰：其託管服務的行為未經驗證。請查找目前的
結構定義並閱讀供應商的重試約定。如果逾時令發佈
結果不明，請在重試前檢查現有帖文，而非建立
另一則帖文。

對於由你控制的伺服器，應接受冪等性金鑰，將其綁定至呼叫者及
請求、拒絕有衝突的重用，並對相同的
重試回傳已記錄的結果。依賴此保證前，請使用注入的發佈
服務供應者測試重複和並行請求。

### 提供不會發佈任何內容的測試方法

測試寫入流程時，請使用供應商記載的沙盒或注入的發佈
服務。虛構的目標字串並非安全界線；不要假設它
能防止發佈。

對於由你控制的伺服器，應將測試憑證和目的地與
正式環境隔離，測試審批及重複請求的處理，並確認
發佈服務未收到任何針對真實帳戶的請求。切勿僅為
查明是否存在未記載的空操作而執行會更改資料的探測。

## 練習與檢查

根據上述情境，寫出一個三步提案：向人員顯示草稿和
目的地、記錄批准，然後排程已批准的內容。
現在假設排程呼叫逾時。不要盲目發送第二次寫入請求：
應先檢查現有帖文及供應商的重試約定。單靠提示
不能強制執行審批；必須由政策層或獨立憑證
強制執行。

如果唯讀探索請求失敗，請查閱供應商的驗證及
協定文件。不要透過向真實
帳戶發佈內容來探測權限。如果沒有已記載的沙盒，請只在紙上進行此練習。

## 總結

- 發佈步驟從瀏覽器移至撰寫內容的同一個對話中，而先建立草稿的習慣讓人員參與其中。必須清楚區分：草稿是一種慣例，而非界線。同一組憑證可以排程或發佈，因此需要真正審批關卡的人，必須在工具介面以外強制執行，例如使用獨立憑證，或在伺服器前設置政策層。
- 各網絡的差異——媒體要求、討論串及回覆控制——只需在伺服器處理一次，毋須在每個與之通訊的代理程式中處理。
- 供應商記載了多種用戶端整合。個別
  整合是否支援目前協定的探索或 CIMD，必須
  分別檢查；本文並未驗證這兩項功能。

## 參考資料

- [Publora MCP Server (原始碼)](https://github.com/publora/mcp-server)
- [Publora API 及 MCP 文件](https://docs.publora.com)
- [MCP Registry 條目： `com.publora/mcp-server`](https://registry.modelcontextprotocol.io/v0/servers?search=com.publora/mcp-server)
- [MCP 規範——授權](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP 規範——工具及註解](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)

## 下一步

- 上一個選修案例： [API 管理](./apimsample.md)
- 返回： [案例研究概覽](./README.md)
- 完成案例後： [進階主題](../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->