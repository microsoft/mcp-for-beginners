# Kasusadi: Publish to Social Networks from Agent wey get Remote MCP Server

> **Disclaimer:** Plenti services and open-source projects fit publish to social networks, and team fit also connect API of each network directly. Di scenario wey dey below na one worked example of how dem fit design and use **remote MCP server wey fit write** Publora na commercial service wey get free tier; di patterns wey dem describe here fit apply to any MCP server wey dey do actions wey user no fit reverse on behalf of user.

## Overview

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Intermediate. **Time:** 20–40 minutes, no include account setup.
Complete di [documentation case](./docs-mcp/README.md) and check
[security](../02-Security/README.md). Na exercise wey dey on paper; e
no need Publora account or access to any social network.

Tool wey *fit write* dey change data or do external action. Draft
no be the same thing as approval gate wey server enforce. *Idempotency* mean say when you repeat
the same request, e go get intended effect one time only, as documented contract talk.
OAuth na way wey user fit give application limited access without
share password. PKCE (Proof Key for Code Exchange) dey help protect OAuth
authorization code make nobody intercept am.

## Learning objectives

- Know di difference between draft and approval boundary wey server enforce.
- Know wetin safe behavior be when result of publishing request no clear.

Di product features wey dey below come from di vendor
[README for revision baa17aa7](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/README.md).
Di source snapshot and hosted service no be the same. Dem never verify hosted protocol, publishing,
retry, and testing behavior for here; dem also never confirm
any version here as MCP 2026-07-28 implementation.

Agent fit draft post for some networks, and each one get im own API and
media rules. Publishing tool fit do di next step, but wrong call
fit make content public. Dis case focus on safeguards for that write action.

## Scenario

Small developer-relations team dey draft posts inside agent (Claude, VS Code, Cursor — di client no matter). Dem want make agent:

- see which social accounts di team don connect,
- draft post and keep am as draft make human approve am,
- attach image,
- schedule am to several networks for time wey dem choose,
- and later report how e perform.

Wetin important be say dem want make agent *no fit* publish by mistake while dem still dey experiment.

## Tools Used

