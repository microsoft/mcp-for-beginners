# 比較 Skills、Server Cards 與 Events

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Skills、Server Cards 和 Events 是 MCP 的官方擴充功能。這三者皆處於
「 **Beta**: "歡迎實際使用。重大變更會有文件記錄。」每一項
都很容易被誤認為其他事物，而且它們都不代表獲准
執行任何操作。本頁會說明各項標準化的內容、其流程
運作方式，以及它們無法證明的事項。

想像一家飯店。Skill 是櫃檯交給你的印刷作業程序，
上面蓋有提供程序的櫃檯章。Server Card 就像飯店外面的招牌。
Event 則像是包裹送達時，櫃檯打電話到你房間通知你。你會先
閱讀程序再照著做，確認招牌上的資訊與櫃檯人員相符，
最後仍會自行決定是否要下樓領取包裹。

擴充功能預設為停用。伺服器會在
`server/discover`中公告擴充功能，而用戶端只有在選擇啟用且看到
該公告後，才會使用該功能。本實驗課程鎖定的 Python SDK `mcp==2.3.0`沒有內建
這三者中任何一項的支援：搜尋其原始碼，找不到 `skills/list`,
`skills/get`, `events/list`, `events/poll`，也找不到 `server-card`。因此，本頁
唯一可執行的部分是選修的 Server Card 功能，實驗課程
以手動方式實作。

## 一覽

| | Skills | Server Cards | Events |
| --- | --- | --- | --- |
| <strong>擴充功能</strong> | `io.modelcontextprotocol/skills` | MCP Server Card，媒體類型 `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| <strong>階段</strong> | Beta，尚未說明預定階段 | Beta，尚未說明預定階段 | Beta，尚未說明預定階段 |
| **擴充功能總覽上的 Beta 標籤，自** | 2026-10-29 (規格也在 `specification/beta/` 當天移動階段起) | 2026-10-29 | 2026-11-20 (該規格於 2026-11-19 加入，當時標示為 Beta) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640)，已定案。2026-04-23 提出，2026-09-13 合併。 | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127)，已定案。2026-01-21 提出，2026-10-06 合併。 | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415)，已定案。2026-10-05 提出，2026-11-19 合併。 |
| <strong>標準化的內容</strong> | 透過 MCP 提供 Agent Skills： `skills/list`, `skills/get`、選用的 `resources/directory/read`，以及包含前置資料和檔案摘要清單的技能項目。檔案透過 `resources/read`. | 描述單一伺服器身分與連線詳細資訊的 JSON 文件，可透過 AI Catalog 找到，位於 `/.well-known/ai-catalog.json` | 訂閱上游事件，並提供參數： `events/list`，接著以輪詢 (`events/poll`)、推送 (`events/stream`)或 webhook (`events/subscribe`) 方式傳送，並使用可續傳的游標 |
| <strong>由誰提供</strong> | 透過 MCP 連線提供服務的已連線 MCP 伺服器 | HTTP origin 上的伺服器營運者。目錄可以指向其他網域上的卡片。 | 橋接上游系統（例如郵件或事件管理系統）的已連線 MCP 伺服器 |
| <strong>何時讀取</strong> | 在 `server/discover` 公告擴充功能之後，主機建立技能清單時，或模型或使用者選取技能時 | 連線到遠端 HTTP 伺服器之前，例如設定連線時 | 在 `server/discover` 公告擴充功能之後，訂閱時以及每次事件抵達時 |
| <strong>無法證明的事項</strong> | 技能是安全的，或是由你以為的人撰寫。摘要只能證明檔案與項目相符，無法證明兩者值得信任。技能名稱不代表作者身分或背書。 | 任何權威性資訊。用戶端不得將卡片內容視為安全或存取控制決策的權威依據。不同使用者可能支援不同的擴充功能。卡片不會列出工具。 | 酬載內容為真實或安全。酬載是不受信任的，與工具結果相同。收到事件絕不代表代理程式獲准採取行動。 |
| <strong>不同於</strong> | 廠商提供的技能，例如 [Microsoft Foundry agents 中的技能 (預覽版)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills)，由你在該產品中撰寫並進行版本管理。本機檔案系統技能則是主機不得讓 MCP 提供的技能仿冒的對象。工具會在伺服器上執行，而不是指示模型。 | 登錄檔 `server.json`，發布者會在經過驗證的命名空間下，將項目提交至 MCP Registry。 `server/discover`，這是即時且每個連線各自獨立的資訊。以及列出你獲准呼叫之工具的個別使用者目錄。 | `notifications/tools/list_changed` 以及其他 `list_changed` 系列；它們只表示清單有變更，不包含參數、酬載或游標。 `notifications/resources/updated`。Tasks 用於追蹤由用戶端自行啟動的作業。 |
| **本實驗課程中的支援 `mcp==2.3.0`** | 無 | 無。本實驗課程使用自有程式碼擷取並驗證卡片。 | 無 |
| <strong>在本實驗課程中</strong> | 僅供比較，不會執行 | 選修的 [Beta 功能](README.md#elective-check-a-server-card-against-serverdiscover) | 僅供比較，不會執行 |

如需並列比較登錄檔項目、Server Card、 `server/discover`和 `tools/list`
，請參閱
[認識伺服器的四種方式](README.md#four-ways-to-learn-about-a-server).

## 以來源網域為範圍的 Skills 探索

技能的身分由兩者構成：主機為提供該技能的伺服器設定的標籤，
以及技能 URI。兩個伺服器都可以提供
`skill://refunds/SKILL.md`，但它們是彼此無關的技能。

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
   `server/discover`。用戶端只有在 `skills/list` 和 `skills/get` 都看到
   該宣告後，才會呼叫它們。
