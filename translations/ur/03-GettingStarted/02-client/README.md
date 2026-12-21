# کلائنٹ بنانا

یہ سبق [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**سطح:** ابتدائی۔ **تخمینی وقت:** سیٹ اپ کے علاوہ 45–90 منٹ۔
**پیشگی ضرورت:** [آپ کا پہلا سرور](../01-first-server/README.md).

**سفر:** [پچھلا: پہلا سرور](../01-first-server/README.md) |
[اگلا: LLM کے ساتھ کلائنٹ](../03-llm-client/README.md).

کلائنٹس حسبِ ضرورت بنائی گئی ایپلی کیشنز یا اسکرپٹس ہوتے ہیں جو وسائل، ٹولز اور پرامپٹس کی درخواست کرنے کے لیے براہِ راست کسی MCP سرور سے رابطہ کرتے ہیں۔ انسپکٹر ٹول کے برعکس، جو سرور کے ساتھ تعامل کے لیے گرافیکل انٹرفیس فراہم کرتا ہے، اپنا کلائنٹ لکھنے سے آپ پروگرام کے ذریعے اور خودکار طور پر تعامل کر سکتے ہیں۔ اس سے ڈویلپرز MCP کی صلاحیتوں کو اپنے ورک فلو میں ضم کر سکتے ہیں، کام خودکار بنا سکتے ہیں، اور مخصوص ضروریات کے مطابق حسبِ ضرورت حل تیار کر سکتے ہیں۔

## جائزہ

یہ سبق ماڈل کانٹیکسٹ پروٹوکول میں کلائنٹس کے تصور کا تعارف کراتا ہے (MCP) ایکو سسٹم۔ آپ سیکھیں گے کہ اپنا کلائنٹ کیسے لکھیں اور اسے MCP سرور سے کیسے جوڑیں۔

## سیکھنے کے مقاصد

اس سبق کے اختتام تک، آپ یہ کر سکیں گے:

- سمجھیں کہ کلائنٹ کیا کر سکتا ہے۔
- اپنا کلائنٹ لکھیں۔
- کلائنٹ کو MCP سرور سے جوڑیں اور جانچیں تاکہ یہ یقینی بنایا جا سکے کہ سرور حسبِ توقع کام کرتا ہے۔

## کلائنٹ لکھنے کے لیے کیا درکار ہے؟

کلائنٹ لکھنے کے لیے آپ کو یہ کام کرنے ہوں گے:

- **درست لائبریریاں درآمد کریں**. آپ پہلے جیسی ہی لائبریری استعمال کریں گے، بس مختلف کنسٹرکٹس کے ساتھ۔
- **کلائنٹ کی ایک مثال بنائیں**. اس میں کلائنٹ کی ایک مثال بنانا اور اسے منتخب کردہ ٹرانسپورٹ طریقے سے جوڑنا شامل ہوگا۔
- **فیصلہ کریں کہ کون سے وسائل کی فہرست بنانی ہے**. آپ کے MCP سرور میں وسائل، ٹولز اور پرامپٹس موجود ہیں؛ آپ کو طے کرنا ہوگا کہ ان میں سے کن کی فہرست بنانی ہے۔
- **کلائنٹ کو میزبان ایپلیکیشن میں ضم کریں**. سرور کی صلاحیتیں جان لینے کے بعد، آپ کو اسے اپنی میزبان ایپلیکیشن میں ضم کرنا ہوگا تاکہ صارف کے پرامپٹ یا کوئی اور کمانڈ درج کرنے پر سرور کی متعلقہ خصوصیت چلائی جائے۔

اب جب کہ ہم مجموعی طور پر سمجھ گئے ہیں کہ ہم کیا کرنے جا رہے ہیں، آئیے اگلی مثال دیکھتے ہیں۔

### سب سے پہلے کون سی درخواست آتی ہے؟

میں `2026-07-28` کوئی نہیں ہے `initialize` ہینڈشیک اور نہ ہی کوئی لازمی پہلی کال۔
ہر درخواست میں اس کا پروٹوکول ورژن اور کلائنٹ کی صلاحیتیں شامل ہوتی ہیں `_meta`,
لہٰذا یہ دونوں پہلی درخواستیں درست ہیں:

| پہلی درخواست | کلائنٹ اسے کب منتخب کرتا ہے | سرور کیا لوٹاتا ہے |
| --- | --- | --- |
| `server/discover` | وہ کوئی اور کام کرنے سے پہلے معاون ورژنز اور سرور کی صلاحیتیں معلوم کرنا چاہتا ہے۔ | `supportedVersions`، صلاحیتیں اور سرور کی معلومات۔ |
| `tools/list` (یا کوئی دوسری عام درخواست) | اسے پہلے ہی معلوم ہے کہ اسے کون سا ورژن چاہیے۔ | عام نتیجہ، یا `-32022` اگر ورژن غلط ہو تو معاون ورژنز کے ساتھ |

سرورز کے لیے لازمی ہے کہ وہ نافذ کریں `server/discover`؛ کلائنٹس اسے کال کر سکتے ہیں۔ ذیل کی کئی
مثالوں میں پہلے دریافت کیا جاتا ہے؛ یہ ان کلائنٹس کا انتخاب ہے،
پروٹوکول کا اصول نہیں۔ `first-request-without-discovery` مرحلہ
[3.17 وائر ٹرانسکرپٹ میں](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) یہ ثابت کرتا ہے کہ
دوسری ترتیب ایک حقیقی سرور کے ساتھ بھی کام کرتی ہے۔

مقامی کوڈ اور پراسیس کی اجازتوں کے ساتھ اختیاری مشق کے لیے، یہ آزمائیں:
[Python stdio کوڈ تلاش کرنے کی مشق](./solution/python/code-lookup/README.md).
یہ ایک عارضی ریپوزٹری استعمال کرتی ہے اور اس کے لیے ماڈل یا کلاؤڈ اکاؤنٹ درکار نہیں۔

### ایک مثال کلائنٹ

آئیے اس مثال کلائنٹ کو دیکھتے ہیں:

### TypeScript

یہ مکمل کلائنٹ یہاں سے چلتا ہے `solution/typescript` کے بعد `npm ci` اور `npm run build`:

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

چیک اِن کیے گئے کلائنٹ کا `for...in` لوپ وسائل کے ناموں کے بجائے وسائل کے اشاریے پرنٹ کرتا ہے۔
اگر سرور کوئی ٹھوس وسائل فہرست نہ کرے تو یہ وسائل کے اشاریے پرنٹ نہیں کرتا؛
ٹیمپلیٹس الگ فہرست کیے جاتے ہیں۔

## مشق: کلائنٹ لکھنا

جیسا کہ اوپر کہا گیا، آئیے کوڈ کی وضاحت تفصیل سے کرتے ہیں؛ چاہیں تو ساتھ ساتھ کوڈ بھی لکھیں۔
ایک زبان منتخب کریں۔ درج ذیل کوڈ کے ٹکڑے ایک دوسرے پر مبنی ہیں؛ Python کے لیے،
لسٹنگ اور انووکیشن کے کوڈ ٹکڑوں کو منسلک `async with`
بلاک کے اندر، اس کے ختم ہونے سے پہلے رکھیں۔ منسلک حل میں مکمل فائلیں موجود ہیں۔

### -1- لائبریریاں درآمد کریں

کلائنٹ اور ٹرانسپورٹ لائبریریاں درآمد کریں۔ **stdio**, کے ساتھ کلائنٹ ایک
مقامی سرور چلاتا ہے اور اپنے معیاری ان پٹ اور آؤٹ پٹ کے ذریعے پیغامات کا تبادلہ کرتا ہے۔
الگ میزبانی والے سرور کے لیے، دیکھیے
[Streamable HTTP](../06-http-streaming/README.md)۔ پرانا HTTP+SSE
ٹرانسپورٹ متروک ہے؛ نئی امپلیمینٹیشنز میں اسے استعمال نہ کریں۔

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

Java میں، آپ ایک ایسا کلائنٹ بنائیں گے جو پچھلی مشق کے MCP سرور سے جڑے۔ اسی Java Spring Boot پروجیکٹ کی ساخت استعمال کرتے ہوئے جو [MCP سرور کے ساتھ آغاز](../../../../03-GettingStarted/01-first-server/solution/java)میں ہے، ایک نئی Java کلاس بنائیں جس کا نام `SDKClient` ہو، `src/main/java/com/microsoft/mcp/sample/client/` فولڈر میں، اور درج ذیل امپورٹس شامل کریں:

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

آپ کو اپنے `Cargo.toml` فائل میں درج ذیل انحصارات شامل کرنے ہوں گے۔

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

اس کے بعد، آپ اپنے کلائنٹ کوڈ میں ضروری لائبریریاں درآمد کر سکتے ہیں۔

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

آئیے اب مثال بنانے کی طرف بڑھتے ہیں۔

### -2- کلائنٹ اور ٹرانسپورٹ کی مثال بنانا

ہمیں ٹرانسپورٹ اور کلائنٹ کی مثالیں بنانی ہوں گی:

#### TypeScript

ریویژن کو واضح طور پر مقرر کریں۔ `connect()` یہ انجام دیتا ہے `server/discover`؛ جو سرور یہ ورژن فراہم نہیں کرتا وہ خاموشی سے پرانے ورژن پر جانے کے بجائے ناکام ہو جاتا ہے۔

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

اس مثال میں، `StdioServerParameters` سرور پراسیس کی شناخت کرتا ہے۔
`main` کلائنٹ کو جوڑتا ہے، دریافت کی درخواست بھیجتا ہے، جواب کی توثیق کرتا ہے،
اور سرور کی بتائی ہوئی صلاحیتیں اختیار کرتا ہے۔ انٹری پوائنٹ چلتا ہے `main`
کے ساتھ `asyncio.run`.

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

پچھلے کوڈ میں ہم نے:

- ضروری لائبریریاں درآمد کیں۔
- stdio ٹرانسپورٹ بنایا اور کلائنٹ بنایا `mcpClient`۔ بعد والے کو ہم MCP سرور کی خصوصیات فہرست کرنے اور چلانے کے لیے استعمال کریں گے۔

یہ آرگیومنٹ ایک کمپائل شدہ سرور DLL کی طرف اشارہ کرتا ہے۔ کلائنٹ چلانے سے پہلے ساتھ والے
[سرور پروجیکٹ](./solution/server/README.md) کو بلڈ کریں۔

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

پچھلے کوڈ میں ہم نے:

- ایک مین میتھڈ بنایا جو Streamable HTTP ٹرانسپورٹ ترتیب دیتا ہے اور اس کا پتا `http://localhost:8080`ہے؛ یہ سرور کے ڈیفالٹ MCP اینڈپوائنٹ سے بات کرتا ہے، `/mcp`.
- ایک کلائنٹ کلاس بنائی جو ٹرانسپورٹ کو کنسٹرکٹر پیرامیٹر کے طور پر لیتی ہے۔
- آفیشل SDK کے `io.modelcontextprotocol.modern` پیکیج سے ہم وقتی کلائنٹ بنائیں اور دریافت کریں `2026-07-28`.
- استعمال کریں `HttpClientMcpTransport` ہر درخواست کے لیے Streamable HTTP کے لیے، پرانی شروعات یا پروٹوکول سیشنز کے بغیر۔

#### Rust

چیک اِن کیا گیا Rust کلائنٹ سرور کو یہاں سے شروع کرتا ہے `03-GettingStarted/01-first-server/solution/rust`۔ یہ دریافت کے لیے استعمال کرتا ہے `2026-07-28` کو، جو اس کا واحد ترجیحی ورژن ہے۔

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

### -3- سرور کی خصوصیات کی فہرست بنانا

اب ہمارے پاس ایسا کلائنٹ ہے جو پروگرام چلانے پر جڑ سکتا ہے۔ تاہم، یہ حقیقتاً اپنی خصوصیات کی فہرست نہیں بناتا، تو آئیے اب ایسا کرتے ہیں:

#### TypeScript

سرور کی مشتہر کردہ خصوصیات کا معائنہ کریں:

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

یہاں ہم دستیاب وسائل کی فہرست بناتے ہیں، `list_resources()` اور ٹولز کی، `list_tools` اور انہیں پرنٹ کرتے ہیں۔

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

اوپر اس کی مثال ہے کہ ہم سرور پر ٹولز کی فہرست کیسے بنا سکتے ہیں۔ پھر ہم ہر ٹول کا نام پرنٹ کرتے ہیں۔

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

پچھلے کوڈ میں ہم نے:

- کال کیا `client.tools().list()` تاکہ سرور کے ٹولز حاصل کیے جا سکیں۔
- موصول کیا `ListToolsResult` جس میں تمام ٹولز کی معلومات شامل ہیں، بشمول ان کے نام، وضاحتیں اور ان پٹ اسکیمے۔

پروٹوکول اب اس کی وضاحت نہیں کرتا `ping`۔ جب آپ کو ورژن کی معاونت یا صلاحیتیں جانچنی ہوں تو کال کریں `server/discover`.

بہت خوب، اب ہم نے تمام خصوصیات حاصل کر لی ہیں۔ اب سوال یہ ہے کہ ہم انہیں کب استعمال کرتے ہیں؟ یہ کلائنٹ کافی سادہ ہے؛ سادگی سے مراد یہ ہے کہ جب ہمیں کوئی خصوصیت چاہیے ہو تو ہمیں اسے واضح طور پر کال کرنا ہوگا۔ اگلے باب میں ہم ایک زیادہ جدید کلائنٹ بنائیں گے جسے اپنے بڑے زبان کے ماڈل، یعنی LLM، تک رسائی حاصل ہوگی۔ فی الحال، آئیے دیکھتے ہیں کہ سرور کی خصوصیات کو کیسے استعمال کیا جا سکتا ہے:

#### Rust

فنکشن میں، `main` کلائنٹ کو جوڑنے کے بعد، سرور کی معلومات پڑھیں اور اس کی کچھ خصوصیات کی فہرست بنائیں۔ کوئی `initialize` ہینڈشیک نہیں ہوتا؛ ہر درخواست میں اس کا اپنا پروٹوکول میٹاڈیٹا شامل ہوتا ہے۔

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -4- خصوصیات چلانا

خصوصیات چلانے کے لیے ہمیں یہ یقینی بنانا ہوگا کہ درست آرگیومنٹس فراہم کیے جائیں، اور بعض صورتوں میں اس خصوصیت کا نام بھی جسے ہم چلانا چاہتے ہیں۔

#### TypeScript

سلام پڑھیں، ریویو پرامپٹ حاصل کریں، اور جمع کرنے کا عمل چلائیں:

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

پچھلے کوڈ میں ہم نے:

- ایک وسیلہ کال کیا جس کا نام ہے `greeting` استعمال کرتے ہوئے `read_resource`.
- ایک ٹول چلایا جس کا نام ہے `add` استعمال کرتے ہوئے `call_tool`.

#### .NET

1. آئیے ٹول کال کرنے کے لیے کچھ کوڈ شامل کریں:

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. نتیجہ پرنٹ کرنے کے لیے، اسے سنبھالنے والا کوڈ یہ ہے:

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

پچھلے کوڈ میں ہم نے:

- جدید SDK کے `client.tool(...).arguments(...).call()` بلڈر کا استعمال کرتے ہوئے کیلکولیٹر ٹولز کال کیے۔
- ہر ٹول کال میں ٹول کا نام اور ایک `Map` آرگیومنٹس کا مجموعہ ہوتا ہے جو اس ٹول کے لیے درکار ہے۔
- سرور ٹولز مخصوص پیرامیٹر ناموں کی توقع کرتے ہیں (مثلاً ریاضی کے عمل کے لیے "a"، "b").
- نتائج `CallToolResult` آبجیکٹس کی صورت میں واپس کیے جاتے ہیں جن میں سرور کا جواب ہوتا ہے۔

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

### -5- کلائنٹ چلائیں

کلائنٹ چلانے کے لیے ٹرمینل میں درج ذیل کمانڈ ٹائپ کریں:

#### TypeScript

سے `solution/typescript`چلائیں:

```sh
npm ci
npm run build
npm run client
```

کلائنٹ اپنے ساتھ والے `build/index.js` سرور کو شروع کرتا ہے؛ سرور کے لیے الگ ٹرمینل کی ضرورت نہیں۔

#### Python

سے `solution/python`اس کی
[سیٹ اپ کی ہدایات](./solution/python/README.md)پر عمل کریں، پھر چلائیں:

```sh
python client.py
```

#### .NET

ساتھ والے [سرور پروجیکٹ](./solution/server/README.md)کو بلڈ کریں، پھر چلائیں
سے کلائنٹ `solution/dotnet`:

```sh
dotnet run
```

#### Java

پہلے یقینی بنائیں کہ آپ کا MCP سرور اس پتے پر چل رہا ہے `http://localhost:8080`۔ پھر کلائنٹ چلائیں:

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

متبادل طور پر، آپ حل والے فولڈر میں فراہم کردہ مکمل کلائنٹ پروجیکٹ چلا سکتے ہیں `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

سے `solution/rust`اس
[Rust سیٹ اپ گائیڈ](./solution/rust/README.md)پر عمل کریں، پھر چلائیں:

```bash
cargo fmt
cargo run
```

## اسائنمنٹ

اس اسائنمنٹ میں، آپ کلائنٹ بنانے میں سیکھی ہوئی باتیں استعمال کرتے ہوئے اپنا کلائنٹ بنائیں گے۔

یہاں ایک سرور ہے جسے آپ کو اپنے کلائنٹ کوڈ کے ذریعے کال کرنا ہے۔ دیکھیں کہ کیا آپ اسے مزید دلچسپ بنانے کے لیے سرور میں مزید خصوصیات شامل کر سکتے ہیں۔

### TypeScript

اسائنمنٹ کے لیے اس موجودہ سرور کو استعمال کریں۔ ایک اور ٹول شامل کریں، پھر مقررہ ورژن والے کلائنٹ میں اسے کال کرنے کی صلاحیت شامل کریں:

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

پرامپٹس شامل کرنے کی ہدایات کے لیے آفیشل مثالیں دیکھیں [پرامپٹس](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) اور [وسائل](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

یہ بھی دیکھیں کہ اسے چلانے کا طریقہ [پرامپٹس اور وسائل](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

میں [پچھلے حصے](../../../../03-GettingStarted/01-first-server)میں، آپ نے Rust کے ساتھ ایک سادہ MCP سرور بنانا سیکھا۔ آپ اسی پر کام جاری رکھ سکتے ہیں یا Rust پر مبنی MCP سرور کی مزید مثالوں کے لیے یہ لنک دیکھ سکتے ہیں: [MCP سرور کی مثالیں](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## حل

یہ **حل والا فولڈر** زبان کے لحاظ سے کلائنٹس رکھتا ہے۔ کچھ مقامی
سرور چلاتے ہیں، جبکہ Java کلائنٹ الگ سے چلنے والے سرور سے جڑتا ہے۔
صلاحیتیں اور سیٹ اپ مختلف ہیں؛ اپنی زبان کے لیے README پر عمل کریں۔

### 📁 حل کی ساخت

زبان منتخب کرنے کے لیے [حلوں کی فہرست](./solution/README.md)ملاحظہ کریں۔ ہر حل
کی اپنی پروجیکٹ فائلیں اور سیٹ اپ گائیڈ ہیں۔ `solution/server` ڈائریکٹری
میں ایک اضافی .NET سرور موجود ہے۔

### 🚀 ہر حل میں کیا شامل ہے

ہر زبان کے مخصوص حل میں ایک پروجیکٹ یا اسکرپٹ اور ایک README شامل ہے
جس میں سیٹ اپ اور چلانے کی ہدایات ہیں۔

### 📖 حل استعمال کرنا

انحصارات انسٹال کرنے، بلڈ کرنے اور چلانے کے لیے منتخب زبان کی README پر عمل کریں
— کلائنٹ۔ **TypeScript کی مثال کا آؤٹ پٹ** میں ایک پرامپٹ آبجیکٹ اور سلام شامل ہے
ٹیمپلیٹ، وسائل کا متن اور ٹول کا نتیجہ۔ مثال کے طور پر:

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

مکمل دستاویزات اور مرحلہ وار ہدایات کے لیے دیکھیں: **[📖 حل کی دستاویزات](./solution/README.md)**

## 🎯 مکمل مثالیں

یہ خودمختار مثالیں کلائنٹ کے مختلف آپریشنز دکھاتی ہیں۔ یہ
سب ایک جیسی خصوصیات نافذ نہیں کرتیں اور نہ ہی ایک جیسا ٹرانسپورٹ استعمال کرتی ہیں۔

### دستیاب مکمل مثالیں

| زبان | فائل | تفصیل |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | Streamable HTTP استعمال کرنے والا Java کلائنٹ |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | مکمل C# stdio ٹرانسپورٹ استعمال کرنے والا کلائنٹ، جس میں سرور خودکار طور پر شروع ہوتا ہے |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | ٹولز، ایک وسیلے اور ایک پرامپٹ دکھانے والا TypeScript کلائنٹ |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | ایسنک Python کلائنٹ، جو دستیاب ہر ٹول کی فہرست بنانے کے لیے صفحہ بندی کے کرسرز کی پیروی کرتا ہے |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | ایسنک آپریشنز کے لیے Tokio استعمال کرنے والا موجودہ Rust کلائنٹ |

**اس کی جگہ کیا آیا:** دہرا Rust اندراج ہٹا دیا گیا کیونکہ اس میں
پرانا لائف سائیکل اور ایک غیر موجود ہمسایہ سرور پاتھ استعمال ہوا تھا۔ قابلِ اجرا
[Rust حل](./solution/rust/README.md)استعمال کریں، جو جدید دریافت کا انتخاب کرتا ہے۔
ہٹائے گئے ہینڈشیک کے لیے [2026-07-28 کی تبدیلیوں کی فہرست](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
دیکھیں۔

### مکمل مثالوں کے ساتھ آغاز

1. **اپنی پسندیدہ زبان منتخب کریں** اوپر دی گئی جدول سے
2. **مکمل مثال کی فائل کا جائزہ لیں** تاکہ مکمل نفاذ سمجھ سکیں
3. **مثال چلائیں** استعمال کرتے ہوئے [`complete_examples.md`](./complete_examples.md)
   یا Rust حل کی رہنما دستاویز کے مطابق
4. **ترمیم کریں اور وسعت دیں** اپنے مخصوص استعمال کے لیے مثال کو

ان مثالوں کو چلانے اور حسبِ ضرورت ڈھالنے کی تفصیلی دستاویزات کے لیے دیکھیں: **[📖 مکمل مثالوں کی دستاویزات](./complete_examples.md)**

### 💡 حل بمقابلہ مکمل مثالیں

| **حل کا فولڈر** | **مکمل مثالیں** |
|--------------------|--------------------- |
| بلڈ فائلوں سمیت پورے پروجیکٹ کا ڈھانچہ | ایک فائل پر مشتمل نفاذ |
| انحصارات کے ساتھ چلانے کے لیے تیار | مخصوص کوڈ مثالیں |
| زبان کے مطابق پروجیکٹ | تعلیمی حوالہ |
| زبان کے مطابق ٹولنگ | مختلف زبانوں کا تقابل |

دونوں طریقے مفید ہیں—استعمال کریں **حل کا فولڈر** مکمل پروجیکٹس کے لیے اور **مکمل مثالیں** سیکھنے اور حوالے کے لیے۔

## اہم نکات

اس باب میں کلائنٹس کے بارے میں اہم نکات یہ ہیں:

- سرور کی خصوصیات دریافت کرنے اور انہیں استعمال کرنے، دونوں کے لیے استعمال کیے جا سکتے ہیں۔
- اپنے شروع ہونے کے ساتھ سرور بھی شروع کر سکتے ہیں (جیسا کہ اس باب میں ہے) لیکن کلائنٹس پہلے سے چل رہے سرورز سے بھی جڑ سکتے ہیں۔
- سرور کی صلاحیتوں کو جانچنے کا یہ ایک بہترین طریقہ ہے، اور اس کے ساتھ Inspector جیسے متبادل بھی موجود ہیں، جیسا کہ پچھلے باب میں بیان کیا گیا تھا۔

## اپنی سمجھ کو جانچیں

کسی ٹول کو کال کرنے سے پہلے ٹولز کی فہرست کیوں دیکھیں؟ فہرست کلائنٹ کو بتاتی ہے کہ کون سے ٹولز
دستیاب ہیں اور ہر ٹول کو کس قسم کی اِن پٹ درکار ہے۔

## اضافی وسائل

- [MCP میں کلائنٹس بنانا](https://modelcontextprotocol.io/quickstart/client)

## نمونے

- [Java کیلکولیٹر](../samples/java/calculator/README.md)
- [.NET کیلکولیٹر](../../../../03-GettingStarted/samples/csharp)
- [JavaScript کیلکولیٹر](../samples/javascript/README.md)
- [TypeScript کیلکولیٹر](../samples/typescript/README.md)
- [Python کیلکولیٹر](../../../../03-GettingStarted/samples/python)
- [Rust کیلکولیٹر](../../../../03-GettingStarted/samples/rust)

## آگے کیا ہے

- اگلا: [LLM کے ساتھ کلائنٹ بنانا](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->