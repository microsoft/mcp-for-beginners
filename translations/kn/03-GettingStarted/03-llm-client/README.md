# LLM ಹೊಂದಿರುವ ಕ್ಲೈಂಟ್ ರಚಿಸುವುದು

ಈ ಪಾಠವು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ಮಟ್ಟ:** ಆರಂಭಿಕರು. **ಅಂದಾಜು ಸಮಯ:** ಸೆಟಪ್ ಹೊರತುಪಡಿಸಿ 45–90 ನಿಮಿಷಗಳು
ಮತ್ತು ಸೇವೆಯನ್ನು ಒದಗಿಸುವುದು. **ಪೂರ್ವಾಪೇಕ್ಷೆ:** [ಕ್ಲೈಂಟ್ ರಚಿಸಿ](../02-client/README.md).
ಕೆಲವು ಉದಾಹರಣೆಗಳಿಗೆ ಬಾಹ್ಯ ಮಾದರಿ ಸೇವೆ ಮತ್ತು ರುಜುವಾತುಗಳು ಅಗತ್ಯವಿರುತ್ತವೆ.

**ಕಲಿಕೆಯ ಪಯಣ:** [ಹಿಂದಿನದು: ಕ್ಲೈಂಟ್ ರಚಿಸಿ](../02-client/README.md) |
[ಮುಂದಿನದು: VS Code](../04-vscode/README.md).

> [!NOTE]
> Java ಕ್ಲೈಂಟ್ ಉದಾಹರಣೆಗಳು Streamable HTTP ಮೂಲಕ ಸಂಪರ್ಕಿಸುತ್ತವೆ
> `http://127.0.0.1:8080/mcp`. Java ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಸರ್ವರ್ MCP ಅನ್ನು
> `2026-07-28` ಪರಂಪರೆಯ fallback ಇಲ್ಲದೆ ಆಧುನಿಕ discovery ಮೂಲಕ ಸಂಧಾನಿಸುತ್ತದೆ.

ಇಲ್ಲಿಯವರೆಗೆ, ನೀವು ಸರ್ವರ್ ಮತ್ತು ಅದನ್ನು ನೇರವಾಗಿ ಕರೆಯುವ ಕ್ಲೈಂಟ್ ರಚಿಸಿದ್ದೀರಿ. ಈ
ಪಾಠದಲ್ಲಿ, ನೀವು ಕ್ಲೈಂಟ್‌ಗೆ ದೊಡ್ಡ ಭಾಷಾ ಮಾದರಿಯನ್ನು (LLM) ಸೇರಿಸುತ್ತೀರಿ. ಮಾದರಿಯು
ಸ್ವಾಭಾವಿಕ ಭಾಷೆಯ ವಿನಂತಿಯನ್ನು ಅರ್ಥೈಸಿ, MCP ಸಾಧನವನ್ನು ಸೂಚಿಸಬಹುದು; ಬಳಿಕ ಕ್ಲೈಂಟ್
ಆ ಸಾಧನ ಕರೆಯನ್ನು ಸರ್ವರ್‌ಗೆ ಕಳುಹಿಸುತ್ತದೆ. ಅಡ್ಡಪರಿಣಾಮಗಳಿರುವ ಕಾರ್ಯಾಚರಣೆಗಳಿಗೆ ಅನುಮತಿ ನೀಡುವ ಮೊದಲು ಸಾಧನ ಕರೆಗಳನ್ನು ಪರಿಶೀಲಿಸಿ.
Python, TypeScript, .NET, Java ಮತ್ತು Rust ಪರಿಹಾರಗಳು ಅನುಮೋದನೆ ಕೇಳುತ್ತವೆ. ಈ ಅಭ್ಯಾಸಕ್ಕಾಗಿ ನಂಬಿಕಸ್ಥ, ವಿನಾಶಕಾರಿಯಲ್ಲದ ಸಾಧನಗಳನ್ನು ಮಾತ್ರ ಬಳಸಿ.
ಕೆಳಗಿನ ಬೋಧನಾ ತುಣುಕುಗಳಲ್ಲಿ ಈ ಅನುಮೋದನೆ ಪರಿಶೀಲನೆಗಳೆಲ್ಲವೂ ಇಲ್ಲ; ರಕ್ಷಣೆ ಇಲ್ಲದ ತುಣುಕನ್ನು ನಕಲಿಸುವ ಬದಲು
ಲಿಂಕ್ ಮಾಡಲಾದ ಪೂರ್ಣ ಪರಿಹಾರಗಳನ್ನು ಬಳಸಿ.
ಪ್ರಾಂಪ್ಟ್‌ಗಳು, ಸಾಧನದ ವ್ಯಾಖ್ಯಾನಗಳು ಮತ್ತು ಕೆಲವು ಉದಾಹರಣೆಗಳಲ್ಲಿ ಸಾಧನದ ಫಲಿತಾಂಶಗಳನ್ನೂ ಮಾದರಿ ಒದಗಿಸುವವರಿಗೆ ಕಳುಹಿಸಲಾಗುತ್ತದೆ.
ಸೂಕ್ಷ್ಮ ಮಾಹಿತಿಯನ್ನು ಬಳಸಬೇಡಿ ಮತ್ತು ಅದರ ನಿಯಮಗಳು ಹಾಗೂ ವೆಚ್ಚಗಳನ್ನು ಪರಿಶೀಲಿಸಿ.
ಸೂಕ್ಷ್ಮ ಮಾಹಿತಿಯನ್ನು ಬಳಸಬೇಡಿ ಮತ್ತು ಅದರ ನಿಯಮಗಳು ಹಾಗೂ ವೆಚ್ಚಗಳನ್ನು ಪರಿಶೀಲಿಸಿ.

## ಅವಲೋಕನ

ಕ್ಲೈಂಟ್ ಸರ್ವರ್‌ನ ಸಾಧನಗಳನ್ನು ಮಾದರಿಗೆ ಹೇಗೆ ಒದಗಿಸುತ್ತದೆ ಮತ್ತು ಸೂಚಿಸಿದ
ಸಾಧನ ಕರೆಯನ್ನು ಹೇಗೆ ನಿರ್ವಹಿಸುತ್ತದೆ ಎಂಬುದನ್ನು ತಿಳಿಯಿರಿ.

## ಕಲಿಕೆಯ ಉದ್ದೇಶಗಳು

ಈ ಪಾಠದ ಅಂತ್ಯಕ್ಕೆ, ನೀವು ಇವುಗಳನ್ನು ಮಾಡಲು ಸಮರ್ಥರಾಗಿರುತ್ತೀರಿ:

- LLM ಹೊಂದಿರುವ ಕ್ಲೈಂಟ್ ರಚಿಸಿ.
- LLM ಬಳಸಿ MCP ಸರ್ವರ್‌ನೊಂದಿಗೆ ಸರಾಗವಾಗಿ ಸಂವಹನ ನಡೆಸಿ.
- ಕ್ಲೈಂಟ್ ಬದಿಯಲ್ಲಿ ಅಂತಿಮ ಬಳಕೆದಾರರ ಅನುಭವವನ್ನು ಉತ್ತಮಗೊಳಿಸಿ.

