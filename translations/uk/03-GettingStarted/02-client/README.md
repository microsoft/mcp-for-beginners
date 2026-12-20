# Створення клієнта

Цей урок присвячено [специфікації MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Рівень:** Початковий. **Орієнтовний час:** 45–90 хвилин, без урахування налаштування.
**Необхідні знання:** [Ваш перший сервер](../01-first-server/README.md).

**Послідовність навчання:** [Попередній: Перший сервер](../01-first-server/README.md) |
[Наступний: Клієнт із LLM](../03-llm-client/README.md).

Клієнти — це спеціальні програми або сценарії, які безпосередньо взаємодіють із MCP-сервером, щоб запитувати ресурси, інструменти й підказки. На відміну від використання інспектора, який забезпечує графічний інтерфейс для взаємодії із сервером, написання власного клієнта дає змогу програмно автоматизувати взаємодію. Це дозволяє розробникам інтегрувати можливості MCP у власні робочі процеси, автоматизувати завдання й створювати спеціальні рішення відповідно до конкретних потреб.

## Огляд

У цьому уроці розглядається концепція клієнтів в екосистемі протоколу контексту моделі (MCP) . Ви навчитеся писати власний клієнт і підключати його до MCP-сервера.

## Цілі навчання

Після завершення цього уроку ви зможете:

- Розуміти, що може робити клієнт.
- Написати власний клієнт.
- Підключити клієнт до MCP-сервера й протестувати його, щоб переконатися, що сервер працює належним чином.

## Що потрібно для написання клієнта?

Щоб написати клієнт, потрібно виконати такі дії:

- **Імпортувати потрібні бібліотеки**. Ви використовуватимете ту саму бібліотеку, що й раніше, але інші конструкції.
- **Створити екземпляр клієнта**. Для цього потрібно створити екземпляр клієнта й підключити його за допомогою вибраного методу транспортування.
- **Вирішити, які ресурси перелічити**. Ваш MCP-сервер містить ресурси, інструменти й підказки; потрібно вирішити, що саме перелічувати.
- **Інтегрувати клієнт у хостову програму**. Дізнавшись про можливості сервера, потрібно інтегрувати його з хостовою програмою, щоб у разі введення користувачем підказки або іншої команди викликалася відповідна функція сервера.

Тепер, коли ми загалом розуміємо, що збираємося робити, розгляньмо приклад.

### Який запит надсилати першим?

У `2026-07-28` немає `initialize` рукостискання й немає обов’язкового першого виклику.
Кожен запит містить версію протоколу й можливості клієнта в `_meta`,
тому обидва варіанти підходять як перший запит:

| Перший запит | Коли клієнт обирає його | Що повертає сервер |
| --- | --- | --- |
| `server/discover` | Спочатку він хоче дізнатися про підтримувані версії й можливості сервера. | `supportedVersions`, можливості та інформацію про сервер. |
| `tools/list` (або будь-який інший звичайний запит) | Він уже знає, яку версію хоче використовувати. | Звичайний результат або `-32022` із підтримуваними версіями, якщо версія не підходить. |

Сервери МАЮТЬ реалізовувати `server/discover`; клієнти МОЖУТЬ викликати цей метод. У кількох наведених нижче
прикладах спочатку виконується виявлення; так вирішили зробити ці клієнти, але це не
правило протоколу. Крок `first-request-without-discovery` у
[транскрипті передавання даних 3.17](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) підтверджує, що
інший порядок працює зі справжнім сервером.

Щоб додатково попрактикуватися з локальним кодом і дозволами процесів, виконайте
[вправу з пошуку коду в Python через stdio](./solution/python/code-lookup/README.md).
Для неї використовується тимчасовий репозиторій; модель або хмарний обліковий запис не потрібні.

### Приклад клієнта

Розгляньмо цей приклад клієнта:

### TypeScript

Цей повний клієнт запускається з `solution/typescript` після `npm ci` і `npm run build`:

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

Клієнт, доданий до репозиторію, у своєму `for...in` циклі виводить індекси ресурсів, а не їхні
назви. Якщо сервер не перелічує конкретних ресурсів, він не виводить індекси ресурсів; шаблони перелічуються окремо.
Шаблони перелічуються окремо.

## Вправа: написання клієнта

Як уже згадувалося, давайте докладно розглянемо код; за бажанням можете писати його разом із нами.
Виберіть одну мову. Наведені далі фрагменти коду доповнюють один одного; для Python
розмістіть фрагменти з переліком і викликом усередині підключеного `async with`
блоку, перед його завершенням. У розв’язках за посиланнями наведено повні файли.

### -1- Імпорт бібліотек

Імпортуйте бібліотеки клієнта й транспортування. Для **stdio**, клієнт запускає
локальний сервер і обмінюється повідомленнями через стандартні потоки введення та виведення.
Інформацію про сервер, розміщений окремо, дивіться в розділі
[Потоковий HTTP](../06-http-streaming/README.md). Застарілий транспорт HTTP+SSE
не рекомендовано; не використовуйте його в нових реалізаціях.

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

У Java ви створите клієнт, який підключається до MCP-сервера з попередньої вправи. Використовуючи ту саму структуру проєкту Java Spring Boot, що й у розділі [Початок роботи з MCP-сервером](../../../../03-GettingStarted/01-first-server/solution/java), створіть новий клас Java під назвою `SDKClient` у папці `src/main/java/com/microsoft/mcp/sample/client/` і додайте такі імпорти:

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

Потрібно додати такі залежності до файлу `Cargo.toml` .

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

Після цього можна імпортувати потрібні бібліотеки у код клієнта.

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

Переходимо до створення екземпляра.

### -2- Створення екземплярів клієнта й транспорту

Потрібно створити екземпляр транспорту й екземпляр клієнта:

#### TypeScript

Явно зафіксуйте версію. `connect()` виконує `server/discover`; якщо сервер не підтримує цю версію, запит завершується помилкою, а не непомітно переходить на старішу версію.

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

У цьому прикладі `StdioServerParameters` визначає процес сервера.
`main` підключає клієнт, надсилає запит на виявлення й перевіряє відповідь,
а також використовує можливості, оголошені сервером. Точка входу запускається `main`
за допомогою `asyncio.run`.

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

У наведеному вище коді ми:

- Імпортували потрібні бібліотеки.
- Створили транспорт stdio і клієнт `mcpClient`. Останній використовуватимемо для переліку й виклику функцій MCP-сервера.

Аргумент указує на скомпільований DLL-файл сервера. Перед запуском цього клієнта
[зіберіть проєкт сервера](./solution/server/README.md) , розташований поруч.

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

У наведеному вище коді ми:

- Створили метод main, який налаштовує транспорт Streamable HTTP і спрямовує його на `http://localhost:8080`; він взаємодіє зі стандартною кінцевою точкою MCP сервера, `/mcp`.
- Створили клас клієнта, який отримує транспорт як параметр конструктора.
- Створіть синхронний клієнт із пакета `io.modelcontextprotocol.modern` офіційного SDK та виконайте виявлення `2026-07-28`.
- Використовуйте `HttpClientMcpTransport` для Streamable HTTP на кожен запит, без застарілої ініціалізації чи сеансів протоколу.

#### Rust

Клієнт Rust, доданий до репозиторію, запускає сервер із `03-GettingStarted/01-first-server/solution/rust`. Для виявлення він використовує `2026-07-28` як єдину бажану версію.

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

### -3- Перелік функцій сервера

Тепер у нас є клієнт, який може підключитися під час запуску програми. Однак він фактично не перелічує функції сервера, тож перейдемо до цього:

#### TypeScript

Перегляньте функції, оголошені сервером:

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

Тут ми перелічуємо доступні ресурси, `list_resources()` а також інструменти `list_tools` й виводимо їх.

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

Вище наведено приклад того, як можна перелічити інструменти на сервері. Потім ми виводимо назву кожного інструмента.

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

У наведеному вище коді ми:

- Викликали `client.tools().list()` для отримання інструментів сервера.
- Отримали `ListToolsResult` , що містить інформацію про всі інструменти, зокрема їхні назви, описи й схеми вхідних даних.

Протокол більше не визначає `ping`. Щоб перевірити підтримку версії або можливості, викличте `server/discover`.

Чудово, тепер ми отримали всі функції. Але коли ними користуватися? Цей клієнт досить простий — у тому сенсі, що нам потрібно явно викликати функції, коли вони потрібні. У наступному розділі ми створимо складнішого клієнта, який матиме доступ до власної великої мовної моделі (LLM). А поки подивімося, як викликати функції сервера:

#### Rust

У функції `main` після підключення клієнта отримайте інформацію про сервер і перелічіть деякі його функції. Рукостискання `initialize` не відбувається; кожен запит містить власні метадані протоколу.

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -4- Виклик функцій

Щоб викликати функції, потрібно вказати правильні аргументи, а в деяких випадках — назву функції, яку ми хочемо викликати.

#### TypeScript

Отримайте привітання, запит на перевірку й викличте додавання:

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

У наведеному вище коді ми:

- Викликали ресурс під назвою `greeting` за допомогою `read_resource`.
- Викликали інструмент під назвою `add` за допомогою `call_tool`.

#### .NET

1. Додаймо код для виклику інструмента:

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. Щоб вивести результат, скористайтеся таким кодом для його обробки:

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

У наведеному вище коді ми:

- Викликали інструменти калькулятора за допомогою `client.tool(...).arguments(...).call()` сучасного SDK.
- У кожному виклику інструмента вказується його назва та `Map` аргументів, потрібних цьому інструменту.
- Інструменти сервера очікують певні назви параметрів, (наприклад «a» і «b» для математичних операцій).
- Результати повертаються як об’єкти `CallToolResult` з відповіддю сервера.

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

### -5- Запуск клієнта

Щоб запустити клієнт, введіть у терміналі таку команду:

#### TypeScript

У `solution/typescript`виконайте:

```sh
npm ci
npm run build
npm run client
```

Клієнт запускає сусідній `build/index.js` сервер; запускати сервер в окремому терміналі не потрібно.

#### Python

У `solution/python`виконайте дії, описані в
[інструкціях із налаштування](./solution/python/README.md), а потім запустіть:

```sh
python client.py
```

#### .NET

Зберіть сусідній [проєкт сервера](./solution/server/README.md), а потім запустіть
клієнт із `solution/dotnet`:

```sh
dotnet run
```

#### Java

Спершу переконайтеся, що MCP-сервер запущено на `http://localhost:8080`. Потім запустіть клієнт:

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

Також можна запустити повний проєкт клієнта, наданий у папці розв’язків `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

У `solution/rust`виконайте дії, описані в
[посібнику з налаштування Rust](./solution/rust/README.md), а потім запустіть:

```bash
cargo fmt
cargo run
```

## Завдання

У цьому завданні ви застосуєте здобуті знання, щоб створити власний клієнт.

Ось сервер, до якого потрібно звертатися з коду клієнта. Спробуйте додати до сервера нові функції, щоб зробити його цікавішим.

### TypeScript

Використайте для завдання цей актуальний сервер. Додайте інший інструмент, а потім доповніть зафіксований клієнт, щоб викликати його:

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

Приклади додавання наведено в офіційних зразках: [підказок](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) і [ресурсів](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

Також перегляньте це посилання, щоб дізнатися, як викликати [підказки й ресурси](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

У [попередньому розділі](../../../../03-GettingStarted/01-first-server)ви дізналися, як створити простий MCP-сервер на Rust. Можете продовжити роботу над ним або переглянути це посилання з іншими прикладами MCP-серверів на Rust: [Приклади MCP-серверів](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## Розв’язок

У **папці розв’язків** містяться клієнти для різних мов. Деякі запускають
локальний сервер, тоді як клієнт Java підключається до окремо запущеного сервера.
Можливості й налаштування різняться; дотримуйтеся вказівок README для вибраної мови.

### 📁 Структура розв’язків

Виберіть мову в [індексі розв’язків](./solution/README.md). Кожен розв’язок має власні
файли проєкту й інструкції з налаштування. У `solution/server` каталозі
міститься додатковий сервер .NET.

### 🚀 Що містить кожен розв’язок

Кожен розв’язок для певної мови містить проєкт або сценарій і файл README
з інструкціями з налаштування й запуску.

### 📖 Використання розв’язків

Дотримуйтеся вказівок README для вибраної мови, щоб установити залежності, зібрати й запустити
клієнт. **Приклад виводу TypeScript** містить об’єкт підказки й привітання
шаблон, текст ресурсу та результат інструмента. Наприклад:

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

Повну документацію та покрокові інструкції див. у розділі: **[📖 Документація з рішення](./solution/README.md)**

## 🎯 Повноцінні приклади

Ці автономні приклади демонструють різні операції клієнтів. Вони не
реалізують однаковий набір функцій і не використовують однаковий транспорт.

### Доступні повноцінні приклади

| Мова | Файл | Опис |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | Клієнт Java з використанням Streamable HTTP |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | Повноцінний клієнт C# із транспортом stdio та автоматичним запуском сервера |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | Клієнт TypeScript, що демонструє інструменти, ресурс і промпт |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | Асинхронний клієнт Python, який проходить курсори пагінації, щоб перелічити всі доступні інструменти |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | Актуальний клієнт Rust, який використовує Tokio для асинхронних операцій |

**Що прийшло на заміну:** Повторний запис Rust було вилучено, оскільки він використовував
застарілий життєвий цикл і неіснуючий шлях до сусіднього сервера. Скористайтеся виконуваним
[рішенням Rust](./solution/rust/README.md), у якому вибрано сучасне виявлення.
Див. [журнал змін за 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
щоб дізнатися про вилучене рукостискання.

### Початок роботи з повноцінними прикладами

1. **Виберіть потрібну мову** з таблиці вище
2. **Перегляньте файл повного прикладу** щоб зрозуміти всю реалізацію
3. **Запустіть приклад** за допомогою [`complete_examples.md`](./complete_examples.md)
   або посібника з рішення Rust
4. **Змініть і розширте** приклад відповідно до ваших потреб

Докладну документацію про запуск і налаштування цих прикладів див. у розділі: **[📖 Документація з повноцінних прикладів](./complete_examples.md)**

### 💡 Рішення чи повноцінні приклади

| **Тека рішення** | **Повноцінні приклади** |
|--------------------|--------------------- |
| Повна структура проєкту з файлами збірки | Реалізації в одному файлі |
| Готові до запуску із залежностями | Приклади коду, зосереджені на окремих темах |
| Проєкт для конкретної мови | Навчальний довідник |
| Інструменти для конкретної мови | Порівняння різних мов |

Обидва підходи корисні: використовуйте **теку рішення** для повноцінних проєктів, а **повноцінні приклади** для навчання та довідки.

## Основні висновки

Основні висновки цього розділу щодо клієнтів:

- Можуть виявляти функції сервера та викликати їх.
- Можуть запускати сервер під час власного запуску (як у цьому розділі,) але клієнти також можуть підключатися до вже запущених серверів.
- Це чудовий спосіб перевірити можливості сервера поряд з альтернативами, як-от Inspector, описаним у попередньому розділі.

## Перевірте, що ви засвоїли

Навіщо перелічувати інструменти перед викликом одного з них? Список повідомляє клієнту, які інструменти
доступні та які вхідні дані потрібні кожному з них.

## Додаткові ресурси

- [Створення клієнтів у MCP](https://modelcontextprotocol.io/quickstart/client)

## Приклади

- [Калькулятор Java](../samples/java/calculator/README.md)
- [Калькулятор .NET](../../../../03-GettingStarted/samples/csharp)
- [Калькулятор JavaScript](../samples/javascript/README.md)
- [Калькулятор TypeScript](../samples/typescript/README.md)
- [Калькулятор Python](../../../../03-GettingStarted/samples/python)
- [Калькулятор Rust](../../../../03-GettingStarted/samples/rust)

## Що далі

- Далі: [Створення клієнта з LLM](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->