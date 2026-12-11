# LLM을 사용한 클라이언트 만들기

이 강의의 대상은 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**수준:** 초급. **예상 소요 시간:** 45~90분(설정 시간 제외)
및 서비스 프로비저닝. **선수 학습:** [클라이언트 만들기](../02-client/README.md).
일부 예시에는 외부 모델 서비스와 자격 증명이 필요합니다.

**학습 경로:** [이전: 클라이언트 만들기](../02-client/README.md) |
[다음: VS Code](../04-vscode/README.md).

> [!NOTE]
> Java 클라이언트 예시는 다음을 통해 연결합니다:
> `http://127.0.0.1:8080/mcp`. Java 계산기 서버는 MCP를 협상할 때
> `2026-07-28` 레거시 대체 방식 없이 최신 검색 기능을 사용합니다.

지금까지 서버와 서버를 직접 호출하는 클라이언트를 만들었습니다. 이번
강의에서는 클라이언트에 대규모 언어 모델을 (LLM) 추가합니다. 모델은
자연어 요청을 해석하고 MCP 도구를 제안할 수 있습니다. 클라이언트는
그런 다음 해당 도구 호출을 서버로 보냅니다. 부작용이 있는 작업을 허용하기 전에
도구 호출을 검토하세요. Python, TypeScript, .NET, Java 및 Rust
솔루션은 승인을 요청합니다. 이 연습에서는 신뢰할 수 있고 파괴적이지 않은 도구만 사용하세요.
아래의 교육용 코드 조각에는 승인 확인이 모두 포함되어 있지는 않습니다.
보호되지 않은 코드 조각을 복사하는 대신 링크된 완전한 솔루션을 사용하세요.
프롬프트, 도구 정의, 일부 예시의 경우 도구 결과가 모델 제공업체로 전송됩니다.
민감한 데이터를 사용하지 말고 제공업체의 약관과 비용을 확인하세요.

## 개요

클라이언트가 서버 도구를 모델에 제공하고 모델이 제안한
도구 호출을 처리하는 방법을 알아봅니다.

## 학습 목표

이 강의를 마치면 다음을 할 수 있습니다:

- LLM을 사용해 클라이언트를 만듭니다.
- LLM을 사용해 MCP 서버와 원활하게 상호작용합니다.
- 클라이언트 측에서 최종 사용자 경험을 개선합니다.

## 접근 방식

클라이언트가 서버와 상호작용하는 방식은 다음과 같습니다:

1. 서버에 연결하고 도구와 입력 스키마를 나열합니다.
1. 사용자 요청과 도구 정의를 모델로 보냅니다.
1. 모델이 도구 호출을 제안하면 해당 호출을 서버로 보냅니다.
1. 서버가 반환한 결과를 검사합니다.

## 실습: LLM을 사용한 클라이언트 만들기

이 실습에서는 클라이언트에 LLM을 추가하는 방법을 알아봅니다.
언어 하나를 선택하고, 종속성,
명령어, 예상 동작 및 문제 해결 방법을 안내하는 링크된 솔루션 가이드를 따르세요. 코드 조각은
각 단계를 보여 줍니다. 모두 단독으로 실행할 수 있는 프로그램은 아닙니다.

### 모델 제공업체 구성

TypeScript, .NET 및 Rust 예시는 Microsoft Foundry를 사용합니다.
[Python 예시](./solution/python/README.md) 는 OpenAI 호환
제공업체를 사용하며, 아래 Java 예시는 MiniMax를 사용합니다. 선택한 언어에 필요한
제공업체만 구성하세요.

TypeScript, .NET 또는 Rust의 경우 Microsoft Foundry 리소스를 만들고,
다음과 같은 활성 모델을 배포한 후 `gpt-5.1`, 다음 환경 변수를 설정하세요:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

