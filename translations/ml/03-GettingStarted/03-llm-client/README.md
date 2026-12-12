# LLM ഉപയോഗിച്ച് ഒരു ക്ലയന്റ് സൃഷ്ടിക്കൽ

ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**നില:** തുടക്കക്കാർ. **ആസൂത്രിത സമയം:** സജ്ജീകരണം ഒഴിവാക്കി 45–90 മിനിറ്റ്
യും സേവന പ്രൊവിഷനിംഗും. **മുൻവ്യവസ്ഥ:** [ഒരു ക്ലയന്റ് സൃഷ്ടിക്കുക](../02-client/README.md).
ചില ഉദാഹരണങ്ങൾക്ക് ഒരു ബാഹ്യ മോഡൽ സേവനവും ക്രെഡൻഷ്യലുകളും ആവശ്യമാണ്.

**പഠനപാത:** [മുൻപത്തെത്: ഒരു ക്ലയന്റ് സൃഷ്ടിക്കുക](../02-client/README.md) |
[അടുത്തത്: VS Code](../04-vscode/README.md).

> [!NOTE]
> Java ക്ലയന്റ് ഉദാഹരണങ്ങൾ Streamable HTTP വഴി ബന്ധിപ്പിക്കുന്നു
> `http://127.0.0.1:8080/mcp`. Java കാൽക്കുലേറ്റർ സെർവർ MCP നെഗോഷിയേറ്റ് ചെയ്യുന്നത്
> `2026-07-28` ലെഗസി ഫാൾബാക്ക് ഇല്ലാത്ത ആധുനിക ഡിസ്കവറി വഴിയാണ്.

ഇതുവരെ, നിങ്ങൾ ഒരു സെർവറും അതിനെ നേരിട്ട് വിളിക്കുന്ന ഒരു ക്ലയന്റും സൃഷ്ടിച്ചു. ഈ
പാഠത്തിൽ, നിങ്ങൾ ക്ലയന്റിലേക്ക് ഒരു വലിയ ഭാഷാ മോഡൽ (LLM) ചേർക്കുന്നു. മോഡലിന്
സ്വാഭാവിക ഭാഷയിലെ അഭ്യർത്ഥന മനസ്സിലാക്കി ഒരു MCP ടൂൾ നിർദ്ദേശിക്കാനാകും; തുടർന്ന് ക്ലയന്റ്
ആ ടൂൾ കോൾ സെർവറിലേക്ക് അയയ്ക്കുന്നു. പാർശ്വഫലങ്ങളുണ്ടാക്കുന്ന പ്രവർത്തനങ്ങൾ അനുവദിക്കുന്നതിന് മുമ്പ് ടൂൾ കോളുകൾ പരിശോധിക്കുക.
Python, TypeScript, .NET, Java, Rust സൊല്യൂഷനുകൾ അംഗീകാരം ചോദിക്കുന്നു.
ഈ അഭ്യാസത്തിനായി വിശ്വസനീയവും നാശമുണ്ടാക്കാത്തതുമായ ടൂളുകൾ മാത്രം ഉപയോഗിക്കുക.
താഴെയുള്ള പഠനത്തിനുള്ള കോഡ് ഭാഗങ്ങളിൽ ഈ അംഗീകാര പരിശോധനകളെല്ലാം ഉൾപ്പെട്ടിട്ടില്ല;
സംരക്ഷണമില്ലാത്ത കോഡ് ഭാഗം പകർത്തുന്നതിനുപകരം ലിങ്ക് ചെയ്തിരിക്കുന്ന പൂർണ്ണ സൊല്യൂഷനുകൾ ഉപയോഗിക്കുക.
പ്രോംപ്റ്റുകളും ടൂൾ നിർവചനങ്ങളും ചില ഉദാഹരണങ്ങളിൽ ടൂൾ ഫലങ്ങളും മോഡൽ ദാതാവിന് അയയ്ക്കപ്പെടും.
സെൻസിറ്റീവ് ഡാറ്റ ഉപയോഗിക്കരുത്; ദാതാവിന്റെ നിബന്ധനകളും ചെലവുകളും പരിശോധിക്കുക.

## അവലോകനം

ഒരു ക്ലയന്റ് സെർവറിലെ ടൂളുകൾ മോഡലിന് എങ്ങനെ ലഭ്യമാക്കുകയും നിർദ്ദേശിച്ച
ടൂൾ കോൾ കൈകാര്യം ചെയ്യുകയും ചെയ്യുന്നു എന്ന് പഠിക്കുക.

## പഠനലക്ഷ്യങ്ങൾ

ഈ പാഠം പൂർത്തിയാകുമ്പോൾ, നിങ്ങൾക്ക് ചെയ്യാനാകുക:

- LLM ഉപയോഗിച്ച് ഒരു ക്ലയന്റ് സൃഷ്ടിക്കുക.
- LLM ഉപയോഗിച്ച് MCP സെർവറുമായി തടസ്സമില്ലാതെ ഇടപെടുക.
- ക്ലയന്റ് വശത്ത് അന്തിമ ഉപയോക്താവിന് മികച്ച അനുഭവം നൽകുക.

## രീതി

ക്ലയന്റ് സെർവറുമായി ഇടപെടുന്നത് ഇങ്ങനെയാണ്:

1. സെർവറുമായി ബന്ധിപ്പിച്ച് അതിലെ ടൂളുകളും അവയുടെ ഇൻപുട്ട് സ്കീമകളും പട്ടികപ്പെടുത്തുക.
1. ഒരു ഉപയോക്തൃ അഭ്യർത്ഥനയും ടൂൾ നിർവചനങ്ങളും മോഡലിന് അയയ്ക്കുക.
1. മോഡൽ ഒരു ടൂൾ കോൾ നിർദ്ദേശിച്ചാൽ, ആ കോൾ സെർവറിലേക്ക് അയയ്ക്കുക.
1. സെർവർ മടക്കിനൽകിയ ഫലം പരിശോധിക്കുക.

## അഭ്യാസം: LLM ഉപയോഗിച്ച് ഒരു ക്ലയന്റ് സൃഷ്ടിക്കൽ

ഈ അഭ്യാസത്തിൽ, ഞങ്ങളുടെ ക്ലയന്റിലേക്ക് ഒരു LLM ചേർക്കാൻ പഠിക്കും.
ഒരു ഭാഷ തിരഞ്ഞെടുക്കുക; ഡിപെൻഡൻസികൾ,
കമാൻഡുകൾ, പ്രതീക്ഷിക്കുന്ന പെരുമാറ്റം, പ്രശ്നപരിഹാരം എന്നിവയ്ക്കായി അതിന്റെ ലിങ്ക് ചെയ്ത സൊല്യൂഷൻ ഗൈഡ് പിന്തുടരുക. കോഡ് ഭാഗങ്ങൾ
ഓരോ ഘട്ടവും വിശദീകരിക്കുന്നു; അവയെല്ലാം സ്വതന്ത്രമായി പ്രവർത്തിക്കുന്ന പ്രോഗ്രാമുകളല്ല.

### നിങ്ങളുടെ മോഡൽ ദാതാവിനെ ക്രമീകരിക്കുക

TypeScript, .NET, Rust ഉദാഹരണങ്ങൾ Microsoft Foundry ഉപയോഗിക്കുന്നു. ഇവിടെ
[Python ഉദാഹരണം](./solution/python/README.md) OpenAI-യുമായി പൊരുത്തപ്പെടുന്ന ഒരു
ദാതാവാണ് ഉപയോഗിക്കുന്നത്; താഴെയുള്ള Java ഉദാഹരണം MiniMax ഉപയോഗിക്കുന്നു. നിങ്ങൾ തിരഞ്ഞെടുത്ത ഭാഷയ്ക്ക് ആവശ്യമായ ദാതാവിനെ മാത്രം ക്രമീകരിക്കുക.
നിങ്ങൾ തിരഞ്ഞെടുത്ത ഭാഷയ്ക്ക് ആവശ്യമായ ദാതാവിനെ മാത്രം ക്രമീകരിക്കുക.

TypeScript, .NET അല്ലെങ്കിൽ Rust-നായി, ഒരു Microsoft Foundry റിസോഴ്‌സ് സൃഷ്ടിക്കുക,
ഇതുപോലുള്ള സജീവ മോഡൽ വിന്യസിക്കുക `gpt-5.1`, തുടർന്ന് ഈ പരിസ്ഥിതി വേരിയബിളുകൾ സജ്ജമാക്കുക:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

