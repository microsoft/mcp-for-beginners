# LLM ဖြင့် client တစ်ခုဖန်တီးခြင်း

ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**အဆင့်:** အစပြုသူ။ **ခန့်မှန်းကြာချိန်:** မိနစ် ၄၅–၉၀၊ စနစ်ထည့်သွင်းချိန် မပါဝင်
နှင့် service စတင်ပြင်ဆင်ချိန်။ **ကြိုတင်လိုအပ်ချက်:** [client တစ်ခုဖန်တီးရန်](../02-client/README.md).
အချို့ဥပမာများတွင် ပြင်ပ model service နှင့် အထောက်အထားအချက်အလက်များ လိုအပ်သည်။

**လမ်းညွှန်:** [ယခင်: client တစ်ခုဖန်တီးရန်](../02-client/README.md) |
[နောက်တစ်ခု: VS Code](../04-vscode/README.md).

> [!NOTE]
> Java client ဥပမာများသည် Streamable HTTP မှတစ်ဆင့် ချိတ်ဆက်သည်၊
> `http://127.0.0.1:8080/mcp`။ Java calculator server သည် MCP ကို
> `2026-07-28` ခေတ်မီ discovery မှတစ်ဆင့်၊ legacy fallback မပါဘဲ ညှိနှိုင်းချိတ်ဆက်သည်။

ယခုအချိန်အထိ server တစ်ခုနှင့် ၎င်းကို တိုက်ရိုက်ခေါ်ဆိုသည့် client တစ်ခုကို ဖန်တီးခဲ့ပြီးဖြစ်သည်။ ဤ
သင်ခန်းစာတွင် client ထဲသို့ ကြီးမားသော ဘာသာစကားမော်ဒယ်တစ်ခု (LLM) ကို ထည့်သွင်းမည်။ မော်ဒယ်သည်
သဘာဝဘာသာစကားဖြင့် တောင်းဆိုချက်ကို အဓိပ္ပာယ်ဖော်ပြီး MCP tool တစ်ခုကို အကြံပြုနိုင်သည်။ ထို့နောက် client က
ထို tool ခေါ်ဆိုမှုကို server သို့ ပို့ပေးသည်။ ဘေးထွက်သက်ရောက်မှုရှိသော
လုပ်ဆောင်ချက်များကို ခွင့်ပြုမပေးမီ tool ခေါ်ဆိုမှုများကို စစ်ဆေးပါ။ Python၊ TypeScript၊ .NET၊ Java နှင့် Rust
ဖြေရှင်းချက်များတွင် အတည်ပြုချက်တောင်းခံသည်။ ဤလေ့ကျင့်ခန်းအတွက် ယုံကြည်စိတ်ချရပြီး ပျက်စီးမှုမဖြစ်စေသော tool များကိုသာ အသုံးပြုပါ။
အောက်ပါသင်ကြားရေးအပိုင်းအားလုံးတွင် ဤအတည်ပြုချက်စစ်ဆေးမှုများ ပါဝင်သည်မဟုတ်ပါ။ ကာကွယ်မှုမပါသော အပိုင်းကို ကူးယူမည့်အစား
လင့်ခ်ချိတ်ထားသော ပြည့်စုံသည့်ဖြေရှင်းချက်များကို အသုံးပြုပါ။
Prompt များ၊ tool သတ်မှတ်ချက်များနှင့် ဥပမာအချို့တွင် tool ရလဒ်များကိုပါ
model ပံ့ပိုးသူထံ ပေးပို့သည်။ အရေးကြီးသော အချက်အလက်များကို မသုံးပါနှင့်၊ ၎င်း၏ စည်းကမ်းချက်များနှင့် ကုန်ကျစရိတ်များကို စစ်ဆေးပါ။

## ခြုံငုံသုံးသပ်ချက်

client က server tool များကို model ထံ မည်သို့ပေးအပ်ပြီး အကြံပြုထားသော
tool ခေါ်ဆိုမှုကို မည်သို့ကိုင်တွယ်သည်ကို လေ့လာပါ။

## သင်ယူရမည့်ရည်မှန်းချက်များ

ဤသင်ခန်းစာပြီးဆုံးသောအခါ သင်သည် အောက်ပါတို့ကို လုပ်ဆောင်နိုင်မည်ဖြစ်သည်။

- LLM ပါဝင်သော client တစ်ခုကို ဖန်တီးခြင်း။
- LLM ကို အသုံးပြု၍ MCP server နှင့် ချောမွေ့စွာ အပြန်အလှန်လုပ်ဆောင်ခြင်း။
- client ဘက်တွင် အသုံးပြုသူအတွေ့အကြုံ ပိုမိုကောင်းမွန်စေခြင်း။

## လုပ်ဆောင်ပုံ

client သည် server နှင့် အောက်ပါအတိုင်း အပြန်အလှန်လုပ်ဆောင်မည်။

