# إنشاء عميل

يستهدف هذا الدرس [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**المستوى:** مبتدئ. **المدة المقدرة:** 45–90 دقيقة، باستثناء الإعداد.
**المتطلب السابق:** [خادمك الأول](../01-first-server/README.md).

**المسار:** [السابق: الخادم الأول](../01-first-server/README.md) |
[التالي: عميل مع نموذج لغوي كبير](../03-llm-client/README.md).

العملاء تطبيقات أو نصوص برمجية مخصصة تتواصل مباشرةً مع خادم MCP لطلب الموارد والأدوات والمطالبات. وعلى خلاف استخدام أداة الفحص، التي توفر واجهة رسومية للتفاعل مع الخادم، تتيح لك كتابة عميلك الخاص إجراء تفاعلات برمجية مؤتمتة. وهذا يمكّن المطورين من دمج إمكانات MCP في سير عملهم، وأتمتة المهام، وإنشاء حلول مخصصة لتلبية احتياجات محددة.

## نظرة عامة

يقدم هذا الدرس مفهوم العملاء ضمن منظومة بروتوكول سياق النموذج (MCP) . ستتعلم كيفية كتابة عميلك الخاص وجعله يتصل بخادم MCP.

## أهداف التعلم

بنهاية هذا الدرس، ستتمكن من:

- فهم ما يمكن للعميل فعله.
- كتابة عميلك الخاص.
- الاتصال بخادم MCP واختبار العميل للتأكد من أن الخادم يعمل كما هو متوقع.

## ما الذي يتطلبه إنشاء عميل؟

لإنشاء عميل، ستحتاج إلى القيام بما يلي:

- **استيراد المكتبات المناسبة**. ستستخدم المكتبة نفسها كما في السابق، لكن ببنى مختلفة.
- **إنشاء مثيل للعميل**. يتضمن ذلك إنشاء مثيل للعميل وربطه بطريقة النقل المختارة.
- **تحديد الموارد المطلوب إدراجها**. يحتوي خادم MCP على موارد وأدوات ومطالبات؛ وعليك تحديد ما تريد إدراجه منها.
- **دمج العميل في تطبيق مضيف**. بعد معرفة إمكانات الخادم، ستحتاج إلى دمجه في تطبيقك المضيف، بحيث تُستدعى ميزة الخادم المناسبة عندما يكتب المستخدم مطالبة أو أمرًا آخر.

بعد أن فهمنا على مستوى عالٍ ما نحن بصدد القيام به، دعونا ننتقل إلى مثال.

### ما الطلب الذي يأتي أولًا؟

في `2026-07-28` لا توجد `initialize` مصافحة ولا يوجد استدعاء أول مطلوب.
يحمل كل طلب إصدار البروتوكول وإمكانات العميل في `_meta`,
لذا فإن كلا هذين الطلبين صالح ليكون الأول:

| الطلب الأول | متى يختاره العميل | ما الذي يعيده الخادم |
| --- | --- | --- |
| `server/discover` | يريد معرفة الإصدارات المدعومة وإمكانات الخادم قبل القيام بأي شيء آخر. | `supportedVersions`، والإمكانات ومعلومات الخادم. |
| `tools/list` (أو أي طلب عادي آخر) | يعرف بالفعل الإصدار الذي يريده. | النتيجة العادية، أو `-32022` الإصدارات المدعومة إذا كان الإصدار غير صحيح. |

يجب على الخوادم تنفيذ `server/discover`؛ ويجوز للعملاء استدعاؤه. وتبدأ عدة
من الأمثلة أدناه بالاكتشاف؛ وهذا اختيار تتخذه تلك العملاء، وليس
قاعدة في البروتوكول. وتثبت خطوة `first-request-without-discovery` في
[سجل التبادل السلكي للإصدار 3.17](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) أن
الترتيب الآخر يعمل مع خادم حقيقي.

للتدرب اختياريًا على التعليمات البرمجية المحلية وأذونات العمليات، جرّب
[تمرين البحث في التعليمات البرمجية عبر stdio في Python](./solution/python/code-lookup/README.md).
فهو يستخدم مستودعًا مؤقتًا ولا يتطلب نموذجًا أو حسابًا سحابيًا.

### مثال على عميل

دعونا نلقي نظرة على مثال هذا العميل:

### TypeScript

يعمل هذا العميل المتكامل انطلاقًا من `solution/typescript` بعد `npm ci` و `npm run build`:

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

حلقة العميل الموجودة في المستودع `for...in` تطبع فهارس الموارد، لا أسماء الموارد. ولا تطبع أي فهارس للموارد عندما لا يسرد الخادم موارد فعلية؛ إذ تُدرج القوالب بشكل منفصل.
أسماء. ولا تطبع أي فهارس للموارد عندما لا يسرد الخادم موارد فعلية؛ إذ تُدرج القوالب بشكل منفصل.
الموارد؛ وتُدرج القوالب بشكل منفصل.

## تمرين: كتابة عميل

كما ذكرنا أعلاه، دعونا نأخذ وقتنا في شرح التعليمات البرمجية، وبالطبع يمكنك كتابة الشيفرة معنا إن أردت.
اختر لغة واحدة. تُبنى المقاطع التالية بعضها على بعض؛ في Python،
ضع مقاطع القائمة والاستدعاء داخل كتلة الاتصال `async with`
قبل انتهائها. توفر الحلول المرتبطة ملفات كاملة.

### -1- استيراد المكتبات

استورد مكتبات العميل والنقل. عند استخدام **stdio**, يشغّل العميل
خادمًا محليًا ويتبادل الرسائل عبر الإدخال والإخراج القياسيين لديه.
لخادم مستضاف بشكل منفصل، راجع
[Streamable HTTP](../06-http-streaming/README.md). النقل الأقدم HTTP+SSE
مهمل؛ فلا تستخدمه في عمليات التنفيذ الجديدة.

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

في Java، ستنشئ عميلًا يتصل بخادم MCP من التمرين السابق. وباستخدام بنية مشروع Java Spring Boot نفسها من [البدء باستخدام خادم MCP](../../../../03-GettingStarted/01-first-server/solution/java)، أنشئ فئة Java جديدة باسم `SDKClient` في المجلد `src/main/java/com/microsoft/mcp/sample/client/` وأضف عمليات الاستيراد التالية:

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

ستحتاج إلى إضافة التبعيات التالية إلى ملف `Cargo.toml` .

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

بعد ذلك، يمكنك استيراد المكتبات اللازمة في تعليمات العميل البرمجية.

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

### -2- إنشاء مثيل للعميل ووسيلة النقل

سنحتاج إلى إنشاء مثيل لوسيلة النقل وآخر لعميلنا:

#### TypeScript

ثبّت المراجعة صراحةً. `connect()` ينفذ `server/discover`؛ وسيفشل الخادم الذي لا يوفر هذا الإصدار بدلًا من الرجوع بصمت إلى إصدار أقدم.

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

في هذا المثال، `StdioServerParameters` يحدد عملية الخادم.
`main` يوصل العميل، ويرسل طلب اكتشاف، ويتحقق من صحة الاستجابة،
ويعتمد الإمكانات التي أعلنها الخادم. وتشغّل نقطة الدخول `main`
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
- أنشأنا وسيلة نقل stdio وأنشأنا عميلًا `mcpClient`. وسنستخدم الأخير لإدراج ميزات خادم MCP واستدعائها.

تشير الوسيطة إلى ملف DLL لخادم مُجمّع. أنشئ مشروع الخادم الشقيق
[الخادم](./solution/server/README.md) قبل تشغيل هذا العميل.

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

- أنشأنا طريقة main تُعدّ وسيلة نقل Streamable HTTP وتشير إلى `http://localhost:8080`؛ وهي تتصل بنقطة نهاية MCP الافتراضية للخادم، `/mcp`.
- وأنشأنا فئة عميل تتلقى وسيلة النقل كمعامل مُنشئ.
- أنشئ عميلًا متزامنًا من حزمة `io.modelcontextprotocol.modern` في SDK الرسمي واكتشف `2026-07-28`.
- استخدم `HttpClientMcpTransport` للنقل Streamable HTTP لكل طلب، من دون تهيئة قديمة أو جلسات بروتوكول.

#### Rust

يشغّل عميل Rust الموجود في المستودع الخادم من `03-GettingStarted/01-first-server/solution/rust`. ويستخدم الاكتشاف مع `2026-07-28` بوصفه الإصدار المفضّل الوحيد.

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

لدينا الآن عميل يمكنه الاتصال عند تشغيل البرنامج. لكنه لا يسرد ميزاته فعليًا، لذا لنفعل ذلك الآن:

#### TypeScript

افحص الميزات التي أعلنها الخادم:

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

هنا نسرد الموارد المتاحة، `list_resources()` والأدوات، `list_tools` ونطبعها.

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

فيما يلي مثال على كيفية إدراج أدوات الخادم. ثم نطبع اسم كل أداة.

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

في الشيفرة السابقة، قمنا بما يلي:

- استدعينا `client.tools().list()` للحصول على أدوات الخادم.
- وتلقينا `ListToolsResult` يحتوي على معلومات عن جميع الأدوات، بما فيها أسماؤها وأوصافها ومخططات الإدخال الخاصة بها.

لم يعد البروتوكول يعرّف `ping`. عندما تحتاج إلى التحقق من دعم إصدار أو من الإمكانات، استدعِ `server/discover`.

رائع، لقد التقطنا الآن جميع الميزات. والسؤال الآن: متى نستخدمها؟ حسنًا، هذا العميل بسيط جدًا، بمعنى أننا سنحتاج إلى استدعاء الميزات صراحةً عند الرغبة في استخدامها. في الفصل التالي، سننشئ عميلًا أكثر تطورًا لديه إمكانية الوصول إلى نموذجه اللغوي الكبير الخاص به، LLM. أما الآن، فلنرَ كيف يمكننا استدعاء ميزات الخادم:

#### Rust

في الدالة `main` ، بعد توصيل العميل، اقرأ معلومات الخادم واسرد بعض ميزاته. لا توجد `initialize` مصافحة؛ إذ يحمل كل طلب بيانات البروتوكول الوصفية الخاصة به.

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -4- استدعاء الميزات

لاستدعاء الميزات، علينا التأكد من تحديد الوسيطات الصحيحة، وفي بعض الحالات اسم العنصر الذي نحاول استدعاءه.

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
- واستدعينا أداة باسم `add` باستخدام `call_tool`.

#### .NET

1. لنضف بعض الشيفرة لاستدعاء أداة:

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. لطباعة النتيجة، إليك بعض الشيفرة لمعالجة ذلك:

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

- استدعينا أدوات الآلة الحاسبة باستخدام `client.tool(...).arguments(...).call()` الحديث في SDK.
- يحدد كل استدعاء أداة اسم الأداة و `Map` من الوسيطات التي تتطلبها تلك الأداة.
- تتوقع أدوات الخادم أسماء معلمات محددة (مثل "a" و"b" للعمليات الحسابية).
- وتُعاد النتائج على شكل كائنات `CallToolResult` تحتوي على استجابة الخادم.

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

يبدأ العميل تشغيل خادمه الشقيق `build/index.js` ؛ فلا حاجة إلى نافذة طرفية منفصلة للخادم.

#### Python

من `solution/python`، اتبع
[تعليمات الإعداد](./solution/python/README.md)ثم شغّل:

```sh
python client.py
```

#### .NET

أنشئ مشروع الخادم الشقيق [الخادم](./solution/server/README.md)ثم شغّل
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

بدلًا من ذلك، يمكنك تشغيل مشروع العميل المتكامل المرفق في مجلد الحل `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

من `solution/rust`، اتبع
[دليل إعداد Rust](./solution/rust/README.md)ثم شغّل:

```bash
cargo fmt
cargo run
```

## المهمة

في هذه المهمة، ستستخدم ما تعلمته لإنشاء عميل، ولكنك ستنشئ عميلًا خاصًا بك.

إليك خادمًا يمكنك استخدامه واستدعاؤه عبر تعليمات العميل البرمجية. حاول إضافة مزيد من الميزات إلى الخادم لجعله أكثر تشويقًا.

### TypeScript

استخدم هذا الخادم الحالي للمهمة. أضف أداة أخرى، ثم وسّع العميل المثبّت ليستدعيها:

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

راجع الأمثلة الرسمية لمعرفة كيفية إضافة [المطالبات](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) و [الموارد](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

وراجع هذا الرابط أيضًا لمعرفة كيفية استدعاء [المطالبات والموارد](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

في [القسم السابق](../../../../03-GettingStarted/01-first-server)، تعلمت كيفية إنشاء خادم MCP بسيط باستخدام Rust. يمكنك مواصلة البناء عليه، أو الاطلاع على هذا الرابط لمزيد من أمثلة خوادم MCP المبنية على Rust: [أمثلة خوادم MCP](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## الحل

يحتوي **مجلد الحل** على عملاء مخصصين لكل لغة. يشغّل بعضهم
خادمًا محليًا، بينما يتصل عميل Java بخادم يعمل بشكل منفصل.
تختلف الإمكانات ومتطلبات الإعداد؛ فاتبع ملف README الخاص بلغتك.

### 📁 بنية الحل

اختر لغة من [فهرس الحلول](./solution/README.md). لكل حل
ملفات مشروعه ودليل الإعداد الخاص به. ويحتوي `solution/server` الدليل
على خادم .NET إضافي.

### 🚀 ما يتضمنه كل حل

يتضمن كل حل خاص بلغة معينة مشروعًا أو نصًا برمجيًا وملف README
يتضمن تعليمات الإعداد والتشغيل.

### 📖 استخدام الحلول

اتبع ملف README الخاص باللغة المختارة لتثبيت التبعيات وإنشاء
العميل وتشغيله. **نموذج لمخرجات TypeScript** يتضمن كائن مطالبة وتحّية
القالب، ونص المورد، ونتيجة الأداة. على سبيل المثال:

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

للاطلاع على الوثائق الكاملة والتعليمات خطوة بخطوة، راجع: **[📖 وثائق الحل](./solution/README.md)**

## 🎯 أمثلة كاملة

توضح هذه الأمثلة المستقلة عمليات مختلفة للعميل. وهي لا
تنفذ جميعها الميزات نفسها أو تستخدم وسيلة النقل نفسها.

### الأمثلة الكاملة المتاحة

| اللغة | الملف | الوصف |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | عميل Java يستخدم Streamable HTTP |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | عميل كامل C# يستخدم نقل stdio مع بدء تشغيل الخادم تلقائيًا |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | عميل TypeScript يوضح استخدام الأدوات ومورد وموجّه |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | عميل Python غير متزامن يتبع مؤشرات ترقيم الصفحات لسرد كل أداة متاحة |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | عميل Rust الحالي الذي يستخدم Tokio للعمليات غير المتزامنة |

**ما الذي حلّ محل هذا:** أُزيل إدراج Rust المكرر لأنه استخدم
دورة الحياة القديمة ومسار خادم شقيق غير موجود. استخدم الحل القابل للتشغيل
[حل Rust](./solution/rust/README.md)، الذي يختار الاكتشاف الحديث.
راجع [سجل التغييرات بتاريخ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
للاطلاع على المصافحة التي أُزيلت.

### البدء باستخدام الأمثلة الكاملة

1. **اختر اللغة التي تفضلها** من الجدول أعلاه
2. **راجع ملف المثال الكامل** لفهم التنفيذ الكامل
3. **شغّل المثال** باستخدام [`complete_examples.md`](./complete_examples.md)
   أو دليل حل Rust
4. **عدّل المثال ووسّعه** ليناسب حالة الاستخدام الخاصة بك

للاطلاع على الوثائق التفصيلية حول تشغيل هذه الأمثلة وتخصيصها، راجع: **[📖 وثائق الأمثلة الكاملة](./complete_examples.md)**

### 💡 الحل مقابل الأمثلة الكاملة

| **مجلد الحل** | **الأمثلة الكاملة** |
|--------------------|--------------------- |
| بنية مشروع كاملة مع ملفات البناء | تنفيذات في ملف واحد |
| جاهزة للتشغيل مع التبعيات | أمثلة برمجية مركزة |
| مشروع خاص بكل لغة | مرجع تعليمي |
| أدوات خاصة بكل لغة | مقارنة بين اللغات |

كلا النهجين مفيد؛ استخدم **مجلد الحل** للمشاريع الكاملة، و **الأمثلة الكاملة** للتعلم والرجوع إليها.

## أهم النقاط

فيما يلي أهم النقاط المتعلقة بالعملاء في هذا الفصل:

- يمكن استخدامها لاكتشاف ميزات الخادم واستدعائها.
- يمكنها بدء تشغيل خادم أثناء بدء تشغيلها هي نفسها (كما في هذا الفصل) لكن يمكن للعملاء أيضًا الاتصال بالخوادم قيد التشغيل.
- إنها طريقة رائعة لاختبار إمكانات الخادم إلى جانب بدائل مثل Inspector، كما ورد في الفصل السابق.

## اختبر مدى فهمك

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