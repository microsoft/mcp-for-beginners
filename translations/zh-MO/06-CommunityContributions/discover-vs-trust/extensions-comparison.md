# 比較技能、伺服器卡片與事件

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

技能、伺服器卡片與事件是 MCP 的官方擴充功能。三者均處於
測試 <strong>版</strong>: "歡迎在實際使用中採用。如有重大變更，將會記錄。」每一項
都很容易被誤以為是其他東西，而且它們都不代表獲准
執行任何操作。本頁會說明各項標準化的內容、其流程如何
運作，以及它們不能證明甚麼。

想像一間酒店。技能是一份印好的操作程序，由前台人員
交給你，上面蓋有交付它的櫃台印章。伺服器卡片是
門外的招牌。事件則是包裹送到時，櫃台打電話到你房間通知你。你會
先閱讀操作程序再照着做，核對招牌與櫃台人員是否相符，
但仍會自行決定是否下樓領取包裹。

擴充功能預設為停用。伺服器會在
`server/discover`中宣告擴充功能，而用戶端只有在選擇啟用並看到該
宣告後才會使用。此實驗課程指定使用的 Python SDK， `mcp==2.3.0`，沒有內置
對這三項功能中任何一項的支援：搜尋其原始碼，找不到 `skills/list`,
`skills/get`, `events/list`, `events/poll`，也找不到 `server-card`。因此，
本頁唯一可執行的部分是伺服器卡片選修內容，該部分由實驗課程
以手動方式實作。

## 一覽

| | 技能 | 伺服器卡片 | 事件 |
| --- | --- | --- | --- |
| <strong>擴充功能</strong> | `io.modelcontextprotocol/skills` | MCP 伺服器卡片，媒體類型 `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| <strong>階段</strong> | 測試版，尚未說明目標階段 | 測試版，尚未說明目標階段 | 測試版，尚未說明目標階段 |
| **擴充功能概覽中的測試版標籤，自** | 2026-10-29 (規格亦改為 `specification/beta/` 該日) | 2026-10-29 | 2026-11-20 (該規格於 2026-11-19 加入時已標記為測試版) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640)，已定稿。於 2026-04-23 開啟，於 2026-09-13 合併。 | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127)，已定稿。於 2026-01-21 開啟，於 2026-10-06 合併。 | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415)，已定稿。於 2026-10-05 開啟，於 2026-11-19 合併。 |
| <strong>標準化的內容</strong> | 透過 MCP 提供 Agent Skills： `skills/list`, `skills/get`，可選 `resources/directory/read`，以及包含前置資料和檔案摘要清單的技能項目。檔案使用 `resources/read`. | 描述單一伺服器身分與連線詳細資料的 JSON 文件，會在連線前透過 AI Catalog 找到 `/.well-known/ai-catalog.json` | 訂閱上游事件，並提供以下參數： `events/list`，然後透過輪詢 (`events/poll`)、推送 (`events/stream`)或 webhook (`events/subscribe`) 傳送事件，並可使用可恢復的游標 |
| <strong>由誰提供</strong> | 已連線的 MCP 伺服器，透過 MCP 連線提供 | 伺服器營運者，透過 HTTP 來源提供。目錄可指向其他網域上的卡片。 | 橋接郵件或事件等上游系統的已連線 MCP 伺服器 |
| <strong>何時讀取</strong> | 在 `server/discover` 宣告擴充功能後，主機建立技能清單時，或模型或使用者選擇技能時 | 連線至遠端 HTTP 伺服器之前，例如設定連線時 | 在 `server/discover` 宣告擴充功能後，訂閱時及每次收到事件時 |
| <strong>不能證明甚麼</strong> | 技能安全，或由你以為的作者撰寫。摘要只能證明檔案與項目相符，不能證明兩者可信。技能名稱不代表作者身分或背書。 | 任何權威性。用戶端絕不可將卡片內容視為安全或存取控制決策的權威依據。不同使用者可獲得的擴充功能支援可能不同。卡片不會列出任何工具。 | 負載內容真實或安全。負載是不可信資料，如同工具結果。收到事件絕不會授權代理執行操作。 |
| <strong>並非同一回事</strong> | 供應商技能，例如 [Microsoft Foundry agents 中的技能 (預覽版)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills)，你可在該產品內撰寫並設定版本。主機絕不可讓 MCP 提供的技能仿冒本機檔案系統技能。工具則是在伺服器上執行，而非用來指示模型。 | 登錄庫 `server.json`，發布者會在經驗證的命名空間下，將項目提交至 MCP Registry。 `server/discover`，屬於即時資料，並按連線而定。可供你呼叫工具的個人化目錄。 | `notifications/tools/list_changed` 以及其餘 `list_changed` 系列，只表示清單有所變更，不會攜帶參數、負載或游標。 `notifications/resources/updated`。工作則追蹤由用戶端自行啟動的操作。 |
| **本實驗課程的支援 `mcp==2.3.0`** | 無 | 無。本實驗課程會使用自訂程式碼擷取及驗證卡片。 | 無 |
| <strong>本實驗課程中的內容</strong> | 此處僅作比較，不會執行 | 此處的 [測試版選修內容](README.md#elective-check-a-server-card-against-serverdiscover) | 此處僅作比較，不會執行 |

如要並排查看登錄庫項目、伺服器卡片、 `server/discover`及 `tools/list`
，請參閱
[了解伺服器的四種方式](README.md#four-ways-to-learn-about-a-server).

## 綁定來源的技能探索

技能的身分由兩部分組成：提供技能的主機為伺服器指定的標籤，
以及技能的 URI。兩部伺服器可以各自提供
`skill://refunds/SKILL.md`，但它們是兩項互不相關的技能。

