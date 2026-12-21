# Crear un cliente

Esta lección se basa en [la especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Principiante. **Tiempo estimado:** 45–90 minutos, sin incluir la configuración.
**Requisito previo:** [Tu primer servidor](../01-first-server/README.md).

**Itinerario:** [Anterior: Primer servidor](../01-first-server/README.md) |
[Siguiente: Cliente con un LLM](../03-llm-client/README.md).

Los clientes son aplicaciones o scripts personalizados que se comunican directamente con un servidor MCP para solicitar recursos, herramientas y plantillas de indicaciones. A diferencia del uso de la herramienta de inspección, que proporciona una interfaz gráfica para interactuar con el servidor, escribir tu propio cliente permite interacciones programáticas y automatizadas. Esto permite a los desarrolladores integrar las capacidades de MCP en sus propios flujos de trabajo, automatizar tareas y crear soluciones personalizadas para necesidades específicas.

## Descripción general

Esta lección presenta el concepto de clientes dentro del ecosistema del Protocolo de contexto de modelo (MCP) . Aprenderás a escribir tu propio cliente y a conectarlo a un servidor MCP.

## Objetivos de aprendizaje

Al final de esta lección, podrás:

- Entender qué puede hacer un cliente.
- Escribir tu propio cliente.
- Conectar y probar el cliente con un servidor MCP para asegurarte de que este funcione como se espera.

## ¿Qué implica escribir un cliente?

Para escribir un cliente, tendrás que hacer lo siguiente:

- **Importar las bibliotecas adecuadas**. Usarás la misma biblioteca que antes, pero con construcciones diferentes.
- **Crear una instancia del cliente**. Esto implica crear una instancia del cliente y conectarla al método de transporte elegido.
- **Decidir qué recursos enumerar**. Tu servidor MCP incluye recursos, herramientas y plantillas de indicaciones; tendrás que decidir cuáles enumerar.
- **Integrar el cliente en una aplicación anfitriona**. Una vez que conozcas las capacidades del servidor, tendrás que integrarlo en tu aplicación anfitriona para que, cuando un usuario escriba una indicación u otro comando, se invoque la función correspondiente del servidor.

Ahora que entendemos a grandes rasgos lo que vamos a hacer, veamos un ejemplo.

### ¿Qué solicitud va primero?

En `2026-07-28` no hay `initialize` saludo inicial ni llamada inicial obligatoria.
Cada solicitud incluye su versión del protocolo y las capacidades del cliente en `_meta`,
por lo que ambas opciones son válidas como primera solicitud:

| Primera solicitud | Cuándo la elige un cliente | Qué devuelve el servidor |
| --- | --- | --- |
| `server/discover` | Quiere conocer las versiones admitidas y las capacidades del servidor antes de hacer cualquier otra cosa. | `supportedVersions`, las capacidades y la información del servidor. |
| `tools/list` (o cualquier otra solicitud habitual) | Ya sabe qué versión quiere. | El resultado habitual, o `-32022` con las versiones admitidas si la versión no es correcta. |

Los servidores DEBEN implementar `server/discover`; los clientes PUEDEN llamarlo. Varios de los
ejemplos siguientes realizan primero el descubrimiento; es una elección de esos clientes, no una
regla del protocolo. El paso `first-request-without-discovery` de la
[transcripción de intercambio en 3.17](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) demuestra que el
otro orden funciona con un servidor real.

Para practicar opcionalmente con código local y permisos de procesos, prueba el
[ejercicio de búsqueda de código mediante stdio en Python](./solution/python/code-lookup/README.md).
Utiliza un repositorio desechable y no requiere un modelo ni una cuenta en la nube.

### Un cliente de ejemplo

Veamos este cliente de ejemplo:

### TypeScript

Este cliente completo se ejecuta desde `solution/typescript` después de `npm ci` y `npm run build`:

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

El cliente incluido en el repositorio `for...in` imprime índices de recursos, no sus
nombres. No imprime ningún índice de recurso si el servidor no enumera recursos
concretos; las plantillas se enumeran por separado.

## Ejercicio: Escribir un cliente

Como dijimos, vamos a explicar el código con calma; si quieres, puedes ir programándolo a la vez.
Elige un lenguaje. Los siguientes fragmentos se complementan entre sí; para Python,
coloca los fragmentos de enumeración y de invocación dentro del bloque de conexión `async with`
antes de que termine. Las soluciones enlazadas incluyen archivos completos.

### -1- Importar las bibliotecas

Importa las bibliotecas de cliente y de transporte. Con **stdio**, , un cliente inicia un
servidor local e intercambia mensajes a través de su entrada y salida estándar.
Para un servidor alojado por separado, consulta
[HTTP transmisible](../06-http-streaming/README.md). El transporte HTTP+SSE anterior
está obsoleto; no lo uses en implementaciones nuevas.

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

En Java, crearás un cliente que se conecta al servidor MCP del ejercicio anterior. Con la misma estructura de proyecto Java Spring Boot que en [Introducción al servidor MCP](../../../../03-GettingStarted/01-first-server/solution/java), crea una nueva clase Java llamada `SDKClient` en la carpeta `src/main/java/com/microsoft/mcp/sample/client/` y añade las siguientes importaciones:

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

Tendrás que añadir las siguientes dependencias a tu archivo `Cargo.toml` .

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

A partir de ahí, puedes importar las bibliotecas necesarias en el código de tu cliente.

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

Pasemos a la creación de instancias.

### -2- Crear instancias del cliente y del transporte

Tendremos que crear una instancia del transporte y otra de nuestro cliente:

#### TypeScript

Fija explícitamente la revisión. `connect()` realiza `server/discover`; si un servidor no ofrece esta versión, la operación falla en lugar de cambiar silenciosamente a una versión anterior.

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

En este ejemplo, `StdioServerParameters` identifica el proceso del servidor.
`main` conecta el cliente, envía una solicitud de descubrimiento, valida la respuesta
y adopta las capacidades anunciadas por el servidor. El punto de entrada se ejecuta `main`
con `asyncio.run`.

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

En el código anterior hemos:

- Importado las bibliotecas necesarias.
- Creado un transporte stdio y un cliente `mcpClient`. Este último nos servirá para enumerar e invocar funciones del servidor MCP.

El argumento señala a un archivo DLL compilado del servidor. Compila el proyecto hermano del
[servidor](./solution/server/README.md) antes de ejecutar este cliente.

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

En el código anterior hemos:

- Creado un método principal que configura un transporte HTTP transmisible que apunta a `http://localhost:8080`; se comunica con el endpoint MCP predeterminado del servidor, `/mcp`.
- Creado una clase de cliente que recibe el transporte como parámetro del constructor.
- Crea un cliente síncrono a partir del paquete `io.modelcontextprotocol.modern` del SDK oficial y realiza el descubrimiento `2026-07-28`.
- Usa `HttpClientMcpTransport` para HTTP transmisible por solicitud, sin inicialización heredada ni sesiones de protocolo.

#### Rust

El cliente Rust incluido en el repositorio inicia el servidor desde `03-GettingStarted/01-first-server/solution/rust`. Utiliza el descubrimiento con `2026-07-28` como única versión preferida.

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

### -3- Enumerar las funciones del servidor

Ahora tenemos un cliente que puede conectarse cuando se ejecuta el programa. Sin embargo, todavía no enumera sus funciones, así que veamos cómo hacerlo:

#### TypeScript

Inspecciona las funciones anunciadas por el servidor:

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

Aquí enumeramos los recursos disponibles, `list_resources()` y las herramientas, `list_tools` y los mostramos.

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

Arriba se muestra un ejemplo de cómo enumerar las herramientas del servidor. Después, imprimimos el nombre de cada herramienta.

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

En el código anterior hemos:

- Llamado a `client.tools().list()` para obtener las herramientas del servidor.
- Recibido un `ListToolsResult` que contiene información sobre todas las herramientas, incluidos sus nombres, descripciones y esquemas de entrada.

El protocolo ya no define `ping`. Cuando necesites comprobar la compatibilidad de versiones o las capacidades, llama a `server/discover`.

Perfecto, ya hemos capturado todas las funciones. Ahora, ¿cuándo las usamos? Bueno, este cliente es bastante sencillo: sencillo en el sentido de que tendremos que llamar explícitamente a las funciones cuando queramos usarlas. En el siguiente capítulo, crearemos un cliente más avanzado que tendrá acceso a su propio modelo de lenguaje grande, o LLM. Por ahora, veamos cómo invocar las funciones del servidor:

#### Rust

En la función `main` , después de conectar el cliente, lee la información del servidor y enumera algunas de sus funciones. No hay `initialize` saludo inicial; cada solicitud incluye sus propios metadatos del protocolo.

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -4- Invocar funciones

Para invocar las funciones, tenemos que especificar los argumentos correctos y, en algunos casos, el nombre de la función que queremos invocar.

#### TypeScript

Lee el saludo, obtén la plantilla de revisión y llama a la suma:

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

En el código anterior hemos:

- Llamado a un recurso llamado `greeting` mediante `read_resource`.
- Invocado una herramienta llamada `add` mediante `call_tool`.

#### .NET

1. Añadamos código para llamar a una herramienta:

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. Para imprimir el resultado, aquí tienes código que lo procesa:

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

En el código anterior hemos:

- Llamado a herramientas de calculadora mediante el `client.tool(...).arguments(...).call()` builder del SDK moderno.
- Cada llamada a una herramienta especifica su nombre y un `Map` conjunto de argumentos requeridos por esa herramienta.
- Las herramientas del servidor esperan nombres de parámetros específicos (como «a» y «b» para las operaciones matemáticas).
- Los resultados se devuelven como objetos `CallToolResult` que contienen la respuesta del servidor.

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

### -5- Ejecutar el cliente

Para ejecutar el cliente, escribe el siguiente comando en la terminal:

#### TypeScript

Desde `solution/typescript`, ejecuta:

```sh
npm ci
npm run build
npm run client
```

El cliente inicia el servidor hermano `build/index.js` ; no hace falta una terminal independiente para el servidor.

#### Python

Desde `solution/python`, sigue sus
[instrucciones de configuración](./solution/python/README.md)y luego ejecuta:

```sh
python client.py
```

#### .NET

Compila el proyecto hermano del [servidor](./solution/server/README.md)y luego ejecuta
el cliente desde `solution/dotnet`:

```sh
dotnet run
```

#### Java

Primero, asegúrate de que el servidor MCP se esté ejecutando en `http://localhost:8080`. Luego, ejecuta el cliente:

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

Como alternativa, puedes ejecutar el proyecto de cliente completo incluido en la carpeta de soluciones `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

Desde `solution/rust`, sigue la
[guía de configuración de Rust](./solution/rust/README.md)y luego ejecuta:

```bash
cargo fmt
cargo run
```

## Tarea

En esta tarea, aplicarás lo aprendido para crear un cliente, pero crearás uno propio.

Aquí tienes un servidor que puedes usar y llamar desde el código de tu cliente. Intenta añadir más funciones al servidor para que sea más interesante.

### TypeScript

Usa este servidor actual para la tarea. Añade otra herramienta y luego amplía el cliente con versión fijada para llamarla:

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

Consulta los ejemplos oficiales para añadir [plantillas de indicaciones](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) y [recursos](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

Además, consulta este enlace para saber cómo invocar [plantillas de indicaciones y recursos](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

En la [sección anterior](../../../../03-GettingStarted/01-first-server), aprendiste a crear un servidor MCP sencillo con Rust. Puedes seguir ampliándolo o consultar este enlace para ver más ejemplos de servidores MCP basados en Rust: [Ejemplos de servidores MCP](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## Solución

La **carpeta de soluciones** contiene clientes específicos para cada lenguaje. Algunos inician un
servidor local, mientras que el cliente Java se conecta a un servidor que ya está en ejecución por separado.
Las capacidades y la configuración varían; sigue el README correspondiente a tu lenguaje.

### 📁 Estructura de la solución

Elige un lenguaje en el [índice de soluciones](./solution/README.md). Cada solución
tiene sus propios archivos de proyecto y guía de configuración. El directorio `solution/server` contiene un servidor .NET adicional.
contiene un servidor .NET adicional.

### 🚀 Qué incluye cada solución

Cada solución específica para un lenguaje incluye un proyecto o script y un README
con instrucciones para configurarlo y ejecutarlo.

### 📖 Uso de las soluciones

Sigue el README del lenguaje seleccionado para instalar las dependencias, compilar y ejecutar
el cliente. **La salida de ejemplo de TypeScript** incluye un objeto de plantilla de indicación y un saludo
la plantilla, el texto del recurso y el resultado de una herramienta. Por ejemplo:

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

Para consultar la documentación completa y las instrucciones paso a paso, visita: **[📖 Documentación de la solución](./solution/README.md)**

## 🎯 Ejemplos completos

Estos ejemplos independientes ilustran distintas operaciones de cliente. No
todos implementan las mismas funciones ni usan el mismo transporte.

### Ejemplos completos disponibles

| Lenguaje | Archivo | Descripción |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | Cliente Java que usa HTTP transmitible |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | Cliente C completo# # cliente que usa el transporte stdio con el inicio automático del servidor |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | Cliente TypeScript que muestra herramientas, un recurso y una solicitud |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | Cliente Python asíncrono que sigue los cursores de paginación para enumerar todas las herramientas disponibles |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | Cliente Rust actual que usa Tokio para operaciones asíncronas |

**Qué lo sustituyó:** Se eliminó la entrada duplicada de Rust porque usaba
el ciclo de vida heredado y una ruta de servidor hermano inexistente. Usa la solución ejecutable
[Solución de Rust](./solution/rust/README.md), que selecciona el descubrimiento moderno.
Consulta el [registro de cambios del 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
para ver el protocolo de enlace eliminado.

### Introducción a los ejemplos completos

1. **Elige tu lenguaje preferido** de la tabla anterior
2. **Revisa el archivo de ejemplo completo** para entender la implementación completa
3. **Ejecuta el ejemplo** usando [`complete_examples.md`](./complete_examples.md)
   o la guía de soluciones de Rust
4. **Modifica y amplía** el ejemplo para tu caso de uso específico

Para obtener documentación detallada sobre cómo ejecutar y personalizar estos ejemplos, consulta: **[📖 Documentación de los ejemplos completos](./complete_examples.md)**

### 💡 Solución frente a ejemplos completos

| **Carpeta de soluciones** | **Ejemplos completos** |
|--------------------|--------------------- |
| Estructura completa del proyecto con archivos de compilación | Implementaciones en un solo archivo |
| Listo para ejecutar con dependencias | Ejemplos de código centrados en un tema |
| Proyecto específico del lenguaje | Referencia educativa |
| Herramientas específicas del lenguaje | Comparación entre lenguajes |

Ambos enfoques son valiosos: usa la **carpeta de soluciones** para proyectos completos y los **ejemplos completos** para aprender y consultar.

## Conclusiones principales

Las principales conclusiones de este capítulo sobre los clientes son las siguientes:

- Se pueden usar tanto para descubrir como para invocar funciones del servidor.
- Pueden iniciar un servidor mientras este se inicia (como en este capítulo) pero también pueden conectarse a servidores en ejecución.
- Son una excelente forma de probar las capacidades del servidor junto con alternativas como Inspector, tal como se describió en el capítulo anterior.

## Comprueba lo que has aprendido

¿Por qué enumerar las herramientas antes de llamar a una? La lista indica al cliente qué herramientas están
disponibles y qué datos de entrada espera cada una.

## Recursos adicionales

- [Desarrollo de clientes en MCP](https://modelcontextprotocol.io/quickstart/client)

## Ejemplos

- [Calculadora Java](../samples/java/calculator/README.md)
- [Calculadora .NET](../../../../03-GettingStarted/samples/csharp)
- [Calculadora JavaScript](../samples/javascript/README.md)
- [Calculadora TypeScript](../samples/typescript/README.md)
- [Calculadora Python](../../../../03-GettingStarted/samples/python)
- [Calculadora Rust](../../../../03-GettingStarted/samples/rust)

## ¿Qué sigue?

- Siguiente: [Crear un cliente con un LLM](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->