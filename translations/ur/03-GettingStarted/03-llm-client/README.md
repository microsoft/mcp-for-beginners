# LLM کے ساتھ کلائنٹ بنانا

یہ سبق ہدف بناتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**سطح:** ابتدائی۔ **تخمینی وقت:** 45–90 منٹ، سیٹ اپ کے وقت کے علاوہ
اور سروس کی فراہمی۔ **پیشگی شرط:** [کلائنٹ بنائیں](../02-client/README.md).
کچھ مثالوں کے لیے بیرونی ماڈل سروس اور اسناد درکار ہیں۔

**مراحل:** [پچھلا: کلائنٹ بنائیں](../02-client/README.md) |
[اگلا: VS Code](../04-vscode/README.md).

> [!NOTE]
> Java کلائنٹ Streamable HTTP کے ذریعے منسلک ہوتے ہیں، جہاں
> `http://127.0.0.1:8080/mcp`۔ Java کیلکولیٹر سرور MCP کے لیے گفت و شنید کرتا ہے
> `2026-07-28` جدید دریافت کے ذریعے، بغیر کسی پرانے متبادل کے۔

اب تک، آپ نے ایک سرور اور ایسا کلائنٹ بنایا ہے جو اسے براہِ راست کال کرتا ہے۔ اس
سبق میں، آپ کلائنٹ میں ایک بڑے زبان کے ماڈل (LLM) کو شامل کریں گے۔ ماڈل یہ کر سکتا ہے
قدرتی زبان میں دی گئی درخواست کو سمجھ کر MCP ٹول تجویز کرنا؛ کلائنٹ
پھر اس ٹول کی کال سرور کو بھیجتا ہے۔ ایسے
آپریشنز کی اجازت دینے سے پہلے ٹول کالز کا جائزہ لیں جن کے اثرات ہو سکتے ہیں۔ Python، TypeScript، .NET، Java اور Rust
کے حل منظوری طلب کرتے ہیں۔ اس مشق کے لیے صرف قابلِ اعتماد، غیر تباہ کن ٹولز استعمال کریں۔
ذیل کے تدریسی ٹکڑوں میں منظوری کی یہ جانچ شامل نہیں ہے؛
بغیر حفاظتی جانچ والے ٹکڑے نقل کرنے کے بجائے لنک کردہ مکمل حل استعمال کریں۔
پرومپٹس، ٹول کی تعریفیں اور، بعض مثالوں میں، ٹول کے نتائج بھی
ماڈل فراہم کنندہ کو بھیجے جاتے ہیں۔ حساس ڈیٹا استعمال نہ کریں، اور اس کی شرائط اور اخراجات دیکھ لیں۔

## جائزہ

جانیں کہ کلائنٹ سرور کے ٹولز ماڈل کو کیسے فراہم کرتا ہے اور تجویز کردہ
ٹول کال کو کیسے سنبھالتا ہے۔

## سیکھنے کے مقاصد

اس سبق کے اختتام تک، آپ یہ کر سکیں گے:

- LLM کے ساتھ کلائنٹ بنانا۔
- LLM کا استعمال کرتے ہوئے MCP سرور کے ساتھ بلاتعطل تعامل کرنا۔
- کلائنٹ کی جانب سے آخری صارف کو بہتر تجربہ فراہم کرنا۔

## طریقۂ کار

کلائنٹ سرور کے ساتھ اس طرح تعامل کرے گا:

1. سرور سے منسلک ہوں اور اس کے ٹولز اور ان کے ان پٹ اسکیما کی فہرست حاصل کریں۔
1. صارف کی درخواست اور ٹول کی تعریفیں ماڈل کو بھیجیں۔
1. اگر ماڈل کسی ٹول کال کی تجویز دے تو وہ کال سرور کو بھیجیں۔
1. سرور کی جانب سے واپس کیے گئے نتیجے کا معائنہ کریں۔

## مشق: LLM کے ساتھ کلائنٹ بنانا

