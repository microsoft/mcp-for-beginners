# LLM-সহ একটি ক্লায়েন্ট তৈরি করা

এই পাঠটি লক্ষ্য করে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**স্তর:** নবীন। **পরিকল্পিত সময়:** ৪৫–৯০ মিনিট, সেটআপ বাদে
এবং পরিষেবা প্রভিশনিং। **পূর্বশর্ত:** [একটি ক্লায়েন্ট তৈরি করুন](../02-client/README.md).
কিছু উদাহরণের জন্য বাহ্যিক মডেল পরিষেবা এবং পরিচয়পত্র প্রয়োজন।

**পাঠক্রম:** [পূর্ববর্তী: একটি ক্লায়েন্ট তৈরি করুন](../02-client/README.md) |
[পরবর্তী: VS Code](../04-vscode/README.md).

> [!NOTE]
> Java ক্লায়েন্টটি Streamable HTTP-এর মাধ্যমে সংযোগ স্থাপন করে
> `http://127.0.0.1:8080/mcp`। Java ক্যালকুলেটর সার্ভার MCP নিয়ে আলোচনা করে
> `2026-07-28` আধুনিক আবিষ্কার পদ্ধতিতে, কোনো লেগ্যাসি ফলব্যাক ছাড়াই।

এ পর্যন্ত, আপনি একটি সার্ভার এবং সেটিকে সরাসরি কল করে এমন একটি ক্লায়েন্ট তৈরি করেছেন। এই
পাঠে, আপনি ক্লায়েন্টে একটি বৃহৎ ভাষার মডেল (LLM) যোগ করবেন। মডেলটি পারে
স্বাভাবিক ভাষায় করা অনুরোধ বুঝতে এবং একটি MCP টুলের পরামর্শ দিতে; এরপর ক্লায়েন্ট
সেই টুল কলটি সার্ভারে পাঠায়। পার্শ্বপ্রতিক্রিয়া আছে এমন অপারেশনের অনুমতি দেওয়ার আগে
টুল কলগুলো পর্যালোচনা করুন। Python, TypeScript, .NET, Java এবং Rust
সমাধানগুলোতে অনুমতি চাওয়া হয়। অনুশীলনের জন্য শুধু বিশ্বস্ত, ধ্বংসাত্মক নয় এমন টুল ব্যবহার করুন।
নিচের শিক্ষামূলক কোডাংশগুলোতে সব ক্ষেত্রেই এই অনুমতি যাচাই নেই; অনিরাপদ কোডাংশ কপি না করে
লিংক করা সম্পূর্ণ সমাধানগুলো ব্যবহার করুন।
প্রম্পট, টুলের সংজ্ঞা এবং কিছু উদাহরণে টুলের ফলাফলও মডেল প্রদানকারীর কাছে পাঠানো হয়।
সংবেদনশীল তথ্য ব্যবহার করবেন না এবং প্রদানকারীর শর্তাবলি ও খরচ যাচাই করুন।

## সংক্ষিপ্ত বিবরণ

ক্লায়েন্ট কীভাবে মডেলকে সার্ভারের টুলগুলো দেয় এবং প্রস্তাবিত
টুল কল সামলায়, তা শিখুন।

## শিক্ষণীয় লক্ষ্য

এই পাঠের শেষে, আপনি পারবেন:

- LLM-সহ একটি ক্লায়েন্ট তৈরি করতে।
- LLM ব্যবহার করে নির্বিঘ্নে MCP সার্ভারের সঙ্গে যোগাযোগ করতে।
- ক্লায়েন্টের দিকে ব্যবহারকারীর অভিজ্ঞতা উন্নত করতে।

## পদ্ধতি

ক্লায়েন্ট সার্ভারের সঙ্গে এভাবে যোগাযোগ করবে:

1. সার্ভারের সঙ্গে সংযোগ স্থাপন করে তার টুলগুলো এবং ইনপুট স্কিমা তালিকাভুক্ত করুন।
1. মডেলে ব্যবহারকারীর অনুরোধ এবং টুলের সংজ্ঞাগুলো পাঠান।
1. মডেল কোনো টুল কলের পরামর্শ দিলে, সেই কলটি সার্ভারে পাঠান।
1. সার্ভার থেকে ফেরত আসা ফলাফল পরীক্ষা করুন।

