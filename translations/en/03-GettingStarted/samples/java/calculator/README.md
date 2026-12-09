# Basic calculator MCP service

> [!NOTE]
> This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Use Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0, MCP Java SDK 2.2.0 and LangChain4j 1.24.1.
> The `MODERN` transport serves independent POST requests at `/mcp`.

This service provides basic calculator operations through the Model Context Protocol (MCP) using Spring Boot with the WebFlux Streamable HTTP transport. It's designed as a simple example for beginners learning about MCP implementations.

For more information, see the [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) reference documentation.

## What you'll learn

Build a local calculator server, discover its tools, and distinguish an
offline protocol test from a model-backed client.

## Prerequisites

Review the [first-server lesson](../../../01-first-server/README.md) and
install Java 25. The included Maven wrapper downloads Maven when needed.
Inspector requires Node.js 26.14.0; the optional model client also needs a
Microsoft Foundry deployment and credentials.

## Overview

The service showcases:
- Support for the Streamable HTTP transport (`/mcp` endpoint)
- Automatic tool registration using Spring AI's `@Tool` annotation
- Basic calculator functions:
  - Addition, subtraction, multiplication, division
  - Power calculation and square root
  - Modulus (remainder) and absolute value
  - Help function for operation descriptions

## Use the service

The service exposes the following API endpoints through the MCP protocol:

- `add(a, b)`: Add two numbers together
- `subtract(a, b)`: Subtract the second number from the first
- `multiply(a, b)`: Multiply two numbers
- `divide(a, b)`: Divide the first number by the second (with zero check)
- `power(base, exponent)`: Calculate the power of a number
- `squareRoot(number)`: Calculate the square root (with negative number check)
- `modulus(a, b)`: Calculate the remainder when dividing
- `absolute(number)`: Calculate the absolute value
- `help()`: Get information about available operations

## Test client

A simple test client is included in the `com.microsoft.mcp.sample.client` package. The `SDKClient` class demonstrates the available operations of the calculator service.

## Use the LangChain4j client

The project includes a LangChain4j example client in
`com.microsoft.mcp.sample.client.LangChain4jClient` that demonstrates how to
integrate the calculator service with a Microsoft Foundry model.

### Prerequisites

1. Create a Microsoft Foundry resource and deploy an active model such as
   `gpt-5.1`.
2. Set the model endpoint, API key, and deployment name:

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   In PowerShell, use:

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. Check the
   [Microsoft Foundry model retirement schedule](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   before selecting a deployment.
4. Ensure the calculator server is running on `localhost:8080`.

### Run the LangChain4j client

This example demonstrates:
- Connecting to the calculator MCP server via the Streamable HTTP transport (`http://localhost:8080/mcp`)
- Using LangChain4j to create a chat bot that leverages calculator operations
- Integrating with a deployed Microsoft Foundry model

The client sends the following sample queries to demonstrate functionality:
1. Calculating the sum of two numbers
2. Finding the square root of a number
3. Getting help information about available calculator operations

With the server running, open a second terminal in this project directory and
run the client. The client is in the test sources, so it needs the test
classpath:

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

In PowerShell, use:

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

Check the console output to see how the model uses the calculator tools.
Responses depend on the deployed model. The client logs requests and
responses, so don't share logs that contain sensitive information.

### Microsoft Foundry model configuration

The LangChain4j client uses the Azure OpenAI v1-compatible endpoint exposed by
Microsoft Foundry:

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

`AZURE_OPENAI_DEPLOYMENT` must match the name assigned when the model was
deployed, which may differ from the underlying model name.

## Dependencies

The project requires the following key dependencies:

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

The server switches to the Streamable HTTP transport in `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## Build the project

Build the project using Maven:
```bash
./mvnw clean verify
```

On Windows, run `.\mvnw.cmd clean verify`. The tests start a random loopback
port and use MCP Java SDK 2.2.0 and LangChain4j 1.24.1 to discover and call
every calculator tool.
No cloud credentials are needed. Live Microsoft Foundry calls remain a
separate, credential-dependent step.

The server binds to `127.0.0.1` and validates Host and Origin headers against
loopback allowlists. Each request carries its own version and capabilities.

## Run the server

### Use Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### Use MCP Inspector

The MCP Inspector is a helpful tool for interacting with MCP services. To use it with this calculator service:

1. **Install and run MCP Inspector** in a new terminal window:
   ```bash
   npx @modelcontextprotocol/inspector@2.17.0
   ```

2. **Access the web UI** by clicking the URL displayed by the app (typically http://localhost:6274)

3. **Configure the connection**:
   - Set the transport type to "Streamable HTTP"
   - Set the URL to your running server's MCP endpoint: `http://127.0.0.1:8080/mcp`
   - Click "Connect"

4. **Use the tools**:
   - Click "List Tools" to see available calculator operations
   - Select a tool and click "Run Tool" to execute an operation

The following historical Inspector v0.10.2 screenshot illustrates a `divide`
result only. Its SSE transport and `/sse` URL are not the current setup above.

![Older Inspector showing divide 1 by 2 with a successful result of 0.50.](../../../../../../translated_images/en/tool.c75a0b2380efcf1a.webp)

For a deterministic current-protocol CLI check, pass the protocol era explicitly:

```powershell
npx @modelcontextprotocol/inspector@2.17.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

The tool returns `5.00 + 3.00 = 8.00`. Ad-hoc Inspector targets otherwise
default to the older protocol era.

### Use Docker

The project includes a Dockerfile for containerized deployment:

1. **Build the Docker image**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **Run the Docker container**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

This will:
- Build a multi-stage Docker image with Maven 3.9.16 and Eclipse Temurin 25
- Create an optimized container image
- Expose the service on port 8080
- Start the MCP calculator service inside the container

You can access the service at `http://localhost:8080` once the container is running.
`SERVER_ADDRESS` permits container port forwarding; the published host port
remains loopback-only. Review the allowlists and authorization before any
nonlocal deployment. Container execution is separate from the Maven tests.

## Troubleshooting

### Common model connection issues

1. **Authentication errors**: Confirm `AZURE_OPENAI_API_KEY` belongs to the
   resource identified by `AZURE_OPENAI_ENDPOINT`.
2. **Deployment not found**: Confirm `AZURE_OPENAI_DEPLOYMENT` exactly matches
   the deployment name in Microsoft Foundry.
3. **Rate limiting**: Review the deployment quota and retry after the interval
   returned by the service.
4. **Calculator connection refused**: Confirm the server is running on port
   8080. The LangChain4j client uses `localhost`, while the server listens on
   IPv4 loopback (`127.0.0.1`). If `localhost` resolves to IPv6 on your
   machine, configure Java to prefer IPv4 before starting the Maven client:

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   In a POSIX shell, use
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` instead.

For more help, see the
[LangChain4j documentation](https://github.com/langchain4j/langchain4j) and
[Microsoft Foundry documentation](https://learn.microsoft.com/azure/ai-foundry/).

## Check your understanding

Does a passing local test require a live model deployment? No. The Maven tests
use local fixtures; live model calls need separate credentials and a deployment.

## Summary

The calculator exposes arithmetic tools over local Streamable HTTP. Offline
tests exercise the MCP service separately from the optional model client.

## What's next

Continue with [your first client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->