اس مشق میں، ہم اپنے کلائنٹ میں LLM شامل کرنا سیکھیں گے۔
ایک زبان منتخب کریں اور انحصارات،
کمانڈز، متوقع رویے اور خرابیوں کے ازالے کے لیے اس کی منسلک حل گائیڈ پر عمل کریں۔ کوڈ کے ٹکڑے
ہر مرحلے کی وضاحت کرتے ہیں؛ یہ سب الگ سے چلنے والے پروگرام نہیں ہیں۔

### اپنے ماڈل فراہم کنندہ کو ترتیب دیں

TypeScript، .NET اور Rust کی مثالیں Microsoft Foundry استعمال کرتی ہیں۔
[Python کی مثال](./solution/python/README.md) OpenAI سے مطابقت رکھنے والا
فراہم کنندہ استعمال کرتی ہے، جبکہ ذیل کی Java مثال MiniMax استعمال کرتی ہے۔ صرف اپنی منتخب کردہ
زبان کے لیے درکار فراہم کنندہ ترتیب دیں۔

TypeScript، .NET یا Rust کے لیے Microsoft Foundry ریسورس بنائیں،
ایک فعال ماڈل تعینات کریں، مثلاً `gpt-5.1`, اور یہ ماحول کے متغیرات سیٹ کریں:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

