# ایجاد کلاینتی با LLM

این درس بر اساس [مشخصات MCP نسخه 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**سطح:** مبتدی. **زمان تقریبی:** ۴۵ تا ۹۰ دقیقه، بدون احتساب راه‌اندازی
و فراهم‌سازی سرویس. **پیش‌نیاز:** [ایجاد کلاینت](../02-client/README.md).
برخی مثال‌ها به یک سرویس مدل خارجی و اطلاعات دسترسی نیاز دارند.

**مسیر یادگیری:** [قبلی: ایجاد کلاینت](../02-client/README.md) |
[بعدی: VS Code](../04-vscode/README.md).

> [!NOTE]
> مثال‌های کلاینت Java از طریق Streamable HTTP در
> `http://127.0.0.1:8080/mcp`متصل می‌شوند. سرور ماشین‌حساب Java دربارهٔ MCP
> `2026-07-28` با استفاده از سازوکار کشف مدرن و بدون جایگزین قدیمی مذاکره می‌کند.

تا اینجا، سروری ساخته‌اید و کلاینتی که مستقیماً آن را فراخوانی می‌کند. در این
درس، یک مدل زبانی بزرگ (LLM) به کلاینت اضافه می‌کنید. مدل می‌تواند
یک درخواست به زبان طبیعی را تفسیر کند و یک ابزار MCP را پیشنهاد دهد؛ سپس کلاینت
فراخوانی آن ابزار را به سرور می‌فرستد. پیش از اجازه دادن به
عملیاتی که عوارض جانبی دارند، فراخوانی‌های ابزار را بررسی کنید. راهکارهای Python، TypeScript، .NET، Java و Rust
برای دریافت تأیید درخواست می‌کنند. در این تمرین فقط از ابزارهای مورد اعتماد و غیرمخرب استفاده کنید.
قطعه‌کدهای آموزشی زیر همگی شامل این بررسی‌های تأیید نیستند؛ به‌جای کپی کردن
قطعه‌کدی که محافظت نشده است، از راهکارهای کاملِ پیوندشده استفاده کنید.
اعلان‌ها، تعریف ابزارها و در برخی مثال‌ها نتایج ابزار به ارائه‌دهندهٔ
مدل فرستاده می‌شوند. از داده‌های حساس استفاده نکنید و شرایط و هزینه‌های آن را بررسی کنید.

## مرور کلی

یاد بگیرید کلاینت چگونه ابزارهای سرور را در اختیار مدل می‌گذارد و یک
فراخوانی ابزار پیشنهادی را مدیریت می‌کند.

## اهداف یادگیری

در پایان این درس، می‌توانید:

- کلاینتی با LLM ایجاد کنید.
- با استفاده از LLM به‌راحتی با سرور MCP تعامل کنید.
- تجربهٔ کاربری بهتری در سمت کلاینت فراهم کنید.

## روش کار

نحوهٔ تعامل کلاینت با سرور به این صورت است:

1. به سرور متصل شوید و ابزارهای آن و طرح‌واره‌های ورودی‌شان را فهرست کنید.
1. درخواست کاربر و تعریف ابزارها را برای مدل بفرستید.
1. اگر مدل فراخوانی ابزاری را پیشنهاد کرد، آن فراخوانی را به سرور بفرستید.
1. نتیجهٔ برگردانده‌شده از سرور را بررسی کنید.

## تمرین: ایجاد کلاینتی با LLM

در این تمرین یاد می‌گیریم چگونه یک LLM به کلاینت خود اضافه کنیم.
یک زبان را انتخاب کنید و راهنمای راهکار پیوندشدهٔ آن را برای وابستگی‌ها،
دستورها، رفتار مورد انتظار و عیب‌یابی دنبال کنید. قطعه‌کدها هر
مرحله را نشان می‌دهند؛ اما همگی برنامه‌های مستقلی نیستند.

### پیکربندی ارائه‌دهندهٔ مدل

مثال‌های TypeScript، .NET و Rust از Microsoft Foundry استفاده می‌کنند. مثال
[Python](./solution/python/README.md) از یک ارائه‌دهندهٔ سازگار با OpenAI
استفاده می‌کند و مثال Java زیر از MiniMax بهره می‌برد. فقط ارائه‌دهندهٔ موردنیاز
زبان انتخابی‌تان را پیکربندی کنید.

برای TypeScript، .NET یا Rust، یک منبع Microsoft Foundry ایجاد کنید،
مدلی فعال مانند `gpt-5.1`را مستقر کنید و این متغیرهای محیطی را تنظیم کنید:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

در فراخوانی‌های API از نام استقرار استفاده کنید. این نام ممکن است با نام مدل
زیربنایی متفاوت باشد. پیش از انتخاب مدل،
[برنامهٔ زمان‌بندی بازنشستگی مدل‌های Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
را بررسی کنید.

GitHub Models در ۳۰ ژوئیهٔ ۲۰۲۶ بازنشسته شد.

### -۱- اتصال به سرور

ابتدا کلاینت خود را ایجاد می‌کنیم:

#### TypeScript

از [راهکار قابل‌اجرای TypeScript](solution/typescript/README.md) با Node.js 26.14.0 استفاده کنید. این راهکار از `@modelcontextprotocol/client@2.4.0` استفاده می‌کند و سازوکار کشف مدرن را ثابت نگه می‌دارد:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

برای نصب [راهنمای راهکار Python](./solution/python/README.md) راهنمای راهکار Python
وابستگی‌ها، پیکربندی ارائه‌دهنده و اجرای کلاینت کامل، از راهنمای راهکار Python استفاده کنید.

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

در کد قبلی این کارها را انجام دادیم:

- کتابخانه‌های موردنیاز برای MCP را وارد کردیم
- یک کلاینت ایجاد کردیم

#### .NET

از [راهنمای راهکار .NET](./solution/dotnet/README.md) برای ساخت
سرور و کلاینت پیش از اجرای مثال استفاده کنید.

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

سرور ماشین‌حساب را طبق توضیحات
[راهنمای راهکار Java](./solution/java/README.md).

ابتدا باید وابستگی‌های LangChain4j را به فایل `pom.xml` خود اضافه کنید. برای فعال‌سازی یکپارچه‌سازی MCP و API سازگار با OpenAI در MiniMax، این وابستگی‌ها را اضافه کنید:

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

کلید API مربوط به MiniMax و در صورت تمایل، نقطهٔ پایانی و مدل را تنظیم کنید.
مدل پیش‌فرض `MiniMax-M3.1-Flash`است؛ برای مدل دیگرِ `MiniMax-M3` فعلی از
مقادیر صریح قدیمی یا سفارشی `MINIMAX_MODEL_ID` استفاده کنید؛ این مقادیر
بدون تغییر عبور داده می‌شوند. در دسترس بودن به نقطهٔ پایانی شما بستگی دارد. اگر `OPENAI_BASE_URL`
تنظیم نشده باشد، `MINIMAX_REGION` از `global_en` و `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

برای انتخاب نقطهٔ پایانی بر اساس منطقه، به‌جای آن `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

سپس کلاس کلاینت Java خود را ایجاد کنید:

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

در کد قبلی این کارها را انجام دادیم:

- **وابستگی‌های LangChain4j را اضافه کردیم**: برای یکپارچه‌سازی MCP و API سازگار با OpenAI در MiniMax لازم است
- **کتابخانه‌های LangChain4j را وارد کردیم**: برای یکپارچه‌سازی MCP و قابلیت مدل گفت‌وگوی OpenAI
- **یک `ChatModel`**: ایجاد کردیم که برای استفاده از MiniMax با کلید API، نقطهٔ پایانی و شناسهٔ مدل پشتیبانی‌شدهٔ شما پیکربندی شده است
- **انتقال HTTP را راه‌اندازی کردیم**: برای اتصال به سرور MCP در `http://127.0.0.1:8080/mcp` از Streamable HTTP استفاده می‌کند.
- **یک کلاینت MCP ایجاد کردیم**: که ارتباط با سرور را مدیریت می‌کند
- **از پشتیبانی داخلی LangChain4j برای MCP استفاده کردیم**: که یکپارچه‌سازی LLMها با سرورهای MCP را ساده می‌کند

#### Rust

راهکار [Rust](./solution/rust/README.md) ثبت‌شده در مخزن،
[نمونهٔ first-server در Rust](../01-first-server/solution/rust/README.md) را به‌عنوان یک
فرایند فرزند اجرا می‌کند. پروژهٔ آن از پیش این وابستگی‌ها را دارد:

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> کتابخانهٔ رسمی Rust برای OpenAI وجود ندارد؛ بااین‌حال، crate `async-openai` یک کتابخانهٔ [نگه‌داری‌شده توسط جامعه](https://docs.rs/async-openai/latest/async_openai/) است که معمولاً استفاده می‌شود.

فایل `src/main.rs` را باز کنید و محتوای آن را با کد زیر جایگزین کنید:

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

این کد یک برنامهٔ Rust راه‌اندازی می‌کند که برای تعامل با LLM به یک سرور MCP و
استقرار مدل Microsoft Foundry متصل می‌شود.

> [!IMPORTANT]
> تنظیم کنید: `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`، و
> `AZURE_OPENAI_DEPLOYMENT` پیش از اجرای برنامه.

عالی است؛ در مرحلهٔ بعد، قابلیت‌های سرور را فهرست می‌کنیم.

### -۲- فهرست کردن قابلیت‌های سرور

حالا به سرور متصل می‌شویم و قابلیت‌های آن را می‌پرسیم:

#### TypeScript

طرح‌واره‌های کامل ابزار را دریافت کنید. فقط `properties` آن‌ها را برای مدل نفرستید:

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

مواردی که اضافه کردیم:

- منابع و ابزارها را فهرست کردیم و نمایش دادیم. برای ابزارها، `input_schema` (همچنین `inputSchema` ابزار را در پروتکل MCP فهرست می‌کنیم؛) که بعداً از آن استفاده خواهیم کرد.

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

در کد قبلی این کارها را انجام دادیم:

- ابزارهای موجود در سرور MCP را فهرست کردیم
- برای هر ابزار، نام، توضیحات و طرح‌وارهٔ آن را فهرست کردیم. کمی بعد از مورد آخر برای فراخوانی ابزارها استفاده می‌کنیم.

#### Java

این قطعهٔ آموزشی درخواست تأیید نمی‌کند. راهکار
[Java](./solution/java/README.md) ارائه‌دهنده را طوری می‌پیچد که پیش از اجرای ابزار پیشنهادی مدل،
تأیید لازم باشد.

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

در کد قبلی این کارها را انجام دادیم:

- یک `McpToolProvider` ایجاد کردیم که همهٔ ابزارهای سرور MCP را به‌طور خودکار کشف و ثبت می‌کند
- ارائه‌دهندهٔ ابزار، تبدیل میان طرح‌واره‌های ابزار MCP و قالب ابزار LangChain4j را در داخل خود مدیریت می‌کند
- این رویکرد، فهرست‌کردن دستی ابزارها و فرایند تبدیل را انتزاع می‌کند

#### Rust

بازیابی ابزارها از سرور MCP با استفاده از متد `list_tools` انجام می‌شود. در تابع `main` خود، پس از راه‌اندازی کلاینت MCP، کد زیر را اضافه کنید:

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -۳- تبدیل قابلیت‌های سرور به ابزارهای LLM

پس از فهرست‌کردن قابلیت‌های سرور، گام بعدی تبدیل آن‌ها به قالبی است که LLM درک می‌کند. پس از این کار می‌توانیم این قابلیت‌ها را به‌عنوان ابزار در اختیار LLM خود قرار دهیم.

#### TypeScript

کل `inputSchema` MCP را به‌عنوان `parameters`تابع مدل ارسال کنید. موارد `type`, `properties`, `required`و هرگونه محدودیت تو‌در‌تو را دست‌نخورده نگه دارید:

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

1. ابتدا تابع مبدل زیر را ایجاد می‌کنیم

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

    در تابع بالا `convert_to_llm_tools` پاسخ یک ابزار MCP را می‌گیریم و آن را به قالبی تبدیل می‌کنیم که LLM بتواند درک کند.

2. حالا کد کلاینت خود را به‌روزرسانی می‌کنیم تا از این تابع استفاده کند:

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    در اینجا، فراخوانی‌ای برای `convert_to_llm_tool` اضافه می‌کنیم تا پاسخ ابزار MCP را به چیزی تبدیل کند که بعداً بتوانیم به LLM بدهیم.

#### .NET

1. بیایید کدی اضافه کنیم تا پاسخ ابزار MCP را به چیزی تبدیل کنیم که LLM بتواند درک کند

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

در کد قبلی این کارها را انجام دادیم:

- تابعی ایجاد کردیم `ConvertFrom` که نام، توضیحات و طرح‌وارهٔ ورودی را می‌گیرد.
- یک OpenAI `ChatTool` از طرح‌وارهٔ JSON ابزار MCP ایجاد کردیم.

2. ببینیم چطور می‌توانیم برخی کدهای موجود را به‌روزرسانی کنیم تا از تابع بالا بهره ببریم:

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

در کد قبلی این کارها را انجام دادیم:

- تابع را به‌روزرسانی کنید تا پاسخ ابزار MCP را به ابزار LLM تبدیل کند. کد اضافه‌شده را مرور کنیم:

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

کل `Tool.JsonSchema` را به `ConvertFrom`ارسال کنید، از جمله `type`, `properties`و `required`. فقط ارسال `properties` محدودیت‌های اعتبارسنجی را از بین می‌برد. نمونهٔ مدل محلی، کامل بودن این طرح‌واره را بررسی می‌کند.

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

در کد قبلی این کارها را انجام دادیم:

- یک `Bot` رابط ساده برای تعامل با زبان طبیعی تعریف کردیم
- از `AiServices` LangChain4j استفاده کردیم تا LLM را به‌طور خودکار به ارائه‌دهندهٔ ابزار MCP متصل کند
- چارچوب به‌طور خودکار تبدیل طرح‌وارهٔ ابزار و فراخوانی تابع را در پشت‌صحنه مدیریت می‌کند
- این رویکرد نیاز به تبدیل دستی ابزار را از بین می‌برد؛ LangChain4j تمام پیچیدگی تبدیل ابزارهای MCP به قالب سازگار با LLM را مدیریت می‌کند

#### Rust

برای تبدیل پاسخ ابزار MCP به قالبی که LLM بتواند درک کند، یک تابع کمکی اضافه می‌کنیم که فهرست ابزارها را قالب‌بندی می‌کند. کد زیر را به فایل `main.rs` خود، زیر تابع `main` اضافه کنید. این تابع هنگام ارسال درخواست به LLM فراخوانی می‌شود:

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

عالی است، حالا برای مدیریت درخواست‌های کاربر آماده‌ایم؛ پس در ادامه به سراغ آن می‌رویم.

### -۴- مدیریت درخواست اعلان کاربر

در این بخش از کد، درخواست‌های کاربر را مدیریت می‌کنیم.

#### TypeScript

راهکار [TypeScript](./solution/typescript/README.md) اعتبارسنجی می‌کند و برای
آرگومان‌های ارائه‌شده از سوی مدل تأیید می‌گیرد. قطعهٔ آموزشی زیر
ابزارها را خودکار فراخوانی می‌کند؛ از آن برای ابزارهایی که عوارض جانبی دارند استفاده نکنید. برای یک نمونهٔ مدل محلی،
`npm test` را اجرا کنید؛ فراخوانی‌های زندهٔ Azure OpenAI به
اطلاعات دسترسی نیاز دارند و این آزمون آن‌ها را پوشش نمی‌دهد.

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

1. بیایید واردسازی‌های لازم برای فراخوانی LLM را اضافه کنیم

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. حالا تابعی را اضافه می‌کنیم که LLM را فراخوانی می‌کند. این قطعهٔ آموزشی
    فراخوانی‌ها را به‌طور خودکار اجرا می‌کند؛ راهکار
    [Python](./solution/python/README.md) به‌جای آن نیازمند تأیید است.
    این مثال از مدل
    فعالِ `gpt-5.1` استفاده می‌کند. هنگام انتخاب مدل برای برنامهٔ خود،
    [برنامهٔ زمان‌بندی بازنشستگی مدل‌های Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    را بررسی کنید.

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

    در کد قبلی این کارها را انجام دادیم:

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. گام آخر، بیایید کد اصلی‌مان را به‌روزرسانی کنیم:

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    خب، این هم آخرین گام؛ در کد بالا داریم:

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

قطعه‌کد آموزشی زیر ابزارهای پیشنهادی را بدون تأیید اجرا می‌کند.
از [راهکار .NET](./solution/dotnet/README.md) برای بررسی و تأیید
نام ابزار و آرگومان‌ها پیش از اجرا استفاده کنید.

1. بیایید کمی کد برای ارسال درخواست به مدل زبانی بنویسیم:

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

    در کد قبلی:

    - Fetched tools from the MCP server, `var tools = await GetMcpTools()`.
    - Defined a user prompt `userMessage`.
    - Constructor an options object specifying model and tools.
    - Made a request towards the LLM.

2. یک گام آخر؛ بیایید ببینیم آیا مدل زبانی فکر می‌کند باید تابعی را فراخوانی کنیم:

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

    در کد قبلی:

    - Looped through a list of function calls.
    - For each tool call, parse out name and arguments and call the tool on the MCP server using the MCP client. Finally we print the results.

کد کامل به این صورت است:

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

در کد قبلی:

- برای تعامل با ابزارهای سرور MCP از اعلان‌های ساده به زبان طبیعی استفاده کردیم
- چارچوب LangChain4j به‌طور خودکار این موارد را مدیریت می‌کند:
  - تبدیل اعلان‌های کاربر به فراخوانی ابزارها، در صورت نیاز
  - فراخوانی ابزارهای MCP مناسب بر اساس تصمیم مدل زبانی
  - مدیریت جریان مکالمه میان مدل زبانی و سرور MCP
- متدِ `bot.chat()` پاسخ‌هایی به زبان طبیعی برمی‌گرداند که ممکن است شامل نتایج اجرای ابزارهای MCP باشند
- این رویکرد تجربه‌ای یکپارچه برای کاربران فراهم می‌کند؛ آن‌ها نیازی ندارند از پیاده‌سازی زیربنایی MCP باخبر باشند

برای مشاهدهٔ کلاینت کامل، از جمله رابطِ `Bot` ، به راهنمای
[راهکار Java](./solution/java/README.md).

#### Rust

بخش عمدهٔ کار در اینجا انجام می‌شود. مدل زبانی را با اعلان اولیهٔ کاربر فراخوانی می‌کنیم، سپس پاسخ را پردازش می‌کنیم تا ببینیم آیا لازم است ابزاری فراخوانی شود یا نه. اگر لازم باشد، آن ابزارها را فراخوانی می‌کنیم و مکالمه را با مدل زبانی ادامه می‌دهیم تا دیگر نیازی به فراخوانی ابزار نباشد و به پاسخ نهایی برسیم.

قطعه‌کد آموزشی زیر ابزارهای پیشنهادی را بدون تأیید اجرا می‌کند.
از [راهکار Rust](./solution/rust/README.md) برای بررسی و تأیید
نام ابزار و آرگومان‌ها پیش از اجرا استفاده کنید.

چندین بار مدل زبانی را فراخوانی خواهیم کرد؛ پس بیایید تابعی تعریف کنیم که فراخوانی مدل زبانی را انجام دهد. تابع زیر را به `main.rs` فایل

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

این تابع کلاینت مدل زبانی، فهرستی از پیام‌ها (از جمله اعلان کاربر)و ابزارهای سرور MCP را می‌گیرد، درخواستی به مدل زبانی می‌فرستد و پاسخ را برمی‌گرداند.

پاسخ مدل زبانی شامل آرایه‌ای از `choices`خواهد بود. باید نتیجه را پردازش کنیم تا ببینیم آیا موردی از نوع `tool_calls` وجود دارد یا نه. این به ما نشان می‌دهد که مدل زبانی درخواست کرده است ابزار مشخصی با آرگومان‌هایی فراخوانی شود. کد زیر را به انتهای `main.rs` فایل خود اضافه کنید تا تابعی برای رسیدگی به پاسخ مدل زبانی تعریف شود:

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

اگر `tool_calls` وجود داشته باشند، اطلاعات فراخوانی ابزار را استخراج می‌کند، درخواست ابزار را به سرور MCP می‌فرستد و نتایج را به پیام‌های مکالمه اضافه می‌کند. سپس مکالمه را با مدل زبانی ادامه می‌دهد و پیام‌ها با پاسخ دستیار و نتایج فراخوانی ابزار به‌روزرسانی می‌شوند.

برای استخراج اطلاعات فراخوانی ابزار که مدل زبانی برای فراخوانی‌های MCP برمی‌گرداند، تابع کمکی دیگری اضافه می‌کنیم تا همهٔ موارد لازم برای انجام فراخوانی را استخراج کند. کد زیر را به انتهای `main.rs` فایل خود اضافه کنید:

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

حالا که همهٔ بخش‌ها آماده‌اند، می‌توانیم اعلان اولیهٔ کاربر را پردازش کنیم و مدل زبانی را فراخوانی کنیم. تابع `main` خود را با کد زیر به‌روزرسانی کنید:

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

این کد با درخواست محاسبهٔ مجموع دو عدد، مدلی زبانی را با اعلان اولیهٔ کاربر فراخوانی می‌کند و پاسخ را پردازش می‌کند تا فراخوانی‌های ابزار را به‌صورت پویا مدیریت کند.

عالی است، موفق شدید!

## تمرین

کد تمرین را بردارید و سرور را با چند ابزار دیگر گسترش دهید. سپس، مانند تمرین، کلاینتی با یک مدل زبانی بسازید و آن را با اعلان‌های گوناگون آزمایش کنید تا مطمئن شوید همهٔ ابزارهای سرور به‌صورت پویا فراخوانی می‌شوند. با این روش ساخت کلاینت، کاربران نهایی تجربهٔ کاربری بسیار خوبی خواهند داشت؛ چون می‌توانند به‌جای دستورهای دقیق کلاینت از اعلان‌ها استفاده کنند و نیازی نیست بدانند که سرور MCP در حال فراخوانی است.

## راهکار

[راهکار](./solution/README.md)

## نکات کلیدی

- افزودن یک مدل زبانی به کلاینت، راه بهتری برای تعامل کاربران با سرورهای MCP فراهم می‌کند.
- باید پاسخ سرور MCP را به شکلی تبدیل کنید که مدل زبانی بتواند آن را درک کند.

## دانسته‌های خود را بسنجید

آیا مدل ابزار MCP را مستقیماً اجرا می‌کند؟ خیر. کلاینت انتخاب ابزارِ
مدل را دریافت می‌کند و سرور را فراخوانی می‌کند. برخی کلاینت‌ها نتیجه را به
مدل برمی‌گردانند؛ نمونه‌های TypeScript و .NET به‌جای آن نتیجه را چاپ می‌کنند.

## نمونه‌ها

- [ماشین‌حساب Java](../samples/java/calculator/README.md)
- [ماشین‌حساب .NET](../../../../03-GettingStarted/samples/csharp)
- [ماشین‌حساب JavaScript](../samples/javascript/README.md)
- [ماشین‌حساب TypeScript](../samples/typescript/README.md)
- [ماشین‌حساب Python](../../../../03-GettingStarted/samples/python)
- [ماشین‌حساب Rust](../../../../03-GettingStarted/samples/rust)

## منابع بیشتر

## گام بعدی چیست؟

- بعدی: [استفاده از یک سرور با Visual Studio Code](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->