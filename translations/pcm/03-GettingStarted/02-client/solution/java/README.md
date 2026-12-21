# MCP Java calculator client

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
E dey use official MCP Java SDK 2.2.0, wey Spring AI 2.1.0 dey manage,
for Spring Boot 4.1.2.

## Wetin you go learn

- Find server and list the tools wey e get.
- Call each calculator tool wit typed SDK request builders.
- Send independent HTTP requests witout session or startup handshake.

## Wetin you need before you start

- Java 25 LTS, like Temurin 25.0.5.1+2.
- Maven 3.9.16, or the Maven wrapper wey dey inside.
- The [chapter 1 calculator server](../../../01-first-server/solution/java/README.md)
  wey dey run for `http://127.0.0.1:8080/mcp` wit `spring.ai.mcp.server.protocol=MODERN`.
- Check [first client lesson](../../README.md).

## Build and test

From dis directory:

```powershell
.\mvnw.cmd clean verify
```

For macOS or Linux, use `./mvnw clean verify`.

## Run

Make the calculator server dey run for another terminal:

```powershell
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

The client dey print discovery, the tool list, and results for addition,
subtraction, multiplication, division, power, square root, modulus,
absolute value and help. For example, addition dey return `5.00 + 3.00 = 8.00`.
The decimal separator go follow your locale.

## How requests dey work

`SDKClient.java` dey use the official SDK modern packages:

```java
var transport = HttpClientMcpTransport.builder("http://127.0.0.1:8080/mcp").build();
```

Create synchronous client and discover the server:

```java
var client = McpClient.sync(this.transport).build();
System.out.println("Server = " + client.discover());
```

Call one tool:

```java
CallToolResult resultAdd = client.tool("add").arguments(Map.of("a", 5.0, "b", 3.0)).call();
```

The SDK dey provide version and capability metadata for each request, plus the
`MCP-Protocol-Version`, `Mcp-Method` and `Mcp-Name` HTTP headers.
The server dey return results wit `resultType: "complete"` and cache metadata
for discovery and lists.

## How to fix problems

If connection no go through, start the chapter 1 server first. If discovery
no work, make sure e dey use Spring AI 2.1.0 and `MODERN`, no be the old session-based
transport. Dis client no dey start embedded server.

## Check wetin you don understand

Why make you start the calculator server separately? Dis client dey connect to im
Streamable HTTP endpoint instead of starting server process.

## Summary

The client dey find running HTTP server and call im calculator tools.

## Wetin dey next

Continue wit the [LLM client lesson](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->