API کالز میں تعیناتی کا نام استعمال کریں۔ یہ بنیادی ماڈل کے نام سے مختلف ہو سکتا ہے۔ ماڈل منتخب کرنے سے پہلے
دیکھیں
[Microsoft Foundry ماڈل ریٹائرمنٹ کا شیڈول](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
۔

GitHub Models کو 30 جولائی 2026 کو ریٹائر کر دیا گیا تھا۔

### -1- سرور سے منسلک ہوں

آئیے پہلے اپنا کلائنٹ بناتے ہیں:

#### TypeScript

استعمال کریں [چلنے کے قابل TypeScript حل](solution/typescript/README.md) جو Node.js 26.14.0 کے ساتھ ہے۔ یہ استعمال کرتا ہے `@modelcontextprotocol/client@2.4.0` اور جدید دریافت کو لازمی قرار دیتا ہے:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

استعمال کریں [Python حل گائیڈ](./solution/python/README.md) انسٹال کرنے کے لیے
انحصارات، فراہم کنندہ کی ترتیب اور مکمل کلائنٹ چلانے کے لیے۔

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

پچھلے کوڈ میں ہم نے:

- MCP کے لیے درکار لائبریریاں درآمد کیں
- ایک کلائنٹ بنایا

#### .NET

استعمال کریں [.NET حل گائیڈ](./solution/dotnet/README.md) بنانے کے لیے
مثال چلانے سے پہلے سرور اور کلائنٹ۔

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

کیلکولیٹر سرور کو اسی طرح شروع کریں جس طرح
[Java حل گائیڈ](./solution/java/README.md).

میں بتایا گیا ہے۔ پہلے، آپ کو اپنے `pom.xml` فائل میں LangChain4j کے انحصارات شامل کرنے ہوں گے۔ MCP انضمام اور OpenAI سے مطابقت رکھنے والی MiniMax API فعال کرنے کے لیے یہ انحصارات شامل کریں:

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

اپنی MiniMax API کلید اور، اختیاری طور پر، اینڈ پوائنٹ اور ماڈل سیٹ کریں۔
طے شدہ ماڈل ہے `MiniMax-M3.1-Flash`؛ دوسرے `MiniMax-M3` موجودہ ماڈل کے لیے
واضح طور پر دی گئی پرانی یا حسبِ منشا `MINIMAX_MODEL_ID` قدروں کو
بغیر تبدیلی کے آگے بھیجا جاتا ہے؛ دستیابی آپ کے اینڈ پوائنٹ پر منحصر ہے۔ اگر `OPENAI_BASE_URL`
سیٹ نہ ہو تو `MINIMAX_REGION` ، `global_en` کو سپورٹ کرتا ہے `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

اور اینڈ پوائنٹ کو علاقے کے لحاظ سے منتخب کرنے کے لیے، اسے حذف کریں `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

پھر اپنی Java کلائنٹ کلاس بنائیں:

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

پچھلے کوڈ میں ہم نے:

- **LangChain4j کے انحصارات شامل کیے**: MCP انضمام اور OpenAI سے مطابقت رکھنے والی MiniMax API کے لیے ضروری
- **LangChain4j لائبریریاں درآمد کیں**: MCP انضمام اور OpenAI چیٹ ماڈل کی فعالیت کے لیے
- **ایک `ChatModel`**: بنایا جو آپ کی MiniMax API کلید، اینڈ پوائنٹ اور معاون ماڈل ID کے ساتھ MiniMax استعمال کرنے کے لیے ترتیب دیا گیا ہے
- **HTTP ٹرانسپورٹ ترتیب دی**: Streamable HTTP کے ذریعے MCP سرور سے منسلک ہونے کے لیے `http://127.0.0.1:8080/mcp` ۔
- **ایک MCP کلائنٹ بنایا**: جو سرور کے ساتھ مواصلت سنبھالے گا
- **LangChain4j کی بلٹ اِن MCP معاونت استعمال کی**: جو LLMs اور MCP سرورز کے انضمام کو آسان بناتی ہے

#### Rust

ریپوزٹری میں شامل [Rust حل](./solution/rust/README.md) چلاتا ہے
[پہلے سرور کے Rust نمونے کو](../01-first-server/solution/rust/README.md) بطور
چائلڈ پروسیس۔ اس کے پروجیکٹ میں یہ انحصارات پہلے سے موجود ہیں:

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> OpenAI کے لیے کوئی سرکاری Rust لائبریری نہیں ہے، تاہم `async-openai` کریٹ ایک [کمیونٹی کے زیرِ انتظام لائبریری](https://docs.rs/async-openai/latest/async_openai/) ہے جو عام طور پر استعمال ہوتی ہے۔

کھولیں `src/main.rs` فائل اور اس کے مواد کو درج ذیل کوڈ سے بدلیں:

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

یہ کوڈ ایک Rust ایپلیکیشن ترتیب دیتا ہے جو MCP سرور اور
LLM تعاملات کے لیے Microsoft Foundry ماڈل تعیناتی سے منسلک ہوتی ہے۔

> [!IMPORTANT]
> سیٹ کریں `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`, اور
> `AZURE_OPENAI_DEPLOYMENT` ایپلیکیشن چلانے سے پہلے۔

بہت خوب، اب اگلے مرحلے میں سرور کی صلاحیتوں کی فہرست حاصل کرتے ہیں۔

### -2- سرور کی صلاحیتوں کی فہرست حاصل کریں

اب ہم سرور سے منسلک ہوں گے اور اس کی صلاحیتوں کے بارے میں پوچھیں گے:

#### TypeScript

ٹول کے مکمل اسکیما حاصل کریں۔ ماڈل کو صرف ان کا `properties` نہ بھیجیں:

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

یہ ہے کہ ہم نے کیا شامل کیا:

- وسائل اور ٹولز کی فہرست بنائی اور انہیں پرنٹ کیا۔ ٹولز کے لیے ہم نے `input_schema` (پروٹوکول میں `inputSchema` ٹول کا) بھی درج کیا، جسے ہم بعد میں استعمال کریں گے۔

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

پچھلے کوڈ میں ہم نے:

- MCP سرور پر دستیاب ٹولز کی فہرست بنائی
- ہر ٹول کے لیے نام، وضاحت اور اس کا اسکیما درج کیا۔ ہم جلد ہی ٹولز کال کرنے کے لیے آخری چیز استعمال کریں گے۔

#### Java

یہ تدریسی ٹکڑا منظوری طلب نہیں کرتا۔
[Java حل](./solution/java/README.md) فراہم کنندہ کو اس طرح لپیٹتا ہے کہ
ماڈل کی تجویز کردہ ٹول چلانے سے پہلے منظوری درکار ہو۔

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

پچھلے کوڈ میں ہم نے:

- ایک `McpToolProvider` بنایا جو MCP سرور کے تمام ٹولز خودکار طور پر دریافت اور رجسٹر کرتا ہے
- ٹول فراہم کنندہ اندرونی طور پر MCP ٹول اسکیما اور LangChain4j کے ٹول فارمیٹ کے درمیان تبدیلی سنبھالتا ہے
- یہ طریقہ ٹولز کی دستی فہرست سازی اور تبدیلی کے عمل کو غیر ضروری بناتا ہے

#### Rust

MCP سرور سے ٹولز حاصل کرنے کے لیے `list_tools` طریقہ استعمال کیا جاتا ہے۔ اپنے `main` فنکشن میں، MCP کلائنٹ ترتیب دینے کے بعد، درج ذیل کوڈ شامل کریں:

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -3- سرور کی صلاحیتوں کو LLM ٹولز میں تبدیل کریں

سرور کی صلاحیتوں کی فہرست حاصل کرنے کے بعد اگلا مرحلہ انہیں ایسے فارمیٹ میں تبدیل کرنا ہے جسے LLM سمجھ سکے۔ ایسا کرنے کے بعد ہم یہ صلاحیتیں اپنے LLM کو بطور ٹولز فراہم کر سکتے ہیں۔

#### TypeScript

مکمل MCP `inputSchema` کو ماڈل فنکشن کے `parameters`کے طور پر پاس کریں۔ `type`, `properties`, `required`اور اس میں موجود کسی بھی اندرونی پابندی کو برقرار رکھیں:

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

1. پہلے، آئیے درج ذیل کنورٹر فنکشن بناتے ہیں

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

    مندرجہ بالا فنکشن میں `convert_to_llm_tools` ہم MCP ٹول کا جواب لیتے ہیں اور اسے ایسے فارمیٹ میں تبدیل کرتے ہیں جسے LLM سمجھ سکے۔

2. اگلا، آئیے اپنے کلائنٹ کوڈ میں اس فنکشن سے فائدہ اٹھانے کے لیے یہ تبدیلی کریں:

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    یہاں، ہم ایک کال شامل کر رہے ہیں `convert_to_llm_tool` MCP ٹول کے جواب کو ایسی چیز میں تبدیل کرنے کے لیے جسے ہم بعد میں LLM کو دے سکیں۔

#### .NET

1. آئیے MCP ٹول کے جواب کو ایسی چیز میں تبدیل کرنے کے لیے کوڈ شامل کریں جسے LLM سمجھ سکے

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

پچھلے کوڈ میں ہم نے:

- ایک فنکشن بنایا `ConvertFrom` جو نام، وضاحت اور ان پٹ اسکیما لیتا ہے۔
- ایک OpenAI `ChatTool` بنایا جو MCP ٹول کے JSON اسکیما سے تشکیل پاتا ہے۔

2. آئیے دیکھتے ہیں کہ اوپر والے فنکشن سے فائدہ اٹھانے کے لیے موجودہ کوڈ میں تبدیلی کیسے کی جا سکتی ہے:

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

پچھلے کوڈ میں ہم نے:

- MCP ٹول کے جواب کو LLM ٹول میں تبدیل کرنے کے لیے فنکشن اپ ڈیٹ کیا۔ آئیے شامل کردہ کوڈ کو نمایاں کرتے ہیں:

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

مکمل `Tool.JsonSchema` کو پاس کریں `ConvertFrom`سمیت `type`, `properties`، اور `required`۔ صرف `properties` پاس کرنے سے توثیق کی پابندیاں ضائع ہو جاتی ہیں۔ مقامی ماڈل فکسچر اس مکمل اسکیما کی تصدیق کرتا ہے۔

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

پچھلے کوڈ میں ہم نے:

- ایک سادہ `Bot` انٹرفیس متعین کیا جو قدرتی زبان میں تعاملات کے لیے ہے
- LangChain4j کا `AiServices` استعمال کیا تاکہ LLM کو MCP ٹول فراہم کنندہ کے ساتھ خودکار طور پر منسلک کیا جا سکے
- فریم ورک پسِ پردہ ٹول اسکیما کی تبدیلی اور فنکشن کالنگ خود سنبھالتا ہے
- اس طریقے سے ٹولز کی دستی تبدیلی کی ضرورت نہیں رہتی — LangChain4j، MCP ٹولز کو LLM سے مطابقت رکھنے والے فارمیٹ میں تبدیل کرنے کی تمام پیچیدگی سنبھالتا ہے

#### Rust

MCP ٹول کے جواب کو ایسے فارمیٹ میں تبدیل کرنے کے لیے جسے LLM سمجھ سکے، ہم ایک مددگار فنکشن شامل کریں گے جو ٹولز کی فہرست کو فارمیٹ کرتا ہے۔ درج ذیل کوڈ اپنی `main.rs` فائل میں `main` فنکشن کے نیچے شامل کریں۔ LLM کو درخواستیں بھیجتے وقت اسے کال کیا جائے گا:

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

بہت خوب، اب ہم صارف کی درخواستیں سنبھالنے کے لیے تیار نہیں ہیں، تو آئیے اگلے مرحلے میں اس پر کام کرتے ہیں۔

### -4- صارف کے پرومپٹ کی درخواست سنبھالیں

کوڈ کے اس حصے میں، ہم صارف کی درخواستیں سنبھالیں گے۔

#### TypeScript

یہ [TypeScript حل](./solution/typescript/README.md) توثیق کرتا ہے اور منظوری طلب کرتا ہے
ماڈل کی فراہم کردہ دلیلوں کے لیے۔ درج ذیل تدریسی ٹکڑا
ٹولز خودکار طور پر کال کرتا ہے؛ اثرات مرتب کرنے والے ٹولز کے ساتھ اسے استعمال نہ کریں۔ مقامی ماڈل فکسچر کے لیے
`npm test` چلائیں؛ Azure OpenAI کی براہِ راست کالز کے لیے
اسناد درکار ہیں، اور ان کا اس ٹیسٹ میں احاطہ نہیں کیا گیا۔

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

1. آئیے LLM کو کال کرنے کے لیے درکار کچھ درآمدات شامل کرتے ہیں

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. اگلا، آئیے وہ فنکشن شامل کریں جو LLM کو کال کرے گا۔ یہ تدریسی ٹکڑا
    کالز خودکار طور پر چلاتا ہے؛
    [Python حل](./solution/python/README.md) اس کے بجائے منظوری درکار کرتا ہے۔
    یہ مثال
    فعال `gpt-5.1` ماڈل استعمال کرتی ہے۔ ماڈل منتخب کرتے وقت
    [Microsoft Foundry ماڈل ریٹائرمنٹ کا شیڈول](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    اپنی ایپلیکیشن کے لیے ماڈل منتخب کرتے وقت دیکھیں۔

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

    پچھلے کوڈ میں ہم نے:

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. آخری مرحلہ، آئیے اپنا مرکزی کوڈ اپ ڈیٹ کرتے ہیں:

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    بس، یہ آخری مرحلہ تھا۔ اوپر کے کوڈ میں ہم:

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

درج ذیل تدریسی حصے تجویز کردہ ٹولز کو منظوری کے بغیر چلاتے ہیں۔
استعمال کریں [.NET حل](./solution/dotnet/README.md) جائزہ لینے اور منظوری دینے کے لیے
عمل درآمد سے پہلے ٹول کے نام اور دلائل کا

1. آئیے LLM پرامپٹ کی درخواست کرنے کے لیے کچھ کوڈ دیکھتے ہیں:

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

    پچھلے کوڈ میں ہم نے:

    - Fetched tools from the MCP server, `var tools = await GetMcpTools()`.
    - Defined a user prompt `userMessage`.
    - Constructor an options object specifying model and tools.
    - Made a request towards the LLM.

2. ایک آخری مرحلہ، آئیے دیکھتے ہیں کہ آیا LLM سمجھتا ہے کہ ہمیں کوئی فنکشن کال کرنا چاہیے:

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

    پچھلے کوڈ میں ہم نے:

    - Looped through a list of function calls.
    - For each tool call, parse out name and arguments and call the tool on the MCP server using the MCP client. Finally we print the results.

مکمل کوڈ یہ ہے:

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

پچھلے کوڈ میں ہم نے:

- MCP سرور کے ٹولز کے ساتھ تعامل کے لیے سادہ قدرتی زبان کے پرامپٹس استعمال کیے
- LangChain4j فریم ورک خودکار طور پر یہ کام سنبھالتا ہے:
  - ضرورت پڑنے پر صارف کے پرامپٹس کو ٹول کالز میں تبدیل کرنا
  - LLM کے فیصلے کی بنیاد پر مناسب MCP ٹولز کو کال کرنا
  - LLM اور MCP سرور کے درمیان گفتگو کے بہاؤ کا انتظام کرنا
- یہ `bot.chat()` طریقہ قدرتی زبان میں جوابات واپس کرتا ہے، جن میں MCP ٹولز کے عمل درآمد کے نتائج بھی شامل ہو سکتے ہیں
- یہ طریقۂ کار صارفین کو ایک سہل تجربہ فراہم کرتا ہے، کیونکہ انہیں پس منظر میں موجود MCP کے نفاذ کے بارے میں جاننے کی ضرورت نہیں ہوتی

مکمل کلائنٹ، بشمول `Bot` انٹرفیس، کے لیے یہ دیکھیں:
[Java حل کی رہنما دستاویز](./solution/java/README.md).

#### Rust

زیادہ تر کام یہیں ہوتا ہے۔ ہم ابتدائی صارف پرامپٹ کے ساتھ LLM کو کال کریں گے، پھر جواب پر کارروائی کر کے دیکھیں گے کہ آیا کسی ٹول کو کال کرنے کی ضرورت ہے۔ اگر ضرورت ہوئی تو ہم ان ٹولز کو کال کریں گے اور LLM کے ساتھ گفتگو جاری رکھیں گے، یہاں تک کہ مزید ٹول کالز کی ضرورت نہ رہے اور ہمیں حتمی جواب مل جائے۔

درج ذیل تدریسی حصہ تجویز کردہ ٹولز کو منظوری کے بغیر چلاتا ہے۔
استعمال کریں [Rust حل](./solution/rust/README.md) جائزہ لینے اور منظوری دینے کے لیے
عمل درآمد سے پہلے ٹول کے نام اور دلائل کا

ہم LLM کو متعدد بار کال کریں گے، اس لیے آئیے ایک فنکشن متعین کرتے ہیں جو LLM کی کال کو سنبھالے گا۔ اپنے `main.rs` فائل میں درج ذیل فنکشن شامل کریں:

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

یہ فنکشن LLM کلائنٹ، پیغامات کی ایک فہرست (جس میں صارف کا پرامپٹ بھی شامل ہے)، اور MCP سرور سے ٹولز لیتا ہے، LLM کو درخواست بھیجتا ہے اور جواب واپس کرتا ہے۔

LLM کے جواب میں `choices`. ہمیں نتیجے پر کارروائی کر کے دیکھنا ہوگا کہ آیا کوئی `tool_calls` موجود ہیں۔ اس سے ہمیں پتا چلتا ہے کہ LLM کسی مخصوص ٹول کو دلائل کے ساتھ کال کرنے کی درخواست کر رہا ہے۔ اپنے `main.rs` فائل کے آخر میں درج ذیل کوڈ شامل کریں تاکہ LLM کے جواب کو سنبھالنے کے لیے ایک فنکشن متعین کیا جا سکے:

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

اگر `tool_calls` موجود ہوں، تو یہ ٹول کی معلومات نکالتا ہے، ٹول کی درخواست کے ساتھ MCP سرور کو کال کرتا ہے اور نتائج کو گفتگو کے پیغامات میں شامل کرتا ہے۔ پھر یہ LLM کے ساتھ گفتگو جاری رکھتا ہے اور اسسٹنٹ کے جواب اور ٹول کال کے نتائج کے ساتھ پیغامات اپ ڈیٹ ہو جاتے ہیں۔

MCP کالز کے لیے LLM کے واپس کردہ ٹول کال کی معلومات نکالنے کے لیے، ہم ایک اور مددگار فنکشن شامل کریں گے جو کال کرنے کے لیے درکار تمام معلومات نکالے گا۔ اپنے `main.rs` فائل کے آخر میں درج ذیل کوڈ شامل کریں:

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

تمام اجزا تیار ہونے کے بعد، اب ہم ابتدائی صارف پرامپٹ سنبھال سکتے ہیں اور LLM کو کال کر سکتے ہیں۔ اپنے `main` فنکشن میں درج ذیل کوڈ شامل کریں:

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

یہ دو اعداد کے مجموعے کی درخواست کرنے والے ابتدائی صارف پرامپٹ کے ساتھ LLM سے استفسار کرے گا، اور ٹول کالز کو متحرک طور پر سنبھالنے کے لیے جواب پر کارروائی کرے گا۔

زبردست، آپ نے یہ کر لیا!

## مشق

مشق کا کوڈ لے کر سرور میں مزید ٹولز شامل کریں۔ پھر مشق کی طرح LLM کے ساتھ ایک کلائنٹ بنائیں اور مختلف پرامپٹس کے ذریعے اسے آزما کر دیکھیں کہ آیا سرور کے تمام ٹولز متحرک طور پر کال ہوتے ہیں۔ کلائنٹ بنانے کے اس طریقے سے آخری صارف کو بہترین تجربہ ملتا ہے، کیونکہ وہ کلائنٹ کے مخصوص کمانڈز کے بجائے پرامپٹس استعمال کر سکتا ہے اور اسے یہ بھی معلوم نہیں ہوتا کہ کوئی MCP سرور کال ہو رہا ہے۔

## حل

[حل](./solution/README.md)

## اہم نکات

- اپنے کلائنٹ میں LLM شامل کرنے سے صارفین کو MCP سرورز کے ساتھ تعامل کا بہتر طریقہ ملتا ہے۔
- آپ کو MCP سرور کے جواب کو ایسی صورت میں تبدیل کرنا ہوگا جسے LLM سمجھ سکے۔

## اپنی سمجھ کو جانچیں

کیا ماڈل MCP ٹول کو براہِ راست چلاتا ہے؟ نہیں۔ کلائنٹ
ماڈل کے ٹول کے انتخاب کو وصول کرتا ہے اور سرور کو کال کرتا ہے۔ کچھ کلائنٹس نتیجہ
ماڈل کو واپس کرتے ہیں؛ TypeScript اور .NET کی مثالیں اسے پرنٹ کرتی ہیں۔

## نمونے

- [Java Calculator](../samples/java/calculator/README.md)
- [.NET Calculator](../../../../03-GettingStarted/samples/csharp)
- [JavaScript Calculator](../samples/javascript/README.md)
- [TypeScript Calculator](../samples/typescript/README.md)
- [Python Calculator](../../../../03-GettingStarted/samples/python)
- [Rust Calculator](../../../../03-GettingStarted/samples/rust)

## اضافی وسائل

## آگے کیا ہے؟

- اگلا: [Visual Studio Code کے ذریعے سرور استعمال کرنا](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->