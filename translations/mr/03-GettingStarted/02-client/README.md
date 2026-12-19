# क्लायंट तयार करणे

हा धडा लक्ष्यित करतो [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**पातळी:** नवशिक्यांसाठी. **नियोजनाचा अंदाज:** सेटअपचा वेळ वगळून ४५–९० मिनिटे.
**पूर्वतयारी:** [तुमचा पहिला सर्व्हर](../01-first-server/README.md).

**प्रवास:** [मागील: पहिला सर्व्हर](../01-first-server/README.md) |
[पुढील: LLM असलेला क्लायंट](../03-llm-client/README.md).

क्लायंट हे खास अनुप्रयोग किंवा स्क्रिप्ट असतात, जे संसाधने, साधने आणि प्रॉम्प्टची विनंती करण्यासाठी थेट MCP सर्व्हरशी संवाद साधतात. सर्व्हरशी संवाद साधण्यासाठी ग्राफिकल इंटरफेस देणारे inspector tool वापरण्याऐवजी, स्वतःचा क्लायंट लिहिल्याने प्रोग्रामद्वारे आणि स्वयंचलित पद्धतीने संवाद साधता येतो. त्यामुळे विकासकांना MCP क्षमता त्यांच्या स्वतःच्या कार्यप्रवाहात समाकलित करता येतात, कामे स्वयंचलित करता येतात आणि विशिष्ट गरजांनुसार खास उपाय तयार करता येतात.

## आढावा

या धड्यात Model Context Protocol मधील क्लायंटची संकल्पना (MCP) परिसंस्थेची ओळख करून दिली आहे. स्वतःचा क्लायंट कसा लिहायचा आणि तो MCP सर्व्हरशी कसा जोडायचा हे तुम्ही शिकाल.

## अध्ययनाची उद्दिष्टे

हा धडा पूर्ण झाल्यावर तुम्हाला पुढील गोष्टी करता येतील:

- क्लायंट काय करू शकतो हे समजून घेणे.
- स्वतःचा क्लायंट लिहिणे.
- क्लायंट अपेक्षेप्रमाणे कार्य करतो याची खात्री करण्यासाठी तो MCP सर्व्हरशी जोडणे आणि तपासणे.

## क्लायंट लिहिताना काय करावे लागते?

क्लायंट लिहिण्यासाठी तुम्हाला पुढील गोष्टी कराव्या लागतील:

- **योग्य लायब्ररी आयात करा**. आधी वापरलेलीच लायब्ररी वापराल, फक्त वेगळ्या रचना असतील.
- **क्लायंट इन्स्टन्स तयार करा**. यात क्लायंट इन्स्टन्स तयार करून तो निवडलेल्या ट्रान्सपोर्ट पद्धतीशी जोडणे समाविष्ट आहे.
- **कोणती संसाधने सूचीबद्ध करायची ते ठरवा**. तुमच्या MCP सर्व्हरमध्ये संसाधने, साधने आणि प्रॉम्प्ट आहेत; त्यांपैकी काय सूचीबद्ध करायचे ते तुम्हाला ठरवावे लागेल.
- **क्लायंट होस्ट अनुप्रयोगात समाकलित करा**. सर्व्हरच्या क्षमता समजल्यानंतर, वापरकर्त्याने प्रॉम्प्ट किंवा इतर आदेश दिल्यावर सर्व्हरचे संबंधित वैशिष्ट्य वापरले जाईल अशा प्रकारे क्लायंट तुमच्या होस्ट अनुप्रयोगात समाकलित करणे आवश्यक आहे.

आपण काय करणार आहोत याची उच्च पातळीवर कल्पना घेतल्यानंतर, आता पुढे एक उदाहरण पाहू.

### पहिली विनंती कोणती असते?

यामध्ये `2026-07-28` कोणताही `initialize` हँडशेक नसतो आणि पहिला कॉल करणे आवश्यक नसते.
प्रत्येक विनंतीमध्ये तिची प्रोटोकॉल आवृत्ती आणि क्लायंट क्षमता असतात `_meta`,
म्हणून या दोन्ही पहिल्या विनंत्या वैध आहेत:

| पहिली विनंती | क्लायंटने हा पर्याय निवडल्यास | सर्व्हर काय परत करतो |
| --- | --- | --- |
| `server/discover` | इतर काही करण्यापूर्वी त्याला समर्थित आवृत्त्या आणि सर्व्हर क्षमता जाणून घ्यायच्या आहेत. | `supportedVersions`, क्षमता आणि सर्व्हरची माहिती. |
| `tools/list` (किंवा इतर कोणतीही सामान्य विनंती) | त्याला हवी असलेली आवृत्ती आधीच माहीत आहे. | सामान्य परिणाम, किंवा `-32022` आवृत्ती चुकीची असल्यास समर्थित आवृत्त्यांसह प्रतिसाद. |

सर्व्हरने याची अंमलबजावणी करणे आवश्यक आहे `server/discover`; क्लायंट हे वापरू शकतात. खालील अनेक
उदाहरणे आधी शोध घेतात; हा त्या क्लायंटचा निर्णय आहे,
प्रोटोकॉलचा नियम नाही. या `first-request-without-discovery` पायरीमुळे
[3.17 वायर ट्रान्सक्रिप्ट](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) हे सिद्ध होते की
दुसरा क्रम प्रत्यक्ष सर्व्हरवरही कार्य करतो.

स्थानिक कोड आणि प्रक्रिया परवानग्यांचा ऐच्छिक सराव करण्यासाठी, हा
[Python stdio कोड-लुकअप सराव](./solution/python/code-lookup/README.md).
करून पाहा. यात तात्पुरते repository वापरले जाते आणि मॉडेल किंवा क्लाउड खात्याची गरज नसते.

### एक उदाहरणार्थ क्लायंट

या उदाहरणार्थ क्लायंटकडे पाहूया:

### TypeScript

हा संपूर्ण क्लायंट येथून चालतो `solution/typescript` नंतर `npm ci` आणि `npm run build`:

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

आधीच समाविष्ट केलेल्या क्लायंटचा `for...in` लूप संसाधनांची नावे नव्हे, तर संसाधनांचे अनुक्रमणिका क्रमांक दाखवतो.
सर्व्हरने कोणतीही ठोस
संसाधने सूचीबद्ध न केल्यास तो संसाधनांचे अनुक्रमणिका क्रमांक दाखवत नाही; टेम्पलेट स्वतंत्रपणे सूचीबद्ध केले जातात.

## सराव: क्लायंट लिहिणे

वर म्हटल्याप्रमाणे, कोड समजावून घेण्यासाठी निवांतपणे वेळ घेऊया; तुम्हाला हवे असल्यास आमच्याबरोबर कोडही लिहा.
एक भाषा निवडा. पुढील कोडचे तुकडे एकमेकांवर आधारित आहेत; Python साठी,
सूची आणि invocation चे तुकडे जोडलेल्या `async with`
ब्लॉकमध्ये, तो संपण्यापूर्वी ठेवा. लिंक केलेल्या उपायांमध्ये पूर्ण फाइल्स आहेत.

### -१- लायब्ररी आयात करा

क्लायंट आणि ट्रान्सपोर्ट लायब्ररी आयात करा. येथे **stdio**, वापरल्यास क्लायंट
स्थानिक सर्व्हर सुरू करतो आणि त्याच्या मानक इनपुट व आउटपुटद्वारे संदेशांची देवाणघेवाण करतो.
स्वतंत्रपणे होस्ट केलेल्या सर्व्हरसाठी,
[Streamable HTTP](../06-http-streaming/README.md)पाहा. जुना HTTP+SSE
ट्रान्सपोर्ट अवमूल्यित झाला आहे; नवीन अंमलबजावणींसाठी तो वापरू नका.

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

Java साठी, मागील सरावातील MCP सर्व्हरशी जोडणारा क्लायंट तयार कराल. त्याच Java Spring Boot प्रकल्प रचनेचा वापर करून [MCP सर्व्हरसह सुरुवात](../../../../03-GettingStarted/01-first-server/solution/java)येथील सूचना पाळा; `SDKClient` फोल्डरमध्ये `src/main/java/com/microsoft/mcp/sample/client/` नवीन Java क्लास तयार करा आणि पुढील imports जोडा:

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

तुमच्या `Cargo.toml` फाइलमध्ये पुढील dependencies जोडाव्या लागतील.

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

त्यानंतर, क्लायंट कोडमध्ये आवश्यक लायब्ररी आयात करू शकता.

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

आता इन्स्टन्स तयार करण्याकडे वळूया.

### -२- क्लायंट आणि ट्रान्सपोर्टचे इन्स्टन्स तयार करणे

आपल्याला ट्रान्सपोर्टचे आणि क्लायंटचे इन्स्टन्स तयार करावे लागतील:

#### TypeScript

रिव्हिजन स्पष्टपणे निश्चित करा. `connect()` हे कार्य करते `server/discover`; ही आवृत्ती उपलब्ध नसलेला सर्व्हर गुपचूप जुनी आवृत्ती वापरण्याऐवजी अयशस्वी होतो.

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

या उदाहरणात, `StdioServerParameters` सर्व्हर प्रक्रिया ओळखते.
`main` क्लायंट जोडते, शोध विनंती पाठवते, प्रतिसादाची पडताळणी करते,
आणि सर्व्हरने जाहीर केलेल्या क्षमता स्वीकारते. प्रवेशबिंदू हे चालवतो `main`
यासह `asyncio.run`.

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

वरील कोडमध्ये आपण:

- आवश्यक लायब्ररी आयात केल्या.
- stdio ट्रान्सपोर्ट तयार केला आणि क्लायंट तयार केला `mcpClient`. MCP सर्व्हरवरील वैशिष्ट्ये सूचीबद्ध करण्यासाठी आणि वापरण्यासाठी आपण क्लायंटचा उपयोग करणार आहोत.

हा युक्तिवाद संकलित सर्व्हर DLL कडे निर्देश करतो. हा क्लायंट चालवण्यापूर्वी शेजारील
[सर्व्हर प्रकल्प](./solution/server/README.md) तयार करा.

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

वरील कोडमध्ये आपण:

- Streamable HTTP ट्रान्सपोर्ट सेट करणारी मुख्य पद्धत तयार केली; तो पुढील पत्त्याकडे निर्देश करतो `http://localhost:8080`; तो सर्व्हरच्या डीफॉल्ट MCP endpoint शी संवाद साधतो, `/mcp`.
- ट्रान्सपोर्टला constructor parameter म्हणून घेणारा क्लायंट क्लास तयार केला.
- अधिकृत SDK च्या `io.modelcontextprotocol.modern` पॅकेजमधून synchronous क्लायंट तयार करा आणि शोध घ्या `2026-07-28`.
- Streamable HTTP प्रति-विनंतीसाठी वापरा `HttpClientMcpTransport` ; जुन्या initialization किंवा protocol sessions शिवाय.

#### Rust

आधीच समाविष्ट केलेला Rust क्लायंट येथून सर्व्हर सुरू करतो `03-GettingStarted/01-first-server/solution/rust`. तो शोधासाठी `2026-07-28` ही एकमेव पसंतीची आवृत्ती म्हणून वापरतो.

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

### -३- सर्व्हरची वैशिष्ट्ये सूचीबद्ध करणे

आता प्रोग्राम चालवल्यावर सर्व्हरशी जोडू शकणारा क्लायंट आपल्याकडे आहे. मात्र, तो त्याची वैशिष्ट्ये सूचीबद्ध करत नाही; चला, आता ते करूया:

#### TypeScript

सर्व्हरने जाहीर केलेली वैशिष्ट्ये तपासा:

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

येथे आपण उपलब्ध संसाधने, `list_resources()` आणि साधने सूचीबद्ध करतो, `list_tools` आणि ती छापतो.

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

सर्व्हरवरील साधने कशी सूचीबद्ध करायची याचे वरील उदाहरण आहे. त्यानंतर प्रत्येक साधनाचे नाव छापतो.

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

वरील कोडमध्ये आपण:

- कॉल केले `client.tools().list()` सर्व्हरची साधने मिळवण्यासाठी.
- प्राप्त केले `ListToolsResult` ज्यात सर्व साधनांची माहिती—त्यांची नावे, वर्णने आणि इनपुट स्कीमा यांसह—असते.

प्रोटोकॉलमध्ये आता `ping`ची व्याख्या नाही. आवृत्ती समर्थन किंवा क्षमता तपासायच्या असतील, तर कॉल करा `server/discover`.

छान, आता आपण सर्व वैशिष्ट्ये मिळवली आहेत. आता प्रश्न असा आहे की त्यांचा वापर कधी करायचा? हा क्लायंट अगदी साधा आहे; म्हणजे आपल्याला हवी असलेली वैशिष्ट्ये स्पष्टपणे कॉल करावी लागतील. पुढील प्रकरणात आपण स्वतःच्या मोठ्या भाषा मॉडेलला (LLM) प्रवेश असलेला अधिक प्रगत क्लायंट तयार करू. पण आत्तासाठी, सर्व्हरवरील वैशिष्ट्ये कशी वापरता येतील ते पाहूया:

#### Rust

या `main` फंक्शनमध्ये, क्लायंट जोडल्यानंतर सर्व्हरची माहिती वाचा आणि त्याची काही वैशिष्ट्ये सूचीबद्ध करा. कोणताही `initialize` हँडशेक नाही; प्रत्येक विनंतीसोबत तिचा स्वतःचा प्रोटोकॉल मेटाडेटा असतो.

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -४- वैशिष्ट्ये वापरणे

वैशिष्ट्ये वापरण्यासाठी, योग्य युक्तिवाद दिले आहेत याची आणि काही बाबतीत आपण जे वापरणार आहोत त्याचे नाव योग्य असल्याची खात्री करावी लागेल.

#### TypeScript

अभिवादन वाचा, पुनरावलोकन प्रॉम्प्ट मिळवा आणि बेरीज करा:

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

वरील कोडमध्ये आपण:

- नावाचे संसाधन कॉल केले `greeting` वापरून `read_resource`.
- नावाचे साधन वापरले `add` वापरून `call_tool`.

#### .NET

1. साधन कॉल करण्यासाठी काही कोड जोडूया:

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. परिणाम छापण्यासाठी, तो हाताळणारा कोड येथे आहे:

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

वरील कोडमध्ये आपण:

- आधुनिक SDK च्या `client.tool(...).arguments(...).call()` builder चा वापर करून कॅल्क्युलेटर साधने कॉल केली.
- प्रत्येक साधन कॉलमध्ये साधनाचे नाव आणि त्या साधनाला आवश्यक असलेला `Map` युक्तिवादांचा समावेश असतो.
- सर्व्हरची साधने विशिष्ट पॅरामीटर नावे अपेक्षित ठेवतात (उदा. गणिती क्रियांसाठी "a", "b").
- परिणाम `CallToolResult` सर्व्हरकडून मिळालेला प्रतिसाद असलेल्या objects स्वरूपात परत केले जातात.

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

### -५- क्लायंट चालवा

क्लायंट चालवण्यासाठी टर्मिनलमध्ये पुढील आदेश टाइप करा:

#### TypeScript

येथून `solution/typescript`चालवा:

```sh
npm ci
npm run build
npm run client
```

क्लायंट त्याचा शेजारील `build/index.js` सर्व्हर सुरू करतो; सर्व्हरसाठी वेगळे टर्मिनल आवश्यक नाही.

#### Python

येथून `solution/python`त्याच्या
[सेटअप सूचनांचे](./solution/python/README.md)पालन करा आणि मग चालवा:

```sh
python client.py
```

#### .NET

शेजारील [सर्व्हर प्रकल्प](./solution/server/README.md)तयार करा, त्यानंतर चालवा
क्लायंट येथून `solution/dotnet`:

```sh
dotnet run
```

#### Java

प्रथम, तुमचा MCP सर्व्हर येथे सुरू आहे याची खात्री करा `http://localhost:8080`. मग क्लायंट चालवा:

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

पर्यायाने, solution फोल्डरमध्ये दिलेला संपूर्ण क्लायंट प्रकल्प चालवू शकता `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

येथून `solution/rust`यातील
[Rust सेटअप मार्गदर्शक](./solution/rust/README.md)सूचनांचे पालन करा आणि मग चालवा:

```bash
cargo fmt
cargo run
```

## असाइनमेंट

या असाइनमेंटमध्ये, क्लायंट तयार करताना शिकलेल्या गोष्टी वापरून स्वतःचा क्लायंट तयार कराल.

तुमच्या क्लायंट कोडद्वारे कॉल करण्यासाठी येथे एक सर्व्हर दिला आहे. सर्व्हर अधिक मनोरंजक करण्यासाठी त्यात आणखी वैशिष्ट्ये जोडता येतात का ते पाहा.

### TypeScript

असाइनमेंटसाठी हा सध्याचा सर्व्हर वापरा. आणखी एक साधन जोडा आणि त्याला कॉल करण्यासाठी निश्चित केलेला क्लायंट वाढवा:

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

जोडण्याविषयी अधिकृत उदाहरणे पाहा [प्रॉम्प्ट](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) आणि [संसाधने](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

तसेच, वापरण्याच्या पद्धतीसाठी ही लिंक पाहा [प्रॉम्प्ट आणि संसाधने](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

या [मागील विभागात](../../../../03-GettingStarted/01-first-server), तुम्ही Rust वापरून साधा MCP सर्व्हर कसा तयार करायचा ते शिकलात. त्याच्यावर पुढे काम करू शकता किंवा Rust-आधारित MCP सर्व्हरची आणखी उदाहरणे पाहण्यासाठी ही लिंक तपासू शकता: [MCP सर्व्हरची उदाहरणे](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## उपाय

या **solution फोल्डरमध्ये** प्रत्येक भाषेसाठीचे क्लायंट आहेत. काही स्थानिक सर्व्हर सुरू करतात,
तर Java क्लायंट स्वतंत्रपणे चालणाऱ्या सर्व्हरशी जोडतो.
क्षमता आणि सेटअप वेगवेगळे असतात; तुमच्या भाषेसाठीच्या README मधील सूचनांचे पालन करा.

### 📁 Solution ची रचना

मधील [solution अनुक्रमणिकेतून](./solution/README.md)एक भाषा निवडा. प्रत्येक solution मध्ये
स्वतःच्या प्रकल्प फाइल्स आणि सेटअप मार्गदर्शक असतो. या `solution/server` डिरेक्टरीमध्ये
अतिरिक्त .NET सर्व्हर आहे.

### 🚀 प्रत्येक solution मध्ये काय समाविष्ट आहे

प्रत्येक भाषा-विशिष्ट solution मध्ये प्रकल्प किंवा स्क्रिप्ट आणि README असतो
ज्यात सेटअप आणि चालवण्याच्या सूचना असतात.

### 📖 Solutions वापरणे

निवडलेल्या भाषेच्या README मधील सूचनांनुसार अवलंबित्वे इन्स्टॉल करा, तयार करा आणि चालवा
क्लायंट. **TypeScript उदाहरणाचे आउटपुट** यात प्रॉम्प्ट object आणि अभिवादन समाविष्ट आहे
टेम्पलेट, संसाधनाचा मजकूर आणि साधनाचा परिणाम. उदाहरणार्थ:

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

संपूर्ण दस्तऐवजीकरण आणि चरण-दर-चरण सूचनांसाठी, येथे पहा: **[📖 सोल्यूशनचे दस्तऐवजीकरण](./solution/README.md)**

## 🎯 संपूर्ण उदाहरणे

ही स्वतंत्र उदाहरणे क्लायंटच्या विविध ऑपरेशन्स दाखवतात. ती
सर्व समान वैशिष्ट्ये लागू करत नाहीत किंवा समान ट्रान्सपोर्ट वापरत नाहीत.

### उपलब्ध संपूर्ण उदाहरणे

| भाषा | फाइल | वर्णन |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | Streamable HTTP वापरणारा Java क्लायंट |
| **संपूर्ण C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | stdio ट्रान्सपोर्ट वापरणारा, सर्व्हर आपोआप सुरू करणारा क्लायंट# stdio ट्रान्सपोर्ट वापरणारा, सर्व्हर आपोआप सुरू करणारा क्लायंट |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | साधने, संसाधन आणि प्रॉम्प्ट दाखवणारा TypeScript क्लायंट |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | उपलब्ध प्रत्येक साधनाची यादी करण्यासाठी पृष्ठांकन कर्सर वापरणारा Async Python क्लायंट |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | असिंक्रोनस ऑपरेशन्ससाठी Tokio वापरणारा सध्याचा Rust क्लायंट |

**याच्या जागी काय आले:** डुप्लिकेट Rust नोंद काढून टाकण्यात आली, कारण त्यात
जुना जीवनचक्र आणि अस्तित्वात नसलेला सिब्लिंग सर्व्हर पथ वापरला होता. आधुनिक डिस्कव्हरी निवडणारे चालवता येण्याजोगे
[Rust सोल्यूशन](./solution/rust/README.md), वापरा.
काढून टाकलेल्या हँडशेकबद्दल [2026-07-28 चेंजलॉग](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
पहा.

### संपूर्ण उदाहरणांसह सुरुवात

1. **तुमची पसंतीची भाषा निवडा** वरील तक्त्यातून
2. **संपूर्ण उदाहरण फाइल पाहा** संपूर्ण अंमलबजावणी समजून घेण्यासाठी
3. **उदाहरण चालवा** वापरून [`complete_examples.md`](./complete_examples.md)
   किंवा Rust सोल्यूशन मार्गदर्शक
4. **बदल करा आणि विस्तार करा** तुमच्या विशिष्ट उपयोगासाठी उदाहरण

ही उदाहरणे चालवण्याबद्दल आणि सानुकूलित करण्याबद्दलच्या तपशीलवार दस्तऐवजीकरणासाठी, येथे पहा: **[📖 संपूर्ण उदाहरणांचे दस्तऐवजीकरण](./complete_examples.md)**

### 💡 सोल्यूशन विरुद्ध संपूर्ण उदाहरणे

| **सोल्यूशन फोल्डर** | **संपूर्ण उदाहरणे** |
|--------------------|--------------------- |
| बिल्ड फाइल्ससह संपूर्ण प्रकल्प रचना | एकाच फाइलमधील अंमलबजावणी |
| डिपेंडन्सीसह चालवण्यास तयार | नेमक्या मुद्द्यावर लक्ष केंद्रित करणारी कोड उदाहरणे |
| भाषेनुसार प्रकल्प | शैक्षणिक संदर्भ |
| भाषेनुसार टूलिंग | भाषांमधील तुलना |

दोन्ही पद्धती उपयुक्त आहेत — **सोल्यूशन फोल्डर** संपूर्ण प्रकल्पांसाठी आणि **संपूर्ण उदाहरणे** शिकण्यासाठी आणि संदर्भासाठी वापरा.

## मुख्य मुद्दे

या प्रकरणातील क्लायंटबद्दलचे मुख्य मुद्दे पुढीलप्रमाणे आहेत:

- सर्व्हरवरील वैशिष्ट्ये शोधण्यासाठी आणि वापरण्यासाठी याचा उपयोग करता येतो.
- क्लायंट स्वतः सुरू होत असताना सर्व्हर सुरू करू शकतो (या प्रकरणाप्रमाणे) परंतु क्लायंट चालू असलेल्या सर्व्हरशीही जोडले जाऊ शकतात.
- मागील प्रकरणात सांगितल्याप्रमाणे, Inspector सारख्या पर्यायांसोबत सर्व्हरची क्षमता तपासण्याचा हा एक उत्तम मार्ग आहे.

## तुमची समज तपासा

एखादे साधन वापरण्यापूर्वी साधनांची यादी का करावी? यादीमुळे क्लायंटला कोणती साधने
उपलब्ध आहेत आणि प्रत्येक साधनाला कोणता इनपुट अपेक्षित आहे हे कळते.

## अतिरिक्त संसाधने

- [MCP मध्ये क्लायंट तयार करणे](https://modelcontextprotocol.io/quickstart/client)

## नमुने

- [Java कॅल्क्युलेटर](../samples/java/calculator/README.md)
- [.NET कॅल्क्युलेटर](../../../../03-GettingStarted/samples/csharp)
- [JavaScript कॅल्क्युलेटर](../samples/javascript/README.md)
- [TypeScript कॅल्क्युलेटर](../samples/typescript/README.md)
- [Python कॅल्क्युलेटर](../../../../03-GettingStarted/samples/python)
- [Rust कॅल्क्युलेटर](../../../../03-GettingStarted/samples/rust)

## पुढे काय

- पुढील: [LLM सह क्लायंट तयार करणे](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->