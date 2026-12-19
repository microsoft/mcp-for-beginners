# Paglikha ng client gamit ang LLM

Tinutukoy ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Antas:** Baguhan. **Tinatayang tagal:** 45–90 minuto, hindi kasama ang pagse-set up
at paglalaan ng serbisyo. **Kinakailangan muna:** [Gumawa ng client](../02-client/README.md).
Nangangailangan ang ilang halimbawa ng panlabas na serbisyo ng modelo at mga kredensyal.

**Pagkakasunod-sunod:** [Nakaraan: Gumawa ng client](../02-client/README.md) |
[Susunod: VS Code](../04-vscode/README.md).

> [!NOTE]
> Kumokonekta ang mga halimbawa sa Java sa pamamagitan ng Streamable HTTP sa
> `http://127.0.0.1:8080/mcp`. Nakikipagnegosasyon ang Java calculator server sa MCP
> `2026-07-28` sa pamamagitan ng makabagong pagtuklas, nang walang legacy fallback.

Sa ngayon, nakagawa ka na ng server at client na direktang tumatawag dito. Sa araling
ito, magdaragdag ka ng malaking modelo ng wika (LLM) sa client. Maaari nitong
unawain ang kahilingan sa natural na wika at magmungkahi ng MCP tool; pagkatapos ay
ipinapadala ng client ang pagtawag sa tool na iyon sa server. Suriin ang mga pagtawag sa tool bago pahintulutan ang
mga operasyong may side effect. Nangangailangan ng pag-apruba ang mga solusyon sa Python, TypeScript, .NET, Java at Rust.
Gumamit lamang ng mga mapagkakatiwalaang tool na hindi nakapipinsala para sa pagsasanay.
Hindi kasama sa lahat ng bahaging panturo sa ibaba ang mga pagsusuring ito para sa pag-apruba; gamitin ang
mga kumpletong solusyong naka-link sa halip na kumopya ng bahaging walang proteksiyon.
Ipinapadala sa provider ng modelo ang mga prompt, depinisyon ng tool at, sa ilang halimbawa, ang mga resulta ng tool.
Huwag gumamit ng sensitibong datos, at suriin ang mga tuntunin at gastos nito.

## Pangkalahatang-ideya

Alamin kung paano iniaalok ng client ang mga tool ng server sa isang modelo at pinangangasiwaan ang iminungkahing
pagtawag sa tool.

## Mga Layunin sa Pag-aaral

Sa pagtatapos ng araling ito, magagawa mong:

- Gumawa ng client gamit ang LLM.
- Maayos na makipag-ugnayan sa isang MCP server gamit ang LLM.
- Magbigay ng mas magandang karanasan sa end user sa panig ng client.

## Pamamaraan

Ganito makikipag-ugnayan ang client sa server:

1. Kumonekta sa server at ilista ang mga tool nito at mga input schema ng mga ito.
1. Ipadala sa modelo ang kahilingan ng user at mga depinisyon ng tool.
1. Kung magmungkahi ang modelo ng pagtawag sa tool, ipadala ang pagtawag na iyon sa server.
1. Suriin ang resultang ibinalik ng server.

## Pagsasanay: Paglikha ng client gamit ang LLM

Sa pagsasanay na ito, matututuhan nating magdagdag ng LLM sa ating client.
Pumili ng isang wika at sundin ang naka-link na gabay sa solusyon nito para sa mga dependency,
command, inaasahang gawi at pag-troubleshoot. Ipinapakita ng mga snippet
ang bawat hakbang; hindi lahat ng mga ito ay mga programang mag-isang mapapatakbo.

### I-configure ang provider ng modelo mo

Gumagamit ng Microsoft Foundry ang mga halimbawa sa TypeScript, .NET at Rust. Ang
[halimbawa sa Python](./solution/python/README.md) ay gumagamit ng provider na katugma ng OpenAI,
at gumagamit naman ng MiniMax ang halimbawa sa Java sa ibaba. I-configure lamang ang
provider na kailangan para sa wikang pinili mo.

Para sa TypeScript, .NET o Rust, gumawa ng resource sa Microsoft Foundry,
mag-deploy ng aktibong modelo gaya ng `gpt-5.1`, at itakda ang mga environment variable na ito:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

