# Requests wey no dey keep state and handles wey dem pass clear-clear

Dis lesson aim [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Create basket for server A, then add document for server B. Plain
round-robin gateway dey alternate requests without sticky routing. The basket na
application data, no be protocol session.

## Wetin you go learn

- Find server over STDIO and choose protocol revision wey e support.
- Send request metadata wey independent and matching HTTP routing headers.
- Pass handle wey server mint between calls and authorize every time dem use am.
- Replace Roots with document argument wey dey allowlist.
- See `resultType`, private cache hints, and version errors for the wire.

## Wetin you need before you start

Finish [your first server](../01-first-server/README.md) and
[your first client](../02-client/README.md). Choose one local implementation:

| Language | Runtime | Pinned SDK | Instructions |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python solution](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Modular packages 2.4.0; Node adapter 2.1.2 | [TypeScript solution](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` and ASP.NET Core integration 2.4.1 | [C# solution](solution/dotnet/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.x | `io.modelcontextprotocol.sdk:mcp` 2.2.0 (modern API) | [Java solution](solution/java/README.md) |
| Rust | Rust 1.100.1, edition 2024 | `rmcp` 3.12.1 | [Rust solution](solution/rust/README.md) |

No cloud resources, model API, or private credentials dey required. The first
stable supporting SDK releases dey documented for the
[support-floor table](../../working/mcp-2026-07-28-migration.md#sdk-support).
These samples pin newer repository targets instead of downgrading go those
floors. All five servers pass the same `test_protocol.py` and
`test_transcript.py` wire checks. The Java and Rust ports cover only the core
exchange: discovery, per-request `_meta`, `-32022`, ordered `tools/list`,
and the basket handle. Their READMEs list wetin dem no cover.

## Run the exercise

For the solution folder wey you choose, follow the setup commands. Run the client first:
e start real STDIO server and test discovery, instead of assuming say a
package pin prove compatibility. For HTTP mode, start the server for one terminal
and run the client with `--url http://127.0.0.1:8017/mcp` for another.

The HTTP program start two independent MCP listeners and gateway inside one
process. Both listeners share application store wey get limit. E print:

```json
{"url":"http://127.0.0.1:8017/mcp"}
```

The client create basket and pass the unpredictable `basket_id` to
`add_document` with `document: "guide"`. Output include `guide`; Python too
print `Created on A; continued on B` (you fit reverse the order).
The protocol tests confirm say creation and continuation reach different
replicas for every language.

Every HTTP request carry `Mcp-Method`, `MCP-Protocol-Version`, and, for
`tools/call`, `Mcp-Name`. The gateway preserve these headers; the SDK check
dem against the JSON-RPC envelope. Metadata get protocol version, client
capabilities, and client information for **every** call.

## Important boundaries

> [!WARNING]
> The public strings `Bearer local-alice` and `Bearer local-bob` na teaching
> identities, no be production authentication. Any local user wey sabi dem fit
> pretend to be either identity. All listeners bind to loopback, restrict Host,
> and accept only `http` Origin headers for `localhost` or `127.0.0.1`.
> Empty, malformed and other Origins no dey accepted. No expose or tunnel
> these endpoints.

The STDIO process boundary provide the fixed identity `local-process`.
Neither `clientInfo` nor tool argument establish identity. Unknown
HTTP teaching credential dey rejected before the SDK handler.

Basket belong to the person wey create am, e expire after five minutes, and e get only
document keys wey dey allowlist. Another identity no fit use am. Think of
`basket_id` as claim ticket, no be key to another person basket: e tell
the server which basket you mean, but e no prove say you fit use am. The
server check caller identity against the basket owner for every call.
`../private.txt`
no be path to open: na unknown key. Repeating addition no create
duplicates. The store hold maximum 100 live baskets and e disappear when restart happen.

Dis **no be** distributed persistence example: separate processes go
need shared database wey get atomic authorization and updates. Handle creation
no be idempotent; no retry am blindly after response wey you no sure about.

## Check compatibility, caching, and failures

Normal results carry `resultType: "complete"`. Discovery/list results expose
SDK cache hints; dis exercise keep tool lists at `ttlMs: 0`,
`cacheScope: "private"`. E no implement cache or claim cache-hit
isolation. Never share data wey belong to one caller just because the method
name match.

The tests send unsupported revision inside fresh STDIO process and expect
`-32022`, then show valid HTTP request after version rejection.
The Python client additionally show dis read-only recovery directly.
TypeScript auto-negotiation allow only `2026-07-28`; C# pin that revision.
None dey silently fall back to legacy handshake.

The same tests check stable tool ordering, missing metadata (`-32602`),
named headers wey no match (`-32020`), private ownership, document
keys wey no dey allowed, repeated additions, and the actual SDK clients' HTTP metadata. A
transparent test recorder forward to the real SDK servers; e no
replace mock MCP server. Separate chunked requests go direct through
the gateway without the recorder. When e dey buffer request, the TypeScript
gateway remove the framing headers wey enter am so `fetch` fit frame the next hop.

## Inspector and source origin

Use the Inspector 2.18.0 commands wey dey inside the language README. Choose modern mode
clearly: Inspector default na legacy. `tools/list` suppose show
`create_basket` and `add_document`; `tools/call create_basket` return handle.
Inspector command start new STDIO process, so handle no go last
between separate CLI runs. Use the SDK client or tests for that flow.

API sources wey dem base am on:

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/session.py` and
  `src/mcp/server/mcpserver/server.py`
  ([release](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)).
- `modelcontextprotocol/typescript-sdk@v2.4.0:docs/migration/support-2026-07-28.md`
  ([source](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/stateless/stateless.md`
  ([source](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/stateless/stateless.md)).

Check the [versioning rules](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
and [deprecated features registry](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Recorded runs and limitations dey inside the [migration report](../../working/mcp-2026-07-28-migration.md).

## Wetin come next

Continue with [multi-round-trip user input](../18-multi-round-trip/README.md),
go back to the [module learning path](../README.md#your-learning-path), or study
[direct-provider clients](../03-llm-client/README.md) for model integration.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->