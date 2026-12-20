# LLM ഉപയോഗിച്ച് ഒരു ക്ലയന്റ് സൃഷ്ടിക്കൽ

ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP സ്പെസിഫിക്കേഷൻ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**തലം:** തുടക്കക്കാർക്ക്. **കണക്കാക്കിയ സമയം:** 45–90 മിനിറ്റ്, സജ്ജീകരണവും
സേവനം ലഭ്യമാക്കാനുള്ള സമയവും ഒഴികെ. **മുൻവ്യവസ്ഥ:** [ഒരു ക്ലയന്റ് സൃഷ്ടിക്കുക](../02-client/README.md).
ചില ഉദാഹരണങ്ങൾക്ക് ബാഹ്യ മോഡൽ സേവനവും ക്രെഡൻഷ്യലുകളും ആവശ്യമാണ്.

**പഠനയാത്ര:** [മുമ്പത്തെത്: ഒരു ക്ലയന്റ് സൃഷ്ടിക്കുക](../02-client/README.md) |
[അടുത്തത്: VS Code](../04-vscode/README.md).

> [!NOTE]
> Java ക്ലയന്റ് ഉദാഹരണങ്ങൾ Streamable HTTP വഴി ഇവിടെ കണക്റ്റ് ചെയ്യുന്നു:
> `http://127.0.0.1:8080/mcp`. Java കാൽക്കുലേറ്റർ സെർവർ MCP നെഗോഷിയേറ്റ് ചെയ്യുന്നത്
> `2026-07-28` ലെഗസി ഫാൾബാക്ക് ഇല്ലാത്ത ആധുനിക കണ്ടെത്തൽ രീതിയിലൂടെയാണ്.

ഇതുവരെ, നിങ്ങൾ ഒരു സെർവറും അതിനെ നേരിട്ട് വിളിക്കുന്ന ഒരു ക്ലയന്റും സൃഷ്ടിച്ചു. ഈ
പാഠത്തിൽ, നിങ്ങൾ ഒരു വലിയ ഭാഷാ മോഡൽ (LLM) ക്ലയന്റിലേക്ക് ചേർക്കുന്നു. മോഡലിന്
സ്വാഭാവിക ഭാഷയിലുള്ള ഒരു അഭ്യർത്ഥന വ്യാഖ്യാനിച്ച് ഒരു MCP ടൂൾ നിർദ്ദേശിക്കാനാകും; തുടർന്ന് ക്ലയന്റ്
ആ ടൂൾ കോൾ സെർവറിലേക്ക് അയയ്ക്കുന്നു. പാർശ്വഫലങ്ങളുള്ള പ്രവർത്തനങ്ങൾ അനുവദിക്കുന്നതിന് മുമ്പ്
ടൂൾ കോളുകൾ പരിശോധിക്കുക. Python, TypeScript, .NET, Java, Rust
പരിഹാരങ്ങൾ അംഗീകാരം ആവശ്യപ്പെടുന്നു. ഈ പരിശീലനത്തിന് വിശ്വസനീയവും നാശകരമല്ലാത്തതുമായ ടൂളുകൾ മാത്രം ഉപയോഗിക്കുക.
താഴെയുള്ള പഠന കോഡ് ഭാഗങ്ങളിലെല്ലാം ഈ അംഗീകാര പരിശോധനകൾ ഉൾപ്പെടുത്തിയിട്ടില്ല;
സുരക്ഷാ പരിശോധനയില്ലാത്ത ഭാഗം പകർത്തുന്നതിനു പകരം ലിങ്ക് ചെയ്തിട്ടുള്ള സമ്പൂർണ പരിഹാരങ്ങൾ ഉപയോഗിക്കുക.
പ്രോംപ്റ്റുകൾ, ടൂൾ നിർവചനങ്ങൾ, ചില ഉദാഹരണങ്ങളിൽ ടൂൾ ഫലങ്ങൾ എന്നിവ
മോഡൽ ദാതാവിന് അയയ്ക്കുന്നു. സെൻസിറ്റീവ് ഡാറ്റ ഉപയോഗിക്കരുത്; ദാതാവിന്റെ നിബന്ധനകളും ചെലവുകളും പരിശോധിക്കുക.

## അവലോകനം

ഒരു ക്ലയന്റ് സെർവർ ടൂളുകൾ മോഡലിന് എങ്ങനെ ലഭ്യമാക്കുന്നുവെന്നും നിർദ്ദേശിക്കപ്പെട്ട
ടൂൾ കോൾ എങ്ങനെ കൈകാര്യം ചെയ്യുന്നുവെന്നും പഠിക്കുക.

## പഠന ലക്ഷ്യങ്ങൾ

ഈ പാഠത്തിന്റെ അവസാനം, നിങ്ങൾക്ക് ഇവ ചെയ്യാനാകും:

- LLM ഉപയോഗിച്ച് ഒരു ക്ലയന്റ് സൃഷ്ടിക്കുക.
- LLM ഉപയോഗിച്ച് ഒരു MCP സെർവറുമായി സുഗമമായി സംവദിക്കുക.
- ക്ലയന്റ് ഭാഗത്ത് അന്തിമ ഉപയോക്താവിന് മെച്ചപ്പെട്ട അനുഭവം നൽകുക.

## സമീപനം

ക്ലയന്റ് സെർവറുമായി സംവദിക്കുന്നത് ഇങ്ങനെയാണ്:

