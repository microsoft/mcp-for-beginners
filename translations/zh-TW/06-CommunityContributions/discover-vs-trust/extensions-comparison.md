# 比較技能、伺服器卡片與事件

> 本課程採用 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

技能、伺服器卡片與事件是 MCP 的官方擴充功能。三者皆處於
的 **Beta**: "歡迎實際使用。重大變更會有文件記錄。」每一項
都很容易被誤認為其他功能，而且它們都不代表你獲得了執行任何操作的許可
權。本頁會說明各項功能標準化的內容、運作流程，以及它們無法證明的事項
。

想像一間飯店。技能是櫃檯交給你的印刷版作業程序，上面蓋有提供程序的櫃檯印章
。伺服器卡片是飯店門口的招牌。事件則是包裹送達時，櫃檯打電話到你的房間通知你。你會
先閱讀程序再照著做，確認招牌上的資訊與櫃檯人員相符，
但仍會自行決定是否要下樓領取包裹。
（保留）

擴充功能預設為停用。伺服器會在
`server/discover`中宣告擴充功能，而用戶端只有在選擇啟用並看到
該宣告後才會使用它。本實驗室鎖定的 Python SDK `mcp==2.3.0`並未內建
這三項功能中的任何一項：搜尋其原始碼，找不到 `skills/list`,
`skills/get`, `events/list`, `events/poll`或 `server-card`。因此，
本頁唯一可執行的部分是伺服器卡片選修內容，而實驗室
是以手動方式實作此功能。

## 一覽

| | 技能 | 伺服器卡片 | 事件 |
| --- | --- | --- | --- |
| <strong>擴充功能</strong> | `io.modelcontextprotocol/skills` | MCP 伺服器卡片，媒體類型 `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| <strong>階段</strong> | Beta，尚未說明目標階段 | Beta，尚未說明目標階段 | Beta，尚未說明目標階段 |
| <strong>擴充功能總覽自</strong> | 2026-10-29 (起標示為 Beta，因為規格也在 `specification/beta/` 當天移至該階段) | 2026-10-29 | 2026-11-20 (規格於 2026-11-19 加入，當時為 Beta) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640)，Final。於 2026-04-23 開啟，於 2026-09-13 合併。 | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127)，Final。於 2026-01-21 開啟，於 2026-10-06 合併。 | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415)，Final。於 2026-10-05 開啟，於 2026-11-19 合併。 |
| <strong>標準化的內容</strong> | 透過 MCP 提供 Agent Skills： `skills/list`, `skills/get`、選用的 `resources/directory/read`，以及包含前置資料和檔案摘要清單的技能項目。檔案透過 `resources/read`. | 描述單一伺服器身分與連線詳細資料的 JSON 文件，連線前可透過 AI Catalog 找到，位於 `/.well-known/ai-catalog.json` | 使用參數訂閱上游事件： `events/list`，接著輪詢 (`events/poll`)、推送 (`events/stream`)或透過 webhook (`events/subscribe`) 傳遞，並附有可續傳的游標 |
| <strong>由誰提供</strong> | 透過 MCP 連線連接的 MCP 伺服器 | HTTP 來源上的伺服器營運者。目錄可以指向其他網域上的卡片。 | 橋接上游系統（例如郵件或事件）的已連線 MCP 伺服器 |
| <strong>何時讀取</strong> | 在 `server/discover` 宣告擴充功能之後，於主機建立技能清單時，或模型或使用者選取技能時 | 連線至遠端 HTTP 伺服器之前，例如設定連線時 | 在 `server/discover` 宣告擴充功能之後，於訂閱時及每次收到事件時 |
| <strong>無法證明的事項</strong> | 技能安全無虞，或由你以為的對象撰寫。摘要只能證明檔案與項目相符，不能證明兩者值得信任。技能名稱不代表作者身分或背書。 | 任何具權威性的資訊。用戶端不得將卡片內容視為安全性或存取控制決策的權威依據。各使用者支援的擴充功能可能不同。卡片不會列出工具。 | 酬載內容真實或安全。酬載是不受信任的，就像工具結果一樣。收到事件絕不代表已授權代理程式採取行動。 |
| <strong>不同於</strong> | 例如廠商提供的技能，像是 [Microsoft Foundry agents 中的技能 (預覽版)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills)，這些技能由你在該產品中撰寫並建立版本。主機不得讓 MCP 提供的技能模仿本機檔案系統技能。工具則是在伺服器上執行，而非指示模型。 | 登錄檔 `server.json`，發布者會在經過驗證的命名空間下，將項目提交至 MCP Registry。 `server/discover`，這是即時且依連線而定的。按使用者區分、列出你獲准呼叫之工具的目錄。 | `notifications/tools/list_changed` 以及其他 `list_changed` 系列；它們只表示清單有所變更，不包含參數、酬載或游標。 `notifications/resources/updated`。工作會追蹤用戶端自行啟動的操作。 |
| **本實驗室的支援情況 `mcp==2.3.0`** | 無 | 無。本實驗室使用自有程式碼擷取並驗證卡片。 | 無 |
| <strong>本實驗室中的情況</strong> | 僅供比較，不會執行 | 此處的 [Beta 選修內容](README.md#elective-check-a-server-card-against-serverdiscover) | 僅供比較，不會執行 |

如需並列比較登錄項目、伺服器卡片、 `server/discover`和 `tools/list`
，請參閱
[了解伺服器的四種方式](README.md#four-ways-to-learn-about-a-server).

## 綁定來源的技能探索

技能的身分由兩部分組成：提供該技能的主機對伺服器所使用的標籤，以及技能的 URI
。兩部伺服器可以都提供
`skill://refunds/SKILL.md`，但這是兩個毫無關聯的技能。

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
   `server/discover`。用戶端只有在 `skills/list` 和 `skills/get` 都看到該宣告後，才會呼叫。
   （保留）
