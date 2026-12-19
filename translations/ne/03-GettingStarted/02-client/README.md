# क्लाइन्ट सिर्जना

यो पाठमा लक्षित गरिएको छ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**स्तर:** शुरुआती। **अनुमानित समय:** सेटअपको समयबाहेक ४५–९० मिनेट।
**पूर्वापेक्षा:** [तपाईंको पहिलो सर्भर](../01-first-server/README.md).

**यात्रा:** [अघिल्लो: पहिलो सर्भर](../01-first-server/README.md) |
[अर्को: LLM सहितको क्लाइन्ट](../03-llm-client/README.md).

क्लाइन्टहरू अनुकूलित अनुप्रयोग वा स्क्रिप्टहरू हुन्, जसले स्रोत, टुल र प्रम्प्ट अनुरोध गर्न MCP Server सँग सीधै सञ्चार गर्छन्। सर्भरसँग अन्तरक्रिया गर्न ग्राफिकल इन्टरफेस उपलब्ध गराउने इन्स्पेक्टर टुल प्रयोग गर्नुको सट्टा आफ्नै क्लाइन्ट लेख्दा प्रोग्रामद्वारा र स्वचालित रूपमा अन्तरक्रिया गर्न सकिन्छ। यसले विकासकर्ताहरूलाई आफ्नै कार्यप्रवाहमा MCP क्षमता समावेश गर्न, कामहरू स्वचालित बनाउन र खास आवश्यकताअनुसार अनुकूलित समाधानहरू बनाउन सक्षम बनाउँछ।

## अवलोकन

यो पाठले Model Context Protocol (MCP) इकोसिस्टमभित्रका क्लाइन्टको अवधारणा परिचय गराउँछ। तपाईं आफ्नै क्लाइन्ट लेख्न र त्यसलाई MCP Server सँग जडान गर्न सिक्नुहुनेछ।

## सिकाइका उद्देश्यहरू

यो पाठको अन्त्यसम्ममा तपाईंले यी काम गर्न सक्नुहुनेछ:

- क्लाइन्टले के गर्न सक्छ भन्ने बुझ्ने।
- आफ्नै क्लाइन्ट लेख्ने।
- MCP सर्भरसँग क्लाइन्ट जडान गरी परीक्षण गरेर सर्भर अपेक्षाअनुसार काम गर्छ भन्ने सुनिश्चित गर्ने।

## क्लाइन्ट लेख्न के-के चाहिन्छ?

क्लाइन्ट लेख्न तपाईंले यी काम गर्नुपर्नेछ:

- **उपयुक्त लाइब्रेरीहरू इम्पोर्ट गर्नुहोस्**. तपाईंले अघिल्लो पटककै लाइब्रेरी प्रयोग गर्नुहुनेछ, तर फरक संरचनाहरू प्रयोग गरेर।
- **क्लाइन्टको इन्स्ट्यान्स बनाउनुहोस्**. यसमा क्लाइन्ट इन्स्ट्यान्स सिर्जना गर्ने र रोजिएको ट्रान्सपोर्ट विधिसँग जडान गर्ने काम पर्छ।
- **कुन स्रोतहरू सूचीबद्ध गर्ने भन्ने तय गर्नुहोस्**. तपाईंको MCP सर्भरमा स्रोत, टुल र प्रम्प्टहरू छन्; कुनलाई सूचीबद्ध गर्ने भनेर तपाईंले तय गर्नुपर्छ।
- **क्लाइन्टलाई होस्ट अनुप्रयोगसँग एकीकृत गर्नुहोस्**. सर्भरका क्षमता थाहा पाएपछि, प्रयोगकर्ताले प्रम्प्ट वा अन्य आदेश टाइप गर्दा सम्बन्धित सर्भर सुविधा आह्वान होस् भनेर तपाईंले यसलाई आफ्नो होस्ट अनुप्रयोगमा एकीकृत गर्नुपर्छ।

