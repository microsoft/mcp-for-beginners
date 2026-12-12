# ഒരു ക്ലയന്റ് സൃഷ്ടിക്കൽ

ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**നില:** തുടക്കക്കാർ. **ആസൂത്രണത്തിനുള്ള കണക്കാക്കിയ സമയം:** സജ്ജീകരണം ഒഴികെ 45–90 മിനിറ്റ്.
**മുൻവ്യവസ്ഥ:** [നിങ്ങളുടെ ആദ്യ സെർവർ](../01-first-server/README.md).

**പഠനയാത്ര:** [മുൻപ്: ആദ്യ സെർവർ](../01-first-server/README.md) |
[അടുത്തത്: LLM ഉള്ള ക്ലയന്റ്](../03-llm-client/README.md).

MCP സെർവറുമായി നേരിട്ട് ആശയവിനിമയം നടത്തി ഉറവിടങ്ങളും ടൂളുകളും പ്രോംപ്റ്റുകളും അഭ്യർത്ഥിക്കുന്ന ഇഷ്ടാനുസൃത ആപ്ലിക്കേഷനുകളോ സ്ക്രിപ്റ്റുകളോ ആണ് ക്ലയന്റുകൾ. സെർവറുമായി ഇടപഴകാനുള്ള ഗ്രാഫിക്കൽ ഇന്റർഫേസ് നൽകുന്ന ഇൻസ്പെക്ടർ ടൂൾ ഉപയോഗിക്കുന്നതിൽനിന്ന് വ്യത്യസ്തമായി, സ്വന്തമായി ഒരു ക്ലയന്റ് എഴുതുന്നതിലൂടെ പ്രോഗ്രാമാറ്റിക്, ഓട്ടോമേറ്റഡ് ഇടപെടലുകൾ സാധ്യമാകും. ഇത് ഡെവലപ്പർമാർക്ക് MCP ശേഷികൾ സ്വന്തം പ്രവാഹങ്ങളിലേക്ക് സംയോജിപ്പിക്കാനും, ജോലികൾ ഓട്ടോമേറ്റ് ചെയ്യാനും, പ്രത്യേക ആവശ്യങ്ങൾക്ക് അനുയോജ്യമായ ഇഷ്ടാനുസൃത പരിഹാരങ്ങൾ നിർമ്മിക്കാനും സഹായിക്കുന്നു.

## അവലോകനം

Model Context Protocol-ലെ ക്ലയന്റുകൾ എന്ന ആശയം ഈ പാഠം പരിചയപ്പെടുത്തുന്നു (MCP) പരിതസ്ഥിതി. സ്വന്തമായി ഒരു ക്ലയന്റ് എഴുതാനും അത് MCP സെർവറുമായി ബന്ധിപ്പിക്കാനും നിങ്ങൾ പഠിക്കും.

## പഠനലക്ഷ്യങ്ങൾ

ഈ പാഠം പൂർത്തിയാകുമ്പോൾ, നിങ്ങൾക്ക് ചെയ്യാനാകുന്നത്:

- ഒരു ക്ലയന്റിന് എന്തെല്ലാം ചെയ്യാനാകുമെന്ന് മനസ്സിലാക്കുക.
- സ്വന്തമായി ഒരു ക്ലയന്റ് എഴുതുക.
- പ്രതീക്ഷിച്ചപോലെ പ്രവർത്തിക്കുന്നുവെന്ന് ഉറപ്പാക്കാൻ ക്ലയന്റിനെ MCP സെർവറുമായി ബന്ധിപ്പിച്ച് പരിശോധിക്കുക.

## ഒരു ക്ലയന്റ് എഴുതാൻ എന്തെല്ലാം വേണം?

ഒരു ക്ലയന്റ് എഴുതാൻ, നിങ്ങൾ ചെയ്യേണ്ടത്:

- **ശരിയായ ലൈബ്രറികൾ ഇറക്കുമതി ചെയ്യുക**. മുമ്പ് ഉപയോഗിച്ച അതേ ലൈബ്രറിയാണ് ഉപയോഗിക്കുക; ഘടനകൾ മാത്രമാണ് വ്യത്യസ്തം.
- **ഒരു ക്ലയന്റ് ഇൻസ്റ്റൻഷ്യേറ്റ് ചെയ്യുക**. ഇതിൽ ഒരു ക്ലയന്റ് ഇൻസ്റ്റൻസ് സൃഷ്ടിച്ച് തിരഞ്ഞെടുത്ത ട്രാൻസ്‌പോർട്ട് രീതിയുമായി ബന്ധിപ്പിക്കണം.
- **ഏതെല്ലാം ഉറവിടങ്ങൾ പട്ടികപ്പെടുത്തണമെന്ന് തീരുമാനിക്കുക**. നിങ്ങളുടെ MCP സെർവറിനൊപ്പം ഉറവിടങ്ങളും ടൂളുകളും പ്രോംപ്റ്റുകളുമുണ്ട്; ഇവയിൽ ഏതൊക്കെയാണ് പട്ടികപ്പെടുത്തേണ്ടതെന്ന് തീരുമാനിക്കണം.
- **ക്ലയന്റിനെ ഒരു ഹോസ്റ്റ് ആപ്ലിക്കേഷനുമായി സംയോജിപ്പിക്കുക**. സെർവറിന്റെ ശേഷികൾ മനസ്സിലാക്കിയശേഷം, ഉപയോക്താവ് ഒരു പ്രോംപ്റ്റോ മറ്റൊരു കമാൻഡോ നൽകുമ്പോൾ അതിന് അനുയോജ്യമായ സെർവർ സവിശേഷത പ്രവർത്തിക്കത്തക്കവിധം ക്ലയന്റിനെ നിങ്ങളുടെ ഹോസ്റ്റ് ആപ്ലിക്കേഷനുമായി സംയോജിപ്പിക്കണം.

