# LLM ਨਾਲ ਕਲਾਇੰਟ ਬਣਾਉਣਾ

ਇਹ ਪਾਠ ਇਸ ਨੂੰ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP ਵਿਸ਼ੇਸ਼ਣ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ਪੱਧਰ:** ਸ਼ੁਰੂਆਤੀ। **ਅਨੁਮਾਨਿਤ ਸਮਾਂ:** 45–90 ਮਿੰਟ, ਸੈੱਟਅੱਪ ਨੂੰ ਛੱਡ ਕੇ
ਅਤੇ ਸੇਵਾ ਦੀ ਵਿਵਸਥਾ। **ਪੂਰਵ-ਲੋੜ:** [ਕਲਾਇੰਟ ਬਣਾਉਣਾ](../02-client/README.md).
ਕੁਝ ਉਦਾਹਰਣਾਂ ਲਈ ਬਾਹਰੀ ਮਾਡਲ ਸੇਵਾ ਅਤੇ ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ।

**ਸਿੱਖਣ ਦੀ ਯਾਤਰਾ:** [ਪਿਛਲਾ: ਕਲਾਇੰਟ ਬਣਾਓ](../02-client/README.md) |
[ਅਗਲਾ: VS Code](../04-vscode/README.md).

> [!NOTE]
> Java ਕਲਾਇੰਟ ਉਦਾਹਰਣਾਂ Streamable HTTP ਰਾਹੀਂ ਕਨੈਕਟ ਹੁੰਦੀਆਂ ਹਨ
> `http://127.0.0.1:8080/mcp`। Java ਕੈਲਕੁਲੇਟਰ ਸਰਵਰ MCP ਲਈ ਗੱਲਬਾਤ ਕਰਦਾ ਹੈ
> `2026-07-28` ਆਧੁਨਿਕ ਖੋਜ ਰਾਹੀਂ, ਬਿਨਾਂ ਕਿਸੇ ਪੁਰਾਣੇ ਵਿਕਲਪਕ ਢੰਗ ਦੇ।

ਹੁਣ ਤੱਕ, ਤੁਸੀਂ ਇੱਕ ਸਰਵਰ ਅਤੇ ਉਸਨੂੰ ਸਿੱਧਾ ਕਾਲ ਕਰਨ ਵਾਲਾ ਕਲਾਇੰਟ ਬਣਾਇਆ ਹੈ। ਇਸ
ਪਾਠ ਵਿੱਚ, ਤੁਸੀਂ ਕਲਾਇੰਟ ਵਿੱਚ ਇੱਕ ਵੱਡਾ ਭਾਸ਼ਾਈ ਮਾਡਲ (LLM) ਸ਼ਾਮਲ ਕਰਦੇ ਹੋ। ਮਾਡਲ ਇਹ ਕਰ ਸਕਦਾ ਹੈ
ਕੁਦਰਤੀ ਭਾਸ਼ਾ ਵਿੱਚ ਦਿੱਤੀ ਬੇਨਤੀ ਨੂੰ ਸਮਝਣਾ ਅਤੇ MCP ਟੂਲ ਦਾ ਸੁਝਾਅ ਦੇਣਾ; ਕਲਾਇੰਟ
ਫਿਰ ਉਸ ਟੂਲ ਕਾਲ ਨੂੰ ਸਰਵਰ ਨੂੰ ਭੇਜਦਾ ਹੈ। ਅਸਰ ਪੈਦਾ ਕਰਨ ਵਾਲੀਆਂ ਕਾਰਵਾਈਆਂ ਦੀ ਇਜਾਜ਼ਤ ਦੇਣ ਤੋਂ ਪਹਿਲਾਂ
ਟੂਲ ਕਾਲਾਂ ਦੀ ਸਮੀਖਿਆ ਕਰੋ। Python, TypeScript, .NET, Java ਅਤੇ Rust
ਹੱਲ ਮਨਜ਼ੂਰੀ ਮੰਗਦੇ ਹਨ। ਇਸ ਅਭਿਆਸ ਲਈ ਸਿਰਫ਼ ਭਰੋਸੇਯੋਗ, ਗੈਰ-ਵਿਨਾਸ਼ਕਾਰੀ ਟੂਲ ਵਰਤੋ।
ਹੇਠਾਂ ਦਿੱਤੇ ਸਿਖਲਾਈ ਵਾਲੇ ਟੁਕੜਿਆਂ ਵਿੱਚ ਮਨਜ਼ੂਰੀ ਦੀਆਂ ਇਹ ਜਾਂਚਾਂ ਹਰ ਥਾਂ ਸ਼ਾਮਲ ਨਹੀਂ ਹਨ;
ਬਿਨਾਂ ਸੁਰੱਖਿਆ ਵਾਲੇ ਟੁਕੜੇ ਦੀ ਨਕਲ ਕਰਨ ਦੀ ਬਜਾਏ ਲਿੰਕ ਕੀਤੇ ਪੂਰੇ ਹੱਲ ਵਰਤੋ।
ਪ੍ਰੌਂਪਟ, ਟੂਲ ਦੀਆਂ ਪਰਿਭਾਸ਼ਾਵਾਂ ਅਤੇ ਕੁਝ ਉਦਾਹਰਣਾਂ ਵਿੱਚ ਟੂਲ ਦੇ ਨਤੀਜੇ ਵੀ ਮਾਡਲ ਪ੍ਰਦਾਤਾ ਨੂੰ ਭੇਜੇ ਜਾਂਦੇ ਹਨ।
ਸੰਵੇਦਨਸ਼ੀਲ ਡਾਟਾ ਨਾ ਵਰਤੋ ਅਤੇ ਪ੍ਰਦਾਤਾ ਦੀਆਂ ਸ਼ਰਤਾਂ ਅਤੇ ਲਾਗਤਾਂ ਦੀ ਜਾਂਚ ਕਰੋ।

## ਸੰਖੇਪ ਜਾਣਕਾਰੀ

ਸਿੱਖੋ ਕਿ ਕਲਾਇੰਟ ਸਰਵਰ ਦੇ ਟੂਲ ਮਾਡਲ ਨੂੰ ਕਿਵੇਂ ਪੇਸ਼ ਕਰਦਾ ਹੈ ਅਤੇ ਸੁਝਾਈ ਗਈ
ਟੂਲ ਕਾਲ ਨੂੰ ਕਿਵੇਂ ਸੰਭਾਲਦਾ ਹੈ।

## ਸਿੱਖਣ ਦੇ ਉਦੇਸ਼

ਇਸ ਪਾਠ ਦੇ ਅੰਤ ਤੱਕ, ਤੁਸੀਂ ਇਹ ਕਰ ਸਕੋਗੇ:

- LLM ਨਾਲ ਕਲਾਇੰਟ ਬਣਾਉਣਾ।
- LLM ਦੀ ਵਰਤੋਂ ਕਰਕੇ MCP ਸਰਵਰ ਨਾਲ ਸੁਚਾਰੂ ਢੰਗ ਨਾਲ ਗੱਲਬਾਤ ਕਰਨਾ।
- ਕਲਾਇੰਟ ਪਾਸੇ ਅੰਤਿਮ ਵਰਤੋਂਕਾਰ ਲਈ ਬਿਹਤਰ ਅਨੁਭਵ ਦੇਣਾ।

## ਤਰੀਕਾ

ਇਸ ਤਰ੍ਹਾਂ ਕਲਾਇੰਟ ਸਰਵਰ ਨਾਲ ਗੱਲਬਾਤ ਕਰੇਗਾ:

