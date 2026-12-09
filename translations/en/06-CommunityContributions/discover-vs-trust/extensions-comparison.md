# Compare Skills, Server Cards, and Events

> This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Skills, Server Cards, and Events are official MCP extensions. All three are
in **Beta**: "Real usage is welcome. Breaking changes are documented." Each
one is easy to mistake for something it isn't, and none of them is permission
to do anything. This page tells you what each one standardizes, how its flow
works, and what it doesn't prove.

Think of a hotel. A Skill is a printed procedure that the front desk hands
you, stamped with the desk that gave it to you. A Server Card is the sign out
front. An Event is the desk phoning your room when a parcel arrives. You'd
read the procedure before following it, check the sign against the person at
the desk, and still decide for yourself whether to go down for the parcel.

Extensions are off by default. A server advertises an extension in
`server/discover`, and a client uses it only after it opts in and sees that
advertisement. The Python SDK this lab pins, `mcp==2.3.0`, has no built-in
support for any of the three: a search of its source finds no `skills/list`,
`skills/get`, `events/list`, `events/poll`, or `server-card`. That's why the
only runnable part of this page is the Server Card elective, which the lab
implements by hand.

## At a glance

| | Skills | Server Cards | Events |
| --- | --- | --- | --- |
| **Extension** | `io.modelcontextprotocol/skills` | MCP Server Card, media type `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **Stage** | Beta, destination not yet stated | Beta, destination not yet stated | Beta, destination not yet stated |
| **Beta label on the extensions overview since** | 2026-10-29 (the spec also moved to `specification/beta/` that day) | 2026-10-29 | 2026-11-20 (the spec was added at Beta on 2026-11-19) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), Final. Opened 2026-04-23, merged 2026-09-13. | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), Final. Opened 2026-01-21, merged 2026-10-06. | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), Final. Opened 2026-10-05, merged 2026-11-19. |
| **What it standardizes** | Serving Agent Skills over MCP: `skills/list`, `skills/get`, optional `resources/directory/read`, and a skill entry with frontmatter plus a manifest of file digests. Files are read with `resources/read`. | A JSON document that describes one server's identity and connection details before you connect, found through an AI Catalog at `/.well-known/ai-catalog.json` | Subscribing to upstream events with arguments: `events/list`, then poll (`events/poll`), push (`events/stream`), or webhook (`events/subscribe`) delivery with a resumable cursor |
| **Who serves it** | A connected MCP server, over your MCP connection | The server operator, on an HTTP origin. A catalog can point to cards on other domains. | A connected MCP server that bridges an upstream system, such as mail or incidents |
| **When you read it** | After `server/discover` advertises the extension, when the host builds its skill list or the model or user selects a skill | Before you connect to a remote HTTP server, for example to configure the connection | After `server/discover` advertises the extension, when you subscribe and each time an event arrives |
| **What it doesn't prove** | That the skill is safe or written by who you think. Digests prove the file matches the entry, not that either is trustworthy. A skill name carries no authorship or endorsement. | Anything authoritative. Clients MUST NOT treat card contents as authoritative for security or access-control decisions. Extension support may vary per user. A card lists no tools. | That the payload is true or safe. Payloads are untrusted, like tool results. Receiving an event never authorizes the agent to act. |
| **Not the same as** | Vendor skills, such as [skills in Microsoft Foundry agents (preview)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills), which you author and version inside that product. Local filesystem skills, which hosts MUST NOT let an MCP-served skill imitate. A tool, which runs on the server rather than instructing the model. | A registry `server.json`, which a publisher submits to the MCP Registry under an authenticated namespace. `server/discover`, which is live and per connection. A per-user catalog of tools you're allowed to call. | `notifications/tools/list_changed` and the rest of the `list_changed` family, which say only that a list changed and carry no arguments, payload, or cursor. `notifications/resources/updated`. Tasks, which track an operation the client started itself. |
| **Support in `mcp==2.3.0`** | None | None. This lab fetches and validates cards with its own code. | None |
| **In this lab** | Compared here, not run | The [Beta elective](README.md#elective-check-a-server-card-against-serverdiscover) | Compared here, not run |

For the registry listing, Server Card, `server/discover`, and `tools/list`
side by side, see
[Four ways to learn about a server](README.md#four-ways-to-learn-about-a-server).

## Origin-bound Skills discovery

A skill's identity is the pair of the host's label for the server that served
it and the skill's URI. Two servers can both serve
`skill://refunds/SKILL.md`, and they're two unrelated skills.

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