## অনুশীলন: LLM-সহ একটি ক্লায়েন্ট তৈরি করা

এই অনুশীলনে, আমরা আমাদের ক্লায়েন্টে একটি LLM যোগ করতে শিখব।
একটি ভাষা বেছে নিন এবং নির্ভরতা, কমান্ড, প্রত্যাশিত আচরণ ও সমস্যা সমাধানের নির্দেশনার জন্য
সেই ভাষার লিংক করা সমাধান নির্দেশিকা অনুসরণ করুন। কোডের নমুনাগুলো প্রতিটি ধাপ দেখায়,
তবে সবগুলো স্বয়ংসম্পূর্ণ প্রোগ্রাম নয়।

### আপনার মডেল প্রদানকারী কনফিগার করুন

TypeScript, .NET এবং Rust-এর উদাহরণগুলো Microsoft Foundry ব্যবহার করে।
[Python-এর উদাহরণ](./solution/python/README.md) OpenAI-সামঞ্জস্যপূর্ণ
প্রদানকারী ব্যবহার করে, আর নিচের Java উদাহরণটি MiniMax ব্যবহার করে। আপনার নির্বাচিত ভাষার জন্য শুধু
প্রয়োজনীয় প্রদানকারীটি কনফিগার করুন।

TypeScript, .NET বা Rust-এর জন্য একটি Microsoft Foundry রিসোর্স তৈরি করুন,
একটি সক্রিয় মডেল ডেপ্লয় করুন, যেমন `gpt-5.1`, এবং এই পরিবেশ ভেরিয়েবলগুলো সেট করুন:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

