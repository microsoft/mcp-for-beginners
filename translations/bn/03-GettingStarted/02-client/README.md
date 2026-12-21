# একটি ক্লায়েন্ট তৈরি করা

এই পাঠটি লক্ষ্য করে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**স্তর:** শিক্ষানবিশ। **পরিকল্পিত সময়:** সেটআপের সময় বাদে ৪৫–৯০ মিনিট।
**পূর্বশর্ত:** [আপনার প্রথম সার্ভার](../01-first-server/README.md).

**পথপরিক্রমা:** [আগের: প্রথম সার্ভার](../01-first-server/README.md) |
[পরের: LLM-সহ ক্লায়েন্ট](../03-llm-client/README.md).

ক্লায়েন্ট হলো কাস্টম অ্যাপ্লিকেশন বা স্ক্রিপ্ট, যা রিসোর্স, টুল এবং প্রম্পটের অনুরোধ জানাতে সরাসরি MCP সার্ভারের সঙ্গে যোগাযোগ করে। সার্ভারের সঙ্গে যোগাযোগের জন্য গ্রাফিক্যাল ইন্টারফেস দেওয়া ইনস্পেক্টর টুল ব্যবহারের বিপরীতে, নিজের ক্লায়েন্ট লিখলে প্রোগ্রামগত ও স্বয়ংক্রিয়ভাবে যোগাযোগ করা যায়। এর ফলে ডেভেলপাররা নিজেদের কর্মপ্রবাহে MCP-এর সক্ষমতা যুক্ত করতে, কাজ স্বয়ংক্রিয় করতে এবং নির্দিষ্ট প্রয়োজন অনুযায়ী কাস্টম সমাধান তৈরি করতে পারেন।

## সংক্ষিপ্ত বিবরণ

এই পাঠে Model Context Protocol-এর (MCP) পরিমণ্ডলে ক্লায়েন্টের ধারণা পরিচয় করানো হয়েছে। আপনি নিজের ক্লায়েন্ট লিখতে এবং সেটিকে MCP সার্ভারের সঙ্গে সংযুক্ত করতে শিখবেন।

## শেখার লক্ষ্য

এই পাঠ শেষে আপনি পারবেন:

- ক্লায়েন্ট কী করতে পারে তা বুঝতে।
- নিজের ক্লায়েন্ট লিখতে।
- ক্লায়েন্টটি প্রত্যাশামতো কাজ করছে কি না নিশ্চিত করতে সেটিকে MCP সার্ভারের সঙ্গে সংযুক্ত ও পরীক্ষা করতে।

## ক্লায়েন্ট লিখতে কী কী লাগে?

ক্লায়েন্ট লিখতে আপনাকে যা করতে হবে:

- **সঠিক লাইব্রেরি ইমপোর্ট করুন**. আগের মতোই একই লাইব্রেরি ব্যবহার করবেন, শুধু নির্মাণাংশগুলো আলাদা।
- **একটি ক্লায়েন্ট ইনস্ট্যানশিয়েট করুন**. এর জন্য একটি ক্লায়েন্ট ইনস্ট্যান্স তৈরি করে নির্বাচিত ট্রান্সপোর্ট পদ্ধতির সঙ্গে সংযুক্ত করতে হবে।
- **কোন রিসোর্সগুলো তালিকাভুক্ত করবেন তা ঠিক করুন**. আপনার MCP সার্ভারে রিসোর্স, টুল ও প্রম্পট রয়েছে; কোনগুলো তালিকাভুক্ত করবেন তা আপনাকে ঠিক করতে হবে।
- **হোস্ট অ্যাপ্লিকেশনের সঙ্গে ক্লায়েন্টকে একীভূত করুন**. সার্ভারের সক্ষমতাগুলো জানার পর সেগুলোকে আপনার হোস্ট অ্যাপ্লিকেশনের সঙ্গে একীভূত করতে হবে, যাতে কোনো ব্যবহারকারী প্রম্পট বা অন্য কমান্ড দিলে সংশ্লিষ্ট সার্ভার বৈশিষ্ট্যটি চালু হয়।

