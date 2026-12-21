# Criar um cliente

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Iniciante. **Estimativa de tempo:** 45–90 minutos, sem contar com a configuração.
**Pré-requisito:** [O seu primeiro servidor](../01-first-server/README.md).

**Percurso:** [Anterior: Primeiro servidor](../01-first-server/README.md) |
[Seguinte: Cliente com um LLM](../03-llm-client/README.md).

Os clientes são aplicações ou scripts personalizados que comunicam diretamente com um servidor MCP para solicitar recursos, ferramentas e prompts. Ao contrário da ferramenta de inspeção, que disponibiliza uma interface gráfica para interagir com o servidor, escrever o seu próprio cliente permite interações programáticas e automatizadas. Isto permite aos programadores integrar as capacidades do MCP nos seus próprios fluxos de trabalho, automatizar tarefas e criar soluções personalizadas adaptadas a necessidades específicas.

## Descrição geral

Esta lição apresenta o conceito de clientes no ecossistema do Model Context Protocol (MCP) . Vai aprender a escrever o seu próprio cliente e a ligá-lo a um servidor MCP.

## Objetivos de aprendizagem

No final desta lição, será capaz de:

- Compreender o que pode fazer um cliente.
- Escrever o seu próprio cliente.
- Ligar e testar o cliente com um servidor MCP para garantir que este funciona como esperado.

## O que é necessário para escrever um cliente?

Para escrever um cliente, terá de fazer o seguinte:

- **Importar as bibliotecas corretas**. Vai utilizar a mesma biblioteca de antes, mas construções diferentes.
- **Instanciar um cliente**. Isto implica criar uma instância do cliente e ligá-la ao método de transporte escolhido.
- **Decidir quais os recursos a listar**. O seu servidor MCP inclui recursos, ferramentas e prompts; tem de decidir quais pretende listar.
- **Integrar o cliente numa aplicação anfitriã**. Depois de conhecer as capacidades do servidor, tem de integrar este na aplicação anfitriã, para que, quando um utilizador introduzir um prompt ou outro comando, seja invocada a funcionalidade correspondente do servidor.

Agora que já compreendemos, em termos gerais, o que vamos fazer, vejamos um exemplo.

### Qual é o primeiro pedido?

Em `2026-07-28` não existe `initialize` handshake nem uma primeira chamada obrigatória.
Cada pedido inclui a versão do protocolo e as capacidades do cliente em `_meta`,
pelo que ambos os casos são pedidos iniciais válidos:

| Primeiro pedido | Quando um cliente escolhe esta opção | O que o servidor devolve |
| --- | --- | --- |
| `server/discover` | Pretende conhecer as versões suportadas e as capacidades do servidor antes de fazer qualquer outra coisa. | `supportedVersions`, capacidades e informações do servidor. |
| `tools/list` (ou qualquer outro pedido normal) | Já sabe qual é a versão que pretende utilizar. | O resultado normal, ou `-32022` com as versões suportadas, caso a versão não seja válida. |

Os servidores TÊM de implementar `server/discover`; os clientes PODEM chamá-lo. Vários dos
exemplos abaixo começam pela descoberta; essa é uma escolha desses clientes, não uma
regra do protocolo. A `first-request-without-discovery` etapa na
[transcrição de comunicação 3.17](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) demonstra que a
outra ordem também funciona com um servidor real.

Para praticar opcionalmente com código local e permissões de processos, experimente o
[exercício de pesquisa de código com stdio em Python](./solution/python/code-lookup/README.md).
Utiliza um repositório descartável e não requer um modelo nem uma conta na nuvem.

### Um cliente de exemplo

Vejamos este cliente de exemplo:

### TypeScript

Este cliente completo é executado a partir de `solution/typescript` depois de `npm ci` e `npm run build`:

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

O cliente incluído no repositório `for...in` ciclo imprime índices de recursos, não os nomes dos recursos. Não imprime quaisquer índices de recursos quando o servidor não lista recursos concretos; os modelos de recursos são listados separadamente.
nomes. Não imprime quaisquer índices de recursos quando o servidor não lista recursos concretos; os modelos de recursos são listados separadamente.
recursos; os modelos de recursos são listados separadamente.

