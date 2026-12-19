# ការបង្កើត client ដោយប្រើ LLM

មេរៀននេះផ្អែកលើ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**កម្រិត:** អ្នកចាប់ផ្តើម។ **ការប៉ាន់ស្មានពេលវេលា:** 45–90 នាទី ដោយមិនរាប់បញ្ចូលការដំឡើង
និងការផ្តល់សេវា។ **តម្រូវការជាមុន:** [បង្កើត client](../02-client/README.md).
ឧទាហរណ៍មួយចំនួនត្រូវការសេវាម៉ូដែលខាងក្រៅ និងព័ត៌មានសម្គាល់។

**លំដាប់មេរៀន:** [មុននេះ៖ បង្កើត client](../02-client/README.md) |
[បន្ទាប់៖ VS Code](../04-vscode/README.md).

> [!NOTE]
> ឧទាហរណ៍ Java ភ្ជាប់តាម Streamable HTTP នៅ
> `http://127.0.0.1:8080/mcp`។ ម៉ាស៊ីនមេគណនារបស់ Java ចរចា MCP
> `2026-07-28` តាមរយៈការស្វែងរកទំនើប ដោយមិនមានជម្រើសបម្រុងចាស់ទេ។

រហូតមកដល់ពេលនេះ អ្នកបានបង្កើតម៉ាស៊ីនមេ និង client ដែលហៅវាដោយផ្ទាល់។ ក្នុង
មេរៀននេះ អ្នកនឹងបន្ថែមម៉ូដែលភាសាធំ (LLM) ទៅក្នុង client។ ម៉ូដែលអាច
បកស្រាយសំណើជាភាសាធម្មជាតិ និងណែនាំឧបករណ៍ MCP មួយ; បន្ទាប់មក client
ផ្ញើការហៅឧបករណ៍នោះទៅម៉ាស៊ីនមេ។ ពិនិត្យការហៅឧបករណ៍ មុនពេលអនុញ្ញាតឱ្យ
ប្រតិបត្តិការដែលមានផលប៉ះពាល់។ ដំណោះស្រាយ Python, TypeScript, .NET, Java និង Rust
ស្នើសុំការអនុម័ត។ សម្រាប់លំហាត់នេះ សូមប្រើតែឧបករណ៍ដែលគួរឱ្យទុកចិត្ត និងមិនបង្កការខូចខាត។
បំណែកមេរៀនខាងក្រោមមិនមានការត្រួតពិនិត្យការអនុម័តទាំងអស់ទេ; សូមប្រើ
ដំណោះស្រាយពេញលេញដែលមានតំណភ្ជាប់ ជំនួសឱ្យការចម្លងបំណែកកូដដែលគ្មានការការពារ។
ប្រអប់បញ្ចូល និយមន័យឧបករណ៍ និងក្នុងឧទាហរណ៍ខ្លះ លទ្ធផលឧបករណ៍ ត្រូវបានផ្ញើទៅកាន់
អ្នកផ្តល់សេវាម៉ូដែល។ កុំប្រើទិន្នន័យរសើប ហើយសូមពិនិត្យលក្ខខណ្ឌ និងថ្លៃសេវារបស់ពួកគេ។

## ទិដ្ឋភាពទូទៅ

ស្វែងយល់ពីរបៀបដែល client ផ្តល់ឧបករណ៍របស់ម៉ាស៊ីនមេទៅម៉ូដែល និងគ្រប់គ្រង
ការហៅឧបករណ៍ដែលបានណែនាំ។

## គោលបំណងសិក្សា

នៅចុងបញ្ចប់នៃមេរៀននេះ អ្នកនឹងអាច៖

- បង្កើត client ដែលមាន LLM។
- ធ្វើអន្តរកម្មជាមួយម៉ាស៊ីនមេ MCP យ៉ាងរលូន ដោយប្រើ LLM។
- ផ្តល់បទពិសោធន៍កាន់តែប្រសើរដល់អ្នកប្រើប្រាស់ចុងក្រោយនៅផ្នែក client។

## វិធីសាស្ត្រ

នេះជារបៀបដែល client នឹងធ្វើអន្តរកម្មជាមួយម៉ាស៊ីនមេ៖

