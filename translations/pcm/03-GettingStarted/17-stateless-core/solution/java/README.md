# Stateless core wey use Java

> Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Learn discovery, metadata for each request, explicit handles, and authorization across replicas
wit di official MCP Java SDK. Read di
[lesson and warning say identity na for local use only](../../README.md) before you run HTTP
mode.

Dis port dey use only di SDK modern API, `io.modelcontextprotocol.modern`. E
no dey use di legacy `io.modelcontextprotocol.server` and
`io.modelcontextprotocol.client` packages or Spring. E dey behave like di Python,
TypeScript, and C# solutions, and e dey pass di same language-neutral tests.

## Wetin you need and setup

Use Eclipse Temurin JDK 25.0.5.1+2, Apache Maven 3.9.x, and Python 3.13.17 for
di standard-library test runners. For dis directory:

```powershell
mvn -B -ntp clean verify
```

Dis one dey compile wit `--release 25`, dey run three JUnit tests, and dey build two
jars wey you fit run: `target\server.jar` and `target\client.jar`. Compilation dey treat
warnings as errors.

Di pinned versions na:

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` plus di Jackson 3 JSON
  mapper).
- `tomcat-embed-core` 11.0.29, di servlet container wey dey run di SDK
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20, wey dey log to stderr make STDIO remain clean.
- JUnit 6.1.3.

Di SDK itself dey bring `reactor-core` 3.9.0-RC1, wey be di version
`mcp-core` 2.2.0 dey declare. Dis sample no override am.

Di source files dey inside `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` get di two tools and di shared basket store:
  handles wey server dey issue wey tie to caller, expiry of 300 seconds, and limit of
  100 baskets.
- `StatelessServer.java` dey run one SDK `McpServer` for STDIO, or wit `--http`
  dey run two Tomcat replicas wey dey behind gateway.
- `LocalBoundary.java` na servlet filter wey dey check Origin, Host, and
  teaching-token. E dey pass caller give SDK through transport
  context.
- `Gateway.java` na round-robin HTTP gateway wey dey add one `X-Replica` header
  to each response.
- `StatelessClient.java` na di SDK client: discovery, one unsupported-version
  probe, cache hints, and one handle wey dey continue for another replica.

## Run am

```powershell
java -jar target\client.jar
```

Di client dey start `target\server.jar` for STDIO and e dey print:

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

Di client dey pin di revision and do real discovery, with no legacy
fallback.

For HTTP, make dis server dey run:

```powershell
java -jar target\server.jar --http
```

E dey print `{"url":"http://127.0.0.1:8017/mcp"}`. Use `--port 0` to choose one
free port. For another terminal:

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

Expect say `Created on A; continued on B` (or `B` after dat `A`) and
`Documents: guide`. Stop di server wit Ctrl+C.

## Verify am

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
$inspector = "@modelcontextprotocol/inspector@2.18.0"
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/list java -jar target\server.jar
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/call --tool-name create_basket java -jar target\server.jar
```

Expect:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Protocol test:** five tests dey pass.
- **Transcript test:** one test dey pass wey replay all nine steps of di
  shared wire transcript.
- **Inspector:** two tools wey list in dis order: `create_basket` then
  `add_document`.