## ವಿಧಾನ

ಕ್ಲೈಂಟ್ ಸರ್ವರ್‌ನೊಂದಿಗೆ ಈ ರೀತಿ ಸಂವಹನ ನಡೆಸುತ್ತದೆ:

1. ಸರ್ವರ್‌ಗೆ ಸಂಪರ್ಕಿಸಿ, ಅದರ ಸಾಧನಗಳು ಮತ್ತು ಅವುಗಳ ಇನ್‌ಪುಟ್ ಸ್ಕೀಮಾಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡಿ.
1. ಬಳಕೆದಾರರ ವಿನಂತಿ ಮತ್ತು ಸಾಧನದ ವ್ಯಾಖ್ಯಾನಗಳನ್ನು ಮಾದರಿಗೆ ಕಳುಹಿಸಿ.
1. ಮಾದರಿಯು ಸಾಧನ ಕರೆಯನ್ನು ಸೂಚಿಸಿದರೆ, ಆ ಕರೆಯನ್ನು ಸರ್ವರ್‌ಗೆ ಕಳುಹಿಸಿ.
1. ಸರ್ವರ್ ಹಿಂದಿರುಗಿಸಿದ ಫಲಿತಾಂಶವನ್ನು ಪರಿಶೀಲಿಸಿ.

## ಅಭ್ಯಾಸ: LLM ಹೊಂದಿರುವ ಕ್ಲೈಂಟ್ ರಚಿಸುವುದು

ಈ ಅಭ್ಯಾಸದಲ್ಲಿ, ನಮ್ಮ ಕ್ಲೈಂಟ್‌ಗೆ LLM ಸೇರಿಸುವುದನ್ನು ಕಲಿಯುತ್ತೇವೆ.
ಒಂದು ಭಾಷೆಯನ್ನು ಆಯ್ಕೆಮಾಡಿ; ಅವಲಂಬನೆಗಳು,
ಆಜ್ಞೆಗಳು, ನಿರೀಕ್ಷಿತ ವರ್ತನೆ ಮತ್ತು ದೋಷನಿವಾರಣೆಗಾಗಿ ಅದರ ಲಿಂಕ್ ಮಾಡಲಾದ ಪರಿಹಾರ ಮಾರ್ಗದರ್ಶಿಯನ್ನು ಅನುಸರಿಸಿ. ಕೋಡ್ ತುಣುಕುಗಳು
ಪ್ರತಿ ಹಂತವನ್ನು ವಿವರಿಸುತ್ತವೆ; ಅವೆಲ್ಲವೂ ಸ್ವತಂತ್ರವಾಗಿ ಕಾರ್ಯನಿರ್ವಹಿಸುವ ಪ್ರೋಗ್ರಾಂಗಳಲ್ಲ.

### ನಿಮ್ಮ ಮಾದರಿ ಒದಗಿಸುವವರನ್ನು ಸಂರಚಿಸಿ

TypeScript, .NET ಮತ್ತು Rust ಉದಾಹರಣೆಗಳು Microsoft Foundry ಬಳಸುತ್ತವೆ.
[Python ಉದಾಹರಣೆ](./solution/python/README.md) OpenAI-ಹೊಂದಾಣಿಕೆಯ ಒದಗಿಸುವವರನ್ನು ಬಳಸುತ್ತದೆ,
ಮತ್ತು ಕೆಳಗಿನ Java ಉದಾಹರಣೆ MiniMax ಬಳಸುತ್ತದೆ. ನೀವು ಆಯ್ಕೆ ಮಾಡಿದ
ಭಾಷೆಗೆ ಅಗತ್ಯವಿರುವ ಒದಗಿಸುವವರನ್ನು ಮಾತ್ರ ಸಂರಚಿಸಿ.

TypeScript, .NET ಅಥವಾ Rust ಗಾಗಿ, Microsoft Foundry ಸಂಪನ್ಮೂಲವನ್ನು ರಚಿಸಿ,
ಇದರಂತಹ ಸಕ್ರಿಯ ಮಾದರಿಯನ್ನು ನಿಯೋಜಿಸಿ `gpt-5.1`, ಮತ್ತು ಈ ಪರಿಸರ ಚರಗಳನ್ನು ಹೊಂದಿಸಿ:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