1. സെർവറിലേക്ക് കണക്റ്റ് ചെയ്ത് അതിന്റെ ടൂളുകളും അവയുടെ ഇൻപുട്ട് സ്കീമകളും പട്ടികപ്പെടുത്തുക.
1. ഉപയോക്തൃ അഭ്യർത്ഥനയും ടൂൾ നിർവചനങ്ങളും മോഡലിലേക്ക് അയയ്ക്കുക.
1. മോഡൽ ഒരു ടൂൾ കോൾ നിർദ്ദേശിച്ചാൽ, ആ കോൾ സെർവറിലേക്ക് അയയ്ക്കുക.
1. സെർവർ തിരികെ നൽകുന്ന ഫലം പരിശോധിക്കുക.

## പരിശീലനം: LLM ഉപയോഗിച്ച് ഒരു ക്ലയന്റ് സൃഷ്ടിക്കൽ

ഈ പരിശീലനത്തിൽ, നമ്മുടെ ക്ലയന്റിലേക്ക് ഒരു LLM ചേർക്കാൻ പഠിക്കും.
ഒരു ഭാഷ തിരഞ്ഞെടുത്ത് ഡിപൻഡൻസികൾ,
കമാൻഡുകൾ, പ്രതീക്ഷിക്കുന്ന പെരുമാറ്റം, പ്രശ്നപരിഹാരം എന്നിവയ്ക്കായി അതിന്റെ ലിങ്ക് ചെയ്ത പരിഹാര ഗൈഡ് പിന്തുടരുക. കോഡ് ഭാഗങ്ങൾ
ഓരോ ഘട്ടവും വ്യക്തമാക്കുന്നു; അവയെല്ലാം സ്വതന്ത്ര പ്രോഗ്രാമുകളല്ല.

### നിങ്ങളുടെ മോഡൽ ദാതാവിനെ കോൺഫിഗർ ചെയ്യുക

TypeScript, .NET, Rust ഉദാഹരണങ്ങൾ Microsoft Foundry ഉപയോഗിക്കുന്നു.
[Python ഉദാഹരണം](./solution/python/README.md) OpenAI-ക്ക് അനുയോജ്യമായ ഒരു
ദാതാവിനെ ഉപയോഗിക്കുന്നു; താഴെയുള്ള Java ഉദാഹരണം MiniMax ഉപയോഗിക്കുന്നു. നിങ്ങൾ തിരഞ്ഞെടുത്ത ഭാഷയ്ക്ക്
ആവശ്യമായ ദാതാവിനെ മാത്രം കോൺഫിഗർ ചെയ്യുക.

TypeScript, .NET അല്ലെങ്കിൽ Rust-നായി, ഒരു Microsoft Foundry റിസോഴ്സ് സൃഷ്ടിച്ച്,
ഇതുപോലുള്ള ഒരു സജീവ മോഡൽ വിന്യസിക്കുക: `gpt-5.1`, തുടർന്ന് ഈ എൻവയോൺമെന്റ് വേരിയബിളുകൾ സജ്ജമാക്കുക:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

