# LLM-iga kliendi loomine

See õppetund põhineb [MCP spetsifikatsioonil 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tase:** Algaja. **Eeldatav ajakulu:** 45–90 minutit, seadistamisele kuluvat aega arvestamata
ja teenuse ettevalmistamisele kuluvat aega. **Eeldus:** [Kliendi loomine](../02-client/README.md).
Mõned näited vajavad välist mudeliteenust ja juurdepääsuandmeid.

**Teekond:** [Eelmine: Kliendi loomine](../02-client/README.md) |
[Järgmine: VS Code](../04-vscode/README.md).

> [!NOTE]
> Java näited loovad ühenduse Streamable HTTP kaudu aadressil
> `http://127.0.0.1:8080/mcp`. Java kalkulaatoriserver lepib MCP-s kokku
> `2026-07-28` kaasaegse tuvastamise kaudu, ilma pärandvaruvariandita.

Seni oled loonud serveri ja kliendi, mis kutsub seda otse. Selles
õppetunnis lisad kliendile suure keelemudeli (LLM-i) . Mudel saab
loomulikus keeles päringut tõlgendada ja MCP tööriista soovitada; seejärel klient
saadab selle tööriistakutse serverile. Vaata tööriistakutsed üle, enne kui lubad
kõrvalmõjudega toiminguid. Pythoni, TypeScripti, .NET-i, Java ja Rusti
lahendused küsivad kinnitust. Kasuta harjutuses ainult usaldusväärseid, mittehävitavaid tööriistu.
Allpool toodud õppematerjali koodinäited ei sisalda kõik neid kinnituskontrolle; kasuta
lingitud terviklahendusi, mitte kaitseta koodinäidete kopeerimist.
Mudelipakkujale saadetakse viibad, tööriistade määratlused ja mõnes näites ka tööriistade tulemused.
Ära kasuta tundlikke andmeid ning tutvu pakkuja tingimuste ja kuludega.

## Ülevaade

Õpi, kuidas klient pakub serveri tööriistu mudelile ja käsitleb soovitatud
tööriistakutset.

## Õpieesmärgid

Selle õppetunni lõpuks oskad:

- Luua LLM-iga kliendi.
- Suhelda sujuvalt LLM-i abil MCP-serveriga.
- Pakkuda kliendi poolel lõppkasutajale paremat kasutuskogemust.

## Lähenemine

Klient suhtleb serveriga järgmiselt:

1. Loo ühendus serveriga ning loetle selle tööriistad ja sisendskeemid.
1. Saada kasutaja päring ja tööriistade määratlused mudelile.
1. Kui mudel soovitab tööriistakutset, saada see kutse serverile.
1. Kontrolli serveri tagastatud tulemust.

## Harjutus: LLM-iga kliendi loomine

Selles harjutuses õpime lisama kliendile LLM-i.
Vali üks keel ja järgi selle lingitud lahendusjuhendit, kust leiad sõltuvused,
käsud, oodatava käitumise ja veaotsingu juhised. Koodinäited illustreerivad
iga sammu; need pole kõik eraldiseisvad programmid.

### Mudelipakkuja seadistamine

TypeScripti, .NET-i ja Rusti näited kasutavad Microsoft Foundryt. TypeScripti
[Pythoni näide](./solution/python/README.md) kasutab OpenAI-ga ühilduvat
pakkujat ning allolev Java näide kasutab MiniMaxi. Seadista ainult enda valitud keele jaoks vajalik
pakkuja.

TypeScripti, .NET-i või Rusti puhul loo Microsoft Foundry ressurss,
juuruta aktiivne mudel, näiteks `gpt-5.1`, ning määra need keskkonnamuutujad:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

Kasuta API-kutsetes juurutuse nime. See võib erineda aluseks oleva mudeli
nimest. Enne mudeli valimist tutvu
[Microsoft Foundry mudelite kasutuselt kõrvaldamise ajakavaga](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
.

GitHub Models lõpetati 30. juulil 2026.

### -1- Serveriga ühenduse loomine

Kõigepealt loome kliendi:

#### TypeScript

Kasuta [käivitatavat TypeScripti lahendust](solution/typescript/README.md) koos Node.js 26.14.0-ga. See kasutab `@modelcontextprotocol/client@2.4.0` ja fikseerib kaasaegse tuvastamise:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

Kasuta [Pythoni lahendusjuhendit](./solution/python/README.md) et paigaldada
sõltuvused, seadistada pakkuja ja käivitada terviklik klient.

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

Eelmises koodis tegime järgmist:

- Importisime MCP jaoks vajalikud teegid
- Lõime kliendi

#### .NET

Kasuta [.NET-i lahendusjuhendit](./solution/dotnet/README.md) et kompileerida
server ja klient enne näite käivitamist.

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

Käivita kalkulaatoriserver Java lahendusjuhendis kirjeldatud viisil
[Java lahendusjuhendis](./solution/java/README.md).

Kõigepealt tuleb lisada oma `pom.xml` faili LangChain4j sõltuvused, et võimaldada MCP-integratsiooni ja OpenAI-ga ühilduvat MiniMaxi API-t:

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

Määra oma MiniMaxi API-võti ja soovi korral lõpp-punkt ning mudel.
Vaikemudel on `MiniMax-M3.1-Flash`; teise `MiniMax-M3` praeguse mudeli jaoks kasuta
väärtusi. Selgesõnalised pärand- või kohandatud `MINIMAX_MODEL_ID` väärtused edastatakse
muutmata; saadavus sõltub lõpp-punktist. Kui `OPENAI_BASE_URL`
pole määratud, `MINIMAX_REGION` toetab `global_en` ja `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

Piirkonna järgi lõpp-punkti valimiseks jäta selle asemel `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

Seejärel loo Java kliendiklass:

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

Eelmises koodis tegime järgmist:

- **Lisasime LangChain4j sõltuvused**: Need on vajalikud MCP-integratsiooni ja OpenAI-ga ühilduva MiniMaxi API jaoks
- **Importisime LangChain4j teegid**: MCP-integratsiooni ja OpenAI vestlusmudeli funktsionaalsuse jaoks
- **Lõime `ChatModel`**: Seadistasime selle kasutama MiniMaxi, kasutades sinu MiniMaxi API-võtit, lõpp-punkti ja toetatud mudeli ID-d
- **Seadistasime HTTP-edastuse**: Loo ühendus MCP-serveriga aadressil `http://127.0.0.1:8080/mcp` Streamable HTTP kaudu.
- **Lõime MCP-kliendi**: mis haldab serveriga suhtlemist
- **Kasutasime LangChain4j sisseehitatud MCP-tuge**: mis lihtsustab LLM-ide ja MCP-serverite integreerimist

#### Rust

Versioonihalduses olev [Rusti lahendus](./solution/rust/README.md) käivitab
[esimese serveri Rusti näidise](../01-first-server/solution/rust/README.md) alamprotsessina. Selle projekti sõltuvused on juba olemas:
projektis.

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> Rustil pole ametlikku OpenAI teeki, kuid `async-openai` crate on [kogukonna hallatav teek](https://docs.rs/async-openai/latest/async_openai/) mida kasutatakse laialdaselt.

Ava `src/main.rs` fail ja asenda selle sisu järgmise koodiga:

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

See kood seadistab Rusti rakenduse, mis loob ühenduse MCP-serveri ja
LLM-iga suhtlemiseks mõeldud Microsoft Foundry mudelijuurutusega.

> [!IMPORTANT]
> Määra `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`ja
> `AZURE_OPENAI_DEPLOYMENT` enne rakenduse käivitamist.

Hästi, järgmisena loetleme serveri võimalused.

### -2- Serveri võimaluste loetlemine

Nüüd loome ühenduse serveriga ja pärime selle võimaluste kohta:

#### TypeScript

Hangi tööriistade täielikud skeemid. Ära saada mudelile ainult nende `properties` välja:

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

Lisatud on järgmine:

- Loetlesime ressursid ja tööriistad ning kuvasime need. Tööriistade puhul loetleme ka `input_schema` (tööriista `inputSchema` MCP-protokollis,) mida kasutame hiljem.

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

Eelmises koodis tegime järgmist:

- Loetlesime MCP-serveris saadaolevad tööriistad
- Loetlesime iga tööriista nime, kirjelduse ja skeemi. Viimast kasutame peagi tööriistade kutsumiseks.

#### Java

See õppematerjali koodinäide ei küsi kinnitust. Java
[lahendus](./solution/java/README.md) mähib pakkuja nii, et enne mudeli soovitatud tööriista täitmist tuleb
selleks luba anda.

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

Eelmises koodis tegime järgmist:

- Lõime `McpToolProvider` mis tuvastab ja registreerib automaatselt kõik MCP-serveri tööriistad
- Tööriistapakkuja teisendab MCP tööriistade skeemid LangChain4j tööriistavormingusse
- See lähenemine väldib käsitsi tööriistade loetlemist ja teisendamist

#### Rust

Tööriistade toomine MCP-serverist toimub `list_tools` meetodi abil. Sinu `main` funktsioonis lisa pärast MCP-kliendi seadistamist järgmine kood:

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -3- Serveri võimaluste teisendamine LLM-i tööriistadeks

Järgmise sammuna pärast serveri võimaluste loetlemist teisendame need vormingusse, millest LLM aru saab. Seejärel saame pakkuda neid võimalusi LLM-ile tööriistadena.

#### TypeScript

Edasta kogu MCP `inputSchema` mudeli funktsioonile `parameters`. Säilita `type`, `properties`, `required`ja kõik pesastatud piirangud muutmata:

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

1. Kõigepealt loome järgmise teisendusfunktsiooni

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

    Ülaltoodud funktsioonis `convert_to_llm_tools` võtame MCP tööriistavastuse ja teisendame selle vormingusse, millest LLM aru saab.

2. Järgmisena uuendame kliendi koodi, et kasutada seda funktsiooni järgmiselt:

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    Siin lisame kutse funktsioonile `convert_to_llm_tool` et teisendada MCP tööriistavastus millekski, mida saame hiljem LLM-ile edastada.

#### .NET

1. Lisame koodi, mis teisendab MCP tööriistavastuse vormingusse, millest LLM aru saab

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

Eelmises koodis tegime järgmist:

- Lõime funktsiooni `ConvertFrom` mis võtab sisendiks nime, kirjelduse ja sisendskeemi.
- Lõime OpenAI `ChatTool` MCP tööriista JSON-skeemi põhjal.

2. Vaatame, kuidas olemasolevat koodi uuendada, et seda funktsiooni kasutada:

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

Eelmises koodis tegime järgmist:

- Uuendasime funktsiooni, et teisendada MCP tööriistavastus LLM-i tööriistaks. Tõstame lisatud koodi esile:

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

Edasta kogu `Tool.JsonSchema` funktsioonile `ConvertFrom`, sealhulgas `type`, `properties`ja `required`. Ainult `properties` edastamisel lähevad valideerimispiirangud kaotsi. Kohalik mudelifiksaator kontrollib kogu skeemi.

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

Eelmises koodis tegime järgmist:

- Määratlesime lihtsa `Bot` liidese loomulikus keeles suhtlemiseks
- Kasutasime LangChain4j `AiServices` et siduda LLM automaatselt MCP tööriistapakkujaga
- Raamistik käsitleb tööriista skeemi teisendamist ja funktsiooni kutsumist automaatselt taustal
- See lähenemine välistab käsitsi tööriistade teisendamise – LangChain4j hoolitseb kogu MCP tööriistade LLM-iga ühilduvasse vormingusse teisendamise keerukuse eest

#### Rust

MCP tööriistavastuse teisendamiseks vormingusse, millest LLM aru saab, lisame abifunktsiooni, mis vormindab tööriistade loendi. Lisa järgmine kood oma `main.rs` faili, allapoole `main` funktsiooni. Seda kutsutakse LLM-ile päringuid tehes:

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

Hästi, nüüd oleme valmis kasutajapäringuid käsitlema. Järgmisena tegeleme sellega.

### -4- Kasutaja päringu käsitlemine

Selles koodiosas käsitleme kasutajapäringuid.

#### TypeScript

TypeScripti [lahendus](./solution/typescript/README.md) valideerib mudeli esitatud argumendid ja küsib nende täitmiseks
luba. Järgnev õppematerjali koodinäide kutsub tööriistu automaatselt; ära kasuta seda kõrvalmõjudega tööriistadega. Käivita
kohaliku mudelifiksaatoriga; Azure OpenAI reaalajas päringud nõuavad
`npm test` juurdepääsuandmeid, mida see test ei hõlma.
ja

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

1. Lisame mõned impordid, mida on vaja LLM-i kutsumiseks

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. Järgmisena lisame funktsiooni, mis kutsub LLM-i. See õppematerjali koodinäide
    käivitab kutsed automaatselt;
    [Pythoni lahendus](./solution/python/README.md) nõuab selle asemel kinnitust.
    See näide kasutab
    aktiivset `gpt-5.1` mudelit. Mudeli valimisel tutvu
    [Microsoft Foundry mudelite kasutuselt kõrvaldamise ajakavaga](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    oma rakenduse jaoks mudelit valides.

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

    Eelmises koodis tegime järgmist:

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. Viimase sammuna uuendame põhikoodi:

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    See oligi viimane samm. Ülaltoodud koodis me:

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

Järgmised õpetusnäited käivitavad soovitatud tööriistu ilma heakskiiduta.
Kasuta [.NET-i lahendust](./solution/dotnet/README.md) tööriista nime ja argumentide ülevaatamiseks ning heakskiitmiseks
enne käivitamist.

1. Vaatame, milline kood on vajalik LLM-ile päringu saatmiseks:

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

    Eelnevas koodis me:

    - Fetched tools from the MCP server, `var tools = await GetMcpTools()`.
    - Defined a user prompt `userMessage`.
    - Constructor an options object specifying model and tools.
    - Made a request towards the LLM.

2. Teeme veel viimase sammu ja vaatame, kas LLM leiab, et peaksime funktsiooni välja kutsuma:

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

    Eelnevas koodis me:

    - Looped through a list of function calls.
    - For each tool call, parse out name and arguments and call the tool on the MCP server using the MCP client. Finally we print the results.

Siin on kogu kood:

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

Eelnevas koodis me:

- kasutasime MCP-serveri tööriistadega suhtlemiseks lihtsaid loomulikus keeles viipasid
- LangChain4j raamistik tegeleb automaatselt järgmisega:
  - teisendab kasutaja viibad vajaduse korral tööriistakutseteks
  - kutsub LLM-i otsuse põhjal välja sobivad MCP-tööriistad
  - haldab LLM-i ja MCP-serveri vahelist vestlusvoogu
- Meetod `bot.chat()` tagastab loomulikus keeles vastused, mis võivad sisaldada MCP-tööriistade käivitamise tulemusi
- See lähenemisviis tagab sujuva kasutuskogemuse, sest kasutajad ei pea teadma aluseks oleva MCP teostuse üksikasju

Täieliku kliendi, sealhulgas `Bot` liidese kohta vaata
[Java lahenduse juhendit](./solution/java/README.md).

#### Rust

Siin toimub suurem osa tööst. Kutsume LLM-i välja kasutaja esialgse viibaga ja töötleme seejärel vastust, et selgitada välja, kas mõni tööriist tuleb välja kutsuda. Kui jah, kutsume need tööriistad välja ja jätkame vestlust LLM-iga, kuni rohkem tööriistakutseid pole vaja ning saame lõpliku vastuse.

Järgmine õpetusnäide käivitab soovitatud tööriistu ilma heakskiiduta.
Kasuta [Rusti lahendust](./solution/rust/README.md) tööriista nime ja argumentide ülevaatamiseks ning heakskiitmiseks
enne käivitamist.

Kutsume LLM-i välja mitu korda, seega määratleme funktsiooni, mis seda kutset haldab. Lisa järgmine funktsioon oma `main.rs` faili:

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

See funktsioon võtab vastu LLM-i kliendi, sõnumite loendi (koos kasutaja viibaga), MCP-serveri tööriistad ja saadab päringu LLM-ile ning tagastab vastuse.

LLM-i vastus sisaldab massiivi `choices`. Peame tulemust töötlema, et kontrollida, kas mõni `tool_calls` on olemas. See annab meile teada, et LLM palub argumentidega välja kutsuda konkreetset tööriista. Lisa järgmine kood oma `main.rs` faili lõppu, et määratleda LLM-i vastuse käsitlemise funktsioon:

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

Kui `tool_calls` on olemas, eraldab see tööriista teabe, saadab tööriistapäringu MCP-serverile ja lisab tulemused vestluse sõnumitesse. Seejärel jätkab vestlust LLM-iga ning sõnumeid täiendatakse assistendi vastuse ja tööriistakutse tulemustega.

LLM-i MCP-kutsete jaoks tagastatud tööriistakutse teabe eraldamiseks lisame veel ühe abifunktsiooni, mis eraldab kogu kutse tegemiseks vajaliku teabe. Lisa järgmine kood oma `main.rs` faili lõppu:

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

Kui kõik osad on paigas, saame nüüd töödelda kasutaja esialgset viipa ja kutsuda LLM-i välja. Uuenda oma `main` funktsiooni ja lisa sinna järgmine kood:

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

See esitab LLM-ile kasutaja esialgse viiba, milles palutakse kahe arvu summa, ning töötleb vastust, et käsitleda tööriistakutseid dünaamiliselt.

Suurepärane, said hakkama!

## Ülesanne

Võta harjutuse kood ja täienda serverit veel mõne tööriistaga. Seejärel loo harjutuse eeskujul LLM-iga klient ning katseta seda erinevate viipadega, et veenduda, et kõik serveri tööriistad kutsutakse dünaamiliselt välja. Selline kliendi loomise viis tagab lõppkasutajale suurepärase kasutuskogemuse: nad saavad kasutada täpsete kliendikäskude asemel viipasid ega pea teadma, et välja kutsutakse MCP-server.

## Lahendus

[Lahendus](./solution/README.md)

## Põhipunktid

- LLM-i lisamine kliendile annab kasutajatele parema võimaluse MCP-serveritega suhelda.
- MCP-serveri vastus tuleb teisendada kujule, millest LLM aru saab.

## Kontrolli oma arusaamist

Kas mudel käivitab MCP-tööriista otse? Ei. Klient saab teada
mudeli valitud tööriista ja kutsub serveri välja. Mõned kliendid tagastavad tulemuse
mudelile; TypeScripti ja .NET-i näited väljastavad selle hoopis.

## Näited

- [Java kalkulaator](../samples/java/calculator/README.md)
- [.NET-i kalkulaator](../../../../03-GettingStarted/samples/csharp)
- [JavaScripti kalkulaator](../samples/javascript/README.md)
- [TypeScripti kalkulaator](../samples/typescript/README.md)
- [Pythoni kalkulaator](../../../../03-GettingStarted/samples/python)
- [Rusti kalkulaator](../../../../03-GettingStarted/samples/rust)

## Lisaressursid

## Mis järgmiseks?

- Järgmisena: [Serveri kasutamine Visual Studio Code'iga](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->