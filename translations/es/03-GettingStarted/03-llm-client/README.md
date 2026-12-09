# Crear un cliente con LLM

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Principiante. **Estimación de planificación:** 45–90 minutos, sin contar la configuración
ni el aprovisionamiento del servicio. **Requisito previo:** [Crear un cliente](../02-client/README.md).
Algunos ejemplos requieren un servicio de modelos externo y credenciales.

**Recorrido:** [Anterior: Crear un cliente](../02-client/README.md) |
[Siguiente: VS Code](../04-vscode/README.md).

> [!NOTE]
> Los ejemplos del cliente Java se conectan mediante HTTP transmisible en
> `http://127.0.0.1:8080/mcp`. El servidor de calculadora de Java negocia MCP
> `2026-07-28` mediante descubrimiento moderno, sin recurrir a mecanismos heredados.

Hasta ahora, has creado un servidor y un cliente que lo invoca directamente. En esta
lección, añadirás un modelo de lenguaje grande (LLM) al cliente. El modelo puede
interpretar una solicitud en lenguaje natural y sugerir una herramienta MCP; el cliente
envía entonces esa llamada a la herramienta al servidor. Revisa las llamadas a herramientas antes de permitir
operaciones con efectos secundarios. Las soluciones de Python, TypeScript, .NET, Java y Rust
solicitan aprobación. Para este ejercicio, usa únicamente herramientas confiables y no destructivas.
Los fragmentos didácticos de abajo no incluyen todos estas comprobaciones de aprobación; usa las
soluciones completas enlazadas en lugar de copiar un fragmento sin protección.
Se envían al proveedor del modelo las instrucciones, las definiciones de herramientas y, en algunos ejemplos, los resultados de las herramientas.
No uses datos confidenciales y consulta los términos y costos del proveedor.

## Descripción general

Aprende cómo un cliente ofrece al modelo las herramientas del servidor y gestiona una
llamada a una herramienta sugerida.

## Objetivos de aprendizaje

Al final de esta lección, podrás:

- Crear un cliente con un LLM.
- Interactuar de forma fluida con un servidor MCP mediante un LLM.
- Ofrecer una mejor experiencia al usuario final en el lado del cliente.

## Enfoque

Así es como interactuará el cliente con el servidor:

1. Conectarse al servidor y enumerar sus herramientas y los esquemas de sus entradas.
1. Enviar una solicitud del usuario y las definiciones de las herramientas al modelo.
1. Si el modelo sugiere una llamada a una herramienta, enviar esa llamada al servidor.
1. Inspeccionar el resultado devuelto por el servidor.

## Ejercicio: Crear un cliente con un LLM

En este ejercicio, aprenderemos a añadir un LLM a nuestro cliente.
Elige un lenguaje y sigue la guía de solución enlazada para consultar las dependencias,
los comandos, el comportamiento esperado y la solución de problemas. Los fragmentos ilustran
cada paso; no todos son programas independientes.

### Configurar el proveedor del modelo

Los ejemplos de TypeScript, .NET y Rust usan Microsoft Foundry. El
[ejemplo de Python](./solution/python/README.md) usa un proveedor compatible con OpenAI,
y el ejemplo de Java de abajo usa MiniMax. Configura únicamente el
proveedor que requiere el lenguaje que elegiste.

Para TypeScript, .NET o Rust, crea un recurso de Microsoft Foundry,
implementa un modelo activo como `gpt-5.1` y establece estas variables de entorno:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