Di tests dey start and stop dia own servers. API provenance and evidence
limits dey inside di [lesson](../../README.md#inspector-and-source-provenance).

## Wetin Java SDK dey do and no dey do for dis example

Di SDK dey handle di protocol core. Dis sample dey rely on am for:

- `server/discover` and di per-request `_meta` envelope. Request wey no get
  `_meta` dey get Invalid Params (`-32602`). Unsupported version dey get
  `-32022`, wit di supported versions listed inside `data.supported`.
- Cache hints. `ToolsFeature.ofSync` defaults `tools/list` to `ttlMs=0` and
  `cacheScope=private`. Di repository dey return di tools for fixed order.
- Checking say di `Mcp-Method` and `Mcp-Name` headers dey match di body, wit
  `-32020` if dem no match.
- Checking tool arguments and structured results against each tool input
  and output schemas.
- Host-header checks through `DefaultServerTransportSecurityValidator`.
- For HTTP, no session header. Each request dey handle on im own, so di
  gateway fit send am to either replica.

Di sample dey add some tins by itself, and dem never implement some parts:

- **Origin validation.** Di lesson dey accept only `http` Origins for
  `localhost` or `127.0.0.1`; empty Origins and ones wey no be loopback go get 403.
- **Caller identity.** Di bearer-token-to-caller mapping na sample code, and e
  dey accept only di two local teaching tokens wey dem document. Di SDK dey provide di
  `contextExtractor` hook wey dey pass caller give tools. For STDIO,
  no headers dey, so caller na `local-process`.
- **Unsupported-version probe.** Di SDK client dey always send im own protocol
  version. Di client dey build di `1900-01-01` request envelope by hand and
  send am through di SDK transport `exchange` method.
- **Replicas and gateway.** Both replicas dey run for one JVM and share di basket
  store and di key wey dey seal request state wey need multiple round trips. Fleet of
  separate processes go need database and configured shared key. Di
  gateway na sample code, e no be part of di SDK.
- **Wetin dem no test.** Requests wey need multiple round trips (`input_required`),
  `subscriptions/listen`, and di SDK dey support resources, but dem no use am
  for dis lesson, so di tests no dey check dem.
- **No support.** Java SDK 2.2.0 no support di Tasks extension
  ([server](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [client](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  Dis sample no dey claim say e support extension.
- **API stability.** Di modern API fit change for minor releases until 3.0.
- **Scratch directories.** Tomcat dey create empty scratch directories under
  `%TEMP%\mcp-for-beginners-17-java`. You fit delete dem after one run.

## Wetin change for migration

Na dis be di changes from Java server wey dem write for 2025-11-25 revision.
Sources: di
[Java SDK 2.2.0 release notes](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[CHANGELOG](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[MCP Server (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[MCP Client (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
and di [specification changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
For API changes inside di 2.x line, check
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **Choosing di API.** Server wey dem write around 2025-11-25 dey use di legacy
  `io.modelcontextprotocol.server.McpServer`. Dis server dey use
  `io.modelcontextprotocol.modern.server.McpServer`. You dey choose di protocol by
  choosing di package; nothing dey switch by itself.
- **Handshake.** Di `initialize` and `notifications/initialized` exchange don
  go. Di modern server dey reject `initialize` wit unsupported-version
  error. Clients dey call `server/discover`, or dem fit send request directly.
- **Capabilities and version.** Dem bin dey negotiate am once for each connection. Now
  every request dey carry dem inside `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`, and
  `clientInfo`).
- **Sessions.** No `Mcp-Session-Id` header and no per-session state dey.
  Di server no dey send session header. State dey inside handles wey server issue
  wey dem tie to caller.
- **HTTP headers.** Clients dey send `Mcp-Method` and `Mcp-Name`, and di server
  dey check dem against di body.
- **Catalogs.** Specifications wey dem register for server don change to
  repositories wey you implement, like `McpSyncToolRepository`, wit cache
  hints.
- **Requests from server to client.** Sampling, elicitation, roots, and ping don
  change to `input_required` results. Roots, sampling, and logging don
  become deprecated.

Di legacy stateless option (`McpStatelessSyncServer` wit
`HttpServletStatelessServerTransport`) no be di 2026-07-28 protocol. E still dey
speak 2025-11-25 and older revisions. Di 2.2.0 release notes talk say di modern
package dey exist “to differentiate dis ‘modern, stateless’ protocol from di
'legacy, stateless' implementation”. If you dey use Spring AI 2.1.0, choose di
`MODERN` mode yourself; legacy default no go make server conform to
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->