1. ਸਰਵਰ ਨਾਲ ਕਨੈਕਟ ਕਰੋ ਅਤੇ ਉਸਦੇ ਟੂਲਾਂ ਅਤੇ ਇਨਪੁੱਟ ਸਕੀਮਾਵਾਂ ਦੀ ਸੂਚੀ ਲਵੋ।
1. ਵਰਤੋਂਕਾਰ ਦੀ ਬੇਨਤੀ ਅਤੇ ਟੂਲ ਦੀਆਂ ਪਰਿਭਾਸ਼ਾਵਾਂ ਮਾਡਲ ਨੂੰ ਭੇਜੋ।
1. ਜੇ ਮਾਡਲ ਕਿਸੇ ਟੂਲ ਕਾਲ ਦਾ ਸੁਝਾਅ ਦੇਵੇ, ਤਾਂ ਉਹ ਕਾਲ ਸਰਵਰ ਨੂੰ ਭੇਜੋ।
1. ਸਰਵਰ ਵੱਲੋਂ ਵਾਪਸ ਕੀਤੇ ਨਤੀਜੇ ਦੀ ਜਾਂਚ ਕਰੋ।

## ਅਭਿਆਸ: LLM ਨਾਲ ਕਲਾਇੰਟ ਬਣਾਉਣਾ

ਇਸ ਅਭਿਆਸ ਵਿੱਚ, ਅਸੀਂ ਆਪਣੇ ਕਲਾਇੰਟ ਵਿੱਚ LLM ਸ਼ਾਮਲ ਕਰਨਾ ਸਿੱਖਾਂਗੇ।
ਇੱਕ ਭਾਸ਼ਾ ਚੁਣੋ ਅਤੇ ਨਿਰਭਰਤਾਵਾਂ, ਕਮਾਂਡਾਂ,
ਉਮੀਦ ਕੀਤੇ ਵਿਹਾਰ ਅਤੇ ਸਮੱਸਿਆ-ਨਿਵਾਰਣ ਲਈ ਉਸਦੀ ਲਿੰਕ ਕੀਤੀ ਹੱਲ-ਗਾਈਡ ਦੀ ਪਾਲਣਾ ਕਰੋ। ਇਹ ਕੋਡ ਦੇ ਟੁਕੜੇ
ਹਰ ਕਦਮ ਦਿਖਾਉਂਦੇ ਹਨ; ਇਹ ਸਾਰੇ ਆਪਣੇ ਆਪ ਚੱਲਣ ਵਾਲੇ ਪ੍ਰੋਗਰਾਮ ਨਹੀਂ ਹਨ।

### ਆਪਣੇ ਮਾਡਲ ਪ੍ਰਦਾਤਾ ਦੀ ਸੰਰਚਨਾ ਕਰੋ

TypeScript, .NET ਅਤੇ Rust ਉਦਾਹਰਣਾਂ Microsoft Foundry ਵਰਤਦੀਆਂ ਹਨ।
[Python ਉਦਾਹਰਣ](./solution/python/README.md) OpenAI-ਅਨੁਕੂਲ ਪ੍ਰਦਾਤਾ
ਦੀ ਵਰਤੋਂ ਕਰਦੀ ਹੈ, ਅਤੇ ਹੇਠਾਂ ਦਿੱਤੀ Java ਉਦਾਹਰਣ MiniMax ਵਰਤਦੀ ਹੈ। ਸਿਰਫ਼
ਆਪਣੀ ਚੁਣੀ ਹੋਈ ਭਾਸ਼ਾ ਲਈ ਲੋੜੀਂਦੇ ਪ੍ਰਦਾਤਾ ਦੀ ਸੰਰਚਨਾ ਕਰੋ।

TypeScript, .NET ਜਾਂ Rust ਲਈ Microsoft Foundry ਸਰੋਤ ਬਣਾਓ,
ਕੋਈ ਸਰਗਰਮ ਮਾਡਲ ਜਿਵੇਂ `gpt-5.1`ਤੈਨਾਤ ਕਰੋ ਅਤੇ ਇਹ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਸੈੱਟ ਕਰੋ:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

