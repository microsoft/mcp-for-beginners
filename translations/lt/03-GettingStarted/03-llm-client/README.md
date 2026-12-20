# Kliento su LLM kūrimas

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Lygis:** Pradedantiesiems. **Numatoma trukmė:** 45–90 minučių, neįskaitant parengimo
ir paslaugų parengimo. **Būtina sąlyga:** [Sukurti klientą](../02-client/README.md).
Kai kuriems pavyzdžiams reikia išorinės modelio paslaugos ir prisijungimo duomenų.

**Mokymosi seka:** [Ankstesnė: Kliento kūrimas](../02-client/README.md) |
[Kita: VS Code](../04-vscode/README.md).

> [!NOTE]
> „Java“ klientų pavyzdžiai jungiasi per srautinį HTTP adresu
> `http://127.0.0.1:8080/mcp`. „Java“ skaičiuotuvo serveris derasi dėl MCP
> `2026-07-28` naudodamas šiuolaikinį aptikimą, be senstelėjusio atsarginio mechanizmo.

Iki šiol sukūrėte serverį ir klientą, kuris tiesiogiai jį iškviečia. Šioje
pamokoje prie kliento pridėsite didelį kalbos modelį (LLM) . Modelis gali
interpretuoti natūralios kalbos užklausą ir pasiūlyti MCP įrankį; tada klientas
nusiunčia to įrankio iškvietimą serveriui. Prieš leisdami atlikti
šalutinį poveikį galinčias sukelti operacijas, peržiūrėkite įrankių iškvietimus. „Python“, „TypeScript“, „.NET“, „Java“ ir „Rust“
sprendimuose prašoma patvirtinimo. Šiam pratimui naudokite tik patikimus, žalos nedarančius įrankius.
Toliau pateiktuose mokomuosiuose kodo fragmentuose ne visur yra šie patvirtinimo patikrinimai; naudokite
susietus užbaigtus sprendimus, o ne kopijuokite neapsaugotą fragmentą.
Užklausos, įrankių aprašai ir kai kuriuose pavyzdžiuose įrankių rezultatai siunčiami
modelio teikėjui. Nenaudokite jautrių duomenų ir patikrinkite teikėjo sąlygas bei kainas.

## Apžvalga

Sužinosite, kaip klientas pateikia serverio įrankius modeliui ir apdoroja jo pasiūlytą
įrankio iškvietimą.

## Mokymosi tikslai

Baigę šią pamoką galėsite:

- Sukurti klientą su LLM.
- Sklandžiai sąveikauti su MCP serveriu naudojant LLM.
- Pagerinti galutinio naudotojo patirtį kliento pusėje.

## Veikimo principas

Štai kaip klientas sąveikaus su serveriu:

1. Prisijungti prie serverio ir išvardyti jo įrankius bei jų įvesties schemas.
1. Nusiųsti naudotojo užklausą ir įrankių aprašus modeliui.
1. Jei modelis pasiūlo įrankio iškvietimą, nusiųsti tą iškvietimą serveriui.
1. Patikrinti serverio grąžintą rezultatą.

## Pratimas: kliento su LLM kūrimas

Šiame pratime sužinosime, kaip prie kliento pridėti LLM.
Pasirinkite vieną kalbą ir vadovaukitės susietu sprendimo vadovu, kuriame rasite priklausomybes,
komandas, numatomą veikimą ir trikčių šalinimo informaciją. Kodo fragmentai iliustruoja
kiekvieną veiksmą, tačiau ne visi jie yra savarankiškos programos.

### Modelio teikėjo konfigūravimas

„TypeScript“, „.NET“ ir „Rust“ pavyzdžiuose naudojama „Microsoft Foundry“.
[„Python“ pavyzdyje](./solution/python/README.md) naudojamas su „OpenAI“ suderinamas
teikėjas, o toliau pateiktame „Java“ pavyzdyje – „MiniMax“. Konfigūruokite tik
pasirinktai kalbai reikalingą teikėją.

Jei naudojate „TypeScript“, „.NET“ arba „Rust“, sukurkite „Microsoft Foundry“ išteklių,
įdiekite aktyvų modelį, pvz., `gpt-5.1`, ir nustatykite šiuos aplinkos kintamuosius:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

