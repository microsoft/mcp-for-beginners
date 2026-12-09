# Créer un client avec un LLM

Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau :** Débutant. **Durée estimée :** 45–90 minutes, sans compter la configuration
et le provisionnement du service. **Prérequis :** [Créer un client](../02-client/README.md).
Certains exemples nécessitent un service de modèle externe et des identifiants.

**Parcours :** [Précédent : Créer un client](../02-client/README.md) |
[Suivant : VS Code](../04-vscode/README.md).

> [!NOTE]
> Les exemples Java client se connectent via Streamable HTTP à
> `http://127.0.0.1:8080/mcp`. Le serveur calculatrice Java négocie MCP
> `2026-07-28` via la découverte moderne, sans solution de repli héritée.

Jusqu'à présent, vous avez créé un serveur et un client qui l'appelle directement. Dans cette
leçon, vous ajoutez un grand modèle de langage (LLM) au client. Le modèle peut
interpréter une requête en langage naturel et suggérer un outil MCP ; le client
envoie ensuite cet appel d'outil au serveur. Examinez les appels d'outils avant d'autoriser
des opérations ayant des effets secondaires. Les solutions Python, TypeScript, .NET, Java et Rust
demandent une approbation. Pour cet exercice, utilisez uniquement des outils fiables et non destructifs.
Les extraits pédagogiques ci-dessous n'incluent pas tous ces vérifications d'approbation ; utilisez les
solutions complètes liées plutôt que de copier un extrait sans garde-fous.
Les invites, les définitions d'outils et, dans certains exemples, les résultats des outils sont envoyés au
fournisseur du modèle. N'utilisez pas de données sensibles et vérifiez ses conditions et ses coûts.

## Vue d'ensemble

Découvrez comment un client présente les outils du serveur à un modèle et traite un appel
d'outil suggéré.

## Objectifs d'apprentissage

À la fin de cette leçon, vous serez en mesure de :

- Créer un client avec un LLM.
- Interagir de manière transparente avec un serveur MCP à l'aide d'un LLM.
- Offrir une meilleure expérience utilisateur final côté client.

## Approche

Voici comment le client interagira avec le serveur :

1. Se connecter au serveur et répertorier ses outils et leurs schémas d'entrée.
1. Envoyer une requête utilisateur et les définitions d'outils au modèle.
1. Si le modèle suggère un appel d'outil, envoyer cet appel au serveur.
1. Examiner le résultat renvoyé par le serveur.

## Exercice : créer un client avec un LLM

Dans cet exercice, nous allons apprendre à ajouter un LLM à notre client.
Choisissez un langage et suivez le guide de solution correspondant pour les dépendances,
les commandes, le comportement attendu et le dépannage. Les extraits illustrent
chaque étape ; ils ne constituent pas tous des programmes autonomes.

### Configurer votre fournisseur de modèles

Les exemples TypeScript, .NET et Rust utilisent Microsoft Foundry. L'
[exemple Python](./solution/python/README.md) utilise un fournisseur compatible avec OpenAI,
et l'exemple Java ci-dessous utilise MiniMax. Configurez uniquement le
fournisseur nécessaire au langage que vous avez choisi.

Pour TypeScript, .NET ou Rust, créez une ressource Microsoft Foundry,
déployez un modèle actif tel que `gpt-5.1` et définissez ces variables d'environnement :

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

