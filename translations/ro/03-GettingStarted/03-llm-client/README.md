# Crearea unui client cu LLM

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Începător. **Estimare de planificare:** 45–90 de minute, fără a include configurarea
și furnizarea serviciului. **Condiție prealabilă:** [Crearea unui client](../02-client/README.md).
Unele exemple necesită un serviciu de model extern și acreditări.

**Parcurs:** [Anterior: Crearea unui client](../02-client/README.md) |
[Următorul: VS Code](../04-vscode/README.md).

> [!NOTE]
> Exemplele Java se conectează prin HTTP cu flux continuu la
> `http://127.0.0.1:8080/mcp`. Serverul de calculator Java negociază MCP
> `2026-07-28` prin descoperirea modernă, fără revenire la mecanisme vechi.

Până acum, ați creat un server și un client care îl apelează direct. În această
lecție, adăugați un model lingvistic mare (LLM) clientului. Modelul poate
interpreta o solicitare în limbaj natural și poate sugera un instrument MCP; clientul
trimite apoi apelul instrumentului către server. Verificați apelurile instrumentelor înainte de a permite
operațiuni cu efecte secundare. Soluțiile Python, TypeScript, .NET, Java și Rust
solicită aprobare. Pentru exercițiu, folosiți doar instrumente de încredere și nedistructive.
Fragmentele didactice de mai jos nu includ toate aceste verificări de aprobare; folosiți
soluțiile complete către care duc linkurile, nu fragmente neverificate.
Solicitările, definițiile instrumentelor și, în unele exemple, rezultatele instrumentelor sunt trimise furnizorului
modelului. Nu folosiți date sensibile și verificați termenii și costurile acestuia.

## Prezentare generală

Aflați cum oferă un client instrumentele serverului unui model și cum gestionează un
apel de instrument sugerat.

## Obiective de învățare

La sfârșitul acestei lecții, veți putea:

- Să creați un client cu un LLM.
- Să interacționați fără întreruperi cu un server MCP folosind un LLM.
- Să oferiți o experiență mai bună utilizatorului final pe partea clientului.

## Abordare

Iată cum va interacționa clientul cu serverul:

1. Conectați-vă la server și listați instrumentele și schemele lor de intrare.
1. Trimiteți solicitarea utilizatorului și definițiile instrumentelor către model.
1. Dacă modelul sugerează un apel de instrument, trimiteți apelul către server.
1. Inspectați rezultatul returnat de server.

## Exercițiu: Crearea unui client cu LLM

În acest exercițiu, vom învăța să adăugăm un LLM clientului nostru.
Alegeți un limbaj și urmați ghidul soluției aferente pentru dependențe,
comenzi, comportamentul așteptat și depanare. Fragmentele ilustrează
fiecare pas; nu sunt toate programe independente.

### Configurați furnizorul modelului

Exemplele TypeScript, .NET și Rust folosesc Microsoft Foundry. Exemplul
[Python](./solution/python/README.md) folosește un furnizor compatibil cu OpenAI,
iar exemplul Java de mai jos folosește MiniMax. Configurați doar furnizorul necesar
pentru limbajul ales.

Pentru TypeScript, .NET sau Rust, creați o resursă Microsoft Foundry,
implementați un model activ, cum ar fi `gpt-5.1`, și setați aceste variabile de mediu:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

