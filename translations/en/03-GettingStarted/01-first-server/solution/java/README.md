# Basic calculator MCP service

> [!NOTE]
> This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> It uses Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK 2.2.0 and Java 25 LTS.
> The `MODERN` transport serves independent POST requests at `/mcp`.

This service provides basic calculator operations through the Model Context Protocol (MCP) using Spring Boot with the WebFlux Streamable HTTP transport. It's designed as a simple example for beginners learning about MCP implementations.

## What you'll learn

Build a local HTTP server and discover or call its calculator tools.

For more information, see the [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) reference documentation.


## Use the service

The service exposes the following tools through the MCP protocol:

- `add(a, b)`: Add two numbers together
- `subtract(a, b)`: Subtract the second number from the first
- `multiply(a, b)`: Multiply two numbers
- `divide(a, b)`: Divide the first number by the second (with zero check)
- `power(base, exponent)`: Calculate the power of a number
- `squareRoot(number)`: Calculate the square root (with negative number check)
- `modulus(a, b)`: Calculate the remainder when dividing
- `absolute(number)`: Calculate the absolute value
- `help()`: List the available calculator operations

## Prerequisites

- Java 25 LTS (JDK), for example [Eclipse Temurin 25.0.5.1+2](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2). The included Maven wrapper downloads Maven 3.9.16.
- [Node.js 26.14.0 LTS](https://nodejs.org/) for `npx`, to test the server
  with the MCP Inspector.

Run the commands below from this directory.

## Dependencies

The project requires the following key dependencies:

```xml
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-bom</artifactId>
            <version>2.1.0</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
</dependency>
```

The transport is selected in `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

The server binds to `127.0.0.1`. Its SDK header validator permits only loopback
Host and Origin values. It doesn't require a session or an initialization
handshake: each request carries its version and capabilities.
This local example doesn't authenticate callers; don't expose it publicly.

## Build the project

Build the project using the Maven wrapper:

```bash
./mvnw clean verify
```

On Windows use `.\mvnw.cmd clean verify`. The tests start a random local port,
use the official SDK client to discover and call all nine tools, and check
wire-level result types, cache policy, version mismatch and Origin rejection.

## Run the server

### Use Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

The server listens on `127.0.0.1:8080`. Keep it running while you test it,
because Inspector connects to it over HTTP. Check it with
`curl http://127.0.0.1:8080/health`; the response includes `"status":"UP"`.

### Use MCP Inspector

The MCP Inspector is a helpful tool for interacting with MCP services. To use it with this calculator service:

1. **Install and run MCP Inspector** in a new terminal window:
   ```bash
   npx @modelcontextprotocol/inspector@2.17.0
   ```

2. **Access the web UI** by clicking the URL displayed by the app (typically http://localhost:6274)

3. **Configure the connection**:
   - Set the transport type to "Streamable HTTP"
   - Set the URL to your running server's MCP endpoint:
     `http://127.0.0.1:8080/mcp`
   - Click "Connect"

4. **Use the tools**:
   - Click "List Tools" to see available calculator operations
   - Select a tool and click "Run Tool" to execute an operation

This historical Inspector 0.10.2 image illustrates a tool call. It shows the
deprecated HTTP+SSE transport, not the current connection settings above.

![Earlier Inspector showing divide inputs and a successful result of 0.50.](../../../../../../translated_images/en/tool.40e180a7b0d0fe20.webp)

### Use MCP Inspector in CLI mode

With the server running, you can also test it from the command line:

```bash
npx @modelcontextprotocol/inspector@2.17.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --format json --method tools/call --tool-name add --tool-arg a=5 b=3
```

The `add` result text is `5.00 + 3.00 = 8.00`. Other fields in the
Inspector output may vary.

Pass `--protocol-era modern` explicitly: ad hoc Inspector targets otherwise
default to the older protocol era. Inspector normalizes its CLI output; the
raw server response also carries `resultType: "complete"`, covered by the
automated wire tests.

## Troubleshooting

If the client can't connect, check that the server is running on port 8080.
If the pinned Inspector package isn't in your npm registry, use the
[source-build instructions](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
for a CLI-only alternative.

## Check your understanding

Why keep the Java server running when using Inspector? Inspector connects to
the server's existing HTTP endpoint rather than starting the server.

## Summary

The local server exposes calculator tools over Streamable HTTP.

## What's next

Continue with [your first client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->