1. server သို့ ချိတ်ဆက်ပြီး ၎င်း၏ tool များနှင့် ထည့်သွင်းမှု schema များကို စာရင်းပြုစုပါ။
1. အသုံးပြုသူတောင်းဆိုချက်နှင့် tool သတ်မှတ်ချက်များကို model ထံ ပေးပို့ပါ။
1. model က tool ခေါ်ဆိုရန် အကြံပြုပါက ထိုခေါ်ဆိုမှုကို server သို့ ပို့ပါ။
1. server မှ ပြန်လာသော ရလဒ်ကို စစ်ဆေးပါ။

## လေ့ကျင့်ခန်း: LLM ဖြင့် client တစ်ခုဖန်တီးခြင်း

ဤလေ့ကျင့်ခန်းတွင် client ထဲသို့ LLM ထည့်သွင်းနည်းကို လေ့လာပါမည်။
ဘာသာစကားတစ်ခုကို ရွေးချယ်ပြီး မှီခိုမှုများ၊
command များ၊ မျှော်မှန်းရလဒ်နှင့် ပြဿနာဖြေရှင်းနည်းများအတွက် ၎င်းနှင့်ချိတ်ထားသော ဖြေရှင်းချက်လမ်းညွှန်ကို လိုက်နာပါ။ အောက်ပါ code အပိုင်းများသည်
အဆင့်တစ်ခုစီကို ရှင်းပြထားခြင်းဖြစ်ပြီး ၎င်းတို့အားလုံးကို တစ်ခုတည်းသီးခြားလုပ်ဆောင်နိုင်သော ပရိုဂရမ်များဟု မဆိုလိုပါ။

### သင်၏ model ပံ့ပိုးသူကို ပြင်ဆင်သတ်မှတ်ပါ

TypeScript၊ .NET နှင့် Rust ဥပမာများသည် Microsoft Foundry ကို အသုံးပြုသည်။
[Python ဥပမာ](./solution/python/README.md) သည် OpenAI နှင့် ကိုက်ညီသော
ပံ့ပိုးသူကို အသုံးပြုပြီး အောက်ပါ Java ဥပမာသည် MiniMax ကို အသုံးပြုသည်။ သင်ရွေးထားသော ဘာသာစကားအတွက် လိုအပ်သည့်
ပံ့ပိုးသူကိုသာ ပြင်ဆင်သတ်မှတ်ပါ။

TypeScript၊ .NET သို့မဟုတ် Rust အတွက် Microsoft Foundry အရင်းအမြစ်တစ်ခု ဖန်တီးပါ၊
ထို့နောက် အသုံးပြုနိုင်သည့် model တစ်ခုကို ဥပမာအနေဖြင့် `gpt-5.1`အဖြစ် deploy လုပ်ပြီး ဤပတ်ဝန်းကျင်ပြောင်းလဲကိန်းများကို သတ်မှတ်ပါ။

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