```mermaid
sequenceDiagram
    participant User
    participant Host
    participant Server as Server labeled docs-server
    Host->>Server: server/discover
    Server-->>Host: capabilities: resources + io.modelcontextprotocol/skills
    Host->>Server: skills/list
    Server-->>Host: entries: uri, frontmatter, resources[uri, digest, size]
    Host->>User: Show skill, its origin, and its content on request
    User-->>Host: Approve this skill (bound to every uri and digest)
    Host->>Server: resources/read skill://pdf-processing/SKILL.md
    Server-->>Host: SKILL.md bytes
    Host->>Host: Verify size, digest, and frontmatter, then tag with origin
    Note over Host,Server: Later, skills/list or skills/get shows a different resources set
    Host->>User: Prior approval is revoked. Ask again before loading.
```

1. 伺服器會宣告 `resources` 及 `io.modelcontextprotocol/skills` 於
   `server/discover`。用戶端只會在 `skills/list` 及 `skills/get` 之後呼叫
   看到該宣告。
2. `skills/list` 會傳回每項技能的前置資料，以及其檔案的完整清單，
   包括 SHA-256 摘要和大小。若主機只有 URI，
   `skills/get` 會傳回該單一項目。未知的 URI 會傳回 `-32602`.
3. 主機讀取清單中的檔案時，必須驗證其大小和摘要，且
   絕不可使用不相符的內容。主機亦必須將
   `SKILL.md` 前置資料與項目作比較。
4. 主機必須在技能內容進入模型上下文時，標示其來源伺服器；
   並且必須使用由主機指定的標籤識別伺服器，
   而非使用 `serverInfo.name`.
5. 若主機持續保存某項核准，必須將核准綁定至項目中的每個 `uri` 及
   `digest` 。項目中的資料只要有所不同，核准便會失效；
   主機必須在載入或執行前再次詢問。

探索不等於許可。主機必須將技能內容視為不可信輸入，
且絕不可將其視為比其他上下文更高級別的權限。主機端程式碼
執行及 `allowed-tools` 欄位需要逐項技能取得明確核准。
規格容許主機在核准前禁止載入；本實驗課程的做法是
如此處理，並在清單有任何變更時再次詢問。

