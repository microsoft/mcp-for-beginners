# 比較 Skills、Server Cards 同 Events

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Skills、Server Cards 同 Events 都是 MCP 的官方擴充功能。三者目前都屬於
「 **Beta**: "歡迎實際使用。重大變更會有文件記錄。」每一項
都很容易被誤認為其他東西，而且它們都不代表獲准
採取任何行動。本頁會說明各項擴充功能標準化的內容、流程
如何運作，以及它們不能證明甚麼。

想像一間酒店。Skill 就是一份印好的程序，由前台職員交給
你，上面蓋有交給你那個櫃枱的印章。Server Card 就是酒店門外的招牌。Event 就是前台致電你的房間，告知有包裹送到。你會
先閱讀程序才跟着做，核對招牌是否與前台職員相符，
但仍會自行決定是否要下樓領取包裹。
擴充功能預設為關閉。伺服器會在

中宣告擴充功能，而用戶端只會在選擇啟用並看到該
`server/discover`宣告後才使用。此實驗指定使用的 Python SDK
，並沒有內置 `mcp==2.3.0`對這三項功能的支援：搜尋其原始碼，找不到
、 `skills/list`,
`skills/get`, `events/list`, `events/poll`或 `server-card`。因此，本頁唯一可執行的部分是 Server Card 選修項目，實驗會以手動方式
實作。
概覽

## Skills

| | Server Cards | Events | 擴充功能 |
| --- | --- | --- | --- |
| **MCP Server Card，媒體類型** | `io.modelcontextprotocol/skills` | Beta，尚未說明目的地 `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **Beta，尚未說明目的地** | Beta，尚未說明目的地 | 擴充功能概覽自 | 起標示為 Beta，因為規格亦在 |
| <strong>當日移至該階段</strong> | 2026-10-29 (該規格於 2026-11-19 加入，當時為 Beta `specification/beta/` SEP) | 2026-10-29 | 2026-11-20 (SEP-2640) |
| **，最終版本。2026-04-23 開始，2026-09-13 合併。** | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640)，最終版本。2026-01-21 開始，2026-10-06 合併。 | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127)，最終版本。2026-10-05 開始，2026-11-19 合併。 | [標準化的內容](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415)透過 MCP 提供 Agent Skills： |
| **，可選** | ，以及包含 frontmatter 和檔案摘要清單的 skill 項目。檔案透過 `skills/list`, `skills/get`連線前描述單一伺服器身分和連線詳細資料的 JSON 文件，可透過 AI Catalog 找到，位於 `resources/directory/read`以引數訂閱上游事件： `resources/read`. | ，然後以輪詢 `/.well-known/ai-catalog.json` | 、推送 `events/list`或 webhook (`events/poll`)方式傳送，並使用可恢復的游標 (`events/stream`)由誰提供 (`events/subscribe`) 透過 MCP 連線連接的 MCP 伺服器 |
| **HTTP origin 上的伺服器營運者。目錄可以指向其他網域上的卡片。** | 橋接上游系統（例如郵件或事件）的已連線 MCP 伺服器 | 何時讀取 | 在 |
| **宣告擴充功能後，於主機建立 skill 清單，或模型或使用者選取 skill 時** | 在連線至遠端 HTTP 伺服器之前，例如設定連線時 `server/discover` 在 | 宣告擴充功能後，於你訂閱時，以及每次有事件送達時 | 不能證明的內容 `server/discover` skill 安全，或由你以為的那個人撰寫。摘要只能證明檔案與項目相符，不能證明兩者值得信任。skill 名稱不代表作者身分或認可。 |
| **任何具權威性的內容。用戶端絕不能將卡片內容視為安全或存取控制決策的權威依據。不同使用者的擴充功能支援情況可能有所不同。卡片不會列出任何工具。** | 負載內容真確或安全。負載是不可信任的，與工具結果一樣。收到事件絕不代表已授權代理執行動作。 | 並非同一回事 | 供應商提供的 skills，例如 |
| **Microsoft Foundry agents 中的 skills** | 預覽版 [，由你在該產品內撰寫和管理版本。主機絕不能讓 MCP 提供的 skill 假扮成在本機檔案系統中的 skill。工具會在伺服器上執行，而不是指示模型。 (登記處)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills)，發布者會在經過驗證的命名空間下向 MCP Registry 提交。 | ，屬即時資料，而且按連線區分。列出你獲准呼叫工具的每位使用者專屬目錄。 `server.json`及其餘 `server/discover`系列，只表示清單有變更，不會攜帶引數、負載或游標。 | `notifications/tools/list_changed` 。Tasks 用來追蹤用戶端自行啟動的操作。 `list_changed` 支援情況： `notifications/resources/updated`沒有 |
| **沒有。此實驗會以自訂程式碼擷取並驗證卡片。 `mcp==2.3.0`** | 沒有 | 在此實驗中 | 此處作比較，不會執行 |
| **Beta 選修項目** | 此處作比較，不會執行 | 如需並排比較 registry listing、Server Card、 [和](README.md#elective-check-a-server-card-against-serverdiscover) | ，請參閱 |

認識伺服器的四種方式 `server/discover`Origin 綁定的 Skills 探索 `tools/list`
skill 的身分由兩部分組成：提供它的主機對伺服器的標籤，以及 skill 的 URI。兩部伺服器可以同時提供
[，但它們是兩個互不相關的 skills。](README.md#four-ways-to-learn-about-a-server).

## 伺服器會宣告

和
位於
`skill://refunds/SKILL.md`。用戶端只會在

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