API കോളുകളിൽ വിന്യാസത്തിന്റെ പേര് ഉപയോഗിക്കുക. അത് അടിസ്ഥാന മോഡലിന്റെ
പേരിൽ നിന്ന് വ്യത്യസ്തമായിരിക്കാം. ഒരു മോഡൽ തിരഞ്ഞെടുക്കുന്നതിന് മുമ്പ്
[Microsoft Foundry മോഡൽ വിരമിക്കൽ ഷെഡ്യൂൾ](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
പരിശോധിക്കുക.

GitHub Models 2026 ജൂലൈ 30-ന് വിരമിച്ചു.

### -1- സെർവറിലേക്ക് കണക്റ്റ് ചെയ്യുക

ആദ്യം നമ്മുടെ ക്ലയന്റ് സൃഷ്ടിക്കാം:

#### TypeScript

Node.js 26.14.0-നൊപ്പം [പ്രവർത്തിപ്പിക്കാവുന്ന TypeScript പരിഹാരം](solution/typescript/README.md) ഉപയോഗിക്കുക. അത് `@modelcontextprotocol/client@2.4.0` ഉപയോഗിക്കുകയും ആധുനിക കണ്ടെത്തൽ രീതി സ്ഥിരപ്പെടുത്തുകയും ചെയ്യുന്നു:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

ഡിപൻഡൻസികൾ ഇൻസ്റ്റാൾ ചെയ്യാനും [Python പരിഹാര ഗൈഡ്](./solution/python/README.md) ഉപയോഗിക്കുക;
ദാതാവിനെ കോൺഫിഗർ ചെയ്ത് സമ്പൂർണ ക്ലയന്റ് പ്രവർത്തിപ്പിക്കുക.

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

മുമ്പത്തെ കോഡിൽ നമ്മൾ:

- MCP-ക്ക് ആവശ്യമായ ലൈബ്രറികൾ ഇംപോർട്ട് ചെയ്തു
- ഒരു ക്ലയന്റ് സൃഷ്ടിച്ചു

#### .NET

ഉദാഹരണം പ്രവർത്തിപ്പിക്കുന്നതിന് മുമ്പ് [.NET പരിഹാര ഗൈഡ്](./solution/dotnet/README.md) ഉപയോഗിച്ച്
സെർവറും ക്ലയന്റും ബിൽഡ് ചെയ്യുക.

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

ഇതിൽ വിവരിച്ചിരിക്കുന്നതുപോലെ കാൽക്കുലേറ്റർ സെർവർ ആരംഭിക്കുക:
[Java പരിഹാര ഗൈഡ്](./solution/java/README.md).

ആദ്യം, LangChain4j ഡിപൻഡൻസികൾ നിങ്ങളുടെ `pom.xml` ഫയലിലേക്ക് ചേർക്കണം. MCP സംയോജനവും OpenAI-ക്ക് അനുയോജ്യമായ MiniMax API-യും പ്രവർത്തനക്ഷമമാക്കാൻ ഈ ഡിപൻഡൻസികൾ ചേർക്കുക:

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

നിങ്ങളുടെ MiniMax API കീയും, ആവശ്യമെങ്കിൽ എൻഡ്‌പോയിന്റും മോഡലും സജ്ജമാക്കുക.
ഡിഫോൾട്ട് മോഡൽ `MiniMax-M3.1-Flash`ആണ്; മറ്റേ `MiniMax-M3` നിലവിലെ മോഡലിനായി
ഉപയോഗിക്കുക. വ്യക്തമായി നൽകിയ ലെഗസി അല്ലെങ്കിൽ കസ്റ്റം `MINIMAX_MODEL_ID` മൂല്യങ്ങൾ മാറ്റമില്ലാതെ
കൈമാറുന്നു; ലഭ്യത നിങ്ങളുടെ എൻഡ്‌പോയിന്റിനെ ആശ്രയിച്ചിരിക്കുന്നു. എങ്കിൽ `OPENAI_BASE_URL`
സജ്ജമാക്കിയിട്ടില്ലെങ്കിൽ, `MINIMAX_REGION` പിന്തുണയ്ക്കുന്നത് `global_en` കൂടാതെ `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

പകരം മേഖല അനുസരിച്ച് എൻഡ്‌പോയിന്റ് തിരഞ്ഞെടുക്കാൻ, ഇത് ഒഴിവാക്കുക: `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

തുടർന്ന് നിങ്ങളുടെ Java ക്ലയന്റ് ക്ലാസ് സൃഷ്ടിക്കുക:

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

മുമ്പത്തെ കോഡിൽ നമ്മൾ:

- **LangChain4j ഡിപൻഡൻസികൾ ചേർത്തു**: MCP സംയോജനത്തിനും OpenAI-ക്ക് അനുയോജ്യമായ MiniMax API-ക്കും ആവശ്യമാണ്
- **LangChain4j ലൈബ്രറികൾ ഇംപോർട്ട് ചെയ്തു**: MCP സംയോജനത്തിനും OpenAI ചാറ്റ് മോഡൽ പ്രവർത്തനത്തിനും വേണ്ടി
- **ഇത് സൃഷ്ടിച്ചു: `ChatModel`**: നിങ്ങളുടെ MiniMax API കീ, എൻഡ്‌പോയിന്റ്, പിന്തുണയുള്ള മോഡൽ ID എന്നിവ ഉപയോഗിച്ച് MiniMax ഉപയോഗിക്കാൻ കോൺഫിഗർ ചെയ്തു
- **HTTP ട്രാൻസ്പോർട്ട് സജ്ജമാക്കി**: Streamable HTTP ഉപയോഗിച്ച് MCP സെർവറിലേക്ക് ഇവിടെ `http://127.0.0.1:8080/mcp` കണക്റ്റ് ചെയ്യുക.
- **ഒരു MCP ക്ലയന്റ് സൃഷ്ടിച്ചു**: അത് സെർവറുമായുള്ള ആശയവിനിമയം കൈകാര്യം ചെയ്യും
- **LangChain4j-യുടെ ബിൽറ്റ്-ഇൻ MCP പിന്തുണ ഉപയോഗിച്ചു**: ഇത് LLM-കളും MCP സെർവറുകളും തമ്മിലുള്ള സംയോജനം ലളിതമാക്കുന്നു

#### Rust

റിപ്പോസിറ്ററിയിലുള്ള [Rust പരിഹാരം](./solution/rust/README.md) ഇതിനെ
[first-server Rust സാംപിൾ](../01-first-server/solution/rust/README.md) ഒരു
ചൈൽഡ് പ്രോസസായി ആരംഭിക്കുന്നു. അതിന്റെ പ്രോജക്റ്റിൽ ഈ ഡിപൻഡൻസികൾ ഇതിനകം ഉൾപ്പെടുന്നു:

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> OpenAI-ക്കായി ഔദ്യോഗിക Rust ലൈബ്രറിയില്ല; എങ്കിലും, `async-openai` ക്രേറ്റ് സാധാരണയായി ഉപയോഗിക്കുന്ന ഒരു [കമ്മ്യൂണിറ്റി പരിപാലിക്കുന്ന ലൈബ്രറിയാണ്](https://docs.rs/async-openai/latest/async_openai/) .

ഈ ഫയൽ തുറന്ന്: `src/main.rs` അതിലെ ഉള്ളടക്കത്തിനു പകരം താഴെയുള്ള കോഡ് ചേർക്കുക:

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

ഈ കോഡ് ഒരു MCP സെർവറിലേക്കും LLM ഇടപെടലുകൾക്കായുള്ള
Microsoft Foundry മോഡൽ വിന്യാസത്തിലേക്കും കണക്റ്റ് ചെയ്യുന്ന Rust ആപ്ലിക്കേഷൻ സജ്ജമാക്കുന്നു.

> [!IMPORTANT]
> സജ്ജമാക്കുക: `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`, കൂടാതെ
> `AZURE_OPENAI_DEPLOYMENT` ആപ്ലിക്കേഷൻ പ്രവർത്തിപ്പിക്കുന്നതിന് മുമ്പ്.

നന്നായി, അടുത്ത ഘട്ടത്തിൽ സെർവറിന്റെ കഴിവുകൾ പട്ടികപ്പെടുത്താം.

### -2- സെർവറിന്റെ കഴിവുകൾ പട്ടികപ്പെടുത്തുക

ഇപ്പോൾ നമുക്ക് സെർവറിലേക്ക് കണക്റ്റ് ചെയ്ത് അതിന്റെ കഴിവുകൾ ചോദിക്കാം:

#### TypeScript

സമ്പൂർണ ടൂൾ സ്കീമകൾ വീണ്ടെടുക്കുക. അവയുടെ ഇതു മാത്രം `properties` മോഡലിലേക്ക് അയയ്ക്കരുത്:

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

നമ്മൾ ചേർത്തത് ഇതാണ്:

- റിസോഴ്സുകളും ടൂളുകളും പട്ടികപ്പെടുത്തി പ്രിന്റ് ചെയ്തു. ടൂളുകൾക്കായി നമ്മൾ ഇതും പട്ടികപ്പെടുത്തുന്നു: `input_schema` (ടൂളിന്റെ `inputSchema` MCP പ്രോട്ടോക്കോളിലുള്ള) ഇത് പിന്നീട് ഉപയോഗിക്കും.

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

മുമ്പത്തെ കോഡിൽ നമ്മൾ:

- MCP സെർവറിൽ ലഭ്യമായ ടൂളുകൾ പട്ടികപ്പെടുത്തി
- ഓരോ ടൂളിന്റെയും പേര്, വിവരണം, സ്കീമ എന്നിവ പട്ടികപ്പെടുത്തി. സ്കീമ ഉടൻ തന്നെ ടൂളുകൾ വിളിക്കാൻ ഉപയോഗിക്കും.

#### Java

ഈ പഠന കോഡ് ഭാഗം അംഗീകാരം ആവശ്യപ്പെടുന്നില്ല.
[Java പരിഹാരം](./solution/java/README.md) മോഡൽ നിർദ്ദേശിച്ച ടൂൾ പ്രവർത്തിപ്പിക്കുന്നതിന് മുമ്പ്
അംഗീകാരം ആവശ്യമായി വരത്തക്കവിധം ദാതാവിനെ പൊതിയുന്നു.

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

മുമ്പത്തെ കോഡിൽ നമ്മൾ:

- ഇത് സൃഷ്ടിച്ചു: `McpToolProvider` ഇത് MCP സെർവറിൽ നിന്നുള്ള എല്ലാ ടൂളുകളും സ്വയമേവ കണ്ടെത്തി രജിസ്റ്റർ ചെയ്യുന്നു
- MCP ടൂൾ സ്കീമകളും LangChain4j-യുടെ ടൂൾ ഫോർമാറ്റും തമ്മിലുള്ള പരിവർത്തനം ടൂൾ ദാതാവ് ആന്തരികമായി കൈകാര്യം ചെയ്യുന്നു
- ഈ സമീപനം ടൂളുകൾ സ്വമേധയാ പട്ടികപ്പെടുത്തുകയും പരിവർത്തനം ചെയ്യുകയും ചെയ്യേണ്ട ആവശ്യം ഒഴിവാക്കുന്നു

#### Rust

MCP സെർവറിൽ നിന്ന് ടൂളുകൾ വീണ്ടെടുക്കുന്നത് `list_tools` മെഥഡ് ഉപയോഗിച്ചാണ്. നിങ്ങളുടെ `main` ഫങ്ഷനിൽ, MCP ക്ലയന്റ് സജ്ജമാക്കിയ ശേഷം, താഴെയുള്ള കോഡ് ചേർക്കുക:

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -3- സെർവർ കഴിവുകളെ LLM ടൂളുകളാക്കി പരിവർത്തനം ചെയ്യുക

സെർവറിന്റെ കഴിവുകൾ പട്ടികപ്പെടുത്തിയ ശേഷമുള്ള ഘട്ടം അവയെ LLM-ന് മനസ്സിലാകുന്ന ഫോർമാറ്റിലേക്ക് പരിവർത്തനം ചെയ്യുകയാണ്. അതിനുശേഷം ഈ കഴിവുകൾ നമ്മുടെ LLM-ന് ടൂളുകളായി നൽകാം.

#### TypeScript

സമ്പൂർണ MCP `inputSchema` മോഡൽ ഫങ്ഷന്റെ `parameters`ആയി കൈമാറുക. നിലനിർത്തുക: `type`, `properties`, `required`, കൂടാതെ നെസ്റ്റഡ് നിയന്ത്രണങ്ങളും മാറ്റമില്ലാതെ:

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

1. ആദ്യം, താഴെയുള്ള കൺവെർട്ടർ ഫങ്ഷൻ സൃഷ്ടിക്കാം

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

    മുകളിലുള്ള ഫങ്ഷനിൽ `convert_to_llm_tools` നമ്മൾ ഒരു MCP ടൂൾ പ്രതികരണം എടുത്ത് LLM-ന് മനസ്സിലാകുന്ന ഫോർമാറ്റിലേക്ക് പരിവർത്തനം ചെയ്യുന്നു.

2. അടുത്തതായി, ഈ ഫങ്ഷൻ ഉപയോഗിക്കുന്നതിന് നമ്മുടെ ക്ലയന്റ് കോഡ് ഇങ്ങനെ പുതുക്കാം:

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    ഇവിടെ, നമ്മൾ ഇതിലേക്ക് ഒരു കോൾ ചേർക്കുന്നു: `convert_to_llm_tool` ഇത് MCP ടൂൾ പ്രതികരണത്തെ പിന്നീട് LLM-ന് നൽകാവുന്ന രൂപത്തിലേക്ക് പരിവർത്തനം ചെയ്യുന്നു.

#### .NET

1. MCP ടൂൾ പ്രതികരണത്തെ LLM-ന് മനസ്സിലാകുന്ന രൂപത്തിലേക്ക് പരിവർത്തനം ചെയ്യാൻ കോഡ് ചേർക്കാം

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

മുമ്പത്തെ കോഡിൽ നമ്മൾ:

- ഒരു ഫങ്ഷൻ സൃഷ്ടിച്ചു: `ConvertFrom` ഇത് പേര്, വിവരണം, ഇൻപുട്ട് സ്കീമ എന്നിവ സ്വീകരിക്കുന്നു.
- ഒരു OpenAI `ChatTool` MCP ടൂളിന്റെ JSON സ്കീമയിൽ നിന്ന് സൃഷ്ടിച്ചു.

2. മുകളിലുള്ള ഈ ഫങ്ഷൻ പ്രയോജനപ്പെടുത്താൻ നിലവിലുള്ള ചില കോഡ് എങ്ങനെ പുതുക്കാമെന്ന് നോക്കാം:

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

മുമ്പത്തെ കോഡിൽ നമ്മൾ:

- MCP ടൂൾ പ്രതികരണത്തെ ഒരു LLM ടൂളാക്കി പരിവർത്തനം ചെയ്യാൻ ഫങ്ഷൻ പുതുക്കി. ചേർത്ത കോഡ് എടുത്തുകാണിക്കാം:

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

സമ്പൂർണ `Tool.JsonSchema` ഇതിലേക്ക് കൈമാറുക: `ConvertFrom`, ഇതുൾപ്പെടെ: `type`, `properties`, കൂടാതെ `required`. ഇതു മാത്രം കൈമാറിയാൽ `properties` വാലിഡേഷൻ നിയന്ത്രണങ്ങൾ നഷ്ടപ്പെടും. ലോക്കൽ മോഡൽ ഫിക്‌ചർ ഈ സമ്പൂർണ സ്കീമ പരിശോധിക്കുന്നു.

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

മുമ്പത്തെ കോഡിൽ നമ്മൾ:

- ഒരു ലളിതമായ `Bot` ഇന്റർഫേസ് സ്വാഭാവിക ഭാഷാ ഇടപെടലുകൾക്കായി നിർവചിച്ചു
- LangChain4j-യുടെ `AiServices` ഉപയോഗിച്ച് LLM-നെ MCP ടൂൾ ദാതാവുമായി സ്വയമേവ ബന്ധിപ്പിച്ചു
- ഫ്രെയിംവർക്ക് ടൂൾ സ്കീമ പരിവർത്തനവും ഫങ്ഷൻ കോളിങ്ങും പശ്ചാത്തലത്തിൽ സ്വയമേവ കൈകാര്യം ചെയ്യുന്നു
- ഈ സമീപനം ടൂളുകൾ സ്വമേധയാ പരിവർത്തനം ചെയ്യേണ്ട ആവശ്യം ഒഴിവാക്കുന്നു - MCP ടൂളുകളെ LLM-ന് അനുയോജ്യമായ ഫോർമാറ്റിലേക്ക് പരിവർത്തനം ചെയ്യുന്നതിലെ എല്ലാ സങ്കീർണതകളും LangChain4j കൈകാര്യം ചെയ്യുന്നു

#### Rust

MCP ടൂൾ പ്രതികരണത്തെ LLM-ന് മനസ്സിലാകുന്ന ഫോർമാറ്റിലേക്ക് പരിവർത്തനം ചെയ്യാൻ, ടൂൾ പട്ടിക ഫോർമാറ്റ് ചെയ്യുന്ന ഒരു ഹെൽപ്പർ ഫങ്ഷൻ ചേർക്കും. നിങ്ങളുടെ `main.rs` ഫയലിൽ `main` ഫങ്ഷനു താഴെ ഇനിപ്പറയുന്ന കോഡ് ചേർക്കുക. LLM-ലേക്ക് അഭ്യർത്ഥനകൾ അയയ്ക്കുമ്പോൾ ഇത് വിളിക്കപ്പെടും:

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

നന്നായി, ഉപയോക്തൃ അഭ്യർത്ഥനകൾ കൈകാര്യം ചെയ്യാൻ നമ്മൾ ഇതുവരെ സജ്ജമായിട്ടില്ല, അതിനാൽ അത് അടുത്തതായി ചെയ്യാം.

### -4- ഉപയോക്തൃ പ്രോംപ്റ്റ് അഭ്യർത്ഥന കൈകാര്യം ചെയ്യുക

കോഡിന്റെ ഈ ഭാഗത്ത്, നമ്മൾ ഉപയോക്തൃ അഭ്യർത്ഥനകൾ കൈകാര്യം ചെയ്യും.

#### TypeScript

ഈ [TypeScript പരിഹാരം](./solution/typescript/README.md) മോഡൽ നൽകിയ ആർഗ്യുമെന്റുകൾ സാധൂകരിക്കുകയും
അവയ്ക്ക് അംഗീകാരം ആവശ്യപ്പെടുകയും ചെയ്യുന്നു. താഴെയുള്ള പഠന കോഡ് ഭാഗം
ടൂളുകളെ സ്വയമേവ വിളിക്കുന്നു; പാർശ്വഫലങ്ങളുള്ള ടൂളുകൾക്കൊപ്പം ഇത് ഉപയോഗിക്കരുത്. പ്രവർത്തിപ്പിക്കുക:
`npm test` ഒരു ലോക്കൽ മോഡൽ ഫിക്‌ചറിനായി; തത്സമയ Azure OpenAI കോളുകൾക്ക്
ക്രെഡൻഷ്യലുകൾ ആവശ്യമാണ്, അവ ഈ പരിശോധനയിൽ ഉൾപ്പെടുന്നില്ല.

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

1. ഒരു LLM വിളിക്കാൻ ആവശ്യമായ ചില ഇംപോർട്ടുകൾ ചേർക്കാം

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. അടുത്തതായി, LLM വിളിക്കുന്ന ഫങ്ഷൻ ചേർക്കാം. ഈ പഠന കോഡ് ഭാഗം
    കോളുകൾ സ്വയമേവ പ്രവർത്തിപ്പിക്കുന്നു;
    [Python പരിഹാരം](./solution/python/README.md) പകരം അംഗീകാരം ആവശ്യപ്പെടുന്നു.
    ഈ ഉദാഹരണം
    സജീവമായ `gpt-5.1` മോഡൽ ഉപയോഗിക്കുന്നു. നിങ്ങളുടെ ആപ്ലിക്കേഷനായി ഒരു മോഡൽ തിരഞ്ഞെടുക്കുമ്പോൾ
    [Microsoft Foundry മോഡൽ വിരമിക്കൽ ഷെഡ്യൂൾ](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    പരിശോധിക്കുക.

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

    മുമ്പത്തെ കോഡിൽ നമ്മൾ:

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. അവസാന ഘട്ടം, ഇനി നമ്മുടെ പ്രധാന കോഡ് പുതുക്കാം:

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    അത്രയേ ഉള്ളൂ, അതായിരുന്നു അവസാന ഘട്ടം. മുകളിലെ കോഡിൽ നമ്മൾ:

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

അംഗീകാരമില്ലാതെ നിർദ്ദേശിച്ച ടൂളുകൾ പ്രവർത്തിപ്പിക്കുന്ന പഠനത്തിനായുള്ള കോഡ് ഭാഗങ്ങളാണ് താഴെ കൊടുത്തിരിക്കുന്നത്.
ഉപയോഗിക്കുക [.NET പരിഹാരം](./solution/dotnet/README.md) നിർവഹിക്കുന്നതിന് മുമ്പ് അവലോകനം ചെയ്ത് അംഗീകരിക്കാൻ
ടൂളിന്റെ പേരും ആർഗ്യുമെന്റുകളും.

1. LLM പ്രോംപ്റ്റ് അഭ്യർത്ഥന നടത്തുന്നതിനുള്ള കുറച്ച് കോഡ് നോക്കാം:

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

    മുമ്പത്തെ കോഡിൽ നമ്മൾ:

    - Fetched tools from the MCP server, `var tools = await GetMcpTools()`.
    - Defined a user prompt `userMessage`.
    - Constructor an options object specifying model and tools.
    - Made a request towards the LLM.

2. ഒരു അവസാന ഘട്ടം കൂടി: ഒരു ഫംഗ്ഷൻ വിളിക്കണമെന്ന് LLM കരുതുന്നുണ്ടോ എന്ന് നോക്കാം:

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

    മുമ്പത്തെ കോഡിൽ നമ്മൾ:

    - Looped through a list of function calls.
    - For each tool call, parse out name and arguments and call the tool on the MCP server using the MCP client. Finally we print the results.

പൂർണ്ണമായ കോഡ് ഇതാ:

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

മുമ്പത്തെ കോഡിൽ നമ്മൾ:

- MCP സെർവർ ടൂളുകളുമായി സംവദിക്കാൻ ലളിതമായ സ്വാഭാവിക ഭാഷാ പ്രോംപ്റ്റുകൾ ഉപയോഗിച്ചു
- LangChain4j ഫ്രെയിംവർക്ക് സ്വയമേവ കൈകാര്യം ചെയ്യുന്നത്:
  - ആവശ്യമുള്ളപ്പോൾ ഉപയോക്തൃ പ്രോംപ്റ്റുകളെ ടൂൾ കോളുകളാക്കി മാറ്റുന്നത്
  - LLM-ന്റെ തീരുമാനത്തെ അടിസ്ഥാനമാക്കി അനുയോജ്യമായ MCP ടൂളുകൾ വിളിക്കുന്നത്
  - LLM-നും MCP സെർവറിനുമിടയിലെ സംഭാഷണ പ്രവാഹം കൈകാര്യം ചെയ്യുന്നത്
- ഈ `bot.chat()` രീതി MCP ടൂൾ നിർവഹണങ്ങളിൽ നിന്നുള്ള ഫലങ്ങൾ ഉൾപ്പെട്ടേക്കാവുന്ന സ്വാഭാവിക ഭാഷാ പ്രതികരണങ്ങൾ നൽകുന്നു
- ഈ സമീപനം സുഗമമായ ഉപയോക്തൃ അനുഭവം നൽകുന്നു; അടിസ്ഥാനത്തിലുള്ള MCP നടപ്പാക്കലിനെക്കുറിച്ച് ഉപയോക്താക്കൾക്ക് അറിയേണ്ടതില്ല

ഇന്റർഫേസ് ഉൾപ്പെടെയുള്ള പൂർണ്ണ ക്ലയന്റിനായി, കാണുക `Bot` ഇന്റർഫേസ്, കാണുക
[Java പരിഹാര ഗൈഡ്](./solution/java/README.md).

#### Rust

മിക്ക ജോലികളും നടക്കുന്നത് ഇവിടെയാണ്. പ്രാരംഭ ഉപയോക്തൃ പ്രോംപ്റ്റ് ഉപയോഗിച്ച് നമ്മൾ LLM-നെ വിളിക്കും; തുടർന്ന് ഏതെങ്കിലും ടൂളുകൾ വിളിക്കേണ്ടതുണ്ടോ എന്ന് പരിശോധിക്കാൻ പ്രതികരണം പ്രോസസ്സ് ചെയ്യും. അങ്ങനെയാണെങ്കിൽ, ആ ടൂളുകൾ വിളിച്ച് കൂടുതൽ ടൂൾ കോളുകൾ ആവശ്യമില്ലാതെയും അന്തിമ പ്രതികരണം ലഭിക്കുന്നതുവരെയും LLM-നുമായുള്ള സംഭാഷണം തുടരും.

അംഗീകാരമില്ലാതെ നിർദ്ദേശിച്ച ടൂളുകൾ പ്രവർത്തിപ്പിക്കുന്ന പഠനത്തിനായുള്ള കോഡ് ഭാഗമാണ് താഴെ കൊടുത്തിരിക്കുന്നത്.
ഉപയോഗിക്കുക [Rust പരിഹാരം](./solution/rust/README.md) നിർവഹിക്കുന്നതിന് മുമ്പ് അവലോകനം ചെയ്ത് അംഗീകരിക്കാൻ
ടൂളിന്റെ പേരും ആർഗ്യുമെന്റുകളും.

നമ്മൾ LLM-നെ ഒന്നിലധികം തവണ വിളിക്കും. അതിനാൽ, LLM കോൾ കൈകാര്യം ചെയ്യുന്ന ഒരു ഫംഗ്ഷൻ നിർവചിക്കാം. നിങ്ങളുടെ `main.rs` ഫയലിലേക്ക് ഈ ഫംഗ്ഷൻ ചേർക്കുക:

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

ഈ ഫംഗ്ഷൻ LLM ക്ലയന്റ്, സന്ദേശങ്ങളുടെ ഒരു പട്ടിക (ഉപയോക്തൃ പ്രോംപ്റ്റ് ഉൾപ്പെടെ), MCP സെർവറിൽ നിന്നുള്ള ടൂളുകൾ എന്നിവ സ്വീകരിച്ച് LLM-ലേക്ക് ഒരു അഭ്യർത്ഥന അയയ്ക്കുകയും പ്രതികരണം തിരികെ നൽകുകയും ചെയ്യുന്നു.

LLM-ൽ നിന്നുള്ള പ്രതികരണത്തിൽ ഒരു നിര ഉണ്ടായിരിക്കും `choices`. എന്തെങ്കിലും ഉണ്ടോ എന്ന് പരിശോധിക്കാൻ ഫലം പ്രോസസ്സ് ചെയ്യേണ്ടതുണ്ട് `tool_calls` ലഭ്യമാണ്. ആർഗ്യുമെന്റുകളോടെ ഒരു പ്രത്യേക ടൂൾ വിളിക്കണമെന്ന് LLM ആവശ്യപ്പെടുന്നുണ്ടോ എന്ന് ഇതിലൂടെ അറിയാം. പ്രതികരണം കൈകാര്യം ചെയ്യുന്ന ഒരു ഫംഗ്ഷൻ നിർവചിക്കാൻ, നിങ്ങളുടെ `main.rs` ഫയലിന്റെ അവസാനത്തിൽ താഴെപ്പറയുന്ന കോഡ് ചേർക്കുക:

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

എങ്കിൽ `tool_calls` ലഭ്യമാണെങ്കിൽ, അത് ടൂൾ വിവരങ്ങൾ വേർതിരിച്ചെടുക്കുകയും ടൂൾ അഭ്യർത്ഥനയുമായി MCP സെർവറിനെ വിളിക്കുകയും ഫലങ്ങൾ സംഭാഷണ സന്ദേശങ്ങളിലേക്ക് ചേർക്കുകയും ചെയ്യുന്നു. തുടർന്ന് LLM-നുമായുള്ള സംഭാഷണം തുടരുന്നു; അസിസ്റ്റന്റിന്റെ പ്രതികരണവും ടൂൾ കോൾ ഫലങ്ങളും ഉപയോഗിച്ച് സന്ദേശങ്ങൾ പുതുക്കപ്പെടുന്നു.

MCP കോളുകൾക്കായി LLM തിരികെ നൽകുന്ന ടൂൾ കോൾ വിവരങ്ങൾ വേർതിരിച്ചെടുക്കാൻ, കോൾ നടത്താൻ ആവശ്യമായതെല്ലാം എടുക്കുന്ന മറ്റൊരു ഹെൽപ്പർ ഫംഗ്ഷൻ ചേർക്കാം. നിങ്ങളുടെ `main.rs` ഫയലിന്റെ അവസാനത്തിൽ താഴെപ്പറയുന്ന കോഡ് ചേർക്കുക:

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

എല്ലാ ഭാഗങ്ങളും തയ്യാറായതിനാൽ, ഇനി പ്രാരംഭ ഉപയോക്തൃ പ്രോംപ്റ്റ് കൈകാര്യം ചെയ്ത് LLM-നെ വിളിക്കാം. നിങ്ങളുടെ `main` ഫംഗ്ഷനിൽ താഴെപ്പറയുന്ന കോഡ് ഉൾപ്പെടുത്തുക:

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

രണ്ട് സംഖ്യകളുടെ തുക ചോദിക്കുന്ന പ്രാരംഭ ഉപയോക്തൃ പ്രോംപ്റ്റ് ഉപയോഗിച്ച് ഇത് LLM-നെ സമീപിക്കുകയും, ടൂൾ കോളുകൾ ചലനാത്മകമായി കൈകാര്യം ചെയ്യുന്നതിനായി പ്രതികരണം പ്രോസസ്സ് ചെയ്യുകയും ചെയ്യും.

കൊള്ളാം, നിങ്ങൾ വിജയിച്ചു!!

## അസൈൻമെന്റ്

വ്യായാമത്തിലെ കോഡ് എടുത്ത് കൂടുതൽ ടൂളുകൾ ചേർത്ത് സെർവർ വികസിപ്പിക്കുക. തുടർന്ന് വ്യായാമത്തിലെന്നപോലെ LLM ഉള്ള ഒരു ക്ലയന്റ് സൃഷ്ടിച്ച്, വ്യത്യസ്ത പ്രോംപ്റ്റുകൾ ഉപയോഗിച്ച് പരീക്ഷിച്ച് സെർവറിലെ എല്ലാ ടൂളുകളും ചലനാത്മകമായി വിളിക്കപ്പെടുന്നുണ്ടെന്ന് ഉറപ്പാക്കുക. ഇങ്ങനെ ക്ലയന്റ് നിർമ്മിക്കുന്നത് ഉപയോക്താക്കൾക്ക് മികച്ച അനുഭവം നൽകും: കൃത്യമായ ക്ലയന്റ് കമാൻഡുകൾക്ക് പകരം പ്രോംപ്റ്റുകൾ ഉപയോഗിക്കാനാകും, കൂടാതെ MCP സെർവർ വിളിക്കപ്പെടുന്നുണ്ടെന്ന കാര്യം പോലും അവർക്കറിയേണ്ടതില്ല.

## പരിഹാരം

[പരിഹാരം](./solution/README.md)

## പ്രധാന കാര്യങ്ങൾ

- നിങ്ങളുടെ ക്ലയന്റിൽ LLM ചേർക്കുന്നത് MCP സെർവറുകളുമായി ഇടപഴകാൻ ഉപയോക്താക്കൾക്ക് മെച്ചപ്പെട്ട മാർഗം നൽകുന്നു.
- MCP സെർവറിന്റെ പ്രതികരണം LLM-ന് മനസ്സിലാകുന്ന തരത്തിലേക്ക് മാറ്റണം.

## നിങ്ങളുടെ അറിവ് പരിശോധിക്കുക

മോഡൽ MCP ടൂൾ നേരിട്ട് നിർവഹിക്കുന്നുണ്ടോ? ഇല്ല. ക്ലയന്റ്
മോഡലിന്റെ ടൂൾ തിരഞ്ഞെടുപ്പ് സ്വീകരിച്ച് സെർവറിനെ വിളിക്കുന്നു. ചില ക്ലയന്റുകൾ ഫലം
മോഡലിന് തിരികെ നൽകുന്നു; TypeScript, .NET ഉദാഹരണങ്ങൾ പകരം അത് പ്രിന്റ് ചെയ്യുന്നു.

## ഉദാഹരണങ്ങൾ

- [Java കാൽക്കുലേറ്റർ](../samples/java/calculator/README.md)
- [.NET കാൽക്കുലേറ്റർ](../../../../03-GettingStarted/samples/csharp)
- [JavaScript കാൽക്കുലേറ്റർ](../samples/javascript/README.md)
- [TypeScript കാൽക്കുലേറ്റർ](../samples/typescript/README.md)
- [Python കാൽക്കുലേറ്റർ](../../../../03-GettingStarted/samples/python)
- [Rust കാൽക്കുലേറ്റർ](../../../../03-GettingStarted/samples/rust)

## കൂടുതൽ വിഭവങ്ങൾ

## അടുത്തതായി എന്ത്?

- അടുത്തത്: [Visual Studio Code ഉപയോഗിച്ച് ഒരു സെർവർ ഉപയോഗിക്കൽ](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->