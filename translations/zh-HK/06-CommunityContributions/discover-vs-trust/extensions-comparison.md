# 比較 Skills、Server Cards 和 Events

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Skills、Server Cards 和 Events 是 MCP 的官方擴充功能。三者目前均
處於 **Beta**: "歡迎實際使用。重大變更會有文件記錄。」每一項
都很容易被誤認為其他東西，而且都不代表
可以做任何事。本頁會說明每項擴充功能標準化的內容、其流程
如何運作，以及它不能證明甚麼。

想像一間酒店。Skill 是前台交給你的印刷程序，上面蓋有提供
程序的櫃檯印章。Server Card 就是酒店門外的招牌。Event 則是包裹送到時，櫃檯致電
你房間的通知。你會先閱讀程序才照着做，對照招牌確認面前的人是否
櫃檯職員，然後仍會自行決定是否下樓領取包裹。
，然後仍會自行決定是否下樓領取包裹。

擴充功能預設為停用。伺服器會在
`server/discover`中宣告擴充功能，而用戶端只有在選擇啟用並看到
本實驗指定使用的 Python SDK `mcp==2.3.0`，沒有內置
任何三項功能的支援：搜尋其原始碼，找不到 `skills/list`,
`skills/get`, `events/list`, `events/poll`，亦找不到 `server-card`。因此
本頁唯一可執行的部分是 Server Card 選修內容，實驗會
以手動方式實作。

## 一覽

| | Skills | Server Cards | Events |
| --- | --- | --- | --- |
| <strong>擴充功能</strong> | `io.modelcontextprotocol/skills` | MCP Server Card，媒體類型 `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| <strong>階段</strong> | Beta，尚未說明目標階段 | Beta，尚未說明目標階段 | Beta，尚未說明目標階段 |
| **擴充功能概覽自以下日期起標示為 Beta：** | 2026-10-29 (規格亦於 `specification/beta/` 當日遷移) | 2026-10-29 | 2026-11-20 (規格於 2026-11-19 加入時已屬 Beta) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640)，Final。於 2026-04-23 開啟，於 2026-09-13 合併。 | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127)，Final。於 2026-01-21 開啟，於 2026-10-06 合併。 | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415)，Final。於 2026-10-05 開啟，於 2026-11-19 合併。 |
| <strong>標準化的內容</strong> | 透過 MCP 提供 Agent Skills： `skills/list`, `skills/get`，可選 `resources/directory/read`，以及含有 frontmatter 和檔案摘要清單的 skill 項目。檔案使用 `resources/read`. | 描述單一伺服器身分和連線詳細資料的 JSON 文件，連線前可透過 AI Catalog 找到，網址為 `/.well-known/ai-catalog.json` | 以引數訂閱上游事件： `events/list`，然後輪詢 (`events/poll`)、推送 (`events/stream`)或透過 webhook (`events/subscribe`) 傳送，並附有可恢復的游標 |
| <strong>由誰提供</strong> | 透過 MCP 連線的已連接 MCP 伺服器 | HTTP origin 上的伺服器營運者。Catalog 可指向其他網域上的卡片。 | 連接上游系統（例如郵件或事故管理系統）的 MCP 伺服器 |
| <strong>何時讀取</strong> | 在 `server/discover` 宣告擴充功能後，主機建立 skill 清單，或模型或使用者選擇 skill 時 | 連線至遠端 HTTP 伺服器之前，例如設定連線時 | 在 `server/discover` 宣告擴充功能後，訂閱時及每次事件到達時 |
| <strong>不能證明甚麼</strong> | 不能證明 skill 安全或由你以為的作者編寫。摘要只能證明檔案與項目相符，不能證明兩者都可信。skill 名稱不代表作者身份或認可。 | 沒有任何權威性。用戶端 MUST NOT 將卡片內容視為安全或存取控制決策的權威依據。不同使用者可能獲得不同的擴充功能支援。卡片不會列出工具。 | 不能證明 payload 真實或安全。Payload 不可信，與工具結果一樣。收到事件絕不代表授權 agent 採取行動。 |
| <strong>並非同一回事</strong> | 供應商提供的 skills，例如 [Microsoft Foundry agents 中的 skills (預覽版)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills)，由你在該產品內編寫並管理版本。主機 MUST NOT 讓 MCP 提供的 skill 假扮成本機檔案系統 skill。工具則是在伺服器上執行，而非指示模型。 | Registry `server.json`，發布者會在 MCP Registry 以經驗證的命名空間提交。 `server/discover`，這是即時且按連線而定的內容。按使用者列出的可呼叫工具目錄。 | `notifications/tools/list_changed` 以及其餘 `list_changed` 系列，它們只表示清單有所變更，不會攜帶引數、payload 或游標。 `notifications/resources/updated`。Tasks 用於追蹤用戶端自行啟動的操作。 |
| **本實驗的支援 `mcp==2.3.0`** | 無 | 無。本實驗以自訂程式碼擷取及驗證卡片。 | 無 |
| <strong>本實驗中的安排</strong> | 只作比較，並無執行 | 這項 [Beta 選修內容](README.md#elective-check-a-server-card-against-serverdiscover) | 只作比較，並無執行 |

如要並排查看 Registry 項目、Server Card、 `server/discover`和 `tools/list`
，請參閱
[認識伺服器的四種方式](README.md#four-ways-to-learn-about-a-server).

## 綁定來源的 Skills 探索

skill 的身分由兩部分組成：提供該 skill 的伺服器在主機上的標籤，以及該 skill 的 URI。
。兩部伺服器可以同時提供
`skill://refunds/SKILL.md`，但它們是兩個互不相關的 skills。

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

