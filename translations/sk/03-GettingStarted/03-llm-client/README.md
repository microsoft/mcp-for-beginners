# Vytvorenie klienta s LLM

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Začiatočník. **Odhadovaný čas:** 45 až 90 minút bez nastavenia
a zriadenia služieb. **Predpoklad:** [Vytvorenie klienta](../02-client/README.md).
Niektoré príklady vyžadujú externú modelovú službu a prihlasovacie údaje.

**Postup:** [Predchádzajúce: Vytvorenie klienta](../02-client/README.md) |
[Nasledujúce: VS Code](../04-vscode/README.md).

> [!NOTE]
> Príklady klienta v Jave sa pripájajú cez Streamable HTTP na adrese
> `http://127.0.0.1:8080/mcp`. Kalkulačkový server v Jave vyjednáva MCP
> `2026-07-28` prostredníctvom moderného zisťovania bez záložného režimu pre staršie verzie.

Doteraz ste vytvorili server a klienta, ktorý ho priamo volá. V tejto
lekcii pridáte do klienta veľký jazykový model (LLM) . Model dokáže
interpretovať požiadavku v prirodzenom jazyku a navrhnúť nástroj MCP; klient
potom odošle toto volanie nástroja serveru. Pred povolením operácií
s vedľajšími účinkami skontrolujte volania nástrojov. Riešenia v jazykoch Python, TypeScript, .NET, Java a Rust
žiadajú o schválenie. V cvičení používajte iba dôveryhodné, nedeštruktívne nástroje.
Nie všetky nasledujúce ukážky obsahujú tieto kontroly schválenia; použite
úplné riešenia dostupné cez odkazy namiesto kopírovania ukážok bez ochrany.
Prompty, definície nástrojov a v niektorých príkladoch aj výsledky nástrojov sa odosielajú
poskytovateľovi modelu. Nepoužívajte citlivé údaje a overte si jeho podmienky a náklady.

## Prehľad

Naučte sa, ako klient ponúka nástroje servera modelu a spracúva navrhnuté
volanie nástroja.

## Vzdelávacie ciele

Po dokončení tejto lekcie budete vedieť:

- Vytvoriť klienta s LLM.
- Plynulo komunikovať so serverom MCP pomocou LLM.
- Poskytnúť lepšiu používateľskú skúsenosť na strane klienta.

## Postup

Klient bude so serverom komunikovať takto:

1. Pripojí sa k serveru a zobrazí zoznam jeho nástrojov a ich vstupných schém.
1. Odošle modelu požiadavku používateľa a definície nástrojov.
1. Ak model navrhne volanie nástroja, odošle toto volanie serveru.
1. Skontroluje výsledok vrátený serverom.

## Cvičenie: Vytvorenie klienta s LLM

V tomto cvičení sa naučíme pridať LLM do klienta.
Vyberte si jeden jazyk a postupujte podľa prepojeného sprievodcu riešením, kde nájdete závislosti,
príkazy, očakávané správanie a postupy riešenia problémov. Ukážky znázorňujú
jednotlivé kroky; nie všetky sú samostatnými programami.

### Nakonfigurujte poskytovateľa modelu

Príklady v TypeScripte, .NET a Ruste používajú Microsoft Foundry.
[Príklad v Pythone](./solution/python/README.md) používa poskytovateľa kompatibilného
s OpenAI a nasledujúci príklad v Jave používa MiniMax. Nakonfigurujte iba
poskytovateľa potrebného pre vami zvolený jazyk.

Pre TypeScript, .NET alebo Rust vytvorte prostriedok Microsoft Foundry,
nasaďte aktívny model, napríklad `gpt-5.1`, a nastavte tieto premenné prostredia:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