1. The server declares `resources` and `io.modelcontextprotocol/skills` in
   `server/discover`. Clients call `skills/list` and `skills/get` only after
   they see that declaration.
2. `skills/list` returns each skill's frontmatter and a complete manifest of
   its files with SHA-256 digests and sizes. When the host has only a URI,
   `skills/get` returns that one entry. An unknown URI returns `-32602`.
3. When the host reads a listed file, it MUST verify the size and digest, and
   MUST NOT use content that doesn't match. It MUST also compare the
   `SKILL.md` frontmatter with the entry.
4. Hosts MUST tag skill content with its originating server at the point it
   enters model context, and MUST identify servers by a host-assigned label,
   not by `serverInfo.name`.
5. If a host persists an approval, it MUST bind it to every `uri` and
   `digest` in the entry. A different set means the approval is revoked, and
   the host MUST ask again before loading or executing.

Discovery isn't permission. Hosts MUST treat skill content as untrusted input
and MUST NOT treat it as higher authority than other context. Host-side code
execution and the `allowed-tools` field need explicit per-skill approval. The
spec lets hosts gate loading itself behind approval; this lab's practice is to
do so, and to ask again whenever the manifest changes.

The [Skills elective](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
tests each numbered step against recorded snapshots in
`SkillsElectiveTests` in
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
There's no live `skills/list` server in this lab.

## Public Server Card retrieval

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

1. Clients doing domain-level discovery SHOULD try
   `/.well-known/ai-catalog.json`.
2. A Server Card entry has an `identifier`, a `type` of
   `application/mcp-server-card+json`, and exactly one of `url` or `data`.
3. A client SHOULD send `Accept: application/mcp-server-card+json` when it
   gets the card. A server MAY host its card at
   `<streamable-http-url>/server-card`.
4. Hosted cards MUST use HTTPS in production. HTTP is for local development
   only, which is why the elective stays on `127.0.0.1`.
5. Clients SHOULD verify a card's claims against the live connection and
   prefer the runtime values where they disagree. Clients MUST NOT treat card
   contents as authoritative for security or access-control decisions.

Discovery isn't permission. A card is a public, advance description. It
doesn't enumerate tools, it isn't per user, and extension support is
negotiated in `server/discover`.

## Upstream Events delivery

This sequence shows poll delivery. Push and webhook deliver the same
occurrence shape.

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

1. A client MUST NOT send `events/*` requests to a server that hasn't
   advertised the extension.
2. `events/list` describes each event type. The client subscribes with a name
   and arguments, and a `null` cursor means "start from now".
3. Each occurrence is `{eventId, name, timestamp, data, cursor}`. The client
   stores the cursor and resumes from it.
4. `truncated: true` means events may have been skipped. Clients SHOULD treat
   it as a gap and persist the fresh cursor.
5. Payloads MUST be treated with the same caution as tool results, and
   clients SHOULD sanitize or sandbox them before they reach a model.

Discovery isn't permission. Receiving an event doesn't authorize the agent to
act. Its follow-up tool calls go through normal MCP authorization, and in a
host like this lab's, through the same tool approval gate.

> [!NOTE]
> These three flows are Beta and elective. You don't need them to finish the
> lab. Check the [extensions overview](https://modelcontextprotocol.io/extensions/overview)
> for the current stage before you build on any of them.

## Source provenance

Stages and stage dates:

- [Extensions overview](https://modelcontextprotocol.io/extensions/overview),
  the source of each stage label and the Beta description. Its history in
  `modelcontextprotocol/modelcontextprotocol` dates the labels:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29, Skills and Server
  Cards) and `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20, Events).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  "Move the Skills specification to specification/beta/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  "Add Events extension specification at Beta", 2026-11-19.
- SEP pull request dates come from GitHub:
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
  Whether that feature can consume MCP-served skills is UNVERIFIED.
- SDK support: a search of the installed `mcp==2.3.0` package for the method
  names and extension identifiers above returned no matches.

Return to the [lab](README.md) or to [Community contributions](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->