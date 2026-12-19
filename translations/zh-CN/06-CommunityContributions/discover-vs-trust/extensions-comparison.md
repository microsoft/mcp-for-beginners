# 比较 Skills、Server Cards 和 Events

> 本课针对 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Skills、Server Cards 和 Events 是 MCP 的官方扩展。三者都处于
阶段： **Beta**: "欢迎在实际场景中使用。重大变更会另行说明。”每一种都很容易被误认为是其他东西，而且它们都不代表
获得了执行任何操作的许可。本页将说明每种扩展标准化的内容、其流程
如何运作，以及它不能证明什么。
Think of a hotel. A Skill is a printed procedure that the front desk hands

不妨想象一家酒店。Skill 就是前台递给你的一份印刷流程说明，
上面盖着提供该说明的前台印章。Server Card 就是门外的招牌。
Event 则是前台在有包裹送达时打电话到你房间。你会先阅读流程说明再照着做，核对招牌与
前台工作人员是否相符，并仍然自行决定是否下楼领取包裹。
扩展默认处于关闭状态。服务器会在

中声明某项扩展，客户端只有在选择启用并看到该
`server/discover`声明后才会使用它。本实验固定使用的 Python SDK
不内置对这三种扩展中任何一种的支持：搜索其源代码找不到 `mcp==2.3.0`，也找不到
。因此，本页唯一可运行的部分是 Server Card 选修实验，由本实验 `skills/list`,
`skills/get`, `events/list`, `events/poll`手动实现。 `server-card`概览
Skills
Server Cards

## 一览

| | Skills | Server Cards | Events |
| --- | --- | --- | --- |
| <strong>扩展</strong> | `io.modelcontextprotocol/skills` | MCP Server Card，媒体类型 `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| <strong>阶段</strong> | Beta，尚未说明目标阶段 | Beta，尚未说明目标阶段 | Beta，尚未说明目标阶段 |
| **扩展概览中的 Beta 标记始于** | 2026-10-29 (规范也在当天转为 `specification/beta/` 该阶段) | 2026-10-29 | 2026-11-20 (规范于 2026-11-19 加入，阶段为 Beta) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640)，最终版。于 2026-04-23 提出，2026-09-13 合并。 | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127)，最终版。于 2026-01-21 提出，2026-10-06 合并。 | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415)，最终版。于 2026-10-05 提出，2026-11-19 合并。 |
| <strong>标准化的内容</strong> | 通过 MCP 提供 Agent Skills： `skills/list`, `skills/get`，可选 `resources/directory/read`，以及包含 frontmatter 和文件摘要清单的 skill 条目。使用 `resources/read`. | 一个 JSON 文档，用于在连接前描述单个服务器的身份和连接详细信息，可通过以下位置的 AI Catalog 查找： `/.well-known/ai-catalog.json` | 使用参数订阅上游事件： `events/list`，然后通过轮询 (`events/poll`)、推送 (`events/stream`)或 webhook (`events/subscribe`) 方式投递，并使用可恢复的游标 |
| <strong>由谁提供</strong> | 通过 MCP 连接的已连接 MCP 服务器 | HTTP origin 上的服务器运营方。Catalog 可以指向其他域上的卡片。 | 连接到上游系统（例如邮件或事件管理系统）的 MCP 服务器 |
| <strong>何时读取</strong> | 在 `server/discover` 声明该扩展之后；在主机生成技能列表时，或模型或用户选择某项技能时 | 连接到远程 HTTP 服务器之前，例如在配置连接时 | 在 `server/discover` 声明该扩展之后；在订阅时以及每次事件到达时 |
| <strong>不能证明什么</strong> | 该技能是安全的，或由你认为的那个人编写。摘要只能证明文件与条目相符，不能证明二者值得信任。技能名称不代表作者身份或背书。 | 任何权威性。客户端不得将卡片内容视为安全或访问控制决策的权威依据。不同用户可能获得不同的扩展支持。卡片不列出任何工具。 | 负载是真实或安全的。负载是不可信的，与工具结果一样。收到事件绝不构成授权代理执行操作的依据。 |
| <strong>不要与以下内容混淆</strong> | 供应商技能，例如 [Microsoft Foundry agents 中的技能 (预览版)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills)，你在该产品内创作并进行版本管理。主机不得让 MCP 提供的技能仿冒本地文件系统技能。工具则是在服务器上运行，而不是向模型提供指令。 | 注册表 `server.json`，发布者通过经过身份验证的命名空间向 MCP Registry 提交内容。 `server/discover`，它是实时的，且针对每个连接。也不要与按用户划分、列出你获准调用的工具的 Catalog 混淆。 | `notifications/tools/list_changed` 以及其余的 `list_changed` 系列；它们只表示列表发生了变化，不携带参数、负载或游标。 `notifications/resources/updated`。Tasks 用于跟踪客户端自行启动的操作。 |
| **本实验中的支持 `mcp==2.3.0`** | 无 | 无。本实验使用自有代码获取并验证卡片。 | 无 |
| <strong>在本实验中</strong> | 仅作比较，不实际运行 | Beta [选修实验](README.md#elective-check-a-server-card-against-serverdiscover) | 仅作比较，不实际运行 |

如需并排查看注册表条目、Server Card、 `server/discover`和 `tools/list`
，请参阅
[了解服务器的四种方式](README.md#four-ways-to-learn-about-a-server).

## 绑定 origin 的 Skills 发现机制

技能的身份由两部分组成：提供该技能的主机对服务器的标识，
以及技能的 URI。两个服务器都可以提供
`skill://refunds/SKILL.md`，但它们是互不相关的技能。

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

