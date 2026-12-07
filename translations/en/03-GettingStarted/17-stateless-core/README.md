# Stateless requests and explicit handles

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Create a basket on server A, then add a document on server B. A plain
round-robin gateway alternates requests without sticky routing. The basket is
application data, not a protocol session.

## Learning objectives

- Discover a server over STDIO and select a supported protocol revision.
- Send independent request metadata and matching HTTP routing headers.
- Pass a server-minted handle between calls and authorize every use.
- Replace Roots with an allowlisted document argument.
- Observe `resultType`, private cache hints, and version errors on the wire.

## Prerequisites

Complete [your first server](../01-first-server/README.md) and
[your first client](../02-client/README.md). Choose one local implementation:

| Language | Runtime | Pinned SDK | Instructions |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python solution](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Modular packages 2.4.0; Node adapter 2.1.2 | [TypeScript solution](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` and ASP.NET Core integration 2.4.1 | [C# solution](solution/dotnet/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.x | `io.modelcontextprotocol.sdk:mcp` 2.2.0 (modern API) | [Java solution](solution/java/README.md) |
| Rust | Rust 1.100.1, edition 2024 | `rmcp` 3.12.1 | [Rust solution](solution/rust/README.md) |

No cloud resources, model API, or private credentials are required. The first
stable supporting SDK releases are documented in the
[support-floor table](../../working/mcp-2026-07-28-migration.md#sdk-support).
These samples pin the newer repository targets rather than downgrade to those
floors. All five servers pass the same `test_protocol.py` and
`test_transcript.py` wire checks. The Java and Rust ports cover the core
exchange only: discovery, per-request `_meta`, `-32022`, ordered `tools/list`,
and the basket handle. Their READMEs list what they don't cover.

## Run the exercise

In your chosen solution folder, follow its setup commands. Run the client first:
it starts a real STDIO server and probes discovery, rather than assuming a
package pin proves compatibility. In HTTP mode, start the server in one terminal
and run the client with `--url http://127.0.0.1:8017/mcp` in another.

The HTTP program starts two independent MCP listeners and a gateway in one
process. Both listeners share a bounded application store. It prints:

```json
{"url":"http://127.0.0.1:8017/mcp"}
```

The client creates a basket and passes its unpredictable `basket_id` to
`add_document` with `document: "guide"`. Output includes `guide`; Python also
prints `Created on A; continued on B` (the order can be reversed).
The protocol tests assert that creation and continuation reach different
replicas in every language.

Each HTTP request carries `Mcp-Method`, `MCP-Protocol-Version`, and, for
`tools/call`, `Mcp-Name`. The gateway preserves these headers; the SDK checks
them against the JSON-RPC envelope. Metadata contains protocol version, client
capabilities, and client information on **every** call.

## Boundaries that matter

> [!WARNING]
> The public strings `Bearer local-alice` and `Bearer local-bob` are teaching
> identities, not production authentication. Any local user who knows them can
> impersonate either identity. All listeners bind to loopback, restrict Host,
> and accept only `http` Origin headers for `localhost` or `127.0.0.1`.
> Empty, malformed and other Origins are rejected. Don't expose or tunnel
> these endpoints.

The STDIO process boundary supplies the fixed identity `local-process`.
Neither `clientInfo` nor a tool argument establishes identity. An unknown
HTTP teaching credential is rejected before the SDK handler.

A basket belongs to its creator, expires after five minutes, and contains only
allowlisted document keys. Another identity can't use it. Think of
`basket_id` as a claim ticket, not a key to someone else's basket: it tells
the server which basket you mean, but it isn't proof that you may use it. The
server checks the caller's identity against the basket's owner on every call.
`../private.txt`
isn't a path to open: it's an unknown key. Repeating an addition doesn't create
duplicates. The store holds at most 100 live baskets and disappears on restart.

This is **not** a distributed persistence example: separate processes would
need a shared database with atomic authorization and updates. Handle creation
isn't idempotent; don't blindly retry it after an uncertain response.

## Observe compatibility, caching, and failures

Normal results carry `resultType: "complete"`. Discovery/list results expose
SDK cache hints; this exercise keeps tool lists at `ttlMs: 0`,
`cacheScope: "private"`. It doesn't implement a cache or claim cache-hit
isolation. Never share caller-specific cached data just because the method
name matches.

The tests send an unsupported revision in a fresh STDIO process and expect
`-32022`, then demonstrate a valid HTTP request after a version rejection.
The Python client additionally demonstrates this read-only recovery directly.
TypeScript auto-negotiation allows only `2026-07-28`; C# pins that revision.
None silently falls back to a legacy handshake.

The same tests check stable tool ordering, missing metadata (`-32602`),
mismatched named headers (`-32020`), private ownership, disallowed document
keys, repeated additions, and the actual SDK clients' HTTP metadata. A
transparent test recorder forwards to the real SDK servers; it doesn't
substitute a mock MCP server. Separate chunked requests go directly through
the gateway without the recorder. When buffering a request, the TypeScript
gateway removes its incoming framing headers so `fetch` frames the next hop.

## Inspector and source provenance

Use the language README's Inspector 2.17.0 commands. Select modern mode
explicitly: Inspector's default is legacy. `tools/list` should show
`create_basket` and `add_document`; `tools/call create_basket` returns a handle.
An Inspector command starts a new STDIO process, so a handle doesn't survive
between separate CLI invocations. Use the SDK client or tests for that flow.

Grounded API sources:

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/session.py` and
  `src/mcp/server/mcpserver/server.py`
  ([release](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)).
- `modelcontextprotocol/typescript-sdk@v2.4.0:docs/migration/support-2026-07-28.md`
  ([source](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/stateless/stateless.md`
  ([source](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/stateless/stateless.md)).

See the [versioning rules](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
and [deprecated features registry](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Recorded runs and limitations are in the [migration report](../../working/mcp-2026-07-28-migration.md).

## What's next

Continue with [multi-round-trip user input](../18-multi-round-trip/README.md),
return to the [module learning path](../README.md#your-learning-path), or study
[direct-provider clients](../03-llm-client/README.md) for model integration.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->