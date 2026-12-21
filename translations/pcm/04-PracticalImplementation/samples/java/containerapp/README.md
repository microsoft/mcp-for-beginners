# Calculator wey dey check content safety

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2 plus
LangChain4j 1.24.1. MCP client dey choose `2026-07-28`, without
old-style fallback.

Dis na advanced optional branch for di
[practical implementation lesson](../../../README.md), wey go take about 60–120
minutes, no count setup, downloads, and cloud provisioning. You suppose dey
comfortable with Java, how to run HTTP MCP server, and environment variables.
Di offline tests no need Azure resources; di web exercise need Microsoft
Foundry model deployment, Azure Content Safety resource, and calculator
server wey dey run. Cloud services fit cost money.

You go follow prompt as e pass through screening, model, and calculator tool, and
identify which checks no dey replace authentication or authorization.
LangChain4j na Java library wey connect model to MCP client. An
endpoint na address wey application dey use to reach service. Model
deployment na model wey dem make available for service endpoint.

## System architecture

Dis project dey show web application wey dey use content safety checks before e pass user prompts go calculator service through Model Context Protocol (MCP).

![Sequence diagram wey dey show prompt screening, calculator calls, and response screening.](../../../../../../translated_images/pcm/plant.b079fed84e945b7c.webp)

Di diagram step wey talk "Display warning" no complete for unsafe response:
di safety analysis wey dem display still get di flagged response text inside.

### How e dey work

1. **User Input**: User dey enter calculation prompt for web interface
2. **Content Safety Screening (Input)**: Azure Content Safety API dey analyze di prompt
3. **Safety Decision (Input)**:
   - If di content dey safe (severity < 2 for all categories), e go continue go calculator
   - If dem flag di content say e fit cause harm, di process go stop and return warning
4. **Calculator Integration**: LangChain4j go process safe content, and e go communicate with MCP calculator server
5. **Content Safety Screening (Output)**: Azure Content Safety API dey analyze di bot response
6. **Safety Decision (Output)**:
   - If di bot response dey safe, dem go show am to user
   - If dem flag di bot response say e fit cause harm, di response field
     go show warning, but di safety analysis wey dem display still get di
     flagged response text
7. **Response**: Results (if e dey safe) dem go show am to user together with both safety analyses

## Use Model Context Protocol with calculator services

Dis project dey show how to use Model Context Protocol (MCP) to call calculator MCP services from LangChain4j. Di implementation dey use local MCP server wey dey run for port 8080 to provide calculator operations.

### Set up Azure Content Safety

Before you use di content safety features, you need create Azure Content Safety service resource:

