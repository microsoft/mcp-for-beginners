# Java migration card

> Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use dis card to move one Java MCP peer from di 2025-11-25 revision go
2026-07-28. E cover only core-feature parity and e no get extension exercises.

## Choose di library

- **Official SDK.** Use MCP Java SDK 2.2.0 (`io.modelcontextprotocol.sdk:mcp`).
  Di 2026-07-28 API dey inside `io.modelcontextprotocol.modern.server` (entry
  point `McpServer`) and `io.modelcontextprotocol.modern.client` (entry point
  `McpClient`). Di legacy `io.modelcontextprotocol.server` and
  `io.modelcontextprotocol.client` packages no change and dem still dey speak di
  older revisions. Na by choosing di package you dey choose di protocol. See di
  [2.2.0 release notes](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  and di
  [modern server guide](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** Choose di modern protocol directly. If you no set di
  setting, server or connection go remain for legacy protocol:
  - Server: `spring.ai.mcp.server.protocol=MODERN`. See
    [MCP 2026-07-28 ("Modern") Servers](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - Client: set `protocol: MODERN` for each
    `spring.ai.mcp.client.streamable-http.connections.<name>` entry. See
    [MCP 2026-07-28 ("Modern") Connections](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** no be di official MCP SDK. Di
  [SDK list](https://modelcontextprotocol.io/docs/sdk) list
  `modelcontextprotocol/java-sdk` for Java. LangChain4j sample no show
  say e follow 2026-07-28 requirements.

## Legacy stateless no be July stateless

Di SDK legacy stateless server (`McpStatelessSyncServer` with
`HttpServletStatelessServerTransport`) dey speak 2025-11-25 and earlier
revisions. To run am without sessions no make am 2026-07-28 server.
Di 2.2.0 release notes put di new protocol for e own package "to
separate dis 'modern, stateless' protocol from di 'legacy, stateless'
implementation".

## Wetin change

- No get `initialize` handshake. Di modern server dey reject `initialize`
  with unsupported-version error. Clients dey call `server/discover`, or send
  request directly.
- Every request carry di protocol version, client capabilities, and client
  info inside `_meta`. If envelope no dey, e go return Invalid Params (`-32602`), and an
  unsupported version go return `-32022`.
- No get `Mcp-Session-Id` header. State dey live inside handles wey server issue
  wey dem tie to di caller.
- HTTP clients dey send `Mcp-Method` and `Mcp-Name`, and di server dey check dem
  against di body (`-32020` if dem no match).
- Requests wey server start don change to multi round-trip requests: di
  server dey return result with `resultType: "input_required"`. Roots,
  sampling, and logging don become
  [deprecated](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  See di
  [changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Tier and extensions

Java dey Tier 2 for di [SDK list](https://modelcontextprotocol.io/docs/sdk).
Di [SDK tiers page](https://modelcontextprotocol.io/community/sdk-tiers) talk say
Tier 2 SDKs "dem dey maintain am actively and dey work toward full specification
support". Any tier no dey promise extension support: di same page talk say
protocol extensions like Tasks "no be requirement for any tier". Java SDK
2.2.0 list Tasks under "Not Yet Supported" for di
[server](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
and list "Extensions, including Tasks" for di
[client](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
No claim say Java support extensions based on dis card.

## Run di parity check

Di Java port of di
[stateless core lesson](../../17-stateless-core/solution/java/README.md) dey run
di same language-neutral tests wey di Python, TypeScript, and C# solutions run.
Use Temurin JDK 25.0.5.1+2, Maven 3.9.x, and Python 3.13.17. Start from
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

Wetin you suppose see:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Protocol test:** `Ran 5 tests` and `OK`.
- **Transcript test:** `Ran 1 test` and `OK`. Di test dey replay all nine steps
  of di shared wire transcript.

Dis checks cover discovery, di envelope for each request and version errors,
cache hints with fixed tool order, and handle wey dem tie to di caller across
two replicas. Dem no cover multi-round-trip requests,
`subscriptions/listen`, resources, or any extension.

## Run di old-peer exercise

Di [Java old-peer exercise](../solution/java/README.md) dey connect SDK 2.2.0 modern and legacy clients to di same frozen Python peers as di Python
solution and check di wire. Use di same JDK and Maven, plus Python 3.10 or
newer as
as `python`. Start from
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

Wetin you suppose see `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`. Di tests
observe dis about SDK 2.2.0:

- **No automatic fallback dey happen.** Di modern client no ever send
  `initialize`, and di legacy client dey always send am. To choose di package na to
  choose di era, so di solution only fall back if you choose am yourself.
- **Di modern client no dey probe by itself.** Call `discover()` first.
  Without am, one `tools/call` to a 2025-11-25 peer go work with no error,
  because di client dey treat when `resultType` no dey as complete. Na only trace
  guard go catch am.
- **Di modern client no dey validate `structuredContent`** against di
  `outputSchema`. Di solution dey validate with di SDK
  `JsonSchemaValidator`. Di legacy client dey validate only when you call
  `enableCallToolSchemaCaching(true)`.
- **HTTP 401 and 403 dey arrive as `McpHttpStatusException`** with di status,
  headers, and body, so di `WWW-Authenticate` challenge no lost. Di
  solution no ever send `initialize` after dem.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->