Folosiți numele implementării în apelurile API. Acesta poate fi diferit de numele
modelului de bază. Consultați
[calendarul de retragere a modelelor Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
înainte de a alege un model.

GitHub Models a fost retras pe 30 iulie 2026.

### -1- Conectarea la server

Mai întâi, să creăm clientul:

#### TypeScript

Folosiți soluția TypeScript [executabilă](solution/typescript/README.md) cu Node.js 26.14.0. Aceasta folosește `@modelcontextprotocol/client@2.4.0` și fixează descoperirea modernă:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

Folosiți ghidul soluției [Python](./solution/python/README.md) pentru a instala
dependențele, a configura furnizorul și a rula clientul complet.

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

În codul anterior am:

- Importat bibliotecile necesare pentru MCP
- Creat un client

#### .NET

Folosiți ghidul soluției [.NET](./solution/dotnet/README.md) pentru a compila
serverul și clientul înainte de a rula exemplul.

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

Porniți serverul de calculator conform instrucțiunilor din
[ghidul soluției Java](./solution/java/README.md).

Mai întâi, trebuie să adăugați dependențele LangChain4j în `pom.xml` fișier. Adăugați aceste dependențe pentru a activa integrarea MCP și API-ul MiniMax compatibil cu OpenAI:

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

Setați cheia API MiniMax și, opțional, endpointul și modelul.
Modelul implicit este `MiniMax-M3.1-Flash`; folosiți `MiniMax-M3` pentru celălalt model
actual. Valorile explicite vechi sau personalizate pentru `MINIMAX_MODEL_ID` sunt transmise
fără modificări; disponibilitatea depinde de endpointul dvs. Dacă `OPENAI_BASE_URL`
nu este setat, `MINIMAX_REGION` acceptă `global_en` și `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

Pentru a selecta endpointul în funcție de regiune, omiteți `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

Apoi creați clasa clientului Java:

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

În codul anterior am:

- **Adăugat dependențele LangChain4j**: Necesar pentru integrarea MCP și API-ul MiniMax compatibil cu OpenAI
- **Importat bibliotecile LangChain4j**: Pentru integrarea MCP și funcționalitatea modelului de chat OpenAI
- **Creat un `ChatModel`**: Configurat să folosească MiniMax cu cheia API MiniMax, endpointul și ID-ul de model acceptat
- **Configurat transportul HTTP**: Conectare la serverul MCP la `http://127.0.0.1:8080/mcp` folosind HTTP cu flux continuu.
- **Creat un client MCP**: Care va gestiona comunicarea cu serverul
- **Folosit suportul MCP încorporat în LangChain4j**: Care simplifică integrarea dintre LLM-uri și serverele MCP

#### Rust

Soluția Rust [inclusă în depozit](./solution/rust/README.md) pornește exemplul Rust
[first-server](../01-first-server/solution/rust/README.md) ca proces
copil. Proiectul conține deja aceste dependențe:

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> Nu există o bibliotecă Rust oficială pentru OpenAI, însă biblioteca `async-openai` este o [bibliotecă întreținută de comunitate](https://docs.rs/async-openai/latest/async_openai/) folosită frecvent.

Deschideți fișierul `src/main.rs` și înlocuiți-i conținutul cu următorul cod:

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

Acest cod configurează o aplicație Rust care se conectează la un server MCP și la o
implementare de model Microsoft Foundry pentru interacțiuni LLM.

> [!IMPORTANT]
> Setați `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`, și
> `AZURE_OPENAI_DEPLOYMENT` înainte de a rula aplicația.

Excelent, pentru pasul următor să listăm capacitățile serverului.

### -2- Listarea capacităților serverului

Acum ne vom conecta la server și îi vom solicita capacitățile:

#### Typescript

Obțineți schemele complete ale instrumentelor. Nu trimiteți modelului doar câmpul `properties` :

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

Iată ce am adăugat:

- Am listat resursele și instrumentele și le-am afișat. Pentru instrumente, listăm și `input_schema` (câmpul `inputSchema` instrumentului în protocolul MCP,) pe care îl vom folosi mai târziu.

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

În codul anterior am:

- Listat instrumentele disponibile pe serverul MCP
- Pentru fiecare instrument, am listat numele, descrierea și schema acestuia. Vom folosi schema în scurt timp pentru a apela instrumentele.

#### Java

Acest fragment didactic nu solicită aprobare. Soluția
[Java](./solution/java/README.md) învelește furnizorul pentru a solicita
aprobarea înainte de a executa un instrument sugerat de model.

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

În codul anterior am:

- Creat un `McpToolProvider` care descoperă și înregistrează automat toate instrumentele de pe serverul MCP
- Furnizorul de instrumente gestionează intern conversia dintre schemele instrumentelor MCP și formatul instrumentelor LangChain4j
- Această abordare abstractizează procesul manual de listare și conversie a instrumentelor

#### Rust

Preluarea instrumentelor de pe serverul MCP se face folosind metoda `list_tools` . În funcția `main` , după configurarea clientului MCP, adăugați următorul cod:

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -3- Convertirea capacităților serverului în instrumente LLM

După ce listăm capacitățile serverului, următorul pas este să le convertim într-un format pe care LLM-ul îl înțelege. După aceea, îi putem furniza aceste capacități ca instrumente LLM-ului nostru.

#### TypeScript

Transmiteți complet obiectul MCP `inputSchema` ca argument al funcției modelului `parameters`. Păstrați `type`, `properties`, `required`și toate constrângerile imbricate intacte:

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

1. Mai întâi, să creăm următoarea funcție de conversie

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

    În funcția de mai sus, `convert_to_llm_tools` preluăm răspunsul unui instrument MCP și îl convertim într-un format pe care LLM-ul îl poate înțelege.

2. Apoi, să actualizăm codul clientului pentru a folosi această funcție, astfel:

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    Aici, adăugăm un apel către `convert_to_llm_tool` pentru a converti răspunsul instrumentului MCP într-un format pe care îl putem furniza ulterior LLM-ului.

#### .NET

1. Să adăugăm cod pentru a converti răspunsul instrumentului MCP într-un format pe care LLM-ul îl poate înțelege

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

În codul anterior am:

- Creat o funcție `ConvertFrom` care preia numele, descrierea și schema de intrare.
- Creat un obiect OpenAI `ChatTool` din schema JSON a instrumentului MCP.

2. Să vedem cum putem actualiza codul existent pentru a folosi funcția de mai sus:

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

În codul anterior am:

- Actualizați funcția pentru a converti răspunsul instrumentului MCP într-un instrument LLM. Să evidențiem codul adăugat:

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

Transmiteți integral `Tool.JsonSchema` către `ConvertFrom`, inclusiv `type`, `properties`și `required`. Transmiterea doar a câmpului `properties` pierde constrângerile de validare. Configurația locală a modelului verifică schema completă.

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

În codul anterior am:

- Definit o interfață simplă `Bot` pentru interacțiuni în limbaj natural
- Folosit componenta `AiServices` LangChain4j pentru a lega automat LLM-ul de furnizorul de instrumente MCP
- Cadrul gestionează automat conversia schemelor instrumentelor și apelarea funcțiilor în fundal
- Această abordare elimină conversia manuală a instrumentelor - LangChain4j gestionează toată complexitatea conversiei instrumentelor MCP într-un format compatibil cu LLM-urile

#### Rust

Pentru a converti răspunsul instrumentului MCP într-un format pe care LLM-ul îl poate înțelege, vom adăuga o funcție auxiliară care formatează lista instrumentelor. Adăugați următorul cod în fișierul `main.rs` dvs., sub funcția `main` . Aceasta va fi apelată atunci când trimiteți solicitări către LLM:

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

Excelent, nu suntem încă pregătiți să gestionăm solicitări de la utilizatori, așa că haideți să ne ocupăm de asta în continuare.

### -4- Gestionarea solicitării utilizatorului

În această parte a codului, vom gestiona solicitările utilizatorilor.

#### TypeScript

Soluția [TypeScript](./solution/typescript/README.md) validează argumentele furnizate de model și solicită aprobare
pentru acestea. Fragmentul didactic următor
apelează automat instrumentele; nu îl folosiți cu instrumente care au efecte secundare. Rulați
`npm test` pentru o configurație locală de testare a modelului; apelurile live Azure OpenAI necesită
acreditări și nu sunt incluse în testul respectiv.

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

1. Să adăugăm câteva importuri necesare pentru a apela un LLM

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. Apoi, să adăugăm funcția care va apela LLM-ul. Acest fragment didactic
    execută automat apelurile; soluția
    [Python](./solution/python/README.md) solicită aprobare în schimb.
    Acest exemplu folosește modelul
    activ `gpt-5.1` . Consultați calendarul de
    [retragere a modelelor Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    atunci când selectați un model pentru aplicația dvs.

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

    În codul anterior am:

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. Pasul final: să actualizăm codul principal:

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    Gata, acesta a fost pasul final. În codul de mai sus:

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

Următoarele fragmente didactice execută instrumentele sugerate fără aprobare.
Folosiți [soluția .NET](./solution/dotnet/README.md) pentru a revizui și aproba
numele și argumentele instrumentului înainte de executare.

1. Să vedem un exemplu de cod pentru a trimite o solicitare de prompt către un LLM:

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

    În codul anterior am:

    - Fetched tools from the MCP server, `var tools = await GetMcpTools()`.
    - Defined a user prompt `userMessage`.
    - Constructor an options object specifying model and tools.
    - Made a request towards the LLM.

2. Un ultim pas: să vedem dacă LLM-ul consideră că ar trebui să apelăm o funcție:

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

    În codul anterior am:

    - Looped through a list of function calls.
    - For each tool call, parse out name and arguments and call the tool on the MCP server using the MCP client. Finally we print the results.

Iată codul complet:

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

În codul anterior am:

- Folosit prompturi simple, în limbaj natural, pentru a interacționa cu instrumentele serverului MCP
- Cadrul LangChain4j gestionează automat:
  - Conversia prompturilor utilizatorilor în apeluri de instrumente, atunci când este necesar
  - Apelarea instrumentelor MCP adecvate, pe baza deciziei LLM-ului
  - Gestionarea fluxului conversației dintre LLM și serverul MCP
- Metoda `bot.chat()` returnează răspunsuri în limbaj natural, care pot include rezultate ale executării instrumentelor MCP
- Această abordare oferă o experiență de utilizare fără întreruperi, în care utilizatorii nu trebuie să cunoască implementarea MCP subiacentă

Pentru clientul complet, inclusiv `Bot` , consultați
[ghidul soluției Java](./solution/java/README.md).

#### Rust

Aici se desfășoară cea mai mare parte a activității. Vom apela LLM-ul cu promptul inițial al utilizatorului, apoi vom procesa răspunsul pentru a vedea dacă trebuie apelate instrumente. Dacă da, vom apela acele instrumente și vom continua conversația cu LLM-ul până când nu mai sunt necesare alte apeluri de instrumente și obținem un răspuns final.

Următorul fragment didactic execută instrumentele sugerate fără aprobare.
Folosiți [soluția Rust](./solution/rust/README.md) pentru a revizui și aproba
numele și argumentele instrumentului înainte de executare.

Vom face mai multe apeluri către LLM, așa că haideți să definim o funcție care să gestioneze apelul către LLM. Adăugați următoarea funcție în `main.rs` fișierul:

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

Această funcție primește clientul LLM, o listă de mesaje (care include promptul utilizatorului), instrumentele de pe serverul MCP și trimite o solicitare către LLM, returnând răspunsul.

Răspunsul LLM-ului va conține o matrice de `choices`. Va trebui să procesăm rezultatul pentru a vedea dacă sunt prezente `tool_calls` . Astfel aflăm că LLM-ul solicită apelarea unui anumit instrument cu argumente. Adăugați următorul cod la sfârșitul `main.rs` fișierului pentru a defini o funcție care să gestioneze răspunsul LLM-ului:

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

Dacă sunt prezente `tool_calls` , informațiile despre instrument sunt extrase, serverul MCP este apelat cu solicitarea instrumentului, iar rezultatele sunt adăugate la mesajele conversației. Apoi, conversația cu LLM-ul continuă, iar mesajele sunt actualizate cu răspunsul asistentului și rezultatele apelului instrumentului.

Pentru a extrage informațiile despre apelul instrumentului returnate de LLM pentru apelurile MCP, vom adăuga o altă funcție ajutătoare care să extragă tot ce este necesar pentru efectuarea apelului. Adăugați următorul cod la sfârșitul `main.rs` fișierului:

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

Acum că avem toate componentele necesare, putem gestiona promptul inițial al utilizatorului și apela LLM-ul. Actualizați `main` funcția astfel încât să includă următorul cod:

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

Acesta va interoga LLM-ul cu promptul inițial al utilizatorului, prin care i se cere să adune două numere, apoi va procesa răspunsul pentru a gestiona dinamic apelurile instrumentelor.

Excelent, ați reușit!

## Exercițiu

Porniți de la codul exercițiului și extindeți serverul cu alte instrumente. Apoi creați un client cu un LLM, ca în exercițiu, și testați-l cu diferite prompturi pentru a vă asigura că toate instrumentele serverului sunt apelate dinamic. Această abordare de construire a unui client oferă utilizatorilor finali o experiență excelentă, deoarece pot folosi prompturi în locul unor comenzi exacte ale clientului și nici nu trebuie să știe că este apelat vreun server MCP.

## Soluție

[Soluție](./solution/README.md)

## Idei principale

- Adăugarea unui LLM la client oferă utilizatorilor o modalitate mai bună de a interacționa cu serverele MCP.
- Trebuie să convertiți răspunsul serverului MCP într-un format pe care LLM-ul îl poate înțelege.

## Verificați-vă cunoștințele

Execută modelul direct instrumentul MCP? Nu. Clientul primește
opțiunea de instrument aleasă de model și apelează serverul. Unele tipuri de clienți returnează rezultatul
modelului; exemplele TypeScript și .NET îl afișează în schimb.

## Exemple

- [Calculator Java](../samples/java/calculator/README.md)
- [Calculator .NET](../../../../03-GettingStarted/samples/csharp)
- [Calculator JavaScript](../samples/javascript/README.md)
- [Calculator TypeScript](../samples/typescript/README.md)
- [Calculator Python](../../../../03-GettingStarted/samples/python)
- [Calculator Rust](../../../../03-GettingStarted/samples/rust)

## Resurse suplimentare

## Ce urmează

- În continuare: [Utilizarea unui server cu Visual Studio Code](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->