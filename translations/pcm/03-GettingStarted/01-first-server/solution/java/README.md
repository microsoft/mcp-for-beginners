# MCP service wey dey do basic calculation

> [!NOTE]
> Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> E dey use Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK 2.2.0 and Java 25 LTS.
> Di `MODERN` transport dey serve independent POST requests for `/mcp`.

Dis service dey provide basic calculator operations through Model Context Protocol (MCP) wey dey use Spring Boot with di WebFlux Streamable HTTP transport. Dem design am as simple example for beginners wey dey learn about MCP implementations.

## Wetin you go learn

Build local HTTP server and find or call its calculator tools.

For more information, check di [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) reference documentation.


## Use di service

Di service dey expose dese tools through di MCP protocol:

- `add(a, b)`: Add two numbers together
- `subtract(a, b)`: Subtract di second number from di first
- `multiply(a, b)`: Multiply two numbers
- `divide(a, b)`: Divide di first number by di second (wey dey check if e be zero)
- `power(base, exponent)`: Calculate di power of number
- `squareRoot(number)`: Calculate di square root (wey dey check if di number dey negative)
- `modulus(a, b)`: Calculate di remainder wen you divide
- `absolute(number)`: Calculate di absolute value
- `help()`: List di calculator operations wey dey available

## Wetin you need before you start

- Java 25 LTS (JDK), for example [Eclipse Temurin 25.0.5.1+2](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2). Di Maven wrapper wey dey inside go download Maven 3.9.16.
- [Node.js 26.14.0 LTS](https://nodejs.org/) for `npx`, to test di server
  with MCP Inspector.

Run di commands wey dey below from dis directory.

## Dependencies

Di project need dese main dependencies:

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

Dem choose di transport inside `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

Di server dey bind to `127.0.0.1`. Its SDK header validator dey allow only loopback
Host and Origin values. E no need session or initialization
handshake: each request carry its version and capabilities.
Dis local example no dey authenticate callers; no expose am publicly.

## Build di project

Build di project wit di Maven wrapper:

```bash
./mvnw clean verify
```

For Windows, use `.\mvnw.cmd clean verify`. Di tests start random local port,
use di official SDK client to find and call all nine tools, and check
wire-level result types, cache policy, version mismatch and Origin rejection.

## Run di server

### Use Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

Di server dey listen on `127.0.0.1:8080`. Make am dey run while you test am,
because Inspector dey connect to am through HTTP. Check am wit
`curl http://127.0.0.1:8080/health`; di response get `"status":"UP"`.

### Use MCP Inspector

MCP Inspector na useful tool for interacting wit MCP services. To use am wit dis calculator service:

1. **Install and run MCP Inspector** inside new terminal window:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Open di web UI** by clicking di URL wey di app show (normally http://localhost:6274)

3. **Set up di connection**:
   - Set di transport type to "Streamable HTTP"
   - Set di URL to your server MCP endpoint wey dey run:
     `http://127.0.0.1:8080/mcp`
   - Click "Connect"

4. **Use di tools**:
   - Click "List Tools" to see di calculator operations wey dey available
   - Choose tool and click "Run Tool" to carry out operation

Dis old Inspector 0.10.2 image show one tool call. E show di
deprecated HTTP+SSE transport, no be di current connection settings wey dey above.

![Earlier Inspector wey dey show divide inputs and successful result of 0.50.](../../../../../../translated_images/pcm/tool.40e180a7b0d0fe20.webp)

### Use MCP Inspector for CLI mode

As di server dey run, you fit test am from command line too:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --format json --method tools/call --tool-name add --tool-arg a=5 b=3
```

Di `add` result text na `5.00 + 3.00 = 8.00`. Other fields for di
Inspector output fit dey different.

Pass `--protocol-era modern` explicitly: Inspector targets wey you set ad hoc go otherwise
use older protocol era by default. Inspector dey normalize its CLI output; di
raw server response still get `resultType: "complete"`, wey di
automated wire tests dey check.

## How to fix problems

If di client no fit connect, check say di server dey run for port 8080.
If di pinned Inspector package no dey your npm registry, use di
[instructions to build from source](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
as CLI-only alternative.

## Check wetin you don understand

Why you need to keep di Java server running wen you dey use Inspector? Inspector dey connect to
di server HTTP endpoint wey already dey, e no dey start di server.

## Summary

Di local server dey expose calculator tools through Streamable HTTP.

## Wetin to do next

Continue with [your first client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->