API কলগুলোতে ডেপ্লয়মেন্টের নাম ব্যবহার করুন। এটি অন্তর্নিহিত মডেলের নামের থেকে আলাদা হতে পারে।
কোনো মডেল বেছে নেওয়ার আগে
[Microsoft Foundry মডেল অবসায়ন সূচি](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
পর্যালোচনা করুন।

GitHub Models ৩০ জুলাই, ২০২৬-এ অবসায়িত হয়েছে।

### -১- সার্ভারের সঙ্গে সংযোগ স্থাপন

প্রথমে আমাদের ক্লায়েন্ট তৈরি করা যাক:

#### TypeScript

ব্যবহার করুন [চালানোর উপযোগী TypeScript সমাধানটি](solution/typescript/README.md) Node.js 26.14.0-সহ। এটি ব্যবহার করে `@modelcontextprotocol/client@2.4.0` এবং আধুনিক আবিষ্কার পদ্ধতি নির্দিষ্ট করে:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

ব্যবহার করুন [Python সমাধান নির্দেশিকা](./solution/python/README.md) ইনস্টল করতে
নির্ভরতা, প্রদানকারী কনফিগার এবং সম্পূর্ণ ক্লায়েন্ট চালাতে।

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

আগের কোডে আমরা:

- MCP-এর জন্য প্রয়োজনীয় লাইব্রেরিগুলো ইমপোর্ট করেছি
- একটি ক্লায়েন্ট তৈরি করেছি

#### .NET

ব্যবহার করুন [.NET সমাধান নির্দেশিকা](./solution/dotnet/README.md) তৈরি করতে
উদাহরণটি চালানোর আগে সার্ভার এবং ক্লায়েন্ট।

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

এখানে বর্ণিত পদ্ধতি অনুযায়ী ক্যালকুলেটর সার্ভার চালু করুন
[Java সমাধান নির্দেশিকা](./solution/java/README.md).

প্রথমে, আপনার `pom.xml` ফাইলে LangChain4j নির্ভরতাগুলো যোগ করতে হবে। MCP ইন্টিগ্রেশন এবং OpenAI-সামঞ্জস্যপূর্ণ MiniMax API চালু করতে এই নির্ভরতাগুলো যোগ করুন:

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

আপনার MiniMax API key সেট করুন; চাইলে endpoint এবং model-ও সেট করতে পারেন।
ডিফল্ট মডেল হলো `MiniMax-M3.1-Flash`; অন্য `MiniMax-M3` বর্তমান মডেলের জন্য ব্যবহার করুন
। স্পষ্টভাবে নির্দিষ্ট করা লেগ্যাসি বা কাস্টম `MINIMAX_MODEL_ID` মানগুলো
অপরিবর্তিতভাবে পাঠানো হয়; প্রাপ্যতা আপনার endpoint-এর ওপর নির্ভর করে। যদি `OPENAI_BASE_URL`
সেট করা না থাকে, `MINIMAX_REGION` সমর্থন করে `global_en` এবং `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

পরিবর্তে অঞ্চল অনুযায়ী endpoint বেছে নিতে, এটি বাদ দিন `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

এরপর আপনার Java ক্লায়েন্ট ক্লাস তৈরি করুন:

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

আগের কোডে আমরা:

- **LangChain4j নির্ভরতা যোগ করেছি**: MCP ইন্টিগ্রেশন এবং OpenAI-সামঞ্জস্যপূর্ণ MiniMax API-এর জন্য প্রয়োজনীয়
- **LangChain4j লাইব্রেরিগুলো ইমপোর্ট করেছি**: MCP ইন্টিগ্রেশন এবং OpenAI চ্যাট মডেলের কার্যকারিতার জন্য
- **একটি তৈরি করেছি `ChatModel`**: আপনার MiniMax API key, endpoint এবং সমর্থিত model ID ব্যবহার করে MiniMax চালানোর জন্য কনফিগার করেছি
- **HTTP পরিবহন ব্যবস্থা সেট আপ করেছি**: এখানে MCP সার্ভারের সঙ্গে সংযোগ স্থাপন করতে `http://127.0.0.1:8080/mcp` Streamable HTTP ব্যবহার করে।
- **একটি MCP ক্লায়েন্ট তৈরি করেছি**: যেটি সার্ভারের সঙ্গে যোগাযোগ সামলাবে
- **LangChain4j-এর অন্তর্নির্মিত MCP সমর্থন ব্যবহার করেছি**: যা LLM এবং MCP সার্ভারের মধ্যে ইন্টিগ্রেশন সহজ করে

#### Rust

সংরক্ষণাগারে থাকা [Rust সমাধানটি](./solution/rust/README.md) চালু করে
[প্রথম-সার্ভার Rust নমুনাটি](../01-first-server/solution/rust/README.md) একটি
চাইল্ড প্রসেস হিসেবে। প্রকল্পে ইতিমধ্যেই এই নির্ভরতাগুলো রয়েছে:

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> OpenAI-এর জন্য কোনো আনুষ্ঠানিক Rust লাইব্রেরি নেই, তবে `async-openai` ক্রেটটি একটি [কমিউনিটি-পরিচালিত লাইব্রেরি](https://docs.rs/async-openai/latest/async_openai/) যা সাধারণত ব্যবহৃত হয়।

খুলুন `src/main.rs` ফাইলটি এবং এর বিষয়বস্তু নিচের কোড দিয়ে প্রতিস্থাপন করুন:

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

এই কোডটি একটি Rust অ্যাপ্লিকেশন সেট আপ করে, যা একটি MCP সার্ভার এবং
LLM-এর সঙ্গে আদান-প্রদানের জন্য Microsoft Foundry মডেল ডেপ্লয়মেন্টে সংযোগ স্থাপন করে।

> [!IMPORTANT]
> সেট করুন `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`, এবং
> `AZURE_OPENAI_DEPLOYMENT` অ্যাপ্লিকেশনটি চালানোর আগে।

দারুণ, এবার পরের ধাপে সার্ভারের সক্ষমতাগুলো তালিকাভুক্ত করা যাক।

### -২- সার্ভারের সক্ষমতা তালিকাভুক্ত করা

এখন আমরা সার্ভারের সঙ্গে সংযোগ স্থাপন করে এর সক্ষমতাগুলো জানতে চাইব:

#### TypeScript

সম্পূর্ণ টুল স্কিমাগুলো সংগ্রহ করুন। মডেলে শুধু তাদের `properties` পাঠাবেন না:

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

আমরা যা যোগ করেছি:

- রিসোর্স ও টুল তালিকাভুক্ত করে সেগুলো প্রিন্ট করেছি। টুলের ক্ষেত্রে আমরা আরও তালিকাভুক্ত করি `input_schema` (MCP প্রোটোকলে টুলটির `inputSchema` যা আমরা পরে ব্যবহার করব।) এটি আমরা পরে ব্যবহার করব।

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

আগের কোডে আমরা:

- MCP সার্ভারে থাকা টুলগুলো তালিকাভুক্ত করেছি
- প্রতিটি টুলের নাম, বিবরণ এবং স্কিমা তালিকাভুক্ত করেছি। পরের ধাপে টুল কল করতে স্কিমাটি ব্যবহার করব।

#### Java

এই শিক্ষামূলক কোডাংশে অনুমতি চাওয়া হয় না।
[Java সমাধানটি](./solution/java/README.md) প্রদানকারীকে মোড়ক দিয়ে
মডেল-প্রস্তাবিত টুল চালানোর আগে অনুমতি আবশ্যক করে।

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

আগের কোডে আমরা:

- একটি তৈরি করেছি `McpToolProvider` যা MCP সার্ভার থেকে স্বয়ংক্রিয়ভাবে সব টুল আবিষ্কার ও নিবন্ধন করে
- টুল প্রদানকারী অভ্যন্তরীণভাবে MCP টুল স্কিমা এবং LangChain4j-এর টুল ফরম্যাটের মধ্যে রূপান্তর সামলায়
- এই পদ্ধতিতে হাতে টুল তালিকাভুক্তি ও রূপান্তর করার প্রয়োজন থাকে না

#### Rust

MCP সার্ভার থেকে টুল সংগ্রহ করা হয় `list_tools` মেথড ব্যবহার করে। আপনার `main` ফাংশনে, MCP ক্লায়েন্ট সেট আপ করার পরে, নিচের কোড যোগ করুন:

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -৩- সার্ভারের সক্ষমতাকে LLM টুলে রূপান্তর করা

সার্ভারের সক্ষমতাগুলো তালিকাভুক্ত করার পরের ধাপ হলো, সেগুলোকে LLM-এর বোধগম্য ফরম্যাটে রূপান্তর করা। এটি করার পর, আমরা এই সক্ষমতাগুলোকে আমাদের LLM-কে টুল হিসেবে দিতে পারব।

#### TypeScript

সম্পূর্ণ MCP `inputSchema` মডেল ফাংশনের `parameters`হিসেবে পাঠান। অক্ষুণ্ণ রাখুন `type`, `properties`, `required`এবং যেকোনো নেস্টেড সীমাবদ্ধতা:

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

1. প্রথমে, নিচের কনভার্টার ফাংশনটি তৈরি করা যাক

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

    উপরের ফাংশনে `convert_to_llm_tools` আমরা একটি MCP টুলের প্রতিক্রিয়া নিয়ে সেটিকে LLM-এর বোধগম্য ফরম্যাটে রূপান্তর করি।

2. এরপর, এই ফাংশনটি ব্যবহার করার জন্য আমাদের ক্লায়েন্ট কোড এভাবে হালনাগাদ করা যাক:

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    এখানে, আমরা কল যোগ করছি `convert_to_llm_tool` MCP টুলের প্রতিক্রিয়াকে এমন কিছুতে রূপান্তর করতে, যা পরে LLM-কে দেওয়া যাবে।

#### .NET

1. MCP টুলের প্রতিক্রিয়াকে LLM-এর বোধগম্য ফরম্যাটে রূপান্তর করতে কোড যোগ করা যাক

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

আগের কোডে আমরা:

- একটি ফাংশন তৈরি করেছি `ConvertFrom` যা নাম, বিবরণ এবং ইনপুট স্কিমা গ্রহণ করে।
- একটি OpenAI তৈরি করেছি `ChatTool` MCP টুলের JSON স্কিমা থেকে।

2. উপরের ফাংশনটি কাজে লাগাতে বিদ্যমান কোড কীভাবে হালনাগাদ করা যায়, দেখা যাক:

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

আগের কোডে আমরা:

- MCP টুলের প্রতিক্রিয়াকে LLM টুলে রূপান্তর করতে ফাংশনটি হালনাগাদ করেছি। যোগ করা কোডটি দেখে নেওয়া যাক:

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

সম্পূর্ণটি পাঠান `Tool.JsonSchema` তে `ConvertFrom`, যার মধ্যে রয়েছে `type`, `properties`এবং `required`। শুধু `properties` পাঠালে যাচাইকরণের সীমাবদ্ধতাগুলো হারিয়ে যায়। স্থানীয় মডেল ফিক্সচারটি সম্পূর্ণ স্কিমা যাচাই করে।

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

আগের কোডে আমরা:

- একটি সরল `Bot` স্বাভাবিক ভাষায় যোগাযোগের জন্য ইন্টারফেস নির্ধারণ করেছি
- LangChain4j-এর `AiServices` ব্যবহার করে LLM-কে MCP টুল প্রদানকারীর সঙ্গে স্বয়ংক্রিয়ভাবে যুক্ত করেছি
- ফ্রেমওয়ার্কটি পর্দার আড়ালে স্বয়ংক্রিয়ভাবে টুল স্কিমা রূপান্তর এবং ফাংশন কলিং সামলায়
- এই পদ্ধতিতে হাতে টুল রূপান্তর করার প্রয়োজন হয় না—MCP টুলগুলোকে LLM-সামঞ্জস্যপূর্ণ ফরম্যাটে রূপান্তরের সব জটিলতা LangChain4j সামলায়

#### Rust

MCP টুলের প্রতিক্রিয়াকে LLM-এর বোধগম্য ফরম্যাটে রূপান্তর করতে, টুলের তালিকাকে ফরম্যাট করে এমন একটি সহায়ক ফাংশন যোগ করব। আপনার `main.rs` ফাইলে `main` ফাংশনের নিচে নিম্নলিখিত কোড যোগ করুন। LLM-এ অনুরোধ পাঠানোর সময় এটি কল করা হবে:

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

দারুণ, ব্যবহারকারীর অনুরোধ সামলানোর ব্যবস্থা এখনো করা হয়নি, তাই পরের ধাপে সেটিই করা যাক।

### -৪- ব্যবহারকারীর প্রম্পট অনুরোধ সামলানো

কোডের এই অংশে আমরা ব্যবহারকারীর অনুরোধ সামলাব।

#### TypeScript

এই [TypeScript সমাধানটি](./solution/typescript/README.md) যাচাই করে এবং অনুমতি চায়
মডেল-প্রদত্ত আর্গুমেন্টের জন্য। নিচের শিক্ষামূলক কোডাংশটি
স্বয়ংক্রিয়ভাবে টুল কল করে; পার্শ্বপ্রতিক্রিয়াযুক্ত টুলের সঙ্গে এটি ব্যবহার করবেন না। স্থানীয় মডেল ফিক্সচারের জন্য চালান
`npm test` ; সরাসরি Azure OpenAI কলের জন্য
পরিচয়পত্র প্রয়োজন এবং সেই পরীক্ষা এর আওতায় পড়ে না।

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

1. LLM কল করার জন্য প্রয়োজনীয় কিছু ইমপোর্ট যোগ করা যাক

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. এরপর, LLM কল করবে এমন ফাংশনটি যোগ করা যাক। এই শিক্ষামূলক কোডাংশটি
    স্বয়ংক্রিয়ভাবে কলগুলো চালায়;
    [Python সমাধানটি](./solution/python/README.md) এর পরিবর্তে অনুমতি চায়।
    এই উদাহরণে
    সক্রিয় `gpt-5.1` মডেলটি ব্যবহার করা হয়েছে। যাচাই করুন
    [Microsoft Foundry মডেল অবসায়ন সূচি](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    আপনার অ্যাপ্লিকেশনের জন্য মডেল বেছে নেওয়ার সময়।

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

    আগের কোডে আমরা:

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. শেষ ধাপ, চলুন আমাদের মূল কোডটি আপডেট করি:

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    এখানে, এটাই ছিল শেষ ধাপ। উপরের কোডে আমরা:

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

নিম্নলিখিত শিক্ষামূলক অংশগুলো অনুমোদন ছাড়াই প্রস্তাবিত টুলগুলো চালায়।
পর্যালোচনা ও অনুমোদনের জন্য [.NET সমাধান](./solution/dotnet/README.md) ব্যবহার করুন
চালানোর আগে টুলের নাম ও আর্গুমেন্টগুলো।

1. LLM-কে প্রম্পট পাঠানোর কিছু কোড দেখানো যাক:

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

    আগের কোডে আমরা:

    - Fetched tools from the MCP server, `var tools = await GetMcpTools()`.
    - Defined a user prompt `userMessage`.
    - Constructor an options object specifying model and tools.
    - Made a request towards the LLM.

2. শেষ একটি ধাপ, চলুন দেখি LLM মনে করে কি না আমাদের কোনো ফাংশন কল করা উচিত:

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

    আগের কোডে আমরা:

    - Looped through a list of function calls.
    - For each tool call, parse out name and arguments and call the tool on the MCP server using the MCP client. Finally we print the results.

সম্পূর্ণ কোডটি এখানে:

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

আগের কোডে আমরা:

- MCP সার্ভারের টুলগুলোর সঙ্গে যোগাযোগ করতে সরল স্বাভাবিক ভাষার প্রম্পট ব্যবহার করেছি
- LangChain4j ফ্রেমওয়ার্ক স্বয়ংক্রিয়ভাবে পরিচালনা করে:
  - প্রয়োজন হলে ব্যবহারকারীর প্রম্পটকে টুল কলে রূপান্তর করা
  - LLM-এর সিদ্ধান্ত অনুযায়ী উপযুক্ত MCP টুল কল করা
  - LLM ও MCP সার্ভারের মধ্যে কথোপকথনের প্রবাহ পরিচালনা করা
- এই `bot.chat()` মেথডটি প্রাকৃতিক ভাষায় উত্তর ফেরত দেয়, যাতে MCP টুল চালানোর ফলাফল থাকতে পারে
- এই পদ্ধতিতে ব্যবহারকারীরা নির্বিঘ্ন অভিজ্ঞতা পান; অন্তর্নিহিত MCP বাস্তবায়ন সম্পর্কে তাঁদের জানার প্রয়োজন হয় না

সম্পূর্ণ ক্লায়েন্টটি দেখতে, `Bot` ইন্টারফেসসহ, দেখুন
[Java সমাধান নির্দেশিকা](./solution/java/README.md).

#### Rust

এখানেই বেশির ভাগ কাজ হয়। আমরা প্রাথমিক ব্যবহারকারী প্রম্পট দিয়ে LLM-কে কল করব, তারপর কোনো টুল কল করা দরকার কি না দেখতে উত্তরটি প্রক্রিয়া করব। দরকার হলে, সেই টুলগুলো কল করব এবং আর কোনো টুল কলের প্রয়োজন না থাকা ও চূড়ান্ত উত্তর পাওয়া পর্যন্ত LLM-এর সঙ্গে কথোপকথন চালিয়ে যাব।

নিম্নলিখিত শিক্ষামূলক অংশটি অনুমোদন ছাড়াই প্রস্তাবিত টুলগুলো চালায়।
পর্যালোচনা ও অনুমোদনের জন্য [Rust সমাধান](./solution/rust/README.md) ব্যবহার করুন
চালানোর আগে টুলের নাম ও আর্গুমেন্টগুলো।

আমরা LLM-কে একাধিকবার কল করব, তাই LLM কল পরিচালনার জন্য একটি ফাংশন সংজ্ঞায়িত করা যাক। আপনার `main.rs` ফাইলে নিচের ফাংশনটি যোগ করুন:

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

এই ফাংশনটি LLM ক্লায়েন্ট এবং বার্তাগুলোর একটি তালিকা গ্রহণ করে (যার মধ্যে ব্যবহারকারীর প্রম্পটও রয়েছে), MCP সার্ভারের টুলগুলোও গ্রহণ করে এবং LLM-কে একটি অনুরোধ পাঠিয়ে উত্তরটি ফেরত দেয়।

LLM-এর উত্তরে থাকবে একটি অ্যারে `choices`। ফলাফলটি প্রক্রিয়া করে দেখতে হবে, কোনো `tool_calls` উপস্থিত আছে কি না। এর মাধ্যমে বোঝা যায় যে LLM আর্গুমেন্টসহ একটি নির্দিষ্ট টুল কল করার অনুরোধ করছে। আপনার `main.rs` ফাইলের শেষে নিচের কোড যোগ করে LLM-এর উত্তর পরিচালনার জন্য একটি ফাংশন সংজ্ঞায়িত করুন:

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

যদি `tool_calls` উপস্থিত থাকে, তাহলে এটি টুলের তথ্য বের করে, টুলের অনুরোধ নিয়ে MCP সার্ভারকে কল করে এবং ফলাফলগুলো কথোপকথনের বার্তায় যোগ করে। এরপর এটি LLM-এর সঙ্গে কথোপকথন চালিয়ে যায় এবং সহকারীর উত্তর ও টুল কলের ফলাফল দিয়ে বার্তাগুলো আপডেট করে।

MCP কলের জন্য LLM যে টুল কলের তথ্য ফেরত দেয়, তা বের করতে কলটি সম্পন্ন করার জন্য প্রয়োজনীয় সবকিছু সংগ্রহের একটি সহায়ক ফাংশন যোগ করব। আপনার `main.rs` ফাইলের শেষে নিচের কোড যোগ করুন:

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

সবকিছু প্রস্তুত থাকায়, এখন আমরা প্রাথমিক ব্যবহারকারী প্রম্পট পরিচালনা করে LLM-কে কল করতে পারি। আপনার `main` ফাংশনে নিচের কোড যোগ করুন:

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

এটি দুটি সংখ্যার যোগফল জানতে প্রাথমিক ব্যবহারকারী প্রম্পট দিয়ে LLM-কে জিজ্ঞাসা করবে এবং টুল কলগুলো গতিশীলভাবে পরিচালনা করার জন্য উত্তরটি প্রক্রিয়া করবে।

দারুণ, আপনি পেরেছেন!

## অনুশীলনী

অনুশীলনের কোডটি নিয়ে সার্ভারে আরও কিছু টুল যোগ করুন। এরপর অনুশীলনের মতো LLM-সহ একটি ক্লায়েন্ট তৈরি করুন এবং বিভিন্ন প্রম্পট দিয়ে পরীক্ষা করে দেখুন, যাতে সার্ভারের সব টুল গতিশীলভাবে কল হয়। এভাবে ক্লায়েন্ট তৈরি করলে ব্যবহারকারীরা দারুণ অভিজ্ঞতা পাবেন, কারণ তাঁরা নির্দিষ্ট ক্লায়েন্ট কমান্ডের বদলে প্রম্পট ব্যবহার করতে পারবেন এবং পেছনে কোনো MCP সার্ভার কল হচ্ছে কি না তা জানতেও হবে না।

## সমাধান

[সমাধান](./solution/README.md)

## মূল বিষয়গুলো

- আপনার ক্লায়েন্টে LLM যোগ করলে ব্যবহারকারীরা MCP সার্ভারের সঙ্গে আরও ভালোভাবে যোগাযোগ করতে পারবেন।
- MCP সার্ভারের উত্তরকে LLM-এর বোধগম্য রূপে রূপান্তর করতে হবে।

## আপনার বোঝাপড়া যাচাই করুন

মডেল কি সরাসরি MCP টুল চালায়? না। ক্লায়েন্ট গ্রহণ করে
মডেলের টুল নির্বাচনের তথ্য এবং সার্ভারকে কল করে। কিছু ক্লায়েন্ট ফলাফলটি
মডেলকে ফেরত দেয়; TypeScript ও .NET উদাহরণগুলো পরিবর্তে সেটি প্রিন্ট করে।

## নমুনা

- [Java ক্যালকুলেটর](../samples/java/calculator/README.md)
- [.NET ক্যালকুলেটর](../../../../03-GettingStarted/samples/csharp)
- [JavaScript ক্যালকুলেটর](../samples/javascript/README.md)
- [TypeScript ক্যালকুলেটর](../samples/typescript/README.md)
- [Python ক্যালকুলেটর](../../../../03-GettingStarted/samples/python)
- [Rust ক্যালকুলেটর](../../../../03-GettingStarted/samples/rust)

## অতিরিক্ত সংস্থান

## এরপর কী

- পরবর্তী: [Visual Studio Code ব্যবহার করে সার্ভার ব্যবহার করা](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->