# Client တစ်ခု ဖန်တီးခြင်း

ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**အဆင့်:** အစပြုသူ။ **ခန့်မှန်းကြာချိန်:** တပ်ဆင်ချိန်မပါဘဲ ၄၅–၉၀ မိနစ်။
**လိုအပ်ချက်:** [သင်၏ ပထမဆုံး server](../01-first-server/README.md).

**လေ့လာမှုအစီအစဉ်:** [ယခင်သင်ခန်းစာ: ပထမဆုံး server](../01-first-server/README.md) |
[နောက်သင်ခန်းစာ: LLM ပါသော Client](../03-llm-client/README.md).

Client များသည် MCP Server နှင့် တိုက်ရိုက်ဆက်သွယ်ကာ resources၊ tools နှင့် prompts များကို တောင်းဆိုသည့် စိတ်ကြိုက် application များ သို့မဟုတ် script များဖြစ်သည်။ Server နှင့် အပြန်အလှန်လုပ်ဆောင်ရန် ဂရပ်ဖစ်မျက်နှာပြင်ပေးသည့် inspector tool ကို အသုံးပြုခြင်းနှင့် မတူဘဲ၊ ကိုယ်ပိုင် client ကို ရေးသားခြင်းဖြင့် ပရိုဂရမ်ဖြင့် ထိန်းချုပ်နိုင်ပြီး အလိုအလျောက်လုပ်ဆောင်နိုင်သည့် အပြန်အလှန်ဆက်သွယ်မှုများကို ပြုလုပ်နိုင်သည်။ ထို့ကြောင့် developer များသည် MCP ၏ စွမ်းဆောင်ရည်များကို ကိုယ်ပိုင်လုပ်ငန်းစဉ်များတွင် ပေါင်းစည်းခြင်း၊ လုပ်ငန်းများကို အလိုအလျောက်လုပ်ဆောင်ခြင်းနှင့် သီးခြားလိုအပ်ချက်များနှင့် ကိုက်ညီသည့် စိတ်ကြိုက်ဖြေရှင်းနည်းများကို တည်ဆောက်ခြင်းတို့ ပြုလုပ်နိုင်သည်။

## ခြုံငုံသုံးသပ်ချက်

ဤသင်ခန်းစာတွင် Model Context Protocol (MCP) ဂေဟစနစ်အတွင်းရှိ client များ၏ သဘောတရားကို မိတ်ဆက်ပေးမည်။ ကိုယ်ပိုင် client ရေးသားပုံနှင့် ၎င်းကို MCP Server တစ်ခုနှင့် ချိတ်ဆက်ပုံကို သင်ယူရမည်။

## သင်ယူရမည့် ရည်မှန်းချက်များ

ဤသင်ခန်းစာပြီးဆုံးသည့်အခါ သင်သည် အောက်ပါတို့ကို လုပ်ဆောင်နိုင်မည်ဖြစ်သည်-

- Client တစ်ခုက ဘာလုပ်နိုင်သည်ကို နားလည်ခြင်း။
- ကိုယ်ပိုင် client ရေးသားခြင်း။
- Client ကို MCP server တစ်ခုနှင့် ချိတ်ဆက်ပြီး စမ်းသပ်ကာ server သည် မျှော်လင့်ထားသည့်အတိုင်း အလုပ်လုပ်ကြောင်း သေချာစေခြင်း။

## Client တစ်ခုရေးသားရန် ဘာတွေလိုအပ်သလဲ။

Client တစ်ခုရေးသားရန် အောက်ပါတို့ကို လုပ်ဆောင်ရန်လိုသည်-