## Exercício: Escrever um cliente

Como referido acima, vamos explicar o código com calma. Se quiser, acompanhe e escreva o código também.
Escolha uma linguagem. Os seguintes excertos complementam-se; em Python,
coloque os excertos da listagem e da invocação dentro do bloco `async with`
de ligação, antes de este terminar. As soluções ligadas incluem ficheiros completos.

### -1- Importar as bibliotecas

Importe as bibliotecas do cliente e do transporte. Com **stdio**, um cliente inicia um
servidor local e troca mensagens através da entrada e saída padrão deste.
Para um servidor alojado separadamente, consulte
[Streamable HTTP](../06-http-streaming/README.md). O transporte HTTP+SSE mais antigo
está obsoleto; não o utilize em novas implementações.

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

Em Java, vai criar um cliente que se liga ao servidor MCP do exercício anterior. Utilizando a mesma estrutura de projeto Java Spring Boot de [Introdução ao servidor MCP](../../../../03-GettingStarted/01-first-server/solution/java), crie uma nova classe Java com o nome `SDKClient` na pasta `src/main/java/com/microsoft/mcp/sample/client/` e adicione as seguintes importações:

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

Terá de adicionar as seguintes dependências ao seu ficheiro `Cargo.toml` .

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

A partir daí, pode importar as bibliotecas necessárias no código do cliente.

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

Passemos à instanciação.

### -2- Instanciar o cliente e o transporte

Teremos de criar uma instância do transporte e outra do cliente:

#### TypeScript

Fixe explicitamente a revisão. `connect()` executa `server/discover`; se um servidor não oferecer esta versão, a operação falha em vez de mudar silenciosamente para uma versão inferior.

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

Neste exemplo, `StdioServerParameters` identifica o processo do servidor.
`main` liga o cliente, envia um pedido de descoberta, valida a resposta,
e adota as capacidades anunciadas pelo servidor. O ponto de entrada é executado `main`
com `asyncio.run`.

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

No código anterior, fizemos o seguinte:

- Importámos as bibliotecas necessárias.
- Criámos um transporte stdio e um cliente `mcpClient`. Este último será utilizado para listar e invocar funcionalidades no servidor MCP.

O argumento aponta para uma DLL compilada do servidor. Compile o projeto de servidor adjacente
[projeto do servidor](./solution/server/README.md) antes de executar este cliente.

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

No código anterior, fizemos o seguinte:

- Criámos um método principal que configura um transporte Streamable HTTP dirigido a `http://localhost:8080`; este comunica com o ponto final MCP predefinido do servidor, `/mcp`.
- Criámos uma classe de cliente que recebe o transporte como parâmetro do construtor.
- Crie um cliente síncrono a partir do pacote `io.modelcontextprotocol.modern` do SDK oficial e faça a descoberta `2026-07-28`.
- Utilize `HttpClientMcpTransport` para Streamable HTTP por pedido, sem inicialização antiga nem sessões de protocolo.

#### Rust

O cliente Rust incluído no repositório inicia o servidor a partir de `03-GettingStarted/01-first-server/solution/rust`. Utiliza a descoberta com `2026-07-28` como única versão preferida.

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

### -3- Listar as funcionalidades do servidor

Agora temos um cliente que se pode ligar quando o programa é executado. No entanto, ainda não lista as funcionalidades; vamos tratar disso agora:

#### TypeScript

Inspecione as funcionalidades anunciadas pelo servidor:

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

Aqui listamos os recursos disponíveis, `list_resources()` bem como as ferramentas, `list_tools` e apresentamo-los.

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

Acima temos um exemplo de como podemos listar as ferramentas no servidor. Em seguida, imprimimos o nome de cada ferramenta.

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

No código anterior, fizemos o seguinte:

- Chamámos `client.tools().list()` para obter as ferramentas do servidor.
- Recebemos um `ListToolsResult` que contém informações sobre todas as ferramentas, incluindo os respetivos nomes, descrições e esquemas de entrada.

