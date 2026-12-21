# Kuunda mteja kwa kutumia LLM

Somo hili linahusu [Vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Kiwango:** Mwanzo. **Makadirio ya muda:** Dakika 45–90, bila kujumuisha usanidi
na utoaji wa huduma. **Sharti la awali:** [Kuunda mteja](../02-client/README.md).
Baadhi ya mifano huhitaji huduma ya nje ya modeli na vitambulisho vya kuingia.

**Mfululizo:** [Iliyotangulia: Kuunda mteja](../02-client/README.md) |
[Inayofuata: VS Code](../04-vscode/README.md).

> [!NOTE]
> Mifano ya mteja wa Java huunganisha kupitia Streamable HTTP kwenye
> `http://127.0.0.1:8080/mcp`. Seva ya kikokotoo ya Java hujadiliana kuhusu MCP
> `2026-07-28` kupitia ugunduzi wa kisasa bila kutumia utaratibu mbadala wa zamani.

Hadi sasa, umeunda seva na mteja unaoiita moja kwa moja. Katika somo hili,
utaongeza modeli kubwa ya lugha (LLM) kwenye mteja. Modeli inaweza
kutafsiri ombi la lugha ya kawaida na kupendekeza zana ya MCP; kisha mteja
hutuma mwito huo wa zana kwa seva. Kagua miito ya zana kabla ya kuruhusu
shughuli zenye athari za pembeni. Suluhisho za Python, TypeScript, .NET, Java na Rust
huomba idhini. Tumia zana zinazoaminika tu, zisizo na athari za uharibifu, kwa zoezi hili.
Vipande vya mafunzo vilivyo hapa chini havijumuishi ukaguzi huu wote wa idhini; tumia
suluhisho kamili zilizounganishwa badala ya kunakili kipande kisicho na ulinzi.
Maagizo, ufafanuzi wa zana na, katika baadhi ya mifano, matokeo ya zana hutumwa kwa
mtoa huduma wa modeli. Usitumie data nyeti, na kagua masharti na gharama zake.

## Muhtasari

Jifunze jinsi mteja anavyowasilisha zana za seva kwa modeli na kushughulikia
mwito wa zana uliopendekezwa.

## Malengo ya Kujifunza

Mwisho wa somo hili, utaweza:

- Kuunda mteja kwa kutumia LLM.
- Kuwasiliana kwa urahisi na seva ya MCP kwa kutumia LLM.
- Kuboresha matumizi ya mtumiaji wa mwisho upande wa mteja.

## Mbinu

Hivi ndivyo mteja atakavyowasiliana na seva:

1. Unganisha kwenye seva na uorodheshe zana zake pamoja na miundo ya ingizo.
1. Tuma ombi la mtumiaji na ufafanuzi wa zana kwa modeli.
1. Ikiwa modeli itapendekeza mwito wa zana, tuma mwito huo kwa seva.
1. Kagua matokeo yaliyorejeshwa na seva.

## Zoezi: Kuunda mteja kwa kutumia LLM

Katika zoezi hili, tutajifunza kuongeza LLM kwenye mteja wetu.
Chagua lugha moja na ufuate mwongozo wa suluhisho uliounganishwa kwa ajili ya vitegemezi,
amri, tabia inayotarajiwa na utatuzi wa matatizo. Vipande vinaonyesha
kila hatua; si vyote ni programu zinazoweza kuendeshwa zenyewe.

### Sanidi mtoa huduma wa modeli yako

Mifano ya TypeScript, .NET na Rust hutumia Microsoft Foundry. Mfano wa
[Python](./solution/python/README.md) hutumia mtoa huduma
anayeoana na OpenAI, na mfano wa Java ulio hapa chini hutumia MiniMax. Sanidi tu
mtoa huduma anayohitajika kwa lugha uliyochagua.

Kwa TypeScript, .NET au Rust, unda rasilimali ya Microsoft Foundry,
peleka modeli inayotumika kama vile `gpt-5.1`, kisha weka vigeu hivi vya mazingira:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

Tumia jina la utumaji kwenye miito ya API. Linaweza kutofautiana na jina la modeli
ya msingi. Kagua
[ratiba ya kusitishwa kwa modeli za Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
kabla ya kuchagua modeli.

GitHub Models ilisitishwa tarehe 30 Julai 2026.

### -1- Unganisha kwenye seva

Kwanza tuunde mteja wetu:

#### TypeScript

Tumia [suluhisho la TypeScript linaloweza kuendeshwa](solution/typescript/README.md) pamoja na Node.js 26.14.0. Linatumia `@modelcontextprotocol/client@2.4.0` na kubana ugunduzi wa kisasa:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

Tumia [mwongozo wa suluhisho la Python](./solution/python/README.md) ili kusakinisha
vitegemezi, kusanidi mtoa huduma na kuendesha mteja kamili.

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

Katika msimbo uliotangulia tumefanya yafuatayo:

- Tumeingiza maktaba zinazohitajika kwa MCP
- Tumeunda mteja

#### .NET

Tumia [mwongozo wa suluhisho la .NET](./solution/dotnet/README.md) ili kujenga
seva na mteja kabla ya kuendesha mfano.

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

Anzisha seva ya kikokotoo kama ilivyoelezwa katika
[mwongozo wa suluhisho la Java](./solution/java/README.md).

Kwanza, utahitaji kuongeza vitegemezi vya LangChain4j kwenye `pom.xml` faili yako. Ongeza vitegemezi hivi ili kuwezesha muunganisho wa MCP na API ya MiniMax inayoana na OpenAI:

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

Weka ufunguo wako wa API wa MiniMax na, kwa hiari, sehemu ya mwisho na modeli.
Modeli chaguomsingi ni `MiniMax-M3.1-Flash`; tumia `MiniMax-M3` kwa modeli nyingine
ya sasa. Thamani za zamani zilizo wazi au maalum `MINIMAX_MODEL_ID` hupitishwa
bila kubadilishwa; upatikanaji hutegemea sehemu yako ya mwisho. Ikiwa `OPENAI_BASE_URL`
haijawekwa, `MINIMAX_REGION` hutumia `global_en` na `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

Ili kuchagua sehemu ya mwisho kulingana na eneo badala yake, acha `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

Kisha unda darasa lako la mteja wa Java:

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

Katika msimbo uliotangulia tumefanya yafuatayo:

- **Tumeongeza vitegemezi vya LangChain4j**: Vinahitajika kwa muunganisho wa MCP na API ya MiniMax inayoana na OpenAI
- **Tumeingiza maktaba za LangChain4j**: Kwa muunganisho wa MCP na utendaji wa modeli ya mazungumzo ya OpenAI
- **Tumeunda `ChatModel`**: Imesanidiwa kutumia MiniMax pamoja na ufunguo wako wa API wa MiniMax, sehemu ya mwisho na kitambulisho cha modeli kinachotumika
- **Tumesanidi usafirishaji wa HTTP**: Ili kuunganisha kwenye seva ya MCP kwenye `http://127.0.0.1:8080/mcp` kwa kutumia Streamable HTTP.
- **Tumeunda mteja wa MCP**: Atakayoshughulikia mawasiliano na seva
- **Tumetumia usaidizi wa MCP uliojengewa ndani wa LangChain4j**: Unaorahisisha muunganisho kati ya LLM na seva za MCP

#### Rust

Iliyojumuishwa kwenye hazina ya msimbo [suluhisho la Rust](./solution/rust/README.md) huanzisha
[mfano wa Rust wa first-server](../01-first-server/solution/rust/README.md) kama mchakato
tanzu. Mradi wake tayari una vitegemezi hivi:

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> Hakuna maktaba rasmi ya Rust ya OpenAI, hata hivyo `async-openai` crate [ni maktaba inayodumishwa na jumuiya](https://docs.rs/async-openai/latest/async_openai/) ambayo hutumiwa kwa kawaida.

Fungua `src/main.rs` faili na ubadilishe yaliyomo kwa msimbo ufuatao:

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

Msimbo huu huweka programu ya Rust inayounganisha kwenye seva ya MCP na
utumaji wa modeli wa Microsoft Foundry kwa mwingiliano wa LLM.

> [!IMPORTANT]
> Weka `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`, na
> `AZURE_OPENAI_DEPLOYMENT` kabla ya kuendesha programu.

Vizuri, kwa hatua inayofuata, tuorodheshe uwezo wa seva.

### -2- Orodhesha uwezo wa seva

Sasa tutaunganisha kwenye seva na kuuliza kuhusu uwezo wake:

#### Typescript

Pata miundo kamili ya zana. Usitume tu `properties` zake kwa modeli:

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

Hivi ndivyo tulivyoongeza:

- Kuorodhesha rasilimali na zana na kuzichapisha. Kwa zana, pia tunaorodhesha `input_schema` (ya zana `inputSchema` katika itifaki ya MCP) ambayo tutatumia baadaye.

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

Katika msimbo uliotangulia tumefanya yafuatayo:

- Tumeorodhesha zana zinazopatikana kwenye Seva ya MCP
- Kwa kila zana, tumeorodhesha jina, maelezo na muundo wake. Tutatumia kipengele hicho muda mfupi ujao kuita zana.

#### Java

Kipande hiki cha mafunzo hakiombi idhini. Suluhisho la
[Java](./solution/java/README.md) hufunga mtoa huduma ili kuhitaji
idhini kabla ya kutekeleza zana iliyopendekezwa na modeli.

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

Katika msimbo uliotangulia tumefanya yafuatayo:

- Tumeunda `McpToolProvider` ambayo hugundua na kusajili kiotomatiki zana zote kutoka kwenye seva ya MCP
- Mtoa huduma wa zana hushughulikia ubadilishaji kati ya miundo ya zana za MCP na umbizo la zana za LangChain4j ndani yake
- Mbinu hii huondoa hitaji la kuorodhesha na kubadilisha zana mwenyewe

#### Rust

Kupata zana kutoka kwenye seva ya MCP hufanywa kwa kutumia `list_tools` mbinu. Katika chaguo lako la `main` kazi, baada ya kusanidi mteja wa MCP, ongeza msimbo ufuatao:

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -3- Badilisha uwezo wa seva kuwa zana za LLM

Hatua inayofuata baada ya kuorodhesha uwezo wa seva ni kuubadilisha kuwa umbizo linaloeleweka na LLM. Tukishafanya hivyo, tunaweza kutoa uwezo huu kama zana kwa LLM yetu.

#### TypeScript

Pitisha MCP nzima `inputSchema` kama `parameters`ya kazi ya modeli. Hifadhi `type`, `properties`, `required`na vizuizi vyovyote vilivyopachikwa bila kuvibadilisha:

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

1. Kwanza, tuunde kitendakazi kifuatacho cha kubadilisha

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

    Katika kitendakazi kilicho hapo juu `convert_to_llm_tools` tunachukua jibu la zana ya MCP na kulibadilisha kuwa umbizo linaloeleweka na LLM.

2. Kisha, tusasishe msimbo wa mteja wetu ili utumie kitendakazi hiki kama ifuatavyo:

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    Hapa, tunaongeza mwito wa `convert_to_llm_tool` ili kubadilisha jibu la zana ya MCP kuwa kitu tunachoweza kukipa LLM baadaye.

#### .NET

1. Tuongeze msimbo wa kubadilisha jibu la zana ya MCP kuwa kitu kinachoeleweka na LLM

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

Katika msimbo uliotangulia tumefanya yafuatayo:

- Tumeunda kitendakazi `ConvertFrom` kinachopokea jina, maelezo na muundo wa ingizo.
- Tumeunda OpenAI `ChatTool` kutoka kwenye muundo wa JSON wa zana ya MCP.

2. Tuone jinsi tunavyoweza kusasisha baadhi ya msimbo uliopo ili kutumia kitendakazi hiki hapo juu:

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

Katika msimbo uliotangulia, tumefanya yafuatayo:

- Sasisha kitendakazi ili kubadilisha jibu la zana ya MCP kuwa zana ya LLM. Tueleze msimbo tuliouongeza:

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

Pitisha `Tool.JsonSchema` kamili kwa `ConvertFrom`, ikijumuisha `type`, `properties`, na `required`. Kupitisha tu `properties` husababisha kupotea kwa vizuizi vya uthibitishaji. Kifaa cha ndani cha modeli hukagua muundo huu kamili.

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

Katika msimbo uliotangulia tumefanya yafuatayo:

- Tumefafanua `Bot` kiolesura rahisi cha mwingiliano wa lugha ya kawaida
- Tumetumia `AiServices` ya LangChain4j kuunganisha kiotomatiki LLM na mtoa huduma wa zana za MCP
- Mfumo hushughulikia ubadilishaji wa muundo wa zana na miito ya vitendakazi kiotomatiki chinichini
- Mbinu hii huondoa ubadilishaji wa zana wa mikono - LangChain4j hushughulikia ugumu wote wa kubadilisha zana za MCP kuwa umbizo linalooana na LLM

#### Rust

Ili kubadilisha jibu la zana ya MCP kuwa umbizo linaloeleweka na LLM, tutaongeza kitendakazi saidizi kinachopanga orodha ya zana. Ongeza msimbo ufuatao kwenye `main.rs` faili yako chini ya kitendakazi cha `main` . Hiki kitaitwa wakati wa kutuma maombi kwa LLM:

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

Vizuri, sasa tumeweka msingi wa kushughulikia maombi ya mtumiaji, kwa hiyo tushughulikie hilo hatua inayofuata.

### -4- Shughulikia ombi la kidokezo cha mtumiaji

Katika sehemu hii ya msimbo, tutashughulikia maombi ya watumiaji.

#### TypeScript

Suluhisho la [TypeScript](./solution/typescript/README.md) huthibitisha na kuomba
idhini ya hoja zinazotolewa na modeli. Kipande kifuatacho cha mafunzo
huita zana kiotomatiki; usikitumie na zana zenye athari za pembeni. Endesha
`npm test` kwa kifaa cha ndani cha modeli; miito ya moja kwa moja ya Azure OpenAI inahitaji
vitambulisho vya kuingia na haijashughulikiwa na jaribio hilo.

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

1. Tuongeze baadhi ya maagizo ya uingizaji yanayohitajika ili kuita LLM

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. Kisha, tuongeze kitendakazi kitakachoiita LLM. Kipande hiki cha mafunzo
    hutekeleza miito kiotomatiki;
    [suluhisho la Python](./solution/python/README.md) badala yake huhitaji idhini.
    Mfano huu hutumia modeli
    inayotumika ya `gpt-5.1` . Kagua
    [ratiba ya kusitishwa kwa modeli za Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    unapochagua modeli ya programu yako.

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

    Katika msimbo uliotangulia tumefanya yafuatayo:

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. Hatua ya mwisho, tusasishe msimbo wetu mkuu:

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    Hapo, hiyo ndiyo ilikuwa hatua ya mwisho; katika msimbo ulio hapo juu tunafanya yafuatayo:

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

Vipande vifuatavyo vya mafunzo hutekeleza zana zilizopendekezwa bila idhini.
Tumia [suluhisho la .NET](./solution/dotnet/README.md) kukagua na kuidhinisha
jina la zana na hoja kabla ya utekelezaji.

1. Hebu tuonyeshe msimbo wa kutuma ombi la kidokezo kwa LLM:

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

    Katika msimbo uliotangulia tumefanya yafuatayo:

    - Fetched tools from the MCP server, `var tools = await GetMcpTools()`.
    - Defined a user prompt `userMessage`.
    - Constructor an options object specifying model and tools.
    - Made a request towards the LLM.

2. Hatua moja ya mwisho, hebu tuone kama LLM inadhani tunapaswa kuita chaguo za kukokotoa:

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

    Katika msimbo uliotangulia tumefanya yafuatayo:

    - Looped through a list of function calls.
    - For each tool call, parse out name and arguments and call the tool on the MCP server using the MCP client. Finally we print the results.

Huu hapa msimbo kamili:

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

Katika msimbo uliotangulia tumefanya yafuatayo:

- Tumetumia vidokezo rahisi vya lugha ya kawaida kuwasiliana na zana za seva ya MCP
- Mfumo wa LangChain4j hushughulikia kiotomatiki:
  - Kubadilisha vidokezo vya mtumiaji kuwa miito ya zana inapohitajika
  - Kuita zana zinazofaa za MCP kulingana na uamuzi wa LLM
  - Kudhibiti mtiririko wa mazungumzo kati ya LLM na seva ya MCP
- Mbinu ya `bot.chat()` hurejesha majibu katika lugha ya kawaida ambayo yanaweza kujumuisha matokeo kutoka kwa utekelezaji wa zana za MCP
- Mbinu hii hutoa uzoefu rahisi kwa mtumiaji, ambapo watumiaji hawahitaji kujua kuhusu utekelezaji wa MCP ulio nyuma yake

Kwa mteja kamili, ikijumuisha kiolesura cha `Bot` tazama mwongozo wa
[suluhisho la Java](./solution/java/README.md).

#### Rust

Hapa ndipo sehemu kubwa ya kazi hufanyika. Tutaita LLM kwa kidokezo cha awali cha mtumiaji, kisha tutachakata jibu ili kuona kama zana zozote zinahitaji kuitwa. Ikiwa zipo, tutaziita zana hizo na kuendelea na mazungumzo na LLM hadi kusiwe na miito mingine ya zana inayohitajika na tupate jibu la mwisho.

Kipande kifuatacho cha mafunzo hutekeleza zana zilizopendekezwa bila idhini.
Tumia [suluhisho la Rust](./solution/rust/README.md) kukagua na kuidhinisha
jina la zana na hoja kabla ya utekelezaji.

Tutakuwa tukipiga simu kwa LLM mara kadhaa, kwa hivyo hebu tufafanue chaguo la kukokotoa litakaloshughulikia simu ya LLM. Ongeza chaguo la kukokotoa lifuatalo kwenye faili yako ya `main.rs` :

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

Chaguo hili la kukokotoa huchukua mteja wa LLM, orodha ya jumbe (zinazojumuisha kidokezo cha mtumiaji), pamoja na zana kutoka kwa seva ya MCP, na kutuma ombi kwa LLM, kisha kurejesha jibu.

Jibu kutoka kwa LLM litakuwa na safu ya `choices`. Tutahitaji kuchakata matokeo ili kuona kama zipo `tool_calls` . Hii hutufahamisha kuwa LLM inaomba zana mahususi iitwe kwa kutumia hoja fulani. Ongeza msimbo ufuatao mwishoni mwa faili yako ya `main.rs` ili kufafanua chaguo la kukokotoa litakaloshughulikia jibu la LLM:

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

Ikiwa zipo `tool_calls` , msimbo hutoa taarifa za zana, huiita seva ya MCP kwa ombi la zana, na kuongeza matokeo kwenye jumbe za mazungumzo. Kisha huendelea na mazungumzo na LLM, na jumbe husasishwa kwa jibu la msaidizi na matokeo ya miito ya zana.

Ili kutoa taarifa za miito ya zana ambazo LLM hurejesha kwa miito ya MCP, tutaongeza chaguo jingine saidizi la kukokotoa litakalotoa kila kitu kinachohitajika ili kufanya mwito huo. Ongeza msimbo ufuatao mwishoni mwa faili yako ya `main.rs` :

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

Kwa kuwa kila kitu kiko tayari, sasa tunaweza kushughulikia kidokezo cha awali cha mtumiaji na kuiita LLM. Sasisha chaguo lako la kukokotoa la `main` ili lijumuishe msimbo ufuatao:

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

Hii itatuma swali kwa LLM kwa kutumia kidokezo cha awali cha mtumiaji kinachoomba jumla ya nambari mbili, kisha itachakata jibu ili kushughulikia miito ya zana kwa njia inayobadilika.

Vizuri, umefanikiwa!

## Zoezi

Chukua msimbo kutoka kwenye zoezi na uongeze zana nyingine kwenye seva. Kisha tengeneza mteja mwenye LLM, kama kwenye zoezi, na ujaribu vidokezo tofauti ili kuhakikisha zana zote za seva yako zinaitwa kiotomatiki. Kujenga mteja kwa njia hii kunampa mtumiaji wa mwisho uzoefu mzuri, kwa kuwa anaweza kutumia vidokezo badala ya amri mahususi za mteja, bila kujua kuwa seva ya MCP inaitwa.

## Suluhisho

[Suluhisho](./solution/README.md)

## Mambo Muhimu ya Kukumbuka

- Kuongeza LLM kwenye mteja wako huwapa watumiaji njia bora ya kuwasiliana na seva za MCP.
- Unahitaji kubadilisha jibu la seva ya MCP kuwa kitu ambacho LLM inaweza kuelewa.

## Jipime uelewa wako

Je, modeli hutekeleza zana ya MCP moja kwa moja? Hapana. Mteja hupokea
chaguo la zana la modeli na kuiita seva. Baadhi ya wateja hurudisha matokeo kwa
modeli; mifano ya TypeScript na .NET huyachapisha badala yake.

## Mifano

- [Kikokotoo cha Java](../samples/java/calculator/README.md)
- [Kikokotoo cha .NET](../../../../03-GettingStarted/samples/csharp)
- [Kikokotoo cha JavaScript](../samples/javascript/README.md)
- [Kikokotoo cha TypeScript](../samples/typescript/README.md)
- [Kikokotoo cha Python](../../../../03-GettingStarted/samples/python)
- [Kikokotoo cha Rust](../../../../03-GettingStarted/samples/rust)

## Nyenzo Zaidi

## Nini Kinachofuata

- Kinachofuata: [Kutumia seva kupitia Visual Studio Code](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->