2. `skills/list` 會傳回每個技能的前置資料，以及其所有檔案的完整清單，
   並附上 SHA-256 摘要和大小。如果主機只有 URI，
   `skills/get` 會傳回該單一項目。未知的 URI 則會傳回 `-32602`.
3. 主機讀取清單中的檔案時，必須驗證大小和摘要，且
   不得使用不相符的內容。主機也必須將
   `SKILL.md` 前置資料與項目進行比對。
4. 主機必須在技能內容進入模型脈絡時，標記其來源伺服器，
   並使用由主機指派的標籤識別伺服器，
   而非使用 `serverInfo.name`.
5. 如果主機保存核准狀態，就必須將其綁定至項目中的每個 `uri` 和
   `digest` 。若集合有所不同，就代表核准已撤銷，而且
   主機必須在載入或執行之前再次詢問。

探索不等於授權。主機必須將技能內容視為不受信任的輸入，
且不得將其視為高於其他脈絡的權威資訊。主機端程式碼
執行，以及 `allowed-tools` 欄位，都需要針對每項技能明確核准。
規格允許主機在核准前限制載入；本實驗課程的做法是
這麼做，並在清單變更時再次詢問。

「 [Skills 選修功能](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
會在
`SkillsElectiveTests` 中，使用記錄的快照逐一測試各個編號步驟
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
本實驗課程中沒有即時的 `skills/list` 伺服器。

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

1. 進行網域層級探索的用戶端應嘗試
   `/.well-known/ai-catalog.json`.
2. Server Card 項目包含一個 `identifier`、一個 `type` ，以及下列項目中恰好一個：
   `application/mcp-server-card+json`、 `url` 或 `data`.
3. 用戶端應傳送 `Accept: application/mcp-server-card+json` ，且伺服器
   傳回卡片時。伺服器可以將卡片託管於
   `<streamable-http-url>/server-card`.
4. 正式環境中的託管卡片必須使用 HTTPS。HTTP 僅供本機開發使用，
   因此選修功能只會使用 `127.0.0.1`.
5. 用戶端應將卡片的宣告與即時連線進行驗證，並在兩者不一致時
   優先採用執行階段的值。用戶端不得將卡片
   內容視為安全或存取控制決策的權威依據。

探索不等於授權。卡片是公開且預先提供的描述。它
不會列出工具，也不是依使用者而異；擴充功能支援狀態會在
中協商 `server/discover`.

## 上游 Events 傳遞

此序列展示輪詢傳遞。推送和 webhook 傳遞的
事件格式相同。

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
   公告該擴充功能的伺服器。
2. `events/list` 會描述每種事件類型。用戶端以名稱
   和參數訂閱，而 `null` 游標代表「從現在開始」。
3. 每個事件的格式為 `{eventId, name, timestamp, data, cursor}`。用戶端
   會儲存游標，並從該游標繼續接收。
4. `truncated: true` 表示可能有事件遭到略過。用戶端應將
   其視為缺口，並保存新的游標。
5. 必須以與工具結果相同的謹慎態度處理酬載，而
   用戶端應在酬載送達模型之前進行清理或沙箱隔離。

探索不等於授權。收到事件並不代表代理程式獲准
採取行動。後續的工具呼叫仍須經過一般 MCP 授權；而在
如本實驗課程這類主機中，也須通過相同的工具核准閘道。

> [!NOTE]
> 這三種流程都處於 Beta，且皆為選修。完成本
> 實驗課程不需要使用它們。請查看 [擴充功能總覽](https://modelcontextprotocol.io/extensions/overview)
> ，確認目前階段，再以任何一項為基礎進行開發。

## 來源出處

階段與階段日期：

- [擴充功能總覽](https://modelcontextprotocol.io/extensions/overview),
  這是各階段標籤和 Beta 說明的來源。其歷史記錄中的
  `modelcontextprotocol/modelcontextprotocol` 日期標示如下：
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29，Skills 和 Server
  Cards) 以及 `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20，Events).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  「將 Skills 規格移至規格/Beta/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  「以 Beta 階段新增 Events 擴充功能規格」，2026-11-19。
- SEP 提取要求日期來源為 GitHub：
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  和 [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

流程與規則：

- Skills：
  [總覽](https://modelcontextprotocol.io/extensions/skills/overview) 以及
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (能力協商 L35-67、技能 URI L196-205、完整性 L476-512、
  安全性考量 L921-958).
- Server Cards：
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) 以及
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (well-known URI L20-31、目錄項目 L33-43、用戶端流程 L102-126、
  一致性 L146-179、託管位置 L181-200、傳輸安全性
  L287-290).
- Events：
  [總覽](https://modelcontextprotocol.io/extensions/events/overview) 以及
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (簡介 L11-17、備援方式 L78、輪詢游標 L281、缺口 L689、
  不受信任的酬載 L823-831、授權 L837-843).
- 廠商提供的技能：
  [在 Microsoft Foundry agents 中使用技能 (預覽版)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  該功能是否能使用 MCP 提供的技能，尚未驗證。
- SDK 支援：搜尋已安裝的 `mcp==2.3.0` 套件中上述方法
  名稱和擴充功能識別碼，沒有找到任何相符項目。

返回 [實驗課程](README.md) 或返回 [社群貢獻](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->