നമ്മൾ ചെയ്യാനിരിക്കുന്നതിന്റെ ഏകദേശ ധാരണ ഇപ്പോൾ ലഭിച്ചതിനാൽ, അടുത്തതായി ഒരു ഉദാഹരണം നോക്കാം.

### ഏത് അഭ്യർത്ഥനയാണ് ആദ്യം വരുന്നത്?

ഇതിൽ `2026-07-28` ഇല്ല `initialize` ഹാൻഡ്‌ഷേക്ക് ഇല്ല, നിർബന്ധമായ ആദ്യ കോൾ ഒന്നുമില്ല.
ഓരോ അഭ്യർത്ഥനയിലും അതിന്റെ പ്രോട്ടോക്കോൾ പതിപ്പും ക്ലയന്റ് ശേഷികളും ഉൾപ്പെടുന്നു `_meta`,
അതിനാൽ ഇവ രണ്ടും സാധുവായ ആദ്യ അഭ്യർത്ഥനകളാണ്:

| ആദ്യ അഭ്യർത്ഥന | ക്ലയന്റ് അത് തിരഞ്ഞെടുക്കുമ്പോൾ | സെർവർ നൽകുന്നത് |
| --- | --- | --- |
| `server/discover` | മറ്റൊന്നും ചെയ്യുന്നതിന് മുമ്പ് പിന്തുണയ്ക്കുന്ന പതിപ്പുകളും സെർവർ ശേഷികളും അറിയണം. | `supportedVersions`, ശേഷികളും സെർവർ വിവരങ്ങളും. |
| `tools/list` (അല്ലെങ്കിൽ മറ്റേതെങ്കിലും സാധാരണ അഭ്യർത്ഥന) | അതിന് ആവശ്യമായ പതിപ്പ് ഇതിനകം അറിയാം. | സാധാരണ ഫലം, അല്ലെങ്കിൽ `-32022` പതിപ്പ് തെറ്റാണെങ്കിൽ പിന്തുണയ്ക്കുന്ന പതിപ്പുകളോടുകൂടിയ ഫലം. |

സെർവറുകൾ നിർബന്ധമായും നടപ്പിലാക്കേണ്ടത് `server/discover`; ക്ലയന്റുകൾക്ക് ഇത് വിളിക്കാം. താഴെയുള്ള ചില
ഉദാഹരണങ്ങൾ ആദ്യം കണ്ടെത്തൽ നടത്തുന്നു; ആ ക്ലയന്റുകൾ തിരഞ്ഞെടുത്ത രീതിയാണത്,
പ്രോട്ടോക്കോൾ നിയമമല്ല. ഇതിലെ `first-request-without-discovery` ഘട്ടം
[3.17 വയർ ട്രാൻസ്‌ക്രിപ്റ്റിൽ](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) തെളിയിക്കുന്നത്
മറുക്രമവും യഥാർത്ഥ സെർവറിൽ പ്രവർത്തിക്കുന്നു എന്നതാണ്.

പ്രാദേശിക കോഡും പ്രോസസ് അനുമതികളും ഉപയോഗിച്ചുള്ള ഐച്ഛിക പരിശീലനത്തിന്, ഈ
[Python stdio കോഡ്-ലുക്കപ്പ് അഭ്യാസം](./solution/python/code-lookup/README.md).
പരിശോധിക്കാവുന്ന താൽക്കാലിക റിപ്പോസിറ്ററിയാണ് ഉപയോഗിക്കുന്നത്; മോഡലോ ക്ലൗഡ് അക്കൗണ്ടോ ആവശ്യമില്ല.

### ഒരു ഉദാഹരണ ക്ലയന്റ്

ഈ ഉദാഹരണ ക്ലയന്റിനെ നോക്കാം:

### TypeScript

ഈ സമ്പൂർണ ക്ലയന്റ് ഇവിടെനിന്ന് പ്രവർത്തിക്കുന്നു `solution/typescript` ശേഷം `npm ci` കൂടാതെ `npm run build`:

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

ചേർത്തിട്ടുള്ള ക്ലയന്റിന്റെ `for...in` ലൂപ്പ് ഉറവിടങ്ങളുടെ ഇൻഡെക്സുകളാണ് അച്ചടിക്കുന്നത്; ഉറവിടങ്ങളുടെ
പേരുകളല്ല. സെർവർ വ്യക്തമായ ഉറവിടങ്ങളൊന്നും പട്ടികപ്പെടുത്തുന്നില്ലെങ്കിൽ, അത് ഉറവിട
ഇൻഡെക്സുകളൊന്നും അച്ചടിക്കില്ല; ടെംപ്ലേറ്റുകൾ പ്രത്യേകം പട്ടികപ്പെടുത്തും.

