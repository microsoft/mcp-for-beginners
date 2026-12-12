# 클라이언트 만들기

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**수준:** 초급. **예상 소요 시간:** 45~90분(설정 시간 제외).
**선수 강의:** [첫 번째 서버](../01-first-server/README.md).

**학습 과정:** [이전: 첫 번째 서버](../01-first-server/README.md) |
[다음: LLM이 있는 클라이언트](../03-llm-client/README.md).

클라이언트는 MCP 서버와 직접 통신하여 리소스, 도구, 프롬프트를 요청하는 맞춤형 애플리케이션 또는 스크립트입니다. 서버와 상호작용하는 그래픽 인터페이스를 제공하는 인스펙터 도구를 사용하는 것과 달리, 직접 클라이언트를 작성하면 프로그래밍 방식으로 작업을 자동화할 수 있습니다. 이를 통해 개발자는 MCP 기능을 자체 워크플로에 통합하고, 작업을 자동화하며, 특정 요구에 맞춘 맞춤형 솔루션을 만들 수 있습니다.

## 개요

이 강의에서는 모델 컨텍스트 프로토콜의 클라이언트 개념을 소개합니다 (MCP) 생태계에서 클라이언트가 어떤 역할을 하는지 살펴봅니다. 직접 클라이언트를 작성하고 MCP 서버에 연결하는 방법을 배웁니다.

## 학습 목표

이 강의를 마치면 다음을 할 수 있습니다.

- 클라이언트가 할 수 있는 일을 이해합니다.
- 직접 클라이언트를 작성합니다.
- 클라이언트를 MCP 서버에 연결하고 테스트하여 서버가 예상대로 작동하는지 확인합니다.

## 클라이언트 작성에 필요한 것

클라이언트를 작성하려면 다음을 수행해야 합니다.

- **올바른 라이브러리 가져오기**. 이전과 같은 라이브러리를 사용하지만, 구성 요소는 다릅니다.
- **클라이언트 인스턴스 만들기**. 클라이언트 인스턴스를 만들고 선택한 전송 방식에 연결해야 합니다.
- **나열할 리소스 결정하기**. MCP 서버에는 리소스, 도구, 프롬프트가 있으므로 이 가운데 무엇을 나열할지 결정해야 합니다.
- **호스트 애플리케이션에 클라이언트 통합하기**. 서버 기능을 파악한 후에는 이를 호스트 애플리케이션에 통합해야 합니다. 그래야 사용자가 프롬프트나 다른 명령을 입력했을 때 해당 서버 기능이 호출됩니다.

이제 앞으로 할 일의 개요를 파악했으니, 다음으로 예제를 살펴보겠습니다.

### 첫 번째 요청은 무엇인가요?

에서는 `2026-07-28` 핸드셰이크가 없고 필수적인 첫 호출도 `initialize` 없습니다.
각 요청에는 프로토콜 버전과 클라이언트 기능이 포함되므로 `_meta`,
다음 두 요청 모두 첫 요청으로 유효합니다.

| 첫 요청 | 클라이언트가 이를 선택하는 경우 | 서버가 반환하는 내용 |
| --- | --- | --- |
| `server/discover` | 다른 작업을 하기 전에 지원되는 버전과 서버 기능을 확인하려고 합니다. | `supportedVersions`, 기능 및 서버 정보. |
| `tools/list` (또는 다른 일반 요청) | 사용할 버전을 이미 알고 있습니다. | 일반적인 결과 또는 `-32022` 버전이 잘못된 경우 지원되는 버전이 포함된 결과입니다. |

서버는 반드시 구현해야 합니다 `server/discover`. 클라이언트는 이를 호출할 수 있습니다. 아래 여러
예제에서는 먼저 정보를 확인합니다. 이는 해당 클라이언트가 선택한 방식이지
프로토콜 규칙은 아닙니다. 실제 서버에서도 다른 순서가 가능하다는 점을 `first-request-without-discovery` 단계가
[3.17 와이어 전사본에서](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) 보여 줍니다.
선택 사항인 실습으로 로컬 코드와 프로세스 권한을 다뤄 보려면

