# Créer un client

Cette leçon porte sur [la spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Débutant. **Durée estimée:** 45 à 90 minutes, hors configuration.
**Prérequis:** [Votre premier serveur](../01-first-server/README.md).

**Parcours:** [Précédent : Premier serveur](../01-first-server/README.md) |
[Suivant : Client avec un LLM](../03-llm-client/README.md).

Les clients sont des applications personnalisées ou des scripts qui communiquent directement avec un serveur MCP pour demander des ressources, des outils et des prompts. Contrairement à l’outil d’inspection, qui fournit une interface graphique pour interagir avec le serveur, écrire votre propre client permet des interactions programmatiques et automatisées. Les développeurs peuvent ainsi intégrer les fonctionnalités MCP à leurs propres flux de travail, automatiser des tâches et créer des solutions personnalisées adaptées à des besoins précis.

## Présentation

Cette leçon présente le concept de client dans l’écosystème du protocole de contexte de modèle (MCP) . Vous apprendrez à écrire votre propre client et à le connecter à un serveur MCP.

## Objectifs d’apprentissage

À la fin de cette leçon, vous serez capable de :

- Comprendre ce qu’un client peut faire.
- Écrire votre propre client.
- Connecter le client à un serveur MCP et le tester afin de vérifier que ce dernier fonctionne comme prévu.

## Que faut-il pour écrire un client ?

Pour écrire un client, vous devrez procéder comme suit :

- **Importer les bibliothèques appropriées**. Vous utiliserez la même bibliothèque qu’auparavant, mais des constructions différentes.
- **Instancier un client**. Il faudra créer une instance de client et la connecter à la méthode de transport choisie.
- **Choisir les ressources à répertorier**. Votre serveur MCP comprend des ressources, des outils et des prompts ; vous devez choisir lesquels répertorier.
- **Intégrer le client à une application hôte**. Une fois que vous connaissez les fonctionnalités du serveur, vous devez les intégrer à votre application hôte afin que la fonctionnalité correspondante du serveur soit appelée lorsqu’un utilisateur saisit un prompt ou une autre commande.

Maintenant que nous comprenons dans les grandes lignes ce que nous allons faire, examinons un exemple.

### Quelle requête vient en premier ?

Dans `2026-07-28` il n’y a ni `initialize` négociation ni premier appel obligatoire.
Chaque requête contient sa version du protocole et les capacités du client dans `_meta`,
les deux peuvent donc être des premières requêtes valides :

| Première requête | Quand un client la choisit | Réponse du serveur |
| --- | --- | --- |
| `server/discover` | Il veut connaître les versions prises en charge et les capacités du serveur avant toute autre action. | `supportedVersions`, les capacités et les informations du serveur. |
| `tools/list` (ou toute autre requête ordinaire) | Il connaît déjà la version qu’il souhaite utiliser. | Le résultat ordinaire, ou `-32022` avec les versions prises en charge si la version est incorrecte. |

Les serveurs DOIVENT implémenter `server/discover`; les clients PEUVENT l’appeler. Plusieurs des
exemples ci-dessous commencent par la découverte ; c’est un choix fait par ces clients, et non une
règle du protocole. L’étape `first-request-without-discovery` dans la
[transcription filaire 3.17](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) prouve que
l’autre ordre fonctionne avec un véritable serveur.

Pour vous exercer en option avec du code local et des autorisations de processus, essayez l’
[exercice de recherche de code en Python avec stdio](./solution/python/code-lookup/README.md).
Il utilise un dépôt temporaire et ne nécessite ni modèle ni compte cloud.

### Exemple de client

Examinons cet exemple de client :

### TypeScript

Ce client complet s’exécute depuis `solution/typescript` après `npm ci` et `npm run build`:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const transport = new StdioClientTransport({
  command: "node",
  args: ["./build/index.js"]
});

const client = new Client(
  {
    name: "example-client",
    version: "1.0.0"
  },
  { versionNegotiation: { mode: { pin: "2026-07-28" } } }
);

await client.connect(transport);

// List prompts
const prompts = await client.listPrompts();

// Get a prompt
const prompt = await client.getPrompt({
  name: "review-code",
  arguments: {
    code: "console.log(\"hello\");"
  }
});

console.log("Prompt: ", prompt.messages[0].content);

// List resources
const resources = await client.listResources();
for(let resource in resources.resources) {
  console.log("Resource: ", resource);
}

// List resource templates
const templates = await client.listResourceTemplates();
for(let template of templates.resourceTemplates) {
  console.log("Resource template: ", template.name);
}

// Read a resource
const resource = await client.readResource({
  uri: "greeting://hello"
});
const content = resource.contents[0];
console.log("Resource: ", "text" in content ? content.text : content.blob);

// Call a tool
const result = await client.callTool({
  name: "add",
  arguments: {
    a: 1,
    b: 8
  }
});

console.log("Tool result: ", result);

await client.close();
```

La boucle du client fourni `for...in` affiche des index de ressources, et non les noms des ressources. Elle n’affiche aucun index de ressource lorsque le serveur ne répertorie aucune ressource concrète ; les modèles sont répertoriés séparément.
noms. Il n’affiche aucun index de ressource lorsque le serveur ne répertorie aucune ressource concrète ; les modèles sont répertoriés séparément.
ressources ; les modèles sont répertoriés séparément.

## Exercice : écrire un client

Comme indiqué plus haut, prenons le temps d’expliquer le code et, si vous le souhaitez, n’hésitez pas à coder en même temps.
Choisissez un langage. Les extraits suivants s’appuient les uns sur les autres ; pour Python,
placez les extraits de déclaration et d’invocation dans le bloc connecté `async with`
avant sa fermeture. Les solutions associées fournissent des fichiers complets.

### -1- Importer les bibliothèques

Importez les bibliothèques du client et du transport. Avec **stdio**, un client lance un
serveur local et échange des messages par son entrée et sa sortie standard.
Pour un serveur hébergé séparément, consultez
[Streamable HTTP](../06-http-streaming/README.md). L’ancien transport HTTP+SSE
est obsolète ; ne l’utilisez pas pour de nouvelles implémentations.

#### TypeScript

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";
```

#### Python

```python
from mcp import Client, StdioServerParameters
```

#### .NET

```csharp
using Microsoft.Extensions.Configuration;
using Microsoft.Extensions.Hosting;
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;
```

#### Java

Pour Java, vous allez créer un client qui se connecte au serveur MCP de l’exercice précédent. En reprenant la même structure de projet Java Spring Boot que dans [Bien démarrer avec le serveur MCP](../../../../03-GettingStarted/01-first-server/solution/java), créez une nouvelle classe Java appelée `SDKClient` dans le dossier `src/main/java/com/microsoft/mcp/sample/client/` et ajoutez les imports suivants :

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

Vous devrez ajouter les dépendances suivantes à votre fichier `Cargo.toml` .

```toml
[package]
name = "calculator-client"
version = "0.1.0"
edition = "2024"

[dependencies]
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

Vous pouvez ensuite importer les bibliothèques nécessaires dans le code de votre client.

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

Passons à l’instanciation.

### -2- Instancier le client et le transport

Nous devons créer une instance du transport ainsi qu’une instance de notre client :

#### TypeScript

Verrouillez explicitement la révision. `connect()` effectue `server/discover`; si un serveur ne propose pas cette version, l’opération échoue au lieu de revenir silencieusement à une version antérieure.

```typescript
const transport = new StdioClientTransport({
  command: "node",
  args: ["./build/index.js"]
});

const client = new Client(
  {
    name: "example-client",
    version: "1.0.0"
  },
  { versionNegotiation: { mode: { pin: "2026-07-28" } } }
);

await client.connect(transport);
```

#### Python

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

Dans cet exemple, `StdioServerParameters` identifie le processus du serveur.
`main` connecte le client, envoie une requête de découverte, valide la réponse,
et adopte les capacités annoncées par le serveur. Le point d’entrée s’exécute `main`
avec `asyncio.run`.

#### .NET

```csharp
using Microsoft.Extensions.Configuration;
using Microsoft.Extensions.Hosting;
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;

var builder = Host.CreateApplicationBuilder(args);

builder.Configuration
    .AddEnvironmentVariables()
    .AddUserSecrets<Program>();

var clientTransport = new StdioClientTransport(new()
{
    Name = "Demo Server",
    Command = Environment.GetEnvironmentVariable("DOTNET_HOST_PATH") ?? "dotnet",
    Arguments = [Path.GetFullPath(Path.Combine(AppContext.BaseDirectory,
        "../../../../server/bin/Debug/net10.0/server.dll"))],
    InheritEnvironmentVariables = false,
    EnvironmentVariables = new Dictionary<string, string?>
    {
        ["DOTNET_ROOT"] = Environment.GetEnvironmentVariable("DOTNET_ROOT")
    },
});

await using var mcpClient = await McpClient.CreateAsync(clientTransport,
    new McpClientOptions { ProtocolVersion = "2026-07-28" });
```

Dans le code précédent, nous avons :

- Importé les bibliothèques nécessaires.
- Créé un transport stdio et un client `mcpClient`. Ce dernier nous servira à répertorier et à invoquer les fonctionnalités du serveur MCP.

L’argument pointe vers une DLL compilée du serveur. Compilez le projet serveur voisin
[du serveur](./solution/server/README.md) avant d’exécuter ce client.

#### Java

```java
public class SDKClient {
    
    public static void main(String[] args) {
        var transport = HttpClientMcpTransport.builder("http://127.0.0.1:8080/mcp").build();
        new SDKClient(transport).run();
    }
    
    private final McpClientTransport transport;

    public SDKClient(McpClientTransport transport) {
        this.transport = transport;
    }

    public void run() {
        var client = McpClient.sync(this.transport).build();
        System.out.println("Server = " + client.discover());
        
        // Your client logic goes here
    }
}
```

Dans le code précédent, nous avons :

- Créé une méthode main qui configure un transport Streamable HTTP pointant vers `http://localhost:8080`; il communique avec le point de terminaison MCP par défaut du serveur, `/mcp`.
- Créé une classe client qui reçoit le transport en paramètre de constructeur.
- Créez un client synchrone à partir du package `io.modelcontextprotocol.modern` du SDK officiel et effectuez la découverte `2026-07-28`.
- Utilisez `HttpClientMcpTransport` pour Streamable HTTP par requête, sans initialisation héritée ni sessions de protocole.

#### Rust

Le client Rust fourni lance le serveur depuis `03-GettingStarted/01-first-server/solution/rust`. Il utilise la découverte avec `2026-07-28` comme unique version préférée.

```rust
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let server_dir = std::path::Path::new(env!("CARGO_MANIFEST_DIR"))
        .join("../../../01-first-server/solution/rust");

    let client = ClientConfig::default()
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

    // Discovery has completed; later requests carry their own protocol context.

    // TODO: List tools

    // TODO: Call add tool with arguments = {"a": 3, "b": 2}

    client.cancel().await?;
    Ok(())
}
```

### -3- Répertorier les fonctionnalités du serveur

Nous avons maintenant un client qui peut se connecter lorsque le programme est exécuté. Cependant, il ne répertorie pas réellement ses fonctionnalités ; voyons donc comment faire :

#### TypeScript

Inspectez les fonctionnalités annoncées par le serveur :

```typescript
const tools = await client.listTools();
const resources = await client.listResources();
const templates = await client.listResourceTemplates();
const prompts = await client.listPrompts();
```

#### Python

```python
# Inside the connected Client block:
resources = await client.list_resources()
print([str(resource.uri) for resource in resources.resources])
tools = await client.list_tools()
print([tool.name for tool in tools.tools])
templates = await client.list_resource_templates()
print([template.uri_template for template in templates.resource_templates])
```

Nous répertorions ici les ressources disponibles, `list_resources()` ainsi que les outils, `list_tools` puis nous les affichons.

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

Voici un exemple de répertoriage des outils du serveur. Nous affichons ensuite le nom de chaque outil.

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

Dans le code précédent, nous avons :

- Appelé `client.tools().list()` pour obtenir les outils du serveur.
- Reçu un `ListToolsResult` qui contient des informations sur tous les outils, notamment leurs noms, descriptions et schémas d’entrée.

Le protocole ne définit plus `ping`. Pour vérifier la prise en charge des versions ou les capacités, appelez `server/discover`.

Très bien, nous avons maintenant récupéré toutes les fonctionnalités. Mais alors, quand les utilise-t-on ? Ce client est assez simple, en ce sens qu’il faut appeler explicitement les fonctionnalités au moment où l’on souhaite les utiliser. Dans le prochain chapitre, nous créerons un client plus évolué qui aura accès à son propre grand modèle de langage, ou LLM. Pour l’instant, voyons comment invoquer les fonctionnalités du serveur :

#### Rust

Dans la fonction `main` , après avoir connecté le client, lisez les informations du serveur et répertoriez certaines de ses fonctionnalités. Il n’y a pas de `initialize` négociation ; chaque requête contient ses propres métadonnées de protocole.

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -4- Invoquer des fonctionnalités

Pour invoquer les fonctionnalités, nous devons veiller à spécifier les bons arguments et, dans certains cas, le nom de l’élément que nous voulons invoquer.

#### TypeScript

Lisez le message d’accueil, récupérez le prompt de révision et appelez l’addition :

```typescript
const resource = await client.readResource({ uri: "greeting://Ada" });
const prompt = await client.getPrompt({ name: "review-code", arguments: { code: "const x = 1;" } });
const result = await client.callTool({ name: "add", arguments: { a: 1, b: 8 } });
console.log(resource.contents, prompt.messages, result.content);
await client.close();
```

#### Python

```python
from mcp.types import TextResourceContents

resource = await client.read_resource("greeting://World")
for content in resource.contents:
    if isinstance(content, TextResourceContents):
        print(content.text)
result = await client.call_tool("add", {"a": 1, "b": 7})
if result.is_error:
    raise RuntimeError(str(result.content))
print(result.structured_content)
```

Dans le code précédent, nous avons :

- Appelé une ressource nommée `greeting` à l’aide de `read_resource`.
- Invoqué un outil nommé `add` à l’aide de `call_tool`.

#### .NET

1. Ajoutons du code pour appeler un outil :

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. Pour afficher le résultat, voici du code permettant de le traiter :

  ```csharp
  Console.WriteLine("Result: " + ((TextContentBlock)result.Content[0]).Text);
  // Result: Sum 4
  ```

#### Java

```java
// Call various calculator tools
CallToolResult resultAdd = client.tool("add").arguments(Map.of("a", 5.0, "b", 3.0)).call();
System.out.println("Add Result = " + resultAdd);

CallToolResult resultSubtract = client.tool("subtract").arguments(Map.of("a", 10.0, "b", 4.0)).call();
System.out.println("Subtract Result = " + resultSubtract);

CallToolResult resultMultiply = client.tool("multiply").arguments(Map.of("a", 6.0, "b", 7.0)).call();
System.out.println("Multiply Result = " + resultMultiply);

CallToolResult resultDivide = client.tool("divide").arguments(Map.of("a", 20.0, "b", 4.0)).call();
System.out.println("Divide Result = " + resultDivide);

CallToolResult resultHelp = client.tool("help").arguments(Map.of()).call();
System.out.println("Help = " + resultHelp);
```

Dans le code précédent, nous avons :

- Appelé les outils de calcul à l’aide du `client.tool(...).arguments(...).call()` builder moderne du SDK.
- Chaque appel d’outil spécifie le nom de l’outil et un `Map` ensemble d’arguments requis par cet outil.
- Les outils du serveur attendent des noms de paramètres précis (comme « a » et « b » pour les opérations mathématiques).
- Les résultats sont renvoyés sous forme d’objets `CallToolResult` contenant la réponse du serveur.

#### Rust

```rust
// Call add tool with arguments = {"a": 3, "b": 2}
let a = 3;
let b = 2;
let tool_result = client
    .call_tool(
        CallToolRequestParams::new("add").with_arguments(
            serde_json::json!({ "a": a, "b": b })
                .as_object()
                .cloned()
                .unwrap_or_default(),
        ),
    )
    .await?;
println!("Result of {:?} + {:?}: {:?}", a, b, tool_result);
```

### -5- Exécuter le client

Pour exécuter le client, saisissez la commande suivante dans le terminal :

#### TypeScript

Depuis `solution/typescript`, exécutez :

```sh
npm ci
npm run build
npm run client
```

Le client démarre son serveur voisin `build/index.js` ; il n’est pas nécessaire d’ouvrir un terminal distinct pour le serveur.

#### Python

Depuis `solution/python`, suivez les instructions de configuration
[de la configuration](./solution/python/README.md), puis exécutez :

```sh
python client.py
```

#### .NET

Compilez le projet serveur voisin [du serveur](./solution/server/README.md), puis exécutez
le client depuis `solution/dotnet`:

```sh
dotnet run
```

#### Java

Vérifiez d’abord que votre serveur MCP est en cours d’exécution sur `http://localhost:8080`. Exécutez ensuite le client :

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

Vous pouvez également exécuter le projet client complet fourni dans le dossier de solution `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

Depuis `solution/rust`, suivez le guide de configuration
[de Rust](./solution/rust/README.md), puis exécutez :

```bash
cargo fmt
cargo run
```

## Devoir

Dans ce devoir, vous mettrez en pratique ce que vous avez appris sur la création d’un client, en créant votre propre client.

Voici un serveur que vous pouvez appeler depuis le code de votre client. Voyez si vous pouvez ajouter des fonctionnalités au serveur pour le rendre plus intéressant.

### TypeScript

Utilisez ce serveur pour le devoir. Ajoutez un autre outil, puis étendez le client à version verrouillée pour l’appeler :

```typescript
import { McpServer, ResourceTemplate } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
const server = new McpServer({
  name: "Demo",
  version: "1.0.0"
});

// Add an addition tool
server.registerTool("add",
  { inputSchema: z.object({ a: z.number(), b: z.number() }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

// Add a dynamic greeting resource
server.registerResource(
  "greeting",
  new ResourceTemplate("greeting://{name}", { list: undefined }),
  { mimeType: "text/plain" },
  async (uri, { name }) => ({
    contents: [{
      uri: uri.href,
      text: `Hello, ${name}!`
    }]
  })
);

server.registerPrompt(
  "review-code",
  { argsSchema: z.object({ code: z.string() }) },
  ({ code }) => ({
    messages: [{
      role: "user",
      content: {
        type: "text",
        text: `Please review this code:\n\n${code}`
      }
    }]
  })
);

return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
```

### Python

```python
# server.py
from mcp.server import MCPServer

# Create an MCP server
mcp = MCPServer("Demo")


# Add an addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b


# Add a dynamic greeting resource
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"


if __name__ == "__main__":
    mcp.run()
```

### .NET

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(consoleLogOptions =>
{
    // Configure all logs to go to stderr
    consoleLogOptions.LogToStandardErrorThreshold = LogLevel.Trace;
});

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithToolsFromAssembly();
await builder.Build().RunAsync();

[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

Consultez les exemples officiels pour ajouter des [prompts](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) et des [ressources](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

Consultez également ce lien pour savoir comment invoquer des [prompts et des ressources](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

Dans la [section précédente](../../../../03-GettingStarted/01-first-server), vous avez appris à créer un serveur MCP simple avec Rust. Vous pouvez poursuivre à partir de là ou consulter ce lien pour découvrir d’autres exemples de serveurs MCP basés sur Rust : [Exemples de serveurs MCP](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## Solution

Le **dossier de solution** contient des clients propres à chaque langage. Certains lancent un
serveur local, tandis que le client Java se connecte à un serveur exécuté séparément.
Les fonctionnalités et la configuration varient ; suivez le README correspondant à votre langage.

### 📁 Structure de la solution

Choisissez un langage dans l’ [index des solutions](./solution/README.md). Chaque solution
a ses propres fichiers de projet et son guide de configuration. Le répertoire `solution/server` directory
contient un serveur .NET supplémentaire.

### 🚀 Contenu de chaque solution

Chaque solution propre à un langage comprend un projet ou un script, ainsi qu’un fichier README
qui contient les instructions de configuration et d’exécution.

### 📖 Utiliser les solutions

Suivez le README du langage choisi pour installer les dépendances, compiler et exécuter
le client. **Exemple de sortie TypeScript** comprend un objet prompt et un message d’accueil
un modèle, le texte de la ressource et un résultat d’outil. Par exemple :

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

Pour consulter la documentation complète et des instructions détaillées, voir : **[📖 Documentation de la solution](./solution/README.md)**

## 🎯 Exemples complets

Ces exemples autonomes illustrent différentes opérations des clients. Ils ne
mettent pas tous en œuvre les mêmes fonctionnalités et n’utilisent pas tous le même transport.

### Exemples complets disponibles

| Langue | Fichier | Description |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | Client Java utilisant HTTP Streamable |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | Client C complet# utilisant le transport stdio avec démarrage automatique du serveur |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | Client TypeScript illustrant des outils, une ressource et une invite |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | Client Python asynchrone qui suit les curseurs de pagination pour répertorier tous les outils disponibles |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | Client Rust actuel utilisant Tokio pour les opérations asynchrones |

**Ce qui l’a remplacé:** La liste Rust en double a été supprimée, car elle utilisait
l’ancien cycle de vie et un chemin inexistant vers un serveur frère. Utilisez la solution Rust exécutable
[Solution Rust](./solution/rust/README.md), qui sélectionne la découverte moderne.
Consultez le [journal des modifications du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
pour connaître la poignée de main supprimée.

### Premiers pas avec les exemples complets

1. **Choisissez votre langage préféré** dans le tableau ci-dessus
2. **Consultez le fichier d’exemple complet** pour comprendre l’implémentation dans son ensemble
3. **Exécutez l’exemple** avec [`complete_examples.md`](./complete_examples.md)
   ou le guide de la solution Rust
4. **Modifiez et étendez** l’exemple selon votre cas d’utilisation

Pour obtenir une documentation détaillée sur l’exécution et la personnalisation de ces exemples, voir : **[📖 Documentation sur les exemples complets](./complete_examples.md)**

### 💡 Solution ou exemples complets

| **Dossier de la solution** | **Exemples complets** |
|--------------------|--------------------- |
| Structure de projet complète avec fichiers de compilation | Implémentations dans un seul fichier |
| Prêts à l’emploi avec leurs dépendances | Exemples de code ciblés |
| Projet propre au langage | Référence pédagogique |
| Outils propres au langage | Comparaison entre langages |

Les deux approches sont utiles : utilisez le **dossier de la solution** pour les projets complets et les **exemples complets** pour apprendre et comme référence.

## Points essentiels à retenir

Voici les principaux points à retenir de ce chapitre concernant les clients :

- Peuvent servir à la fois à découvrir les fonctionnalités du serveur et à les invoquer.
- Peuvent démarrer un serveur en même temps qu’ils démarrent eux-mêmes (comme dans ce chapitre) mais les clients peuvent également se connecter à des serveurs déjà en cours d’exécution.
- Constituent un excellent moyen de tester les capacités du serveur, en complément d’autres solutions comme Inspector, présenté dans le chapitre précédent.

## Vérifiez votre compréhension

Pourquoi répertorier les outils avant d’en appeler un ? La liste indique au client quels outils sont
disponibles et quelles données d’entrée chacun attend.

## Ressources supplémentaires

- [Créer des clients dans MCP](https://modelcontextprotocol.io/quickstart/client)

## Exemples

- [Calculatrice Java](../samples/java/calculator/README.md)
- [Calculatrice .NET](../../../../03-GettingStarted/samples/csharp)
- [Calculatrice JavaScript](../samples/javascript/README.md)
- [Calculatrice TypeScript](../samples/typescript/README.md)
- [Calculatrice Python](../../../../03-GettingStarted/samples/python)
- [Calculatrice Rust](../../../../03-GettingStarted/samples/rust)

## Et ensuite

- Suivant : [Créer un client avec un LLM](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->