2. `skills/list` 會傳回每個技能的前置資料，以及其所有檔案的完整清單
   ，其中包含 SHA-256 摘要和大小。當主機只有 URI 時，
   `skills/get` 會傳回該單一項目。未知的 URI 會傳回 `-32602`.
3. 主機讀取清單中的檔案時，必須驗證檔案大小與摘要，且
   不得使用不相符的內容。主機也必須將
   `SKILL.md` 前置資料與項目進行比對。
4. 主機必須在技能內容進入模型脈絡時，標記其來源伺服器，並且
   必須使用由主機指派的標籤識別伺服器，
   而非 `serverInfo.name`.
5. 如果主機保存了核准狀態，就必須將其綁定至項目中的每個 `uri` 和
   `digest` 。集合不同代表核准已撤銷，且
   主機在載入或執行前必須再次徵求核准。

探索不等於許可。主機必須將技能內容視為不受信任的輸入
且不得將其視為比其他脈絡更高的權限。主機端程式碼
執行和 `allowed-tools` 欄位需要針對每項技能明確取得核准。
規格允許主機將載入動作本身設為須經核准；本實驗室的做法是
如此處理，並在清單變更時再次徵求核准。

「 [技能選修內容](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
會使用記錄的快照測試每個編號步驟，快照位於
`SkillsElectiveTests` 中
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
本實驗室沒有即時的 `skills/list` 伺服器。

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

1. 執行網域層級探索的用戶端應嘗試
   `/.well-known/ai-catalog.json`.
2. 伺服器卡片項目具有 `identifier`、一個 `type` ，且以下項目恰有一個
   `application/mcp-server-card+json`或 `url` 。 `data`.
3. 用戶端應傳送 `Accept: application/mcp-server-card+json` ，前提是其
   取得卡片。伺服器可將卡片託管於
   `<streamable-http-url>/server-card`.
4. 正式環境中的託管卡片必須使用 HTTPS。HTTP 僅供本機開發使用，
   因此選修內容僅使用 `127.0.0.1`.
5. 用戶端應將卡片中的聲明與即時連線進行驗證，並在兩者不一致時
   優先採用執行階段的值。用戶端不得將卡片
   內容視為安全性或存取控制決策的權威依據。

探索不等於許可。卡片是公開且預先提供的描述。它
不會列舉工具、不是依使用者區分，而且擴充功能支援狀態會在
中協商。 `server/discover`.

## 上游事件傳遞

此序列展示輪詢傳遞方式。推送和 webhook 傳遞的
事件內容形狀相同。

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

1. 用戶端不得傳送 `events/*` 要求給尚未
   宣告該擴充功能的伺服器。
2. `events/list` 會描述每種事件類型。用戶端使用名稱
   和參數訂閱，而 `null` 游標代表「從現在開始」。
3. 每個事件的內容都是 `{eventId, name, timestamp, data, cursor}`。用戶端會
   儲存游標，並從該游標繼續。
4. `truncated: true` 表示事件可能遭到略過。用戶端應將
   其視為間隔，並保存新的游標。
5. 酬載必須以與工具結果相同的謹慎程度處理，而且
   用戶端應在酬載送達模型前，先進行清理或加以隔離。

探索不等於許可。收到事件並不代表授權代理程式
採取行動。後續工具呼叫仍須經過一般 MCP 授權；在
像本實驗室這樣的主機中，也必須通過相同的工具核准關卡。

> [!NOTE]
> 這三種流程都屬於 Beta 且為選用功能。完成本
> 實驗室不需要用到它們。建置前請查看 [擴充功能總覽](https://modelcontextprotocol.io/extensions/overview)
> ，確認目前階段。

## 來源出處

階段與日期：

- [擴充功能總覽](https://modelcontextprotocol.io/extensions/overview),
  各階段標籤與 Beta 說明的來源。其歷史記錄中的
  `modelcontextprotocol/modelcontextprotocol` 日期標示如下：
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29，Skills 和 Server
  Cards) 以及 `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20，Events).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  「將 Skills 規格移至 specification/beta/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  「以 Beta 階段新增 Events 擴充功能規格」，2026-11-19。
- SEP 提取要求日期來自 GitHub：
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  和 [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

流程與規則：

- Skills：
  [總覽](https://modelcontextprotocol.io/extensions/skills/overview) 和
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (能力協商 L35-67、技能 URI L196-205、完整性 L476-512、
  安全性考量 L921-958).
- Server Cards：
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) 和
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (知名 URI L20-31、目錄項目 L33-43、用戶端流程 L102-126、
  一致性 L146-179、託管位置 L181-200、傳輸安全性
  L287-290).
- Events：
  [總覽](https://modelcontextprotocol.io/extensions/events/overview) 和
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (簡介 L11-17、備援方式 L78、輪詢游標 L281、間隔 L689、
  不受信任的酬載 L823-831、授權 L837-843).
- 廠商技能：
  [在 Microsoft Foundry agents 中使用技能 (預覽版)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  該功能是否能使用 MCP 提供的技能，尚未驗證。
- SDK 支援：搜尋已安裝的 `mcp==2.3.0` 套件中上述方法
  名稱和擴充功能識別碼，沒有找到任何相符項目。

返回 [實驗室](README.md) 或前往 [社群貢獻](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->