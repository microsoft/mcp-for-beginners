# Simple calculator MCP service

> [!NOTE]
> Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Use Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0, MCP Java SDK 2.2.0 and LangChain4j 1.24.1.
> The `MODERN` transport dey serve separate POST requests for `/mcp`.

Dis service dey provide basic calculator operations through the Model Context Protocol (MCP) using Spring Boot with the WebFlux Streamable HTTP transport. Dem design am as simple example for beginners wey dey learn about MCP implementations.

For more information, see the [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) reference documentation.

## Wetin you go learn

Build local calculator server, discover the tools wey e get, and know the difference between
protocol test wey no dey online and client wey model dey back.

## Wetin you need before you start

Review the [first-server lesson](../../../01-first-server/README.md) and
install Java 25. The Maven wrapper wey dey inside go download Maven when e need am.
Inspector need Node.js 26.14.0; the optional model client too need
Microsoft Foundry deployment and credentials.

## Overview

The service dey show:
- Support for the Streamable HTTP transport (`/mcp` endpoint)
- Automatic tool registration wey dey use Spring AI `@Tool` annotation
- Basic calculator functions:
  - Addition, subtraction, multiplication, division
  - Power calculation and square root
  - Modulus (remainder) and absolute value
  - Help function for descriptions of operations

## Use the service

The service dey expose these API endpoints through the MCP protocol:

- `add(a, b)`: Add two numbers together
- `subtract(a, b)`: Subtract the second number from the first one
- `multiply(a, b)`: Multiply two numbers
- `divide(a, b)`: Divide the first number by the second one (with zero check)
- `power(base, exponent)`: Calculate the power of a number
- `squareRoot(number)`: Calculate the square root (with check for negative number)
- `modulus(a, b)`: Calculate the remainder when you divide
- `absolute(number)`: Calculate the absolute value
- `help()`: Get information about operations wey dey available

## Test client

Simple test client dey inside the `com.microsoft.mcp.sample.client` package. The `SDKClient` class dey show the operations wey the calculator service fit do.

## Use the LangChain4j client

The project get example client wey use LangChain4j inside
`com.microsoft.mcp.sample.client.LangChain4jClient` wey dey show how to
connect the calculator service with Microsoft Foundry model.

### Wetin you need before you start

1. Create Microsoft Foundry resource and deploy active model, like
   `gpt-5.1`.