अब हामीले के गर्न लागेका छौँ भन्ने कुरा मोटामोटी बुझिसकेपछि, अर्को उदाहरण हेरौँ।

### पहिले कुन अनुरोध आउँछ?

मा `2026-07-28` कुनै `initialize` ह्यान्डशेक हुँदैन र पहिलो कल अनिवार्य छैन।
प्रत्येक अनुरोधले आफ्नो प्रोटोकल संस्करण र क्लाइन्टका क्षमताहरू `_meta`,
मा समावेश गर्छ, त्यसैले यी दुवै पहिलो अनुरोध मान्य छन्:

| पहिलो अनुरोध | क्लाइन्टले यो रोज्दा | सर्भरले फर्काउने कुरा |
| --- | --- | --- |
| `server/discover` | अरू केही गर्नुअघि यसलाई समर्थित संस्करण र सर्भरका क्षमताहरू चाहिन्छ। | `supportedVersions`, क्षमताहरू र सर्भरसम्बन्धी जानकारी। |
| `tools/list` (वा अन्य कुनै साधारण अनुरोध) | यसलाई आफूले चाहेको संस्करण पहिल्यै थाहा छ। | साधारण नतिजा, वा `-32022` संस्करण गलत भएमा समर्थित संस्करणहरूसहितको नतिजा। |

सर्भरहरूले कार्यान्वयन गर्नैपर्छ `server/discover`; क्लाइन्टहरूले यसलाई कल गर्न सक्छन्। तलका केही
उदाहरणहरूले पहिले खोजी गर्छन्; त्यो ती क्लाइन्टहरूले गरेको छनोट हो,
प्रोटोकलको नियम होइन। `first-request-without-discovery` चरण
[3.17 को wire transcript](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) ले
वास्तविक सर्भरमा अर्को क्रम पनि काम गर्छ भन्ने प्रमाणित गर्छ।

स्थानीय कोड र प्रक्रिया अनुमतिबारे वैकल्पिक अभ्यासका लागि यो प्रयास गर्नुहोस्:
[Python stdio कोड-खोज अभ्यास](./solution/python/code-lookup/README.md).
यसले अस्थायी रिपोजिटरी प्रयोग गर्छ र मोडेल वा क्लाउड खाताको आवश्यकता पर्दैन।

### क्लाइन्टको उदाहरण

यो उदाहरणको क्लाइन्ट हेरौँ:

### TypeScript

यो पूर्ण क्लाइन्ट चल्छ `solution/typescript` बाट `npm ci` पछि `npm run build`:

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

भण्डारमा रहेको क्लाइन्टको `for...in` लूपले स्रोतका अनुक्रमणिकाहरू देखाउँछ, स्रोतका
नामहरू होइन। सर्भरले कुनै ठोस स्रोत सूचीबद्ध नगरेमा यसले स्रोतका अनुक्रमणिका देखाउँदैन; टेम्प्लेटहरू अलग्गै सूचीबद्ध हुन्छन्।
स्रोत। टेम्प्लेटहरू भने अलग्गै सूचीबद्ध हुन्छन्।

## अभ्यास: क्लाइन्ट लेख्ने

माथि भनेझैँ, कोडलाई विस्तारमा बुझाउन समय लिऔँ; चाहनुहुन्छ भने सँगसँगै कोड पनि लेख्नुहोस्।
एउटा भाषा छान्नुहोस्। तलका स्निपेटहरू एकअर्कामा आधारित छन्; Python का लागि
सूचीकरण र आह्वानसम्बन्धी स्निपेटहरू जडान गरिएको `async with`
ब्लकभित्र, त्यो बन्द हुनुअघि राख्नुहोस्। लिङ्क गरिएका समाधानहरूमा पूरा फाइलहरू छन्।

### -१- लाइब्रेरीहरू इम्पोर्ट गर्नुहोस्

