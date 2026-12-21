# Creazione di un client con LLM

Questa lezione è rivolta a [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Livello:** Principiante. **Tempo stimato:** 45–90 minuti, esclusa la configurazione
e il provisioning del servizio. **Prerequisito:** [Creare un client](../02-client/README.md).
Alcuni esempi richiedono un servizio di modelli esterno e le relative credenziali.

**Percorso:** [Precedente: Creare un client](../02-client/README.md) |
[Successivo: VS Code](../04-vscode/README.md).

> [!NOTE]
> Gli esempi Java si connettono tramite HTTP trasmissibile all'indirizzo
> `http://127.0.0.1:8080/mcp`. Il server calcolatrice Java negozia MCP
> `2026-07-28` tramite il rilevamento moderno, senza fallback legacy.

Finora hai creato un server e un client che lo chiama direttamente. In questa
lezione aggiungerai un modello linguistico di grandi dimensioni (LLM) al client. Il modello può
interpretare una richiesta in linguaggio naturale e suggerire uno strumento MCP; il client
invia quindi la chiamata allo strumento al server. Esamina le chiamate agli strumenti prima di consentire
operazioni con effetti collaterali. Le soluzioni Python, TypeScript, .NET, Java e Rust
richiedono l'approvazione. Per l'esercizio, usa solo strumenti attendibili e non distruttivi.
I frammenti didattici qui sotto non includono tutti questi controlli di approvazione; usa le
soluzioni complete collegate invece di copiare un frammento privo di protezioni.
I prompt, le definizioni degli strumenti e, in alcuni esempi, i risultati degli strumenti vengono inviati al
provider del modello. Non usare dati sensibili e verifica i termini e i costi.

## Panoramica

Scopri come un client mette gli strumenti del server a disposizione di un modello e gestisce una
chiamata a uno strumento suggerita.

## Obiettivi di apprendimento

Al termine di questa lezione sarai in grado di:

- Creare un client con un LLM.
- Interagire facilmente con un server MCP usando un LLM.
- Offrire un'esperienza migliore agli utenti finali sul lato client.

## Approccio

Ecco come il client interagirà con il server:

1. Connettersi al server ed elencarne gli strumenti e i relativi schemi di input.
1. Inviare al modello una richiesta dell'utente e le definizioni degli strumenti.
1. Se il modello suggerisce una chiamata a uno strumento, inviarla al server.
1. Esaminare il risultato restituito dal server.

## Esercizio: creazione di un client con un LLM

In questo esercizio impareremo ad aggiungere un LLM al client.
Scegli un linguaggio e segui la guida alla soluzione collegata per le dipendenze,
i comandi, il comportamento previsto e la risoluzione dei problemi. I frammenti illustrano
ogni passaggio, ma non sono tutti programmi autonomi.

### Configura il provider del modello

Gli esempi TypeScript, .NET e Rust usano Microsoft Foundry. L'esempio
[Python](./solution/python/README.md) usa un provider compatibile con OpenAI,
mentre l'esempio Java qui sotto usa MiniMax. Configura solo il
provider richiesto dal linguaggio scelto.

Per TypeScript, .NET o Rust, crea una risorsa Microsoft Foundry,
distribuisci un modello attivo, ad esempio `gpt-5.1`, e imposta queste variabili di ambiente:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

Usa il nome della distribuzione nelle chiamate API. Potrebbe essere diverso dal nome del modello
sottostante. Consulta il
[calendario di fine supporto dei modelli Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
prima di scegliere un modello.

GitHub Models è stato ritirato il 30 luglio 2026.

### -1- Connettersi al server

Per prima cosa creiamo il client:

#### TypeScript

Usa la [soluzione TypeScript eseguibile](solution/typescript/README.md) con Node.js 26.14.0. Usa `@modelcontextprotocol/client@2.4.0` e imposta il rilevamento moderno:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

Usa la [guida alla soluzione Python](./solution/python/README.md) per installare
le dipendenze, configurare il provider ed eseguire il client completo.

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

Nel codice precedente abbiamo:

- Importato le librerie necessarie per MCP
- Creato un client

#### .NET

Usa la [guida alla soluzione .NET](./solution/dotnet/README.md) per compilare il
server e il client prima di eseguire l'esempio.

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

Avvia il server calcolatrice come descritto nella
[guida alla soluzione Java](./solution/java/README.md).

Per prima cosa, aggiungi le dipendenze LangChain4j al tuo `pom.xml` file. Aggiungi queste dipendenze per abilitare l'integrazione MCP e l'API MiniMax compatibile con OpenAI:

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

Imposta la chiave API MiniMax e, facoltativamente, l'endpoint e il modello.
Il modello predefinito è `MiniMax-M3.1-Flash`; usa `MiniMax-M3` per l'altro
modello corrente. I valori legacy espliciti o personalizzati `MINIMAX_MODEL_ID` vengono passati
senza modifiche; la disponibilità dipende dall'endpoint. Se `OPENAI_BASE_URL`
non è impostato, `MINIMAX_REGION` supporta `global_en` e `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

Per selezionare invece l'endpoint in base all'area geografica, ometti `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

Poi crea la classe client Java:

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

Nel codice precedente abbiamo:

- **Aggiunto le dipendenze LangChain4j**: Necessarie per l'integrazione MCP e l'API MiniMax compatibile con OpenAI
- **Importato le librerie LangChain4j**: Per l'integrazione MCP e le funzionalità del modello di chat OpenAI
- **Creato un `ChatModel`**: Configurato per usare MiniMax con la chiave API MiniMax, l'endpoint e l'ID del modello supportato
- **Configurato il trasporto HTTP**: Connessione al server MCP all'indirizzo `http://127.0.0.1:8080/mcp` tramite HTTP trasmissibile.
- **Creato un client MCP**: Che gestirà la comunicazione con il server
- **Usato il supporto MCP integrato di LangChain4j**: Che semplifica l'integrazione tra LLM e server MCP

#### Rust

La soluzione Rust [inclusa nel repository](./solution/rust/README.md) avvia l'esempio Rust
[first-server](../01-first-server/solution/rust/README.md) come
processo figlio. Il progetto contiene già queste dipendenze:

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> Non esiste una libreria Rust ufficiale per OpenAI; tuttavia, il crate `async-openai` è una libreria [gestita dalla community](https://docs.rs/async-openai/latest/async_openai/) ampiamente utilizzata.

Apri il `src/main.rs` file e sostituiscine il contenuto con il codice seguente:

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

Questo codice configura un'applicazione Rust che si connette a un server MCP e a una
distribuzione di modelli Microsoft Foundry per le interazioni con LLM.

> [!IMPORTANT]
> Imposta `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`, e
> `AZURE_OPENAI_DEPLOYMENT` prima di eseguire l'applicazione.

Ottimo, nel passaggio successivo elenchiamo le funzionalità del server.

### -2- Elencare le funzionalità del server

Ora ci connetteremo al server e ne richiederemo le funzionalità:

#### TypeScript

Recupera gli schemi completi degli strumenti. Non inviare al modello solo i relativi `properties` :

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

Ecco cosa abbiamo aggiunto:

- Elencare le risorse e gli strumenti e stamparli. Per gli strumenti elenchiamo anche `input_schema` (l'elemento `inputSchema` dello strumento nel protocollo MCP) che useremo in seguito.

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

Nel codice precedente abbiamo:

- Elencato gli strumenti disponibili sul server MCP
- Per ogni strumento, elencato il nome, la descrizione e il relativo schema. Quest'ultimo ci servirà a breve per chiamare gli strumenti.

#### Java

Questo frammento didattico non richiede approvazione. La
[soluzione Java](./solution/java/README.md) integra il provider in modo da richiedere
l'approvazione prima di eseguire uno strumento suggerito dal modello.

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

Nel codice precedente abbiamo:

- Creato un `McpToolProvider` che individua e registra automaticamente tutti gli strumenti del server MCP
- Il provider degli strumenti gestisce internamente la conversione tra gli schemi degli strumenti MCP e il formato degli strumenti LangChain4j
- Questo approccio astrae il processo manuale di elencazione e conversione degli strumenti

#### Rust

Il recupero degli strumenti dal server MCP si esegue usando il metodo `list_tools` . Nella funzione `main` , dopo aver configurato il client MCP, aggiungi il codice seguente:

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -3- Convertire le funzionalità del server in strumenti LLM

Dopo aver elencato le funzionalità del server, il passaggio successivo consiste nel convertirle in un formato comprensibile all'LLM. Una volta fatto, possiamo fornire queste funzionalità al nostro LLM come strumenti.

#### TypeScript

Passa l'MCP completo `inputSchema` come `parameters`della funzione del modello. Mantieni intatti `type`, `properties`, `required`e tutti gli eventuali vincoli annidati:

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

1. Per prima cosa, creiamo la seguente funzione di conversione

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

    Nella funzione qui sopra `convert_to_llm_tools` prendiamo una risposta relativa a uno strumento MCP e la convertiamo in un formato comprensibile all'LLM.

2. Ora aggiorniamo il codice del client per usare questa funzione, come segue:

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    Qui aggiungiamo una chiamata a `convert_to_llm_tool` per convertire la risposta dello strumento MCP in un formato che potremo fornire in seguito all'LLM.

#### .NET

1. Aggiungiamo codice per convertire la risposta dello strumento MCP in un formato comprensibile all'LLM

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

Nel codice precedente abbiamo:

- Creata una funzione `ConvertFrom` che accetta nome, descrizione e schema di input.
- Creato un oggetto OpenAI `ChatTool` a partire dallo schema JSON dello strumento MCP.

2. Vediamo come aggiornare del codice esistente per sfruttare questa funzione:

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

Nel codice precedente abbiamo:

- Aggiornato la funzione per convertire la risposta dello strumento MCP in uno strumento LLM. Vediamo il codice aggiunto:

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

Passa l'intero `Tool.JsonSchema` a `ConvertFrom`, inclusi `type`, `properties`e `required`. Passare solo `properties` fa perdere i vincoli di convalida. Il fixture del modello locale verifica lo schema completo.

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

Nel codice precedente abbiamo:

- Definito una semplice interfaccia `Bot` per le interazioni in linguaggio naturale
- Usato il metodo `AiServices` di LangChain4j per associare automaticamente l'LLM al provider degli strumenti MCP
- Il framework gestisce automaticamente la conversione degli schemi degli strumenti e le chiamate alle funzioni
- Questo approccio elimina la conversione manuale degli strumenti: LangChain4j gestisce tutta la complessità della conversione degli strumenti MCP in un formato compatibile con gli LLM

#### Rust

Per convertire la risposta dello strumento MCP in un formato comprensibile all'LLM, aggiungeremo una funzione helper che formatta l'elenco degli strumenti. Aggiungi il codice seguente al tuo `main.rs` file, sotto la funzione `main` . Verrà chiamata quando invierai richieste all'LLM:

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

Ottimo, ora siamo pronti a gestire le richieste degli utenti: affrontiamo il passaggio successivo.

### -4- Gestire una richiesta tramite prompt dell'utente

In questa parte del codice gestiremo le richieste degli utenti.

#### TypeScript

La [soluzione TypeScript](./solution/typescript/README.md) convalida e richiede
l'approvazione per gli argomenti forniti dal modello. Il seguente frammento didattico
chiama automaticamente gli strumenti; non usarlo con strumenti che producono effetti collaterali. Esegui
`npm test` per un fixture di modello locale; le chiamate live ad Azure OpenAI richiedono
credenziali e non sono incluse in quel test.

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

1. Aggiungiamo alcune importazioni necessarie per chiamare un LLM

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. Ora aggiungiamo la funzione che chiamerà l'LLM. Questo frammento didattico
    esegue automaticamente le chiamate; la
    [soluzione Python](./solution/python/README.md) richiede invece l'approvazione.
    Questo esempio usa il modello
    attivo `gpt-5.1` . Consulta il
    [calendario di fine supporto dei modelli Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    quando scegli un modello per la tua applicazione.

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

    Nel codice precedente abbiamo:

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. Ultimo passaggio: aggiorniamo il codice principale:

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    Ecco, questo era l'ultimo passaggio. Nel codice qui sopra:

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

I seguenti frammenti didattici eseguono gli strumenti suggeriti senza approvazione.
Usa la [soluzione .NET](./solution/dotnet/README.md) per esaminare e approvare
il nome e gli argomenti dello strumento prima dell'esecuzione.

1. Vediamo del codice per effettuare una richiesta di prompt all'LLM:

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

    Nel codice precedente abbiamo:

    - Fetched tools from the MCP server, `var tools = await GetMcpTools()`.
    - Defined a user prompt `userMessage`.
    - Constructor an options object specifying model and tools.
    - Made a request towards the LLM.

2. Ancora un ultimo passaggio: vediamo se l'LLM ritiene che dovremmo chiamare una funzione:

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

    Nel codice precedente abbiamo:

    - Looped through a list of function calls.
    - For each tool call, parse out name and arguments and call the tool on the MCP server using the MCP client. Finally we print the results.

Ecco il codice completo:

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

Nel codice precedente abbiamo:

- Usato semplici prompt in linguaggio naturale per interagire con gli strumenti del server MCP
- Il framework LangChain4j gestisce automaticamente:
  - La conversione dei prompt dell'utente in chiamate agli strumenti, quando necessario
  - La chiamata agli strumenti MCP appropriati in base alla decisione dell'LLM
  - La gestione del flusso della conversazione tra l'LLM e il server MCP
- Il `bot.chat()` metodo restituisce risposte in linguaggio naturale che possono includere risultati dell'esecuzione degli strumenti MCP
- Questo approccio offre un'esperienza utente fluida, in cui gli utenti non devono conoscere l'implementazione MCP sottostante

Per il client completo, inclusa l' `Bot` interfaccia, consulta la
[guida alla soluzione Java](./solution/java/README.md).

#### Rust

È qui che avviene la maggior parte del lavoro. Chiameremo l'LLM con il prompt iniziale dell'utente, quindi elaboreremo la risposta per verificare se è necessario chiamare degli strumenti. In tal caso, li chiameremo e continueremo la conversazione con l'LLM finché non saranno più necessarie chiamate agli strumenti e non avremo una risposta finale.

Il seguente frammento didattico esegue gli strumenti suggeriti senza approvazione.
Usa la [soluzione Rust](./solution/rust/README.md) per esaminare e approvare
il nome e gli argomenti dello strumento prima dell'esecuzione.

Effettueremo più chiamate all'LLM, quindi definiamo una funzione che gestisca la chiamata. Aggiungi la seguente funzione al tuo `main.rs` file:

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

Questa funzione riceve il client LLM, un elenco di messaggi (incluso il prompt dell'utente), gli strumenti del server MCP e invia una richiesta all'LLM, restituendo la risposta.

La risposta dell'LLM conterrà un array di `choices`. Dovremo elaborare il risultato per verificare se ci sono `tool_calls` . Questo ci permette di sapere che l'LLM richiede la chiamata di uno strumento specifico con determinati argomenti. Aggiungi il seguente codice in fondo al tuo `main.rs` file per definire una funzione che gestisca la risposta dell'LLM:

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

Se `tool_calls` sono presenti, estrae le informazioni sullo strumento, invia la richiesta allo strumento al server MCP e aggiunge i risultati ai messaggi della conversazione. Quindi continua la conversazione con l'LLM e aggiorna i messaggi con la risposta dell'assistente e i risultati delle chiamate agli strumenti.

Per estrarre le informazioni sulle chiamate agli strumenti che l'LLM restituisce per le chiamate MCP, aggiungeremo un'altra funzione di supporto che estragga tutto il necessario per effettuare la chiamata. Aggiungi il seguente codice in fondo al tuo `main.rs` file:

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

Ora che abbiamo tutti gli elementi, possiamo gestire il prompt iniziale dell'utente e chiamare l'LLM. Aggiorna la tua `main` funzione includendo il seguente codice:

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

Questo interrogherà l'LLM con il prompt iniziale dell'utente, chiedendo la somma di due numeri, ed elaborerà la risposta per gestire dinamicamente le chiamate agli strumenti.

Ottimo, ce l'hai fatta!

## Esercizio

Prendi il codice dell'esercizio e amplia il server aggiungendo altri strumenti. Poi crea un client con un LLM, come nell'esercizio, e provalo con prompt diversi per assicurarti che tutti gli strumenti del server vengano chiamati dinamicamente. Questo modo di creare un client offre all'utente finale un'esperienza ottimale: può usare prompt anziché comandi specifici del client e non deve sapere che viene chiamato un server MCP.

## Soluzione

[Soluzione](./solution/README.md)

## Punti chiave

- Aggiungere un LLM al client offre agli utenti un modo migliore per interagire con i server MCP.
- È necessario convertire la risposta del server MCP in un formato comprensibile per l'LLM.

## Verifica la tua comprensione

Il modello esegue direttamente lo strumento MCP? No. Il client riceve la
scelta dello strumento da parte del modello e chiama il server. Alcuni client restituiscono il risultato
al modello; gli esempi TypeScript e .NET invece lo stampano.

## Esempi

- [Calcolatrice Java](../samples/java/calculator/README.md)
- [Calcolatrice .NET](../../../../03-GettingStarted/samples/csharp)
- [Calcolatrice JavaScript](../samples/javascript/README.md)
- [Calcolatrice TypeScript](../samples/typescript/README.md)
- [Calcolatrice Python](../../../../03-GettingStarted/samples/python)
- [Calcolatrice Rust](../../../../03-GettingStarted/samples/rust)

## Risorse aggiuntive

## Prossimi passi

- Avanti: [Usare un server con Visual Studio Code](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->