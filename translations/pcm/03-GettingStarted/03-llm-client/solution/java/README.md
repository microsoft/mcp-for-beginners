# Calculator LLM client

> [!NOTE]
> Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> E dey use LangChain4j 1.24.1 and Spring Boot 4.1.2. Di client dey choose explicitly
> `2026-07-28`, so e no go ever silently fall back to an old handshake.
> Start di chapter 1 server wey dey use Spring AI 2.1.0 `MODERN` transport.

Java application wey dey show how to use LangChain4j connect to an MCP (Model Context Protocol) calculator service through di MiniMax OpenAI-compatible API.
LLM na large language model. Tool definition dey tell di model which
operations dey available and wetin be di arguments wey dem accept.

## Wetin you go learn

Connect model to calculator server and check di responses wey e give.

## Wetin you need before you start

- Java 25 LTS (Temurin 25.0.5.1+2)
- Maven 3.9.16 (or use di Maven wrapper wey dey inside)
- MiniMax API key
- Di [calculator server](../../../01-first-server/solution/java/README.md)
  wey dey run for `http://127.0.0.1:8080/mcp`

Run commands from dis directory. Provider requests fit cost money.
Dem dey send di example prompts and tool definitions go MiniMax; use
examples wey no sensitive if you change dem.

For each tool call wey di model suggest, check di name and arguments wey dem show.
Enter `y` to approve am; any other answer, or if you run am without interactive
console, e go deny di call. Approval no mean say tool safe.

## Get API key

Dis application dey use di MiniMax OpenAI-compatible API. Follow dese steps to get your key and endpoint:

### 1. Choose endpoint
1. Use `https://api.minimax.io/v1` for di global endpoint
2. Use `https://api.minimaxi.com/v1` for di China endpoint

### 2. Create API key
1. Create MiniMax API key from your MiniMax account
2. Keep di key for somewhere wey secure

### 3. Set di environment variables

#### For Windows (Command Prompt):
```cmd
set OPENAI_API_KEY=your_minimax_api_key_here
set OPENAI_BASE_URL=https://api.minimax.io/v1
set MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

#### For Windows (PowerShell):
```powershell
$env:OPENAI_API_KEY="your_minimax_api_key_here"
$env:OPENAI_BASE_URL="https://api.minimax.io/v1"
$env:MINIMAX_MODEL_ID="MiniMax-M3.1-Flash"
```

#### For macOS/Linux:
```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

## Setup and installation

1. **Clone or go to di project directory**

2. **Install dependencies**:
   ```cmd
   mvnw clean install
   ```
   For macOS/Linux:
   ```bash
   ./mvnw clean install
   ```
   Or if Maven don dey installed globally:
   ```cmd
   mvn clean install
   ```

3. **Set up di environment variables** (check di “Getting the API Key” section wey dey above)

4. **Start di MCP Calculator Service**:
   Start di linked calculator server before di client. E get Streamable HTTP
   endpoint na `http://127.0.0.1:8080/mcp`.

## Run di application

For Windows:

```cmd
mvnw clean package
java -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

For macOS/Linux:

```bash
./mvnw clean package
java -jar target/calculator-llm-client-0.0.1-SNAPSHOT.jar
```

## Wetin di application dey do

Di application dey show three main interactions with di calculator service:

1. **Addition**: E calculate di sum of 24.5 and 17.3
2. **Square Root**: E calculate di square root of 144
3. **Help**: E show di calculator functions wey dey available

## Wetin you suppose see

If e run well, you suppose see output wey resemble dis:
Di model fit use different wording and choose different tools.

```text
The sum of 24.5 and 17.3 is 41.8.
The square root of 144 is 12.
The calculator service provides the following functions: add, subtract, multiply, divide, sqrt, power...
```

## How to fix problems

### Common problems

1. **"OPENAI_API_KEY environment variable no dey set"**
   - Set `OPENAI_API_KEY` for di same terminal wey you use run di application.
   - If you open new terminal, set am again before you run di application.

2. **Connection refused to `127.0.0.1:8080`**
   - Make sure say di MCP calculator service dey run for port 8080
   - Check whether another service dey use port 8080

3. **"Authentication fail"**
   - Check say your API key valid
   - Check say `OPENAI_BASE_URL` match di endpoint wey you plan to use

4. **Maven build errors**
   - Make sure say you dey use Java 25 LTS: `java -version`
   - Try clean di build: `mvnw clean`

### Debugging

To turn on debug logging, add dis JVM argument when you dey run am:
```cmd
java -Dlogging.level.dev.langchain4j=DEBUG -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

Logs fit contain request data; use examples wey no sensitive and check dem
before you share dem.

## Configuration

Dem configure di application to:

- Use `MiniMax-M3.1-Flash` by default; set `MINIMAX_MODEL_ID=MiniMax-M3` for di
  other current model
- Keep legacy or custom `MINIMAX_MODEL_ID` values wey dem configure explicitly;
  availability depend on your endpoint
- Connect to `OPENAI_BASE_URL` when e don set; otherwise use `https://api.minimaxi.com/v1` when `MINIMAX_REGION=cn_zh`, or `https://api.minimax.io/v1` by default
- Connect to di MCP service for `http://127.0.0.1:8080/mcp` (Streamable HTTP)
- Use 60-second timeout for requests

## Dependencies

Main dependencies wey dis project dey use:
- **LangChain4j**: For AI integration and tool management
- **LangChain4j MCP**: For Model Context Protocol support
- **LangChain4j OpenAI official**: For integration with MiniMax OpenAI-compatible API
- **Spring Boot**: For application framework and dependency injection

## Test without cloud credentials

Run `mvn clean verify` to run di model-request tests against local mocks,
plus one current-protocol MCP fixture test wey dey test di production client
factory. E no dey make any MiniMax or Azure requests. Live model calls need your
own credentials, and di offline test suite no dey prove say dem work.

## License

See di repository [license](../../../../../../LICENSE) for more details.

## Check wetin you don understand

Di offline test prove say your provider credentials dey work? No. Live calls
need your own credentials and deployment wey dey available.

## Summary

Di client dey connect model to calculator tools wey di MCP server dey provide.

## Wetin you go do next

Continue with [using server for VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->