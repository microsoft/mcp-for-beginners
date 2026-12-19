# LLM-kliens létrehozása

Ez a lecke a következőre épül: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Szint:** Kezdő. **Becsült idő:** 45–90 perc, a beállítás nélkül
és a szolgáltatás üzembe helyezése. **Előfeltétel:** [Kliens létrehozása](../02-client/README.md).
Egyes példákhoz külső modellszolgáltatásra és hitelesítő adatokra van szükség.

**Tanulási útvonal:** [Előző: Kliens létrehozása](../02-client/README.md) |
[Következő: VS Code](../04-vscode/README.md).

> [!NOTE]
> A Java-példák Streamable HTTP-n keresztül csatlakoznak a következőhöz:
> `http://127.0.0.1:8080/mcp`. A Java-számológépszerver az MCP-t
> `2026-07-28` modern felderítéssel egyezteti, örökölt tartalékmegoldás nélkül.

Eddig létrehoztál egy szervert és egy klienst, amely közvetlenül hívja azt. Ebben a
leckében egy nagy nyelvi modellt (LLM-et) adsz a klienshez. A modell képes
értelmezni egy természetes nyelvű kérést, és javaslatot tenni egy MCP-eszköz használatára; a kliens
ezután elküldi az eszközhívást a szervernek. Mielőtt engedélyeznéd a mellékhatásokkal járó
műveleteket, ellenőrizd az eszközhívásokat. A Python-, TypeScript-, .NET-, Java- és Rust-megoldások
jóváhagyást kérnek. A gyakorlathoz csak megbízható, nem romboló eszközöket használj.
Az alábbi oktatási kódrészletek nem mindegyike tartalmazza ezeket a jóváhagyási ellenőrzéseket; használd a
hivatkozott, teljes megoldásokat, ne másolj védelem nélküli kódrészletet.
Az utasításokat, az eszközdefiníciókat és egyes példákban az eszközök eredményeit is elküldjük a
modellszolgáltatónak. Ne használj bizalmas adatokat, és ellenőrizd a szolgáltató feltételeit és díjait.

## Áttekintés

Ismerd meg, hogyan kínálja fel a kliens a szerver eszközeit egy modellnek, és hogyan kezel egy javasolt
eszközhívást.

## Tanulási célok

A lecke végére képes leszel:

- LLM-et használó klienst létrehozni.
- Zökkenőmentesen kapcsolatba lépni egy MCP-szerverrel LLM használatával.
- Jobb felhasználói élményt nyújtani a kliens oldalán.

## Megközelítés

A kliens a következőképpen fog kommunikálni a szerverrel:

1. Csatlakozz a szerverhez, és kérd le az eszközeit és azok bemeneti sémáit.
1. Küldd el a felhasználói kérést és az eszközdefiníciókat a modellnek.
1. Ha a modell eszközhívást javasol, küldd el a hívást a szervernek.
1. Vizsgáld meg a szervertől kapott eredményt.

## Gyakorlat: LLM-kliens létrehozása

Ebben a gyakorlatban megtanuljuk, hogyan adjunk LLM-et a kliensünkhöz.
Válassz egy nyelvet, és kövesd a hozzá tartozó megoldási útmutatót a függőségek,
parancsok, elvárt működés és hibaelhárítás megismeréséhez. A kódrészletek az egyes
lépéseket szemléltetik; nem mindegyik önállóan futtatható program.

### A modellszolgáltató beállítása

A TypeScript-, .NET- és Rust-példák a Microsoft Foundryt használják. A
[Python-példa](./solution/python/README.md) OpenAI-kompatibilis
szolgáltatót használ, az alábbi Java-példa pedig a MiniMaxot. Csak a választott nyelvhez
szükséges szolgáltatót konfiguráld.

TypeScript, .NET vagy Rust esetén hozz létre Microsoft Foundry-erőforrást,
helyezz üzembe egy aktív modellt, például a `gpt-5.1`modellt, majd állítsd be ezeket a környezeti változókat:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

