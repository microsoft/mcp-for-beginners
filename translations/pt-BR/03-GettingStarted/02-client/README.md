# Criando um cliente

Esta lição tem como alvo a [Especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Iniciante. **Estimativa de tempo:** 45–90 minutos, sem incluir a configuração.
**Pré-requisito:** [Seu primeiro servidor](../01-first-server/README.md).

**Jornada:** [Anterior: Primeiro servidor](../01-first-server/README.md) |
[Próximo: Cliente com um LLM](../03-llm-client/README.md).

Clientes são aplicativos ou scripts personalizados que se comunicam diretamente com um servidor MCP para solicitar recursos, ferramentas e prompts. Ao contrário de usar a ferramenta inspector, que oferece uma interface gráfica para interagir com o servidor, escrever seu próprio cliente permite interações programáticas e automatizadas. Isso permite que desenvolvedores integrem recursos do MCP aos próprios fluxos de trabalho, automatizem tarefas e criem soluções personalizadas para necessidades específicas.

## Visão geral

Esta lição apresenta o conceito de clientes no ecossistema do Model Context Protocol (MCP) . Você aprenderá a escrever seu próprio cliente e conectá-lo a um servidor MCP.

## Objetivos de aprendizagem

Ao final desta lição, você será capaz de:

- Entender o que um cliente pode fazer.
- Escrever seu próprio cliente.
- Conectar e testar o cliente com um servidor MCP para garantir que este funcione como esperado.

## O que é necessário para escrever um cliente?

Para escrever um cliente, você precisará fazer o seguinte:

- **Importar as bibliotecas corretas**. Você usará a mesma biblioteca de antes, mas com construções diferentes.
- **Instanciar um cliente**. Isso envolve criar uma instância de cliente e conectá-la ao método de transporte escolhido.
- **Decidir quais recursos listar**. Seu servidor MCP vem com recursos, ferramentas e prompts; você precisa decidir quais listar.
- **Integrar o cliente a um aplicativo host**. Depois de conhecer os recursos do servidor, você precisa integrá-lo ao seu aplicativo host para que, quando um usuário digitar um prompt ou outro comando, o recurso correspondente do servidor seja invocado.

Agora que entendemos, em alto nível, o que estamos prestes a fazer, vamos ver um exemplo.

### Qual solicitação vem primeiro?

No `2026-07-28` não há `initialize` handshake nem uma primeira chamada obrigatória.
Cada solicitação carrega a versão do protocolo e os recursos do cliente em `_meta`,
portanto, estas duas solicitações podem ser feitas primeiro:

| Primeira solicitação | Quando o cliente a escolhe | O que o servidor retorna |
| --- | --- | --- |
| `server/discover` | Ele quer conhecer as versões compatíveis e os recursos do servidor antes de fazer qualquer outra coisa. | `supportedVersions`, os recursos e as informações do servidor. |
| `tools/list` (ou qualquer outra solicitação comum) | Ele já sabe qual versão quer. | O resultado comum, ou `-32022` com as versões compatíveis, caso a versão esteja incorreta. |

Os servidores DEVEM implementar `server/discover`; os clientes PODEM chamá-lo. Vários dos
exemplos abaixo fazem a descoberta primeiro; essa é uma escolha desses clientes, não uma
regra do protocolo. A `first-request-without-discovery` etapa na
[transcrição de comunicação da versão 3.17](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) comprova que a
outra ordem funciona com um servidor real.

Para praticar opcionalmente com código local e permissões de processo, experimente o
[exercício de consulta de código com stdio em Python](./solution/python/code-lookup/README.md).
Ele usa um repositório descartável e não requer um modelo nem uma conta na nuvem.

### Um cliente de exemplo

Vamos dar uma olhada neste cliente de exemplo:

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

O cliente incluído no repositório `for...in` loop imprime índices de recursos, não os nomes
deles. Nenhum índice de recurso é impresso quando o servidor não lista recursos
concretos; os modelos são listados separadamente.

## Exercício: Escrevendo um cliente

Como dissemos acima, vamos explicar o código com calma e, se quiser, acompanhe programando.
Escolha uma linguagem. Os trechos a seguir se baseiam uns nos outros; para Python,
coloque os trechos de listagem e invocação dentro do bloco conectado `async with`
, antes de ele terminar. As soluções vinculadas fornecem arquivos completos.

### -1- Importar as bibliotecas

Importe as bibliotecas de cliente e transporte. Com **stdio**, , um cliente inicia um
servidor local e troca mensagens por meio da entrada e saída padrão.
Para um servidor hospedado separadamente, consulte
[Streamable HTTP](../06-http-streaming/README.md). O transporte HTTP+SSE mais antigo
está obsoleto; não o use em novas implementações.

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

Em Java, você criará um cliente que se conecta ao servidor MCP do exercício anterior. Usando a mesma estrutura de projeto Java Spring Boot de [Introdução ao servidor MCP](../../../../03-GettingStarted/01-first-server/solution/java), crie uma nova classe Java chamada `SDKClient` na pasta `src/main/java/com/microsoft/mcp/sample/client/` e adicione as seguintes importações:

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

Você precisará adicionar as seguintes dependências ao seu arquivo `Cargo.toml` .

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

Depois disso, você poderá importar as bibliotecas necessárias no código do cliente.

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

Vamos passar à instanciação.

### -2- Instanciar o cliente e o transporte

Precisaremos criar uma instância do transporte e outra do cliente:

#### TypeScript

Fixe explicitamente a revisão. `connect()` executa `server/discover`; um servidor que não ofereça esta versão falha em vez de fazer downgrade silenciosamente.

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
`main` conecta o cliente, envia uma solicitação de descoberta, valida a resposta,
e adota os recursos anunciados pelo servidor. O ponto de entrada é executado `main`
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

No código anterior, nós:

- Importamos as bibliotecas necessárias.
- Criamos um transporte stdio e um cliente `mcpClient`. Este último será usado para listar e invocar recursos no servidor MCP.

O argumento aponta para uma DLL compilada do servidor. Compile o
[projeto do servidor](./solution/server/README.md) vizinho antes de executar este cliente.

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

No código anterior, nós:

- Criamos um método principal que configura um transporte Streamable HTTP apontando para `http://localhost:8080`; ele se comunica com o endpoint MCP padrão do servidor, `/mcp`.
- Criamos uma classe de cliente que recebe o transporte como parâmetro do construtor.
- Crie um cliente síncrono a partir do pacote `io.modelcontextprotocol.modern` do SDK oficial e faça a descoberta `2026-07-28`.
- Use `HttpClientMcpTransport` para Streamable HTTP por solicitação, sem inicialização legada nem sessões de protocolo.

#### Rust

O cliente Rust incluído no repositório inicia o servidor a partir de `03-GettingStarted/01-first-server/solution/rust`. Ele usa a descoberta com `2026-07-28` como sua única versão preferencial.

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

### -3- Listar os recursos do servidor

Agora temos um cliente que consegue se conectar quando o programa é executado. No entanto, ele ainda não lista os recursos; vamos fazer isso agora:

#### TypeScript

Inspecione os recursos anunciados pelo servidor:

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

Aqui listamos os recursos disponíveis, `list_resources()` e as ferramentas, `list_tools` e os imprimimos.

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

Acima está um exemplo de como podemos listar as ferramentas do servidor. Em seguida, imprimimos o nome de cada ferramenta.

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

No código anterior, nós:

- Chamamos `client.tools().list()` para obter as ferramentas do servidor.
- Recebemos um `ListToolsResult` que contém informações sobre todas as ferramentas, incluindo nomes, descrições e esquemas de entrada.

O protocolo não define mais `ping`. Quando precisar verificar o suporte à versão ou os recursos, chame `server/discover`.

Ótimo, agora capturamos todos os recursos. A questão é: quando os usamos? Bem, este cliente é bastante simples no sentido de que precisamos invocar explicitamente os recursos quando quisermos usá-los. No próximo capítulo, criaremos um cliente mais avançado que terá acesso ao próprio modelo de linguagem grande, ou LLM. Por enquanto, vamos ver como invocar os recursos no servidor:

#### Rust

Na função `main` , depois de conectar o cliente, leia as informações do servidor e liste alguns dos recursos dele. Não há `initialize` handshake; cada solicitação carrega seus próprios metadados de protocolo.

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -4- Invocar recursos

Para invocar os recursos, precisamos garantir que especificamos os argumentos corretos e, em alguns casos, o nome do recurso que queremos invocar.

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

No código anterior, nós:

- Chamamos um recurso chamado `greeting` usando `read_resource`.
- Invocamos uma ferramenta chamada `add` usando `call_tool`.

#### .NET

1. Vamos adicionar código para chamar uma ferramenta:

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. Para imprimir o resultado, veja um exemplo de código para tratá-lo:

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

No código anterior, nós:

- Chamamos ferramentas de calculadora usando o `client.tool(...).arguments(...).call()` builder moderno do SDK.
- Cada chamada de ferramenta especifica o nome da ferramenta e um `Map` de argumentos necessários para essa ferramenta.
- As ferramentas do servidor esperam nomes de parâmetros específicos (como "a" e "b" para operações matemáticas).
- Os resultados são retornados como objetos `CallToolResult` que contêm a resposta do servidor.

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

Para executar o cliente, digite o seguinte comando no terminal:

#### TypeScript

Em `solution/typescript`, execute:

```sh
npm ci
npm run build
npm run client
```

O cliente inicia o `build/index.js` servidor vizinho; não é necessário um terminal separado para o servidor.

#### Python

Em `solution/python`, siga as
[instruções de configuração](./solution/python/README.md)e, em seguida, execute:

```sh
python client.py
```

#### .NET

Compile o [projeto do servidor](./solution/server/README.md)vizinho e, em seguida, execute
o cliente a partir de `solution/dotnet`:

```sh
dotnet run
```

#### Java

Primeiro, verifique se o servidor MCP está em execução em `http://localhost:8080`. Em seguida, execute o cliente:

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

Como alternativa, você pode executar o projeto completo do cliente fornecido na pasta de soluções `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

Em `solution/rust`, siga o
[guia de configuração do Rust](./solution/rust/README.md)e, em seguida, execute:

```bash
cargo fmt
cargo run
```

## Tarefa

Nesta tarefa, você usará o que aprendeu sobre a criação de um cliente para criar um cliente próprio.

Aqui está um servidor que você pode usar e chamar pelo código do seu cliente. Veja se consegue adicionar mais recursos ao servidor para torná-lo mais interessante.

### TypeScript

Use este servidor atual para a tarefa. Adicione outra ferramenta e, em seguida, amplie o cliente com versão fixada para chamá-la:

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

Além disso, confira este link para saber como invocar [prompts e recursos](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

Na [seção anterior](../../../../03-GettingStarted/01-first-server), você aprendeu a criar um servidor MCP simples com Rust. Você pode continuar a desenvolvê-lo ou conferir este link para ver mais exemplos de servidores baseados em Rust: [Exemplos de servidor MCP](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## Solução

A **pasta de soluções** contém clientes específicos de cada linguagem. Alguns iniciam um
servidor local, enquanto o cliente Java se conecta a um servidor em execução separada.
Os recursos e a configuração variam; siga o README da sua linguagem.

### 📁 Estrutura da solução

Escolha uma linguagem no [índice de soluções](./solution/README.md). Cada solução
tem seus próprios arquivos de projeto e guia de configuração. O `solution/server` diretório
contém um servidor .NET adicional.

### 🚀 O que cada solução inclui

Cada solução específica de uma linguagem inclui um projeto ou script e um README
com instruções de configuração e execução.

### 📖 Como usar as soluções

Siga o README da linguagem selecionada para instalar as dependências, compilar e executar
o cliente. **Exemplo de saída do TypeScript** inclui um objeto de prompt e uma saudação
modelo, o texto do recurso e um resultado de ferramenta. Por exemplo:

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

Para ver a documentação completa e instruções passo a passo, consulte: **[📖 Documentação da solução](./solution/README.md)**

## 🎯 Exemplos completos

Estes exemplos independentes ilustram diferentes operações do cliente. Eles não
implementam todos os mesmos recursos nem usam o mesmo transporte.

### Exemplos completos disponíveis

| Linguagem | Arquivo | Descrição |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | Cliente Java usando HTTP Streamable |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | Cliente C completo# usando transporte stdio com inicialização automática do servidor |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | Cliente TypeScript que demonstra ferramentas, um recurso e um prompt |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | Cliente Python assíncrono que segue cursores de paginação para listar todas as ferramentas disponíveis |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | Cliente Rust atual usando Tokio para operações assíncronas |

**O que substituiu isso:** A listagem duplicada de Rust foi removida porque usava
o ciclo de vida legado e um caminho inexistente para um servidor relacionado. Use a
[solução em Rust](./solution/rust/README.md), que seleciona a descoberta moderna.
Consulte o [changelog de 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
para ver o handshake removido.

### Como começar com os exemplos completos

1. **Escolha sua linguagem preferida** na tabela acima
2. **Analise o arquivo de exemplo completo** para entender a implementação inteira
3. **Execute o exemplo** usando [`complete_examples.md`](./complete_examples.md)
   ou o guia da solução em Rust
4. **Modifique e amplie** o exemplo para seu caso de uso específico

Para obter documentação detalhada sobre como executar e personalizar estes exemplos, consulte: **[📖 Documentação dos exemplos completos](./complete_examples.md)**

### 💡 Solução versus exemplos completos

| **Pasta da solução** | **Exemplos completos** |
|--------------------|--------------------- |
| Estrutura completa do projeto com arquivos de build | Implementações em arquivo único |
| Prontos para execução com dependências | Exemplos de código focados |
| Projeto específico para cada linguagem | Referência didática |
| Ferramentas específicas para cada linguagem | Comparação entre linguagens |

As duas abordagens são valiosas: use a **pasta da solução** para projetos completos e os **exemplos completos** para aprendizado e consulta.

## Principais conclusões

Estas são as principais conclusões deste capítulo sobre os clientes:

- Podem ser usados tanto para descobrir quanto para invocar recursos no servidor.
- Podem iniciar um servidor enquanto ele próprio é iniciado (como neste capítulo) mas os clientes também podem se conectar a servidores em execução.
- São uma ótima maneira de testar os recursos do servidor, além de alternativas como o Inspector, conforme descrito no capítulo anterior.

## Verifique sua compreensão

Por que listar as ferramentas antes de chamar uma delas? A lista informa ao cliente quais ferramentas estão
disponíveis e quais entradas cada ferramenta espera.

## Recursos adicionais

- [Como criar clientes no MCP](https://modelcontextprotocol.io/quickstart/client)

## Exemplos

- [Calculadora em Java](../samples/java/calculator/README.md)
- [Calculadora em .NET](../../../../03-GettingStarted/samples/csharp)
- [Calculadora em JavaScript](../samples/javascript/README.md)
- [Calculadora em TypeScript](../samples/typescript/README.md)
- [Calculadora em Python](../../../../03-GettingStarted/samples/python)
- [Calculadora em Rust](../../../../03-GettingStarted/samples/rust)

## O que vem a seguir

- Próximo: [Criando um cliente com um LLM](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->