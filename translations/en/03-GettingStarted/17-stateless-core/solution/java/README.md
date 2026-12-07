# Stateless core with Java

> This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Learn discovery, per-request metadata, explicit handles, and cross-replica
authorization with the official MCP Java SDK. Read the
[lesson and local-only identity warning](../../README.md) before running HTTP
mode.

This port uses only the SDK's modern API, `io.modelcontextprotocol.modern`. It
doesn't use the legacy `io.modelcontextprotocol.server` and
`io.modelcontextprotocol.client` packages or Spring. It behaves like the Python,
TypeScript, and C# solutions and passes the same language-neutral tests.

## Prerequisites and setup

Use Eclipse Temurin JDK 25.0.5.1+2, Apache Maven 3.9.x, and Python 3.13.17 for
the standard-library test runners. In this directory:

```powershell
mvn -B -ntp clean verify
```

This compiles with `--release 25`, runs three JUnit tests, and builds two
runnable jars: `target\server.jar` and `target\client.jar`. Compilation treats
warnings as errors.

The pins are:

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` plus the Jackson 3 JSON
  mapper).
- `tomcat-embed-core` 11.0.29, the servlet container that runs the SDK's
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20, which logs to stderr so STDIO stays clean.
- JUnit 6.1.3.

The SDK itself brings in `reactor-core` 3.9.0-RC1, which is the version
`mcp-core` 2.2.0 declares. This sample doesn't override it.

The source files are in `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` has the two tools and the shared basket store:
  server-issued handles bound to the caller, a 300-second expiry, and a
  100-basket limit.
- `StatelessServer.java` runs one SDK `McpServer` on STDIO, or with `--http`
  runs two Tomcat replicas behind a gateway.
- `LocalBoundary.java` is a servlet filter with Origin, Host, and
  teaching-token checks. It passes the caller to the SDK through the transport
  context.
- `Gateway.java` is a round-robin HTTP gateway that adds an `X-Replica` header
  to each response.
- `StatelessClient.java` is the SDK client: discovery, an unsupported-version
  probe, cache hints, and a handle that continues on another replica.

## Run

```powershell
java -jar target\client.jar
```

The client launches `target\server.jar` over STDIO and prints:

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

The client pins the revision and performs real discovery, with no legacy
fallback.

For HTTP, keep this server running:

```powershell
java -jar target\server.jar --http
```

It prints `{"url":"http://127.0.0.1:8017/mcp"}`. Use `--port 0` to choose a
free port. In another terminal:

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

Expect `Created on A; continued on B` (or `B` then `A`) and
`Documents: guide`. Stop the server with Ctrl+C.

## Verify

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
$inspector = "@modelcontextprotocol/inspector@2.17.0"
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/list java -jar target\server.jar
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/call --tool-name create_basket java -jar target\server.jar
```

Expect:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Protocol test:** five passing tests.
- **Transcript test:** one passing test that replays all nine steps of the
  shared wire transcript.
- **Inspector:** two listed tools, in order: `create_basket` then
  `add_document`.

The tests launch and stop their own servers. API provenance and evidence
limits are in the [lesson](../../README.md#inspector-and-source-provenance).

## What the Java SDK does and doesn't do here

The SDK handles the protocol core. This sample relies on it for:

- `server/discover` and the per-request `_meta` envelope. A request without
  `_meta` gets Invalid Params (`-32602`). An unsupported version gets
  `-32022`, with the supported versions listed in `data.supported`.
- Cache hints. `ToolsFeature.ofSync` defaults `tools/list` to `ttlMs=0` and
  `cacheScope=private`. The repository returns the tools in a fixed order.
- Checking that the `Mcp-Method` and `Mcp-Name` headers match the body, with
  `-32020` on a mismatch.
- Validating tool arguments and structured results against each tool's input
  and output schemas.
- Host-header checks through `DefaultServerTransportSecurityValidator`.
- Over HTTP, no session header. Each request is handled on its own, so the
  gateway can send it to either replica.

The sample adds some things itself, and some parts aren't implemented:

- **Origin validation.** The lesson accepts only `http` Origins for
  `localhost` or `127.0.0.1`; empty and non-loopback origins receive 403.
- **Caller identity.** The bearer-token-to-caller mapping is sample code and
  accepts only the two documented local teaching tokens. The SDK supplies the
  `contextExtractor` hook that passes the caller to tools. Over STDIO there are
  no headers, so the caller is `local-process`.
- **Unsupported-version probe.** The SDK client always sends its own protocol
  version. The client builds the `1900-01-01` request envelope by hand and
  sends it through the SDK transport's `exchange` method.
- **Replicas and gateway.** Both replicas run in one JVM and share the basket
  store and the key that seals multi-round-trip request state. A fleet of
  separate processes would need a database and a configured shared key. The
  gateway is sample code, not part of the SDK.
- **Not exercised.** Multi-round-trip requests (`input_required`),
  `subscriptions/listen`, and resources are supported by the SDK but not used
  in this lesson, so the tests don't check them.
- **Not supported.** The Tasks extension isn't supported by Java SDK 2.2.0
  ([server](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [client](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  This sample makes no claim of extension support.
- **API stability.** The modern API may change in minor releases until 3.0.
- **Scratch directories.** Tomcat creates empty scratch directories under
  `%TEMP%\mcp-for-beginners-17-java`. You can delete them after a run.

## Migration delta

These are the changes from a Java server written for the 2025-11-25 revision.
Sources: the
[Java SDK 2.2.0 release notes](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[CHANGELOG](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[MCP Server (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[MCP Client (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
and the [specification changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
For API changes inside the 2.x line, see
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **Choosing the API.** A 2025-11-25-era server uses the legacy
  `io.modelcontextprotocol.server.McpServer`. This server uses
  `io.modelcontextprotocol.modern.server.McpServer`. You choose the protocol by
  choosing the package; nothing switches automatically.
- **Handshake.** The `initialize` and `notifications/initialized` exchange is
  gone. The modern server rejects `initialize` with an unsupported-version
  error. Clients call `server/discover`, or send a request directly.
- **Capabilities and version.** These were negotiated once per connection. Now
  every request carries them in `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`, and
  `clientInfo`).
- **Sessions.** There's no `Mcp-Session-Id` header and no per-session state.
  The server sends no session header. State lives in server-issued handles
  bound to the caller.
- **HTTP headers.** Clients send `Mcp-Method` and `Mcp-Name`, and the server
  checks them against the body.
- **Catalogs.** Specifications registered on the server are replaced by
  repositories you implement, such as `McpSyncToolRepository`, with cache
  hints.
- **Server-to-client requests.** Sampling, elicitation, roots, and ping are
  replaced by `input_required` results. Roots, sampling, and logging are
  deprecated.

The legacy stateless option (`McpStatelessSyncServer` with
`HttpServletStatelessServerTransport`) isn't the 2026-07-28 protocol. It still
speaks 2025-11-25 and earlier revisions. The 2.2.0 release notes say the modern
package exists "to differentiate this 'modern, stateless' protocol from the
'legacy, stateless' implementation". If you use Spring AI 2.1.0, select the
`MODERN` mode explicitly; a legacy default doesn't make a server conform to
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->