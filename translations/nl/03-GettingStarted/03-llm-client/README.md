# Een client maken met een LLM

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Beginner. **Geschatte tijd:** 45–90 minuten, exclusief installatie
en het inrichten van de service. **Vereiste voorkennis:** [Een client maken](../02-client/README.md).
Voor sommige voorbeelden zijn een externe modelservice en inloggegevens nodig.

**Leertraject:** [Vorige: Een client maken](../02-client/README.md) |
[Volgende: VS Code](../04-vscode/README.md).

> [!NOTE]
> De Java-voorbeelden maken verbinding via Streamable HTTP op
> `http://127.0.0.1:8080/mcp`. De Java-calculatorserver onderhandelt over MCP
> `2026-07-28` via moderne discovery, zonder terugval op verouderde methoden.

Tot nu toe heb je een server en een client gemaakt die deze rechtstreeks aanroept. In deze
les voeg je een groot taalmodel (LLM) toe aan de client. Het model kan
een verzoek in natuurlijke taal interpreteren en een MCP-tool voorstellen; de client
stuurt die toolaanroep vervolgens naar de server. Controleer toolaanroepen voordat je
bewerkingen met neveneffecten toestaat. De oplossingen voor Python, TypeScript, .NET, Java en Rust
vragen om goedkeuring. Gebruik voor deze oefening alleen vertrouwde, niet-destructieve tools.
De onderstaande instructiefragmenten bevatten niet allemaal deze goedkeuringscontroles; gebruik de
gekoppelde complete oplossingen in plaats van een onbeveiligd fragment te kopiëren.
Prompts, tooldefinities en in sommige voorbeelden toolresultaten worden naar de
modelprovider verzonden. Gebruik geen gevoelige gegevens en controleer de voorwaarden en kosten.

## Overzicht

Leer hoe een client servertools aan een model aanbiedt en een voorgestelde
toolaanroep afhandelt.

## Leerdoelen

Na afloop van deze les kun je:

- Een client met een LLM maken.
- Naadloos met een MCP-server communiceren via een LLM.
- De eindgebruikerservaring aan de clientzijde verbeteren.

## Aanpak

Zo communiceert de client met de server:

1. Maak verbinding met de server en haal de tools en hun invoerschema's op.
1. Stuur een gebruikersverzoek en de tooldefinities naar het model.
1. Als het model een toolaanroep voorstelt, stuur die aanroep dan naar de server.
1. Controleer het resultaat dat de server terugstuurt.

## Oefening: Een client maken met een LLM

In deze oefening leren we hoe we een LLM aan onze client toevoegen.
Kies één taal en volg de gekoppelde oplossingsgids voor afhankelijkheden,
opdrachten, verwacht gedrag en probleemoplossing. De fragmenten illustreren
elke stap; het zijn niet allemaal zelfstandige programma's.

### Je modelprovider configureren

De voorbeelden voor TypeScript, .NET en Rust gebruiken Microsoft Foundry. Het
[Python-voorbeeld](./solution/python/README.md) gebruikt een OpenAI-compatibele
provider, en het Java-voorbeeld hieronder gebruikt MiniMax. Configureer alleen de
provider die nodig is voor de door jou gekozen taal.

Maak voor TypeScript, .NET of Rust een Microsoft Foundry-resource aan,
implementeer een actief model, zoals `gpt-5.1`, en stel deze omgevingsvariabelen in:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

