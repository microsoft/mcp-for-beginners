# 比較 Skills、Server Cards 與 Events

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Skills、Server Cards 與 Events 是 MCP 的官方擴充功能。三者目前均處於
「 **Beta**: "歡迎在實際使用中採用。重大變更會有文件記錄。」每一項
都容易被誤認為其他東西，而且它們都不代表獲准
執行任何操作。本頁會說明各項擴充功能標準化的內容、其流程
如何運作，以及它們不能證明甚麼。

想像一間酒店。Skill 是前台交給你的印刷程序，上面蓋有
發出程序的櫃檯印章。Server Card 是酒店門外的招牌。Event 是櫃檯在包裹送達時致電
你的房間通知你。你會先閱讀程序再跟從，核對招牌是否與櫃檯人員相符，
然後仍由自己決定是否下樓領取包裹。
」

擴充功能預設為停用。伺服器會在
`server/discover`中宣告某項擴充功能，只有在用戶端選擇啟用並看到
該宣告後，才會使用該功能。本實驗課程指定使用的 Python SDK `mcp==2.3.0`，沒有內建
對這三項擴充功能的支援：搜尋其原始碼，找不到 `skills/list`,
`skills/get`, `events/list`, `events/poll`、 `server-card`或
。因此，本頁唯一可執行的部分是 Server Card 選修內容，該部分由本實驗課程
手動實作。

## 一覽

