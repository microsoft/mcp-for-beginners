# LLM உடன் கிளையண்டை உருவாக்குதல்

இந்தப் பாடம் இலக்காகக் கொண்டது [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**நிலை:** தொடக்கநிலை. **திட்டமிடப்பட்ட நேரம்:** அமைப்பைத் தவிர்த்து 45–90 நிமிடங்கள்
மற்றும் சேவை வழங்கலை. **முன்நிபந்தனை:** [கிளையண்டை உருவாக்குதல்](../02-client/README.md).
சில எடுத்துக்காட்டுகளுக்கு வெளிப்புற மாதிரிச் சேவையும் அணுகல் சான்றுகளும் தேவை.

**பயணப் பாதை:** [முந்தையது: கிளையண்டை உருவாக்குதல்](../02-client/README.md) |
[அடுத்தது: VS Code](../04-vscode/README.md).

> [!NOTE]
> Java கிளையண்ட் எடுத்துக்காட்டுகள் Streamable HTTP வழியாக இணைகின்றன;
> `http://127.0.0.1:8080/mcp`. Java கால்குலேட்டர் சர்வர் MCP-ஐ ஒப்பந்தம் செய்கிறது
> `2026-07-28` மரபுவழிப் பின்னடைவு இல்லாத நவீன கண்டறிதல் முறையில்.

இதுவரை, நீங்கள் ஒரு சர்வரையும் அதை நேரடியாக அழைக்கும் கிளையண்டையும் உருவாக்கியுள்ளீர்கள். இந்தப்
பாடத்தில், கிளையண்டில் ஒரு பெரிய மொழி மாதிரியை (LLM) சேர்க்கிறீர்கள். அந்த மாதிரி
இயல்பான மொழிக் கோரிக்கையைப் புரிந்துகொண்டு MCP கருவியைப் பரிந்துரைக்கலாம்; கிளையண்ட்
பின்னர் அந்தக் கருவி அழைப்பைச் சர்வருக்கு அனுப்பும். பக்கவிளைவுகள் ஏற்படுத்தக்கூடிய செயல்பாடுகளை அனுமதிப்பதற்கு முன் கருவி அழைப்புகளை மதிப்பாய்வு செய்யுங்கள்.
Python, TypeScript, .NET, Java மற்றும் Rust தீர்வுகள் ஒப்புதல் கேட்கின்றன.
இந்தப் பயிற்சிக்குப் பக்கவிளைவுகள் இல்லாத, நம்பகமான கருவிகளை மட்டுமே பயன்படுத்துங்கள்.
கீழே உள்ள கற்பித்தல் துணுக்குகள் அனைத்திலும் இந்த ஒப்புதல் சோதனைகள் இடம்பெறவில்லை; பாதுகாப்பற்ற துணுக்குகளை நகலெடுப்பதற்குப் பதிலாக
இணைக்கப்பட்டுள்ள முழுமையான தீர்வுகளைப் பயன்படுத்துங்கள்.
கேட்புகள், கருவி வரையறைகள் மற்றும் சில எடுத்துக்காட்டுகளில் கருவி முடிவுகளும் மாதிரி வழங்குநருக்கு அனுப்பப்படுகின்றன.
முக்கியமான தரவைப் பயன்படுத்தாதீர்கள்; அதன் விதிமுறைகளையும் செலவுகளையும் சரிபாருங்கள்.

## மேலோட்டம்

ஒரு கிளையண்ட் சர்வர் கருவிகளை மாதிரிக்கு எவ்வாறு வழங்குகிறது, மேலும் பரிந்துரைக்கப்பட்ட
கருவி அழைப்பை எவ்வாறு கையாளுகிறது என்பதை அறிக.

## கற்றல் குறிக்கோள்கள்

இந்தப் பாடத்தின் முடிவில், உங்களால் முடியும்:

- LLM உடன் கிளையண்டை உருவாக்குதல்.
- LLM-ஐப் பயன்படுத்தி MCP சர்வருடன் தடையின்றி தொடர்புகொள்ளுதல்.
- கிளையண்ட் பக்கத்தில் இறுதிப் பயனருக்கு மேம்பட்ட அனுபவத்தை வழங்குதல்.

## அணுகுமுறை

கிளையண்ட் சர்வருடன் இவ்வாறு தொடர்புகொள்ளும்:

1. சர்வருடன் இணைந்து, அதன் கருவிகளையும் அவற்றின் உள்ளீட்டுத் திட்டங்களையும் பட்டியலிடுங்கள்.
1. பயனர் கோரிக்கையையும் கருவி வரையறைகளையும் மாதிரிக்கு அனுப்புங்கள்.
1. மாதிரி கருவி அழைப்பைப் பரிந்துரைத்தால், அந்த அழைப்பைச் சர்வருக்கு அனுப்புங்கள்.
1. சர்வர் வழங்கிய முடிவை ஆய்வு செய்யுங்கள்.

## பயிற்சி: LLM உடன் கிளையண்டை உருவாக்குதல்

இந்தப் பயிற்சியில், எங்கள் கிளையண்டில் LLM-ஐச் சேர்ப்பது எப்படி என்று கற்றுக்கொள்வோம்.
ஒரு மொழியைத் தேர்ந்தெடுத்து, சார்புகள்,
கட்டளைகள், எதிர்பார்க்கப்படும் நடத்தை, சரிசெய்தல் ஆகியவற்றுக்கான அதன் இணைக்கப்பட்ட தீர்வு வழிகாட்டியைப் பின்பற்றுங்கள். குறியீட்டுத் துணுக்குகள்
ஒவ்வொரு படியையும் விளக்குகின்றன; அவை அனைத்தும் தனித்துப் பயன்படுத்தக்கூடிய நிரல்கள் அல்ல.

### உங்கள் மாதிரி வழங்குநரை உள்ளமைக்கவும்

TypeScript, .NET மற்றும் Rust எடுத்துக்காட்டுகள் Microsoft Foundry-ஐப் பயன்படுத்துகின்றன. கீழே உள்ள
[Python எடுத்துக்காட்டு](./solution/python/README.md) OpenAI-உடன் இணக்கமான
வழங்குநரைப் பயன்படுத்துகிறது; Java எடுத்துக்காட்டு MiniMax-ஐப் பயன்படுத்துகிறது. நீங்கள் தேர்ந்தெடுத்த மொழிக்குத் தேவையான வழங்குநரை மட்டும் உள்ளமைக்கவும்.
உங்கள் தேர்ந்தெடுத்த மொழிக்குத் தேவையான வழங்குநரை மட்டும் உள்ளமைக்கவும்.

TypeScript, .NET அல்லது Rust-க்கு, Microsoft Foundry வளத்தை உருவாக்கி,
செயலில் உள்ள மாதிரி ஒன்றை, எடுத்துக்காட்டாக `gpt-5.1`நியமித்து, இந்தச் சூழல் மாறிகளை அமைக்கவும்:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

API அழைப்புகளில் deployment பெயரைப் பயன்படுத்துங்கள். அது அடிப்படை மாதிரியின் பெயரிலிருந்து வேறுபடலாம்.
மாதிரி நிறுத்தப்படும் அட்டவணையை
[Microsoft Foundry மாதிரி நிறுத்த அட்டவணை](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
மாதிரியைத் தேர்ந்தெடுப்பதற்கு முன் பாருங்கள்.

GitHub Models 2026 ஜூலை 30 அன்று நிறுத்தப்பட்டது.

### -1- சர்வருடன் இணைதல்

முதலில் எங்கள் கிளையண்டை உருவாக்குவோம்:

#### TypeScript

இதைப் பயன்படுத்துங்கள்: [இயக்கக்கூடிய TypeScript தீர்வு](solution/typescript/README.md) Node.js 26.14.0 உடன். இது பயன்படுத்துவது `@modelcontextprotocol/client@2.4.0` மேலும் நவீன கண்டறிதலைக் கட்டாயப்படுத்துகிறது:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

இதைப் பயன்படுத்துங்கள்: [Python தீர்வு வழிகாட்டி](./solution/python/README.md) நிறுவ
சார்புகள், வழங்குநரை உள்ளமைத்தல் மற்றும் முழுமையான கிளையண்டை இயக்குதல்.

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

முந்தைய குறியீட்டில் நாங்கள் செய்தவை:

- MCP-க்குத் தேவையான நூலகங்களை இறக்குமதி செய்தோம்
- ஒரு கிளையண்டை உருவாக்கினோம்

#### .NET

இதைப் பயன்படுத்துங்கள்: [.NET தீர்வு வழிகாட்டி](./solution/dotnet/README.md) உருவாக்க
எடுத்துக்காட்டை இயக்குவதற்கு முன் சர்வரையும் கிளையண்டையும்.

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

கால்குலேட்டர் சர்வரைத் தொடங்குங்கள்; இதற்கான வழிமுறைகள்
[Java தீர்வு வழிகாட்டியில்](./solution/java/README.md).

முதலில், உங்கள் `pom.xml` கோப்பில் LangChain4j சார்புகளைச் சேர்க்க வேண்டும். MCP ஒருங்கிணைப்பையும் OpenAI-உடன் இணக்கமான MiniMax API-யையும் இயக்க இந்தச் சார்புகளைச் சேர்க்கவும்:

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

உங்கள் MiniMax API விசையையும், விருப்பமாக, endpoint மற்றும் மாதிரியையும் அமைக்கவும்.
இயல்புநிலை மாதிரி `MiniMax-M3.1-Flash`ஆகும்; மற்றொரு `MiniMax-M3` தற்போதைய மாதிரிக்கு
வெளிப்படையாகக் குறிப்பிடப்படும் மரபுவழி அல்லது தனிப்பயன் `MINIMAX_MODEL_ID` மதிப்புகள் மாற்றமின்றி அனுப்பப்படும்; அவை கிடைப்பது உங்கள் endpoint-ஐப் பொறுத்தது.
அமைக்கப்படவில்லை என்றால், `OPENAI_BASE_URL`
ஆதரிக்கும் `MINIMAX_REGION` மற்றும் `global_en` பிராந்தியத்தின் அடிப்படையில் endpoint-ஐத் தேர்ந்தெடுக்க, இதை விடுங்கள் `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

பிறகு உங்கள் Java கிளையண்ட் வகுப்பை உருவாக்குங்கள்: `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

முந்தைய குறியீட்டில் நாங்கள் செய்தவை:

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

முந்தைய குறியீட்டில் நாங்கள் செய்தவை:

- **LangChain4j சார்புகளைச் சேர்த்தோம்**: MCP ஒருங்கிணைப்புக்கும் OpenAI-உடன் இணக்கமான MiniMax API-க்கும் தேவை
- **LangChain4j நூலகங்களை இறக்குமதி செய்தோம்**: MCP ஒருங்கிணைப்புக்கும் OpenAI அரட்டை மாதிரி செயல்பாட்டுக்கும்
- **ஒரு `ChatModel`**: உங்கள் MiniMax API விசை, endpoint மற்றும் ஆதரிக்கப்படும் மாதிரி ID-ஐப் பயன்படுத்த MiniMax-ஐ உள்ளமைத்தோம்
- **HTTP போக்குவரத்தை அமைத்தோம்**: MCP சர்வருடன் இணைக்க `http://127.0.0.1:8080/mcp` Streamable HTTP-ஐப் பயன்படுத்தி.
- **ஒரு MCP கிளையண்டை உருவாக்கினோம்**: அது சர்வருடனான தகவல்தொடர்பைக் கையாளும்
- **LangChain4j-இன் உள்ளமைக்கப்பட்ட MCP ஆதரவைப் பயன்படுத்தினோம்**: இது LLM-களுக்கும் MCP சர்வர்களுக்கும் இடையிலான ஒருங்கிணைப்பை எளிதாக்குகிறது

#### Rust

சேமிப்பகத்தில் உள்ள [Rust தீர்வு](./solution/rust/README.md) தொடங்குகிறது
[முதல்-சர்வர் Rust மாதிரியை](../01-first-server/solution/rust/README.md) ஒரு
குழந்தைச் செயல்முறையாக. அதன் திட்டத்தில் ஏற்கெனவே இந்தச் சார்புகள் உள்ளன:

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> OpenAI-க்கான அதிகாரப்பூர்வ Rust நூலகம் இல்லை; இருப்பினும், `async-openai` crate [சமூகத்தால் பராமரிக்கப்படும் நூலகம்](https://docs.rs/async-openai/latest/async_openai/) பொதுவாகப் பயன்படுத்தப்படுகிறது.

திறந்து `src/main.rs` கோப்பின் உள்ளடக்கத்தைப் பின்வரும் குறியீட்டால் மாற்றவும்:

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

இந்தக் குறியீடு MCP சர்வருடனும் LLM தொடர்புகளுக்கான
Microsoft Foundry மாதிரி deployment-உடனும் இணையும் Rust பயன்பாட்டை அமைக்கிறது.

> [!IMPORTANT]
> அமைக்கவும் `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`மற்றும்
> `AZURE_OPENAI_DEPLOYMENT` பயன்பாட்டை இயக்குவதற்கு முன்.

அருமை, அடுத்த படியாகச் சர்வரின் திறன்களைப் பட்டியலிடுவோம்.

### -2- சர்வர் திறன்களைப் பட்டியலிடுதல்

இப்போது சர்வருடன் இணைந்து அதன் திறன்களைக் கேட்போம்:

#### TypeScript

கருவிகளின் முழுமையான திட்டங்களைப் பெறுங்கள். அவற்றின் `properties` ஐ மட்டும் மாதிரிக்கு அனுப்பாதீர்கள்:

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

நாங்கள் சேர்த்தது இதோ:

- வளங்களையும் கருவிகளையும் பட்டியலிட்டு அவற்றை அச்சிட்டோம். கருவிகளுக்கு, நாங்கள் பட்டியலிடுவதும் `input_schema` (கருவியின் `inputSchema` MCP நெறிமுறையில்) அதைத்தான் பின்னர் பயன்படுத்துவோம்.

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

முந்தைய குறியீட்டில் நாங்கள் செய்தவை:

- MCP சர்வரில் கிடைக்கும் கருவிகளைப் பட்டியலிட்டோம்
- ஒவ்வொரு கருவிக்கும் பெயர், விளக்கம் மற்றும் அதன் திட்டத்தைப் பட்டியலிட்டோம். கருவிகளை அழைக்க விரைவில் இதைப் பயன்படுத்துவோம்.

#### Java

இந்தக் கற்பித்தல் துணுக்கு ஒப்புதல் கேட்பதில்லை.
[Java தீர்வு](./solution/java/README.md) வழங்குநரைச் சுற்றி ஒரு அடுக்கை அமைத்து, மாதிரி பரிந்துரைக்கும் கருவியை இயக்குவதற்கு முன்
ஒப்புதல் பெறுகிறது.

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

முந்தைய குறியீட்டில் நாங்கள் செய்தவை:

- ஒரு `McpToolProvider` MCP சர்வரிலிருந்து எல்லாக் கருவிகளையும் தானாகக் கண்டறிந்து பதிவு செய்கிறது
- கருவி வழங்குநர், MCP கருவித் திட்டங்களுக்கும் LangChain4j கருவி வடிவத்திற்கும் இடையிலான மாற்றத்தை உள்முறையில் கையாள்கிறது
- இந்த அணுகுமுறை, கருவிகளை கைமுறையாகப் பட்டியலிடுவதையும் மாற்றுவதையும் தவிர்க்கிறது

#### Rust

MCP சர்வரிலிருந்து கருவிகளைப் பெறுவது இந்த `list_tools` முறையைப் பயன்படுத்திச் செய்யப்படுகிறது. உங்கள் `main` செயல்பாட்டில், MCP கிளையண்டை அமைத்த பிறகு, பின்வரும் குறியீட்டைச் சேர்க்கவும்:

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -3- சர்வர் திறன்களை LLM கருவிகளாக மாற்றுதல்

சர்வர் திறன்களைப் பட்டியலிட்ட பிறகு, அவற்றை LLM புரிந்துகொள்ளும் வடிவமாக மாற்றுவதே அடுத்த படி. இதைச் செய்ததும், இந்தத் திறன்களை எங்கள் LLM-க்கு கருவிகளாக வழங்கலாம்.

#### TypeScript

முழுமையான MCP-ஐ அனுப்புங்கள் `inputSchema` மாதிரி செயல்பாட்டின் `parameters`ஆக. `type`, `properties`, `required`மற்றும் உள்ளமைக்கப்பட்ட கட்டுப்பாடுகள் அனைத்தையும் மாறாமல் வைத்திருங்கள்:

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

1. முதலில், பின்வரும் மாற்றி செயல்பாட்டை உருவாக்குவோம்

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

    மேலுள்ள செயல்பாட்டில் `convert_to_llm_tools` ஒரு MCP கருவி பதிலை எடுத்து, LLM புரிந்துகொள்ளக்கூடிய வடிவமாக மாற்றுகிறோம்.

2. அடுத்து, இந்தச் செயல்பாட்டைப் பயன்படுத்துமாறு எங்கள் கிளையண்ட் குறியீட்டைப் புதுப்பிப்போம்:

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    இங்கே, அழைப்பைச் சேர்க்கிறோம் `convert_to_llm_tool` பின்னர் LLM-க்கு வழங்கக்கூடிய வடிவமாக MCP கருவி பதிலை மாற்ற.

#### .NET

1. MCP கருவி பதிலை LLM புரிந்துகொள்ளக்கூடிய வடிவமாக மாற்றும் குறியீட்டைச் சேர்ப்போம்

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

முந்தைய குறியீட்டில் நாங்கள் செய்தவை:

- ஒரு செயல்பாட்டை உருவாக்கினோம் `ConvertFrom` அது பெயர், விளக்கம் மற்றும் உள்ளீட்டுத் திட்டத்தைப் பெறுகிறது.
- ஒரு OpenAI `ChatTool` MCP கருவியின் JSON திட்டத்திலிருந்து உருவாக்கினோம்.

2. மேலே உள்ள இந்தச் செயல்பாட்டைப் பயன்படுத்த, ஏற்கெனவே உள்ள குறியீட்டை எவ்வாறு புதுப்பிப்பது என்று பார்ப்போம்:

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

முந்தைய குறியீட்டில் நாங்கள் செய்தவை:

- MCP கருவி பதிலை LLM கருவியாக மாற்றும் வகையில் செயல்பாட்டைப் புதுப்பிக்கவும். நாம் சேர்த்த குறியீட்டைச் சுட்டிக்காட்டுவோம்:

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

முழுமையானதை அனுப்புங்கள் `Tool.JsonSchema` க்கு `ConvertFrom`உட்பட `type`, `properties`மற்றும் `required`. மட்டும் அனுப்பினால் `properties` சரிபார்ப்புக் கட்டுப்பாடுகள் இழக்கப்படும். உள்ளூர் மாதிரி fixture இந்த முழுமையான திட்டத்தைச் சரிபார்க்கிறது.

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

முந்தைய குறியீட்டில் நாங்கள் செய்தவை:

- ஒரு எளிய `Bot` இயல்பான மொழி தொடர்புகளுக்கான interface-ஐ வரையறுத்தோம்
- LangChain4j-இன் `AiServices` ஐப் பயன்படுத்தி LLM-ஐ MCP கருவி வழங்குநருடன் தானாக இணைத்தோம்
- கருவித் திட்ட மாற்றத்தையும் function calling-ஐயும் கட்டமைப்பு தானாகவே பின்னணியில் கையாள்கிறது
- இந்த அணுகுமுறை கைமுறை கருவி மாற்றத்தைத் தவிர்க்கிறது - MCP கருவிகளை LLM-உடன் இணக்கமான வடிவமாக மாற்றுவதிலுள்ள சிக்கல்களை LangChain4j கையாள்கிறது

#### Rust

MCP கருவி பதிலை LLM புரிந்துகொள்ளக்கூடிய வடிவமாக மாற்ற, கருவிப் பட்டியலை வடிவமைக்கும் உதவி செயல்பாட்டைச் சேர்ப்போம். பின்வரும் குறியீட்டை உங்கள் `main.rs` கோப்பில், `main` செயல்பாட்டுக்குக் கீழே சேர்க்கவும். LLM-க்கு கோரிக்கைகள் அனுப்பும்போது இது அழைக்கப்படும்:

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

அருமை, பயனர் கோரிக்கைகளைக் கையாளும் அமைப்பு இன்னும் இல்லை; அடுத்ததாக அதைப் பார்ப்போம்.

### -4- பயனர் கேட்பைக் கையாளுதல்

குறியீட்டின் இந்தப் பகுதியில், பயனர் கோரிக்கைகளைக் கையாள்வோம்.

#### TypeScript

இந்த [TypeScript தீர்வு](./solution/typescript/README.md) சரிபார்த்து, மாதிரி வழங்கிய வாதங்களைப் பயன்படுத்துவதற்கு
ஒப்புதல் கேட்கிறது. பின்வரும் கற்பித்தல் துணுக்கு கருவிகளைத் தானாக அழைக்கிறது; பக்கவிளைவுகளை ஏற்படுத்தும் கருவிகளுடன் இதைப் பயன்படுத்தாதீர்கள். உள்ளூர் மாதிரி fixture-க்காக
இயக்கவும்; நேரடி Azure OpenAI அழைப்புகளுக்கு
`npm test` நற்சான்றுகள் தேவை; அந்தச் சோதனையில் அவை இடம்பெறவில்லை.
அந்தச் சோதனையில் அவை இடம்பெறவில்லை.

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

1. LLM-ஐ அழைக்கத் தேவையான சில இறக்குமதிகளைச் சேர்ப்போம்

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. அடுத்து, LLM-ஐ அழைக்கும் செயல்பாட்டைச் சேர்ப்போம். இந்தக் கற்பித்தல் துணுக்கு
    அழைப்புகளைத் தானாகச் செயல்படுத்துகிறது;
    [Python தீர்வு](./solution/python/README.md) அதற்குப் பதிலாக ஒப்புதல் கோருகிறது.
    இந்த எடுத்துக்காட்டு பயன்படுத்துவது
    செயலில் உள்ள `gpt-5.1` மாதிரியை. மாதிரியைத் தேர்ந்தெடுக்கும்போது
    [Microsoft Foundry மாதிரி நிறுத்த அட்டவணையை](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    உங்கள் பயன்பாட்டிற்கான மாதிரியைத் தேர்ந்தெடுக்கும்போது பாருங்கள்.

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

    முந்தைய குறியீட்டில் நாங்கள் செய்தவை:

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. இறுதிப் படி, நமது முதன்மைக் குறியீட்டைப் புதுப்பிப்போம்:

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    இதோ, அதுதான் இறுதிப் படி; மேலுள்ள குறியீட்டில் நாம்:

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

பின்வரும் கற்றல் துணுக்குகள், பரிந்துரைக்கப்பட்ட கருவிகளை ஒப்புதல் இன்றி செயல்படுத்துகின்றன.
பயன்படுத்தவும் [.NET தீர்வு](./solution/dotnet/README.md) மதிப்பாய்வு செய்து ஒப்புதல் அளிக்க
செயல்படுத்துவதற்கு முன் கருவியின் பெயரையும் வாதங்களையும்.

1. LLM prompt கோரிக்கையை எப்படிச் செய்வது என்பதற்கான குறியீட்டைப் பார்ப்போம்:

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

    முந்தைய குறியீட்டில் நாம்:

    - Fetched tools from the MCP server, `var tools = await GetMcpTools()`.
    - Defined a user prompt `userMessage`.
    - Constructor an options object specifying model and tools.
    - Made a request towards the LLM.

2. இறுதியாக, ஒரு செயல்பாட்டை அழைக்க வேண்டுமென்று LLM கருதுகிறதா என்று பார்ப்போம்:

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

    முந்தைய குறியீட்டில் நாம்:

    - Looped through a list of function calls.
    - For each tool call, parse out name and arguments and call the tool on the MCP server using the MCP client. Finally we print the results.

முழுக் குறியீடு இதோ:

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

முந்தைய குறியீட்டில் நாம்:

- எளிய இயல்புமொழி prompt-களைப் பயன்படுத்தி MCP server கருவிகளுடன் தொடர்புகொண்டோம்
- LangChain4j framework தானாகவே கையாளுவது:
  - தேவைப்படும்போது பயனர் prompt-களை கருவி அழைப்புகளாக மாற்றுதல்
  - LLM-ன் முடிவின் அடிப்படையில் பொருத்தமான MCP கருவிகளை அழைத்தல்
  - LLM-க்கும் MCP server-க்கும் இடையிலான உரையாடல் ஓட்டத்தை நிர்வகித்தல்
- இந்த `bot.chat()` முறை இயல்புமொழிப் பதில்களைத் திருப்புகிறது; அவற்றில் MCP கருவிச் செயலாக்கங்களின் முடிவுகளும் இருக்கலாம்
- இந்த அணுகுமுறை தடையற்ற பயனர் அனுபவத்தை வழங்குகிறது; அடிப்படையிலுள்ள MCP செயலாக்கம் குறித்து பயனர்கள் தெரிந்திருக்க வேண்டியதில்லை

முழுமையான client-ஐ, அதில் `Bot` interface உட்பட, காண
[Java தீர்வு வழிகாட்டியைப் பார்க்கவும்](./solution/java/README.md).

#### Rust

பெரும்பாலான வேலை நடைபெறும் பகுதி இதுதான். ஆரம்பப் பயனர் prompt-ஐக் கொண்டு LLM-ஐ அழைப்போம்; பிறகு எந்தக் கருவிகளையாவது அழைக்க வேண்டுமா எனப் பதிலைச் செயலாக்குவோம். தேவைப்பட்டால், அந்தக் கருவிகளை அழைத்து, மேலும் கருவி அழைப்புகள் தேவையில்லாமல் இறுதிப் பதில் கிடைக்கும் வரை LLM உடனான உரையாடலைத் தொடர்வோம்.

பின்வரும் கற்றல் துணுக்கு, பரிந்துரைக்கப்பட்ட கருவிகளை ஒப்புதல் இன்றி செயல்படுத்துகிறது.
பயன்படுத்தவும் [Rust தீர்வு](./solution/rust/README.md) மதிப்பாய்வு செய்து ஒப்புதல் அளிக்க
செயல்படுத்துவதற்கு முன் கருவியின் பெயரையும் வாதங்களையும்.

LLM-ஐப் பலமுறை அழைக்க வேண்டியிருக்கும்; ஆகவே LLM அழைப்பைக் கையாளும் ஒரு செயல்பாட்டை வரையறுப்போம். பின்வரும் செயல்பாட்டை உங்கள் `main.rs` கோப்பில் சேர்க்கவும்:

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

இந்தச் செயல்பாடு LLM client, செய்திகளின் பட்டியல் (பயனர் prompt உட்பட), MCP server-இலிருந்து பெறப்பட்ட கருவிகள் ஆகியவற்றை எடுத்துக்கொண்டு, LLM-க்கு ஒரு கோரிக்கையை அனுப்பி, பதிலைத் திருப்புகிறது.

LLM-இன் பதிலில் ஒரு வரிசை `choices`இருக்கும். ஏதேனும் `tool_calls` உள்ளனவா என்பதைப் பார்க்க, முடிவைச் செயலாக்க வேண்டும். இதன் மூலம் குறிப்பிட்ட கருவியை வாதங்களுடன் அழைக்குமாறு LLM கோருகிறதா என்பதை அறியலாம். LLM பதிலைக் கையாளும் செயல்பாட்டை வரையறுக்க, பின்வரும் குறியீட்டை உங்கள் `main.rs` கோப்பின் இறுதியில் சேர்க்கவும்:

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

ஏதேனும் `tool_calls` இருந்தால், அது கருவி விவரங்களைப் பிரித்தெடுத்து, கருவிக் கோரிக்கையுடன் MCP server-ஐ அழைத்து, கிடைத்த முடிவுகளை உரையாடல் செய்திகளில் சேர்க்கும். பின்னர் அது LLM உடனான உரையாடலைத் தொடரும்; உதவியாளரின் பதிலும் கருவி அழைப்பின் முடிவுகளும் கொண்டு செய்திகள் புதுப்பிக்கப்படும்.

MCP அழைப்புகளுக்காக LLM திருப்பும் கருவி அழைப்புத் தகவல்களைப் பிரித்தெடுக்க, அழைப்பைச் செய்வதற்குத் தேவையான அனைத்தையும் பிரித்தெடுக்கும் மற்றொரு உதவிச் செயல்பாட்டைச் சேர்ப்போம். பின்வரும் குறியீட்டை உங்கள் `main.rs` கோப்பின் இறுதியில் சேர்க்கவும்:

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

தேவையான அனைத்தும் தயார் நிலையில் இருப்பதால், இப்போது ஆரம்பப் பயனர் prompt-ஐக் கையாள்ந்து LLM-ஐ அழைக்கலாம். உங்கள் `main` செயல்பாட்டில் பின்வரும் குறியீட்டைச் சேர்த்து புதுப்பிக்கவும்:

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

இது இரண்டு எண்களின் கூட்டுத்தொகையைக் கேட்கும் ஆரம்பப் பயனர் prompt-ஐக் கொண்டு LLM-ஐ வினவி, கருவி அழைப்புகளை மாறும் வகையில் கையாளும் பதிலைச் செயலாக்கும்.

அருமை, செய்து முடித்துவிட்டீர்கள்!

## பணி

பயிற்சியிலுள்ள குறியீட்டை எடுத்து, மேலும் சில கருவிகளைச் சேர்த்து server-ஐ உருவாக்குங்கள். பின்னர் பயிற்சியில் செய்ததுபோல LLM கொண்ட client-ஐ உருவாக்கி, வெவ்வேறு prompt-களுடன் சோதித்துப் பார்த்து, உங்கள் server-இன் எல்லாக் கருவிகளும் மாறும் வகையில் அழைக்கப்படுவதை உறுதிப்படுத்துங்கள். இவ்வாறு client-ஐ உருவாக்குவது, துல்லியமான client கட்டளைகளுக்குப் பதிலாக prompt-களைப் பயன்படுத்த முடிவதால், இறுதிப் பயனருக்கு சிறந்த அனுபவத்தை வழங்குகிறது; மேலும் MCP server அழைக்கப்படுவதைப் பற்றியும் அவர்கள் அறிய வேண்டியதில்லை.

## தீர்வு

[தீர்வு](./solution/README.md)

## முக்கியக் குறிப்புகள்

- உங்கள் client-இல் LLM-ஐச் சேர்ப்பது, MCP server-களுடன் பயனர்கள் தொடர்புகொள்வதற்கான சிறந்த வழியை வழங்குகிறது.
- MCP server-இன் பதிலை LLM புரிந்துகொள்ளக்கூடியதாக மாற்ற வேண்டும்.

## உங்கள் புரிதலைச் சரிபார்க்கவும்

மாதிரி MCP கருவியை நேரடியாகச் செயல்படுத்துமா? இல்லை. client,
மாதிரியின் கருவித் தேர்வைப் பெற்று server-ஐ அழைக்கிறது. சில client-கள் முடிவை
மாதிரிக்குத் திருப்பி அனுப்புகின்றன; TypeScript மற்றும் .NET எடுத்துக்காட்டுகள் அதற்குப் பதிலாக அதை அச்சிடுகின்றன.

## மாதிரிகள்

- [Java கணிப்பான்](../samples/java/calculator/README.md)
- [.NET கணிப்பான்](../../../../03-GettingStarted/samples/csharp)
- [JavaScript கணிப்பான்](../samples/javascript/README.md)
- [TypeScript கணிப்பான்](../samples/typescript/README.md)
- [Python கணிப்பான்](../../../../03-GettingStarted/samples/python)
- [Rust கணிப்பான்](../../../../03-GettingStarted/samples/rust)

## கூடுதல் வளங்கள்

## அடுத்து என்ன

- அடுத்து: [Visual Studio Code-ஐப் பயன்படுத்தி server-ஐ நுகர்தல்](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->