Utilisez le nom du déploiement dans les appels API. Il peut différer du nom du modèle
sous-jacent. Consultez le
[calendrier de retrait des modèles Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
avant de choisir un modèle.

GitHub Models a été retiré le 30 juillet 2026.

### -1- Se connecter au serveur

Commençons par créer notre client :

#### TypeScript

Utilisez la [solution TypeScript exécutable](solution/typescript/README.md) avec Node.js 26.14.0. Elle utilise `@modelcontextprotocol/client@2.4.0` et impose la découverte moderne :

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

Suivez le [guide de solution Python](./solution/python/README.md) pour installer
les dépendances, configurer le fournisseur et exécuter le client complet.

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

Dans le code précédent, nous avons :

- Importé les bibliothèques nécessaires pour MCP
- Créé un client

#### .NET

Utilisez le [guide de solution .NET](./solution/dotnet/README.md) pour générer le
serveur et le client avant d'exécuter l'exemple.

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

Démarrez le serveur calculatrice comme décrit dans le
[guide de solution Java](./solution/java/README.md).

Tout d'abord, vous devez ajouter les dépendances LangChain4j à votre fichier `pom.xml`. Ajoutez ces dépendances pour activer l'intégration MCP et l'API MiniMax compatible avec OpenAI :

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

Définissez votre clé API MiniMax et, facultativement, le point de terminaison et le modèle.
Le modèle par défaut est `MiniMax-M3.1-Flash` ; utilisez `MiniMax-M3` pour l'autre
modèle actuel. Les valeurs explicites héritées ou personnalisées de `MINIMAX_MODEL_ID` sont transmises
telles quelles ; leur disponibilité dépend de votre point de terminaison. Si `OPENAI_BASE_URL`
n'est pas défini, `MINIMAX_REGION` prend en charge `global_en` et `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

Pour sélectionner le point de terminaison par région à la place, omettez `OPENAI_BASE_URL` :

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

Créez ensuite votre classe de client Java :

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

Dans le code précédent, nous avons :

- **Ajouté les dépendances LangChain4j** : nécessaires à l'intégration MCP et à l'API MiniMax compatible avec OpenAI
- **Importé les bibliothèques LangChain4j** : pour l'intégration MCP et les fonctionnalités de modèle de conversation OpenAI
- **Créé un `ChatModel`** : configuré pour utiliser MiniMax avec votre clé API MiniMax, votre point de terminaison et un ID de modèle pris en charge
- **Configuré le transport HTTP** : connexion au serveur MCP à `http://127.0.0.1:8080/mcp` à l'aide de Streamable HTTP.
- **Créé un client MCP** : qui gérera la communication avec le serveur
- **Utilisé la prise en charge MCP intégrée de LangChain4j** : qui simplifie l'intégration entre les LLM et les serveurs MCP

#### Rust

La [solution Rust](./solution/rust/README.md) incluse lance
l'[exemple Rust first-server](../01-first-server/solution/rust/README.md) comme
processus enfant. Son projet contient déjà ces dépendances :

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> Il n'existe pas de bibliothèque Rust officielle pour OpenAI ; toutefois, le paquet `async-openai` est une [bibliothèque maintenue par la communauté](https://docs.rs/async-openai/latest/async_openai/) couramment utilisée.

Ouvrez le fichier `src/main.rs` et remplacez son contenu par le code suivant :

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

Ce code configure une application Rust qui se connecte à un serveur MCP et à un
déploiement de modèle Microsoft Foundry pour les interactions avec un LLM.

> [!IMPORTANT]
> Définissez `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY` et
> `AZURE_OPENAI_DEPLOYMENT` avant d'exécuter l'application.

Parfait, pour l'étape suivante, répertorions les capacités du serveur.

### -2- Répertorier les capacités du serveur

Nous allons maintenant nous connecter au serveur et demander ses capacités :

#### TypeScript

Récupérez les schémas complets des outils. N'envoyez pas uniquement leur `properties` au modèle :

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

Voici ce que nous avons ajouté :

- Répertorié les ressources et les outils, puis les avons affichés. Pour les outils, nous répertorions aussi `input_schema` (le `inputSchema` de l'outil dans le protocole MCP), que nous utiliserons plus tard.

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

Dans le code précédent, nous avons :

- Répertorié les outils disponibles sur le serveur MCP
- Répertorié, pour chaque outil, son nom, sa description et son schéma. Nous utiliserons bientôt ce dernier pour appeler les outils.

#### Java

Cet extrait pédagogique ne demande pas d'approbation. La
[solution Java](./solution/java/README.md) encapsule le fournisseur pour exiger
une approbation avant d'exécuter un outil suggéré par le modèle.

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

Dans le code précédent, nous avons :

- Créé un `McpToolProvider` qui découvre et enregistre automatiquement tous les outils du serveur MCP
- Le fournisseur d'outils gère en interne la conversion entre les schémas des outils MCP et le format d'outil de LangChain4j
- Cette approche abstrait le processus manuel de répertorier et de convertir les outils

#### Rust

La récupération des outils du serveur MCP s'effectue à l'aide de la méthode `list_tools`. Dans votre fonction `main`, après avoir configuré le client MCP, ajoutez le code suivant :

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -3- Convertir les capacités du serveur en outils LLM

Après avoir répertorié les capacités du serveur, l'étape suivante consiste à les convertir dans un format compréhensible par le LLM. Une fois cela fait, nous pouvons fournir ces capacités comme outils à notre LLM.

#### TypeScript

Transmettez le `inputSchema` MCP complet comme `parameters` de la fonction de modèle. Conservez `type`, `properties`, `required` et toutes les contraintes imbriquées :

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

1. Commençons par créer la fonction de conversion suivante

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

    Dans la fonction ci-dessus, `convert_to_llm_tools`, nous prenons une réponse d'outil MCP et la convertissons dans un format compréhensible par le LLM.

2. Ensuite, mettons à jour le code de notre client pour utiliser cette fonction, comme suit :

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    Ici, nous ajoutons un appel à `convert_to_llm_tool` pour convertir la réponse de l'outil MCP en un format que nous pourrons transmettre au LLM plus tard.

#### .NET

1. Ajoutons du code pour convertir la réponse de l'outil MCP en un format compréhensible par le LLM

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

Dans le code précédent, nous avons :

- Créé une fonction `ConvertFrom` qui prend un nom, une description et un schéma d'entrée.
- Créé un `ChatTool` OpenAI à partir du schéma JSON de l'outil MCP.

2. Voyons comment mettre à jour du code existant pour tirer parti de cette fonction :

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

Dans le code précédent, nous avons :

- Mis à jour la fonction pour convertir la réponse de l'outil MCP en outil LLM. Voici le code que nous avons ajouté :

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

Transmettez le `Tool.JsonSchema` complet à `ConvertFrom`, y compris `type`, `properties` et `required`. Ne transmettre que `properties` fait perdre les contraintes de validation. Le dispositif de test du modèle local vérifie ce schéma complet.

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

Dans le code précédent, nous avons :

- Défini une interface `Bot` simple pour les interactions en langage naturel
- Utilisé `AiServices` de LangChain4j pour lier automatiquement le LLM au fournisseur d'outils MCP
- Le framework gère automatiquement la conversion des schémas d'outils et les appels de fonctions en arrière-plan
- Cette approche élimine la conversion manuelle des outils : LangChain4j prend en charge toute la complexité de conversion des outils MCP au format compatible avec les LLM

#### Rust

Pour convertir la réponse de l'outil MCP en un format compréhensible par le LLM, nous allons ajouter une fonction auxiliaire qui met en forme la liste des outils. Ajoutez le code suivant à votre fichier `main.rs`, sous la fonction `main`. Elle sera appelée lors des requêtes au LLM :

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

Parfait, nous ne sommes pas encore prêts à traiter les requêtes utilisateur ; occupons-nous donc de cela.

### -4- Traiter une requête d'invite utilisateur

Dans cette partie du code, nous traiterons les requêtes utilisateur.

#### TypeScript

La [solution TypeScript](./solution/typescript/README.md) valide les arguments fournis par le modèle et demande
une approbation. L'extrait pédagogique suivant
appelle les outils automatiquement ; ne l'utilisez pas avec des outils ayant des effets secondaires. Exécutez
`npm test` pour un dispositif de test de modèle local ; les appels Azure OpenAI en direct nécessitent
des identifiants et ne sont pas couverts par ce test.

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

1. Ajoutons les importations nécessaires pour appeler un LLM

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. Ajoutons ensuite la fonction qui appellera le LLM. Cet extrait pédagogique
    exécute les appels automatiquement ; la
    [solution Python](./solution/python/README.md) exige une approbation à la place.
    Cet exemple utilise le modèle actif
    `gpt-5.1`. Consultez le
    [calendrier de retrait des modèles Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    lors du choix d'un modèle pour votre application.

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

    Dans le code précédent, nous avons :

    - Nous avons transmis nos fonctions, que nous avons trouvées sur le serveur MCP et converties, au LLM.
    - Nous avons ensuite appelé le LLM avec ces fonctions.
    - Ensuite, nous examinons le résultat pour voir quelles fonctions appeler, le cas échéant.
    - Enfin, nous transmettons un tableau de fonctions à appeler.

3. Dernière étape, mettons à jour notre code principal :

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    Voilà, c'était la dernière étape. Dans le code ci-dessus, nous :

    - Appelons un outil MCP via `call_tool` à l'aide d'une fonction que le LLM a déterminé devoir appeler en fonction de notre prompt.
    - Affichons le résultat de l'appel à l'outil du serveur MCP.

#### .NET

Les fragments pédagogiques suivants exécutent les outils proposés sans approbation.
Utilisez la [solution .NET](./solution/dotnet/README.md) pour examiner et approuver
le nom de l'outil et ses arguments avant l'exécution.

1. Voyons un exemple de code pour envoyer une requête de prompt à un LLM :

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

    Dans le code précédent, nous avons :

    - Récupéré les outils du serveur MCP, `var tools = await GetMcpTools()`.
    - Défini un prompt utilisateur `userMessage`.
    - Construit un objet d'options spécifiant le modèle et les outils.
    - Envoyé une requête au LLM.

2. Dernière étape, voyons si le LLM estime que nous devrions appeler une fonction :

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

    Dans le code précédent, nous avons :

    - Parcouru une liste d'appels de fonction.
    - Pour chaque appel d'outil, extrait le nom et les arguments, puis appelé l'outil sur le serveur MCP à l'aide du client MCP. Enfin, nous affichons les résultats.

Voici le code complet :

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

Dans le code précédent, nous avons :

- Utilisé des prompts en langage naturel simples pour interagir avec les outils du serveur MCP
- Le framework LangChain4j gère automatiquement :
  - La conversion des prompts utilisateur en appels d'outils lorsque nécessaire
  - L'appel des outils MCP appropriés en fonction de la décision du LLM
  - La gestion du flux de conversation entre le LLM et le serveur MCP
- La méthode `bot.chat()` renvoie des réponses en langage naturel pouvant inclure les résultats d'exécution d'outils MCP
- Cette approche offre une expérience utilisateur fluide, sans que les utilisateurs aient besoin de connaître l'implémentation MCP sous-jacente

Pour consulter le client complet, y compris l'interface `Bot`, consultez le
[guide de la solution Java](./solution/java/README.md).

#### Rust

C'est ici que se déroule la majeure partie du travail. Nous appelons le LLM avec le prompt utilisateur initial, puis traitons la réponse pour voir si des outils doivent être appelés. Si c'est le cas, nous appelons ces outils et poursuivons la conversation avec le LLM jusqu'à ce qu'aucun autre appel d'outil ne soit nécessaire et que nous obtenions une réponse finale.

Le fragment pédagogique suivant exécute les outils proposés sans approbation.
Utilisez la [solution Rust](./solution/rust/README.md) pour examiner et approuver
le nom de l'outil et ses arguments avant l'exécution.

Nous allons effectuer plusieurs appels au LLM. Définissons donc une fonction qui les prendra en charge. Ajoutez la fonction suivante à votre fichier `main.rs` :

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

Cette fonction prend le client LLM, une liste de messages (y compris le prompt utilisateur) et les outils du serveur MCP, puis envoie une requête au LLM et renvoie la réponse.

La réponse du LLM contiendra un tableau de `choices`. Nous devrons traiter le résultat pour voir si des `tool_calls` sont présents. Cela nous indique que le LLM demande l'appel d'un outil spécifique avec des arguments. Ajoutez le code suivant à la fin de votre fichier `main.rs` pour définir une fonction qui traitera la réponse du LLM :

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

Si des `tool_calls` sont présents, cette fonction extrait les informations de l'outil, appelle le serveur MCP avec la requête de l'outil et ajoute les résultats aux messages de la conversation. Elle poursuit ensuite la conversation avec le LLM et met à jour les messages avec la réponse de l'assistant et les résultats de l'appel à l'outil.

Pour extraire les informations d'appel d'outil renvoyées par le LLM pour les appels MCP, nous allons ajouter une autre fonction utilitaire afin d'extraire tout ce qui est nécessaire pour effectuer l'appel. Ajoutez le code suivant à la fin de votre fichier `main.rs` :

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

Une fois tous les éléments en place, nous pouvons traiter le prompt utilisateur initial et appeler le LLM. Modifiez votre fonction `main` pour y inclure le code suivant :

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

Cela interrogera le LLM avec le prompt utilisateur initial, qui lui demande de calculer la somme de deux nombres, puis traitera la réponse pour gérer dynamiquement les appels d'outils.

Bravo, vous avez réussi !

## Exercice

Reprenez le code de l'exercice et développez le serveur en y ajoutant d'autres outils. Créez ensuite un client avec un LLM, comme dans l'exercice, et testez-le avec différents prompts pour vous assurer que tous les outils de votre serveur sont appelés dynamiquement. Cette façon de créer un client offre une excellente expérience à l'utilisateur final, qui peut utiliser des prompts plutôt que des commandes client précises, sans même savoir qu'un serveur MCP est appelé.

## Solution

[Solution](./solution/README.md)

## Points clés à retenir

- L'ajout d'un LLM à votre client offre aux utilisateurs une meilleure façon d'interagir avec les serveurs MCP.
- Vous devez convertir la réponse du serveur MCP en un format que le LLM peut comprendre.

## Vérifiez votre compréhension

Le modèle exécute-t-il directement l'outil MCP ? Non. Le client reçoit le
choix d'outil du modèle et appelle le serveur. Certains clients renvoient le résultat au
modèle ; les exemples TypeScript et .NET l'affichent plutôt.

## Exemples

- [Calculatrice Java](../samples/java/calculator/README.md)
- [Calculatrice .NET](../../../../03-GettingStarted/samples/csharp)
- [Calculatrice JavaScript](../samples/javascript/README.md)
- [Calculatrice TypeScript](../samples/typescript/README.md)
- [Calculatrice Python](../../../../03-GettingStarted/samples/python)
- [Calculatrice Rust](../../../../03-GettingStarted/samples/rust)

## Ressources supplémentaires

## Étape suivante

- Suivant : [Utiliser un serveur avec Visual Studio Code](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->