## അഭ്യാസം: ഒരു ക്ലയന്റ് എഴുതുക

മുകളിൽ പറഞ്ഞതുപോലെ, കോഡ് വിശദമായി നോക്കാം; നിങ്ങൾക്ക് താൽപ്പര്യമുണ്ടെങ്കിൽ കൂടെ കോഡ് എഴുതുകയും ചെയ്യാം.
ഒരു ഭാഷ തിരഞ്ഞെടുക്കുക. താഴെയുള്ള കോഡ് ഭാഗങ്ങൾ പരസ്പരം അടിസ്ഥാനമാക്കിയുള്ളവയാണ്; Python-ൽ,
കണക്റ്റ് ചെയ്ത `async with`
ബ്ലോക്ക് അവസാനിക്കുന്നതിന് മുമ്പ്, ലിസ്റ്റിംഗും ഇൻവൊക്കേഷൻ കോഡ് ഭാഗങ്ങളും അതിനുള്ളിൽ ചേർക്കുക. ലിങ്ക് ചെയ്ത പരിഹാരങ്ങളിൽ പൂർണ്ണ ഫയലുകളുണ്ട്.

### -1- ലൈബ്രറികൾ ഇറക്കുമതി ചെയ്യുക

ക്ലയന്റ്, ട്രാൻസ്‌പോർട്ട് ലൈബ്രറികൾ ഇറക്കുമതി ചെയ്യുക. **stdio**, ഉപയോഗിക്കുമ്പോൾ ക്ലയന്റ് ആരംഭിക്കുന്നത് ഒരു
പ്രാദേശിക സെർവറിനെയാണ്; അതിന്റെ സ്റ്റാൻഡേർഡ് ഇൻപുട്ടും ഔട്ട്പുട്ടും വഴിയാണ് സന്ദേശങ്ങൾ കൈമാറുന്നത്.
വേറൊരു ഹോസ്റ്റിൽ പ്രവർത്തിക്കുന്ന സെർവറിനായി, കാണുക
[Streamable HTTP](../06-http-streaming/README.md). പഴയ HTTP+SSE
ട്രാൻസ്‌പോർട്ട് ഒഴിവാക്കിയതാണ്; പുതിയ നടപ്പാക്കലുകൾക്ക് ഇത് ഉപയോഗിക്കരുത്.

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

Java-യിൽ, മുമ്പത്തെ അഭ്യാസത്തിലെ MCP സെർവറുമായി ബന്ധിപ്പിക്കുന്ന ഒരു ക്ലയന്റ് സൃഷ്ടിക്കും. മുമ്പ് ഉപയോഗിച്ച അതേ Java Spring Boot പ്രോജക്റ്റ് ഘടന ഉപയോഗിച്ച്, [MCP സെർവർ ഉപയോഗിച്ച് ആരംഭിക്കൽ](../../../../03-GettingStarted/01-first-server/solution/java)ഒരു പുതിയ Java ക്ലാസ് സൃഷ്ടിച്ച് അതിന് പേര് നൽകുക `SDKClient` ഫോൾഡറിൽ `src/main/java/com/microsoft/mcp/sample/client/` താഴെപ്പറയുന്ന ഇറക്കുമതികൾ ചേർക്കുക:

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

നിങ്ങളുടെ `Cargo.toml` ഫയലിൽ താഴെപ്പറയുന്ന ഡിപൻഡൻസികൾ ചേർക്കണം.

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

അതിനുശേഷം, ക്ലയന്റ് കോഡിൽ ആവശ്യമായ ലൈബ്രറികൾ ഇറക്കുമതി ചെയ്യാം.

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

ഇനി ഇൻസ്റ്റൻഷ്യേറ്റ് ചെയ്യുന്നതിലേക്ക് കടക്കാം.

### -2- ക്ലയന്റും ട്രാൻസ്‌പോർട്ടും ഇൻസ്റ്റൻഷ്യേറ്റ് ചെയ്യുക

ട്രാൻസ്‌പോർട്ടിന്റെയും ക്ലയന്റിന്റെയും ഓരോ ഇൻസ്റ്റൻസും സൃഷ്ടിക്കേണ്ടതുണ്ട്:

#### TypeScript

റിവിഷൻ വ്യക്തമായി നിശ്ചയിക്കുക. `connect()` ഇത് നടപ്പിലാക്കുന്നത് `server/discover`; ഈ പതിപ്പ് നൽകാത്ത സെർവർ നിശ്ശബ്ദമായി പഴയ പതിപ്പിലേക്ക് മാറുന്നതിനുപകരം പരാജയപ്പെടും.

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

ഈ ഉദാഹരണത്തിൽ, `StdioServerParameters` സെർവർ പ്രോസസിനെ തിരിച്ചറിയുന്നു.
`main` ക്ലയന്റിനെ ബന്ധിപ്പിക്കുകയും, കണ്ടെത്തൽ അഭ്യർത്ഥന അയയ്ക്കുകയും, പ്രതികരണം സാധൂകരിക്കുകയും ചെയ്യുന്നു;
തുടർന്ന് സെർവർ പരസ്യപ്പെടുത്തിയ ശേഷികൾ സ്വീകരിക്കുന്നു. എൻട്രി പോയിന്റ് പ്രവർത്തിക്കുന്നത് `main`
ഉപയോഗിച്ചാണ് `asyncio.run`.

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