Usa el nombre de implementación en las llamadas a la API. Puede ser distinto del nombre
del modelo subyacente. Consulta el
[calendario de retirada de modelos de Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
antes de elegir un modelo.

GitHub Models se retiró el 30 de julio de 2026.

### -1- Conectarse al servidor

Primero, creemos nuestro cliente:

#### TypeScript

Usa la [solución ejecutable de TypeScript](solution/typescript/README.md) con Node.js 26.14.0. Usa `@modelcontextprotocol/client@2.4.0` y fija el descubrimiento moderno:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

Usa la [guía de solución de Python](./solution/python/README.md) para instalar
las dependencias, configurar el proveedor y ejecutar el cliente completo.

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

En el código anterior hemos:

- Importado las bibliotecas necesarias para MCP
- Creado un cliente

#### .NET

Usa la [guía de solución de .NET](./solution/dotnet/README.md) para compilar el
servidor y el cliente antes de ejecutar el ejemplo.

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

Inicia el servidor de calculadora como se describe en la
[guía de solución de Java](./solution/java/README.md).

Primero, tendrás que añadir las dependencias de LangChain4j a tu archivo `pom.xml`. Añade estas dependencias para habilitar la integración con MCP y la API MiniMax compatible con OpenAI:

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

Establece tu clave de API de MiniMax y, si quieres, el punto de conexión y el modelo.
El modelo predeterminado es `MiniMax-M3.1-Flash`; usa `MiniMax-M3` para el otro
modelo actual. Los valores heredados explícitos o personalizados de `MINIMAX_MODEL_ID` se transmiten
sin cambios; su disponibilidad depende del punto de conexión. Si no se establece `OPENAI_BASE_URL`,
`MINIMAX_REGION` admite `global_en` y `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

Para seleccionar el punto de conexión por región, omite `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

A continuación, crea la clase de cliente Java:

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

En el código anterior hemos:

- **Añadido las dependencias de LangChain4j**: Necesarias para la integración con MCP y la API MiniMax compatible con OpenAI
- **Importado las bibliotecas de LangChain4j**: Para la integración con MCP y la funcionalidad de modelos de chat de OpenAI
- **Creado un `ChatModel`**: Configurado para usar MiniMax con tu clave de API de MiniMax, el punto de conexión y el ID de modelo compatible
- **Configurado el transporte HTTP**: Conectarse al servidor MCP en `http://127.0.0.1:8080/mcp` mediante HTTP transmisible.
- **Creado un cliente MCP**: Que se encargará de la comunicación con el servidor
- **Usado la compatibilidad integrada con MCP de LangChain4j**: Que simplifica la integración entre los LLM y los servidores MCP

#### Rust

La [solución de Rust](./solution/rust/README.md) incluida en el repositorio inicia el
[ejemplo de primer servidor en Rust](../01-first-server/solution/rust/README.md) como un
proceso secundario. El proyecto ya incluye estas dependencias:

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> No existe una biblioteca oficial de Rust para OpenAI; sin embargo, la biblioteca `async-openai` es una [biblioteca mantenida por la comunidad](https://docs.rs/async-openai/latest/async_openai/) de uso común.

Abre el archivo `src/main.rs` y reemplaza su contenido con el siguiente código:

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

Este código configura una aplicación de Rust que se conecta a un servidor MCP y a una
implementación de modelo de Microsoft Foundry para interacciones con el LLM.

> [!IMPORTANT]
> Establece `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY` y
> `AZURE_OPENAI_DEPLOYMENT` antes de ejecutar la aplicación.

Muy bien, para el siguiente paso, enumeremos las capacidades del servidor.

### -2- Enumerar las capacidades del servidor

Ahora nos conectaremos al servidor y solicitaremos sus capacidades:

#### TypeScript

Recupera los esquemas completos de las herramientas. No envíes solo sus `properties` al modelo:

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

Esto es lo que añadimos:

- Enumeramos los recursos y las herramientas y los imprimimos. Para las herramientas, también enumeramos `input_schema` (el `inputSchema` de la herramienta en el protocolo MCP), que usaremos más adelante.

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

En el código anterior hemos:

- Enumerado las herramientas disponibles en el servidor MCP
- Para cada herramienta, enumerado el nombre, la descripción y su esquema. Esto último es algo que usaremos en breve para llamar a las herramientas.

#### Java

Este fragmento didáctico no solicita aprobación. La
[solución de Java](./solution/java/README.md) envuelve el proveedor para requerir
aprobación antes de ejecutar una herramienta sugerida por el modelo.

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

En el código anterior hemos:

- Creado un `McpToolProvider` que descubre y registra automáticamente todas las herramientas del servidor MCP
- El proveedor de herramientas se encarga internamente de convertir los esquemas de herramientas MCP al formato de herramientas de LangChain4j
- Este enfoque abstrae el proceso manual de enumeración y conversión de herramientas

#### Rust

La recuperación de herramientas del servidor MCP se realiza mediante el método `list_tools`. En tu función `main`, después de configurar el cliente MCP, añade el siguiente código:

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -3- Convertir las capacidades del servidor en herramientas para el LLM

El siguiente paso, después de enumerar las capacidades del servidor, es convertirlas a un formato que el LLM entienda. Una vez hecho esto, podremos ofrecerle estas capacidades como herramientas.

#### TypeScript

Pasa el `inputSchema` completo de MCP como `parameters` de la función del modelo. Mantén intactos `type`, `properties`, `required` y todas las restricciones anidadas:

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

1. Primero, creemos la siguiente función de conversión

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

    En la función anterior `convert_to_llm_tools` recibimos una respuesta de herramienta MCP y la convertimos a un formato que el LLM puede entender.

2. A continuación, actualicemos el código del cliente para aprovechar esta función de la siguiente manera:

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    Aquí, añadimos una llamada a `convert_to_llm_tool` para convertir la respuesta de herramienta MCP en algo que podamos pasarle después al LLM.

#### .NET

1. Añadamos código para convertir la respuesta de herramienta MCP en algo que el LLM pueda entender

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

En el código anterior hemos:

- Creado una función `ConvertFrom` que recibe el nombre, la descripción y el esquema de entrada.
- Creado un `ChatTool` de OpenAI a partir del esquema JSON de la herramienta MCP.

2. Veamos cómo podemos actualizar parte del código existente para aprovechar esta función:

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

En el código anterior, hemos:

- Actualizado la función para convertir la respuesta de herramienta MCP en una herramienta para el LLM. Destaquemos el código que añadimos:

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

Pasa el `Tool.JsonSchema` completo a `ConvertFrom`, incluidos `type`, `properties` y `required`. Pasar solo `properties` hace que se pierdan las restricciones de validación. El accesorio local del modelo verifica este esquema completo.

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

En el código anterior hemos:

- Definido una interfaz `Bot` sencilla para interacciones en lenguaje natural
- Usado `AiServices` de LangChain4j para enlazar automáticamente el LLM con el proveedor de herramientas MCP
- El framework gestiona automáticamente, en segundo plano, la conversión de esquemas de herramientas y las llamadas a funciones
- Este enfoque elimina la conversión manual de herramientas: LangChain4j se encarga de toda la complejidad de convertir las herramientas MCP a un formato compatible con LLM

#### Rust

Para convertir la respuesta de herramienta MCP a un formato que el LLM pueda entender, añadiremos una función auxiliar que formatea la lista de herramientas. Añade el siguiente código al archivo `main.rs`, debajo de la función `main`. Se llamará al hacer solicitudes al LLM:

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

Muy bien, aún no estamos preparados para gestionar solicitudes de usuarios, así que abordémoslo a continuación.

### -4- Gestionar la solicitud del usuario

En esta parte del código, gestionaremos las solicitudes de los usuarios.

#### TypeScript

La [solución de TypeScript](./solution/typescript/README.md) valida y solicita
aprobación para los argumentos proporcionados por el modelo. El siguiente fragmento didáctico
invoca herramientas automáticamente; no lo uses con herramientas que tengan efectos secundarios. Ejecuta
`npm test` para un accesorio local del modelo; las llamadas en vivo a Azure OpenAI requieren
credenciales y no están cubiertas por esa prueba.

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

1. Añadamos algunas importaciones necesarias para llamar a un LLM

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. A continuación, añadamos la función que llamará al LLM. Este fragmento didáctico
    ejecuta llamadas automáticamente; la
    [solución de Python](./solution/python/README.md) requiere aprobación.
    Este ejemplo usa el modelo activo
    `gpt-5.1`. Consulta el
    [calendario de retirada de modelos de Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    al seleccionar un modelo para tu aplicación.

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

    En el código anterior hemos:

    - Le pasamos al LLM nuestras funciones, que encontramos en el servidor MCP y convertimos.
    - Luego llamamos al LLM con dichas funciones.
    - Luego inspeccionamos el resultado para ver qué funciones deberíamos llamar, si es que hay alguna.
    - Finalmente, pasamos un arreglo de funciones que llamar.

3. Paso final: actualicemos nuestro código principal:

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    Bien, ese fue el paso final. En el código anterior:

    - Llamamos a una herramienta de MCP mediante `call_tool` usando una función que el LLM consideró que debíamos llamar según nuestro prompt.
    - Imprimimos el resultado de la llamada a la herramienta en el servidor MCP.

#### .NET

Los siguientes fragmentos didácticos ejecutan las herramientas sugeridas sin aprobación.
Usa la [solución de .NET](./solution/dotnet/README.md) para revisar y aprobar
el nombre y los argumentos de la herramienta antes de ejecutarla.

1. Veamos algo de código para realizar una solicitud de prompt al LLM:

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

    En el código anterior:

    - Obtuvimos las herramientas del servidor MCP, `var tools = await GetMcpTools()`.
    - Definimos un prompt de usuario `userMessage`.
    - Construimos un objeto de opciones que especifica el modelo y las herramientas.
    - Enviamos una solicitud al LLM.

2. Un último paso: veamos si el LLM considera que debemos llamar a una función:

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

    En el código anterior:

    - Recorrimos una lista de llamadas a funciones.
    - Para cada llamada a una herramienta, analizamos el nombre y los argumentos, y llamamos a la herramienta en el servidor MCP mediante el cliente MCP. Por último, imprimimos los resultados.

Aquí está el código completo:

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

En el código anterior:

- Usamos prompts en lenguaje natural sencillos para interactuar con las herramientas del servidor MCP
- El framework LangChain4j gestiona automáticamente:
  - La conversión de los prompts del usuario en llamadas a herramientas cuando es necesario
  - La llamada a las herramientas MCP adecuadas según la decisión del LLM
  - La gestión del flujo de conversación entre el LLM y el servidor MCP
- El método `bot.chat()` devuelve respuestas en lenguaje natural que pueden incluir resultados de ejecuciones de herramientas MCP
- Este enfoque ofrece una experiencia de usuario fluida en la que los usuarios no necesitan conocer la implementación subyacente de MCP

Para consultar el cliente completo, incluida la interfaz `Bot`, consulta la
[guía de la solución de Java](./solution/java/README.md).

#### Rust

Aquí es donde se realiza la mayor parte del trabajo. Llamaremos al LLM con el prompt inicial del usuario y, luego, procesaremos la respuesta para ver si es necesario llamar a alguna herramienta. Si es así, llamaremos a esas herramientas y continuaremos la conversación con el LLM hasta que no se necesiten más llamadas a herramientas y tengamos una respuesta final.

El siguiente fragmento didáctico ejecuta las herramientas sugeridas sin aprobación.
Usa la [solución de Rust](./solution/rust/README.md) para revisar y aprobar
el nombre y los argumentos de la herramienta antes de ejecutarla.

Realizaremos varias llamadas al LLM, así que definamos una función que se encargue de la llamada al LLM. Añade la siguiente función a tu archivo `main.rs`:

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

Esta función recibe el cliente del LLM, una lista de mensajes (incluido el prompt del usuario) y las herramientas del servidor MCP, envía una solicitud al LLM y devuelve la respuesta.

La respuesta del LLM contendrá una matriz de `choices`. Tendremos que procesar el resultado para ver si hay algún `tool_calls`. Esto nos permite saber que el LLM solicita que se llame a una herramienta específica con ciertos argumentos. Añade el siguiente código al final de tu archivo `main.rs` para definir una función que gestione la respuesta del LLM:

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

Si hay algún `tool_calls`, extrae la información de la herramienta, llama al servidor MCP con la solicitud de la herramienta y añade los resultados a los mensajes de la conversación. Luego, continúa la conversación con el LLM y actualiza los mensajes con la respuesta del asistente y los resultados de la llamada a la herramienta.

Para extraer la información de las llamadas a herramientas que devuelve el LLM para las llamadas MCP, añadiremos otra función auxiliar que extraiga todo lo necesario para realizar la llamada. Añade el siguiente código al final de tu archivo `main.rs`:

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

Con todas las piezas listas, ahora podemos gestionar el prompt inicial del usuario y llamar al LLM. Actualiza tu función `main` para incluir el siguiente código:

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

Esto consultará al LLM con el prompt inicial del usuario, que solicita la suma de dos números, y procesará la respuesta para gestionar dinámicamente las llamadas a herramientas.

¡Genial, lo lograste!

## Tarea

Toma el código del ejercicio y amplía el servidor con algunas herramientas más. Luego, crea un cliente con un LLM, como en el ejercicio, y pruébalo con distintos prompts para asegurarte de que todas las herramientas del servidor se llamen dinámicamente. De esta manera, al crear un cliente, los usuarios finales tendrán una excelente experiencia: podrán usar prompts en lugar de comandos exactos del cliente, sin siquiera darse cuenta de que se está llamando a un servidor MCP.

## Solución

[Solución](./solution/README.md)

## Conclusiones clave

- Añadir un LLM a tu cliente ofrece a los usuarios una mejor manera de interactuar con los servidores MCP.
- Debes convertir la respuesta del servidor MCP a un formato que el LLM pueda entender.

## Comprueba tu comprensión

¿El modelo ejecuta directamente la herramienta MCP? No. El cliente recibe la
elección de herramienta del modelo y llama al servidor. Algunos clientes devuelven el resultado al
modelo; los ejemplos de TypeScript y .NET lo imprimen en su lugar.

## Ejemplos

- [Calculadora de Java](../samples/java/calculator/README.md)
- [Calculadora de .NET](../../../../03-GettingStarted/samples/csharp)
- [Calculadora de JavaScript](../samples/javascript/README.md)
- [Calculadora de TypeScript](../samples/typescript/README.md)
- [Calculadora de Python](../../../../03-GettingStarted/samples/python)
- [Calculadora de Rust](../../../../03-GettingStarted/samples/rust)

## Recursos adicionales

## Qué sigue

- Siguiente: [Consumir un servidor con Visual Studio Code](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->