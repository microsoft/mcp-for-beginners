# Java migration card

> This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use this card to move a Java MCP peer from the 2025-11-25 revision to
2026-07-28. It covers core-feature parity only and has no extension exercises.

## Choose the library

- **Official SDK.** Use MCP Java SDK 2.2.0 (`io.modelcontextprotocol.sdk:mcp`).
  The 2026-07-28 API is in `io.modelcontextprotocol.modern.server` (entry
  point `McpServer`) and `io.modelcontextprotocol.modern.client` (entry point
  `McpClient`). The legacy `io.modelcontextprotocol.server` and
  `io.modelcontextprotocol.client` packages are unchanged and still speak the
  older revisions. You choose the protocol by choosing the package. See the
  [2.2.0 release notes](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  and the
  [modern server guide](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** Select the modern protocol explicitly. Without the
  setting, a server or connection stays on the legacy protocol:
  - Server: `spring.ai.mcp.server.protocol=MODERN`. See
    [MCP 2026-07-28 ("Modern") Servers](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - Client: set `protocol: MODERN` on each
    `spring.ai.mcp.client.streamable-http.connections.<name>` entry. See
    [MCP 2026-07-28 ("Modern") Connections](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** isn't the official MCP SDK. The
  [SDK list](https://modelcontextprotocol.io/docs/sdk) names
  `modelcontextprotocol/java-sdk` for Java. A LangChain4j sample doesn't show
  2026-07-28 conformance.

## Legacy stateless isn't July stateless

The SDK's legacy stateless server (`McpStatelessSyncServer` with
`HttpServletStatelessServerTransport`) speaks 2025-11-25 and earlier
revisions. Running it without sessions doesn't make it a 2026-07-28 server.
The 2.2.0 release notes put the new protocol in its own package "to
differentiate this 'modern, stateless' protocol from the 'legacy, stateless'
implementation".

## What changes

- There's no `initialize` handshake. The modern server rejects `initialize`
  with an unsupported-version error. Clients call `server/discover`, or send a
  request directly.
- Every request carries the protocol version, client capabilities, and client
  info in `_meta`. A missing envelope gets Invalid Params (`-32602`), and an
  unsupported version gets `-32022`.
- There's no `Mcp-Session-Id` header. State lives in server-issued handles
  that are bound to the caller.
- HTTP clients send `Mcp-Method` and `Mcp-Name`, and the server checks them
  against the body (`-32020` on a mismatch).
- Server-initiated requests are replaced by multi round-trip requests: the
  server returns a result with `resultType: "input_required"`. Roots,
  sampling, and logging are
  [deprecated](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  See the
  [changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Tier and extensions

Java is Tier 2 on the [SDK list](https://modelcontextprotocol.io/docs/sdk).
The [SDK tiers page](https://modelcontextprotocol.io/community/sdk-tiers) says
Tier 2 SDKs "are actively maintained and working toward full specification
support". A tier never promises extension support: the same page says
protocol extensions such as Tasks "are not required for any tier". Java SDK
2.2.0 lists Tasks under "Not Yet Supported" for the
[server](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
and lists "Extensions, including Tasks" for the
[client](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
Don't claim Java extension support from this card.

## Run the parity check

The Java port of the
[stateless core lesson](../../17-stateless-core/solution/java/README.md) runs
the same language-neutral tests as the Python, TypeScript, and C# solutions.
Use Temurin JDK 25.0.5.1+2, Maven 3.9.x, and Python 3.13.17. From
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

Expect:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Protocol test:** `Ran 5 tests` and `OK`.
- **Transcript test:** `Ran 1 test` and `OK`. The test replays all nine steps
  of the shared wire transcript.

These checks cover discovery, the per-request envelope and version errors,
cache hints with a fixed tool order, and a handle bound to the caller across
two replicas. They don't cover multi-round-trip requests,
`subscriptions/listen`, resources, or any extension.

## Run the old-peer exercise

The [Java old-peer exercise](../solution/java/README.md) connects SDK 2.2.0's
modern and legacy clients to the same frozen Python peers as the Python
solution and checks the wire. Use the same JDK and Maven, and Python 3.10 or
later as `python`. From
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

Expect `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`. The tests
observed this about SDK 2.2.0:

- **There's no automatic fallback.** The modern client never sends
  `initialize`, and the legacy client always does. Choosing the package is
  choosing the era, so the solution falls back only when you opt in.
- **The modern client doesn't probe by itself.** Call `discover()` first.
  Without it, a `tools/call` to a 2025-11-25 peer succeeds with no error,
  because the client treats an absent `resultType` as complete. Only a trace
  guard catches that.
- **The modern client doesn't validate `structuredContent`** against the
  `outputSchema`. The solution validates with the SDK's
  `JsonSchemaValidator`. The legacy client validates only when you call
  `enableCallToolSchemaCaching(true)`.
- **HTTP 401 and 403 arrive as `McpHttpStatusException`** with the status,
  headers, and body, so the `WWW-Authenticate` challenge survives. The
  solution never sends `initialize` after them.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->