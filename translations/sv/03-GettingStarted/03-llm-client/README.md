# Skapa en klient med LLM

Den här lektionen följer [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Nybörjare. **Beräknad tid:** 45–90 minuter, exklusive installation
och tjänsteprovisionering. **Förkunskaper:** [Skapa en klient](../02-client/README.md).
Vissa exempel kräver en extern modelltjänst och autentiseringsuppgifter.

**Lärstig:** [Föregående: Skapa en klient](../02-client/README.md) |
[Nästa: VS Code](../04-vscode/README.md).

> [!NOTE]
> Java-exemplen ansluter via Streamable HTTP på
> `http://127.0.0.1:8080/mcp`. Java-kalkylatorservern förhandlar om MCP
> `2026-07-28` via modern upptäckt utan reservlösning för äldre versioner.

Hittills har du skapat en server och en klient som anropar den direkt. I den här
lektionen lägger du till en stor språkmodell (LLM) i klienten. Modellen kan
tolka en förfrågan på naturligt språk och föreslå ett MCP-verktyg. Klienten
skickar sedan verktygsanropet till servern. Granska verktygsanrop innan du tillåter
åtgärder som har sidoeffekter. Lösningarna i Python, TypeScript, .NET, Java och Rust
ber om godkännande. Använd bara betrodda, icke-destruktiva verktyg i övningen.
Undervisningsfragmenten nedan innehåller inte alla dessa godkännandekontroller. Använd de
länkade kompletta lösningarna i stället för att kopiera ett oskyddat fragment.
Prompter, verktygsdefinitioner och, i vissa exempel, verktygsresultat skickas till
modellleverantören. Använd inte känsliga data och kontrollera leverantörens villkor och kostnader.

## Översikt

Lär dig hur en klient erbjuder serververktyg till en modell och hanterar ett föreslaget
verktygsanrop.

## Lärandemål

När lektionen är slut kommer du att kunna:

- Skapa en klient med en LLM.
- Interagera sömlöst med en MCP-server med hjälp av en LLM.
- Erbjuda en bättre användarupplevelse på klientsidan.

## Tillvägagångssätt

Så här kommer klienten att interagera med servern:

1. Anslut till servern och lista dess verktyg och deras indatascheman.
1. Skicka en användarförfrågan och verktygsdefinitionerna till modellen.
1. Om modellen föreslår ett verktygsanrop skickar du anropet till servern.
1. Granska resultatet som servern returnerar.

## Övning: Skapa en klient med en LLM

I den här övningen lär vi oss att lägga till en LLM i klienten.
Välj ett språk och följ den länkade lösningsguiden för beroenden,
kommandon, förväntat beteende och felsökning. Kodavsnitten illustrerar
varje steg; de är inte alla fristående program.

### Konfigurera modellleverantören

Exemplen i TypeScript, .NET och Rust använder Microsoft Foundry. Exemplet i
[Python](./solution/python/README.md) använder en OpenAI-kompatibel
leverantör, och Java-exemplet nedan använder MiniMax. Konfigurera endast den
leverantör som krävs för det språk du har valt.

För TypeScript, .NET eller Rust skapar du en Microsoft Foundry-resurs,
distribuerar en aktiv modell, till exempel `gpt-5.1`, och anger dessa miljövariabler:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

Använd distributionsnamnet i API-anrop. Det kan skilja sig från modellens
namn. Läs igenom
[Microsoft Foundrys schema för modellavveckling](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
innan du väljer modell.

GitHub Models avvecklades den 30 juli 2026.

### -1- Anslut till servern

Vi börjar med att skapa klienten:

#### TypeScript

Använd den [körbara TypeScript-lösningen](solution/typescript/README.md) med Node.js 26.14.0. Den använder `@modelcontextprotocol/client@2.4.0` och låser fast modern upptäckt:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

Använd [Python-lösningsguiden](./solution/python/README.md) för att installera
beroenden, konfigurera leverantören och köra den kompletta klienten.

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

I föregående kod har vi:

- Importerat de bibliotek som behövs för MCP
- Skapat en klient

#### .NET

Använd [.NET-lösningsguiden](./solution/dotnet/README.md) för att bygga
servern och klienten innan du kör exemplet.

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

Starta kalkylatorservern enligt beskrivningen i
[Java-lösningsguiden](./solution/java/README.md).

Först behöver du lägga till LangChain4j-beroendena i din `pom.xml` fil. Lägg till dessa beroenden för att aktivera MCP-integrering och det OpenAI-kompatibla MiniMax-API:et:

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

Ange din MiniMax-API-nyckel och, om du vill, slutpunkten och modellen.
Standardmodellen är `MiniMax-M3.1-Flash`. Använd `MiniMax-M3` för den andra
aktuella modellen. Uttryckliga äldre värden eller anpassade `MINIMAX_MODEL_ID` värden skickas
vidare oförändrade. Tillgängligheten beror på din slutpunkt. Om `OPENAI_BASE_URL`
inte är inställt `MINIMAX_REGION` stöder `global_en` och `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

Om du i stället vill välja slutpunkt efter region utelämnar du `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

Skapa sedan Java-klassen för klienten:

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

I föregående kod har vi:

- **Lagt till LangChain4j-beroenden**: Krävs för MCP-integrering och det OpenAI-kompatibla MiniMax-API:et
- **Importerat LangChain4j-biblioteken**: För MCP-integrering och funktionalitet för OpenAI-chattmodellen
- **Skapat en `ChatModel`**: Konfigurerad för att använda MiniMax med din MiniMax-API-nyckel, slutpunkt och ett modell-ID som stöds
- **Konfigurerat HTTP-transport**: Ansluter till MCP-servern på `http://127.0.0.1:8080/mcp` med Streamable HTTP.
- **Skapat en MCP-klient**: Som hanterar kommunikationen med servern
- **Använt LangChain4j:s inbyggda MCP-stöd**: Vilket förenklar integreringen mellan LLM:er och MCP-servrar

#### Rust

Den incheckade [Rust-lösningen](./solution/rust/README.md) startar
[Rust-exemplet first-server](../01-first-server/solution/rust/README.md) som en
underprocess. Projektet innehåller redan dessa beroenden:

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> Det finns inget officiellt Rust-bibliotek för OpenAI, men `async-openai` cratet [är ett bibliotek som underhålls av communityn](https://docs.rs/async-openai/latest/async_openai/) och används ofta.

Öppna `src/main.rs` filen och ersätt innehållet med följande kod:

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

Den här koden konfigurerar ett Rust-program som ansluter till en MCP-server och en
Microsoft Foundry-modell från en distribution för LLM-interaktioner.

> [!IMPORTANT]
> Ange `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`, och
> `AZURE_OPENAI_DEPLOYMENT` innan du kör programmet.

Bra, i nästa steg listar vi serverns funktioner.

### -2- Lista serverfunktioner

Nu ansluter vi till servern och frågar efter dess funktioner:

#### TypeScript

Hämta fullständiga verktygsscheman. Skicka inte bara deras `properties` till modellen:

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

Här är vad vi lade till:

- Listade resurser och verktyg och skrev ut dem. För verktyg listar vi även `input_schema` (verktygets `inputSchema` i MCP-protokollet) som vi använder senare.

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

I föregående kod har vi:

- Listat verktygen som är tillgängliga på MCP-servern
- För varje verktyg listat namn, beskrivning och schema. Det sistnämnda använder vi strax för att anropa verktygen.

#### Java

Det här undervisningsfragmentet ber inte om godkännande. Den
[Java-lösningen](./solution/java/README.md) omsluter leverantören för att kräva
godkännande innan ett verktyg som föreslagits av modellen körs.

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

I föregående kod har vi:

- Skapat en `McpToolProvider` som automatiskt identifierar och registrerar alla verktyg från MCP-servern
- Verktygsleverantören hanterar internt konverteringen mellan MCP-verktygsscheman och LangChain4j:s verktygsformat
- Den här metoden abstraherar bort manuell verktygslistning och konvertering

#### Rust

Verktyg från MCP-servern hämtas med `list_tools` metoden. I din `main` funktion lägger du till följande kod efter att MCP-klienten har konfigurerats:

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -3- Konvertera serverfunktioner till LLM-verktyg

Nästa steg efter att serverfunktionerna har listats är att konvertera dem till ett format som LLM:en förstår. När vi har gjort det kan vi tillhandahålla dessa funktioner som verktyg till LLM:en.

#### TypeScript

Skicka hela MCP- `inputSchema` som modellfunktionens `parameters`. Behåll `type`, `properties`, `required`och eventuella kapslade begränsningar oförändrade:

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

1. Först skapar vi följande konverteringsfunktion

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

    I funktionen ovan `convert_to_llm_tools` tar vi ett MCP-verktygssvar och konverterar det till ett format som LLM:en kan förstå.

2. Uppdatera sedan klientkoden så att den använder funktionen, så här:

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    Här lägger vi till ett anrop till `convert_to_llm_tool` för att konvertera MCP-verktygssvaret till något vi senare kan skicka till LLM:en.

#### .NET

1. Lägg till kod för att konvertera MCP-verktygssvaret till något som LLM:en kan förstå

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

I föregående kod har vi:

- Skapat en funktion `ConvertFrom` som tar emot namn, beskrivning och indataschema.
- Skapat ett OpenAI- `ChatTool` från MCP-verktygets JSON-schema.

2. Nu ska vi se hur vi kan uppdatera befintlig kod för att använda funktionen ovan:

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

I föregående kod har vi:

- Uppdaterat funktionen för att konvertera MCP-verktygssvaret till ett LLM-verktyg. Här är koden vi lade till:

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

Skickat hela `Tool.JsonSchema` till `ConvertFrom`, inklusive `type`, `properties`och `required`. Om endast `properties` skickas går valideringsbegränsningarna förlorade. Den lokala modellfixturen verifierar hela schemat.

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

I föregående kod har vi:

- Definierat ett enkelt `Bot` gränssnitt för interaktioner på naturligt språk
- Använt LangChain4j:s `AiServices` för att automatiskt koppla LLM:en till MCP-verktygsleverantören
- Ramverket hanterar automatiskt konvertering av verktygsscheman och funktionsanrop i bakgrunden
- Den här metoden eliminerar manuell verktygskonvertering – LangChain4j hanterar all komplexitet när MCP-verktyg konverteras till ett LLM-kompatibelt format

#### Rust

För att konvertera MCP-verktygssvaret till ett format som LLM:en kan förstå lägger vi till en hjälpfunktion som formaterar verktygslistan. Lägg till följande kod i din `main.rs` fil, nedanför `main` funktionen. Den anropas när förfrågningar skickas till LLM:en:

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

Bra, nu har vi konfigurerat hanteringen av användarförfrågningar. Då tar vi itu med det härnäst.

### -4- Hantera användarens promptförfrågan

I den här delen av koden hanterar vi användarförfrågningar.

#### TypeScript

Den [TypeScript-lösningen](./solution/typescript/README.md) validerar och ber om
godkännande för argument som modellen tillhandahåller. Följande undervisningsfragment
anropar verktyg automatiskt. Använd det inte med verktyg som har sidoeffekter. Kör
`npm test` för en lokal modellfixtur. Direkta Azure OpenAI-anrop kräver
autentiseringsuppgifter och omfattas inte av det testet.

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

1. Lägg till några importer som behövs för att anropa en LLM

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. Lägg sedan till funktionen som anropar LLM:en. Det här undervisningsfragmentet
    kör anrop automatiskt;
    [Python-lösningen](./solution/python/README.md) kräver i stället godkännande.
    Det här exemplet använder den
    aktiva `gpt-5.1` modellen. Kontrollera
    [Microsoft Foundrys schema för modellavveckling](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    när du väljer en modell för ditt program.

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

    I föregående kod har vi:

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. Sista steget, låt oss uppdatera huvudkoden:

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    Där, det var sista steget. I koden ovan:

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

Följande kodavsnitt kör föreslagna verktyg utan godkännande.
Använd [.NET-lösningen](./solution/dotnet/README.md) för att granska och godkänna
verktygsnamnet och argumenten före körning.

1. Låt oss visa lite kod för att göra en LLM-promptbegäran:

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

    I föregående kod har vi:

    - Fetched tools from the MCP server, `var tools = await GetMcpTools()`.
    - Defined a user prompt `userMessage`.
    - Constructor an options object specifying model and tools.
    - Made a request towards the LLM.

2. Ett sista steg: låt oss se om LLM:en tycker att vi ska anropa en funktion:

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

    I föregående kod har vi:

    - Looped through a list of function calls.
    - For each tool call, parse out name and arguments and call the tool on the MCP server using the MCP client. Finally we print the results.

Här är hela koden:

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

I föregående kod har vi:

- Använt enkla naturliga språkprompter för att interagera med MCP-serverns verktyg
- LangChain4j-ramverket hanterar automatiskt:
  - Konvertering av användarprompter till verktygsanrop vid behov
  - Anrop av lämpliga MCP-verktyg baserat på LLM:ens beslut
  - Hantering av konversationsflödet mellan LLM:en och MCP-servern
- Metoden `bot.chat()` returnerar naturliga språksvar som kan innehålla resultat från körningar av MCP-verktyg
- Detta tillvägagångssätt ger en smidig användarupplevelse där användarna inte behöver känna till den underliggande MCP-implementeringen

För den fullständiga klienten, inklusive `Bot` gränssnittet, se
[Java-lösningsguiden](./solution/java/README.md).

#### Rust

Här sker det mesta av arbetet. Vi anropar LLM:en med den första användarprompten och bearbetar sedan svaret för att se om några verktyg behöver anropas. I så fall anropar vi dessa verktyg och fortsätter konversationen med LLM:en tills inga fler verktygsanrop behövs och vi har ett slutligt svar.

Följande kodavsnitt kör föreslagna verktyg utan godkännande.
Använd [Rust-lösningen](./solution/rust/README.md) för att granska och godkänna
verktygsnamnet och argumenten före körning.

Vi kommer att göra flera anrop till LLM:en, så låt oss definiera en funktion som hanterar LLM-anropet. Lägg till följande funktion i din `main.rs` fil:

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

Den här funktionen tar LLM-klienten, en lista med meddelanden (inklusive användarprompten), verktyg från MCP-servern och skickar en begäran till LLM:en, som returnerar svaret.

Svaret från LLM:en innehåller en array med `choices`. Vi behöver bearbeta resultatet för att se om några `tool_calls` finns. Detta talar om för oss att LLM:en begär att ett visst verktyg ska anropas med argument. Lägg till följande kod längst ned i din `main.rs` fil för att definiera en funktion som hanterar LLM-svaret:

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

Om `tool_calls` finns extraheras verktygsinformationen, MCP-servern anropas med verktygsbegäran och resultaten läggs till i konversationsmeddelandena. Därefter fortsätter konversationen med LLM:en och meddelandena uppdateras med assistentens svar och resultaten från verktygsanropet.

För att extrahera information om verktygsanrop som LLM:en returnerar för MCP-anrop lägger vi till ytterligare en hjälpfunktion som extraherar allt som behövs för att göra anropet. Lägg till följande kod längst ned i din `main.rs` fil:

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

När alla delar är på plats kan vi nu hantera den första användarprompten och anropa LLM:en. Uppdatera din `main` funktion så att den innehåller följande kod:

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

Detta frågar LLM:en med den första användarprompten, där den ber om summan av två tal, och bearbetar svaret för att hantera verktygsanrop dynamiskt.

Bra, du klarade det!

## Uppgift

Ta koden från övningen och bygg ut servern med några fler verktyg. Skapa sedan en klient med en LLM, som i övningen, och testa den med olika prompter för att säkerställa att alla serverns verktyg anropas dynamiskt. Med det här sättet att bygga en klient får slutanvändaren en bra användarupplevelse, eftersom hen kan använda prompter i stället för exakta klientkommandon och inte behöver veta att någon MCP-server anropas.

## Lösning

[Lösning](./solution/README.md)

## Viktiga slutsatser

- Att lägga till en LLM i klienten ger användarna ett bättre sätt att interagera med MCP-servrar.
- Du behöver omvandla svaret från MCP-servern till något som LLM:en kan förstå.

## Kontrollera dina kunskaper

Kör modellen MCP-verktyget direkt? Nej. Klienten tar emot modellens
val av verktyg och anropar servern. Vissa klienter returnerar resultatet till
modellen; TypeScript- och .NET-exemplen skriver ut det i stället.

## Exempel

- [Java-kalkylator](../samples/java/calculator/README.md)
- [.NET-kalkylator](../../../../03-GettingStarted/samples/csharp)
- [JavaScript-kalkylator](../samples/javascript/README.md)
- [TypeScript-kalkylator](../samples/typescript/README.md)
- [Python-kalkylator](../../../../03-GettingStarted/samples/python)
- [Rust-kalkylator](../../../../03-GettingStarted/samples/rust)

## Ytterligare resurser

## Vad händer härnäst

- Nästa: [Använda en server med Visual Studio Code](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->