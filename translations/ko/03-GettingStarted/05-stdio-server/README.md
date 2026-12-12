# stdio 전송을 사용하는 MCP 서버

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**수준:** 초급. **예상 소요 시간:** 설정 시간 제외 45~90분.
**선수 학습:** [첫 번째 서버](../01-first-server/README.md).

**학습 경로:** [이전: VS Code](../04-vscode/README.md) |
[다음: Streamable HTTP](../06-http-streaming/README.md).

사용 **stdio** 는 클라이언트가 로컬 서버 프로세스를 실행할 때 사용합니다.
**Streamable HTTP** 는 인증 기능을 갖춘 별도 호스팅 서버에 사용합니다.
어느 전송 방식이든 항상 더 안전하거나
빠른 것은 아니므로 배포 환경에 맞춰 선택하세요.

stdio 전송은 자식 프로세스의 표준
입력 및 출력을 통해 MCP 메시지를 전달합니다. 기존 HTTP+SSE 전송은 더 이상 사용되지 않지만,
현재의 Streamable HTTP에서 SSE 응답을 사용하는 것은 계속 지원됩니다.

## 개요

이 강의에서는 stdio 전송을 사용해 MCP 서버를 구축하고 이용하는 방법을 다룹니다.

## 학습 목표

이 강의를 마치면 다음을 할 수 있습니다:

- stdio 전송을 사용하는 MCP 서버를 구축합니다.
- Inspector를 사용해 MCP 서버를 디버깅합니다.
- Visual Studio Code를 사용해 MCP 서버를 이용합니다.
- 클라이언트가 관리하는 로컬 프로세스에는 stdio를, 호스팅 서버에는 HTTP를 선택합니다.


## stdio 전송 - 작동 방식

stdio 전송은 MCP 사양에 정의된 두 가지 표준 전송 방식 중 하나입니다
`2026-07-28`. 작동 방식은 다음과 같습니다:

- **간단한 통신**: 서버는 표준 입력에서 JSON-RPC 메시지를 읽고 (`stdin`) 표준 출력으로 메시지를 보냅니다 (`stdout`).
- **프로세스 기반**: 클라이언트가 MCP 서버를 하위 프로세스로 실행합니다.
- **메시지 형식**: 메시지는 개행 문자로 구분된 개별 JSON-RPC 요청, 알림 또는 응답입니다.
- <strong>로깅</strong>: 서버는 로깅 목적으로 표준 오류에 UTF-8 문자열을 쓸 수 있습니다 (`stderr`) .

### 주요 요구 사항:
- 메시지는 반드시 개행 문자로 구분해야 하며, 메시지 내부에 개행 문자를 포함해서는 안 됩니다
- 서버는 유효한 MCP 메시지가 아닌 내용을 `stdout` 에 써서는 안 됩니다
- 클라이언트는 유효한 MCP 메시지가 아닌 내용을 서버의 `stdin` 에 써서는 안 됩니다

### TypeScript