क्लाइन्ट र ट्रान्सपोर्ट लाइब्रेरीहरू इम्पोर्ट गर्नुहोस्। **stdio**, प्रयोग गर्दा क्लाइन्टले एउटा
स्थानीय सर्भर सुरु गर्छ र त्यसको मानक इनपुट तथा आउटपुटमार्फत सन्देश आदानप्रदान गर्छ।
अलग्गै होस्ट गरिएको सर्भरका लागि हेर्नुहोस्
[Streamable HTTP](../06-http-streaming/README.md). पुरानो HTTP+SSE
ट्रान्सपोर्ट बहिष्कृत गरिएको छ; नयाँ कार्यान्वयनमा यसको प्रयोग नगर्नुहोस्।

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

Java का लागि, तपाईं अघिल्लो अभ्यासको MCP सर्भरसँग जडान हुने क्लाइन्ट बनाउनुहुनेछ। [MCP सर्भरसँग सुरु गर्ने](../../../../03-GettingStarted/01-first-server/solution/java)बाट उही Java Spring Boot परियोजना संरचना प्रयोग गरी, `SDKClient` फोल्डरमा `src/main/java/com/microsoft/mcp/sample/client/` भन्ने नयाँ Java क्लास बनाएर तलका इम्पोर्टहरू थप्नुहोस्:

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

तपाईंले आफ्नो `Cargo.toml` फाइलमा निम्न निर्भरताहरू थप्नुपर्नेछ।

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

त्यसपछि, क्लाइन्ट कोडमा आवश्यक लाइब्रेरीहरू इम्पोर्ट गर्न सक्नुहुन्छ।

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

अब इन्स्ट्यान्स बनाउनेतर्फ लागौँ।

### -२- क्लाइन्ट र ट्रान्सपोर्टको इन्स्ट्यान्स बनाउने

हामीले ट्रान्सपोर्ट र क्लाइन्ट दुवैको इन्स्ट्यान्स सिर्जना गर्नुपर्नेछ:

#### TypeScript

रिभिजन स्पष्ट रूपमा निश्चित गर्नुहोस्। `connect()` ले कार्यान्वयन गर्छ `server/discover`; यो संस्करण उपलब्ध नगराउने सर्भरले चुपचाप पुरानो संस्करणमा झर्नुको सट्टा असफल हुन्छ।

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

यस उदाहरणमा, `StdioServerParameters` ले सर्भर प्रक्रियाको पहिचान गर्छ।
`main` ले क्लाइन्ट जडान गर्छ, खोजी अनुरोध पठाउँछ, प्रतिक्रियाको प्रमाणीकरण गर्छ,
र सर्भरले घोषणा गरेका क्षमताहरू अपनाउँछ। प्रवेश बिन्दु `main`
सँग चल्छ `asyncio.run`.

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

माथिको कोडमा हामीले:

- आवश्यक लाइब्रेरीहरू इम्पोर्ट गर्‍यौँ।
- stdio ट्रान्सपोर्ट बनाएर क्लाइन्ट सिर्जना गर्‍यौँ `mcpClient`. MCP Server का सुविधा सूचीबद्ध गर्न र आह्वान गर्न हामी पछिल्लो वस्तु प्रयोग गर्नेछौँ।

यो आर्गुमेन्टले कम्पाइल गरिएको सर्भर DLL तर्फ देखाउँछ। यो क्लाइन्ट चलाउनुअघि छेउको
[सर्भर परियोजना](./solution/server/README.md) बनाउनुहोस्।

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

माथिको कोडमा हामीले:

- Streamable HTTP ट्रान्सपोर्ट सेटअप गर्ने मुख्य मेथड बनायौँ, जसले `http://localhost:8080`तर्फ संकेत गर्छ; यसले सर्भरको पूर्वनिर्धारित MCP अन्तिमबिन्दुसँग सञ्चार गर्छ। `/mcp`.
- ट्रान्सपोर्टलाई कन्स्ट्रक्टर प्यारामिटरका रूपमा लिने क्लाइन्ट क्लास बनायौँ।
- आधिकारिक SDK को `io.modelcontextprotocol.modern` प्याकेजबाट सिङ्क्रोनस क्लाइन्ट सिर्जना गरी खोजी गर्नुहोस् `2026-07-28`.
- प्रयोग गर्नुहोस् `HttpClientMcpTransport` प्रत्येक अनुरोधका लागि Streamable HTTP प्रयोग गर्न; पुरानो इनिसियलाइजेसन वा प्रोटोकल सत्रहरू आवश्यक पर्दैन।

#### Rust

भण्डारमा रहेको Rust क्लाइन्टले सर्भर सुरु गर्छ `03-GettingStarted/01-first-server/solution/rust`बाट। यसले खोजी गर्दा `2026-07-28` लाई आफ्नो एकमात्र प्राथमिकता दिइएको संस्करणका रूपमा प्रयोग गर्छ।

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

### -३- सर्भरका सुविधाहरू सूचीबद्ध गर्ने

अब हामीसँग कार्यक्रम चलाउँदा जडान हुन सक्ने क्लाइन्ट छ। तर यसले वास्तवमा आफ्ना सुविधाहरू सूचीबद्ध गर्दैन, त्यसैले अब त्यसो गरौँ:

#### TypeScript

सर्भरले घोषणा गरेका सुविधाहरू जाँच्नुहोस्:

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

यहाँ हामी उपलब्ध स्रोतहरू सूचीबद्ध गर्छौँ, `list_resources()` र टुलहरू, `list_tools` र तिनलाई छाप्छौँ।

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

माथि सर्भरका टुलहरू कसरी सूचीबद्ध गर्न सकिन्छ भन्ने उदाहरण छ। त्यसपछि प्रत्येक टुलको नाम छाप्छौँ।

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

माथिको कोडमा हामीले:

- कल गर्‍यौँ `client.tools().list()` सर्भरका टुलहरू प्राप्त गर्न।
- प्राप्त गर्‍यौँ `ListToolsResult` जसमा नाम, विवरण र इनपुट स्किमासहित सबै टुलबारे जानकारी हुन्छ।

प्रोटोकलले अब `ping`परिभाषित गर्दैन। संस्करण समर्थन वा क्षमता जाँच्नुपर्ने बेला, यसलाई कल गर्नुहोस् `server/discover`.

राम्रो, अब हामीले सबै सुविधाहरू प्राप्त गर्‍यौँ। अब प्रश्न उठ्छ, तिनलाई कहिले प्रयोग गर्ने? यो क्लाइन्ट निकै सरल छ; सरल भन्नुको अर्थ चाहिएको बेला सुविधाहरू हामीले स्पष्ट रूपमा आह्वान गर्नुपर्छ। अर्को अध्यायमा हामी आफ्नै ठूलो भाषा मोडेल (LLM) सम्म पहुँच भएको अझ उन्नत क्लाइन्ट बनाउनेछौँ। तर अहिलेका लागि, सर्भरका सुविधाहरू कसरी आह्वान गर्न सकिन्छ हेरौँ:

#### Rust

फङ्सनमा `main` क्लाइन्ट जडान गरेपछि, सर्भरको जानकारी पढ्नुहोस् र यसका केही सुविधा सूचीबद्ध गर्नुहोस्। `initialize` ह्यान्डशेक हुँदैन; प्रत्येक अनुरोधले आफ्नै प्रोटोकल मेटाडेटा समावेश गर्छ।

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -४- सुविधाहरू आह्वान गर्ने

सुविधाहरू आह्वान गर्न सही आर्गुमेन्टहरू निर्दिष्ट गर्नुपर्छ; केही अवस्थामा आह्वान गर्न खोजेको सुविधाको नाम पनि दिनुपर्छ।

#### TypeScript

