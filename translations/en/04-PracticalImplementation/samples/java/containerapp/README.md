# Content safety calculator

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2 and
LangChain4j 1.24.1. The MCP client explicitly selects `2026-07-28`, without
legacy fallback.

This is an advanced optional branch of the
[practical implementation lesson](../../../README.md), estimated at 60–120
minutes excluding setup, downloads, and cloud provisioning. You should be
comfortable with Java, running an HTTP MCP server, and environment variables.
The offline tests need no Azure resources; the web exercise needs a Microsoft
Foundry model deployment, an Azure Content Safety resource, and a running
calculator server. Cloud services may incur charges.

You'll trace a prompt through screening, a model, and a calculator tool, and
identify which checks don't replace authentication or authorization.
LangChain4j is a Java library that connects the model to the MCP client. An
endpoint is the address the application uses to reach a service. A model
deployment is a model made available at a service endpoint.

## System architecture

This project demonstrates a web application that uses content safety checking before passing user prompts to a calculator service via Model Context Protocol (MCP).

![Sequence diagram showing prompt screening, calculator calls, and response screening.](../../../../../../translated_images/en/plant.b079fed84e945b7c.webp)

The diagram's "Display warning" step is incomplete for an unsafe response:
the displayed safety analysis also includes the flagged response text.

### How it works

1. **User Input**: The user enters a calculation prompt in the web interface
2. **Content Safety Screening (Input)**: The prompt is analyzed by Azure Content Safety API
3. **Safety Decision (Input)**:
   - If the content is safe (severity < 2 in all categories), it proceeds to the calculator
   - If the content is flagged as potentially harmful, the process stops and returns a warning
4. **Calculator Integration**: Safe content is processed by LangChain4j, which communicates with the MCP calculator server
5. **Content Safety Screening (Output)**: The bot's response is analyzed by Azure Content Safety API
6. **Safety Decision (Output)**:
   - If the bot response is safe, it's shown to the user
   - If the bot response is flagged as potentially harmful, the response field
     shows a warning, but the displayed safety analysis still includes the
     flagged response text
7. **Response**: Results (if safe) are displayed to the user along with both safety analyses

## Use Model Context Protocol with calculator services

This project demonstrates how to use Model Context Protocol (MCP) to call calculator MCP services from LangChain4j. The implementation uses a local MCP server running on port 8080 to provide calculator operations.

### Set up Azure Content Safety

Before using the content safety features, you need to create an Azure Content Safety service resource:

1. Sign in to the [Azure Portal](https://portal.azure.com)
2. Click "Create a resource" and search for "Content Safety"
3. Select "Content Safety" and click "Create"
4. Enter a unique name for your resource
5. Select your subscription and resource group (or create a new one)
6. Choose a supported region (check [Region availability](https://azure.microsoft.com/en-us/global-infrastructure/services/?products=cognitive-services) for details)
7. Select an appropriate pricing tier
8. Click "Create" to deploy the resource
9. Once deployment is complete, click "Go to resource"
10. In the left pane, under "Resource Management", select "Keys and Endpoint"
11. Copy either of the keys and the endpoint URL for use in the next step

### Configure environment variables

Set the Microsoft Foundry model endpoint, API key, and your existing
deployment name in the terminal that will start the app. The following
example is for PowerShell; replace placeholders locally and never commit keys:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "<deployment-name>"
$env:CONTENT_SAFETY_ENDPOINT = "<content-safety-endpoint>"
$env:CONTENT_SAFETY_KEY = "<content-safety-key>"
```

In a POSIX shell, use `export` instead:

```sh
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="<deployment-name>"
```

For content safety features, set:
```sh
export CONTENT_SAFETY_ENDPOINT="<your_content_safety_endpoint>"
export CONTENT_SAFETY_KEY="<your_content_safety_key>"
```

The application needs valid credentials. Missing Content Safety settings
cause placeholder values to be used, which don't authenticate; a missing
model endpoint also prevents startup. Don't paste secrets into prompts or
share terminal output containing them.

### Start the calculator MCP server

In a separate terminal, follow the
[Java calculator server instructions](../../../../03-GettingStarted/01-first-server/solution/java/README.md)
to build and run the server on localhost:8080. Keep it running while using
the app. The client connects to `http://127.0.0.1:8080/mcp` over Streamable
HTTP.

## Project description

This project demonstrates the integration of Model Context Protocol (MCP) with LangChain4j to call calculator services. Key features include:

- Using MCP to connect to a calculator service for basic math operations
- Dual-layer content safety checking on both user prompts and bot responses
- Integration with a deployed Microsoft Foundry model via LangChain4j
- Using the Streamable HTTP transport for MCP (LangChain4j `StreamableHttpMcpTransport`)
- Built with Java 25 LTS, Spring Boot 4.1.2, and LangChain4j 1.24.1

## Build and test

```powershell
mvn clean verify
```

Run this from `04-PracticalImplementation/samples/java/containerapp` and
expect Maven's `BUILD SUCCESS`. If Maven or Java isn't found, check the
installed versions and terminal `PATH`; if dependency downloads fail, check
the registry connection and retry after diagnosing the error.

The offline tests start a local test server and check that the MCP client can
discover, list and call tools using the required version and HTTP headers.
Other tests replace the model and Content Safety services with test doubles,
so they can check input and output screening without Azure. The calculator
tool list is fixed; the client doesn't subscribe to tool-list changes.

Microsoft Entra ID is Microsoft's identity and access management service.
Live Content Safety, Microsoft Foundry model calls, Entra ID and Azure
deployment require separate credentials and must be checked separately.
The web application binds to `127.0.0.1` by default; review authentication and
HTTP protections before exposing it beyond your machine.

## Content Safety integration

The project screens both user inputs and system responses:

1. **Input Screening**: All user prompts are analyzed for harmful content categories such as hate speech, violence, self-harm, and sexual content before processing.

2. **Output Screening**: The system checks generated responses through the
   same content safety filters. The analysis displays the checked text,
   including flagged responses.

Screening reduces risk but doesn't guarantee that all harmful content is
detected. Review the service's categories and thresholds for your use case.

## Web client

The application includes a user-friendly web interface that allows users to interact with the Content Safety Calculator system:

### Web interface features

- Simple, intuitive form for entering calculation prompts
- Dual-layer content safety validation (input and output)
- Real-time feedback on prompt and response safety
- Color-coded safety indicators for easy interpretation
- Clean, responsive design that works on various devices
- Example safe prompts to guide users

### Use the web client

1. Start the application:
   ```sh
   mvn spring-boot:run
   ```

2. Open your browser and navigate to `http://localhost:8087`

3. Enter a calculation prompt in the provided text area (e.g., "Calculate the sum of 24.5 and 17.3")

4. Click "Submit" to process your request

5. View the results, which will include:
   - Content safety analysis of your prompt
   - The calculated result (if prompt was safe)
   - Content safety analysis of the bot's response
   - Any safety warnings if either the input or output was flagged

For the example above, a successful response should show a result of `41.8`
and both safety analyses. The model's wording may vary. If startup fails,
check the environment variables and confirm the calculator is listening on
port 8080. If screening or model calls fail, check the relevant endpoint,
deployment, credentials, and service access; don't publish credentials when
sharing errors. Press Ctrl+C in each terminal to stop both local processes.
Delete any cloud resources created only for this exercise when finished.

## Check and continue

**Check:** Does passing input screening mean the generated response is safe
or that the user is authorized to call a tool? No. The app screens the
response separately, and screening doesn't grant permission or guarantee
safety.

The app screens the prompt, calls the model and calculator for accepted input,
and screens the response. The sample is a local demonstration, not a
production security boundary.
Return to the [lesson exercise](../../../README.md#exercise) or continue to
[best practices](../../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->