다음을 시도해 보세요.
[Python 표준 입출력 코드 조회 실습](./solution/python/code-lookup/README.md).
임시 저장소를 사용하며 모델이나 클라우드 계정은 필요하지 않습니다.

### 예제 클라이언트

이 예제 클라이언트를 살펴보겠습니다.

### TypeScript

이 완전한 클라이언트는 다음 위치에서 실행됩니다 `solution/typescript` 이후에 `npm ci` 및 `npm run build`:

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

저장소에 포함된 클라이언트의 `for...in` 루프는 리소스 이름이 아니라 리소스 인덱스를 출력합니다.
서버가 구체적인 리소스를 하나도 나열하지 않으면 리소스 인덱스는 출력되지 않습니다.
템플릿은 별도로 나열됩니다.

## 실습: 클라이언트 작성하기

앞서 말했듯이, 코드를 함께 작성하고 싶다면 직접 따라 해 보면서 천천히 설명을 살펴보겠습니다.
언어 하나를 선택하세요. 다음 코드 조각들은 앞의 내용을 바탕으로 이어집니다. Python의 경우,
목록 및 호출 코드 조각을 연결된 `async with`
블록 안에 넣고 종료 전에 실행하세요. 링크된 해답에는 완전한 파일이 제공됩니다.

### -1- 라이브러리 가져오기

클라이언트 및 전송 라이브러리를 가져옵니다. 다음을 사용하면 **stdio**, 클라이언트는
로컬 서버를 시작하고 표준 입력과 출력으로 메시지를 주고받습니다.
별도로 호스팅되는 서버에 대해서는
[Streamable HTTP](../06-http-streaming/README.md)를 참고하세요. 이전 방식인 HTTP+SSE
전송은 더 이상 사용되지 않습니다. 새 구현에는 사용하지 마세요.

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

Java에서는 이전 실습의 MCP 서버에 연결하는 클라이언트를 만들겠습니다. 다음에서 사용한 것과 동일한 Java Spring Boot 프로젝트 구조를 활용합니다. [MCP 서버 시작하기](../../../../03-GettingStarted/01-first-server/solution/java), 새 Java 클래스를 `SDKClient` 라는 이름으로 `src/main/java/com/microsoft/mcp/sample/client/` 폴더에 만들고 다음 import 문을 추가합니다.

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

다음 의존성을 `Cargo.toml` 파일에 추가해야 합니다.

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

그런 다음 클라이언트 코드에서 필요한 라이브러리를 가져올 수 있습니다.

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

이제 인스턴스 생성으로 넘어가겠습니다.

### -2- 클라이언트와 전송 인스턴스 생성

전송 인스턴스와 클라이언트 인스턴스를 만들어야 합니다.

#### TypeScript

리비전을 명시적으로 고정하세요. `connect()` 은 다음을 수행합니다 `server/discover`. 이 버전을 제공하지 않는 서버에서는 자동으로 하위 버전으로 전환되지 않고 실패합니다.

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

이 예제에서 `StdioServerParameters` 는 서버 프로세스를 식별합니다.
`main` 는 클라이언트를 연결하고, 검색 요청을 보내고, 응답을 검증한 다음,
서버가 광고한 기능을 채택합니다. 진입점은 `main`
와 함께 실행됩니다 `asyncio.run`.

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

앞선 코드에서는 다음 작업을 수행했습니다.

- 필요한 라이브러리를 가져왔습니다.
- stdio 전송을 만들고 클라이언트를 생성했습니다 `mcpClient`. 후자는 MCP 서버의 기능을 나열하고 호출할 때 사용합니다.

인수는 컴파일된 서버 DLL을 가리킵니다. 이 클라이언트를 실행하기 전에 형제 프로젝트인
[서버 프로젝트를](./solution/server/README.md) 빌드하세요.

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