1. 服务器声明 `resources` 和 `io.modelcontextprotocol/skills` 位于
   `server/discover`。客户端只有在 `skills/list` 并且 `skills/get` 看到该声明后才会调用。
   返回每个技能的 frontmatter，以及其文件的完整清单
2. `skills/list` ，其中包含 SHA-256 摘要和大小。如果主机只有一个 URI，
   则返回该条目。未知 URI 会返回
   `skills/get` 。 `-32602`.
3. 主机读取清单中列出的文件时，必须验证大小和摘要，且
   不得使用不匹配的内容。还必须将
   `SKILL.md` frontmatter 与条目进行比对。
4. 主机必须在技能内容进入模型上下文时标记其来源服务器，并且必须使用主机分配的标签来标识服务器，
   而不能使用
   。 `serverInfo.name`.
5. 如果主机持久化保存某项批准，则必须将其绑定到条目中的每个 `uri` 和
   `digest` 。集合不同即表示批准已撤销，且
   主机必须在再次加载或执行之前重新询问。

发现不等于许可。主机必须将技能内容视为不可信输入，
不得将其视为比其他上下文具有更高权限的内容。主机端代码
执行以及 `allowed-tools` 字段都需要针对每项技能获得明确批准。该
规范允许主机在批准前禁止加载；本实验的做法是这样执行，且
每当清单发生变化时都再次询问。

本实验的 [Skills 选修实验](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
会针对
`SkillsElectiveTests` 中的记录快照测试每个编号步骤。
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
本实验中没有实时的 `skills/list` 服务器。

## 公开 Server Card 获取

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

1. 执行域级发现的客户端应尝试
   `/.well-known/ai-catalog.json`.
2. Server Card 条目包含一个 `identifier`、一个 `type` ，其
   `application/mcp-server-card+json`中必须且只能有一个 `url` 或 `data`.
3. 客户端应在 `Accept: application/mcp-server-card+json` 获取卡片时发送
   。服务器可以将其卡片托管在
   `<streamable-http-url>/server-card`.
4. 生产环境中，托管的卡片必须使用 HTTPS。HTTP 仅用于本地开发，
   因此此选修实验仅限于 `127.0.0.1`.
5. 客户端应根据实时连接验证卡片声明，出现不一致时应
   优先采用运行时值。客户端不得将卡片内容视为安全或访问控制决策的权威依据。
   。

发现不等于许可。卡片是公开的预先说明。它
不会列出工具，不针对特定用户，而且扩展支持需通过
协商。 `server/discover`.

## 上游 Events 投递

此流程展示轮询投递。推送和 webhook 投递的事件
结构相同。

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

1. 客户端不得向尚未 `events/*` 声明该扩展的服务器发送
   请求。
2. `events/list` 描述每种事件类型。客户端使用名称
   和参数进行订阅，而 `null` 游标表示“从现在开始”。
3. 每个事件实例都是 `{eventId, name, timestamp, data, cursor}`。客户端
   保存游标并从该位置恢复。
4. `truncated: true` 表示事件可能已被跳过。客户端应将
   其视为缺口，并保存新的游标。
5. 负载必须像工具结果一样谨慎处理，并且
   客户端应在将其传递给模型之前进行清理或沙箱处理。

发现不等于许可。收到事件并不授权代理
执行操作。后续工具调用仍需经过常规 MCP 授权；对于像本实验这样的
主机，还需经过相同的工具批准关卡。

> [!NOTE]
> 这三种流程均处于 Beta 阶段，且为选修内容。完成本
> 实验不需要用到它们。请查看 [扩展概览](https://modelcontextprotocol.io/extensions/overview)
> ，了解当前阶段，再决定是否基于它们进行开发。

## 来源与出处

阶段及阶段日期：

- [扩展概览](https://modelcontextprotocol.io/extensions/overview),
  是各阶段标签和 Beta 描述的来源。其历史记录中的
  `modelcontextprotocol/modelcontextprotocol` 日期标注了这些标签：
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29，Skills 和 Server
  Cards) 以及 `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20，Events).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  “将 Skills 规范移至规范/Beta/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  “以 Beta 阶段添加 Events 扩展规范”，2026-11-19。
- SEP 拉取请求日期来自 GitHub：
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  和 [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

流程与规则：

- Skills：
  [概览](https://modelcontextprotocol.io/extensions/skills/overview) 和
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (能力协商 L35-67、技能 URI L196-205、完整性 L476-512、
  安全注意事项 L921-958).
- Server Cards：
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) 和
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (well-known URI L20-31、Catalog 条目 L33-43、客户端流程 L102-126、
  一致性 L146-179、托管位置 L181-200、传输安全
  L287-290).
- Events：
  [概览](https://modelcontextprotocol.io/extensions/events/overview) 和
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (简介 L11-17、回退方案 L78、轮询游标 L281、缺口 L689、
  不可信负载 L823-831、授权 L837-843).
- 供应商技能：
  [在 Microsoft Foundry agents 中使用技能 (预览版)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  该功能是否能够使用 MCP 提供的技能，尚未验证。
- SDK 支持：在已安装的 `mcp==2.3.0` 软件包中搜索上述方法
  名称和扩展标识符，没有找到匹配项。

返回 [实验](README.md) 或前往 [社区贡献](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->