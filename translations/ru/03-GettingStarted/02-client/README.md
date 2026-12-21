# Создание клиента

В этом уроке рассматривается [спецификация MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Уровень:** Начальный. **Оценка времени:** 45–90 минут без учёта настройки.
**Предварительное условие:** [Ваш первый сервер](../01-first-server/README.md).

**Путь обучения:** [Предыдущий урок: Первый сервер](../01-first-server/README.md) |
[Следующий урок: Клиент с LLM](../03-llm-client/README.md).

Клиенты — это пользовательские приложения или скрипты, которые напрямую взаимодействуют с сервером MCP, запрашивая ресурсы, инструменты и промпты. В отличие от инструмента-инспектора, предоставляющего графический интерфейс для взаимодействия с сервером, собственный клиент позволяет программно автоматизировать взаимодействие. Это даёт разработчикам возможность интегрировать возможности MCP в собственные рабочие процессы, автоматизировать задачи и создавать решения, адаптированные к конкретным потребностям.

## Обзор

В этом уроке вводится понятие клиентов в экосистеме Model Context Protocol (MCP) . Вы узнаете, как написать собственный клиент и подключить его к серверу MCP.

## Цели обучения

К концу этого урока вы сможете:

- Понимать, что может делать клиент.
- Написать собственный клиент.
- Подключить клиент к серверу MCP и протестировать его, чтобы убедиться, что сервер работает как положено.

## Что нужно для написания клиента?

Чтобы написать клиент, потребуется выполнить следующие действия:

- **Импортировать нужные библиотеки**. Вы будете использовать ту же библиотеку, что и раньше, но другие конструкции.
- **Создать экземпляр клиента**. Для этого нужно создать экземпляр клиента и подключить его с помощью выбранного транспортного механизма.
- **Решить, какие ресурсы перечислять**. Сервер MCP предоставляет ресурсы, инструменты и промпты; вам нужно решить, что именно перечислять.
- **Интегрировать клиент в хост-приложение**. Определив возможности сервера, нужно интегрировать их в хост-приложение, чтобы при вводе пользователем промпта или другой команды вызывалась соответствующая функция сервера.

Теперь, когда мы в общих чертах понимаем, что собираемся делать, давайте рассмотрим пример.

### Какой запрос отправляется первым?

В `2026-07-28` нет `initialize` рукопожатия и обязательного первого вызова.
Каждый запрос содержит версию протокола и возможности клиента в `_meta`,
поэтому оба варианта подходят в качестве первого запроса:

| Первый запрос | Когда клиент выбирает этот вариант | Что возвращает сервер |
| --- | --- | --- |
| `server/discover` | Сначала он хочет получить поддерживаемые версии и возможности сервера. | `supportedVersions`, возможности и сведения о сервере. |
| `tools/list` (или любой другой обычный запрос) | Он уже знает, какую версию ему нужно использовать. | Обычный результат или `-32022` с поддерживаемыми версиями, если версия указана неверно. |

Серверы ДОЛЖНЫ реализовывать `server/discover`; клиенты МОГУТ вызывать этот метод. В некоторых
примерах ниже сначала выполняется обнаружение возможностей; так решили авторы этих клиентов, а не
правило протокола. Шаг `first-request-without-discovery` в
[текстовой трассировке обмена данными версии 3.17](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) доказывает, что
другой порядок работы поддерживается реальным сервером.

Для дополнительной практики с локальным кодом и разрешениями процессов попробуйте
[упражнение по поиску кода через stdio в Python](./solution/python/code-lookup/README.md).
В нём используется временный репозиторий, и для выполнения не нужна модель или учётная запись в облаке.

### Пример клиента

Давайте рассмотрим этот пример клиента:

### TypeScript

Этот полноценный клиент запускается из `solution/typescript` после `npm ci` и `npm run build`:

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

Включённый в репозиторий клиент `for...in` цикл выводит индексы ресурсов, а не их
названия. Если сервер не перечисляет конкретные ресурсы, индексы не выводятся;
шаблоны перечисляются отдельно.

## Упражнение: написание клиента

Как уже говорилось, давайте подробно разберём код; при желании можете писать его параллельно.
Выберите один язык. Приведённые далее фрагменты кода дополняют друг друга; в случае Python
поместите фрагменты с перечислением и вызовом внутрь подключённого блока `async with`
до его завершения. По ссылкам доступны полные файлы с решениями.

### -1- Импорт библиотек

Импортируйте библиотеки клиента и транспортного механизма. При использовании **stdio**, клиент запускает
локальный сервер и обменивается сообщениями через стандартные потоки ввода и вывода.
Сведения об отдельно размещённом сервере см. в разделе
[Streamable HTTP](../06-http-streaming/README.md). Устаревший транспорт HTTP+SSE
считается устаревшим; не используйте его в новых реализациях.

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

В Java вы создадите клиент, который подключается к серверу MCP из предыдущего упражнения. Используя ту же структуру проекта Java Spring Boot, что и в разделе [Начало работы с сервером MCP](../../../../03-GettingStarted/01-first-server/solution/java), создайте новый класс Java с именем `SDKClient` в папке `src/main/java/com/microsoft/mcp/sample/client/` и добавьте следующие импорты:

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

В файл `Cargo.toml` нужно добавить следующие зависимости.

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

Затем в коде клиента можно импортировать необходимые библиотеки.

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

Перейдём к созданию экземпляра.

### -2- Создание экземпляров клиента и транспортного механизма

Нужно создать экземпляры транспортного механизма и клиента:

#### TypeScript

Явно зафиксируйте ревизию. `connect()` выполняет `server/discover`; если сервер не поддерживает эту версию, произойдёт сбой, а не незаметный переход на более старую версию.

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

В этом примере `StdioServerParameters` задаёт процесс сервера.
`main` подключает клиент, отправляет запрос обнаружения возможностей, проверяет ответ
и принимает объявленные сервером возможности. Точка входа запускается `main`
с помощью `asyncio.run`.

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

В приведённом выше коде мы:

- Импортировали необходимые библиотеки.
- Создали транспорт stdio и клиент `mcpClient`. Последний понадобится для перечисления и вызова функций сервера MCP.

Аргумент указывает на скомпилированную DLL сервера. Перед запуском этого клиента
[соберите проект сервера](./solution/server/README.md) из соседней папки.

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

В приведённом выше коде мы:

- Создали метод main, который настраивает транспорт Streamable HTTP, указывающий на `http://localhost:8080`; он взаимодействует с конечной точкой MCP сервера по умолчанию, `/mcp`.
- Создали класс клиента, принимающий транспортный механизм в качестве параметра конструктора.
- Создайте синхронный клиент из пакета `io.modelcontextprotocol.modern` официального SDK и выполните обнаружение возможностей `2026-07-28`.
- Используйте `HttpClientMcpTransport` для запросов Streamable HTTP, без устаревшей инициализации или сеансов протокола.

#### Rust

Включённый в репозиторий клиент Rust запускает сервер из `03-GettingStarted/01-first-server/solution/rust`. Для обнаружения он использует `2026-07-28` как единственную предпочтительную версию.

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

### -3- Перечисление возможностей сервера

Теперь у нас есть клиент, способный подключиться к серверу при запуске программы. Но он пока не перечисляет его возможности, поэтому займёмся этим:

#### TypeScript

Проверьте возможности, объявленные сервером:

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

Здесь мы перечисляем доступные ресурсы, `list_resources()` а также инструменты `list_tools` и выводим их на экран.

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

Выше показан пример перечисления инструментов сервера. Затем для каждого инструмента мы выводим его имя.

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

В приведённом выше коде мы:

- Вызвали `client.tools().list()` для получения инструментов сервера.
- Получили `ListToolsResult` содержащий сведения обо всех инструментах, в том числе их имена, описания и схемы входных данных.

Протокол больше не определяет `ping`. Чтобы проверить поддержку версии или возможности, вызовите `server/discover`.

Отлично, теперь мы получили все возможности. Но когда их использовать? Этот клиент довольно простой: в том смысле, что нужные возможности необходимо вызывать явно. В следующей главе мы создадим более продвинутый клиент с доступом к собственной большой языковой модели — LLM. А пока посмотрим, как вызывать возможности сервера:

#### Rust

В функции `main` после подключения клиента получите сведения о сервере и перечислите некоторые его возможности. Рукопожатия `initialize` нет; каждый запрос содержит собственные метаданные протокола.

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -4- Вызов возможностей

Чтобы вызывать возможности, нужно указывать правильные аргументы, а в некоторых случаях — имя вызываемой функции.

#### TypeScript

Прочитайте приветствие, получите промпт для проверки и вызовите сложение:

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

В приведённом выше коде мы:

- Вызвали ресурс с именем `greeting` с помощью `read_resource`.
- Вызвали инструмент с именем `add` с помощью `call_tool`.

#### .NET

1. Добавим код для вызова инструмента:

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. Вот код для обработки и вывода результата:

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

В приведённом выше коде мы:

- Вызвали инструменты калькулятора с помощью метода `client.tool(...).arguments(...).call()` builder современного SDK.
- Для каждого вызова инструмента указываются его имя и `Map` набор аргументов, необходимых этому инструменту.
- Инструменты сервера ожидают определённые имена параметров (например «a» и «b» для математических операций).
- Результаты возвращаются в виде объектов `CallToolResult` с ответом сервера.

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

### -5- Запуск клиента

Чтобы запустить клиент, введите в терминале следующую команду:

#### TypeScript

Из `solution/typescript`выполните команду:

```sh
npm ci
npm run build
npm run client
```

Клиент запускает соседний `build/index.js` сервер; запускать сервер в отдельном терминале не требуется.

#### Python

Перейдите в `solution/python`и следуйте инструкциям по
[настройке](./solution/python/README.md), затем выполните команду:

```sh
python client.py
```

#### .NET

Соберите соседний проект [сервера](./solution/server/README.md), затем запустите
клиент из `solution/dotnet`:

```sh
dotnet run
```

#### Java

Сначала убедитесь, что сервер MCP запущен на `http://localhost:8080`. Затем запустите клиент:

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

Также можно запустить полный проект клиента из папки с решением `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

Перейдите в `solution/rust`и следуйте
[руководству по настройке Rust](./solution/rust/README.md), затем выполните команду:

```bash
cargo fmt
cargo run
```

## Задание

В этом задании вы примените полученные знания о создании клиента и напишете собственного клиента.

Вот сервер, который можно вызывать из кода клиента. Попробуйте добавить серверу дополнительные возможности, чтобы сделать его интереснее.

### TypeScript

Используйте для задания этот сервер. Добавьте ещё один инструмент, а затем дополните закреплённый клиент, чтобы он вызывал его:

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

В официальных примерах показано, как добавлять [промпты](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) и [ресурсы](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

Также изучите эту ссылку, чтобы узнать, как вызывать [промпты и ресурсы](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

В [предыдущем разделе](../../../../03-GettingStarted/01-first-server)вы узнали, как создать простой сервер MCP на Rust. Можете продолжить его разрабатывать или перейти по этой ссылке, чтобы посмотреть другие примеры серверов MCP на Rust: [Примеры серверов MCP](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## Решение

В **папке с решением** находятся клиенты для разных языков. Некоторые запускают
локальный сервер, а клиент Java подключается к отдельно запущенному серверу.
Возможности и настройка различаются; следуйте инструкциям в README для выбранного языка.

### 📁 Структура решения

Выберите язык в [списке решений](./solution/README.md). У каждого решения
есть собственные файлы проекта и руководство по настройке. В `solution/server` каталоге
находится дополнительный сервер .NET.

### 🚀 Что входит в каждое решение

Каждое решение для конкретного языка включает проект или скрипт и файл README
с инструкциями по настройке и запуску.

### 📖 Использование решений

Следуйте инструкциям в README для выбранного языка, чтобы установить зависимости, собрать и запустить
клиент. **Пример вывода TypeScript** включает объект промпта и приветствие
шаблон, текст ресурса и результат выполнения инструмента. Например:

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

Полную документацию и пошаговые инструкции см. в разделе: **[📖 Документация по решению](./solution/README.md)**

## 🎯 Полные примеры

Эти автономные примеры демонстрируют различные операции клиента. Они не
реализуют одинаковый набор функций и не используют одинаковый транспорт.

### Доступные полные примеры

| Язык | Файл | Описание |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | Клиент Java, использующий Streamable HTTP |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | Полный клиент на C# с использованием транспорта stdio с автоматическим запуском сервера |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | Клиент TypeScript, демонстрирующий инструменты, ресурс и промпт |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | Асинхронный клиент Python, который использует курсоры пагинации, чтобы получить список всех доступных инструментов |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | Актуальный клиент Rust, использующий Tokio для асинхронных операций |

**Что пришло на смену этому:** Повторяющийся пример на Rust удалили, поскольку в нём использовался
устаревший жизненный цикл и несуществующий путь к соседнему серверу. Используйте запускаемое
[решение на Rust](./solution/rust/README.md), в котором применяется современное обнаружение.
См. [журнал изменений от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
сведения об удалённом рукопожатии.

### Начало работы с полными примерами

1. **Выберите предпочтительный язык** из таблицы выше
2. **Изучите файл с полным примером** чтобы понять реализацию целиком
3. **Запустите пример** с помощью [`complete_examples.md`](./complete_examples.md)
   или руководства по решению на Rust
4. **Измените и расширьте** пример для своего конкретного случая

Подробную документацию по запуску и настройке этих примеров см. в разделе: **[📖 Документация по полным примерам](./complete_examples.md)**

### 💡 Решение и полные примеры

| **Папка с решением** | **Полные примеры** |
|--------------------|--------------------- |
| Полная структура проекта с файлами сборки | Реализации в одном файле |
| Готово к запуску с зависимостями | Примеры кода, посвящённые отдельным темам |
| Проект для конкретного языка | Учебный справочник |
| Инструменты для конкретного языка | Сравнение между языками |

Оба подхода полезны — используйте **папку с решением** для полноценных проектов, а **полные примеры** для обучения и справки.

## Основные выводы

Основные выводы этой главы о клиентах:

- Можно использовать как для обнаружения возможностей сервера, так и для их вызова.
- Могут запускать сервер одновременно с собственным запуском (как в этой главе) но клиенты также могут подключаться к уже запущенным серверам.
- Это отличный способ проверить возможности сервера наряду с такими альтернативами, как Inspector, описанный в предыдущей главе.

## Проверьте свои знания

Зачем перечислять инструменты перед вызовом одного из них? Список сообщает клиенту, какие инструменты
доступны и какие входные данные требуются каждому из них.

## Дополнительные ресурсы

- [Создание клиентов в MCP](https://modelcontextprotocol.io/quickstart/client)

## Примеры

- [Калькулятор на Java](../samples/java/calculator/README.md)
- [Калькулятор на .NET](../../../../03-GettingStarted/samples/csharp)
- [Калькулятор на JavaScript](../samples/javascript/README.md)
- [Калькулятор на TypeScript](../samples/typescript/README.md)
- [Калькулятор на Python](../../../../03-GettingStarted/samples/python)
- [Калькулятор на Rust](../../../../03-GettingStarted/samples/rust)

## Что дальше

- Далее: [Создание клиента с помощью LLM](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->