- [Publora MCP Server](https://github.com/publora/mcp-server) — di vendor
  document hosted Streamable HTTP service wey get publishing, scheduling,
  media, and account tools. Im current README talk say LinkedIn analytics
  dey available through im REST API, **no be** hosted MCP. Registry listings and
  tool names no show say protocol dey comply or authorization dey safe.

## Conceptual workflow

Di sequence wey dey below describe workflow wey dem intend to use, no be confirmed hosted
execution. Check current tool schemas and permissions before you trust
any operation. For dis lesson, no connect account or publish post.

1. **Connect di server.** Di vendor document browser sign-in for supported
   OAuth clients and API keys for other environments. Headless execution no
   automatically mean say OAuth no dey supported. Check di client and
   server actual capabilities; no put credentials inside committed configuration.
2. **List connections.** Di agent call `list_connections` and e receive connected accounts with their identifiers.
3. **Draft.** Di agent call `create_post` *without* scheduled time. Di post dey stored as draft — dem no publish anything.
4. **Attach media.** Dem pass public image URLs in di same call; server download and validate dem.
5. **Schedule.** After human approve am, `update_post` set status to scheduled with ISO 8601 time.
6. **Measure.** Find out which statistics tools dey available for your network.
   Di vendor document `post_stats` for supported Mastodon and Bluesky accounts;
   use im REST API documentation for LinkedIn analytics instead of assuming
   say di older `linkedin_post_stats` MCP tool still dey for hosted service.

## Example Prompt

```text
Which social accounts do I have connected?
Draft a post announcing our new changelog page, attach the screenshot at
https://example.com/changelog.png, and keep it as a draft — do not publish it.
Once I approve, schedule it to LinkedIn and Bluesky for tomorrow at 09:00 UTC.
```

## Mermaid Flowchart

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

## Technical Implementation

Di lessons wey dey below na design requirements to check for integration wey fit write,
no be claims say dem don verify vendor behavior wey dem never execute.

### Open discovery, authenticated execution

Implementation fit make tool schemas public but require authorization
for execution, or e fit protect both. No assume say Publora allow
anonymous `tools/list`: di published source snapshot check API key before e handle
MCP requests
([source](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/src/index.js#L411-L434)).

For implementation wey dey use current protocol, use metadata for each request and
`server/discover`, no be `initialize` handshake. For operations wey OAuth protect,
follow requirements for current specification wey concern `401` challenge, protected-resource metadata,
and authorization-server discovery. Open discovery na deployment
choice, no be permission to call tool.

### Registration: dynamic client registration, and wetin go replace am

Di vendor document browser OAuth sign-in, but dem never verify hosted metadata, PKCE,
refresh-token behavior, and registration methods for here.
Check actual protected-resource metadata and di authorization
server wey connect to am before you choose registration flow.

Dynamic client registration (DCR) dey allow client register with authorization
server. For MCP 2026-07-28, treat am as old compatibility behavior wey dem dey phase out.
Di recommended alternative na Client ID Metadata Document (CIMD): di client
dey host im metadata for HTTPS URL wey e use as im `client_id`. Dem also support pre-registration. Clients
dey validate issuer for authorization-response, use PKCE,
and request tokens for di resource wey dem intend to use. Check actual server before
you assume say e support CIMD.

### Tool annotations no be decoration

For your implementation, give tools useful titles and hints wey apply:
`readOnlyHint`, `destructiveHint`, `idempotentHint`, and `openWorldHint`.

Clients fit use these hints when dem dey show confirmation options. Dem na
hints wey no trusted, no be authorization or approval enforcement; server must enforce
im own rules. Check current review requirements for each connector directory
instead of assuming say one policy fit everybody.

### Make identifiers impossible to guess

Copy platform identifiers from `list_connections` instead of guessing dem.
For your server, validate those identifiers and who own dem before you change
or publish post. Dem never verify how vendor go reject am for here.

Reject identifiers wey no dey known or authorized instead of acting on value wey you guess.

### Fail before publishing, with message wey show wetin person fit do

Some networks need media. Check platform-specific requirements before
scheduling and return error wey identify wetin dey missing.

For example, “Instagram need media — attach image or video” dey more
useful to act on pass general `400` error.

### Make retries safe

No assume say `create_post` or `update_post` accept or enforce
idempotency key: dem never verify how their hosted service dey behave. Check current
schemas and read provider retry contract. If timeout make publication
result no clear, check the post wey already dey before you retry instead of creating
another one.

For server wey you control, accept idempotency key, connect am to caller and
request, reject when person reuse am for conflicting request, and return recorded result for identical
retries. Test duplicate and concurrent requests with publishing
provider wey you inject before you trust that guarantee.

### Provide way to test wey no publish anything

Use sandbox wey provider document or publisher wey you inject when you test write
paths. Target string wey person invent no be safety boundary; no assume say e
go prevent publishing.

For server wey you control, separate test credentials and destinations from
production, test approval and duplicate-request handling, and confirm say
publisher no receive any request for real account. No run mutation tests just
to find out whether undocumented no-op dey.

## Practice and check

Using di scenario above, write proposal wey get three steps: show draft and
destination to human, record approval, then schedule di content wey dem approve.
Now suppose scheduling call time out. No just send second write blindly:
first check di post wey already dey and provider retry contract. Prompt
by itself no enforce approval; policy layer or separate credentials must
enforce am.

If read-only discovery request fail, check provider authentication and
protocol documentation. No test permission by publishing to real
account. If sandbox no dey documented, keep dis exercise on paper.

## Summary

- Di publishing step move from browser go the same conversation wey dem write content inside, and habit of starting with draft keep human involved. Make you describe am well: draft na convention, no be boundary. The same credential fit schedule or publish, so anybody wey need real approval gate must enforce am outside di tool surface — use separate credentials, or policy layer wey dey in front of server.
- Differences between networks — media requirements, threading, reply controls — server dey handle once, instead of every agent wey dey talk to am handling dem separately.
- Di vendor document different client integrations. Whether particular
  integration support discovery for current protocol or CIMD need separate check
  ; dem never verify either one for here.

## References

- [Publora MCP Server (source)](https://github.com/publora/mcp-server)
- [Publora API and MCP documentation](https://docs.publora.com)
- [MCP Registry entry: `com.publora/mcp-server`](https://registry.modelcontextprotocol.io/v0/servers?search=com.publora/mcp-server)
- [MCP specification — Authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP specification — Tools and annotations](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)

## Wetin Next

- Previous optional case: [API Management](./apimsample.md)
- Back to: [Case studies overview](./README.md)
- After di cases: [Advanced topics](../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->