앞선 코드에서는 다음 작업을 수행했습니다.

- 기본 MCP 엔드포인트를 사용하는 Streamable HTTP 전송을 설정하는 main 메서드를 만들었습니다. 이 전송은 다음을 가리킵니다. `http://localhost:8080`; 서버의 기본 MCP 엔드포인트와 통신합니다. `/mcp`.
- 전송을 생성자 매개변수로 받는 클라이언트 클래스를 만들었습니다.
- 공식 SDK의 `io.modelcontextprotocol.modern` 패키지를 사용해 동기식 클라이언트를 만들고 검색을 수행합니다 `2026-07-28`.
- 사용 `HttpClientMcpTransport` 레거시 초기화나 프로토콜 세션 없이 요청별 Streamable HTTP를 사용합니다.

#### Rust

저장소에 포함된 Rust 클라이언트는 다음 위치에서 서버를 시작합니다 `03-GettingStarted/01-first-server/solution/rust`. 검색을 사용하며 `2026-07-28` 를 유일한 선호 버전으로 지정합니다.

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

### -3- 서버 기능 나열하기

이제 프로그램을 실행하면 연결할 수 있는 클라이언트가 생겼습니다. 하지만 아직 기능을 나열하지 않으므로 다음으로 이를 수행해 보겠습니다.

#### TypeScript

서버가 광고한 기능을 확인합니다.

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

여기서는 사용 가능한 리소스와 `list_resources()` 도구를 나열하고 `list_tools` 출력합니다.

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

위는 서버의 도구를 나열하는 방법의 예입니다. 그런 다음 각 도구의 이름을 출력합니다.

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

앞선 코드에서는 다음 작업을 수행했습니다.

- 을 호출하여 `client.tools().list()` 서버의 도구를 가져왔습니다.
- 를 받았으며, `ListToolsResult` 여기에는 이름, 설명, 입력 스키마를 포함한 모든 도구 정보가 들어 있습니다.

프로토콜에서는 더 이상 정의하지 않습니다 `ping`. 버전 지원이나 기능을 확인해야 한다면 다음을 호출하세요 `server/discover`.

좋습니다. 이제 모든 기능을 파악했습니다. 그렇다면 언제 이 기능을 사용할까요? 이 클라이언트는 매우 단순합니다. 기능이 필요할 때 명시적으로 호출해야 한다는 의미입니다. 다음 장에서는 자체 대규모 언어 모델(LLM)에 접근할 수 있는 더 발전된 클라이언트를 만들겠습니다. 우선 서버의 기능을 호출하는 방법을 살펴보겠습니다.

#### Rust

함수에서 `main` 클라이언트를 연결한 후 서버 정보를 읽고 일부 기능을 나열합니다. 별도의 `initialize` 핸드셰이크는 없으며 각 요청에 자체 프로토콜 메타데이터가 포함됩니다.

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -4- 기능 호출하기

기능을 호출하려면 올바른 인수를 지정해야 하며, 경우에 따라 호출하려는 기능의 이름도 지정해야 합니다.

#### TypeScript

인사말을 읽고, 검토 프롬프트를 가져오고, 덧셈을 호출합니다.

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

앞선 코드에서는 다음 작업을 수행했습니다.

- 라는 리소스를 호출했습니다 `greeting` 을 사용하여 `read_resource`.
- 라는 도구를 호출했습니다 `add` 을 사용하여 `call_tool`.

#### .NET

1. 도구를 호출하는 코드를 추가해 보겠습니다.

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. 결과를 출력하려면 다음 코드로 처리할 수 있습니다.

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

앞선 코드에서는 다음 작업을 수행했습니다.

