# ஒரு கிளையண்டை உருவாக்குதல்

இந்தப் பாடம் இலக்காகக் கொள்வது [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**நிலை:** தொடக்கநிலை. **திட்டமிடப்பட்ட நேரம்:** அமைப்பைத் தவிர்த்து 45–90 நிமிடங்கள்.
**முன்தேவைகள்:** [உங்கள் முதல் சர்வர்](../01-first-server/README.md).

**பயணப் பாதை:** [முந்தையது: முதல் சர்வர்](../01-first-server/README.md) |
[அடுத்தது: LLM உடனான கிளையண்ட்](../03-llm-client/README.md).

கிளையண்டுகள் என்பது MCP Server உடன் நேரடியாகத் தொடர்புகொண்டு வளங்கள், கருவிகள் மற்றும் அறிவுறுத்தல்களைக் கோரும் தனிப்பயன் பயன்பாடுகள் அல்லது ஸ்கிரிப்டுகள் ஆகும். சர்வருடன் தொடர்புகொள்வதற்கான வரைகலை இடைமுகத்தை வழங்கும் இன்ஸ்பெக்டர் கருவியைப் பயன்படுத்துவதிலிருந்து மாறாக, உங்கள் சொந்த கிளையண்டை எழுதுவது நிரல்முறை மற்றும் தானியங்கித் தொடர்புகளைச் சாத்தியமாக்குகிறது. இதன் மூலம் டெவலப்பர்கள் MCP திறன்களைத் தங்கள் பணிச்சூழல்களில் ஒருங்கிணைக்கவும், பணிகளைத் தானியக்கமாக்கவும், குறிப்பிட்ட தேவைகளுக்கு ஏற்ற தனிப்பயன் தீர்வுகளை உருவாக்கவும் முடியும்.

## மேலோட்டம்

இந்தப் பாடம் Model Context Protocol சூழலமைப்பில் உள்ள கிளையண்டுகள் என்ற கருத்தை அறிமுகப்படுத்துகிறது (MCP) உங்கள் சொந்த கிளையண்டை எவ்வாறு எழுதுவது, அதை MCP Server உடன் எவ்வாறு இணைப்பது என்பதைக் கற்றுக்கொள்வீர்கள்.

## கற்றல் நோக்கங்கள்

இந்தப் பாடத்தின் முடிவில், உங்களால் முடிவது:

- ஒரு கிளையண்டால் என்ன செய்ய முடியும் என்பதைப் புரிந்துகொள்வது.
- உங்கள் சொந்த கிளையண்டை எழுதுவது.
- கிளையண்டை MCP சர்வருடன் இணைத்து, அது எதிர்பார்த்தபடி செயல்படுகிறதா என்பதைச் சோதிப்பது.

## ஒரு கிளையண்டை எழுதுவதற்கு என்னென்ன தேவை?

ஒரு கிளையண்டை எழுத, பின்வருவனவற்றைச் செய்ய வேண்டும்:

- **சரியான நூலகங்களை இறக்குமதி செய்யவும்**. முன்பு பயன்படுத்திய அதே நூலகத்தையே பயன்படுத்துவீர்கள்; ஆனால் வேறு கட்டமைப்புகளைப் பயன்படுத்துவீர்கள்.
- **ஒரு கிளையண்டை உருவாக்கவும்**. இதில் ஒரு கிளையண்ட் நிகழ்வை உருவாக்கி, தேர்ந்தெடுத்த போக்குவரத்து முறையுடன் இணைப்பது அடங்கும்.
- **பட்டியலிட வேண்டிய வளங்களைத் தீர்மானிக்கவும்**. உங்கள் MCP சர்வரில் வளங்கள், கருவிகள் மற்றும் அறிவுறுத்தல்கள் உள்ளன; இவற்றில் எவற்றைப் பட்டியலிட வேண்டும் என்பதை நீங்கள் தீர்மானிக்க வேண்டும்.
- **கிளையண்டை ஹோஸ்ட் பயன்பாட்டுடன் ஒருங்கிணைக்கவும்**. சர்வரின் திறன்களை அறிந்தவுடன், பயனர் ஒரு அறிவுறுத்தல் அல்லது வேறு கட்டளையை உள்ளிடும்போது அதற்குரிய சர்வர் அம்சம் செயல்படுத்தப்படும் வகையில் இதை உங்கள் ஹோஸ்ட் பயன்பாட்டுடன் ஒருங்கிணைக்க வேண்டும்.

நாம் செய்யவிருப்பதைப் பற்றிய உயர்மட்டப் புரிதல் இப்போது கிடைத்துள்ளதால், அடுத்து ஓர் எடுத்துக்காட்டைப் பார்ப்போம்.

### முதலில் வரும் கோரிக்கை எது?

இல் `2026-07-28` எந்த `initialize` ஹேண்ட்ஷேக்கும் இல்லை, கட்டாயமான முதல் அழைப்பும் இல்லை.
ஒவ்வொரு கோரிக்கையும் அதன் நெறிமுறைப் பதிப்பையும் கிளையண்ட் திறன்களையும் கொண்டுசெல்கிறது `_meta`,
எனவே இவை இரண்டும் செல்லுபடியாகும் முதல் கோரிக்கைகள்:

| முதல் கோரிக்கை | ஒரு கிளையண்ட் இதைத் தேர்ந்தெடுக்கும்போது | சர்வர் திருப்பி அனுப்புவது |
| --- | --- | --- |
| `server/discover` | வேறு எதையும் செய்வதற்கு முன் ஆதரிக்கப்படும் பதிப்புகளையும் சர்வர் திறன்களையும் அறிய விரும்புகிறது. | `supportedVersions`, திறன்கள் மற்றும் சர்வர் தகவல். |
| `tools/list` (அல்லது வேறு ஏதேனும் வழக்கமான கோரிக்கை) | அது விரும்பும் பதிப்பை ஏற்கெனவே அறிந்துள்ளது. | வழக்கமான முடிவு, அல்லது `-32022` பதிப்பு தவறாக இருந்தால் ஆதரிக்கப்படும் பதிப்புகளுடன் கூடிய முடிவு. |

சர்வர்கள் கண்டிப்பாகச் செயல்படுத்த வேண்டும் `server/discover`; கிளையண்டுகள் இதை அழைக்கலாம். கீழேயுள்ள பல
எடுத்துக்காட்டுகள் முதலில் கண்டறிகின்றன; அது அந்தக் கிளையண்டுகள் எடுத்த தேர்வே தவிர,
நெறிமுறை விதி அல்ல. அந்த `first-request-without-discovery` படி
[3.17 கம்பி உரையாடல் பதிவில்](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) என்பது
உண்மையான சர்வருடன் மற்ற வரிசையும் செயல்படுகிறது என்பதை நிரூபிக்கிறது.

உள்ளூர் குறியீடு மற்றும் செயல்முறை அனுமதிகளுடன் விருப்பப் பயிற்சி செய்ய, இதை முயற்சிக்கவும்:
[Python stdio குறியீட்டுத் தேடல் பயிற்சி](./solution/python/code-lookup/README.md).
இது தற்காலிகக் களஞ்சியத்தைப் பயன்படுத்துகிறது; மாதிரி அல்லது கிளவுட் கணக்கு தேவையில்லை.

### ஒரு கிளையண்ட் எடுத்துக்காட்டு

இந்த எடுத்துக்காட்டு கிளையண்டைப் பார்ப்போம்:

### TypeScript

இந்த முழுமையான கிளையண்ட் இயங்குவது `solution/typescript` க்குப் பிறகு `npm ci` மற்றும் `npm run build`:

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

சரிபார்க்கப்பட்ட கிளையண்டின் `for...in` சுழற்சி, வளங்களின் பெயர்களை அல்ல; வள அட்டவணைக் குறியீடுகளை அச்சிடுகிறது.
சர்வர் குறிப்பிட்ட வளங்கள் எதையும் பட்டியலிடாவிட்டால், அது வள அட்டவணைக் குறியீடுகள் எதையும் அச்சிடாது; வார்ப்புருக்கள் தனியாகப் பட்டியலிடப்படும்.
வளங்கள்; வார்ப்புருக்கள் தனியாகப் பட்டியலிடப்படும்.

## பயிற்சி: ஒரு கிளையண்டை எழுதுதல்

மேலே கூறியபடி, குறியீட்டுடன் சேர்ந்து எழுத விரும்பினால் எழுதிக்கொண்டே, இதை நிதானமாக விளக்குவோம்.
ஒரு மொழியைத் தேர்ந்தெடுக்கவும். பின்வரும் துணுக்குகள் ஒன்றையொன்று அடிப்படையாகக் கொண்டவை; Python-க்கு,
பட்டியலிடும் மற்றும் அழைக்கும் துணுக்குகளை இணைக்கப்பட்ட `async with`
பகுதிக்குள், அது வெளியேறும் முன் வைக்கவும். இணைக்கப்பட்ட தீர்வுகளில் முழுமையான கோப்புகள் உள்ளன.

### -1- நூலகங்களை இறக்குமதி செய்யவும்

கிளையண்ட் மற்றும் போக்குவரத்து நூலகங்களை இறக்குமதி செய்யவும். **stdio**, இல், கிளையண்ட் ஒன்றைத் தொடங்குகிறது
உள்ளூர் சர்வரை, அதன் நிலையான உள்ளீடு மற்றும் வெளியீடு வழியாகச் செய்திகளைப் பரிமாறுகிறது.
தனியாக ஹோஸ்ட் செய்யப்பட்ட சர்வருக்கு, இதைப் பார்க்கவும்:
[Streamable HTTP](../06-http-streaming/README.md). பழைய HTTP+SSE
போக்குவரத்து வழக்கம் காலாவதியானது; புதிய செயலாக்கங்களுக்கு அதைப் பயன்படுத்த வேண்டாம்.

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

Java-வில், முந்தைய பயிற்சியில் உள்ள MCP சர்வருடன் இணையும் கிளையண்டை உருவாக்குவீர்கள். அதே Java Spring Boot திட்டக் கட்டமைப்பைப் பயன்படுத்தி, [MCP சர்வருடன் தொடங்குதல்](../../../../03-GettingStarted/01-first-server/solution/java)இலிருந்து, `SDKClient` என்ற புதிய Java வகுப்பை உருவாக்கி, `src/main/java/com/microsoft/mcp/sample/client/` கோப்புறையில் பின்வரும் இறக்குமதிகளைச் சேர்க்கவும்:

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

உங்கள் `Cargo.toml` கோப்பில் பின்வரும் சார்புகளைச் சேர்க்க வேண்டும்.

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

அங்கிருந்து, உங்கள் கிளையண்ட் குறியீட்டில் தேவையான நூலகங்களை இறக்குமதி செய்யலாம்.

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

இப்போது நிகழ்வை உருவாக்குவதைப் பார்ப்போம்.

### -2- கிளையண்டையும் போக்குவரத்தையும் உருவாக்குதல்

போக்குவரத்துக்கும் எங்கள் கிளையண்டுக்கும் ஒரு நிகழ்வை உருவாக்க வேண்டும்:

#### TypeScript

திருத்த எண்ணைத் தெளிவாகக் குறிப்பிடவும். `connect()` செயல்படுத்துவது `server/discover`; இந்தப் பதிப்பை வழங்காத சர்வர், அமைதியாகப் பழைய பதிப்புக்குத் திரும்புவதற்குப் பதிலாகத் தோல்வியடையும்.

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

இந்த எடுத்துக்காட்டில், `StdioServerParameters` சர்வர் செயல்முறையை அடையாளம் காண்கிறது.
`main` கிளையண்டை இணைத்து, கண்டறிதல் கோரிக்கையை அனுப்பி, பதிலைச் சரிபார்த்து,
சர்வர் விளம்பரப்படுத்திய திறன்களை ஏற்றுக்கொள்கிறது. நுழைவுப் புள்ளி இயங்குவது `main`
உடன் `asyncio.run`.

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

முந்தைய குறியீட்டில் நாம் செய்தவை:

- தேவையான நூலகங்களை இறக்குமதி செய்தோம்.
- stdio போக்குவரத்தை உருவாக்கி, கிளையண்டையும் உருவாக்கினோம் `mcpClient`. MCP Server-இல் அம்சங்களைப் பட்டியலிடவும் அழைக்கவும் கிளையண்டைப் பயன்படுத்துவோம்.

இந்தக் கூற்று தொகுக்கப்பட்ட சர்வர் DLL-ஐச் சுட்டுகிறது. இதை இயக்குவதற்கு முன் அண்டையிலுள்ள
[சர்வர் திட்டத்தை](./solution/server/README.md) உருவாக்கவும்.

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

முந்தைய குறியீட்டில் நாம் செய்தவை:

- Streamable HTTP போக்குவரத்தை அமைக்கும் முதன்மை முறையை உருவாக்கினோம்; அது சுட்டுவது `http://localhost:8080`; இது சர்வரின் இயல்புநிலை MCP முனைப்புள்ளியுடன் தொடர்புகொள்கிறது, `/mcp`.
- போக்குவரத்தை கட்டமைப்புச் செயல்பாட்டு அளவுருவாகப் பெறும் கிளையண்ட் வகுப்பை உருவாக்கினோம்.
- அதிகாரப்பூர்வ SDK-இன் `io.modelcontextprotocol.modern` தொகுப்பிலிருந்து ஒத்திசைவான கிளையண்டை உருவாக்கி, கண்டறியவும் `2026-07-28`.
- பயன்படுத்தவும் `HttpClientMcpTransport` மரபுவழி துவக்கமோ நெறிமுறை அமர்வுகளோ இன்றி, ஒவ்வொரு கோரிக்கைக்கும் Streamable HTTP-ஐ.

#### Rust

சரிபார்க்கப்பட்ட Rust கிளையண்ட் சர்வரைத் தொடங்குவது `03-GettingStarted/01-first-server/solution/rust`இலிருந்து. இது கண்டறிதலுக்குப் பயன்படுத்துவது `2026-07-28` ஐ மட்டுமே விருப்பமான பதிப்பாகக் குறிப்பிடுகிறது.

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

### -3- சர்வர் அம்சங்களைப் பட்டியலிடுதல்

இப்போது, நிரலை இயக்கும்போது சர்வருடன் இணைக்கக்கூடிய கிளையண்ட் நம்மிடம் உள்ளது. ஆனால் அது உண்மையில் அம்சங்களைப் பட்டியலிடவில்லை; எனவே அடுத்து அதைப் பார்ப்போம்:

#### TypeScript

சர்வர் அறிவித்துள்ள அம்சங்களை ஆய்வு செய்யவும்:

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

இங்கே கிடைக்கக்கூடிய வளங்களையும், `list_resources()` கருவிகளையும் பட்டியலிட்டு, `list_tools` அவற்றை அச்சிடுகிறோம்.

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

சர்வரில் உள்ள கருவிகளைப் பட்டியலிடுவது எப்படி என்பதற்கான எடுத்துக்காட்டு மேலே உள்ளது. ஒவ்வொரு கருவிக்கும் அதன் பெயரை அச்சிடுகிறோம்.

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

முந்தைய குறியீட்டில் நாம் செய்தவை:

- அழைத்தோம் `client.tools().list()` சர்வரின் கருவிகளைப் பெற.
- பெற்றோம் `ListToolsResult` அனைத்துக் கருவிகள் பற்றிய தகவல்களையும், அவற்றின் பெயர்கள், விளக்கங்கள் மற்றும் உள்ளீட்டுத் திட்டங்கள் உட்படக் கொண்டுள்ளது.

நெறிமுறை இனி வரையறுப்பதில்லை `ping`. பதிப்பு ஆதரவு அல்லது திறன்களைச் சரிபார்க்க வேண்டியபோது, அழைக்கவும் `server/discover`.

அருமை, இப்போது எல்லா அம்சங்களையும் பெற்றுள்ளோம். அவற்றை எப்போது பயன்படுத்துவது என்பதே இப்போது கேள்வி. இந்தக் கிளையண்ட் மிகவும் எளிமையானது; அதாவது, அம்சங்கள் தேவைப்படும் நேரத்தில் அவற்றை வெளிப்படையாக அழைக்க வேண்டும். அடுத்த அத்தியாயத்தில், தனக்கென ஒரு பெரிய மொழி மாதிரியான LLM-ஐ அணுகக்கூடிய மேம்பட்ட கிளையண்டை உருவாக்குவோம். இப்போதைக்கு, சர்வரில் உள்ள அம்சங்களை எவ்வாறு அழைப்பது என்று பார்ப்போம்:

#### Rust

இல் `main` செயல்பாட்டில், கிளையண்டை இணைத்த பிறகு, சர்வர் தகவலைப் படித்து அதன் சில அம்சங்களைப் பட்டியலிடவும். `initialize` ஹேண்ட்ஷேக் இல்லை; ஒவ்வொரு கோரிக்கையும் தனக்கான நெறிமுறைத் தகவலைக் கொண்டுசெல்கிறது.

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -4- அம்சங்களை அழைத்தல்

அம்சங்களை அழைக்க, சரியான அளவுருக்களையும் சில நேரங்களில் அழைக்க விரும்பும் அம்சத்தின் பெயரையும் குறிப்பிடுவதை உறுதிசெய்ய வேண்டும்.

#### TypeScript

வாழ்த்துச் செய்தியைப் படித்து, மதிப்பாய்வு அறிவுறுத்தலைப் பெற்று, கூட்டலை அழைக்கவும்:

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

முந்தைய குறியீட்டில் நாம் செய்தவை:

- என்ற வளத்தை அழைத்தோம் `greeting` ஐப் பயன்படுத்தி `read_resource`.
- என்ற கருவியை அழைத்தோம் `add` ஐப் பயன்படுத்தி `call_tool`.

#### .NET

1. ஒரு கருவியை அழைக்க சில குறியீட்டைச் சேர்ப்போம்:

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. முடிவை அச்சிட, அதைக் கையாளும் குறியீடு இதோ:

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

முந்தைய குறியீட்டில் நாம் செய்தவை:

- நவீன SDK-இன் `client.tool(...).arguments(...).call()` உருவாக்கியைப் பயன்படுத்தி கால்குலேட்டர் கருவிகளை அழைத்தோம்.
- ஒவ்வொரு கருவி அழைப்பிலும் கருவியின் பெயரும், அந்தக் கருவிக்குத் தேவையான `Map` அளவுருக்களும் குறிப்பிடப்படுகின்றன.
- சர்வர் கருவிகள் குறிப்பிட்ட அளவுருப் பெயர்களை எதிர்பார்க்கின்றன (கணிதச் செயல்பாடுகளுக்கு "a", "b" போன்றவை).
- முடிவுகள் `CallToolResult` சர்வரிலிருந்து கிடைத்த பதிலைக் கொண்ட பொருள்களாகத் திருப்பி அனுப்பப்படும்.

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

### -5- கிளையண்டை இயக்குதல்

கிளையண்டை இயக்க, முனையத்தில் பின்வரும் கட்டளையை உள்ளிடவும்:

#### TypeScript

இலிருந்து `solution/typescript`, இயக்கவும்:

```sh
npm ci
npm run build
npm run client
```

கிளையண்ட் அண்டையிலுள்ள `build/index.js` சர்வரைத் தொடங்கும்; தனியாக சர்வர் முனையம் தேவையில்லை.

#### Python

இலிருந்து `solution/python`அதன்
[அமைப்பு வழிமுறைகளைப் பின்பற்றவும்](./solution/python/README.md), பின்னர் இயக்கவும்:

```sh
python client.py
```

#### .NET

அண்டையிலுள்ள [சர்வர் திட்டத்தை](./solution/server/README.md)உருவாக்கி, பின்னர் இயக்கவும்
இலிருந்து கிளையண்டை `solution/dotnet`:

```sh
dotnet run
```

#### Java

முதலில், உங்கள் MCP சர்வர் இயங்கிக்கொண்டிருப்பதை உறுதிசெய்யவும் `http://localhost:8080`. பின்னர் கிளையண்டை இயக்கவும்:

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

மாற்றாக, தீர்வுக் கோப்புறையில் வழங்கப்பட்டுள்ள முழுமையான கிளையண்ட் திட்டத்தையும் இயக்கலாம் `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

இலிருந்து `solution/rust`ஐப் பின்பற்றி
[Rust அமைப்பு வழிகாட்டி](./solution/rust/README.md), பின்னர் இயக்கவும்:

```bash
cargo fmt
cargo run
```

## பணி

இந்தப் பணியில், ஒரு கிளையண்டை உருவாக்குவதில் நீங்கள் கற்றவற்றைப் பயன்படுத்தி, உங்களுக்கான கிளையண்டை உருவாக்குவீர்கள்.

உங்கள் கிளையண்ட் குறியீட்டின் மூலம் அழைக்கக்கூடிய சர்வர் ஒன்று இதோ. அதை மேலும் சுவாரசியமாக்க, சர்வரில் கூடுதல் அம்சங்களைச் சேர்க்க முடியுமா என்று பாருங்கள்.

### TypeScript

இந்த தற்போதைய சர்வரைப் பணிக்குப் பயன்படுத்தவும். மற்றொரு கருவியைச் சேர்த்து, பின்னர் குறிப்பிட்ட பதிப்பைப் பயன்படுத்தும் கிளையண்டை அதை அழைக்கும்படி விரிவாக்கவும்:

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

சேர்ப்பது குறித்த அதிகாரப்பூர்வ எடுத்துக்காட்டுகளைப் பார்க்கவும் [அறிவுறுத்தல்கள்](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) மற்றும் [வளங்கள்](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

மேலும், எவ்வாறு அழைப்பது என்பது குறித்த இந்த இணைப்பையும் பார்க்கவும் [அறிவுறுத்தல்கள் மற்றும் வளங்கள்](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

இல் [முந்தைய பகுதியில்](../../../../03-GettingStarted/01-first-server), Rust மூலம் எளிய MCP சர்வரை உருவாக்கக் கற்றீர்கள். அதை மேலும் மேம்படுத்தலாம் அல்லது Rust அடிப்படையிலான கூடுதல் MCP சர்வர் எடுத்துக்காட்டுகளுக்கு இந்த இணைப்பைப் பார்க்கலாம்: [MCP சர்வர் எடுத்துக்காட்டுகள்](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## தீர்வு

இந்த **தீர்வுக் கோப்புறையில்** மொழிக்கேற்ற கிளையண்டுகள் உள்ளன. சில உள்ளூர் சர்வரைத் தொடங்குகின்றன
; Java கிளையண்டோ தனியாக இயங்கும் சர்வருடன் இணைகிறது.
திறன்களும் அமைப்பும் மாறுபடும்; உங்கள் மொழிக்குரிய README-ஐப் பின்பற்றவும்.

### 📁 தீர்வு அமைப்பு

இதில் ஒரு மொழியைத் தேர்ந்தெடுக்கவும்: [தீர்வு அட்டவணை](./solution/README.md). ஒவ்வொரு தீர்விலும்
அதற்கெனத் திட்டக் கோப்புகளும் அமைப்பு வழிகாட்டியும் உள்ளன. `solution/server` அடைவு
கூடுதல் .NET சர்வரைக் கொண்டுள்ளது.

### 🚀 ஒவ்வொரு தீர்விலும் உள்ளவை

ஒவ்வொரு மொழிக்கேற்ற தீர்விலும் திட்டம் அல்லது ஸ்கிரிப்டும் README-யும் உள்ளன
அதில் அமைப்பு மற்றும் இயக்க வழிமுறைகள் உள்ளன.

### 📖 தீர்வுகளைப் பயன்படுத்துதல்

சார்புகளை நிறுவவும், உருவாக்கவும், இயக்கவும் தேர்ந்தெடுத்த மொழிக்கான README-ஐப் பின்பற்றவும்
கிளையண்டை. **TypeScript எடுத்துக்காட்டு வெளியீட்டில்** அறிவுறுத்தல் பொருளும் வாழ்த்துச் செய்தியும் அடங்கும்
ஒரு template, resource உரை மற்றும் கருவி முடிவு. எடுத்துக்காட்டாக:

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

முழுமையான ஆவணங்களுக்கும் படிப்படியான வழிமுறைகளுக்கும், இதைப் பார்க்கவும்: **[📖 தீர்வு ஆவணங்கள்](./solution/README.md)**

## 🎯 முழுமையான எடுத்துக்காட்டுகள்

இந்தத் தனித்த எடுத்துக்காட்டுகள் வெவ்வேறு கிளையண்ட் செயல்பாடுகளை விளக்குகின்றன. அவை
அனைத்தும் ஒரே அம்சங்களைச் செயல்படுத்துவதில்லை அல்லது ஒரே போக்குவரத்து முறையைப் பயன்படுத்துவதில்லை.

### கிடைக்கும் முழுமையான எடுத்துக்காட்டுகள்

| மொழி | கோப்பு | விளக்கம் |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | Streamable HTTP-ஐப் பயன்படுத்தும் Java கிளையண்ட் |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | முழுமையான C# stdio போக்குவரத்தைப் பயன்படுத்தி, சேவையகத்தைத் தானாகத் தொடங்கும் கிளையண்ட் |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | கருவிகள், ஒரு resource மற்றும் ஒரு prompt-ஐ விளக்கும் TypeScript கிளையண்ட் |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | கிடைக்கும் ஒவ்வொரு கருவியையும் பட்டியலிட, பக்கமாக்கல் கர்சர்களைப் பின்தொடரும் Async Python கிளையண்ட் |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | ஒத்திசைவற்ற செயல்பாடுகளுக்கு Tokio-ஐப் பயன்படுத்தும் தற்போதைய Rust கிளையண்ட் |

**இதற்குப் பதிலாக வந்தது:** நகல் Rust பட்டியல் நீக்கப்பட்டது; ஏனெனில் அது பயன்படுத்தியது
மரபுவழி lifecycle-ஐயும் இல்லாத இணை சேவையகப் பாதையையும். இயக்கக்கூடிய
[Rust தீர்வு](./solution/rust/README.md)தற்கால discovery-ஐத் தேர்ந்தெடுக்கிறது.
நீக்கப்பட்ட handshake பற்றிய [2026-07-28 மாற்றப் பதிவைப்](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
பார்க்கவும்.

### முழுமையான எடுத்துக்காட்டுகளுடன் தொடங்குதல்

1. **உங்களுக்கு விருப்பமான மொழியைத்** மேலுள்ள அட்டவணையிலிருந்து தேர்ந்தெடுக்கவும்
2. **முழுமையான எடுத்துக்காட்டுக் கோப்பைப்** பார்த்து முழுச் செயலாக்கத்தையும் புரிந்துகொள்ளவும்
3. **எடுத்துக்காட்டை** பின்வருவதைப் பயன்படுத்தி இயக்கவும் [`complete_examples.md`](./complete_examples.md)
   அல்லது Rust தீர்வு வழிகாட்டியைப் பயன்படுத்தவும்
4. **உங்கள் குறிப்பிட்ட பயன்பாட்டிற்கேற்ப** எடுத்துக்காட்டை மாற்றியமைத்து விரிவாக்கவும்

இந்த எடுத்துக்காட்டுகளை இயக்குவது மற்றும் தனிப்பயனாக்குவது குறித்த விரிவான ஆவணங்களுக்கு, இதைப் பார்க்கவும்: **[📖 முழுமையான எடுத்துக்காட்டு ஆவணங்கள்](./complete_examples.md)**

### 💡 தீர்வு மற்றும் முழுமையான எடுத்துக்காட்டுகள்

| **தீர்வு கோப்புறை** | **முழுமையான எடுத்துக்காட்டுகள்** |
|--------------------|--------------------- |
| உருவாக்கக் கோப்புகளுடன் கூடிய முழுமையான திட்டக் கட்டமைப்பு | ஒற்றைக் கோப்புச் செயலாக்கங்கள் |
| சார்புகளுடன் உடனடியாக இயக்கத் தயார் | குறிப்பிட்ட அம்சங்களில் கவனம் செலுத்தும் குறியீட்டு எடுத்துக்காட்டுகள் |
| மொழிக்கேற்ப திட்டம் | கற்றலுக்கான குறிப்பேடு |
| மொழிக்கேற்ப கருவிகள் | மொழிகளுக்கிடையேயான ஒப்பீடு |

இரு அணுகுமுறைகளும் பயனுள்ளவை — **முழுமையான திட்டங்களுக்கு** தீர்வு கோப்புறையையும், கற்றலுக்கும் குறிப்புக்காகவும் **முழுமையான எடுத்துக்காட்டுகளையும்** பயன்படுத்தவும்.

## முக்கிய குறிப்புகள்

இந்த அத்தியாயத்தில் கிளையண்டுகள் குறித்த முக்கியக் குறிப்புகள் பின்வருமாறு:

- சேவையகத்தில் உள்ள அம்சங்களைக் கண்டறியவும் அவற்றை அழைக்கவும் பயன்படுத்தலாம்.
- தானாகத் தொடங்கும்போதே சேவையகத்தையும் தொடங்கலாம் (இந்த அத்தியாயத்தில் உள்ளதைப் போல) ஆனால் இயங்கிக்கொண்டிருக்கும் சேவையகங்களுடனும் கிளையண்டுகள் இணைக்கலாம்.
- முந்தைய அத்தியாயத்தில் விவரிக்கப்பட்ட Inspector போன்ற மாற்று வழிகளுடன் சேவையகத் திறன்களைச் சோதித்துப் பார்க்க இது சிறந்த வழியாகும்.

## உங்கள் புரிதலைச் சரிபார்க்கவும்

ஒரு கருவியை அழைப்பதற்கு முன் ஏன் கருவிகளைப் பட்டியலிட வேண்டும்? அந்தப் பட்டியல், எந்தக் கருவிகள்
கிடைக்கின்றன, ஒவ்வொரு கருவிக்கும் என்ன உள்ளீடு தேவை என்பதைக் கிளையண்டுக்குத் தெரிவிக்கிறது.

## கூடுதல் வளங்கள்

- [MCP-இல் கிளையண்டுகளை உருவாக்குதல்](https://modelcontextprotocol.io/quickstart/client)

## மாதிரிகள்

- [Java Calculator](../samples/java/calculator/README.md)
- [.NET Calculator](../../../../03-GettingStarted/samples/csharp)
- [JavaScript Calculator](../samples/javascript/README.md)
- [TypeScript Calculator](../samples/typescript/README.md)
- [Python Calculator](../../../../03-GettingStarted/samples/python)
- [Rust Calculator](../../../../03-GettingStarted/samples/rust)

## அடுத்து என்ன

- அடுத்து: [LLM-உடன் கிளையண்டை உருவாக்குதல்](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->