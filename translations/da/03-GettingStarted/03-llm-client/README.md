# Opret en klient med LLM

Denne lektion følger [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Begynder. **Anslået tidsforbrug:** 45–90 minutter, eksklusive opsætning
og klargøring af tjenesten. **Forudsætning:** [Opret en klient](../02-client/README.md).
Nogle eksempler kræver en ekstern modeltjeneste og legitimationsoplysninger.

**Forløb:** [Forrige: Opret en klient](../02-client/README.md) |
[Næste: VS Code](../04-vscode/README.md).

> [!NOTE]
> Eksemplerne på Java-klienten opretter forbindelse via Streamable HTTP på
> `http://127.0.0.1:8080/mcp`. Java-beregnerserveren forhandler MCP
> `2026-07-28` via moderne discovery uden fallback til ældre funktionalitet.

Indtil videre har du oprettet en server og en klient, der kalder den direkte. I denne
lektion føjer du en stor sprogmodel (LLM) til klienten. Modellen kan
fortolke en anmodning på naturligt sprog og foreslå et MCP-værktøj; klienten
sender derefter værktøjskaldet til serveren. Gennemgå værktøjskald, før du tillader
handlinger med bivirkninger. Løsningerne til Python, TypeScript, .NET, Java og Rust
beder om godkendelse. Brug kun betroede, ikke-destruktive værktøjer i øvelsen.
De undervisningsfragmenter, der følger, indeholder ikke alle disse godkendelseskontroller; brug de
linkede, komplette løsninger i stedet for at kopiere et ubeskyttet fragment.
Prompter, værktøjsdefinitioner og i nogle eksempler værktøjsresultater sendes til
modeludbyderen. Brug ikke følsomme data, og kontrollér udbyderens vilkår og priser.

## Oversigt

Lær, hvordan en klient stiller serverværktøjer til rådighed for en model og håndterer et foreslået
værktøjskald.

## Læringsmål

Når du har gennemført denne lektion, kan du:

- Oprette en klient med en LLM.
- Interagere problemfrit med en MCP-server ved hjælp af en LLM.
- Give slutbrugeren en bedre oplevelse på klientsiden.

## Fremgangsmåde

Sådan interagerer klienten med serveren:

1. Opret forbindelse til serveren, og hent dens værktøjer og deres inputskemaer.
1. Send en brugeranmodning og værktøjsdefinitionerne til modellen.
1. Hvis modellen foreslår et værktøjskald, skal du sende kaldet til serveren.
1. Undersøg resultatet, som serveren returnerer.

## Øvelse: Opret en klient med en LLM

I denne øvelse lærer vi at føje en LLM til vores klient.
Vælg ét sprog, og følg den tilhørende løsningsvejledning for afhængigheder,
kommandoer, forventet funktionsmåde og fejlfinding. Kodestykkerne illustrerer
hvert trin; de er ikke alle selvstændige programmer.

### Konfigurer din modeludbyder

Eksemplerne til TypeScript, .NET og Rust bruger Microsoft Foundry. Eksemplet til
[Python](./solution/python/README.md) bruger en OpenAI-kompatibel
udbyder, og Java-eksemplet nedenfor bruger MiniMax. Konfigurer kun den
udbyder, der kræves til det sprog, du har valgt.

Til TypeScript, .NET eller Rust skal du oprette en Microsoft Foundry-ressource,
implementere en aktiv model såsom `gpt-5.1`og angive disse miljøvariabler:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

Brug implementeringsnavnet i API-kald. Det kan være forskelligt fra modellens
navn. Se
[Microsoft Foundrys tidsplan for udfasning af modeller](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
før du vælger en model.

GitHub Models blev udfaset den 30. juli 2026.

### -1- Opret forbindelse til serveren

Lad os først oprette vores klient:

#### TypeScript

Brug den [kørbare TypeScript-løsning](solution/typescript/README.md) med Node.js 26.14.0. Den bruger `@modelcontextprotocol/client@2.4.0` og fastlåser moderne discovery:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

Brug [løsningsvejledningen til Python](./solution/python/README.md) til at installere
afhængigheder, konfigurere udbyderen og køre den komplette klient.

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

I den foregående kode har vi:

- Importeret de nødvendige biblioteker til MCP
- Oprettet en klient

#### .NET

Brug [løsningsvejledningen til .NET](./solution/dotnet/README.md) til at bygge
serveren og klienten, før du kører eksemplet.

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

Start beregnerserveren som beskrevet i
[løsningsvejledningen til Java](./solution/java/README.md).

Først skal du føje LangChain4j-afhængighederne til din `pom.xml` fil. Føj disse afhængigheder til for at aktivere MCP-integration og den OpenAI-kompatible MiniMax-API:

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

Angiv din MiniMax-API-nøgle og eventuelt slutpunktet og modellen.
Standardmodellen er `MiniMax-M3.1-Flash`; brug `MiniMax-M3` til den anden
aktuelle model. Udtrykkeligt angivne ældre eller brugerdefinerede `MINIMAX_MODEL_ID` værdier videregives
uændret; tilgængeligheden afhænger af dit slutpunkt. Hvis `OPENAI_BASE_URL`
ikke er angivet, `MINIMAX_REGION` understøtter `global_en` og `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

Hvis du vil vælge slutpunkt efter region i stedet, skal du udelade `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

Opret derefter din Java-klientklasse:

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

I den foregående kode har vi:

- **Tilføjet LangChain4j-afhængigheder**: Påkrævet til MCP-integration og den OpenAI-kompatible MiniMax-API
- **Importeret LangChain4j-bibliotekerne**: Til MCP-integration og funktionalitet til OpenAI-chatmodeller
- **Oprettet en `ChatModel`**: Konfigureret til at bruge MiniMax med din MiniMax-API-nøgle, dit slutpunkt og et understøttet model-id
- **Konfigureret HTTP-transport**: Opret forbindelse til MCP-serveren på `http://127.0.0.1:8080/mcp` ved hjælp af Streamable HTTP.
- **Oprettet en MCP-klient**: Den håndterer kommunikationen med serveren
- **Brugt LangChain4js indbyggede MCP-understøttelse**: Hvilket forenkler integrationen mellem LLM'er og MCP-servere

#### Rust

Den medfølgende [Rust-løsning](./solution/rust/README.md) starter
[Rust-eksemplet first-server](../01-first-server/solution/rust/README.md) som en
underproces. Projektet indeholder allerede disse afhængigheder:

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> Der findes ikke et officielt Rust-bibliotek til OpenAI, men `async-openai` craten [er et fællesskabsvedligeholdt bibliotek](https://docs.rs/async-openai/latest/async_openai/) som bruges ofte.

Åbn `src/main.rs` filen, og erstat dens indhold med følgende kode:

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

Denne kode konfigurerer et Rust-program, der opretter forbindelse til en MCP-server og en
Microsoft Foundry-modelimplementering til LLM-interaktioner.

> [!IMPORTANT]
> Angiv `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`og
> `AZURE_OPENAI_DEPLOYMENT` før du kører programmet.

Godt. Lad os som næste trin hente serverens funktioner.

### -2- Hent serverens funktioner

Nu opretter vi forbindelse til serveren og beder om dens funktioner:

#### TypeScript

Hent de komplette værktøjsskemaer. Send ikke kun deres `properties` til modellen:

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

Her er det, vi tilføjede:

- Viste ressourcer og værktøjer og udskrev dem. For værktøjerne viser vi også `input_schema` (værktøjets `inputSchema` i MCP-protokollen,) som vi bruger senere.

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

I den foregående kode har vi:

- Hentet de tilgængelige værktøjer fra MCP-serveren
- For hvert værktøj hentet navn, beskrivelse og dets skema. Det sidste skal vi bruge om lidt til at kalde værktøjerne.

#### Java

Dette undervisningsfragment beder ikke om godkendelse. Den
[Java-løsning](./solution/java/README.md) indpakker udbyderen for at kræve
godkendelse, før et værktøj foreslået af modellen udføres.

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

I den foregående kode har vi:

- Oprettet en `McpToolProvider` der automatisk finder og registrerer alle værktøjer fra MCP-serveren
- Værktøjsudbyderen håndterer internt konverteringen mellem MCP-værktøjsskemaer og LangChain4js værktøjsformat
- Denne fremgangsmåde abstraherer den manuelle proces med at hente værktøjer og konvertere dem

#### Rust

Værktøjer hentes fra MCP-serveren ved hjælp af metoden `list_tools` . I din `main` funktion skal du tilføje følgende kode efter opsætning af MCP-klienten:

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -3- Konvertér serverens funktioner til LLM-værktøjer

Når serverens funktioner er hentet, skal vi konvertere dem til et format, som LLM'en forstår. Derefter kan vi stille disse funktioner til rådighed som værktøjer for vores LLM.

#### TypeScript

Videregiv hele MCP- `inputSchema` som argument til modellens funktion `parameters`. Bevar `type`, `properties`, `required`og eventuelle indlejrede begrænsninger intakte:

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

1. Lad os først oprette følgende konverteringsfunktion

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

    I funktionen ovenfor `convert_to_llm_tools` konverterer vi et svar fra et MCP-værktøj til et format, som LLM'en kan forstå.

2. Lad os derefter opdatere klientkoden, så den bruger denne funktion, sådan her:

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    Her tilføjer vi et kald til `convert_to_llm_tool` for at konvertere svaret fra MCP-værktøjet til noget, vi senere kan give til LLM'en.

#### .NET

1. Lad os tilføje kode, der konverterer svaret fra MCP-værktøjet til noget, LLM'en kan forstå

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

I den foregående kode har vi:

- Oprettet en funktion `ConvertFrom` der tager navn, beskrivelse og inputskema som argumenter.
- Oprettet en OpenAI `ChatTool` ud fra MCP-værktøjets JSON-skema.

2. Lad os se, hvordan vi kan opdatere eksisterende kode, så den bruger funktionen ovenfor:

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

I den foregående kode har vi:

- Opdateret funktionen, så den konverterer svaret fra MCP-værktøjet til et LLM-værktøj. Lad os fremhæve den kode, vi tilføjede:

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

Videregiv hele `Tool.JsonSchema` til `ConvertFrom`, inklusive `type`, `properties`og `required`. Hvis du kun videregiver `properties` går valideringsbegrænsninger tabt. Den lokale modeltestopsætning kontrollerer det komplette skema.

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

I den foregående kode har vi:

- Defineret en enkel `Bot` grænseflade til interaktioner på naturligt sprog
- Brugt LangChain4js `AiServices` til automatisk at knytte LLM'en til MCP-værktøjsudbyderen
- Frameworket håndterer automatisk konvertering af værktøjsskemaer og funktionskald i baggrunden
- Denne fremgangsmåde eliminerer manuel konvertering af værktøjer – LangChain4j håndterer hele den komplekse proces med at konvertere MCP-værktøjer til et LLM-kompatibelt format

#### Rust

For at konvertere svaret fra MCP-værktøjet til et format, som LLM'en kan forstå, tilføjer vi en hjælpefunktion, der formaterer listen over værktøjer. Tilføj følgende kode i din `main.rs` fil under `main` funktionen. Den kaldes, når der sendes anmodninger til LLM'en:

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

Godt, nu er vi klar til at håndtere brugeranmodninger. Lad os tage fat på det næste.

### -4- Håndter brugeranmodninger

I denne del af koden håndterer vi brugeranmodninger.

#### TypeScript

Den [TypeScript-løsning](./solution/typescript/README.md) validerer og beder om
godkendelse af argumenter fra modellen. Det følgende undervisningsfragment
kalder værktøjer automatisk; brug det ikke med værktøjer, der kan have bivirkninger. Kør
`npm test` til en lokal modeltestopsætning; livekald til Azure OpenAI kræver
legitimationsoplysninger og er ikke dækket af denne test.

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

1. Lad os tilføje de imports, der skal bruges til at kalde en LLM

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. Lad os derefter tilføje funktionen, der kalder LLM'en. Dette undervisningsfragment
    udfører kald automatisk;
    [Python-løsningen](./solution/python/README.md) kræver i stedet godkendelse.
    Dette eksempel bruger den
    aktive `gpt-5.1` model. Se
    [Microsoft Foundrys tidsplan for udfasning af modeller](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    når du vælger en model til dit program.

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

    I den foregående kode har vi:

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. Sidste trin: Lad os opdatere hovedkoden:

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    Sådan, det var sidste trin. I koden ovenfor:

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

Følgende undervisningsfragmenter udfører foreslåede værktøjer uden godkendelse.
Brug [.NET-løsningen](./solution/dotnet/README.md) til at gennemgå og godkende
værktøjets navn og argumenter før udførelsen.

1. Lad os se på noget kode, der sender en promptanmodning til en LLM:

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

    I den foregående kode har vi:

    - Fetched tools from the MCP server, `var tools = await GetMcpTools()`.
    - Defined a user prompt `userMessage`.
    - Constructor an options object specifying model and tools.
    - Made a request towards the LLM.

2. Lad os tage det sidste trin og se, om LLM'en mener, at vi skal kalde en funktion:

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

    I den foregående kode har vi:

    - Looped through a list of function calls.
    - For each tool call, parse out name and arguments and call the tool on the MCP server using the MCP client. Finally we print the results.

Her er hele koden:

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

I den foregående kode har vi:

- Brugt enkle prompts i naturligt sprog til at interagere med MCP-serverens værktøjer
- LangChain4j-rammeværket håndterer automatisk:
  - Konvertering af brugerprompts til værktøjskald efter behov
  - Kald af de relevante MCP-værktøjer baseret på LLM'ens beslutning
  - Håndtering af samtaleforløbet mellem LLM'en og MCP-serveren
- Metoden `bot.chat()` returnerer svar i naturligt sprog, som kan indeholde resultater fra kørsler af MCP-værktøjer
- Denne fremgangsmåde giver en problemfri brugeroplevelse, hvor brugerne ikke behøver at kende til den underliggende MCP-implementering

Se den komplette klient, herunder `Bot` grænsefladen, i
[Java-løsningsvejledningen](./solution/java/README.md).

#### Rust

Det er her, det meste af arbejdet foregår. Vi kalder LLM'en med den indledende brugerprompt og behandler derefter svaret for at se, om der skal kaldes værktøjer. Hvis det er tilfældet, kalder vi værktøjerne og fortsætter samtalen med LLM'en, indtil der ikke er flere værktøjskald, og vi har et endeligt svar.

Følgende undervisningsfragment udfører foreslåede værktøjer uden godkendelse.
Brug [Rust-løsningen](./solution/rust/README.md) til at gennemgå og godkende
værktøjets navn og argumenter før udførelsen.

Vi kommer til at foretage flere kald til LLM'en, så lad os definere en funktion, der håndterer LLM-kaldet. Føj følgende funktion til din `main.rs` fil:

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

Denne funktion tager LLM-klienten, en liste over meddelelser (herunder brugerprompten), værktøjer fra MCP-serveren og sender en anmodning til LLM'en, hvorefter den returnerer svaret.

Svaret fra LLM'en indeholder en matrix med `choices`. Vi skal behandle resultatet for at se, om der findes `tool_calls` . Det fortæller os, at LLM'en anmoder om, at et bestemt værktøj kaldes med argumenter. Føj følgende kode til bunden af din `main.rs` fil for at definere en funktion, der håndterer LLM-svaret:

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

Hvis `tool_calls` findes, udtrækker den oplysningerne om værktøjet, kalder MCP-serveren med værktøjsanmodningen og føjer resultaterne til samtalens meddelelser. Derefter fortsætter den samtalen med LLM'en, og meddelelserne opdateres med assistentens svar og resultaterne fra værktøjskaldene.

For at udtrække de oplysninger om værktøjskald, som LLM'en returnerer til MCP-kald, tilføjer vi endnu en hjælpefunktion, der udtrækker alt det nødvendige for at foretage kaldet. Føj følgende kode til bunden af din `main.rs` fil:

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

Når alle brikkerne er på plads, kan vi nu håndtere den indledende brugerprompt og kalde LLM'en. Opdater din `main` funktion, så den indeholder følgende kode:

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

Dette sender den indledende brugerprompt til LLM'en med en anmodning om at summere to tal og behandler svaret for dynamisk at håndtere værktøjskald.

Flot klaret!

## Opgave

Tag koden fra øvelsen, og udvid serveren med flere værktøjer. Opret derefter en klient med en LLM, som i øvelsen, og afprøv den med forskellige prompts for at sikre, at alle serverens værktøjer kaldes dynamisk. Med denne måde at bygge en klient på får slutbrugeren en god brugeroplevelse, fordi vedkommende kan bruge prompts i stedet for præcise klientkommandoer og ikke behøver at vide, at der kaldes en MCP-server.

## Løsning

[Løsning](./solution/README.md)

## Vigtigste pointer

- Når du føjer en LLM til din klient, får brugerne en bedre måde at interagere med MCP-servere på.
- Du skal konvertere svaret fra MCP-serveren til noget, LLM'en kan forstå.

## Tjek din forståelse

Udfører modellen MCP-værktøjet direkte? Nej. Klienten modtager
modellens valg af værktøj og kalder serveren. Nogle klienter returnerer resultatet til
modellen; TypeScript- og .NET-eksemplerne udskriver det i stedet.

## Eksempler

- [Java-beregner](../samples/java/calculator/README.md)
- [.NET-beregner](../../../../03-GettingStarted/samples/csharp)
- [JavaScript-beregner](../samples/javascript/README.md)
- [TypeScript-beregner](../samples/typescript/README.md)
- [Python-beregner](../../../../03-GettingStarted/samples/python)
- [Rust-beregner](../../../../03-GettingStarted/samples/rust)

## Yderligere ressourcer

## Hvad er det næste?

- Næste: [Brug af en server med Visual Studio Code](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->