API ခေါ်ဆိုမှုများတွင် deployment အမည်ကို အသုံးပြုပါ။ ၎င်းသည် အောက်ခံ model
အမည်နှင့် ကွဲပြားနိုင်သည်။ model ရွေးချယ်မီ
[Microsoft Foundry model အနားပေးအစီအစဉ်](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
ကို စစ်ဆေးပါ။

GitHub Models ကို 2026 ခုနှစ်၊ ဇူလိုင်လ 30 ရက်တွင် ရပ်ဆိုင်းခဲ့သည်။

### -1- server သို့ ချိတ်ဆက်ခြင်း

ဦးစွာ ကျွန်ုပ်တို့၏ client ကို ဖန်တီးကြပါစို့။

#### TypeScript

ကို အသုံးပြုပါ [လုပ်ဆောင်နိုင်သော TypeScript ဖြေရှင်းချက်](solution/typescript/README.md) ကို Node.js 26.14.0 ဖြင့် အသုံးပြုပါ။ ၎င်းတွင် `@modelcontextprotocol/client@2.4.0` ပါဝင်ပြီး ခေတ်မီ discovery ကို သတ်မှတ်အသုံးပြုထားသည်။

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

ကို အသုံးပြုပါ [Python ဖြေရှင်းချက်လမ်းညွှန်](./solution/python/README.md) ကို အသုံးပြု၍
မှီခိုမှုများကို ထည့်သွင်းပါ၊ ပံ့ပိုးသူကို ပြင်ဆင်သတ်မှတ်ပါ၊ ပြည့်စုံသော client ကို လုပ်ဆောင်ပါ။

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

အထက်ပါ code တွင် ကျွန်ုပ်တို့ လုပ်ဆောင်ခဲ့သည်များမှာ-

- MCP အတွက် လိုအပ်သော library များကို တင်သွင်းခဲ့သည်
- client တစ်ခု ဖန်တီးခဲ့သည်

#### .NET

ကို အသုံးပြုပါ [.NET ဖြေရှင်းချက်လမ်းညွှန်](./solution/dotnet/README.md) ကို အသုံးပြု၍ ဥပမာကို မလုပ်ဆောင်မီ
server နှင့် client ကို build လုပ်ပါ။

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

တွင် ဖော်ပြထားသည့်အတိုင်း calculator server ကို စတင်ပါ
[Java ဖြေရှင်းချက်လမ်းညွှန်](./solution/java/README.md).

ဦးစွာ သင်၏ `pom.xml` ဖိုင်ထဲသို့ LangChain4j မှီခိုမှုများကို ထည့်ရန် လိုအပ်သည်။ MCP ပေါင်းစည်းမှုနှင့် OpenAI နှင့် ကိုက်ညီသော MiniMax API ကို အသုံးပြုနိုင်ရန် အောက်ပါမှီခိုမှုများကို ထည့်ပါ။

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

သင်၏ MiniMax API key ကို သတ်မှတ်ပါ။ endpoint နှင့် model ကိုလည်း ရွေးချယ်သတ်မှတ်နိုင်သည်။
မူရင်း model သည် `MiniMax-M3.1-Flash`ဖြစ်သည်။ အခြား `MiniMax-M3` လက်ရှိအသုံးပြုနေသော model အတွက်
ကို အသုံးပြုပါ။ သတ်မှတ်ထားသော legacy သို့မဟုတ် စိတ်ကြိုက် `MINIMAX_MODEL_ID` တန်ဖိုးများကို
မပြောင်းလဲဘဲ ပေးပို့သည်။ ရရှိနိုင်မှုသည် သင်၏ endpoint ပေါ် မူတည်သည်။ `OPENAI_BASE_URL`
ကို မသတ်မှတ်ထားပါက `MINIMAX_REGION` သည် `global_en` နှင့် `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

ဒေသအလိုက် endpoint ကို ရွေးရန်၊ `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

ထို့နောက် သင်၏ Java client class ကို ဖန်တီးပါ။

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

အထက်ပါ code တွင် ကျွန်ုပ်တို့ လုပ်ဆောင်ခဲ့သည်များမှာ-

- **LangChain4j မှီခိုမှုများကို ထည့်သွင်းခဲ့သည်**: MCP ပေါင်းစည်းမှုနှင့် OpenAI နှင့် ကိုက်ညီသော MiniMax API အတွက် လိုအပ်သည်
- **LangChain4j library များကို တင်သွင်းခဲ့သည်**: MCP ပေါင်းစည်းမှုနှင့် OpenAI chat model လုပ်ဆောင်ချက်အတွက်
- **တစ်ခု ဖန်တီးခဲ့သည် `ChatModel`**: သင်၏ MiniMax API key၊ endpoint နှင့် ပံ့ပိုးထားသော model ID ကို အသုံးပြုရန် ပြင်ဆင်သတ်မှတ်ထားသည်
- **HTTP သယ်ယူပို့ဆောင်ရေးကို စနစ်ထည့်သွင်းခဲ့သည်**: ဤနေရာရှိ MCP server သို့ ချိတ်ဆက်ပါ `http://127.0.0.1:8080/mcp` Streamable HTTP ကို အသုံးပြု၍။
- **MCP client တစ်ခု ဖန်တီးခဲ့သည်**: ၎င်းသည် server နှင့် ဆက်သွယ်မှုကို ကိုင်တွယ်မည်
- **LangChain4j ၏ အသင့်ပါ MCP ပံ့ပိုးမှုကို အသုံးပြုခဲ့သည်**: ၎င်းသည် LLM များနှင့် MCP server များအကြား ပေါင်းစည်းမှုကို ပိုမိုလွယ်ကူစေသည်

#### Rust

စစ်ဆေးပြီး ထည့်သွင်းထားသော [Rust ဖြေရှင်းချက်](./solution/rust/README.md) သည်
[ပထမဆုံး server Rust နမူနာကို](../01-first-server/solution/rust/README.md) ကလေးလုပ်ငန်းစဉ်တစ်ခု
အဖြစ် စတင်သည်။ ၎င်း၏ ပရောဂျက်တွင် ဤမှီခိုမှုများ ပါရှိပြီးဖြစ်သည်။

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> OpenAI အတွက် တရားဝင် Rust library မရှိသော်လည်း `async-openai` crate သည် [အသိုင်းအဝိုင်းက ထိန်းသိမ်းထားသော library](https://docs.rs/async-openai/latest/async_openai/) ဖြစ်ပြီး အများအားဖြင့် အသုံးပြုကြသည်။

ကို ဖွင့်ပြီး `src/main.rs` ဖိုင်၏ အကြောင်းအရာကို အောက်ပါ code ဖြင့် အစားထိုးပါ။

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

ဤ code သည် MCP server တစ်ခုနှင့်
LLM အပြန်အလှန်လုပ်ဆောင်မှုများအတွက် Microsoft Foundry model deployment တစ်ခုသို့ ချိတ်ဆက်မည့် Rust application ကို စနစ်ထည့်သွင်းပေးသည်။

> [!IMPORTANT]
> သတ်မှတ်ပါ `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`နှင့်
> `AZURE_OPENAI_DEPLOYMENT` တို့ကို application မလုပ်ဆောင်မီ။

ကောင်းပါပြီ၊ နောက်တစ်ဆင့်မှာ server ၏ လုပ်ဆောင်နိုင်စွမ်းများကို စာရင်းပြုစုကြပါစို့။

### -2- server ၏ လုပ်ဆောင်နိုင်စွမ်းများကို စာရင်းပြုစုခြင်း

ယခု server သို့ ချိတ်ဆက်ပြီး ၎င်း၏ လုပ်ဆောင်နိုင်စွမ်းများကို မေးမြန်းပါမည်။

#### Typescript

tool schema အပြည့်အစုံကို ရယူပါ။ ၎င်းတို့၏ `properties` တစ်ခုတည်းကိုသာ model ထံ မပို့ပါနှင့်။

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

ကျွန်ုပ်တို့ ထည့်သွင်းခဲ့သည်များမှာ-

- resource များနှင့် tool များကို စာရင်းပြုစုကာ ၎င်းတို့ကို ထုတ်ပြခဲ့သည်။ tool များအတွက်လည်း `input_schema` (tool ၏ `inputSchema` ကို MCP protocol တွင် စာရင်းပြုစုခဲ့ပြီး) ၎င်းကို နောက်ပိုင်းတွင် အသုံးပြုမည်။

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

အထက်ပါ code တွင် ကျွန်ုပ်တို့ လုပ်ဆောင်ခဲ့သည်များမှာ-

- MCP Server တွင် ရရှိနိုင်သော tool များကို စာရင်းပြုစုခဲ့သည်
- tool တစ်ခုစီအတွက် အမည်၊ ဖော်ပြချက်နှင့် ၎င်း၏ schema ကို စာရင်းပြုစုခဲ့သည်။ နောက်ဆုံးအရာကို မကြာမီ tool များခေါ်ဆိုရာတွင် အသုံးပြုမည်။

#### Java

ဤသင်ကြားရေးအပိုင်းတွင် အတည်ပြုချက် မတောင်းခံပါ။
[Java ဖြေရှင်းချက်](./solution/java/README.md) သည် ပံ့ပိုးသူကို wrapper ဖြင့် ပတ်ထားပြီး
model က အကြံပြုထားသော tool ကို မလုပ်ဆောင်မီ အတည်ပြုချက်တောင်းခံစေသည်။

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

အထက်ပါ code တွင် ကျွန်ုပ်တို့ လုပ်ဆောင်ခဲ့သည်များမှာ-

- တစ်ခု ဖန်တီးခဲ့သည် `McpToolProvider` ၎င်းသည် MCP server မှ tool အားလုံးကို အလိုအလျောက် ရှာဖွေပြီး မှတ်ပုံတင်ပေးသည်
- tool ပံ့ပိုးသူသည် MCP tool schema များနှင့် LangChain4j ၏ tool ပုံစံအကြား ပြောင်းလဲမှုကို အတွင်းပိုင်း၌ ကိုင်တွယ်ပေးသည်
- ဤနည်းလမ်းသည် tool များကို ကိုယ်တိုင်စာရင်းပြုစုခြင်းနှင့် ပြောင်းလဲခြင်းလုပ်ငန်းစဉ်ကို ဖယ်ရှားပေးသည်

#### Rust

MCP server မှ tool များကို ရယူရာတွင် `list_tools` method ကို အသုံးပြုသည်။ သင်၏ `main` function တွင် MCP client ကို စနစ်ထည့်သွင်းပြီးနောက် အောက်ပါ code ကို ထည့်ပါ။

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -3- server လုပ်ဆောင်နိုင်စွမ်းများကို LLM tool များအဖြစ် ပြောင်းလဲခြင်း

server ၏ လုပ်ဆောင်နိုင်စွမ်းများကို စာရင်းပြုစုပြီးနောက် နောက်တစ်ဆင့်မှာ LLM နားလည်နိုင်သော ပုံစံအဖြစ် ပြောင်းလဲရန် ဖြစ်သည်။ ထိုသို့ပြုလုပ်ပြီးလျှင် ဤလုပ်ဆောင်နိုင်စွမ်းများကို LLM ထံ tool များအဖြစ် ပေးနိုင်သည်။

#### TypeScript

MCP အပြည့်အစုံကို ပေးပို့ပါ `inputSchema` model function ၏ `parameters`အဖြစ်။ `type`, `properties`, `required`နှင့် အတွင်းထပ်ဆင့် ကန့်သတ်ချက်များကို မပျောက်မပျက် ထိန်းသိမ်းပါ။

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

1. ဦးစွာ အောက်ပါ converter function ကို ဖန်တီးကြပါစို့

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

    အထက်ပါ function တွင် `convert_to_llm_tools` MCP tool တုံ့ပြန်ချက်ကို LLM နားလည်နိုင်သော ပုံစံသို့ ပြောင်းလဲပေးသည်။

2. ထို့နောက် ဤ function ကို အသုံးချရန် ကျွန်ုပ်တို့၏ client code ကို အောက်ပါအတိုင်း ပြင်ဆင်ကြပါစို့။

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    ဤနေရာတွင် ကျွန်ုပ်တို့သည် `convert_to_llm_tool` ကို ခေါ်ဆို၍ MCP tool တုံ့ပြန်ချက်ကို နောက်ပိုင်းတွင် LLM ထံ ပေးနိုင်သော ပုံစံသို့ ပြောင်းလဲနေသည်။

#### .NET

1. MCP tool တုံ့ပြန်ချက်ကို LLM နားလည်နိုင်သော ပုံစံသို့ ပြောင်းလဲရန် code ထည့်ကြပါစို့

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

အထက်ပါ code တွင် ကျွန်ုပ်တို့ လုပ်ဆောင်ခဲ့သည်များမှာ-

- function တစ်ခုကို ဖန်တီးခဲ့သည် `ConvertFrom` ၎င်းသည် အမည်၊ ဖော်ပြချက်နှင့် ထည့်သွင်းမှု schema ကို လက်ခံသည်။
- OpenAI `ChatTool` တစ်ခုကို MCP tool ၏ JSON schema မှ ဖန်တီးခဲ့သည်။

2. အထက်ပါ function ကို အသုံးချနိုင်ရန် ရှိပြီးသား code အချို့ကို မည်သို့ပြင်ဆင်နိုင်သည်ကို ကြည့်ကြပါစို့။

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

အထက်ပါ code တွင် ကျွန်ုပ်တို့ လုပ်ဆောင်ခဲ့သည်များမှာ-

- MCP tool တုံ့ပြန်ချက်ကို LLM tool အဖြစ် ပြောင်းလဲရန် function ကို ပြင်ဆင်ပါ။ ထည့်သွင်းထားသော code ကို အလေးပေးဖော်ပြကြပါစို့-

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

အပြည့်အစုံကို ပေးပို့ပါ `Tool.JsonSchema` သို့ `ConvertFrom`အပါအဝင် `type`, `properties`နှင့် `required`ကိုသာ ပေးပို့ပါက `properties` စစ်ဆေးအတည်ပြုမှု ကန့်သတ်ချက်များ ပျောက်ဆုံးသွားမည်။ local model fixture သည် ဤ schema အပြည့်အစုံကို စစ်ဆေးအတည်ပြုသည်။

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

အထက်ပါ code တွင် ကျွန်ုပ်တို့ လုပ်ဆောင်ခဲ့သည်များမှာ-

- ရိုးရှင်းသော `Bot` သဘာဝဘာသာစကားဖြင့် အပြန်အလှန်ဆက်သွယ်ရန် interface ကို သတ်မှတ်ခဲ့သည်
- LangChain4j ၏ `AiServices` ကို အသုံးပြု၍ LLM ကို MCP tool ပံ့ပိုးသူနှင့် အလိုအလျောက် ချိတ်ဆက်ပေးခဲ့သည်
- framework သည် tool schema ပြောင်းလဲခြင်းနှင့် function ခေါ်ဆိုခြင်းတို့ကို နောက်ကွယ်တွင် အလိုအလျောက် ကိုင်တွယ်ပေးသည်
- ဤနည်းလမ်းသည် tool များကို ကိုယ်တိုင်ပြောင်းလဲရန် မလိုအပ်စေပါ။ MCP tool များကို LLM နှင့် ကိုက်ညီသော ပုံစံသို့ ပြောင်းလဲခြင်း၏ ရှုပ်ထွေးမှုအားလုံးကို LangChain4j က ကိုင်တွယ်ပေးသည်

#### Rust

MCP tool တုံ့ပြန်ချက်ကို LLM နားလည်နိုင်သော ပုံစံသို့ ပြောင်းလဲရန် tool စာရင်းကို ပုံစံချသည့် helper function တစ်ခု ထည့်ပါမည်။ အောက်ပါ code ကို သင်၏ `main.rs` ဖိုင်ထဲရှိ `main` function အောက်တွင် ထည့်ပါ။ LLM ထံ တောင်းဆိုမှုများ ပြုလုပ်သောအခါ ၎င်းကို ခေါ်ဆိုမည်။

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

ကောင်းပါပြီ၊ အသုံးပြုသူတောင်းဆိုချက်များကို ကိုင်တွယ်ရန် ကျွန်ုပ်တို့ မပြင်ဆင်ရသေးပါ။ ထို့ကြောင့် နောက်တစ်ဆင့်တွင် ၎င်းကို ဆက်လက်လုပ်ဆောင်ကြပါစို့။

### -4- အသုံးပြုသူ prompt တောင်းဆိုချက်ကို ကိုင်တွယ်ခြင်း

code ၏ ဤအပိုင်းတွင် အသုံးပြုသူတောင်းဆိုချက်များကို ကိုင်တွယ်ပါမည်။

#### TypeScript

ဤ [TypeScript ဖြေရှင်းချက်](./solution/typescript/README.md) သည် model မှပေးသော argument များကို စစ်ဆေးပြီး ခွင့်ပြုချက်တောင်းခံသည်။ အောက်ပါသင်ကြားရေးအပိုင်းသည်
ခွင့်ပြုချက်မတောင်းဘဲ tool များကို ခေါ်ဆိုသည်။ ဘေးထွက်သက်ရောက်မှုရှိသော tool များနှင့် ၎င်းကို မသုံးပါနှင့်။
local model fixture အတွက်
`npm test` ကို လုပ်ဆောင်ပါ။ Azure OpenAI ကို တိုက်ရိုက်ခေါ်ဆိုရန်
အထောက်အထားအချက်အလက်များ လိုအပ်ပြီး ဤစမ်းသပ်မှုတွင် မပါဝင်ပါ။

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

1. LLM ကို ခေါ်ဆိုရန် လိုအပ်သော import အချို့ကို ထည့်ကြပါစို့

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. ထို့နောက် LLM ကို ခေါ်ဆိုမည့် function ကို ထည့်ကြပါစို့။ ဤသင်ကြားရေးအပိုင်းသည်
    ခေါ်ဆိုမှုများကို အလိုအလျောက် လုပ်ဆောင်သည်။
    [Python ဖြေရှင်းချက်](./solution/python/README.md) တွင်မူ အတည်ပြုချက်လိုအပ်သည်။
    ဤဥပမာတွင်
    အသုံးပြုနိုင်သော `gpt-5.1` model ကို အသုံးပြုထားသည်။ model ရွေးချယ်ရာတွင်
    [Microsoft Foundry model အနားပေးအစီအစဉ်](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    ကို စစ်ဆေးပါ။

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

    အထက်ပါ code တွင် ကျွန်ုပ်တို့ လုပ်ဆောင်ခဲ့သည်များမှာ-

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. နောက်ဆုံးအဆင့်အနေနဲ့ ပင်မကုဒ်ကို အပ်ဒိတ်လုပ်ကြရအောင်။

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    အဲဒါဆို နောက်ဆုံးအဆင့်ပါပဲ။ အထက်ပါကုဒ်မှာ ကျွန်ုပ်တို့ လုပ်ဆောင်ထားတာတွေက-

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

အောက်ပါ သင်ကြားရေးအပိုင်းများသည် အကြံပြုထားသော ကိရိယာများကို အတည်ပြုချက်မယူဘဲ လုပ်ဆောင်သည်။
အသုံးပြုပြီး [.NET ဖြေရှင်းချက်](./solution/dotnet/README.md) ပြန်လည်သုံးသပ်ပြီး အတည်ပြုရန်
မလုပ်ဆောင်မီ ကိရိယာအမည်နှင့် အကြောင်းပြချက်များကို

1. LLM ထံသို့ prompt တောင်းဆိုမှု ပြုလုပ်ပုံအတွက် ကုဒ်အချို့ကို ကြည့်ကြရအောင်။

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

    အထက်ပါကုဒ်မှာ ကျွန်ုပ်တို့ လုပ်ဆောင်ထားတာတွေက-

    - Fetched tools from the MCP server, `var tools = await GetMcpTools()`.
    - Defined a user prompt `userMessage`.
    - Constructor an options object specifying model and tools.
    - Made a request towards the LLM.

2. နောက်ဆုံးအဆင့်တစ်ခုအနေနဲ့ LLM က function တစ်ခုကို ခေါ်သင့်တယ်လို့ ထင်သလား ကြည့်ကြရအောင်။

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

    အထက်ပါကုဒ်မှာ ကျွန်ုပ်တို့ လုပ်ဆောင်ထားတာတွေက-

    - Looped through a list of function calls.
    - For each tool call, parse out name and arguments and call the tool on the MCP server using the MCP client. Finally we print the results.

ကုဒ်တစ်ခုလုံးကို အောက်မှာ ဖော်ပြထားပါတယ်-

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

အထက်ပါကုဒ်မှာ ကျွန်ုပ်တို့ လုပ်ဆောင်ထားတာတွေက-

- MCP ဆာဗာကိရိယာများနှင့် အပြန်အလှန်ဆက်သွယ်ရန် ရိုးရှင်းသော သဘာဝဘာသာစကား prompt များကို အသုံးပြုခဲ့သည်
- LangChain4j framework သည် အောက်ပါတို့ကို အလိုအလျောက် ကိုင်တွယ်ပေးသည်-
  - လိုအပ်သည့်အခါ အသုံးပြုသူ၏ prompt များကို ကိရိယာခေါ်ဆိုမှုများအဖြစ် ပြောင်းလဲခြင်း
  - LLM ၏ ဆုံးဖြတ်ချက်အပေါ် အခြေခံ၍ သင့်လျော်သော MCP ကိရိယာများကို ခေါ်ဆိုခြင်း
  - LLM နှင့် MCP ဆာဗာတို့အကြား စကားဝိုင်းစီးဆင်းမှုကို စီမံခန့်ခွဲခြင်း
- အဆိုပါ `bot.chat()` သည် MCP ကိရိယာများကို လုပ်ဆောင်ရာမှ ရရှိသောရလဒ်များ ပါဝင်နိုင်သည့် သဘာဝဘာသာစကားဖြင့် တုံ့ပြန်ချက်များကို ပြန်ပေးသည်
- ဤနည်းလမ်းကြောင့် အသုံးပြုသူများသည် နောက်ခံရှိ MCP အကောင်အထည်ဖော်မှုကို သိရှိနေရန် မလိုဘဲ ချောမွေ့သော အသုံးပြုသူအတွေ့အကြုံကို ရရှိစေသည်

ပါဝင်သော client အပြည့်အစုံအတွက် `Bot` interface ကို ကြည့်ရှုရန်
[Java ဖြေရှင်းချက်လမ်းညွှန်](./solution/java/README.md).

#### Rust

အလုပ်အများစုကို လုပ်ဆောင်သည့်နေရာမှာ ဤနေရာဖြစ်သည်။ ဦးစွာ အသုံးပြုသူ၏ prompt ဖြင့် LLM ကို ခေါ်ဆိုပြီး၊ ထို့နောက် မည်သည့်ကိရိယာများကို ခေါ်ဆိုရန် လိုအပ်သလဲဆိုတာ သိနိုင်ရန် တုံ့ပြန်ချက်ကို စီမံဆောင်ရွက်ပါမည်။ လိုအပ်ပါက ထိုကိရိယာများကို ခေါ်ဆိုပြီး နောက်ထပ် ကိရိယာခေါ်ဆိုမှုများ မလိုအပ်တော့ဘဲ နောက်ဆုံးတုံ့ပြန်ချက် ရရှိသည်အထိ LLM နှင့် စကားဝိုင်းကို ဆက်လက်လုပ်ဆောင်ပါမည်။

အောက်ပါ သင်ကြားရေးအပိုင်းသည် အကြံပြုထားသော ကိရိယာများကို အတည်ပြုချက်မယူဘဲ လုပ်ဆောင်သည်။
အသုံးပြုပြီး [Rust ဖြေရှင်းချက်](./solution/rust/README.md) ပြန်လည်သုံးသပ်ပြီး အတည်ပြုရန်
မလုပ်ဆောင်မီ ကိရိယာအမည်နှင့် အကြောင်းပြချက်များကို

သင့် `main.rs` ဖိုင်-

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

ဤ function သည် LLM client၊ မက်ဆေ့ချ်စာရင်းတစ်ခု (အသုံးပြုသူ၏ prompt အပါအဝင်)၊ MCP ဆာဗာမှ ကိရိယာများကို လက်ခံရယူပြီး LLM ထံသို့ တောင်းဆိုချက်တစ်ခု ပေးပို့ကာ တုံ့ပြန်ချက်ကို ပြန်ပေးသည်။

LLM ထံမှ ရရှိသော တုံ့ပြန်ချက်တွင် `choices`များပါဝင်မည်။ ရလဒ်ကို စီမံဆောင်ရွက်ပြီး မည်သည့် `tool_calls` များ ရှိနေသလဲဆိုတာ စစ်ဆေးရန် လိုအပ်သည်။ ဤအချက်က သတ်မှတ်ထားသော ကိရိယာတစ်ခုကို အကြောင်းပြချက်များနှင့်အတူ ခေါ်ဆိုရန် LLM က တောင်းဆိုနေကြောင်း ကျွန်ုပ်တို့ကို သိစေသည်။ LLM တုံ့ပြန်ချက်ကို ကိုင်တွယ်ရန် အောက်ပါကုဒ်ကို သင့် `main.rs` ဖိုင်၏ အောက်ဆုံးတွင် ထည့်ပြီး function တစ်ခု သတ်မှတ်ပါ-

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

အကယ်၍ `tool_calls` များ ရှိပါက၊ ၎င်းသည် ကိရိယာဆိုင်ရာ အချက်အလက်များကို ထုတ်ယူပြီး ကိရိယာတောင်းဆိုချက်ဖြင့် MCP ဆာဗာကို ခေါ်ကာ ရလဒ်များကို စကားဝိုင်းမက်ဆေ့ချ်များထဲသို့ ထည့်သွင်းသည်။ ထို့နောက် LLM နှင့် စကားဝိုင်းကို ဆက်လက်လုပ်ဆောင်ပြီး assistant ၏ တုံ့ပြန်ချက်နှင့် ကိရိယာခေါ်ဆိုမှုရလဒ်များဖြင့် မက်ဆေ့ချ်များကို အပ်ဒိတ်လုပ်သည်။

MCP ခေါ်ဆိုမှုများအတွက် LLM က ပြန်ပေးသည့် ကိရိယာခေါ်ဆိုမှုဆိုင်ရာ အချက်အလက်များကို ထုတ်ယူရန်၊ ခေါ်ဆိုမှုလုပ်ဆောင်ရန် လိုအပ်သမျှကို ထုတ်ယူပေးမည့် အကူအညီပေး function တစ်ခု ထပ်ထည့်ပါမည်။ အောက်ပါကုဒ်ကို သင့် `main.rs` ဖိုင်၏ အောက်ဆုံးတွင် ထည့်ပါ-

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

အစိတ်အပိုင်းအားလုံး အဆင်သင့်ဖြစ်ပြီဖြစ်၍ ယခုအခါ အသုံးပြုသူ၏ ကနဦး prompt ကို ကိုင်တွယ်ပြီး LLM ကို ခေါ်ဆိုနိုင်ပါပြီ။ သင့် `main` function တွင် အောက်ပါကုဒ်ကို ထည့်ပါ-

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

ဤနည်းဖြင့် ဂဏန်းနှစ်ခု၏ ပေါင်းလဒ်ကို မေးမြန်းသည့် အသုံးပြုသူ၏ ကနဦး prompt ဖြင့် LLM ကို မေးမြန်းပြီး တုံ့ပြန်ချက်ကို စီမံဆောင်ရွက်ကာ ကိရိယာခေါ်ဆိုမှုများကို လိုအပ်သလို ကိုင်တွယ်ပေးမည်ဖြစ်သည်။

ကောင်းပါတယ်၊ သင် လုပ်နိုင်ခဲ့ပြီ။!

## လေ့ကျင့်ခန်း

လေ့ကျင့်ခန်းမှ ကုဒ်ကိုယူပြီး ကိရိယာအချို့ ထပ်ထည့်ကာ ဆာဗာကို တိုးချဲ့တည်ဆောက်ပါ။ ထို့နောက် လေ့ကျင့်ခန်းထဲကအတိုင်း LLM ပါဝင်သည့် client တစ်ခုဖန်တီးပြီး prompt အမျိုးမျိုးဖြင့် စမ်းသပ်ကာ ဆာဗာကိရိယာအားလုံးကို လိုအပ်သလို အလိုအလျောက် ခေါ်ဆိုကြောင်း သေချာစေပါ။ ဤနည်းဖြင့် client တည်ဆောက်ခြင်းသည် အသုံးပြုသူများအား တိကျသော client command များအစား prompt များကို အသုံးပြုနိုင်စေပြီး MCP ဆာဗာတစ်ခုခု ခေါ်ဆိုနေကြောင်းကိုပင် သတိပြုစရာမလိုစေသောကြောင့် အလွန်ကောင်းမွန်သည့် အသုံးပြုသူအတွေ့အကြုံကို ပေးစွမ်းနိုင်သည်။

## အဖြေ

[အဖြေ](./solution/README.md)

## အဓိက မှတ်သားစရာများ

- သင့် client ထဲသို့ LLM ထည့်သွင်းခြင်းသည် အသုံးပြုသူများ MCP ဆာဗာများနှင့် အပြန်အလှန်ဆက်သွယ်ရန် ပိုမိုကောင်းမွန်သော နည်းလမ်းတစ်ခုကို ပေးသည်။
- MCP ဆာဗာ၏ တုံ့ပြန်ချက်ကို LLM နားလည်နိုင်သည့် ပုံစံသို့ ပြောင်းလဲရန် လိုအပ်သည်။

## သင်နားလည်ထားမှုကို စစ်ဆေးပါ

မော်ဒယ်က MCP ကိရိယာကို တိုက်ရိုက်လုပ်ဆောင်သလား။ မလုပ်ပါ။ client သည်
မော်ဒယ်၏ ကိရိယာရွေးချယ်မှုကို လက်ခံရရှိပြီး ဆာဗာကို ခေါ်ဆိုသည်။ အချို့သော client များသည် ရလဒ်ကို
မော်ဒယ်ထံ ပြန်ပေးပြီး၊ TypeScript နှင့် .NET ဥပမာများတွင်မူ ရလဒ်ကို ပရင့်ထုတ်သည်။

## နမူနာများ

- [Java Calculator](../samples/java/calculator/README.md)
- [.NET Calculator](../../../../03-GettingStarted/samples/csharp)
- [JavaScript Calculator](../samples/javascript/README.md)
- [TypeScript Calculator](../samples/typescript/README.md)
- [Python Calculator](../../../../03-GettingStarted/samples/python)
- [Rust Calculator](../../../../03-GettingStarted/samples/rust)

## ထပ်ဆောင်းရင်းမြစ်များ

## နောက်တစ်ဆင့်

- နောက်တစ်ခု- [Visual Studio Code ကို အသုံးပြု၍ ဆာဗာတစ်ခုကို သုံးစွဲခြင်း](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->