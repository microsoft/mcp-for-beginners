# Einen Client mit einem LLM erstellen

Diese Lektion bezieht sich auf die [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Anfänger. **Geschätzter Zeitaufwand:** 45–90 Minuten, ohne Einrichtung
und Bereitstellung des Dienstes. **Voraussetzung:** [Einen Client erstellen](../02-client/README.md).
Für einige Beispiele sind ein externer Modelldienst und Zugangsdaten erforderlich.

**Lernpfad:** [Zurück: Einen Client erstellen](../02-client/README.md) |
[Weiter: VS Code](../04-vscode/README.md).

> [!NOTE]
> Die Java-Clientbeispiele stellen über Streamable HTTP eine Verbindung her unter
> `http://127.0.0.1:8080/mcp`. Der Java-Rechnerserver handelt MCP
> `2026-07-28` über moderne Discovery ohne Legacy-Fallback aus.

Bisher hast du einen Server und einen Client erstellt, der ihn direkt aufruft. In dieser
Lektion fügst du dem Client ein großes Sprachmodell (LLM) hinzu. Das Modell kann
eine Anfrage in natürlicher Sprache interpretieren und ein MCP-Tool vorschlagen; der Client
sendet diesen Toolaufruf dann an den Server. Prüfe Toolaufrufe, bevor du
Vorgänge mit Nebenwirkungen zulässt. Die Lösungen für Python, TypeScript, .NET, Java und Rust
verlangen eine Genehmigung. Verwende für die Übung nur vertrauenswürdige, nicht destruktive Tools.
Die folgenden Lernfragmente enthalten nicht alle diese Genehmigungsprüfungen; verwende die
verlinkten vollständigen Lösungen, anstatt ein ungeschütztes Fragment zu kopieren.
Prompts, Tooldefinitionen und in einigen Beispielen auch Toolergebnisse werden an den
Modellanbieter gesendet. Verwende keine vertraulichen Daten und prüfe dessen Bedingungen und Kosten.

## Überblick

Erfahre, wie ein Client einem Modell Servertools bereitstellt und einen vorgeschlagenen
Toolaufruf verarbeitet.

## Lernziele

Am Ende dieser Lektion kannst du:

- Einen Client mit einem LLM erstellen.
- Nahtlos mithilfe eines LLM mit einem MCP-Server interagieren.
- Eine bessere Benutzererfahrung auf der Clientseite bieten.

## Vorgehensweise

So interagiert der Client mit dem Server:

1. Eine Verbindung zum Server herstellen und dessen Tools sowie Eingabeschemas auflisten.
1. Eine Benutzeranfrage und die Tooldefinitionen an das Modell senden.
1. Wenn das Modell einen Toolaufruf vorschlägt, diesen Aufruf an den Server senden.
1. Das vom Server zurückgegebene Ergebnis prüfen.

## Übung: Einen Client mit einem LLM erstellen

In dieser Übung lernen wir, unserem Client ein LLM hinzuzufügen.
Wähle eine Sprache aus und folge der zugehörigen Lösungsanleitung für Abhängigkeiten,
Befehle, erwartetes Verhalten und Fehlerbehebung. Die Ausschnitte veranschaulichen
die einzelnen Schritte; sie sind nicht alle eigenständige Programme.

### Deinen Modellanbieter konfigurieren

Die Beispiele für TypeScript, .NET und Rust verwenden Microsoft Foundry. Das
[Python-Beispiel](./solution/python/README.md) verwendet einen OpenAI-kompatiblen
Anbieter, und das folgende Java-Beispiel verwendet MiniMax. Konfiguriere nur den
Anbieter, der für die von dir gewählte Sprache erforderlich ist.

Erstelle für TypeScript, .NET oder Rust eine Microsoft Foundry-Ressource,
stelle ein aktives Modell wie `gpt-5.1` bereit und lege diese Umgebungsvariablen fest:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

Verwende in API-Aufrufen den Bereitstellungsnamen. Er kann sich vom Namen des zugrunde liegenden Modells
unterscheiden. Lies den
[Zeitplan für die Einstellung von Modellen in Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
durch, bevor du ein Modell auswählst.

GitHub Models wurde am 30. Juli 2026 eingestellt.

### -1- Mit dem Server verbinden

Erstellen wir zuerst unseren Client:

#### TypeScript

Verwende die [ausführbare TypeScript-Lösung](solution/typescript/README.md) mit Node.js 26.14.0. Sie verwendet `@modelcontextprotocol/client@2.4.0` und legt moderne Discovery fest:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

Verwende die [Python-Lösungsanleitung](./solution/python/README.md), um
Abhängigkeiten zu installieren, den Anbieter zu konfigurieren und den vollständigen Client auszuführen.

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

Im vorangegangenen Code haben wir:

- Die benötigten Bibliotheken für MCP importiert
- Einen Client erstellt

#### .NET

Verwende die [.NET-Lösungsanleitung](./solution/dotnet/README.md), um den
Server und den Client zu erstellen, bevor du das Beispiel ausführst.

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

Starte den Rechnerserver wie in der
[Java-Lösungsanleitung](./solution/java/README.md) beschrieben.

Zuerst musst du die LangChain4j-Abhängigkeiten zu deiner Datei `pom.xml` hinzufügen. Füge diese Abhängigkeiten hinzu, um die MCP-Integration und die OpenAI-kompatible MiniMax-API zu aktivieren:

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

Lege deinen MiniMax-API-Schlüssel und optional den Endpunkt und das Modell fest.
Das Standardmodell ist `MiniMax-M3.1-Flash`; verwende `MiniMax-M3` für das andere
aktuelle Modell. Explizite ältere oder benutzerdefinierte Werte für `MINIMAX_MODEL_ID` werden
unverändert weitergegeben; ihre Verfügbarkeit hängt von deinem Endpunkt ab. Wenn `OPENAI_BASE_URL`
nicht festgelegt ist, unterstützt `MINIMAX_REGION` `global_en` und `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

Um stattdessen den Endpunkt nach Region auszuwählen, lasse `OPENAI_BASE_URL` weg:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

Erstelle dann deine Java-Clientklasse:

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

Im vorangegangenen Code haben wir:

- **LangChain4j-Abhängigkeiten hinzugefügt**: Erforderlich für die MCP-Integration und die OpenAI-kompatible MiniMax-API
- **Die LangChain4j-Bibliotheken importiert**: Für die MCP-Integration und die OpenAI-Chatmodellfunktionalität
- **Ein `ChatModel` erstellt**: Für die Verwendung von MiniMax mit deinem MiniMax-API-Schlüssel, Endpunkt und unterstützten Modell-ID konfiguriert
- **HTTP-Transport eingerichtet**: Verbindung zum MCP-Server unter `http://127.0.0.1:8080/mcp` über Streamable HTTP herstellen.
- **Einen MCP-Client erstellt**: Dieser übernimmt die Kommunikation mit dem Server
- **Die integrierte MCP-Unterstützung von LangChain4j verwendet**: Sie vereinfacht die Integration zwischen LLMs und MCP-Servern

#### Rust

Die eingecheckte [Rust-Lösung](./solution/rust/README.md) startet das
[Rust-Beispiel des ersten Servers](../01-first-server/solution/rust/README.md) als
untergeordneten Prozess. Das Projekt enthält diese Abhängigkeiten bereits:

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> Es gibt keine offizielle Rust-Bibliothek für OpenAI. Das Crate `async-openai` ist jedoch eine [von der Community gepflegte Bibliothek](https://docs.rs/async-openai/latest/async_openai/), die häufig verwendet wird.

Öffne die Datei `src/main.rs` und ersetze ihren Inhalt durch den folgenden Code:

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

Dieser Code richtet eine Rust-Anwendung ein, die für LLM-Interaktionen eine Verbindung zu einem MCP-Server und einer
Microsoft Foundry-Modellbereitstellung herstellt.

> [!IMPORTANT]
> Lege `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY` und
> `AZURE_OPENAI_DEPLOYMENT` fest, bevor du die Anwendung ausführst.

Gut, listen wir als Nächstes die Funktionen des Servers auf.

### -2- Serverfunktionen auflisten

Verbinden wir uns nun mit dem Server und fragen seine Funktionen ab:

#### TypeScript

Rufe vollständige Toolschemas ab. Sende nicht nur deren `properties` an das Modell:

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

Folgendes haben wir hinzugefügt:

- Ressourcen und Tools aufgelistet und ausgegeben. Für Tools listen wir außerdem `input_schema` auf (das `inputSchema` des Tools im MCP-Protokoll), das wir später verwenden.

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

Im vorangegangenen Code haben wir:

- Die auf dem MCP-Server verfügbaren Tools aufgelistet
- Für jedes Tool Name, Beschreibung und Schema aufgelistet. Letzteres verwenden wir gleich für den Aufruf der Tools.

#### Java

Dieses Lernfragment fragt nicht nach einer Genehmigung. Die
[Java-Lösung](./solution/java/README.md) umschließt den Anbieter, sodass vor
der Ausführung eines vom Modell vorgeschlagenen Tools eine Genehmigung erforderlich ist.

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

Im vorangegangenen Code haben wir:

- Ein `McpToolProvider` erstellt, das alle Tools des MCP-Servers automatisch erkennt und registriert
- Der Toolanbieter übernimmt intern die Konvertierung zwischen MCP-Toolschemas und dem Toolformat von LangChain4j
- Dieser Ansatz macht das manuelle Auflisten und Konvertieren von Tools überflüssig

#### Rust

Tools vom MCP-Server werden mit der Methode `list_tools` abgerufen. Füge in deiner Funktion `main` nach dem Einrichten des MCP-Clients den folgenden Code hinzu:

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -3- Serverfunktionen in LLM-Tools umwandeln

Der nächste Schritt nach dem Auflisten der Serverfunktionen besteht darin, sie in ein Format umzuwandeln, das das LLM versteht. Sobald wir das erledigt haben, können wir unserem LLM diese Funktionen als Tools bereitstellen.

#### TypeScript

Übergebe das vollständige MCP-`inputSchema` als `parameters` der Modellfunktion. Behalte `type`, `properties`, `required` und alle verschachtelten Einschränkungen unverändert bei:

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

1. Erstellen wir zunächst die folgende Konverterfunktion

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

    In der obigen Funktion nehmen wir in `convert_to_llm_tools` eine MCP-Toolantwort entgegen und wandeln sie in ein Format um, das das LLM versteht.

2. Aktualisieren wir als Nächstes unseren Clientcode, damit er diese Funktion wie folgt nutzt:

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    Hier fügen wir einen Aufruf von `convert_to_llm_tool` hinzu, um die MCP-Toolantwort in etwas umzuwandeln, das wir später dem LLM übergeben können.

#### .NET

1. Fügen wir Code hinzu, um die MCP-Toolantwort in etwas umzuwandeln, das das LLM versteht

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

Im vorangegangenen Code haben wir:

- Eine Funktion `ConvertFrom` erstellt, die Name, Beschreibung und Eingabeschema entgegennimmt.
- Ein OpenAI-`ChatTool` aus dem JSON-Schema des MCP-Tools erstellt.

2. Sehen wir uns an, wie wir vorhandenen Code aktualisieren können, um diese Funktion zu nutzen:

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

Im vorangegangenen Code haben wir:

- Die Funktion so aktualisiert, dass sie die MCP-Toolantwort in ein LLM-Tool umwandelt. Sehen wir uns den hinzugefügten Code an:

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

Übergib das vollständige `Tool.JsonSchema` an `ConvertFrom`, einschließlich `type`, `properties` und `required`. Wenn du nur `properties` übergibst, gehen Validierungseinschränkungen verloren. Das lokale Modell-Fixture überprüft dieses vollständige Schema.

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

Im vorangegangenen Code haben wir:

- Ein einfaches `Bot`-Interface für Interaktionen in natürlicher Sprache definiert
- LangChain4js `AiServices` verwendet, um das LLM automatisch an den MCP-Toolanbieter zu binden
- Das Framework übernimmt die Konvertierung von Toolschemas und den Funktionsaufruf automatisch im Hintergrund
- Dieser Ansatz macht die manuelle Toolkonvertierung überflüssig – LangChain4j übernimmt die gesamte komplexe Umwandlung von MCP-Tools in ein LLM-kompatibles Format

#### Rust

Um die MCP-Toolantwort in ein Format umzuwandeln, das das LLM versteht, fügen wir eine Hilfsfunktion hinzu, die die Toolauflistung formatiert. Füge den folgenden Code in deiner Datei `main.rs` unterhalb der Funktion `main` ein. Dieser Code wird beim Senden von Anfragen an das LLM aufgerufen:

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

Gut, wir sind noch nicht darauf vorbereitet, Benutzeranfragen zu verarbeiten. Kümmern wir uns als Nächstes darum.

### -4- Benutzeranfrage verarbeiten

In diesem Teil des Codes verarbeiten wir Benutzeranfragen.

#### TypeScript

Die [TypeScript-Lösung](./solution/typescript/README.md) validiert die vom Modell gelieferten Argumente
und verlangt vor deren Verwendung eine Genehmigung. Das folgende Lernfragment
ruft Tools automatisch auf; verwende es nicht mit Tools, die Nebenwirkungen haben. Führe
`npm test` für ein lokales Modell-Fixture aus; Live-Aufrufe an Azure OpenAI erfordern
Zugangsdaten und werden von diesem Test nicht abgedeckt.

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

1. Fügen wir einige Importe hinzu, die für den Aufruf eines LLM benötigt werden

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. Fügen wir als Nächstes die Funktion hinzu, die das LLM aufruft. Dieses Lernfragment
    führt Aufrufe automatisch aus; die
    [Python-Lösung](./solution/python/README.md) verlangt stattdessen eine Genehmigung.
    Dieses Beispiel verwendet das aktive
    Modell `gpt-5.1`. Sieh im
    [Zeitplan für die Einstellung von Modellen in Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    nach, wenn du ein Modell für deine Anwendung auswählst.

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

    Im vorangegangenen Code haben wir:

    - Haben unsere Funktionen, die wir auf dem MCP-Server gefunden und konvertiert haben, an das LLM übergeben.
    - Dann haben wir das LLM mit den genannten Funktionen aufgerufen.
    - Anschließend prüfen wir das Ergebnis, um zu sehen, welche Funktionen wir gegebenenfalls aufrufen sollten.
    - Schließlich übergeben wir ein Array von aufzurufenden Funktionen.

3. Letzter Schritt: Aktualisieren wir unseren Hauptcode:

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    Damit ist der letzte Schritt abgeschlossen. Im obigen Code:

    - Rufen wir mithilfe von `call_tool` ein MCP-Tool auf, indem wir eine Funktion verwenden, die das LLM auf Grundlage unseres Prompts als aufzurufen erachtet hat.
    - Geben wir das Ergebnis des Tool-Aufrufs auf dem MCP-Server aus.

#### .NET

Die folgenden Lehrfragmente führen vorgeschlagene Tools ohne Genehmigung aus.
Verwenden Sie die [.NET-Lösung](./solution/dotnet/README.md), um den Namen und die Argumente
des Tools vor der Ausführung zu überprüfen und zu genehmigen.

1. Sehen wir uns Code für eine LLM-Promptanfrage an:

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

    Im vorangehenden Code haben wir:

    - Tools vom MCP-Server abgerufen, `var tools = await GetMcpTools()`.
    - Einen Benutzer-Prompt definiert, `userMessage`.
    - Ein Optionsobjekt mit Angaben zu Modell und Tools erstellt.
    - Eine Anfrage an das LLM gestellt.

2. Ein letzter Schritt: Sehen wir nach, ob das LLM der Meinung ist, dass wir eine Funktion aufrufen sollten:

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

    Im vorangehenden Code haben wir:

    - Eine Liste von Funktionsaufrufen durchlaufen.
    - Für jeden Tool-Aufruf den Namen und die Argumente extrahiert und das Tool mithilfe des MCP-Clients auf dem MCP-Server aufgerufen. Schließlich geben wir die Ergebnisse aus.

Hier ist der vollständige Code:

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

Im vorangehenden Code haben wir:

- Einfache Prompts in natürlicher Sprache verwendet, um mit den Tools des MCP-Servers zu interagieren
- Das LangChain4j-Framework übernimmt automatisch:
  - Bei Bedarf Benutzer-Prompts in Tool-Aufrufe umzuwandeln
  - Die passenden MCP-Tools auf Grundlage der Entscheidung des LLM aufzurufen
  - Den Gesprächsablauf zwischen dem LLM und dem MCP-Server zu verwalten
- Die Methode `bot.chat()` gibt Antworten in natürlicher Sprache zurück, die Ergebnisse von MCP-Tool-Ausführungen enthalten können
- Dieser Ansatz sorgt für eine nahtlose Benutzererfahrung, bei der Benutzer nichts über die zugrunde liegende MCP-Implementierung wissen müssen

Den vollständigen Client einschließlich der Schnittstelle `Bot` finden Sie im
[Java-Lösungsleitfaden](./solution/java/README.md).

#### Rust

Hier findet der Großteil der Arbeit statt. Wir rufen das LLM mit dem ursprünglichen Benutzer-Prompt auf und verarbeiten dann die Antwort, um festzustellen, ob Tools aufgerufen werden müssen. Falls ja, rufen wir diese Tools auf und setzen das Gespräch mit dem LLM so lange fort, bis keine weiteren Tool-Aufrufe erforderlich sind und wir eine endgültige Antwort erhalten.

Das folgende Lehrfragment führt vorgeschlagene Tools ohne Genehmigung aus.
Verwenden Sie die [Rust-Lösung](./solution/rust/README.md), um den Namen und die Argumente
des Tools vor der Ausführung zu überprüfen und zu genehmigen.

Wir werden mehrere Aufrufe an das LLM durchführen. Definieren wir daher eine Funktion, die den LLM-Aufruf übernimmt. Fügen Sie die folgende Funktion zu Ihrer Datei `main.rs` hinzu:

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

Diese Funktion nimmt den LLM-Client, eine Liste von Nachrichten (einschließlich des Benutzer-Prompts) und Tools vom MCP-Server entgegen, sendet eine Anfrage an das LLM und gibt die Antwort zurück.

Die Antwort des LLM enthält ein Array von `choices`. Wir müssen das Ergebnis verarbeiten, um festzustellen, ob `tool_calls` vorhanden sind. Daran erkennen wir, dass das LLM anfordert, ein bestimmtes Tool mit Argumenten aufzurufen. Fügen Sie den folgenden Code am Ende Ihrer Datei `main.rs` hinzu, um eine Funktion zur Verarbeitung der LLM-Antwort zu definieren:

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

Wenn `tool_calls` vorhanden sind, extrahiert die Funktion die Tool-Informationen, ruft den MCP-Server mit der Tool-Anfrage auf und fügt die Ergebnisse zu den Gesprächsnachrichten hinzu. Anschließend setzt sie das Gespräch mit dem LLM fort; die Nachrichten werden mit der Antwort des Assistenten und den Ergebnissen der Tool-Aufrufe aktualisiert.

Um die Tool-Aufrufinformationen zu extrahieren, die das LLM für MCP-Aufrufe zurückgibt, fügen wir eine weitere Hilfsfunktion hinzu, die alle für den Aufruf erforderlichen Informationen extrahiert. Fügen Sie den folgenden Code am Ende Ihrer Datei `main.rs` hinzu:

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

Nachdem nun alle Teile bereitstehen, können wir den ursprünglichen Benutzer-Prompt verarbeiten und das LLM aufrufen. Aktualisieren Sie Ihre Funktion `main` und fügen Sie folgenden Code hinzu:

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

Dadurch wird das LLM mit dem ursprünglichen Benutzer-Prompt abgefragt, in dem die Summe zweier Zahlen angefordert wird. Anschließend wird die Antwort verarbeitet, um Tool-Aufrufe dynamisch zu behandeln.

Großartig, Sie haben es geschafft!

## Aufgabe

Nehmen Sie den Code aus der Übung und erweitern Sie den Server um weitere Tools. Erstellen Sie anschließend wie in der Übung einen Client mit einem LLM und testen Sie ihn mit verschiedenen Prompts, um sicherzustellen, dass alle Server-Tools dynamisch aufgerufen werden. Mit dieser Methode zum Erstellen eines Clients erhalten Endbenutzer eine hervorragende Benutzererfahrung: Sie können Prompts statt exakter Client-Befehle verwenden und müssen nicht wissen, dass ein MCP-Server aufgerufen wird.

## Lösung

[Lösung](./solution/README.md)

## Wichtigste Erkenntnisse

- Wenn Sie Ihrem Client ein LLM hinzufügen, können Benutzer besser mit MCP-Servern interagieren.
- Sie müssen die Antwort des MCP-Servers in etwas umwandeln, das das LLM verstehen kann.

## Verständnis überprüfen

Führt das Modell das MCP-Tool direkt aus? Nein. Der Client erhält die
Tool-Auswahl des Modells und ruft den Server auf. Einige Clients geben das Ergebnis an
das Modell zurück; die TypeScript- und .NET-Beispiele geben es stattdessen aus.

## Beispiele

- [Java-Rechner](../samples/java/calculator/README.md)
- [.NET-Rechner](../../../../03-GettingStarted/samples/csharp)
- [JavaScript-Rechner](../samples/javascript/README.md)
- [TypeScript-Rechner](../samples/typescript/README.md)
- [Python-Rechner](../../../../03-GettingStarted/samples/python)
- [Rust-Rechner](../../../../03-GettingStarted/samples/rust)

## Weitere Ressourcen

## Wie geht es weiter?

- Weiter: [Einen Server mit Visual Studio Code verwenden](../04-vscode/README.md)


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->