API ಕರೆಗಳಲ್ಲಿ ನಿಯೋಜನೆಯ ಹೆಸರನ್ನು ಬಳಸಿ. ಅದು ಆಧಾರವಾಗಿರುವ ಮಾದರಿಯ ಹೆಸರಿಗಿಂತ ಭಿನ್ನವಾಗಿರಬಹುದು.
ಮಾದರಿಯ
[Microsoft Foundry ಮಾದರಿ ನಿವೃತ್ತಿ ವೇಳಾಪಟ್ಟಿಯನ್ನು](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
ಮಾದರಿಯನ್ನು ಆಯ್ಕೆಮಾಡುವ ಮೊದಲು ಪರಿಶೀಲಿಸಿ.

GitHub Models ಅನ್ನು ಜುಲೈ 30, 2026 ರಂದು ನಿವೃತ್ತಿಗೊಳಿಸಲಾಯಿತು.

### -1- ಸರ್ವರ್‌ಗೆ ಸಂಪರ್ಕಿಸಿ

ಮೊದಲು ನಮ್ಮ ಕ್ಲೈಂಟ್ ರಚಿಸೋಣ:

#### TypeScript

ಇದನ್ನು ಬಳಸಿ [ಚಲಾಯಿಸಬಹುದಾದ TypeScript ಪರಿಹಾರವನ್ನು](solution/typescript/README.md) Node.js 26.14.0 ಜೊತೆಗೆ. ಇದು `@modelcontextprotocol/client@2.4.0` ಬಳಸುತ್ತದೆ ಮತ್ತು ಆಧುನಿಕ discovery ಅನ್ನು ನಿರ್ದಿಷ್ಟವಾಗಿ ಬಳಸುತ್ತದೆ:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

ಅವಲಂಬನೆಗಳನ್ನು ಸ್ಥಾಪಿಸಲು, ಒದಗಿಸುವವರನ್ನು ಸಂರಚಿಸಲು ಮತ್ತು ಪೂರ್ಣ ಕ್ಲೈಂಟ್ ಅನ್ನು ಚಲಾಯಿಸಲು [Python ಪರಿಹಾರ ಮಾರ್ಗದರ್ಶಿಯನ್ನು](./solution/python/README.md) ಬಳಸಿ
ಅವಲಂಬನೆಗಳನ್ನು ಸ್ಥಾಪಿಸಲು, ಒದಗಿಸುವವರನ್ನು ಸಂರಚಿಸಲು ಮತ್ತು ಪೂರ್ಣ ಕ್ಲೈಂಟ್ ಅನ್ನು ಚಲಾಯಿಸಲು.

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

ಹಿಂದಿನ ಕೋಡ್‌ನಲ್ಲಿ ನಾವು:

- MCP ಗಾಗಿ ಅಗತ್ಯವಿರುವ ಲೈಬ್ರರಿಗಳನ್ನು ಆಮದು ಮಾಡಿಕೊಂಡಿದ್ದೇವೆ
- ಕ್ಲೈಂಟ್ ರಚಿಸಿದ್ದೇವೆ

#### .NET

ಇದನ್ನು ಬಳಸಿ [.NET ಪರಿಹಾರ ಮಾರ್ಗದರ್ಶಿಯನ್ನು](./solution/dotnet/README.md) ಉದಾಹರಣೆಯನ್ನು ಚಲಾಯಿಸುವ ಮೊದಲು
ಸರ್ವರ್ ಮತ್ತು ಕ್ಲೈಂಟ್ ನಿರ್ಮಿಸಲು.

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

Java ಪರಿಹಾರ ಮಾರ್ಗದರ್ಶಿಯಲ್ಲಿ ವಿವರಿಸಿದಂತೆ ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಸರ್ವರ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸಿ
[Java ಪರಿಹಾರ ಮಾರ್ಗದರ್ಶಿ](./solution/java/README.md).

ಮೊದಲು, ನಿಮ್ಮ `pom.xml` ಫೈಲ್‌ಗೆ LangChain4j ಅವಲಂಬನೆಗಳನ್ನು ಸೇರಿಸಬೇಕು. MCP ಸಂಯೋಜನೆ ಮತ್ತು OpenAI-ಹೊಂದಾಣಿಕೆಯ MiniMax API ಅನ್ನು ಸಕ್ರಿಯಗೊಳಿಸಲು ಈ ಅವಲಂಬನೆಗಳನ್ನು ಸೇರಿಸಿ:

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

ನಿಮ್ಮ MiniMax API ಕೀ ಹೊಂದಿಸಿ; ಐಚ್ಛಿಕವಾಗಿ, ಎಂಡ್‌ಪಾಯಿಂಟ್ ಮತ್ತು ಮಾದರಿಯನ್ನೂ ಹೊಂದಿಸಿ.
ಡೀಫಾಲ್ಟ್ ಮಾದರಿ `MiniMax-M3.1-Flash`ಆಗಿದೆ; ಬೇರೆ ಪ್ರಸ್ತುತ `MiniMax-M3` ಮಾದರಿಗಾಗಿ
ಸ್ಪಷ್ಟವಾಗಿ ನೀಡಿದ ಪರಂಪರೆಯ ಅಥವಾ ಕಸ್ಟಮ್ `MINIMAX_MODEL_ID` ಮೌಲ್ಯಗಳನ್ನು
ಯಥಾವತ್ತಾಗಿ ಕಳುಹಿಸಲಾಗುತ್ತದೆ; ಲಭ್ಯತೆ ನಿಮ್ಮ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗೆ ಅನುಗುಣವಾಗಿರುತ್ತದೆ. ಒಂದು ವೇಳೆ `OPENAI_BASE_URL`
ಹೊಂದಿಸದಿದ್ದರೆ, `MINIMAX_REGION` ಇವುಗಳನ್ನು ಬೆಂಬಲಿಸುತ್ತದೆ `global_en` ಮತ್ತು `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

ಬದಲಿಗೆ ಪ್ರದೇಶದ ಪ್ರಕಾರ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಆಯ್ಕೆಮಾಡಲು, ಇದನ್ನು ಬಿಡಿ `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

ನಂತರ ನಿಮ್ಮ Java ಕ್ಲೈಂಟ್ ವರ್ಗವನ್ನು ರಚಿಸಿ:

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

ಹಿಂದಿನ ಕೋಡ್‌ನಲ್ಲಿ ನಾವು:

- **LangChain4j ಅವಲಂಬನೆಗಳನ್ನು ಸೇರಿಸಿದ್ದೇವೆ**: MCP ಸಂಯೋಜನೆ ಮತ್ತು OpenAI-ಹೊಂದಾಣಿಕೆಯ MiniMax API ಗಾಗಿ ಅಗತ್ಯವಿದೆ
- **LangChain4j ಲೈಬ್ರರಿಗಳನ್ನು ಆಮದು ಮಾಡಿಕೊಂಡಿದ್ದೇವೆ**: MCP ಸಂಯೋಜನೆ ಮತ್ತು OpenAI ಚಾಟ್ ಮಾದರಿಯ ಕಾರ್ಯನಿರ್ವಹಣೆಗಾಗಿ
- **ಒಂದು `ChatModel`**: ನಿಮ್ಮ MiniMax API ಕೀ, ಎಂಡ್‌ಪಾಯಿಂಟ್ ಮತ್ತು ಬೆಂಬಲಿತ ಮಾದರಿ ID ಬಳಸಿ MiniMax ಬಳಸುವಂತೆ ಸಂರಚಿಸಲಾಗಿದೆ
- **HTTP ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್ ಹೊಂದಿಸಿದ್ದೇವೆ**: ಇಲ್ಲಿರುವ MCP ಸರ್ವರ್‌ಗೆ ಸಂಪರ್ಕಿಸಿ `http://127.0.0.1:8080/mcp` Streamable HTTP ಬಳಸಿ.
- **MCP ಕ್ಲೈಂಟ್ ರಚಿಸಿದ್ದೇವೆ**: ಇದು ಸರ್ವರ್‌ನೊಂದಿಗಿನ ಸಂವಹನವನ್ನು ನಿರ್ವಹಿಸುತ್ತದೆ
- **LangChain4j ನ ಅಂತರ್ನಿರ್ಮಿತ MCP ಬೆಂಬಲವನ್ನು ಬಳಸಿದ್ದೇವೆ**: ಇದು LLMಗಳು ಮತ್ತು MCP ಸರ್ವರ್‌ಗಳ ನಡುವಿನ ಸಂಯೋಜನೆಯನ್ನು ಸರಳಗೊಳಿಸುತ್ತದೆ

#### Rust

ರಿಪೊಸಿಟರಿಯಲ್ಲಿ ಸೇರಿಸಿರುವ [Rust ಪರಿಹಾರವು](./solution/rust/README.md) ಇದನ್ನು
[first-server Rust ಮಾದರಿಯನ್ನು](../01-first-server/solution/rust/README.md) ಚೈಲ್ಡ್ ಪ್ರಕ್ರಿಯೆಯಾಗಿ
ಪ್ರಾರಂಭಿಸುತ್ತದೆ. ಅದರ ಪ್ರಾಜೆಕ್ಟ್‌ನಲ್ಲಿ ಈಗಾಗಲೇ ಈ ಅವಲಂಬನೆಗಳಿವೆ:

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> OpenAI ಗಾಗಿ ಅಧಿಕೃತ Rust ಲೈಬ್ರರಿ ಇಲ್ಲ, ಆದರೆ `async-openai` crate ಒಂದು [ಸಮುದಾಯದಿಂದ ನಿರ್ವಹಿಸಲ್ಪಡುವ ಲೈಬ್ರರಿಯಾಗಿದ್ದು](https://docs.rs/async-openai/latest/async_openai/) ಸಾಮಾನ್ಯವಾಗಿ ಬಳಸಲಾಗುತ್ತದೆ.

ಇದನ್ನು ತೆರೆಯಿರಿ `src/main.rs` ಫೈಲ್‌ನ ವಿಷಯವನ್ನು ಕೆಳಗಿನ ಕೋಡ್‌ನಿಂದ ಬದಲಾಯಿಸಿ:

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

ಈ ಕೋಡ್ MCP ಸರ್ವರ್ ಮತ್ತು LLM ಸಂವಹನಗಳಿಗಾಗಿ
Microsoft Foundry ಮಾದರಿ ನಿಯೋಜನೆಗೆ ಸಂಪರ್ಕಿಸುವ Rust ಅಪ್ಲಿಕೇಶನ್ ಅನ್ನು ಹೊಂದಿಸುತ್ತದೆ.

> [!IMPORTANT]
> ಚಲಾಯಿಸುವ ಮೊದಲು `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`ಮತ್ತು
> `AZURE_OPENAI_DEPLOYMENT` ಹೊಂದಿಸಿ.

ಚೆನ್ನಾಗಿದೆ, ಈಗ ಮುಂದಿನ ಹಂತವಾಗಿ ಸರ್ವರ್‌ನ ಸಾಮರ್ಥ್ಯಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡೋಣ.

### -2- ಸರ್ವರ್‌ನ ಸಾಮರ್ಥ್ಯಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡಿ

ಈಗ ಸರ್ವರ್‌ಗೆ ಸಂಪರ್ಕಿಸಿ ಅದರ ಸಾಮರ್ಥ್ಯಗಳನ್ನು ಕೇಳೋಣ:

#### TypeScript

ಸಂಪೂರ್ಣ ಸಾಧನ ಸ್ಕೀಮಾಗಳನ್ನು ಪಡೆಯಿರಿ. ಅವುಗಳ `properties` ಅನ್ನು ಮಾತ್ರ ಮಾದರಿಗೆ ಕಳುಹಿಸಬೇಡಿ:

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

ನಾವು ಸೇರಿಸಿದ್ದು ಇಲ್ಲಿದೆ:

- ಸಂಪನ್ಮೂಲಗಳು ಮತ್ತು ಸಾಧನಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡಿ ಅವನ್ನು ಮುದ್ರಿಸಿದ್ದೇವೆ. ಸಾಧನಗಳಿಗಾಗಿ, ನಾವು ಇದನ್ನೂ ಪಟ್ಟಿ ಮಾಡುತ್ತೇವೆ `input_schema` (MCP ಪ್ರೋಟೋಕಾಲ್‌ನಲ್ಲಿನ ಸಾಧನದ `inputSchema` ಅನ್ನು; ಅದನ್ನು ನಾವು ನಂತರ ಬಳಸುತ್ತೇವೆ.) ಅನ್ನು; ಅದನ್ನು ನಾವು ನಂತರ ಬಳಸುತ್ತೇವೆ.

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

ಹಿಂದಿನ ಕೋಡ್‌ನಲ್ಲಿ ನಾವು:

- MCP ಸರ್ವರ್‌ನಲ್ಲಿ ಲಭ್ಯವಿರುವ ಸಾಧನಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡಿದ್ದೇವೆ
- ಪ್ರತಿ ಸಾಧನಕ್ಕೆ ಹೆಸರು, ವಿವರಣೆ ಮತ್ತು ಅದರ ಸ್ಕೀಮಾವನ್ನು ಪಟ್ಟಿ ಮಾಡಿದ್ದೇವೆ. ಸಾಧನಗಳನ್ನು ಕರೆಯಲು ನಾವು ಇದನ್ನು ಶೀಘ್ರದಲ್ಲೇ ಬಳಸುತ್ತೇವೆ.

#### Java

ಈ ಬೋಧನಾ ತುಣುಕು ಅನುಮೋದನೆ ಕೇಳುವುದಿಲ್ಲ.
[Java ಪರಿಹಾರವು](./solution/java/README.md) ಮಾದರಿ ಸೂಚಿಸಿದ ಸಾಧನವನ್ನು ಕಾರ್ಯಗತಗೊಳಿಸುವ ಮೊದಲು
ಅನುಮೋದನೆ ಕಡ್ಡಾಯವಾಗುವಂತೆ ಒದಗಿಸುವವರನ್ನು ಸುತ್ತುವರಿಯುತ್ತದೆ.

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

ಹಿಂದಿನ ಕೋಡ್‌ನಲ್ಲಿ ನಾವು:

- ಒಂದು `McpToolProvider` MCP ಸರ್ವರ್‌ನಿಂದ ಎಲ್ಲ ಸಾಧನಗಳನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಕಂಡುಹಿಡಿದು ನೋಂದಾಯಿಸುವ
- ಸಾಧನ ಒದಗಿಸುವವರನ್ನು ರಚಿಸಿದ್ದೇವೆ. ಇದು MCP ಸಾಧನ ಸ್ಕೀಮಾಗಳು ಮತ್ತು LangChain4j ಸಾಧನ ಸ್ವರೂಪದ ನಡುವಿನ ಪರಿವರ್ತನೆಯನ್ನು ಆಂತರಿಕವಾಗಿ ನಿರ್ವಹಿಸುತ್ತದೆ
- ಈ ವಿಧಾನವು ಸಾಧನಗಳನ್ನು ಕೈಯಾರೆ ಪಟ್ಟಿ ಮಾಡುವ ಮತ್ತು ಪರಿವರ್ತಿಸುವ ಪ್ರಕ್ರಿಯೆಯನ್ನು ತೆಗೆದುಹಾಕುತ್ತದೆ

#### Rust

MCP ಸರ್ವರ್‌ನಿಂದ ಸಾಧನಗಳನ್ನು ಪಡೆಯಲು `list_tools` ವಿಧಾನವನ್ನು ಬಳಸಲಾಗುತ್ತದೆ. ನಿಮ್ಮ `main` ಫಂಕ್ಷನ್‌ನಲ್ಲಿ, MCP ಕ್ಲೈಂಟ್ ಹೊಂದಿಸಿದ ನಂತರ, ಈ ಕೆಳಗಿನ ಕೋಡ್ ಸೇರಿಸಿ:

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -3- ಸರ್ವರ್‌ನ ಸಾಮರ್ಥ್ಯಗಳನ್ನು LLM ಸಾಧನಗಳಾಗಿ ಪರಿವರ್ತಿಸಿ

ಸರ್ವರ್‌ನ ಸಾಮರ್ಥ್ಯಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡಿದ ನಂತರದ ಮುಂದಿನ ಹಂತವೆಂದರೆ, LLM ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವ ಸ್ವರೂಪಕ್ಕೆ ಅವುಗಳನ್ನು ಪರಿವರ್ತಿಸುವುದು. ಇದನ್ನು ಮಾಡಿದ ನಂತರ, ಈ ಸಾಮರ್ಥ್ಯಗಳನ್ನು ನಮ್ಮ LLMಗೆ ಸಾಧನಗಳಾಗಿ ಒದಗಿಸಬಹುದು.

#### TypeScript

ಸಂಪೂರ್ಣ MCP ಅನ್ನು `inputSchema` ಮಾದರಿ ಫಂಕ್ಷನ್‌ನ `parameters`ಆಗಿ ನೀಡಿ. ಇವುಗಳನ್ನು ಉಳಿಸಿಕೊಳ್ಳಿ `type`, `properties`, `required`ಮತ್ತು ಯಾವುದೇ ನೆಸ್ಟೆಡ್ ನಿರ್ಬಂಧಗಳನ್ನು ಹಾಗೆಯೇ ಇರಿಸಿ:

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

1. ಮೊದಲು, ಕೆಳಗಿನ ಪರಿವರ್ತಕ ಫಂಕ್ಷನ್ ರಚಿಸೋಣ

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

    ಮೇಲಿನ ಫಂಕ್ಷನ್‌ನಲ್ಲಿ, `convert_to_llm_tools` MCP ಸಾಧನದ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು LLM ಅರ್ಥಮಾಡಿಕೊಳ್ಳಬಹುದಾದ ಸ್ವರೂಪಕ್ಕೆ ಪರಿವರ್ತಿಸುತ್ತೇವೆ.

2. ಮುಂದೆ, ಈ ಫಂಕ್ಷನ್ ಬಳಸುವಂತೆ ನಮ್ಮ ಕ್ಲೈಂಟ್ ಕೋಡ್ ಅನ್ನು ಈ ರೀತಿ ನವೀಕರಿಸೋಣ:

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    ಇಲ್ಲಿ, ನಾವು ಒಂದು ಕರೆಯನ್ನು ಸೇರಿಸುತ್ತಿದ್ದೇವೆ `convert_to_llm_tool` MCP ಸಾಧನದ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ನಂತರ LLMಗೆ ನೀಡಬಹುದಾದ ಸ್ವರೂಪಕ್ಕೆ ಪರಿವರ್ತಿಸಲು.

#### .NET

1. MCP ಸಾಧನದ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು LLM ಅರ್ಥಮಾಡಿಕೊಳ್ಳಬಹುದಾದ ಸ್ವರೂಪಕ್ಕೆ ಪರಿವರ್ತಿಸುವ ಕೋಡ್ ಸೇರಿಸೋಣ

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

ಹಿಂದಿನ ಕೋಡ್‌ನಲ್ಲಿ ನಾವು:

- ಒಂದು ಫಂಕ್ಷನ್ ರಚಿಸಿದ್ದೇವೆ `ConvertFrom` ಅದು ಹೆಸರು, ವಿವರಣೆ ಮತ್ತು ಇನ್‌ಪುಟ್ ಸ್ಕೀಮಾವನ್ನು ಸ್ವೀಕರಿಸುತ್ತದೆ.
- ಒಂದು OpenAI `ChatTool` ಅನ್ನು MCP ಸಾಧನದ JSON ಸ್ಕೀಮಾದಿಂದ ರಚಿಸಿದ್ದೇವೆ.

2. ಮೇಲಿನ ಈ ಫಂಕ್ಷನ್‌ನ ಪ್ರಯೋಜನ ಪಡೆಯಲು, ಈಗಿರುವ ಕೆಲವು ಕೋಡ್‌ಗಳನ್ನು ಹೇಗೆ ನವೀಕರಿಸಬಹುದು ಎಂದು ನೋಡೋಣ:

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

ಹಿಂದಿನ ಕೋಡ್‌ನಲ್ಲಿ, ನಾವು:

- MCP ಸಾಧನದ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು LLM ಸಾಧನವಾಗಿ ಪರಿವರ್ತಿಸುವಂತೆ ಫಂಕ್ಷನ್ ಅನ್ನು ನವೀಕರಿಸಿದ್ದೇವೆ. ಸೇರಿಸಿದ ಕೋಡ್ ಅನ್ನು ಗಮನಿಸೋಣ:

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

ಸಂಪೂರ್ಣ `Tool.JsonSchema` ಅನ್ನು `ConvertFrom`ಗೆ ನೀಡಿ, ಜೊತೆಗೆ `type`, `properties`ಮತ್ತು `required`ಅನ್ನೂ ಸೇರಿಸಿ. ಕೇವಲ `properties` ಮಾತ್ರ ನೀಡಿದರೆ ಪರಿಶೀಲನಾ ನಿರ್ಬಂಧಗಳು ಕಳೆದುಹೋಗುತ್ತವೆ. ಸ್ಥಳೀಯ ಮಾದರಿ ಫಿಕ್ಸ್ಚರ್ ಈ ಸಂಪೂರ್ಣ ಸ್ಕೀಮಾವನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ.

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

ಹಿಂದಿನ ಕೋಡ್‌ನಲ್ಲಿ ನಾವು:

- ಒಂದು ಸರಳ `Bot` ಸ್ವಾಭಾವಿಕ ಭಾಷೆಯ ಸಂವಹನಗಳಿಗಾಗಿ ಇಂಟರ್‌ಫೇಸ್ ಅನ್ನು ವ್ಯಾಖ್ಯಾನಿಸಿದ್ದೇವೆ
- LangChain4j ನ `AiServices` ಅನ್ನು ಬಳಸಿ LLM ಅನ್ನು MCP ಸಾಧನ ಒದಗಿಸುವವರೊಂದಿಗೆ ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಜೋಡಿಸಿದ್ದೇವೆ
- ಫ್ರೇಮ್‌ವರ್ಕ್ ಸಾಧನ ಸ್ಕೀಮಾ ಪರಿವರ್ತನೆ ಮತ್ತು ಫಂಕ್ಷನ್ ಕರೆಯನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ, ಒಳಗಡೆಯೇ ನಿರ್ವಹಿಸುತ್ತದೆ
- ಈ ವಿಧಾನವು ಕೈಯಾರೆ ಸಾಧನಗಳನ್ನು ಪರಿವರ್ತಿಸುವ ಅಗತ್ಯವನ್ನು ನಿವಾರಿಸುತ್ತದೆ - MCP ಸಾಧನಗಳನ್ನು LLM-ಹೊಂದಾಣಿಕೆಯ ಸ್ವರೂಪಕ್ಕೆ ಪರಿವರ್ತಿಸುವ ಸಂಪೂರ್ಣ ಸಂಕೀರ್ಣತೆಯನ್ನು LangChain4j ನಿರ್ವಹಿಸುತ್ತದೆ

#### Rust

MCP ಸಾಧನದ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು LLM ಅರ್ಥಮಾಡಿಕೊಳ್ಳಬಹುದಾದ ಸ್ವರೂಪಕ್ಕೆ ಪರಿವರ್ತಿಸಲು, ಸಾಧನಗಳ ಪಟ್ಟಿಯನ್ನು ಫಾರ್ಮ್ಯಾಟ್ ಮಾಡುವ ಸಹಾಯಕ ಫಂಕ್ಷನ್ ಸೇರಿಸುತ್ತೇವೆ. ನಿಮ್ಮ `main.rs` ಫೈಲ್‌ನಲ್ಲಿ `main` ಫಂಕ್ಷನ್‌ನ ಕೆಳಗೆ, LLMಗೆ ವಿನಂತಿಗಳನ್ನು ಮಾಡುವಾಗ ಕರೆಯಲಾಗುವ ಈ ಕೆಳಗಿನ ಕೋಡ್ ಸೇರಿಸಿ:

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

ಚೆನ್ನಾಗಿದೆ, ಬಳಕೆದಾರರ ಯಾವುದೇ ವಿನಂತಿಗಳನ್ನು ನಿರ್ವಹಿಸಲು ನಾವು ಇನ್ನೂ ಸಿದ್ಧವಾಗಿಲ್ಲ; ಹಾಗಾಗಿ ಮುಂದಿನದಾಗಿ ಅದನ್ನು ನೋಡೋಣ.

### -4- ಬಳಕೆದಾರರ ಪ್ರಾಂಪ್ಟ್ ವಿನಂತಿಯನ್ನು ನಿರ್ವಹಿಸಿ

ಕೋಡ್‌ನ ಈ ಭಾಗದಲ್ಲಿ, ಬಳಕೆದಾರರ ವಿನಂತಿಗಳನ್ನು ನಿರ್ವಹಿಸುತ್ತೇವೆ.

#### TypeScript

ಈ [TypeScript ಪರಿಹಾರವು](./solution/typescript/README.md) ಮೌಲ್ಯೀಕರಿಸುತ್ತದೆ ಮತ್ತು ಕೇಳುತ್ತದೆ
ಮಾದರಿ ಒದಗಿಸಿದ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳಿಗೆ ಅನುಮೋದನೆಗಾಗಿ. ಕೆಳಗಿನ ಬೋಧನಾ ತುಣುಕು
ಸಾಧನಗಳನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಕರೆಯುತ್ತದೆ; ಅಡ್ಡಪರಿಣಾಮಗಳಿರುವ ಸಾಧನಗಳೊಂದಿಗೆ ಇದನ್ನು ಬಳಸಬೇಡಿ. ಸ್ಥಳೀಯ ಮಾದರಿ ಫಿಕ್ಸ್ಚರ್‌ಗಾಗಿ
`npm test` ಬಳಸಿ; Azure OpenAI ಲೈವ್ ಕರೆಗಳಿಗೆ
ರುಜುವಾತುಗಳು ಅಗತ್ಯ, ಮತ್ತು ಆ ಪರೀಕ್ಷೆಯಲ್ಲಿ ಅವುಗಳನ್ನು ಒಳಗೊಂಡಿಲ್ಲ.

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

1. LLM ಅನ್ನು ಕರೆಯಲು ಅಗತ್ಯವಿರುವ ಕೆಲವು ಆಮದುಗಳನ್ನು ಸೇರಿಸೋಣ

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. ಮುಂದೆ, LLM ಅನ್ನು ಕರೆಯುವ ಫಂಕ್ಷನ್ ಸೇರಿಸೋಣ. ಈ ಬೋಧನಾ ತುಣುಕು
    ಕರೆಗಳನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಕಾರ್ಯಗತಗೊಳಿಸುತ್ತದೆ;
    [Python ಪರಿಹಾರವು](./solution/python/README.md) ಬದಲಿಗೆ ಅನುಮೋದನೆ ಕಡ್ಡಾಯಗೊಳಿಸುತ್ತದೆ.
    ಈ ಉದಾಹರಣೆ
    ಸಕ್ರಿಯ `gpt-5.1` ಮಾದರಿಯನ್ನು ಬಳಸುತ್ತದೆ. ನಿಮ್ಮ ಅಪ್ಲಿಕೇಶನ್‌ಗಾಗಿ ಮಾದರಿಯನ್ನು ಆಯ್ಕೆಮಾಡುವಾಗ
    [Microsoft Foundry ಮಾದರಿ ನಿವೃತ್ತಿ ವೇಳಾಪಟ್ಟಿಯನ್ನು](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    ಪರಿಶೀಲಿಸಿ.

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

    ಹಿಂದಿನ ಕೋಡ್‌ನಲ್ಲಿ ನಾವು:

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. ಅಂತಿಮ ಹಂತ, ನಮ್ಮ ಮುಖ್ಯ ಕೋಡ್ ಅನ್ನು ನವೀಕರಿಸೋಣ:

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    ಅಲ್ಲಿ, ಅದು ಅಂತಿಮ ಹಂತವಾಗಿತ್ತು. ಮೇಲಿನ ಕೋಡ್‌ನಲ್ಲಿ ನಾವು:

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

ಕೆಳಗಿನ ಬೋಧನಾ ತುಣುಕುಗಳು ಅನುಮೋದನೆ ಇಲ್ಲದೆ ಸೂಚಿಸಲಾದ ಸಾಧನಗಳನ್ನು ಕಾರ್ಯಗತಗೊಳಿಸುತ್ತವೆ.
ಬಳಸಿ [.NET ಪರಿಹಾರ](./solution/dotnet/README.md) ಕಾರ್ಯಗತಗೊಳಿಸುವ ಮೊದಲು ಪರಿಶೀಲಿಸಿ ಮತ್ತು ಅನುಮೋದಿಸಲು
ಸಾಧನದ ಹೆಸರು ಮತ್ತು ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳನ್ನು.

1. LLM ಪ್ರಾಂಪ್ಟ್ ವಿನಂತಿಯನ್ನು ಮಾಡಲು ಕೆಲವು ಕೋಡ್ ನೋಡೋಣ:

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

    ಹಿಂದಿನ ಕೋಡ್‌ನಲ್ಲಿ ನಾವು:

    - Fetched tools from the MCP server, `var tools = await GetMcpTools()`.
    - Defined a user prompt `userMessage`.
    - Constructor an options object specifying model and tools.
    - Made a request towards the LLM.

2. ಕೊನೆಯ ಹಂತವಾಗಿ, ನಾವು ಫಂಕ್ಷನ್ ಕರೆಯಬೇಕೆಂದು LLM ಭಾವಿಸುತ್ತದೆಯೇ ಎಂದು ನೋಡೋಣ:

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

    ಹಿಂದಿನ ಕೋಡ್‌ನಲ್ಲಿ ನಾವು:

    - Looped through a list of function calls.
    - For each tool call, parse out name and arguments and call the tool on the MCP server using the MCP client. Finally we print the results.

ಸಂಪೂರ್ಣ ಕೋಡ್ ಇಲ್ಲಿದೆ:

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

ಹಿಂದಿನ ಕೋಡ್‌ನಲ್ಲಿ ನಾವು:

- MCP ಸರ್ವರ್ ಸಾಧನಗಳೊಂದಿಗೆ ಸಂವಹನ ನಡೆಸಲು ಸರಳ ನೈಸರ್ಗಿಕ ಭಾಷೆಯ ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಬಳಸಿದೆವು
- LangChain4j ಫ್ರೇಮ್‌ವರ್ಕ್ ಸ್ವಯಂಚಾಲಿತವಾಗಿ ನಿರ್ವಹಿಸುತ್ತದೆ:
  - ಅಗತ್ಯವಿದ್ದಾಗ ಬಳಕೆದಾರರ ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಸಾಧನ ಕರೆಗಳಾಗಿ ಪರಿವರ್ತಿಸುವುದನ್ನು
  - LLM ನಿರ್ಧಾರದ ಆಧಾರದ ಮೇಲೆ ಸೂಕ್ತ MCP ಸಾಧನಗಳನ್ನು ಕರೆಯುವುದನ್ನು
  - LLM ಮತ್ತು MCP ಸರ್ವರ್ ನಡುವಿನ ಸಂಭಾಷಣೆಯ ಹರಿವನ್ನು ನಿರ್ವಹಿಸುವುದನ್ನು
- ಆ `bot.chat()` ವಿಧಾನವು MCP ಸಾಧನಗಳ ಕಾರ್ಯಗತಗೊಳಿಸುವಿಕೆಯ ಫಲಿತಾಂಶಗಳನ್ನು ಒಳಗೊಂಡಿರಬಹುದಾದ ನೈಸರ್ಗಿಕ ಭಾಷೆಯ ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ಹಿಂದಿರುಗಿಸುತ್ತದೆ
- ಈ ವಿಧಾನವು ಬಳಕೆದಾರರಿಗೆ ಉತ್ತಮ ಅನುಭವವನ್ನು ಒದಗಿಸುತ್ತದೆ; ಏಕೆಂದರೆ ಆಧಾರವಾಗಿರುವ MCP ಕಾರ್ಯಗತಗೊಳಿಸುವಿಕೆಯ ಬಗ್ಗೆ ತಿಳಿಯದೆ, ಬಳಕೆದಾರರು ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಬಳಸಬಹುದು

ಸಂಪೂರ್ಣ ಕ್ಲೈಂಟ್‌ಗಾಗಿ, ಇದರಲ್ಲಿ `Bot` ಇಂಟರ್ಫೇಸ್ ಸೇರಿ, ನೋಡಿ
[Java ಪರಿಹಾರ ಮಾರ್ಗದರ್ಶಿ](./solution/java/README.md).

#### Rust

ಹೆಚ್ಚಿನ ಕೆಲಸ ನಡೆಯುವ ಸ್ಥಳ ಇದೇ. ನಾವು ಆರಂಭಿಕ ಬಳಕೆದಾರರ ಪ್ರಾಂಪ್ಟ್‌ನೊಂದಿಗೆ LLM ಅನ್ನು ಕರೆಯುತ್ತೇವೆ, ನಂತರ ಯಾವುದೇ ಸಾಧನಗಳನ್ನು ಕರೆಯಬೇಕಿದೆಯೇ ಎಂದು ತಿಳಿಯಲು ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಪ್ರಕ್ರಿಯೆಗೊಳಿಸುತ್ತೇವೆ. ಅಗತ್ಯವಿದ್ದರೆ, ಆ ಸಾಧನಗಳನ್ನು ಕರೆದು, ಇನ್ನು ಯಾವುದೇ ಸಾಧನ ಕರೆಗಳು ಅಗತ್ಯವಿಲ್ಲದೆ ಅಂತಿಮ ಪ್ರತಿಕ್ರಿಯೆ ದೊರೆಯುವವರೆಗೆ LLM ಜೊತೆಗಿನ ಸಂಭಾಷಣೆಯನ್ನು ಮುಂದುವರಿಸುತ್ತೇವೆ.

ಕೆಳಗಿನ ಬೋಧನಾ ತುಣುಕು ಸೂಚಿಸಲಾದ ಸಾಧನಗಳನ್ನು ಅನುಮೋದನೆ ಇಲ್ಲದೆ ಕಾರ್ಯಗತಗೊಳಿಸುತ್ತದೆ.
ಬಳಸಿ [Rust ಪರಿಹಾರ](./solution/rust/README.md) ಪರಿಶೀಲಿಸಿ ಮತ್ತು ಅನುಮೋದಿಸಲು
ಸಾಧನದ ಹೆಸರು ಮತ್ತು ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳನ್ನು.

ನಾವು LLM ಗೆ ಹಲವು ಬಾರಿ ಕರೆ ಮಾಡಲಿರುವುದರಿಂದ, LLM ಕರೆಯನ್ನು ನಿರ್ವಹಿಸುವ ಫಂಕ್ಷನ್ ಅನ್ನು ವ್ಯಾಖ್ಯಾನಿಸೋಣ. ನಿಮ್ಮ `main.rs` ಫೈಲ್‌ಗೆ ಈ ಫಂಕ್ಷನ್ ಸೇರಿಸಿ:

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

ಈ ಫಂಕ್ಷನ್ LLM ಕ್ಲೈಂಟ್, ಸಂದೇಶಗಳ ಪಟ್ಟಿಯನ್ನು (ಬಳಕೆದಾರರ ಪ್ರಾಂಪ್ಟ್ ಸೇರಿದಂತೆ)ಮತ್ತು MCP ಸರ್ವರ್‌ನ ಸಾಧನಗಳನ್ನು ತೆಗೆದುಕೊಂಡು, LLM ಗೆ ವಿನಂತಿಯನ್ನು ಕಳುಹಿಸಿ, ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಹಿಂದಿರುಗಿಸುತ್ತದೆ.

ಇವುಗಳ ಒಂದು ಸರಣಿಯನ್ನು `choices`ಒಳಗೊಂಡಿರುತ್ತದೆ. ಯಾವುದಾದರೂ `tool_calls` ಇವೆಯೇ ಎಂದು ತಿಳಿಯಲು ನಾವು ಫಲಿತಾಂಶವನ್ನು ಪ್ರಕ್ರಿಯೆಗೊಳಿಸಬೇಕು. ಇದರಿಂದ ನಿರ್ದಿಷ್ಟ ಸಾಧನವನ್ನು ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳೊಂದಿಗೆ ಕರೆಯಬೇಕೆಂದು LLM ವಿನಂತಿಸುತ್ತಿದೆಯೇ ಎಂದು ತಿಳಿಯುತ್ತದೆ. LLM ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ನಿರ್ವಹಿಸುವ ಫಂಕ್ಷನ್ ಅನ್ನು ವ್ಯಾಖ್ಯಾನಿಸಲು, ನಿಮ್ಮ `main.rs` ಫೈಲ್‌ನ ಕೊನೆಯಲ್ಲಿ ಕೆಳಗಿನ ಕೋಡ್ ಸೇರಿಸಿ:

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

ಇದ್ದರೆ `tool_calls` ಅವು, ಸಾಧನದ ಮಾಹಿತಿಯನ್ನು ಹೊರತೆಗೆದು, ಸಾಧನದ ವಿನಂತಿಯೊಂದಿಗೆ MCP ಸರ್ವರ್ ಅನ್ನು ಕರೆದು, ಫಲಿತಾಂಶಗಳನ್ನು ಸಂಭಾಷಣೆಯ ಸಂದೇಶಗಳಿಗೆ ಸೇರಿಸುತ್ತದೆ. ನಂತರ ಅದು LLM ಜೊತೆಗಿನ ಸಂಭಾಷಣೆಯನ್ನು ಮುಂದುವರಿಸುತ್ತದೆ ಮತ್ತು ಸಹಾಯಕನ ಪ್ರತಿಕ್ರಿಯೆ ಹಾಗೂ ಸಾಧನ ಕರೆಗಳ ಫಲಿತಾಂಶಗಳೊಂದಿಗೆ ಸಂದೇಶಗಳನ್ನು ನವೀಕರಿಸುತ್ತದೆ.

MCP ಕರೆಗಳಿಗಾಗಿ LLM ಹಿಂದಿರುಗಿಸುವ ಸಾಧನ ಕರೆ ಮಾಹಿತಿಯನ್ನು ಹೊರತೆಗೆಯಲು, ಕರೆಯನ್ನು ಮಾಡಲು ಬೇಕಾದ ಎಲ್ಲವನ್ನೂ ಪಡೆಯುವ ಮತ್ತೊಂದು ಸಹಾಯಕ ಫಂಕ್ಷನ್ ಅನ್ನು ಸೇರಿಸುತ್ತೇವೆ. ನಿಮ್ಮ `main.rs` ಫೈಲ್‌ನ ಕೊನೆಯಲ್ಲಿ ಕೆಳಗಿನ ಕೋಡ್ ಸೇರಿಸಿ:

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

ಎಲ್ಲಾ ಭಾಗಗಳು ಸಿದ್ಧವಾಗಿರುವುದರಿಂದ, ಈಗ ಆರಂಭಿಕ ಬಳಕೆದಾರರ ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು ನಿರ್ವಹಿಸಿ LLM ಅನ್ನು ಕರೆಯಬಹುದು. ನಿಮ್ಮ `main` ಫಂಕ್ಷನ್‌ಗೆ ಕೆಳಗಿನ ಕೋಡ್ ಸೇರಿಸಿ:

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

ಇದು ಎರಡು ಸಂಖ್ಯೆಗಳ ಮೊತ್ತವನ್ನು ಕೇಳುವ ಆರಂಭಿಕ ಬಳಕೆದಾರರ ಪ್ರಾಂಪ್ಟ್‌ನೊಂದಿಗೆ LLM ಅನ್ನು ವಿಚಾರಿಸುತ್ತದೆ ಮತ್ತು ಸಾಧನ ಕರೆಗಳನ್ನು ಕ್ರಿಯಾತ್ಮಕವಾಗಿ ನಿರ್ವಹಿಸಲು ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಪ್ರಕ್ರಿಯೆಗೊಳಿಸುತ್ತದೆ.

ಅದ್ಭುತ, ನೀವು ಇದನ್ನು ಸಾಧಿಸಿದ್ದೀರಿ!

## ಕಾರ್ಯಯೋಜನೆ

ಅಭ್ಯಾಸದಲ್ಲಿನ ಕೋಡ್ ತೆಗೆದುಕೊಂಡು, ಇನ್ನಷ್ಟು ಸಾಧನಗಳನ್ನು ಸೇರಿಸಿ ಸರ್ವರ್ ಅನ್ನು ವಿಸ್ತರಿಸಿ. ನಂತರ ಅಭ್ಯಾಸದಲ್ಲಿರುವಂತೆ LLM ಹೊಂದಿರುವ ಕ್ಲೈಂಟ್ ರಚಿಸಿ, ಮತ್ತು ನಿಮ್ಮ ಸರ್ವರ್‌ನ ಎಲ್ಲ ಸಾಧನಗಳು ಕ್ರಿಯಾತ್ಮಕವಾಗಿ ಕರೆಯಲ್ಪಡುತ್ತಿವೆಯೇ ಎಂದು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಲು ಬೇರೆ ಬೇರೆ ಪ್ರಾಂಪ್ಟ್‌ಗಳೊಂದಿಗೆ ಪರೀಕ್ಷಿಸಿ. ಈ ರೀತಿಯ ಕ್ಲೈಂಟ್ ನಿರ್ಮಾಣವು ಬಳಕೆದಾರರಿಗೆ ಉತ್ತಮ ಅನುಭವ ನೀಡುತ್ತದೆ; ಏಕೆಂದರೆ ಅವರು ನಿಖರವಾದ ಕ್ಲೈಂಟ್ ಆಜ್ಞೆಗಳ ಬದಲಿಗೆ ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಬಳಸಬಹುದು ಮತ್ತು ಯಾವುದೇ MCP ಸರ್ವರ್ ಕರೆಯಲ್ಪಡುತ್ತಿದೆ ಎಂಬುದನ್ನು ತಿಳಿಯಬೇಕಾಗಿಲ್ಲ.

## ಪರಿಹಾರ

[ಪರಿಹಾರ](./solution/README.md)

## ಮುಖ್ಯ ಅಂಶಗಳು

- ನಿಮ್ಮ ಕ್ಲೈಂಟ್‌ಗೆ LLM ಸೇರಿಸುವುದರಿಂದ, ಬಳಕೆದಾರರು MCP ಸರ್ವರ್‌ಗಳೊಂದಿಗೆ ಉತ್ತಮವಾಗಿ ಸಂವಹನ ನಡೆಸಬಹುದು.
- MCP ಸರ್ವರ್‌ನ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು LLM ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವ ರೂಪಕ್ಕೆ ಪರಿವರ್ತಿಸಬೇಕು.

## ನಿಮ್ಮ ತಿಳುವಳಿಕೆಯನ್ನು ಪರಿಶೀಲಿಸಿ

ಮಾದರಿಯು MCP ಸಾಧನವನ್ನು ನೇರವಾಗಿ ಕಾರ್ಯಗತಗೊಳಿಸುತ್ತದೆಯೇ? ಇಲ್ಲ. ಕ್ಲೈಂಟ್ ಮಾದರಿಯ ಸಾಧನ ಆಯ್ಕೆಯನ್ನು ಸ್ವೀಕರಿಸಿ
ಸರ್ವರ್ ಅನ್ನು ಕರೆಯುತ್ತದೆ. ಕೆಲವು ಕ್ಲೈಂಟ್‌ಗಳು ಫಲಿತಾಂಶವನ್ನು
ಮಾದರಿಗೆ ಹಿಂದಿರುಗಿಸುತ್ತವೆ; TypeScript ಮತ್ತು .NET ಉದಾಹರಣೆಗಳು ಅದನ್ನು ಮುದ್ರಿಸುತ್ತವೆ.

## ಮಾದರಿಗಳು

- [Java ಕ್ಯಾಲ್ಕುಲೇಟರ್](../samples/java/calculator/README.md)
- [.NET ಕ್ಯಾಲ್ಕುಲೇಟರ್](../../../../03-GettingStarted/samples/csharp)
- [JavaScript ಕ್ಯಾಲ್ಕುಲೇಟರ್](../samples/javascript/README.md)
- [TypeScript ಕ್ಯಾಲ್ಕುಲೇಟರ್](../samples/typescript/README.md)
- [Python ಕ್ಯಾಲ್ಕುಲೇಟರ್](../../../../03-GettingStarted/samples/python)
- [Rust ಕ್ಯಾಲ್ಕುಲೇಟರ್](../../../../03-GettingStarted/samples/rust)

## ಹೆಚ್ಚುವರಿ ಸಂಪನ್ಮೂಲಗಳು

## ಮುಂದೇನು

- ಮುಂದೆ: [Visual Studio Code ಬಳಸಿ ಸರ್ವರ್ ಅನ್ನು ಬಳಸುವುದು](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->