1. 看到該宣告後，才呼叫 `resources` 和 `io.modelcontextprotocol/skills` 。
   `server/discover`會傳回每個 skill 的 frontmatter，以及包含所有檔案的完整清單，並附上 SHA-256 摘要和大小。若主機只有 URI， `skills/list` 會傳回該單一項目。未知 URI 則會傳回 `skills/get` 主機讀取清單中的檔案時，必須驗證大小和摘要，而且
   絕不能使用不相符的內容。主機亦必須將
2. `skills/list` frontmatter 與項目進行比對。
   主機必須在 skill 內容進入模型上下文時標記其來源伺服器，而且必須使用由主機指派的標籤識別伺服器，
   `skills/get` 而非使用 `-32602`.
3. 如果主機保留核准狀態，就必須將核准綁定至項目中的每個
   和
   `SKILL.md` 。只要集合有所不同，核准便會撤銷，而且主機必須在載入或執行前再次詢問。
4. 探索不等於授權。主機必須將 skill 內容視為不可信任的輸入，
   而且絕不能將其視為比其他上下文更高級別的權限。主機端程式碼
   執行以及 `serverInfo.name`.
5. 欄位需要每個 skill 明確核准。 `uri` 規格容許主機在核准前禁止載入；本實驗的做法是
   `digest` 這樣做，並在清單變更時再次詢問。
   Skills 選修項目

會根據已記錄的快照，逐一測試每個編號步驟，位於
在此實驗中
沒有即時的 `allowed-tools` 伺服器。
公開擷取 Server Card
進行網域層級探索的用戶端應嘗試

Server Card 項目包含 [、一個](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
類型的
`SkillsElectiveTests` ，以及以下項目中剛好一項：
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
或 `skills/list` 。

## 用戶端應在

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

1. 取得卡片時傳送
   `/.well-known/ai-catalog.json`.
2. 。伺服器可以將卡片託管於 `identifier`。 `type` 正式環境中的託管卡片必須使用 HTTPS。HTTP 只供本機開發使用，這就是為何選修項目只會使用
   `application/mcp-server-card+json`。 `url` 用戶端應將卡片聲明與即時連線進行核對；若兩者不一致，應 `data`.
3. 優先採用執行時取得的值。用戶端絕不能將卡片內容視為安全或存取控制決策的權威依據。 `Accept: application/mcp-server-card+json` 探索不等於授權。卡片是公開的事前描述，不會列舉工具，也不是按使用者區分，而且擴充功能支援情況會在
   協商。
   `<streamable-http-url>/server-card`.
4. 上游 Events 傳送
   此序列展示輪詢傳送方式。推送和 webhook 會傳送相同的 `127.0.0.1`.
5. 事件格式。
   用戶端絕不能向尚未
   宣告擴充功能的伺服器傳送

請求。
會描述每種事件類型。用戶端會以名稱和引數訂閱，而
游標代表「從現在開始」。 `server/discover`.

## 每個事件都是

。用戶端會儲存游標，並從該處恢復。
表示可能有事件被略過。用戶端應將此情況視為缺口，並儲存最新游標。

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

1. 負載必須與工具結果一樣謹慎處理，而且用戶端應在負載送達模型前將其清理或置於沙盒中。 `events/*` 探索不等於授權。收到事件不代表已授權代理採取行動。後續工具呼叫須經正常的 MCP 授權；而在此實驗這類主機中，亦須通過相同的工具核准關卡。
   這三種流程都屬 Beta 選修內容。完成實驗並不需要它們。若要以任何一項為基礎進行開發，請先查看
2. `events/list` 擴充功能概覽
   以確認目前階段。 `null` 來源出處
3. 階段及日期： `{eventId, name, timestamp, data, cursor}`擴充功能概覽
   是各階段標籤及 Beta 描述的來源。其歷史記錄中的
4. `truncated: true` 標籤日期如下：
   2026-10-29，Skills 和 Server
5. Cards
   以及

2026-11-20，Events
「將 Skills 規格移至 specification
beta

> [!NOTE]
> SEP-3392
> 「以 Beta 階段新增 Events 擴充功能規格」，2026-11-19。 [SEP pull request 日期來自 GitHub：](https://modelcontextprotocol.io/extensions/overview)
> 和

## 流程和規則：

Skills：

- [概覽](https://modelcontextprotocol.io/extensions/overview),
  以及
  `modelcontextprotocol/modelcontextprotocol` 能力協商 L35-67、skill URI L196-205、完整性 L476-512、安全注意事項 L921-958
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (Server Cards：
  SEP-2127) 以及 `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (well-known URI L20-31、目錄項目 L33-43、用戶端流程 L102-126、一致性 L146-179、託管位置 L181-200、傳輸安全 L287-290).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  Events：/概覽/ (以及)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  簡介 L11-17、後備方案 L78、輪詢游標 L281、缺口 L689、不可信任負載 L823-831、授權 L837-843
- 供應商 skills：
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  在 Microsoft Foundry agents 中使用 skills [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

預覽版

- 該功能能否使用 MCP 提供的 skills，尚未驗證。
  [SDK 支援情況：在已安裝的](https://modelcontextprotocol.io/extensions/skills/overview) 套件中搜尋上述方法
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (名稱和擴充功能識別碼，沒有找到任何相符項目。
  返回).
- 實驗
  [或前往](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) 社群貢獻項目。
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (技能
  事件
  伺服器卡片).
- MCP Server Card
  [Beta 階段](https://modelcontextprotocol.io/extensions/events/overview) 擴充功能目錄
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (新增
  更新).
- 刪除
  [工具 (目錄)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  清單
- 改動 `mcp==2.3.0` 狀態
  目標

目前 [來源](README.md) 引用 [連結](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->