1. 伺服器會宣告 `resources` 和 `io.modelcontextprotocol/skills` 於
   `server/discover`。用戶端只有在 `skills/list` 和 `skills/get` 看到該宣告後才會呼叫。
   看到該宣告後才會呼叫。
2. `skills/list` 會傳回每個 skill 的 frontmatter，以及包含其所有檔案的完整清單
   ，並附有 SHA-256 摘要和大小。主機只有 URI 時，
   `skills/get` 會傳回該項目。未知的 URI 會傳回 `-32602`.
3. 主機讀取清單中的檔案時，MUST 驗證其大小和摘要，並
   MUST NOT 使用不相符的內容。亦 MUST 將
   `SKILL.md` frontmatter 與項目比較。
4. 主機 MUST 在 skill 內容進入模型上下文時，標記其來源伺服器，
   並 MUST 使用由主機指派的標籤識別伺服器，
   而非使用 `serverInfo.name`.
5. 如果主機保存了核准狀態，MUST 將其綁定至項目中的每個 `uri` 和
   `digest` 。若內容組合不同，核准即告撤銷，且
   主機 MUST 在載入或執行前再次徵求核准。

探索不代表授權。主機 MUST 將 skill 內容視為不可信輸入，
且 MUST NOT 將其視為比其他上下文更高權限的內容。主機端程式碼
執行及 `allowed-tools` 欄位需要明確的逐項 skill 核准。
規格容許主機在核准前禁止載入；本實驗的做法是
這樣做，並在清單有任何變更時再次徵求核准。

這項 [Skills 選修內容](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
會根據
`SkillsElectiveTests` 中的已記錄快照，逐一測試每個編號步驟。
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
本實驗沒有即時 `skills/list` 伺服器。

## 公開 Server Card 擷取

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

1. 進行網域層級探索的用戶端 SHOULD 嘗試
   `/.well-known/ai-catalog.json`.
2. Server Card 項目有一個 `identifier`、一個 `type` 值
   `application/mcp-server-card+json`，以及以下其中一項 `url` 或 `data`.
3. 用戶端 SHOULD 在取得卡片時傳送 `Accept: application/mcp-server-card+json` 。
   伺服器 MAY 將其卡片放在
   `<streamable-http-url>/server-card`.
4. 正式環境中的託管卡片 MUST 使用 HTTPS。HTTP 僅供本機開發使用，
   因此選修內容只會使用 `127.0.0.1`.
5. 用戶端 SHOULD 對照即時連線驗證卡片聲明，並在兩者不一致時
   優先採用執行階段的值。用戶端 MUST NOT 將卡片
   內容視為安全或存取控制決策的權威依據。

探索不代表授權。卡片是公開的預先描述。它
不會列舉工具，不會因使用者而異，而擴充功能支援則會
在 `server/discover`.

## 上游 Events 傳遞

此流程展示輪詢傳遞。推送和 webhook 會傳遞相同的
事件結構。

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

1. 用戶端 MUST NOT 向未 `events/*` 宣告擴充功能的伺服器傳送
   請求。
2. `events/list` 會描述每種事件類型。用戶端以名稱
   和引數訂閱，而 `null` 游標代表「從現在開始」。
3. 每個事件的結構均為 `{eventId, name, timestamp, data, cursor}`。用戶端
   會儲存游標並從該處恢復。
4. `truncated: true` 表示可能有事件被略過。用戶端 SHOULD 將
   其視為缺口，並保存最新游標。
5. Payload MUST 以與工具結果相同的謹慎方式處理，而
   用戶端 SHOULD 在 payload 傳送至模型前先行清理或隔離。

探索不代表授權。收到事件並不授權 agent
採取行動。後續工具呼叫會經過一般 MCP 授權；而在
本實驗這類主機中，亦會經過相同的工具核准關卡。

> [!NOTE]
> 這三種流程均屬 Beta 和選修內容。完成本
> 實驗不需要用到它們。請查看 [擴充功能概覽](https://modelcontextprotocol.io/extensions/overview)
> ，確認目前階段，再以任何一項為基礎進行開發。

## 來源出處

階段及日期：

- [擴充功能概覽](https://modelcontextprotocol.io/extensions/overview),
  這是各階段標籤及 Beta 說明的來源。其歷史記錄中的
  `modelcontextprotocol/modelcontextprotocol` 日期如下：
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29，Skills 和 Server
  Cards) 以及 `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20，Events).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  「將 Skills 規格移至 specification/beta/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  「以 Beta 階段新增 Events 擴充功能規格」，2026-11-19。
- SEP pull request 日期取自 GitHub：
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  和 [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

流程及規則：

- Skills：
  [概覽](https://modelcontextprotocol.io/extensions/skills/overview) 以及
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (能力協商 L35-67、skill URI L196-205、完整性 L476-512、
  安全注意事項 L921-958).
- Server Cards：
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) 以及
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (well-known URI L20-31、Catalog 項目 L33-43、用戶端流程 L102-126、
  一致性 L146-179、託管位置 L181-200、傳輸安全
  L287-290).
- Events：
  [概覽](https://modelcontextprotocol.io/extensions/events/overview) 以及
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (簡介 L11-17、後備方案 L78、輪詢游標 L281、缺口 L689、
  不可信 payload L823-831、授權 L837-843).
- 供應商 skills：
  [在 Microsoft Foundry agents 中使用 skills (預覽版)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  該功能能否使用 MCP 提供的 skills 尚未核實。
- SDK 支援：搜尋已安裝的 `mcp==2.3.0` 套件中的方法
  名稱及上述擴充功能識別碼，沒有找到任何相符項目。

返回 [實驗](README.md) 或返回 [社群貢獻](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->