API കോളുകളിൽ വിന്യാസത്തിന്റെ പേര് ഉപയോഗിക്കുക. അത് അടിസ്ഥാന മോഡലിന്റെ പേരിൽ നിന്ന് വ്യത്യസ്തമായിരിക്കാം.
തിരഞ്ഞെടുക്കുന്നതിന് മുമ്പ് പരിശോധിക്കുക
[Microsoft Foundry മോഡൽ വിരമിക്കൽ ഷെഡ്യൂൾ](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
ഒരു മോഡൽ.

GitHub Models 2026 ജൂലൈ 30-ന് വിരമിച്ചു.

### -1- സെർവറുമായി ബന്ധിപ്പിക്കുക

ആദ്യം നമ്മുടെ ക്ലയന്റ് സൃഷ്ടിക്കാം:

#### TypeScript

ഉപയോഗിക്കുക [പ്രവർത്തിപ്പിക്കാവുന്ന TypeScript സൊല്യൂഷൻ](solution/typescript/README.md) Node.js 26.14.0 ഉപയോഗിച്ച്. ഇത് ഉപയോഗിക്കുന്നത് `@modelcontextprotocol/client@2.4.0` കൂടാതെ ആധുനിക ഡിസ്കവറി പിൻ ചെയ്യുന്നു:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

ഉപയോഗിക്കുക [Python സൊല്യൂഷൻ ഗൈഡ്](./solution/python/README.md) ഇൻസ്റ്റാൾ ചെയ്യാൻ
ഡിപെൻഡൻസികൾ, ദാതാവിനെ ക്രമീകരിക്കൽ, പൂർണ്ണ ക്ലയന്റ് പ്രവർത്തിപ്പിക്കൽ എന്നിവയ്ക്കായി.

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

മുകളിലെ കോഡിൽ ഞങ്ങൾ ചെയ്തത്:

- MCP-യ്ക്കാവശ്യമായ ലൈബ്രറികൾ ഇംപോർട്ട് ചെയ്തു
- ഒരു ക്ലയന്റ് സൃഷ്ടിച്ചു

#### .NET

ഉപയോഗിക്കുക [.NET സൊല്യൂഷൻ ഗൈഡ്](./solution/dotnet/README.md) ബിൽഡ് ചെയ്യാൻ
ഉദാഹരണം പ്രവർത്തിപ്പിക്കുന്നതിന് മുമ്പ് സെർവറും ക്ലയന്റും.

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

വിവരിച്ചിരിക്കുന്നതുപോലെ കാൽക്കുലേറ്റർ സെർവർ ആരംഭിക്കുക
[Java സൊല്യൂഷൻ ഗൈഡിൽ](./solution/java/README.md).

ആദ്യം, നിങ്ങളുടെ `pom.xml` ഫയലിലേക്ക് LangChain4j ഡിപെൻഡൻസികൾ ചേർക്കേണ്ടതുണ്ട്. MCP ഇന്റഗ്രേഷനും OpenAI-യുമായി പൊരുത്തപ്പെടുന്ന MiniMax API-യും പ്രവർത്തനക്ഷമമാക്കാൻ ഈ ഡിപെൻഡൻസികൾ ചേർക്കുക:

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

നിങ്ങളുടെ MiniMax API കീയും, ഐച്ഛികമായി, എൻഡ്‌പോയിന്റും മോഡലും സജ്ജമാക്കുക.
സ്ഥിരസ്ഥിതി മോഡൽ `MiniMax-M3.1-Flash`ആണ്; ഉപയോഗിക്കുക `MiniMax-M3` മറ്റൊരു
നിലവിലെ മോഡലിനായി. വ്യക്തമായി നൽകിയ ലെഗസി അല്ലെങ്കിൽ ഇഷ്ടാനുസൃത `MINIMAX_MODEL_ID` മൂല്യങ്ങൾ
അതേപടി കൈമാറുന്നു; ലഭ്യത നിങ്ങളുടെ എൻഡ്‌പോയിന്റിനെ ആശ്രയിച്ചിരിക്കുന്നു. എങ്കിൽ `OPENAI_BASE_URL`
സജ്ജീകരിച്ചിട്ടില്ലെങ്കിൽ, `MINIMAX_REGION` പിന്തുണയ്ക്കുന്നത് `global_en` യും `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

പകരം പ്രദേശം അനുസരിച്ച് എൻഡ്‌പോയിന്റ് തിരഞ്ഞെടുക്കാൻ, ഒഴിവാക്കുക `OPENAI_BASE_URL`:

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

മുകളിലെ കോഡിൽ ഞങ്ങൾ ചെയ്തത്:

- **LangChain4j ഡിപെൻഡൻസികൾ ചേർത്തു**: MCP ഇന്റഗ്രേഷനും OpenAI-യുമായി പൊരുത്തപ്പെടുന്ന MiniMax API-ക്കും ആവശ്യമാണ്
- **LangChain4j ലൈബ്രറികൾ ഇംപോർട്ട് ചെയ്തു**: MCP ഇന്റഗ്രേഷനും OpenAI ചാറ്റ് മോഡൽ പ്രവർത്തനക്ഷമതയ്ക്കും വേണ്ടി
- **ഒരു `ChatModel`**: നിങ്ങളുടെ MiniMax API കീ, എൻഡ്‌പോയിന്റ്, പിന്തുണയ്ക്കുന്ന മോഡൽ ID എന്നിവ ഉപയോഗിച്ച് MiniMax-നായി ക്രമീകരിച്ചു
- **HTTP ട്രാൻസ്‌പോർട്ട് സജ്ജമാക്കി**: MCP സെർവറുമായി ബന്ധിപ്പിക്കുന്നു `http://127.0.0.1:8080/mcp` Streamable HTTP ഉപയോഗിച്ച്.
- **ഒരു MCP ക്ലയന്റ് സൃഷ്ടിച്ചു**: സെർവറുമായുള്ള ആശയവിനിമയം കൈകാര്യം ചെയ്യാൻ
- **LangChain4j-യുടെ അന്തർനിർമ്മിത MCP പിന്തുണ ഉപയോഗിച്ചു**: ഇത് LLM-കളും MCP സെർവറുകളും തമ്മിലുള്ള ഇന്റഗ്രേഷൻ ലളിതമാക്കുന്നു

#### Rust

റിപ്പോസിറ്ററിയിൽ ഉൾപ്പെടുത്തിയിരിക്കുന്ന [Rust സൊല്യൂഷൻ](./solution/rust/README.md) ആരംഭിക്കുന്നത്
[first-server Rust സാമ്പിൾ](../01-first-server/solution/rust/README.md) ഒരു
ചൈൽഡ് പ്രോസസായി ആണ്. അതിന്റെ പ്രോജക്റ്റിൽ ഈ ഡിപെൻഡൻസികൾ ഇതിനകം ഉൾപ്പെട്ടിട്ടുണ്ട്:

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> OpenAI-ക്കായി ഔദ്യോഗിക Rust ലൈബ്രറി ഇല്ലെങ്കിലും, `async-openai` crate ഒരു [കമ്മ്യൂണിറ്റി പരിപാലിക്കുന്ന ലൈബ്രറിയാണ്](https://docs.rs/async-openai/latest/async_openai/) പൊതുവെ ഉപയോഗിക്കുന്നത്.

തുറക്കുക `src/main.rs` ഫയൽ; തുടർന്ന് അതിലെ ഉള്ളടക്കം താഴെയുള്ള കോഡ് ഉപയോഗിച്ച് മാറ്റിസ്ഥാപിക്കുക:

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

ഈ കോഡ് ഒരു MCP സെർവറിലേക്കും LLM ഇടപെടലുകൾക്കായി Microsoft Foundry മോഡൽ വിന്യാസത്തിലേക്കും ബന്ധിപ്പിക്കുന്ന Rust ആപ്ലിക്കേഷൻ സജ്ജമാക്കുന്നു.
Microsoft Foundry മോഡൽ വിന്യാസത്തിലേക്കും LLM ഇടപെടലുകൾക്കായും ബന്ധിപ്പിക്കുന്നു.

> [!IMPORTANT]
> സജ്ജമാക്കുക `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`, ഒപ്പം
> `AZURE_OPENAI_DEPLOYMENT` ആപ്ലിക്കേഷൻ പ്രവർത്തിപ്പിക്കുന്നതിന് മുമ്പ്.

കൊള്ളാം, അടുത്ത ഘട്ടത്തിൽ സെർവറിലെ ശേഷികൾ പട്ടികപ്പെടുത്താം.

### -2- സെർവർ ശേഷികൾ പട്ടികപ്പെടുത്തുക

ഇപ്പോൾ സെർവറുമായി ബന്ധിപ്പിച്ച് അതിന്റെ ശേഷികളെക്കുറിച്ച് ചോദിക്കാം:

#### TypeScript

പൂർണ്ണമായ ടൂൾ സ്കീമകൾ വീണ്ടെടുക്കുക. അവയുടെ `properties` മാത്രം മോഡലിന് അയയ്ക്കരുത്:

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

ഞങ്ങൾ ചേർത്തത് ഇതാണ്:

- റിസോഴ്‌സുകളും ടൂളുകളും പട്ടികപ്പെടുത്തി പ്രിന്റ് ചെയ്തു. ടൂളുകൾക്കായി ഞങ്ങൾ പട്ടികപ്പെടുത്തുന്നത് `input_schema` (MCP പ്രോട്ടോക്കോളിലെ ടൂളിന്റെ `inputSchema` യും) പിന്നീട് ഉപയോഗിക്കുന്നതുമാണ്.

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

മുകളിലെ കോഡിൽ ഞങ്ങൾ ചെയ്തത്:

- MCP സെർവറിൽ ലഭ്യമായ ടൂളുകൾ പട്ടികപ്പെടുത്തി
- ഓരോ ടൂളിനും പേര്, വിവരണം, അതിന്റെ സ്കീമ എന്നിവ പട്ടികപ്പെടുത്തി. ഉടൻ ടൂളുകൾ വിളിക്കാൻ ഈ സ്കീമ ഉപയോഗിക്കും.

#### Java

ഈ പഠനത്തിനുള്ള കോഡ് ഭാഗം അംഗീകാരം ചോദിക്കുന്നില്ല. എന്നാൽ
[Java സൊല്യൂഷൻ](./solution/java/README.md) ദാതാവിനെ പൊതിഞ്ഞ്, മോഡൽ നിർദ്ദേശിച്ച ടൂൾ പ്രവർത്തിപ്പിക്കുന്നതിന് മുമ്പ്
അംഗീകാരം നിർബന്ധമാക്കുന്നു.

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

മുകളിലെ കോഡിൽ ഞങ്ങൾ ചെയ്തത്:

- ഒരു `McpToolProvider` MCP സെർവറിൽ നിന്നുള്ള എല്ലാ ടൂളുകളും സ്വയം കണ്ടെത്തി രജിസ്റ്റർ ചെയ്യുന്ന
- ടൂൾ പ്രൊവൈഡർ, MCP ടൂൾ സ്കീമകളും LangChain4j-യുടെ ടൂൾ ഫോർമാറ്റും തമ്മിലുള്ള പരിവർത്തനം ആന്തരികമായി കൈകാര്യം ചെയ്യുന്നു
- ഈ രീതി ടൂളുകൾ സ്വയം പട്ടികപ്പെടുത്തുകയും പരിവർത്തനം ചെയ്യുകയും ചെയ്യുന്ന പ്രക്രിയ ഒഴിവാക്കുന്നു

#### Rust

MCP സെർവറിൽ നിന്ന് ടൂളുകൾ വീണ്ടെടുക്കുന്നത് ഈ `list_tools` മെതഡ് ഉപയോഗിച്ചാണ്. നിങ്ങളുടെ `main` ഫങ്ഷനിൽ, MCP ക്ലയന്റ് സജ്ജമാക്കിയ ശേഷം, താഴെയുള്ള കോഡ് ചേർക്കുക:

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -3- സെർവർ ശേഷികളെ LLM ടൂളുകളാക്കി മാറ്റുക

സെർവർ ശേഷികൾ പട്ടികപ്പെടുത്തിയതിന് ശേഷമുള്ള അടുത്ത ഘട്ടം, LLM-ന് മനസ്സിലാകുന്ന ഫോർമാറ്റിലേക്ക് അവ മാറ്റുകയാണ്. അങ്ങനെ ചെയ്താൽ, ഈ ശേഷികളെ നമ്മുടെ LLM-ന് ടൂളുകളായി നൽകാം.

#### TypeScript

പൂർണ്ണമായ MCP `inputSchema` മോഡൽ ഫങ്ഷന്റെ `parameters`ആയി കൈമാറുക. നിലനിർത്തുക `type`, `properties`, `required`, കൂടാതെ ഉൾച്ചേർത്ത നിയന്ത്രണങ്ങളും അതേപടി:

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

1. ആദ്യം, താഴെ പറയുന്ന കൺവെർട്ടർ ഫങ്ഷൻ സൃഷ്ടിക്കാം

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

    മുകളിലെ ഫങ്ഷനിൽ `convert_to_llm_tools` MCP ടൂൾ പ്രതികരണം എടുത്ത് LLM-ന് മനസ്സിലാകുന്ന ഫോർമാറ്റിലേക്ക് മാറ്റുന്നു.

2. ഇനി, ഈ ഫങ്ഷൻ ഉപയോഗിക്കുന്നതിനായി നമ്മുടെ ക്ലയന്റ് കോഡ് ഇങ്ങനെ പുതുക്കാം:

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    ഇവിടെ, ഒരു കോൾ ചേർക്കുകയാണ് `convert_to_llm_tool` MCP ടൂൾ പ്രതികരണത്തെ പിന്നീട് LLM-ന് നൽകാവുന്ന ഒന്നാക്കി മാറ്റാൻ.

#### .NET

1. MCP ടൂൾ പ്രതികരണത്തെ LLM-ന് മനസ്സിലാകുന്ന ഒന്നാക്കി മാറ്റാനുള്ള കോഡ് ചേർക്കാം

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

മുകളിലെ കോഡിൽ ഞങ്ങൾ ചെയ്തത്:

- ഒരു ഫങ്ഷൻ സൃഷ്ടിച്ചു `ConvertFrom` അത് പേര്, വിവരണം, ഇൻപുട്ട് സ്കീമ എന്നിവ സ്വീകരിക്കുന്നു.
- ഒരു OpenAI `ChatTool` MCP ടൂളിന്റെ JSON സ്കീമയിൽ നിന്ന് സൃഷ്ടിച്ചു.

2. മുകളിലെ ഈ ഫങ്ഷൻ പ്രയോജനപ്പെടുത്താൻ നിലവിലുള്ള ചില കോഡുകൾ എങ്ങനെ പുതുക്കാമെന്ന് നോക്കാം:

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

മുകളിലെ കോഡിൽ ഞങ്ങൾ ചെയ്തത്:

- MCP ടൂൾ പ്രതികരണത്തെ LLM ടൂളാക്കി മാറ്റുന്നതിനായി ഫങ്ഷൻ പുതുക്കുക. ചേർത്ത കോഡ് പ്രത്യേകം നോക്കാം:

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

പൂർണ്ണമായത് കൈമാറുക `Tool.JsonSchema` ഇതിലേക്ക് `ConvertFrom`, ഉൾപ്പെടെ `type`, `properties`, കൂടാതെ `required`. മാത്രം കൈമാറുന്നത് `properties` സാധൂകരണ നിയന്ത്രണങ്ങൾ നഷ്ടപ്പെടുത്തും. ലോക്കൽ മോഡൽ ഫിക്‌ചർ ഈ പൂർണ്ണ സ്കീമ പരിശോധിക്കുന്നു.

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

മുകളിലെ കോഡിൽ ഞങ്ങൾ ചെയ്തത്:

- ഒരു ലളിതമായ `Bot` സ്വാഭാവിക ഭാഷാ ഇടപെടലുകൾക്കുള്ള ഇന്റർഫേസ് നിർവചിച്ചു
- LangChain4j-യുടെ `AiServices` ഉപയോഗിച്ച് LLM-നെ MCP ടൂൾ പ്രൊവൈഡറുമായി സ്വയമേവ ബന്ധിപ്പിച്ചു
- ടൂൾ സ്കീമ പരിവർത്തനവും ഫങ്ഷൻ കോളിംഗും ഫ്രെയിംവർക്ക് സ്വയമേവ കൈകാര്യം ചെയ്യുന്നു
- ഈ രീതി ടൂളുകൾ സ്വയം പരിവർത്തനം ചെയ്യേണ്ടതില്ലാതാക്കുന്നു — MCP ടൂളുകളെ LLM-ന് അനുയോജ്യമായ ഫോർമാറ്റിലേക്ക് മാറ്റുന്നതിലെ സങ്കീർണതകളെല്ലാം LangChain4j കൈകാര്യം ചെയ്യുന്നു

#### Rust

MCP ടൂൾ പ്രതികരണത്തെ LLM-ന് മനസ്സിലാകുന്ന ഫോർമാറ്റിലേക്ക് മാറ്റാൻ, ടൂളുകളുടെ പട്ടിക ഫോർമാറ്റ് ചെയ്യുന്ന ഒരു ഹെൽപ്പർ ഫങ്ഷൻ ചേർക്കാം. നിങ്ങളുടെ `main.rs` ഫയലിൽ, `main` ഫങ്ഷന് താഴെ, താഴെയുള്ള കോഡ് ചേർക്കുക. LLM-ലേക്ക് അഭ്യർത്ഥനകൾ അയയ്ക്കുമ്പോൾ ഇത് വിളിക്കും:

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

കൊള്ളാം, ഉപയോക്തൃ അഭ്യർത്ഥനകൾ കൈകാര്യം ചെയ്യാൻ ഇപ്പോൾ സജ്ജീകരിച്ചിട്ടില്ല; അടുത്തതായി അതിലേക്ക് കടക്കാം.

### -4- ഉപയോക്തൃ പ്രോംപ്റ്റ് അഭ്യർത്ഥന കൈകാര്യം ചെയ്യുക

കോഡിന്റെ ഈ ഭാഗത്ത്, ഉപയോക്തൃ അഭ്യർത്ഥനകൾ കൈകാര്യം ചെയ്യും.

#### TypeScript

ഈ [TypeScript സൊല്യൂഷൻ](./solution/typescript/README.md) സാധൂകരിക്കുകയും ആവശ്യപ്പെടുകയും ചെയ്യുന്നു
മോഡൽ നൽകിയ ആർഗ്യുമെന്റുകൾക്ക് അംഗീകാരം. താഴെയുള്ള പഠനത്തിനുള്ള കോഡ് ഭാഗം ടൂളുകളെ സ്വയമേവ വിളിക്കുന്നു; പാർശ്വഫലങ്ങളുണ്ടാക്കുന്ന ടൂളുകൾക്കൊപ്പം ഇത് ഉപയോഗിക്കരുത്. പ്രവർത്തിപ്പിക്കുക
ലോക്കൽ മോഡൽ ഫിക്‌ചറിനായി; തത്സമയ Azure OpenAI കോളുകൾക്ക്
`npm test` ക്രെഡൻഷ്യലുകൾ ആവശ്യമാണ്; ആ പരിശോധനയിൽ അവ ഉൾപ്പെടുന്നില്ല.
അത് ആ പരിശോധനയുടെ പരിധിയിൽ വരില്ല.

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

1. LLM വിളിക്കാൻ ആവശ്യമായ ചില ഇംപോർട്ടുകൾ ചേർക്കാം

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. ഇനി, LLM-നെ വിളിക്കുന്ന ഫങ്ഷൻ ചേർക്കാം. ഈ പഠനത്തിനുള്ള കോഡ് ഭാഗം
    കോളുകൾ സ്വയമേവ നടപ്പിലാക്കുന്നു;
    [Python സൊല്യൂഷൻ](./solution/python/README.md) പകരം അംഗീകാരം ആവശ്യപ്പെടുന്നു.
    ഈ ഉദാഹരണം ഉപയോഗിക്കുന്നത്
    സജീവമായ `gpt-5.1` മോഡലാണ്. പരിശോധിക്കുക
    [Microsoft Foundry മോഡൽ വിരമിക്കൽ ഷെഡ്യൂൾ](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    നിങ്ങളുടെ ആപ്ലിക്കേഷനായി ഒരു മോഡൽ തിരഞ്ഞെടുക്കുമ്പോൾ.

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

    മുകളിലെ കോഡിൽ ഞങ്ങൾ ചെയ്തത്:

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. അവസാന ഘട്ടം, ഇനി നമ്മുടെ പ്രധാന കോഡ് അപ്‌ഡേറ്റ് ചെയ്യാം:

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    അങ്ങനെ, ഇതായിരുന്നു അവസാന ഘട്ടം. മുകളിലെ കോഡിൽ നമ്മൾ:

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

താഴെപ്പറയുന്ന പഠന കോഡ് ഭാഗങ്ങൾ അനുമതിയില്ലാതെ നിർദ്ദേശിച്ച ടൂളുകൾ പ്രവർത്തിപ്പിക്കുന്നു.
ഉപയോഗിക്കുക [.NET പരിഹാരം](./solution/dotnet/README.md) പരിശോധിച്ച് അംഗീകരിക്കാൻ
പ്രവർത്തിപ്പിക്കുന്നതിന് മുമ്പ് ടൂളിന്റെ പേരും ആർഗ്യുമെന്റുകളും.

1. LLM-ന് ഒരു പ്രോംപ്റ്റ് അഭ്യർത്ഥന നൽകുന്നതിനുള്ള കുറച്ച് കോഡ് നോക്കാം:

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

2. അവസാനമായി, ഒരു ഫംഗ്ഷൻ വിളിക്കണമെന്ന് LLM കരുതുന്നുണ്ടോ എന്ന് നോക്കാം:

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

മുഴുവൻ കോഡ് ഇതാ:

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

- MCP server ടൂളുകളുമായി ഇടപഴകാൻ ലളിതമായ സ്വാഭാവിക ഭാഷാ പ്രോംപ്റ്റുകൾ ഉപയോഗിച്ചു
- LangChain4j ഫ്രെയിംവർക്ക് സ്വയമേവ കൈകാര്യം ചെയ്യുന്നത്:
  - ആവശ്യമുള്ളപ്പോൾ ഉപയോക്തൃ പ്രോംപ്റ്റുകളെ ടൂൾ കോളുകളാക്കി മാറ്റുന്നത്
  - LLM-ന്റെ തീരുമാനത്തെ അടിസ്ഥാനമാക്കി അനുയോജ്യമായ MCP ടൂളുകൾ വിളിക്കുന്നത്
  - LLM-നും MCP server-നും ഇടയിലെ സംഭാഷണ പ്രവാഹം കൈകാര്യം ചെയ്യുന്നത്
- ഈ `bot.chat()` രീതി MCP ടൂൾ നിർവഹണങ്ങളിൽ നിന്നുള്ള ഫലങ്ങൾ ഉൾപ്പെട്ടേക്കാവുന്ന സ്വാഭാവിക ഭാഷാ മറുപടികൾ നൽകുന്നു
- ഈ സമീപനം സുഗമമായ ഉപയോക്തൃ അനുഭവം നൽകുന്നു; അടിസ്ഥാനത്തിലുള്ള MCP നടപ്പാക്കലിനെക്കുറിച്ച് ഉപയോക്താക്കൾ അറിയേണ്ടതില്ല

ഇന്റർഫേസ് ഉൾപ്പെടുന്ന പൂർണ്ണ ക്ലയന്റിനായി, `Bot` ഇന്റർഫേസ് കാണാൻ,
[Java പരിഹാര ഗൈഡ്](./solution/java/README.md).

#### Rust

മിക്ക പ്രവർത്തനങ്ങളും നടക്കുന്നത് ഇവിടെയാണ്. പ്രാരംഭ ഉപയോക്തൃ പ്രോംപ്റ്റ് നൽകി LLM-നെ വിളിച്ചശേഷം, ഏതെങ്കിലും ടൂളുകൾ വിളിക്കേണ്ടതുണ്ടോ എന്ന് പ്രതികരണം പരിശോധിക്കും. ആവശ്യമുണ്ടെങ്കിൽ, ആ ടൂളുകൾ വിളിച്ച്, കൂടുതൽ ടൂൾ കോളുകൾ ആവശ്യമില്ലാതെയും അന്തിമ മറുപടി ലഭിക്കുന്നതുവരെയും LLM-നുമായുള്ള സംഭാഷണം തുടരും.

താഴെക്കൊടുത്തിരിക്കുന്ന പഠന കോഡ് ഭാഗം അനുമതിയില്ലാതെ നിർദ്ദേശിച്ച ടൂളുകൾ പ്രവർത്തിപ്പിക്കുന്നു.
ഉപയോഗിക്കുക [Rust പരിഹാരം](./solution/rust/README.md) പരിശോധിച്ച് അംഗീകരിക്കാൻ
പ്രവർത്തിപ്പിക്കുന്നതിന് മുമ്പ് ടൂളിന്റെ പേരും ആർഗ്യുമെന്റുകളും.

നമ്മൾ LLM-നെ പലവട്ടം വിളിക്കുമെന്നതിനാൽ, LLM കോൾ കൈകാര്യം ചെയ്യുന്ന ഒരു ഫംഗ്ഷൻ നിർവചിക്കാം. നിങ്ങളുടെ `main.rs` ഫയലിലേക്ക് ഈ ഫംഗ്ഷൻ ചേർക്കുക:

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

ഈ ഫംഗ്ഷൻ LLM ക്ലയന്റും സന്ദേശങ്ങളുടെ പട്ടികയും സ്വീകരിക്കുന്നു (ഉപയോക്തൃ പ്രോംപ്റ്റ് ഉൾപ്പെടെ), MCP server-ൽ നിന്നുള്ള ടൂളുകളും സ്വീകരിച്ച്, LLM-ലേക്ക് ഒരു അഭ്യർത്ഥന അയയ്ക്കുകയും പ്രതികരണം തിരികെ നൽകുകയും ചെയ്യുന്നു.

LLM-ൽ നിന്നുള്ള പ്രതികരണത്തിൽ ഒരു അറേ ഉണ്ടായിരിക്കും `choices`. എന്തെങ്കിലും ഉണ്ടോ എന്ന് പരിശോധിക്കാൻ നമുക്ക് ഫലം പ്രോസസ് ചെയ്യേണ്ടതുണ്ട് `tool_calls` ഉണ്ടോ എന്ന്. ആർഗ്യുമെന്റുകളോടെ ഒരു പ്രത്യേക ടൂൾ വിളിക്കണമെന്ന് LLM ആവശ്യപ്പെടുന്നുണ്ടെന്ന് ഇതിലൂടെ മനസ്സിലാക്കാം. പ്രതികരണം കൈകാര്യം ചെയ്യുന്നതിനുള്ള ഒരു ഫംഗ്ഷൻ നിർവചിക്കാൻ, താഴെക്കൊടുത്തിരിക്കുന്ന കോഡ് നിങ്ങളുടെ `main.rs` ഫയലിന്റെ അവസാനം ചേർക്കുക:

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

എങ്കിൽ `tool_calls` ഉണ്ടെങ്കിൽ, അത് ടൂൾ വിവരങ്ങൾ വേർതിരിച്ചെടുക്കുകയും, ടൂൾ അഭ്യർത്ഥനയുമായി MCP server-നെ വിളിക്കുകയും, ഫലങ്ങൾ സംഭാഷണ സന്ദേശങ്ങളിൽ ചേർക്കുകയും ചെയ്യും. തുടർന്ന് LLM-നുമായുള്ള സംഭാഷണം തുടരും; അസിസ്റ്റന്റിന്റെ പ്രതികരണവും ടൂൾ കോൾ ഫലങ്ങളും ഉപയോഗിച്ച് സന്ദേശങ്ങൾ അപ്‌ഡേറ്റ് ചെയ്യപ്പെടും.

MCP കോളുകൾക്കായി LLM നൽകുന്ന ടൂൾ കോൾ വിവരങ്ങൾ വേർതിരിച്ചെടുക്കാൻ, കോൾ നടത്താൻ ആവശ്യമായതെല്ലാം വേർതിരിച്ചെടുക്കുന്ന മറ്റൊരു സഹായ ഫംഗ്ഷൻ ചേർക്കാം. താഴെക്കൊടുത്തിരിക്കുന്ന കോഡ് നിങ്ങളുടെ `main.rs` ഫയലിന്റെ അവസാനം ചേർക്കുക:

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

എല്ലാ ഭാഗങ്ങളും തയ്യാറായതിനാൽ, ഇപ്പോൾ പ്രാരംഭ ഉപയോക്തൃ പ്രോംപ്റ്റ് കൈകാര്യം ചെയ്ത് LLM-നെ വിളിക്കാം. നിങ്ങളുടെ `main` ഫംഗ്ഷനിൽ താഴെക്കൊടുത്തിരിക്കുന്ന കോഡ് ഉൾപ്പെടുത്തുക:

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

ഇത് രണ്ട് സംഖ്യകളുടെ തുക ചോദിക്കുന്ന പ്രാരംഭ ഉപയോക്തൃ പ്രോംപ്റ്റ് ഉപയോഗിച്ച് LLM-നെ ചോദ്യം ചെയ്യും; തുടർന്ന് ടൂൾ കോളുകൾ ആവശ്യാനുസരണം കൈകാര്യം ചെയ്യുന്നതിനായി പ്രതികരണം പ്രോസസ് ചെയ്യും.

മികച്ചത്, നിങ്ങൾ അത് വിജയകരമായി ചെയ്തു!

## അസൈൻമെന്റ്

വ്യായാമത്തിലെ കോഡ് എടുത്ത് കൂടുതൽ ടൂളുകളുള്ള ഒരു server സൃഷ്ടിക്കുക. തുടർന്ന് വ്യായാമത്തിൽ ചെയ്തതുപോലെ ഒരു LLM ഉപയോഗിച്ച് ക്ലയന്റ് സൃഷ്ടിച്ച്, വ്യത്യസ്ത പ്രോംപ്റ്റുകൾ നൽകി പരീക്ഷിച്ച് നിങ്ങളുടെ server ടൂളുകളെല്ലാം ആവശ്യാനുസരണം വിളിക്കപ്പെടുന്നുണ്ടെന്ന് ഉറപ്പാക്കുക. ഇങ്ങനെ ഒരു ക്ലയന്റ് നിർമ്മിക്കുന്നത് അന്തിമ ഉപയോക്താവിന് മികച്ച അനുഭവം നൽകും: കൃത്യമായ ക്ലയന്റ് കമാൻഡുകൾക്ക് പകരം പ്രോംപ്റ്റുകൾ ഉപയോഗിക്കാനാകും, കൂടാതെ ഏതെങ്കിലും MCP server വിളിക്കപ്പെടുന്നുണ്ടെന്ന കാര്യം പോലും അവർ അറിയേണ്ടതില്ല.

## പരിഹാരം

[പരിഹാരം](./solution/README.md)

## പ്രധാന കാര്യങ്ങൾ

- നിങ്ങളുടെ ക്ലയന്റിലേക്ക് ഒരു LLM ചേർക്കുന്നത്, ഉപയോക്താക്കൾക്ക് MCP server-ുകളുമായി ഇടപഴകാനുള്ള മികച്ച മാർഗം നൽകുന്നു.
- MCP server-ന്റെ പ്രതികരണം LLM-ന് മനസ്സിലാകുന്ന രീതിയിലേക്ക് മാറ്റണം.

## നിങ്ങളുടെ ധാരണ പരിശോധിക്കുക

മോഡൽ MCP ടൂൾ നേരിട്ട് പ്രവർത്തിപ്പിക്കുമോ? ഇല്ല. ക്ലയന്റ് സ്വീകരിക്കുന്നത്
മോഡലിന്റെ ടൂൾ തിരഞ്ഞെടുപ്പാണ്; തുടർന്ന് അത് server-നെ വിളിക്കുന്നു. ചില ക്ലയന്റുകൾ ഫലം തിരികെ നൽകുന്നത്
മോഡലിനാണ്; TypeScript, .NET ഉദാഹരണങ്ങൾ അത് പ്രിന്റ് ചെയ്യുന്നു.

## സാമ്പിളുകൾ

- [Java കാൽക്കുലേറ്റർ](../samples/java/calculator/README.md)
- [.NET കാൽക്കുലേറ്റർ](../../../../03-GettingStarted/samples/csharp)
- [JavaScript കാൽക്കുലേറ്റർ](../samples/javascript/README.md)
- [TypeScript കാൽക്കുലേറ്റർ](../samples/typescript/README.md)
- [Python കാൽക്കുലേറ്റർ](../../../../03-GettingStarted/samples/python)
- [Rust കാൽക്കുലേറ്റർ](../../../../03-GettingStarted/samples/rust)

## കൂടുതൽ വിഭവങ്ങൾ

## അടുത്തത് എന്ത്

- അടുത്തത്: [Visual Studio Code ഉപയോഗിച്ച് ഒരു server ഉപയോഗിക്കൽ](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->