- **သင့်လျော်သော library များကို ထည့်သွင်းပါ**. ယခင်က အသုံးပြုခဲ့သည့် library ကိုပင် အသုံးပြုမည်ဖြစ်ပြီး၊ တည်ဆောက်ပုံများသာ ကွဲပြားမည်။
- **Client တစ်ခုကို စတင်တည်ဆောက်ပါ**. Client instance တစ်ခုဖန်တီးပြီး ရွေးချယ်ထားသော transport method နှင့် ချိတ်ဆက်ရမည်။
- **စာရင်းပြုစုမည့် resource များကို ဆုံးဖြတ်ပါ**. သင့် MCP server တွင် resources၊ tools နှင့် prompts များပါရှိသည်။ မည်သည့်အရာများကို စာရင်းပြုစုမည်ကို သင်ဆုံးဖြတ်ရန်လိုသည်။
- **Client ကို host application နှင့် ပေါင်းစည်းပါ**. Server ၏ စွမ်းဆောင်ရည်များကို သိရှိပြီးသည်နှင့် သင့် host application နှင့် ပေါင်းစည်းရမည်။ သို့မှသာ အသုံးပြုသူက prompt သို့မဟုတ် အခြား command တစ်ခုကို ရိုက်ထည့်သည့်အခါ သက်ဆိုင်ရာ server လုပ်ဆောင်ချက်ကို ခေါ်ယူနိုင်မည်ဖြစ်သည်။

ယခု ကျွန်ုပ်တို့လုပ်ဆောင်တော့မည့်အရာကို အကြမ်းဖျင်းနားလည်ပြီးပြီဖြစ်သောကြောင့် နောက်တစ်ဆင့်တွင် ဥပမာတစ်ခုကို ကြည့်ကြပါစို့။

### ဘယ်တောင်းဆိုချက်ကို အရင်ပို့သလဲ။

တွင် `2026-07-28` မရှိပါ `initialize` handshake မရှိသကဲ့သို့ အရင်ဆုံး မဖြစ်မနေပို့ရမည့် call လည်း မရှိပါ။
တောင်းဆိုချက်တိုင်းတွင် ၎င်း၏ protocol version နှင့် client စွမ်းဆောင်ရည်များ ပါဝင်ပြီး `_meta`,
ထို့ကြောင့် အောက်ပါနှစ်မျိုးစလုံးသည် ပထမဆုံးတောင်းဆိုချက်အဖြစ် မှန်ကန်သည်-

| ပထမဆုံးတောင်းဆိုချက် | Client က ၎င်းကို ရွေးချယ်သည့်အခါ | Server က ပြန်ပေးသည့်အရာ |
| --- | --- | --- |
| `server/discover` | အခြားအရာတစ်ခုခု မလုပ်မီ ပံ့ပိုးထားသည့် version များနှင့် server စွမ်းဆောင်ရည်များကို သိလိုသည်။ | `supportedVersions`, စွမ်းဆောင်ရည်များနှင့် server အချက်အလက်များ။ |
| `tools/list` (သို့မဟုတ် အခြားပုံမှန်တောင်းဆိုချက်တစ်ခုခု) | လိုချင်သည့် version ကို သိထားပြီးဖြစ်သည်။ | ပုံမှန်ရလဒ် သို့မဟုတ် `-32022` version မှားနေပါက ပံ့ပိုးထားသည့် version များနှင့်အတူ ရလဒ်။ |

Server များသည် `server/discover`ကို မဖြစ်မနေ အကောင်အထည်ဖော်ရမည်၊ client များက ခေါ်ယူနိုင်သည်။ အောက်ပါ
ဥပမာများတွင် အချို့က အရင်ဆုံး ရှာဖွေကြသည်။ ၎င်းသည် ထို client များ၏ ရွေးချယ်မှုသာဖြစ်ပြီး
protocol စည်းမျဉ်းမဟုတ်ပါ။ `first-request-without-discovery` ရှိသည့်
[3.17 wire မှတ်တမ်း](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) က
အခြားအစီအစဉ်ကိုလည်း အမှန်တကယ် server တစ်ခုနှင့် အလုပ်လုပ်ကြောင်း သက်သေပြသည်။

စက်တွင်း code နှင့် process ခွင့်ပြုချက်များကို လက်တွေ့လေ့ကျင့်လိုပါက
[Python stdio code-lookup လေ့ကျင့်ခန်း](./solution/python/code-lookup/README.md).
ကို စမ်းကြည့်ပါ။ ၎င်းသည် ယာယီအသုံးပြုနိုင်သော repository တစ်ခုကို အသုံးပြုပြီး model သို့မဟုတ် cloud account မလိုအပ်ပါ။

### Client ဥပမာ

ဤဥပမာ client ကို ကြည့်ကြပါစို့-

### TypeScript

ဤ client အပြည့်အစုံသည် `solution/typescript` ပြီးနောက် `npm ci` မှ စတင်အလုပ်လုပ်သည်။ `npm run build`:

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

