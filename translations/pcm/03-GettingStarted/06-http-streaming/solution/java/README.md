# Stream progress for MCP calculation over HTTP

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Run Java server and client wey dey stream calculation progress over HTTP.

## Wetín you need first

Use Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
Spring AI 2.1.0 and MCP Java SDK 2.2.0.
First, review the [Streamable HTTP lesson](../../README.md) first.

## Wetín you go learn

- Make arithmetic available as real MCP tool over Streamable HTTP.
- Send progress notifications before calculation finish.
- Use the official SDK to receive streamed progress and the final result.
- Return clear tool errors for invalid operations.

**Note about old version:** The earlier ad-hoc `GET /calculate` SSE demonstration don
dem replace am with `POST /mcp`. SSE still dey frame streaming POST response; e
no be separate old transport or GET connection wey fit resume.

## Setup

Inside the `calculator-server` directory:

```powershell
mvn clean verify
java -jar target\calculator-server-0.0.1-SNAPSHOT.jar
```

The server bind to `127.0.0.1:8080` and e allow only loopback Host and Origin
headers. E no need session or initialization handshake.
Dis local example no get authentication; no expose am to public.

For another terminal, from `calculator-client`:

```powershell
mvn clean verify
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

For macOS and Linux, use `/` inside the JAR paths.

## How streaming dey work

`CalculatorController.calculate` is an `@McpTool` method. Its
`McpSyncNotifier` parameter dey tell Spring AI to stream the response.
`notifier.progress` dey send progress notifications before the tool return a
final MCP result. The SDK dey handle HTTP framing and request metadata.

The client dey discover the server and call:

```java
static CallToolResult calculate(McpSyncClient client) {
    return client.tool("calculate")
        .arguments(Map.of("a", 7, "b", 5, "op", "mul"))
        .progress(progress -> System.out.println(progress.message()))
        .call();
}
```

You go see `Calculating: 7.0 mul 5.0`, `Calculation complete`, and one final
tool result wey contain `35.0`. Every result carry `resultType`.

## Operations and errors

The `calculate` tool need numeric `a`, numeric `b`, and one `op` string:
`add`, `sub`, `mul`, or `div`. Division by zero and operations wey no dey known produce
tool errors instead of successful `NaN`.

## Tests

`mvn clean verify` for the server start random local port and run an
official SDK client. E check discovery, the tool list, all four operations,
ordered progress events, error cases and empty resource/and prompt lists.
No credentials or external services dey needed.

As the server dey run, inspect the tool from the command line:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 `
  --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern `
  --connect-timeout 15000 --method tools/call --tool-name calculate `
  --tool-arg a=7 b=5 op=mul
```

The explicit protocol version dey avoid Inspector old default for ad-hoc
targets. The final tool content na `35.0`.

The client dey use `127.0.0.1:8080` as e fixed endpoint. If port 8080 dey
occupied, stop the other service if na you own am, then start the server. Stop
applications with Ctrl+C inside the terminals wey dey run dem.

## Troubleshooting

If the client no fit connect, check say the server dey run on
`127.0.0.1:8080`. If Maven commands no dey found, install Maven 3.9.16 and
check say e dey your path.

## Check wetín you understand

When the client dey receive progress notifications? During the request,
before the final tool result.

## Summary

The server dey stream progress notifications before e return a tool result.

## Wetín come next

Continue with [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->