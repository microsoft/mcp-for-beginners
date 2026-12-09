# إنشاء عميل باستخدام نموذج لغوي كبير

يستهدف هذا الدرس [مواصفة MCP بتاريخ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**المستوى:** مبتدئ. **المدة التقديرية للتخطيط:** 45–90 دقيقة، باستثناء الإعداد
وتوفير الخدمة. **المتطلب السابق:** [إنشاء عميل](../02-client/README.md).
تتطلب بعض الأمثلة خدمة نموذج خارجية وبيانات اعتماد.

**المسار:** [السابق: إنشاء عميل](../02-client/README.md) |
[التالي: VS Code](../04-vscode/README.md).

> [!NOTE]
> تتصل أمثلة عميل Java عبر HTTP القابل للبث على
> `http://127.0.0.1:8080/mcp`. يتفاوض خادم الآلة الحاسبة في Java على MCP
> `2026-07-28` باستخدام الاكتشاف الحديث، دون أي آلية رجوع قديمة.

حتى الآن، أنشأت خادمًا وعميلًا يستدعيه مباشرةً. في هذا
الدرس، ستضيف نموذجًا لغويًا كبيرًا (LLM) إلى العميل. يمكن للنموذج
تفسير طلب بلغة طبيعية واقتراح أداة MCP؛ ثم يرسل العميل
استدعاء الأداة هذا إلى الخادم. راجع استدعاءات الأدوات قبل السماح
بالعمليات التي لها آثار جانبية. تطلب حلول Python وTypeScript و.NET وJava وRust
الموافقة. استخدم في هذا التمرين أدوات موثوقة وغير مدمرة فقط.
لا تتضمن المقاطع التعليمية أدناه جميعها عمليات التحقق هذه؛ استخدم
الحلول الكاملة المرتبطة بدلًا من نسخ مقطع غير محمي.
تُرسل المطالبات وتعريفات الأدوات، وفي بعض الأمثلة نتائج الأدوات، إلى
موفر النموذج. لا تستخدم بيانات حساسة، وراجع شروطه وتكاليفه.

## نظرة عامة

تعلّم كيف يتيح العميل أدوات الخادم للنموذج ويتعامل مع استدعاء
أداة مقترح.

## أهداف التعلّم

بنهاية هذا الدرس، ستكون قادرًا على:

- إنشاء عميل باستخدام نموذج لغوي كبير.
- التفاعل بسلاسة مع خادم MCP باستخدام نموذج لغوي كبير.
- توفير تجربة أفضل للمستخدم النهائي على جانب العميل.

## النهج

إليك كيفية تفاعل العميل مع الخادم:

1. الاتصال بالخادم وسرد أدواته ومخططات الإدخال الخاصة بها.
1. إرسال طلب المستخدم وتعريفات الأدوات إلى النموذج.
1. إذا اقترح النموذج استدعاء أداة، فأرسل ذلك الاستدعاء إلى الخادم.
1. فحص النتيجة التي يعيدها الخادم.

## تمرين: إنشاء عميل باستخدام نموذج لغوي كبير

في هذا التمرين، سنتعلم إضافة نموذج لغوي كبير إلى عميلنا.
اختر لغة واحدة واتبع دليل الحل المرتبط بها لمعرفة التبعيات،
والأوامر، والسلوك المتوقع، واستكشاف الأخطاء وإصلاحها. توضّح المقاطع
كل خطوة؛ لكنها ليست جميعها برامج مستقلة.

### إعداد موفر النموذج

تستخدم أمثلة TypeScript و.NET وRust خدمة Microsoft Foundry. يستخدم
[مثال Python](./solution/python/README.md) موفرًا متوافقًا مع OpenAI،
ويستخدم مثال Java أدناه خدمة MiniMax. أعدّ فقط
الموفر المطلوب للغة التي اخترتها.

بالنسبة إلى TypeScript أو .NET أو Rust، أنشئ موردًا في Microsoft Foundry،
وانشر نموذجًا نشطًا مثل `gpt-5.1`، واضبط متغيرات البيئة هذه:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

استخدم اسم النشر في استدعاءات API. قد يختلف عن اسم النموذج
الأساسي. راجع
[جدول مواعيد إيقاف نماذج Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
قبل اختيار نموذج.

أُحيلت نماذج GitHub Models إلى التقاعد في 30 يوليو 2026.

### -1- الاتصال بالخادم

لننشئ عميلنا أولًا:

#### TypeScript

استخدم [حل TypeScript القابل للتشغيل](solution/typescript/README.md) مع Node.js 26.14.0. يستخدم `@modelcontextprotocol/client@2.4.0` ويثبّت الاكتشاف الحديث:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

استخدم [دليل حل Python](./solution/python/README.md) لتثبيت
التبعيات، وإعداد الموفر، وتشغيل العميل الكامل.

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

في الشيفرة السابقة، قمنا بما يلي:

- استيراد المكتبات اللازمة لـ MCP
- إنشاء عميل

#### .NET

استخدم [دليل حل .NET](./solution/dotnet/README.md) لإنشاء
الخادم والعميل قبل تشغيل المثال.

```csharp
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;
using OpenAI;
using OpenAI.Chat;
using System.ClientModel;
using System.Text.Json;

var endpoint = Environment.GetEnvironmentVariable("AZURE_OPENAI_ENDPOINT");
var apiKey = Environment.GetEnvironmentVariable("AZURE_OPENAI_API_KEY");
var deployment = Environment.GetEnvironmentVariable("AZURE_OPENAI_DEPLOYMENT") ?? "gpt-5.1";
if (string.IsNullOrWhiteSpace(endpoint) || string.IsNullOrWhiteSpace(apiKey))
{
    Console.WriteLine("Please set AZURE_OPENAI_ENDPOINT and AZURE_OPENAI_API_KEY.");
    return;
}

var client = new ChatClient(
    model: deployment,
    credential: new ApiKeyCredential(apiKey),
    options: new OpenAIClientOptions
    {
        Endpoint = new Uri($"{endpoint.TrimEnd('/')}/openai/v1/")
    });

var clientTransport = new StdioClientTransport(new()
{
    Name = "Demo Server",
    Command = Environment.GetEnvironmentVariable("DOTNET_HOST_PATH") ?? "dotnet",
    Arguments = [Path.GetFullPath(Path.Combine(AppContext.BaseDirectory,
        "../../../../../../02-client/solution/server/bin/Debug/net10.0/server.dll"))],
    InheritEnvironmentVariables = false,
    EnvironmentVariables = new Dictionary<string, string?>
    {
        ["DOTNET_ROOT"] = Environment.GetEnvironmentVariable("DOTNET_ROOT")
    },
});

await using var mcpClient = await McpClient.CreateAsync(clientTransport,
    new McpClientOptions { ProtocolVersion = "2026-07-28" });
```

#### Java

ابدأ خادم الآلة الحاسبة كما هو موضح في
[دليل حل Java](./solution/java/README.md).

أولًا، ستحتاج إلى إضافة تبعيات LangChain4j إلى ملف `pom.xml`. أضف هذه التبعيات لتمكين تكامل MCP وواجهة MiniMax API المتوافقة مع OpenAI:

```xml
<properties>
    <java.version>25</java.version>
    <langchain4j.version>1.24.1</langchain4j.version>
</properties>

<!-- The LangChain4j BOM pins every LangChain4j module to the matching release -->
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>dev.langchain4j</groupId>
            <artifactId>langchain4j-bom</artifactId>
            <version>${langchain4j.version}</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<dependencies>
    <!-- LangChain4j MCP Integration (the BOM selects the matching version) -->
    <dependency>
        <groupId>dev.langchain4j</groupId>
        <artifactId>langchain4j-mcp</artifactId>
    </dependency>

    <!-- OpenAI Official API Client (the BOM selects the matching version) -->
    <dependency>
        <groupId>dev.langchain4j</groupId>
        <artifactId>langchain4j-open-ai-official</artifactId>
    </dependency>

    <!-- Spring Boot Starter (optional, for production apps) -->
    <dependency>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-actuator</artifactId>
    </dependency>
</dependencies>
```

اضبط مفتاح API الخاص بـ MiniMax، ونقطة النهاية والنموذج اختياريًا.
النموذج الافتراضي هو `MiniMax-M3.1-Flash`؛ استخدم `MiniMax-M3` للنموذج الآخر
الحالي. تُمرر قيم `MINIMAX_MODEL_ID` القديمة الصريحة أو المخصصة
كما هي؛ ويعتمد توفرها على نقطة النهاية. إذا لم يتم ضبط `OPENAI_BASE_URL`،
فإن `MINIMAX_REGION` يدعم `global_en` و`cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

لاختيار نقطة النهاية حسب المنطقة بدلًا من ذلك، احذف `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

ثم أنشئ فئة عميل Java:

```java
import dev.langchain4j.mcp.McpToolProvider;
import dev.langchain4j.mcp.client.DefaultMcpClient;
import dev.langchain4j.mcp.client.McpClient;
import dev.langchain4j.mcp.client.transport.McpTransport;
import dev.langchain4j.mcp.client.transport.http.StreamableHttpMcpTransport;
import dev.langchain4j.model.chat.ChatModel;
import dev.langchain4j.model.openaiofficial.OpenAiOfficialChatModel;
import dev.langchain4j.service.AiServices;
import dev.langchain4j.service.tool.ToolProvider;

import java.time.Duration;
import java.util.List;
import java.util.Map;
import java.util.TreeSet;

public class LangChain4jClient {

    private static final String DEFAULT_BASE_URL = "https://api.minimax.io/v1";
    private static final String DEFAULT_MODEL_ID = "MiniMax-M3.1-Flash";
    private static final Map<String, String> REGIONAL_BASE_URLS = Map.of(
            "global_en", "https://api.minimax.io/v1",
            "cn_zh", "https://api.minimaxi.com/v1");

    public static void main(String[] args) throws Exception {
        ChatModel model = OpenAiOfficialChatModel.builder()
                .baseUrl(resolveBaseUrl())
                .apiKey(requireEnv("OPENAI_API_KEY"))
                .timeout(Duration.ofSeconds(60))
                .modelName(resolveModelName())
                .build();

        // Create MCP transport for connecting to server
        McpTransport transport = StreamableHttpMcpTransport.builder()
                .url("http://127.0.0.1:8080/mcp")
                .timeout(Duration.ofSeconds(60))
                .build();

        // Create MCP client
        McpClient mcpClient = new DefaultMcpClient.Builder()
                .protocolVersion("2026-07-28")
                .subscribeToToolListChanges(false)
                .transport(transport)
                .build();
    }

    private static String resolveBaseUrl() {
        String baseUrl = System.getenv("OPENAI_BASE_URL");
        if (baseUrl != null && !baseUrl.isBlank()) {
            return baseUrl;
        }

        String region = System.getenv("MINIMAX_REGION");
        if (region == null || region.isBlank()) {
            return DEFAULT_BASE_URL;
        }

        String regionalBaseUrl = REGIONAL_BASE_URLS.get(region);
        if (regionalBaseUrl == null) {
            throw new IllegalArgumentException("Unsupported MINIMAX_REGION value: " + region
                    + ". Supported values: " + new TreeSet<>(REGIONAL_BASE_URLS.keySet()));
        }
        return regionalBaseUrl;
    }

    private static String resolveModelName() {
        String modelId = System.getenv("MINIMAX_MODEL_ID");
        if (modelId == null || modelId.isBlank()) {
            return DEFAULT_MODEL_ID;
        }
        // Preserve explicit legacy and custom model IDs.
        return modelId;
    }

    private static String requireEnv(String name) {
        String value = System.getenv(name);
        if (value == null || value.isBlank()) {
            throw new IllegalStateException(name + " environment variable is not set");
        }
        return value;
    }
}
```

في الشيفرة السابقة:

- **أضفنا تبعيات LangChain4j**: مطلوبة لتكامل MCP وواجهة MiniMax API المتوافقة مع OpenAI
- **استوردنا مكتبات LangChain4j**: لتكامل MCP ووظائف نموذج الدردشة من OpenAI
- **أنشأنا `ChatModel`**: جرى إعداده لاستخدام MiniMax مع مفتاح MiniMax API ونقطة النهاية ومعرّف النموذج المدعوم
- **أعددنا نقل HTTP**: للاتصال بخادم MCP على `http://127.0.0.1:8080/mcp` باستخدام Streamable HTTP.
- **أنشأنا عميل MCP**: لتولي الاتصال بالخادم
- **استخدمنا دعم MCP المضمّن في LangChain4j**: الذي يبسّط التكامل بين نماذج LLM وخوادم MCP

#### Rust

يبدأ [حل Rust](./solution/rust/README.md) المضمّن في المستودع
[نموذج خادم Rust الأول](../01-first-server/solution/rust/README.md) على شكل
عملية فرعية. ويتضمن المشروع بالفعل التبعيات التالية:

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> لا توجد مكتبة Rust رسمية لـ OpenAI، لكن الحزمة `async-openai` هي [مكتبة تحتفظ بها جهة مجتمعية](https://docs.rs/async-openai/latest/async_openai/) شائعة الاستخدام.

افتح الملف `src/main.rs` واستبدل محتواه بالشيفرة التالية:

```rust
use async_openai::{Client, config::OpenAIConfig};
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ListToolsResult, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt, RoleClient, RunningService},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use serde_json::{Value, json};
use std::error::Error;
use tokio::process::Command;

#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    // Initial message
    let mut messages = vec![json!({"role": "user", "content": "What is the sum of 3 and 2?"})];

    // Setup OpenAI client
    let endpoint = std::env::var("AZURE_OPENAI_ENDPOINT")?;
    let api_key = std::env::var("AZURE_OPENAI_API_KEY")?;
    let openai_client = Client::with_config(
        OpenAIConfig::new()
            .with_api_base(format!("{}/openai/v1", endpoint.trim_end_matches('/')))
            .with_api_key(api_key),
    );

    // Setup MCP client (point to 01-first-server/solution/rust)
    let server_dir = std::path::Path::new(env!("CARGO_MANIFEST_DIR"))
        .parent() // solution
        .and_then(|p| p.parent()) // 03-llm-client
        .and_then(|p| p.parent()) // 03-GettingStarted
        .map(|p| p.join("01-first-server/solution/rust"))
        .expect("Failed to resolve server directory path");

    let mcp_client = ClientConfig::default()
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

    // TODO: Get MCP tool listing 

    // TODO: LLM conversation with tool calls

    Ok(())
}
```

تُعدّ هذه الشيفرة تطبيق Rust يتصل بخادم MCP وبنشر نموذج في Microsoft Foundry
للتفاعل مع نماذج LLM.

> [!IMPORTANT]
> عيّن `AZURE_OPENAI_ENDPOINT` و`AZURE_OPENAI_API_KEY` و
> `AZURE_OPENAI_DEPLOYMENT` قبل تشغيل التطبيق.

رائع، في الخطوة التالية، لنسرد الإمكانات المتوفرة على الخادم.

### -2- سرد إمكانات الخادم

سنتصل الآن بالخادم ونطلب إمكاناته:

#### Typescript

استرجع مخططات الأدوات كاملة. لا ترسل إلى النموذج `properties` وحده:

```typescript
const toolsResult = await client.listTools();
const tools = toolsResult.tools.map(tool => ({
  type: "function" as const,
  function: { name: tool.name, description: tool.description, parameters: tool.inputSchema },
}));
```

#### Python

```python
resources = await client.list_resources()
print([str(resource.uri) for resource in resources.resources])
tools = await client.list_tools()
for tool in tools.tools:
    print(tool.name, tool.input_schema)
```

إليك ما أضفناه:

- سردنا الموارد والأدوات وطبَعناها. وبالنسبة إلى الأدوات، نسرد أيضًا `input_schema` (أي `inputSchema` للأداة في بروتوكول MCP)، وسنستخدمه لاحقًا.

#### .NET

```csharp
async Task<List<ChatTool>> GetMcpTools()
{
    Console.WriteLine("Listing tools");
    var tools = await mcpClient.ListToolsAsync();

    List<ChatTool> toolDefinitions = [];

    foreach (var tool in tools)
    {
        Console.WriteLine($"Connected to server with tools: {tool.Name}");
        Console.WriteLine($"Tool description: {tool.Description}");
        Console.WriteLine($"Tool parameters: {tool.JsonSchema}");

        // TODO: convert tool definition from MCP tool to LLm tool     
    }

    return toolDefinitions;
}
```

في الشيفرة السابقة:

- سردنا الأدوات المتاحة على خادم MCP
- سردنا اسم كل أداة ووصفها ومخططها. وسنستخدم الأخير لاستدعاء الأدوات بعد قليل.

#### Java

لا يطلب هذا الجزء التعليمي الموافقة. أما
[حل Java](./solution/java/README.md) فيغلّف موفّر الأدوات لطلب
الموافقة قبل تنفيذ أداة يقترحها النموذج.

```java
// Create a tool provider that automatically discovers MCP tools
ToolProvider toolProvider = McpToolProvider.builder()
        .mcpClients(List.of(mcpClient))
        .build();

// The MCP tool provider automatically handles:
// - Listing available tools from the MCP server
// - Converting MCP tool schemas to LangChain4j format
// - Managing tool execution and responses
```

في الشيفرة السابقة:

- أنشأنا `McpToolProvider` يكتشف جميع الأدوات من خادم MCP ويسجلها تلقائيًا
- يتولى موفّر الأدوات داخليًا التحويل بين مخططات أدوات MCP وتنسيق الأدوات في LangChain4j
- يجرّد هذا النهج عملية سرد الأدوات يدويًا وتحويلها

#### Rust

يتم استرجاع الأدوات من خادم MCP باستخدام الطريقة `list_tools`. أضف الشيفرة التالية إلى الدالة `main` بعد إعداد عميل MCP:

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -3- تحويل إمكانات الخادم إلى أدوات لنموذج LLM

الخطوة التالية بعد سرد إمكانات الخادم هي تحويلها إلى تنسيق يفهمه نموذج LLM. وبمجرد تنفيذ ذلك، يمكننا تقديم هذه الإمكانات إلى نموذج LLM على هيئة أدوات.

#### TypeScript

مرّر `inputSchema` الكامل من MCP بوصفه `parameters` لدالة النموذج. وأبقِ `type` و`properties` و`required` وأي قيود متداخلة دون تغيير:

```typescript
import type { Tool } from "@modelcontextprotocol/client";

function openAiToolAdapter(tool: Tool) {
  return {
    type: "function" as const,
    function: { name: tool.name, description: tool.description, parameters: tool.inputSchema },
  };
}
```

#### Python

1. لننشئ أولًا دالة التحويل التالية

    ```python
    def convert_to_llm_tool(tool):
        return {
            "type": "function",
            "function": {
                "name": tool.name,
                "description": tool.description or tool.name,
                "parameters": tool.input_schema,
            },
        }
    ```

    في الدالة أعلاه `convert_to_llm_tools`، نأخذ استجابة أداة MCP ونحوّلها إلى تنسيق يفهمه نموذج LLM.

2. بعد ذلك، لنحدّث شيفرة العميل للاستفادة من هذه الدالة كما يلي:

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    هنا، نضيف استدعاءً إلى `convert_to_llm_tool` لتحويل استجابة أداة MCP إلى صيغة يمكننا تمريرها إلى نموذج LLM لاحقًا.

#### .NET

1. لنضف شيفرة لتحويل استجابة أداة MCP إلى صيغة يفهمها نموذج LLM

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

في الشيفرة السابقة:

- أنشأنا دالة `ConvertFrom` تأخذ الاسم والوصف ومخطط الإدخال.
- أنشأنا `ChatTool` من OpenAI انطلاقًا من مخطط JSON لأداة MCP.

2. لنرَ كيف يمكننا تحديث بعض الشيفرات الحالية للاستفادة من الدالة أعلاه:

    ```csharp
    async Task<List<ChatTool>> GetMcpTools()
    {
        Console.WriteLine("Listing tools");
        var tools = await mcpClient.ListToolsAsync();

        List<ChatTool> toolDefinitions = [];

        foreach (var tool in tools)
        {
            Console.WriteLine($"Connected to server with tools: {tool.Name}");
            Console.WriteLine($"Tool description: {tool.Description}");
            Console.WriteLine($"Tool parameters: {tool.JsonSchema}");

            var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
            Console.WriteLine($"Tool definition: {def}");
            toolDefinitions.Add(def);
        }

        return toolDefinitions;
    }
    ```

في الشيفرة السابقة:

- حدّثنا الدالة لتحويل استجابة أداة MCP إلى أداة لنموذج LLM. لنلقِ نظرة على الشيفرة التي أضفناها:

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

مرّر `Tool.JsonSchema` الكامل إلى `ConvertFrom`، بما في ذلك `type`, `properties`، و `required`. إن تمرير `properties` فقط يؤدي إلى فقدان قيود التحقق. تتحقق بيئة اختبار النموذج المحلية من هذا المخطط الكامل.

#### Java

```java
// Create a Bot interface for natural language interaction
public interface Bot {
    String chat(String prompt);
}

// Configure the AI service with LLM and MCP tools
Bot bot = AiServices.builder(Bot.class)
        .chatModel(model)
        .toolProvider(toolProvider)
        .build();
```

في التعليمات البرمجية السابقة، قمنا بما يلي:

- تعريف واجهة `Bot` بسيطة للتفاعلات باللغة الطبيعية
- استخدام `AiServices` من LangChain4j لربط نموذج اللغة الكبير تلقائيًا بموفّر أدوات MCP
- يتولى إطار العمل تلقائيًا تحويل مخططات الأدوات واستدعاء الدوال في الخلفية
- يلغي هذا الأسلوب الحاجة إلى تحويل الأدوات يدويًا، إذ يتولى LangChain4j جميع تعقيدات تحويل أدوات MCP إلى صيغة متوافقة مع نموذج اللغة الكبير

#### Rust

لتحويل استجابة أداة MCP إلى صيغة يمكن لنموذج اللغة الكبير فهمها، سنضيف دالة مساعدة تنسّق قائمة الأدوات. أضف التعليمات البرمجية التالية إلى ملف `main.rs` أسفل الدالة `main` . ستُستدعى هذه الدالة عند إرسال الطلبات إلى نموذج اللغة الكبير:

```rust
fn format_tools(tools: &ListToolsResult) -> Result<Vec<Value>, Box<dyn Error>> {
    let tools_json = serde_json::to_value(tools)?;
    let tools_array = tools_json["tools"]
        .as_array()
        .ok_or("Missing MCP tools list")?;

    let formatted_tools = tools_array
        .iter()
        .map(|tool| {
            json!({
                "type": "function",
                "function": {
                    "name": tool["name"],
                    "description": tool["description"],
                    "parameters": tool["inputSchema"]
                }
            })
        })
        .collect();

    Ok(formatted_tools)
}
```

رائع، لسنا مهيئين للتعامل مع طلبات المستخدمين بعد، فلنتناول ذلك الآن.

### -4- التعامل مع طلب موجّه المستخدم

في هذا الجزء من التعليمات البرمجية، سنتعامل مع طلبات المستخدمين.

#### TypeScript

يتحقق [حل TypeScript](./solution/typescript/README.md) من الوسيطات التي يقدّمها النموذج ويطلب
الموافقة عليها. يستدعي المقتطف التعليمي التالي
الأدوات تلقائيًا؛ فلا تستخدمه مع أدوات تُحدث آثارًا جانبية. شغّل
`npm test` لاستخدام بيئة اختبار محلية للنموذج؛ تتطلب استدعاءات Azure OpenAI الفعلية
بيانات اعتماد ولا يغطيها ذلك الاختبار.

```typescript
import { Client, type Tool } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";
import type { Transport } from "@modelcontextprotocol/client";
import OpenAI from "openai";
import { z } from "zod"; // Import zod for schema validation

class MyClient {
    private openai: OpenAI;
    private client: Client;
    constructor(){
      const endpoint = process.env.AZURE_OPENAI_ENDPOINT;
      const apiKey = process.env.AZURE_OPENAI_API_KEY;
      if (!endpoint || !apiKey) {
        throw new Error("AZURE_OPENAI_ENDPOINT and AZURE_OPENAI_API_KEY are required");
      }

        this.openai = new OpenAI({
        baseURL: `${endpoint.replace(/\/$/, "")}/openai/v1/`,
        apiKey,
        });



        this.client = new Client(
            {
                name: "example-client",
                version: "1.0.0"
            },
            {
              capabilities: {},
              versionNegotiation: { mode: { pin: "2026-07-28" } }
            }
            );    
    }

    async connectToServer(transport: Transport) {
        await this.client.connect(transport);
        console.error("MCPClient started on stdin/stdout");
        try {
          await this.run();
        } finally {
          // Close the connection so the process can exit
          await this.client.close();
        }
    }

    openAiToolAdapter(tool: Tool) {
          return {
            type: "function" as const, // Explicitly set type to "function"
            function: {
              name: tool.name,
              description: tool.description,
              parameters: tool.inputSchema,
            },
          };
    }

    async callTools(
        tool_calls: OpenAI.Chat.Completions.ChatCompletionMessageToolCall[]
      ) {
        for (const tool_call of tool_calls) {
          if (tool_call.type !== "function") {
            throw new Error(`Unsupported tool call type: ${tool_call.type}`);
          }
          const toolName = tool_call.function.name;
          const args = tool_call.function.arguments;

          console.log(`Calling tool ${toolName} with args ${JSON.stringify(args)}`);


          // 2. Call the server's tool 
          const toolResult = await this.client.callTool({
            name: toolName,
            arguments: z.record(z.string(), z.unknown()).parse(JSON.parse(args)),
          });

          console.log("Tool result: ", toolResult);

          // 3. Do something with the result
          // TODO  

         }
    }

    async run() {
        console.log("Asking server for available tools");
        const toolsResult = await this.client.listTools();
        const tools = toolsResult.tools.map((tool) => {
            return this.openAiToolAdapter({
              name: tool.name,
              description: tool.description,
              inputSchema: tool.inputSchema,
            });
        });

        const messages: OpenAI.Chat.Completions.ChatCompletionMessageParam[] = [
            {
                role: "user",
                content: "What is the sum of 2 and 3?",
            },
        ];

        console.log("Querying LLM: ", messages[0].content);
        let response = this.openai.chat.completions.create({
          model: process.env.AZURE_OPENAI_DEPLOYMENT ?? "gpt-5.1",
          max_completion_tokens: 1000,
            messages,
            tools: tools,
        });    

        // 1. Go through the LLM response, for each choice, check if it has tool calls
        for (const choice of (await response).choices) {
          const message = choice.message;
          if (message.tool_calls) {
              console.log("Making tool call")
              await this.callTools(message.tool_calls);
          }
        }
    }

}

let client = new MyClient();
 const transport = new StdioClientTransport({
            command: "node",
            args: ["./build/index.js"]
        });

await client.connectToServer(transport);
```

#### Python

1. لنضف بعض عمليات الاستيراد اللازمة لاستدعاء نموذج لغة كبير

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. بعد ذلك، لنضف الدالة التي ستستدعي نموذج اللغة الكبير. ينفّذ هذا المقتطف التعليمي
    الاستدعاءات تلقائيًا؛ أما
    [حل Python](./solution/python/README.md) فيتطلب الموافقة بدلًا من ذلك.
    يستخدم هذا المثال
    النموذج النشط `gpt-5.1` . راجع
    [جدول إيقاف نماذج Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    عند اختيار نموذج لتطبيقك.

    ```python
    async def answer(client: Client, provider: AsyncOpenAI, model: str, prompt: str) -> str:
        """Return tool results to the model before requesting its final answer."""
        tools = (await client.list_tools()).tools
        definitions = [
            {"type": "function", "function": {
                "name": tool.name,
                "description": tool.description or tool.name,
                "parameters": tool.input_schema,
            }}
            for tool in tools
        ]
        allowed = {tool.name for tool in tools}
        messages = [{"role": "user", "content": prompt}]
        response = await provider.chat.completions.create(model=model, messages=messages, tools=definitions)
        message = response.choices[0].message
        messages.append(message.model_dump(exclude_none=True))
        for call in message.tool_calls or []:
            if call.type != "function" or call.function.name not in allowed:
                raise ValueError("Provider requested an unadvertised tool")
            arguments = json.loads(call.function.arguments)
            if not isinstance(arguments, dict):
                raise ValueError("Tool arguments must be a JSON object")
            result = await client.call_tool(call.function.name, arguments)
            messages.append({
                "role": "tool",
                "tool_call_id": call.id,
                "content": result.model_dump_json(by_alias=True, exclude_none=True),
            })
        if message.tool_calls:
            response = await provider.chat.completions.create(model=model, messages=messages)
            message = response.choices[0].message
        if not message.content:
            raise RuntimeError("The provider returned no final answer")
        return message.content
    ```

    في التعليمات البرمجية السابقة، قمنا بما يلي:

    - مرّرنا إلى نموذج اللغة الكبير الدوال التي وجدناها على خادم MCP وحوّلناها.
    - ثم استدعينا نموذج اللغة الكبير مع تلك الدوال.
    - بعد ذلك، نفحص النتيجة لمعرفة الدوال التي ينبغي استدعاؤها، إن وجدت.
    - أخيرًا، نمرّر مصفوفة من الدوال لاستدعائها.

3. الخطوة الأخيرة، لنحدّث التعليمات البرمجية الرئيسية:

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    كانت تلك الخطوة الأخيرة. في التعليمات البرمجية أعلاه، نقوم بما يلي:

    - استدعاء أداة MCP عبر `call_tool` باستخدام دالة رأى نموذج اللغة الكبير أنه ينبغي استدعاؤها بناءً على موجّهنا.
    - طباعة نتيجة استدعاء الأداة على خادم MCP.

#### .NET

تنفّذ المقتطفات التعليمية التالية الأدوات المقترحة دون موافقة.
استخدم [حل .NET](./solution/dotnet/README.md) لمراجعة
اسم الأداة ووسيطاتها والموافقة عليها قبل التنفيذ.

1. لنستعرض بعض التعليمات البرمجية لإرسال طلب موجّه إلى نموذج لغة كبير:

    ```csharp
    var tools = await GetMcpTools();

    for (int i = 0; i < tools.Count; i++)
    {
        var tool = tools[i];
        Console.WriteLine($"MCP Tools def: {i}: {tool}");
    }

    // 0. Define the chat history and the user message
    var userMessage = "add 2 and 4";

    chatHistory.Add(new UserChatMessage(userMessage));


    // 2. Define options, including the tools
    var options = new ChatCompletionOptions
    {
        Tools = { tools[0] }
    };

    // 3. Call the model  

    ChatCompletion response = await client.CompleteChatAsync(chatHistory, options);
    var content = response.Content.FirstOrDefault()?.Text;

    ```

    في التعليمات البرمجية السابقة، قمنا بما يلي:

    - جلب الأدوات من خادم MCP، `var tools = await GetMcpTools()`.
    - تعريف موجّه للمستخدم `userMessage`.
    - إنشاء كائن خيارات يحدد النموذج والأدوات.
    - إرسال طلب إلى نموذج اللغة الكبير.

2. خطوة أخيرة، لنتحقق مما إذا كان نموذج اللغة الكبير يرى أنه ينبغي استدعاء دالة:

    ```csharp
    // 4. Check if the response contains a function call
    for (int i = 0; i < response.ToolCalls.Count; i++)
    {
        var call = response.ToolCalls[i];
        Console.WriteLine($"Tool call {i}: {call.FunctionName} with arguments {call.FunctionArguments}");
        //Tool call 0: add with arguments {"a":2,"b":4}

        var dict = JsonSerializer.Deserialize<Dictionary<string, object>>(call.FunctionArguments);
        var result = await mcpClient.CallToolAsync(
            call.FunctionName,
            dict!,
            cancellationToken: CancellationToken.None
        );

        var textBlock = result.Content.OfType<TextContentBlock>().FirstOrDefault();
        if (textBlock != null)
        {
            Console.WriteLine(textBlock.Text);
        }

    }
    ```

    في التعليمات البرمجية السابقة، قمنا بما يلي:

    - مررنا على قائمة من استدعاءات الدوال.
    - لكل استدعاء أداة، نستخرج الاسم والوسيطات ونستدعي الأداة على خادم MCP باستخدام عميل MCP. وأخيرًا نطبع النتائج.

إليك التعليمات البرمجية كاملة:

```csharp
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;
using OpenAI;
using OpenAI.Chat;
using System.ClientModel;
using System.Text.Json;

var endpoint = Environment.GetEnvironmentVariable("AZURE_OPENAI_ENDPOINT");
var apiKey = Environment.GetEnvironmentVariable("AZURE_OPENAI_API_KEY");
var deployment = Environment.GetEnvironmentVariable("AZURE_OPENAI_DEPLOYMENT") ?? "gpt-5.1";
if (string.IsNullOrWhiteSpace(endpoint) || string.IsNullOrWhiteSpace(apiKey))
{
    Console.WriteLine("Please set AZURE_OPENAI_ENDPOINT and AZURE_OPENAI_API_KEY.");
    return;
}

var client = new ChatClient(
    model: deployment,
    credential: new ApiKeyCredential(apiKey),
    options: new OpenAIClientOptions
    {
        Endpoint = new Uri($"{endpoint.TrimEnd('/')}/openai/v1/")
    });
var chatHistory = new List<ChatMessage>
{
    new SystemChatMessage("You are a helpful assistant that knows about AI")
};

var clientTransport = new StdioClientTransport(new()
{
    Name = "Demo Server",
    Command = Environment.GetEnvironmentVariable("DOTNET_HOST_PATH") ?? "dotnet",
    Arguments = [Path.GetFullPath(Path.Combine(AppContext.BaseDirectory,
        "../../../../../../02-client/solution/server/bin/Debug/net10.0/server.dll"))],
    InheritEnvironmentVariables = false,
    EnvironmentVariables = new Dictionary<string, string?>
    {
        ["DOTNET_ROOT"] = Environment.GetEnvironmentVariable("DOTNET_ROOT")
    },
});

Console.WriteLine("Setting up stdio transport");

await using var mcpClient = await McpClient.CreateAsync(clientTransport,
    new McpClientOptions { ProtocolVersion = "2026-07-28" });

ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}

async Task<List<ChatTool>> GetMcpTools()
{
    Console.WriteLine("Listing tools");
    var tools = await mcpClient.ListToolsAsync();

    List<ChatTool> toolDefinitions = [];

    foreach (var tool in tools)
    {
        Console.WriteLine($"Connected to server with tools: {tool.Name}");
        Console.WriteLine($"Tool description: {tool.Description}");
        Console.WriteLine($"Tool parameters: {tool.JsonSchema}");

        var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
        Console.WriteLine($"Tool definition: {def}");
        toolDefinitions.Add(def);
    }

    return toolDefinitions;
}

// 1. List tools on mcp server

var tools = await GetMcpTools();
for (int i = 0; i < tools.Count; i++)
{
    var tool = tools[i];
    Console.WriteLine($"MCP Tools def: {i}: {tool}");
}

// 2. Define the chat history and the user message
var userMessage = "add 2 and 4";

chatHistory.Add(new UserChatMessage(userMessage));

// 3. Define options, including the tools
var options = new ChatCompletionOptions
{
    Tools = { tools[0] }
};

// 4. Call the model  

ChatCompletion response = await client.CompleteChatAsync(chatHistory, options);
var content = response.Content.FirstOrDefault()?.Text;

// 5. Check if the response contains a function call
for (int i = 0; i < response.ToolCalls.Count; i++)
{
    var call = response.ToolCalls[i];
    Console.WriteLine($"Tool call {i}: {call.FunctionName} with arguments {call.FunctionArguments}");
    //Tool call 0: add with arguments {"a":2,"b":4}

    var dict = JsonSerializer.Deserialize<Dictionary<string, object>>(call.FunctionArguments);
    var result = await mcpClient.CallToolAsync(
        call.FunctionName,
        dict!,
        cancellationToken: CancellationToken.None
    );

    var textBlock = result.Content.OfType<TextContentBlock>().FirstOrDefault();
    if (textBlock != null)
    {
        Console.WriteLine(textBlock.Text);
    }

}

// 6. Print the generic response
Console.WriteLine($"Assistant response: {content}");
```

#### Java

```java
try {
    // Execute natural language requests that automatically use MCP tools
    String response = bot.chat("Calculate the sum of 24.5 and 17.3 using the calculator service");
    System.out.println(response);

    response = bot.chat("What's the square root of 144?");
    System.out.println(response);

    response = bot.chat("Show me the help for the calculator service");
    System.out.println(response);
} finally {
    mcpClient.close();
}
```

في التعليمات البرمجية السابقة، قمنا بما يلي:

- استخدام موجّهات بسيطة باللغة الطبيعية للتفاعل مع أدوات خادم MCP
- يتولى إطار عمل LangChain4j تلقائيًا ما يلي:
  - تحويل موجّهات المستخدم إلى استدعاءات أدوات عند الحاجة
  - استدعاء أدوات MCP المناسبة بناءً على قرار نموذج اللغة الكبير
  - إدارة تدفق المحادثة بين نموذج اللغة الكبير وخادم MCP
- تُرجع الطريقة `bot.chat()` استجابات باللغة الطبيعية قد تتضمن نتائج تنفيذ أدوات MCP
- يوفر هذا الأسلوب تجربة مستخدم سلسة لا يحتاج فيها المستخدمون إلى معرفة تفاصيل تنفيذ MCP الأساسية

للاطلاع على العميل الكامل، بما في ذلك الواجهة `Bot` ، راجع
[دليل حل Java](./solution/java/README.md).

#### Rust

هنا يحدث معظم العمل. سنستدعي نموذج اللغة الكبير باستخدام موجّه المستخدم الأولي، ثم نعالج الاستجابة لمعرفة ما إذا كانت هناك حاجة إلى استدعاء أي أدوات. إذا كان الأمر كذلك، فسنستدعي تلك الأدوات ونواصل المحادثة مع نموذج اللغة الكبير حتى لا تعود هناك حاجة إلى استدعاء أدوات ونحصل على استجابة نهائية.

ينفّذ المقتطف التعليمي التالي الأدوات المقترحة دون موافقة.
استخدم [حل Rust](./solution/rust/README.md) لمراجعة اسم الأداة والوسيطات والموافقة عليها
قبل التنفيذ.

سنجري عدة استدعاءات إلى LLM، لذا لنعرّف دالة تتولى استدعاء LLM. أضف الدالة التالية إلى ملف `main.rs`:

```rust
async fn call_llm(
    client: &Client<OpenAIConfig>,
    messages: &[Value],
    tools: &ListToolsResult,
) -> Result<Value, Box<dyn Error>> {
    let model = std::env::var("AZURE_OPENAI_DEPLOYMENT").unwrap_or_else(|_| "gpt-5.1".to_string());
    let response = client
        .chat()
        .create_byot(json!({
            "messages": messages,
            "model": model,
            "tools": format_tools(tools)?,
        }))
        .await?;
    Ok(response)
}
```

تأخذ هذه الدالة عميل LLM، وقائمة من الرسائل (بما فيها مطالبة المستخدم)، والأدوات من خادم MCP، ثم ترسل طلبًا إلى LLM وتُعيد الاستجابة.

ستحتوي استجابة LLM على مصفوفة من `choices`. سنحتاج إلى معالجة النتيجة للتحقق مما إذا كانت هناك أي `tool_calls`. يخبرنا ذلك بأن LLM يطلب استدعاء أداة محددة باستخدام وسيطاتها. أضف الشيفرة التالية إلى أسفل ملف `main.rs` لتعريف دالة تتولى معالجة استجابة LLM:

```rust
async fn process_llm_response(
    llm_response: &Value,
    mcp_client: &RunningService<RoleClient, ClientConfig>,
    openai_client: &Client<OpenAIConfig>,
    mcp_tools: &ListToolsResult,
    messages: &mut Vec<Value>,
) -> Result<(), Box<dyn Error>> {
    let Some(message) = llm_response
        .get("choices")
        .and_then(|c| c.as_array())
        .and_then(|choices| choices.first())
        .and_then(|choice| choice.get("message"))
    else {
        return Err("Model response is missing choices[0].message".into());
    };

    // Print content if available
    if let Some(content) = message.get("content").and_then(|c| c.as_str()) {
        println!("🤖 {}", content);
    }

    // Handle tool calls
    if let Some(tool_calls) = message.get("tool_calls").and_then(|tc| tc.as_array()) {
        messages.push(message.clone()); // Add assistant message

        // Execute each tool call
        for tool_call in tool_calls {
            let (tool_id, name, args) = extract_tool_call_info(tool_call)?;
            println!("⚡ Calling tool: {}", name);

            let result =
                mcp_client
                    .call_tool(CallToolRequestParams::new(name).with_arguments(
                        serde_json::from_str::<serde_json::Map<String, Value>>(&args)?,
                    ))
                    .await?;

            // Add tool result to messages
            messages.push(json!({
                "role": "tool",
                "tool_call_id": tool_id,
                "content": serde_json::to_string_pretty(&result)?
            }));
        }

        // Continue conversation with tool results
        let response = call_llm(openai_client, messages, mcp_tools).await?;
        Box::pin(process_llm_response(
            &response,
            mcp_client,
            openai_client,
            mcp_tools,
            messages,
        ))
        .await?;
    }
    Ok(())
}
```

إذا وُجدت `tool_calls`، تستخرج الدالة معلومات الأداة، وتستدعي خادم MCP بطلب الأداة، ثم تضيف النتائج إلى رسائل المحادثة. بعد ذلك تتابع المحادثة مع LLM، وتُحدَّث الرسائل باستجابة المساعد ونتائج استدعاء الأداة.

لاستخراج معلومات استدعاء الأداة التي يعيدها LLM لاستدعاءات MCP، سنضيف دالة مساعدة أخرى لاستخراج كل ما يلزم لإجراء الاستدعاء. أضف الشيفرة التالية إلى أسفل ملف `main.rs`:

```rust
fn extract_tool_call_info(tool_call: &Value) -> Result<(String, String, String), Box<dyn Error>> {
    let tool_id = tool_call
        .get("id")
        .and_then(|id| id.as_str())
        .filter(|value| !value.is_empty())
        .ok_or("Missing tool call id")?
        .to_string();
    let function = tool_call.get("function").ok_or("Missing function")?;
    let name = function
        .get("name")
        .and_then(|n| n.as_str())
        .filter(|value| !value.is_empty())
        .ok_or("Missing tool name")?
        .to_string();
    let args = function
        .get("arguments")
        .and_then(|a| a.as_str())
        .ok_or("Missing tool arguments")?
        .to_string();
    Ok((tool_id, name, args))
}
```

بعد تجهيز جميع الأجزاء، يمكننا الآن معالجة مطالبة المستخدم الأولية واستدعاء LLM. حدّث الدالة `main` لتتضمن الشيفرة التالية:

```rust
// LLM conversation with tool calls
let response = call_llm(&openai_client, &messages, &tools).await?;
process_llm_response(
    &response,
    &mcp_client,
    &openai_client,
    &tools,
    &mut messages,
)
.await?;
mcp_client.cancel().await?;
```

سيستعلم هذا من LLM باستخدام مطالبة المستخدم الأولية التي تطلب حساب مجموع عددين، ثم يعالج الاستجابة للتعامل ديناميكيًا مع استدعاءات الأدوات.

رائع، لقد أنجزت ذلك!

## التمرين

خذ الشيفرة من التمرين وطوّر الخادم بإضافة المزيد من الأدوات. ثم أنشئ عميلًا مزودًا بـ LLM، كما في التمرين، واختبره باستخدام مطالبات مختلفة للتأكد من استدعاء جميع أدوات الخادم ديناميكيًا. تتيح هذه الطريقة لبناء العميل للمستخدم النهائي تجربة استخدام رائعة، إذ يمكنه استخدام المطالبات بدلًا من أوامر العميل المحددة، دون أن يدرك استدعاء أي خادم MCP.

## الحل

[الحل](./solution/README.md)

## أهم النقاط

- تتيح إضافة LLM إلى عميلك طريقة أفضل للمستخدمين للتفاعل مع خوادم MCP.
- عليك تحويل استجابة خادم MCP إلى صيغة يستطيع LLM فهمها.

## تحقّق من فهمك

هل ينفّذ النموذج أداة MCP مباشرةً؟ لا. يتلقى العميل
اختيار النموذج للأداة ويستدعي الخادم. تعيد بعض العملاء النتيجة إلى
النموذج؛ أما أمثلة TypeScript و.NET فتطبعها بدلًا من ذلك.

## أمثلة

- [آلة حاسبة Java](../samples/java/calculator/README.md)
- [آلة حاسبة .NET](../../../../03-GettingStarted/samples/csharp)
- [آلة حاسبة JavaScript](../samples/javascript/README.md)
- [آلة حاسبة TypeScript](../samples/typescript/README.md)
- [آلة حاسبة Python](../../../../03-GettingStarted/samples/python)
- [آلة حاسبة Rust](../../../../03-GettingStarted/samples/rust)

## موارد إضافية

## ما التالي

- التالي: [استهلاك خادم باستخدام Visual Studio Code](../04-vscode/README.md)


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->