# Ustvarjanje odjemalca z LLM

Ta lekcija je namenjena specifikaciji [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Raven:** Začetna. **Ocenjeni čas:** 45–90 minut, brez nastavitve
in priprave storitev. **Predpogoj:** [Ustvarite odjemalca](../02-client/README.md).
Nekateri primeri zahtevajo zunanjo modelsko storitev in poverilnice.

**Potek:** [Nazaj: Ustvarite odjemalca](../02-client/README.md) |
[Naprej: VS Code](../04-vscode/README.md).

> [!NOTE]
> Primeri odjemalca Java se povezujejo prek Streamable HTTP na naslovu
> `http://127.0.0.1:8080/mcp`. Strežnik kalkulatorja Java se za MCP dogovori
> `2026-07-28` s sodobnim odkrivanjem brez nadomestnega starejšega načina.

Doslej ste ustvarili strežnik in odjemalca, ki ga neposredno kliče. V tej
lekciji odjemalcu dodate veliki jezikovni model (LLM) . Model lahko
razume zahtevo v naravnem jeziku in predlaga orodje MCP; odjemalec
nato strežniku pošlje klic tega orodja. Preden dovolite
operacije s stranskimi učinki, preglejte klice orodij. Rešitve v Python, TypeScript, .NET, Java in Rust
zahtevajo odobritev. Pri vaji uporabljajte samo zaupanja vredna, nedestruktivna orodja.
Spodnji učni izseki ne vključujejo vsi teh preverjanj odobritve; uporabite
povezane celovite rešitve, namesto da kopirate nezaščiten izsek.
Pozivi, definicije orodij in v nekaterih primerih tudi rezultati orodij se pošljejo
ponudniku modela. Ne uporabljajte občutljivih podatkov ter preverite njegove pogoje in stroške.

## Pregled

Spoznajte, kako odjemalec modelu ponudi strežniška orodja in obdela predlagani
klic orodja.

## Učni cilji

Ob koncu te lekcije boste znali:

- Ustvariti odjemalca z LLM.
- Nemoteno komunicirati s strežnikom MCP z uporabo LLM.
- Zagotoviti boljšo uporabniško izkušnjo na strani odjemalca.

## Pristop

Odjemalec bo s strežnikom komuniciral takole:

1. Poveže se s strežnikom ter pridobi seznam njegovih orodij in njihovih vhodnih shem.
1. Modelu pošlje uporabniško zahtevo in definicije orodij.
1. Če model predlaga klic orodja, ta klic pošlje strežniku.
1. Pregleda rezultat, ki ga vrne strežnik.

## Vaja: Ustvarjanje odjemalca z LLM

V tej vaji se bomo naučili dodati LLM našemu odjemalcu.
Izberite en jezik in v povezanem vodniku rešitve poiščite odvisnosti,
ukaze, pričakovano delovanje in navodila za odpravljanje težav. Izseki ponazarjajo
posamezne korake; niso vsi samostojni programi.

### Konfigurirajte ponudnika modela

Primeri za TypeScript, .NET in Rust uporabljajo Microsoft Foundry.
[Primer za Python](./solution/python/README.md) uporablja ponudnika, združljivega z OpenAI,
spodnji primer za Java pa MiniMax. Konfigurirajte samo
ponudnika, ki ga zahteva izbrani jezik.

Za TypeScript, .NET ali Rust ustvarite vir Microsoft Foundry,
namestite aktiven model, kot je `gpt-5.1`, in nastavite te okoljske spremenljivke:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

Pri klicih API uporabite ime namestitve. Lahko se razlikuje od imena osnovnega
modela. Pred izbiro modela preglejte
[razpored upokojitve modelov Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
.

GitHub Models je bil upokojen 30. julija 2026.

### -1- Povezava s strežnikom

Najprej ustvarimo odjemalca:

#### TypeScript

Uporabite [izvedljivo rešitev za TypeScript](solution/typescript/README.md) z Node.js 26.14.0. Uporablja `@modelcontextprotocol/client@2.4.0` in določa uporabo sodobnega odkrivanja:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

Za namestitev [uporabite vodnik rešitve za Python](./solution/python/README.md) odvisnosti,
konfiguracijo ponudnika in zagon celotnega odjemalca.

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

V zgornji kodi smo:

- Uvozili potrebne knjižnice za MCP
- Ustvarili odjemalca

#### .NET

Uporabite [vodnik rešitve za .NET](./solution/dotnet/README.md) za gradnjo
strežnika in odjemalca pred zagonom primera.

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

Zaženite strežnik kalkulatorja, kot je opisano v
[vodniku rešitve za Java](./solution/java/README.md).

Najprej boste morali v datoteko `pom.xml` dodati odvisnosti LangChain4j. Dodajte te odvisnosti, da omogočite integracijo MCP in z OpenAI združljivi API MiniMax:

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

Nastavite ključ API za MiniMax ter po želji končno točko in model.
Privzeti model je `MiniMax-M3.1-Flash`; za drugi `MiniMax-M3` trenutni model uporabite
. Izrecno navedene starejše ali prilagojene vrednosti `MINIMAX_MODEL_ID` se posredujejo
nespremenjene; razpoložljivost je odvisna od vaše končne točke. Če `OPENAI_BASE_URL`
ni nastavljen, `MINIMAX_REGION` podpira `global_en` in `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

Če želite končno točko izbrati glede na regijo, izpustite `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

Nato ustvarite razred odjemalca Java:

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

V zgornji kodi smo:

- **Dodali odvisnosti LangChain4j**: Potrebne so za integracijo MCP in z OpenAI združljivi API MiniMax
- **Uvozili knjižnice LangChain4j**: Za integracijo MCP in funkcionalnost klepetalnega modela OpenAI
- **Ustvarili `ChatModel`**: Konfiguriran za uporabo MiniMax z vašim ključem API za MiniMax, končno točko in ID-jem podprtega modela
- **Nastavili prenos HTTP**: Povezava s strežnikom MCP na naslovu `http://127.0.0.1:8080/mcp` z uporabo Streamable HTTP.
- **Ustvarili odjemalca MCP**: Ta bo skrbel za komunikacijo s strežnikom
- **Uporabili vgrajeno podporo za MCP v LangChain4j**: Ta poenostavi integracijo med LLM-ji in strežniki MCP

#### Rust

V repozitoriju vključena [rešitev za Rust](./solution/rust/README.md) zažene
[primer first-server za Rust](../01-first-server/solution/rust/README.md) kot
podrejeni proces. Njen projekt že vsebuje te odvisnosti:

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> Uradne knjižnice Rust za OpenAI ni, vendar je paket `async-openai` knjižnica, [ki jo vzdržuje skupnost](https://docs.rs/async-openai/latest/async_openai/) in se pogosto uporablja.

Odprite datoteko `src/main.rs` in njeno vsebino zamenjajte z naslednjo kodo:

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

Ta koda nastavi aplikacijo Rust, ki se poveže s strežnikom MCP in
nameščenim modelom Microsoft Foundry za interakcije z LLM.

> [!IMPORTANT]
> Pred zagonom aplikacije nastavite `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`in
> `AZURE_OPENAI_DEPLOYMENT` .

Odlično, v naslednjem koraku pridobimo seznam zmožnosti strežnika.

### -2- Pridobivanje seznama zmožnosti strežnika

Zdaj se bomo povezali s strežnikom in zahtevali njegove zmožnosti:

#### TypeScript

Pridobite celotne sheme orodij. Modelu ne pošljite samo njihovih `properties` :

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

Dodali smo naslednje:

- Pridobili in izpisali smo seznam virov in orodij. Za orodja navedemo tudi `input_schema` (orodja `inputSchema` v protokolu MCP) , ki ga uporabimo pozneje.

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

V zgornji kodi smo:

- Pridobili seznam orodij, ki so na voljo na strežniku MCP
- Za vsako orodje navedli ime, opis in shemo. Slednjo bomo kmalu uporabili za klicanje orodij.

#### Java

Ta učni izsek ne zahteva odobritve.
[Rešitev za Java](./solution/java/README.md) ovije ponudnika tako, da zahteva
odobritev pred izvedbo orodja, ki ga predlaga model.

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

V zgornji kodi smo:

- Ustvarili `McpToolProvider` , ki samodejno odkrije in registrira vsa orodja s strežnika MCP
- Ponudnik orodij interno skrbi za pretvorbo med shemami orodij MCP in obliko orodij LangChain4j
- Ta pristop skrije postopek ročnega pridobivanja seznama in pretvarjanja orodij

#### Rust

Orodja iz strežnika MCP pridobimo z metodo `list_tools` . V funkcijo `main` za nastavitvijo odjemalca MCP dodajte naslednjo kodo:

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -3- Pretvorba zmožnosti strežnika v orodja za LLM

Naslednji korak po pridobitvi seznama zmožnosti strežnika je njihova pretvorba v obliko, ki jo LLM razume. Ko to storimo, lahko te zmožnosti ponudimo našemu LLM kot orodja.

#### TypeScript

Celotni MCP `inputSchema` posredujte kot `parameters`funkcije modela. Ohranite `type`, `properties`, `required`in vse ugnezdene omejitve nespremenjene:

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

1. Najprej ustvarimo naslednjo funkcijo za pretvorbo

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

    V zgornji funkciji `convert_to_llm_tools` vzamemo odgovor orodja MCP in ga pretvorimo v obliko, ki jo LLM razume.

2. Nato posodobimo kodo odjemalca, da bo uporabljala to funkcijo:

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    Tukaj dodamo klic funkcije `convert_to_llm_tool` za pretvorbo odgovora orodja MCP v obliko, ki jo lahko pozneje posredujemo LLM.

#### .NET

1. Dodajmo kodo za pretvorbo odgovora orodja MCP v obliko, ki jo LLM razume

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

V zgornji kodi smo:

- Ustvarili funkcijo `ConvertFrom` , ki sprejme ime, opis in vhodno shemo.
- Ustvarili OpenAI `ChatTool` iz sheme JSON orodja MCP.

2. Poglejmo, kako lahko posodobimo obstoječo kodo, da uporabimo zgornjo funkcijo:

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

V zgornji kodi smo:

- Posodobili funkcijo za pretvorbo odgovora orodja MCP v orodje za LLM. Oglejmo si dodano kodo:

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

Celotni `Tool.JsonSchema` posredujte v `ConvertFrom`, vključno z `type`, `properties`in `required`. Če posredujete samo `properties` , se omejitve preverjanja izgubijo. Lokalni preizkusni model preveri celotno shemo.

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

V zgornji kodi smo:

- Določili preprost vmesnik `Bot` za interakcije v naravnem jeziku
- Uporabili `AiServices` iz LangChain4j za samodejno povezavo LLM s ponudnikom orodij MCP
- Ogrodje v ozadju samodejno skrbi za pretvorbo shem orodij in klicanje funkcij
- Ta pristop odpravi ročno pretvarjanje orodij – LangChain4j poskrbi za vso zapletenost pretvorbe orodij MCP v obliko, združljivo z LLM

#### Rust

Za pretvorbo odgovora orodja MCP v obliko, ki jo LLM razume, bomo dodali pomožno funkcijo, ki oblikuje seznam orodij. V datoteko `main.rs` pod funkcijo `main` dodajte naslednjo kodo. Ta se bo klicala pri pošiljanju zahtev LLM:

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

Odlično, še nismo pripravljeni na obdelavo uporabniških zahtev, zato se tega lotimo v naslednjem koraku.

### -4- Obdelava uporabniškega poziva

V tem delu kode bomo obdelali uporabniške zahteve.

#### TypeScript

Rešitev [za TypeScript](./solution/typescript/README.md) preveri argumente, ki jih poda model,
in zahteva njihovo odobritev. Naslednji učni izsek
orodja kliče samodejno; ne uporabljajte ga z orodji s stranskimi učinki. Zaženite
`npm test` za lokalni preizkusni model; dejanski klici Azure OpenAI zahtevajo
poverilnice in niso zajeti v tem preizkusu.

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

1. Dodajmo nekaj uvozov, potrebnih za klic LLM

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. Nato dodajmo funkcijo, ki bo poklicala LLM. Ta učni izsek
    klice izvaja samodejno;
    [rešitev za Python](./solution/python/README.md) namesto tega zahteva odobritev.
    Ta primer uporablja
    aktivni model `gpt-5.1` . Pri izbiri modela za aplikacijo preverite
    [razpored upokojitve modelov Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    .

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

    V zgornji kodi smo:

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. Zadnji korak: posodobimo glavno kodo:

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    To je bil zadnji korak. V zgornji kodi:

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

Naslednji učni primeri izvedejo predlagana orodja brez odobritve.
Uporabite [rešitev .NET](./solution/dotnet/README.md) za pregled in odobritev
imena orodja in argumentov pred izvedbo.

1. Poglejmo nekaj kode za pošiljanje zahteve s pozivom LLM-ju:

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

    V zgornji kodi smo:

    - Fetched tools from the MCP server, `var tools = await GetMcpTools()`.
    - Defined a user prompt `userMessage`.
    - Constructor an options object specifying model and tools.
    - Made a request towards the LLM.

2. Za konec preverimo, ali LLM meni, da bi morali poklicati funkcijo:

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

    V zgornji kodi smo:

    - Looped through a list of function calls.
    - For each tool call, parse out name and arguments and call the tool on the MCP server using the MCP client. Finally we print the results.

Tukaj je celotna koda:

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

V zgornji kodi smo:

- Za interakcijo z orodji strežnika MCP smo uporabili preproste pozive v naravnem jeziku
- Ogrodje LangChain4j samodejno poskrbi za:
  - pretvarjanje uporabniških pozivov v klice orodij, kadar je to potrebno
  - klicanje ustreznih orodij MCP na podlagi odločitve LLM-ja
  - upravljanje poteka pogovora med LLM-jem in strežnikom MCP
- Metoda `bot.chat()` vrne odgovore v naravnem jeziku, ki lahko vključujejo rezultate izvajanja orodij MCP
- Ta pristop zagotavlja nemoteno uporabniško izkušnjo, saj uporabnikom ni treba poznati osnovne implementacije MCP

Za celotnega odjemalca, vključno z `Bot` vmesnikom, glejte
[vodnik po rešitvi Java](./solution/java/README.md).

#### Rust

Tu se zgodi večina dela. LLM-ju bomo poslali začetni uporabniški poziv, nato pa obdelali odgovor in preverili, ali je treba poklicati katero od orodij. Če je treba, bomo poklicali ta orodja in nadaljevali pogovor z LLM-jem, dokler ne bo več potrebnih klicev orodij in ne bomo dobili končnega odgovora.

Naslednji učni primer izvede predlagana orodja brez odobritve.
Uporabite [rešitev Rust](./solution/rust/README.md) za pregled in odobritev
imena orodja in argumentov pred izvedbo.

LLM-ju bomo poslali več klicev, zato določimo funkcijo, ki bo poskrbela za klic LLM-ja. V datoteko `main.rs` dodajte naslednjo funkcijo:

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

Ta funkcija sprejme odjemalca LLM, seznam sporočil (vključno z uporabniškim pozivom), orodja s strežnika MCP, pošlje zahtevo LLM-ju in vrne odgovor.

Odgovor LLM-ja bo vseboval polje `choices`. Rezultat bomo morali obdelati in preveriti, ali so prisotni kakšni `tool_calls` . Tako bomo vedeli, da LLM zahteva klic določenega orodja z argumenti. Na dno datoteke `main.rs` dodajte naslednjo kodo, ki določa funkcijo za obdelavo odgovora LLM-ja:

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

Če so prisotni `tool_calls` , funkcija pridobi podatke o orodju, pokliče strežnik MCP z zahtevo za orodje in doda rezultate med sporočila pogovora. Nato nadaljuje pogovor z LLM-jem, sporočila pa se posodobijo z odgovorom pomočnika in rezultati klicev orodij.

Za pridobivanje podatkov o klicu orodja, ki jih LLM vrne za klice MCP, bomo dodali še eno pomožno funkcijo, ki bo pridobila vse potrebno za izvedbo klica. Na dno datoteke `main.rs` dodajte naslednjo kodo:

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

Zdaj, ko imamo vse potrebne sestavne dele, lahko obdelamo začetni uporabniški poziv in pokličemo LLM. Posodobite svojo funkcijo `main` tako, da bo vsebovala naslednjo kodo:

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

Ta koda bo LLM-ju poslala začetni uporabniški poziv z zahtevo, naj sešteje dve števili, nato pa bo obdelala odgovor in dinamično izvedla klice orodij.

Odlično, uspelo vam je!!

## Naloga

Vzemite kodo iz vaje in razširite strežnik z nekaj dodatnimi orodji. Nato, kot v vaji, ustvarite odjemalca z LLM-jem in ga preizkusite z različnimi pozivi, da se prepričate, da se dinamično pokličejo vsa orodja strežnika. Tak način izdelave odjemalca zagotavlja odlično uporabniško izkušnjo, saj lahko končni uporabniki uporabljajo pozive namesto natančno določenih ukazov odjemalca, ne da bi se zavedali, da se kliče strežnik MCP.

## Rešitev

[Rešitev](./solution/README.md)

## Ključne ugotovitve

- Dodajanje LLM-ja v odjemalca uporabnikom omogoča boljši način interakcije s strežniki MCP.
- Odgovor strežnika MCP morate pretvoriti v obliko, ki jo LLM lahko razume.

## Preverite svoje razumevanje

Ali model neposredno izvede orodje MCP? Ne. Odjemalec prejme
modelovo izbiro orodja in pokliče strežnik. Nekateri odjemalci vrnejo rezultat
modelu; primeri za TypeScript in .NET pa ga izpišejo.

## Primeri

- [Kalkulator Java](../samples/java/calculator/README.md)
- [Kalkulator .NET](../../../../03-GettingStarted/samples/csharp)
- [Kalkulator JavaScript](../samples/javascript/README.md)
- [Kalkulator TypeScript](../samples/typescript/README.md)
- [Kalkulator Python](../../../../03-GettingStarted/samples/python)
- [Kalkulator Rust](../../../../03-GettingStarted/samples/rust)

## Dodatni viri

## Kaj sledi

- Naslednje: [Uporaba strežnika v Visual Studiu Code](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->