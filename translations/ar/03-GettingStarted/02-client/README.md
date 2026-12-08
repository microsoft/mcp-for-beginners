# إنشاء عميل

يستهدف هذا الدرس [مواصفات MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**المستوى:** مبتدئ. **الوقت التقديري للتخطيط:** 45–90 دقيقة، باستثناء الإعداد.
**المتطلب السابق:** [خادمك الأول](../01-first-server/README.md).

**المسار:** [السابق: الخادم الأول](../01-first-server/README.md) |
[التالي: عميل مزوّد بنموذج لغوي كبير](../03-llm-client/README.md).

العملاء تطبيقات أو نصوص برمجية مخصصة تتواصل مباشرةً مع خادم MCP لطلب الموارد والأدوات والمطالبات. وعلى عكس استخدام أداة الفحص، التي توفر واجهة رسومية للتفاعل مع الخادم، تتيح لك كتابة عميلك الخاص إجراء تفاعلات برمجية وآلية. وهذا يمكّن المطورين من دمج إمكانات MCP في سير عملهم، وأتمتة المهام، وإنشاء حلول مخصصة تلبي احتياجات محددة.

## نظرة عامة

يقدم هذا الدرس مفهوم العملاء ضمن منظومة بروتوكول سياق النموذج (MCP). ستتعلم كيفية كتابة عميلك الخاص وجعله يتصل بخادم MCP.

## أهداف التعلم

بحلول نهاية هذا الدرس، ستكون قادرًا على:

- فهم ما يمكن للعميل فعله.
- كتابة عميلك الخاص.
- توصيل العميل بخادم MCP واختباره للتأكد من أن الخادم يعمل كما هو متوقع.

## ما الذي تتطلبه كتابة عميل؟

لكتابة عميل، عليك القيام بما يلي:

- **استيراد المكتبات الصحيحة**. ستستخدم المكتبة نفسها التي استخدمتها سابقًا، لكن ببنى مختلفة.
- **إنشاء مثيل للعميل**. يتضمن ذلك إنشاء مثيل للعميل وتوصيله بطريقة النقل المختارة.
- **تحديد الموارد التي تريد إدراجها**. يأتي خادم MCP مزودًا بموارد وأدوات ومطالبات، وعليك تحديد ما تريد إدراجه منها.
- **دمج العميل في تطبيق مضيف**. بعد معرفة إمكانات الخادم، عليك دمجه في تطبيقك المضيف، حتى تُستدعى ميزة الخادم المقابلة عندما يُدخل المستخدم مطالبة أو أمرًا آخر.

والآن بعد أن فهمنا على مستوى عالٍ ما نحن على وشك القيام به، لنلقِ نظرة على مثال.

### أي طلب يأتي أولًا؟

في `2026-07-28`، لا توجد مصافحة `initialize` ولا استدعاء أول مطلوب.
يحمل كل طلب إصدار البروتوكول وإمكانات العميل في `_meta`،
لذا فكلا الطلبين التاليين صالح ليكون الطلب الأول:

| الطلب الأول | متى يختاره العميل | ما الذي يعيده الخادم |
| --- | --- | --- |
| `server/discover` | عندما يريد معرفة الإصدارات المدعومة وإمكانات الخادم قبل القيام بأي شيء آخر. | `supportedVersions` والإمكانات ومعلومات الخادم. |
| `tools/list` (أو أي طلب عادي آخر) | عندما يعرف بالفعل الإصدار الذي يريده. | النتيجة العادية، أو `-32022` مع الإصدارات المدعومة إذا كان الإصدار غير صحيح. |

يجب على الخوادم تنفيذ `server/discover`؛ ويجوز للعملاء استدعاؤه. تستكشف عدة أمثلة
أدناه الإمكانات أولًا؛ وهذا خيار تتخذه تلك العملاء، وليس
قاعدة في البروتوكول. تثبت خطوة `first-request-without-discovery` في
[نسخة التبادل على السلك 3.17](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) أن
الترتيب الآخر يعمل مع خادم حقيقي.

### مثال على عميل

لنلقِ نظرة على عميل المثال هذا:

### TypeScript

يعمل هذا العميل الكامل من `solution/typescript` بعد `npm ci` و`npm run build`:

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

تعرض حلقة `for...in` في العميل المضمّن فهارس الموارد، لا أسماءها.
ولن تعرض أي فهارس للموارد إذا لم يُدرج الخادم موارد ملموسة؛
إذ تُدرج القوالب على نحو منفصل.

## تمرين: كتابة عميل

كما ذكرنا أعلاه، لنأخذ وقتنا في شرح الشيفرة، ويمكنك بالتأكيد كتابة الشيفرة معنا إن أردت.
اختر لغة واحدة. تعتمد المقاطع التالية بعضها على بعض؛ وبالنسبة إلى Python،
ضع مقاطع الإدراج والاستدعاء داخل الكتلة المتصلة `async with`
قبل انتهائها. توفر الحلول المرتبطة ملفات كاملة.

### -1- استيراد المكتبات

استورد مكتبات العميل والنقل. باستخدام **stdio**، يشغّل العميل خادمًا
محليًا ويتبادل الرسائل من خلال الإدخال والإخراج القياسيين.
للخادم المستضاف بصورة منفصلة، راجع
[Streamable HTTP](../06-http-streaming/README.md). طريقة النقل الأقدم HTTP+SSE
مهملة؛ فلا تستخدمها في التطبيقات الجديدة.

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

بالنسبة إلى Java، ستنشئ عميلًا يتصل بخادم MCP من التمرين السابق. باستخدام بنية مشروع Java Spring Boot نفسها التي استخدمناها في [البدء باستخدام خادم MCP](../../../../03-GettingStarted/01-first-server/solution/java)، أنشئ فئة Java جديدة باسم `SDKClient` في المجلد `src/main/java/com/microsoft/mcp/sample/client/` وأضف عمليات الاستيراد التالية:

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

ستحتاج إلى إضافة التبعيات التالية إلى ملف `Cargo.toml`.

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

بعد ذلك، يمكنك استيراد المكتبات اللازمة في شيفرة العميل.

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

لننتقل إلى إنشاء المثيل.

### -2- إنشاء مثيل للعميل والنقل

سنحتاج إلى إنشاء مثيل للنقل وآخر لعميلنا:

#### TypeScript

ثبّت المراجعة صراحةً. ينفّذ `connect()` عملية `server/discover`؛ وإذا لم يوفّر الخادم هذا الإصدار، فسيفشل بدلًا من الرجوع إلى إصدار أقدم بصمت.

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

في هذا المثال، يحدد `StdioServerParameters` عملية الخادم.
يوصل `main` العميل، ويرسل طلب استكشاف، ويتحقق من الاستجابة،
ويعتمد الإمكانات التي أعلن عنها الخادم. وتشغّل نقطة الدخول `main`
باستخدام `asyncio.run`.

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

في الشيفرة السابقة، قمنا بما يلي:

- استوردنا المكتبات المطلوبة.
- أنشأنا نقل stdio وأنشأنا عميلًا `mcpClient`. سنستخدم الأخير لإدراج الميزات المتاحة على خادم MCP واستدعائها.

تشير الوسيطة إلى ملف DLL لخادم مُجمّع. أنشئ
[مشروع الخادم](./solution/server/README.md) المجاور قبل تشغيل هذا العميل.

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

في الشيفرة السابقة، قمنا بما يلي:

- أنشأنا طريقة main تُعدّ نقل Streamable HTTP يشير إلى `http://localhost:8080`؛ ويتصل هذا النقل بنقطة نهاية MCP الافتراضية للخادم، `/mcp`.
- أنشأنا فئة عميل تأخذ النقل معاملًا في المُنشئ.
- أنشأنا عميلًا متزامنًا من الحزمة `io.modelcontextprotocol.modern` في حزمة SDK الرسمية، واستكشفنا `2026-07-28`.
- استخدمنا `HttpClientMcpTransport` لإجراء نقل Streamable HTTP لكل طلب، من دون تهيئة قديمة أو جلسات بروتوكول.

#### Rust

يشغّل عميل Rust المضمّن الخادم من `03-GettingStarted/01-first-server/solution/rust`. ويستخدم الاستكشاف مع `2026-07-28` باعتباره الإصدار المفضّل الوحيد.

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

### -3- إدراج ميزات الخادم

أصبح لدينا الآن عميل يمكنه الاتصال عند تشغيل البرنامج. لكنه لا يُدرج ميزاته فعليًا، فلنفعل ذلك الآن:

#### TypeScript

افحص الميزات التي أعلن عنها الخادم:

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

ندرج هنا الموارد المتاحة، `list_resources()` والأدوات، `list_tools`، ثم نطبعها.

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

أعلاه مثال على كيفية إدراج الأدوات الموجودة على الخادم. ثم نطبع اسم كل أداة.

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

في الشيفرة السابقة، قمنا بما يلي:

- استدعينا `client.tools().list()` للحصول على أدوات الخادم.
- تلقينا `ListToolsResult` يحتوي على معلومات عن جميع الأدوات، بما فيها أسماؤها وأوصافها ومخططات إدخالها.

لم يعد البروتوكول يعرّف `ping`. عند الحاجة إلى التحقق من دعم الإصدارات أو الإمكانات، استدعِ `server/discover`.

رائع، لقد جمعنا الآن كل الميزات. والسؤال الآن: متى نستخدمها؟ حسنًا، هذا العميل بسيط جدًا؛ أي إننا سنحتاج إلى استدعاء الميزات صراحةً عندما نريد استخدامها. في الفصل التالي، سننشئ عميلًا أكثر تقدمًا لديه إمكانية الوصول إلى نموذج لغوي كبير خاص به (LLM). أما الآن، فلنرَ كيف يمكننا استدعاء الميزات على الخادم:

#### Rust

في الدالة `main`، وبعد توصيل العميل، اقرأ معلومات الخادم وأدرج بعض ميزاته. لا توجد مصافحة `initialize`؛ إذ يحمل كل طلب بياناته الوصفية الخاصة بالبروتوكول.

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -4- استدعاء الميزات

لاستدعاء الميزات، علينا التأكد من تحديد الوسيطات الصحيحة، وفي بعض الحالات اسم ما نحاول استدعاءه.

#### TypeScript

اقرأ التحية، واحصل على مطالبة المراجعة، واستدعِ عملية الجمع:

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

في الشيفرة السابقة، قمنا بما يلي:

- استدعينا موردًا باسم `greeting` باستخدام `read_resource`.
- استدعينا أداة باسم `add` باستخدام `call_tool`.

#### .NET

1. لنضف بعض الشيفرة لاستدعاء أداة:

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. لطباعة النتيجة، إليك بعض الشيفرة للتعامل معها:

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

في الشيفرة السابقة، قمنا بما يلي:

- استدعينا أدوات الحاسبة باستخدام الباني `client.tool(...).arguments(...).call()` في SDK الحديثة.
- يحدد كل استدعاء للأداة اسم الأداة و`Map` للوسيطات التي تتطلبها الأداة.
- تتوقع أدوات الخادم أسماء معلمات محددة (مثل "a" و"b" للعمليات الحسابية).
- تُعاد النتائج على هيئة كائنات `CallToolResult` تحتوي على الاستجابة الواردة من الخادم.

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

### -5- تشغيل العميل

لتشغيل العميل، اكتب الأمر التالي في الطرفية:

#### TypeScript

من `solution/typescript`، شغّل:

```sh
npm ci
npm run build
npm run client
```

يبدأ العميل تشغيل خادم `build/index.js` المجاور له؛ ولا حاجة إلى طرفية منفصلة للخادم.

#### Python

من `solution/python`، اتبع
[تعليمات الإعداد](./solution/python/README.md)، ثم شغّل:

```sh
python client.py
```

#### .NET

أنشئ [مشروع الخادم](./solution/server/README.md) المجاور، ثم شغّل
العميل من `solution/dotnet`:

```sh
dotnet run
```

#### Java

أولًا، تأكد من أن خادم MCP يعمل على `http://localhost:8080`. ثم شغّل العميل:

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

بدلاً من ذلك، يمكنك تشغيل مشروع العميل الكامل المتوفر في مجلد الحل `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

من `solution/rust`، اتبع
[دليل إعداد Rust](./solution/rust/README.md)، ثم شغّل:

```bash
cargo fmt
cargo run
```

## المهمة

في هذه المهمة، ستستخدم ما تعلمته عن إنشاء عميل، لكنك ستنشئ عميلًا خاصًا بك.

إليك خادمًا يمكنك استخدامه واستدعاؤه عبر شيفرة العميل. حاول إضافة مزيد من الميزات إلى الخادم لجعله أكثر تشويقًا.

### TypeScript

استخدم الخادم الحالي هذا للمهمة. أضف أداة أخرى، ثم وسّع العميل المثبّت لاستدعائها:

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

اطلع على هذا المشروع لمعرفة كيفية [إضافة المطالبات والموارد](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/samples/EverythingServer/Program.cs).

وراجع هذا الرابط لمعرفة كيفية استدعاء [المطالبات والموارد](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

في [القسم السابق](../../../../03-GettingStarted/01-first-server)، تعلمت كيفية إنشاء خادم MCP بسيط باستخدام Rust. يمكنك مواصلة البناء عليه أو مراجعة هذا الرابط للاطلاع على مزيد من أمثلة خوادم MCP المستندة إلى Rust: [أمثلة على خوادم MCP](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## الحل

يحتوي **مجلد الحل** على عملاء خاصين بكل لغة. يشغّل بعضها خادمًا
محليًا، بينما يتصل عميل Java بخادم يعمل بصورة منفصلة.
تختلف الإمكانات وخطوات الإعداد؛ فاتبع ملف README الخاص بلغتك.

### 📁 بنية الحل

اختر لغة من [فهرس الحلول](./solution/README.md). لكل حل
ملفات مشروع ودليل إعداد خاص به. ويحتوي الدليل `solution/server`
على خادم .NET إضافي.

### 🚀 ما يتضمنه كل حل

يتضمن كل حل خاص بلغة معينة مشروعًا أو نصًا برمجيًا وملف README
يتضمن تعليمات الإعداد والتشغيل.

### 📖 استخدام الحلول

اتبع ملف README الخاص باللغة المحددة لتثبيت التبعيات وإنشاء العميل
وتشغيله. **يتضمن ناتج مثال TypeScript** كائن مطالبة، وقالب تحية،
ونص المورد، ونتيجة أداة. على سبيل المثال:

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

للاطلاع على الوثائق الكاملة والتعليمات خطوة بخطوة، راجع: **[📖 وثائق الحل](./solution/README.md)**

## 🎯 أمثلة كاملة

توضح هذه الأمثلة المستقلة عمليات مختلفة ينفذها العميل. وهي لا
تنفذ جميعها الميزات نفسها أو تستخدم وسيلة النقل نفسها.

### الأمثلة الكاملة المتاحة

| اللغة | الملف | الوصف |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | عميل Java يستخدم Streamable HTTP |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | عميل C# متكامل يستخدم نقل stdio مع بدء تشغيل الخادم تلقائيًا |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | عميل TypeScript يوضح الأدوات وموردًا وموجّهًا |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | عميل Python غير متزامن يتبع مؤشرات ترقيم الصفحات لسرد جميع الأدوات المتاحة |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | عميل Rust حديث يستخدم Tokio للعمليات غير المتزامنة |

**ما الذي حلّ محل هذا:** أُزيلت قائمة Rust المكررة لأنها استخدمت
دورة الحياة القديمة ومسار خادم شقيق غير موجود. استخدم
[حل Rust](./solution/rust/README.md) القابل للتشغيل، الذي يختار الاكتشاف الحديث.
راجع [سجل التغييرات بتاريخ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
للاطلاع على المصافحة التي أُزيلت.

### البدء باستخدام الأمثلة الكاملة

1. **اختر لغتك المفضلة** من الجدول أعلاه
2. **راجع ملف المثال الكامل** لفهم التنفيذ الكامل
3. **شغّل المثال** باستخدام [`complete_examples.md`](./complete_examples.md)
   أو دليل حل Rust
4. **عدّل المثال ووسّعه** ليناسب حالة الاستخدام الخاصة بك

للاطلاع على وثائق مفصلة حول تشغيل هذه الأمثلة وتخصيصها، راجع: **[📖 وثائق الأمثلة الكاملة](./complete_examples.md)**

### 💡 الحل مقابل الأمثلة الكاملة

| **مجلد الحل** | **الأمثلة الكاملة** |
|--------------------|--------------------- |
| بنية مشروع كاملة مع ملفات البناء | تطبيقات في ملف واحد |
| جاهزة للتشغيل مع التبعيات | أمثلة برمجية مركّزة |
| مشروع خاص بلغة معينة | مرجع تعليمي |
| أدوات خاصة بلغة معينة | مقارنة بين اللغات |

كلا النهجين قيّم - استخدم **مجلد الحل** للمشاريع الكاملة و**الأمثلة الكاملة** للتعلم والرجوع إليها.

## أهم النقاط

أهم النقاط حول العملاء في هذا الفصل هي ما يلي:

- يمكن استخدامها لاكتشاف الميزات على الخادم واستدعائها على حد سواء.
- يمكنها بدء تشغيل خادم عند بدء تشغيلها هي نفسها (كما في هذا الفصل)، لكن يمكن للعملاء أيضًا الاتصال بالخوادم قيد التشغيل.
- إنها طريقة رائعة لاختبار إمكانات الخادم إلى جانب بدائل مثل Inspector، كما وُضح في الفصل السابق.

## اختبر فهمك

لماذا نسرد الأدوات قبل استدعاء إحداها؟ تخبر القائمة العميل بالأدوات
المتاحة والمدخلات التي تتوقعها كل أداة.

## موارد إضافية

- [إنشاء العملاء في MCP](https://modelcontextprotocol.io/quickstart/client)

## نماذج

- [آلة حاسبة Java](../samples/java/calculator/README.md)
- [آلة حاسبة .NET](../../../../03-GettingStarted/samples/csharp)
- [آلة حاسبة JavaScript](../samples/javascript/README.md)
- [آلة حاسبة TypeScript](../samples/typescript/README.md)
- [آلة حاسبة Python](../../../../03-GettingStarted/samples/python)
- [آلة حاسبة Rust](../../../../03-GettingStarted/samples/rust)

## ما التالي

- التالي: [إنشاء عميل باستخدام نموذج لغوي كبير](../03-llm-client/README.md)


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->