API 호출에는 배포 이름을 사용합니다. 기반이 되는 모델 이름과 다를 수 있습니다.
모델을 선택하기 전에
[Microsoft Foundry 모델 사용 중단 일정](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
을 확인하세요.

GitHub Models는 2026년 7월 30일에 사용 중단되었습니다.

### -1- 서버에 연결

먼저 클라이언트를 만들어 보겠습니다:

#### TypeScript

다음을 사용하세요: [실행 가능한 TypeScript 솔루션](solution/typescript/README.md) (Node.js 26.14.0 사용). 이 솔루션은 다음을 사용하고 `@modelcontextprotocol/client@2.4.0` 최신 검색 기능을 고정합니다:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

다음 안내를 따르세요: [Python 솔루션 가이드](./solution/python/README.md) 를 참고해 설치하고
종속성을 설정하고, 제공업체를 구성한 뒤 완전한 클라이언트를 실행하세요.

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

앞의 코드에서 수행한 작업은 다음과 같습니다:

- MCP에 필요한 라이브러리를 가져왔습니다.
- 클라이언트를 만들었습니다.

#### .NET

다음 안내를 따르세요: [.NET 솔루션 가이드](./solution/dotnet/README.md) 에서
예시를 실행하기 전에 서버와 클라이언트를 빌드하세요.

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

다음에 설명된 대로 계산기 서버를 시작하세요:
[Java 솔루션 가이드](./solution/java/README.md).

먼저 LangChain4j 종속성을 `pom.xml` 파일에 추가해야 합니다. MCP 통합 및 OpenAI 호환 MiniMax API를 사용하려면 다음 종속성을 추가하세요:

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

MiniMax API 키와 선택적으로 엔드포인트 및 모델을 설정하세요.
기본 모델은 `MiniMax-M3.1-Flash`입니다. 다른 `MiniMax-M3` 현재 모델을 사용하려면
명시적으로 지정한 레거시 또는 사용자 지정 `MINIMAX_MODEL_ID` 값은
변경 없이 전달됩니다. 사용 가능 여부는 엔드포인트에 따라 다릅니다. 설정하지 않으면 `OPENAI_BASE_URL`
가 `MINIMAX_REGION` 를 지원하고 `global_en` 와 `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

대신 지역별로 엔드포인트를 선택하려면 다음을 생략하세요: `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

그런 다음 Java 클라이언트 클래스를 만드세요:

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

앞의 코드에서 수행한 작업은 다음과 같습니다:

- **LangChain4j 종속성을 추가했습니다.**: MCP 통합 및 OpenAI 호환 MiniMax API에 필요합니다.
- **LangChain4j 라이브러리를 가져왔습니다.**: MCP 통합과 OpenAI 채팅 모델 기능을 위한 것입니다.
- **다음을 만들었습니다: `ChatModel`**: MiniMax API 키, 엔드포인트 및 지원되는 모델 ID를 사용하도록 MiniMax를 구성했습니다.
- **HTTP 전송을 설정했습니다.**: 다음 위치의 MCP 서버에 연결합니다: `http://127.0.0.1:8080/mcp` Streamable HTTP를 사용합니다.
- **MCP 클라이언트를 만들었습니다.**: 서버와의 통신을 처리합니다.
- **LangChain4j의 기본 제공 MCP 지원을 사용했습니다.**: 이를 통해 LLM과 MCP 서버 간 통합이 간소화됩니다.

#### Rust

저장소에 포함된 [Rust 솔루션](./solution/rust/README.md) 은 다음을
[first-server Rust 샘플](../01-first-server/solution/rust/README.md) 자식 프로세스로
시작합니다. 해당 프로젝트에는 다음 종속성이 이미 포함되어 있습니다:

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> OpenAI용 공식 Rust 라이브러리는 없지만, `async-openai` 크레이트는 [커뮤니티에서 관리하는 라이브러리](https://docs.rs/async-openai/latest/async_openai/) 로, 널리 사용됩니다.

다음 파일을 `src/main.rs` 열고 내용을 다음 코드로 바꾸세요:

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

이 코드는 MCP 서버와
LLM 상호작용을 위한 Microsoft Foundry 모델 배포에 연결하는 Rust 애플리케이션을 설정합니다.

> [!IMPORTANT]
> 다음을 설정하고 `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`, 그리고
> `AZURE_OPENAI_DEPLOYMENT` 애플리케이션을 실행하세요.

좋습니다. 다음 단계에서는 서버의 기능을 나열해 보겠습니다.

### -2- 서버 기능 나열

이제 서버에 연결해 기능을 요청하겠습니다:

#### TypeScript

완전한 도구 스키마를 가져옵니다. 도구 스키마의 `properties` 만 모델로 보내지 마세요:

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

추가한 내용은 다음과 같습니다:

- 리소스와 도구를 나열하고 출력했습니다. 도구의 경우 MCP 프로토콜에서 `input_schema` (도구의 `inputSchema` 도 함께 나열합니다.) 이 내용은 나중에 사용합니다.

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

앞의 코드에서 수행한 작업은 다음과 같습니다:

- MCP 서버에서 사용할 수 있는 도구를 나열했습니다.
- 각 도구의 이름, 설명 및 스키마를 나열했습니다. 이 스키마는 곧 도구를 호출할 때 사용합니다.

#### Java

이 교육용 코드 조각에서는 승인을 요청하지 않습니다.
[Java 솔루션](./solution/java/README.md) 은 제공업체를 래핑해 모델이 제안한 도구를 실행하기 전에
승인을 요구합니다.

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

앞의 코드에서 수행한 작업은 다음과 같습니다:

- 다음을 만들었습니다: `McpToolProvider` MCP 서버의 모든 도구를 자동으로 검색하고 등록하는
- 도구 제공업체는 MCP 도구 스키마와 LangChain4j 도구 형식 간 변환을 내부적으로 처리합니다.
- 이 방식은 수동 도구 나열 및 변환 과정을 추상화합니다.

#### Rust

MCP 서버에서 도구를 가져오는 작업은 다음을 사용해 수행합니다: `list_tools` 메서드. 다음의 `main` 함수에서 MCP 클라이언트를 설정한 후 다음 코드를 추가하세요:

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -3- 서버 기능을 LLM 도구로 변환

서버 기능을 나열한 다음 단계는 이를 LLM이 이해하는 형식으로 변환하는 것입니다. 이렇게 하면 해당 기능을 LLM에 도구로 제공할 수 있습니다.

#### TypeScript

완전한 MCP `inputSchema` 를 모델 함수의 `parameters`로 전달하세요. 다음을 유지하고 `type`, `properties`, `required`, 중첩된 제약 조건도 그대로 유지하세요:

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

1. 먼저 다음 변환기 함수를 만들어 보겠습니다.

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

    위 함수에서는 `convert_to_llm_tools` MCP 도구 응답을 LLM이 이해할 수 있는 형식으로 변환합니다.

2. 다음과 같이 이 함수를 사용하도록 클라이언트 코드를 업데이트해 보겠습니다:

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    여기서는 `convert_to_llm_tool` 를 호출해 MCP 도구 응답을 나중에 LLM에 전달할 수 있는 형식으로 변환합니다.

#### .NET

1. MCP 도구 응답을 LLM이 이해할 수 있는 형식으로 변환하는 코드를 추가해 보겠습니다.

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

앞의 코드에서 수행한 작업은 다음과 같습니다:

- 함수를 만들었습니다: `ConvertFrom` 이 함수는 이름, 설명 및 입력 스키마를 인수로 받습니다.
- OpenAI `ChatTool` 를 MCP 도구의 JSON 스키마로 만들었습니다.

2. 위 함수를 활용하도록 기존 코드를 업데이트하는 방법을 살펴보겠습니다:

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

앞의 코드에서 수행한 작업은 다음과 같습니다:

- 함수를 업데이트해 MCP 도구 응답을 LLM 도구로 변환합니다. 추가한 코드를 살펴보겠습니다:

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

완전한 `Tool.JsonSchema` 를 `ConvertFrom`에 전달합니다. 여기에는 `type`, `properties`와 `required`도 포함됩니다. 만 전달하면 `properties` 유효성 검사 제약 조건이 손실됩니다. 로컬 모델 픽스처는 이 완전한 스키마를 검증합니다.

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

앞의 코드에서 수행한 작업은 다음과 같습니다:

- 간단한 `Bot` 자연어 상호작용을 위한 인터페이스를 정의했습니다.
- LangChain4j의 `AiServices` 를 사용해 LLM과 MCP 도구 제공업체를 자동으로 연결했습니다.
- 프레임워크가 도구 스키마 변환과 함수 호출을 내부에서 자동으로 처리합니다.
- 이 방식을 사용하면 도구를 수동으로 변환할 필요가 없습니다. LangChain4j가 MCP 도구를 LLM 호환 형식으로 변환하는 복잡한 작업을 모두 처리합니다.

#### Rust

MCP 도구 응답을 LLM이 이해할 수 있는 형식으로 변환하려면 도구 목록을 형식화하는 도우미 함수를 추가합니다. 다음 코드를 `main.rs` 파일의 `main` 함수 아래에 추가하세요. 이 함수는 LLM에 요청할 때 호출됩니다:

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

좋습니다. 아직 사용자 요청을 처리하도록 설정하지 않았으니, 다음으로 처리 방법을 살펴보겠습니다.

### -4- 사용자 프롬프트 요청 처리

코드의 이 부분에서는 사용자 요청을 처리합니다.

#### TypeScript

다음 [TypeScript 솔루션](./solution/typescript/README.md) 은 유효성을 검사하고 다음 항목에 대한 승인을 요청합니다:
모델이 제공한 인수입니다. 다음 교육용 코드 조각은 도구를
자동으로 호출하므로 부작용이 있는 도구에는 사용하지 마세요. 로컬 모델 픽스처에는
`npm test` 를 실행하세요. Azure OpenAI를 실시간으로 호출하려면
자격 증명이 필요하며, 해당 테스트에서는 다루지 않습니다.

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

1. 먼저 LLM 호출에 필요한 가져오기 항목을 추가해 보겠습니다.

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. 다음으로 LLM을 호출하는 함수를 추가하겠습니다. 이 교육용 코드 조각은
    호출을 자동으로 실행하지만,
    [Python 솔루션](./solution/python/README.md) 은 대신 승인을 요구합니다.
    이 예시에서는
    활성 `gpt-5.1` 모델을 사용합니다. 애플리케이션의 모델을 선택할 때
    [Microsoft Foundry 모델 사용 중단 일정](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    을 확인하세요.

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

    앞의 코드에서 수행한 작업은 다음과 같습니다:

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. 마지막 단계로 기본 코드를 업데이트해 보겠습니다:

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    여기까지가 마지막 단계였습니다. 위 코드에서는 다음을 수행합니다:

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

다음 교육용 코드 조각은 제안된 도구를 승인 없이 실행합니다.
.NET [솔루션](./solution/dotnet/README.md) 을 사용하여 실행 전에
도구 이름과 인수를 검토하고 승인하세요.

1. LLM 프롬프트 요청을 보내는 코드를 살펴보겠습니다:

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

    앞의 코드에서는 다음을 수행했습니다:

    - Fetched tools from the MCP server, `var tools = await GetMcpTools()`.
    - Defined a user prompt `userMessage`.
    - Constructor an options object specifying model and tools.
    - Made a request towards the LLM.

2. 마지막으로, LLM이 함수를 호출해야 한다고 판단하는지 확인해 보겠습니다:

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

    앞의 코드에서는 다음을 수행했습니다:

    - Looped through a list of function calls.
    - For each tool call, parse out name and arguments and call the tool on the MCP server using the MCP client. Finally we print the results.

전체 코드는 다음과 같습니다:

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

앞의 코드에서는 다음을 수행했습니다:

- 간단한 자연어 프롬프트를 사용하여 MCP 서버 도구와 상호작용했습니다
- LangChain4j 프레임워크가 다음을 자동으로 처리합니다:
  - 필요한 경우 사용자 프롬프트를 도구 호출로 변환
  - LLM의 판단에 따라 적절한 MCP 도구 호출
  - LLM과 MCP 서버 간의 대화 흐름 관리
- 해당 `bot.chat()` 메서드는 MCP 도구 실행 결과를 포함할 수 있는 자연어 응답을 반환합니다
- 이 접근 방식은 사용자가 내부 MCP 구현을 알 필요 없이 원활한 사용자 경험을 제공합니다

다음을 포함한 전체 클라이언트는 `Bot` 인터페이스를 참조하세요:
[Java 솔루션 가이드](./solution/java/README.md).

#### Rust

대부분의 작업이 이루어지는 부분입니다. 먼저 초기 사용자 프롬프트와 함께 LLM을 호출한 다음, 응답을 처리하여 호출해야 할 도구가 있는지 확인합니다. 있다면 해당 도구를 호출하고, 더 이상 도구를 호출할 필요가 없으며 최종 응답을 얻을 때까지 LLM과의 대화를 이어갑니다.

다음 교육용 코드 조각은 제안된 도구를 승인 없이 실행합니다.
Rust [솔루션](./solution/rust/README.md) 을 사용하여 실행 전에
도구 이름과 인수를 검토하고 승인하세요.

LLM을 여러 번 호출할 예정이므로 LLM 호출을 처리할 함수를 정의해 보겠습니다. 다음 함수를 `main.rs` 파일에 추가하세요:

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

이 함수는 LLM 클라이언트, 메시지 목록 ((사용자 프롬프트 포함),)MCP 서버의 도구를 인수로 받아 LLM에 요청을 보내고 응답을 반환합니다.

LLM의 응답에는 `choices`배열이 포함됩니다. 결과를 처리하여 `tool_calls` 이 있는지 확인해야 합니다. 이를 통해 LLM이 특정 도구를 인수와 함께 호출하도록 요청하는지 알 수 있습니다. 도구 호출을 처리하는 함수를 정의하려면 다음 코드를 `main.rs` 파일의 맨 아래에 추가하세요:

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

다음이 `tool_calls` 있으면 도구 정보를 추출하고, 도구 요청을 사용해 MCP 서버를 호출한 다음 결과를 대화 메시지에 추가합니다. 그런 다음 LLM과의 대화를 계속하고, 메시지는 어시스턴트의 응답과 도구 호출 결과로 업데이트됩니다.

LLM이 MCP 호출에 대해 반환하는 도구 호출 정보를 추출하려면, 호출에 필요한 모든 정보를 추출하는 도우미 함수를 추가하겠습니다. 다음 코드를 `main.rs` 파일의 맨 아래에 추가하세요:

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

이제 필요한 모든 구성 요소가 준비되었으므로 초기 사용자 프롬프트를 처리하고 LLM을 호출할 수 있습니다. 다음 코드를 포함하도록 `main` 함수를 업데이트하세요:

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

이 코드는 두 숫자의 합을 구하라는 초기 사용자 프롬프트와 함께 LLM을 쿼리하고, 도구 호출을 동적으로 처리하도록 응답을 처리합니다.

좋습니다! 해냈습니다!

## 과제

연습에서 작성한 코드를 활용해 도구를 몇 개 더 추가하여 서버를 확장해 보세요. 그런 다음 연습에서처럼 LLM이 포함된 클라이언트를 만들고, 다양한 프롬프트로 테스트하여 서버의 모든 도구가 동적으로 호출되는지 확인하세요. 이러한 방식으로 클라이언트를 만들면 사용자는 정확한 클라이언트 명령 대신 프롬프트를 사용할 수 있고, MCP 서버가 호출되는지도 알 필요가 없어 뛰어난 사용자 경험을 누릴 수 있습니다.

## 솔루션

[솔루션](./solution/README.md)

## 핵심 요점

- 클라이언트에 LLM을 추가하면 사용자가 MCP 서버와 더 나은 방식으로 상호작용할 수 있습니다.
- MCP 서버의 응답을 LLM이 이해할 수 있는 형태로 변환해야 합니다.

## 이해도 확인

모델이 MCP 도구를 직접 실행하나요? 아닙니다. 클라이언트가
모델의 도구 선택을 받아 서버를 호출합니다. 일부 클라이언트는 결과를
모델에 반환하지만, TypeScript 및 .NET 예제는 결과를 출력합니다.

## 예제

- [Java 계산기](../samples/java/calculator/README.md)
- [.NET 계산기](../../../../03-GettingStarted/samples/csharp)
- [JavaScript 계산기](../samples/javascript/README.md)
- [TypeScript 계산기](../samples/typescript/README.md)
- [Python 계산기](../../../../03-GettingStarted/samples/python)
- [Rust 계산기](../../../../03-GettingStarted/samples/rust)

## 추가 자료

## 다음 단계

- 다음: [Visual Studio Code를 사용하여 서버 사용하기](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->