သိမ်းဆည်းထားသော client ၏ `for...in` loop သည် resource အညွှန်းများကိုသာ ထုတ်ပြပြီး resource
အမည်များကို မထုတ်ပြပါ။ Server က သီးခြား resource များကို မဖော်ပြထားပါက resource အညွှန်းများကို မထုတ်ပြပါ။
Templates များကို သီးခြားစာရင်းပြုစုထားသည်။

## လေ့ကျင့်ခန်း: Client တစ်ခုရေးသားခြင်း

အထက်တွင် ပြောခဲ့သည့်အတိုင်း code ကို အချိန်ယူရှင်းပြပါမည်။ လိုချင်ပါက ကျွန်ုပ်တို့နှင့်အတူ code ကိုလည်း ရေးသားနိုင်သည်။
ဘာသာစကားတစ်ခုကို ရွေးပါ။ အောက်ပါ code အပိုင်းများသည် တစ်ခုနှင့်တစ်ခု ဆက်စပ်တည်ဆောက်ထားသည်။ Python အတွက်
listing နှင့် invocation code အပိုင်းများကို ချိတ်ဆက်ထားသော `async with`
block အတွင်း၊ ၎င်းမပြီးဆုံးမီ ထည့်ပါ။ ချိတ်ဆက်ထားသော ဖြေရှင်းချက်များတွင် ဖိုင်အပြည့်အစုံ ပါဝင်သည်။

### -1- Library များကို ထည့်သွင်းပါ

Client နှင့် transport library များကို ထည့်သွင်းပါ။ **stdio**, အသုံးပြုပါက client သည်
local server တစ်ခုကို စတင်ပြီး ၎င်း၏ standard input နှင့် output များမှတစ်ဆင့် မက်ဆေ့ချ်များ ဖလှယ်သည်။
သီးခြား host လုပ်ထားသော server အတွက်
[Streamable HTTP](../06-http-streaming/README.md)ကို ကြည့်ပါ။ ယခင် HTTP+SSE
transport ကို အသုံးမပြုရန် သတ်မှတ်ထားပြီးဖြစ်သည်။ အသစ်တည်ဆောက်မှုများတွင် ၎င်းကို မသုံးပါနှင့်။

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

Java အတွက်၊ ယခင်လေ့ကျင့်ခန်းမှ MCP server နှင့် ချိတ်ဆက်မည့် client တစ်ခုကို ဖန်တီးရမည်။ [MCP Server ကို စတင်လေ့လာခြင်း](../../../../03-GettingStarted/01-first-server/solution/java)တွင် အသုံးပြုခဲ့သည့် Java Spring Boot project ဖွဲ့စည်းပုံအတိုင်း `SDKClient` အမည်ရှိ Java class အသစ်တစ်ခု ဖန်တီးပြီး `src/main/java/com/microsoft/mcp/sample/client/` folder ထဲတွင် အောက်ပါ imports များကို ထည့်ပါ-

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

သင့် `Cargo.toml` ဖိုင်တွင် အောက်ပါ dependencies များကို ထည့်ရန်လိုသည်။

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

ထို့နောက် client code ထဲတွင် လိုအပ်သည့် library များကို import လုပ်နိုင်သည်။

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

ယခု instance တည်ဆောက်ခြင်းသို့ ဆက်သွားကြပါစို့။

### -2- Client နှင့် transport ကို instance တည်ဆောက်ခြင်း

Transport တစ်ခုနှင့် client တစ်ခုစီ၏ instance ကို ဖန်တီးရန်လိုသည်-

#### TypeScript

Revision ကို တိတိကျကျ သတ်မှတ်ပါ။ `connect()` သည် `server/discover`ကို လုပ်ဆောင်သည်။ ဤ version ကို မပေးထားသော server သည် version ကို တိတ်တဆိတ် အောက်သို့လျှော့သုံးမည့်အစား မအောင်မြင်ပါ။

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

ဤဥပမာတွင် `StdioServerParameters` သည် server process ကို သတ်မှတ်ပေးသည်။
`main` သည် client ကို ချိတ်ဆက်ကာ ရှာဖွေမှုတောင်းဆိုချက် ပို့ပြီး တုံ့ပြန်ချက်ကို အတည်ပြုကာ
server က ကြေညာထားသည့် စွမ်းဆောင်ရည်များကို အသုံးပြုသည်။ Entry point သည် `main`
ဖြင့် လုပ်ဆောင်သည် `asyncio.run`.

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