API iškvietimuose naudokite diegimo pavadinimą. Jis gali skirtis nuo bazinio modelio
pavadinimo. Prieš pasirinkdami modelį peržiūrėkite
[„Microsoft Foundry“ modelių naudojimo nutraukimo tvarkaraštį](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
.

„GitHub Models“ veikla nutraukta 2026 m. liepos 30 d.

### -1- Prisijungimas prie serverio

Pirmiausia sukurkime klientą:

#### „TypeScript“

Naudokite [veikiantį „TypeScript“ sprendimą](solution/typescript/README.md) su „Node.js“ 26.14.0. Jame naudojamas `@modelcontextprotocol/client@2.4.0` ir įjungtas šiuolaikinis aptikimas:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### „Python“

Vadovaukitės [„Python“ sprendimo vadovu](./solution/python/README.md) ir įdiekite
priklausomybes, sukonfigūruokite teikėją ir paleiskite visą klientą.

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

Ankstesniame kode mes:

- Importavome reikalingas MCP bibliotekas
- Sukūrėme klientą

#### .NET

Vadovaukitės [.NET sprendimo vadovu](./solution/dotnet/README.md) ir sukurkite
serverį bei klientą prieš paleisdami pavyzdį.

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

#### „Java“

Paleiskite skaičiuotuvo serverį, kaip aprašyta
[„Java“ sprendimo vadove](./solution/java/README.md).

Pirmiausia į failą reikia įtraukti „LangChain4j“ priklausomybes `pom.xml` . Pridėkite šias priklausomybes, kad įgalintumėte MCP integraciją ir su „OpenAI“ suderinamą „MiniMax“ API:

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

Nustatykite „MiniMax“ API raktą ir, jei norite, galinį punktą bei modelį.
Numatytasis modelis yra `MiniMax-M3.1-Flash`; kitam `MiniMax-M3` dabartiniam modeliui naudokite
. Aiškiai nurodytos senstelėjusios arba pasirinktinės `MINIMAX_MODEL_ID` reikšmės perduodamos
nepakeistos; prieinamumas priklauso nuo jūsų galinio punkto. Jei `OPENAI_BASE_URL`
nenustatytas, `MINIMAX_REGION` palaiko `global_en` ir `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

Jei norite pasirinkti galinį punktą pagal regioną, nenurodykite `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

Tada sukurkite „Java“ kliento klasę:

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

Ankstesniame kode mes:

- **Pridėjome „LangChain4j“ priklausomybes**: Jos būtinos MCP integracijai ir su „OpenAI“ suderinamai „MiniMax“ API
- **Importavome „LangChain4j“ bibliotekas**: Jos reikalingos MCP integracijai ir „OpenAI“ pokalbių modelio funkcijoms
- **Sukūrėme `ChatModel`**: Sukonfigūravome naudoti „MiniMax“ su jūsų „MiniMax“ API raktu, galiniu punktu ir palaikomu modelio ID
- **Nustatėme HTTP transportą**: Prisijungiama prie MCP serverio adresu `http://127.0.0.1:8080/mcp` naudojant srautinį HTTP.
- **Sukūrėme MCP klientą**: Jis tvarkys ryšį su serveriu
- **Naudojome „LangChain4j“ integruotą MCP palaikymą**: Jis supaprastina LLM ir MCP serverių integraciją

#### „Rust“

Įtrauktas į saugyklą [„Rust“ sprendimas](./solution/rust/README.md) paleidžia
[pirmojo serverio „Rust“ pavyzdį](../01-first-server/solution/rust/README.md) kaip
antrinį procesą. Šiame projekte šios priklausomybės jau įtrauktos:

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> Oficialios „OpenAI“ bibliotekos, skirtos „Rust“, nėra, tačiau `async-openai` paketas [yra bendruomenės prižiūrima biblioteka](https://docs.rs/async-openai/latest/async_openai/) ir yra plačiai naudojamas.

Atidarykite `src/main.rs` failą ir pakeiskite jo turinį šiuo kodu:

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

Šis kodas nustato „Rust“ programą, kuri prisijungia prie MCP serverio ir
„Microsoft Foundry“ modelio diegimo, skirto LLM sąveikoms.

> [!IMPORTANT]
> Nustatykite `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`ir
> `AZURE_OPENAI_DEPLOYMENT` prieš paleisdami programą.

Puiku, kitame žingsnyje išvardykime serverio galimybes.

### -2- Serverio galimybių sąrašo gavimas

Dabar prisijungsime prie serverio ir paprašysime pateikti jo galimybes:

#### „TypeScript“

Gaukite visas įrankių schemas. Siųsdami modeliui nenurodykite vien jų `properties` :

```typescript
const toolsResult = await client.listTools();
const tools = toolsResult.tools.map(tool => ({
  type: "function" as const,
  function: { name: tool.name, description: tool.description, parameters: tool.inputSchema },
}));
```

#### „Python“

```python
resources = await client.list_resources()
print([str(resource.uri) for resource in resources.resources])
tools = await client.list_tools()
for tool in tools.tools:
    print(tool.name, tool.input_schema)
```

Štai ką pridėjome:

- Išvardijome ir išspausdinome išteklius bei įrankius. Įrankiams taip pat išvardijome `input_schema` (įrankio `inputSchema` MCP protokole) , kurią naudosime vėliau.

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

Ankstesniame kode mes:

- Išvardijome MCP serveryje prieinamus įrankius
- Kiekvienam įrankiui išvardijome pavadinimą, aprašą ir jo schemą. Pastarąją netrukus naudosime įrankiams iškviesti.

#### „Java“

Šiame mokomajame fragmente patvirtinimo neprašoma. „Java“
[sprendime](./solution/java/README.md) teikėjas apgaubiamas taip, kad prieš vykdant modelio pasiūlytą įrankį būtų reikalaujama
patvirtinimo.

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

Ankstesniame kode mes:

- Sukūrėme `McpToolProvider` , kuris automatiškai aptinka ir užregistruoja visus MCP serverio įrankius
- Įrankių teikėjas viduje tvarko MCP įrankių schemų konvertavimą į „LangChain4j“ įrankių formatą
- Taip išvengiama rankinio įrankių sąrašo sudarymo ir konvertavimo

#### „Rust“

Įrankiai iš MCP serverio gaunami naudojant `list_tools` metodą. Savo `main` funkcijoje, nustatę MCP klientą, pridėkite šį kodą:

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -3- Serverio galimybių konvertavimas į LLM įrankius

Išvardijus serverio galimybes, kitas žingsnis – konvertuoti jas į LLM suprantamą formatą. Tai padarę galėsime pateikti šias galimybes LLM kaip įrankius.

#### „TypeScript“

Perduokite visą MCP `inputSchema` kaip modelio funkcijos `parameters`. Palikite nepakeistus `type`, `properties`, `required`ir visus įdėtinius apribojimus:

```typescript
import type { Tool } from "@modelcontextprotocol/client";

function openAiToolAdapter(tool: Tool) {
  return {
    type: "function" as const,
    function: { name: tool.name, description: tool.description, parameters: tool.inputSchema },
  };
}
```

#### „Python“

1. Pirmiausia sukurkime šią konvertavimo funkciją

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

    Pirmiau pateiktoje funkcijoje `convert_to_llm_tools` paimame MCP įrankio atsaką ir konvertuojame jį į LLM suprantamą formatą.

2. Toliau atnaujinkime kliento kodą, kad būtų naudojama ši funkcija:

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    Čia pridedame iškvietimą `convert_to_llm_tool` , kuris konvertuoja MCP įrankio atsaką į formatą, kurį vėliau galėsime pateikti LLM.

#### .NET

1. Pridėkime kodą, kuris MCP įrankio atsaką konvertuoja į LLM suprantamą formatą

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

Ankstesniame kode mes:

- Sukūrėme funkciją `ConvertFrom` , kuriai perduodamas pavadinimas, aprašas ir įvesties schema.
- Sukūrėme „OpenAI“ `ChatTool` iš MCP įrankio JSON schemos.

2. Pažiūrėkime, kaip atnaujinti esamą kodą ir pasinaudoti šia funkcija:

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

Ankstesniame kode mes:

- Atnaujinome funkciją, kad MCP įrankio atsaką konvertuotų į LLM įrankį. Apžvelkime pridėtą kodą:

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

Perduokite visą `Tool.JsonSchema` į `ConvertFrom`, įskaitant `type`, `properties`ir `required`. Perduodant tik `properties` prarandami tikrinimo apribojimai. Vietinio modelio imitavimo bandymas patikrina, ar perduodama visa schema.

#### „Java“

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

Ankstesniame kode mes:

- Apibrėžėme paprastą `Bot` natūraliosios kalbos sąveikos sąsają
- Naudojome „LangChain4j“ `AiServices` , kad LLM būtų automatiškai susietas su MCP įrankių teikėju
- Sistema automatiškai atlieka įrankių schemų konvertavimą ir funkcijų iškvietimą
- Taip nereikia įrankių konvertuoti rankiniu būdu – „LangChain4j“ pasirūpina viskuo, ko reikia MCP įrankiams konvertuoti į LLM suderinamą formatą

#### „Rust“

Kad MCP įrankio atsaką konvertuotume į LLM suprantamą formatą, pridėsime pagalbinę funkciją, kuri suformatuoja įrankių sąrašą. Pridėkite šį kodą į savo `main.rs` failą, po `main` funkcijos. Ji bus iškviečiama siunčiant užklausas LLM:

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

Puiku, dabar jau galime apdoroti naudotojų užklausas, tad pereikime prie to.

### -4- Naudotojo užklausos apdorojimas

Šioje kodo dalyje apdorosime naudotojų užklausas.

#### „TypeScript“

„ [TypeScript“ sprendimas](./solution/typescript/README.md) patikrina argumentus ir prašo patvirtinimo
modelio pateiktiems argumentams. Toliau pateiktame mokomajame fragmente
įrankiai iškviečiami automatiškai; nenaudokite jo su įrankiais, galinčiais sukelti šalutinį poveikį. Paleiskite
`npm test` vietinio modelio imitavimo bandymui; tiesioginiams „Azure OpenAI“ iškvietimams reikia
prisijungimo duomenų, o šis bandymas jų neapima.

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

#### „Python“

1. Pridėkime importus, reikalingus LLM iškviesti

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. Toliau pridėkime funkciją, kuri iškvies LLM. Šiame mokomajame fragmente
    iškvietimai vykdomi automatiškai;
    [„Python“ sprendime](./solution/python/README.md) reikalaujama patvirtinimo.
    Šiame pavyzdyje naudojamas
    aktyvusis `gpt-5.1` modelis. Rinkdamiesi programai modelį, peržiūrėkite
    [„Microsoft Foundry“ modelių naudojimo nutraukimo tvarkaraštį](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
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

    Ankstesniame kode mes:

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. Paskutinis žingsnis – atnaujinkime pagrindinį kodą:

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    Štai ir paskutinis žingsnis. Anksčiau pateiktame kode:

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

Toliau pateikti mokomieji fragmentai vykdo siūlomus įrankius be patvirtinimo.
Naudokite [.NET sprendimą](./solution/dotnet/README.md) kad peržiūrėtumėte ir patvirtintumėte
įrankio pavadinimą ir argumentus prieš vykdymą.

1. Parodykime, kaip pateikti užklausą LLM:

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

    Anksčiau pateiktame kode mes:

    - Fetched tools from the MCP server, `var tools = await GetMcpTools()`.
    - Defined a user prompt `userMessage`.
    - Constructor an options object specifying model and tools.
    - Made a request towards the LLM.

2. Liko paskutinis žingsnis – pažiūrėkime, ar LLM mano, kad turėtume iškviesti funkciją:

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

    Anksčiau pateiktame kode mes:

    - Looped through a list of function calls.
    - For each tool call, parse out name and arguments and call the tool on the MCP server using the MCP client. Finally we print the results.

Štai visas kodas:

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

Anksčiau pateiktame kode mes:

- Naudojome paprastas natūralios kalbos užklausas sąveikai su MCP serverio įrankiais
- „LangChain4j“ sistema automatiškai tvarko:
  - Prireikus naudotojų užklausų konvertavimą į įrankių iškvietimus
  - Atitinkamų MCP įrankių iškvietimą pagal LLM sprendimą
  - Pokalbio eigos tarp LLM ir MCP serverio valdymą
- Metodas `bot.chat()` grąžina natūralios kalbos atsakymus, kuriuose gali būti MCP įrankių vykdymo rezultatų
- Taikant šį metodą užtikrinama sklandi naudotojo patirtis: naudotojams nereikia žinoti apie MCP realizaciją

Visą kliento kodą, įskaitant `Bot` sąsają, rasite
[Java sprendimo vadove](./solution/java/README.md).

#### Rust

Čia atliekama didžioji dalis darbo. Išsiųsime LLM pradinę naudotojo užklausą, tada apdorosime atsakymą ir patikrinsime, ar reikia iškviesti įrankius. Jei reikia, iškviesime tuos įrankius ir tęsime pokalbį su LLM, kol nebeliks įrankių iškvietimų ir gausime galutinį atsakymą.

Toliau pateiktas mokomasis fragmentas vykdo siūlomus įrankius be patvirtinimo.
Naudokite [Rust sprendimą](./solution/rust/README.md) kad peržiūrėtumėte ir patvirtintumėte
įrankio pavadinimą ir argumentus prieš vykdymą.

Kreipsimės į LLM kelis kartus, todėl apibrėžkime funkciją, kuri atliks šį iškvietimą. Įtraukite toliau pateiktą funkciją į savo `main.rs` failą:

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

Ši funkcija gauna LLM klientą, pranešimų sąrašą (su naudotojo užklausa), įrankius iš MCP serverio ir siunčia užklausą LLM, o tada grąžina atsakymą.

LLM atsakyme bus masyvas `choices`. Turėsime apdoroti rezultatą ir patikrinti, ar yra `tool_calls` . Taip sužinosime, kad LLM prašo iškviesti konkretų įrankį su nurodytais argumentais. Įtraukite toliau pateiktą kodą į savo `main.rs` failo pabaigą, kad apibrėžtumėte LLM atsakymą apdorojančią funkciją:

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

Jei yra `tool_calls` , išgaunama įrankio informacija, MCP serveriui pateikiama įrankio užklausa, o rezultatai pridedami prie pokalbio pranešimų. Tada pokalbis su LLM tęsiamas, o pranešimai atnaujinami asistento atsakymu ir įrankio iškvietimo rezultatais.

Norėdami išgauti LLM grąžinamą MCP iškvietimų įrankio informaciją, pridėsime pagalbinę funkciją, kuri ištrauks viską, ko reikia iškvietimui atlikti. Įtraukite toliau pateiktą kodą į savo `main.rs` failo pabaigą:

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

Paruošę visas dalis, galime apdoroti pradinę naudotojo užklausą ir iškviesti LLM. Atnaujinkite savo `main` funkciją, įtraukdami toliau pateiktą kodą:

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

Taip bus pateikta LLM užklausa apskaičiuoti dviejų skaičių sumą, o atsakymas bus apdorotas, kad įrankių iškvietimai būtų atliekami dinamiškai.

Puiku, pavyko!

## Užduotis

Paimkite pratimo kodą ir papildykite serverį dar keliais įrankiais. Tada, kaip ir pratime, sukurkite klientą su LLM ir išbandykite jį pateikdami įvairias užklausas, kad įsitikintumėte, jog visi serverio įrankiai iškviečiami dinamiškai. Taip sukurtas klientas užtikrina puikią galutinio naudotojo patirtį: naudotojai gali pateikti užklausas, užuot naudoję tikslias kliento komandas, ir jiems nereikia žinoti, kad iškviečiamas MCP serveris.

## Sprendimas

[Sprendimas](./solution/README.md)

## Svarbiausios išvados

- Pridėjus LLM prie kliento, naudotojams tampa lengviau sąveikauti su MCP serveriais.
- MCP serverio atsakymą reikia konvertuoti į LLM suprantamą formatą.

## Pasitikrinkite, ar supratote

Ar modelis tiesiogiai vykdo MCP įrankį? Ne. Klientas gauna
modelio pasirinktą įrankį ir iškviečia serverį. Kai kurie klientai grąžina rezultatą
modeliui, o TypeScript ir .NET pavyzdžiuose jis tiesiog išvedamas.

## Pavyzdžiai

- [Java skaičiuotuvas](../samples/java/calculator/README.md)
- [.NET skaičiuotuvas](../../../../03-GettingStarted/samples/csharp)
- [JavaScript skaičiuotuvas](../samples/javascript/README.md)
- [TypeScript skaičiuotuvas](../samples/typescript/README.md)
- [Python skaičiuotuvas](../../../../03-GettingStarted/samples/python)
- [Rust skaičiuotuvas](../../../../03-GettingStarted/samples/rust)

## Papildomi ištekliai

## Kas toliau

- Toliau: [Serverio naudojimas per „Visual Studio Code“](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->