1. ភ្ជាប់ទៅម៉ាស៊ីនមេ ហើយរាយបញ្ជីឧបករណ៍ និងស្គីមាបញ្ចូលរបស់វា។
1. ផ្ញើសំណើរបស់អ្នកប្រើ និងនិយមន័យឧបករណ៍ទៅម៉ូដែល។
1. ប្រសិនបើម៉ូដែលណែនាំឱ្យហៅឧបករណ៍ សូមផ្ញើការហៅនោះទៅម៉ាស៊ីនមេ។
1. ពិនិត្យលទ្ធផលដែលម៉ាស៊ីនមេបញ្ជូនត្រឡប់មកវិញ។

## លំហាត់៖ ការបង្កើត client ដោយប្រើ LLM

ក្នុងលំហាត់នេះ យើងនឹងរៀនបន្ថែម LLM ទៅក្នុង client របស់យើង។
ជ្រើសរើសភាសាមួយ ហើយធ្វើតាមមគ្គុទ្ទេសក៍ដំណោះស្រាយដែលមានតំណភ្ជាប់របស់វា សម្រាប់ការដំឡើងភាពអាស្រ័យ
ពាក្យបញ្ជា ឥរិយាបថដែលរំពឹងទុក និងការដោះស្រាយបញ្ហា។ បំណែកកូដបង្ហាញពី
ជំហាននីមួយៗ; វាមិនមែនជាកម្មវិធីឯករាជ្យទាំងអស់នោះទេ។

### កំណត់រចនាសម្ព័ន្ធអ្នកផ្តល់សេវាម៉ូដែលរបស់អ្នក

ឧទាហរណ៍ TypeScript, .NET និង Rust ប្រើ Microsoft Foundry។ ឧទាហរណ៍
[Python](./solution/python/README.md) ប្រើអ្នកផ្តល់សេវាដែលឆបគ្នានឹង OpenAI ហើយឧទាហរណ៍ Java ខាងក្រោមប្រើ MiniMax។ កំណត់រចនាសម្ព័ន្ធតែ
អ្នកផ្តល់សេវាដែលភាសាដែលអ្នកជ្រើសរើសត្រូវការប៉ុណ្ណោះ។
សូមកំណត់រចនាសម្ព័ន្ធអ្នកផ្តល់សេវាតាមភាសាដែលអ្នកបានជ្រើសរើស។

សម្រាប់ TypeScript, .NET ឬ Rust សូមបង្កើតធនធាន Microsoft Foundry
ដាក់ឱ្យប្រើម៉ូដែលដែលសកម្ម ដូចជា `gpt-5.1`ហើយកំណត់អថេរបរិស្ថានទាំងនេះ៖

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