1. Sign in to di [Azure Portal](https://portal.azure.com)
2. Click "Create a resource" and search for "Content Safety"
3. Select "Content Safety" and click "Create"
4. Enter unique name for your resource
5. Select your subscription and resource group (or create new one)
6. Choose region wey dem support (check [Region availability](https://azure.microsoft.com/en-us/global-infrastructure/services/?products=cognitive-services) for details)
7. Select pricing tier wey fit your needs
8. Click "Create" to deploy di resource
9. After deployment don finish, click "Go to resource"
10. For di left pane, under "Resource Management", select "Keys and Endpoint"
11. Copy any of di keys and di endpoint URL to use for di next step

### Configure environment variables

Set Microsoft Foundry model endpoint, API key, and your existing
deployment name for di terminal wey go start di app. Dis
example na for PowerShell; replace placeholders for your computer and no ever commit keys:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "<deployment-name>"
$env:CONTENT_SAFETY_ENDPOINT = "<content-safety-endpoint>"
$env:CONTENT_SAFETY_KEY = "<content-safety-key>"
```

For POSIX shell, use `export` instead:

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

Di application need valid credentials. If Content Safety settings no dey,
e go use placeholder values wey no fit authenticate; if model endpoint no dey,
startup go no work too. No paste secrets for prompts or
share terminal output wey get dem.

### Start di calculator MCP server

For another terminal, follow di
[Java calculator server instructions](../../../../03-GettingStarted/01-first-server/solution/java/README.md)
to build and run di server for localhost:8080. Make e keep running while you dey use
di app. Di client dey connect to `http://127.0.0.1:8080/mcp` through Streamable
HTTP.

## Project description

Dis project dey show how Model Context Protocol (MCP) dey integrate with LangChain4j to call calculator services. Di main features na:

- Use MCP to connect to calculator service for basic math operations
- Two-layer content safety check for both user prompts and bot responses
- Integration with Microsoft Foundry model wey dem don deploy through LangChain4j
- Use Streamable HTTP transport for MCP (LangChain4j `StreamableHttpMcpTransport`)
- Dem build am with Java 25 LTS, Spring Boot 4.1.2, and LangChain4j 1.24.1

## Build and test

```powershell
mvn clean verify
```

Run dis from `04-PracticalImplementation/samples/java/containerapp` and
expect Maven to show `BUILD SUCCESS`. If Maven or Java no show, check di
versions wey dem install and di terminal `PATH`; if dependency downloads fail, check
di registry connection and try again after you don find out wetin cause di error.

Di offline tests dey start local test server and check say MCP client fit
discover, list and call tools with di required version and HTTP headers.
Other tests dey replace model and Content Safety services with test doubles,
so dem fit check input and output screening without Azure. Di calculator
tool list no dey change; di client no subscribe to changes for di tool list.

Microsoft Entra ID na Microsoft identity and access management service.
Live Content Safety, Microsoft Foundry model calls, Entra ID and Azure
deployment need separate credentials and dem must check dem one by one.
Di web application dey bind to `127.0.0.1` by default; check authentication and
HTTP protections before you expose am outside your computer.

## Content Safety integration

Di project dey screen both user inputs and system responses:

1. **Input Screening**: Dem dey analyze all user prompts for harmful content categories like hate speech, violence, self-harm, and sexual content before dem process am.

2. **Output Screening**: Di system dey check generated responses through di
   same content safety filters. Di analysis dey show di text wey dem check,
   including flagged responses.

Screening dey reduce risk, but e no guarantee say dem go detect all harmful content.
Check di service categories and thresholds to see wetin fit your use case.

## Web client

Di application get user-friendly web interface wey allow users to interact with di Content Safety Calculator system:

### Web interface features

- Simple, easy-to-use form to enter calculation prompts
- Two-layer content safety validation (input and output)
- Real-time feedback about prompt and response safety
- Safety indicators with different colors to make dem easy to understand
- Clean, responsive design wey dey work for different devices
- Example safe prompts to guide users

### Use di web client

1. Start di application:
   ```sh
   mvn spring-boot:run
   ```

2. Open your browser and go to `http://localhost:8087`

3. Enter calculation prompt for di text area wey dem provide (for example, "Calculate the sum of 24.5 and 17.3")

4. Click "Submit" to process your request

5. View di results, wey go include:
   - Content safety analysis of your prompt
   - Di calculated result (if prompt dey safe)
   - Content safety analysis of di bot response
   - Any safety warnings if dem flag either di input or output

For di example above, successful response suppose show result of `41.8`
and both safety analyses. Di model fit use different wording. If startup fail,
check di environment variables and confirm say calculator dey listen for
port 8080. If screening or model calls fail, check di correct endpoint,
deployment, credentials, and service access; no publish credentials when
you dey share errors. Press Ctrl+C for each terminal to stop both local processes.
Delete any cloud resources wey you create only for dis exercise when you finish.

## Check and continue

**Check:** If input screening pass, e mean say di generated response dey safe
or say user get authorization to call tool? No. Di app dey screen di
response separately, and screening no dey give permission or guarantee
safety.

Di app dey screen prompt, call model and calculator for input wey dem accept,
and screen di response. Dis sample na local demonstration, e no be
production security boundary.
Go back to di [lesson exercise](../../../README.md#exercise) or continue go
[best practices.](../../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->