O protocolo já não define `ping`. Quando precisar de verificar o suporte de versões ou as capacidades, chame `server/discover`.

Ótimo, agora já recolhemos todas as funcionalidades. A questão é: quando as utilizamos? Bem, este cliente é bastante simples, no sentido de que teremos de invocar explicitamente as funcionalidades quando as quisermos utilizar. No próximo capítulo, vamos criar um cliente mais avançado que terá acesso ao seu próprio modelo de linguagem de grande dimensão, ou LLM. Para já, vejamos como podemos invocar as funcionalidades do servidor:

#### Rust

Na função `main` , depois de ligar o cliente, leia as informações do servidor e liste algumas das suas funcionalidades. Não existe `initialize` handshake; cada pedido inclui os seus próprios metadados do protocolo.

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -4- Invocar funcionalidades

Para invocar as funcionalidades, temos de garantir que especificamos os argumentos corretos e, em alguns casos, o nome daquilo que pretendemos invocar.

#### TypeScript

Leia a saudação, obtenha o prompt de revisão e chame a adição:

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

No código anterior, fizemos o seguinte:

- Chamámos um recurso chamado `greeting` utilizando `read_resource`.
- Invocámos uma ferramenta chamada `add` utilizando `call_tool`.

#### .NET

1. Vamos adicionar algum código para chamar uma ferramenta:

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. Para imprimir o resultado, segue-se algum código para o processar:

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

No código anterior, fizemos o seguinte:

- Chamámos ferramentas de calculadora através do `client.tool(...).arguments(...).call()` construtor moderno do SDK.
- Cada chamada de ferramenta especifica o nome da ferramenta e um `Map` de argumentos exigidos por essa ferramenta.
- As ferramentas do servidor esperam nomes de parâmetros específicos (como «a» e «b» para operações matemáticas).
- Os resultados são devolvidos como objetos `CallToolResult` que contêm a resposta do servidor.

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

### -5- Executar o cliente

Para executar o cliente, introduza o seguinte comando no terminal:

#### TypeScript

A partir de `solution/typescript`, execute:

```sh
npm ci
npm run build
npm run client
```

O cliente inicia o servidor adjacente `build/index.js` ; não é necessário um terminal separado para o servidor.

#### Python

A partir de `solution/python`, siga as
[instruções de configuração](./solution/python/README.md)e, em seguida, execute:

```sh
python client.py
```

#### .NET

Compile o [projeto de servidor adjacente](./solution/server/README.md)e, em seguida, execute
o cliente a partir de `solution/dotnet`:

```sh
dotnet run
```

#### Java

Primeiro, certifique-se de que o servidor MCP está em execução em `http://localhost:8080`. Em seguida, execute o cliente:

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