മുകളിലെ കോഡിൽ നമ്മൾ ചെയ്തത്:

- ആവശ്യമായ ലൈബ്രറികൾ ഇറക്കുമതി ചെയ്തു.
- stdio ട്രാൻസ്‌പോർട്ട് സൃഷ്ടിച്ച് ഒരു ക്ലയന്റ് സൃഷ്ടിച്ചു `mcpClient`. MCP സെർവറിലെ സവിശേഷതകൾ പട്ടികപ്പെടുത്താനും വിളിക്കാനും നമ്മൾ ഉപയോഗിക്കുന്നത് ഈ ക്ലയന്റാണ്.

ആർഗ്യുമെന്റ് കംപൈൽ ചെയ്ത സെർവർ DLL-ലേക്കാണ് ചൂണ്ടുന്നത്. ഈ ക്ലയന്റ് പ്രവർത്തിപ്പിക്കുന്നതിന് മുമ്പ്, സഹോദര
[സെർവർ പ്രോജക്റ്റ്](./solution/server/README.md) ബിൽഡ് ചെയ്യുക.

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

മുകളിലെ കോഡിൽ നമ്മൾ ചെയ്തത്:

- ഒരു പ്രധാന മെത്തഡ് സൃഷ്ടിച്ച്, ഇതിലേക്ക് ചൂണ്ടുന്ന Streamable HTTP ട്രാൻസ്‌പോർട്ട് സജ്ജീകരിച്ചു `http://localhost:8080`; ഇത് സെർവറിന്റെ ഡിഫോൾട്ട് MCP എൻഡ്‌പോയിന്റുമായി ആശയവിനിമയം നടത്തുന്നു. `/mcp`.
- കൺസ്ട്രക്ടർ പാരാമീറ്ററായി ട്രാൻസ്‌പോർട്ട് സ്വീകരിക്കുന്ന ഒരു ക്ലയന്റ് ക്ലാസ് സൃഷ്ടിച്ചു.
- ഔദ്യോഗിക SDK-യുടെ `io.modelcontextprotocol.modern` പാക്കേജിൽനിന്ന് ഒരു സിങ്ക്രണസ് ക്ലയന്റ് സൃഷ്ടിച്ച് കണ്ടെത്തൽ നടത്തുക `2026-07-28`.
- ഉപയോഗിക്കുക `HttpClientMcpTransport` പഴയ ഇനിഷ്യലൈസേഷനോ പ്രോട്ടോക്കോൾ സെഷനുകളോ ഇല്ലാതെ, ഓരോ അഭ്യർത്ഥനയ്ക്കുമുള്ള Streamable HTTP-ക്കായി.

#### Rust

ചേർത്തിട്ടുള്ള Rust ക്ലയന്റ് സെർവർ ആരംഭിക്കുന്നത് `03-GettingStarted/01-first-server/solution/rust`ൽ നിന്നാണ്. കണ്ടെത്തലിനായി ഇത് `2026-07-28` മാത്രം മുൻഗണനയുള്ള പതിപ്പായി ഉപയോഗിക്കുന്നു.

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

### -3- സെർവർ സവിശേഷതകൾ പട്ടികപ്പെടുത്തുക

പ്രോഗ്രാം പ്രവർത്തിപ്പിക്കുമ്പോൾ കണക്റ്റ് ചെയ്യാൻ കഴിയുന്ന ഒരു ക്ലയന്റ് ഇപ്പോൾ നമുക്കുണ്ട്. എന്നാൽ അതിന്റെ സവിശേഷതകൾ പട്ടികപ്പെടുത്തുന്നില്ല; അതിനാൽ അടുത്തതായി അതു ചെയ്യാം:

#### TypeScript

സെർവർ പരസ്യപ്പെടുത്തിയ സവിശേഷതകൾ പരിശോധിക്കുക:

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

ലഭ്യമായ ഉറവിടങ്ങൾ, `list_resources()` ടൂളുകൾ എന്നിവ ഇവിടെ പട്ടികപ്പെടുത്തി `list_tools` അവ അച്ചടിക്കുന്നു.

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

സെർവറിലെ ടൂളുകൾ എങ്ങനെ പട്ടികപ്പെടുത്താമെന്നതിന്റെ ഒരു ഉദാഹരണമാണ് മുകളിൽ. ഓരോ ടൂളിന്റെയും പേര് അച്ചടിക്കുന്നു.

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

മുകളിലെ കോഡിൽ നമ്മൾ ചെയ്തത്:

- വിളിച്ചു `client.tools().list()` സെർവറിലെ ടൂളുകൾ ലഭ്യമാക്കാൻ.
- ലഭിച്ചത് `ListToolsResult` എല്ലാ ടൂളുകളെക്കുറിച്ചുമുള്ള വിവരങ്ങൾ, അവയുടെ പേരുകൾ, വിവരണങ്ങൾ, ഇൻപുട്ട് സ്കീമകൾ എന്നിവ ഉൾക്കൊള്ളുന്ന ഒരു വസ്തു.

