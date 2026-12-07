# MCP Java calculator client

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
It uses the official MCP Java SDK 2.2.0, managed through Spring AI 2.1.0,
on Spring Boot 4.1.2.

## What you'll learn

- Discover a server and list its tools.
- Call each calculator tool with typed SDK request builders.
- Send independent HTTP requests without a session or startup handshake.

## Prerequisites

- Java 25 LTS, such as Temurin 25.0.5.1+2.
- Maven 3.9.16, or the included Maven wrapper.
- The [chapter 1 calculator server](../../../01-first-server/solution/java/README.md)
  running at `http://127.0.0.1:8080/mcp` with `spring.ai.mcp.server.protocol=MODERN`.
- Review the [first client lesson](../../README.md).

## Build and test

From this directory:

```powershell
.\mvnw.cmd clean verify
```

On macOS or Linux, use `./mvnw clean verify`.

## Run

Keep the calculator server running in another terminal:

```powershell
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

The client prints discovery, the tool list, and results for addition,
subtraction, multiplication, division, power, square root, modulus,
absolute value and help. For example, addition returns `5.00 + 3.00 = 8.00`.
The decimal separator follows your locale.

## How requests work

`SDKClient.java` uses the official SDK's modern packages:

```java
var transport = HttpClientMcpTransport.builder("http://127.0.0.1:8080/mcp").build();
```

Create a synchronous client and discover the server:

```java
var client = McpClient.sync(this.transport).build();
System.out.println("Server = " + client.discover());
```

Call a tool:

```java
CallToolResult resultAdd = client.tool("add").arguments(Map.of("a", 5.0, "b", 3.0)).call();
```

The SDK supplies per-request version and capability metadata, plus the
`MCP-Protocol-Version`, `Mcp-Method` and `Mcp-Name` HTTP headers.
The server returns results with `resultType: "complete"` and cache metadata
for discovery and lists.

## Troubleshooting

If the connection is refused, start the chapter 1 server first. If discovery
fails, ensure it uses Spring AI 2.1.0 and `MODERN`, not the legacy session-based
transport. This client doesn't start an embedded server.

## Check your understanding

Why start the calculator server separately? This client connects to its
Streamable HTTP endpoint instead of launching a server process.

## Summary

The client discovers a running HTTP server and calls its calculator tools.

## What's next

Continue with the [LLM client lesson](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->