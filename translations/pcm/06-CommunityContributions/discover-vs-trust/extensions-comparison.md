# Compare Skills, Server Cards, and Events

> Dis na lesson about [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Skills, Server Cards, and Events na official MCP extensions. All three dey
for **Beta**: "People fit use am. Dem don document breaking changes." E easy make person mistake any
one for wetin e no be, and none of dem mean say you get permission
to do anything. Dis page explain wetin each one standardize, how e dey work,
and wetin e no prove.

Think of hotel. Skill na printed procedure wey front desk give
you, with stamp of the desk wey give am. Server Card na sign outside
the front. Event na when the desk call your room when parcel arrive. You go
read the procedure before you follow am, check the sign against the person for
the desk, and still decide by yourself whether you go downstairs go collect parcel.

Extensions dey off by default. Server dey advertise extension inside
`server/discover`, and client go use am only after e opt in and see
the advertisement. The Python SDK wey dis lab pin, `mcp==2.3.0`, no get built-in
support for any of the three: search of the source no find `skills/list`,
`skills/get`, `events/list`, `events/poll`, or `server-card`. Na why
the only part of dis page wey fit run na the Server Card elective, wey the lab
implement by hand.

## Quick look

| | Skills | Server Cards | Events |
| --- | --- | --- | --- |
| **Extension** | `io.modelcontextprotocol/skills` | MCP Server Card, media type `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **Stage** | Beta, dem never state destination | Beta, dem never state destination | Beta, dem never state destination |
| **Beta label dey for extensions overview since** | 2026-10-29 (the spec sef move go `specification/beta/` that day) | 2026-10-29 | 2026-11-20 (dem add the spec as Beta on 2026-11-19) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), Final. Dem open am 2026-04-23, merge am 2026-09-13. | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), Final. Dem open am 2026-01-21, merge am 2026-10-06. | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), Final. Dem open am 2026-10-05, merge am 2026-11-19. |
| **Wetin e standardize** | To serve Agent Skills through MCP: `skills/list`, `skills/get`, optional `resources/directory/read`, and skill entry wey get frontmatter plus manifest of file digests. Dem dey read files with `resources/read`. | JSON document wey describe one server identity and connection details before you connect, wey you fit find through AI Catalog at `/.well-known/ai-catalog.json` | To subscribe to events from upstream with arguments: `events/list`, then poll (`events/poll`), push (`events/stream`), or webhook (`events/subscribe`) delivery wey get resumable cursor |
| **Who dey serve am** | MCP server wey don connect, through your MCP connection | The server operator, for HTTP origin. Catalog fit point to cards for other domains. | MCP server wey don connect and dey bridge upstream system, like mail or incidents |
| **When you go read am** | After `server/discover` advertise the extension, when host dey build im skill list or model or user choose skill | Before you connect to remote HTTP server, for example to set up the connection | After `server/discover` advertise the extension, when you subscribe and each time event arrive |
| **Wetin e no prove** | Say the skill safe or na person wey you think write am. Digests prove say file match the entry, no be say any of dem dey trustworthy. Skill name no show who author am or endorse am. | Anything wey get authority. Clients MUST NOT treat card contents as authoritative for security or access-control decisions. Extension support fit dey different for each user. Card no list any tools. | Say payload true or safe. Payloads no dey trusted, just like tool results. Receiving event no ever give agent permission to act. |
| **No be the same as** | Vendor skills, like [skills for Microsoft Foundry agents (preview)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills), wey you author and version inside that product. Local filesystem skills, wey hosts MUST NOT allow MCP-served skill to pretend say na dem. Tool, wey dey run for server instead of giving model instruction. | Registry `server.json`, wey publisher submit to MCP Registry under authenticated namespace. `server/discover`, wey dey live and per connection. Catalog wey show tools wey you fit call as user. | `notifications/tools/list_changed` and the rest of the `list_changed` family, wey only talk say list don change and no carry arguments, payload, or cursor. `notifications/resources/updated`. Tasks, wey dey track operation wey client start by itself. |
| **Support inside `mcp==2.3.0`** | None | None. Dis lab dey fetch and validate cards with im own code. | None |
| **For dis lab** | We compare am here, we no run am | The [Beta elective](README.md#elective-check-a-server-card-against-serverdiscover) | We compare am here, we no run am |

To see registry listing, Server Card, `server/discover`, and `tools/list`
side by side, see
[Four ways to learn about a server](README.md#four-ways-to-learn-about-a-server).

## Skills discovery wey dey tied to origin

A skill identity na the pair of the host label for the server wey serve
am and the skill URI. Two servers fit both serve
`skill://refunds/SKILL.md`, and dem na two skills wey no related.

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

1. The server dey declare `resources` and `io.modelcontextprotocol/skills` inside
   `server/discover`Clients dey call `skills/list` and `skills/get` only after
   dem see that declaration.
2. `skills/list` dey return frontmatter for every skill and complete manifest of
   im files with SHA-256 digests and sizes. When host get URI only,
   `skills/get` dey return that one entry. URI wey no sabi return `-32602`.
3. When host read file wey dem list, e MUST verify the size and digest, and
   MUST NOT use content wey no match. E MUST also compare the
   `SKILL.md` frontmatter with the entry.
4. Hosts MUST tag skill content with the server wey e come from, as e
   enter model context, and MUST identify servers with label wey host assign,
   no be with `serverInfo.name`.
5. If host save approval, e MUST tie am to every `uri` and
   `digest` for the entry. If dem no match, dem don revoke the approval, and
   host MUST ask again before e load or run am.

Discovery no be permission. Hosts MUST treat skill content as untrusted input
and MUST NOT treat am as higher authority pass other context. Code
execution for host side and the `allowed-tools` field need clear approval for each skill. The
spec allow hosts to put loading itself behind approval; wetin dis lab do na
to do am, and ask again any time manifest change.

The [Skills elective](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
dey test each numbered step against snapshots wey dem record for
`SkillsElectiveTests` inside
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
No live `skills/list` server dey for dis lab.

## How to retrieve public Server Card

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

1. Clients wey dey do discovery by domain SHOULD try
   `/.well-known/ai-catalog.json`.
2. Server Card entry get `identifier`, one `type` of
   `application/mcp-server-card+json`, and exactly one of `url` or `data`.
3. Client SHOULD send `Accept: application/mcp-server-card+json` when e
   receive the card. Server MAY host im card for
   `<streamable-http-url>/server-card`.
4. Hosted cards MUST use HTTPS for production. HTTP na for local development
   only, na why the elective dey use `127.0.0.1`.
5. Clients SHOULD verify wetin card claim against the live connection and
   prefer the runtime values if dem no agree. Clients MUST NOT treat card
   contents as authoritative for security or access-control decisions.

Discovery no be permission. Card na public description wey dem give before time. E
no list tools, e no dey per user, and extension support
dey negotiated inside `server/discover`.

## How to deliver Upstream Events

Dis sequence show poll delivery. Push and webhook deliver the same
kind of occurrence.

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

1. Client MUST NOT send `events/*` requests to server wey never
   advertise the extension.
2. `events/list` dey describe each event type. Client dey subscribe with name
   and arguments, and `null` cursor mean "start from now".
3. Each occurrence na `{eventId, name, timestamp, data, cursor}`. Client
   dey save the cursor and continue from there.
4. `truncated: true` mean say dem fit skip some events. Clients SHOULD treat am
   like gap and save the fresh cursor.
5. Dem MUST treat payloads with the same caution as tool results, and
   clients SHOULD clean dem or sandbox dem before dem reach model.

Discovery no be permission. Receiving event no give agent permission to
act. Im follow-up tool calls dey pass through normal MCP authorization, and for
host like the one for dis lab, dem dey pass through the same tool approval gate.

> [!NOTE]
> These three flows dey Beta and na elective. You no need dem to finish the
> lab. Check [extensions overview](https://modelcontextprotocol.io/extensions/overview)
> to see the current stage before you build on any of dem.

## Where the sources come from

Stages and dates for each stage:

- [Extensions overview](https://modelcontextprotocol.io/extensions/overview),
  na the source for each stage label and the Beta description. Im history for
  `modelcontextprotocol/modelcontextprotocol` show the labels:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29, Skills and Server
  Cards) and `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20, Events).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  "Move the Skills specification to specification/beta/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  "Add Events extension specification at Beta", 2026-11-19.
- Dates for SEP pull requests come from GitHub:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  and [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

Flows and rules:

- Skills:
  [overview](https://modelcontextprotocol.io/extensions/skills/overview) and
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (capability negotiation L35-67, skill URIs L196-205, integrity L476-512,
  security considerations L921-958).
- Server Cards:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) and
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (well-known URI L20-31, catalog entries L33-43, client flow L102-126,
  consistency L146-179, hosted location L181-200, transport security
  L287-290).
- Events:
  [overview](https://modelcontextprotocol.io/extensions/events/overview) and
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (introduction L11-17, fallback L78, poll cursor L281, gaps L689,
  untrusted payloads L823-831, authorization L837-843).
- Vendor skills:
  [Use skills with Microsoft Foundry agents (preview)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  Whether that feature fit use MCP-served skills no get verification.
- SDK support: search inside the installed `mcp==2.3.0` package for method
  names and extension identifiers above no return any match.

Go back to [lab](README.md) or go to [Community contributions](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->