- 최신 SDK의 `client.tool(...).arguments(...).call()` 빌더를 사용해 계산기 도구를 호출했습니다.
- 각 도구 호출은 도구 이름과 해당 도구에 필요한 인수의 `Map` 를 지정합니다.
- 서버 도구는 특정 매개변수 이름을 기대합니다 (예를 들어 수학 연산에는 "a", "b"를 사용합니다).
- 결과는 `CallToolResult` 서버의 응답을 포함하는 객체로 반환됩니다.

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

### -5- 클라이언트 실행하기

클라이언트를 실행하려면 터미널에서 다음 명령을 입력하세요.

#### TypeScript

에서 `solution/typescript`, 다음을 실행합니다.

```sh
npm ci
npm run build
npm run client
```

클라이언트가 형제 프로젝트인 `build/index.js` 서버를 시작하므로 별도의 서버 터미널은 필요하지 않습니다.

#### Python

에서 `solution/python`, 설정 안내를 따르고
[설정 안내](./solution/python/README.md), 다음을 실행합니다.

```sh
python client.py
```

#### .NET

형제 프로젝트인 [서버 프로젝트를](./solution/server/README.md)빌드한 다음
에서 클라이언트를 실행합니다 `solution/dotnet`:

```sh
dotnet run
```

#### Java

먼저 MCP 서버가 다음 주소에서 실행 중인지 확인합니다 `http://localhost:8080`. 그런 다음 클라이언트를 실행합니다.

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

