# ការបង្កើតកម្មវិធីអតិថិជន

មេរៀននេះផ្អែកលើ [លក្ខណៈបច្ចេកទេស MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**កម្រិត:** អ្នកចាប់ផ្តើម។ **ការប៉ាន់ស្មានពេលវេលា:** ៤៥–៩០ នាទី ដោយមិនរាប់បញ្ចូលការរៀបចំបរិស្ថាន។
**តម្រូវការជាមុន:** [សឺវើរដំបូងរបស់អ្នក](../01-first-server/README.md).

**លំដាប់មេរៀន:** [មុន៖ សឺវើរដំបូង](../01-first-server/README.md) |
[បន្ទាប់៖ កម្មវិធីអតិថិជនដែលមាន LLM](../03-llm-client/README.md).

កម្មវិធីអតិថិជនគឺជាកម្មវិធីផ្ទាល់ខ្លួន ឬស្គ្រីបដែលទាក់ទងដោយផ្ទាល់ជាមួយសឺវើរ MCP ដើម្បីស្នើសុំធនធាន ឧបករណ៍ និងប្រអប់បញ្ចូល។ ខុសពីការប្រើឧបករណ៍ inspector ដែលផ្តល់ចំណុចប្រទាក់ក្រាហ្វិកសម្រាប់ធ្វើអន្តរកម្មជាមួយសឺវើរ ការសរសេរកម្មវិធីអតិថិជនដោយខ្លួនឯងអនុញ្ញាតឱ្យធ្វើអន្តរកម្មតាមកម្មវិធី និងស្វ័យប្រវត្តិកម្ម។ វាអនុញ្ញាតឱ្យអ្នកអភិវឌ្ឍន៍បញ្ចូលសមត្ថភាព MCP ទៅក្នុងលំហូរការងាររបស់ខ្លួន ស្វ័យប្រវត្តិកម្មកិច្ចការ និងបង្កើតដំណោះស្រាយផ្ទាល់ខ្លួនដែលឆ្លើយតបនឹងតម្រូវការជាក់លាក់។

## ទិដ្ឋភាពទូទៅ

មេរៀននេះណែនាំអំពីគំនិតនៃកម្មវិធីអតិថិជនក្នុងប្រព័ន្ធអេកូឡូស៊ីនៃពិធីការបរិបទម៉ូដែល (MCP) ។ អ្នកនឹងរៀនពីរបៀបសរសេរកម្មវិធីអតិថិជនដោយខ្លួនឯង និងភ្ជាប់វាទៅសឺវើរ MCP។

## គោលបំណងនៃការសិក្សា

នៅចុងបញ្ចប់នៃមេរៀននេះ អ្នកនឹងអាច៖

- យល់ពីអ្វីដែលកម្មវិធីអតិថិជនអាចធ្វើបាន។
- សរសេរកម្មវិធីអតិថិជនដោយខ្លួនឯង។
- ភ្ជាប់ និងសាកល្បងកម្មវិធីអតិថិជនជាមួយសឺវើរ MCP ដើម្បីធានាថាសឺវើរដំណើរការដូចការរំពឹងទុក។

## តើការសរសេរកម្មវិធីអតិថិជនត្រូវមានអ្វីខ្លះ?

ដើម្បីសរសេរកម្មវិធីអតិថិជន អ្នកត្រូវធ្វើដូចខាងក្រោម៖

- **នាំចូលបណ្ណាល័យត្រឹមត្រូវ**. អ្នកនឹងប្រើបណ្ណាល័យដដែលដូចមុន ប៉ុន្តែប្រើសំណង់ផ្សេងៗ។
- **បង្កើតធាតុកម្មវិធីអតិថិជន**. នេះរួមមានការបង្កើតធាតុកម្មវិធីអតិថិជនមួយ ហើយភ្ជាប់វាទៅវិធីដឹកជញ្ជូនដែលបានជ្រើសរើស។
- **សម្រេចថាតើត្រូវរាយបញ្ជីធនធានអ្វីខ្លះ**. សឺវើរ MCP របស់អ្នកមានធនធាន ឧបករណ៍ និងប្រអប់បញ្ចូល។ អ្នកត្រូវសម្រេចថាតើមួយណាដែលត្រូវរាយបញ្ជី។
- **បញ្ចូលកម្មវិធីអតិថិជនទៅក្នុងកម្មវិធីម៉ាស៊ីនមេ**. នៅពេលអ្នកដឹងពីសមត្ថភាពរបស់សឺវើរ អ្នកត្រូវបញ្ចូលវាទៅក្នុងកម្មវិធីម៉ាស៊ីនមេ ដើម្បីឱ្យមុខងារសឺវើរដែលត្រូវគ្នាត្រូវបានហៅ នៅពេលអ្នកប្រើវាយបញ្ចូលប្រអប់បញ្ចូល ឬពាក្យបញ្ជាផ្សេងទៀត។

ឥឡូវយើងយល់ជាទូទៅហើយអំពីអ្វីដែលយើងនឹងធ្វើ សូមមើលឧទាហរណ៍បន្ទាប់។

### តើសំណើណាមកមុនគេ?

នៅក្នុង `2026-07-28` មិនមាន `initialize` ការចាប់ដៃគ្នា ហើយក៏មិនតម្រូវឱ្យមានការហៅដំបូងណាមួយដែរ។
រាល់សំណើមានកំណែពិធីការរបស់វា និងសមត្ថភាពរបស់កម្មវិធីអតិថិជននៅក្នុង `_meta`,
ដូច្នេះ សំណើទាំងពីរនេះអាចជាសំណើដំបូងបាន៖

| សំណើដំបូង | នៅពេលកម្មវិធីអតិថិជនជ្រើសរើសវា | អ្វីដែលសឺវើរត្រឡប់មកវិញ |
| --- | --- | --- |
| `server/discover` | វាចង់ដឹងពីកំណែដែលគាំទ្រ និងសមត្ថភាពរបស់សឺវើរ មុនពេលធ្វើអ្វីផ្សេងទៀត។ | `supportedVersions`, សមត្ថភាព និងព័ត៌មានសឺវើរ។ |
| `tools/list` (ឬសំណើធម្មតាផ្សេងទៀត) | វាដឹងរួចហើយថាចង់ប្រើកំណែណា។ | លទ្ធផលធម្មតា ឬ `-32022` ដែលមានកំណែដែលគាំទ្រ ក្នុងករណីកំណែមិនត្រឹមត្រូវ។ |

សឺវើរត្រូវតែអនុវត្ត `server/discover`; កម្មវិធីអតិថិជនអាចហៅវាបាន។ ឧទាហរណ៍ជាច្រើនខាងក្រោមធ្វើការស្វែងរកជាមុន។ នោះជាជម្រើសរបស់កម្មវិធីអតិថិជនទាំងនោះ មិនមែនជា
ច្បាប់ពិធីការទេ។ ជំហាន
នៃ `first-request-without-discovery` នៅក្នុង
[កំណត់ត្រាប្រតិបត្តិការតាមខ្សែ 3.17](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) បញ្ជាក់ថា
លំដាប់ផ្ទុយក៏ដំណើរការជាមួយសឺវើរពិតដែរ។

សម្រាប់ការអនុវត្តបន្ថែមជាមួយកូដមូលដ្ឋាន និងសិទ្ធិដំណើរការ សាកល្បង
[លំហាត់ស្វែងរកកូដ Python stdio](./solution/python/code-lookup/README.md).
វាប្រើឃ្លាំងកូដដែលអាចបោះចោលបាន ហើយមិនត្រូវការម៉ូដែល ឬគណនីក្លោដទេ។

### ឧទាហរណ៍កម្មវិធីអតិថិជន

សូមមើលឧទាហរណ៍កម្មវិធីអតិថិជននេះ៖

### TypeScript

កម្មវិធីអតិថិជនពេញលេញនេះដំណើរការពី `solution/typescript` បន្ទាប់ពី `npm ci` និង `npm run build`:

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

រង្វិលជុំនៅក្នុងកម្មវិធីអតិថិជនដែលបានដាក់បញ្ចូលក្នុងឃ្លាំង `for...in` បង្ហាញលិបិក្រមធនធាន មិនមែនឈ្មោះធនធានទេ។ វាមិនបង្ហាញលិបិក្រមធនធានណាមួយទេ ប្រសិនបើសឺវើរមិនរាយបញ្ជីធនធានជាក់លាក់
។ គំរូធនធានត្រូវបានរាយបញ្ជីដាច់ដោយឡែក។
។

## លំហាត់៖ ការសរសេរកម្មវិធីអតិថិជន

ដូចដែលបាននិយាយខាងលើ យើងនឹងពន្យល់កូដដោយយកចិត្តទុកដាក់ ហើយអ្នកអាចសរសេរកូដតាមបាន ប្រសិនបើចង់។
ជ្រើសរើសភាសាមួយ។ ឃ្លីបកូដខាងក្រោមបន្តពីគ្នាទៅវិញទៅមក។ សម្រាប់ Python,
ដាក់កូដរាយបញ្ជី និងហៅមុខងារនៅក្នុងប្លុកដែលបានភ្ជាប់ `async with`
មុនពេលវាបញ្ចប់។ ដំណោះស្រាយដែលមានតំណភ្ជាប់ផ្តល់ឯកសារពេញលេញ។

### -១- នាំចូលបណ្ណាល័យ

នាំចូលបណ្ណាល័យកម្មវិធីអតិថិជន និងដឹកជញ្ជូន។ ជាមួយ **stdio**, កម្មវិធីអតិថិជនបើកដំណើរការ
សឺវើរមូលដ្ឋាន និងផ្លាស់ប្តូរសារតាមរយៈច្រកបញ្ចូល និងច្រកចេញស្តង់ដាររបស់វា។
សម្រាប់សឺវើរដែលបង្ហោះដាច់ដោយឡែក សូមមើល
[Streamable HTTP](../06-http-streaming/README.md)។ ការដឹកជញ្ជូន HTTP+SSE ចាស់
ត្រូវបានលែងណែនាំហើយ។ កុំប្រើវាសម្រាប់ការអនុវត្តថ្មី។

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

សម្រាប់ Java អ្នកនឹងបង្កើតកម្មវិធីអតិថិជនដែលភ្ជាប់ទៅសឺវើរ MCP ពីលំហាត់មុន។ ដោយប្រើរចនាសម្ព័ន្ធគម្រោង Java Spring Boot ដដែលពី [ការចាប់ផ្តើមជាមួយសឺវើរ MCP](../../../../03-GettingStarted/01-first-server/solution/java)បង្កើតថ្នាក់ Java ថ្មីមួយឈ្មោះ `SDKClient` នៅក្នុងថត `src/main/java/com/microsoft/mcp/sample/client/` ហើយបន្ថែមការនាំចូលខាងក្រោម៖

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

អ្នកត្រូវបន្ថែមភាពពឹងផ្អែកខាងក្រោមទៅក្នុងឯកសារ `Cargo.toml` របស់អ្នក។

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

បន្ទាប់មក អ្នកអាចនាំចូលបណ្ណាល័យចាំបាច់ទៅក្នុងកូដកម្មវិធីអតិថិជនរបស់អ្នក។

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

បន្តទៅការបង្កើតធាតុកម្មវិធី។

### -២- បង្កើតកម្មវិធីអតិថិជន និងការដឹកជញ្ជូន

យើងត្រូវបង្កើតធាតុសម្រាប់ការដឹកជញ្ជូន និងកម្មវិធីអតិថិជនរបស់យើង៖

#### TypeScript

កំណត់កំណែជាក់លាក់ដោយបញ្ជាក់ការកែប្រែ។ `connect()` អនុវត្ត `server/discover`; ប្រសិនបើសឺវើរមិនផ្តល់កំណែនេះទេ វានឹងបរាជ័យ ជាជាងបន្ថយកំណែដោយស្ងៀមស្ងាត់។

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

ក្នុងឧទាហរណ៍នេះ `StdioServerParameters` កំណត់អត្តសញ្ញាណដំណើរការសឺវើរ។
`main` ភ្ជាប់កម្មវិធីអតិថិជន ផ្ញើសំណើស្វែងរក និងផ្ទៀងផ្ទាត់ចម្លើយតប
ហើយទទួលយកសមត្ថភាពដែលសឺវើរបានប្រកាស។ ចំណុចចាប់ផ្តើមដំណើរការ `main`
ជាមួយ `asyncio.run`.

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

នៅក្នុងកូដខាងលើ យើងបាន៖

- នាំចូលបណ្ណាល័យដែលត្រូវការ។
- បង្កើតការដឹកជញ្ជូន stdio និងបង្កើតកម្មវិធីអតិថិជន `mcpClient`។ កម្មវិធីអតិថិជននេះជាអ្វីដែលយើងនឹងប្រើដើម្បីរាយបញ្ជី និងហៅមុខងារនៅលើសឺវើរ MCP។

អាគុយម៉ង់នេះចង្អុលទៅឯកសារ DLL របស់សឺវើរដែលបានចងក្រង។ បង្កើត
[គម្រោងសឺវើរ](./solution/server/README.md) ដែលនៅក្បែរនោះ មុនពេលដំណើរការកម្មវិធីអតិថិជននេះ។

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

នៅក្នុងកូដខាងលើ យើងបាន៖

- បង្កើតមេតូដ main ដែលរៀបចំការដឹកជញ្ជូន Streamable HTTP ដែលចង្អុលទៅ `http://localhost:8080`; វាទាក់ទងទៅចំណុចបញ្ចប់ MCP លំនាំដើមរបស់សឺវើរ `/mcp`.
- បង្កើតថ្នាក់កម្មវិធីអតិថិជនដែលទទួលការដឹកជញ្ជូនជាប៉ារ៉ាម៉ែត្ររបស់ constructor។
- បង្កើតកម្មវិធីអតិថិជនសមកាលកម្មពី `io.modelcontextprotocol.modern` កញ្ចប់របស់ SDK ផ្លូវការ និងស្វែងរក `2026-07-28`.
- ប្រើ `HttpClientMcpTransport` សម្រាប់ការដឹកជញ្ជូន Streamable HTTP តាមសំណើនីមួយៗ ដោយមិនប្រើការចាប់ផ្តើមចាស់ ឬសម័យពិធីការទេ។

#### Rust

កម្មវិធីអតិថិជន Rust ដែលបានដាក់បញ្ចូលក្នុងឃ្លាំង បើកដំណើរការសឺវើរពី `03-GettingStarted/01-first-server/solution/rust`។ វាប្រើការស្វែងរកជាមួយ `2026-07-28` ជាកំណែដែលវាជ្រើសរើសតែមួយគត់។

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

### -៣- រាយបញ្ជីមុខងាររបស់សឺវើរ

ឥឡូវយើងមានកម្មវិធីអតិថិជនដែលអាចភ្ជាប់បាន ប្រសិនបើដំណើរការកម្មវិធី។ ប៉ុន្តែវាមិនទាន់រាយបញ្ជីមុខងាររបស់វាទេ ដូច្នេះចូរធ្វើវាបន្ទាប់៖

#### TypeScript

ពិនិត្យមើលមុខងារដែលសឺវើរបានប្រកាស៖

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

នៅទីនេះយើងរាយបញ្ជីធនធានដែលមាន `list_resources()` និងឧបករណ៍ `list_tools` ហើយបង្ហាញពួកវា។

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

ខាងលើជាឧទាហរណ៍អំពីរបៀបរាយបញ្ជីឧបករណ៍នៅលើសឺវើរ។ សម្រាប់ឧបករណ៍នីមួយៗ យើងបង្ហាញឈ្មោះរបស់វា។

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

នៅក្នុងកូដខាងលើ យើងបាន៖

- ហៅ `client.tools().list()` ដើម្បីទទួលបានឧបករណ៍របស់សឺវើរ។
- ទទួលបាន `ListToolsResult` ដែលមានព័ត៌មានអំពីឧបករណ៍ទាំងអស់ រួមទាំងឈ្មោះ ការពិពណ៌នា និងគ្រោងការណ៍បញ្ចូលរបស់វា។

ពិធីការលែងកំណត់ `ping`ទៀតហើយ។ នៅពេលអ្នកត្រូវពិនិត្យមើលការគាំទ្រកំណែ ឬសមត្ថភាព សូមហៅ `server/discover`.

អស្ចារ្យ ឥឡូវយើងបានចាប់យកមុខងារទាំងអស់ហើយ។ តើពេលណាយើងប្រើវា? កម្មវិធីអតិថិជននេះសាមញ្ញណាស់ មានន័យថាយើងត្រូវហៅមុខងារទាំងនោះដោយផ្ទាល់ នៅពេលយើងចង់ប្រើវា។ នៅជំពូកបន្ទាប់ យើងនឹងបង្កើតកម្មវិធីអតិថិជនកម្រិតខ្ពស់ជាងនេះ ដែលអាចប្រើម៉ូដែលភាសាធំផ្ទាល់ខ្លួន ឬ LLM។ ប៉ុន្តែសម្រាប់ពេលនេះ ចូរមើលរបៀបហៅមុខងារនៅលើសឺវើរ៖

#### Rust

នៅក្នុងមុខងារ `main` បន្ទាប់ពីភ្ជាប់កម្មវិធីអតិថិជន សូមអានព័ត៌មានសឺវើរ និងរាយបញ្ជីមុខងារមួយចំនួនរបស់វា។ មិនមាន `initialize` ការចាប់ដៃគ្នាទេ។ សំណើនីមួយៗមានទិន្នន័យមេតាពិធីការរបស់វា។

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -៤- ហៅមុខងារ

ដើម្បីហៅមុខងារ យើងត្រូវប្រាកដថាបានបញ្ជាក់អាគុយម៉ង់ត្រឹមត្រូវ ហើយក្នុងករណីខ្លះ ត្រូវបញ្ជាក់ឈ្មោះមុខងារដែលយើងចង់ហៅ។

#### TypeScript

អានពាក្យស្វាគមន៍ ទទួលប្រអប់បញ្ចូលសម្រាប់ពិនិត្យឡើងវិញ និងហៅការបូក៖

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

នៅក្នុងកូដខាងលើ យើងបាន៖

- ហៅធនធានមួយឈ្មោះ `greeting` ដោយប្រើ `read_resource`.
- ហៅឧបករណ៍មួយឈ្មោះ `add` ដោយប្រើ `call_tool`.

#### .NET

1. ចូរបន្ថែមកូដមួយចំនួនសម្រាប់ហៅឧបករណ៍៖

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. ដើម្បីបង្ហាញលទ្ធផល នេះជាកូដសម្រាប់ដោះស្រាយវា៖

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

នៅក្នុងកូដខាងលើ យើងបាន៖

- ហៅឧបករណ៍គណនាដោយប្រើ `client.tool(...).arguments(...).call()` builder របស់ SDK ទំនើប។
- ការហៅឧបករណ៍នីមួយៗបញ្ជាក់ឈ្មោះឧបករណ៍ និង `Map` សំណុំ
- អាគុយម៉ង់ដែលឧបករណ៍នោះត្រូវការ។ (ដូចជា "a", "b" សម្រាប់ប្រតិបត្តិការគណិតវិទ្យា).
- លទ្ធផលត្រូវបានត្រឡប់មកវិញជា `CallToolResult` វត្ថុដែលមានចម្លើយតបពីសឺវើរ។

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

### -៥- ដំណើរការកម្មវិធីអតិថិជន

ដើម្បីដំណើរការកម្មវិធីអតិថិជន សូមវាយពាក្យបញ្ជាខាងក្រោមនៅក្នុង terminal៖

#### TypeScript

ពី `solution/typescript`សូមដំណើរការ៖

```sh
npm ci
npm run build
npm run client
```

កម្មវិធីអតិថិជនបើកដំណើរការ `build/index.js` សឺវើរដែលនៅក្បែរ។ មិនចាំបាច់បើក terminal សឺវើរដាច់ដោយឡែកទេ។

#### Python

ពី `solution/python`សូមអនុវត្តតាម
[សេចក្តីណែនាំដំឡើង](./solution/python/README.md)របស់វា បន្ទាប់មកដំណើរការ៖

```sh
python client.py
```

#### .NET

បង្កើត [គម្រោងសឺវើរ](./solution/server/README.md)ដែលនៅក្បែរនោះ បន្ទាប់មកដំណើរការ
កម្មវិធីអតិថិជនពី `solution/dotnet`:

```sh
dotnet run
```

#### Java

ជាដំបូង ត្រូវប្រាកដថាសឺវើរ MCP របស់អ្នកកំពុងដំណើរការនៅលើ `http://localhost:8080`។ បន្ទាប់មកដំណើរការកម្មវិធីអតិថិជន៖

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

ម្យ៉ាងទៀត អ្នកអាចដំណើរការគម្រោងកម្មវិធីអតិថិជនពេញលេញដែលមាននៅក្នុងថតដំណោះស្រាយ `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

ពី `solution/rust`សូមអនុវត្តតាម
[មគ្គុទ្ទេសក៍ដំឡើង Rust](./solution/rust/README.md)រួចដំណើរការ៖

```bash
cargo fmt
cargo run
```

## កិច្ចការអនុវត្ត

ក្នុងកិច្ចការនេះ អ្នកនឹងយកអ្វីដែលបានរៀនអំពីការបង្កើតកម្មវិធីអតិថិជនមកប្រើ ប៉ុន្តែត្រូវបង្កើតកម្មវិធីអតិថិជនផ្ទាល់ខ្លួន។

នេះជាសឺវើរមួយដែលអ្នកអាចប្រើបាន ហើយត្រូវហៅវាតាមរយៈកូដកម្មវិធីអតិថិជនរបស់អ្នក។ សាកមើលថាតើអ្នកអាចបន្ថែមមុខងារបន្ថែមទៅសឺវើរ ដើម្បីធ្វើឱ្យវាគួរឱ្យចាប់អារម្មណ៍ជាងមុនបានឬទេ។

### TypeScript

ប្រើសឺវើរបច្ចុប្បន្ននេះសម្រាប់កិច្ចការអនុវត្ត។ បន្ថែមឧបករណ៍មួយទៀត រួចពង្រីកកម្មវិធីអតិថិជនដែលបានកំណត់កំណែ ដើម្បីហៅវា៖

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

មើលឧទាហរណ៍ផ្លូវការសម្រាប់ការបន្ថែម [ប្រអប់បញ្ចូល](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) និង [ធនធាន](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

សូមមើលតំណនេះផងដែរ សម្រាប់របៀបហៅ [ប្រអប់បញ្ចូល និងធនធាន](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

នៅក្នុង [ផ្នែកមុន](../../../../03-GettingStarted/01-first-server)អ្នកបានរៀនពីរបៀបបង្កើតសឺវើរ MCP សាមញ្ញមួយដោយប្រើ Rust។ អ្នកអាចបន្តអភិវឌ្ឍបន្ថែមពីលើនោះ ឬមើលតំណនេះសម្រាប់ឧទាហរណ៍សឺវើរ MCP ផ្សេងទៀតដែលប្រើ Rust៖ [ឧទាហរណ៍សឺវើរ MCP](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## ដំណោះស្រាយ

ថត **ដំណោះស្រាយ** មានកម្មវិធីអតិថិជនតាមភាសានីមួយៗ។ កម្មវិធីខ្លះបើកដំណើរការ
សឺវើរមូលដ្ឋាន ខណៈកម្មវិធីអតិថិជន Java ភ្ជាប់ទៅសឺវើរដែលកំពុងដំណើរការដាច់ដោយឡែក។
សមត្ថភាព និងការរៀបចំបរិស្ថានខុសៗគ្នា។ សូមធ្វើតាម README សម្រាប់ភាសារបស់អ្នក។

### 📁 រចនាសម្ព័ន្ធដំណោះស្រាយ

ជ្រើសរើសភាសាមួយនៅក្នុង [លិបិក្រមដំណោះស្រាយ](./solution/README.md)។ ដំណោះស្រាយនីមួយៗមាន
ឯកសារគម្រោង និងមគ្គុទ្ទេសក៍រៀបចំបរិស្ថានផ្ទាល់ខ្លួន។ ថត `solution/server` មាន
សឺវើរ .NET បន្ថែមមួយ។

### 🚀 អ្វីខ្លះដែលមានក្នុងដំណោះស្រាយនីមួយៗ

ដំណោះស្រាយតាមភាសានីមួយៗមានគម្រោង ឬស្គ្រីប និង README
ដែលមានសេចក្តីណែនាំអំពីការរៀបចំបរិស្ថាន និងដំណើរការ។

### 📖 ការប្រើប្រាស់ដំណោះស្រាយ

អនុវត្តតាម README របស់ភាសាដែលបានជ្រើសរើស ដើម្បីដំឡើងភាពពឹងផ្អែក បង្កើត និងដំណើរការ
កម្មវិធីអតិថិជន។ **លទ្ធផលឧទាហរណ៍ TypeScript** មានវត្ថុប្រអប់បញ្ចូលមួយ និងពាក្យស្វាគមន៍
គំរូ អត្ថបទធនធាន និងលទ្ធផលពីឧបករណ៍។ ឧទាហរណ៍៖

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

សម្រាប់ឯកសារពេញលេញ និងការណែនាំជាជំហានៗ សូមមើល៖ **[📖 ឯកសារដំណោះស្រាយ](./solution/README.md)**

## 🎯 ឧទាហរណ៍ពេញលេញ

ឧទាហរណ៍ឯករាជ្យទាំងនេះបង្ហាញពីប្រតិបត្តិការផ្សេងៗរបស់ client។ ពួកវាមិន
អនុវត្តមុខងារដូចគ្នាទាំងអស់ ឬប្រើការដឹកជញ្ជូនដូចគ្នានោះទេ។

### ឧទាហរណ៍ពេញលេញដែលមាន

| ភាសា | ឯកសារ | ការពិពណ៌នា |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | Java client ដែលប្រើ Streamable HTTP |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | កម្មវិធី C ពេញលេញ# client ដែលប្រើការដឹកជញ្ជូន stdio ជាមួយការចាប់ផ្ដើម server ដោយស្វ័យប្រវត្តិ |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | TypeScript client ដែលបង្ហាញ tools, resource និង prompt |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | Python client អសមកាល ដែលធ្វើតាម pagination cursors ដើម្បីរាយបញ្ជី tools ទាំងអស់ដែលមាន |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | Rust client បច្ចុប្បន្ន ដែលប្រើ Tokio សម្រាប់ប្រតិបត្តិការអសមកាល |

**អ្វីដែលបានមកជំនួសវា:** បញ្ជី Rust ស្ទួនត្រូវបានលុបចេញ ព្រោះវាប្រើ
វដ្តជីវិតចាស់ និងផ្លូវទៅកាន់ server បងប្អូនដែលមិនមាន។ សូមប្រើ
[ដំណោះស្រាយ Rust](./solution/rust/README.md), ដែលជ្រើសរើសការស្វែងរកសមត្ថភាពបែបទំនើប។
សូមមើល [កំណត់ហេតុផ្លាស់ប្ដូរ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
សម្រាប់ handshake ដែលត្រូវបានដកចេញ។

### ចាប់ផ្ដើមប្រើឧទាហរណ៍ពេញលេញ

1. **ជ្រើសរើសភាសាដែលអ្នកពេញចិត្ត** ពីតារាងខាងលើ
2. **ពិនិត្យមើលឯកសារឧទាហរណ៍ពេញលេញ** ដើម្បីយល់ពីការអនុវត្តទាំងមូល
3. **ដំណើរការឧទាហរណ៍** ដោយប្រើ [`complete_examples.md`](./complete_examples.md)
   ឬសៀវភៅណែនាំដំណោះស្រាយ Rust
4. **កែប្រែ និងពង្រីក** ឧទាហរណ៍សម្រាប់ករណីប្រើប្រាស់ជាក់លាក់របស់អ្នក

សម្រាប់ឯកសារលម្អិតអំពីការដំណើរការ និងការកែសម្រួលឧទាហរណ៍ទាំងនេះ សូមមើល៖ **[📖 ឯកសារឧទាហរណ៍ពេញលេញ](./complete_examples.md)**

### 💡 ដំណោះស្រាយធៀបនឹងឧទាហរណ៍ពេញលេញ

| **ថតឯកសារដំណោះស្រាយ** | **ឧទាហរណ៍ពេញលេញ** |
|--------------------|--------------------- |
| រចនាសម្ព័ន្ធគម្រោងពេញលេញដែលមានឯកសារសម្រាប់ build | ការអនុវត្តក្នុងឯកសារតែមួយ |
| រួចរាល់សម្រាប់ដំណើរការ ជាមួយ dependencies | ឧទាហរណ៍កូដដែលផ្ដោតលើចំណុចសំខាន់ៗ |
| គម្រោងជាក់លាក់តាមភាសា | ឯកសារយោងសម្រាប់ការសិក្សា |
| ឧបករណ៍ជាក់លាក់តាមភាសា | ការប្រៀបធៀបឆ្លងភាសា |

វិធីសាស្ត្រទាំងពីរមានប្រយោជន៍ - ប្រើ **ថតឯកសារដំណោះស្រាយ** សម្រាប់គម្រោងពេញលេញ និង **ឧទាហរណ៍ពេញលេញ** សម្រាប់ការរៀន និងជាឯកសារយោង។

## ចំណុចសំខាន់ៗ

ចំណុចសំខាន់ៗដែលត្រូវយល់អំពី client ក្នុងជំពូកនេះមានដូចខាងក្រោម៖

- អាចប្រើដើម្បីស្វែងរក និងហៅប្រើមុខងារនៅលើ server។
- អាចចាប់ផ្ដើម server នៅពេលដែលវាចាប់ផ្ដើមខ្លួនឯង (ដូចក្នុងជំពូកនេះ) ប៉ុន្តែ client ក៏អាចភ្ជាប់ទៅ server ដែលកំពុងដំណើរការរួចដែរ។
- ជាវិធីដ៏ល្អក្នុងការសាកល្បងសមត្ថភាពរបស់ server រួមជាមួយជម្រើសផ្សេងៗដូចជា Inspector ដូចដែលបានពិពណ៌នាក្នុងជំពូកមុន។

## ពិនិត្យការយល់ដឹងរបស់អ្នក

ហេតុអ្វីត្រូវរាយបញ្ជី tools មុនពេលហៅប្រើមួយ? បញ្ជីនេះប្រាប់ client ថាតើ tools ណាខ្លះ
មាន ហើយ tool នីមួយៗត្រូវការទិន្នន័យបញ្ចូលអ្វីខ្លះ។

## ធនធានបន្ថែម

- [ការបង្កើត client ក្នុង MCP](https://modelcontextprotocol.io/quickstart/client)

## គំរូ

- [ម៉ាស៊ីនគិតលេខ Java](../samples/java/calculator/README.md)
- [ម៉ាស៊ីនគិតលេខ .NET](../../../../03-GettingStarted/samples/csharp)
- [ម៉ាស៊ីនគិតលេខ JavaScript](../samples/javascript/README.md)
- [ម៉ាស៊ីនគិតលេខ TypeScript](../samples/typescript/README.md)
- [ម៉ាស៊ីនគិតលេខ Python](../../../../03-GettingStarted/samples/python)
- [ម៉ាស៊ីនគិតលេខ Rust](../../../../03-GettingStarted/samples/rust)

## បន្ទាប់ត្រូវធ្វើអ្វី

- បន្ទាប់៖ [ការបង្កើត client ជាមួយ LLM](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->