এখন আমরা মোটামুটি বুঝেছি কী করতে যাচ্ছি; এবার একটি উদাহরণ দেখা যাক।

### প্রথমে কোন অনুরোধটি আসে?

এখানে `2026-07-28` কোনো `initialize` হ্যান্ডশেক নেই এবং প্রথমে কোনো নির্দিষ্ট কল করার বাধ্যবাধকতাও নেই।
প্রতিটি অনুরোধে প্রোটোকল সংস্করণ ও ক্লায়েন্টের সক্ষমতা থাকে `_meta`,
তাই এই দুটিই প্রথম অনুরোধ হিসেবে বৈধ:

| প্রথম অনুরোধ | ক্লায়েন্ট যখন এটি বেছে নেয় | সার্ভার যা ফেরত দেয় |
| --- | --- | --- |
| `server/discover` | অন্য কিছু করার আগে এটি সমর্থিত সংস্করণ ও সার্ভারের সক্ষমতা জানতে চায়। | `supportedVersions`সক্ষমতা এবং সার্ভার-সংক্রান্ত তথ্য। |
| `tools/list` (অথবা অন্য যেকোনো সাধারণ অনুরোধ) | এটি আগে থেকেই জানে যে কোন সংস্করণটি চায়। | সাধারণ ফলাফল, অথবা `-32022` সংস্করণটি ভুল হলে সমর্থিত সংস্করণসহ উত্তর। |

সার্ভারগুলোর অবশ্যই বাস্তবায়ন করতে হবে `server/discover`; ক্লায়েন্ট চাইলে এটি কল করতে পারে। নিচের কয়েকটি
উদাহরণে প্রথমে তথ্য খোঁজা হয়; এটি ওই ক্লায়েন্টগুলোর পছন্দ,
প্রোটোকলের নিয়ম নয়। `first-request-without-discovery` ধাপটি
[3.17-এর ওয়্যার ট্রান্সক্রিপ্টে](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) প্রমাণ করে যে
অন্য ক্রমটিও বাস্তব সার্ভারের সঙ্গে কাজ করে।

স্থানীয় কোড ও প্রসেসের অনুমতি নিয়ে ঐচ্ছিক অনুশীলন করতে চাইলে চেষ্টা করুন
[Python-এর stdio কোড-লুকআপ অনুশীলনটি](./solution/python/code-lookup/README.md).
এতে অস্থায়ী একটি রিপোজিটরি ব্যবহার করা হয় এবং কোনো মডেল বা ক্লাউড অ্যাকাউন্টের প্রয়োজন হয় না।

### একটি উদাহরণ ক্লায়েন্ট

চলুন, এই উদাহরণ ক্লায়েন্টটি দেখে নেওয়া যাক:

### TypeScript

এই সম্পূর্ণ ক্লায়েন্টটি চালু হয় `solution/typescript` এর পরে `npm ci` এবং `npm run build`:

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

রিপোজিটরিতে থাকা ক্লায়েন্টটির `for...in` লুপে রিসোর্সের নাম নয়, ইনডেক্স প্রিন্ট হয়। সার্ভার কোনো নির্দিষ্ট
রিসোর্সের তালিকা না দিলে এতে কোনো রিসোর্স ইনডেক্স প্রিন্ট হয় না; টেমপ্লেটগুলো আলাদাভাবে তালিকাভুক্ত হয়।
টেমপ্লেটগুলো আলাদাভাবে তালিকাভুক্ত হয়।

## অনুশীলন: একটি ক্লায়েন্ট লেখা

আগেই বলেছি, চলুন কোডটি ধীরে ধীরে ব্যাখ্যা করি; চাইলে পাশাপাশি কোড লিখেও দেখতে পারেন।
একটি ভাষা বেছে নিন। নিচের কোডের অংশগুলো একটির ওপর আরেকটি নির্ভরশীল; Python-এর ক্ষেত্রে,
তালিকা ও ইনভোকেশন কোডের অংশগুলো সংযুক্ত `async with`
ব্লকের ভেতরে, এটি শেষ হওয়ার আগে রাখুন। লিঙ্ক করা সমাধানগুলোতে সম্পূর্ণ ফাইল রয়েছে।