또는 솔루션 폴더에 제공된 완전한 클라이언트 프로젝트를 실행할 수도 있습니다 `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

에서 `solution/rust`Rust 설정 안내를 따르고
[Rust 설정 가이드](./solution/rust/README.md), 다음을 실행합니다.

```bash
cargo fmt
cargo run
```

## 과제

이 과제에서는 클라이언트 작성에 대해 배운 내용을 활용하되, 직접 클라이언트를 만들어 보겠습니다.

클라이언트 코드로 호출할 수 있는 서버가 여기 있습니다. 서버에 더 많은 기능을 추가해 흥미롭게 만들 수 있는지 살펴보세요.

### TypeScript

과제에는 현재 서버를 사용하세요. 도구를 하나 더 추가한 다음, 버전을 고정한 클라이언트를 확장해 해당 도구를 호출하세요.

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

다음을 추가하는 방법은 공식 예제를 참고하세요. [프롬프트](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) 및 [리소스](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

또한 다음 링크에서 호출 방법을 확인하세요 [프롬프트 및 리소스](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

에서 [이전 섹션](../../../../03-GettingStarted/01-first-server), Rust로 간단한 MCP 서버를 만드는 방법을 배웠습니다. 이 내용을 계속 확장하거나 다음 링크에서 Rust 기반 MCP 서버 예제를 더 살펴볼 수 있습니다. [MCP 서버 예제](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## 솔루션

언어별 클라이언트가 **솔루션 폴더에** 포함되어 있습니다. 일부는
로컬 서버를 시작하지만, Java 클라이언트는 별도로 실행 중인 서버에 연결합니다.
기능과 설정은 언어마다 다르므로 해당 언어의 README를 따르세요.

### 📁 솔루션 구조

에서 언어를 선택하세요 [솔루션 색인](./solution/README.md). 각 솔루션에는
자체 프로젝트 파일과 설정 가이드가 있습니다. 다음 `solution/server` 디렉터리에는
추가 .NET 서버가 포함되어 있습니다.

### 🚀 각 솔루션에 포함된 내용

각 언어별 솔루션에는 프로젝트 또는 스크립트와 README가 포함되어 있습니다
README에는 설정 및 실행 지침이 있습니다.

### 📖 솔루션 사용하기

선택한 언어의 README에 따라 종속성을 설치하고 빌드한 다음 실행하세요
클라이언트를. **TypeScript 예제 출력에는** 프롬프트 객체와 인사말이 포함됩니다.
템플릿, 리소스 텍스트, 도구 결과입니다. 예를 들면 다음과 같습니다.

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

전체 문서와 단계별 지침은 다음을 참조하세요: **[📖 솔루션 문서](./solution/README.md)**

## 🎯 완전한 예제

이 독립형 예제들은 다양한 클라이언트 작업을 보여 줍니다. 모든 예제가
동일한 기능을 구현하거나 동일한 전송 방식을 사용하는 것은 아닙니다.

### 사용 가능한 완전한 예제

| 언어 | 파일 | 설명 |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | Streamable HTTP를 사용하는 Java 클라이언트 |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | stdio 전송 방식과 자동 서버 시작을 사용하는 완전한 C# 클라이언트 |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | 도구, 리소스, 프롬프트를 보여 주는 TypeScript 클라이언트 |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | 페이지네이션 커서를 따라 사용 가능한 모든 도구를 나열하는 비동기 Python 클라이언트 |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | 비동기 작업에 Tokio를 사용하는 최신 Rust 클라이언트 |

**이를 대체한 항목:** 중복된 Rust 항목은
레거시 수명 주기를 사용하고 존재하지 않는 형제 서버 경로를 가리켜 삭제되었습니다. 실행 가능한
[Rust 솔루션](./solution/rust/README.md)을 사용하세요. 이 솔루션은 최신 검색 방식을 선택합니다.
삭제된 핸드셰이크에 대해서는 [2026-07-28 변경 로그](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
를 참조하세요.

### 완전한 예제로 시작하기

1. **원하는 언어를 선택하고** 위 표에서
2. **완전한 예제 파일을 검토하여** 전체 구현을 파악한 다음
3. **예제를 실행하고** 을 사용하거나 [`complete_examples.md`](./complete_examples.md)
   Rust 솔루션 가이드를 참고하세요
4. **예제를 수정하고 확장하여** 특정 사용 사례에 맞게 활용하세요

이 예제의 실행 및 사용자 지정에 관한 자세한 문서는 다음을 참조하세요: **[📖 완전한 예제 문서](./complete_examples.md)**

### 💡 솔루션과 완전한 예제 비교

| **솔루션 폴더** | **완전한 예제** |
|--------------------|--------------------- |
| 빌드 파일을 포함한 전체 프로젝트 구조 | 단일 파일 구현 |
| 의존성이 포함되어 바로 실행 가능 | 핵심에 집중한 코드 예제 |
| 언어별 프로젝트 | 학습용 참고 자료 |
| 언어별 도구 | 언어 간 비교 |

두 방식 모두 유용합니다. 전체 프로젝트에는 **솔루션 폴더** 를 사용하고, 학습과 참고에는 **완전한 예제** 를 활용하세요.

## 핵심 요점

이 장에서 클라이언트에 관해 알아둘 핵심 내용은 다음과 같습니다:

- 서버의 기능을 검색하고 호출하는 데 모두 사용할 수 있습니다.
- 클라이언트가 자체적으로 시작되는 동시에 서버를 시작할 수도 있습니다 (이 장에서 다룬 경우처럼) 물론 실행 중인 서버에도 연결할 수 있습니다.
- 이전 장에서 설명한 Inspector 같은 대안과 함께 서버 기능을 테스트하기에 좋은 방법입니다.

## 이해도 확인

호출하기 전에 도구를 나열하는 이유는 무엇인가요? 목록을 통해 클라이언트는 어떤 도구를
사용할 수 있으며 각 도구가 어떤 입력을 기대하는지 알 수 있습니다.

## 추가 자료

- [MCP 클라이언트 만들기](https://modelcontextprotocol.io/quickstart/client)

## 예제

- [Java 계산기](../samples/java/calculator/README.md)
- [.NET 계산기](../../../../03-GettingStarted/samples/csharp)
- [JavaScript 계산기](../samples/javascript/README.md)
- [TypeScript 계산기](../samples/typescript/README.md)
- [Python 계산기](../../../../03-GettingStarted/samples/python)
- [Rust 계산기](../../../../03-GettingStarted/samples/rust)

## 다음 단계

- 다음: [LLM을 사용한 클라이언트 만들기](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->