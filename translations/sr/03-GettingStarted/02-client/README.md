# Креирање клијента

Ова лекција је намењена [MCP спецификацији 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Ниво:** Почетни. **Процењено време:** 45–90 минута, не рачунајући подешавање.
**Предуслов:** [Ваш први сервер](../01-first-server/README.md).

**Путовање:** [Претходно: Први сервер](../01-first-server/README.md) |
[Следеће: Клијент са LLM-ом](../03-llm-client/README.md).

Клијенти су прилагођене апликације или скрипте које директно комуницирају са MCP сервером ради приступа ресурсима, алаткама и упитима. За разлику од коришћења алатке за инспекцију, која пружа графички интерфејс за интеракцију са сервером, писање сопственог клијента омогућава програмску и аутоматизовану интеракцију. Тако програмери могу да интегришу могућности MCP-а у сопствене токове рада, аутоматизују задатке и праве прилагођена решења за посебне потребе.

## Преглед

Ова лекција представља концепт клијената у оквиру екосистема протокола Model Context (MCP) Научићете како да напишете сопственог клијента и повежете га са MCP сервером.

## Циљеви учења

До краја ове лекције моћи ћете да:

- Разумете шта клијент може да ради.
- Напишете сопственог клијента.
- Повежете клијента са MCP сервером и тестирате га да бисте се уверили да сервер ради како се очекује.

## Шта је потребно за писање клијента?

Да бисте написали клијента, потребно је да урадите следеће:

- **Увезите одговарајуће библиотеке**. Користићете исту библиотеку као и раније, само другачије конструкције.
- **Направите инстанцу клијента**. То подразумева креирање инстанце клијента и повезивање са изабраним транспортом.
- **Одлучите које ресурсе ћете приказати**. MCP сервер садржи ресурсе, алатке и упите; треба да одлучите које ћете приказати.
- **Интегришите клијента у апликацију домаћина**. Када сазнате које могућности сервер нуди, треба да га интегришете у апликацију домаћина како би се одговарајућа функција сервера позвала када корисник унесе упит или другу команду.

Сада када на високом нивоу разумемо шта ћемо радити, погледајмо пример.

### Који захтев се шаље први?

У `2026-07-28` не постоји `initialize` руковање почетном везом нити обавезан први позив.
Сваки захтев садржи верзију протокола и могућности клијента у `_meta`,
па су оба следећа захтева исправна као први захтеви:

| Први захтев | Када клијент изабере овај захтев | Шта сервер враћа |
| --- | --- | --- |
| `server/discover` | Пре било какве друге радње потребне су му подржане верзије и могућности сервера. | `supportedVersions`, могућности и информације о серверу. |
| `tools/list` (или било који други уобичајени захтев) | Већ зна коју верзију жели. | Уобичајени резултат или `-32022` са подржаним верзијама ако је верзија погрешна. |

Сервери МОРАЈУ да имплементирају `server/discover`; клијенти МОГУ да га позову. Неколико
примера у наставку прво откривају могућности; то је избор тих клијената, а не
правило протокола. Корак `first-request-without-discovery` у
[3.17 транскрипту на нивоу протокола](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) показује да
и други редослед функционише са стварним сервером.

За необавезну вежбу са локалним кодом и дозволама за процесе, испробајте
[вежбу проналажења кода преко Python stdio-а](./solution/python/code-lookup/README.md).
Она користи привремени репозиторијум и не захтева модел нити налог за услугу у облаку.

### Пример клијента

Погледајмо овај пример клијента:

### TypeScript

Овај комплетан клијент покреће се из `solution/typescript` после `npm ci` и `npm run build`:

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

Клијент у репозиторијуму `for...in` петљом исписује индексе ресурса, а не њихова
имена. Не исписује индексе ресурса ако сервер не наведе конкретне
ресурсе; шаблони се приказују засебно.

## Вежба: Писање клијента

Као што је речено, детаљно ћемо објаснити код, а слободно пратите и пишите код заједно са нама ако желите.
Изаберите један језик. Следећи исечци се надовезују један на други; за Python
уметните исечке за навођење и позивање у повезани `async with`
блок, пре његовог завршетка. Повезана решења садрже комплетне датотеке.

### -1- Увоз библиотека

Увезите клијентске и транспортне библиотеке. Са **stdio-ом**, клијент покреће
локални сервер и размењује поруке преко стандардног улаза и излаза.
За сервер који се хостује засебно погледајте
[Streamable HTTP](../06-http-streaming/README.md). Старији HTTP+SSE
транспорт је застарео; немојте га користити у новим имплементацијама.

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

За Java ћете направити клијента који се повезује са MCP сервером из претходне вежбе. Користећи исту структуру Java Spring Boot пројекта као у [Увод у MCP сервер](../../../../03-GettingStarted/01-first-server/solution/java), направите нову Java класу под називом `SDKClient` у фасцикли `src/main/java/com/microsoft/mcp/sample/client/` и додајте следеће увозе:

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

Потребно је да у датотеку `Cargo.toml` додате следеће зависности.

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

Затим у коду клијента можете да увезете потребне библиотеке.

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

Пређимо на креирање инстанци.

### -2- Креирање инстанци клијента и транспорта

Треба да направимо инстанцу транспорта и инстанцу клијента:

#### TypeScript

Изричито задајте ревизију. `connect()` обавља `server/discover`; уместо да неприметно пређе на старију верзију, сервер који не нуди ову верзију доводи до грешке.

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

У овом примеру, `StdioServerParameters` одређује процес сервера.
`main` повезује клијента, шаље захтев за откривање могућности, проверава одговор
и усваја могућности које је сервер објавио. Улазна тачка се покреће `main`
са `asyncio.run`.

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

У претходном коду смо:

- Увезли потребне библиотеке.
- Направили stdio транспорт и клијента `mcpClient`. Клијента ћемо користити за навођење и позивање функција MCP сервера.

Аргумент упућује на компајлирану DLL датотеку сервера. Пре покретања овог клијента направите
[серверски пројекат](./solution/server/README.md) који се налази поред њега.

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

У претходном коду смо:

- Направили главни метод који подешава Streamable HTTP транспорт усмерен ка `http://localhost:8080`; он комуницира са подразумеваном MCP крајњом тачком сервера, `/mcp`.
- Направили класу клијента која прихвата транспорт као параметар конструктора.
- Направите синхроног клијента из пакета `io.modelcontextprotocol.modern` званичног SDK-а и откријте `2026-07-28`.
- Користите `HttpClientMcpTransport` за Streamable HTTP по сваком захтеву, без застареле иницијализације или протоколских сесија.

#### Rust

Rust клијент у репозиторијуму покреће сервер из `03-GettingStarted/01-first-server/solution/rust`. За откривање могућности користи `2026-07-28` као једину жељену верзију.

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

### -3- Навођење функција сервера

Сада имамо клијента који може да се повеже када се програм покрене. Међутим, он заправо не приказује функције, па ћемо сада то додати:

#### TypeScript

Прегледајте функције које је сервер објавио:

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

Овде наводимо доступне ресурсе, `list_resources()` као и алатке, `list_tools` и исписујемо их.

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

Ово је пример навођења алатки на серверу. Затим исписујемо назив сваке алатке.

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

У претходном коду смо:

- Позвали `client.tools().list()` да бисмо добили алатке сервера.
- Добили смо `ListToolsResult` који садржи информације о свим алаткама, укључујући њихова имена, описе и шеме улаза.

Протокол више не дефинише `ping`. Када треба да проверите подршку за верзију или могућности, позовите `server/discover`.

Одлично, сада смо обухватили све функције. Следеће питање је: када их користимо? Овај клијент је прилично једноставан у смислу да функције морамо изричито да позовемо када желимо да их користимо. У следећем поглављу направићемо напреднијег клијента који има приступ сопственом великом језичком моделу, LLM-у. За сада погледајмо како можемо да позовемо функције сервера:

#### Rust

У функцији `main` , након повезивања клијента, прочитајте информације о серверу и наведите неке његове функције. Не постоји `initialize` руковање почетном везом; сваки захтев садржи сопствене метаподатке протокола.

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -4- Позивање функција

Да бисмо позвали функције, морамо да наведемо исправне аргументе и, у неким случајевима, име функције коју желимо да позовемо.

#### TypeScript

Прочитајте поздравну поруку, преузмите упит за преглед и позовите сабирање:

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

У претходном коду смо:

- Позвали ресурс под називом `greeting` помоћу `read_resource`.
- Позвали алатку под називом `add` помоћу `call_tool`.

#### .NET

1. Додајмо код за позивање алатке:

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. Ево кода за обраду и испис резултата:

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

У претходном коду смо:

- Позвали алатке калкулатора помоћу `client.tool(...).arguments(...).call()` конструктора модерног SDK-а.
- Сваки позив алатке наводи име алатке и `Map` аргумената које алатка захтева.
- Алатке сервера очекују одређена имена параметара, (као што су „a“ и „b“ за математичке операције).
- Резултати се враћају као `CallToolResult` објекти који садрже одговор сервера.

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

### -5- Покретање клијента

Да бисте покренули клијента, унесите следећу команду у терминал:

#### TypeScript

Из `solution/typescript`, покрените:

```sh
npm ci
npm run build
npm run client
```

Клијент покреће сервер `build/index.js` који се налази поред њега; није потребан засебан терминал за сервер.

#### Python

Из `solution/python`, пратите његова
[упутства за подешавање](./solution/python/README.md), а затим покрените:

```sh
python client.py
```

#### .NET

Направите серверски пројекат [који се налази поред њега](./solution/server/README.md), а затим покрените
клијента из `solution/dotnet`:

```sh
dotnet run
```

#### Java

Прво проверите да ли је MCP сервер покренут на `http://localhost:8080`. Затим покрените клијента:

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

Можете и да покренете комплетан пројекат клијента који се налази у фасцикли са решењима `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

Из `solution/rust`, пратите
[Rust водич за подешавање](./solution/rust/README.md), а затим покрените:

```bash
cargo fmt
cargo run
```

## Задатак

У овом задатку применићете стечено знање о креирању клијента и направити сопственог клијента.

Можете да користите овај сервер и да га позовете из кода клијента. Покушајте да додате још функција серверу како би био занимљивији.

### TypeScript

За задатак користите овај актуелни сервер. Додајте још једну алатку, а затим проширите клијента са закаченом верзијом да би је позивао:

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

Погледајте званичне примере за додавање [упита](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) и [ресурса](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

Такође погледајте овај линк да бисте сазнали како да позовете [упите и ресурсе](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

У [претходном одељку](../../../../03-GettingStarted/01-first-server)научили сте како да направите једноставан MCP сервер у Rust-у. Можете да наставите да га надограђујете или да погледате овај линк за још примера MCP сервера заснованих на Rust-у: [Примери MCP сервера](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## Решење

Фасцикла **са решењима** садржи клијенте за појединачне језике. Неки покрећу
локални сервер, док се Java клијент повезује са засебно покренутим сервером.
Могућности и подешавање се разликују; пратите README за изабрани језик.

### 📁 Структура решења

Изаберите језик у [индексу решења](./solution/README.md). Свако решење
има сопствене пројектне датотеке и водич за подешавање. Фасцикла `solution/server` садржи додатни .NET сервер.
садржи додатни .NET сервер.

### 🚀 Шта свако решење садржи

Свако решење за одређени језик садржи пројекат или скрипту и README
са упутствима за подешавање и покретање.

### 📖 Коришћење решења

Пратите README за изабрани језик да бисте инсталирали зависности, направили и покренули
клијента. **Пример излаза TypeScript-а** садржи објекат упита и поздравну поруку
шаблон, текст ресурса и резултат алата. На пример:

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

За комплетну документацију и упутства корак по корак погледајте: **[📖 Документација решења](./solution/README.md)**

## 🎯 Комплетни примери

Ови самостални примери приказују различите операције клијента. Не
имплементирају сви исте функције нити користе исти транспорт.

### Доступни комплетни примери

| Језик | Датотека | Опис |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | Java клијент који користи Streamable HTTP |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | Комплетан C# клијент који користи stdio транспорт са аутоматским покретањем сервера |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | TypeScript клијент који приказује алате, ресурс и упит |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | Асинхрони Python клијент који прати курсоре пагинације како би навео све доступне алате |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | Актуелни Rust клијент који користи Tokio за асинхроне операције |

**Шта је заменило ово:** Дупли унос за Rust је уклоњен јер је користио
застарели животни циклус и непостојећу путању до суседног сервера. Користите извршиво
[Rust решење](./solution/rust/README.md), које користи савремено откривање.
Погледајте [дневник измена од 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
за уклоњено руковање почетним повезивањем.

### Почетак рада са комплетним примерима

1. **Изаберите жељени језик** из горње табеле
2. **Прегледајте комплетну датотеку примера** да бисте разумели целокупну имплементацију
3. **Покрените пример** користећи [`complete_examples.md`](./complete_examples.md)
   или водич за Rust решење
4. **Измените и проширите** пример за свој конкретан случај употребе

За детаљну документацију о покретању и прилагођавању ових примера погледајте: **[📖 Документација о комплетним примерима](./complete_examples.md)**

### 💡 Решења у односу на комплетне примере

| **Фасцикла са решењем** | **Комплетни примери** |
|--------------------|--------------------- |
| Комплетна структура пројекта са датотекама за изградњу | Имплементације у једној датотеци |
| Спремно за покретање, са зависностима | Фокусирани примери кода |
| Пројекат прилагођен језику | Образовна референца |
| Алатке специфичне за језик | Поређење више језика |

Оба приступа су корисна — користите **фасциклу са решењем** за комплетне пројекте, а **комплетне примере** за учење и референцу.

## Кључне поуке

Кључне поуке овог поглавља о клијентима су следеће:

- Могу да се користе и за откривање и за позивање функција на серверу.
- Могу да покрену сервер док се сами покрећу (као у овом поглављу,) али клијенти могу да се повежу и са серверима који су већ покренути.
- Одличан су начин за испробавање могућности сервера, уз алтернативе као што је Inspector, описан у претходном поглављу.

## Проверите своје разумевање

Зашто треба навести алате пре позивања једног од њих? Листа говори клијенту који су алати
доступни и какве улазне податке сваки алат очекује.

## Додатни ресурси

- [Израда клијената у MCP-у](https://modelcontextprotocol.io/quickstart/client)

## Примери

- [Java калкулатор](../samples/java/calculator/README.md)
- [.NET калкулатор](../../../../03-GettingStarted/samples/csharp)
- [JavaScript калкулатор](../samples/javascript/README.md)
- [TypeScript калкулатор](../samples/typescript/README.md)
- [Python калкулатор](../../../../03-GettingStarted/samples/python)
- [Rust калкулатор](../../../../03-GettingStarted/samples/rust)

## Шта следи

- Следеће: [Прављење клијента са LLM-ом](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->