### -১- লাইব্রেরি ইমপোর্ট করুন

ক্লায়েন্ট ও ট্রান্সপোর্ট লাইব্রেরি ইমপোর্ট করুন। **stdio**, ব্যবহার করলে ক্লায়েন্ট
একটি স্থানীয় সার্ভার চালু করে এবং তার স্ট্যান্ডার্ড ইনপুট ও আউটপুটের মাধ্যমে বার্তা আদান-প্রদান করে।
আলাদাভাবে হোস্ট করা সার্ভারের জন্য দেখুন
[Streamable HTTP](../06-http-streaming/README.md)। পুরোনো HTTP+SSE
ট্রান্সপোর্টটি অবচিত; নতুন বাস্তবায়নে এটি ব্যবহার করবেন না।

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

Java-তে, আগের অনুশীলনের MCP সার্ভারের সঙ্গে সংযুক্ত হয় এমন একটি ক্লায়েন্ট তৈরি করবেন। আগের Java Spring Boot প্রজেক্ট কাঠামো ব্যবহার করে [MCP সার্ভার দিয়ে শুরু করা](../../../../03-GettingStarted/01-first-server/solution/java)থেকে, একটি নতুন Java ক্লাস তৈরি করুন, যার নাম `SDKClient` এবং `src/main/java/com/microsoft/mcp/sample/client/` ফোল্ডারে নিচের ইমপোর্টগুলো যোগ করুন:

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

আপনাকে আপনার `Cargo.toml` ফাইলে নিচের নির্ভরতাগুলো যোগ করতে হবে।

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

এরপর ক্লায়েন্ট কোডে প্রয়োজনীয় লাইব্রেরিগুলো ইমপোর্ট করতে পারবেন।

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

এবার ইনস্ট্যানশিয়েশনে যাওয়া যাক।

### -২- ক্লায়েন্ট ও ট্রান্সপোর্ট ইনস্ট্যানশিয়েট করা

আমাদের ট্রান্সপোর্টের একটি ইনস্ট্যান্স এবং ক্লায়েন্টের একটি ইনস্ট্যান্স তৈরি করতে হবে:

#### TypeScript

রিভিশনটি স্পষ্টভাবে নির্দিষ্ট করুন। `connect()` এটি `server/discover`করে; সার্ভার এই সংস্করণটি সমর্থন না করলে নীরবে আগের সংস্করণে নেমে যাওয়ার বদলে ব্যর্থ হয়।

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

এই উদাহরণে, `StdioServerParameters` সার্ভার প্রসেসটি শনাক্ত করে।
`main` ক্লায়েন্টকে সংযুক্ত করে, একটি ডিসকভারি অনুরোধ পাঠায়, উত্তর যাচাই করে,
এবং সার্ভার ঘোষিত সক্ষমতাগুলো গ্রহণ করে। এন্ট্রি পয়েন্টটি চলে `main`
সহ `asyncio.run`.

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

উপরের কোডে আমরা:

- প্রয়োজনীয় লাইব্রেরিগুলো ইমপোর্ট করেছি।
- একটি stdio ট্রান্সপোর্ট তৈরি করেছি এবং একটি ক্লায়েন্ট `mcpClient`তৈরি করেছি। MCP সার্ভারের বৈশিষ্ট্যগুলো তালিকাভুক্ত ও ইনভোক করতে আমরা পরেরটি ব্যবহার করব।

আর্গুমেন্টটি কম্পাইল করা সার্ভার DLL-কে নির্দেশ করে। এই ক্লায়েন্ট চালানোর আগে পাশের
[সার্ভার প্রজেক্টটি](./solution/server/README.md) বিল্ড করুন।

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

উপরের কোডে আমরা:

- একটি main মেথড তৈরি করেছি, যা Streamable HTTP ট্রান্সপোর্ট সেট আপ করে এবং নির্দেশ করে `http://localhost:8080`; এটি সার্ভারের ডিফল্ট MCP এন্ডপয়েন্টের সঙ্গে যোগাযোগ করে, `/mcp`.
- এমন একটি ক্লায়েন্ট ক্লাস তৈরি করেছি, যা কনস্ট্রাক্টর প্যারামিটার হিসেবে ট্রান্সপোর্ট গ্রহণ করে।
- অফিশিয়াল SDK-এর `io.modelcontextprotocol.modern` প্যাকেজ থেকে একটি সিঙ্ক্রোনাস ক্লায়েন্ট তৈরি করুন এবং ডিসকভারি করুন `2026-07-28`.
- ব্যবহার করুন `HttpClientMcpTransport` প্রতি-অনুরোধের Streamable HTTP-এর জন্য, লিগ্যাসি ইনিশিয়ালাইজেশন বা প্রোটোকল সেশন ছাড়াই।

#### Rust

রিপোজিটরিতে থাকা Rust ক্লায়েন্টটি সার্ভার চালু করে `03-GettingStarted/01-first-server/solution/rust`থেকে। এটি ডিসকভারি ব্যবহার করে এবং `2026-07-28` একমাত্র পছন্দের সংস্করণ হিসেবে নির্দিষ্ট করে।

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

### -৩- সার্ভারের বৈশিষ্ট্যগুলো তালিকাভুক্ত করা

এখন আমাদের এমন একটি ক্লায়েন্ট আছে, যা প্রোগ্রাম চালালে সংযোগ করতে পারে। কিন্তু এটি আসলে বৈশিষ্ট্যগুলো তালিকাভুক্ত করে না, তাই এবার তা করা যাক:

#### TypeScript

সার্ভারের ঘোষিত বৈশিষ্ট্যগুলো পরীক্ষা করুন:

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

এখানে আমরা উপলভ্য রিসোর্সগুলো, `list_resources()` এবং টুলগুলো তালিকাভুক্ত `list_tools` করে প্রিন্ট করি।

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

উপরে সার্ভারের টুলগুলো কীভাবে তালিকাভুক্ত করা যায় তার একটি উদাহরণ রয়েছে। এরপর প্রতিটি টুলের নাম প্রিন্ট করি।

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

উপরের কোডে আমরা:

- কল করেছি `client.tools().list()` সার্ভারের টুলগুলো পেতে।
- একটি `ListToolsResult` পেয়েছি, যাতে সব টুলের তথ্য—নাম, বিবরণ ও ইনপুট স্কিমাসহ—রয়েছে।

প্রোটোকলে আর সংজ্ঞায়িত নেই `ping`। সংস্করণ সমর্থন বা সক্ষমতা পরীক্ষা করতে হলে কল করুন `server/discover`.

দারুণ, এখন আমরা সব বৈশিষ্ট্য পেয়েছি। এবার প্রশ্ন হলো, এগুলো কখন ব্যবহার করব? এই ক্লায়েন্টটি বেশ সরল—অর্থাৎ, বৈশিষ্ট্যগুলো ব্যবহার করতে চাইলে স্পষ্টভাবে কল করতে হবে। পরের অধ্যায়ে আমরা আরও উন্নত একটি ক্লায়েন্ট তৈরি করব, যার নিজস্ব বৃহৎ ভাষা মডেল বা LLM-এ প্রবেশাধিকার থাকবে। আপাতত, সার্ভারের বৈশিষ্ট্যগুলো কীভাবে ইনভোক করা যায় তা দেখা যাক:

#### Rust

এর `main` ফাংশনে, ক্লায়েন্ট সংযুক্ত করার পর সার্ভারের তথ্য পড়ুন এবং এর কিছু বৈশিষ্ট্য তালিকাভুক্ত করুন। কোনো `initialize` হ্যান্ডশেক নেই; প্রতিটি অনুরোধে নিজস্ব প্রোটোকল মেটাডেটা থাকে।

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -৪- বৈশিষ্ট্য ইনভোক করা

বৈশিষ্ট্যগুলো ইনভোক করতে হলে সঠিক আর্গুমেন্ট উল্লেখ করতে হবে এবং কিছু ক্ষেত্রে আমরা যা ইনভোক করতে চাই তার নামও দিতে হবে।

#### TypeScript

শুভেচ্ছা পড়ুন, রিভিউ প্রম্পট পান এবং যোগের কাজটি কল করুন:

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

