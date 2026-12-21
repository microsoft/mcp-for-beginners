# Izrada klijenta s LLM-om

Ova lekcija odnosi se na [MCP specifikaciju 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Razina:** Početnička. **Procijenjeno trajanje:** 45–90 minuta, ne uključujući postavljanje
i pripremu usluga. **Preduvjet:** [Izrada klijenta](../02-client/README.md).
Neki primjeri zahtijevaju vanjsku uslugu modela i vjerodajnice.

**Put učenja:** [Prethodno: Izrada klijenta](../02-client/README.md) |
[Sljedeće: VS Code](../04-vscode/README.md).

> [!NOTE]
> Primjeri klijenata u Javi povezuju se putem protokola Streamable HTTP na adresi
> `http://127.0.0.1:8080/mcp`. Java poslužitelj kalkulatora dogovara MCP
> `2026-07-28` putem suvremenog otkrivanja, bez povratka na zastarjeli postupak.

Dosad ste izradili poslužitelj i klijenta koji ga izravno poziva. U ovoj
lekciji klijentu dodajete veliki jezični model (LLM) . Model može
protumačiti zahtjev na prirodnom jeziku i predložiti MCP alat; klijent
zatim šalje taj poziv alata poslužitelju. Pregledajte pozive alata prije dopuštanja
operacija koje imaju nuspojave. Rješenja u jezicima Python, TypeScript, .NET, Java i Rust
traže odobrenje. Za ovu vježbu upotrebljavajte samo pouzdane, nedestruktivne alate.
Obrazovni isječci u nastavku ne sadrže svi te provjere odobrenja; upotrijebite
povezana potpuna rješenja umjesto kopiranja nezaštićenog isječka.
Upiti, definicije alata i, u nekim primjerima, rezultati alata šalju se
pružatelju modela. Ne koristite se osjetljivim podacima te provjerite njegove uvjete i troškove.

## Pregled

Saznajte kako klijent nudi poslužiteljske alate modelu i obrađuje predloženi
poziv alata.

## Ciljevi učenja

Do kraja ove lekcije moći ćete:

- Izraditi klijenta s LLM-om.
- Neometano komunicirati s MCP poslužiteljem pomoću LLM-a.
- Pružiti bolje iskustvo krajnjim korisnicima na strani klijenta.

## Pristup

Klijent će s poslužiteljem komunicirati ovako:

1. Povezati se s poslužiteljem i prikazati njegove alate i njihove ulazne sheme.
1. Poslati korisnički zahtjev i definicije alata modelu.
1. Ako model predloži poziv alata, poslati taj poziv poslužitelju.
1. Pregledati rezultat koji je poslužitelj vratio.

## Vježba: Izrada klijenta s LLM-om

U ovoj ćemo vježbi naučiti kako dodati LLM našem klijentu.
Odaberite jedan jezik i slijedite njegov povezani vodič za rješenje koji obuhvaća ovisnosti,
naredbe, očekivano ponašanje i rješavanje problema. Isječci prikazuju
svaki korak; nisu svi samostalni programi.

### Konfiguriranje pružatelja modela

Primjeri za TypeScript, .NET i Rust koriste se uslugom Microsoft Foundry.
[Primjer za Python](./solution/python/README.md) koristi se pružateljem
kompatibilnim s OpenAI-jem, a primjer za Javu u nastavku koristi se uslugom MiniMax. Konfigurirajte samo
pružatelja potrebnog za odabrani jezik.

Za TypeScript, .NET ili Rust izradite resurs Microsoft Foundry,
implementirajte aktivan model kao što je `gpt-5.1`i postavite ove varijable okruženja:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

U API pozivima upotrijebite naziv implementacije. On se može razlikovati od naziva
samog modela. Prije odabira modela pregledajte
[raspored povlačenja modela usluge Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
.

GitHub Models povučen je 30. srpnja 2026.

### -1- Povezivanje s poslužiteljem

Najprije izradimo klijenta:

#### TypeScript

Upotrijebite [izvršivo rješenje za TypeScript](solution/typescript/README.md) s verzijom Node.js 26.14.0. Ono se koristi s `@modelcontextprotocol/client@2.4.0` i fiksira suvremeni postupak otkrivanja:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

Upotrijebite [vodič za rješenje u Pythonu](./solution/python/README.md) da biste instalirali
ovisnosti, konfigurirali pružatelja i pokrenuli cjeloviti klijent.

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

U prethodnom kodu:

- Uvezli smo potrebne biblioteke za MCP
- Izradili smo klijenta

#### .NET

Upotrijebite [vodič za rješenje u .NET-u](./solution/dotnet/README.md) da biste izgradili
poslužitelj i klijenta prije pokretanja primjera.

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

Pokrenite poslužitelj kalkulatora kako je opisano u
[vodiču za rješenje u Javi](./solution/java/README.md).

Najprije trebate dodati ovisnosti za LangChain4j u datoteku `pom.xml` . Dodajte ove ovisnosti kako biste omogućili integraciju s MCP-om i API MiniMax kompatibilan s OpenAI-jem:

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

Postavite svoj MiniMax API ključ i, po želji, krajnju točku i model.
Zadani je model `MiniMax-M3.1-Flash`; upotrijebite `MiniMax-M3` za drugi
trenutačni model. Izričito navedene zastarjele ili prilagođene vrijednosti za `MINIMAX_MODEL_ID` prosljeđuju se
neizmijenjene; dostupnost ovisi o vašoj krajnjoj točki. Ako `OPENAI_BASE_URL`
nije postavljen, `MINIMAX_REGION` podržava `global_en` i `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

Da biste umjesto toga odabrali krajnju točku prema regiji, izostavite `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

Zatim izradite klasu svojeg Java klijenta:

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

U prethodnom kodu:

- **Dodali smo ovisnosti za LangChain4j**: Potrebne su za integraciju s MCP-om i API MiniMax kompatibilan s OpenAI-jem
- **Uvezli smo biblioteke LangChain4j**: Za integraciju s MCP-om i funkcionalnost razgovornog modela OpenAI
- **Izradili smo `ChatModel`**: Konfiguriran za upotrebu usluge MiniMax s vašim MiniMax API ključem, krajnjom točkom i podržanim ID-om modela
- **Postavili smo HTTP transport**: Povežite se s MCP poslužiteljem na adresi `http://127.0.0.1:8080/mcp` pomoću protokola Streamable HTTP.
- **Izradili smo MCP klijenta**: Koji će upravljati komunikacijom s poslužiteljem
- **Upotrijebili smo ugrađenu podršku za MCP u biblioteci LangChain4j**: Koja pojednostavnjuje integraciju između LLM-ova i MCP poslužitelja

#### Rust

Priloženo [rješenje u Rustu](./solution/rust/README.md) pokreće
[primjer first-server u Rustu](../01-first-server/solution/rust/README.md) kao
podređeni proces. Njegov projekt već sadrži ove ovisnosti:

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> Ne postoji službena Rust biblioteka za OpenAI, no paket `async-openai` je [biblioteka koju održava zajednica](https://docs.rs/async-openai/latest/async_openai/) i koja se često koristi.

Otvorite datoteku `src/main.rs` i zamijenite njezin sadržaj sljedećim kodom:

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

Ovaj kod postavlja Rust aplikaciju koja se povezuje s MCP poslužiteljem i
implementacijom modela Microsoft Foundry za interakcije s LLM-om.

> [!IMPORTANT]
> Postavite `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`i
> `AZURE_OPENAI_DEPLOYMENT` prije pokretanja aplikacije.

Odlično, u sljedećem koraku prikažimo mogućnosti poslužitelja.

### -2- Prikaz mogućnosti poslužitelja

Sada ćemo se povezati s poslužiteljem i zatražiti njegove mogućnosti:

#### TypeScript

Dohvatite potpune sheme alata. Nemojte modelu slati samo njihov `properties` :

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

Evo što smo dodali:

- Prikazujemo resurse i alate te ih ispisujemo. Za alate prikazujemo i `input_schema` (vrijednost alata `inputSchema` u MCP protokolu) koju ćemo poslije upotrijebiti.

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

U prethodnom kodu:

- Naveli smo alate dostupne na MCP poslužitelju
- Za svaki smo alat naveli naziv, opis i njegovu shemu. Shemu ćemo uskoro upotrijebiti za pozivanje alata.

#### Java

Ovaj obrazovni isječak ne traži odobrenje.
[Rješenje u Javi](./solution/java/README.md) obavija pružatelja tako da zahtijeva
odobrenje prije izvršavanja alata koji je predložio model.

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

U prethodnom kodu:

- Izradili smo `McpToolProvider` koji automatski otkriva i registrira sve alate s MCP poslužitelja
- Pružatelj alata interno obrađuje pretvorbu između MCP shema alata i formata alata biblioteke LangChain4j
- Ovaj pristup apstrahira postupak ručnog popisivanja i pretvorbe alata

#### Rust

Dohvaćanje alata s MCP poslužitelja obavlja se metodom `list_tools` . U funkciju `main` nakon postavljanja MCP klijenta dodajte sljedeći kod:

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -3- Pretvorba mogućnosti poslužitelja u LLM alate

Nakon popisivanja mogućnosti poslužitelja sljedeći je korak pretvoriti ih u format koji LLM razumije. Nakon toga te mogućnosti možemo ponuditi našem LLM-u kao alate.

#### TypeScript

Proslijedite potpuni MCP `inputSchema` kao `parameters`funkcije modela. Sačuvajte `type`, `properties`, `required`i sva ugniježđena ograničenja:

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

1. Najprije izradimo sljedeću funkciju za pretvorbu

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

    U prethodnoj funkciji `convert_to_llm_tools` uzimamo odgovor MCP alata i pretvaramo ga u format koji LLM može razumjeti.

2. Zatim ažurirajmo kod klijenta tako da se koristi ovom funkcijom:

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    Ovdje dodajemo poziv funkcije `convert_to_llm_tool` za pretvorbu odgovora MCP alata u nešto što poslije možemo proslijediti LLM-u.

#### .NET

1. Dodajmo kod za pretvorbu odgovora MCP alata u nešto što LLM može razumjeti

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

U prethodnom kodu:

- Izradili smo funkciju `ConvertFrom` koja prima naziv, opis i ulaznu shemu.
- Izradili smo OpenAI `ChatTool` iz JSON sheme MCP alata.

2. Pogledajmo kako možemo ažurirati dio postojećeg koda da bismo se koristili prethodnom funkcijom:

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

U prethodnom kodu:

- Ažurirali smo funkciju kako bismo pretvorili odgovor MCP alata u LLM alat. Istaknimo kod koji smo dodali:

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

Proslijedite potpuni `Tool.JsonSchema` u `ConvertFrom`, uključujući `type`, `properties`i `required`. Prosljeđivanjem samo `properties` gube se ograničenja provjere valjanosti. Lokalni testni model provjerava ovu potpunu shemu.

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

U prethodnom kodu:

- Definirali smo jednostavno sučelje `Bot` za interakcije na prirodnom jeziku
- Upotrijebili smo `AiServices` iz biblioteke LangChain4j za automatsko povezivanje LLM-a s pružateljem MCP alata
- Radni okvir u pozadini automatski obrađuje pretvorbu shema alata i pozivanje funkcija
- Ovaj pristup uklanja potrebu za ručnom pretvorbom alata – LangChain4j obrađuje svu složenost pretvorbe MCP alata u format kompatibilan s LLM-om

#### Rust

Da bismo odgovor MCP alata pretvorili u format koji LLM može razumjeti, dodat ćemo pomoćnu funkciju koja formatira popis alata. Dodajte sljedeći kod u datoteku `main.rs` ispod funkcije `main` . Pozivat će se pri slanju zahtjeva LLM-u:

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

Odlično, nismo spremni za obradu korisničkih zahtjeva, pa se time pozabavimo u sljedećem koraku.

### -4- Obrada korisničkog upita

U ovom dijelu koda obrađivat ćemo korisničke zahtjeve.

#### TypeScript

Rješenje [u TypeScriptu](./solution/typescript/README.md) provjerava argumente koje je model dostavio i traži
odobrenje za njih. Sljedeći obrazovni isječak
automatski poziva alate; nemojte ga upotrebljavati s alatima koji imaju nuspojave. Pokrenite
`npm test` za lokalni testni model; stvarni pozivi usluzi Azure OpenAI zahtijevaju
vjerodajnice i nisu obuhvaćeni tim testom.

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

1. Dodajmo neke uvoze potrebne za pozivanje LLM-a

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. Zatim dodajmo funkciju koja će pozivati LLM. Ovaj obrazovni isječak
    automatski izvršava pozive;
    [rješenje u Pythonu](./solution/python/README.md) umjesto toga zahtijeva odobrenje.
    Ovaj primjer upotrebljava
    aktivni `gpt-5.1` model. Pregledajte
    [raspored povlačenja modela usluge Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    pri odabiru modela za svoju aplikaciju.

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

    U prethodnom kodu:

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. Završni korak: ažurirajmo glavni kod:

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    Eto, to je bio završni korak; u gornjem kodu:

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

Sljedeći primjeri za poduku izvršavaju predložene alate bez odobrenja.
Upotrijebite [.NET rješenje](./solution/dotnet/README.md) za pregled i odobravanje
naziva alata i argumenata prije izvršavanja.

1. Pogledajmo malo koda za slanje upita LLM-u:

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

    U prethodnom kodu:

    - Fetched tools from the MCP server, `var tools = await GetMcpTools()`.
    - Defined a user prompt `userMessage`.
    - Constructor an options object specifying model and tools.
    - Made a request towards the LLM.

2. Još samo jedan korak: provjerimo smatra li LLM da trebamo pozvati funkciju:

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

    U prethodnom kodu:

    - Looped through a list of function calls.
    - For each tool call, parse out name and arguments and call the tool on the MCP server using the MCP client. Finally we print the results.

Evo cijelog koda:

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

U prethodnom kodu:

- Upotrebljavali smo jednostavne upite na prirodnom jeziku za interakciju s alatima MCP poslužitelja
- Okvir LangChain4j automatski upravlja sljedećim:
  - pretvaranjem korisničkih upita u pozive alata kada je to potrebno
  - pozivanjem odgovarajućih MCP alata na temelju odluke LLM-a
  - upravljanjem tijekom razgovora između LLM-a i MCP poslužitelja
- Metoda `bot.chat()` vraća odgovore na prirodnom jeziku koji mogu uključivati rezultate izvršavanja MCP alata
- Ovaj pristup pruža besprijekorno korisničko iskustvo u kojem korisnici ne moraju znati za pozadinsku implementaciju MCP-a

Za cijeli klijent, uključujući `Bot` sučelje, pogledajte
[vodič za Java rješenje](./solution/java/README.md).

#### Rust

Ovdje se odvija većina posla. Pozvat ćemo LLM s početnim korisničkim upitom, a zatim obraditi odgovor i provjeriti treba li pozvati neke alate. Ako treba, pozvat ćemo te alate i nastaviti razgovor s LLM-om dok više ne bude potrebno pozivati alate i ne dobijemo konačan odgovor.

Sljedeći primjer za poduku izvršava predložene alate bez odobrenja.
Upotrijebite [Rust rješenje](./solution/rust/README.md) za pregled i odobravanje
naziva alata i argumenata prije izvršavanja.

Pozivat ćemo LLM više puta, pa definirajmo funkciju koja će obraditi poziv LLM-u. Dodajte sljedeću funkciju u svoju `main.rs` datoteku:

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

Ova funkcija prima klijenta LLM-a, popis poruka (uključujući korisnički upit), alate s MCP poslužitelja te šalje zahtjev LLM-u i vraća odgovor.

Odgovor LLM-a sadržavat će polje `choices`. Morat ćemo obraditi rezultat i provjeriti jesu li prisutni neki `tool_calls` . To nam govori da LLM traži pozivanje određenog alata s argumentima. Dodajte sljedeći kod na kraj svoje `main.rs` datoteke da biste definirali funkciju za obradu odgovora LLM-a:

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

Ako su prisutni `tool_calls` , izdvaja podatke o alatu, poziva MCP poslužitelj sa zahtjevom za alat i dodaje rezultate u poruke razgovora. Zatim nastavlja razgovor s LLM-om, a poruke se ažuriraju odgovorom asistenta i rezultatima poziva alata.

Za izdvajanje podataka o pozivu alata koje LLM vraća za MCP pozive dodat ćemo još jednu pomoćnu funkciju koja će izdvojiti sve što je potrebno za poziv. Dodajte sljedeći kod na kraj svoje `main.rs` datoteke:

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

Kad su svi dijelovi spremni, možemo obraditi početni korisnički upit i pozvati LLM. Ažurirajte svoju `main` funkciju tako da uključuje sljedeći kod:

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

Time će se LLM-u poslati početni korisnički upit u kojem se traži zbroj dvaju brojeva, a odgovor će se obraditi tako da se pozivi alata dinamički izvršavaju.

Odlično, uspjeli ste!

## Zadatak

Uzmite kod iz vježbe i proširite poslužitelj dodavanjem još alata. Zatim izradite klijent s LLM-om, kao u vježbi, i isprobajte različite upite kako biste provjerili pozivaju li se svi alati poslužitelja dinamički. Ovakva izrada klijenta pruža krajnjem korisniku izvrsno iskustvo jer može upotrebljavati upite umjesto točnih naredbi klijenta, a da pritom ne mora znati da se poziva MCP poslužitelj.

## Rješenje

[Rješenje](./solution/README.md)

## Ključne napomene

- Dodavanje LLM-a klijentu korisnicima pruža bolji način interakcije s MCP poslužiteljima.
- Odgovor MCP poslužitelja morate pretvoriti u oblik koji LLM može razumjeti.

## Provjerite svoje razumijevanje

Izvršava li model izravno MCP alat? Ne. Klijent prima odabir alata od
modela i poziva poslužitelj. Neki klijenti vraćaju rezultat
modelu; primjeri za TypeScript i .NET ispisuju ga umjesto toga.

## Primjeri

- [Java kalkulator](../samples/java/calculator/README.md)
- [.NET kalkulator](../../../../03-GettingStarted/samples/csharp)
- [JavaScript kalkulator](../samples/javascript/README.md)
- [TypeScript kalkulator](../samples/typescript/README.md)
- [Python kalkulator](../../../../03-GettingStarted/samples/python)
- [Rust kalkulator](../../../../03-GettingStarted/samples/rust)

## Dodatni resursi

## Što slijedi

- Sljedeće: [Korištenje poslužitelja u Visual Studio Codeu](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->