| | Skills | Server Cards | Events |
| --- | --- | --- | --- |
| <strong>擴充功能</strong> | `io.modelcontextprotocol/skills` | MCP Server Card，媒體類型 `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| <strong>階段</strong> | Beta，尚未說明目標版本 | Beta，尚未說明目標版本 | Beta，尚未說明目標版本 |
| **擴充功能概覽上的 Beta 標記自** | 2026-10-29 (規格亦於 `specification/beta/` 當日移至該階段) | 2026-10-29 | 2026-11-20 (規格於 2026-11-19 加入，當時處於 Beta 階段) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640)，Final。於 2026-04-23 開啟，於 2026-09-13 合併。 | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127)，Final。於 2026-01-21 開啟，於 2026-10-06 合併。 | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415)，Final。於 2026-10-05 開啟，於 2026-11-19 合併。 |
| <strong>標準化內容</strong> | 透過 MCP 提供 Agent Skills： `skills/list`, `skills/get`，可選 `resources/directory/read`，以及包含 frontmatter 的 skill 項目，並附有檔案摘要清單。檔案透過 `resources/read`. | 描述單一伺服器身分及連線詳細資料的 JSON 文件，會透過 AI Catalog 尋找，位置為 `/.well-known/ai-catalog.json` | 訂閱上游事件及其參數： `events/list`，然後輪詢 (`events/poll`)、推送 (`events/stream`)或透過 webhook (`events/subscribe`) 傳送，並使用可續接的游標 |
| <strong>由誰提供</strong> | 已連線的 MCP 伺服器，透過 MCP 連線提供 | 伺服器營運者，於 HTTP 網域提供。Catalog 可以指向其他網域上的卡片。 | 連接上游系統（例如郵件或事故管理系統）的 MCP 伺服器 |
| <strong>何時讀取</strong> | 在 `server/discover` 宣告擴充功能後，主機建立其 skill 清單，或模型或使用者選取 skill 時 | 連線至遠端 HTTP 伺服器前，例如設定連線時 | 在 `server/discover` 宣告擴充功能後，訂閱時以及每次事件到達時 |
| <strong>不能證明甚麼</strong> | 不能證明 skill 安全或由你認為的人撰寫。摘要只證明檔案與項目相符，並不能證明兩者可信。Skill 名稱不代表作者身分或認可。 | 不能證明任何內容具權威性。用戶端絕不可將卡片內容視為安全或存取控制決策的權威依據。不同使用者可能獲得不同的擴充功能支援。卡片不會列出任何工具。 | 不能證明 payload 真實或安全。Payload 不受信任，與工具結果一樣。收到事件絕不代表代理獲准採取行動。 |
| <strong>並非同一回事</strong> | 供應商提供的 skills，例如 [Microsoft Foundry agents 中的 skills (預覽版)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills)，由你在該產品內撰寫並設定版本。主機絕不可讓 MCP 提供的 skill 假扮成在本機檔案系統中的 skill。工具則是在伺服器上執行，而不是指示模型。 | 登錄庫 `server.json`，發布者會在 MCP Registry 以經驗證的命名空間提交項目。 `server/discover`，這是即時且按連線區分的資料。按使用者劃分、列出你獲准呼叫工具的目錄。 | `notifications/tools/list_changed` 以及其餘 `list_changed` 系列，僅表示清單有所變更，不會附帶參數、payload 或游標。 `notifications/resources/updated`。Tasks 用於追蹤用戶端自行啟動的操作。 |
| **本實驗課程中的支援 `mcp==2.3.0`** | 無 | 無。本實驗課程使用自有程式碼取得並驗證卡片。 | 無 |
| <strong>在本實驗課程中</strong> | 在此比較，並未執行 | 此處的 [Beta 選修內容](README.md#elective-check-a-server-card-against-serverdiscover) | 在此比較，並未執行 |

如要並排查看登錄庫項目、Server Card、 `server/discover`及 `tools/list`
，請參閱
[認識伺服器的四種方式](README.md#four-ways-to-learn-about-a-server).

## 受來源網域約束的 Skills 探索

Skill 的身分由兩部分組成：提供該 skill 的主機為伺服器指定的標籤，
以及 skill 的 URI。兩部伺服器可以同時提供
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

1. 伺服器會宣告 `resources` 及 `io.modelcontextprotocol/skills` 於
   `server/discover`。用戶端只會在 `skills/list` 及 `skills/get` 均已看到該宣告後，才呼叫
   。
2. `skills/list` 會傳回每個 skill 的 frontmatter，以及其檔案的完整清單，
   當主機只有 URI 時，
   `skills/get` 會傳回該項目。未知的 URI 會傳回 `-32602`.
3. 主機讀取清單中的檔案時，必須驗證其大小及摘要，且
   絕不可使用不符的內容。主機亦必須將
   `SKILL.md` frontmatter 與項目進行比對。
4. 主機必須在 skill 內容進入模型上下文時標記其來源伺服器，並且必須以
   主機指定的標籤識別伺服器，
   而非 `serverInfo.name`.
5. 如果主機保留核准記錄，則必須將核准記錄綁定至項目中的每個 `uri` 及
   `digest` 。只要內容組合有異，核准便會撤銷，而且
   主機必須在載入或執行前再次詢問。

探索不等於許可。主機必須將 skill 內容視為不受信任的輸入，
且絕不可將其視為比其他上下文更高的權限。主機端程式碼
執行及 `allowed-tools` 欄位需要逐一 skill 明確核准。
規格容許主機在核准前禁止載入；本實驗課程的做法是
採取此做法，並在清單有變更時再次詢問。

「 [Skills 選修內容](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
會根據記錄的快照，逐一測試每個編號步驟，快照位於
`SkillsElectiveTests` 中
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
本實驗課程沒有即時的 `skills/list` 伺服器。

## 公開 Server Card 的取得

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
2. Server Card 項目具有 `identifier`、一個 `type` ，以及以下其中一項
   `application/mcp-server-card+json`，而且只可有一項 `url` 或 `data`.
3. 用戶端應傳送 `Accept: application/mcp-server-card+json` 當其
   收到卡片時。伺服器可以將其卡片託管於
   `<streamable-http-url>/server-card`.
4. 正式環境中的託管卡片必須使用 HTTPS。HTTP 僅供本機開發
   使用，因此此選修內容只使用 `127.0.0.1`.
5. 用戶端應核實卡片聲明是否與即時連線相符，若兩者不一致，
   應優先採用執行階段的值。用戶端絕不可將卡片
   內容視為安全或存取控制決策的權威依據。

探索不等於許可。卡片是公開的預先說明文件，
不會列出工具，不會按使用者區分，而且擴充功能支援須透過
協商。 `server/discover`.

## 上游 Events 傳送

此序列展示輪詢傳送。推送及 webhook 傳送相同的
事件格式。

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

1. 用戶端絕不可向尚未 `events/*` 宣告該擴充功能的伺服器傳送
   請求。
2. `events/list` 會說明各種事件類型。用戶端以名稱及參數
   訂閱，而 `null` 游標表示「從現在開始」。
3. 每個事件都會是 `{eventId, name, timestamp, data, cursor}`。用戶端
   會儲存游標，並從該位置續接。
4. `truncated: true` 表示可能有事件被略過。用戶端應將
   其視為缺口，並儲存更新後的游標。
5. Payload 必須與工具結果一樣謹慎處理，而且
   用戶端應在 payload 傳送至模型前將其清理或放入沙盒。

探索不等於許可。收到事件不代表代理獲准
採取行動。後續工具呼叫會經過正常的 MCP 授權；而在
像本實驗課程這樣的主機中，亦會經過相同的工具核准關卡。

> [!NOTE]
> 這三種流程均屬 Beta 且為選修內容。完成本
> 實驗課程並不需要使用它們。請查看 [擴充功能概覽](https://modelcontextprotocol.io/extensions/overview)
> 以了解目前階段，再以任何一項功能為基礎進行開發。

## 來源及出處

階段及階段日期：

- [擴充功能概覽](https://modelcontextprotocol.io/extensions/overview),
  這是各階段標籤及 Beta 說明的來源。其歷史記錄中的
  `modelcontextprotocol/modelcontextprotocol` 列出標籤日期：
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29，Skills 及 Server
  Cards) ，以及 `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20，Events).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  「將 Skills 規格移至 specification/beta/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  「以 Beta 階段新增 Events 擴充功能規格」，2026-11-19。
- SEP 提取請求日期來自 GitHub：
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  及 [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

流程及規則：

- Skills：
  [概覽](https://modelcontextprotocol.io/extensions/skills/overview) 及
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (能力協商 L35-67、skill URI L196-205、完整性 L476-512、
  安全考量 L921-958).
- Server Cards：
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) 及
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (well-known URI L20-31、Catalog 項目 L33-43、用戶端流程 L102-126、
  一致性 L146-179、託管位置 L181-200、傳輸安全
  L287-290).
- Events：
  [概覽](https://modelcontextprotocol.io/extensions/events/overview) 及
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (引言 L11-17、後備方案 L78、輪詢游標 L281、缺口 L689、
  不受信任的 payload L823-831、授權 L837-843).
- 供應商 skills：
  [將 skills 與 Microsoft Foundry agents 一起使用 (預覽版)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  該功能能否使用 MCP 提供的 skills，尚未經核實。
- SDK 支援：在已安裝的 `mcp==2.3.0` 套件中搜尋上述方法
  名稱及擴充功能識別碼，沒有找到任何結果。

返回 [實驗課程](README.md) 或前往 [社群貢獻](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->