উপরের কোডে আমরা:

- নামক একটি রিসোর্স কল করেছি `greeting` ব্যবহার করে `read_resource`.
- নামক একটি টুল ইনভোক করেছি `add` ব্যবহার করে `call_tool`.

#### .NET

1. একটি টুল কল করার জন্য কিছু কোড যোগ করা যাক:

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. ফলাফল প্রিন্ট করতে, সেটি সামলানোর জন্য এখানে কিছু কোড রয়েছে:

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

উপরের কোডে আমরা:

- আধুনিক SDK-এর `client.tool(...).arguments(...).call()` বিল্ডার ব্যবহার করে ক্যালকুলেটর টুলগুলো কল করেছি।
- প্রতিটি টুল কল নির্দিষ্ট করে টুলের নাম এবং একটি `Map` যুক্তি, যা ওই টুলটির প্রয়োজন।
- সার্ভারের টুলগুলো নির্দিষ্ট প্যারামিটারের নাম প্রত্যাশা করে (যেমন গাণিতিক কাজের জন্য "a", "b).
- ফলাফল ফেরত আসে `CallToolResult` অবজেক্ট হিসেবে, যাতে সার্ভার থেকে পাওয়া উত্তর থাকে।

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

### -৫- ক্লায়েন্ট চালান

ক্লায়েন্ট চালাতে টার্মিনালে নিচের কমান্ডটি লিখুন:

#### TypeScript

থেকে `solution/typescript`, চালান:

```sh
npm ci
npm run build
npm run client
```

ক্লায়েন্টটি পাশের `build/index.js` সার্ভার চালু করে; আলাদা সার্ভার টার্মিনালের দরকার নেই।

#### Python

থেকে `solution/python`, এর
[সেটআপ নির্দেশনা](./solution/python/README.md)অনুসরণ করে চালান:

```sh
python client.py
```

#### .NET

পাশের [সার্ভার প্রজেক্টটি](./solution/server/README.md)বিল্ড করুন, তারপর চালান
থেকে ক্লায়েন্টটি `solution/dotnet`:

```sh
dotnet run
```

#### Java

প্রথমে নিশ্চিত করুন যে আপনার MCP সার্ভারটি চালু আছে `http://localhost:8080`. তারপর ক্লায়েন্টটি চালান:

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

অন্যথায়, সমাধান ফোল্ডারে দেওয়া সম্পূর্ণ ক্লায়েন্ট প্রজেক্টটি চালাতে পারেন `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

থেকে `solution/rust`,
[Rust সেটআপ নির্দেশিকা](./solution/rust/README.md)অনুসরণ করে চালান:

```bash
cargo fmt
cargo run
```

## অ্যাসাইনমেন্ট

এই অ্যাসাইনমেন্টে, ক্লায়েন্ট তৈরি করার সময় যা শিখেছেন তা কাজে লাগিয়ে নিজের একটি ক্লায়েন্ট তৈরি করবেন।

এখানে ব্যবহার করার জন্য একটি সার্ভার আছে, যেটিকে আপনার ক্লায়েন্ট কোড দিয়ে কল করতে হবে। সার্ভারটিকে আরও আকর্ষণীয় করতে এতে আরও বৈশিষ্ট্য যোগ করা যায় কি না দেখুন।

### TypeScript

অ্যাসাইনমেন্টের জন্য এই বর্তমান সার্ভারটি ব্যবহার করুন। আরেকটি টুল যোগ করুন, তারপর নির্দিষ্ট সংস্করণে বাঁধা ক্লায়েন্টটিকে সেটি কল করার জন্য প্রসারিত করুন:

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

যোগ করার বিষয়ে অফিসিয়াল উদাহরণগুলো দেখুন [প্রম্পট](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) এবং [রিসোর্স](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

এছাড়াও, কীভাবে ইনভোক করতে হয় তা জানতে এই লিঙ্কটি দেখুন [প্রম্পট ও রিসোর্স](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

এর [আগের অংশে](../../../../03-GettingStarted/01-first-server), আপনি Rust দিয়ে কীভাবে একটি সরল MCP সার্ভার তৈরি করতে হয় শিখেছেন। সেটির ওপর আরও কাজ করতে পারেন, অথবা Rust-ভিত্তিক MCP সার্ভারের আরও উদাহরণের জন্য এই লিঙ্কটি দেখতে পারেন: [MCP সার্ভারের উদাহরণ](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## সমাধান

সমাধান **ফোল্ডারে ভাষাভিত্তিক ক্লায়েন্ট রয়েছে। কিছু ক্লায়েন্ট** স্থানীয় সার্ভার চালু করে, অন্যদিকে Java ক্লায়েন্ট আলাদাভাবে চালু থাকা সার্ভারের সঙ্গে সংযোগ করে।
সক্ষমতা ও সেটআপ ভিন্ন হতে পারে; আপনার ভাষার README অনুসরণ করুন।
সক্ষমতা ও সেটআপ ভিন্ন হতে পারে; আপনার ভাষার README অনুসরণ করুন।

### 📁 সমাধানের কাঠামো

সমাধান [সূচিতে](./solution/README.md)একটি ভাষা বেছে নিন। প্রতিটি সমাধানে
নিজস্ব প্রজেক্ট ফাইল ও সেটআপ নির্দেশিকা রয়েছে। `solution/server` ডিরেক্টরিতে
একটি অতিরিক্ত .NET সার্ভার রয়েছে।

### 🚀 প্রতিটি সমাধানে যা রয়েছে

প্রতিটি ভাষাভিত্তিক সমাধানে একটি প্রজেক্ট বা স্ক্রিপ্ট এবং একটি README রয়েছে,
যাতে সেটআপ ও চালানোর নির্দেশনা আছে।

### 📖 সমাধানগুলো ব্যবহার

নির্ভরতা ইনস্টল, বিল্ড ও চালানোর জন্য নির্বাচিত ভাষার README অনুসরণ করুন
ক্লায়েন্টটি। **TypeScript-এর উদাহরণ আউটপুটে** একটি প্রম্পট অবজেক্ট এবং একটি শুভেচ্ছা অন্তর্ভুক্ত রয়েছে
টেমপ্লেট, রিসোর্স টেক্সট এবং একটি টুলের ফলাফল। উদাহরণস্বরূপ:

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

সম্পূর্ণ ডকুমেন্টেশন ও ধাপে ধাপে নির্দেশনার জন্য দেখুন: **[📖 সমাধানের ডকুমেন্টেশন](./solution/README.md)**

## 🎯 সম্পূর্ণ উদাহরণ

এই স্বতন্ত্র উদাহরণগুলো বিভিন্ন ক্লায়েন্ট অপারেশন তুলে ধরে। এগুলো
সব একই বৈশিষ্ট্য বাস্তবায়ন করে না বা একই পরিবহনব্যবস্থা ব্যবহার করে না।

### উপলভ্য সম্পূর্ণ উদাহরণ

| ভাষা | ফাইল | বিবরণ |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | Streamable HTTP ব্যবহারকারী Java ক্লায়েন্ট |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | সম্পূর্ণ C# স্বয়ংক্রিয় সার্ভার চালু করার সুবিধাসহ stdio পরিবহনব্যবস্থা ব্যবহারকারী ক্লায়েন্ট |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | টুল, রিসোর্স এবং প্রম্পট প্রদর্শনকারী TypeScript ক্লায়েন্ট |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | সব উপলভ্য টুলের তালিকা করতে পৃষ্ঠাঙ্কন কার্সর অনুসরণকারী অ্যাসিঙ্ক Python ক্লায়েন্ট |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | অ্যাসিঙ্ক অপারেশনের জন্য Tokio ব্যবহারকারী বর্তমান Rust ক্লায়েন্ট |

**এর পরিবর্তে কী এসেছে:** ডুপ্লিকেট Rust তালিকাটি সরিয়ে ফেলা হয়েছে, কারণ এতে
পুরোনো লাইফসাইকেল এবং অস্তিত্বহীন সহোদর সার্ভার পাথ ব্যবহার করা হয়েছিল। চালানো যায় এমন
[Rust সমাধান](./solution/rust/README.md), যা আধুনিক ডিসকভারি বেছে নেয়।
সরানো হ্যান্ডশেকের জন্য [2026-07-28-এর পরিবর্তনলিপি](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
দেখুন।

### সম্পূর্ণ উদাহরণ দিয়ে শুরু করা

1. **আপনার পছন্দের ভাষাটি বেছে নিন** উপরের সারণি থেকে
2. **সম্পূর্ণ উদাহরণ ফাইলটি পর্যালোচনা করুন** সম্পূর্ণ বাস্তবায়নটি বুঝতে
3. **উদাহরণটি চালান** ব্যবহার করে [`complete_examples.md`](./complete_examples.md)
   অথবা Rust সমাধানের নির্দেশিকা অনুসরণ করুন
4. **পরিবর্তন ও সম্প্রসারণ করুন** আপনার নির্দিষ্ট ব্যবহারের ক্ষেত্র অনুযায়ী উদাহরণটি

এই উদাহরণগুলো চালানো ও কাস্টমাইজ করার বিস্তারিত ডকুমেন্টেশনের জন্য দেখুন: **[📖 সম্পূর্ণ উদাহরণের ডকুমেন্টেশন](./complete_examples.md)**

### 💡 সমাধান বনাম সম্পূর্ণ উদাহরণ

| **সমাধান ফোল্ডার** | **সম্পূর্ণ উদাহরণ** |
|--------------------|--------------------- |
| বিল্ড ফাইলসহ সম্পূর্ণ প্রকল্পের কাঠামো | একটি ফাইলে বাস্তবায়ন |
| নির্ভরতাসহ চালানোর জন্য প্রস্তুত | লক্ষ্যভিত্তিক কোড উদাহরণ |
| নির্দিষ্ট ভাষার প্রকল্প | শিক্ষামূলক রেফারেন্স |
| নির্দিষ্ট ভাষার টুলিং | বিভিন্ন ভাষার তুলনা |

উভয় পদ্ধতিই উপকারী—ব্যবহার করুন **সমাধান ফোল্ডার** সম্পূর্ণ প্রকল্পের জন্য এবং **সম্পূর্ণ উদাহরণগুলো** শেখা ও রেফারেন্সের জন্য।

## মূল বিষয়গুলো

ক্লায়েন্ট সম্পর্কে এই অধ্যায়ের মূল বিষয়গুলো হলো:

- সার্ভারের বৈশিষ্ট্য খুঁজে বের করতে এবং সেগুলো চালু করতে—উভয় ক্ষেত্রেই ব্যবহার করা যায়।
- নিজে চালু হওয়ার সময় একটি সার্ভারও চালু করতে পারে (এই অধ্যায়ের মতো) তবে ক্লায়েন্টরা চালু থাকা সার্ভারের সঙ্গেও সংযোগ করতে পারে।
- আগের অধ্যায়ে বর্ণিত Inspector-এর মতো বিকল্পের পাশাপাশি সার্ভারের সক্ষমতা পরীক্ষা করার এটি একটি চমৎকার উপায়।

## আপনার বোঝাপড়া যাচাই করুন

কোনো টুল কল করার আগে টুলের তালিকা করা হয় কেন? তালিকাটি ক্লায়েন্টকে জানায়, কোন টুলগুলো
উপলভ্য এবং প্রতিটি টুলে কী ইনপুট দিতে হবে।

## অতিরিক্ত রিসোর্স

- [MCP-তে ক্লায়েন্ট তৈরি করা](https://modelcontextprotocol.io/quickstart/client)

## নমুনা

- [Java ক্যালকুলেটর](../samples/java/calculator/README.md)
- [.NET ক্যালকুলেটর](../../../../03-GettingStarted/samples/csharp)
- [JavaScript ক্যালকুলেটর](../samples/javascript/README.md)
- [TypeScript ক্যালকুলেটর](../samples/typescript/README.md)
- [Python ক্যালকুলেটর](../../../../03-GettingStarted/samples/python)
- [Rust ক্যালকুলেটর](../../../../03-GettingStarted/samples/rust)

## এরপর কী

- পরবর্তী: [LLM দিয়ে একটি ক্লায়েন্ট তৈরি করা](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->