പ്രോട്ടോക്കോൾ ഇനി നിർവചിക്കുന്നില്ല `ping`. പതിപ്പ് പിന്തുണയോ ശേഷികളോ പരിശോധിക്കേണ്ടപ്പോൾ, വിളിക്കുക `server/discover`.

കൊള്ളാം, ഇപ്പോൾ എല്ലാ സവിശേഷതകളും ലഭിച്ചു. ഇനി ചോദ്യം, അവ എപ്പോഴാണ് ഉപയോഗിക്കുന്നത്? ഈ ക്ലയന്റ് ലളിതമാണ്; നമുക്ക് സവിശേഷതകൾ ആവശ്യമുള്ളപ്പോൾ വ്യക്തമായി വിളിക്കണം എന്ന അർത്ഥത്തിലാണ് അത് ലളിതം. അടുത്ത അധ്യായത്തിൽ, സ്വന്തം വലിയ ഭാഷാ മാതൃകയായ LLM-ലേക്ക് പ്രവേശനമുള്ള കൂടുതൽ നൂതനമായ ഒരു ക്ലയന്റ് സൃഷ്ടിക്കും. ഇപ്പോൾ, സെർവറിലെ സവിശേഷതകൾ എങ്ങനെ വിളിക്കാമെന്ന് നോക്കാം:

#### Rust

യിലെ `main` ഫംഗ്ഷനിൽ, ക്ലയന്റിനെ കണക്റ്റ് ചെയ്തശേഷം സെർവർ വിവരങ്ങൾ വായിച്ച് അതിലെ ചില സവിശേഷതകൾ പട്ടികപ്പെടുത്തുക. ഇവിടെ `initialize` ഹാൻഡ്‌ഷേക്ക് ഇല്ല; ഓരോ അഭ്യർത്ഥനയിലും അതിന്റേതായ പ്രോട്ടോക്കോൾ മെറ്റാഡാറ്റ ഉൾപ്പെടുന്നു.

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -4- സവിശേഷതകൾ വിളിക്കുക

സവിശേഷതകൾ വിളിക്കാൻ, ശരിയായ ആർഗ്യുമെന്റുകൾ നൽകുന്നുവെന്നും ചില സന്ദർഭങ്ങളിൽ വിളിക്കേണ്ടതിന്റെ പേര് നൽകുന്നുവെന്നും ഉറപ്പാക്കണം.

#### TypeScript

അഭിവാദ്യം വായിക്കുക, റിവ്യൂ പ്രോംപ്റ്റ് നേടുക, കൂട്ടിച്ചേർക്കൽ നടത്തുക:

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

മുകളിലെ കോഡിൽ നമ്മൾ ചെയ്തത്:

- എന്ന പേരിലുള്ള ഒരു ഉറവിടം വിളിച്ചു `greeting` ഉപയോഗിച്ച് `read_resource`.
- എന്ന പേരിലുള്ള ഒരു ടൂൾ പ്രവർത്തിപ്പിച്ചു `add` ഉപയോഗിച്ച് `call_tool`.

#### .NET

1. ഒരു ടൂൾ വിളിക്കാനുള്ള കോഡ് ചേർക്കാം:

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. ഫലം അച്ചടിക്കുന്നതിന്, അത് കൈകാര്യം ചെയ്യാനുള്ള കോഡ് ഇതാ:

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

മുകളിലെ കോഡിൽ നമ്മൾ ചെയ്തത്:

- ആധുനിക SDK-യുടെ `client.tool(...).arguments(...).call()` ബിൽഡർ ഉപയോഗിച്ച് കാൽക്കുലേറ്റർ ടൂളുകൾ വിളിച്ചു.
- ഓരോ ടൂൾ കോളിലും ടൂളിന്റെ പേരും ആ ടൂളിന് ആവശ്യമായ ആർഗ്യുമെന്റുകളുടെ `Map` ഒരു വസ്തുവും ഉൾപ്പെടുന്നു.
- സെർവർ ടൂളുകൾക്ക് പ്രത്യേക പാരാമീറ്റർ പേരുകളാണ് വേണ്ടത് (ഗണിത പ്രവർത്തനങ്ങൾക്ക് "a", "b" എന്നിവപോലെ).
- ഫലങ്ങൾ `CallToolResult` സെർവറിൽനിന്നുള്ള പ്രതികരണം ഉൾക്കൊള്ളുന്ന ഒബ്ജക്റ്റുകളായി നൽകുന്നു.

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

### -5- ക്ലയന്റ് പ്രവർത്തിപ്പിക്കുക

ക്ലയന്റ് പ്രവർത്തിപ്പിക്കാൻ, ടെർമിനലിൽ താഴെപ്പറയുന്ന കമാൻഡ് നൽകുക:

#### TypeScript

ഇതിൽ നിന്ന് `solution/typescript`, പ്രവർത്തിപ്പിക്കുക:

```sh
npm ci
npm run build
npm run client
```