2. Set the model endpoint, API key, and deployment name:

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   For PowerShell, use:

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. Check the
   [Microsoft Foundry model retirement schedule](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   before you choose deployment.
4. Make sure say the calculator server dey run for `localhost:8080`.

### Run the LangChain4j client

Dis example dey show how to:
- Connect to the calculator MCP server through the Streamable HTTP transport (`http://localhost:8080/mcp`)
- Use LangChain4j to create chat bot wey dey use calculator operations
- Connect am with deployed Microsoft Foundry model

The client dey send these sample questions to show how e dey work:
1. Calculate the sum of two numbers
2. Find the square root of number
3. Get help information about calculator operations wey dey available

As the server dey run, open another terminal for this project directory and
run the client. The client dey inside the test sources, so e need the test
classpath:

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

For PowerShell, use:

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

Check the console output to see how the model dey use the calculator tools.
The responses depend on the model wey dem deploy. The client dey log requests and
responses, so no share logs wey get sensitive information.

### Microsoft Foundry model configuration

The LangChain4j client dey use the Azure OpenAI v1-compatible endpoint wey
Microsoft Foundry dey expose:

```java
String endpoint = System.getenv("AZURE_OPENAI_ENDPOINT");
ChatModel model = OpenAiOfficialChatModel.builder()
   .baseUrl(endpoint.replaceAll("/+$", "") + "/openai/v1/")
   .apiKey(System.getenv("AZURE_OPENAI_API_KEY"))
   .isMicrosoftFoundry(true)
   .modelName(System.getenv().getOrDefault("AZURE_OPENAI_DEPLOYMENT", "gpt-5.1"))
    .timeout(Duration.ofSeconds(60))
    .build();
```

`AZURE_OPENAI_DEPLOYMENT` must match the name wey dem assign when dem
deploy am, and e fit different from the real model name.

## Dependencies

The project need these important dependencies:

```xml
<!-- Pinned BOMs manage the Spring AI and LangChain4j module versions -->
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-bom</artifactId>
            <version>2.1.0</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
        <dependency>
            <groupId>dev.langchain4j</groupId>
            <artifactId>langchain4j-bom</artifactId>
            <version>${langchain4j.version}</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<!-- For MCP Server -->
<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
</dependency>

<!-- For LangChain4j integration (version managed by the BOM) -->
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-mcp</artifactId>
</dependency>

<!-- For Microsoft Foundry's OpenAI-compatible endpoint -->
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-open-ai-official</artifactId>
</dependency>
```

The server dey switch to the Streamable HTTP transport inside `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## Build the project

Build the project with Maven:
```bash
./mvnw clean verify
```

For Windows, run `.\mvnw.cmd clean verify`. The tests dey start random loopback
port and dey use MCP Java SDK 2.2.0 and LangChain4j 1.24.1 to discover and call
every calculator tool.
No cloud credentials dey needed. Live Microsoft Foundry calls still dey
separate step wey need credentials.

The server dey bind to `127.0.0.1` and dey check Host and Origin headers against
loopback allowlists. Each request dey carry its own version and capabilities.

## Run the server

### Use Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### Use MCP Inspector

MCP Inspector na useful tool for interacting with MCP services. To use am with dis calculator service:

1. **Install and run MCP Inspector** for new terminal window:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Open the web UI** by clicking the URL wey the app show (usually http://localhost:6274)

3. **Set up the connection**:
   - Set the transport type to "Streamable HTTP"
   - Set the URL to your server MCP endpoint wey dey run: `http://127.0.0.1:8080/mcp`
   - Click "Connect"

4. **Use the tools**:
   - Click "List Tools" to see calculator operations wey dey available
   - Select tool and click "Run Tool" to carry out operation

The historical Inspector v0.10.2 screenshot wey dey below show `divide`
only result. The SSE transport and `/sse` URL no be the current setup wey dey above.

![Old Inspector wey dey show divide 1 by 2 with successful result of 0.50.](../../../../../../translated_images/pcm/tool.c75a0b2380efcf1a.webp)

For current-protocol CLI check wey go always give same result, pass the protocol era clearly:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

The tool dey return `5.00 + 3.00 = 8.00`. If you no set am yourself, Inspector targets dey
default to the older protocol era.

### Use Docker

The project get Dockerfile for deployment inside container:

1. **Build the Docker image**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **Run the Docker container**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

Dis one go:
- Build multi-stage Docker image with Maven 3.9.16 and Eclipse Temurin 25
- Create optimized container image
- Expose the service for port 8080
- Start the MCP calculator service inside the container

You fit access the service for `http://localhost:8080` once the container don start.
`SERVER_ADDRESS` dey allow container port forwarding; the host port wey dem publish
go remain loopback-only. Check the allowlists and authorization before any
deployment wey no be local. Running am inside container no be part of the Maven tests.

## Troubleshooting

### Common problems with model connection

1. **Authentication errors**: Confirm say `AZURE_OPENAI_API_KEY` belong to the
   resource wey `AZURE_OPENAI_ENDPOINT`.
2. **Deployment no dey found**: Confirm say `AZURE_OPENAI_DEPLOYMENT` match exactly
   the deployment name for Microsoft Foundry.
3. **Rate limiting**: Check the deployment quota and try again after the time interval
   wey the service return.
4. **Calculator connection refused**: Confirm say the server dey run for port
   8080. The LangChain4j client dey use `localhost`, while the server dey listen for
   IPv4 loopback (`127.0.0.1`). If `localhost` dey resolve to IPv6 for your
   machine, set Java to prefer IPv4 before you start the Maven client:

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   For POSIX shell, use
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` instead.

For more help, see the
[LangChain4j documentation](https://github.com/langchain4j/langchain4j) and
[Microsoft Foundry documentation](https://learn.microsoft.com/azure/ai-foundry/).

## Check wetin you don understand

Test wey pass for local machine need live model deployment? No. The Maven tests
dey use local fixtures; live model calls need separate credentials and deployment.

## Summary

The calculator dey provide arithmetic tools through local Streamable HTTP. Offline
tests dey test the MCP service separately from the optional model client.

## Wetin to do next

Continue with [your first client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->