अभिवादन पढ्नुहोस्, समीक्षा प्रम्प्ट प्राप्त गर्नुहोस् र जोड गर्नुहोस्:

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

माथिको कोडमा हामीले:

- भनिने स्रोतलाई कल गर्‍यौँ `greeting` प्रयोग गरेर `read_resource`.
- भनिने टुल आह्वान गर्‍यौँ `add` प्रयोग गरेर `call_tool`.

#### .NET

1. टुल कल गर्न केही कोड थपौँ:

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. नतिजा छाप्न, त्यसलाई सम्हाल्ने कोड यहाँ छ:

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

माथिको कोडमा हामीले:

- आधुनिक SDK को `client.tool(...).arguments(...).call()` बिल्डर प्रयोग गरेर क्याल्कुलेटर टुलहरू कल गर्‍यौँ।
- प्रत्येक टुल कलले टुलको नाम र त्यस टुललाई आवश्यक पर्ने आर्गुमेन्टहरूको `Map` समूह निर्दिष्ट गर्छ।
- सर्भरका टुलहरूले निश्चित प्यारामिटर नामहरू अपेक्षा गर्छन् (जस्तै गणितीय क्रियाका लागि "a", "b").
- नतिजाहरू `CallToolResult` सर्भरबाट आएको प्रतिक्रिया समेटिएका वस्तुका रूपमा फर्काइन्छन्।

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

### -५- क्लाइन्ट चलाउने

क्लाइन्ट चलाउन टर्मिनलमा निम्न आदेश टाइप गर्नुहोस्:

#### TypeScript

बाट `solution/typescript`, चलाउनुहोस्:

```sh
npm ci
npm run build
npm run client
```

क्लाइन्टले छेउको `build/index.js` सर्भर सुरु गर्छ; छुट्टै सर्भर टर्मिनल आवश्यक पर्दैन।

#### Python

बाट `solution/python`, यसको
[सेटअप निर्देशनहरू](./solution/python/README.md)पालना गर्नुहोस्, त्यसपछि चलाउनुहोस्:

```sh
python client.py
```

#### .NET

छेउको [सर्भर परियोजना](./solution/server/README.md)बनाउनुहोस्, त्यसपछि चलाउनुहोस्
बाट क्लाइन्ट `solution/dotnet`:

```sh
dotnet run
```

#### Java

पहिले आफ्नो MCP सर्भर `http://localhost:8080`मा चलिरहेको छ भनी सुनिश्चित गर्नुहोस्। त्यसपछि क्लाइन्ट चलाउनुहोस्:

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

