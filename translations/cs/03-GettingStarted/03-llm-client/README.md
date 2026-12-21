# Vytvoření klienta s LLM

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Začátečník. **Odhadovaná doba:** 45–90 minut bez započtení nastavení
a zřízení služeb. **Předpoklad:** [Vytvoření klienta](../02-client/README.md).
Některé příklady vyžadují externí modelovou službu a přihlašovací údaje.

**Postup:** [Předchozí: Vytvoření klienta](../02-client/README.md) |
[Další: VS Code](../04-vscode/README.md).

> [!NOTE]
> Příklady klienta v Javě se připojují pomocí Streamable HTTP na adrese
> `http://127.0.0.1:8080/mcp`. Kalkulačkový server v Javě vyjednává MCP
> `2026-07-28` pomocí moderního zjišťování bez záložního použití staršího mechanismu.

Dosud jste vytvořili server a klienta, který jej přímo volá. V této
lekci přidáte do klienta velký jazykový model (LLM) . Model dokáže
interpretovat požadavek v přirozeném jazyce a navrhnout nástroj MCP; klient
poté odešle volání tohoto nástroje serveru. Před povolením operací
s vedlejšími účinky volání nástrojů zkontrolujte. Řešení v jazycích Python, TypeScript, .NET, Java a Rust
žádají o schválení. Pro toto cvičení používejte pouze důvěryhodné, nedestruktivní nástroje.
Níže uvedené výukové ukázky tyto kontroly schválení neobsahují všechny; použijte
odkazovaná úplná řešení, místo abyste kopírovali nechráněnou ukázku.
Prompty, definice nástrojů a v některých příkladech i výsledky nástrojů se odesílají
poskytovateli modelu. Nepoužívejte citlivá data a ověřte si jeho podmínky a ceny.

## Přehled

Naučíte se, jak klient nabízí modelu nástroje serveru a zpracovává navržené
volání nástroje.

## Cíle výuky

Na konci této lekce budete umět:

- Vytvořit klienta s LLM.
- Plynule komunikovat se serverem MCP pomocí LLM.
- Zajistit lepší uživatelský zážitek na straně klienta.

## Postup

Klient bude se serverem komunikovat takto:

1. Připojí se k serveru a vypíše jeho nástroje a jejich vstupní schémata.
1. Odešle modelu požadavek uživatele a definice nástrojů.
1. Pokud model navrhne volání nástroje, odešle toto volání serveru.
1. Prozkoumá výsledek vrácený serverem.

## Cvičení: Vytvoření klienta s LLM

V tomto cvičení se naučíme přidat do klienta LLM.
Vyberte si jeden jazyk a postupujte podle odkazovaného průvodce řešením, který popisuje závislosti,
příkazy, očekávané chování a řešení problémů. Ukázky ilustrují
jednotlivé kroky; ne všechny jsou samostatnými programy.

### Nastavení poskytovatele modelu

Příklady v TypeScriptu, .NET a Rustu používají Microsoft Foundry.
[Příklad v Pythonu](./solution/python/README.md) používá poskytovatele kompatibilního s OpenAI
a níže uvedený příklad v Javě používá MiniMax. Nastavte pouze
poskytovatele potřebného pro vámi zvolený jazyk.

Pro TypeScript, .NET nebo Rust vytvořte prostředek Microsoft Foundry,
nasaďte aktivní model, například `gpt-5.1`, a nastavte tyto proměnné prostředí:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

