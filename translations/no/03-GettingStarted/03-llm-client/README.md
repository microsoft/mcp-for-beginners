# Opprette en klient med LLM

Denne leksjonen tar utgangspunkt i [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Nybegynner. **Anslått tidsbruk:** 45–90 minutter, oppsett ikke medregnet
og klargjøring av tjenesten. **Forutsetning:** [Opprett en klient](../02-client/README.md).
Noen eksempler krever en ekstern modeltjeneste og legitimasjon.

**Læringsløp:** [Forrige: Opprett en klient](../02-client/README.md) |
[Neste: VS Code](../04-vscode/README.md).

> [!NOTE]
> Eksemplene for Java-klienten kobler til via Streamable HTTP på
> `http://127.0.0.1:8080/mcp`. Java-kalkulatorserveren forhandler om MCP
> `2026-07-28` gjennom moderne oppdagelse uten eldre reservealternativ.

Så langt har du opprettet en server og en klient som kaller den direkte. I denne
leksjonen legger du til en stor språkmodell (LLM) i klienten. Modellen kan
tolke en forespørsel på naturlig språk og foreslå et MCP-verktøy; klienten
sender deretter verktøykallet til serveren. Gå gjennom verktøykall før du tillater
operasjoner med bivirkninger. Python-, TypeScript-, .NET-, Java- og Rust-
løsningene ber om godkjenning. Bruk bare pålitelige, ikke-destruktive verktøy i øvelsen.
De pedagogiske kodefragmentene nedenfor har ikke alle disse godkjenningskontrollene; bruk de
lenkede, fullstendige løsningene i stedet for å kopiere et ubeskyttet kodefragment.
Spørsmål, verktøydefinisjoner og, i noen eksempler, verktøyresultater sendes til
modelltilbyderen. Ikke bruk sensitive data, og sjekk vilkårene og kostnadene.

## Oversikt

Lær hvordan en klient tilbyr serververktøy til en modell og håndterer et foreslått
verktøykall.

## Læringsmål

Når du er ferdig med denne leksjonen, kan du:

- Opprette en klient med en LLM.
- Samhandle sømløst med en MCP-server ved hjelp av en LLM.
- Gi sluttbrukeren en bedre opplevelse på klientsiden.

## Fremgangsmåte

Slik samhandler klienten med serveren:

1. Koble til serveren og vis verktøyene og inndataskjemaene deres.
1. Send en brukerforespørsel og verktøydefinisjonene til modellen.
1. Hvis modellen foreslår et verktøykall, sender du kallet til serveren.
1. Undersøk resultatet som serveren returnerer.

## Øvelse: Opprette en klient med en LLM

I denne øvelsen lærer vi å legge til en LLM i klienten vår.
Velg ett språk og følg den tilhørende løsningsveiledningen for avhengigheter,
kommandoer, forventet virkemåte og feilsøking. Kodeutdragene viser
hvert trinn; de er ikke alle frittstående programmer.

### Konfigurer modelltilbyderen

Eksemplene for TypeScript, .NET og Rust bruker Microsoft Foundry. Det
[Python-eksemplet](./solution/python/README.md) bruker en OpenAI-kompatibel
tilbyder, og Java-eksemplet nedenfor bruker MiniMax. Konfigurer bare
tilbyderen som kreves for språket du har valgt.

For TypeScript, .NET eller Rust oppretter du en Microsoft Foundry-ressurs,
distribuerer en aktiv modell, for eksempel `gpt-5.1`, og angir disse miljøvariablene:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

Bruk distribusjonsnavnet i API-kall. Det kan være forskjellig fra det underliggende modellnavnet.
Se gjennom
[Microsoft Foundrys tidsplan for utfasing av modeller](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
før du velger en modell.

GitHub Models ble avviklet 30. juli 2026.

### -1- Koble til serveren

La oss først opprette klienten:

#### TypeScript

Bruk den [kjørbare TypeScript-løsningen](solution/typescript/README.md) med Node.js 26.14.0. Den bruker `@modelcontextprotocol/client@2.4.0` og låser til moderne oppdagelse:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

Bruk [Python-løsningsveiledningen](./solution/python/README.md) for å installere
avhengighetene, konfigurere tilbyderen og kjøre den fullstendige klienten.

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

I koden ovenfor har vi:

- Importert de nødvendige bibliotekene for MCP
- Opprettet en klient

#### .NET

Bruk [.NET-løsningsveiledningen](./solution/dotnet/README.md) for å bygge
serveren og klienten før du kjører eksemplet.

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

Start kalkulatorserveren som beskrevet i
[Java-løsningsveiledningen](./solution/java/README.md).

Først må du legge til LangChain4j-avhengighetene i `pom.xml` filen. Legg til disse avhengighetene for å aktivere MCP-integrasjon og det OpenAI-kompatible MiniMax-API-et:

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

Angi MiniMax API-nøkkelen din og eventuelt endepunktet og modellen.
Standardmodellen er `MiniMax-M3.1-Flash`; bruk `MiniMax-M3` for den andre
gjeldende modellen. Eksplisitte eldre eller egendefinerte `MINIMAX_MODEL_ID` verdier sendes videre
uendret; tilgjengeligheten avhenger av endepunktet ditt. Hvis `OPENAI_BASE_URL`
ikke er angitt, `MINIMAX_REGION` støtter `global_en` og `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

Hvis du vil velge endepunkt etter region i stedet, utelater du `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

Opprett deretter Java-klassen for klienten:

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

I koden ovenfor har vi:

- **Lagt til LangChain4j-avhengigheter**: Påkrevd for MCP-integrasjon og det OpenAI-kompatible MiniMax-API-et
- **Importert LangChain4j-bibliotekene**: For MCP-integrasjon og funksjonalitet for OpenAI-chatmodellen
- **Opprettet en `ChatModel`**: Konfigurert til å bruke MiniMax med MiniMax API-nøkkelen, endepunktet og en støttet modell-ID
- **Konfigurert HTTP-transport**: Kobler til MCP-serveren på `http://127.0.0.1:8080/mcp` med Streamable HTTP.
- **Opprettet en MCP-klient**: Som håndterer kommunikasjonen med serveren
- **Brukt den innebygde MCP-støtten i LangChain4j**: Som forenkler integrasjonen mellom LLM-er og MCP-servere

#### Rust

Den inkluderte [Rust-løsningen](./solution/rust/README.md) starter
[Rust-eksemplet first-server](../01-first-server/solution/rust/README.md) som en
underprosess. Prosjektet inneholder allerede disse avhengighetene:

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> Det finnes ikke noe offisielt Rust-bibliotek for OpenAI, men `async-openai` pakken [er et fellesskapsvedlikeholdt bibliotek](https://docs.rs/async-openai/latest/async_openai/) som er mye brukt.

Åpne `src/main.rs` filen, og erstatt innholdet med følgende kode:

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

Denne koden setter opp et Rust-program som kobler til en MCP-server og en
Microsoft Foundry-modellutrulling for LLM-interaksjoner.

> [!IMPORTANT]
> Angi `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`, og
> `AZURE_OPENAI_DEPLOYMENT` før du kjører programmet.

Flott, som neste trinn skal vi vise funksjonene på serveren.

### -2- Vis serverfunksjoner

Nå kobler vi til serveren og ber om funksjonene den tilbyr:

#### Typescript

Hent fullstendige verktøyskjemaer. Ikke send bare `properties` til modellen:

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

Her er det vi la til:

- Viste ressursene og verktøyene og skrev dem ut. For verktøyene viser vi også `input_schema` (verktøyets `inputSchema` i MCP-protokollen) som vi bruker senere.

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

I koden ovenfor har vi:

- Vist verktøyene som er tilgjengelige på MCP-serveren
- For hvert verktøy viste vi navn, beskrivelse og skjema. Skjemaet bruker vi snart til å kalle verktøyene.

#### Java

Dette pedagogiske kodefragmentet ber ikke om godkjenning. Den
[Java-løsningen](./solution/java/README.md) pakker inn tilbyderen for å kreve
godkjenning før et verktøy foreslått av modellen kjøres.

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

I koden ovenfor har vi:

- Opprettet en `McpToolProvider` som automatisk oppdager og registrerer alle verktøy fra MCP-serveren
- Verktøytilbyderen håndterer internt konverteringen mellom MCP-verktøyskjemaer og LangChain4j-verktøyformatet
- Denne tilnærmingen abstraherer bort den manuelle prosessen med å vise og konvertere verktøy

#### Rust

Verktøy hentes fra MCP-serveren ved hjelp av `list_tools` metoden. I `main` funksjonen din legger du til følgende kode etter at du har satt opp MCP-klienten:

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -3- Konverter serverfunksjoner til LLM-verktøy

Neste trinn etter at vi har vist serverfunksjonene, er å konvertere dem til et format som LLM-en forstår. Når vi har gjort det, kan vi tilby disse funksjonene som verktøy til LLM-en.

#### TypeScript

Send hele MCP- `inputSchema` til modellfunksjonens `parameters`. Behold `type`, `properties`, `required`og eventuelle nestede begrensninger intakte:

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

1. La oss først opprette følgende konverteringsfunksjon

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

    I funksjonen ovenfor `convert_to_llm_tools` tar vi et MCP-verktøysvar og konverterer det til et format som LLM-en kan forstå.

2. Deretter oppdaterer vi klientkoden slik at den bruker denne funksjonen:

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    Her legger vi til et kall til `convert_to_llm_tool` for å konvertere MCP-verktøysvaret til noe vi senere kan sende til LLM-en.

#### .NET

1. La oss legge til kode som konverterer MCP-verktøysvaret til noe LLM-en kan forstå

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

I koden ovenfor har vi:

- Opprettet en funksjon `ConvertFrom` som tar inn navn, beskrivelse og inndataskjema.
- Opprettet en OpenAI `ChatTool` fra MCP-verktøyets JSON-skjema.

2. La oss se hvordan vi kan oppdatere eksisterende kode for å dra nytte av funksjonen ovenfor:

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

I koden ovenfor har vi:

- Oppdatert funksjonen slik at den konverterer MCP-verktøysvaret til et LLM-verktøy. La oss se nærmere på koden vi la til:

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

Send hele `Tool.JsonSchema` til `ConvertFrom`, inkludert `type`, `properties`og `required`. Hvis du bare sender `properties` går valideringsbegrensningene tapt. Den lokale modellfixturen bekrefter at hele skjemaet er med.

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

I koden ovenfor har vi:

- Definert et enkelt `Bot` grensesnitt for interaksjoner på naturlig språk
- Brukt LangChain4js `AiServices` til automatisk å knytte LLM-en til MCP-verktøytilbyderen
- Rammeverket håndterer automatisk konvertering av verktøyskjemaer og funksjonskall i bakgrunnen
- Denne tilnærmingen eliminerer manuell konvertering av verktøy – LangChain4j håndterer all kompleksiteten ved å konvertere MCP-verktøy til et LLM-kompatibelt format

#### Rust

For å konvertere MCP-verktøysvaret til et format som LLM-en kan forstå, legger vi til en hjelpefunksjon som formaterer verktøylisten. Legg til følgende kode i `main.rs` filen, under `main` funksjonen. Denne kalles når vi sender forespørsler til LLM-en:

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

Flott, nå er vi klare til å håndtere brukerforespørsler. La oss ta for oss det neste.

### -4- Håndter brukerforespørsler

I denne delen av koden håndterer vi brukerforespørsler.

#### TypeScript

Den [TypeScript-løsningen](./solution/typescript/README.md) validerer argumenter som er levert av modellen, og ber om
godkjenning. Det følgende pedagogiske kodefragmentet
kaller verktøy automatisk; ikke bruk det med verktøy som kan ha bivirkninger. Kjør
`npm test` for en lokal modellfixtur; direkte Azure OpenAI-kall krever
legitimasjon og dekkes ikke av denne testen.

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

1. La oss legge til noen importer som trengs for å kalle en LLM

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. Deretter legger vi til funksjonen som kaller LLM-en. Dette pedagogiske kodefragmentet
    utfører kall automatisk;
    [Python-løsningen](./solution/python/README.md) krever godkjenning i stedet.
    Dette eksemplet bruker den
    aktive `gpt-5.1` modellen. Sjekk
    [Microsoft Foundrys tidsplan for utfasing av modeller](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    når du velger en modell for programmet ditt.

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

    I koden ovenfor har vi:

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. Siste trinn: La oss oppdatere hovedkoden:

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    Der, det var siste trinn. I koden ovenfor gjør vi følgende:

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

Følgende undervisningsfragmenter utfører foreslåtte verktøy uten godkjenning.
Bruk [.NET-løsningen](./solution/dotnet/README.md) til å gjennomgå og godkjenne
verktøynavnet og argumentene før kjøring.

1. La oss se på litt kode for å sende en forespørsel med en ledetekst til LLM-en:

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

    I den foregående koden har vi:

    - Fetched tools from the MCP server, `var tools = await GetMcpTools()`.
    - Defined a user prompt `userMessage`.
    - Constructor an options object specifying model and tools.
    - Made a request towards the LLM.

2. Et siste trinn: La oss se om LLM-en mener at vi bør kalle en funksjon:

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

    I den foregående koden har vi:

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

I den foregående koden har vi:

- Brukt enkle ledetekster i naturlig språk for å samhandle med verktøyene på MCP-serveren
- LangChain4j-rammeverket håndterer automatisk:
  - Konvertering av brukerens ledetekster til verktøykall når det er nødvendig
  - Kall av de riktige MCP-verktøyene basert på LLM-ens beslutning
  - Håndtering av samtaleflyten mellom LLM-en og MCP-serveren
- Metoden `bot.chat()` returnerer svar i naturlig språk, som kan inneholde resultater fra kjøring av MCP-verktøy
- Denne tilnærmingen gir en sømløs brukeropplevelse, der brukerne ikke trenger å kjenne til den underliggende MCP-implementasjonen

Se `Bot` grensesnittet
[veiledningen for Java-løsningen](./solution/java/README.md).

#### Rust

Det er her det meste av arbeidet skjer. Vi kaller LLM-en med den første brukerledeteksten og behandler deretter svaret for å se om noen verktøy må kalles. Hvis det er tilfelle, kaller vi disse verktøyene og fortsetter samtalen med LLM-en til det ikke er behov for flere verktøykall, og vi har fått et endelig svar.

Følgende undervisningsfragment utfører foreslåtte verktøy uten godkjenning.
Bruk [Rust-løsningen](./solution/rust/README.md) til å gjennomgå og godkjenne
verktøynavnet og argumentene før kjøring.

Vi kommer til å gjøre flere kall til LLM-en, så la oss definere en funksjon som håndterer LLM-kallet. Legg til følgende funksjon i `main.rs` filen din:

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

Denne funksjonen tar LLM-klienten, en liste over meldinger (inkludert brukerens ledetekst), verktøy fra MCP-serveren og sender en forespørsel til LLM-en. Den returnerer svaret.

Svaret fra LLM-en vil inneholde en matrise med `choices`. Vi må behandle resultatet for å se om det finnes noen `tool_calls` . Dette forteller oss at LLM-en ber om at et bestemt verktøy skal kalles med argumenter. Legg til følgende kode nederst i `main.rs` filen din for å definere en funksjon som håndterer LLM-svaret:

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

Hvis `tool_calls` finnes, henter funksjonen ut verktøyinformasjonen, kaller MCP-serveren med verktøyforespørselen og legger resultatene til i samtalemeldingene. Deretter fortsetter den samtalen med LLM-en, og meldingene oppdateres med assistentens svar og resultatene fra verktøykallet.

For å hente ut informasjon om verktøykall som LLM-en returnerer for MCP-kall, legger vi til en hjelpefunksjon som henter ut alt som trengs for å utføre kallet. Legg til følgende kode nederst i `main.rs` filen din:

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

Når alle delene er på plass, kan vi nå håndtere den første brukerledeteksten og kalle LLM-en. Oppdater `main` funksjonen din slik at den inneholder følgende kode:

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

Dette sender den første brukerledeteksten til LLM-en med en forespørsel om å summere to tall, og behandler svaret for å håndtere verktøykall dynamisk.

Flott, du klarte det!

## Oppgave

Ta koden fra øvelsen og bygg ut serveren med noen flere verktøy. Opprett deretter en klient med en LLM, slik som i øvelsen, og test den med ulike ledetekster for å forsikre deg om at alle serververktøyene blir kalt dynamisk. Med denne måten å bygge en klient på får sluttbrukeren en god brukeropplevelse: De kan bruke ledetekster i stedet for nøyaktige klientkommandoer, uten å være klar over at en MCP-server blir kalt.

## Løsning

[Løsning](./solution/README.md)

## Viktig å ta med seg

- Hvis du legger til en LLM i klienten, får brukerne en bedre måte å samhandle med MCP-servere på.
- Du må konvertere svaret fra MCP-serveren til noe LLM-en kan forstå.

## Sjekk hva du har lært

Kjører modellen MCP-verktøyet direkte? Nei. Klienten mottar modellens
valg av verktøy og kaller serveren. Noen klienter sender resultatet tilbake til
modellen; TypeScript- og .NET-eksemplene skriver det ut i stedet.

## Eksempler

- [Java-kalkulator](../samples/java/calculator/README.md)
- [.NET-kalkulator](../../../../03-GettingStarted/samples/csharp)
- [JavaScript-kalkulator](../samples/javascript/README.md)
- [TypeScript-kalkulator](../samples/typescript/README.md)
- [Python-kalkulator](../../../../03-GettingStarted/samples/python)
- [Rust-kalkulator](../../../../03-GettingStarted/samples/rust)

## Flere ressurser

## Hva skjer videre

- Neste: [Bruke en server med Visual Studio Code](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->