ប្រើឈ្មោះ deployment ក្នុងការហៅ API។ វាអាចខុសពីឈ្មោះម៉ូដែលមូលដ្ឋាន
។ សូមពិនិត្យ
[កាលវិភាគចូលនិវត្តន៍ម៉ូដែលរបស់ Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
មុននឹងជ្រើសរើសម៉ូដែល។

GitHub Models ត្រូវបានបញ្ឈប់នៅថ្ងៃទី 30 ខែកក្កដា ឆ្នាំ 2026។

### -1- ភ្ជាប់ទៅម៉ាស៊ីនមេ

ដំបូង យើងបង្កើត client របស់យើង៖

#### TypeScript

ប្រើ [ដំណោះស្រាយ TypeScript ដែលអាចដំណើរការបាន](solution/typescript/README.md) ជាមួយ Node.js 26.14.0។ វាប្រើ `@modelcontextprotocol/client@2.4.0` ហើយកំណត់ការស្វែងរកទំនើប៖

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

ប្រើ [មគ្គុទ្ទេសក៍ដំណោះស្រាយ Python](./solution/python/README.md) ដើម្បីដំឡើង
ភាពអាស្រ័យ កំណត់រចនាសម្ព័ន្ធអ្នកផ្តល់សេវា និងដំណើរការ client ពេញលេញ។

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

ក្នុងកូដខាងលើ យើងបាន៖

- នាំចូលបណ្ណាល័យដែលត្រូវការសម្រាប់ MCP
- បង្កើត client មួយ

#### .NET

ប្រើ [មគ្គុទ្ទេសក៍ដំណោះស្រាយ .NET](./solution/dotnet/README.md) ដើម្បីបង្កើត
ម៉ាស៊ីនមេ និង client មុនពេលដំណើរការឧទាហរណ៍។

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

ចាប់ផ្តើមម៉ាស៊ីនមេគណនា ដូចដែលបានពិពណ៌នានៅក្នុង
[មគ្គុទ្ទេសក៍ដំណោះស្រាយ Java](./solution/java/README.md).

ជាដំបូង អ្នកត្រូវបន្ថែមភាពអាស្រ័យ LangChain4j ទៅក្នុង `pom.xml` ឯកសាររបស់អ្នក។ បន្ថែមភាពអាស្រ័យទាំងនេះ ដើម្បីបើកការរួមបញ្ចូល MCP និង API MiniMax ដែលឆបគ្នានឹង OpenAI៖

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

កំណត់ API key របស់ MiniMax ហើយបើចង់ កំណត់ endpoint និងម៉ូដែលផងដែរ។
ម៉ូដែលលំនាំដើមគឺ `MiniMax-M3.1-Flash`; ប្រើ `MiniMax-M3` សម្រាប់ម៉ូដែលបច្ចុប្បន្ន
ផ្សេងទៀត។ តម្លៃចាស់ ឬតម្លៃផ្ទាល់ខ្លួនដែលបានបញ្ជាក់ `MINIMAX_MODEL_ID` ត្រូវបានបញ្ជូន
ទៅដោយមិនកែប្រែ; ភាពអាចប្រើបានអាស្រ័យលើ endpoint របស់អ្នក។ ប្រសិនបើ `OPENAI_BASE_URL`
មិនបានកំណត់ទេ `MINIMAX_REGION` គាំទ្រ `global_en` និង `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

ប្រសិនបើចង់ជ្រើសរើស endpoint តាមតំបន់វិញ សូមលុបចោល `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

បន្ទាប់មកបង្កើតថ្នាក់ Java client របស់អ្នក៖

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

ក្នុងកូដខាងលើ យើងបាន៖

- **បន្ថែមភាពអាស្រ័យ LangChain4j**: ត្រូវការសម្រាប់ការរួមបញ្ចូល MCP និង API MiniMax ដែលឆបគ្នានឹង OpenAI
- **នាំចូលបណ្ណាល័យ LangChain4j**: សម្រាប់ការរួមបញ្ចូល MCP និងមុខងារម៉ូដែលជជែក OpenAI
- **បង្កើត `ChatModel`**: បានកំណត់រចនាសម្ព័ន្ធឱ្យប្រើ MiniMax ជាមួយ API key, endpoint និង ID ម៉ូដែលដែលគាំទ្ររបស់ MiniMax របស់អ្នក
- **រៀបចំការដឹកជញ្ជូនតាម HTTP**: ភ្ជាប់ទៅម៉ាស៊ីនមេ MCP នៅ `http://127.0.0.1:8080/mcp` ដោយប្រើ Streamable HTTP។
- **បង្កើត client MCP**: ដែលនឹងគ្រប់គ្រងការទំនាក់ទំនងជាមួយម៉ាស៊ីនមេ
- **ប្រើការគាំទ្រ MCP ដែលមានស្រាប់របស់ LangChain4j**: ដែលធ្វើឱ្យការរួមបញ្ចូលរវាង LLM និងម៉ាស៊ីនមេ MCP កាន់តែងាយស្រួល

#### Rust

ដែលបានដាក់បញ្ចូលក្នុងឃ្លាំងកូដ [ដំណោះស្រាយ Rust](./solution/rust/README.md) ចាប់ផ្តើម
[គំរូ Rust first-server](../01-first-server/solution/rust/README.md) ជា
ដំណើរការកូន។ គម្រោងរបស់វាមានភាពអាស្រ័យទាំងនេះរួចហើយ៖

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> មិនមានបណ្ណាល័យ Rust ផ្លូវការសម្រាប់ OpenAI ទេ ប៉ុន្តែ `async-openai` crate នេះគឺជា [បណ្ណាល័យដែលសហគមន៍ថែទាំ](https://docs.rs/async-openai/latest/async_openai/) ហើយត្រូវបានប្រើប្រាស់ជាទូទៅ។

បើក `src/main.rs` ឯកសារ ហើយជំនួសមាតិការបស់វាដោយកូដខាងក្រោម៖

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

កូដនេះរៀបចំកម្មវិធី Rust ដែលភ្ជាប់ទៅម៉ាស៊ីនមេ MCP និង deployment ម៉ូដែល
Microsoft Foundry សម្រាប់អន្តរកម្មជាមួយ LLM។

> [!IMPORTANT]
> កំណត់ `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`និង
> `AZURE_OPENAI_DEPLOYMENT` មុនពេលដំណើរការកម្មវិធី។

ល្អណាស់ សម្រាប់ជំហានបន្ទាប់ យើងនឹងរាយបញ្ជីសមត្ថភាពរបស់ម៉ាស៊ីនមេ។

### -2- រាយបញ្ជីសមត្ថភាពរបស់ម៉ាស៊ីនមេ

ឥឡូវនេះ យើងនឹងភ្ជាប់ទៅម៉ាស៊ីនមេ ហើយស្នើសុំសមត្ថភាពរបស់វា៖

#### Typescript

ទាញយកស្គីមាឧបករណ៍ពេញលេញ។ កុំផ្ញើតែ `properties` របស់ពួកវាទៅម៉ូដែល៖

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

នេះជាអ្វីដែលយើងបានបន្ថែម៖

- រាយបញ្ជីធនធាន និងឧបករណ៍ រួចបង្ហាញពួកវា។ សម្រាប់ឧបករណ៍ យើងក៏រាយបញ្ជី `input_schema` (របស់ឧបករណ៍ `inputSchema` នៅក្នុងពិធីការ MCP) ដែលយើងនឹងប្រើនៅពេលក្រោយ។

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

ក្នុងកូដខាងលើ យើងបាន៖

- រាយបញ្ជីឧបករណ៍ដែលមាននៅលើម៉ាស៊ីនមេ MCP
- សម្រាប់ឧបករណ៍នីមួយៗ រាយឈ្មោះ ការពិពណ៌នា និងស្គីមារបស់វា។ យើងនឹងប្រើចំណុចចុងក្រោយនេះ ដើម្បីហៅឧបករណ៍ក្នុងពេលបន្តិចទៀត។

#### Java

បំណែកមេរៀននេះមិនស្នើសុំការអនុម័តទេ។
[ដំណោះស្រាយ Java](./solution/java/README.md) ភ្ជាប់អ្នកផ្តល់សេវាតាមរបៀបដែលទាមទារ
ការអនុម័តមុនពេលប្រតិបត្តិឧបករណ៍ដែលម៉ូដែលបានណែនាំ។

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

ក្នុងកូដខាងលើ យើងបាន៖

- បង្កើត `McpToolProvider` ដែលរកឃើញ និងចុះបញ្ជីឧបករណ៍ទាំងអស់ពីម៉ាស៊ីនមេ MCP ដោយស្វ័យប្រវត្តិ
- អ្នកផ្តល់សេវាឧបករណ៍គ្រប់គ្រងការបម្លែងរវាងស្គីមាឧបករណ៍ MCP និងទម្រង់ឧបករណ៍ LangChain4j នៅខាងក្នុង
- វិធីសាស្ត្រនេះលាក់បាំងដំណើរការរាយបញ្ជី និងបម្លែងឧបករណ៍ដោយដៃ

#### Rust

ការទាញយកឧបករណ៍ពីម៉ាស៊ីនមេ MCP ធ្វើឡើងដោយប្រើ `list_tools` method។ នៅក្នុង `main` function របស់អ្នក បន្ទាប់ពីរៀបចំ client MCP រួច សូមបន្ថែមកូដខាងក្រោម៖

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -3- បម្លែងសមត្ថភាពម៉ាស៊ីនមេទៅជាឧបករណ៍ LLM

បន្ទាប់ពីរាយបញ្ជីសមត្ថភាពម៉ាស៊ីនមេ ជំហានបន្ទាប់គឺបម្លែងវាទៅជាទម្រង់ដែល LLM យល់។ ពេលធ្វើដូច្នេះរួច យើងអាចផ្តល់សមត្ថភាពទាំងនេះជាឧបករណ៍ទៅ LLM របស់យើង។

#### TypeScript

បញ្ជូន MCP `inputSchema` ពេញលេញទៅកាន់ `parameters`របស់មុខងារម៉ូដែល។ រក្សា `type`, `properties`, `required`និងលក្ខខណ្ឌដែលដាក់ជាន់ក្នុងទាំងអស់ឱ្យនៅដដែល៖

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

1. ជាដំបូង យើងបង្កើតមុខងារបម្លែងដូចខាងក្រោម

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

    ក្នុងមុខងារខាងលើ `convert_to_llm_tools` យើងយកការឆ្លើយតបឧបករណ៍ MCP ហើយបម្លែងវាទៅជាទម្រង់ដែល LLM អាចយល់បាន។

2. បន្ទាប់មក យើងកែប្រែកូដ client ដើម្បីប្រើមុខងារនេះ ដូចតទៅ៖

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    នៅទីនេះ យើងបន្ថែមការហៅទៅ `convert_to_llm_tool` ដើម្បីបម្លែងការឆ្លើយតបឧបករណ៍ MCP ទៅជាទម្រង់ដែលយើងអាចបញ្ជូនឱ្យ LLM នៅពេលក្រោយ។

#### .NET

1. យើងបន្ថែមកូដដើម្បីបម្លែងការឆ្លើយតបឧបករណ៍ MCP ទៅជាទម្រង់ដែល LLM អាចយល់បាន

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

ក្នុងកូដខាងលើ យើងបាន៖

- បង្កើតមុខងារ `ConvertFrom` ដែលទទួលយកឈ្មោះ ការពិពណ៌នា និងស្គីមាបញ្ចូល។
- បង្កើត OpenAI `ChatTool` ពីស្គីមា JSON របស់ឧបករណ៍ MCP។

2. តោះមើលរបៀបកែប្រែកូដដែលមានស្រាប់ ដើម្បីប្រើមុខងារខាងលើ៖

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

ក្នុងកូដខាងលើ យើងបាន៖

- ធ្វើបច្ចុប្បន្នភាពមុខងារដើម្បីបម្លែងការឆ្លើយតបឧបករណ៍ MCP ទៅជាឧបករណ៍ LLM។ តោះរំលេចកូដដែលយើងបានបន្ថែម៖

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

បញ្ជូន `Tool.JsonSchema` ពេញលេញទៅកាន់ `ConvertFrom`រួមទាំង `type`, `properties`និង `required`។ ការបញ្ជូនតែ `properties` នឹងធ្វើឱ្យបាត់បង់លក្ខខណ្ឌផ្ទៀងផ្ទាត់។ fixture ម៉ូដែលមូលដ្ឋានផ្ទៀងផ្ទាត់ស្គីម៉ាពេញលេញនេះ។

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

ក្នុងកូដខាងលើ យើងបាន៖

- កំណត់ `Bot` interface សាមញ្ញមួយសម្រាប់អន្តរកម្មជាភាសាធម្មជាតិ
- ប្រើ `AiServices` របស់ LangChain4j ដើម្បីភ្ជាប់ LLM ទៅនឹងអ្នកផ្តល់សេវាឧបករណ៍ MCP ដោយស្វ័យប្រវត្តិ
- framework គ្រប់គ្រងការបម្លែងស្គីមាឧបករណ៍ និងការហៅមុខងារដោយស្វ័យប្រវត្តិនៅពីក្រោយឆាក
- វិធីសាស្ត្រនេះលុបបំបាត់ការបម្លែងឧបករណ៍ដោយដៃ - LangChain4j គ្រប់គ្រងភាពស្មុគស្មាញទាំងអស់នៃការបម្លែងឧបករណ៍ MCP ទៅជាទម្រង់ដែលឆបគ្នានឹង LLM

#### Rust

ដើម្បីបម្លែងការឆ្លើយតបឧបករណ៍ MCP ទៅជាទម្រង់ដែល LLM អាចយល់បាន យើងនឹងបន្ថែមមុខងារជំនួយមួយសម្រាប់រៀបចំបញ្ជីឧបករណ៍។ បន្ថែមកូដខាងក្រោមទៅក្នុង `main.rs` ឯកសាររបស់អ្នក នៅក្រោមមុខងារ `main` ។ វានឹងត្រូវបានហៅនៅពេលផ្ញើសំណើទៅ LLM៖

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

ល្អណាស់ ឥឡូវយើងបានត្រៀមរួចរាល់សម្រាប់ការគ្រប់គ្រងសំណើរបស់អ្នកប្រើហើយ ដូច្នេះតោះបន្តទៅជំហាននោះ។

### -4- គ្រប់គ្រងសំណើប្រអប់បញ្ចូលរបស់អ្នកប្រើ

ក្នុងផ្នែកនេះនៃកូដ យើងនឹងគ្រប់គ្រងសំណើរបស់អ្នកប្រើ។

#### TypeScript

ដំណោះស្រាយ [TypeScript](./solution/typescript/README.md) ផ្ទៀងផ្ទាត់ និងស្នើសុំ
ការអនុម័តលើអាគុយម៉ង់ដែលម៉ូដែលផ្តល់ឱ្យ។ បំណែកមេរៀនខាងក្រោម
ហៅឧបករណ៍ដោយស្វ័យប្រវត្តិ; កុំប្រើវាជាមួយឧបករណ៍ដែលមានផលប៉ះពាល់។ ដំណើរការ
`npm test` សម្រាប់ fixture ម៉ូដែលមូលដ្ឋាន; ការហៅ Azure OpenAI ផ្ទាល់ត្រូវការ
ព័ត៌មានសម្គាល់ ហើយមិនត្រូវបានរាប់បញ្ចូលក្នុងការសាកល្បងនោះទេ។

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

1. តោះបន្ថែមការនាំចូលមួយចំនួនដែលត្រូវការសម្រាប់ហៅ LLM

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. បន្ទាប់មក យើងបន្ថែមមុខងារដែលនឹងហៅ LLM។ បំណែកមេរៀននេះ
    ប្រតិបត្តិការហៅដោយស្វ័យប្រវត្តិ; ចំណែក
    [ដំណោះស្រាយ Python](./solution/python/README.md) ទាមទារការអនុម័តវិញ។
    ឧទាហរណ៍នេះប្រើម៉ូដែល
    ដែលសកម្ម `gpt-5.1` ។ សូមពិនិត្យ
    [កាលវិភាគចូលនិវត្តន៍ម៉ូដែលរបស់ Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    នៅពេលជ្រើសរើសម៉ូដែលសម្រាប់កម្មវិធីរបស់អ្នក។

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

    ក្នុងកូដខាងលើ យើងបាន៖

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. ជំហានចុងក្រោយ តោះធ្វើបច្ចុប្បន្នភាពកូដមេរបស់យើង៖

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    នោះហើយ គឺជាជំហានចុងក្រោយ។ នៅក្នុងកូដខាងលើ យើងកំពុង៖

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

ផ្នែកបង្រៀនខាងក្រោមប្រតិបត្តិឧបករណ៍ដែលបានណែនាំ ដោយមិនសុំការអនុម័តទេ។
ប្រើ [ដំណោះស្រាយ .NET](./solution/dotnet/README.md) ដើម្បីពិនិត្យ និងអនុម័ត
ឈ្មោះឧបករណ៍ និងអាគុយម៉ង់ មុនពេលប្រតិបត្តិ។

1. តោះបង្ហាញកូដសម្រាប់ផ្ញើសំណើ prompt ទៅ LLM៖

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

    នៅក្នុងកូដមុន យើងបាន៖

    - Fetched tools from the MCP server, `var tools = await GetMcpTools()`.
    - Defined a user prompt `userMessage`.
    - Constructor an options object specifying model and tools.
    - Made a request towards the LLM.

2. មួយជំហានចុងក្រោយ តោះមើលថាតើ LLM គិតថាយើងគួរហៅមុខងារមួយឬអត់៖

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

    នៅក្នុងកូដមុន យើងបាន៖

    - Looped through a list of function calls.
    - For each tool call, parse out name and arguments and call the tool on the MCP server using the MCP client. Finally we print the results.

នេះជាកូដទាំងមូល៖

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

នៅក្នុងកូដមុន យើងបាន៖

- ប្រើ prompt ជាភាសាធម្មតាសាមញ្ញ ដើម្បីធ្វើអន្តរកម្មជាមួយឧបករណ៍របស់ MCP server
- ក្របខ័ណ្ឌ LangChain4j គ្រប់គ្រងដោយស្វ័យប្រវត្តិនូវ៖
  - ការបម្លែង prompt របស់អ្នកប្រើទៅជាការហៅឧបករណ៍ នៅពេលចាំបាច់
  - ការហៅឧបករណ៍ MCP ដែលសមស្រប ដោយផ្អែកលើការសម្រេចចិត្តរបស់ LLM
  - ការគ្រប់គ្រងលំហូរសន្ទនារវាង LLM និង MCP server
- វិធីសាស្ត្រ `bot.chat()` ត្រឡប់ចម្លើយជាភាសាធម្មជាតិ ដែលអាចរួមបញ្ចូលលទ្ធផលពីការប្រតិបត្តិឧបករណ៍ MCP
- វិធីសាស្ត្រនេះផ្តល់នូវបទពិសោធន៍អ្នកប្រើប្រាស់យ៉ាងរលូន ដែលអ្នកប្រើមិនចាំបាច់ដឹងអំពីការអនុវត្ត MCP នៅពីក្រោយទេ

សម្រាប់ client ពេញលេញ រួមទាំងចំណុចប្រទាក់ `Bot` សូមមើល
[មគ្គុទ្ទេសក៍ដំណោះស្រាយ Java](./solution/java/README.md).

#### Rust

នេះជាកន្លែងដែលការងារភាគច្រើនកើតឡើង។ យើងនឹងហៅ LLM ដោយប្រើ prompt ដំបូងរបស់អ្នកប្រើ បន្ទាប់មកដំណើរការចម្លើយ ដើម្បីពិនិត្យថាតើត្រូវហៅឧបករណ៍ណាមួយឬអត់។ ប្រសិនបើត្រូវ យើងនឹងហៅឧបករណ៍ទាំងនោះ ហើយបន្តសន្ទនាជាមួយ LLM រហូតដល់លែងត្រូវការហៅឧបករណ៍ ហើយយើងទទួលបានចម្លើយចុងក្រោយ។

ផ្នែកបង្រៀនខាងក្រោមប្រតិបត្តិឧបករណ៍ដែលបានណែនាំ ដោយមិនសុំការអនុម័តទេ។
ប្រើ [ដំណោះស្រាយ Rust](./solution/rust/README.md) ដើម្បីពិនិត្យ និងអនុម័ត
ឈ្មោះឧបករណ៍ និងអាគុយម៉ង់ មុនពេលប្រតិបត្តិ។

យើងនឹងហៅ LLM ច្រើនដង ដូច្នេះតោះកំណត់មុខងារមួយដើម្បីគ្រប់គ្រងការហៅ LLM។ បន្ថែមមុខងារខាងក្រោមទៅក្នុង `main.rs` ឯកសារ៖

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

មុខងារនេះទទួលយក client របស់ LLM បញ្ជីសារមួយ (ដែលរួមបញ្ចូល prompt របស់អ្នកប្រើ)ឧបករណ៍ពី MCP server ហើយផ្ញើសំណើទៅ LLM ដោយត្រឡប់ចម្លើយមកវិញ។

ចម្លើយពី LLM នឹងមានអារេមួយនៃ `choices`។ យើងត្រូវដំណើរការលទ្ធផល ដើម្បីពិនិត្យថាតើមាន `tool_calls` ឬអត់។ វាប្រាប់យើងថា LLM កំពុងស្នើឱ្យហៅឧបករណ៍ជាក់លាក់មួយ ដោយប្រើអាគុយម៉ង់។ បន្ថែមកូដខាងក្រោមទៅផ្នែកខាងក្រោមនៃ `main.rs` ឯកសាររបស់អ្នក ដើម្បីកំណត់មុខងារសម្រាប់គ្រប់គ្រងចម្លើយរបស់ LLM៖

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

ប្រសិនបើមាន `tool_calls` វានឹងស្រង់ព័ត៌មានអំពីឧបករណ៍ ហៅ MCP server ដោយប្រើសំណើឧបករណ៍ ហើយបន្ថែមលទ្ធផលទៅក្នុងសារសន្ទនា។ បន្ទាប់មក វាបន្តសន្ទនាជាមួយ LLM ហើយសារត្រូវបានធ្វើបច្ចុប្បន្នភាពជាមួយចម្លើយរបស់ assistant និងលទ្ធផលនៃការហៅឧបករណ៍។

ដើម្បីស្រង់ព័ត៌មានអំពីការហៅឧបករណ៍ដែល LLM ត្រឡប់មកសម្រាប់ការហៅ MCP យើងនឹងបន្ថែមមុខងារជំនួយមួយទៀត ដើម្បីស្រង់អ្វីៗទាំងអស់ដែលត្រូវការសម្រាប់ធ្វើការហៅ។ បន្ថែមកូដខាងក្រោមទៅផ្នែកខាងក្រោមនៃ `main.rs` ឯកសាររបស់អ្នក៖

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

នៅពេលមានធាតុផ្សំទាំងអស់រួចរាល់ ឥឡូវយើងអាចគ្រប់គ្រង prompt ដំបូងរបស់អ្នកប្រើ និងហៅ LLM បាន។ ធ្វើបច្ចុប្បន្នភាព `main` មុខងាររបស់អ្នក ដើម្បីបញ្ចូលកូដខាងក្រោម៖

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

វានឹងសួរ LLM ដោយប្រើ prompt ដំបូងរបស់អ្នកប្រើ ដែលស្នើឱ្យបូកលេខពីរ ហើយដំណើរការចម្លើយ ដើម្បីគ្រប់គ្រងការហៅឧបករណ៍ដោយថាមវន្ត។

អស្ចារ្យណាស់ អ្នកធ្វើបានហើយ!

## កិច្ចការ

យកកូដពីលំហាត់ ហើយពង្រីក server ដោយបន្ថែមឧបករណ៍មួយចំនួនទៀត។ បន្ទាប់មក បង្កើត client ជាមួយ LLM ដូចក្នុងលំហាត់ ហើយសាកល្បងវាជាមួយ prompt ផ្សេងៗ ដើម្បីប្រាកដថាឧបករណ៍ server ទាំងអស់របស់អ្នកត្រូវបានហៅដោយថាមវន្ត។ ការបង្កើត client តាមវិធីនេះផ្តល់បទពិសោធន៍អ្នកប្រើប្រាស់ដ៏ល្អ ព្រោះអ្នកប្រើអាចប្រើ prompt ជំនួសឱ្យពាក្យបញ្ជា client ជាក់លាក់ ហើយមិនចាំបាច់ដឹងថាមានការហៅ MCP server នៅពីក្រោយទេ។

## ដំណោះស្រាយ

[ដំណោះស្រាយ](./solution/README.md)

## ចំណុចសំខាន់ៗ

- ការបន្ថែម LLM ទៅក្នុង client របស់អ្នកផ្តល់វិធីកាន់តែល្អសម្រាប់អ្នកប្រើធ្វើអន្តរកម្មជាមួយ MCP Server។
- អ្នកត្រូវបម្លែងចម្លើយពី MCP Server ទៅជាអ្វីមួយដែល LLM អាចយល់បាន។

## ពិនិត្យការយល់ដឹងរបស់អ្នក

តើម៉ូដែលប្រតិបត្តិឧបករណ៍ MCP ដោយផ្ទាល់ឬ? ទេ។ client ទទួលបានជម្រើសឧបករណ៍របស់
ម៉ូដែល ហើយហៅ server។ client ខ្លះបញ្ជូនលទ្ធផលត្រឡប់ទៅ
ម៉ូដែលវិញ ចំណែកឧទាហរណ៍ TypeScript និង .NET បោះពុម្ពលទ្ធផលជំនួសវិញ។

## គំរូ

- [ម៉ាស៊ីនគិតលេខ Java](../samples/java/calculator/README.md)
- [ម៉ាស៊ីនគិតលេខ .NET](../../../../03-GettingStarted/samples/csharp)
- [ម៉ាស៊ីនគិតលេខ JavaScript](../samples/javascript/README.md)
- [ម៉ាស៊ីនគិតលេខ TypeScript](../samples/typescript/README.md)
- [ម៉ាស៊ីនគិតលេខ Python](../../../../03-GettingStarted/samples/python)
- [ម៉ាស៊ីនគិតលេខ Rust](../../../../03-GettingStarted/samples/rust)

## ធនធានបន្ថែម

## បន្ទាប់ជាអ្វី?

- បន្ទាប់៖ [ការប្រើប្រាស់ server ដោយប្រើ Visual Studio Code](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->