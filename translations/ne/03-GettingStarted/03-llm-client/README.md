# LLM सहित क्लाइन्ट सिर्जना गर्दै

यो पाठ लक्षित छ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**स्तर:** सुरुआती। **योजना अनुमान:** सेटअप बाहेक ४५–९० मिनेट
र सेवा उपलब्ध गराउने काम। **पूर्वापेक्षा:** [क्लाइन्ट सिर्जना गर्नुहोस्](../02-client/README.md).
केही उदाहरणहरूका लागि बाह्य मोडेल सेवा र प्रमाणहरू आवश्यक हुन्छन्।

**मार्ग:** [अघिल्लो: क्लाइन्ट सिर्जना गर्नुहोस्](../02-client/README.md) |
[अर्को: VS Code](../04-vscode/README.md).

> [!NOTE]
> Java क्लाइन्टले यहाँ Streamable HTTP मार्फत जडान गर्छ
> `http://127.0.0.1:8080/mcp`। Java calculator सर्भरले MCP
> `2026-07-28` आधुनिक खोज प्रक्रियामार्फत, पुरानो वैकल्पिक उपायबिना, वार्ता गर्छ।

अहिलेसम्म, तपाईंले सर्भर र त्यसलाई प्रत्यक्ष रूपमा कल गर्ने क्लाइन्ट सिर्जना गर्नुभएको छ। यस
पाठमा, तपाईं क्लाइन्टमा एउटा ठूलो भाषा मोडेल (LLM) थप्नुहुन्छ। मोडेलले
प्राकृतिक भाषामा गरिएको अनुरोधको अर्थ बुझेर MCP उपकरण सुझाउन सक्छ; त्यसपछि क्लाइन्टले
त्यो उपकरण कल सर्भरमा पठाउँछ। साइड इफेक्ट हुने कार्यहरू गर्न दिनुअघि उपकरण कलहरू जाँच्नुहोस्।
Python, TypeScript, .NET, Java र Rust का समाधानहरूमा स्वीकृति मागिन्छ। अभ्यासका लागि विश्वासिलो, विनाशकारी प्रभाव नपार्ने उपकरणहरू मात्र प्रयोग गर्नुहोस्।
तलका शिक्षण अंशहरूमा स्वीकृतिका यी जाँचहरू सबै समावेश छैनन्; असुरक्षित अंश प्रतिलिपि गर्नुको सट्टा
लिङ्क गरिएका पूर्ण समाधानहरू प्रयोग गर्नुहोस्।
प्रम्प्टहरू, उपकरण परिभाषाहरू र केही उदाहरणहरूमा उपकरणका नतिजाहरू मोडेल प्रदायकलाई पठाइन्छन्।
संवेदनशील डेटा प्रयोग नगर्नुहोस्, र प्रदायकका सर्त तथा लागत जाँच्नुहोस्।
मोडेल प्रदायकका सर्त तथा लागत जाँच्नुहोस्।

## अवलोकन

क्लाइन्टले सर्भरका उपकरणहरू मोडेललाई कसरी उपलब्ध गराउँछ र सुझाइएको
उपकरण कल कसरी सम्हाल्छ भन्ने सिक्नुहोस्।

## सिकाइका उद्देश्यहरू

यो पाठको अन्त्यसम्ममा, तपाईंले निम्न काम गर्न सक्नुहुनेछ:

- LLM सहित क्लाइन्ट सिर्जना गर्ने।
- LLM प्रयोग गरेर MCP सर्भरसँग सहज रूपमा अन्तरक्रिया गर्ने।
- क्लाइन्टतर्फको अन्तिम प्रयोगकर्ताको अनुभव सुधार्ने।

## विधि

क्लाइन्टले सर्भरसँग यसरी अन्तरक्रिया गर्नेछ:

1. सर्भरमा जडान गरी यसका उपकरणहरू र तिनका इनपुट स्किमाहरूको सूची प्राप्त गर्नुहोस्।
1. प्रयोगकर्ताको अनुरोध र उपकरण परिभाषाहरू मोडेललाई पठाउनुहोस्।
1. मोडेलले उपकरण कल सुझाएमा, त्यो कल सर्भरमा पठाउनुहोस्।
1. सर्भरले फर्काएको नतिजा जाँच्नुहोस्।