「 [技能選修內容](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
」會根據
`SkillsElectiveTests` 中的記錄快照，逐一測試每個編號步驟
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
此實驗課程不包含即時的 `skills/list` 伺服器。

## 公開伺服器卡片擷取

```mermaid
sequenceDiagram
    participant Client
    participant Origin as Operator origin
    participant Server as MCP server
    Client->>Origin: GET /.well-known/ai-catalog.json
    Origin-->>Client: AI Catalog (application/ai-catalog+json)
    Client->>Client: Pick entries of type application/mcp-server-card+json
    Client->>Origin: GET card url, Accept: application/mcp-server-card+json
    Origin-->>Client: Server Card
    Client->>Client: Validate against the pinned card schema
    Client->>Server: Connect, then server/discover
    Server-->>Client: serverInfo, supportedVersions, capabilities
    Client->>Client: Compare. Where they disagree, prefer server/discover.
    Note over Client,Server: The card grants nothing. Tools still go through host approval.
```

1. 進行網域層級探索的用戶端應嘗試
   `/.well-known/ai-catalog.json`.
2. 伺服器卡片項目包含 `identifier`、 `type` 的
   `application/mcp-server-card+json`，並且必須在 `url` 或 `data`.
3. 用戶端應傳送 `Accept: application/mcp-server-card+json` 當它
   取得卡片時。伺服器可將卡片託管於
   `<streamable-http-url>/server-card`.
4. 正式環境中，託管的卡片必須使用 HTTPS。HTTP 僅供本機開發使用，
   因此選修內容只會使用 `127.0.0.1`.
5. 用戶端應核對卡片聲明與即時連線的內容，若兩者不符，
   則應優先採用執行時的值。用戶端絕不可將卡片內容視為
   安全或存取控制決策的權威依據。

探索不等於許可。卡片是預先公開的描述，
不會列出工具、不因使用者而異，且擴充功能支援須經
協商 `server/discover`.

## 上游事件傳送

此流程展示輪詢傳送方式。推送及 webhook 會傳送相同的
事件資料結構。

```mermaid
sequenceDiagram
    participant Agent as Agent runtime
    participant Client
    participant Server
    Client->>Server: server/discover
    Server-->>Client: capabilities: io.modelcontextprotocol/events
    Client->>Server: events/list
    Server-->>Client: name, inputSchema, payloadSchema, delivery
    Client->>Server: events/poll {name, arguments, cursor: null}
    Server-->>Client: {events: [], cursor, nextPollMs}
    Client->>Server: events/poll {name, arguments, cursor}
    Server-->>Client: {events: [eventId, name, timestamp, data, cursor], cursor}
    Client->>Client: Persist cursor, deduplicate by eventId
    Client->>Agent: Hand over the payload as untrusted data
    Note over Agent,Server: Any follow-up tool call goes through normal authorization
    Client->>Server: After a restart, events/poll with the stored cursor
    Server-->>Client: If it can't resume there, {events: [], cursor: fresh, truncated: true}
```

1. 用戶端絕不可向尚未 `events/*` 宣告擴充功能的伺服器傳送
   請求。
2. `events/list` 會描述每種事件類型。用戶端以名稱及參數
   進行訂閱，而 `null` 游標則表示「從現在開始」。
3. 每次事件發生時都會以 `{eventId, name, timestamp, data, cursor}`表示。用戶端會
   儲存游標，並從該位置繼續接收。
4. `truncated: true` 表示可能有事件遭到略過。用戶端應將
   其視為資料缺口，並保存新的游標。
5. 必須以與工具結果相同的謹慎程度處理負載，而
   用戶端應在負載送達模型前先清理或置於沙盒中。

探索不等於許可。收到事件並不代表授權代理
執行操作。後續工具呼叫須遵循一般 MCP 授權流程；而在
本實驗課程這類主機中，亦須通過相同的工具核准關卡。

> [!NOTE]
> 這三種流程均為測試版及選修功能。完成本
> 實驗課程並不需要使用它們。請查看 [擴充功能概覽](https://modelcontextprotocol.io/extensions/overview)
> ，確認目前階段，再決定是否以任何一項為基礎進行開發。

## 來源溯源

階段及階段日期：

- [擴充功能概覽](https://modelcontextprotocol.io/extensions/overview),
  各階段標籤及測試版說明的來源。其歷史記錄中的
  `modelcontextprotocol/modelcontextprotocol` 日期列出了各標籤：
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29，技能及伺服器
  卡片) ，以及 `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20，事件).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  「將技能規格移至規格/測試/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  「以測試版加入事件擴充功能規格」，2026-11-19。
- SEP 拉取請求日期來自 GitHub：
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  及 [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

流程及規則：

- 技能：
  [概覽](https://modelcontextprotocol.io/extensions/skills/overview) 及
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (能力協商 L35-67、技能 URI L196-205、完整性 L476-512、
  安全性考量 L921-958).
- 伺服器卡片：
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) 及
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (well-known URI L20-31、目錄項目 L33-43、用戶端流程 L102-126、
  一致性 L146-179、託管位置 L181-200、傳輸安全性
  L287-290).
- 事件：
  [概覽](https://modelcontextprotocol.io/extensions/events/overview) 及
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (簡介 L11-17、後備方式 L78、輪詢游標 L281、資料缺口 L689、
  不可信負載 L823-831、授權 L837-843).
- 供應商技能：
  [將技能與 Microsoft Foundry agents 搭配使用 (預覽版)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  該功能能否使用 MCP 提供的技能，尚未經證實。
- SDK 支援：在已安裝的 `mcp==2.3.0` 套件中搜尋上述方法
  名稱及擴充功能識別碼，未有任何結果。

返回 [實驗課程](README.md) 或前往 [社群貢獻](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->