Pri volaniach API použite názov nasadenia. Môže sa líšiť od názvu
samotného modelu. Pred výberom modelu si pozrite
[harmonogram ukončenia podpory modelov Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
.

Služba GitHub Models bola ukončená 30. júla 2026.

### -1- Pripojenie k serveru

Najprv vytvorme klienta:

#### TypeScript

Použite [spustiteľné riešenie v TypeScripte](solution/typescript/README.md) s Node.js 26.14.0. Používa `@modelcontextprotocol/client@2.4.0` a pevne nastavuje moderné zisťovanie:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

Použite [sprievodcu riešením v Pythone](./solution/python/README.md) na inštaláciu
závislostí, konfiguráciu poskytovateľa a spustenie úplného klienta.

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

V predchádzajúcom kóde sme:

- Importovali potrebné knižnice pre MCP
- Vytvorili klienta

#### .NET

Použite [sprievodcu riešením v .NET](./solution/dotnet/README.md) na zostavenie
servera a klienta pred spustením príkladu.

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

Spustite kalkulačkový server podľa pokynov v
[sprievodcovi riešením v Jave](./solution/java/README.md).

Najprv budete musieť do súboru `pom.xml` pridať závislosti LangChain4j. Pridajte tieto závislosti, aby ste umožnili integráciu MCP a použitie API MiniMax kompatibilného s OpenAI:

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

Nastavte kľúč API MiniMax a voliteľne aj koncový bod a model.
Predvolený model je `MiniMax-M3.1-Flash`; pre druhý `MiniMax-M3` aktuálny model použite
. Explicitne zadané staršie alebo vlastné hodnoty `MINIMAX_MODEL_ID` sa odovzdávajú
bez zmeny; dostupnosť závisí od vášho koncového bodu. Ak `OPENAI_BASE_URL`
nie je nastavený, `MINIMAX_REGION` podporuje `global_en` a `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

Ak chcete namiesto toho vybrať koncový bod podľa regiónu, vynechajte `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

Potom vytvorte triedu klienta v Jave:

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

V predchádzajúcom kóde sme:

- **Pridali závislosti LangChain4j**: Potrebné na integráciu MCP a použitie API MiniMax kompatibilného s OpenAI
- **Importovali knižnice LangChain4j**: Na integráciu MCP a funkcie konverzačného modelu OpenAI
- **Vytvorili `ChatModel`**: Nakonfigurovaný na používanie MiniMax s vaším kľúčom API MiniMax, koncovým bodom a podporovaným ID modelu
- **Nastavili prenos HTTP**: Pripojenie k serveru MCP na adrese `http://127.0.0.1:8080/mcp` pomocou Streamable HTTP.
- **Vytvorili klienta MCP**: Ktorý bude zabezpečovať komunikáciu so serverom
- **Použili vstavanú podporu MCP v LangChain4j**: Ktorá zjednodušuje integráciu medzi LLM a servermi MCP

#### Rust

Do repozitára uložené [riešenie v Ruste](./solution/rust/README.md) spúšťa
[ukážku first-server v Ruste](../01-first-server/solution/rust/README.md) ako
podriadený proces. Jeho projekt už obsahuje tieto závislosti:

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> Oficiálna knižnica OpenAI pre Rust neexistuje, balík `async-openai` je však [knižnica udržiavaná komunitou](https://docs.rs/async-openai/latest/async_openai/) , ktorá sa bežne používa.

Otvorte súbor `src/main.rs` a nahraďte jeho obsah nasledujúcim kódom:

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

Tento kód nastavuje aplikáciu v Ruste, ktorá sa pripája k serveru MCP a
nasadeniu modelu Microsoft Foundry na komunikáciu s LLM.

> [!IMPORTANT]
> Pred spustením aplikácie nastavte `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`, a
> `AZURE_OPENAI_DEPLOYMENT` .

Výborne, v ďalšom kroku si vypíšme možnosti servera.

### -2- Zoznam možností servera

Teraz sa pripojíme k serveru a vyžiadame si jeho možnosti:

#### TypeScript

Načítajte úplné schémy nástrojov. Modelu neposielajte iba ich `properties` :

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

Pridali sme toto:

- Vypísanie zdrojov a nástrojov. Pri nástrojoch uvádzame aj `input_schema` (položku nástroja `inputSchema` v protokole MCP) , ktorú použijeme neskôr.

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

V predchádzajúcom kóde sme:

- Vypísali nástroje dostupné na serveri MCP
- Pri každom nástroji uviedli názov, opis a schému. Schému čoskoro použijeme na volanie nástrojov.

#### Java

Táto výučbová ukážka nežiada o schválenie.
[Riešenie v Jave](./solution/java/README.md) obaľuje poskytovateľa tak, aby vyžadoval
schválenie pred vykonaním nástroja navrhnutého modelom.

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

V predchádzajúcom kóde sme:

- Vytvorili `McpToolProvider` , ktorý automaticky zisťuje a registruje všetky nástroje zo servera MCP
- Poskytovateľ nástrojov interne zabezpečuje prevod medzi schémami nástrojov MCP a formátom nástrojov LangChain4j
- Tento prístup odstraňuje potrebu ručného vypisovania a prevodu nástrojov

#### Rust

Načítanie nástrojov zo servera MCP sa vykonáva pomocou metódy `list_tools` . Vo svojej funkcii `main` pridajte po nastavení klienta MCP nasledujúci kód:

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -3- Prevod možností servera na nástroje LLM

Po vypísaní možností servera ich treba previesť do formátu, ktorému LLM rozumie. Potom môžeme tieto možnosti poskytnúť nášmu LLM ako nástroje.

#### TypeScript

Odovzdajte úplnú položku MCP `inputSchema` ako položku funkcie modelu `parameters`. Zachovajte `type`, `properties`, `required`a všetky vnorené obmedzenia bez zmeny:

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

1. Najprv vytvorme nasledujúcu konverznú funkciu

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

    Vo funkcii vyššie `convert_to_llm_tools` preberieme odpoveď nástroja MCP a prevedieme ju do formátu, ktorému LLM rozumie.

2. Potom upravme kód klienta tak, aby túto funkciu využíval:

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    Tu pridávame volanie `convert_to_llm_tool` na prevod odpovede nástroja MCP do podoby, ktorú môžeme neskôr odovzdať LLM.

#### .NET

1. Pridajme kód na prevod odpovede nástroja MCP do podoby, ktorej LLM rozumie

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

V predchádzajúcom kóde sme:

- Vytvorili funkciu `ConvertFrom` , ktorá prijíma názov, opis a vstupnú schému.
- Vytvorili OpenAI `ChatTool` zo schémy JSON nástroja MCP.

2. Pozrime sa, ako môžeme upraviť existujúci kód, aby využíval funkciu uvedenú vyššie:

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

V predchádzajúcom kóde sme:

- Upravili funkciu tak, aby previedla odpoveď nástroja MCP na nástroj LLM. Zvýraznime pridaný kód:

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

Odovzdajte úplnú položku `Tool.JsonSchema` do `ConvertFrom`, vrátane `type`, `properties`a `required`. Odovzdaním iba `properties` sa stratia validačné obmedzenia. Lokálna testovacia náhrada modelu overuje túto úplnú schému.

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

V predchádzajúcom kóde sme:

- Definovali jednoduché rozhranie `Bot` na komunikáciu v prirodzenom jazyku
- Použili komponent LangChain4j `AiServices` na automatické prepojenie LLM s poskytovateľom nástrojov MCP
- Framework automaticky zabezpečuje prevod schém nástrojov a volanie funkcií na pozadí
- Tento prístup odstraňuje potrebu ručného prevodu nástrojov – LangChain4j zabezpečuje celý zložitý prevod nástrojov MCP do formátu kompatibilného s LLM

#### Rust

Na prevod odpovede nástroja MCP do formátu, ktorému LLM rozumie, pridáme pomocnú funkciu, ktorá formátuje zoznam nástrojov. Pridajte nasledujúci kód do súboru `main.rs` pod funkciu `main` . Táto funkcia sa bude volať pri odosielaní požiadaviek LLM:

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

Výborne, zatiaľ nie sme pripravení spracúvať používateľské požiadavky, takže sa tomu budeme venovať ďalej.

### -4- Spracovanie promptu používateľa

V tejto časti kódu budeme spracúvať používateľské požiadavky.

#### TypeScript

Riešenie [v TypeScripte](./solution/typescript/README.md) overuje argumenty dodané modelom a žiada
o ich schválenie. Nasledujúca výučbová ukážka
volá nástroje automaticky; nepoužívajte ju s nástrojmi, ktoré majú vedľajšie účinky. Spustite
`npm test` na použitie lokálnej testovacej náhrady modelu; skutočné volania Azure OpenAI vyžadujú
prihlasovacie údaje a tento test ich nepokrýva.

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

1. Pridajme niekoľko importov potrebných na volanie LLM

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. Ďalej pridajme funkciu, ktorá bude volať LLM. Táto výučbová ukážka
    vykonáva volania automaticky;
    [riešenie v Pythone](./solution/python/README.md) namiesto toho vyžaduje schválenie.
    Tento príklad používa
    aktívny model `gpt-5.1` . Pri výbere modelu pre svoju aplikáciu si pozrite
    [harmonogram ukončenia podpory modelov Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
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

    V predchádzajúcom kóde sme:

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. Posledný krok, aktualizujme náš hlavný kód:

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    A je to, toto bol posledný krok. V kóde vyššie:

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

Nasledujúce výukové úryvky vykonávajú navrhnuté nástroje bez schválenia.
Použite [riešenie pre .NET](./solution/dotnet/README.md) na kontrolu a schválenie
názvu nástroja a argumentov pred vykonaním.

1. Ukážme si kód na odoslanie požiadavky LLM s promptom:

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

    V predchádzajúcom kóde sme:

    - Fetched tools from the MCP server, `var tools = await GetMcpTools()`.
    - Defined a user prompt `userMessage`.
    - Constructor an options object specifying model and tools.
    - Made a request towards the LLM.

2. Posledný krok: pozrime sa, či si LLM myslí, že by sme mali zavolať funkciu:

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

    V predchádzajúcom kóde sme:

    - Looped through a list of function calls.
    - For each tool call, parse out name and arguments and call the tool on the MCP server using the MCP client. Finally we print the results.

Tu je celý kód:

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

V predchádzajúcom kóde sme:

- Na interakciu s nástrojmi servera MCP sme používali jednoduché prompty v prirodzenom jazyku
- Framework LangChain4j automaticky zabezpečuje:
  - Prevod používateľských promptov na volania nástrojov, keď je to potrebné
  - Volanie príslušných nástrojov MCP na základe rozhodnutia LLM
  - Spravovanie toku konverzácie medzi LLM a serverom MCP
- Metóda `bot.chat()` vracia odpovede v prirodzenom jazyku, ktoré môžu obsahovať výsledky vykonania nástrojov MCP
- Tento prístup ponúka plynulé používateľské prostredie, v ktorom používatelia nemusia poznať základnú implementáciu MCP

Celého klienta vrátane `Bot` rozhrania nájdete v
[sprievodcovi riešením v jazyku Java](./solution/java/README.md).

#### Rust

Tu sa odohráva väčšina práce. Zavoláme LLM s úvodným používateľským promptom a potom spracujeme odpoveď, aby sme zistili, či treba zavolať nejaké nástroje. Ak áno, zavoláme ich a pokračujeme v konverzácii s LLM, až kým už netreba volať ďalšie nástroje a nedostaneme konečnú odpoveď.

Nasledujúci výukový úryvok vykonáva navrhnuté nástroje bez schválenia.
Použite [riešenie pre Rust](./solution/rust/README.md) na kontrolu a schválenie
názvu nástroja a argumentov pred vykonaním.

Keďže budeme LLM volať viackrát, definujme funkciu, ktorá toto volanie obslúži. Pridajte do svojho `main.rs` súboru nasledujúcu funkciu:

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

Táto funkcia preberá klienta LLM, zoznam správ (vrátane používateľského promptu), nástroje zo servera MCP a odosiela požiadavku LLM, pričom vracia odpoveď.

Odpoveď od LLM bude obsahovať pole `choices`volaní nástrojov `tool_calls` sa vyskytujú. Výsledok budeme musieť spracovať, aby sme zistili, či sú prítomné nejaké volania nástrojov. Vďaka tomu vieme, že LLM požaduje zavolanie konkrétneho nástroja s argumentmi. Pridajte nasledujúci kód na koniec svojho `main.rs` súboru a definujte funkciu na spracovanie odpovede LLM:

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

Ak `tool_calls` sú prítomné, extrahuje informácie o nástroji, zavolá server MCP s požiadavkou na nástroj a pridá výsledky do správ konverzácie. Potom pokračuje v konverzácii s LLM a správy sa aktualizujú o odpoveď asistenta a výsledky volaní nástrojov.

Na získanie informácií o volaní nástroja, ktoré LLM vracia pri volaniach MCP, pridáme ďalšiu pomocnú funkciu, ktorá vyberie všetko potrebné na uskutočnenie volania. Pridajte nasledujúci kód na koniec svojho `main.rs` súboru:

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

Keď už máme všetky časti pripravené, môžeme spracovať úvodný používateľský prompt a zavolať LLM. Aktualizujte svoju `main` funkciu tak, aby obsahovala nasledujúci kód:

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

Týmto sa odošle požiadavka LLM s úvodným používateľským promptom, ktorý žiada o súčet dvoch čísel, a odpoveď sa spracuje tak, aby sa dynamicky obslúžili volania nástrojov.

Výborne, podarilo sa vám to!

## Zadanie

Vezmite kód z cvičenia a rozšírte server o ďalšie nástroje. Potom vytvorte klienta s LLM, ako v cvičení, a otestujte ho rôznymi promptmi, aby ste sa uistili, že sa všetky nástroje servera volajú dynamicky. Takto vytvorený klient poskytuje koncovým používateľom skvelé používateľské prostredie: môžu používať prompty namiesto presných príkazov klienta a nemusia vedieť, že sa volá nejaký server MCP.

## Riešenie

[Riešenie](./solution/README.md)

## Kľúčové poznatky

- Pridanie LLM ku klientovi poskytuje používateľom lepší spôsob interakcie so servermi MCP.
- Odpoveď servera MCP treba previesť do formy, ktorej LLM porozumie.

## Overte si svoje porozumenie

Vykonáva model nástroj MCP priamo? Nie. Klient prijíma
výber nástroja modelom a volá server. Niektorí klienti vracajú výsledok
modelu; príklady v TypeScript a .NET ho namiesto toho vypisujú.

## Ukážky

- [Kalkulačka v jazyku Java](../samples/java/calculator/README.md)
- [Kalkulačka .NET](../../../../03-GettingStarted/samples/csharp)
- [Kalkulačka JavaScript](../samples/javascript/README.md)
- [Kalkulačka TypeScript](../samples/typescript/README.md)
- [Kalkulačka Python](../../../../03-GettingStarted/samples/python)
- [Kalkulačka Rust](../../../../03-GettingStarted/samples/rust)

## Ďalšie zdroje

## Čo ďalej

- Ďalej: [Používanie servera pomocou Visual Studio Code](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->