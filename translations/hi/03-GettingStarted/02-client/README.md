# क्लाइंट बनाना

यह पाठ लक्षित करता है [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**स्तर:** शुरुआती। **अनुमानित समय:** सेटअप को छोड़कर 45–90 मिनट।
**पूर्वापेक्षा:** [आपका पहला सर्वर](../01-first-server/README.md).

**यात्रा:** [पिछला: पहला सर्वर](../01-first-server/README.md) |
[अगला: LLM वाला क्लाइंट](../03-llm-client/README.md).

क्लाइंट कस्टम एप्लिकेशन या स्क्रिप्ट होते हैं, जो संसाधनों, टूल और प्रॉम्प्ट का अनुरोध करने के लिए सीधे MCP सर्वर से संवाद करते हैं। इंस्पेक्टर टूल का उपयोग करने के विपरीत, जो सर्वर से बातचीत के लिए ग्राफ़िकल इंटरफ़ेस प्रदान करता है, अपना क्लाइंट लिखने से प्रोग्रामेटिक और स्वचालित इंटरैक्शन संभव होते हैं। इससे डेवलपर MCP क्षमताओं को अपने वर्कफ़्लो में एकीकृत कर सकते हैं, कार्यों को स्वचालित बना सकते हैं और विशिष्ट आवश्यकताओं के अनुरूप कस्टम समाधान बना सकते हैं।

## अवलोकन

यह पाठ Model Context Protocol के भीतर क्लाइंट की अवधारणा से परिचित कराता है (MCP) इकोसिस्टम। आप सीखेंगे कि अपना क्लाइंट कैसे लिखें और उसे MCP सर्वर से कैसे कनेक्ट करें।

## सीखने के उद्देश्य

इस पाठ के अंत तक, आप यह कर सकेंगे:

- समझना कि क्लाइंट क्या कर सकता है।
- अपना क्लाइंट लिखना।
- क्लाइंट को MCP सर्वर से कनेक्ट करके जाँचना, ताकि यह सुनिश्चित हो कि सर्वर अपेक्षा के अनुसार काम करता है।

## क्लाइंट लिखने में क्या-क्या शामिल है?

क्लाइंट लिखने के लिए, आपको ये काम करने होंगे:

- **सही लाइब्रेरी इंपोर्ट करें**. आप पहले वाली ही लाइब्रेरी का उपयोग करेंगे, बस अलग कंस्ट्रक्ट्स के साथ।
- **क्लाइंट का इंस्टेंस बनाएँ**. इसमें क्लाइंट इंस्टेंस बनाना और उसे चुने हुए ट्रांसपोर्ट तरीके से कनेक्ट करना शामिल होगा।
- **तय करें कि कौन से संसाधन सूचीबद्ध करने हैं**. आपके MCP सर्वर में संसाधन, टूल और प्रॉम्प्ट हैं; आपको तय करना होगा कि इनमें से किसे सूचीबद्ध करना है।
- **क्लाइंट को होस्ट एप्लिकेशन में एकीकृत करें**. सर्वर की क्षमताएँ जानने के बाद, आपको इसे अपने होस्ट एप्लिकेशन में एकीकृत करना होगा, ताकि उपयोगकर्ता प्रॉम्प्ट या कोई अन्य कमांड टाइप करे तो सर्वर की संबंधित सुविधा शुरू हो जाए।

अब जब हमें मोटे तौर पर समझ आ गया है कि हम क्या करने वाले हैं, तो आइए आगे एक उदाहरण देखें।

### सबसे पहले कौन-सा अनुरोध आता है?

में `2026-07-28` कोई `initialize` हैंडशेक नहीं होता और न ही कोई पहला कॉल अनिवार्य है।
हर अनुरोध में उसका प्रोटोकॉल संस्करण और क्लाइंट की क्षमताएँ शामिल होती हैं `_meta`,
इसलिए ये दोनों पहले अनुरोध मान्य हैं:

| पहला अनुरोध | क्लाइंट इसे क्यों चुनता है | सर्वर क्या लौटाता है |
| --- | --- | --- |
| `server/discover` | वह कुछ भी करने से पहले समर्थित संस्करण और सर्वर की क्षमताएँ जानना चाहता है। | `supportedVersions`, क्षमताएँ और सर्वर की जानकारी। |
| `tools/list` (या कोई अन्य सामान्य अनुरोध) | उसे पहले से पता है कि उसे कौन-सा संस्करण चाहिए। | सामान्य परिणाम, या `-32022` यदि संस्करण गलत है तो समर्थित संस्करणों के साथ। |

सर्वर को लागू करना ही होगा `server/discover`; क्लाइंट इसे कॉल कर सकते हैं। नीचे दिए गए कई
उदाहरण पहले जानकारी प्राप्त करते हैं; यह उन क्लाइंट का चुना हुआ तरीका है,
प्रोटोकॉल का नियम नहीं। `first-request-without-discovery` का चरण
[3.17 वायर ट्रांसक्रिप्ट](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) साबित करता है कि
दूसरा क्रम किसी वास्तविक सर्वर के साथ काम करता है।

स्थानीय कोड और प्रोसेस अनुमतियों का वैकल्पिक अभ्यास करने के लिए, यह आज़माएँ:
[Python का stdio कोड-लुकअप अभ्यास](./solution/python/code-lookup/README.md).
यह एक अस्थायी रिपॉज़िटरी का उपयोग करता है और इसके लिए किसी मॉडल या क्लाउड खाते की ज़रूरत नहीं है।

### एक उदाहरण क्लाइंट

आइए इस उदाहरण क्लाइंट पर नज़र डालें:

### TypeScript

यह पूरा क्लाइंट यहाँ से चलता है `solution/typescript` के बाद `npm ci` और `npm run build`:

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

चेक-इन किए गए क्लाइंट का `for...in` लूप संसाधनों के इंडेक्स प्रिंट करता है, संसाधनों के
नाम नहीं। जब सर्वर कोई ठोस संसाधन सूचीबद्ध नहीं करता, तो यह संसाधन इंडेक्स प्रिंट नहीं करता; टेम्प्लेट अलग से सूचीबद्ध होते हैं।
टेम्प्लेट अलग से सूचीबद्ध होते हैं।

## अभ्यास: क्लाइंट लिखना

जैसा कि ऊपर बताया गया है, आइए कोड को समझाने में समय लें; और चाहें तो साथ-साथ कोड भी लिखें।
एक भाषा चुनें। नीचे दिए गए स्निपेट एक-दूसरे पर आधारित हैं; Python के लिए,
लिस्टिंग और इनवोकेशन स्निपेट को कनेक्ट किए गए `async with`
ब्लॉक के अंदर रखें, इसके समाप्त होने से पहले। लिंक किए गए समाधानों में पूरी फ़ाइलें दी गई हैं।

### -1- लाइब्रेरी इंपोर्ट करें

क्लाइंट और ट्रांसपोर्ट लाइब्रेरी इंपोर्ट करें। **stdio**, में क्लाइंट एक
स्थानीय सर्वर शुरू करता है और उसके मानक इनपुट तथा आउटपुट के ज़रिए संदेशों का आदान-प्रदान करता है।
अलग से होस्ट किए गए सर्वर के लिए देखें
[Streamable HTTP](../06-http-streaming/README.md). पुराना HTTP+SSE
ट्रांसपोर्ट अप्रचलित है; नए कार्यान्वयनों में इसका उपयोग न करें।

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

Java के लिए, आप एक ऐसा क्लाइंट बनाएँगे जो पिछले अभ्यास के MCP सर्वर से कनेक्ट होता है। उसी Java Spring Boot प्रोजेक्ट संरचना का उपयोग करते हुए, जो [MCP Server से शुरुआत करें](../../../../03-GettingStarted/01-first-server/solution/java)में इस्तेमाल की गई है, एक नई Java क्लास बनाएँ, जिसका नाम हो `SDKClient` फ़ोल्डर में `src/main/java/com/microsoft/mcp/sample/client/` और नीचे दिए गए इंपोर्ट जोड़ें:

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

आपको अपने `Cargo.toml` फ़ाइल में निम्नलिखित निर्भरताएँ जोड़नी होंगी।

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

इसके बाद, आप अपने क्लाइंट कोड में ज़रूरी लाइब्रेरी इंपोर्ट कर सकते हैं।

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

अब इंस्टैंशिएशन पर चलते हैं।

### -2- क्लाइंट और ट्रांसपोर्ट का इंस्टेंस बनाना

हमें ट्रांसपोर्ट का और अपने क्लाइंट का एक-एक इंस्टेंस बनाना होगा:

#### TypeScript

संशोधन को स्पष्ट रूप से निर्धारित करें। `connect()` यह करता है `server/discover`; यदि सर्वर यह संस्करण उपलब्ध नहीं कराता, तो चुपचाप पुराने संस्करण पर जाने के बजाय प्रक्रिया विफल हो जाती है।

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

इस उदाहरण में, `StdioServerParameters` सर्वर प्रोसेस की पहचान करता है।
`main` क्लाइंट को कनेक्ट करता है, डिस्कवरी अनुरोध भेजता है, प्रतिक्रिया को मान्य करता है,
और सर्वर द्वारा घोषित क्षमताओं को अपनाता है। एंट्री पॉइंट चलता है `main`
के साथ `asyncio.run`.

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

ऊपर दिए गए कोड में हमने:

- ज़रूरी लाइब्रेरी इंपोर्ट कीं।
- stdio ट्रांसपोर्ट बनाया और एक क्लाइंट `mcpClient`बनाया। बाद वाले का उपयोग हम MCP सर्वर की सुविधाएँ सूचीबद्ध करने और उनका इस्तेमाल करने के लिए करेंगे।

यह आर्ग्युमेंट एक कंपाइल किए गए सर्वर DLL की ओर संकेत करता है। चलाने से पहले साथ वाले
[सर्वर प्रोजेक्ट](./solution/server/README.md) को बिल्ड करें।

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

ऊपर दिए गए कोड में हमने:

- एक main मेथड बनाया, जो Streamable HTTP ट्रांसपोर्ट सेट करता है और उसे इस पते की ओर निर्देशित करता है `http://localhost:8080`; यह सर्वर के डिफ़ॉल्ट MCP एंडपॉइंट से संवाद करता है, `/mcp`.
- एक क्लाइंट क्लास बनाई, जो कंस्ट्रक्टर पैरामीटर के रूप में ट्रांसपोर्ट लेती है।
- आधिकारिक SDK के `io.modelcontextprotocol.modern` पैकेज से एक सिंक्रोनस क्लाइंट बनाएँ और डिस्कवरी करें `2026-07-28`.
- उपयोग करें `HttpClientMcpTransport` हर अनुरोध के लिए Streamable HTTP हेतु, बिना लेगेसी इनिशियलाइज़ेशन या प्रोटोकॉल सेशन के।

#### Rust

चेक-इन किया गया Rust क्लाइंट, यहाँ से सर्वर शुरू करता है `03-GettingStarted/01-first-server/solution/rust`। यह डिस्कवरी के लिए `2026-07-28` को अपने एकमात्र पसंदीदा संस्करण के रूप में उपयोग करता है।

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

### -3- सर्वर की सुविधाओं की सूची बनाना

अब हमारे पास ऐसा क्लाइंट है जो प्रोग्राम चलने पर कनेक्ट हो सकता है। हालाँकि, यह वास्तव में अपनी सुविधाओं की सूची नहीं बनाता, तो आइए अब ऐसा करें:

#### TypeScript

सर्वर द्वारा घोषित सुविधाओं की जाँच करें:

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

यहाँ हम उपलब्ध संसाधनों, `list_resources()` और टूल की सूची बनाते हैं, `list_tools` और उन्हें प्रिंट करते हैं।

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

ऊपर एक उदाहरण है कि हम सर्वर पर टूल की सूची कैसे बना सकते हैं। फिर हम हर टूल का नाम प्रिंट करते हैं।

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

ऊपर दिए गए कोड में हमने:

- कॉल किया `client.tools().list()` सर्वर के टूल प्राप्त करने के लिए।
- एक `ListToolsResult` प्राप्त किया, जिसमें सभी टूल की जानकारी शामिल है, जैसे उनके नाम, विवरण और इनपुट स्कीमा।

प्रोटोकॉल अब यह परिभाषित नहीं करता `ping`। संस्करण समर्थन या क्षमताओं की जाँच करनी हो, तो कॉल करें `server/discover`.

बहुत अच्छा, अब हमने सभी सुविधाएँ दर्ज कर ली हैं। अब सवाल है कि उनका उपयोग कब करें? खैर, यह क्लाइंट काफ़ी सरल है; सरल इस अर्थ में कि जब भी हमें सुविधाएँ चाहिए हों, हमें उन्हें स्पष्ट रूप से कॉल करना होगा। अगले अध्याय में हम एक अधिक उन्नत क्लाइंट बनाएँगे, जिसे अपने बड़े भाषा मॉडल (LLM) तक पहुँच होगी। लेकिन अभी, आइए देखें कि हम सर्वर की सुविधाओं का इस्तेमाल कैसे कर सकते हैं:

#### Rust

फ़ंक्शन में, `main` क्लाइंट को कनेक्ट करने के बाद, सर्वर की जानकारी पढ़ें और उसकी कुछ सुविधाओं की सूची बनाएँ। कोई `initialize` हैंडशेक नहीं है; हर अनुरोध में अपना प्रोटोकॉल मेटाडेटा होता है।

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -4- सुविधाओं का इस्तेमाल करें

सुविधाओं का इस्तेमाल करने के लिए हमें यह सुनिश्चित करना होगा कि सही आर्ग्युमेंट दिए गए हों और कुछ मामलों में, उस सुविधा का नाम भी सही हो जिसका हम इस्तेमाल करना चाहते हैं।

#### TypeScript

अभिवादन पढ़ें, समीक्षा प्रॉम्प्ट प्राप्त करें और जोड़ करने के लिए कॉल करें:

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

ऊपर दिए गए कोड में हमने:

- एक संसाधन को कॉल किया, जिसका नाम है `greeting` का उपयोग करके `read_resource`.
- एक टूल का इस्तेमाल किया, जिसका नाम है `add` का उपयोग करके `call_tool`.

#### .NET

1. आइए टूल को कॉल करने के लिए कुछ कोड जोड़ें:

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. नतीजा प्रिंट करने के लिए, उसे संभालने वाला कोड यह है:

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

ऊपर दिए गए कोड में हमने:

- आधुनिक SDK के `client.tool(...).arguments(...).call()` बिल्डर का उपयोग करके कैलकुलेटर टूल कॉल किए।
- हर टूल कॉल में टूल का नाम और `Map` उस टूल के लिए आवश्यक आर्ग्युमेंट का सेट दिया जाता है।
- सर्वर टूल खास पैरामीटर नामों की अपेक्षा करते हैं (जैसे गणितीय संक्रियाओं के लिए "a", "b").
- नतीजे `CallToolResult` ऑब्जेक्ट के रूप में लौटाए जाते हैं, जिनमें सर्वर की प्रतिक्रिया होती है।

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

### -5- क्लाइंट चलाएँ

क्लाइंट चलाने के लिए, टर्मिनल में यह कमांड टाइप करें:

#### TypeScript

से `solution/typescript`, चलाएँ:

```sh
npm ci
npm run build
npm run client
```

क्लाइंट साथ वाला `build/index.js` सर्वर शुरू करता है; सर्वर के लिए अलग टर्मिनल की ज़रूरत नहीं है।

#### Python

से `solution/python`, इसके
[सेटअप निर्देशों](./solution/python/README.md)का पालन करें, फिर चलाएँ:

```sh
python client.py
```

#### .NET

साथ वाले [सर्वर प्रोजेक्ट](./solution/server/README.md)को बिल्ड करें, फिर चलाएँ
क्लाइंट को `solution/dotnet`:

```sh
dotnet run
```

#### Java

पहले सुनिश्चित करें कि आपका MCP सर्वर इस पते पर चल रहा है `http://localhost:8080`। फिर क्लाइंट चलाएँ:

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

वैकल्पिक रूप से, आप समाधान फ़ोल्डर में दिए गए पूरे क्लाइंट प्रोजेक्ट को चला सकते हैं `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

से `solution/rust`,
[Rust सेटअप गाइड](./solution/rust/README.md)का पालन करें, फिर चलाएँ:

```bash
cargo fmt
cargo run
```

## असाइनमेंट

इस असाइनमेंट में, आप क्लाइंट बनाने में सीखी गई बातों का उपयोग करके अपना क्लाइंट बनाएँगे।

यहाँ एक सर्वर दिया गया है, जिसे आपको अपने क्लाइंट कोड के ज़रिए कॉल करना है। देखें कि क्या आप इसे और दिलचस्प बनाने के लिए सर्वर में और सुविधाएँ जोड़ सकते हैं।

### TypeScript

असाइनमेंट के लिए इस मौजूदा सर्वर का उपयोग करें। एक और टूल जोड़ें, फिर उसे कॉल करने के लिए पिन किए गए क्लाइंट को बढ़ाएँ:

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

जोड़ने के लिए आधिकारिक उदाहरण देखें [प्रॉम्प्ट](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) और [संसाधन](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

यह भी देखें कि [प्रॉम्प्ट और संसाधनों](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### का इस्तेमाल कैसे करें

Rust के [पिछले अनुभाग](../../../../03-GettingStarted/01-first-server)में आपने Rust से एक सरल MCP सर्वर बनाना सीखा। आप उसी को आगे बढ़ा सकते हैं या Rust-आधारित MCP सर्वर के और उदाहरणों के लिए यह लिंक देख सकते हैं: [MCP सर्वर के उदाहरण](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## समाधान

में **समाधान फ़ोल्डर** में भाषा-विशिष्ट क्लाइंट हैं। कुछ स्थानीय सर्वर शुरू करते हैं,
जबकि Java क्लाइंट अलग से चल रहे सर्वर से कनेक्ट होता है।
क्षमताएँ और सेटअप अलग-अलग हैं; अपनी भाषा के README का पालन करें।

### 📁 समाधान की संरचना

भाषा चुनने के लिए [समाधान सूची](./solution/README.md)देखें। हर समाधान
की अपनी प्रोजेक्ट फ़ाइलें और सेटअप गाइड हैं। `solution/server` डायरेक्टरी
में एक अतिरिक्त .NET सर्वर है।

### 🚀 हर समाधान में क्या शामिल है

हर भाषा-विशिष्ट समाधान में एक प्रोजेक्ट या स्क्रिप्ट और एक README शामिल है,
जिसमें सेटअप और चलाने के निर्देश हैं।

### 📖 समाधानों का उपयोग

निर्भरता इंस्टॉल करने, बिल्ड करने और चलाने के लिए चुनी गई भाषा के README का पालन करें
क्लाइंट। **TypeScript के उदाहरण का आउटपुट** में एक प्रॉम्प्ट ऑब्जेक्ट और अभिवादन शामिल है
टेम्पलेट, संसाधन पाठ और टूल परिणाम। उदाहरण के लिए:

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

पूर्ण दस्तावेज़ीकरण और चरण-दर-चरण निर्देशों के लिए देखें: **[📖 समाधान दस्तावेज़ीकरण](./solution/README.md)**

## 🎯 संपूर्ण उदाहरण

ये स्वतंत्र उदाहरण अलग-अलग क्लाइंट कार्रवाइयों को दर्शाते हैं। ये
सभी समान सुविधाएँ लागू नहीं करते और न ही समान ट्रांसपोर्ट का उपयोग करते हैं।

### उपलब्ध संपूर्ण उदाहरण

| भाषा | फ़ाइल | विवरण |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | Streamable HTTP का उपयोग करने वाला Java क्लाइंट |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | stdio ट्रांसपोर्ट और स्वचालित सर्वर स्टार्टअप का उपयोग करने वाला संपूर्ण C# क्लाइंट |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | टूल, संसाधन और प्रॉम्प्ट दर्शाने वाला TypeScript क्लाइंट |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | हर उपलब्ध टूल की सूची बनाने के लिए पेजिनेशन कर्सर का अनुसरण करने वाला Async Python क्लाइंट |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | Async ऑपरेशनों के लिए Tokio का उपयोग करने वाला वर्तमान Rust क्लाइंट |

**इसकी जगह क्या आया:** डुप्लिकेट Rust सूची हटा दी गई, क्योंकि इसमें
पुराना लाइफ़साइकल और एक ऐसा सिबलिंग सर्वर पाथ था जो मौजूद नहीं था। चलने योग्य
[Rust समाधान](./solution/rust/README.md)का उपयोग करें, जो आधुनिक डिस्कवरी चुनता है।
देखें [2026-07-28 चेंजलॉग](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
हटाए गए हैंडशेक के लिए।

### संपूर्ण उदाहरणों के साथ शुरुआत करना

1. **अपनी पसंदीदा भाषा चुनें** ऊपर दी गई तालिका से
2. **संपूर्ण उदाहरण फ़ाइल देखें** पूरा कार्यान्वयन समझने के लिए
3. **उदाहरण चलाएँ** का उपयोग करके [`complete_examples.md`](./complete_examples.md)
   या Rust समाधान मार्गदर्शिका का
4. **संशोधन करें और विस्तार करें** अपने विशिष्ट उपयोग के लिए उदाहरण का

इन उदाहरणों को चलाने और अनुकूलित करने के विस्तृत दस्तावेज़ीकरण के लिए देखें: **[📖 संपूर्ण उदाहरणों का दस्तावेज़ीकरण](./complete_examples.md)**

### 💡 समाधान बनाम संपूर्ण उदाहरण

| **समाधान फ़ोल्डर** | **संपूर्ण उदाहरण** |
|--------------------|--------------------- |
| बिल्ड फ़ाइलों सहित पूरी परियोजना संरचना | एकल-फ़ाइल कार्यान्वयन |
| डिपेंडेंसी सहित चलाने के लिए तैयार | केंद्रित कोड उदाहरण |
| भाषा-विशिष्ट परियोजना | शैक्षिक संदर्भ |
| भाषा-विशिष्ट टूलिंग | विभिन्न भाषाओं की तुलना |

दोनों तरीके उपयोगी हैं - उपयोग करें **समाधान फ़ोल्डर** पूर्ण परियोजनाओं के लिए और **संपूर्ण उदाहरणों** का उपयोग सीखने और संदर्भ के लिए करें।

## मुख्य निष्कर्ष

इस अध्याय में क्लाइंट के बारे में मुख्य निष्कर्ष ये हैं:

- सर्वर की सुविधाओं को खोजने और उनका आह्वान करने, दोनों के लिए उपयोग किए जा सकते हैं।
- क्लाइंट स्वयं शुरू होते समय सर्वर भी शुरू कर सकते हैं (जैसा कि इस अध्याय में है,) लेकिन क्लाइंट पहले से चल रहे सर्वर से भी जुड़ सकते हैं।
- यह सर्वर की क्षमताओं को परखने का एक बढ़िया तरीका है; पिछले अध्याय में बताए गए Inspector जैसे विकल्प भी उपलब्ध हैं।

## अपनी समझ जाँचें

किसी टूल को कॉल करने से पहले टूल की सूची क्यों देखें? सूची क्लाइंट को बताती है कि कौन-से टूल
उपलब्ध हैं और हर टूल में किस इनपुट की अपेक्षा की जाती है।

## अतिरिक्त संसाधन

- [MCP में क्लाइंट बनाना](https://modelcontextprotocol.io/quickstart/client)

## नमूने

- [Java कैलकुलेटर](../samples/java/calculator/README.md)
- [.NET कैलकुलेटर](../../../../03-GettingStarted/samples/csharp)
- [JavaScript कैलकुलेटर](../samples/javascript/README.md)
- [TypeScript कैलकुलेटर](../samples/typescript/README.md)
- [Python कैलकुलेटर](../../../../03-GettingStarted/samples/python)
- [Rust कैलकुलेटर](../../../../03-GettingStarted/samples/rust)

## आगे क्या है

- अगला: [LLM के साथ क्लाइंट बनाना](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->