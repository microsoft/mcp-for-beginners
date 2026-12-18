# LLM के साथ क्लाइंट बनाना

यह पाठ लक्षित है [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**स्तर:** शुरुआती। **अनुमानित समय:** सेटअप को छोड़कर 45–90 मिनट
और सेवा का प्रावधान। **पूर्वापेक्षा:** [क्लाइंट बनाएँ](../02-client/README.md).
कुछ उदाहरणों के लिए बाहरी मॉडल सेवा और क्रेडेंशियल की आवश्यकता होती है।

**पाठ्यक्रम:** [पिछला: क्लाइंट बनाएँ](../02-client/README.md) |
[अगला: VS Code](../04-vscode/README.md).

> [!NOTE]
> Java क्लाइंट Streamable HTTP के माध्यम से कनेक्ट होते हैं
> `http://127.0.0.1:8080/mcp`। Java कैलकुलेटर सर्वर MCP के साथ बातचीत करता है
> `2026-07-28` बिना किसी पुराने फ़ॉलबैक के आधुनिक डिस्कवरी के माध्यम से।

अब तक, आपने एक सर्वर और ऐसा क्लाइंट बनाया है जो उसे सीधे कॉल करता है। इस
पाठ में, आप क्लाइंट में एक बड़ा भाषा मॉडल (LLM) जोड़ते हैं। मॉडल
प्राकृतिक भाषा में दिए गए अनुरोध को समझकर MCP टूल का सुझाव दे सकता है; क्लाइंट
फिर उस टूल कॉल को सर्वर को भेजता है। साइड इफ़ेक्ट वाले ऑपरेशन की अनुमति देने से पहले
टूल कॉल की समीक्षा करें। Python, TypeScript, .NET, Java और Rust के
समाधानों में अनुमोदन माँगा जाता है। अभ्यास के लिए केवल विश्वसनीय, गैर-विनाशकारी टूल का उपयोग करें।
नीचे दिए गए शिक्षण अंशों में अनुमोदन जाँच शामिल नहीं भी हो सकती है;
बिना सुरक्षा वाले अंश की नकल करने के बजाय लिंक किए गए पूर्ण समाधानों का उपयोग करें।
प्रॉम्प्ट, टूल परिभाषाएँ और कुछ उदाहरणों में टूल के परिणाम मॉडल प्रदाता को
भेजे जाते हैं। संवेदनशील डेटा का उपयोग न करें और उसकी शर्तें व लागत जाँचें।

## अवलोकन

जानें कि क्लाइंट मॉडल को सर्वर टूल कैसे उपलब्ध कराता है और सुझाए गए
टूल कॉल को कैसे संभालता है।

## सीखने के उद्देश्य

इस पाठ के अंत तक, आप यह कर सकेंगे:

- LLM के साथ क्लाइंट बनाना।
- LLM का उपयोग करके MCP सर्वर के साथ सहजता से बातचीत करना।
- क्लाइंट की ओर से अंतिम उपयोगकर्ता को बेहतर अनुभव देना।

## तरीका

क्लाइंट सर्वर के साथ इस तरह बातचीत करेगा:

1. सर्वर से कनेक्ट करें और उसके टूल तथा उनके इनपुट स्कीमा की सूची प्राप्त करें।
1. उपयोगकर्ता का अनुरोध और टूल परिभाषाएँ मॉडल को भेजें।
1. यदि मॉडल किसी टूल कॉल का सुझाव देता है, तो वह कॉल सर्वर को भेजें।
1. सर्वर से लौटे परिणाम की जाँच करें।

## अभ्यास: LLM के साथ क्लाइंट बनाना

इस अभ्यास में, हम अपने क्लाइंट में LLM जोड़ना सीखेंगे।
एक भाषा चुनें और निर्भरताओं,
कमांड, अपेक्षित व्यवहार तथा समस्या निवारण के लिए उसकी लिंक की गई समाधान मार्गदर्शिका का पालन करें। स्निपेट
हर चरण का उदाहरण देते हैं; ये सभी स्वतंत्र प्रोग्राम नहीं हैं।

### अपने मॉडल प्रदाता को कॉन्फ़िगर करें

TypeScript, .NET और Rust के उदाहरण Microsoft Foundry का उपयोग करते हैं।
[Python उदाहरण](./solution/python/README.md) OpenAI-संगत
प्रदाता का उपयोग करता है, जबकि नीचे दिया गया Java उदाहरण MiniMax का उपयोग करता है। केवल वही
प्रदाता कॉन्फ़िगर करें जिसकी आपके चुनी हुई भाषा के लिए आवश्यकता है।

TypeScript, .NET या Rust के लिए Microsoft Foundry संसाधन बनाएँ,
और ऐसा सक्रिय मॉडल डिप्लॉय करें जैसे `gpt-5.1`, फिर ये एनवायरनमेंट वैरिएबल सेट करें:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

API कॉल में डिप्लॉयमेंट नाम का उपयोग करें। यह अंतर्निहित मॉडल के नाम से
अलग हो सकता है। मॉडल चुनने से पहले
[Microsoft Foundry मॉडल की सेवानिवृत्ति समय-सारणी](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
देखें।

GitHub Models को 30 जुलाई, 2026 को बंद कर दिया गया था।

### -1- सर्वर से कनेक्ट करें

आइए पहले अपना क्लाइंट बनाएँ:

#### TypeScript

उपयोग करें [चलाने योग्य TypeScript समाधान](solution/typescript/README.md) Node.js 26.14.0 के साथ। यह उपयोग करता है `@modelcontextprotocol/client@2.4.0` और आधुनिक डिस्कवरी को अनिवार्य करता है:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

इंस्टॉल करने के लिए [Python समाधान मार्गदर्शिका](./solution/python/README.md) का उपयोग करें
निर्भरताएँ, प्रदाता कॉन्फ़िगर करें और पूरा क्लाइंट चलाएँ।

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

पिछले कोड में हमने:

- MCP के लिए आवश्यक लाइब्रेरी आयात कीं
- एक क्लाइंट बनाया

#### .NET

उपयोग करें [.NET समाधान मार्गदर्शिका](./solution/dotnet/README.md) बनाने के लिए
उदाहरण चलाने से पहले सर्वर और क्लाइंट।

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

Java समाधान मार्गदर्शिका में बताए अनुसार कैलकुलेटर सर्वर शुरू करें
[Java समाधान मार्गदर्शिका](./solution/java/README.md).

सबसे पहले, आपको अपने `pom.xml` फ़ाइल में LangChain4j निर्भरताएँ जोड़नी होंगी। MCP एकीकरण और OpenAI-संगत MiniMax API सक्षम करने के लिए ये निर्भरताएँ जोड़ें:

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

अपनी MiniMax API key सेट करें और, वैकल्पिक रूप से, endpoint तथा model सेट करें।
डिफ़ॉल्ट मॉडल है `MiniMax-M3.1-Flash`; दूसरे `MiniMax-M3` मौजूदा मॉडल के लिए उपयोग करें। स्पष्ट रूप से दिए गए पुराने या कस्टम
मान आगे भेजे जाते हैं `MINIMAX_MODEL_ID` जैसे के तैसे; उपलब्धता आपके endpoint पर निर्भर करती है। यदि
सेट नहीं है, तो `OPENAI_BASE_URL`
यह `MINIMAX_REGION` का समर्थन करता है `global_en` और `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

इसके बजाय क्षेत्र के अनुसार endpoint चुनने के लिए, इसे छोड़ दें `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

फिर अपनी Java क्लाइंट क्लास बनाएँ:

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

पिछले कोड में हमने:

- **LangChain4j निर्भरताएँ जोड़ीं**: MCP एकीकरण और OpenAI-संगत MiniMax API के लिए आवश्यक
- **LangChain4j लाइब्रेरी आयात कीं**: MCP एकीकरण और OpenAI चैट मॉडल की कार्यक्षमता के लिए
- **एक `ChatModel`**: बनाया, जिसे आपकी MiniMax API key, endpoint और समर्थित model ID के साथ MiniMax उपयोग करने के लिए कॉन्फ़िगर किया गया है
- **HTTP ट्रांसपोर्ट सेट अप किया**: MCP सर्वर से यहाँ कनेक्ट करें `http://127.0.0.1:8080/mcp` Streamable HTTP का उपयोग करके।
- **MCP क्लाइंट बनाया**: जो सर्वर के साथ संचार संभालेगा
- **LangChain4j के अंतर्निहित MCP समर्थन का उपयोग किया**: जो LLM और MCP सर्वर के बीच एकीकरण को सरल बनाता है

#### Rust

रिपॉज़िटरी में शामिल [Rust समाधान](./solution/rust/README.md) शुरू करता है
[पहले-सर्वर Rust नमूने](../01-first-server/solution/rust/README.md) को एक
चाइल्ड प्रोसेस के रूप में। इसके प्रोजेक्ट में पहले से ये निर्भरताएँ मौजूद हैं:

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> OpenAI के लिए कोई आधिकारिक Rust लाइब्रेरी नहीं है, लेकिन `async-openai` क्रेट एक [समुदाय द्वारा अनुरक्षित लाइब्रेरी](https://docs.rs/async-openai/latest/async_openai/) है जिसका आम तौर पर उपयोग किया जाता है।

खोलें `src/main.rs` फ़ाइल और उसकी सामग्री को निम्नलिखित कोड से बदलें:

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

यह कोड एक Rust एप्लिकेशन सेट अप करता है जो MCP सर्वर और
LLM इंटरैक्शन के लिए Microsoft Foundry मॉडल डिप्लॉयमेंट से कनेक्ट होता है।

> [!IMPORTANT]
> सेट करें `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`, और
> `AZURE_OPENAI_DEPLOYMENT` एप्लिकेशन चलाने से पहले।

बहुत अच्छा, अब अगले चरण में सर्वर की क्षमताओं की सूची प्राप्त करते हैं।

### -2- सर्वर की क्षमताओं की सूची प्राप्त करें

अब हम सर्वर से कनेक्ट होकर उसकी क्षमताएँ पूछेंगे:

#### TypeScript

टूल के पूरे स्कीमा प्राप्त करें। मॉडल को केवल उनके `properties` न भेजें:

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

हमने यह जोड़ा है:

- संसाधनों और टूल की सूची बनाई और उन्हें प्रिंट किया। टूल के लिए हमने `input_schema` (प्रोटोकॉल में टूल का `inputSchema` भी सूचीबद्ध किया) जिसका उपयोग हम बाद में करेंगे।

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

पिछले कोड में हमने:

- MCP सर्वर पर उपलब्ध टूल की सूची बनाई
- हर टूल के लिए नाम, विवरण और उसका स्कीमा सूचीबद्ध किया। हम शीघ्र ही टूल कॉल करने के लिए स्कीमा का उपयोग करेंगे।

#### Java

यह शिक्षण अंश अनुमोदन नहीं माँगता।
[Java समाधान](./solution/java/README.md) प्रदाता को इस तरह रैप करता है कि मॉडल द्वारा सुझाए गए टूल को चलाने से पहले
अनुमोदन आवश्यक हो।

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

पिछले कोड में हमने:

- एक `McpToolProvider` बनाया जो MCP सर्वर से सभी टूल अपने-आप खोजकर पंजीकृत करता है
- टूल प्रदाता आंतरिक रूप से MCP टूल स्कीमा और LangChain4j के टूल फ़ॉर्मैट के बीच रूपांतरण संभालता है
- यह तरीका टूल की सूची बनाने और रूपांतरित करने की मैन्युअल प्रक्रिया को अमूर्त कर देता है

#### Rust

MCP सर्वर से टूल प्राप्त करने के लिए `list_tools` मेथड का उपयोग किया जाता है। अपने `main` फ़ंक्शन में, MCP क्लाइंट सेट करने के बाद, निम्नलिखित कोड जोड़ें:

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -3- सर्वर की क्षमताओं को LLM टूल में बदलें

सर्वर की क्षमताओं की सूची प्राप्त करने के बाद अगला चरण उन्हें ऐसे फ़ॉर्मैट में बदलना है जिसे LLM समझ सके। ऐसा करने के बाद, हम इन क्षमताओं को अपने LLM को टूल के रूप में दे सकते हैं।

#### TypeScript

पूरा MCP `inputSchema` मॉडल फ़ंक्शन के `parameters`के रूप में दें। `type`, `properties`, `required`और सभी नेस्टेड सीमाओं को यथावत रखें:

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

1. पहले, आइए निम्नलिखित कन्वर्टर फ़ंक्शन बनाएँ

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

    ऊपर दिए गए फ़ंक्शन में `convert_to_llm_tools` हम MCP टूल रिस्पॉन्स लेते हैं और उसे ऐसे फ़ॉर्मैट में बदलते हैं जिसे LLM समझ सके।

2. अब, आइए अपने क्लाइंट कोड को अपडेट करें ताकि यह फ़ंक्शन इस तरह उपयोग हो:

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    यहाँ, हम एक कॉल जोड़ रहे हैं `convert_to_llm_tool` ताकि MCP टूल रिस्पॉन्स को ऐसी चीज़ में बदला जा सके जिसे हम बाद में LLM को दे सकें।

#### .NET

1. आइए MCP टूल रिस्पॉन्स को ऐसी चीज़ में बदलने के लिए कोड जोड़ें जिसे LLM समझ सके

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

पिछले कोड में हमने:

- एक फ़ंक्शन बनाया `ConvertFrom` जो नाम, विवरण और इनपुट स्कीमा लेता है।
- एक OpenAI `ChatTool` बनाया, जो MCP टूल के JSON स्कीमा से बनाया गया है।

2. आइए देखें कि ऊपर दिए गए इस फ़ंक्शन का लाभ उठाने के लिए हम कुछ मौजूदा कोड कैसे अपडेट कर सकते हैं:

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

पिछले कोड में हमने:

- MCP टूल रिस्पॉन्स को LLM टूल में बदलने के लिए फ़ंक्शन अपडेट किया। आइए जोड़े गए कोड को देखें:

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

पूरा `Tool.JsonSchema` इसमें दें `ConvertFrom`, जिसमें `type`, `properties`, और `required`शामिल हैं। केवल `properties` देने से वैलिडेशन की सीमाएँ खो जाती हैं। स्थानीय मॉडल फ़िक्स्चर इस पूरे स्कीमा की पुष्टि करता है।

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

पिछले कोड में हमने:

- एक सरल `Bot` इंटरफ़ेस परिभाषित किया जो प्राकृतिक भाषा में बातचीत के लिए है
- LangChain4j के `AiServices` का उपयोग करके LLM को MCP टूल प्रदाता से स्वचालित रूप से जोड़ा
- फ़्रेमवर्क पर्दे के पीछे टूल स्कीमा रूपांतरण और फ़ंक्शन कॉलिंग को स्वचालित रूप से संभालता है
- यह तरीका मैन्युअल टूल रूपांतरण की आवश्यकता समाप्त करता है - MCP टूल को LLM-संगत फ़ॉर्मैट में बदलने की सारी जटिलता LangChain4j संभालता है

#### Rust

MCP टूल रिस्पॉन्स को ऐसे फ़ॉर्मैट में बदलने के लिए जिसे LLM समझ सके, हम टूल सूची को फ़ॉर्मैट करने वाला एक सहायक फ़ंक्शन जोड़ेंगे। निम्नलिखित कोड अपनी `main.rs` फ़ाइल में `main` फ़ंक्शन के नीचे जोड़ें। LLM को अनुरोध भेजते समय इसे कॉल किया जाएगा:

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

बहुत अच्छा, अब हम उपयोगकर्ता के अनुरोधों को संभालने के लिए तैयार नहीं हैं, तो आइए अगले चरण में उस पर काम करें।

### -4- उपयोगकर्ता के प्रॉम्प्ट अनुरोध को संभालें

कोड के इस भाग में, हम उपयोगकर्ता के अनुरोधों को संभालेंगे।

#### TypeScript

यह [TypeScript समाधान](./solution/typescript/README.md) जाँच करता है और मॉडल द्वारा दिए गए आर्ग्युमेंट के लिए अनुमोदन माँगता है। निम्नलिखित शिक्षण अंश
टूल को अपने-आप कॉल करता है; इसे साइड इफ़ेक्ट वाले टूल के साथ उपयोग न करें।
स्थानीय मॉडल फ़िक्स्चर के लिए चलाएँ
`npm test` ; लाइव Azure OpenAI कॉल के लिए
क्रेडेंशियल आवश्यक हैं और उस परीक्षण में शामिल नहीं हैं।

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

1. आइए LLM को कॉल करने के लिए आवश्यक कुछ इम्पोर्ट जोड़ें

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. अब, आइए LLM को कॉल करने वाला फ़ंक्शन जोड़ें। यह शिक्षण अंश
    कॉल को अपने-आप निष्पादित करता है;
    [Python समाधान](./solution/python/README.md) में इसके बजाय अनुमोदन आवश्यक है।
    इस उदाहरण में
    सक्रिय `gpt-5.1` मॉडल का उपयोग किया गया है। ऐप्लिकेशन के लिए मॉडल चुनते समय
    [Microsoft Foundry मॉडल की सेवानिवृत्ति समय-सारणी](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    देखें।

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

    पिछले कोड में हमने:

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. अंतिम चरण, आइए अपना मुख्य कोड अपडेट करें:

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    बस, यह अंतिम चरण था। ऊपर दिए गए कोड में हम:

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

निम्नलिखित शिक्षण अंश सुझाए गए टूल को बिना अनुमोदन के निष्पादित करते हैं।
का उपयोग करें [.NET समाधान](./solution/dotnet/README.md) समीक्षा करने और अनुमोदन देने के लिए
निष्पादन से पहले टूल का नाम और तर्क।

1. आइए LLM प्रॉम्प्ट अनुरोध करने का कुछ कोड देखें:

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

    पिछले कोड में हमने:

    - Fetched tools from the MCP server, `var tools = await GetMcpTools()`.
    - Defined a user prompt `userMessage`.
    - Constructor an options object specifying model and tools.
    - Made a request towards the LLM.

2. एक अंतिम चरण, आइए देखें कि क्या LLM को लगता है कि हमें कोई फ़ंक्शन कॉल करना चाहिए:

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

    पिछले कोड में हमने:

    - Looped through a list of function calls.
    - For each tool call, parse out name and arguments and call the tool on the MCP server using the MCP client. Finally we print the results.

यहाँ पूरा कोड है:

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

पिछले कोड में हमने:

- MCP सर्वर टूल के साथ इंटरैक्ट करने के लिए सरल प्राकृतिक भाषा वाले प्रॉम्प्ट का उपयोग किया
- LangChain4j फ़्रेमवर्क अपने आप संभालता है:
  - ज़रूरत पड़ने पर उपयोगकर्ता के प्रॉम्प्ट को टूल कॉल में बदलना
  - LLM के निर्णय के आधार पर उपयुक्त MCP टूल को कॉल करना
  - LLM और MCP सर्वर के बीच बातचीत के प्रवाह का प्रबंधन करना
- यह `bot.chat()` विधि प्राकृतिक भाषा में ऐसे जवाब देती है जिनमें MCP टूल निष्पादन के परिणाम शामिल हो सकते हैं
- यह तरीका उपयोगकर्ताओं को सहज अनुभव देता है, जिसमें उन्हें अंतर्निहित MCP कार्यान्वयन के बारे में जानने की ज़रूरत नहीं होती

पूरा क्लाइंट देखने के लिए, जिसमें `Bot` इंटरफ़ेस शामिल है, देखें
[Java समाधान मार्गदर्शिका](./solution/java/README.md).

#### Rust

यहीं पर ज़्यादातर काम होता है। हम शुरुआती उपयोगकर्ता प्रॉम्प्ट के साथ LLM को कॉल करेंगे, फिर जवाब को संसाधित करके देखेंगे कि क्या किसी टूल को कॉल करने की ज़रूरत है। अगर ऐसा है, तो हम उन टूल को कॉल करेंगे और LLM के साथ बातचीत तब तक जारी रखेंगे, जब तक और टूल कॉल की ज़रूरत न हो और हमें अंतिम जवाब न मिल जाए।

निम्नलिखित शिक्षण अंश सुझाए गए टूल को बिना अनुमोदन के निष्पादित करता है।
का उपयोग करें [Rust समाधान](./solution/rust/README.md) समीक्षा करने और अनुमोदन देने के लिए
निष्पादन से पहले टूल का नाम और तर्क।

हम LLM को कई बार कॉल करेंगे, इसलिए आइए एक फ़ंक्शन परिभाषित करें जो LLM कॉल को संभालेगा। अपने `main.rs` फ़ाइल में निम्नलिखित फ़ंक्शन जोड़ें:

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

यह फ़ंक्शन LLM क्लाइंट, संदेशों की सूची (जिसमें उपयोगकर्ता प्रॉम्प्ट भी शामिल है), और MCP सर्वर के टूल लेता है; फिर LLM को अनुरोध भेजकर जवाब लौटाता है।

LLM के जवाब में `choices`की एक ऐरे होगी। हमें परिणाम संसाधित करके देखना होगा कि क्या कोई `tool_calls` मौजूद हैं। इससे हमें पता चलता है कि LLM अनुरोध कर रहा है कि किसी विशेष टूल को तर्कों के साथ कॉल किया जाए। अपने `main.rs` फ़ाइल के अंत में निम्नलिखित कोड जोड़कर LLM के जवाब को संभालने वाला फ़ंक्शन परिभाषित करें:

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

यदि `tool_calls` मौजूद हैं, तो यह टूल की जानकारी निकालता है, टूल अनुरोध के साथ MCP सर्वर को कॉल करता है और परिणामों को बातचीत के संदेशों में जोड़ता है। फिर यह LLM के साथ बातचीत जारी रखता है और संदेशों को सहायक के जवाब तथा टूल कॉल के परिणामों के साथ अपडेट करता है।

MCP कॉल के लिए LLM द्वारा लौटाई गई टूल कॉल की जानकारी निकालने हेतु, हम कॉल करने के लिए आवश्यक सभी चीज़ें निकालने वाला एक और सहायक फ़ंक्शन जोड़ेंगे। अपने `main.rs` फ़ाइल के अंत में निम्नलिखित कोड जोड़ें:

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

अब जबकि सभी हिस्से तैयार हैं, हम शुरुआती उपयोगकर्ता प्रॉम्प्ट को संभाल सकते हैं और LLM को कॉल कर सकते हैं। अपने `main` फ़ंक्शन में निम्नलिखित कोड जोड़ें:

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

यह शुरुआती उपयोगकर्ता प्रॉम्प्ट के साथ LLM से दो संख्याओं का योग पूछेगा और टूल कॉल को गतिशील रूप से संभालने के लिए जवाब को संसाधित करेगा।

बहुत बढ़िया, आपने यह कर दिखाया!

## असाइनमेंट

अभ्यास का कोड लें और कुछ और टूल जोड़कर सर्वर का विस्तार करें। फिर अभ्यास की तरह LLM वाला एक क्लाइंट बनाएँ और अलग-अलग प्रॉम्प्ट के साथ उसका परीक्षण करें, ताकि यह सुनिश्चित हो सके कि आपके सभी सर्वर टूल गतिशील रूप से कॉल किए जाते हैं। क्लाइंट बनाने के इस तरीके से अंतिम उपयोगकर्ता को बेहतर अनुभव मिलता है, क्योंकि वह सटीक क्लाइंट कमांड के बजाय प्रॉम्प्ट का उपयोग कर सकता है और उसे पता भी नहीं चलता कि कोई MCP सर्वर कॉल किया जा रहा है।

## समाधान

[समाधान](./solution/README.md)

## मुख्य बातें

- अपने क्लाइंट में LLM जोड़ने से उपयोगकर्ताओं को MCP सर्वर के साथ इंटरैक्ट करने का बेहतर तरीका मिलता है।
- आपको MCP सर्वर के जवाब को ऐसी चीज़ में बदलना होगा जिसे LLM समझ सके।

## अपनी समझ जाँचें

क्या मॉडल MCP टूल को सीधे निष्पादित करता है? नहीं। क्लाइंट मॉडल की
टूल पसंद प्राप्त करता है और सर्वर को कॉल करता है। कुछ क्लाइंट परिणाम को
मॉडल को लौटाते हैं; TypeScript और .NET के उदाहरण इसके बजाय उसे प्रिंट करते हैं।

## उदाहरण

- [Java कैलकुलेटर](../samples/java/calculator/README.md)
- [.NET कैलकुलेटर](../../../../03-GettingStarted/samples/csharp)
- [JavaScript कैलकुलेटर](../samples/javascript/README.md)
- [TypeScript कैलकुलेटर](../samples/typescript/README.md)
- [Python कैलकुलेटर](../../../../03-GettingStarted/samples/python)
- [Rust कैलकुलेटर](../../../../03-GettingStarted/samples/rust)

## अतिरिक्त संसाधन

## आगे क्या है

- अगला: [Visual Studio Code का उपयोग करके सर्वर का उपयोग करना](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->