이 [TypeScript 예제](#typescript-stdio-server-example) 는 기존의 핸드셰이크 연결 대신 최신
서빙 진입점을 사용합니다.

### Python

이 [Python 실습](#step-1-create-a-basic-stdio-server) SDK 1.x에서 `MCPServer`
(라고 불리는 항목을 만들고, 데코레이터로 도구를 등록한 뒤 `FastMCP` 을 시작합니다).
stdio 전송을 사용합니다: `server.run(transport="stdio")`.

### .NET

이 부분은 전송을 구성합니다. 아래의 전체 예제에서는
클래스도 `Tools` 정의합니다.

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;

var builder = Host.CreateApplicationBuilder(args);

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithTools<Tools>();

// The console logger writes to stdout by default; stdout carries the JSON-RPC
// messages, so send all log output to stderr instead
builder.Logging.AddConsole(options => options.LogToStandardErrorThreshold = LogLevel.Trace);

var app = builder.Build();
await app.RunAsync();
```

기존 HTTP+SSE 전송을 사용하는 서버와 달리, stdio 서버는 다음과 같습니다:

- 웹 서버 설정이나 HTTP 엔드포인트가 필요하지 않습니다
- 클라이언트가 하위 프로세스로 실행합니다
- stdin/stdout 스트림을 통해 통신합니다
- 구현과 디버깅이 더 간단합니다

## 실습: stdio 서버 만들기

서버를 만들 때 다음 두 가지를 염두에 두어야 합니다:

- 클라이언트가 서버를 하위 프로세스로 실행하고 stdin/stdout을 통해 통신하므로 웹 서버나 HTTP 엔드포인트가 필요하지 않습니다.
- stdout은 JSON-RPC 메시지 전용이므로 모든 로그는 stderr로 보내야 합니다.

## 실습: 간단한 MCP stdio 서버 만들기

이 실습에서는 MCP 클라이언트가 호출할 수 있는 도구를 갖춘 로컬 stdio 서버를 만듭니다.

### 선수 조건

- Python 3.10 이상
- MCP Python SDK: `pip install "mcp[cli]>=2.3.0,<3"`
- 비동기 프로그래밍에 대한 기본적인 이해

## 더 이상 사용되지 않는 SSE 방식과의 주요 차이점

여기서 더 이상 사용되지 않는 방식은 기존 HTTP+SSE 전송을 뜻하며,
Streamable HTTP에서 사용하는 SSE 응답 형식을 뜻하지 않습니다.

**stdio 전송 (현재 표준):**

- 간단한 하위 프로세스 모델 - 클라이언트가 서버를 자식 프로세스로 실행
- stdin/stdout을 통한 JSON-RPC 메시지 통신
- HTTP 서버 설정 불필요
- 로컬 서버 프로세스에 네트워크 리스너 불필요
- 더 간편한 디버깅 및 개발

**HTTP+SSE 전송** (더 이상 사용되지 않게 된 시점:
[MCP 2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- SSE 엔드포인트가 있는 HTTP 서버 필요
- 웹 서버 인프라를 포함한 더 복잡한 설정
- HTTP 엔드포인트에 대한 추가 보안 고려 사항
- 웹 기반 시나리오에서는 이제 Streamable HTTP로 대체됨

### stdio 전송을 사용하는 서버 만들기

stdio 서버를 만들려면 다음을 수행해야 합니다:

1. **필요한 라이브러리 가져오기** - MCP 서버 구성 요소와 stdio 전송이 필요합니다
2. **서버 인스턴스 만들기** - 서버의 기능을 정의합니다
3. **도구 정의하기** - 노출할 기능을 추가합니다
4. **전송 설정하기** - stdio 통신을 구성합니다
5. **서버 실행하기** - 서버를 시작하고 메시지를 처리합니다

단계별로 만들어 보겠습니다:

### 1단계: 기본 stdio 서버 만들기

```python
import logging

from mcp.server import MCPServer

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create the server
server = MCPServer("example-stdio-server")

@server.tool()
def get_greeting(name: str) -> str:
    """Generate a personalized greeting"""
    return f"Hello, {name}! Welcome to MCP stdio server."

if __name__ == "__main__":
    # Run the server over the stdio transport
    server.run(transport="stdio")
```

### 2단계: 도구 추가하기

이 함수들을 `server.py` 앞에 추가하세요 `if __name__ == "__main__"`
블록. 그렇지 않으면 도구가 등록되기 전에 서버가 시작됩니다.

```python
@server.tool()
def calculate_sum(a: int, b: int) -> int:
    """Calculate the sum of two numbers"""
    return a + b

@server.tool()
def calculate_product(a: int, b: int) -> int:
    """Calculate the product of two numbers"""
    return a * b

@server.tool()
def get_server_info() -> dict:
    """Get information about this MCP server"""
    return {
        "server_name": "example-stdio-server",
        "version": "1.0.0",
        "transport": "stdio",
        "capabilities": ["tools"]
    }
```

### 3단계: 서버 실행하기

코드를 다음 이름으로 저장하고 `server.py` 명령줄에서 실행하세요:

```bash
python server.py
```

서버가 시작되고 stdin에서 입력을 기다립니다. stdio 전송을 통해 JSON-RPC 메시지를 사용해 통신합니다.

### 4단계: Inspector로 테스트하기

MCP Inspector를 사용해 서버를 테스트할 수 있습니다:

1. Inspector 시작: `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. 을 선택하고 <strong>최신</strong> 프로토콜 시대를 선택한 다음 서버에 연결합니다
3. 만든 도구를 테스트합니다

## stdio 서버 디버깅

### MCP Inspector 사용하기

MCP Inspector는 MCP 서버를 디버깅하고 테스트하는 데 유용한 도구입니다. stdio 서버에서 사용하는 방법은 다음과 같습니다:

1. **Inspector 실행**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **최신 프로토콜 모드를 선택하고 연결한**, 다음 서버를 테스트합니다:
   - 서버 기능 보기
   - 다양한 매개변수로 도구 테스트하기
   - JSON-RPC 메시지 모니터링
   - 연결 문제 디버깅

npm 레지스트리에서 Inspector 2.18.0을 제공하지 않는 경우
[CLI 소스 빌드 대안](../13-mcp-inspector/README.md#installation).

### 을 참조하세요.

Inspector는 별도의 서버 프로세스를 실행합니다. VS Code 디버그 실행으로
별개의 프로세스가 시작되므로 해당 중단점은 Inspector의
서버를 관찰할 수 없습니다. stderr 로그를 사용하거나 클라이언트가
실행한 프로세스에 디버거를 연결하세요.

### 일반적인 디버깅 팁

- 로깅에는 `stderr` 을 사용하세요. MCP 메시지 전용이므로 `stdout` 에는 절대 쓰지 마세요
- 모든 JSON-RPC 메시지가 개행 문자로 구분되는지 확인하세요
- 복잡한 기능을 추가하기 전에 간단한 도구부터 테스트하세요
- Inspector를 사용해 메시지 형식을 확인하세요

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## stdio 서버를 Claude Desktop에 연결하기

MCP stdio 서버를 구축한 다음에는 Claude Desktop의 MCP 클라이언트가 서버의 프로토콜 버전을 지원하는 경우
별도의 호스트로 연결할 수 있습니다.
Copilot이 포함된 VS Code를 사용하려면
[VS Code 강의](../04-vscode/README.md) 를 따르세요.

### 구성

1. **MCP 서버 항목을** 에 추가하세요 `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows) 또는 `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac)에서. 파일이 없으면 새로 만들고 기존 항목은 보존하세요.
   예시 경로를 서버의 절대 경로로 바꾸세요:

   ```json
   {
     "mcpServers": {
       "example-stdio-server": {
         "command": "python",
         "args": ["path/to/your/server.py"]
       }
     }
   }
   ```

   을 `command` 서버의 종속성을 설치한 환경에 있는 Python 실행 파일로 설정하세요.
   Windows 경로의 백슬래시는 이스케이프하고
   처럼 `\\` JSON 형식으로 작성하세요.

2. **Claude 다시 시작**: 새 서버 구성을 불러오려면 Claude를 닫았다가 다시 여세요.

3. **연결 테스트**: Claude와 대화를 시작하고 서버 도구를 사용해 보세요:
   - "greeting 도구로 인사해 줄 수 있나요?"
   - "15와 27의 합을 계산해 줘"
   - "서버 정보가 어떻게 되나요?"

### TypeScript stdio 서버 예제

저장소에 포함된 [TypeScript 솔루션](solution/typescript/README.md) 은 이 네 가지 도구를 구현합니다. 전체 진입점은 다음과 같습니다:

```typescript
#!/usr/bin/env node
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "example-stdio-server", version: "1.0.0" });
  const numbers = z.object({
    a: z.number().describe("First number"),
    b: z.number().describe("Second number"),
  });
  server.registerTool("add", { description: "Add two numbers", inputSchema: numbers },
    async ({ a, b }) => ({ content: [{ type: "text", text: `${a} + ${b} = ${a + b}` }] }));
  server.registerTool("multiply", { description: "Multiply two numbers", inputSchema: numbers },
    async ({ a, b }) => ({ content: [{ type: "text", text: `${a} * ${b} = ${a * b}` }] }));
  server.registerTool("get_greeting", {
    description: "Generate a personalized greeting",
    inputSchema: z.object({ name: z.string() }),
  }, async ({ name }) => ({
    content: [{ type: "text", text: `Hello, ${name}! Welcome to the MCP stdio server.` }],
  }));
  server.registerTool("get_server_info", { description: "Get information about this server" }, async () => ({
    content: [{ type: "text", text: JSON.stringify({
      server_name: "example-stdio-server",
      version: "1.0.0",
      transport: "stdio",
      protocol: "2026-07-28",
    }) }],
  }));
  return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
console.error("MCP server serving modern stdio (2026-07-28)");
```

### .NET stdio 서버 예제

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);

builder.Logging.AddConsole(options => options.LogToStandardErrorThreshold = LogLevel.Trace);

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithTools<Tools>();

var app = builder.Build();
await app.RunAsync();

[McpServerToolType]
public class Tools
{
    [McpServerTool, Description("Get a personalized greeting")]
    public string GetGreeting(string name)
    {
        return $"Hello, {name}! Welcome to MCP stdio server.";
    }

    [McpServerTool, Description("Calculate the sum of two numbers")]
    public int CalculateSum(int a, int b)
    {
        return a + b;
    }
}
```

## 요약

이 업데이트된 강의에서 다음을 배웠습니다:

- 최신 **stdio 전송을 사용해 로컬 MCP 서버 구축하기**
- 더 이상 사용되지 않는 HTTP+SSE 전송과 stdio 및 Streamable HTTP 구분하기
- MCP 클라이언트가 호출할 수 있는 도구 만들기
- MCP Inspector로 서버 디버깅하기
- stdio 서버를 VS Code 및 Claude와 통합하기

stdio를 사용하면 로컬 자식 프로세스에 HTTP 리스너를 열지 않아도 됩니다. 하지만
원격 배포를 위한 인증, 안전한 도구 설계 또는 최신 HTTP 전송을
대체하지는 않습니다.


## 실습: stdio 서버 테스트하기

stdio 서버를 만들었으니, 제대로 작동하는지 테스트해 보겠습니다.

### 선수 조건

1. Inspector 2.18.0을 위해 Node.js와 npm을 사용할 수 있어야 합니다.
2. 서버 코드를 다음 이름으로 저장하세요 `server.py`.

### Inspector로 테스트하기

1. **서버와 함께 Inspector 시작하기**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **웹 인터페이스를 열고**, 최신 프로토콜 모드를 선택한 다음 연결하세요.

3. **도구 테스트하기**: 
   - 를 사용해 보세요 `get_greeting` 도구에 다양한 이름을 넣어 보세요
   - 를 테스트하세요 `calculate_sum` 도구에 여러 숫자를 넣어 보세요
   - 를 호출해 `get_server_info` 서버 메타데이터를 확인하세요

4. **통신 모니터링**: Inspector에는 클라이언트와 서버 간에 주고받는 JSON-RPC 메시지가 표시됩니다.

### 확인할 항목

서버가 제대로 시작되면 다음이 표시됩니다:
- Inspector에 나열된 서버 기능
- 테스트할 수 있는 도구
- 성공적인 JSON-RPC 메시지 교환
- 인터페이스에 표시된 도구 응답

### 일반적인 문제와 해결 방법

**서버가 시작되지 않음:**
- 모든 종속성이 설치되었는지 확인하세요: `pip install "mcp[cli]>=2.3.0,<3"`
- Python 구문과 들여쓰기를 확인하세요
- 콘솔에 오류 메시지가 있는지 확인하세요

**도구가 표시되지 않음:**
- 데코레이터가 있는지 확인하세요 `@server.tool()` 데코레이터
- 도구 함수가 `main()`
- 보다 먼저 정의되었는지 확인하세요

**연결 문제:**
- 서버가 stdio 전송을 올바르게 사용하는지 확인하세요
- 다른 프로세스가 간섭하지 않는지 확인하세요
- Inspector 명령 구문을 확인하세요

## 과제

서버에 로컬 도구를 추가하고 여러 입력으로 테스트하세요. 외부 API를 호출하기로
했다면 민감한 데이터를 보내지 말고 API 응답을
신뢰할 수 없는 데이터로 취급하세요.
## 해답

[해답](./solution/README.md) 작동하는 코드가 포함된 한 가지 가능한 해답은 다음과 같습니다.

## 핵심 요점

이 장의 핵심 요점은 다음과 같습니다:

- stdio 전송은 로컬 MCP 서버에 권장되는 방식입니다.
- stdio 전송을 사용하면 표준 입력 및 출력 스트림을 통해 MCP 서버와 클라이언트가 원활하게 통신할 수 있습니다.
- Inspector와 Visual Studio Code를 모두 사용해 stdio 서버를 직접 이용할 수 있으므로 디버깅과 통합이 간편합니다.

## 이해도 확인

stdio 서버는 진단 로그를 어디에 써야 하나요? stderr를 사용하세요. stdout에는
클라이언트로 보내는 MCP 메시지가 전달됩니다.

## 예제 

- [Java 계산기](../samples/java/calculator/README.md)
- [.NET 계산기](../../../../03-GettingStarted/samples/csharp)
- [JavaScript 계산기](../samples/javascript/README.md)
- [TypeScript 계산기](../samples/typescript/README.md)
- [Python 계산기](../../../../03-GettingStarted/samples/python) 

## 다음 단계

stdio 전송을 사용해 MCP 서버를 구축하는 방법을 배웠으니, 이제 더 고급 주제를 살펴볼 수 있습니다:

- <strong>다음</strong>: [MCP를 사용한 HTTP 스트리밍 (Streamable HTTP)](../06-http-streaming/README.md) - 원격 서버에서 지원되는 다른 전송 방식을 알아보세요
- <strong>고급</strong>: [MCP 보안 모범 사례](../../02-Security/README.md) - MCP 서버에 보안을 구현하세요
- <strong>프로덕션</strong>: [배포 전략](../09-deployment/README.md) - 프로덕션 환경에 맞게 서버를 배포하세요

## 추가 자료

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - 현재 사양
- [MCP SDK 문서](https://github.com/modelcontextprotocol) - 모든 언어의 SDK 참조 자료
- [커뮤니티 예제](../../06-CommunityContributions/README.md) - 커뮤니티에서 제공하는 더 많은 서버 예제

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->