အထက်ပါ code တွင် ကျွန်ုပ်တို့သည်-

- လိုအပ်သော library များကို import လုပ်ခဲ့သည်။
- stdio transport တစ်ခုဖန်တီးပြီး client တစ်ခုကို ဖန်တီးခဲ့သည် `mcpClient`. MCP Server ပေါ်ရှိ လုပ်ဆောင်ချက်များကို စာရင်းပြုစုရန်နှင့် ခေါ်ယူရန် ၎င်းကို အသုံးပြုမည်ဖြစ်သည်။

ဤ argument သည် compile လုပ်ထားသော server DLL ကို ညွှန်ပြသည်။ ဤ client ကို မလုပ်ဆောင်မီ အနီးရှိ
[server project](./solution/server/README.md) ကို build လုပ်ပါ။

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

အထက်ပါ code တွင် ကျွန်ုပ်တို့သည်-

- သည် `http://localhost:8080`ကို ညွှန်ပြသော Streamable HTTP transport ကို သတ်မှတ်ပေးသည့် main method တစ်ခု ဖန်တီးခဲ့သည်။ ၎င်းသည် server ၏ မူရင်း MCP endpoint နှင့် ဆက်သွယ်သည်။ `/mcp`.
- Transport ကို constructor parameter အဖြစ် လက်ခံသည့် client class တစ်ခု ဖန်တီးခဲ့သည်။
- တရားဝင် SDK ၏ `io.modelcontextprotocol.modern` package မှ synchronous client တစ်ခုဖန်တီးပြီး ရှာဖွေခဲ့သည် `2026-07-28`.
- အသုံးပြုပါ `HttpClientMcpTransport` legacy initialization သို့မဟုတ် protocol session များမပါဘဲ request တစ်ခုချင်းစီအတွက် Streamable HTTP ကို အသုံးပြုရန်။

#### Rust

သိမ်းဆည်းထားသော Rust client သည် `03-GettingStarted/01-first-server/solution/rust`မှ server ကို စတင်သည်။ ၎င်းသည် `2026-07-28` ကို တစ်ခုတည်းသော ဦးစားပေး version အဖြစ် သတ်မှတ်ကာ ရှာဖွေမှုကို အသုံးပြုသည်။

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

### -3- Server ၏ လုပ်ဆောင်ချက်များကို စာရင်းပြုစုခြင်း

ယခု ပရိုဂရမ်ကို လုပ်ဆောင်သည့်အခါ ချိတ်ဆက်နိုင်မည့် client တစ်ခု ရရှိပြီဖြစ်သည်။ သို့သော် ၎င်းသည် လုပ်ဆောင်ချက်များကို အမှန်တကယ် စာရင်းမပြုစုရသေးပါ။ ထို့ကြောင့် နောက်တစ်ဆင့်တွင် ထိုသို့လုပ်ကြပါစို့-

#### TypeScript

Server က ကြေညာထားသော လုပ်ဆောင်ချက်များကို စစ်ဆေးပါ-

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

ဤနေရာတွင် ရရှိနိုင်သော resources များကို စာရင်းပြုစုကာ `list_resources()` tools များကိုလည်း `list_tools` ထုတ်ပြမည်။

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

အထက်ပါ ဥပမာတွင် server ပေါ်ရှိ tools များကို စာရင်းပြုစုပုံကို ပြထားသည်။ ထို့နောက် tool တစ်ခုစီ၏ အမည်ကို ထုတ်ပြသည်။

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

အထက်ပါ code တွင် ကျွန်ုပ်တို့သည်-

- ကို ခေါ်ယူခဲ့သည် `client.tools().list()` server ၏ tools များကို ရယူရန်။
- တစ်ခုကို လက်ခံရရှိခဲ့သည် `ListToolsResult` tool အားလုံး၏ အချက်အလက်များ၊ အမည်များ၊ ဖော်ပြချက်များနှင့် input schema များပါဝင်သည့်။

Protocol တွင် `ping`ကို မသတ်မှတ်တော့ပါ။ Version ပံ့ပိုးမှု သို့မဟုတ် စွမ်းဆောင်ရည်များကို စစ်ဆေးရန်လိုပါက `server/discover`.