ക്ലയന്റ് അതിന്റെ സഹോദര `build/index.js` സെർവർ ആരംഭിക്കുന്നു; സെർവറിനായി വേറൊരു ടെർമിനൽ ആവശ്യമില്ല.

#### Python

ഇതിൽ നിന്ന് `solution/python`, അതിന്റെ
[സജ്ജീകരണ നിർദ്ദേശങ്ങൾ](./solution/python/README.md)പിന്തുടർന്ന്, പ്രവർത്തിപ്പിക്കുക:

```sh
python client.py
```

#### .NET

സഹോദര [സെർവർ പ്രോജക്റ്റ്](./solution/server/README.md)ബിൽഡ് ചെയ്തശേഷം, പ്രവർത്തിപ്പിക്കുക
ൽ നിന്ന് ക്ലയന്റിനെ `solution/dotnet`:

```sh
dotnet run
```

#### Java

ആദ്യം, MCP സെർവർ പ്രവർത്തിക്കുന്നത് ഉറപ്പാക്കുക `http://localhost:8080`. തുടർന്ന് ക്ലയന്റ് പ്രവർത്തിപ്പിക്കുക:

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

പകരമായി, പരിഹാര ഫോൾഡറിൽ നൽകിയിരിക്കുന്ന പൂർണ്ണ ക്ലയന്റ് പ്രോജക്റ്റ് പ്രവർത്തിപ്പിക്കാം `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

ഇതിൽ നിന്ന് `solution/rust`,
[Rust സജ്ജീകരണ ഗൈഡ്](./solution/rust/README.md)പിന്തുടർന്ന്, പ്രവർത്തിപ്പിക്കുക:

```bash
cargo fmt
cargo run
```

## അസൈൻമെന്റ്

ഈ അസൈൻമെന്റിൽ, ക്ലയന്റ് സൃഷ്ടിക്കുന്നതിൽ പഠിച്ച കാര്യങ്ങൾ ഉപയോഗിച്ച് സ്വന്തമായി ഒരു ക്ലയന്റ് സൃഷ്ടിക്കും.

ക്ലയന്റ് കോഡ് വഴി വിളിക്കാവുന്ന ഒരു സെർവർ ഇതാ. അതിനെ കൂടുതൽ രസകരമാക്കാൻ സെർവറിൽ കൂടുതൽ സവിശേഷതകൾ ചേർക്കാനാകുമോ എന്ന് നോക്കൂ.

### TypeScript

അസൈൻമെന്റിനായി ഈ നിലവിലെ സെർവർ ഉപയോഗിക്കുക. മറ്റൊരു ടൂൾ ചേർത്ത്, പിൻ ചെയ്ത ക്ലയന്റിനെ അത് വിളിക്കത്തക്കവിധം വിപുലീകരിക്കുക:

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

ചേർക്കുന്നതിനുള്ള ഔദ്യോഗിക ഉദാഹരണങ്ങൾ കാണുക [പ്രോംപ്റ്റുകളും](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) കൂടാതെ [ഉറവിടങ്ങളും](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

കൂടാതെ, എങ്ങനെ വിളിക്കാമെന്ന് ഈ ലിങ്കിലും പരിശോധിക്കുക [പ്രോംപ്റ്റുകളും ഉറവിടങ്ങളും](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

യിലെ [മുമ്പത്തെ വിഭാഗത്തിൽ](../../../../03-GettingStarted/01-first-server), Rust ഉപയോഗിച്ച് ലളിതമായ MCP സെർവർ എങ്ങനെ സൃഷ്ടിക്കാമെന്ന് പഠിച്ചു. അതിൽത്തന്നെ തുടർന്നുപണിയാം, അല്ലെങ്കിൽ Rust അടിസ്ഥാനമാക്കിയുള്ള കൂടുതൽ MCP സെർവർ ഉദാഹരണങ്ങൾക്കായി ഈ ലിങ്ക് പരിശോധിക്കാം: [MCP സെർവർ ഉദാഹരണങ്ങൾ](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## പരിഹാരം

ഈ **പരിഹാര ഫോൾഡറിൽ** ഓരോ ഭാഷയ്ക്കുമുള്ള ക്ലയന്റുകളുണ്ട്. ചിലത് ഒരു
പ്രാദേശിക സെർവർ ആരംഭിക്കുമ്പോൾ, Java ക്ലയന്റ് വേറെയായി പ്രവർത്തിക്കുന്ന സെർവറുമായി ബന്ധിപ്പിക്കുന്നു.
ശേഷികളും സജ്ജീകരണവും വ്യത്യസ്തമാണ്; നിങ്ങളുടെ ഭാഷയ്ക്കുള്ള README പിന്തുടരുക.

### 📁 പരിഹാരത്തിന്റെ ഘടന

ഭാഷ തിരഞ്ഞെടുക്കാൻ [പരിഹാരങ്ങളുടെ സൂചിക](./solution/README.md)ഉപയോഗിക്കുക. ഓരോ പരിഹാരത്തിനും അതിന്റേതായ
പ്രോജക്റ്റ് ഫയലുകളും സജ്ജീകരണ ഗൈഡുമുണ്ട്. ഈ `solution/server` ഡയറക്ടറിയിൽ
ഒരു അധിക .NET സെർവർ അടങ്ങിയിരിക്കുന്നു.

### 🚀 ഓരോ പരിഹാരത്തിലുമുള്ളത്

ഓരോ ഭാഷയ്ക്കുമുള്ള പരിഹാരത്തിൽ ഒരു പ്രോജക്റ്റോ സ്ക്രിപ്റ്റോ, ഒരു README-യോ ഉൾപ്പെടുന്നു
; അതിൽ സജ്ജീകരണവും പ്രവർത്തിപ്പിക്കാനുള്ള നിർദ്ദേശങ്ങളുമുണ്ട്.

### 📖 പരിഹാരങ്ങൾ ഉപയോഗിക്കൽ

ആശ്രിതത്വങ്ങൾ ഇൻസ്റ്റാൾ ചെയ്യാനും ബിൽഡ് ചെയ്ത് പ്രവർത്തിപ്പിക്കാനും, തിരഞ്ഞെടുത്ത ഭാഷയുടെ README
പിന്തുടരുക. **TypeScript ഉദാഹരണ ഔട്ട്പുട്ടിൽ** ഒരു പ്രോംപ്റ്റ് ഒബ്ജക്റ്റും ഒരു അഭിവാദ്യവും ഉൾപ്പെടുന്നു.
ടെംപ്ലേറ്റ്, റിസോഴ്‌സ് ടെക്സ്റ്റ്, ഒരു ടൂൾ ഫലം എന്നിവ. ഉദാഹരണത്തിന്:

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

പൂർണ്ണമായ ഡോക്യുമെന്റേഷനും ഘട്ടംഘട്ടമായ നിർദ്ദേശങ്ങൾക്കും, കാണുക: **[📖 പരിഹാര ഡോക്യുമെന്റേഷൻ](./solution/README.md)**

## 🎯 സമ്പൂർണ്ണ ഉദാഹരണങ്ങൾ

ഈ സ്വതന്ത്ര ഉദാഹരണങ്ങൾ വിവിധ ക്ലയന്റ് പ്രവർത്തനങ്ങൾ വ്യക്തമാക്കുന്നു. ഇവ
എല്ലാം ഒരേ സവിശേഷതകൾ നടപ്പിലാക്കുകയോ ഒരേ ട്രാൻസ്പോർട്ട് ഉപയോഗിക്കുകയോ ചെയ്യുന്നില്ല.

### ലഭ്യമായ സമ്പൂർണ്ണ ഉദാഹരണങ്ങൾ

| ഭാഷ | ഫയൽ | വിവരണം |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | Streamable HTTP ഉപയോഗിക്കുന്ന Java ക്ലയന്റ് |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | പൂർണ്ണമായ C# ഓട്ടോമാറ്റിക് സെർവർ ആരംഭിക്കലോടുകൂടിയ stdio ട്രാൻസ്പോർട്ട് ഉപയോഗിക്കുന്ന ക്ലയന്റ് |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | ടൂളുകൾ, ഒരു റിസോഴ്‌സ്, ഒരു പ്രോംപ്റ്റ് എന്നിവ കാണിക്കുന്ന TypeScript ക്ലയന്റ് |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | ലഭ്യമായ എല്ലാ ടൂളുകളും പട്ടികപ്പെടുത്താൻ പേജിനേഷൻ കർസറുകൾ പിന്തുടരുന്ന അസിങ്ക്രണസ് Python ക്ലയന്റ് |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | അസിങ്ക്രണസ് പ്രവർത്തനങ്ങൾക്കായി Tokio ഉപയോഗിക്കുന്ന നിലവിലെ Rust ക്ലയന്റ് |

**ഇതിന് പകരമായി വന്നത്:** ഡ്യൂപ്ലിക്കേറ്റ് Rust ലിസ്റ്റിംഗ് നീക്കം ചെയ്തു, കാരണം അതിൽ ഉപയോഗിച്ചിരുന്നത്
ലെഗസി ലൈഫ്‌സൈക്കിളും നിലവിലില്ലാത്ത സഹോദര സെർവർ പാതയുമായിരുന്നു. പ്രവർത്തിപ്പിക്കാവുന്ന
[Rust പരിഹാരം](./solution/rust/README.md), ആണ് ആധുനിക ഡിസ്കവറി തിരഞ്ഞെടുക്കുന്നത്.
നീക്കം ചെയ്ത ഹാൻഡ്‌ഷേക്കിനെക്കുറിച്ച് [2026-07-28-ലെ മാറ്റങ്ങളുടെ രേഖ](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
കാണുക.

### സമ്പൂർണ്ണ ഉദാഹരണങ്ങളോടെ ആരംഭിക്കൽ

1. **നിങ്ങൾക്ക് ഇഷ്ടമുള്ള ഭാഷ** മുകളിലെ പട്ടികയിൽ നിന്ന് തിരഞ്ഞെടുക്കുക
2. **സമ്പൂർണ്ണ ഉദാഹരണ ഫയൽ** പൂർണ്ണമായ നടപ്പാക്കൽ മനസ്സിലാക്കാൻ പരിശോധിക്കുക
3. **ഉദാഹരണം പ്രവർത്തിപ്പിക്കുക** ഉപയോഗിച്ച് [`complete_examples.md`](./complete_examples.md)
   അല്ലെങ്കിൽ Rust പരിഹാര മാർഗ്ഗനിർദ്ദേശം
4. **മാറ്റം വരുത്തി വികസിപ്പിക്കുക** നിങ്ങളുടെ നിർദ്ദിഷ്ട ഉപയോഗസാഹചര്യത്തിനായി ഉദാഹരണം

ഈ ഉദാഹരണങ്ങൾ പ്രവർത്തിപ്പിക്കുന്നതും ഇഷ്ടാനുസൃതമാക്കുന്നതും സംബന്ധിച്ച വിശദമായ ഡോക്യുമെന്റേഷനായി, കാണുക: **[📖 സമ്പൂർണ്ണ ഉദാഹരണങ്ങളുടെ ഡോക്യുമെന്റേഷൻ](./complete_examples.md)**

### 💡 പരിഹാരങ്ങളും സമ്പൂർണ്ണ ഉദാഹരണങ്ങളും

| **പരിഹാര ഫോൾഡർ** | **സമ്പൂർണ്ണ ഉദാഹരണങ്ങൾ** |
|--------------------|--------------------- |
| ബിൽഡ് ഫയലുകളുള്ള പൂർണ്ണ പ്രോജക്റ്റ് ഘടന | ഒറ്റ ഫയലിലുള്ള നടപ്പാക്കലുകൾ |
| ആശ്രിതങ്ങളോടെ പ്രവർത്തിപ്പിക്കാൻ തയ്യാറായത് | കേന്ദ്രീകൃത കോഡ് ഉദാഹരണങ്ങൾ |
| ഭാഷാ-നിർദ്ദിഷ്ട പ്രോജക്റ്റ് | പഠനത്തിനുള്ള റഫറൻസ് |
| ഭാഷാ-നിർദ്ദിഷ്ട ടൂളുകൾ | ഭാഷകൾ തമ്മിലുള്ള താരതമ്യം |

രണ്ട് രീതികളും പ്രയോജനകരമാണ് — ഉപയോഗിക്കുക **പരിഹാര ഫോൾഡർ** പൂർണ്ണ പ്രോജക്റ്റുകൾക്കായും **സമ്പൂർണ്ണ ഉദാഹരണങ്ങൾ** പഠനത്തിനും റഫറൻസിനുമായി.

## പ്രധാന കാര്യങ്ങൾ

ക്ലയന്റുകളെക്കുറിച്ച് ഈ അധ്യായത്തിൽ നിന്നുള്ള പ്രധാന കാര്യങ്ങൾ ഇവയാണ്:

- സെർവറിലെ സവിശേഷതകൾ കണ്ടെത്താനും അവ ഉപയോഗിക്കാനും ഇത് പ്രയോജനപ്പെടുത്താം.
- ക്ലയന്റ് സ്വയം ആരംഭിക്കുമ്പോൾ തന്നെ ഒരു സെർവർ ആരംഭിക്കാനും കഴിയും (ഈ അധ്യായത്തിലെന്നപോലെ,) എന്നാൽ ക്ലയന്റുകൾക്ക് ഇതിനകം പ്രവർത്തിക്കുന്ന സെർവറുകളിലേക്കും ബന്ധിപ്പിക്കാം.
- മുൻ അധ്യായത്തിൽ വിവരിച്ചതുപോലെ, Inspector പോലുള്ള ബദലുകൾക്കൊപ്പം സെർവറിന്റെ കഴിവുകൾ പരീക്ഷിച്ചുനോക്കാനുള്ള മികച്ച മാർഗമാണിത്.

## നിങ്ങളുടെ ധാരണ പരിശോധിക്കുക

ഒന്ന് വിളിക്കുന്നതിന് മുമ്പ് ടൂളുകൾ പട്ടികപ്പെടുത്തുന്നത് എന്തുകൊണ്ട്? പട്ടികയിൽ ക്ലയന്റിന് ഏതെല്ലാം ടൂളുകൾ
ലഭ്യമാണെന്നും ഓരോന്നിനും എന്ത് ഇൻപുട്ടാണ് വേണ്ടതെന്നും വ്യക്തമാകും.

## കൂടുതൽ വിഭവങ്ങൾ

- [MCP-യിൽ ക്ലയന്റുകൾ നിർമ്മിക്കൽ](https://modelcontextprotocol.io/quickstart/client)

## സാമ്പിളുകൾ

- [Java കാൽക്കുലേറ്റർ](../samples/java/calculator/README.md)
- [.NET കാൽക്കുലേറ്റർ](../../../../03-GettingStarted/samples/csharp)
- [JavaScript കാൽക്കുലേറ്റർ](../samples/javascript/README.md)
- [TypeScript കാൽക്കുലേറ്റർ](../samples/typescript/README.md)
- [Python കാൽക്കുലേറ്റർ](../../../../03-GettingStarted/samples/python)
- [Rust കാൽക്കുലേറ്റർ](../../../../03-GettingStarted/samples/rust)

## അടുത്തത് എന്ത്

- അടുത്തത്: [LLM ഉപയോഗിച്ച് ഒരു ക്ലയന്റ് സൃഷ്ടിക്കൽ](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->