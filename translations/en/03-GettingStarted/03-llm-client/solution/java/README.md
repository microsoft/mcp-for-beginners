# Calculator LLM client

> [!NOTE]
> This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> It uses LangChain4j 1.24.1 and Spring Boot 4.1.2. The client explicitly selects
> `2026-07-28`, so it never silently falls back to a legacy handshake.
> Start the chapter 1 server with Spring AI 2.1.0's `MODERN` transport.

A Java application that demonstrates how to use LangChain4j to connect to an MCP (Model Context Protocol) calculator service through the MiniMax OpenAI-compatible API.
An LLM is a large language model. A tool definition tells the model which
operations are available and what arguments they accept.

## What you'll learn

Connect a model to a calculator server and inspect its responses.

## Prerequisites

- Java 25 LTS (Temurin 25.0.5.1+2)
- Maven 3.9.16 (or use the included Maven wrapper)
- A MiniMax API key
- The [calculator server](../../../01-first-server/solution/java/README.md)
  running at `http://127.0.0.1:8080/mcp`

Run commands from this directory. Provider requests may incur charges.
The example prompts and tool definitions are sent to MiniMax; use
non-sensitive examples if you change them.

For each model-suggested tool call, review the displayed name and arguments.
Enter `y` to approve it; any other answer, or running without an interactive
console, denies the call. Approval doesn't establish that a tool is safe.

## Get an API key

This application uses the MiniMax OpenAI-compatible API. Follow these steps to get your key and endpoint:

### 1. Choose an endpoint
1. Use `https://api.minimax.io/v1` for the global endpoint
2. Use `https://api.minimaxi.com/v1` for the China endpoint

### 2. Create an API key
1. Create a MiniMax API key from your MiniMax account
2. Keep the key somewhere secure

### 3. Set the environment variables

#### On Windows (Command Prompt):
```cmd
set OPENAI_API_KEY=your_minimax_api_key_here
set OPENAI_BASE_URL=https://api.minimax.io/v1
set MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

#### On Windows (PowerShell):
```powershell
$env:OPENAI_API_KEY="your_minimax_api_key_here"
$env:OPENAI_BASE_URL="https://api.minimax.io/v1"
$env:MINIMAX_MODEL_ID="MiniMax-M3.1-Flash"
```

#### On macOS/Linux:
```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

## Setup and installation

1. **Clone or navigate to the project directory**

2. **Install dependencies**:
   ```cmd
   mvnw clean install
   ```
   On macOS/Linux:
   ```bash
   ./mvnw clean install
   ```
   Or if you have Maven installed globally:
   ```cmd
   mvn clean install
   ```

3. **Set up the environment variables** (see "Getting the API Key" section above)

4. **Start the MCP Calculator Service**:
   Start the linked calculator server before the client. Its Streamable HTTP
   endpoint is `http://127.0.0.1:8080/mcp`.

## Run the application

On Windows:

```cmd
mvnw clean package
java -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

On macOS/Linux:

```bash
./mvnw clean package
java -jar target/calculator-llm-client-0.0.1-SNAPSHOT.jar
```

## What the application does

The application demonstrates three main interactions with the calculator service:

1. **Addition**: Calculates the sum of 24.5 and 17.3
2. **Square Root**: Calculates the square root of 144
3. **Help**: Shows available calculator functions

## Expected output

When running successfully, you should see output similar to:
The model's wording and tool choices can vary.

```text
The sum of 24.5 and 17.3 is 41.8.
The square root of 144 is 12.
The calculator service provides the following functions: add, subtract, multiply, divide, sqrt, power...
```

## Troubleshooting

### Common issues

1. **"OPENAI_API_KEY environment variable is not set"**
   - Set `OPENAI_API_KEY` in the same terminal where you run the application.
   - If you open a new terminal, set it again before running the application.

2. **Connection refused to `127.0.0.1:8080`**
   - Ensure the MCP calculator service is running on port 8080
   - Check if another service is using port 8080

3. **"Authentication failed"**
   - Verify your API key is valid
   - Check that `OPENAI_BASE_URL` matches the endpoint you intended to use

4. **Maven build errors**
   - Ensure you're using Java 25 LTS: `java -version`
   - Try cleaning the build: `mvnw clean`

### Debugging

To enable debug logging, add the following JVM argument when running:
```cmd
java -Dlogging.level.dev.langchain4j=DEBUG -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

Logs can contain request data; use non-sensitive examples and review them
before sharing.

## Configuration

The application is configured to:

- Use `MiniMax-M3.1-Flash` by default; set `MINIMAX_MODEL_ID=MiniMax-M3` for the
  other current model
- Preserve explicitly configured legacy or custom `MINIMAX_MODEL_ID` values;
  availability depends on your endpoint
- Connect to `OPENAI_BASE_URL` when it is set; otherwise use `https://api.minimaxi.com/v1` when `MINIMAX_REGION=cn_zh`, or `https://api.minimax.io/v1` by default
- Connect to the MCP service at `http://127.0.0.1:8080/mcp` (Streamable HTTP)
- Use a 60-second timeout for requests

## Dependencies

Key dependencies used in this project:
- **LangChain4j**: For AI integration and tool management
- **LangChain4j MCP**: For Model Context Protocol support
- **LangChain4j OpenAI official**: For MiniMax OpenAI-compatible API integration
- **Spring Boot**: For application framework and dependency injection

## Test without cloud credentials

Run `mvn clean verify` to execute the model-request tests against local mocks,
plus a current-protocol MCP fixture test that exercises the production client
factory. No MiniMax or Azure requests are made. Live model calls require your
own credentials and aren't proven by the offline suite.

## License

See the repository [license](../../../../../../LICENSE) for details.

## Check your understanding

Does the offline test prove your provider credentials work? No. Live calls
require your own credentials and an available deployment.

## Summary

The client connects a model to calculator tools exposed by the MCP server.

## What's next

Continue with [using a server in VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->