Gamitin ang pangalan ng deployment sa mga API call. Maaaring iba ito sa pangalan ng
modelo. Suriin ang
[iskedyul ng pagreretiro ng modelo sa Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
bago pumili ng modelo.

Itinigil na ang GitHub Models noong Hulyo 30, 2026.

### -1- Kumonekta sa server

Gawin muna natin ang ating client:

#### TypeScript

Gamitin ang [solusyon sa TypeScript na puwedeng patakbuhin](solution/typescript/README.md) kasama ang Node.js 26.14.0. Ginagamit nito ang `@modelcontextprotocol/client@2.4.0` at itinatakda ang makabagong pagtuklas:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

Gamitin ang [gabay sa solusyon para sa Python](./solution/python/README.md) upang i-install ang
mga dependency, i-configure ang provider at patakbuhin ang kumpletong client.

```python
from mcp.types import DiscoverResult
import asyncio
from pathlib import Path
import sys
from mcp import Client, StdioServerParameters

async def main() -> None:
    parameters = StdioServerParameters(
        command=sys.executable, args=[str(Path(__file__).with_name("server.py"))],
    )
    async with Client(parameters, mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        print(discovery.supported_versions)

if __name__ == "__main__":
    asyncio.run(main())
```

Sa naunang code, ginawa natin ang mga sumusunod:

- In-import ang mga library na kailangan para sa MCP
- Gumawa ng client

#### .NET

Gamitin ang [gabay sa solusyon para sa .NET](./solution/dotnet/README.md) upang buuin ang
server at client bago patakbuhin ang halimbawa.

```csharp
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;
using OpenAI;
using OpenAI.Chat;
using System.ClientModel;
using System.Text.Json;

var endpoint = Environment.GetEnvironmentVariable("AZURE_OPENAI_ENDPOINT");
var apiKey = Environment.GetEnvironmentVariable("AZURE_OPENAI_API_KEY");
var deployment = Environment.GetEnvironmentVariable("AZURE_OPENAI_DEPLOYMENT") ?? "gpt-5.1";
if (string.IsNullOrWhiteSpace(endpoint) || string.IsNullOrWhiteSpace(apiKey))
{
    Console.WriteLine("Please set AZURE_OPENAI_ENDPOINT and AZURE_OPENAI_API_KEY.");
    return;
}

var client = new ChatClient(
    model: deployment,
    credential: new ApiKeyCredential(apiKey),
    options: new OpenAIClientOptions
    {
        Endpoint = new Uri($"{endpoint.TrimEnd('/')}/openai/v1/")
    });

var clientTransport = new StdioClientTransport(new()
{
    Name = "Demo Server",
    Command = Environment.GetEnvironmentVariable("DOTNET_HOST_PATH") ?? "dotnet",
    Arguments = [Path.GetFullPath(Path.Combine(AppContext.BaseDirectory,
        "../../../../../../02-client/solution/server/bin/Debug/net10.0/server.dll"))],
    InheritEnvironmentVariables = false,
    EnvironmentVariables = new Dictionary<string, string?>
    {
        ["DOTNET_ROOT"] = Environment.GetEnvironmentVariable("DOTNET_ROOT")
    },
});

await using var mcpClient = await McpClient.CreateAsync(clientTransport,
    new McpClientOptions { ProtocolVersion = "2026-07-28" });
```

#### Java

Simulan ang calculator server gaya ng inilalarawan sa
[gabay sa solusyon para sa Java](./solution/java/README.md).

Una, kakailanganin mong idagdag ang mga dependency ng LangChain4j sa iyong `pom.xml` file. Idagdag ang mga dependency na ito para paganahin ang integrasyon ng MCP at ang MiniMax API na katugma ng OpenAI:

```xml
<properties>
    <java.version>25</java.version>
    <langchain4j.version>1.24.1</langchain4j.version>
</properties>

<!-- The LangChain4j BOM pins every LangChain4j module to the matching release -->
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>dev.langchain4j</groupId>
            <artifactId>langchain4j-bom</artifactId>
            <version>${langchain4j.version}</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<dependencies>
    <!-- LangChain4j MCP Integration (the BOM selects the matching version) -->
    <dependency>
        <groupId>dev.langchain4j</groupId>
        <artifactId>langchain4j-mcp</artifactId>
    </dependency>

    <!-- OpenAI Official API Client (the BOM selects the matching version) -->
    <dependency>
        <groupId>dev.langchain4j</groupId>
        <artifactId>langchain4j-open-ai-official</artifactId>
    </dependency>

    <!-- Spring Boot Starter (optional, for production apps) -->
    <dependency>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-actuator</artifactId>
    </dependency>
</dependencies>
```

Itakda ang API key mo sa MiniMax at, kung nais, ang endpoint at modelo.
Ang default na modelo ay `MiniMax-M3.1-Flash`; gamitin ang `MiniMax-M3` para sa isa pang
kasalukuyang modelo. Ipinapasa nang hindi binabago ang mga tahasang legacy o custom na `MINIMAX_MODEL_ID` value; nakadepende ang availability sa iyong endpoint. Kung hindi
nakatakda ang `OPENAI_BASE_URL`
, sinusuportahan ng `MINIMAX_REGION` ang `global_en` at `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

Upang piliin ang endpoint ayon sa rehiyon sa halip, huwag isama ang `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

Pagkatapos, gawin ang Java client class mo:

```java
import dev.langchain4j.mcp.McpToolProvider;
import dev.langchain4j.mcp.client.DefaultMcpClient;
import dev.langchain4j.mcp.client.McpClient;
import dev.langchain4j.mcp.client.transport.McpTransport;
import dev.langchain4j.mcp.client.transport.http.StreamableHttpMcpTransport;
import dev.langchain4j.model.chat.ChatModel;
import dev.langchain4j.model.openaiofficial.OpenAiOfficialChatModel;
import dev.langchain4j.service.AiServices;
import dev.langchain4j.service.tool.ToolProvider;

import java.time.Duration;
import java.util.List;
import java.util.Map;
import java.util.TreeSet;

public class LangChain4jClient {

    private static final String DEFAULT_BASE_URL = "https://api.minimax.io/v1";
    private static final String DEFAULT_MODEL_ID = "MiniMax-M3.1-Flash";
    private static final Map<String, String> REGIONAL_BASE_URLS = Map.of(
            "global_en", "https://api.minimax.io/v1",
            "cn_zh", "https://api.minimaxi.com/v1");

    public static void main(String[] args) throws Exception {
        ChatModel model = OpenAiOfficialChatModel.builder()
                .baseUrl(resolveBaseUrl())
                .apiKey(requireEnv("OPENAI_API_KEY"))
                .timeout(Duration.ofSeconds(60))
                .modelName(resolveModelName())
                .build();

        // Create MCP transport for connecting to server
        McpTransport transport = StreamableHttpMcpTransport.builder()
                .url("http://127.0.0.1:8080/mcp")
                .timeout(Duration.ofSeconds(60))
                .build();

        // Create MCP client
        McpClient mcpClient = new DefaultMcpClient.Builder()
                .protocolVersion("2026-07-28")
                .subscribeToToolListChanges(false)
                .transport(transport)
                .build();
    }

    private static String resolveBaseUrl() {
        String baseUrl = System.getenv("OPENAI_BASE_URL");
        if (baseUrl != null && !baseUrl.isBlank()) {
            return baseUrl;
        }

        String region = System.getenv("MINIMAX_REGION");
        if (region == null || region.isBlank()) {
            return DEFAULT_BASE_URL;
        }

        String regionalBaseUrl = REGIONAL_BASE_URLS.get(region);
        if (regionalBaseUrl == null) {
            throw new IllegalArgumentException("Unsupported MINIMAX_REGION value: " + region
                    + ". Supported values: " + new TreeSet<>(REGIONAL_BASE_URLS.keySet()));
        }
        return regionalBaseUrl;
    }

    private static String resolveModelName() {
        String modelId = System.getenv("MINIMAX_MODEL_ID");
        if (modelId == null || modelId.isBlank()) {
            return DEFAULT_MODEL_ID;
        }
        // Preserve explicit legacy and custom model IDs.
        return modelId;
    }

    private static String requireEnv(String name) {
        String value = System.getenv(name);
        if (value == null || value.isBlank()) {
            throw new IllegalStateException(name + " environment variable is not set");
        }
        return value;
    }
}
```

Sa naunang code, ginawa natin ang mga sumusunod:

- **Idinagdag ang mga dependency ng LangChain4j**: Kinakailangan para sa integrasyon ng MCP at MiniMax API na katugma ng OpenAI
- **In-import ang mga library ng LangChain4j**: Para sa integrasyon ng MCP at functionality ng OpenAI chat model
- **Gumawa ng `ChatModel`**: na naka-configure upang gamitin ang MiniMax kasama ang iyong MiniMax API key, endpoint at sinusuportahang model ID
- **Nag-set up ng HTTP transport**: Kumokonekta sa MCP server sa `http://127.0.0.1:8080/mcp` gamit ang Streamable HTTP.
- **Gumawa ng MCP client**: Na siyang mamamahala sa komunikasyon sa server
- **Ginamit ang built-in na suporta ng LangChain4j para sa MCP**: Na nagpapasimple sa integrasyon ng mga LLM at MCP server

#### Rust

Ang isinamang [solusyon sa Rust](./solution/rust/README.md) ay nagpapatakbo sa
[Rust sample na first-server](../01-first-server/solution/rust/README.md) bilang isang
child process. Nakapaloob na sa proyekto nito ang mga dependency na ito:

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> Walang opisyal na Rust library para sa OpenAI, gayunman, ang `async-openai` crate ay isang [library na pinananatili ng komunidad](https://docs.rs/async-openai/latest/async_openai/) at karaniwang ginagamit.

Buksan ang `src/main.rs` file at palitan ang nilalaman nito ng sumusunod na code:

```rust
use async_openai::{Client, config::OpenAIConfig};
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ListToolsResult, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt, RoleClient, RunningService},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use serde_json::{Value, json};
use std::error::Error;
use tokio::process::Command;

#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    // Initial message
    let mut messages = vec![json!({"role": "user", "content": "What is the sum of 3 and 2?"})];

    // Setup OpenAI client
    let endpoint = std::env::var("AZURE_OPENAI_ENDPOINT")?;
    let api_key = std::env::var("AZURE_OPENAI_API_KEY")?;
    let openai_client = Client::with_config(
        OpenAIConfig::new()
            .with_api_base(format!("{}/openai/v1", endpoint.trim_end_matches('/')))
            .with_api_key(api_key),
    );

    // Setup MCP client (point to 01-first-server/solution/rust)
    let server_dir = std::path::Path::new(env!("CARGO_MANIFEST_DIR"))
        .parent() // solution
        .and_then(|p| p.parent()) // 03-llm-client
        .and_then(|p| p.parent()) // 03-GettingStarted
        .map(|p| p.join("01-first-server/solution/rust"))
        .expect("Failed to resolve server directory path");

    let mcp_client = ClientConfig::default()
        .with_protocol_version(ProtocolVersion::V_2026_07_28)
        .serve_with_lifecycle(
            TokioChildProcess::new(Command::new("cargo").configure(|cmd| {
                cmd.args(["run", "--quiet", "--locked"])
                    .current_dir(server_dir);
            }))
            .map_err(RmcpError::transport_creation::<TokioChildProcess>)?,
            ClientLifecycleMode::Discover {
                preferred_versions: vec![ProtocolVersion::V_2026_07_28],
            },
        )
        .await?;

    // TODO: Get MCP tool listing 

    // TODO: LLM conversation with tool calls

    Ok(())
}
```

Nagse-set up ang code na ito ng Rust application na kumokonekta sa isang MCP server at
deployment ng modelo sa Microsoft Foundry para sa mga interaksiyon ng LLM.

> [!IMPORTANT]
> Itakda ang `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`, at
> `AZURE_OPENAI_DEPLOYMENT` bago patakbuhin ang application.

Ayos, para sa susunod na hakbang, ilista natin ang mga kakayahan ng server.

### -2- Ilista ang mga kakayahan ng server

Ngayon, kokonekta tayo sa server at hihilingin ang mga kakayahan nito:

#### Typescript

Kunin ang kumpletong mga tool schema. Huwag lamang ang mga `properties` ipadala sa modelo:

```typescript
const toolsResult = await client.listTools();
const tools = toolsResult.tools.map(tool => ({
  type: "function" as const,
  function: { name: tool.name, description: tool.description, parameters: tool.inputSchema },
}));
```

#### Python

```python
resources = await client.list_resources()
print([str(resource.uri) for resource in resources.resources])
tools = await client.list_tools()
for tool in tools.tools:
    print(tool.name, tool.input_schema)
```

Narito ang idinagdag natin:

- Inilista ang mga resource at tool at inilimbag ang mga ito. Para sa mga tool, inilista rin natin ang `input_schema` (tool `inputSchema` sa MCP protocol) na gagamitin natin mamaya.

#### .NET

```csharp
async Task<List<ChatTool>> GetMcpTools()
{
    Console.WriteLine("Listing tools");
    var tools = await mcpClient.ListToolsAsync();

    List<ChatTool> toolDefinitions = [];

    foreach (var tool in tools)
    {
        Console.WriteLine($"Connected to server with tools: {tool.Name}");
        Console.WriteLine($"Tool description: {tool.Description}");
        Console.WriteLine($"Tool parameters: {tool.JsonSchema}");

        // TODO: convert tool definition from MCP tool to LLm tool     
    }

    return toolDefinitions;
}
```

Sa naunang code, ginawa natin ang mga sumusunod:

- Inilista ang mga tool na available sa MCP Server
- Para sa bawat tool, inilista ang pangalan, paglalarawan at schema nito. Gagamitin natin maya-maya ang huli para tawagin ang mga tool.

#### Java

Hindi humihingi ng pag-apruba ang bahaging panturong ito. Binalot ng
[solusyon sa Java](./solution/java/README.md) ang provider upang mangailangan ng
pag-apruba bago isagawa ang tool na iminungkahi ng modelo.

```java
// Create a tool provider that automatically discovers MCP tools
ToolProvider toolProvider = McpToolProvider.builder()
        .mcpClients(List.of(mcpClient))
        .build();

// The MCP tool provider automatically handles:
// - Listing available tools from the MCP server
// - Converting MCP tool schemas to LangChain4j format
// - Managing tool execution and responses
```

Sa naunang code, ginawa natin ang mga sumusunod:

- Gumawa ng `McpToolProvider` na awtomatikong tumutuklas at nagrerehistro ng lahat ng tool mula sa MCP server
- Awtomatikong pinangangasiwaan ng tool provider ang conversion sa pagitan ng MCP tool schema at format ng tool ng LangChain4j
- Inaalis ng paraang ito ang pangangailangang manu-manong maglista at mag-convert ng mga tool

#### Rust

Isinasagawa ang pagkuha ng mga tool mula sa MCP server gamit ang `list_tools` method. Sa iyong `main` function, idagdag ang sumusunod na code pagkatapos i-set up ang MCP client:

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -3- I-convert ang mga kakayahan ng server bilang mga LLM tool

Pagkatapos ilista ang mga kakayahan ng server, ang susunod na hakbang ay i-convert ang mga ito sa format na nauunawaan ng LLM. Kapag nagawa na natin ito, maiaalok natin ang mga kakayahang ito bilang mga tool sa ating LLM.

#### TypeScript

Ipasa ang kumpletong MCP `inputSchema` bilang `parameters`ng function ng modelo. Panatilihing buo ang `type`, `properties`, `required`at anumang nakapugad na constraint:

```typescript
import type { Tool } from "@modelcontextprotocol/client";

function openAiToolAdapter(tool: Tool) {
  return {
    type: "function" as const,
    function: { name: tool.name, description: tool.description, parameters: tool.inputSchema },
  };
}
```

#### Python

1. Una, gawin natin ang sumusunod na converter function

    ```python
    def convert_to_llm_tool(tool):
        return {
            "type": "function",
            "function": {
                "name": tool.name,
                "description": tool.description or tool.name,
                "parameters": tool.input_schema,
            },
        }
    ```

    Sa function sa itaas `convert_to_llm_tools` kumukuha tayo ng MCP tool response at kino-convert ito sa format na mauunawaan ng LLM.

2. Sunod, i-update natin ang client code upang gamitin ang function na ito gaya ng sumusunod:

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    Dito, nagdaragdag tayo ng tawag sa `convert_to_llm_tool` upang i-convert ang MCP tool response sa format na maipapakain natin sa LLM mamaya.

#### .NET

1. Magdagdag tayo ng code upang i-convert ang MCP tool response sa format na mauunawaan ng LLM

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

Sa naunang code, ginawa natin ang mga sumusunod:

- Gumawa ng function `ConvertFrom` na kumukuha ng pangalan, paglalarawan at input schema.
- Gumawa ng OpenAI `ChatTool` mula sa JSON schema ng MCP tool.

2. Tingnan natin kung paano i-update ang ilang umiiral na code upang magamit ang function na ito sa itaas:

    ```csharp
    async Task<List<ChatTool>> GetMcpTools()
    {
        Console.WriteLine("Listing tools");
        var tools = await mcpClient.ListToolsAsync();

        List<ChatTool> toolDefinitions = [];

        foreach (var tool in tools)
        {
            Console.WriteLine($"Connected to server with tools: {tool.Name}");
            Console.WriteLine($"Tool description: {tool.Description}");
            Console.WriteLine($"Tool parameters: {tool.JsonSchema}");

            var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
            Console.WriteLine($"Tool definition: {def}");
            toolDefinitions.Add(def);
        }

        return toolDefinitions;
    }
    ```

Sa naunang code, ginawa natin ang mga sumusunod:

- I-update ang function upang i-convert ang MCP tool response bilang LLM tool. Tingnan natin ang idinagdag nating code:

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

Ipasa ang kumpletong `Tool.JsonSchema` sa `ConvertFrom`, kasama ang `type`, `properties`, at `required`. Kapag `properties` lamang ang ipinasa, mawawala ang mga constraint sa validation. Tinitiyak ng lokal na model fixture na kumpleto ang schema na ito.

#### Java

```java
// Create a Bot interface for natural language interaction
public interface Bot {
    String chat(String prompt);
}

// Configure the AI service with LLM and MCP tools
Bot bot = AiServices.builder(Bot.class)
        .chatModel(model)
        .toolProvider(toolProvider)
        .build();
```

Sa naunang code, ginawa natin ang mga sumusunod:

- Nagtakda ng simpleng `Bot` interface para sa mga interaksiyon sa natural na wika
- Ginamit ang `AiServices` ng LangChain4j upang awtomatikong iugnay ang LLM sa MCP tool provider
- Awtomatikong pinangangasiwaan ng framework ang conversion ng tool schema at pagtawag sa function sa likod ng eksena
- Inaalis ng paraang ito ang manu-manong conversion ng tool — pinangangasiwaan ng LangChain4j ang lahat ng komplikasyon sa pag-convert ng mga MCP tool sa format na tugma sa LLM

#### Rust

Upang i-convert ang MCP tool response sa format na mauunawaan ng LLM, magdaragdag tayo ng helper function na nagfo-format sa listahan ng mga tool. Idagdag ang sumusunod na code sa iyong `main.rs` file sa ibaba ng `main` function. Tatawagin ito kapag nagpapadala ng mga kahilingan sa LLM:

```rust
fn format_tools(tools: &ListToolsResult) -> Result<Vec<Value>, Box<dyn Error>> {
    let tools_json = serde_json::to_value(tools)?;
    let tools_array = tools_json["tools"]
        .as_array()
        .ok_or("Missing MCP tools list")?;

    let formatted_tools = tools_array
        .iter()
        .map(|tool| {
            json!({
                "type": "function",
                "function": {
                    "name": tool["name"],
                    "description": tool["description"],
                    "parameters": tool["inputSchema"]
                }
            })
        })
        .collect();

    Ok(formatted_tools)
}
```

Ayos, hindi pa tayo nakakapag-set up ng paghawak sa mga kahilingan ng user, kaya gawin naman natin iyon.

### -4- Pangasiwaan ang kahilingan sa prompt ng user

Sa bahaging ito ng code, pangangasiwaan natin ang mga kahilingan ng user.

#### TypeScript

Ang [solusyon sa TypeScript](./solution/typescript/README.md) ay nagva-validate at humihingi ng
pag-apruba sa mga argumentong ibinigay ng modelo. Awtomatikong tumatawag ng mga tool ang sumusunod na bahaging panturo; huwag itong gamitin sa mga tool na may side effect. Patakbuhin ang
para sa lokal na model fixture; kailangan ng mga kredensyal para sa live na Azure OpenAI call at hindi ito saklaw ng test na iyon.
`npm test` Python
Magdagdag tayo ng ilang import na kailangan para tumawag sa isang LLM

```typescript
import { Client, type Tool } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";
import type { Transport } from "@modelcontextprotocol/client";
import OpenAI from "openai";
import { z } from "zod"; // Import zod for schema validation

class MyClient {
    private openai: OpenAI;
    private client: Client;
    constructor(){
      const endpoint = process.env.AZURE_OPENAI_ENDPOINT;
      const apiKey = process.env.AZURE_OPENAI_API_KEY;
      if (!endpoint || !apiKey) {
        throw new Error("AZURE_OPENAI_ENDPOINT and AZURE_OPENAI_API_KEY are required");
      }

        this.openai = new OpenAI({
        baseURL: `${endpoint.replace(/\/$/, "")}/openai/v1/`,
        apiKey,
        });



        this.client = new Client(
            {
                name: "example-client",
                version: "1.0.0"
            },
            {
              capabilities: {},
              versionNegotiation: { mode: { pin: "2026-07-28" } }
            }
            );    
    }

    async connectToServer(transport: Transport) {
        await this.client.connect(transport);
        console.error("MCPClient started on stdin/stdout");
        try {
          await this.run();
        } finally {
          // Close the connection so the process can exit
          await this.client.close();
        }
    }

    openAiToolAdapter(tool: Tool) {
          return {
            type: "function" as const, // Explicitly set type to "function"
            function: {
              name: tool.name,
              description: tool.description,
              parameters: tool.inputSchema,
            },
          };
    }

    async callTools(
        tool_calls: OpenAI.Chat.Completions.ChatCompletionMessageToolCall[]
      ) {
        for (const tool_call of tool_calls) {
          if (tool_call.type !== "function") {
            throw new Error(`Unsupported tool call type: ${tool_call.type}`);
          }
          const toolName = tool_call.function.name;
          const args = tool_call.function.arguments;

          console.log(`Calling tool ${toolName} with args ${JSON.stringify(args)}`);


          // 2. Call the server's tool 
          const toolResult = await this.client.callTool({
            name: toolName,
            arguments: z.record(z.string(), z.unknown()).parse(JSON.parse(args)),
          });

          console.log("Tool result: ", toolResult);

          // 3. Do something with the result
          // TODO  

         }
    }

    async run() {
        console.log("Asking server for available tools");
        const toolsResult = await this.client.listTools();
        const tools = toolsResult.tools.map((tool) => {
            return this.openAiToolAdapter({
              name: tool.name,
              description: tool.description,
              inputSchema: tool.inputSchema,
            });
        });

        const messages: OpenAI.Chat.Completions.ChatCompletionMessageParam[] = [
            {
                role: "user",
                content: "What is the sum of 2 and 3?",
            },
        ];

        console.log("Querying LLM: ", messages[0].content);
        let response = this.openai.chat.completions.create({
          model: process.env.AZURE_OPENAI_DEPLOYMENT ?? "gpt-5.1",
          max_completion_tokens: 1000,
            messages,
            tools: tools,
        });    

        // 1. Go through the LLM response, for each choice, check if it has tool calls
        for (const choice of (await response).choices) {
          const message = choice.message;
          if (message.tool_calls) {
              console.log("Making tool call")
              await this.callTools(message.tool_calls);
          }
        }
    }

}

let client = new MyClient();
 const transport = new StdioClientTransport({
            command: "node",
            args: ["./build/index.js"]
        });

await client.connectToServer(transport);
```

#### Sunod, idagdag natin ang function na tatawag sa LLM. Awtomatikong isinasagawa ng bahaging panturong ito ang mga pagtawag; ang

1. solusyon sa Python

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. ay sa halip nangangailangan ng pag-apruba.
    Ginagamit ng halimbawang ito ang
    [aktibong](./solution/python/README.md) modelo. Suriin ang
    iskedyul ng pagreretiro ng modelo sa Microsoft Foundry
    kapag pumipili ng modelo para sa iyong application. `gpt-5.1` Sa naunang code, ginawa natin ang mga sumusunod:
    [2. Magdagdag ng function na tatawag sa LLM. Awtomatikong isinasagawa ng bahaging panturong ito ang mga pagtawag; ang](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    solusyon sa Python

    ```python
    async def answer(client: Client, provider: AsyncOpenAI, model: str, prompt: str) -> str:
        """Return tool results to the model before requesting its final answer."""
        tools = (await client.list_tools()).tools
        definitions = [
            {"type": "function", "function": {
                "name": tool.name,
                "description": tool.description or tool.name,
                "parameters": tool.input_schema,
            }}
            for tool in tools
        ]
        allowed = {tool.name for tool in tools}
        messages = [{"role": "user", "content": prompt}]
        response = await provider.chat.completions.create(model=model, messages=messages, tools=definitions)
        message = response.choices[0].message
        messages.append(message.model_dump(exclude_none=True))
        for call in message.tool_calls or []:
            if call.type != "function" or call.function.name not in allowed:
                raise ValueError("Provider requested an unadvertised tool")
            arguments = json.loads(call.function.arguments)
            if not isinstance(arguments, dict):
                raise ValueError("Tool arguments must be a JSON object")
            result = await client.call_tool(call.function.name, arguments)
            messages.append({
                "role": "tool",
                "tool_call_id": call.id,
                "content": result.model_dump_json(by_alias=True, exclude_none=True),
            })
        if message.tool_calls:
            response = await provider.chat.completions.create(model=model, messages=messages)
            message = response.choices[0].message
        if not message.content:
            raise RuntimeError("The provider returned no final answer")
        return message.content
    ```

    ay sa halip nangangailangan ng pag-apruba.

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. Huling hakbang, i-update natin ang pangunahing code:

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    Ayan, iyon na ang huling hakbang. Sa code sa itaas, ginagawa natin ang sumusunod:

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

Isinasagawa ng mga sumusunod na halimbawa para sa pagtuturo ang mga iminungkahing tool nang walang pag-apruba.
Gamitin ang [.NET na solusyon](./solution/dotnet/README.md) upang suriin at aprubahan
ang pangalan at mga argumento ng tool bago ito isagawa.

1. Tingnan natin ang ilang code para magsagawa ng kahilingan ng prompt sa LLM:

    ```csharp
    var tools = await GetMcpTools();

    for (int i = 0; i < tools.Count; i++)
    {
        var tool = tools[i];
        Console.WriteLine($"MCP Tools def: {i}: {tool}");
    }

    // 0. Define the chat history and the user message
    var userMessage = "add 2 and 4";

    chatHistory.Add(new UserChatMessage(userMessage));


    // 2. Define options, including the tools
    var options = new ChatCompletionOptions
    {
        Tools = { tools[0] }
    };

    // 3. Call the model  

    ChatCompletion response = await client.CompleteChatAsync(chatHistory, options);
    var content = response.Content.FirstOrDefault()?.Text;

    ```

    Sa naunang code, ginawa natin ang sumusunod:

    - Fetched tools from the MCP server, `var tools = await GetMcpTools()`.
    - Defined a user prompt `userMessage`.
    - Constructor an options object specifying model and tools.
    - Made a request towards the LLM.

2. Isa na lang ang natitirang hakbang. Tingnan natin kung sa palagay ng LLM ay dapat tayong tumawag ng function:

    ```csharp
    // 4. Check if the response contains a function call
    for (int i = 0; i < response.ToolCalls.Count; i++)
    {
        var call = response.ToolCalls[i];
        Console.WriteLine($"Tool call {i}: {call.FunctionName} with arguments {call.FunctionArguments}");
        //Tool call 0: add with arguments {"a":2,"b":4}

        var dict = JsonSerializer.Deserialize<Dictionary<string, object>>(call.FunctionArguments);
        var result = await mcpClient.CallToolAsync(
            call.FunctionName,
            dict!,
            cancellationToken: CancellationToken.None
        );

        var textBlock = result.Content.OfType<TextContentBlock>().FirstOrDefault();
        if (textBlock != null)
        {
            Console.WriteLine(textBlock.Text);
        }

    }
    ```

    Sa naunang code, ginawa natin ang sumusunod:

    - Looped through a list of function calls.
    - For each tool call, parse out name and arguments and call the tool on the MCP server using the MCP client. Finally we print the results.

Narito ang buong code:

```csharp
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;
using OpenAI;
using OpenAI.Chat;
using System.ClientModel;
using System.Text.Json;

var endpoint = Environment.GetEnvironmentVariable("AZURE_OPENAI_ENDPOINT");
var apiKey = Environment.GetEnvironmentVariable("AZURE_OPENAI_API_KEY");
var deployment = Environment.GetEnvironmentVariable("AZURE_OPENAI_DEPLOYMENT") ?? "gpt-5.1";
if (string.IsNullOrWhiteSpace(endpoint) || string.IsNullOrWhiteSpace(apiKey))
{
    Console.WriteLine("Please set AZURE_OPENAI_ENDPOINT and AZURE_OPENAI_API_KEY.");
    return;
}

var client = new ChatClient(
    model: deployment,
    credential: new ApiKeyCredential(apiKey),
    options: new OpenAIClientOptions
    {
        Endpoint = new Uri($"{endpoint.TrimEnd('/')}/openai/v1/")
    });
var chatHistory = new List<ChatMessage>
{
    new SystemChatMessage("You are a helpful assistant that knows about AI")
};

var clientTransport = new StdioClientTransport(new()
{
    Name = "Demo Server",
    Command = Environment.GetEnvironmentVariable("DOTNET_HOST_PATH") ?? "dotnet",
    Arguments = [Path.GetFullPath(Path.Combine(AppContext.BaseDirectory,
        "../../../../../../02-client/solution/server/bin/Debug/net10.0/server.dll"))],
    InheritEnvironmentVariables = false,
    EnvironmentVariables = new Dictionary<string, string?>
    {
        ["DOTNET_ROOT"] = Environment.GetEnvironmentVariable("DOTNET_ROOT")
    },
});

Console.WriteLine("Setting up stdio transport");

await using var mcpClient = await McpClient.CreateAsync(clientTransport,
    new McpClientOptions { ProtocolVersion = "2026-07-28" });

ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}

async Task<List<ChatTool>> GetMcpTools()
{
    Console.WriteLine("Listing tools");
    var tools = await mcpClient.ListToolsAsync();

    List<ChatTool> toolDefinitions = [];

    foreach (var tool in tools)
    {
        Console.WriteLine($"Connected to server with tools: {tool.Name}");
        Console.WriteLine($"Tool description: {tool.Description}");
        Console.WriteLine($"Tool parameters: {tool.JsonSchema}");

        var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
        Console.WriteLine($"Tool definition: {def}");
        toolDefinitions.Add(def);
    }

    return toolDefinitions;
}

// 1. List tools on mcp server

var tools = await GetMcpTools();
for (int i = 0; i < tools.Count; i++)
{
    var tool = tools[i];
    Console.WriteLine($"MCP Tools def: {i}: {tool}");
}

// 2. Define the chat history and the user message
var userMessage = "add 2 and 4";

chatHistory.Add(new UserChatMessage(userMessage));

// 3. Define options, including the tools
var options = new ChatCompletionOptions
{
    Tools = { tools[0] }
};

// 4. Call the model  

ChatCompletion response = await client.CompleteChatAsync(chatHistory, options);
var content = response.Content.FirstOrDefault()?.Text;

// 5. Check if the response contains a function call
for (int i = 0; i < response.ToolCalls.Count; i++)
{
    var call = response.ToolCalls[i];
    Console.WriteLine($"Tool call {i}: {call.FunctionName} with arguments {call.FunctionArguments}");
    //Tool call 0: add with arguments {"a":2,"b":4}

    var dict = JsonSerializer.Deserialize<Dictionary<string, object>>(call.FunctionArguments);
    var result = await mcpClient.CallToolAsync(
        call.FunctionName,
        dict!,
        cancellationToken: CancellationToken.None
    );

    var textBlock = result.Content.OfType<TextContentBlock>().FirstOrDefault();
    if (textBlock != null)
    {
        Console.WriteLine(textBlock.Text);
    }

}

// 6. Print the generic response
Console.WriteLine($"Assistant response: {content}");
```

#### Java

```java
try {
    // Execute natural language requests that automatically use MCP tools
    String response = bot.chat("Calculate the sum of 24.5 and 17.3 using the calculator service");
    System.out.println(response);

    response = bot.chat("What's the square root of 144?");
    System.out.println(response);

    response = bot.chat("Show me the help for the calculator service");
    System.out.println(response);
} finally {
    mcpClient.close();
}
```

Sa naunang code, ginawa natin ang sumusunod:

- Gumamit ng mga simpleng prompt sa natural na wika upang makipag-ugnayan sa mga tool ng MCP server
- Awtomatikong pinangangasiwaan ng framework na LangChain4j ang mga sumusunod:
  - Pag-convert ng mga prompt ng user sa mga tawag sa tool kapag kinakailangan
  - Pagtawag sa mga naaangkop na tool ng MCP batay sa pasya ng LLM
  - Pamamahala sa daloy ng pag-uusap sa pagitan ng LLM at MCP server
- Ang `bot.chat()` na method ay nagbabalik ng mga tugon sa natural na wika na maaaring magsama ng mga resulta mula sa mga pagpapatakbo ng tool ng MCP
- Nagbibigay ang paraang ito ng tuluy-tuloy na karanasan para sa user, kung saan hindi kailangang malaman ng mga user ang tungkol sa pinagbabatayang implementasyon ng MCP

Para sa kumpletong client, kasama ang `Bot` interface, tingnan ang
[gabay sa solusyon para sa Java](./solution/java/README.md).

#### Rust

Dito nagaganap ang karamihan sa gawain. Tatawagin natin ang LLM gamit ang paunang prompt ng user, at pagkatapos ay ipoproseso ang tugon upang tingnan kung may mga tool na kailangang tawagin. Kung mayroon, tatawagin natin ang mga tool na iyon at ipagpapatuloy ang pag-uusap sa LLM hanggang sa wala nang kailangang tawaging tool at magkaroon na tayo ng panghuling tugon.

Isinasagawa ng sumusunod na halimbawa para sa pagtuturo ang mga iminungkahing tool nang walang pag-apruba.
Gamitin ang [Rust na solusyon](./solution/rust/README.md) upang suriin at aprubahan
ang pangalan at mga argumento ng tool bago ito isagawa.

Maraming beses tayong tatawag sa LLM, kaya gumawa tayo ng function na hahawak sa tawag sa LLM. Idagdag ang sumusunod na function sa iyong `main.rs` file:

```rust
async fn call_llm(
    client: &Client<OpenAIConfig>,
    messages: &[Value],
    tools: &ListToolsResult,
) -> Result<Value, Box<dyn Error>> {
    let model = std::env::var("AZURE_OPENAI_DEPLOYMENT").unwrap_or_else(|_| "gpt-5.1".to_string());
    let response = client
        .chat()
        .create_byot(json!({
            "messages": messages,
            "model": model,
            "tools": format_tools(tools)?,
        }))
        .await?;
    Ok(response)
}
```

Tinatanggap ng function na ito ang client ng LLM, isang listahan ng mga mensahe (kasama ang prompt ng user), at mga tool mula sa MCP server, at nagpapadala ito ng kahilingan sa LLM at ibinabalik ang tugon.

Maglalaman ang tugon mula sa LLM ng array ng `choices`. Kakailanganin nating iproseso ang resulta upang tingnan kung may mga `tool_calls` ito. Ipinapaalam nito sa atin na hinihiling ng LLM na tawagin ang isang partikular na tool kasama ang mga argumento nito. Idagdag ang sumusunod na code sa dulo ng iyong `main.rs` file upang magtakda ng function na hahawak sa tugon ng LLM:

```rust
async fn process_llm_response(
    llm_response: &Value,
    mcp_client: &RunningService<RoleClient, ClientConfig>,
    openai_client: &Client<OpenAIConfig>,
    mcp_tools: &ListToolsResult,
    messages: &mut Vec<Value>,
) -> Result<(), Box<dyn Error>> {
    let Some(message) = llm_response
        .get("choices")
        .and_then(|c| c.as_array())
        .and_then(|choices| choices.first())
        .and_then(|choice| choice.get("message"))
    else {
        return Err("Model response is missing choices[0].message".into());
    };

    // Print content if available
    if let Some(content) = message.get("content").and_then(|c| c.as_str()) {
        println!("🤖 {}", content);
    }

    // Handle tool calls
    if let Some(tool_calls) = message.get("tool_calls").and_then(|tc| tc.as_array()) {
        messages.push(message.clone()); // Add assistant message

        // Execute each tool call
        for tool_call in tool_calls {
            let (tool_id, name, args) = extract_tool_call_info(tool_call)?;
            println!("⚡ Calling tool: {}", name);

            let result =
                mcp_client
                    .call_tool(CallToolRequestParams::new(name).with_arguments(
                        serde_json::from_str::<serde_json::Map<String, Value>>(&args)?,
                    ))
                    .await?;

            // Add tool result to messages
            messages.push(json!({
                "role": "tool",
                "tool_call_id": tool_id,
                "content": serde_json::to_string_pretty(&result)?
            }));
        }

        // Continue conversation with tool results
        let response = call_llm(openai_client, messages, mcp_tools).await?;
        Box::pin(process_llm_response(
            &response,
            mcp_client,
            openai_client,
            mcp_tools,
            messages,
        ))
        .await?;
    }
    Ok(())
}
```

Kung may mga `tool_calls` ito, kinukuha nito ang impormasyon tungkol sa tool, tinatawagan ang MCP server gamit ang kahilingan para sa tool, at idinaragdag ang mga resulta sa mga mensahe ng pag-uusap. Pagkatapos, ipinagpapatuloy nito ang pag-uusap sa LLM, at ina-update ang mga mensahe gamit ang tugon ng assistant at mga resulta ng pagtawag sa tool.

Upang kunin ang impormasyong ibinabalik ng LLM tungkol sa mga tawag sa tool ng MCP, magdaragdag tayo ng isa pang helper function na kukuha ng lahat ng kailangang impormasyon para maisagawa ang tawag. Idagdag ang sumusunod na code sa dulo ng iyong `main.rs` file:

```rust
fn extract_tool_call_info(tool_call: &Value) -> Result<(String, String, String), Box<dyn Error>> {
    let tool_id = tool_call
        .get("id")
        .and_then(|id| id.as_str())
        .filter(|value| !value.is_empty())
        .ok_or("Missing tool call id")?
        .to_string();
    let function = tool_call.get("function").ok_or("Missing function")?;
    let name = function
        .get("name")
        .and_then(|n| n.as_str())
        .filter(|value| !value.is_empty())
        .ok_or("Missing tool name")?
        .to_string();
    let args = function
        .get("arguments")
        .and_then(|a| a.as_str())
        .ok_or("Missing tool arguments")?
        .to_string();
    Ok((tool_id, name, args))
}
```

Ngayong kumpleto na ang lahat ng bahagi, maaari na nating pangasiwaan ang paunang prompt ng user at tawagin ang LLM. I-update ang iyong `main` function upang isama ang sumusunod na code:

```rust
// LLM conversation with tool calls
let response = call_llm(&openai_client, &messages, &tools).await?;
process_llm_response(
    &response,
    &mcp_client,
    &openai_client,
    &tools,
    &mut messages,
)
.await?;
mcp_client.cancel().await?;
```

Magtatanong ito sa LLM gamit ang paunang prompt ng user na humihiling na kunin ang kabuuan ng dalawang numero, at ipoproseso nito ang tugon upang dynamic na mapangasiwaan ang mga tawag sa tool.

Ayos, nagawa mo!!

## Takdang-aralin

Kunin ang code mula sa ehersisyo at dagdagan ang server ng ilan pang tool. Pagkatapos, gumawa ng client na may LLM, gaya ng ginawa sa ehersisyo, at subukan ito gamit ang iba't ibang prompt upang matiyak na dynamic na matatawag ang lahat ng tool ng server. Nagbibigay ang paraang ito ng magandang karanasan sa mga end user dahil maaari silang gumamit ng mga prompt sa halip na eksaktong mga command ng client, nang hindi na kailangang malaman na may tinatawag na MCP server.

## Solusyon

[Solusyon](./solution/README.md)

## Mahahalagang Punto

- Kapag nagdagdag ka ng LLM sa iyong client, mas nagiging madali para sa mga user ang pakikipag-ugnayan sa mga MCP server.
- Kailangan mong i-convert ang tugon ng MCP server sa format na mauunawaan ng LLM.

## Suriin ang iyong pagkaunawa

Direkta bang isinasagawa ng modelo ang tool ng MCP? Hindi. Tinatanggap ng client ang
piniling tool ng modelo at tinatawagan nito ang server. Ibinabalik ng ilang client ang resulta sa
modelo; sa halip, inililimbag ito ng mga halimbawa sa TypeScript at .NET.

## Mga Halimbawa

- [Java Calculator](../samples/java/calculator/README.md)
- [.NET Calculator](../../../../03-GettingStarted/samples/csharp)
- [JavaScript Calculator](../samples/javascript/README.md)
- [TypeScript Calculator](../samples/typescript/README.md)
- [Python Calculator](../../../../03-GettingStarted/samples/python)
- [Rust Calculator](../../../../03-GettingStarted/samples/rust)

## Karagdagang Mapagkukunan

## Ano ang Susunod

- Susunod: [Paggamit ng server gamit ang Visual Studio Code](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->