## अभ्यास: LLM सहित क्लाइन्ट सिर्जना गर्दै

यस अभ्यासमा, हामी आफ्नो क्लाइन्टमा LLM थप्न सिक्नेछौँ।
एउटा भाषा छान्नुहोस् र निर्भरता,
आदेशहरू, अपेक्षित व्यवहार र समस्या समाधानसम्बन्धी जानकारीका लागि त्यसको लिङ्क गरिएको समाधान मार्गनिर्देशन पालना गर्नुहोस्। कोडका उदाहरणहरूले
हरेक चरण देखाउँछन्; ती सबै आफैँमा चल्ने प्रोग्राम होइनन्।

### आफ्नो मोडेल प्रदायक कन्फिगर गर्नुहोस्

TypeScript, .NET र Rust का उदाहरणहरूले Microsoft Foundry प्रयोग गर्छन्।
[Python को उदाहरण](./solution/python/README.md) OpenAI सँग मिल्दो
प्रदायक प्रयोग गर्छ, र तलको Java उदाहरणले MiniMax प्रयोग गर्छ। तपाईंले रोजेको भाषाका लागि आवश्यक प्रदायक मात्र कन्फिगर गर्नुहोस्।
आफूले रोजेको भाषाका लागि आवश्यक प्रदायक मात्र कन्फिगर गर्नुहोस्।

TypeScript, .NET वा Rust का लागि Microsoft Foundry स्रोत सिर्जना गरी,
सक्रिय मोडेल तैनाथ गर्नुहोस्, जस्तै `gpt-5.1`, अनि यी वातावरण चरहरू सेट गर्नुहोस्:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