ကောင်းပါပြီ၊ ယခု လုပ်ဆောင်ချက်အားလုံးကို ရယူထားပြီးပြီ။ နောက်မေးခွန်းကတော့ ဘယ်အချိန်မှာ အသုံးပြုမလဲဆိုတာပါ။ ဤ client သည် ရိုးရှင်းပြီး၊ လုပ်ဆောင်ချက်များကို လိုအပ်သည့်အခါ ကိုယ်တိုင်ခေါ်ယူရမည်ဆိုသည့် အဓိပ္ပာယ်ဖြစ်သည်။ နောက်အခန်းတွင် ကိုယ်ပိုင် large language model (LLM) ကို အသုံးပြုနိုင်သော ပိုမိုအဆင့်မြင့်သည့် client တစ်ခုကို ဖန်တီးမည်။ ယခုအချိန်တွင် server ပေါ်ရှိ လုပ်ဆောင်ချက်များကို မည်သို့ခေါ်ယူရမည်ကို ကြည့်ကြပါစို့-

#### Rust

ရှိ `main` function တွင် client ကို ချိတ်ဆက်ပြီးနောက် server အချက်အလက်များကို ဖတ်ကာ ၎င်း၏ လုပ်ဆောင်ချက်အချို့ကို စာရင်းပြုစုပါ။ `initialize` handshake မရှိပါ။ တောင်းဆိုချက်တိုင်းတွင် ကိုယ်ပိုင် protocol metadata ပါဝင်သည်။

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -4- လုပ်ဆောင်ချက်များကို ခေါ်ယူခြင်း

လုပ်ဆောင်ချက်များကို ခေါ်ယူရန် မှန်ကန်သော argument များနှင့် အချို့ကိစ္စများတွင် ခေါ်ယူလိုသည့်အရာ၏ အမည်ကို သတ်မှတ်ထားကြောင်း သေချာစေရမည်။

#### TypeScript

နှုတ်ဆက်စာကို ဖတ်ပါ၊ review prompt ကို ရယူပါ၊ ပေါင်းခြင်းကို ခေါ်ယူပါ-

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

အထက်ပါ code တွင် ကျွန်ုပ်တို့သည်-

- အမည်ရှိ resource တစ်ခုကို ခေါ်ယူခဲ့သည် `greeting` ကို အသုံးပြု၍ `read_resource`.
- အမည်ရှိ tool တစ်ခုကို ခေါ်ယူခဲ့သည် `add` ကို အသုံးပြု၍ `call_tool`.

#### .NET

1. Tool တစ်ခုကို ခေါ်ယူရန် code အချို့ ထည့်ကြပါစို့-

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. ရလဒ်ကို ထုတ်ပြရန် ၎င်းကို ကိုင်တွယ်သည့် code ကို အောက်တွင် ဖော်ပြထားသည်-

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

အထက်ပါ code တွင် ကျွန်ုပ်တို့သည်-

- ခေတ်မီ SDK ၏ `client.tool(...).arguments(...).call()` builder ကို အသုံးပြုပြီး calculator tools များကို ခေါ်ယူခဲ့သည်။
- Tool ခေါ်ဆိုမှုတစ်ခုစီတွင် tool အမည်နှင့် ထို tool က လိုအပ်သည့် argument များ၏ `Map` ကို သတ်မှတ်သည်
- Server tools များသည် သီးခြား parameter အမည်များကို မျှော်လင့်သည် (သင်္ချာတွက်ချက်မှုများအတွက် "a"၊ "b" ကဲ့သို့သော။).
- ရလဒ်များကို `CallToolResult` server မှ တုံ့ပြန်ချက်ပါဝင်သည့် object များအဖြစ် ပြန်ပေးသည်။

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

### -5- Client ကို လုပ်ဆောင်ခြင်း

Client ကို လုပ်ဆောင်ရန် terminal တွင် အောက်ပါ command ကို ရိုက်ထည့်ပါ-

#### TypeScript

မှ `solution/typescript`အောက်ပါအတိုင်း လုပ်ဆောင်ပါ-

```sh
npm ci
npm run build
npm run client
```

Client သည် အနီးရှိ `build/index.js` server ကို စတင်သည်။ သီးခြား server terminal တစ်ခု မလိုအပ်ပါ။