Gebruik de implementatienaam in API-aanroepen. Deze kan afwijken van de naam van het onderliggende model.
Raadpleeg het
[uitfaseringsoverzicht van Microsoft Foundry-modellen](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
voordat je een model kiest.

GitHub Models is op 30 juli 2026 uitgefaseerd.

### -1- Verbinding maken met de server

Laten we eerst onze client maken:

#### TypeScript

Gebruik de [uitvoerbare TypeScript-oplossing](solution/typescript/README.md) met Node.js 26.14.0. Deze gebruikt `@modelcontextprotocol/client@2.4.0` en legt moderne discovery vast:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

Gebruik de [Python-oplossingsgids](./solution/python/README.md) om de
afhankelijkheden te installeren, de provider te configureren en de volledige client uit te voeren.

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

In de voorgaande code hebben we:

- De benodigde bibliotheken voor MCP geïmporteerd
- Een client gemaakt

#### .NET

Gebruik de [.NET-oplossingsgids](./solution/dotnet/README.md) om de
server en client te bouwen voordat je het voorbeeld uitvoert.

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

Start de calculatorserver zoals beschreven in de
[Java-oplossingsgids](./solution/java/README.md).

Eerst moet je de LangChain4j-afhankelijkheden toevoegen aan je `pom.xml` bestand. Voeg deze afhankelijkheden toe om MCP-integratie en de OpenAI-compatibele MiniMax-API mogelijk te maken:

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

Stel je MiniMax API-sleutel in en eventueel ook het eindpunt en model.
Het standaardmodel is `MiniMax-M3.1-Flash`; gebruik `MiniMax-M3` voor het andere
huidige model. Expliciete verouderde of aangepaste `MINIMAX_MODEL_ID` waarden worden ongewijzigd doorgegeven; beschikbaarheid is afhankelijk van je eindpunt. Als
niet is ingesteld, `OPENAI_BASE_URL`
ondersteunt `MINIMAX_REGION` en `global_en` Om in plaats daarvan het eindpunt per regio te selecteren, laat je `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

weg `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

Maak vervolgens je Java-clientklasse:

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

In de voorgaande code hebben we:

- **LangChain4j-afhankelijkheden toegevoegd**: Vereist voor MCP-integratie en de OpenAI-compatibele MiniMax-API
- **De LangChain4j-bibliotheken geïmporteerd**: Voor MCP-integratie en de functionaliteit van het OpenAI-chatmodel
- **Een `ChatModel`**: gemaakt die is geconfigureerd voor MiniMax met je MiniMax API-sleutel, eindpunt en ondersteunde model-ID
- **HTTP-transport ingesteld**: Maak verbinding met de MCP-server op `http://127.0.0.1:8080/mcp` via Streamable HTTP.
- **Een MCP-client gemaakt**: Die de communicatie met de server afhandelt
- **De ingebouwde MCP-ondersteuning van LangChain4j gebruikt**: Dit vereenvoudigt de integratie tussen LLM's en MCP-servers

#### Rust

De ingecheckte [Rust-oplossing](./solution/rust/README.md) start het
[Rust-voorbeeld first-server](../01-first-server/solution/rust/README.md) als een
onderliggend proces. Het project bevat deze afhankelijkheden al:

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> Er is geen officiële Rust-bibliotheek voor OpenAI, maar de `async-openai` crate is een [door de community onderhouden bibliotheek](https://docs.rs/async-openai/latest/async_openai/) die vaak wordt gebruikt.

Open het `src/main.rs` bestand en vervang de inhoud door de volgende code:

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

Deze code stelt een Rust-toepassing in die verbinding maakt met een MCP-server en een
Microsoft Foundry-modelimplementatie voor LLM-interacties.

> [!IMPORTANT]
> Stel `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`, en
> `AZURE_OPENAI_DEPLOYMENT` in voordat je de toepassing uitvoert.

Mooi, laten we als volgende stap de mogelijkheden van de server opvragen.

### -2- Servermogelijkheden opvragen

Nu maken we verbinding met de server en vragen we de mogelijkheden op:

#### TypeScript

Haal de volledige toolschema's op. Stuur niet alleen hun `properties` naar het model:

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

Dit is wat we hebben toegevoegd:

- Resources en tools opsommen en afdrukken. Voor tools vermelden we ook `input_schema` (de `inputSchema` van de tool in het MCP-protocol) die we later gebruiken.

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

In de voorgaande code hebben we:

- De beschikbare tools op de MCP-server opgesomd
- Voor elke tool de naam, beschrijving en het schema vermeld. Dat laatste gaan we binnenkort gebruiken om de tools aan te roepen.

#### Java

In dit instructiefragment wordt niet om goedkeuring gevraagd. De
[Java-oplossing](./solution/java/README.md) wikkelt de provider in om
goedkeuring te vereisen voordat een door het model voorgestelde tool wordt uitgevoerd.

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

In de voorgaande code hebben we:

- Een `McpToolProvider` gemaakt die automatisch alle tools van de MCP-server ontdekt en registreert
- De toolprovider zet MCP-toolschema's intern om naar de toolindeling van LangChain4j
- Deze aanpak abstraheert het handmatig opsommen en omzetten van tools

#### Rust

Tools ophalen van de MCP-server gebeurt met de `list_tools` methode. Voeg in je `main` functie, na het instellen van de MCP-client, de volgende code toe:

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -3- Servermogelijkheden omzetten naar LLM-tools

Na het opsommen van de servermogelijkheden zetten we ze om naar een indeling die de LLM begrijpt. Zodra we dat hebben gedaan, kunnen we deze mogelijkheden als tools aan onze LLM aanbieden.

#### TypeScript

Geef de volledige MCP `inputSchema` door als de `parameters`van de modelfunctie. Behoud `type`, `properties`, `required`en eventuele geneste beperkingen ongewijzigd:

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

1. Laten we eerst de volgende converterfunctie maken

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

    In de bovenstaande functie `convert_to_llm_tools` zetten we een MCP-toolantwoord om naar een indeling die de LLM kan begrijpen.

2. Laten we vervolgens onze clientcode bijwerken om deze functie te gebruiken, als volgt:

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    Hier voegen we een aanroep toe naar `convert_to_llm_tool` om het MCP-toolantwoord om te zetten naar iets dat we later aan de LLM kunnen doorgeven.

#### .NET

1. Laten we code toevoegen om het MCP-toolantwoord om te zetten naar iets dat de LLM kan begrijpen

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

In de voorgaande code hebben we:

- Een functie gemaakt `ConvertFrom` die de naam, beschrijving en het invoerschema ontvangt.
- Een OpenAI `ChatTool` gemaakt op basis van het JSON-schema van de MCP-tool.

2. Laten we bekijken hoe we bestaande code kunnen bijwerken om deze functie te benutten:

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

In de voorgaande code hebben we:

- De functie bijgewerkt om het MCP-toolantwoord om te zetten naar een LLM-tool. Laten we de toegevoegde code bekijken:

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

Geef de volledige `Tool.JsonSchema` door aan `ConvertFrom`, inclusief `type`, `properties`, en `required`. Alleen `properties` doorgeven leidt tot verlies van validatiebeperkingen. De lokale modeltestfixture controleert dit volledige schema.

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

In de voorgaande code hebben we:

- Een eenvoudige `Bot` interface voor interacties in natuurlijke taal gedefinieerd
- De `AiServices` van LangChain4j gebruikt om de LLM automatisch aan de MCP-toolprovider te koppelen
- Het framework handelt de omzetting van het toolschema en het aanroepen van functies automatisch op de achtergrond af
- Deze aanpak maakt handmatige omzetting van tools overbodig: LangChain4j regelt alle complexiteit van het omzetten van MCP-tools naar een LLM-compatibele indeling

#### Rust

Om het MCP-toolantwoord om te zetten naar een indeling die de LLM begrijpt, voegen we een hulpfunctie toe die de toolvermelding opmaakt. Voeg de volgende code toe aan je `main.rs` bestand, onder de `main` functie. Deze wordt aangeroepen bij verzoeken aan de LLM:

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

Mooi, nu zijn we klaar om gebruikersverzoeken af te handelen. Laten we dat als volgende aanpakken.

### -4- Gebruikerspromptverzoek afhandelen

In dit deel van de code handelen we gebruikersverzoeken af.

#### TypeScript

De [TypeScript-oplossing](./solution/typescript/README.md) valideert en vraagt om
goedkeuring voor door het model aangeleverde argumenten. Het volgende instructiefragment
roept tools automatisch aan; gebruik dit niet met tools die neveneffecten hebben. Voer
`npm test` uit met een lokale modeltestfixture; voor live Azure OpenAI-aanroepen zijn
inloggegevens nodig, en die vallen buiten de test.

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

#### Python

1. Laten we enkele imports toevoegen die nodig zijn om een LLM aan te roepen

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. Voeg vervolgens de functie toe waarmee de LLM wordt aangeroepen. Dit instructiefragment
    voert aanroepen automatisch uit; de
    [Python-oplossing](./solution/python/README.md) vereist in plaats daarvan goedkeuring.
    Dit voorbeeld gebruikt het
    actieve `gpt-5.1` model. Raadpleeg het
    [uitfaseringsoverzicht van Microsoft Foundry-modellen](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    bij het kiezen van een model voor je toepassing.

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

    In de voorgaande code hebben we:

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. Laatste stap: laten we onze hoofdcode bijwerken:

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    Dat was de laatste stap. In de bovenstaande code doen we het volgende:

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

De volgende lesfragmenten voeren voorgestelde tools uit zonder goedkeuring.
Gebruik de [.NET-oplossing](./solution/dotnet/README.md) om de
toolnaam en argumenten te controleren en goed te keuren voordat ze worden uitgevoerd.

1. Laten we wat code bekijken voor het indienen van een LLM-promptverzoek:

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

    In de voorgaande code hebben we:

    - Fetched tools from the MCP server, `var tools = await GetMcpTools()`.
    - Defined a user prompt `userMessage`.
    - Constructor an options object specifying model and tools.
    - Made a request towards the LLM.

2. Nog één laatste stap: laten we kijken of de LLM denkt dat we een functie moeten aanroepen:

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

    In de voorgaande code hebben we:

    - Looped through a list of function calls.
    - For each tool call, parse out name and arguments and call the tool on the MCP server using the MCP client. Finally we print the results.

Hier is de volledige code:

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

In de voorgaande code hebben we:

- Eenvoudige prompts in natuurlijke taal gebruikt om met de tools van de MCP-server te communiceren
- Het LangChain4j-framework handelt automatisch het volgende af:
  - Gebruikersprompts omzetten in toolaanroepen wanneer dat nodig is
  - De juiste MCP-tools aanroepen op basis van de beslissing van de LLM
  - De gespreksstroom tussen de LLM en de MCP-server beheren
- De `bot.chat()` methode retourneert antwoorden in natuurlijke taal, die resultaten van MCP-tooluitvoeringen kunnen bevatten
- Deze aanpak biedt een naadloze gebruikerservaring, waarbij gebruikers niets hoeven te weten over de onderliggende MCP-implementatie

Voor de volledige client, inclusief de `Bot` interface, zie de
[Java-oplossingsgids](./solution/java/README.md).

#### Rust

Hier vindt het grootste deel van het werk plaats. We roepen de LLM aan met de eerste gebruikersprompt en verwerken vervolgens het antwoord om te zien of er tools moeten worden aangeroepen. Zo ja, dan roepen we die tools aan en zetten we het gesprek met de LLM voort totdat er geen tools meer hoeven te worden aangeroepen en we een definitief antwoord hebben.

Het volgende lesfragment voert voorgestelde tools uit zonder goedkeuring.
Gebruik de [Rust-oplossing](./solution/rust/README.md) om de
toolnaam en argumenten te controleren en goed te keuren voordat ze worden uitgevoerd.

We gaan meerdere aanroepen naar de LLM doen, dus laten we een functie definiëren die de LLM-aanroep afhandelt. Voeg de volgende functie toe aan je `main.rs` bestand:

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

Deze functie neemt de LLM-client, een lijst met berichten (inclusief de gebruikersprompt), en tools van de MCP-server, stuurt een verzoek naar de LLM en retourneert het antwoord.

Het antwoord van de LLM bevat een array met `choices`. We moeten het resultaat verwerken om te zien of er `tool_calls` aanwezig zijn. Zo weten we dat de LLM verzoekt om een specifieke tool aan te roepen met argumenten. Voeg de volgende code toe aan het einde van je `main.rs` bestand om een functie te definiëren die het antwoord van de LLM afhandelt:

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

Als er `tool_calls` aanwezig zijn, haalt de code de toolinformatie eruit, roept de MCP-server aan met het toolverzoek en voegt de resultaten toe aan de gespreksberichten. Daarna gaat het gesprek met de LLM verder en worden de berichten bijgewerkt met het antwoord van de assistant en de resultaten van de toolaanroep.

Om de toolaanroepinformatie te extraheren die de LLM voor MCP-aanroepen retourneert, voegen we een hulpfunctie toe die alles verzamelt wat nodig is om de aanroep uit te voeren. Voeg de volgende code toe aan het einde van je `main.rs` bestand:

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

Nu alle onderdelen klaar zijn, kunnen we de eerste gebruikersprompt verwerken en de LLM aanroepen. Werk je `main` functie bij met de volgende code:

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

Hiermee wordt de LLM bevraagd met de eerste gebruikersprompt, waarin om de som van twee getallen wordt gevraagd, en wordt het antwoord verwerkt om toolaanroepen dynamisch af te handelen.

Geweldig, het is gelukt!

## Opdracht

Neem de code uit de oefening en breid de server uit met nog een paar tools. Maak vervolgens, zoals in de oefening, een client met een LLM en test deze met verschillende prompts om te controleren of al je servertools dynamisch worden aangeroepen. Met deze manier om een client te bouwen, krijgen eindgebruikers een uitstekende gebruikerservaring: ze kunnen prompts gebruiken in plaats van exacte clientopdrachten, zonder te merken dat er een MCP-server wordt aangeroepen.

## Oplossing

[Oplossing](./solution/README.md)

## Belangrijkste inzichten

- Door een LLM aan je client toe te voegen, kunnen gebruikers beter met MCP-servers communiceren.
- Je moet het antwoord van de MCP-server omzetten naar iets wat de LLM kan begrijpen.

## Controleer je begrip

Voert het model de MCP-tool rechtstreeks uit? Nee. De client ontvangt de
toolkeuze van het model en roept de server aan. Sommige clients geven het resultaat terug aan
het model; de TypeScript- en .NET-voorbeelden drukken het resultaat af.

## Voorbeelden

- [Java-rekenmachine](../samples/java/calculator/README.md)
- [.NET-rekenmachine](../../../../03-GettingStarted/samples/csharp)
- [JavaScript-rekenmachine](../samples/javascript/README.md)
- [TypeScript-rekenmachine](../samples/typescript/README.md)
- [Python-rekenmachine](../../../../03-GettingStarted/samples/python)
- [Rust-rekenmachine](../../../../03-GettingStarted/samples/rust)

## Aanvullende bronnen

## Wat nu?

- Volgende: [Een server gebruiken met Visual Studio Code](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->