# Stream MCP calculation progress over HTTP

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Run a Java server and client that stream calculation progress over HTTP.

## Prerequisites

Use Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
Spring AI 2.1.0 and MCP Java SDK 2.2.0.
Review the [Streamable HTTP lesson](../../README.md) first.

## What you'll learn

- Expose arithmetic as a real MCP tool over Streamable HTTP.
- Send progress notifications before a calculation completes.
- Consume streamed progress and the final result with the official SDK.
- Return explicit tool errors for invalid operations.

**Legacy note:** The earlier ad-hoc `GET /calculate` SSE demonstration has
been replaced by `POST /mcp`. SSE still frames a streaming POST response; it
isn't a separate legacy transport or a resumable GET connection.

## Setup

In the `calculator-server` directory:

```powershell
mvn clean verify
java -jar target\calculator-server-0.0.1-SNAPSHOT.jar
```

The server binds to `127.0.0.1:8080` and allows only loopback Host and Origin
headers. It doesn't require a session or initialization handshake.
This local example has no authentication; don't expose it publicly.

In another terminal, from `calculator-client`:

```powershell
mvn clean verify
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

On macOS and Linux, use `/` in the JAR paths.

## How streaming works

`CalculatorController.calculate` is an `@McpTool` method. Its
`McpSyncNotifier` parameter tells Spring AI to stream the response.
`notifier.progress` emits progress notifications before the tool returns a
final MCP result. The SDK handles HTTP framing and request metadata.

The client discovers the server and calls:

```java
static CallToolResult calculate(McpSyncClient client) {
    return client.tool("calculate")
        .arguments(Map.of("a", 7, "b", 5, "op", "mul"))
        .progress(progress -> System.out.println(progress.message()))
        .call();
}
```

You'll see `Calculating: 7.0 mul 5.0`, `Calculation complete`, and a final
tool result containing `35.0`. Every result carries `resultType`.

## Operations and errors

The `calculate` tool requires numeric `a`, numeric `b`, and an `op` string:
`add`, `sub`, `mul`, or `div`. Division by zero and unknown operations produce
tool errors instead of a successful `NaN`.

## Tests

`mvn clean verify` in the server starts a random local port and runs an
official SDK client. It checks discovery, the tool list, all four operations,
ordered progress events, error cases and empty resource/prompt lists.
No credentials or external services are needed.

With the server running, inspect the tool from the command line:

```powershell
npx @modelcontextprotocol/inspector@2.17.0 `
  --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern `
  --connect-timeout 15000 --method tools/call --tool-name calculate `
  --tool-arg a=7 b=5 op=mul
```

The explicit protocol era avoids the Inspector's older default for ad-hoc
targets. The final tool content is `35.0`.

The client uses `127.0.0.1:8080` as its fixed endpoint. If port 8080 is
occupied, stop the other service if you own it, then start the server. Stop
applications with Ctrl+C in their owning terminals.

## Troubleshooting

If the client can't connect, check that the server is running on
`127.0.0.1:8080`. If Maven commands aren't found, install Maven 3.9.16 and
check that it's on your path.

## Check your understanding

When does the client receive progress notifications? During the request,
before the final tool result.

## Summary

The server streams progress notifications before returning a tool result.

## What's next

Continue with [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->