# Създаване на клиент

Този урок е насочен към [спецификацията на MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Ниво:** Начинаещо. **Ориентировъчно време:** 45–90 минути, без времето за настройка.
**Предварително условие:** [Първият ви сървър](../01-first-server/README.md).

**Път:** [Предишен: Първи сървър](../01-first-server/README.md) |
[Следващ: Клиент с LLM](../03-llm-client/README.md).

Клиентите са персонализирани приложения или скриптове, които комуникират директно с MCP сървър, за да заявяват ресурси, инструменти и подсказки. За разлика от инструмента за инспектиране, който предоставя графичен интерфейс за взаимодействие със сървъра, писането на собствен клиент позволява програмно и автоматизирано взаимодействие. Това дава възможност на разработчиците да интегрират възможностите на MCP в собствените си работни процеси, да автоматизират задачи и да създават персонализирани решения, съобразени с конкретните нужди.

## Общ преглед

В този урок се представя понятието за клиенти в екосистемата на протокола Model Context (MCP) . Ще научите как да напишете собствен клиент и да го свържете с MCP сървър.

## Цели на обучението

В края на този урок ще можете да:

- Разбирате какво може да прави един клиент.
- Напишете собствен клиент.
- Свържете клиента с MCP сървър и го тествате, за да се уверите, че сървърът работи според очакванията.

## Какво е необходимо за написването на клиент?

За да напишете клиент, ще трябва да направите следното:

- **Импортирайте правилните библиотеки**. Ще използвате същата библиотека като преди, но различни конструкции.
- **Създайте екземпляр на клиент**. Това включва създаване на екземпляр на клиент и свързването му с избрания транспортен метод.
- **Решете кои ресурси да изброите**. Вашият MCP сървър разполага с ресурси, инструменти и подсказки; трябва да решите кои от тях да изброите.
- **Интегрирайте клиента в хост приложението**. След като разберете възможностите на сървъра, трябва да го интегрирате в хост приложението си, така че при въвеждане на подсказка или друга команда от потребител да се извиква съответната функция на сървъра.

След като вече разбираме най-общо какво предстои, нека разгледаме пример.

### Коя заявка идва първа?

В `2026-07-28` няма `initialize` ръкостискане и няма задължително първо извикване.
Всяка заявка съдържа версията на протокола и възможностите на клиента в `_meta`,
така че и двата варианта са валидни като първа заявка:

| Първа заявка | Кога клиентът я избира | Какво връща сървърът |
| --- | --- | --- |
| `server/discover` | Първо иска да получи поддържаните версии и възможностите на сървъра, преди да направи каквото и да било. | `supportedVersions`, възможностите и информацията за сървъра. |
| `tools/list` (или всяка друга обикновена заявка) | Той вече знае коя версия иска. | Обикновеният резултат или `-32022` с поддържаните версии, ако версията е грешна. |

Сървърите ТРЯБВА да поддържат `server/discover`; клиентите МОЖЕ да го извикат. Няколко от
примерите по-долу първо извършват откриване; това е избор на тези клиенти, а не
правило на протокола. Стъпката `first-request-without-discovery` в
[транскрипта на обмена по протокола 3.17](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) доказва, че
другият ред на заявките работи и с реален сървър.

За незадължително упражнение с локален код и права за процеси опитайте
[упражнението за търсене на код чрез stdio в Python](./solution/python/code-lookup/README.md).
То използва временно хранилище и не изисква модел или облачен акаунт.

### Примерен клиент

Нека разгледаме този примерен клиент:

### TypeScript

Този завършен клиент се изпълнява от `solution/typescript` след `npm ci` и `npm run build`:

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

Клиентът, включен в хранилището, `for...in` цикълът му отпечатва индекси на ресурси, а не имената им. Ако сървърът не изброи конкретни
ресурси, той не отпечатва никакви индекси на ресурси; шаблоните се изброяват отделно.
ресурси; шаблоните се изброяват отделно.

## Упражнение: писане на клиент

Както беше споменато по-горе, нека отделим време, за да обясним кода; можете да пишете заедно с нас, ако желаете.
Изберете един език. Следните фрагменти надграждат един върху друг; при Python
поставете фрагментите за изброяване и извикване в свързания `async with`
блок, преди той да приключи. Свързаните решения съдържат завършени файлове.

### -1- Импортиране на библиотеките

Импортирайте библиотеките за клиента и транспорта. С **stdio**, клиентът стартира
локален сървър и обменя съобщения чрез стандартните му вход и изход.
За сървър, хостван отделно, вижте
[Streamable HTTP](../06-http-streaming/README.md). По-старият транспорт HTTP+SSE
е оттеглен; не го използвайте в нови реализации.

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

За Java ще създадете клиент, който се свързва с MCP сървъра от предишното упражнение. Използвайки същата структура на проект Java Spring Boot, както в [Първи стъпки с MCP сървър](../../../../03-GettingStarted/01-first-server/solution/java), създайте нов Java клас с име `SDKClient` в папката `src/main/java/com/microsoft/mcp/sample/client/` и добавете следните импорти:

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

Трябва да добавите следните зависимости към файла `Cargo.toml` .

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

След това можете да импортирате необходимите библиотеки в кода на клиента си.

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

Нека преминем към създаването на екземпляр.

### -2- Създаване на екземпляр на клиент и транспорт

Трябва да създадем екземпляр на транспорта и на клиента:

#### TypeScript

Задайте изрично конкретната ревизия. `connect()` изпълнява `server/discover`; ако сървърът не предлага тази версия, операцията се проваля, вместо тихомълком да премине към по-стара версия.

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

В този пример `StdioServerParameters` идентифицира процеса на сървъра.
`main` свързва клиента, изпраща заявка за откриване, проверява отговора
и приема обявените от сървъра възможности. Началната точка се изпълнява `main`
с `asyncio.run`.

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

В предходния код сме:

- Импортирали необходимите библиотеки.
- Създали stdio транспорт и клиент `mcpClient`. Последният ще използваме за изброяване и извикване на функциите на MCP сървъра.

Аргументът сочи към компилиран DLL файл на сървъра. Създайте проекта на сървъра
[в съседната папка](./solution/server/README.md) преди да стартирате този клиент.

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

В предходния код сме:

- Създали метод main, който настройва транспорт Streamable HTTP, насочен към `http://localhost:8080`; той комуникира със стандартната MCP крайна точка на сървъра, `/mcp`.
- Създали клас на клиента, който приема транспорта като параметър на конструктора.
- Създали синхронен клиент от пакета `io.modelcontextprotocol.modern` на официалния SDK и извършили откриване `2026-07-28`.
- Използвайте `HttpClientMcpTransport` за заявки Streamable HTTP, без остаряла инициализация или протоколни сесии.

#### Rust

Клиентът за Rust, включен в хранилището, стартира сървъра от `03-GettingStarted/01-first-server/solution/rust`. Той използва откриване, като `2026-07-28` е единствената предпочитана версия.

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

### -3- Изброяване на функциите на сървъра

Сега разполагаме с клиент, който може да се свърже, когато програмата се изпълни. Той обаче всъщност не изброява функциите му, затова нека направим това сега:

#### TypeScript

Проверете функциите, обявени от сървъра:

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

Тук изброяваме наличните ресурси, `list_resources()` както и инструментите, `list_tools` и ги отпечатваме.

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

По-горе е даден пример как можем да изброим инструментите на сървъра. След това отпечатваме името на всеки инструмент.

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

В предходния код сме:

- Извикали `client.tools().list()` за да получим инструментите на сървъра.
- Получили `ListToolsResult` , който съдържа информация за всички инструменти, включително имената, описанията и схемите им за входни данни.

Протоколът вече не дефинира `ping`. Когато трябва да проверите поддръжката на версия или възможностите, извикайте `server/discover`.

Чудесно, вече сме получили всички функции. Сега въпросът е: кога ги използваме? Този клиент е доста прост, в смисъл че ще трябва изрично да извикваме функциите, когато ни потрябват. В следващата глава ще създадем по-усъвършенстван клиент, който има достъп до собствен голям езиков модел (LLM). Засега обаче нека видим как можем да извикаме функциите на сървъра:

#### Rust

Във функцията `main` , след свързването на клиента прочетете информацията за сървъра и изброете някои от функциите му. Няма `initialize` ръкостискане; всяка заявка съдържа собствените си метаданни на протокола.

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -4- Извикване на функции

За да извикаме функциите, трябва да посочим правилните аргументи, а в някои случаи и името на функцията, която искаме да извикаме.

#### TypeScript

Прочетете поздрава, вземете подсказката за преглед и извикайте събиране:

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

В предходния код сме:

- Извикали ресурс с име `greeting` чрез `read_resource`.
- Извикали инструмент с име `add` чрез `call_tool`.

#### .NET

1. Нека добавим код за извикване на инструмент:

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. За да отпечатате резултата, ето код за обработването му:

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

В предходния код сме:

- Извикали инструменти на калкулатора чрез `client.tool(...).arguments(...).call()` съвременния builder на SDK.
- При всяко извикване на инструмент се задават името на инструмента и `Map` обект с аргументите
- Инструментите на сървъра очакват конкретни имена на параметри (като „a“ и „b“ за математически операции).
- Резултатите се връщат като обекти `CallToolResult` с отговора от сървъра.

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

### -5- Стартиране на клиента

За да стартирате клиента, въведете следната команда в терминала:

#### TypeScript

От `solution/typescript`изпълнете:

```sh
npm ci
npm run build
npm run client
```

Клиентът стартира съседния `build/index.js` сървър; не е необходим отделен терминал за сървъра.

#### Python

От `solution/python`следвайте неговите
[инструкции за настройка](./solution/python/README.md), а след това изпълнете:

```sh
python client.py
```

#### .NET

Създайте проекта на сървъра [в съседната папка](./solution/server/README.md), а след това изпълнете
клиента от `solution/dotnet`:

```sh
dotnet run
```

#### Java

Първо се уверете, че MCP сървърът работи на `http://localhost:8080`. След това стартирайте клиента:

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

Като алтернатива можете да стартирате целия проект на клиента, предоставен в папката с решенията `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

От `solution/rust`следвайте
[ръководството за настройка на Rust](./solution/rust/README.md), а след това изпълнете:

```bash
cargo fmt
cargo run
```

## Задача

В тази задача ще приложите наученото за създаването на клиент, като създадете собствен клиент.

Ето сървър, който можете да извикате чрез кода на клиента си. Опитайте да добавите още функции към сървъра, за да го направите по-интересен.

### TypeScript

Използвайте този актуален сървър за задачата. Добавете още един инструмент, след което разширете клиента с фиксираната версия, така че да го извиква:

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

Вижте официалните примери за добавяне на [подсказки](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) и [ресурси](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

Освен това вижте тази връзка, за да разберете как да извиквате [подсказки и ресурси](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

В [предишния раздел](../../../../03-GettingStarted/01-first-server)научихте как да създадете прост MCP сървър с Rust. Можете да продължите да го надграждате или да разгледате тази връзка за още примери за MCP сървъри, базирани на Rust: [Примери за MCP сървъри](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## Решение

Папката **с решението** съдържа клиенти за отделните езици. Някои стартират
локален сървър, докато Java клиентът се свързва с работещ отделно сървър.
Възможностите и настройките са различни; следвайте README файла за съответния език.

### 📁 Структура на решението

Изберете език в [индекса на решенията](./solution/README.md). Всяко решение
има собствени файлове на проекта и ръководство за настройка. Директорията `solution/server` съдържа допълнителен .NET сървър.
съдържа допълнителен .NET сървър.

### 🚀 Какво включва всяко решение

Всяко езиково решение включва проект или скрипт и файл README
с инструкции за настройка и изпълнение.

### 📖 Използване на решенията

Следвайте README файла за избрания език, за да инсталирате зависимостите, да създадете и стартирате
клиента. **Примерен изход от TypeScript** включва обект за подсказка и поздрав
шаблон, текста на ресурс и резултат от инструмент. Например:

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

За пълната документация и инструкции стъпка по стъпка вижте: **[📖 Документация на решението](./solution/README.md)**

## 🎯 Пълни примери

Тези самостоятелни примери илюстрират различни операции с клиенти. Те не
реализират всички едни и същи функции и не използват един и същ транспорт.

### Налични пълни примери

| Език | Файл | Описание |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | Java клиент, използващ Streamable HTTP |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | Пълен C# клиент, използващ stdio транспорт с автоматично стартиране на сървъра |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | TypeScript клиент, демонстриращ инструменти, ресурс и подкана |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | Асинхронен Python клиент, който следва курсорите за страниране, за да изброи всички налични инструменти |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | Актуален Rust клиент, използващ Tokio за асинхронни операции |

**Какво го замени:** Дублиращият се списък за Rust беше премахнат, защото използваше
остарелия жизнен цикъл и несъществуващ път към съседен сървър. Използвайте изпълнимото
[решение за Rust](./solution/rust/README.md), което избира съвременното откриване.
Вижте [дневника на промените от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
за премахнатото ръкостискане.

### Първи стъпки с пълните примери

1. **Изберете предпочитания от вас език** от таблицата по-горе
2. **Прегледайте целия файл с примера** за да разберете пълната реализация
3. **Стартирайте примера** с помощта на [`complete_examples.md`](./complete_examples.md)
   или ръководството за решението на Rust
4. **Променете и разширете** примера за конкретния си случай на употреба

За подробна документация относно изпълнението и персонализирането на тези примери вижте: **[📖 Документация за пълните примери](./complete_examples.md)**

### 💡 Решение спрямо пълни примери

| **Папка на решението** | **Пълни примери** |
|--------------------|--------------------- |
| Пълна структура на проекта с файлове за изграждане | Реализации в един файл |
| Готови за изпълнение със зависимости | Фокусирани примери на код |
| Проект, специфичен за езика | Образователен справочник |
| Инструменти, специфични за езика | Сравнение между езици |

И двата подхода са ценни — използвайте **папката на решението** за пълни проекти, а **пълните примери** за обучение и справка.

## Основни изводи

Основните изводи за клиентите от тази глава са следните:

- Могат да се използват както за откриване, така и за извикване на функции на сървъра.
- Могат да стартират сървър, докато самите те се стартират (както в тази глава) но клиентите могат да се свързват и с вече работещи сървъри.
- Чудесен начин са да изпробвате възможностите на сървъра, наред с алтернативи като Inspector, описан в предишната глава.

## Проверете разбирането си

Защо трябва да изброите инструментите, преди да извикате някой от тях? Списъкът показва на клиента кои инструменти са
налични и какъв вход очаква всеки от тях.

## Допълнителни ресурси

- [Създаване на клиенти в MCP](https://modelcontextprotocol.io/quickstart/client)

## Примери

- [Калкулатор на Java](../samples/java/calculator/README.md)
- [Калкулатор на .NET](../../../../03-GettingStarted/samples/csharp)
- [Калкулатор на JavaScript](../samples/javascript/README.md)
- [Калкулатор на TypeScript](../samples/typescript/README.md)
- [Калкулатор на Python](../../../../03-GettingStarted/samples/python)
- [Калкулатор на Rust](../../../../03-GettingStarted/samples/rust)

## Какво следва

- Следващо: [Създаване на клиент с LLM](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->