वैकल्पिक रूपमा, समाधान फोल्डरमा दिइएको पूरा क्लाइन्ट परियोजना चलाउन सक्नुहुन्छ `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

बाट `solution/rust`,
[Rust सेटअप निर्देशिका](./solution/rust/README.md)पालना गर्नुहोस्, त्यसपछि चलाउनुहोस्:

```bash
cargo fmt
cargo run
```

## कार्य

यस कार्यमा तपाईंले क्लाइन्ट सिर्जना गर्दा सिकेका कुरा प्रयोग गरेर आफ्नै क्लाइन्ट बनाउनुहुनेछ।

तपाईंले आफ्नो क्लाइन्ट कोडमार्फत कल गर्न सक्ने एउटा सर्भर यहाँ छ। त्यसमा थप सुविधा थपेर अझ रोचक बनाउन सक्नुहुन्छ कि हेर्नुहोस्।

### TypeScript

कार्यका लागि यही सर्भर प्रयोग गर्नुहोस्। अर्को टुल थप्नुहोस्, त्यसपछि निश्चित गरिएको क्लाइन्टलाई त्यसलाई कल गर्न विस्तार गर्नुहोस्:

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

थप्ने तरिकाका लागि आधिकारिक उदाहरणहरू हेर्नुहोस् [प्रम्प्टहरू](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) र [स्रोतहरू](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

साथै, आह्वान गर्ने तरिका जान्न यो लिङ्क हेर्नुहोस् [प्रम्प्ट र स्रोतहरू](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

मा [अघिल्लो खण्ड](../../../../03-GettingStarted/01-first-server)तपाईंले Rust प्रयोग गरेर साधारण MCP सर्भर बनाउन सिक्नुभयो। त्यसैलाई अझ विकसित गर्न सक्नुहुन्छ, वा Rust मा आधारित MCP सर्भरका थप उदाहरणका लागि यो लिङ्क हेर्नुहोस्: [MCP सर्भरका उदाहरणहरू](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## समाधान

यस **समाधान फोल्डर** भित्र विभिन्न भाषाका क्लाइन्टहरू छन्। केहीले एउटा
स्थानीय सर्भर सुरु गर्छन् भने Java क्लाइन्ट अलग्गै चलिरहेको सर्भरसँग जडान हुन्छ।
क्षमता र सेटअप फरक हुन्छन्; आफ्नो भाषाका लागि README पालना गर्नुहोस्।

### 📁 समाधानको संरचना

भाषा छान्न [समाधानहरूको सूची](./solution/README.md)प्रयोग गर्नुहोस्। प्रत्येक समाधानमा
आफ्नै परियोजना फाइल र सेटअप निर्देशिका हुन्छ। `solution/server` डाइरेक्टरीमा
थप .NET सर्भर छ।

### 🚀 प्रत्येक समाधानमा के समावेश छ

प्रत्येक भाषाका समाधानमा परियोजना वा स्क्रिप्ट र README समावेश हुन्छ
जसमा सेटअप र चलाउने निर्देशनहरू छन्।

### 📖 समाधानहरू प्रयोग गर्ने

निर्भरता इन्स्टल गर्न, बिल्ड गर्न र चलाउन छानिएको भाषाको README पालना गर्नुहोस्
क्लाइन्ट। **TypeScript को उदाहरणीय आउटपुटमा** प्रम्प्ट वस्तु र अभिवादन समावेश छन्
टेम्प्लेट, स्रोतको पाठ र उपकरणको नतिजा। उदाहरणका लागि:

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

पूर्ण दस्तावेजीकरण र चरणबद्ध निर्देशनहरूका लागि, हेर्नुहोस्: **[📖 समाधानको दस्तावेजीकरण](./solution/README.md)**

## 🎯 पूर्ण उदाहरणहरू

यी स्वतन्त्र उदाहरणहरूले विभिन्न क्लाइन्ट सञ्चालनहरू देखाउँछन्। तिनले
सबैले उस्तै सुविधाहरू कार्यान्वयन गर्दैनन् वा उही ट्रान्सपोर्ट प्रयोग गर्दैनन्।

### उपलब्ध पूर्ण उदाहरणहरू

| भाषा | फाइल | विवरण |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | Streamable HTTP प्रयोग गर्ने Java क्लाइन्ट |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | stdio ट्रान्सपोर्ट र स्वचालित सर्भर सुरुवात प्रयोग गर्ने पूर्ण C# क्लाइन्ट |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | उपकरणहरू, स्रोत र प्रम्प्ट देखाउने TypeScript क्लाइन्ट |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | सबै उपलब्ध उपकरणहरू सूचीबद्ध गर्न पृष्ठाङ्कन कर्सरहरू पछ्याउने एसिन्क्रोनस Python क्लाइन्ट |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | एसिन्क्रोनस सञ्चालनका लागि Tokio प्रयोग गर्ने हालको Rust क्लाइन्ट |

**यसको सट्टा के आयो:** दोहोरो Rust सूची हटाइयो, किनकि यसले
पुरानो जीवनचक्र र नभएको सहायक सर्भर मार्ग प्रयोग गर्थ्यो। चलाउन मिल्ने
[Rust समाधान](./solution/rust/README.md), प्रयोग गर्नुहोस् जसले आधुनिक खोज विधि छान्छ।
हटाइएको ह्यान्डशेकका लागि [२०२६-०७-२८ को परिवर्तन विवरण](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
हेर्नुहोस्।

### पूर्ण उदाहरणहरूबाट सुरु गर्ने तरिका

1. **आफूलाई मन पर्ने भाषा** माथिको तालिकाबाट छान्नुहोस्
2. **पूर्ण उदाहरण फाइल** पूरै कार्यान्वयन बुझ्नका लागि समीक्षा गर्नुहोस्
3. **उदाहरण चलाउनुहोस्** प्रयोग गरेर [`complete_examples.md`](./complete_examples.md)
   वा Rust समाधानको मार्गदर्शिका प्रयोग गरेर
4. **परिमार्जन गर्नुहोस् र विस्तार गर्नुहोस्** आफ्नो खास प्रयोगका लागि उदाहरण

यी उदाहरणहरू चलाउने र अनुकूलित गर्ने विस्तृत दस्तावेजीकरणका लागि, हेर्नुहोस्: **[📖 पूर्ण उदाहरणहरूको दस्तावेजीकरण](./complete_examples.md)**

### 💡 समाधान र पूर्ण उदाहरणहरू

| **समाधान फोल्डर** | **पूर्ण उदाहरणहरू** |
|--------------------|--------------------- |
| बिल्ड फाइलहरूसहितको पूर्ण परियोजना संरचना | एकल-फाइल कार्यान्वयनहरू |
| निर्भरताहरूसहित चलाउन तयार | केन्द्रित कोड उदाहरणहरू |
| भाषा-विशिष्ट परियोजना | शैक्षिक सन्दर्भ सामग्री |
| भाषा-विशिष्ट उपकरणहरू | विभिन्न भाषाहरूबीचको तुलना |

दुवै दृष्टिकोण उपयोगी छन्— **समाधान फोल्डर** पूर्ण परियोजनाहरूका लागि र **पूर्ण उदाहरणहरू** सिक्न र सन्दर्भका लागि प्रयोग गर्नुहोस्।

## मुख्य निष्कर्षहरू

यस अध्यायमा क्लाइन्टहरूबारेका मुख्य निष्कर्षहरू यी हुन्:

- सर्भरका सुविधाहरू पत्ता लगाउन र प्रयोग गर्न दुवैका लागि प्रयोग गर्न सकिन्छ।
- क्लाइन्ट आफैँ सुरु हुँदा सर्भर पनि सुरु गर्न सक्छ (यस अध्यायमा जस्तै) तर क्लाइन्टहरू चलिरहेका सर्भरहरूमा पनि जडान हुन सक्छन्।
- अघिल्लो अध्यायमा वर्णन गरिएको Inspector जस्ता विकल्पहरूसँगै सर्भरका क्षमता परीक्षण गर्ने यो उत्कृष्ट तरिका हो।

## आफ्नो बुझाइ जाँच्नुहोस्

कुनै उपकरण आह्वान गर्नुअघि उपकरणहरूको सूची किन हेर्ने? सूचीले क्लाइन्टलाई कुन उपकरणहरू
उपलब्ध छन् र प्रत्येक उपकरणले कस्तो इनपुट अपेक्षा गर्छ भन्ने बताउँछ।

## थप स्रोतहरू

- [MCP मा क्लाइन्टहरू निर्माण गर्ने](https://modelcontextprotocol.io/quickstart/client)

## नमुनाहरू

- [Java Calculator](../samples/java/calculator/README.md)
- [.NET Calculator](../../../../03-GettingStarted/samples/csharp)
- [JavaScript Calculator](../samples/javascript/README.md)
- [TypeScript Calculator](../samples/typescript/README.md)
- [Python Calculator](../../../../03-GettingStarted/samples/python)
- [Rust Calculator](../../../../03-GettingStarted/samples/rust)

## अब के गर्ने

- अर्को: [LLM सहित क्लाइन्ट सिर्जना गर्ने](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->