Ve voláních API použijte název nasazení. Ten se může lišit od názvu
samotného modelu. Před výběrem modelu si prostudujte
[harmonogram vyřazování modelů Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
.

GitHub Models byl vyřazen 30. července 2026.

### -1- Připojení k serveru

Nejprve vytvořme klienta:

#### TypeScript

Použijte [spustitelné řešení v TypeScriptu](solution/typescript/README.md) s Node.js 26.14.0. Používá `@modelcontextprotocol/client@2.4.0` a má pevně nastavené moderní zjišťování:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

Použijte [průvodce řešením v Pythonu](./solution/python/README.md) k instalaci
závislostí, nastavení poskytovatele a spuštění úplného klienta.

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

V předchozím kódu jsme:

- Importovali potřebné knihovny pro MCP
- Vytvořili klienta

#### .NET

Podle [průvodce řešením v .NET](./solution/dotnet/README.md) sestavte
server a klienta před spuštěním příkladu.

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

Spusťte kalkulačkový server podle pokynů v
[průvodci řešením v Javě](./solution/java/README.md).

Nejprve je třeba přidat závislosti LangChain4j do souboru `pom.xml` . Přidejte tyto závislosti, abyste umožnili integraci MCP a použití API MiniMax kompatibilního s OpenAI:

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

Nastavte svůj API klíč MiniMax a volitelně také koncový bod a model.
Výchozím modelem je `MiniMax-M3.1-Flash`; pro druhý `MiniMax-M3` aktuální model použijte
. Explicitně zadané starší nebo vlastní hodnoty `MINIMAX_MODEL_ID` se předávají
beze změny; dostupnost závisí na vašem koncovém bodu. Pokud `OPENAI_BASE_URL`
není nastaveno, `MINIMAX_REGION` podporuje `global_en` a `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

Chcete-li místo toho vybrat koncový bod podle regionu, vynechte `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

Poté vytvořte třídu klienta v Javě:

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

V předchozím kódu jsme:

- **Přidali závislosti LangChain4j**: Jsou potřebné pro integraci MCP a API MiniMax kompatibilní s OpenAI
- **Importovali knihovny LangChain4j**: Pro integraci MCP a funkce chatovacího modelu OpenAI
- **Vytvořili `ChatModel`**: Nakonfigurováno pro použití MiniMax s vaším API klíčem MiniMax, koncovým bodem a podporovaným ID modelu
- **Nastavili přenos přes HTTP**: Připojení k serveru MCP na adrese `http://127.0.0.1:8080/mcp` pomocí Streamable HTTP.
- **Vytvořili klienta MCP**: Který bude zajišťovat komunikaci se serverem
- **Použili vestavěnou podporu MCP v LangChain4j**: Která zjednodušuje integraci mezi LLM a servery MCP

#### Rust

Řešení [v Rustu uložené v repozitáři](./solution/rust/README.md) spouští
[ukázku first-server v Rustu](../01-first-server/solution/rust/README.md) jako
podřízený proces. Jeho projekt již obsahuje tyto závislosti:

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> Pro OpenAI neexistuje oficiální knihovna v Rustu, ale balíček `async-openai` je [komunitou udržovaná knihovna](https://docs.rs/async-openai/latest/async_openai/) , která se běžně používá.

Otevřete soubor `src/main.rs` a nahraďte jeho obsah následujícím kódem:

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

Tento kód nastavuje aplikaci v Rustu, která se připojuje k serveru MCP a
nasazení modelu Microsoft Foundry pro interakci s LLM.

> [!IMPORTANT]
> Před spuštěním aplikace nastavte `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`a
> `AZURE_OPENAI_DEPLOYMENT` .

Skvělé, v dalším kroku vypíšeme možnosti serveru.

### -2- Výpis možností serveru

Nyní se připojíme k serveru a požádáme o jeho možnosti:

#### TypeScript

Získejte úplná schémata nástrojů. Neposílejte modelu pouze jejich `properties` :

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

Přidali jsme následující:

- Vypsali jsme prostředky a nástroje. U nástrojů vypisujeme také `input_schema` (nástroje `inputSchema` v protokolu MCP) , které později použijeme.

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

V předchozím kódu jsme:

- Vypsali nástroje dostupné na serveru MCP
- U každého nástroje vypsali název, popis a schéma. Schéma za chvíli použijeme k volání nástrojů.

#### Java

Tato výuková ukázka nežádá o schválení.
[Řešení v Javě](./solution/java/README.md) obaluje poskytovatele tak, aby vyžadoval
schválení před spuštěním nástroje navrženého modelem.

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

V předchozím kódu jsme:

- Vytvořili `McpToolProvider` , který automaticky objeví a zaregistruje všechny nástroje ze serveru MCP
- Poskytovatel nástrojů interně zajišťuje převod mezi schématy nástrojů MCP a formátem nástrojů LangChain4j
- Tento přístup odstíní ruční výpis a převod nástrojů

#### Rust

Nástroje ze serveru MCP se získávají pomocí metody `list_tools` . Ve své funkci `main` přidejte po nastavení klienta MCP následující kód:

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -3- Převod možností serveru na nástroje pro LLM

Dalším krokem po vypsání možností serveru je jejich převod do formátu, kterému LLM rozumí. Poté můžeme tyto možnosti poskytnout našemu LLM jako nástroje.

#### TypeScript

Předejte úplné MCP `inputSchema` jako `parameters`funkce modelu. Zachovejte `type`, `properties`, `required`a všechna vnořená omezení beze změny:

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

1. Nejprve vytvořme následující převodní funkci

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

    Ve výše uvedené funkci `convert_to_llm_tools` přijmeme odpověď nástroje MCP a převedeme ji do formátu, kterému LLM rozumí.

2. Dále upravme kód klienta tak, aby tuto funkci využíval:

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    Zde přidáváme volání `convert_to_llm_tool` pro převod odpovědi nástroje MCP do podoby, kterou můžeme později předat LLM.

#### .NET

1. Přidejme kód, který převede odpověď nástroje MCP do podoby srozumitelné pro LLM

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

V předchozím kódu jsme:

- Vytvořili funkci `ConvertFrom` , která přijímá název, popis a vstupní schéma.
- Vytvořili OpenAI `ChatTool` ze schématu JSON nástroje MCP.

2. Podívejme se, jak můžeme upravit stávající kód tak, aby využíval výše uvedenou funkci:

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

V předchozím kódu jsme:

- Upravili funkci tak, aby převedla odpověď nástroje MCP na nástroj pro LLM. Zvýrazněme přidaný kód:

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

Předejte úplné `Tool.JsonSchema` do `ConvertFrom`, včetně `type`, `properties`a `required`. Při předání pouze `properties` se ztratí validační omezení. Lokální testovací model ověřuje toto úplné schéma.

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

V předchozím kódu jsme:

- Definovali jednoduché rozhraní `Bot` pro interakci v přirozeném jazyce
- Použili `AiServices` z LangChain4j k automatickému propojení LLM s poskytovatelem nástrojů MCP
- Framework na pozadí automaticky zajišťuje převod schémat nástrojů a volání funkcí
- Tento přístup odstraňuje nutnost ručního převodu nástrojů – LangChain4j zajišťuje veškerou složitost převodu nástrojů MCP do formátu kompatibilního s LLM

#### Rust

Pro převod odpovědi nástroje MCP do formátu, kterému LLM rozumí, přidáme pomocnou funkci, která formátuje seznam nástrojů. Přidejte následující kód do souboru `main.rs` pod funkci `main` . Bude se volat při vytváření požadavků na LLM:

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

Skvělé, zatím nemáme nastavené zpracování uživatelských požadavků, takže se mu budeme věnovat dále.

### -4- Zpracování požadavku uživatele

V této části kódu budeme zpracovávat požadavky uživatelů.

#### TypeScript

Řešení [v TypeScriptu](./solution/typescript/README.md) ověřuje argumenty dodané modelem a žádá
o jejich schválení. Následující výuková ukázka
volá nástroje automaticky; nepoužívejte ji s nástroji, které mají vedlejší účinky. Spusťte
`npm test` pro lokální testovací model; skutečná volání Azure OpenAI vyžadují
přihlašovací údaje a tento test je nepokrývá.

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

1. Přidejme několik importů potřebných k volání LLM

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. Dále přidejme funkci, která bude volat LLM. Tato výuková ukázka
    provádí volání automaticky;
    [řešení v Pythonu](./solution/python/README.md) místo toho vyžaduje schválení.
    Tento příklad používá
    aktivní `gpt-5.1` model. Při výběru modelu pro svou aplikaci si prostudujte
    [harmonogram vyřazování modelů Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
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

    V předchozím kódu jsme:

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. Finální krok, aktualizujme hlavní kód:

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    Tím je poslední krok hotový; v kódu výše:

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

Následující výukové fragmenty spouštějí navržené nástroje bez schválení.
Použijte [řešení pro .NET](./solution/dotnet/README.md) ke kontrole a schválení
názvu nástroje a argumentů před spuštěním.

1. Ukážeme si kód pro odeslání požadavku s výzvou pro LLM:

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

    V předchozím kódu jsme:

    - Fetched tools from the MCP server, `var tools = await GetMcpTools()`.
    - Defined a user prompt `userMessage`.
    - Constructor an options object specifying model and tools.
    - Made a request towards the LLM.

2. Ještě poslední krok: podívejme se, zda si LLM myslí, že bychom měli zavolat funkci:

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

    V předchozím kódu jsme:

    - Looped through a list of function calls.
    - For each tool call, parse out name and arguments and call the tool on the MCP server using the MCP client. Finally we print the results.

Zde je celý kód:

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

V předchozím kódu jsme:

- Použili jednoduché výzvy v přirozeném jazyce k interakci s nástroji serveru MCP
- Framework LangChain4j automaticky zajišťuje:
  - Převod uživatelských výzev na volání nástrojů, když je to potřeba
  - Volání příslušných nástrojů MCP na základě rozhodnutí LLM
  - Správu toku konverzace mezi LLM a serverem MCP
- Metoda `bot.chat()` vrací odpovědi v přirozeném jazyce, které mohou zahrnovat výsledky volání nástrojů MCP
- Tento přístup poskytuje plynulé uživatelské prostředí, v němž uživatelé nemusejí znát podkladovou implementaci MCP

Úplného klienta včetně `Bot` rozhraní najdete v
[příručce k řešení v Javě](./solution/java/README.md).

#### Rust

Zde se odehrává většina práce. Zavoláme LLM s počáteční výzvou uživatele a poté zpracujeme odpověď, abychom zjistili, zda je třeba zavolat nějaké nástroje. Pokud ano, zavoláme tyto nástroje a budeme pokračovat v konverzaci s LLM, dokud nebudou potřeba další volání nástrojů a nezískáme konečnou odpověď.

Následující výukový fragment spouští navržené nástroje bez schválení.
Použijte [řešení v Rustu](./solution/rust/README.md) ke kontrole a schválení
názvu nástroje a argumentů před spuštěním.

Budeme LLM volat několikrát, proto definujme funkci, která toto volání LLM obslouží. Přidejte do svého `main.rs` souboru:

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

Tato funkce přijímá klienta LLM, seznam zpráv (včetně uživatelské výzvy), nástroje ze serveru MCP a odešle požadavek LLM, přičemž vrátí odpověď.

Odpověď LLM bude obsahovat pole `choices`. Výsledek bude třeba zpracovat, abychom zjistili, zda jsou přítomna nějaká `tool_calls` . Díky tomu poznáme, že LLM požaduje zavolání konkrétního nástroje s argumenty. Přidejte následující kód na konec svého `main.rs` souboru a definujte funkci pro zpracování odpovědi LLM:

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

Pokud `tool_calls` jsou přítomna, extrahuje informace o nástroji, zavolá server MCP s požadavkem na nástroj a přidá výsledky do zpráv konverzace. Poté pokračuje v konverzaci s LLM a zprávy se aktualizují o odpověď asistenta a výsledky volání nástrojů.

Abychom extrahovali informace o volání nástroje, které LLM vrací pro volání MCP, přidáme další pomocnou funkci, která získá vše potřebné k provedení volání. Přidejte následující kód na konec svého `main.rs` souboru:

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

Když máme všechny části připravené, můžeme nyní zpracovat počáteční výzvu uživatele a zavolat LLM. Aktualizujte svou `main` funkci a doplňte následující kód:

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

Tím se LLM odešle dotaz s počáteční výzvou uživatele, která žádá o součet dvou čísel, a odpověď se zpracuje tak, aby bylo možné dynamicky zpracovat volání nástrojů.

Skvělé, zvládli jste to!!

## Zadání

Vezměte kód z cvičení a rozšiřte server o další nástroje. Poté vytvořte klienta s LLM, jako ve cvičení, a otestujte jej pomocí různých výzev, abyste se ujistili, že se všechny nástroje serveru volají dynamicky. Tento způsob vytváření klienta přináší koncovým uživatelům skvělé uživatelské prostředí, protože mohou používat výzvy místo přesných příkazů klienta a nemusejí vědět, že se volá server MCP.

## Řešení

[Řešení](./solution/README.md)

## Klíčová shrnutí

- Přidání LLM do klienta poskytuje uživatelům lepší způsob interakce se servery MCP.
- Odpověď serveru MCP je třeba převést do podoby, které LLM rozumí.

## Ověřte své porozumění

Spouští model nástroj MCP přímo? Ne. Klient obdrží
volbu nástroje od modelu a zavolá server. Někteří klienti vracejí výsledek
modelu; příklady v TypeScriptu a .NET jej místo toho vypisují.

## Ukázky

- [Kalkulačka v Javě](../samples/java/calculator/README.md)
- [Kalkulačka pro .NET](../../../../03-GettingStarted/samples/csharp)
- [Kalkulačka v JavaScriptu](../samples/javascript/README.md)
- [Kalkulačka v TypeScriptu](../samples/typescript/README.md)
- [Kalkulačka v Pythonu](../../../../03-GettingStarted/samples/python)
- [Kalkulačka v Rustu](../../../../03-GettingStarted/samples/rust)

## Další zdroje

## Co dál

- Další: [Použití serveru pomocí Visual Studio Code](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->