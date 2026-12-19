# एलएलएमसह क्लायंट तयार करणे

हा धडा पुढील तपशीलाच्या [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**स्तर:** प्रारंभिक. **नियोजनाचा अंदाज:** ४५–९० मिनिटे, सेटअप वगळून
आणि सेवा तरतूद. **पूर्वअट:** [क्लायंट तयार करा](../02-client/README.md).
काही उदाहरणांसाठी बाह्य मॉडेल सेवा आणि क्रेडेन्शियल्स आवश्यक आहेत.

**प्रवास:** [मागील: क्लायंट तयार करा](../02-client/README.md) |
[पुढील: VS Code](../04-vscode/README.md).

> [!NOTE]
> Java क्लायंट येथे Streamable HTTP द्वारे कनेक्ट होतो
> `http://127.0.0.1:8080/mcp`. Java कॅल्क्युलेटर सर्व्हर आधुनिक शोधपद्धतीद्वारे MCP ची वाटाघाटी करतो
> `2026-07-28` आणि जुन्या पद्धतीचा पर्याय वापरत नाही.

आतापर्यंत, तुम्ही सर्व्हर आणि त्याला थेट कॉल करणारा क्लायंट तयार केला आहे. या
धड्यात, तुम्ही क्लायंटमध्ये एक मोठे भाषा मॉडेल (LLM) जोडता. मॉडेल
नैसर्गिक भाषेतील विनंतीचा अर्थ लावू शकते आणि MCP टूल सुचवू शकते; त्यानंतर क्लायंट
तो टूल कॉल सर्व्हरकडे पाठवतो. दुष्परिणाम घडवू शकणाऱ्या क्रियांना परवानगी देण्यापूर्वी टूल कॉल तपासा.
Python, TypeScript, .NET, Java आणि Rust मधील
उपाय मंजुरीची मागणी करतात. या सरावासाठी केवळ विश्वासार्ह, हानी न करणारी टूल्स वापरा.
खालील शिकवणीतील सर्व तुकड्यांमध्ये मंजुरीच्या या तपासण्या नसतात;
असुरक्षित तुकडा कॉपी करण्याऐवजी लिंक केलेले संपूर्ण उपाय वापरा.
प्रॉम्प्ट, टूलच्या व्याख्या आणि काही उदाहरणांमध्ये टूलचे निकालही
मॉडेल पुरवठादाराकडे पाठवले जातात. संवेदनशील डेटा वापरू नका आणि त्याच्या अटी व खर्च तपासा.

## आढावा

क्लायंट मॉडेलला सर्व्हरची टूल्स कशी उपलब्ध करून देतो आणि सुचवलेला
टूल कॉल कसा हाताळतो हे शिका.

## अध्ययनाची उद्दिष्टे

हा धडा पूर्ण केल्यानंतर, तुम्ही हे करू शकाल:

- एलएलएमसह क्लायंट तयार करणे.
- एलएलएम वापरून MCP सर्व्हरशी सहजपणे संवाद साधणे.
- क्लायंटच्या बाजूला अंतिम वापरकर्त्याचा अनुभव अधिक चांगला करणे.

## दृष्टिकोन

क्लायंट सर्व्हरशी अशा प्रकारे संवाद साधेल:

1. सर्व्हरशी कनेक्ट करा आणि त्याची टूल्स व इनपुट स्कीमा सूचीबद्ध करा.
1. वापरकर्त्याची विनंती आणि टूलच्या व्याख्या मॉडेलकडे पाठवा.
1. मॉडेलने टूल कॉल सुचवल्यास, तो कॉल सर्व्हरकडे पाठवा.
1. सर्व्हरकडून परत आलेला निकाल तपासा.

## सराव: एलएलएमसह क्लायंट तयार करणे

या सरावात, आपण आपल्या क्लायंटमध्ये एलएलएम जोडायला शिकू.
एक भाषा निवडा आणि अवलंबित्वे, आदेश, अपेक्षित वर्तन व समस्यानिवारण यांसाठी
तिच्या लिंक केलेल्या उपाय मार्गदर्शकाचे अनुसरण करा. कोडचे तुकडे प्रत्येक टप्पा दाखवतात,
पण ते सर्व स्वतंत्रपणे चालणारे प्रोग्राम नाहीत.

### तुमचा मॉडेल पुरवठादार कॉन्फिगर करा

TypeScript, .NET आणि Rust मधील उदाहरणे Microsoft Foundry वापरतात.
[Python मधील उदाहरण](./solution/python/README.md) OpenAI-सुसंगत
पुरवठादार वापरते, तर खालील Java उदाहरण MiniMax वापरते. तुम्ही निवडलेल्या
भाषेसाठी आवश्यक असलेला पुरवठादारच कॉन्फिगर करा.

TypeScript, .NET किंवा Rust साठी Microsoft Foundry संसाधन तयार करा,
यासारखे सक्रिय मॉडेल डिप्लॉय करा `gpt-5.1`, आणि ही पर्यावरणीय चल सेट करा:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

API कॉलमध्ये डिप्लॉयमेंटचे नाव वापरा. ते मूळ मॉडेलच्या नावापेक्षा वेगळे असू शकते.
मॉडेलच्या निवडीपूर्वी
[Microsoft Foundry मधील मॉडेल निवृत्तीचे वेळापत्रक](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
तपासा.

GitHub Models ३० जुलै २०२६ रोजी निवृत्त झाले.

### -१- सर्व्हरशी कनेक्ट करा

प्रथम आपला क्लायंट तयार करूया:

#### TypeScript

येथे दिलेला [चालवता येणारा TypeScript उपाय](solution/typescript/README.md) Node.js 26.14.0 वापरतो. तो `@modelcontextprotocol/client@2.4.0` वापरतो आणि आधुनिक शोधपद्धती निश्चित करतो:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

अवलंबित्वे इन्स्टॉल करण्यासाठी, पुरवठादार कॉन्फिगर करण्यासाठी आणि संपूर्ण क्लायंट चालवण्यासाठी [Python उपाय मार्गदर्शक](./solution/python/README.md) वापरा
अवलंबित्वे, पुरवठादार कॉन्फिगर करा आणि संपूर्ण क्लायंट चालवा.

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

मागील कोडमध्ये आपण:

- MCP साठी आवश्यक लायब्ररी इम्पोर्ट केल्या
- क्लायंट तयार केला

#### .NET

उदाहरण चालवण्यापूर्वी सर्व्हर आणि क्लायंट तयार करण्यासाठी [.NET उपाय मार्गदर्शक](./solution/dotnet/README.md) वापरा
आणि मग उदाहरण चालवा.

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

मध्ये दिल्याप्रमाणे कॅल्क्युलेटर सर्व्हर सुरू करा
[Java उपाय मार्गदर्शक](./solution/java/README.md).

सर्वप्रथम, तुम्हाला LangChain4j अवलंबित्वे तुमच्या `pom.xml` फाइलमध्ये जोडावी लागतील. MCP एकत्रीकरण आणि OpenAI-सुसंगत MiniMax API सक्षम करण्यासाठी ही अवलंबित्वे जोडा:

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

तुमची MiniMax API key सेट करा; ऐच्छिकरीत्या, endpoint आणि model देखील सेट करा.
डीफॉल्ट मॉडेल आहे `MiniMax-M3.1-Flash`; इतर `MiniMax-M3` सध्याच्या मॉडेलसाठी वापरा. स्पष्टपणे दिलेली जुनी किंवा सानुकूल
मूल्ये पुढे `MINIMAX_MODEL_ID` जशीच्या तशी पाठवली जातात
; उपलब्धता तुमच्या endpoint वर अवलंबून असते. जर `OPENAI_BASE_URL`
सेट केले नसेल, तर `MINIMAX_REGION` समर्थन देते `global_en` आणि `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

त्याऐवजी प्रदेशानुसार endpoint निवडण्यासाठी, हे वगळा `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

आता तुमचा Java क्लायंट वर्ग तयार करा:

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

मागील कोडमध्ये आपण:

- **LangChain4j अवलंबित्वे जोडली**: MCP एकत्रीकरण आणि OpenAI-सुसंगत MiniMax API साठी आवश्यक
- **LangChain4j लायब्ररी इम्पोर्ट केल्या**: MCP एकत्रीकरण आणि OpenAI चॅट मॉडेलची कार्यक्षमता यासाठी
- **तयार केले `ChatModel`**: तुमची MiniMax API key, endpoint आणि समर्थित मॉडेल ID वापरून MiniMax साठी कॉन्फिगर केले
- **HTTP वाहतूक व्यवस्था सेट केली**: येथे असलेल्या MCP सर्व्हरशी कनेक्ट होते `http://127.0.0.1:8080/mcp` Streamable HTTP वापरून.
- **MCP क्लायंट तयार केला**: जो सर्व्हरशी संवाद हाताळेल
- **LangChain4j चे अंगभूत MCP समर्थन वापरले**: यामुळे एलएलएम आणि MCP सर्व्हर यांच्यातील एकत्रीकरण सोपे होते

#### Rust

रिपॉझिटरीमध्ये समाविष्ट केलेला [Rust उपाय](./solution/rust/README.md) सुरू करतो
[पहिला-सर्व्हर Rust नमुना](../01-first-server/solution/rust/README.md) चाइल्ड प्रोसेस म्हणून. त्याच्या प्रकल्पात आधीपासून ही अवलंबित्वे आहेत:
आणि आवश्यक अवलंबित्वे आधीच समाविष्ट आहेत:

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> OpenAI साठी अधिकृत Rust लायब्ररी नाही; मात्र, `async-openai` crate हे [समुदायाने सांभाळलेले लायब्ररी आहे](https://docs.rs/async-openai/latest/async_openai/) आणि ते सामान्यतः वापरले जाते.

उघडा `src/main.rs` फाइल आणि तिचा मजकूर पुढील कोडने बदला:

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

हा कोड MCP सर्व्हर आणि एलएलएम संवादांसाठी Microsoft Foundry मॉडेल डिप्लॉयमेंटशी
कनेक्ट होणारे Rust अॅप्लिकेशन सेट करतो.

> [!IMPORTANT]
> सेट करा `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`, आणि
> `AZURE_OPENAI_DEPLOYMENT` अॅप्लिकेशन चालवण्यापूर्वी.

छान, आता पुढील टप्प्यात सर्व्हरवरील क्षमता सूचीबद्ध करूया.

### -२- सर्व्हरच्या क्षमता सूचीबद्ध करा

आता आपण सर्व्हरशी कनेक्ट होऊन त्याच्या क्षमता विचारू:

#### TypeScript

टूलची संपूर्ण स्कीमा मिळवा. मॉडेलकडे केवळ त्यांचे `properties` पाठवू नका:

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

आपण काय जोडले ते येथे आहे:

- संसाधने आणि टूल्स सूचीबद्ध करून त्यांची छपाई केली. टूल्ससाठी आपण हेही सूचीबद्ध करतो `input_schema` (MCP प्रोटोकॉलमधील टूलचे `inputSchema` जे आपण पुढे वापरतो.) आणि नंतर त्याचा वापर करतो.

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

मागील कोडमध्ये आपण:

- MCP सर्व्हरवर उपलब्ध असलेली टूल्स सूचीबद्ध केली
- प्रत्येक टूलसाठी नाव, वर्णन आणि तिची स्कीमा सूचीबद्ध केली. नंतर टूल्सना कॉल करण्यासाठी आपण याच स्कीमाचा वापर करणार आहोत.

#### Java

या शिकवणीतील तुकड्यात मंजुरी मागितली जात नाही.
[Java उपाय](./solution/java/README.md) मॉडेलने सुचवलेले टूल कार्यान्वित करण्यापूर्वी
मंजुरी आवश्यक करण्यासाठी पुरवठादाराला रॅप करतो.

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

मागील कोडमध्ये आपण:

- तयार केले `McpToolProvider` जे MCP सर्व्हरवरील सर्व टूल्स आपोआप शोधून नोंदणी करते
- टूल पुरवठादार MCP टूल स्कीमा आणि LangChain4j च्या टूल स्वरूपातील रूपांतरण अंतर्गत हाताळतो
- या पद्धतीमुळे टूल्सची यादी आणि रूपांतरण हाताने करण्याची गरज राहत नाही

#### Rust

MCP सर्व्हरकडून टूल्स मिळवण्यासाठी `list_tools` पद्धत वापरली जाते. तुमच्या `main` फंक्शनमध्ये, MCP क्लायंट सेट केल्यानंतर, पुढील कोड जोडा:

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -३- सर्व्हरच्या क्षमतांचे एलएलएम टूल्समध्ये रूपांतर करा

सर्व्हरच्या क्षमता सूचीबद्ध केल्यानंतरचा पुढील टप्पा म्हणजे एलएलएमला समजेल अशा स्वरूपात त्यांचे रूपांतर करणे. असे केल्यावर आपण या क्षमता आपल्या एलएलएमला टूल्स म्हणून देऊ शकतो.

#### TypeScript

पूर्ण MCP `inputSchema` मॉडेल फंक्शनच्या `parameters`म्हणून द्या. `type`, `properties`, `required`आणि आतील कोणत्याही मर्यादा जशाच्या तशा ठेवा:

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

1. प्रथम, पुढील कन्व्हर्टर फंक्शन तयार करूया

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

    वरील फंक्शनमध्ये `convert_to_llm_tools` आपण MCP टूल प्रतिसाद घेऊन एलएलएमला समजेल अशा स्वरूपात रूपांतरित करतो.

2. आता या फंक्शनचा वापर करण्यासाठी आपल्या क्लायंटचा कोड पुढीलप्रमाणे अद्ययावत करूया:

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    येथे, आपण `convert_to_llm_tool` MCP टूल प्रतिसादाचे रूपांतर करून नंतर एलएलएमला देता येईल अशा स्वरूपात आणण्यासाठी कॉल जोडत आहोत.

#### .NET

1. MCP टूल प्रतिसादाचे एलएलएमला समजेल अशा स्वरूपात रूपांतर करणारा कोड जोडूया

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

मागील कोडमध्ये आपण:

- एक फंक्शन तयार केले `ConvertFrom` जे नाव, वर्णन आणि इनपुट स्कीमा घेते.
- OpenAI `ChatTool` MCP टूलच्या JSON स्कीमामधून तयार केले.

2. वरील फंक्शनचा फायदा घेण्यासाठी विद्यमान कोड कसा अद्ययावत करता येईल ते पाहूया:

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

मागील कोडमध्ये आपण:

- MCP टूल प्रतिसादाचे एलएलएम टूलमध्ये रूपांतर करण्यासाठी फंक्शन अद्ययावत केले. जोडलेल्या कोडचा हा भाग पाहूया:

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

संपूर्ण `Tool.JsonSchema` पुढे द्या `ConvertFrom`, यासह `type`, `properties`, आणि `required`. फक्त `properties` दिल्यास पडताळणीच्या मर्यादा गमावल्या जातात. स्थानिक मॉडेल फिक्स्चर या संपूर्ण स्कीमाची पडताळणी करते.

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

मागील कोडमध्ये आपण:

- एक साधा `Bot` नैसर्गिक भाषेतील संवादांसाठी इंटरफेस परिभाषित केला
- LangChain4j चे `AiServices` एलएलएमला MCP टूल पुरवठादाराशी आपोआप जोडण्यासाठी वापरले
- फ्रेमवर्क आपोआप टूल स्कीमा रूपांतरण आणि फंक्शन कॉलिंग हाताळते
- या पद्धतीमुळे टूलचे रूपांतरण हाताने करण्याची गरज नाही - MCP टूल्सचे एलएलएम-सुसंगत स्वरूपात रूपांतर करण्याची सर्व गुंतागुंत LangChain4j हाताळते

#### Rust

MCP टूल प्रतिसादाचे एलएलएमला समजेल अशा स्वरूपात रूपांतर करण्यासाठी, टूल सूचीचे स्वरूप ठरवणारे सहाय्यक फंक्शन जोडू. तुमच्या `main.rs` फाइलमध्ये, `main` फंक्शनच्या खाली पुढील कोड जोडा. एलएलएमला विनंत्या करताना हे फंक्शन कॉल केले जाईल:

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

छान, वापरकर्त्याच्या विनंत्या हाताळण्यासाठी आपण अजून तयार नाही; चला, पुढे ते पाहूया.

### -४- वापरकर्त्याची प्रॉम्प्ट विनंती हाताळा

कोडच्या या भागात, आपण वापरकर्त्याच्या विनंत्या हाताळू.

#### TypeScript

येथे दिलेला [TypeScript उपाय](./solution/typescript/README.md) मॉडेलने दिलेल्या आर्ग्युमेंटची पडताळणी करतो आणि मंजुरी मागतो
मॉडेलने दिलेल्या आर्ग्युमेंटच्या मंजुरीसाठी. पुढील शिकवणीतील तुकडा
टूल्स आपोआप कॉल करतो; दुष्परिणाम करणाऱ्या टूल्ससह तो वापरू नका. स्थानिक मॉडेल फिक्स्चरसाठी
`npm test` चालवा; प्रत्यक्ष Azure OpenAI कॉलसाठी
क्रेडेन्शियल्स आवश्यक आहेत आणि त्या चाचणीत त्यांचा समावेश नाही.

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

1. एलएलएमला कॉल करण्यासाठी आवश्यक असलेली काही इम्पोर्ट स्टेटमेंट्स जोडूया

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. आता एलएलएमला कॉल करणारे फंक्शन जोडूया. या शिकवणीतील तुकड्यात
    कॉल आपोआप कार्यान्वित होतात;
    [Python उपाय](./solution/python/README.md) मात्र मंजुरी आवश्यक करतो.
    या उदाहरणात
    सक्रिय `gpt-5.1` मॉडेल वापरले आहे. मॉडेल निवडताना
    [Microsoft Foundry मधील मॉडेल निवृत्तीचे वेळापत्रक](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    तपासा.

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

    मागील कोडमध्ये आपण:

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. अंतिम पायरी, चला आपला मुख्य कोड अद्ययावत करूया:

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    इथे, ही अंतिम पायरी होती; वरील कोडमध्ये आपण:

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

पुढील शिकवणीतील तुकडे सुचवलेली साधने मंजुरीशिवाय चालवतात.
वापरा [.NET सोल्यूशन](./solution/dotnet/README.md) पुनरावलोकन करून मंजूर करण्यासाठी
अंमलबजावणीपूर्वी साधनाचे नाव आणि वितर्क.

1. LLM प्रॉम्प्टची विनंती कशी करायची यासाठी काही कोड पाहूया:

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

    आधीच्या कोडमध्ये आपण:

    - Fetched tools from the MCP server, `var tools = await GetMcpTools()`.
    - Defined a user prompt `userMessage`.
    - Constructor an options object specifying model and tools.
    - Made a request towards the LLM.

2. शेवटची एक पायरी, एखादे फंक्शन कॉल करावे असे LLM ला वाटते का ते पाहूया:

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

    आधीच्या कोडमध्ये आपण:

    - Looped through a list of function calls.
    - For each tool call, parse out name and arguments and call the tool on the MCP server using the MCP client. Finally we print the results.

संपूर्ण कोड येथे आहे:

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

आधीच्या कोडमध्ये आपण:

- MCP सर्व्हरवरील साधनांशी संवाद साधण्यासाठी साधे नैसर्गिक-भाषेतील प्रॉम्प्ट वापरले
- LangChain4j फ्रेमवर्क आपोआप हाताळते:
  - गरजेनुसार वापरकर्त्याच्या प्रॉम्प्टचे टूल कॉलमध्ये रूपांतर करणे
  - LLM च्या निर्णयानुसार योग्य MCP साधने कॉल करणे
  - LLM आणि MCP सर्व्हरमधील संभाषणाचा प्रवाह व्यवस्थापित करणे
- ही `bot.chat()` पद्धत नैसर्गिक भाषेतील प्रतिसाद देते, ज्यात MCP टूलच्या अंमलबजावणीतून मिळालेले परिणाम समाविष्ट असू शकतात
- या पद्धतीमुळे वापरकर्त्यांना सहज अनुभव मिळतो; त्यांना अंतर्गत MCP अंमलबजावणीची माहिती असण्याची गरज नसते

संपूर्ण क्लायंटसाठी, यासह `Bot` इंटरफेस, पहा
[Java सोल्यूशन मार्गदर्शक](./solution/java/README.md).

#### Rust

बहुतेक काम येथे होते. आपण सुरुवातीच्या वापरकर्ता प्रॉम्प्टसह LLM ला कॉल करू, त्यानंतर कोणती साधने कॉल करायची आहेत का हे पाहण्यासाठी प्रतिसादावर प्रक्रिया करू. असल्यास, ती साधने कॉल करून आणखी टूल कॉलची गरज उरेपर्यंत आणि अंतिम प्रतिसाद मिळेपर्यंत LLM सोबत संभाषण सुरू ठेवू.

पुढील शिकवणीतील तुकडा सुचवलेली साधने मंजुरीशिवाय चालवतो.
वापरा [Rust सोल्यूशन](./solution/rust/README.md) पुनरावलोकन करून मंजूर करण्यासाठी
अंमलबजावणीपूर्वी साधनाचे नाव आणि वितर्क.

आपण LLM ला अनेकदा कॉल करणार आहोत, म्हणून LLM कॉल हाताळणारे फंक्शन परिभाषित करूया. पुढील फंक्शन तुमच्या `main.rs` फाइलमध्ये जोडा:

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

हे फंक्शन LLM क्लायंट आणि संदेशांची यादी घेते (ज्यात वापरकर्त्याचा प्रॉम्प्ट समाविष्ट आहे), तसेच MCP सर्व्हरवरील साधने घेते आणि LLM कडे विनंती पाठवते; त्यानंतर प्रतिसाद परत करते.

LLM कडून आलेल्या प्रतिसादात `choices`चा अ‍ॅरे असेल. त्यात काही `tool_calls` आहेत का हे पाहण्यासाठी आपल्याला परिणामावर प्रक्रिया करावी लागेल. यावरून LLM विशिष्ट साधनाला वितर्कांसह कॉल करण्याची विनंती करत आहे हे कळते. पुढील कोड तुमच्या `main.rs` फाइलच्या शेवटी जोडा; यामुळे LLM चा प्रतिसाद हाताळणारे फंक्शन परिभाषित होईल:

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

जर `tool_calls` उपस्थित असतील, तर ते टूलची माहिती काढते, टूलच्या विनंतीसह MCP सर्व्हरला कॉल करते आणि परिणाम संभाषणाच्या संदेशांमध्ये जोडते. त्यानंतर ते LLM सोबतचे संभाषण पुढे चालू ठेवते आणि संदेशांमध्ये असिस्टंटचा प्रतिसाद व टूल कॉलचे परिणाम अद्ययावत केले जातात.

MCP कॉलसाठी LLM कडून परत आलेली टूल कॉलची माहिती काढण्यासाठी, कॉल करण्यासाठी आवश्यक असलेली सर्व माहिती काढणारे आणखी एक सहाय्यक फंक्शन जोडू. पुढील कोड तुमच्या `main.rs` फाइलच्या शेवटी जोडा:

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

सर्व भाग तयार झाल्यावर, आता आपण सुरुवातीचा वापरकर्ता प्रॉम्प्ट हाताळू शकतो आणि LLM ला कॉल करू शकतो. पुढील कोड समाविष्ट करण्यासाठी तुमचे `main` फंक्शन अद्ययावत करा:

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

यामुळे दोन संख्यांची बेरीज विचारणाऱ्या सुरुवातीच्या वापरकर्ता प्रॉम्प्टसह LLM ला विनंती पाठवली जाईल आणि टूल कॉल गतिमानपणे हाताळण्यासाठी प्रतिसादावर प्रक्रिया केली जाईल.

छान, तुम्ही हे करून दाखवले!

## असाइनमेंट

सरावातील कोड वापरून सर्व्हरमध्ये आणखी काही साधने जोडा. त्यानंतर सरावाप्रमाणे LLM असलेला क्लायंट तयार करा आणि वेगवेगळ्या प्रॉम्प्टसह त्याची चाचणी घ्या, जेणेकरून तुमच्या सर्व सर्व्हर साधनांना गतिमानपणे कॉल केले जात असल्याची खात्री होईल. क्लायंट तयार करण्याच्या या पद्धतीमुळे अंतिम वापरकर्त्यांना उत्तम अनुभव मिळेल, कारण ते क्लायंटचे नेमके आदेश देण्याऐवजी प्रॉम्प्ट वापरू शकतील आणि कोणता MCP सर्व्हर कॉल केला जात आहे याची त्यांना जाणीवही राहणार नाही.

## सोल्यूशन

[सोल्यूशन](./solution/README.md)

## मुख्य मुद्दे

- क्लायंटमध्ये LLM जोडल्याने वापरकर्त्यांना MCP सर्व्हरशी संवाद साधण्याचा अधिक चांगला मार्ग मिळतो.
- MCP सर्व्हरचा प्रतिसाद LLM ला समजू शकेल अशा स्वरूपात रूपांतरित करणे आवश्यक आहे.

## तुमची समज तपासा

मॉडेल MCP टूल थेट चालवते का? नाही. क्लायंटला
मॉडेलने निवडलेले टूल कळते आणि तो सर्व्हरला कॉल करतो. काही क्लायंट परिणाम परत
मॉडेलकडे पाठवतात; TypeScript आणि .NET ची उदाहरणे मात्र तो छापतात.

## नमुने

- [Java कॅल्क्युलेटर](../samples/java/calculator/README.md)
- [.NET कॅल्क्युलेटर](../../../../03-GettingStarted/samples/csharp)
- [JavaScript कॅल्क्युलेटर](../samples/javascript/README.md)
- [TypeScript कॅल्क्युलेटर](../samples/typescript/README.md)
- [Python कॅल्क्युलेटर](../../../../03-GettingStarted/samples/python)
- [Rust कॅल्क्युलेटर](../../../../03-GettingStarted/samples/rust)

## अतिरिक्त संसाधने

## पुढे काय

- पुढील: [Visual Studio Code वापरून सर्व्हरचा वापर करणे](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->