Az API-hívásokban az üzembe helyezés nevét használd. Ez eltérhet a mögöttes modell
nevétől. Tekintsd át a
[Microsoft Foundry modelljeinek kivezetési ütemtervét](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
a modell kiválasztása előtt.

A GitHub Models szolgáltatást 2026. július 30-án kivezették.

### -1- Csatlakozás a szerverhez

Először hozzuk létre a kliensünket:

#### TypeScript

Használd a [futtatható TypeScript-megoldást](solution/typescript/README.md) Node.js 26.14.0-val. Ez a megoldás a következőt használja: `@modelcontextprotocol/client@2.4.0` és modern felderítést rögzít:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

Kövesd a [Python-megoldás útmutatóját](./solution/python/README.md) a következők telepítéséhez:
függőségek, a szolgáltató konfigurálása és a teljes kliens futtatása.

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

Az előző kódban a következőket végeztük el:

- Importáltuk az MCP-hez szükséges könyvtárakat
- Létrehoztunk egy klienst

#### .NET

Használd a [.NET-megoldás útmutatóját](./solution/dotnet/README.md) a következők összeállításához:
szerver és kliens, majd futtasd a példát.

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

Indítsd el a számológépszervert a
[Java-megoldás útmutatójában leírtak szerint](./solution/java/README.md).

Először add hozzá a LangChain4j-függőségeket a `pom.xml` fájlhoz. Add hozzá ezeket a függőségeket az MCP-integráció és az OpenAI-kompatibilis MiniMax API engedélyezéséhez:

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

Állítsd be a MiniMax API-kulcsodat, valamint igény szerint a végpontot és a modellt.
Az alapértelmezett modell a következő: `MiniMax-M3.1-Flash`; a másik `MiniMax-M3` aktuális modellhez használd a
beállítást. A kifejezetten megadott örökölt vagy egyéni `MINIMAX_MODEL_ID` értékek változtatás nélkül kerülnek továbbításra; elérhetőségük a végponttól függ. Ha a
nincs beállítva, akkor a `OPENAI_BASE_URL`
támogatja a következőt: `MINIMAX_REGION` és a `global_en` lehetőséget. `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

Ha ehelyett régió alapján szeretnéd kiválasztani a végpontot, hagyd ki a következőt: `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

Ezután hozd létre a Java-kliensosztályt:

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

Az előző kódban a következőket végeztük el:

- **Hozzáadtuk a LangChain4j-függőségeket**: Ezek szükségesek az MCP-integrációhoz és az OpenAI-kompatibilis MiniMax API-hoz
- **Importáltuk a LangChain4j-könyvtárakat**: Az MCP-integrációhoz és az OpenAI chatmodell-funkcióihoz
- **Létrehoztunk egy `ChatModel`**: MiniMax használatára konfigurálva a MiniMax API-kulcsoddal, végpontoddal és támogatott modellazonosítóddal
- **Beállítottuk a HTTP-átvitelt**: Csatlakozz az MCP-szerverhez a következő címen: `http://127.0.0.1:8080/mcp` Streamable HTTP használatával.
- **Létrehoztunk egy MCP-klienst**: Ez kezeli a szerverrel folytatott kommunikációt
- **A LangChain4j beépített MCP-támogatását használtuk**: Ez leegyszerűsíti az LLM-ek és az MCP-szerverek integrációját

#### Rust

A verziókezelőben megtalálható [Rust-megoldás](./solution/rust/README.md) elindítja a
[first-server Rust-példát](../01-first-server/solution/rust/README.md) gyermekfolyamatként. A projekt már tartalmazza a következő függőségeket:
A projekt függőségei már tartalmazzák a következőket:

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> Nincs hivatalos Rust-könyvtár az OpenAI-hoz, azonban a `async-openai` crate [közösség által karbantartott könyvtár](https://docs.rs/async-openai/latest/async_openai/) széles körben használt.

Nyisd meg a `src/main.rs` fájlt, és cseréld le a tartalmát a következő kódra:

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

Ez a kód egy olyan Rust-alkalmazást állít be, amely csatlakozik egy MCP-szerverhez és egy
Microsoft Foundry-modelltelepítéshez az LLM-es interakciókhoz.

> [!IMPORTANT]
> Állítsd be a következőt: `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`, valamint
> `AZURE_OPENAI_DEPLOYMENT` az alkalmazás futtatása előtt.

Remek, a következő lépésben listázzuk a szerver képességeit.

### -2- A szerver képességeinek listázása

Most csatlakozunk a szerverhez, és lekérjük a képességeit:

#### TypeScript

Kérd le a teljes eszközsémákat. Ne csak a következőt küldd el `properties` a modellnek:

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

Ezt adtuk hozzá:

- Listáztuk és kiírtuk az erőforrásokat és az eszközöket. Az eszközöknél a következőt is listázzuk: `input_schema` (az eszköz `inputSchema` MCP-protokoll szerinti) értékét, amelyet később használunk.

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

Az előző kódban a következőket végeztük el:

- Listáztuk az MCP-szerveren elérhető eszközöket
- Minden eszköznél felsoroltuk a nevet, a leírást és a sémáját. Ez utóbbit hamarosan az eszközök meghívásához fogjuk használni.

#### Java

Ez az oktatási kódrészlet nem kér jóváhagyást. A
[Java-megoldás](./solution/java/README.md) úgy csomagolja be a szolgáltatót, hogy
jóváhagyás szükséges legyen a modell által javasolt eszköz végrehajtása előtt.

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

Az előző kódban a következőket végeztük el:

- Létrehoztunk egy `McpToolProvider` amely automatikusan felderíti és regisztrálja az MCP-szerver összes eszközét
- Az eszközszolgáltató belsőleg kezeli az MCP-eszközsémák és a LangChain4j eszközformátuma közötti átalakítást
- Ez a megközelítés szükségtelenné teszi az eszközök kézi listázását és átalakítását

#### Rust

Az MCP-szerver eszközeinek lekérése a következő `list_tools` metódussal történik. A `main` függvényben, az MCP-kliens beállítása után add hozzá a következő kódot:

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -3- A szerverképességek átalakítása LLM-eszközökké

A szerver képességeinek listázása után következő lépésként alakítsuk át őket az LLM által értelmezhető formátumba. Ezután eszközként adhatjuk át ezeket a képességeket az LLM-nek.

#### TypeScript

Add át a teljes MCP `inputSchema` értéket a modell függvényének `parameters`paramétereként. Őrizd meg a `type`, `properties`, `required`beállításokat és a beágyazott korlátozásokat is:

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

1. Először hozzuk létre a következő átalakító függvényt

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

    A fenti függvényben `convert_to_llm_tools` egy MCP-eszköz válaszát olyan formátumra alakítjuk, amelyet az LLM értelmezni tud.

2. Ezután frissítsük a klienskódot, hogy használja ezt a függvényt, például így:

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    Itt egy hívást adunk hozzá a `convert_to_llm_tool` függvényhez, amely az MCP-eszköz válaszát olyan formátumra alakítja, amelyet később átadhatunk az LLM-nek.

#### .NET

1. Adjunk hozzá kódot, amely az MCP-eszköz válaszát az LLM által értelmezhető formátumra alakítja

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

Az előző kódban a következőket végeztük el:

- Létrehoztunk egy függvényt, `ConvertFrom` amely nevet, leírást és bemeneti sémát fogad.
- Létrehoztunk egy OpenAI `ChatTool` objektumot az MCP-eszköz JSON-sémájából.

2. Nézzük meg, hogyan frissíthetjük a meglévő kódot a fenti függvény használatához:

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

Az előző kódban a következőket végeztük el:

- Frissítettük a függvényt, hogy az MCP-eszköz válaszát LLM-eszközzé alakítsa. Emeljük ki a hozzáadott kódot:

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

Adjuk át a teljes `Tool.JsonSchema` értéket a `ConvertFrom`számára, beleértve a `type`, `properties`és a `required`mezőt. Ha csak a `properties` értéket adjuk át, elvesznek az érvényesítési korlátozások. A helyi modellteszt a teljes sémát ellenőrzi.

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

Az előző kódban a következőket végeztük el:

- Meghatároztunk egy egyszerű `Bot` interfészt a természetes nyelvű interakciókhoz
- A LangChain4j `AiServices` funkcióját használtuk arra, hogy automatikusan összekapcsoljuk az LLM-et az MCP-eszközszolgáltatóval
- A keretrendszer automatikusan, a háttérben kezeli az eszközsémák átalakítását és a függvényhívást
- Ez a megközelítés szükségtelenné teszi a kézi eszközátalakítást – a LangChain4j kezeli az MCP-eszközök LLM-kompatibilis formátumra alakításának minden összetettségét

#### Rust

Ha az MCP-eszköz válaszát az LLM által értelmezhető formátumra szeretnénk alakítani, hozzáadunk egy segédfüggvényt, amely formázza az eszközök listáját. Add hozzá a következő kódot a `main.rs` fájlhoz, a `main` függvény alá. Ezt az LLM-nek küldött kérések összeállításakor hívjuk majd meg:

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

Remek, most már be tudjuk állítani a felhasználói kérések kezelését; nézzük meg ezt a következő lépésben.

### -4- Felhasználói promptkérés kezelése

A kód ezen részében a felhasználói kéréseket kezeljük.

#### TypeScript

A [TypeScript-megoldás](./solution/typescript/README.md) érvényesíti az argumentumokat, és jóváhagyást kér
a modell által megadott argumentumokhoz. Az alábbi oktatási kódrészlet
automatikusan hívja meg az eszközöket; ne használd mellékhatásokkal járó eszközökkel. Futtasd a következőt:
`npm test` helyi modellteszt-fixture-hez; az éles Azure OpenAI-hívásokhoz
hitelesítő adatok szükségesek, és ez a teszt nem fedi le őket.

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

1. Adjunk hozzá néhány importálást az LLM meghívásához

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. Ezután adjuk hozzá az LLM-et meghívó függvényt. Ez az oktatási kódrészlet
    automatikusan végrehajtja a hívásokat; a
    [Python-megoldás](./solution/python/README.md) ehelyett jóváhagyást kér.
    Ez a példa a következő
    aktív `gpt-5.1` modellt használja. Tekintsd át a
    [Microsoft Foundry modelljeinek kivezetési ütemtervét](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    amikor modellt választasz az alkalmazásodhoz.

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

    Az előző kódban a következőket végeztük el:

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. Utolsó lépésként frissítsük a fő kódunkat:

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    Ezzel meg is tettük az utolsó lépést. A fenti kódban:

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

Az alábbi oktatási részletek jóváhagyás nélkül hajtják végre a javasolt eszközöket.
A [.NET-megoldás](./solution/dotnet/README.md) segítségével tekintsd át és hagyd jóvá
az eszköz nevét és argumentumait a végrehajtás előtt.

1. Nézzünk egy kis kódot egy LLM-prompt elküldéséhez:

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

    Az előző kódban:

    - Fetched tools from the MCP server, `var tools = await GetMcpTools()`.
    - Defined a user prompt `userMessage`.
    - Constructor an options object specifying model and tools.
    - Made a request towards the LLM.

2. Utolsó lépésként nézzük meg, hogy az LLM szerint meg kell-e hívnunk egy függvényt:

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

    Az előző kódban:

    - Looped through a list of function calls.
    - For each tool call, parse out name and arguments and call the tool on the MCP server using the MCP client. Finally we print the results.

Íme a teljes kód:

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

Az előző kódban:

- Egyszerű, természetes nyelvű promptokat használtunk az MCP-szerver eszközeivel való interakcióhoz
- A LangChain4j keretrendszer automatikusan kezeli a következőket:
  - A felhasználói promptok eszközhívásokká alakítása, amikor szükséges
  - A megfelelő MCP-eszközök meghívása az LLM döntése alapján
  - Az LLM és az MCP-szerver közötti beszélgetés menetének kezelése
- A `bot.chat()` metódus természetes nyelvű válaszokat ad vissza, amelyek tartalmazhatják az MCP-eszközök végrehajtásának eredményeit
- Ez a megközelítés zökkenőmentes felhasználói élményt nyújt: a felhasználóknak nem kell ismerniük az alapul szolgáló MCP-megvalósítást

A teljes kliensért, beleértve a `Bot` interfészt is, lásd a
[Java-megoldás útmutatóját](./solution/java/README.md).

#### Rust

Itt történik a munka nagy része. Meghívjuk az LLM-et a kezdeti felhasználói prompttal, majd feldolgozzuk a választ, hogy kiderüljön, szükséges-e eszközöket meghívni. Ha igen, meghívjuk ezeket az eszközöket, és folytatjuk a beszélgetést az LLM-mel, amíg nincs szükség további eszközhívásokra, és meg nem kapjuk a végső választ.

Az alábbi oktatási részlet jóváhagyás nélkül hajtja végre a javasolt eszközöket.
A [Rust-megoldás](./solution/rust/README.md) segítségével tekintsd át és hagyd jóvá
az eszköz nevét és argumentumait a végrehajtás előtt.

Több hívást is indítunk az LLM felé, ezért definiáljunk egy függvényt, amely kezeli az LLM-hívást. Add hozzá a következő függvényt a `main.rs` fájlodhoz:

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

Ez a függvény megkapja az LLM-klienst, az üzenetek listáját (beleértve a felhasználói promptot is), az MCP-szerver eszközeit, majd kérést küld az LLM-nek, és visszaadja a választ.

Az LLM válasza egy `choices`tömböt tartalmaz. Fel kell dolgoznunk az eredményt, hogy kiderüljön, vannak-e benne `tool_calls` elemek. Ezekből megtudhatjuk, hogy az LLM egy adott eszköz argumentumokkal történő meghívását kéri. Add hozzá a következő kódot a `main.rs` fájlod végéhez, hogy definiálj egy függvényt az LLM válaszának kezelésére:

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

Ha vannak `tool_calls` elemek, kinyeri az eszközzel kapcsolatos információkat, elküldi az eszközkérést az MCP-szervernek, majd hozzáadja az eredményeket a beszélgetés üzeneteihez. Ezután folytatja a beszélgetést az LLM-mel, és frissíti az üzeneteket az asszisztens válaszával és az eszközhívás eredményeivel.

Az LLM által az MCP-hívásokhoz visszaadott eszközhívási információk kinyeréséhez hozzáadunk egy másik segédfüggvényt, amely kinyeri a híváshoz szükséges összes adatot. Add hozzá a következő kódot a `main.rs` fájlod végéhez:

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

Ha már minden elem a helyén van, kezelhetjük a kezdeti felhasználói promptot, és meghívhatjuk az LLM-et. Frissítsd a `main` függvényt a következő kóddal:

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

Ez lekérdezi az LLM-et a kezdeti felhasználói prompttal, amely két szám összegét kéri, majd feldolgozza a választ, hogy dinamikusan kezelje az eszközhívásokat.

Nagyszerű, sikerült!!

## Feladat

Vedd az oktatófeladat kódját, és bővítsd a szervert további eszközökkel. Ezután hozz létre egy klienst egy LLM-mel, ahogy az oktatófeladatban, és próbáld ki különböző promptokkal, hogy megbizonyosodj róla, hogy a szerver összes eszközét dinamikusan meghívja. Így a kliens végfelhasználói nagyszerű élményben részesülnek: pontos kliensparancsok helyett promptokat használhatnak, anélkül hogy tudnának az MCP-szerver meghívásáról.

## Megoldás

[Megoldás](./solution/README.md)

## Legfontosabb tanulságok

- Ha LLM-et adsz a kliensedhez, a felhasználók jobb módon léphetnek kapcsolatba az MCP-szerverekkel.
- Az MCP-szerver válaszát az LLM számára érthető formátumra kell alakítanod.

## Ellenőrizd, mennyire értetted meg

A modell közvetlenül hajtja végre az MCP-eszközt? Nem. A kliens megkapja a
modell eszközválasztását, és meghívja a szervert. Egyes kliensek visszaadják az eredményt a
modellnek; a TypeScript- és .NET-példák ehelyett kiírják.

## Példák

- [Java-számológép](../samples/java/calculator/README.md)
- [.NET-számológép](../../../../03-GettingStarted/samples/csharp)
- [JavaScript-számológép](../samples/javascript/README.md)
- [TypeScript-számológép](../samples/typescript/README.md)
- [Python-számológép](../../../../03-GettingStarted/samples/python)
- [Rust-számológép](../../../../03-GettingStarted/samples/rust)

## További források

## Mi következik?

- Következő: [Szerver használata a Visual Studio Code-dal](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->