Em alternativa, pode executar o projeto completo do cliente disponibilizado na pasta de soluções `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

A partir de `solution/rust`, siga o
[guia de configuração de Rust](./solution/rust/README.md)e, em seguida, execute:

```bash
cargo fmt
cargo run
```

## Trabalho prático

Neste trabalho prático, vai aplicar o que aprendeu sobre a criação de um cliente para criar um cliente seu.

Eis um servidor que pode utilizar e chamar através do código do cliente. Veja se consegue adicionar mais funcionalidades ao servidor para o tornar mais interessante.

### TypeScript

Utilize este servidor atual para o trabalho prático. Adicione outra ferramenta e, em seguida, amplie o cliente fixado para a chamar:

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

Consulte os exemplos oficiais para adicionar [prompts](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) e [recursos](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

Consulte também esta ligação para saber como invocar [prompts e recursos](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

Na [secção anterior](../../../../03-GettingStarted/01-first-server), aprendeu a criar um servidor MCP simples com Rust. Pode continuar a desenvolvê-lo ou consultar esta ligação para ver mais exemplos de servidores MCP baseados em Rust: [Exemplos de servidores MCP](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## Solução

A **pasta de soluções** contém clientes específicos para cada linguagem. Alguns iniciam um servidor
local, enquanto o cliente Java se liga a um servidor em execução separada.
As capacidades e a configuração variam; siga o README da sua linguagem.

### 📁 Estrutura da solução

Escolha uma linguagem no [índice de soluções](./solution/README.md). Cada solução
tem os seus próprios ficheiros de projeto e guia de configuração. O `solution/server` diretório
contém um servidor .NET adicional.

### 🚀 O que inclui cada solução

Cada solução específica de uma linguagem inclui um projeto ou script e um README
com instruções de configuração e execução.

### 📖 Utilizar as soluções

Siga o README da linguagem selecionada para instalar as dependências, compilar e executar
o cliente. **O exemplo de saída de TypeScript** inclui um objeto de prompt e uma saudação
modelo, o texto do recurso e um resultado de ferramenta. Por exemplo:

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

Para consultar a documentação completa e instruções passo a passo, consulte: **[📖 Documentação da solução](./solution/README.md)**

## 🎯 Exemplos completos

Estes exemplos autónomos ilustram diferentes operações de cliente. Não
implementam todos as mesmas funcionalidades nem utilizam o mesmo transporte.

### Exemplos completos disponíveis

| Linguagem | Ficheiro | Descrição |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | Cliente Java que utiliza Streamable HTTP |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | Cliente completo em C# que utiliza o transporte stdio com arranque automático do servidor |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | Cliente TypeScript que demonstra ferramentas, um recurso e um prompt |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | Cliente Python assíncrono que segue cursores de paginação para listar todas as ferramentas disponíveis |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | Cliente Rust atual que utiliza Tokio para operações assíncronas |

**O que o substituiu:** A entrada duplicada de Rust foi removida porque utilizava
o ciclo de vida legado e um caminho inexistente para um servidor associado. Utilize a
[solução em Rust](./solution/rust/README.md), que seleciona a descoberta moderna.
Consulte o [registo de alterações de 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
para ver o handshake removido.

### Introdução aos exemplos completos

1. **Escolha a sua linguagem preferida** na tabela acima
2. **Consulte o ficheiro de exemplo completo** para compreender a implementação na íntegra
3. **Execute o exemplo** utilizando [`complete_examples.md`](./complete_examples.md)
   ou o guia da solução em Rust
4. **Modifique e amplie** o exemplo para o seu caso de utilização específico

Para obter documentação detalhada sobre a execução e personalização destes exemplos, consulte: **[📖 Documentação dos exemplos completos](./complete_examples.md)**

### 💡 Solução vs. exemplos completos

| **Pasta da solução** | **Exemplos completos** |
|--------------------|--------------------- |
| Estrutura completa do projeto com ficheiros de compilação | Implementações num único ficheiro |
| Pronto a executar, com dependências | Exemplos de código focados |
| Projeto específico da linguagem | Referência pedagógica |
| Ferramentas específicas da linguagem | Comparação entre linguagens |

Ambas as abordagens são valiosas — utilize a **pasta da solução** para projetos completos e os **exemplos completos** para aprendizagem e consulta.

## Principais conclusões

As principais conclusões deste capítulo sobre clientes são as seguintes:

- Podem ser utilizados tanto para descobrir como para invocar funcionalidades no servidor.
- Podem iniciar um servidor enquanto se iniciam (como acontece neste capítulo) mas também podem ligar-se a servidores em execução.
- São uma excelente forma de testar as capacidades do servidor, além de alternativas como o Inspector, tal como foi descrito no capítulo anterior.

## Verifique a sua compreensão

Porque devemos listar as ferramentas antes de chamar uma? A lista informa o cliente sobre as ferramentas
disponíveis e os dados de entrada esperados por cada uma.

## Recursos adicionais

- [Criar clientes em MCP](https://modelcontextprotocol.io/quickstart/client)

## Exemplos

- [Calculadora Java](../samples/java/calculator/README.md)
- [Calculadora .NET](../../../../03-GettingStarted/samples/csharp)
- [Calculadora JavaScript](../samples/javascript/README.md)
- [Calculadora TypeScript](../samples/typescript/README.md)
- [Calculadora Python](../../../../03-GettingStarted/samples/python)
- [Calculadora Rust](../../../../03-GettingStarted/samples/rust)

## O que se segue

- A seguir: [Criar um cliente com um LLM](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->