API ਕਾਲਾਂ ਵਿੱਚ ਤੈਨਾਤੀ ਦਾ ਨਾਮ ਵਰਤੋ। ਇਹ ਅੰਦਰੂਨੀ ਮਾਡਲ ਦੇ
ਨਾਮ ਤੋਂ ਵੱਖਰਾ ਹੋ ਸਕਦਾ ਹੈ। ਮਾਡਲ ਚੁਣਨ ਤੋਂ ਪਹਿਲਾਂ
[Microsoft Foundry ਦੇ ਮਾਡਲ ਰਿਟਾਇਰਮੈਂਟ ਸ਼ਡਿਊਲ](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
ਦੀ ਸਮੀਖਿਆ ਕਰੋ।

GitHub Models ਨੂੰ 30 ਜੁਲਾਈ, 2026 ਨੂੰ ਰਿਟਾਇਰ ਕਰ ਦਿੱਤਾ ਗਿਆ ਸੀ।

### -1- ਸਰਵਰ ਨਾਲ ਕਨੈਕਟ ਕਰੋ

ਆਓ ਪਹਿਲਾਂ ਆਪਣਾ ਕਲਾਇੰਟ ਬਣਾਈਏ:

#### TypeScript

ਵਰਤੋ [ਚੱਲਣਯੋਗ TypeScript ਹੱਲ](solution/typescript/README.md) Node.js 26.14.0 ਨਾਲ। ਇਹ ਵਰਤਦਾ ਹੈ `@modelcontextprotocol/client@2.4.0` ਅਤੇ ਆਧੁਨਿਕ ਖੋਜ ਨੂੰ ਨਿਰਧਾਰਤ ਕਰਦਾ ਹੈ:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

ਵਰਤੋ [Python ਹੱਲ-ਗਾਈਡ](./solution/python/README.md) ਇੰਸਟਾਲ ਕਰਨ ਲਈ
ਨਿਰਭਰਤਾਵਾਂ, ਪ੍ਰਦਾਤਾ ਦੀ ਸੰਰਚਨਾ ਅਤੇ ਪੂਰਾ ਕਲਾਇੰਟ ਚਲਾਉਣ ਲਈ।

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

ਪਿਛਲੇ ਕੋਡ ਵਿੱਚ ਅਸੀਂ:

- MCP ਲਈ ਲੋੜੀਂਦੀਆਂ ਲਾਇਬ੍ਰੇਰੀਆਂ ਇੰਪੋਰਟ ਕੀਤੀਆਂ
- ਇੱਕ ਕਲਾਇੰਟ ਬਣਾਇਆ

#### .NET

ਵਰਤੋ [.NET ਹੱਲ-ਗਾਈਡ](./solution/dotnet/README.md) ਨੂੰ ਬਣਾਉਣ ਲਈ
ਉਦਾਹਰਣ ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ ਸਰਵਰ ਅਤੇ ਕਲਾਇੰਟ।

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

ਕੈਲਕੁਲੇਟਰ ਸਰਵਰ ਨੂੰ ਇਸ ਤਰ੍ਹਾਂ ਸ਼ੁਰੂ ਕਰੋ ਜਿਵੇਂ
[Java ਹੱਲ-ਗਾਈਡ](./solution/java/README.md).

ਵਿੱਚ ਦੱਸਿਆ ਗਿਆ ਹੈ। ਪਹਿਲਾਂ, ਤੁਹਾਨੂੰ ਆਪਣੇ `pom.xml` ਫ਼ਾਈਲ ਵਿੱਚ LangChain4j ਨਿਰਭਰਤਾਵਾਂ ਸ਼ਾਮਲ ਕਰਨੀਆਂ ਪੈਣਗੀਆਂ। MCP ਏਕੀਕਰਨ ਅਤੇ OpenAI-ਅਨੁਕੂਲ MiniMax API ਲਈ ਇਹ ਨਿਰਭਰਤਾਵਾਂ ਸ਼ਾਮਲ ਕਰੋ:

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

ਆਪਣੀ MiniMax API ਕੁੰਜੀ ਅਤੇ ਚਾਹੋ ਤਾਂ ਐਂਡਪੌਇੰਟ ਅਤੇ ਮਾਡਲ ਸੈੱਟ ਕਰੋ।
ਮੂਲ ਮਾਡਲ ਹੈ `MiniMax-M3.1-Flash`; ਹੋਰ `MiniMax-M3` ਮੌਜੂਦਾ ਮਾਡਲ ਲਈ ਵਰਤੋ
। ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਦਿੱਤੇ ਪੁਰਾਣੇ ਜਾਂ ਕਸਟਮ `MINIMAX_MODEL_ID` ਮੁੱਲ ਬਿਨਾਂ ਬਦਲੇ ਅੱਗੇ ਭੇਜੇ ਜਾਂਦੇ ਹਨ
। ਉਪਲਬਧਤਾ ਤੁਹਾਡੇ ਐਂਡਪੌਇੰਟ 'ਤੇ ਨਿਰਭਰ ਕਰਦੀ ਹੈ। ਜੇ `OPENAI_BASE_URL`
ਸੈੱਟ ਨਹੀਂ ਹੈ, ਤਾਂ `MINIMAX_REGION` ਸਮਰਥਨ ਕਰਦਾ ਹੈ `global_en` ਅਤੇ `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

ਖੇਤਰ ਅਨੁਸਾਰ ਐਂਡਪੌਇੰਟ ਚੁਣਨ ਲਈ, ਇਸ ਦੀ ਬਜਾਏ ਇਸਨੂੰ ਛੱਡ ਦਿਓ `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

ਫਿਰ ਆਪਣੀ Java ਕਲਾਇੰਟ ਕਲਾਸ ਬਣਾਓ:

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

ਪਿਛਲੇ ਕੋਡ ਵਿੱਚ ਅਸੀਂ:

- **LangChain4j ਨਿਰਭਰਤਾਵਾਂ ਸ਼ਾਮਲ ਕੀਤੀਆਂ**: MCP ਏਕੀਕਰਨ ਅਤੇ OpenAI-ਅਨੁਕੂਲ MiniMax API ਲਈ ਲੋੜੀਂਦੀਆਂ
- **LangChain4j ਲਾਇਬ੍ਰੇਰੀਆਂ ਇੰਪੋਰਟ ਕੀਤੀਆਂ**: MCP ਏਕੀਕਰਨ ਅਤੇ OpenAI ਚੈਟ ਮਾਡਲ ਦੀ ਕਾਰਗੁਜ਼ਾਰੀ ਲਈ
- **ਇੱਕ `ChatModel`**: ਬਣਾਇਆ, ਜਿਸਨੂੰ ਤੁਹਾਡੀ MiniMax API ਕੁੰਜੀ, ਐਂਡਪੌਇੰਟ ਅਤੇ ਸਮਰਥਿਤ ਮਾਡਲ ID ਨਾਲ MiniMax ਵਰਤਣ ਲਈ ਸੰਰਚਿਤ ਕੀਤਾ
- **HTTP ਟ੍ਰਾਂਸਪੋਰਟ ਸੈੱਟ ਅੱਪ ਕੀਤਾ**: MCP ਸਰਵਰ ਨਾਲ ਇੱਥੇ ਕਨੈਕਟ ਕਰਨ ਲਈ `http://127.0.0.1:8080/mcp` Streamable HTTP ਵਰਤ ਕੇ।
- **ਇੱਕ MCP ਕਲਾਇੰਟ ਬਣਾਇਆ**: ਜੋ ਸਰਵਰ ਨਾਲ ਸੰਚਾਰ ਸੰਭਾਲੇਗਾ
- **LangChain4j ਦੀ ਅੰਦਰ-ਬਣੀ MCP ਸਹਾਇਤਾ ਵਰਤੀ**: ਜੋ LLM ਅਤੇ MCP ਸਰਵਰਾਂ ਵਿਚਕਾਰ ਏਕੀਕਰਨ ਨੂੰ ਸਰਲ ਬਣਾਉਂਦੀ ਹੈ

#### Rust

ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ ਮੌਜੂਦ [Rust ਹੱਲ](./solution/rust/README.md) ਚਲਾਉਂਦਾ ਹੈ
[ਪਹਿਲਾ-ਸਰਵਰ Rust ਨਮੂਨਾ](../01-first-server/solution/rust/README.md) ਇੱਕ
ਚਾਈਲਡ ਪ੍ਰਕਿਰਿਆ ਵਜੋਂ। ਇਸਦੇ ਪ੍ਰੋਜੈਕਟ ਵਿੱਚ ਪਹਿਲਾਂ ਹੀ ਇਹ ਨਿਰਭਰਤਾਵਾਂ ਹਨ:

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> OpenAI ਲਈ ਕੋਈ ਅਧਿਕਾਰਤ Rust ਲਾਇਬ੍ਰੇਰੀ ਨਹੀਂ ਹੈ, ਹਾਲਾਂਕਿ `async-openai` ਕ੍ਰੇਟ ਇੱਕ [ਕਮਿਊਨਿਟੀ ਵੱਲੋਂ ਸੰਭਾਲੀ ਜਾਂਦੀ ਲਾਇਬ੍ਰੇਰੀ](https://docs.rs/async-openai/latest/async_openai/) ਹੈ ਜੋ ਆਮ ਤੌਰ 'ਤੇ ਵਰਤੀ ਜਾਂਦੀ ਹੈ।

ਖੋਲ੍ਹੋ `src/main.rs` ਫ਼ਾਈਲ ਅਤੇ ਇਸਦੀ ਸਮੱਗਰੀ ਨੂੰ ਹੇਠਾਂ ਦਿੱਤੇ ਕੋਡ ਨਾਲ ਬਦਲੋ:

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

ਇਹ ਕੋਡ ਇੱਕ Rust ਐਪਲੀਕੇਸ਼ਨ ਸੈੱਟ ਅੱਪ ਕਰਦਾ ਹੈ ਜੋ MCP ਸਰਵਰ ਅਤੇ
LLM ਗੱਲਬਾਤ ਲਈ Microsoft Foundry ਮਾਡਲ ਤੈਨਾਤੀ ਨਾਲ ਕਨੈਕਟ ਹੁੰਦੀ ਹੈ।

> [!IMPORTANT]
> ਸੈੱਟ ਕਰੋ `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`, ਅਤੇ
> `AZURE_OPENAI_DEPLOYMENT` ਐਪਲੀਕੇਸ਼ਨ ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ।

ਵਧੀਆ, ਹੁਣ ਅਗਲੇ ਕਦਮ ਵਿੱਚ ਸਰਵਰ ਦੀਆਂ ਸਮਰੱਥਾਵਾਂ ਦੀ ਸੂਚੀ ਬਣਾਈਏ।

### -2- ਸਰਵਰ ਦੀਆਂ ਸਮਰੱਥਾਵਾਂ ਦੀ ਸੂਚੀ ਬਣਾਓ

ਹੁਣ ਅਸੀਂ ਸਰਵਰ ਨਾਲ ਕਨੈਕਟ ਕਰਾਂਗੇ ਅਤੇ ਉਸ ਦੀਆਂ ਸਮਰੱਥਾਵਾਂ ਬਾਰੇ ਪੁੱਛਾਂਗੇ:

#### TypeScript

ਟੂਲਾਂ ਦੀਆਂ ਪੂਰੀਆਂ ਸਕੀਮਾਵਾਂ ਪ੍ਰਾਪਤ ਕਰੋ। ਮਾਡਲ ਨੂੰ ਸਿਰਫ਼ ਉਹਨਾਂ ਦੇ `properties` ਨਾ ਭੇਜੋ:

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

ਅਸੀਂ ਇਹ ਸ਼ਾਮਲ ਕੀਤਾ:

- ਸਰੋਤਾਂ ਅਤੇ ਟੂਲਾਂ ਦੀ ਸੂਚੀ ਬਣਾਈ ਅਤੇ ਉਹਨਾਂ ਨੂੰ ਛਾਪਿਆ। ਟੂਲਾਂ ਲਈ ਅਸੀਂ ਇਹ ਵੀ ਸੂਚੀਬੱਧ ਕਰਦੇ ਹਾਂ `input_schema` (ਟੂਲ ਦਾ `inputSchema` MCP ਪ੍ਰੋਟੋਕੋਲ ਵਿੱਚ) ਜਿਸਦੀ ਵਰਤੋਂ ਅਸੀਂ ਬਾਅਦ ਵਿੱਚ ਕਰਦੇ ਹਾਂ।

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

ਪਿਛਲੇ ਕੋਡ ਵਿੱਚ ਅਸੀਂ:

- MCP ਸਰਵਰ 'ਤੇ ਉਪਲਬਧ ਟੂਲਾਂ ਦੀ ਸੂਚੀ ਬਣਾਈ
- ਹਰ ਟੂਲ ਲਈ ਨਾਮ, ਵੇਰਵਾ ਅਤੇ ਉਸਦੀ ਸਕੀਮਾ ਦੀ ਸੂਚੀ ਬਣਾਈ। ਅਸੀਂ ਜਲਦੀ ਹੀ ਟੂਲਾਂ ਨੂੰ ਕਾਲ ਕਰਨ ਲਈ ਆਖ਼ਰੀ ਚੀਜ਼ ਵਰਤਾਂਗੇ।

#### Java

ਇਹ ਸਿਖਲਾਈ ਵਾਲਾ ਟੁਕੜਾ ਮਨਜ਼ੂਰੀ ਨਹੀਂ ਮੰਗਦਾ।
[Java ਹੱਲ](./solution/java/README.md) ਪ੍ਰਦਾਤਾ ਨੂੰ ਇਸ ਤਰ੍ਹਾਂ ਲਪੇਟਦਾ ਹੈ ਕਿ
ਮਾਡਲ ਵੱਲੋਂ ਸੁਝਾਇਆ ਟੂਲ ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ ਮਨਜ਼ੂਰੀ ਲਾਜ਼ਮੀ ਹੋਵੇ।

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

ਪਿਛਲੇ ਕੋਡ ਵਿੱਚ ਅਸੀਂ:

- ਇੱਕ `McpToolProvider` ਬਣਾਇਆ ਜੋ MCP ਸਰਵਰ ਤੋਂ ਸਾਰੇ ਟੂਲਾਂ ਦੀ ਆਪਣੇ ਆਪ ਖੋਜ ਕਰਦਾ ਅਤੇ ਉਹਨਾਂ ਨੂੰ ਰਜਿਸਟਰ ਕਰਦਾ ਹੈ
- ਟੂਲ ਪ੍ਰਦਾਤਾ ਅੰਦਰੂਨੀ ਤੌਰ 'ਤੇ MCP ਟੂਲ ਸਕੀਮਾਵਾਂ ਅਤੇ LangChain4j ਦੇ ਟੂਲ ਫਾਰਮੈਟ ਵਿਚਕਾਰ ਤਬਦੀਲੀ ਕਰਦਾ ਹੈ
- ਇਹ ਤਰੀਕਾ ਹੱਥੀਂ ਟੂਲ ਸੂਚੀਬੱਧ ਕਰਨ ਅਤੇ ਤਬਦੀਲ ਕਰਨ ਦੀ ਪ੍ਰਕਿਰਿਆ ਨੂੰ ਅਮੂਰਤ ਕਰ ਦਿੰਦਾ ਹੈ

#### Rust

MCP ਸਰਵਰ ਤੋਂ ਟੂਲ ਪ੍ਰਾਪਤ ਕਰਨ ਲਈ `list_tools` ਵਿਧੀ ਵਰਤੀ ਜਾਂਦੀ ਹੈ। ਆਪਣੇ `main` ਫੰਕਸ਼ਨ ਵਿੱਚ, MCP ਕਲਾਇੰਟ ਸੈੱਟ ਅੱਪ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਹੇਠਾਂ ਦਿੱਤਾ ਕੋਡ ਸ਼ਾਮਲ ਕਰੋ:

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -3- ਸਰਵਰ ਦੀਆਂ ਸਮਰੱਥਾਵਾਂ ਨੂੰ LLM ਟੂਲਾਂ ਵਿੱਚ ਬਦਲੋ

ਸਰਵਰ ਦੀਆਂ ਸਮਰੱਥਾਵਾਂ ਦੀ ਸੂਚੀ ਬਣਾਉਣ ਤੋਂ ਬਾਅਦ ਅਗਲਾ ਕਦਮ ਉਹਨਾਂ ਨੂੰ ਅਜਿਹੇ ਫਾਰਮੈਟ ਵਿੱਚ ਬਦਲਣਾ ਹੈ ਜਿਸਨੂੰ LLM ਸਮਝ ਸਕੇ। ਇਹ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਅਸੀਂ ਇਹ ਸਮਰੱਥਾਵਾਂ ਆਪਣੇ LLM ਨੂੰ ਟੂਲਾਂ ਵਜੋਂ ਦੇ ਸਕਦੇ ਹਾਂ।

#### TypeScript

ਪੂਰਾ MCP `inputSchema` ਮਾਡਲ ਫੰਕਸ਼ਨ ਦੇ `parameters`ਵਜੋਂ ਭੇਜੋ। `type`, `properties`, `required`ਅਤੇ ਅੰਦਰੂਨੀ ਪਾਬੰਦੀਆਂ ਨੂੰ ਜਿਉਂ ਦਾ ਤਿਉਂ ਰੱਖੋ:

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

1. ਪਹਿਲਾਂ, ਆਓ ਹੇਠਾਂ ਦਿੱਤਾ ਕਨਵਰਟਰ ਫੰਕਸ਼ਨ ਬਣਾਈਏ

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

    ਉੱਪਰ ਦਿੱਤੇ ਫੰਕਸ਼ਨ ਵਿੱਚ `convert_to_llm_tools` ਅਸੀਂ MCP ਟੂਲ ਜਵਾਬ ਲੈਂਦੇ ਹਾਂ ਅਤੇ ਇਸਨੂੰ ਅਜਿਹੇ ਫਾਰਮੈਟ ਵਿੱਚ ਬਦਲਦੇ ਹਾਂ ਜਿਸਨੂੰ LLM ਸਮਝ ਸਕੇ।

2. ਅੱਗੇ, ਆਓ ਆਪਣੇ ਕਲਾਇੰਟ ਕੋਡ ਨੂੰ ਇਸ ਫੰਕਸ਼ਨ ਦੀ ਵਰਤੋਂ ਕਰਨ ਲਈ ਇਸ ਤਰ੍ਹਾਂ ਅੱਪਡੇਟ ਕਰੀਏ:

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    ਇੱਥੇ, ਅਸੀਂ ਇੱਕ ਕਾਲ ਜੋੜ ਰਹੇ ਹਾਂ `convert_to_llm_tool` MCP ਟੂਲ ਜਵਾਬ ਨੂੰ ਅਜਿਹੀ ਚੀਜ਼ ਵਿੱਚ ਬਦਲਣ ਲਈ ਜੋ ਅਸੀਂ ਬਾਅਦ ਵਿੱਚ LLM ਨੂੰ ਦੇ ਸਕੀਏ।

#### .NET

1. ਆਓ MCP ਟੂਲ ਜਵਾਬ ਨੂੰ ਅਜਿਹੀ ਚੀਜ਼ ਵਿੱਚ ਬਦਲਣ ਲਈ ਕੋਡ ਜੋੜੀਏ ਜਿਸਨੂੰ LLM ਸਮਝ ਸਕੇ

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

ਪਿਛਲੇ ਕੋਡ ਵਿੱਚ ਅਸੀਂ:

- ਇੱਕ ਫੰਕਸ਼ਨ ਬਣਾਇਆ `ConvertFrom` ਜੋ ਨਾਮ, ਵੇਰਵਾ ਅਤੇ ਇਨਪੁੱਟ ਸਕੀਮਾ ਲੈਂਦਾ ਹੈ।
- ਇੱਕ OpenAI `ChatTool` ਬਣਾਇਆ ਜੋ MCP ਟੂਲ ਦੀ JSON ਸਕੀਮਾ ਤੋਂ ਤਿਆਰ ਕੀਤਾ ਗਿਆ ਹੈ।

2. ਆਓ ਵੇਖੀਏ ਕਿ ਉੱਪਰ ਦਿੱਤੇ ਇਸ ਫੰਕਸ਼ਨ ਦਾ ਲਾਭ ਲੈਣ ਲਈ ਅਸੀਂ ਮੌਜੂਦਾ ਕੋਡ ਨੂੰ ਕਿਵੇਂ ਅੱਪਡੇਟ ਕਰ ਸਕਦੇ ਹਾਂ:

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

ਪਿਛਲੇ ਕੋਡ ਵਿੱਚ ਅਸੀਂ:

- MCP ਟੂਲ ਜਵਾਬ ਨੂੰ LLM ਟੂਲ ਵਿੱਚ ਬਦਲਣ ਲਈ ਫੰਕਸ਼ਨ ਅੱਪਡੇਟ ਕੀਤਾ। ਆਓ ਜੋੜੇ ਗਏ ਕੋਡ ਨੂੰ ਵੇਖੀਏ:

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

ਪੂਰਾ `Tool.JsonSchema` ਨੂੰ ਭੇਜੋ `ConvertFrom`, ਜਿਸ ਵਿੱਚ `type`, `properties`, ਅਤੇ `required`ਸ਼ਾਮਲ ਹਨ। ਸਿਰਫ਼ `properties` ਭੇਜਣ ਨਾਲ ਜਾਂਚ-ਪੜਤਾਲ ਦੀਆਂ ਪਾਬੰਦੀਆਂ ਗੁੰਮ ਹੋ ਜਾਂਦੀਆਂ ਹਨ। ਸਥਾਨਕ ਮਾਡਲ ਫਿਕਸਚਰ ਇਸ ਪੂਰੀ ਸਕੀਮਾ ਦੀ ਪੁਸ਼ਟੀ ਕਰਦਾ ਹੈ।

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

ਪਿਛਲੇ ਕੋਡ ਵਿੱਚ ਅਸੀਂ:

- ਇੱਕ ਸਧਾਰਨ `Bot` ਇੰਟਰਫੇਸ ਪਰਿਭਾਸ਼ਿਤ ਕੀਤਾ ਜੋ ਕੁਦਰਤੀ ਭਾਸ਼ਾ ਵਿੱਚ ਗੱਲਬਾਤ ਲਈ ਹੈ
- LangChain4j ਦਾ `AiServices` ਵਰਤਿਆ ਤਾਂ ਜੋ LLM ਨੂੰ MCP ਟੂਲ ਪ੍ਰਦਾਤਾ ਨਾਲ ਆਪਣੇ ਆਪ ਜੋੜਿਆ ਜਾ ਸਕੇ
- ਫਰੇਮਵਰਕ ਆਪਣੇ ਆਪ ਪਰਦੇ ਦੇ ਪਿੱਛੇ ਟੂਲ ਸਕੀਮਾ ਦੀ ਤਬਦੀਲੀ ਅਤੇ ਫੰਕਸ਼ਨ ਕਾਲਿੰਗ ਸੰਭਾਲਦਾ ਹੈ
- ਇਹ ਤਰੀਕਾ ਹੱਥੀਂ ਟੂਲ ਤਬਦੀਲ ਕਰਨ ਦੀ ਲੋੜ ਖਤਮ ਕਰਦਾ ਹੈ - MCP ਟੂਲਾਂ ਨੂੰ LLM-ਅਨੁਕੂਲ ਫਾਰਮੈਟ ਵਿੱਚ ਬਦਲਣ ਦੀ ਸਾਰੀ ਜਟਿਲਤਾ LangChain4j ਸੰਭਾਲਦਾ ਹੈ

#### Rust

MCP ਟੂਲ ਜਵਾਬ ਨੂੰ LLM ਵੱਲੋਂ ਸਮਝੇ ਜਾ ਸਕਣ ਵਾਲੇ ਫਾਰਮੈਟ ਵਿੱਚ ਬਦਲਣ ਲਈ, ਅਸੀਂ ਇੱਕ ਸਹਾਇਕ ਫੰਕਸ਼ਨ ਜੋੜਾਂਗੇ ਜੋ ਟੂਲਾਂ ਦੀ ਸੂਚੀ ਨੂੰ ਫਾਰਮੈਟ ਕਰਦਾ ਹੈ। ਆਪਣੇ `main.rs` ਫ਼ਾਈਲ ਵਿੱਚ `main` ਫੰਕਸ਼ਨ ਦੇ ਹੇਠਾਂ ਇਹ ਕੋਡ ਸ਼ਾਮਲ ਕਰੋ। LLM ਨੂੰ ਬੇਨਤੀਆਂ ਕਰਦੇ ਸਮੇਂ ਇਸਨੂੰ ਕਾਲ ਕੀਤਾ ਜਾਵੇਗਾ:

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

ਵਧੀਆ, ਹੁਣ ਅਸੀਂ ਵਰਤੋਂਕਾਰ ਦੀਆਂ ਬੇਨਤੀਆਂ ਸੰਭਾਲਣ ਲਈ ਤਿਆਰ ਹਾਂ; ਆਓ ਅੱਗੇ ਇਹ ਕਰੀਏ।

### -4- ਵਰਤੋਂਕਾਰ ਪ੍ਰੌਂਪਟ ਦੀ ਬੇਨਤੀ ਸੰਭਾਲੋ

ਕੋਡ ਦੇ ਇਸ ਹਿੱਸੇ ਵਿੱਚ, ਅਸੀਂ ਵਰਤੋਂਕਾਰ ਦੀਆਂ ਬੇਨਤੀਆਂ ਸੰਭਾਲਾਂਗੇ।

#### TypeScript

ਇਹ [TypeScript ਹੱਲ](./solution/typescript/README.md) ਜਾਂਚ ਕਰਦਾ ਹੈ ਅਤੇ
ਮਾਡਲ ਵੱਲੋਂ ਦਿੱਤੇ ਆਰਗੂਮੈਂਟਾਂ ਲਈ ਮਨਜ਼ੂਰੀ ਮੰਗਦਾ ਹੈ। ਹੇਠਾਂ ਦਿੱਤਾ ਸਿਖਲਾਈ ਟੁਕੜਾ
ਟੂਲ ਆਪਣੇ ਆਪ ਕਾਲ ਕਰਦਾ ਹੈ; ਇਸਨੂੰ ਅਸਰ ਪੈਦਾ ਕਰਨ ਵਾਲੇ ਟੂਲਾਂ ਨਾਲ ਨਾ ਵਰਤੋ। ਚਲਾਓ
`npm test` ਸਥਾਨਕ ਮਾਡਲ ਫਿਕਸਚਰ ਲਈ; Azure OpenAI ਨੂੰ ਲਾਈਵ ਕਾਲਾਂ ਲਈ
ਪ੍ਰਮਾਣ-ਪੱਤਰ ਲੋੜੀਂਦੇ ਹਨ ਅਤੇ ਇਹਨਾਂ ਦੀ ਜਾਂਚ ਉਸ ਟੈਸਟ ਵਿੱਚ ਨਹੀਂ ਹੁੰਦੀ।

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

1. ਆਓ LLM ਨੂੰ ਕਾਲ ਕਰਨ ਲਈ ਲੋੜੀਂਦੇ ਕੁਝ ਇੰਪੋਰਟ ਜੋੜੀਏ

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. ਅੱਗੇ, ਆਓ LLM ਨੂੰ ਕਾਲ ਕਰਨ ਵਾਲਾ ਫੰਕਸ਼ਨ ਜੋੜੀਏ। ਇਹ ਸਿਖਲਾਈ ਟੁਕੜਾ
    ਕਾਲਾਂ ਆਪਣੇ ਆਪ ਚਲਾਉਂਦਾ ਹੈ;
    [Python ਹੱਲ](./solution/python/README.md) ਇਸ ਦੀ ਬਜਾਏ ਮਨਜ਼ੂਰੀ ਲਾਜ਼ਮੀ ਕਰਦਾ ਹੈ।
    ਇਹ ਉਦਾਹਰਣ
    ਸਰਗਰਮ `gpt-5.1` ਮਾਡਲ ਵਰਤਦੀ ਹੈ।
    [Microsoft Foundry ਦੇ ਮਾਡਲ ਰਿਟਾਇਰਮੈਂਟ ਸ਼ਡਿਊਲ](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    ਦੀ ਜਾਂਚ ਕਰੋ ਜਦੋਂ ਆਪਣੀ ਐਪਲੀਕੇਸ਼ਨ ਲਈ ਮਾਡਲ ਚੁਣ ਰਹੇ ਹੋਵੋ।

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

    ਪਿਛਲੇ ਕੋਡ ਵਿੱਚ ਅਸੀਂ:

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. ਅੰਤਿਮ ਕਦਮ, ਆਓ ਆਪਣਾ ਮੁੱਖ ਕੋਡ ਅੱਪਡੇਟ ਕਰੀਏ:

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    ਬੱਸ, ਇਹ ਅੰਤਿਮ ਕਦਮ ਸੀ। ਉੱਪਰਲੇ ਕੋਡ ਵਿੱਚ ਅਸੀਂ:

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

ਹੇਠਾਂ ਦਿੱਤੇ ਸਿੱਖਿਆਤਮਕ ਕੋਡ-ਟੁਕੜੇ ਸੁਝਾਏ ਗਏ ਟੂਲਾਂ ਨੂੰ ਮਨਜ਼ੂਰੀ ਤੋਂ ਬਿਨਾਂ ਚਲਾਉਂਦੇ ਹਨ।
ਵਰਤੋ [.NET ਹੱਲ](./solution/dotnet/README.md) ਸਮੀਖਿਆ ਕਰਨ ਅਤੇ ਮਨਜ਼ੂਰੀ ਦੇਣ ਲਈ
ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ ਟੂਲ ਦੇ ਨਾਮ ਅਤੇ ਆਰਗੂਮੈਂਟਾਂ ਦੀ।

1. ਆਓ LLM ਪ੍ਰੌਂਪਟ ਬੇਨਤੀ ਕਰਨ ਲਈ ਕੁਝ ਕੋਡ ਵੇਖੀਏ:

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

    ਪਿਛਲੇ ਕੋਡ ਵਿੱਚ ਅਸੀਂ:

    - Fetched tools from the MCP server, `var tools = await GetMcpTools()`.
    - Defined a user prompt `userMessage`.
    - Constructor an options object specifying model and tools.
    - Made a request towards the LLM.

2. ਇੱਕ ਆਖਰੀ ਕਦਮ, ਆਓ ਵੇਖੀਏ ਕਿ ਕੀ LLM ਸੋਚਦਾ ਹੈ ਕਿ ਸਾਨੂੰ ਕੋਈ ਫੰਕਸ਼ਨ ਕਾਲ ਕਰਨਾ ਚਾਹੀਦਾ ਹੈ:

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

    ਪਿਛਲੇ ਕੋਡ ਵਿੱਚ ਅਸੀਂ:

    - Looped through a list of function calls.
    - For each tool call, parse out name and arguments and call the tool on the MCP server using the MCP client. Finally we print the results.

ਇਹ ਰਿਹਾ ਪੂਰਾ ਕੋਡ:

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

ਪਿਛਲੇ ਕੋਡ ਵਿੱਚ ਅਸੀਂ:

- MCP ਸਰਵਰ ਦੇ ਟੂਲਾਂ ਨਾਲ ਸੰਚਾਰ ਕਰਨ ਲਈ ਸਧਾਰਨ ਕੁਦਰਤੀ-ਭਾਸ਼ਾ ਪ੍ਰੌਂਪਟ ਵਰਤੇ
- LangChain4j ਫਰੇਮਵਰਕ ਆਪਣੇ ਆਪ ਇਹ ਕੰਮ ਸੰਭਾਲਦਾ ਹੈ:
  - ਲੋੜ ਪੈਣ 'ਤੇ ਯੂਜ਼ਰ ਪ੍ਰੌਂਪਟਾਂ ਨੂੰ ਟੂਲ ਕਾਲਾਂ ਵਿੱਚ ਬਦਲਣਾ
  - LLM ਦੇ ਫ਼ੈਸਲੇ ਦੇ ਆਧਾਰ 'ਤੇ ਢੁੱਕਵੇਂ MCP ਟੂਲਾਂ ਨੂੰ ਕਾਲ ਕਰਨਾ
  - LLM ਅਤੇ MCP ਸਰਵਰ ਵਿਚਕਾਰ ਗੱਲਬਾਤ ਦਾ ਪ੍ਰਵਾਹ ਸੰਭਾਲਣਾ
- ਇਹ `bot.chat()` ਵਿਧੀ ਕੁਦਰਤੀ-ਭਾਸ਼ਾ ਵਿੱਚ ਜਵਾਬ ਦਿੰਦੀ ਹੈ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ MCP ਟੂਲਾਂ ਦੇ ਚਲਾਏ ਜਾਣ ਦੇ ਨਤੀਜੇ ਸ਼ਾਮਲ ਹੋ ਸਕਦੇ ਹਨ
- ਇਹ ਤਰੀਕਾ ਇੱਕ ਸਹਿਜ ਯੂਜ਼ਰ ਅਨੁਭਵ ਦਿੰਦਾ ਹੈ, ਜਿਸ ਵਿੱਚ ਯੂਜ਼ਰਾਂ ਨੂੰ ਅੰਦਰੂਨੀ MCP ਲਾਗੂਕਰਨ ਬਾਰੇ ਜਾਣਨ ਦੀ ਲੋੜ ਨਹੀਂ ਹੁੰਦੀ

ਪੂਰੇ ਕਲਾਇੰਟ ਲਈ, ਜਿਸ ਵਿੱਚ `Bot` ਇੰਟਰਫੇਸ ਵੀ ਸ਼ਾਮਲ ਹੈ, ਵੇਖੋ
[Java ਹੱਲ ਗਾਈਡ](./solution/java/README.md).

#### Rust

ਇੱਥੇ ਜ਼ਿਆਦਾਤਰ ਕੰਮ ਹੁੰਦਾ ਹੈ। ਅਸੀਂ ਸ਼ੁਰੂਆਤੀ ਯੂਜ਼ਰ ਪ੍ਰੌਂਪਟ ਨਾਲ LLM ਨੂੰ ਕਾਲ ਕਰਾਂਗੇ, ਫਿਰ ਜਵਾਬ ਨੂੰ ਜਾਂਚਾਂਗੇ ਕਿ ਕੀ ਕਿਸੇ ਟੂਲ ਨੂੰ ਕਾਲ ਕਰਨ ਦੀ ਲੋੜ ਹੈ। ਜੇ ਲੋੜ ਹੋਈ, ਤਾਂ ਅਸੀਂ ਉਹ ਟੂਲ ਕਾਲ ਕਰਾਂਗੇ ਅਤੇ LLM ਨਾਲ ਗੱਲਬਾਤ ਜਾਰੀ ਰੱਖਾਂਗੇ, ਜਦੋਂ ਤੱਕ ਹੋਰ ਟੂਲ ਕਾਲਾਂ ਦੀ ਲੋੜ ਨਾ ਰਹੇ ਅਤੇ ਸਾਨੂੰ ਅੰਤਿਮ ਜਵਾਬ ਨਾ ਮਿਲ ਜਾਵੇ।

ਹੇਠਾਂ ਦਿੱਤਾ ਸਿੱਖਿਆਤਮਕ ਕੋਡ-ਟੁਕੜਾ ਸੁਝਾਏ ਗਏ ਟੂਲਾਂ ਨੂੰ ਮਨਜ਼ੂਰੀ ਤੋਂ ਬਿਨਾਂ ਚਲਾਉਂਦਾ ਹੈ।
ਵਰਤੋ [Rust ਹੱਲ](./solution/rust/README.md) ਸਮੀਖਿਆ ਕਰਨ ਅਤੇ ਮਨਜ਼ੂਰੀ ਦੇਣ ਲਈ
ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ ਟੂਲ ਦੇ ਨਾਮ ਅਤੇ ਆਰਗੂਮੈਂਟਾਂ ਦੀ।

ਅਸੀਂ LLM ਨੂੰ ਕਈ ਬੇਨਤੀਆਂ ਭੇਜਾਂਗੇ, ਇਸ ਲਈ ਆਓ ਇੱਕ ਫੰਕਸ਼ਨ ਪਰਿਭਾਸ਼ਿਤ ਕਰੀਏ ਜੋ LLM ਕਾਲ ਨੂੰ ਸੰਭਾਲੇਗਾ। ਆਪਣੇ `main.rs` ਫ਼ਾਈਲ ਵਿੱਚ ਇਹ ਫੰਕਸ਼ਨ ਸ਼ਾਮਲ ਕਰੋ:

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

ਇਹ ਫੰਕਸ਼ਨ LLM ਕਲਾਇੰਟ, ਸੁਨੇਹਿਆਂ ਦੀ ਇੱਕ ਸੂਚੀ (ਜਿਸ ਵਿੱਚ ਯੂਜ਼ਰ ਪ੍ਰੌਂਪਟ ਵੀ ਸ਼ਾਮਲ ਹੈ), ਅਤੇ MCP ਸਰਵਰ ਦੇ ਟੂਲ ਲੈਂਦਾ ਹੈ, ਫਿਰ LLM ਨੂੰ ਬੇਨਤੀ ਭੇਜਦਾ ਹੈ ਅਤੇ ਜਵਾਬ ਵਾਪਸ ਕਰਦਾ ਹੈ।

LLM ਦੇ ਜਵਾਬ ਵਿੱਚ `choices`ਦੀ ਇੱਕ ਐਰੇ ਹੋਵੇਗੀ। ਸਾਨੂੰ ਨਤੀਜੇ ਦੀ ਜਾਂਚ ਕਰਨੀ ਪਵੇਗੀ ਕਿ ਕੀ ਕੋਈ `tool_calls` ਮੌਜੂਦ ਹਨ। ਇਸ ਨਾਲ ਸਾਨੂੰ ਪਤਾ ਲੱਗਦਾ ਹੈ ਕਿ LLM ਬੇਨਤੀ ਕਰ ਰਿਹਾ ਹੈ ਕਿ ਕਿਸੇ ਖ਼ਾਸ ਟੂਲ ਨੂੰ ਆਰਗੂਮੈਂਟਾਂ ਨਾਲ ਕਾਲ ਕੀਤਾ ਜਾਵੇ। LLM ਦੇ ਜਵਾਬ ਨੂੰ ਸੰਭਾਲਣ ਲਈ ਆਪਣੇ `main.rs` ਫ਼ਾਈਲ ਦੇ ਅੰਤ ਵਿੱਚ ਹੇਠਾਂ ਦਿੱਤਾ ਕੋਡ ਸ਼ਾਮਲ ਕਰਕੇ ਇੱਕ ਫੰਕਸ਼ਨ ਪਰਿਭਾਸ਼ਿਤ ਕਰੋ:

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

ਜੇ `tool_calls` ਮੌਜੂਦ ਹਨ, ਤਾਂ ਇਹ ਟੂਲ ਦੀ ਜਾਣਕਾਰੀ ਕੱਢਦਾ ਹੈ, ਟੂਲ ਬੇਨਤੀ ਨਾਲ MCP ਸਰਵਰ ਨੂੰ ਕਾਲ ਕਰਦਾ ਹੈ ਅਤੇ ਨਤੀਜੇ ਗੱਲਬਾਤ ਦੇ ਸੁਨੇਹਿਆਂ ਵਿੱਚ ਜੋੜਦਾ ਹੈ। ਫਿਰ ਇਹ LLM ਨਾਲ ਗੱਲਬਾਤ ਜਾਰੀ ਰੱਖਦਾ ਹੈ ਅਤੇ ਸੁਨੇਹਿਆਂ ਨੂੰ ਸਹਾਇਕ ਦੇ ਜਵਾਬ ਅਤੇ ਟੂਲ ਕਾਲ ਦੇ ਨਤੀਜਿਆਂ ਨਾਲ ਅੱਪਡੇਟ ਕਰਦਾ ਹੈ।

MCP ਕਾਲਾਂ ਲਈ LLM ਵੱਲੋਂ ਵਾਪਸ ਕੀਤੀ ਟੂਲ ਕਾਲ ਦੀ ਜਾਣਕਾਰੀ ਕੱਢਣ ਲਈ, ਅਸੀਂ ਇੱਕ ਹੋਰ ਸਹਾਇਕ ਫੰਕਸ਼ਨ ਜੋੜਾਂਗੇ ਜੋ ਕਾਲ ਕਰਨ ਲਈ ਲੋੜੀਂਦੀ ਸਾਰੀ ਜਾਣਕਾਰੀ ਕੱਢੇਗਾ। ਆਪਣੀ `main.rs` ਫ਼ਾਈਲ ਦੇ ਅੰਤ ਵਿੱਚ ਹੇਠਾਂ ਦਿੱਤਾ ਕੋਡ ਸ਼ਾਮਲ ਕਰੋ:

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

ਸਾਰੇ ਹਿੱਸੇ ਤਿਆਰ ਹੋਣ ਨਾਲ, ਹੁਣ ਅਸੀਂ ਸ਼ੁਰੂਆਤੀ ਯੂਜ਼ਰ ਪ੍ਰੌਂਪਟ ਨੂੰ ਸੰਭਾਲ ਸਕਦੇ ਹਾਂ ਅਤੇ LLM ਨੂੰ ਕਾਲ ਕਰ ਸਕਦੇ ਹਾਂ। ਆਪਣੇ `main` ਫੰਕਸ਼ਨ ਨੂੰ ਅੱਪਡੇਟ ਕਰਕੇ ਹੇਠਾਂ ਦਿੱਤਾ ਕੋਡ ਸ਼ਾਮਲ ਕਰੋ:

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

ਇਹ ਦੋ ਸੰਖਿਆਵਾਂ ਦਾ ਜੋੜ ਪੁੱਛਣ ਵਾਲੇ ਸ਼ੁਰੂਆਤੀ ਯੂਜ਼ਰ ਪ੍ਰੌਂਪਟ ਨਾਲ LLM ਨੂੰ ਬੇਨਤੀ ਭੇਜੇਗਾ ਅਤੇ ਟੂਲ ਕਾਲਾਂ ਨੂੰ ਗਤੀਸ਼ੀਲ ਢੰਗ ਨਾਲ ਸੰਭਾਲਣ ਲਈ ਜਵਾਬ ਦੀ ਪ੍ਰਕਿਰਿਆ ਕਰੇਗਾ।

ਸ਼ਾਬਾਸ਼, ਤੁਸੀਂ ਇਹ ਕਰ ਲਿਆ!

## ਅਸਾਈਨਮੈਂਟ

ਅਭਿਆਸ ਦਾ ਕੋਡ ਲੈ ਕੇ ਸਰਵਰ ਵਿੱਚ ਕੁਝ ਹੋਰ ਟੂਲ ਜੋੜੋ। ਫਿਰ ਅਭਿਆਸ ਵਾਂਗ LLM ਵਾਲਾ ਕਲਾਇੰਟ ਬਣਾਓ ਅਤੇ ਵੱਖ-ਵੱਖ ਪ੍ਰੌਂਪਟਾਂ ਨਾਲ ਇਸ ਦੀ ਜਾਂਚ ਕਰੋ, ਤਾਂ ਜੋ ਯਕੀਨੀ ਬਣੇ ਕਿ ਤੁਹਾਡੇ ਸਰਵਰ ਦੇ ਸਾਰੇ ਟੂਲ ਗਤੀਸ਼ੀਲ ਢੰਗ ਨਾਲ ਕਾਲ ਹੁੰਦੇ ਹਨ। ਕਲਾਇੰਟ ਬਣਾਉਣ ਦਾ ਇਹ ਤਰੀਕਾ ਅੰਤਿਮ ਯੂਜ਼ਰ ਨੂੰ ਵਧੀਆ ਅਨੁਭਵ ਦਿੰਦਾ ਹੈ, ਕਿਉਂਕਿ ਉਹ ਸਹੀ-ਸਹੀ ਕਲਾਇੰਟ ਕਮਾਂਡਾਂ ਦੀ ਬਜਾਏ ਪ੍ਰੌਂਪਟ ਵਰਤ ਸਕਦੇ ਹਨ ਅਤੇ ਇਸ ਗੱਲ ਤੋਂ ਬੇਖ਼ਬਰ ਰਹਿ ਸਕਦੇ ਹਨ ਕਿ ਕੋਈ MCP ਸਰਵਰ ਕਾਲ ਹੋ ਰਿਹਾ ਹੈ।

## ਹੱਲ

[ਹੱਲ](./solution/README.md)

## ਮੁੱਖ ਸਿੱਖਿਆਵਾਂ

- ਆਪਣੇ ਕਲਾਇੰਟ ਵਿੱਚ LLM ਜੋੜਨ ਨਾਲ ਯੂਜ਼ਰਾਂ ਨੂੰ MCP ਸਰਵਰਾਂ ਨਾਲ ਸੰਚਾਰ ਕਰਨ ਦਾ ਵਧੀਆ ਤਰੀਕਾ ਮਿਲਦਾ ਹੈ।
- ਤੁਹਾਨੂੰ MCP ਸਰਵਰ ਦੇ ਜਵਾਬ ਨੂੰ ਅਜਿਹੇ ਰੂਪ ਵਿੱਚ ਬਦਲਣਾ ਪਵੇਗਾ ਜਿਸਨੂੰ LLM ਸਮਝ ਸਕੇ।

## ਆਪਣੀ ਸਮਝ ਦੀ ਜਾਂਚ ਕਰੋ

ਕੀ ਮਾਡਲ MCP ਟੂਲ ਨੂੰ ਸਿੱਧਾ ਚਲਾਉਂਦਾ ਹੈ? ਨਹੀਂ। ਕਲਾਇੰਟ ਨੂੰ ਮਾਡਲ ਦੀ
ਟੂਲ ਚੋਣ ਮਿਲਦੀ ਹੈ ਅਤੇ ਉਹ ਸਰਵਰ ਨੂੰ ਕਾਲ ਕਰਦਾ ਹੈ। ਕੁਝ ਕਲਾਇੰਟ ਨਤੀਜਾ ਮਾਡਲ ਨੂੰ ਵਾਪਸ ਦਿੰਦੇ ਹਨ;
TypeScript ਅਤੇ .NET ਦੀਆਂ ਉਦਾਹਰਨਾਂ ਇਸ ਦੀ ਬਜਾਏ ਨਤੀਜਾ ਛਾਪਦੀਆਂ ਹਨ।

## ਨਮੂਨੇ

- [Java ਕੈਲਕੁਲੇਟਰ](../samples/java/calculator/README.md)
- [.NET ਕੈਲਕੁਲੇਟਰ](../../../../03-GettingStarted/samples/csharp)
- [JavaScript ਕੈਲਕੁਲੇਟਰ](../samples/javascript/README.md)
- [TypeScript ਕੈਲਕੁਲੇਟਰ](../samples/typescript/README.md)
- [Python ਕੈਲਕੁਲੇਟਰ](../../../../03-GettingStarted/samples/python)
- [Rust ਕੈਲਕੁਲੇਟਰ](../../../../03-GettingStarted/samples/rust)

## ਵਾਧੂ ਸਰੋਤ

## ਅੱਗੇ ਕੀ?

- ਅਗਲਾ: [Visual Studio Code ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਸਰਵਰ ਦੀ ਖਪਤ ਕਰਨਾ](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->