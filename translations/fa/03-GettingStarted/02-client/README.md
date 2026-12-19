# ایجاد یک کلاینت

این درس بر اساس [مشخصات MCP نسخه 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**سطح:** مبتدی. **زمان تخمینی:** ۴۵ تا ۹۰ دقیقه، بدون احتساب زمان راه‌اندازی.
**پیش‌نیاز:** [اولین سرور شما](../01-first-server/README.md).

**مسیر یادگیری:** [قبلی: اولین سرور](../01-first-server/README.md) |
[بعدی: کلاینت با یک LLM](../03-llm-client/README.md).

کلاینت‌ها برنامه‌ها یا اسکریپت‌های سفارشی‌ای هستند که برای درخواست منابع، ابزارها و پرامپت‌ها مستقیماً با یک سرور MCP ارتباط برقرار می‌کنند. برخلاف استفاده از ابزار بازرس که رابطی گرافیکی برای تعامل با سرور فراهم می‌کند، نوشتن کلاینت خودتان امکان تعامل برنامه‌نویسی‌شده و خودکار را فراهم می‌کند. این کار به توسعه‌دهندگان اجازه می‌دهد قابلیت‌های MCP را در گردش‌کارهای خود ادغام کنند، وظایف را خودکارسازی کنند و راهکارهای سفارشی متناسب با نیازهای خاص بسازند.

## مرور کلی

این درس مفهوم کلاینت‌ها را در اکوسیستم پروتکل زمینه مدل (MCP) معرفی می‌کند. یاد می‌گیرید چطور کلاینت خودتان را بنویسید و آن را به یک سرور MCP متصل کنید.

## اهداف یادگیری

در پایان این درس، می‌توانید:

- درک کنید که یک کلاینت چه کارهایی می‌تواند انجام دهد.
- کلاینت خودتان را بنویسید.
- کلاینت را به یک سرور MCP متصل و آزمایش کنید تا مطمئن شوید سرور طبق انتظار کار می‌کند.

## برای نوشتن یک کلاینت چه چیزهایی لازم است؟

برای نوشتن یک کلاینت، باید کارهای زیر را انجام دهید:

- **کتابخانه‌های درست را وارد کنید**. از همان کتابخانهٔ قبلی استفاده می‌کنید، اما با سازه‌های متفاوت.
- **یک کلاینت نمونه‌سازی کنید**. این کار شامل ایجاد یک نمونهٔ کلاینت و اتصال آن به روش انتقال انتخاب‌شده است.
- **تصمیم بگیرید کدام منابع را فهرست کنید**. سرور MCP شما منابع، ابزارها و پرامپت‌هایی دارد؛ باید تصمیم بگیرید کدام‌یک را فهرست کنید.
- **کلاینت را با یک برنامهٔ میزبان ادغام کنید**. پس از آگاهی از قابلیت‌های سرور، باید آن را با برنامهٔ میزبان خود ادغام کنید تا با وارد کردن یک پرامپت یا فرمان دیگر توسط کاربر، قابلیت متناظر سرور فراخوانی شود.

حالا که در سطح کلی می‌دانیم قرار است چه کاری انجام دهیم، در ادامه مثالی را بررسی کنیم.

### کدام درخواست اول ارسال می‌شود؟

در `2026-07-28` وجود ندارد `initialize` دست‌دهی و نخستین فراخوانی اجباری.
هر درخواست نسخهٔ پروتکل و قابلیت‌های کلاینت را در `_meta`,
حمل می‌کند؛ بنابراین هر دو مورد زیر می‌توانند نخستین درخواست معتبر باشند:

| نخستین درخواست | زمانی که کلاینت آن را انتخاب می‌کند | آنچه سرور برمی‌گرداند |
| --- | --- | --- |
| `server/discover` | پیش از هر کار دیگری، نسخه‌های پشتیبانی‌شده و قابلیت‌های سرور را می‌خواهد. | `supportedVersions`، قابلیت‌ها و اطلاعات سرور. |
| `tools/list` (یا هر درخواست عادی دیگری) | از قبل می‌داند کدام نسخه را می‌خواهد. | نتیجهٔ عادی، یا `-32022` در صورت نادرست بودن نسخه، نسخه‌های پشتیبانی‌شده. |

سرورها باید پیاده‌سازی کنند `server/discover`؛ کلاینت‌ها می‌توانند آن را فراخوانی کنند. چند مورد از
مثال‌های زیر ابتدا اطلاعات را کشف می‌کنند؛ این انتخاب آن کلاینت‌هاست، نه یک
قاعدهٔ پروتکل. مرحلهٔ `first-request-without-discovery` در
[رونوشت تبادل سیمی نسخهٔ 3.17](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) ثابت می‌کند که
ترتیب دیگر نیز با یک سرور واقعی کار می‌کند.

برای تمرین اختیاری با کد محلی و مجوزهای فرایند، تمرین
[جست‌وجوی کد با stdio در Python](./solution/python/code-lookup/README.md).
را انجام دهید. این تمرین از یک مخزن موقت استفاده می‌کند و به مدل یا حساب ابری نیاز ندارد.

### یک کلاینت نمونه

بیایید نگاهی به این کلاینت نمونه بیندازیم:

### TypeScript

این کلاینت کامل از `solution/typescript` بعد از `npm ci` و `npm run build`:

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

کلاینت ثبت‌شده در مخزن `for...in` حلقه‌اش نمایه‌های منابع را چاپ می‌کند، نه نام منابع را. اگر سرور هیچ منبع مشخصی فهرست نکند، نمایهٔ منبعی چاپ نمی‌شود؛ الگوها جداگانه فهرست می‌شوند.
نام منابع. اگر سرور هیچ منبع مشخصی فهرست نکند، نمایهٔ منبعی چاپ نمی‌شود؛ الگوها جداگانه فهرست می‌شوند.
منابع؛ الگوها جداگانه فهرست می‌شوند.

## تمرین: نوشتن یک کلاینت

همان‌طور که بالاتر گفتیم، بیایید برای توضیح کد وقت بگذاریم؛ اگر خواستید، هم‌زمان خودتان هم کد را بنویسید.
یک زبان انتخاب کنید. قطعه‌کدهای زیر به‌ترتیب بر هم بنا می‌شوند؛ برای Python،
قطعه‌کدهای فهرست‌کردن و فراخوانی را درون بلوک متصل‌شده، `async with`
پیش از خروج آن، قرار دهید. راهکارهای پیوندشده فایل‌های کامل را ارائه می‌کنند.

### -۱- واردکردن کتابخانه‌ها

کتابخانه‌های کلاینت و انتقال را وارد کنید. با **stdio**, یک کلاینت
سرور محلی را اجرا می‌کند و از طریق ورودی و خروجی استانداردش پیام ردوبدل می‌کند.
برای سروری که جداگانه میزبانی می‌شود، به
[Streamable HTTP](../06-http-streaming/README.md)مراجعه کنید. انتقال قدیمی HTTP+SSE
منسوخ شده است؛ برای پیاده‌سازی‌های جدید از آن استفاده نکنید.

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

برای Java، کلاینتی می‌سازید که به سرور MCP تمرین قبلی متصل می‌شود. با استفاده از همان ساختار پروژهٔ Java Spring Boot که در [شروع به کار با سرور MCP](../../../../03-GettingStarted/01-first-server/solution/java)آمده است، یک کلاس جدید Java به نام `SDKClient` در پوشهٔ `src/main/java/com/microsoft/mcp/sample/client/` ایجاد کنید و واردسازی‌های زیر را اضافه کنید:

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

باید وابستگی‌های زیر را به فایل `Cargo.toml` اضافه کنید.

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

سپس می‌توانید کتابخانه‌های لازم را در کد کلاینت خود وارد کنید.

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

حالا به سراغ نمونه‌سازی می‌رویم.

### -۲- نمونه‌سازی کلاینت و انتقال

باید نمونه‌ای از انتقال و نمونه‌ای از کلاینت خود ایجاد کنیم:

#### TypeScript

بازبینی را صریحاً مشخص کنید. `connect()` اجرا می‌کند؛ `server/discover`سروری که این نسخه را ارائه نکند، به‌جای تنزل بی‌سروصدای نسخه، شکست می‌خورد.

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

در این مثال، `StdioServerParameters` فرایند سرور را مشخص می‌کند.
`main` کلاینت را متصل می‌کند، درخواست کشف می‌فرستد، پاسخ را اعتبارسنجی می‌کند،
و قابلیت‌های اعلام‌شدهٔ سرور را می‌پذیرد. نقطهٔ ورود با `main`
اجرا می‌شود. `asyncio.run`.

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

در کد بالا ما:

- کتابخانه‌های لازم را وارد کردیم.
- یک انتقال stdio ایجاد کردیم و یک کلاینت ساختیم `mcpClient`. از کلاینت برای فهرست‌کردن و فراخوانی قابلیت‌های سرور MCP استفاده می‌کنیم.

آرگومان به یک DLL کامپایل‌شدهٔ سرور اشاره می‌کند. پیش از اجرای این کلاینت، پروژهٔ سرور هم‌جوار را
[بسازید](./solution/server/README.md) .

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

در کد بالا ما:

- یک متد main ساختیم که انتقال Streamable HTTP را راه‌اندازی می‌کند و به `http://localhost:8080`اشاره دارد؛ این انتقال با نقطهٔ پایانی پیش‌فرض MCP سرور ارتباط برقرار می‌کند، `/mcp`.
- یک کلاس کلاینت ساختیم که انتقال را به‌عنوان پارامتر سازنده می‌گیرد.
- یک کلاینت همگام از بستهٔ `io.modelcontextprotocol.modern` رسمی SDK بسازید و کشف را انجام دهید. `2026-07-28`.
- از `HttpClientMcpTransport` برای Streamable HTTP در هر درخواست استفاده کنید، بدون مقداردهی اولیهٔ قدیمی یا نشست‌های پروتکل.

#### Rust

کلاینت Rust موجود در مخزن، سرور را از `03-GettingStarted/01-first-server/solution/rust`اجرا می‌کند. این کلاینت از کشف استفاده می‌کند و `2026-07-28` را به‌عنوان تنها نسخهٔ ترجیحی خود دارد.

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

### -۳- فهرست‌کردن قابلیت‌های سرور

حالا کلاینتی داریم که هنگام اجرای برنامه می‌تواند متصل شود. بااین‌حال، هنوز قابلیت‌هایش را فهرست نمی‌کند؛ پس بیایید این کار را انجام دهیم:

#### TypeScript

قابلیت‌هایی را که سرور اعلام کرده بررسی کنید:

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

در اینجا منابع موجود، `list_resources()` و ابزارها را فهرست `list_tools` و چاپ می‌کنیم.

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

در بالا نمونه‌ای از فهرست‌کردن ابزارهای سرور را می‌بینیم. سپس نام هر ابزار را چاپ می‌کنیم.

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

در کد بالا ما:

- را فراخوانی کردیم `client.tools().list()` تا ابزارهای سرور را دریافت کنیم.
- یک `ListToolsResult` دریافت کردیم که اطلاعات همهٔ ابزارها، از جمله نام، توضیحات و طرح‌واره‌های ورودی‌شان را در بر دارد.

پروتکل دیگر `ping`را تعریف نمی‌کند. برای بررسی پشتیبانی از نسخه یا قابلیت‌ها، `server/discover`.

عالی است، حالا همهٔ قابلیت‌ها را ثبت کرده‌ایم. اما چه زمانی از آن‌ها استفاده می‌کنیم؟ این کلاینت ساده است؛ یعنی باید هر بار که به قابلیتی نیاز داریم، صریحاً آن را فراخوانی کنیم. در فصل بعد کلاینت پیشرفته‌تری می‌سازیم که به مدل زبانی بزرگ خودش، یعنی LLM، دسترسی دارد. فعلاً ببینیم چطور می‌توانیم قابلیت‌های سرور را فراخوانی کنیم:

#### Rust

در تابع `main` ، پس از اتصال کلاینت، اطلاعات سرور را بخوانید و چند قابلیت آن را فهرست کنید. هیچ `initialize` دست‌دهی‌ای وجود ندارد؛ هر درخواست فرادادهٔ پروتکل خودش را حمل می‌کند.

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -۴- فراخوانی قابلیت‌ها

برای فراخوانی قابلیت‌ها باید مطمئن شویم آرگومان‌های درست و در برخی موارد نام قابلیتی را که می‌خواهیم فراخوانی کنیم، مشخص کرده‌ایم.

#### TypeScript

پیام خوشامدگویی را بخوانید، پرامپت بازبینی را دریافت کنید و جمع را فراخوانی کنید:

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

در کد بالا ما:

- منبعی به نام `greeting` را با استفاده از `read_resource`.
- ابزاری به نام `add` را با استفاده از `call_tool`.

#### .NET

1. بیایید کدی برای فراخوانی یک ابزار اضافه کنیم:

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. برای چاپ نتیجه، کدی برای مدیریت آن در اینجا آمده است:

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

در کد بالا ما:

- ابزارهای ماشین‌حساب را با استفاده از `client.tool(...).arguments(...).call()` سازندهٔ SDK جدید فراخوانی کردیم.
- هر فراخوانی ابزار نام ابزار و یک `Map` از آرگومان‌های موردنیاز آن ابزار را مشخص می‌کند.
- ابزارهای سرور انتظار نام پارامترهای مشخصی را دارند (مثل «a» و «b» برای عملیات ریاضی).
- نتایج به‌صورت اشیای `CallToolResult` حاوی پاسخ سرور برگردانده می‌شوند.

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

### -۵- اجرای کلاینت

برای اجرای کلاینت، فرمان زیر را در ترمینال وارد کنید:

#### TypeScript

از `solution/typescript`اجرا کنید:

```sh
npm ci
npm run build
npm run client
```

کلاینت سرور هم‌جوار خود را اجرا می‌کند؛ `build/index.js` نیازی به ترمینال جداگانه برای سرور نیست.

#### Python

از `solution/python`، دستورالعمل‌های راه‌اندازی آن را
[دنبال کنید](./solution/python/README.md)و سپس اجرا کنید:

```sh
python client.py
```

#### .NET

پروژهٔ سرور هم‌جوار را [بسازید](./solution/server/README.md)و سپس اجرا کنید
کلاینت را از `solution/dotnet`:

```sh
dotnet run
```

#### Java

ابتدا مطمئن شوید سرور MCP شما روی `http://localhost:8080`در حال اجراست. سپس کلاینت را اجرا کنید:

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

همچنین می‌توانید پروژهٔ کامل کلاینت ارائه‌شده در پوشهٔ راهکار را اجرا کنید `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

از `solution/rust`، راهنمای راه‌اندازی Rust را
[دنبال کنید](./solution/rust/README.md)و سپس اجرا کنید:

```bash
cargo fmt
cargo run
```

## تکلیف

در این تکلیف، آموخته‌های خود را دربارهٔ ایجاد کلاینت به کار می‌گیرید و کلاینتی از خودتان می‌سازید.

در اینجا سروری هست که می‌توانید از طریق کد کلاینت خود فراخوانی کنید. ببینید آیا می‌توانید قابلیت‌های بیشتری به سرور اضافه کنید تا جالب‌تر شود.

### TypeScript

برای تکلیف از همین سرور استفاده کنید. ابزار دیگری اضافه کنید و سپس کلاینت مشخص‌شده را گسترش دهید تا آن را فراخوانی کند:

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

برای افزودن [پرامپت‌ها](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) و [منابع](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

به نمونه‌های رسمی مراجعه کنید. همچنین این پیوند را برای نحوهٔ فراخوانی [پرامپت‌ها و منابع](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### بررسی کنید.

Rust [در بخش قبلی](../../../../03-GettingStarted/01-first-server)یاد گرفتید چطور یک سرور MCP ساده با Rust بسازید. می‌توانید کارتان را بر همان اساس ادامه دهید یا این پیوند را برای دیدن نمونه‌های بیشتر سرور MCP مبتنی بر Rust بررسی کنید: [نمونه‌های سرور MCP](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## راهکار

پوشهٔ **راهکار** شامل کلاینت‌هایی برای زبان‌های مختلف است. برخی یک سرور محلی را اجرا می‌کنند،
درحالی‌که کلاینت Java به سروری که جداگانه اجرا شده متصل می‌شود.
قابلیت‌ها و شیوهٔ راه‌اندازی متفاوت‌اند؛ از README زبان خود پیروی کنید.

### 📁 ساختار راهکار

یک زبان را در [نمایهٔ راهکارها](./solution/README.md)انتخاب کنید. هر راهکار
فایل‌های پروژه و راهنمای راه‌اندازی مخصوص خود را دارد. پوشهٔ `solution/server` حاوی
یک سرور .NET اضافی است.

### 🚀 محتوای هر راهکار

هر راهکار ویژهٔ یک زبان شامل یک پروژه یا اسکریپت و یک فایل README
با دستورالعمل‌های راه‌اندازی و اجراست.

### 📖 استفاده از راهکارها

برای نصب وابستگی‌ها، ساخت و اجرای کلاینت، دستورالعمل‌های README زبان انتخاب‌شده را
دنبال کنید. **خروجی نمونهٔ TypeScript** شامل یک شیء پرامپت و پیام خوشامدگویی است.
قالب، متن منبع و نتیجهٔ یک ابزار. برای مثال:

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

برای مستندات کامل و دستورالعمل‌های گام‌به‌گام، به این صفحه مراجعه کنید: **[📖 مستندات راهکار](./solution/README.md)**

## 🎯 نمونه‌های کامل

این نمونه‌های مستقل، عملیات مختلف کلاینت را نشان می‌دهند. آن‌ها
همه ویژگی‌های یکسانی را پیاده‌سازی نمی‌کنند یا از یک روش انتقال استفاده نمی‌کنند.

### نمونه‌های کاملِ موجود

| زبان | فایل | توضیحات |
|----------|------|-------------|
| **جاوا** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | کلاینت جاوا با استفاده از HTTP جریانی |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | کلاینت کامل C# با استفاده از انتقال stdio و راه‌اندازی خودکار سرور |
| **تایپ‌اسکریپت** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | کلاینت تایپ‌اسکریپت که ابزارها، یک منبع و یک اعلان را نمایش می‌دهد |
| **پایتون** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | کلاینت ناهمگام پایتون که برای فهرست‌کردن همهٔ ابزارهای موجود، نشانگرهای صفحه‌بندی را دنبال می‌کند |
| **راست** | [`solution/rust/README.md`](./solution/rust/README.md) | کلاینت فعلی راست که برای عملیات ناهمگام از Tokio استفاده می‌کند |

**چه چیزی جایگزین آن شد:** فهرست تکراری راست حذف شد، چون از
چرخهٔ عمر قدیمی و مسیر سرور هم‌سطحی که وجود نداشت استفاده می‌کرد. از راهکار قابل اجرا
[راهکار راست](./solution/rust/README.md)استفاده کنید که شناسایی مدرن را انتخاب می‌کند.
برای مشاهدهٔ [تاریخچهٔ تغییرات 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
را ببینید؛ در آن به دست‌دهی حذف‌شده اشاره شده است.

### شروع به کار با نمونه‌های کامل

1. **زبان دلخواهتان را انتخاب کنید** از جدول بالا
2. **فایل نمونهٔ کامل را بررسی کنید** تا پیاده‌سازی کامل را درک کنید
3. **نمونه را اجرا کنید** با استفاده از [`complete_examples.md`](./complete_examples.md)
   یا راهنمای راهکار راست
4. **نمونه را برای مورد استفادهٔ خاص خود تغییر دهید و گسترش دهید** برای مورد استفادهٔ خاص خود

برای مستندات دقیق دربارهٔ اجرای این نمونه‌ها و سفارشی‌سازی آن‌ها، به این صفحه مراجعه کنید: **[📖 مستندات نمونه‌های کامل](./complete_examples.md)**

### 💡 راهکار در برابر نمونه‌های کامل

| **پوشهٔ راهکار** | **نمونه‌های کامل** |
|--------------------|--------------------- |
| ساختار کامل پروژه به‌همراه فایل‌های ساخت | پیاده‌سازی‌های تک‌فایلی |
| آمادهٔ اجرا با وابستگی‌ها | نمونه‌های کد متمرکز |
| پروژهٔ ویژهٔ هر زبان | مرجع آموزشی |
| ابزارهای ویژهٔ هر زبان | مقایسهٔ میان‌زبانی |

هر دو رویکرد ارزشمند هستند؛ از **پوشهٔ راهکار** برای پروژه‌های کامل و از **نمونه‌های کامل** برای یادگیری و مراجعه به‌عنوان مرجع استفاده کنید.

## نکات کلیدی

نکات کلیدی این فصل دربارهٔ کلاینت‌ها عبارت‌اند از:

- می‌توان از آن‌ها هم برای شناسایی قابلیت‌های سرور و هم برای فراخوانی آن‌ها استفاده کرد.
- می‌توانند هنگام راه‌اندازی خودشان، یک سرور را نیز راه‌اندازی کنند (مانند همین فصل) اما کلاینت‌ها می‌توانند به سرورهای در حال اجرا نیز متصل شوند.
- روشی عالی برای آزمودن قابلیت‌های سرور در کنار گزینه‌های دیگری مانند Inspector است؛ همان‌طور که در فصل قبل توضیح داده شد.

## درک خود را بیازمایید

چرا پیش از فراخوانی یک ابزار، آن‌ها را فهرست می‌کنیم؟ فهرست به کلاینت می‌گوید کدام ابزارها
در دسترس هستند و هر ابزار چه ورودی‌ای انتظار دارد.

## منابع تکمیلی

- [ساخت کلاینت‌ها در MCP](https://modelcontextprotocol.io/quickstart/client)

## نمونه‌ها

- [ماشین‌حساب جاوا](../samples/java/calculator/README.md)
- [ماشین‌حساب ‎.NET](../../../../03-GettingStarted/samples/csharp)
- [ماشین‌حساب جاوااسکریپت](../samples/javascript/README.md)
- [ماشین‌حساب تایپ‌اسکریپت](../samples/typescript/README.md)
- [ماشین‌حساب پایتون](../../../../03-GettingStarted/samples/python)
- [ماشین‌حساب راست](../../../../03-GettingStarted/samples/rust)

## گام بعدی

- بعدی: [ساخت کلاینت با یک LLM](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->