#### Python

မှ `solution/python`၎င်း၏
[တပ်ဆင်မှု လမ်းညွှန်ချက်များ](./solution/python/README.md)ကို လိုက်နာပြီးနောက် အောက်ပါအတိုင်း လုပ်ဆောင်ပါ-

```sh
python client.py
```

#### .NET

အနီးရှိ [server project](./solution/server/README.md)ကို build လုပ်ပြီးနောက်
မှ client ကို လုပ်ဆောင်ပါ `solution/dotnet`:

```sh
dotnet run
```

#### Java

ပထမဦးစွာ သင့် MCP server သည် `http://localhost:8080`ပေါ်တွင် လုပ်ဆောင်နေကြောင်း သေချာပါစေ။ ထို့နောက် client ကို လုပ်ဆောင်ပါ-

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

တနည်းအားဖြင့် solution folder တွင် ပေးထားသော client project အပြည့်အစုံကို လုပ်ဆောင်နိုင်သည်။ `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

မှ `solution/rust`၏
[Rust တပ်ဆင်မှုလမ်းညွှန်](./solution/rust/README.md)ကို လိုက်နာပြီးနောက် အောက်ပါအတိုင်း လုပ်ဆောင်ပါ-

```bash
cargo fmt
cargo run
```

## တာဝန်ပေးချက်

ဤတာဝန်ပေးချက်တွင် client ဖန်တီးရာ၌ သင်သင်ယူခဲ့သည့်အရာများကို အသုံးပြုပြီး ကိုယ်ပိုင် client တစ်ခုကို ဖန်တီးရမည်။

သင့် client code မှတစ်ဆင့် ခေါ်ယူအသုံးပြုနိုင်သည့် server တစ်ခုကို အောက်တွင် ပေးထားသည်။ ၎င်းကို ပိုမိုစိတ်ဝင်စားဖွယ်ဖြစ်စေရန် server တွင် လုပ်ဆောင်ချက်များ ထပ်ထည့်နိုင်မလား ကြည့်ပါ။

### TypeScript

တာဝန်ပေးချက်အတွက် ဤလက်ရှိ server ကို အသုံးပြုပါ။ အခြား tool တစ်ခု ထည့်ပြီး သတ်မှတ်ထားသော client ကို ထပ်တိုးကာ ၎င်းကို ခေါ်ယူပါ-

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

ထည့်သွင်းနည်းကို တရားဝင်ဥပမာများတွင် ကြည့်ပါ [prompts](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) နှင့် [resources](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

ထို့အပြင် ခေါ်ယူအသုံးပြုပုံကို သိရှိရန် ဤလင့်ခ်ကို ကြည့်ပါ [prompts နှင့် resources](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

ရှိ [ယခင်အပိုင်း](../../../../03-GettingStarted/01-first-server)တွင် Rust ဖြင့် ရိုးရှင်းသော MCP server တစ်ခု ဖန်တီးပုံကို သင်လေ့လာခဲ့သည်။ ၎င်းကို ဆက်လက်တည်ဆောက်နိုင်သကဲ့သို့ Rust အခြေပြု MCP server ဥပမာများအတွက် ဤလင့်ခ်ကိုလည်း ကြည့်နိုင်သည်- [MCP Server ဥပမာများ](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## ဖြေရှင်းချက်

ဖြေရှင်းချက်များပါဝင်သော **ဖိုလ်ဒါ** တွင် ဘာသာစကားအလိုက် client များ ပါဝင်သည်။ အချို့က
local server ကို စတင်လုပ်ဆောင်ပြီး Java client က သီးခြားလုပ်ဆောင်နေသော server နှင့် ချိတ်ဆက်သည်။
စွမ်းဆောင်ရည်များနှင့် တပ်ဆင်ပုံတို့ ကွဲပြားသည်။ သင့်ဘာသာစကားအတွက် README ကို လိုက်နာပါ။

### 📁 Solution ဖွဲ့စည်းပုံ

ရှိ [solution အညွှန်း](./solution/README.md)မှ ဘာသာစကားတစ်ခုကို ရွေးပါ။ Solution တစ်ခုစီတွင်
ကိုယ်ပိုင် project ဖိုင်များနှင့် တပ်ဆင်မှုလမ်းညွှန် ပါဝင်သည်။ `solution/server` directory
တွင် အပို .NET server တစ်ခု ပါဝင်သည်။

### 🚀 Solution တစ်ခုစီတွင် ပါဝင်သည့်အရာများ

ဘာသာစကားအလိုက် solution တစ်ခုစီတွင် project သို့မဟုတ် script တစ်ခုနှင့် README တစ်ခု ပါဝင်ပြီး
၎င်းတွင် တပ်ဆင်ပုံနှင့် လုပ်ဆောင်ပုံ လမ်းညွှန်ချက်များ ပါရှိသည်။

### 📖 Solution များကို အသုံးပြုခြင်း

မှီခိုရာများကို တပ်ဆင်ရန်၊ build လုပ်ရန်နှင့် လုပ်ဆောင်ရန် ရွေးချယ်ထားသော ဘာသာစကား၏ README ကို လိုက်နာပါ
client ကို။ **TypeScript ဥပမာ၏ ထွက်လာသည့်ရလဒ်** တွင် prompt object တစ်ခုနှင့် နှုတ်ဆက်စာတစ်ခု ပါဝင်သည်
template၊ resource စာသားနှင့် tool ရလဒ်။ ဥပမာ -

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

စာရွက်စာတမ်းအပြည့်အစုံနှင့် အဆင့်ဆင့်ညွှန်ကြားချက်များအတွက် ဤနေရာတွင် ကြည့်ပါ - **[📖 Solution စာရွက်စာတမ်း](./solution/README.md)**

## 🎯 ဥပမာအပြည့်အစုံ

သီးခြားအသုံးပြုနိုင်သော ဤဥပမာများသည် client လုပ်ဆောင်မှုအမျိုးမျိုးကို ပြသထားသည်။ ၎င်းတို့သည်
အားလုံးတွင် တူညီသော feature များကို မဖော်ဆောင်သလို တူညီသော transport ကိုလည်း အသုံးမပြုပါ။

### အသုံးပြုနိုင်သော ဥပမာအပြည့်အစုံများ

| ဘာသာစကား | ဖိုင် | ဖော်ပြချက် |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | Streamable HTTP ကို အသုံးပြုသည့် Java client |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | stdio transport ကို အသုံးပြုပြီး server ကို အလိုအလျောက် စတင်သည့် C# client |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | tools၊ resource နှင့် prompt တို့ကို ပြသထားသော TypeScript client |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | အသုံးပြုနိုင်သော tool အားလုံးကို စာရင်းပြုစုရန် pagination cursor များကို လိုက်နာသည့် Async Python client |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | အခုလက်ရှိ Tokio ကို async လုပ်ဆောင်မှုများအတွက် အသုံးပြုသော Rust client |

**၎င်းကို ဘာဖြင့် အစားထိုးခဲ့သလဲ:** ထပ်နေသော Rust စာရင်းသည်
legacy lifecycle နှင့် မရှိသော sibling server path ကို အသုံးပြုထားသောကြောင့် ဖယ်ရှားခဲ့သည်။ လုပ်ဆောင်နိုင်သော
[Rust solution](./solution/rust/README.md)ကို အသုံးပြုပါ၊ ၎င်းသည် modern discovery ကို ရွေးချယ်ထားသည်။
ဖယ်ရှားထားသော handshake အကြောင်းကို [2026-07-28 ပြောင်းလဲမှုမှတ်တမ်း](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
တွင် ကြည့်ပါ။

### ဥပမာအပြည့်အစုံများဖြင့် စတင်ခြင်း

1. **သင်နှစ်သက်သော ဘာသာစကားကို** အပေါ်ပါဇယားမှ ရွေးချယ်ပါ
2. **ဥပမာဖိုင်အပြည့်အစုံကို** အကောင်အထည်ဖော်ပုံတစ်ခုလုံးကို နားလည်ရန် လေ့လာပါ
3. **ဥပမာကို** အသုံးပြု၍ လုပ်ဆောင်ပါ [`complete_examples.md`](./complete_examples.md)
   သို့မဟုတ် Rust solution လမ်းညွှန်ကို အသုံးပြုပါ
4. **ဥပမာကို ပြင်ဆင်ပြီး တိုးချဲ့ပါ** သင့်သီးခြားအသုံးပြုမှုအခြေအနေအတွက်

ဤဥပမာများကို လုပ်ဆောင်ခြင်းနှင့် စိတ်ကြိုက်ပြင်ဆင်ခြင်းဆိုင်ရာ အသေးစိတ်စာရွက်စာတမ်းများအတွက် ဤနေရာတွင် ကြည့်ပါ - **[📖 ဥပမာအပြည့်အစုံများဆိုင်ရာ စာရွက်စာတမ်း](./complete_examples.md)**

### 💡 Solution နှင့် ဥပမာအပြည့်အစုံများ

| **Solution ဖိုလ်ဒါ** | **ဥပမာအပြည့်အစုံများ** |
|--------------------|--------------------- |
| build ဖိုင်များပါဝင်သော ပရောဂျက်ဖွဲ့စည်းပုံအပြည့်အစုံ | ဖိုင်တစ်ဖိုင်တည်းဖြင့် အကောင်အထည်ဖော်ထားမှုများ |
| မှီခိုမှုများပါဝင်ပြီး အသင့်လုပ်ဆောင်နိုင်သည် | အာရုံစိုက်ထားသော code ဥပမာများ |
| ဘာသာစကားအလိုက် ပရောဂျက် | လေ့လာရေးရည်ညွှန်းချက် |
| ဘာသာစကားအလိုက် ကိရိယာများ | ဘာသာစကားအမျိုးမျိုးကို နှိုင်းယှဉ်ခြင်း |

နည်းလမ်းနှစ်မျိုးစလုံးသည် အသုံးဝင်သည် - **solution ဖိုလ်ဒါကို** ပရောဂျက်အပြည့်အစုံများအတွက် အသုံးပြုပြီး **ဥပမာအပြည့်အစုံများကို** လေ့လာရေးနှင့် ကိုးကားအသုံးပြုရန် အသုံးပြုပါ။

## အဓိကမှတ်သားရမည့်အချက်များ

ဤအခန်းတွင် client များနှင့်ပတ်သက်၍ အဓိကမှတ်သားရမည့်အချက်များမှာ အောက်ပါအတိုင်းဖြစ်သည် -

- server ပေါ်ရှိ feature များကို ရှာဖွေဖော်ထုတ်ရန်နှင့် ခေါ်ယူအသုံးပြုရန် နှစ်မျိုးလုံး အသုံးပြုနိုင်သည်။
- client ကိုယ်တိုင် စတင်နေစဉ် server ကိုလည်း စတင်နိုင်သည် (ဤအခန်းတွင် ပြထားသကဲ့သို့) သို့သော် client များသည် လုပ်ဆောင်နေပြီးသား server များနှင့်လည်း ချိတ်ဆက်နိုင်သည်။
- ယခင်အခန်းတွင် ဖော်ပြခဲ့သည့် Inspector ကဲ့သို့သော အခြားရွေးချယ်စရာများနှင့်အတူ server ၏ စွမ်းဆောင်ရည်များကို စမ်းသပ်ကြည့်ရန် အလွန်ကောင်းသော နည်းလမ်းဖြစ်သည်။

## နားလည်မှုကို စစ်ဆေးပါ

tool တစ်ခုကို မခေါ်မီ tool များကို ဘာကြောင့် စာရင်းပြုစုသင့်သနည်း။ စာရင်းက client ကို မည်သည့် tool များ
အသုံးပြုနိုင်ကြောင်းနှင့် tool တစ်ခုစီက မည်သည့် input ကို မျှော်လင့်ကြောင်း ပြောပြသည်။

## အပိုအရင်းအမြစ်များ

- [MCP တွင် client များတည်ဆောက်ခြင်း](https://modelcontextprotocol.io/quickstart/client)

## နမူနာများ

- [Java Calculator](../samples/java/calculator/README.md)
- [.NET Calculator](../../../../03-GettingStarted/samples/csharp)
- [JavaScript Calculator](../samples/javascript/README.md)
- [TypeScript Calculator](../samples/typescript/README.md)
- [Python Calculator](../../../../03-GettingStarted/samples/python)
- [Rust Calculator](../../../../03-GettingStarted/samples/rust)

## နောက်တစ်ဆင့်

- နောက်တစ်ခု - [LLM ဖြင့် client တစ်ခုဖန်တီးခြင်း](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->