API कलहरूमा तैनाथीको नाम प्रयोग गर्नुहोस्। यो अन्तर्निहित मोडेलको नामभन्दा फरक हुन सक्छ। मोडेल छनोट गर्नुअघि
जाँच्नुहोस्
[Microsoft Foundry मोडेल अवकाश तालिका](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
।

GitHub Models २०२६ जुलाई ३० मा अवकाशित भयो।

### -१- सर्भरमा जडान गर्नुहोस्

पहिले आफ्नो क्लाइन्ट सिर्जना गरौँ:

#### TypeScript

प्रयोग गर्नुहोस् [चलाउन मिल्ने TypeScript समाधान](solution/typescript/README.md) Node.js 26.14.0 सहित। यसले प्रयोग गर्छ `@modelcontextprotocol/client@2.4.0` र आधुनिक खोज प्रक्रिया अनिवार्य बनाउँछ:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

निर्भरता स्थापना गर्न [Python समाधान मार्गनिर्देशन](./solution/python/README.md) प्रयोग गर्नुहोस्
र प्रदायक कन्फिगर गरी पूर्ण क्लाइन्ट चलाउनुहोस्।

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

माथिको कोडमा हामीले:

- MCP का लागि आवश्यक पुस्तकालयहरू आयात गरेका छौँ
- क्लाइन्ट सिर्जना गरेका छौँ

#### .NET

निर्माण गर्न [.NET समाधान मार्गनिर्देशन](./solution/dotnet/README.md) प्रयोग गर्नुहोस्
र उदाहरण चलाउनुअघि सर्भर तथा क्लाइन्ट बनाउनुहोस्।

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

Java समाधान मार्गनिर्देशनमा बताएअनुसार calculator सर्भर सुरु गर्नुहोस्
[Java समाधान मार्गनिर्देशन](./solution/java/README.md).

पहिले, आफ्नो `pom.xml` फाइलमा LangChain4j निर्भरताहरू थप्नुपर्नेछ। MCP एकीकरण र OpenAI-सँग मिल्दो MiniMax API सक्षम गर्न यी निर्भरताहरू थप्नुहोस्:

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

आफ्नो MiniMax API कुञ्जी र वैकल्पिक रूपमा endpoint तथा मोडेल सेट गर्नुहोस्।
पूर्वनिर्धारित मोडेल `MiniMax-M3.1-Flash`हो; अर्को `MiniMax-M3` हालको मोडेलका लागि प्रयोग गर्नुहोस्
स्पष्ट रूपमा दिइएका पुराना वा आफूले अनुकूलित गरेका `MINIMAX_MODEL_ID` मानहरू जस्ताको तस्तै पठाइन्छन्
उपलब्धता तपाईंको endpoint मा निर्भर हुन्छ। यदि `OPENAI_BASE_URL`
सेट गरिएको छैन भने, `MINIMAX_REGION` ले समर्थन गर्छ `global_en` र `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

क्षेत्रअनुसार endpoint चयन गर्न, यसको सट्टा छोड्नुहोस् `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

त्यसपछि आफ्नो Java क्लाइन्ट क्लास सिर्जना गर्नुहोस्:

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

माथिको कोडमा हामीले:

- **LangChain4j निर्भरताहरू थपेका छौँ**: MCP एकीकरण र OpenAI-सँग मिल्दो MiniMax API का लागि आवश्यक
- **LangChain4j पुस्तकालयहरू आयात गरेका छौँ**: MCP एकीकरण र OpenAI च्याट मोडेलको कार्यक्षमताका लागि
- **एउटा `ChatModel`**: सिर्जना गरी, आफ्नो MiniMax API कुञ्जी, endpoint र समर्थित मोडेल ID प्रयोग गर्न कन्फिगर गरेका छौँ
- **HTTP यातायात सेटअप गरेका छौँ**: यहाँको MCP सर्भरमा जडान गर्न `http://127.0.0.1:8080/mcp` Streamable HTTP प्रयोग गरेर।
- **MCP क्लाइन्ट सिर्जना गरेका छौँ**: जसले सर्भरसँगको सञ्चार सम्हाल्नेछ
- **LangChain4j को अन्तर्निर्मित MCP समर्थन प्रयोग गरेका छौँ**: जसले LLM र MCP सर्भरबीचको एकीकरण सरल बनाउँछ

#### Rust

चेकइन गरिएको [Rust समाधान](./solution/rust/README.md) सुरु गर्छ
[पहिलो-सर्भर Rust नमुना](../01-first-server/solution/rust/README.md) लाई
चाइल्ड प्रक्रियाका रूपमा। यसको परियोजनामा यी निर्भरताहरू पहिल्यै समावेश छन्:

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> OpenAI का लागि आधिकारिक Rust पुस्तकालय छैन, तर `async-openai` क्रेट [समुदायले मर्मतसम्भार गर्ने पुस्तकालय](https://docs.rs/async-openai/latest/async_openai/) हो र सामान्यतया प्रयोग गरिन्छ।

खोल्नुहोस् `src/main.rs` फाइल, र यसको सामग्रीलाई निम्न कोडले बदल्नुहोस्:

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

यो कोडले MCP सर्भर र LLM अन्तरक्रियाका लागि
Microsoft Foundry मोडेल तैनाथीमा जडान हुने Rust अनुप्रयोग सेटअप गर्छ।

> [!IMPORTANT]
> सेट गर्नुहोस् `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`, र
> `AZURE_OPENAI_DEPLOYMENT` अनुप्रयोग चलाउनुअघि।

राम्रो, अब अर्को चरणमा सर्भरका क्षमताहरूको सूची प्राप्त गरौँ।

### -२- सर्भरका क्षमताहरूको सूची प्राप्त गर्नुहोस्

अब हामी सर्भरमा जडान गरेर यसका क्षमताहरू सोध्नेछौँ:

#### TypeScript

उपकरणका पूर्ण स्किमाहरू प्राप्त गर्नुहोस्। मोडेललाई तिनका `properties` मात्र नपठाउनुहोस्:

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

हामीले थपेको कुरा यस्तो छ:

- स्रोत र उपकरणहरूको सूची बनाइ तिनलाई छाप्यौँ। उपकरणहरूका लागि हामीले `input_schema` (उपकरणको `inputSchema` MCP प्रोटोकलमा) पनि सूची बनायौँ, जुन हामी पछि प्रयोग गर्नेछौँ।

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

माथिको कोडमा हामीले:

- MCP सर्भरमा उपलब्ध उपकरणहरूको सूची बनायौँ
- हरेक उपकरणका लागि नाम, विवरण र त्यसको स्किमा सूचीबद्ध गर्‍यौँ। पछिल्लो कुरा हामी उपकरणहरू कल गर्न चाँडै प्रयोग गर्नेछौँ।

#### Java

यो शिक्षण अंशले स्वीकृति माग्दैन।
[Java समाधान](./solution/java/README.md) प्रदायकलाई यसरी र्‍याप गर्छ कि
मोडेलले सुझाएको उपकरण कार्यान्वयन गर्नुअघि स्वीकृति आवश्यक पर्छ।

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

माथिको कोडमा हामीले:

- एउटा `McpToolProvider` सिर्जना गरेका छौँ, जसले MCP सर्भरका सबै उपकरण स्वतः पत्ता लगाएर दर्ता गर्छ
- उपकरण प्रदायकले MCP उपकरण स्किमा र LangChain4j को उपकरण ढाँचाबीचको रूपान्तरण आन्तरिक रूपमा सम्हाल्छ
- यो तरिकाले उपकरणहरू म्यानुअल रूपमा सूचीबद्ध गर्ने र रूपान्तरण गर्ने प्रक्रिया हटाउँछ

#### Rust

MCP सर्भरबाट उपकरणहरू प्राप्त गर्न `list_tools` विधि प्रयोग गरिन्छ। आफ्नो `main` फङ्सनमा, MCP क्लाइन्ट सेटअप गरेपछि, निम्न कोड थप्नुहोस्:

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -३- सर्भरका क्षमताहरूलाई LLM उपकरणमा रूपान्तरण गर्नुहोस्

सर्भरका क्षमताहरू सूचीबद्ध गरेपछिको अर्को चरण तिनलाई LLM ले बुझ्ने ढाँचामा रूपान्तरण गर्नु हो। त्यसपछि हामी यी क्षमताहरूलाई आफ्नो LLM का उपकरणका रूपमा उपलब्ध गराउन सक्छौँ।

#### TypeScript

पूर्ण MCP `inputSchema` लाई मोडेल फङ्सनको `parameters`का रूपमा पठाउनुहोस्। `type`, `properties`, `required`र भित्रका कुनै पनि प्रतिबन्धहरू जस्ताको तस्तै राख्नुहोस्:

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

1. पहिले, निम्न रूपान्तरण फङ्सन सिर्जना गरौँ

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

    माथिको फङ्सनमा `convert_to_llm_tools` हामी MCP उपकरणको प्रतिक्रिया लिएर LLM ले बुझ्न सक्ने ढाँचामा रूपान्तरण गर्छौँ।

2. अब, निम्नानुसार यो फङ्सन प्रयोग गर्न आफ्नो क्लाइन्ट कोड अद्यावधिक गरौँ:

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    यहाँ, हामी `convert_to_llm_tool` लाई कल गरेर MCP उपकरणको प्रतिक्रियालाई पछि LLM लाई दिन मिल्ने कुरामा रूपान्तरण गर्दैछौँ।

#### .NET

1. MCP उपकरणको प्रतिक्रियालाई LLM ले बुझ्न सक्ने कुरामा रूपान्तरण गर्ने कोड थपौँ

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

माथिको कोडमा हामीले:

- एउटा फङ्सन सिर्जना गरेका छौँ `ConvertFrom` जसले नाम, विवरण र इनपुट स्किमा लिन्छ।
- एउटा OpenAI `ChatTool` MCP उपकरणको JSON स्किमाबाट सिर्जना गरेका छौँ।

2. माथिको यो फङ्सनको फाइदा लिन पहिलेको कोड कसरी अद्यावधिक गर्न सकिन्छ, हेरौँ:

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

माथिको कोडमा, हामीले:

- MCP उपकरणको प्रतिक्रियालाई LLM उपकरणमा रूपान्तरण गर्न फङ्सन अद्यावधिक गरेका छौँ। थपिएको कोडलाई हेरौँ:

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

पूरा `Tool.JsonSchema` लाई पास गर्नुहोस् `ConvertFrom`, जसमा `type`, `properties`र `required`समेत पर्छन्। केवल `properties` पास गर्दा प्रमाणीकरणसम्बन्धी प्रतिबन्धहरू हराउँछन्। स्थानीय मोडेल फिक्स्चरले यो पूर्ण स्किमा प्रमाणित गर्छ।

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

माथिको कोडमा हामीले:

- एउटा सरल `Bot` प्राकृतिक भाषामा अन्तरक्रिया गर्नका लागि इन्टरफेस परिभाषित गरेका छौँ
- LangChain4j को `AiServices` LLM लाई MCP उपकरण प्रदायकसँग स्वतः बाँध्न प्रयोग गरेका छौँ
- फ्रेमवर्कले उपकरण स्किमा रूपान्तरण र फङ्सन कलिङ पर्दापछाडि स्वतः सम्हाल्छ
- यस तरिकाले म्यानुअल उपकरण रूपान्तरण आवश्यक पर्दैन — MCP उपकरणहरूलाई LLM-सँग मिल्ने ढाँचामा रूपान्तरण गर्ने सबै जटिलता LangChain4j ले सम्हाल्छ

#### Rust

MCP उपकरणको प्रतिक्रियालाई LLM ले बुझ्न सक्ने ढाँचामा रूपान्तरण गर्न, उपकरणहरूको सूचीलाई ढाँचाबद्ध गर्ने सहायक फङ्सन थप्नेछौँ। आफ्नो `main.rs` फाइलमा `main` फङ्सनको तल निम्न कोड थप्नुहोस्। LLM लाई अनुरोध गर्दा यो कल गरिनेछ:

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

राम्रो, अब हामीले प्रयोगकर्ताका अनुरोधहरू सम्हाल्ने व्यवस्था गरेका छैनौँ, त्यसैले अब त्यसमा लागौँ।

### -४- प्रयोगकर्ताको प्रम्प्ट अनुरोध सम्हाल्नुहोस्

कोडको यो भागमा, हामी प्रयोगकर्ताका अनुरोधहरू सम्हाल्नेछौँ।

#### TypeScript

यो [TypeScript समाधान](./solution/typescript/README.md) ले प्रमाणीकरण गर्छ र मोडेलले दिएका आर्गुमेन्टका लागि
स्वीकृति माग्छ। तलको शिक्षण अंशले उपकरणहरू स्वचालित रूपमा कल गर्छ; साइड इफेक्ट हुने उपकरणहरूसँग यसलाई प्रयोग नगर्नुहोस्। स्थानीय मोडेल फिक्स्चरका लागि
चलाउनुहोस्; प्रत्यक्ष Azure OpenAI कलका लागि
`npm test` प्रमाणहरू आवश्यक हुन्छन्, र त्यो परीक्षणमा समावेश छैन।
प्रमाणहरू र त्यो परीक्षणको दायराबाहिर छन्।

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

1. LLM कल गर्न आवश्यक केही आयातहरू थपौँ

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. अब, LLM कल गर्ने फङ्सन थपौँ। यो शिक्षण अंशले
    कलहरू स्वतः कार्यान्वयन गर्छ;
    [Python समाधान](./solution/python/README.md) को सट्टा स्वीकृति आवश्यक पर्छ।
    यो उदाहरणले
    सक्रिय `gpt-5.1` मोडेल प्रयोग गर्छ। आफ्नो अनुप्रयोगका लागि मोडेल छनोट गर्दा
    [Microsoft Foundry मोडेल अवकाश तालिका](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    जाँच्नुहोस्।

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

    माथिको कोडमा हामीले:

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. अन्तिम चरण, अब हाम्रो मुख्य कोड अद्यावधिक गरौँ:

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    त्यति हो, यो अन्तिम चरण थियो। माथिको कोडमा हामी:

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

निम्न शिक्षण अंशहरूले सुझाव गरिएका उपकरणहरू स्वीकृतिबिना कार्यान्वयन गर्छन्।
प्रयोग गर्नुहोस् [.NET समाधान](./solution/dotnet/README.md) समीक्षा गर्न र स्वीकृत गर्न
कार्यान्वयन गर्नुअघि उपकरणको नाम र तर्कहरू।

1. LLM prompt अनुरोध गर्न केही कोड हेरौँ:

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

    अघिल्लो कोडमा हामीले:

    - Fetched tools from the MCP server, `var tools = await GetMcpTools()`.
    - Defined a user prompt `userMessage`.
    - Constructor an options object specifying model and tools.
    - Made a request towards the LLM.

2. अन्तिम चरण, LLM ले हामीले कुनै function call गर्नुपर्छ भन्ने सोच्छ कि भनेर हेरौँ:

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

    अघिल्लो कोडमा हामीले:

    - Looped through a list of function calls.
    - For each tool call, parse out name and arguments and call the tool on the MCP server using the MCP client. Finally we print the results.

यहाँ पूरा कोड छ:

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

अघिल्लो कोडमा हामीले:

- MCP सर्भरका उपकरणहरूसँग अन्तरक्रिया गर्न सरल प्राकृतिक भाषा prompt हरू प्रयोग गर्‍यौँ
- LangChain4j framework ले स्वचालित रूपमा यी कुराहरू सम्हाल्छ:
  - आवश्यक पर्दा प्रयोगकर्ता prompt हरूलाई उपकरण कलमा रूपान्तरण गर्ने
  - LLM को निर्णयका आधारमा उपयुक्त MCP उपकरणहरू कल गर्ने
  - LLM र MCP सर्भरबीचको संवाद प्रवाह व्यवस्थापन गर्ने
- त्यो `bot.chat()` विधिले प्राकृतिक भाषा प्रतिक्रियाहरू फर्काउँछ, जसमा MCP उपकरण कार्यान्वयनबाट आएका परिणामहरू समावेश हुन सक्छन्
- यो तरिकाले प्रयोगकर्तालाई सहज अनुभव दिन्छ, जहाँ उनीहरूले अन्तर्निहित MCP कार्यान्वयनबारे जान्नुपर्दैन

पूरा client का लागि, जसमा `Bot` interface समावेश छ, हेर्नुहोस्
[Java समाधान मार्गदर्शिका](./solution/java/README.md).

#### Rust

अधिकांश काम यहीँ हुन्छ। हामी प्रारम्भिक प्रयोगकर्ता prompt सहित LLM लाई कल गर्नेछौँ, त्यसपछि कुनै उपकरण कल गर्नुपर्ने छ कि छैन भनेर प्रतिक्रिया जाँच्नेछौँ। यदि कल गर्नुपर्ने भए, हामी ती उपकरणहरू कल गर्नेछौँ र थप उपकरण कल गर्नुपर्ने नहुने तथा अन्तिम प्रतिक्रिया प्राप्त नहुनेसम्म LLM सँगको संवाद जारी राख्नेछौँ।

निम्न शिक्षण अंशले सुझाव गरिएका उपकरणहरू स्वीकृतिबिना कार्यान्वयन गर्छ।
प्रयोग गर्नुहोस् [Rust समाधान](./solution/rust/README.md) समीक्षा गरी स्वीकृति दिन
कार्यान्वयन हुनुअघि उपकरणको नाम र तर्कहरू।

हामी LLM लाई धेरै पटक कल गर्नेछौँ, त्यसैले LLM कल सम्हाल्ने function परिभाषित गरौँ। तपाईंको `main.rs` फाइलमा निम्न function थप्नुहोस्:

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

यो function ले LLM client, सन्देशहरूको सूची (प्रयोगकर्ता prompt सहित), MCP सर्भरका उपकरणहरू लिन्छ र LLM लाई अनुरोध पठाउँछ अनि प्रतिक्रिया फर्काउँछ।

LLM बाट आएको प्रतिक्रियामा `choices`को array हुनेछ। कुनै `tool_calls` छन् कि छैनन् भनेर हेर्न हामीले नतिजा जाँच्नुपर्नेछ। यसले LLM ले कुनै खास उपकरणलाई तर्कहरू सहित कल गर्न अनुरोध गरिरहेको छ कि छैन भन्ने बताउँछ। LLM प्रतिक्रियालाई सम्हाल्ने function परिभाषित गर्न तपाईंको `main.rs` फाइलको अन्त्यमा निम्न कोड थप्नुहोस्:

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

यदि `tool_calls` छन् भने, यसले उपकरणसम्बन्धी जानकारी निकाल्छ, उपकरण अनुरोधसहित MCP सर्भरलाई कल गर्छ र नतिजाहरूलाई संवाद सन्देशहरूमा थप्छ। त्यसपछि यसले LLM सँगको संवाद जारी राख्छ र सहायकको प्रतिक्रिया तथा उपकरण कलका नतिजाहरूसहित सन्देशहरू अद्यावधिक हुन्छन्।

MCP कलका लागि LLM ले फर्काउने उपकरण कलसम्बन्धी जानकारी निकाल्न, कल गर्न आवश्यक सबै कुरा निकाल्ने अर्को सहायक function थप्नेछौँ। तपाईंको `main.rs` फाइलको अन्त्यमा निम्न कोड थप्नुहोस्:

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

सबै कुरा तयार भएपछि, अब हामी प्रारम्भिक प्रयोगकर्ता prompt सम्हालेर LLM लाई कल गर्न सक्छौँ। तपाईंको `main` function मा निम्न कोड थप्नुहोस्:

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

यसले दुई सङ्ख्याको योगफल निकाल्न अनुरोध गर्ने प्रारम्भिक प्रयोगकर्ता prompt सहित LLM लाई सोध्नेछ र उपकरण कलहरू गतिशील रूपमा सम्हाल्न प्रतिक्रियालाई प्रशोधन गर्नेछ।

बढिया, तपाईंले यो गर्नुभयो!

## अभ्यास

अभ्यासको कोड लिएर सर्भरमा थप उपकरणहरू थप्नुहोस्। त्यसपछि अभ्यासमा जस्तै LLM सहितको client बनाउनुहोस् र विभिन्न prompt हरू प्रयोग गरेर परीक्षण गर्नुहोस्, ताकि तपाईंका सबै सर्भर उपकरणहरू गतिशील रूपमा कल हुन्छन् भन्ने सुनिश्चित होस्। client बनाउने यो तरिकाले अन्तिम प्रयोगकर्तालाई उत्कृष्ट अनुभव दिन्छ, किनकि उनीहरूले ठ्याक्कै client आदेशहरू दिनुको सट्टा prompt हरू प्रयोग गर्न सक्छन् र कुनै MCP सर्भर कल भइरहेको छ भन्नेबारे अनभिज्ञ रहन सक्छन्।

## समाधान

[समाधान](./solution/README.md)

## मुख्य निष्कर्षहरू

- आफ्नो client मा LLM थप्दा प्रयोगकर्ताहरूले MCP सर्भरहरूसँग अझ राम्रो तरिकाले अन्तरक्रिया गर्न सक्छन्।
- तपाईंले MCP सर्भरको प्रतिक्रियालाई LLM ले बुझ्न सक्ने स्वरूपमा रूपान्तरण गर्नुपर्छ।

## आफ्नो बुझाइ जाँच्नुहोस्

के मोडेलले MCP उपकरण सीधै कार्यान्वयन गर्छ? गर्दैन। client ले मोडेलको
उपकरण छनोट प्राप्त गर्छ र सर्भरलाई कल गर्छ। केही client ले नतिजा
मोडेललाई फर्काउँछन्; TypeScript र .NET का उदाहरणहरूले भने त्यसलाई छाप्छन्।

## नमुनाहरू

- [Java क्याल्कुलेटर](../samples/java/calculator/README.md)
- [.NET क्याल्कुलेटर](../../../../03-GettingStarted/samples/csharp)
- [JavaScript क्याल्कुलेटर](../samples/javascript/README.md)
- [TypeScript क्याल्कुलेटर](../samples/typescript/README.md)
- [Python क्याल्कुलेटर](../../../../03-GettingStarted/samples/python)
- [Rust क्याल्कुलेटर](../../../../03-GettingStarted/samples/rust)

## थप स्रोतहरू

## अब के गर्ने

- अर्को: [Visual Studio Code प्रयोग गरेर सर्भर उपभोग गर्ने](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->