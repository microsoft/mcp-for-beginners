# 모델 컨텍스트 프로토콜을 사용하는 스트리밍 HTTP (MCP)

이 강의의 대상은 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**수준:** 초급. **예상 소요 시간:** 설치 시간 제외 45~90분.
**선수 학습:** [stdio 전송 방식](../05-stdio-server/README.md) 및
기본적인 HTTP 지식.

**학습 경로:** [이전: stdio 전송 방식](../05-stdio-server/README.md) |
[다음: MCP Inspector](../13-mcp-inspector/README.md).

이 강의에서는 Streamable HTTP를 사용한 스트리밍을 소개합니다. 로컬 예제는
루프백에서 HTTP를 사용합니다. 원격 배포에는 HTTPS와 적절한 권한 부여
및 네트워크 제어가 필요합니다. 전송 방식, 진행률 알림,
기존 HTTP+SSE 전송 방식에서의 마이그레이션을 살펴봅니다.

## 학습 목표

- 배포 환경에 따라 stdio와 Streamable HTTP 중에서 선택합니다.
- 요청 범위 진행률 알림을 설명합니다.
- 로컬 HTTP 예제를 실행하고 원격 배포에 필요한 제어 항목을 파악합니다.

> [!NOTE]
> 저장소에 포함된 솔루션은 **MCP 사양 `2026-07-28`**.
> 현재 Streamable HTTP 요청은 자체적으로 완결됩니다.
> POST 요청과 `MCP-Protocol-Version` 및 `Mcp-Method` 헤더, 그리고
> `Mcp-Name` 필요한 경우의 헤더를 사용합니다. 자세한 내용은
> [MCP의 변경 사항: 2026-07-28 사양](../../01-CoreConcepts/mcp-2026-07-28.md)
> 을 확인한 다음, 새 구현에서 이 예제들을 사용하세요.

## MCP의 전송 메커니즘과 스트리밍

이 섹션에서는 MCP에서 사용할 수 있는 다양한 전송 메커니즘과 클라이언트와 서버 간 실시간 통신을 위한 스트리밍 기능을 지원하는 역할을 살펴봅니다.

### 전송 메커니즘이란?

전송 메커니즘은 클라이언트와 서버 간 데이터 교환 방식을 정의합니다. MCP는 다양한 환경과 요구 사항에 적합하도록 여러 전송 유형을 지원합니다:

- **stdio**: 표준 입력/및 출력으로, 로컬 및 CLI 기반 도구에 적합합니다. 간단하지만 웹이나 클라우드에는 적합하지 않습니다.
- **HTTP+SSE**: MCP에서 사용 중단된 기존 원격 전송 방식으로, `2025-03-26`
    Streamable HTTP로 대체되었습니다. 새 구현에는 사용하지 마세요.
- **Streamable HTTP**: 알림을 지원하고 확장성이 더 뛰어난 최신 HTTP 기반 스트리밍 전송 방식입니다. 대부분의 프로덕션 및 클라우드 시나리오에 권장됩니다.

### 비교표

아래 비교표를 보고 이러한 전송 메커니즘 간의 차이를 확인하세요:

| 전송 방식 | 상태 | 알림 | 일반적인 용도 |
|---|---|---|---|
| stdio | 현재 | 예 | 로컬 하위 프로세스 |
| HTTP+SSE | 사용 중단됨 | 예 | 기존 원격 구현 |
| Streamable HTTP | 현재 | 예 | 원격 및 클라우드 서버 |

> **팁:** 올바른 전송 방식을 선택하면 성능, 확장성 및 사용자 경험에 영향을 줍니다. **Streamable HTTP** 는 현대적이고 확장 가능하며 클라우드에 적합한 애플리케이션에 권장됩니다.

표준 전송 방식은 stdio와 Streamable HTTP입니다. HTTP+SSE는
이전 예제에서만 볼 수 있습니다.

## 스트리밍: 개념과 동기

효과적인 실시간 통신 시스템을 구현하려면 스트리밍의 기본 개념과 이를 사용하는 이유를 이해해야 합니다.

<strong>스트리밍</strong> 은 네트워크 프로그래밍 기법으로, 응답 전체가 준비될 때까지 기다리는 대신 데이터를 작고 관리하기 쉬운 청크 단위나 일련의 이벤트로 송수신할 수 있게 합니다. 특히 다음과 같은 경우에 유용합니다:

- 대용량 파일이나 데이터 세트.
- 실시간 업데이트 (예: 채팅, 진행률 표시줄).
- 사용자에게 진행 상황을 계속 알리고 싶은 장시간 실행 계산.

높은 수준에서 스트리밍과 관련해 알아야 할 내용은 다음과 같습니다:

- 데이터가 한 번에 모두 전달되는 것이 아니라 점진적으로 전달됩니다.
- 클라이언트는 데이터가 도착하는 대로 처리할 수 있습니다.
- 체감 지연 시간을 줄이고 사용자 경험을 개선합니다.

### 스트리밍을 사용하는 이유

스트리밍을 사용하는 이유는 다음과 같습니다:

- 사용자는 작업이 끝날 때까지 기다리는 대신 즉시 피드백을 받습니다.
- 실시간 애플리케이션과 응답성이 뛰어난 UI를 구현할 수 있습니다.
- 네트워크 및 컴퓨팅 리소스를 더 효율적으로 사용할 수 있습니다.

### 예: 현재 MCP 스트리밍과 일반 HTTP 스트리밍

Python 예제는 현재 MCP를 사용합니다. 아래의 간단한 Java WebFlux 비교 예제는
일반 HTTP를 사용하는 것이며, **MCP 구현이 아닙니다.**: GET 엔드포인트는
검색, 도구 또는 요청 메타데이터를 구현하지 않습니다. 현재 MCP를 완전히 구현한
Java 구현을 원한다면 [서버 및 클라이언트 가이드](solution/java/README.md),
를 사용하세요. 이 가이드는 도구 호출 중에 진행률을 `calculate` 보고합니다.

#### Python

**서버 (공식 MCP HTTP 앱을 사용하는 Python):**

```python
"""Stateless MCP Streamable HTTP with request-scoped progress."""

import asyncio

from mcp.server import MCPServer
from mcp.server.mcpserver import Context
from mcp.server.transport_security import TransportSecuritySettings

mcp = MCPServer("File processing")
security = TransportSecuritySettings(
    enable_dns_rebinding_protection=True,
    allowed_hosts=["127.0.0.1:*", "localhost:*"],
    allowed_origins=["http://127.0.0.1:*", "http://localhost:*"],
)


@mcp.tool()
async def process_files(message: str, ctx: Context) -> dict[str, object]:
    """Simulate processing three files and stream increasing progress."""
    files = [f"file_{index}.txt" for index in range(1, 4)]
    for completed, name in enumerate(files, 1):
        await asyncio.sleep(0.05)
        await ctx.report_progress(completed, total=len(files), message=f"Processed {name}")
    return {"files": files, "message": message}


app = mcp.streamable_http_app(
    stateless_http=True, transport_security=security, host="127.0.0.1",
)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)
```

**클라이언트 (공식 MCP 클라이언트를 사용하는 Python):**

```python
"""Consume MCP progress on the POST response, without a legacy GET stream."""

import asyncio

from mcp import Client
from mcp.types import DiscoverResult


async def show_progress(progress: float, total: float | None, message: str | None) -> None:
    print(f"{progress}/{total}: {message}")


async def main() -> None:
    async with Client("http://127.0.0.1:8000/mcp", mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        result = await client.call_tool(
            "process_files", {"message": "hello"}, progress_callback=show_progress,
        )
        if result.is_error:
            raise RuntimeError(str(result.content))
        print(result.structured_content)


if __name__ == "__main__":
    asyncio.run(main())
```

서버는 완전한 도구 결과 하나를 반환하기 전에 진행률 알림 세 개를 보고합니다.
SDK가 POST 응답 스트림을 관리하고 진행률을
호출의 콜백과 연결합니다. 별도의 `requests` 또는 FastAPI 의존성은 필요하지 않습니다.

#### Java

**서버 (Spring Boot와 Server-Sent Events를 사용하는 Java):**

```java
@RestController
public class CalculatorController {

    @GetMapping(value = "/calculate", produces = MediaType.TEXT_EVENT_STREAM_VALUE)
    public Flux<ServerSentEvent<String>> calculate(@RequestParam double a,
                                                   @RequestParam double b,
                                                   @RequestParam String op) {
        
        double result;
        switch (op) {
            case "add": result = a + b; break;
            case "sub": result = a - b; break;
            case "mul": result = a * b; break;
            case "div": result = b != 0 ? a / b : Double.NaN; break;
            default: result = Double.NaN;
        }

        return Flux.<ServerSentEvent<String>>just(
                    ServerSentEvent.<String>builder()
                        .event("info")
                        .data("Calculating: " + a + " " + op + " " + b)
                        .build(),
                    ServerSentEvent.<String>builder()
                        .event("result")
                        .data(String.valueOf(result))
                        .build()
                )
                .delayElements(Duration.ofSeconds(1));
    }
}
```

**클라이언트 (Spring WebFlux WebClient를 사용하는 Java):**

```java
@SpringBootApplication
public class CalculatorClientApplication implements CommandLineRunner {

    private final WebClient client = WebClient.builder()
            .baseUrl("http://localhost:8080")
            .build();

    @Override
    public void run(String... args) {
        client.get()
                .uri(uriBuilder -> uriBuilder
                        .path("/calculate")
                        .queryParam("a", 7)
                        .queryParam("b", 5)
                        .queryParam("op", "mul")
                        .build())
                .accept(MediaType.TEXT_EVENT_STREAM)
                .retrieve()
                .bodyToFlux(String.class)
                .doOnNext(System.out::println)
                .blockLast();
    }
}
```

**Java 구현 참고 사항:**

- Spring Boot의 리액티브 스택을 사용하며, 스트리밍에는 `Flux` 을 사용합니다.
- `ServerSentEvent` 이벤트 유형을 사용해 구조화된 이벤트 스트리밍을 제공하며,
- `WebClient` 와 함께 사용합니다. `bodyToFlux()` 리액티브 스트리밍 소비를 지원합니다.
- `delayElements()` 이벤트 사이의 처리 시간을 시뮬레이션합니다.
- 이벤트에는 다음과 같은 유형이 있을 수 있습니다: (`info`, `result`) 이를 통해 클라이언트가 더 효과적으로 처리할 수 있습니다.

### 비교: 기존 스트리밍과 MCP 스트리밍

기존 방식의 스트리밍과 MCP 스트리밍이 작동하는 방식의 차이를 다음과 같이 나타낼 수 있습니다:

| 기능                | 기존 HTTP 스트리밍         | MCP 스트리밍 (알림)      |
|------------------------|-------------------------------|-------------------------------------|
| 주요 응답          | 청크 단위                       | 마지막에 한 번                      |
| 진행률 업데이트       | 데이터 청크로 전송           | 알림으로 전송               |
| 클라이언트 요구 사항    | 스트림을 처리해야 함           | 호출별 SDK 진행률 콜백      |
| 사용 사례               | 대용량 파일, AI 토큰 스트림 | 요청 범위 진행률             |

### 권장 사항

Java `/calculate`
비교 예제와 같은 일반 HTTP 엔드포인트를 사용할지, 클라이언트 계약에 따라
MCP를 사용할지 선택하세요. 일반 엔드포인트는 단순 데이터 스트림에 적합할 수 있으며, MCP 진행률 알림은
최종 결과를 별도로 유지하면서 장시간 실행되는 도구 호출의 상태를 보고하는 데 유용합니다.

## MCP의 스트리밍

MCP에서 최종 도구 응답은 완전한 JSON-RPC 결과로 유지됩니다.
요청이 실행되는 동안 응답 스트림은
`notifications/progress` 해당 요청의 진행률 토큰과 연결된 메시지를 전달할 수 있습니다.

### 작동 방식

주요 결과는 여전히 단일 응답으로 전송됩니다. 하지만 처리 중에 별도의 메시지로 알림을 전송하여 클라이언트를 실시간으로 업데이트할 수 있습니다. 클라이언트는 이러한 알림을 처리하고 표시할 수 있어야 합니다.

### 실습: 요청 범위 진행률 처리하기

시작하기: [로컬 Python 서버](./solution/python/README.md). 이 클라이언트는
저장소에 포함된 `process_files` 도구를 사용하며, 외부
호스팅 서비스가 현재 사양을 지원한다고 가정하지 않습니다. 데이터는 루프백 외부로 나가지 않습니다.

CPython 3.13.17을 사용하고 가상 환경을 활성화한 상태에서 SDK를 설치합니다:

```sh
python -m pip install "mcp==2.3.0"
```

다음 이름으로 저장하세요: `progress_client.py` 그리고 실행하세요: `python progress_client.py`:

```python
"""Consume MCP progress on the POST response, without a legacy GET stream."""

import asyncio

from mcp import Client
from mcp.types import DiscoverResult


async def show_progress(progress: float, total: float | None, message: str | None) -> None:
    print(f"{progress}/{total}: {message}")


async def main() -> None:
    async with Client("http://127.0.0.1:8000/mcp", mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        result = await client.call_tool(
            "process_files", {"message": "hello"}, progress_callback=show_progress,
        )
        if result.is_error:
            raise RuntimeError(str(result.content))
        print(result.structured_content)


if __name__ == "__main__":
    asyncio.run(main())
```

진행률이 증가하는 업데이트 세 개가 표시된 후 완전한 파일 결과가 나와야 합니다.
스크립트는 `is_error` 을 검사합니다. HTTP 요청이 성공해도 도구는 실패할 수 있기 때문입니다.
진행률은 이 POST 응답에 속합니다. 지속형 프로토콜 세션이나
독립적인 GET 스트림, 세션 식별자는 필요하지 않습니다.

## 알림이란?

“알림”이라는 표현을 사용했는데, MCP 맥락에서는 무엇을 뜻할까요?

알림은 `id` 이 없고
응답도 받지 않는 JSON-RPC 메시지입니다. MCP는 진행률, 취소 및
기타 단방향 이벤트에 알림을 사용합니다.

MCP `2026-07-28` 에는 초기화 핸드셰이크나
`notifications/initialized`가 없습니다. SDK는 각 작업에서 요청 메타데이터를 독립적으로 전송합니다.
마다 요청 메타데이터를 독립적으로 전송합니다.

알림은 다음과 같은 JSON 메시지입니다:

```json
{
  "jsonrpc": "2.0",
  "method": "notifications/progress",
  "params": {
    "progressToken": "request-42",
    "progress": 1,
    "total": 3,
    "message": "Processed file 1"
  }
}
```

클라이언트는 시작 요청의 메타데이터에 진행률 토큰을 제공합니다.
토큰을 직접 만들지 말고 SDK 진행률 콜백을 사용하세요.
진행률은 대역 외 채널이 아닙니다. 활성 요청에 속합니다.
진단에는 stdio의 stderr를 사용하거나,
사용 중단된 프로토콜 Logging 기능 대신 OpenTelemetry와 같은 구조화된 관측 기능을 사용하세요.

## MCP에서 알림 구현하기

MCP에서 알림을 구현하려면 서버와 클라이언트 양쪽 모두 실시간 업데이트를 처리하도록 설정해야 합니다. 이를 통해 장시간 실행되는 작업 중에도 애플리케이션이 사용자에게 즉각적인 피드백을 제공할 수 있습니다.

### 서버 측: 알림 전송

서버 측부터 살펴보겠습니다. MCP에서는 요청을 처리하는 동안 알림을 보낼 수 있는 도구를 정의합니다. 서버는 컨텍스트 객체를 (보통 `ctx`) 사용하여 클라이언트에 메시지를 보냅니다.

#### Python

```python
from mcp.server.mcpserver import Context

@mcp.tool()
async def process_files(message: str, ctx: Context) -> dict[str, object]:
    """Simulate processing three files and stream increasing progress."""
    files = [f"file_{index}.txt" for index in range(1, 4)]
    for completed, name in enumerate(files, 1):
        await asyncio.sleep(0.05)
        await ctx.report_progress(completed, total=len(files), message=f"Processed {name}")
    return {"files": files, "message": message}
```

이 `process_files` 도구는 파일을 처리하는 동안 진행률을 보고합니다.
`ctx.report_progress(...)` 는 `notifications/progress`을 전송하며,
사용 중단된 로깅 콜백은 사용하지 않습니다.

진행률을 위해 HTTP 응답 스트리밍을 활성화하고, 도구를 호출할 때
`progress_callback` 를 전달하세요. 저장소에 포함된 서버는 다음과 같이 실행됩니다:

```python
# app was built with stateless_http=True and Host/Origin checks.
import uvicorn
uvicorn.run(app, host="127.0.0.1", port=8000)
```

#### .NET

```csharp
using System.ComponentModel;
using ModelContextProtocol;
using ModelContextProtocol.Server;

[McpServerToolType]
public sealed class FileTools
{
    [McpServerTool, Description("A tool that sends progress notifications")]
    public static async Task<string> ProcessFiles(
        string message,
        IProgress<ProgressNotificationValue> progress,
        CancellationToken cancellationToken)
    {
        for (int i = 1; i <= 3; i++)
        {
            progress.Report(new ProgressNotificationValue
            {
                Progress = i,
                Total = 3,
                Message = $"Processing file {i}/3..."
            });
            await Task.Delay(500, cancellationToken);
        }

        return $"Done: {message}";
    }
}
```

이 .NET 예제에서는 `ProcessFiles` 도구에 `[McpServerTool]` 특성이 지정되어 있으며, 각 파일을 처리하면서 클라이언트에 진행률 알림 세 개를 보냅니다. SDK는 `IProgress<ProgressNotificationValue>` 매개변수를 자동으로 주입하며, (이 매개변수는 도구의 입력 스키마에 표시되지 않습니다.)각 `progress.Report(...)` 호출은 클라이언트에 `notifications/progress` 메시지를 보냅니다.

.NET MCP 서버에서 알림을 사용하려면 `ModelContextProtocol.AspNetCore` 패키지의 Streamable HTTP 전송 방식을 사용해야 합니다:

```csharp
var builder = WebApplication.CreateBuilder(args);
builder.Configuration["AllowedHosts"] = "localhost;127.0.0.1;[::1]";
builder.WebHost.UseUrls("http://127.0.0.1:5000");

builder.Services
    .AddMcpServer()
    .WithHttpTransport(options => options.Stateless = true)
    .WithTools<FileTools>();

var app = builder.Build();
app.Use(async (context, next) =>
{
    var origin = context.Request.Headers.Origin;
    if (origin.Count > 0 &&
        (origin.Count != 1 || !string.Equals(origin[0],
            $"{context.Request.Scheme}://{context.Request.Host}", StringComparison.OrdinalIgnoreCase)))
    {
        context.Response.StatusCode = StatusCodes.Status403Forbidden;
        return;
    }
    await next(context);
});
app.MapMcp("/mcp");
app.Run();
```

### 클라이언트 측: 알림 수신

클라이언트는 메시지 핸들러를 구현하여 도착하는 알림을 처리하고 표시해야 합니다.

#### Python

에서 [실습 클라이언트](#exercise-consume-request-scoped-progress),
`show_progress` 는 호출의 진행률을 처리합니다. 명시적인 와이어 검색을 통해
하기 전에 서버의 기능을 등록합니다. `call_tool`SDK는 업데이트를
시작 요청과 연결합니다.

#### .NET

```csharp
using ModelContextProtocol;
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;

var transport = new HttpClientTransport(new()
{
    Endpoint = new Uri("http://127.0.0.1:5000/mcp")
});

await using var client = await McpClient.CreateAsync(transport,
    new McpClientOptions { ProtocolVersion = "2026-07-28" });

// Handle progress notifications as they arrive
var progress = new Progress<ProgressNotificationValue>(p =>
    Console.WriteLine($"NOTIFICATION: {p.Progress}/{p.Total} {p.Message}"));

var result = await client.CallToolAsync(
    "process_files",
    new Dictionary<string, object?> { ["message"] = "hello" },
    progress);

Console.WriteLine(result.Content.OfType<TextContentBlock>().First().Text);
```

이 .NET 예제에서 클라이언트는 `IProgress<ProgressNotificationValue>`
핸들러를 `CallToolAsync`에 전달합니다. SDK는 요청에 진행률 토큰을 연결하고
일치하는 `notifications/progress` 메시지를 해당 핸들러로 전달합니다.
콜백 스케줄링은 출력이 표시되는 시점에 영향을 줄 수 있습니다. 다른 알림
유형의 경우, 핸들러를 등록할 수 있습니다: `client.RegisterNotificationHandler(...)`.

Streamable HTTP에서는 응답 스트리밍을 활성화하고 요청에 진행률 콜백을
제공하세요. stdio도 알림을 지원합니다.

## 진행률 알림 및 시나리오

이 섹션에서는 MCP의 진행률 알림 개념과 그 중요성, 그리고 Streamable HTTP를 사용해 구현하는 방법을 설명합니다. 이해도를 높이는 실습 과제도 포함되어 있습니다.

진행률 알림은 장시간 실행되는 작업 중에 서버에서 클라이언트로 전송하는 실시간 메시지입니다. 전체 프로세스가 완료될 때까지 기다리는 대신, 서버는 현재 상태를 클라이언트에 계속 알려줍니다. 이를 통해 투명성과 사용자 경험이 향상되고 디버깅이 쉬워집니다.

**예제:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### 진행률 알림 구현 방법

MCP에서 진행률 알림을 구현하는 방법은 다음과 같습니다:

- **서버에서는:** 를 사용해 `ctx.report_progress(progress, total, message)` 각 항목을 처리할 때마다 진행률을 보고한 뒤 최종 결과를 반환합니다.
  합니다.
- **클라이언트에서는:** 도착하는 알림을 수신하고 표시하는 메시지 핸들러를 구현합니다. 이 핸들러는 알림과 최종 결과를 구분합니다.

이 [실습](#exercise-consume-request-scoped-progress) 에는 완전한
Python 클라이언트가 포함되어 있으며 해당 서버로 연결되는 링크도 있습니다.

## 보안 고려 사항

서버를 구현할 때는 항상 보안을 최우선으로 고려해야 합니다. 특히 MCP에서 Streamable HTTP와 같은 HTTP 기반 전송을 사용하는 경우 더욱 그렇습니다.

HTTP 기반 전송을 사용하는 MCP 서버를 구현할 때는 다양한 공격 경로와 보호 메커니즘을 세심하게 고려해야 하므로 보안이 매우 중요합니다.

### 개요

HTTP를 통해 MCP 서버를 공개할 때 보안은 매우 중요합니다. Streamable HTTP는 새로운 공격 표면을 만들기 때문에 신중한 구성이 필요합니다.

다음은 주요 보안 고려 사항입니다:

- **Host 및 Origin 검증**: HTTP Host와 필요한 경우 전송 방식에서 요구하는 `Origin`
  헤더를 검증하여 DNS 리바인딩 공격을 방어하세요.
  Origin 확인은 인증이 아닙니다. 브라우저가 아닌 클라이언트는 헤더를 생략할 수 있습니다.
- **루프백 바인딩**: 로컬 개발에서는 루프백 주소에 바인딩하세요.
  예: `127.0.0.1` 공용 인터페이스가 아닌 주소를 사용하세요.
- <strong>인증</strong>: 프로덕션 배포에서는 인증을 (예: API 키, OAuth) 구현하세요.
- **CORS**: 교차 출처 리소스 공유를 구성해 (CORS) 정책으로 접근을 제한하세요.
- **HTTPS**: 프로덕션에서는 HTTPS를 사용해 트래픽을 암호화하세요.

### 모범 사례

또한 MCP 스트리밍 서버의 보안을 구현할 때 따라야 할 모범 사례는 다음과 같습니다:

- 검증하지 않은 수신 요청을 절대 신뢰하지 마세요.
- 자격 증명이나 민감한 입력을 기록하지 않으면서 접근 및 오류를 모니터링하세요.
- 보안 취약점을 수정할 수 있도록 종속성을 정기적으로 업데이트하세요.

### 과제

MCP 스트리밍 서버에 보안을 구현할 때 다음과 같은 과제가 있습니다:

- 보안과 개발 편의성 간의 균형 맞추기
- 다양한 클라이언트 환경과의 호환성 보장

## SSE에서 Streamable HTTP로 업그레이드하기

기존 HTTP+SSE 전송 방식을 사용하는 애플리케이션은 Streamable
HTTP. 서버 전송 이벤트 (SSE) 는 Streamable HTTP 내의 응답 형식으로 계속 사용할 수 있습니다.

### 업그레이드해야 하는 이유

원격 MCP 서버에는 최신 Streamable HTTP를 사용하세요. SSE로도
POST 응답에서 진행 상황을 인코딩할 수 있으므로, 사용 중단된
독립형 HTTP+SSE 전송 방식이나 프로토콜 세션을 유지할 이유는 없습니다.

### 마이그레이션 단계

HTTP+SSE에서 Streamable HTTP로 마이그레이션하는 방법은 다음과 같습니다.

- **서버 업데이트** 저장소에 포함된 솔루션에 나온 상태 비저장 HTTP 앱을 사용하세요.
- **클라이언트 버전을 고정** 하여 `2026-07-28` 실제 기능을 명시적으로 검색하세요.
- **진행 상황 콜백 연결** 장시간 실행되는 각 도구 호출에 연결하세요.
- **전송 계약 테스트**: 요청 메타데이터, 라우팅 헤더, 완료된 결과,
  지원되지 않는 버전 오류, Host/Origin 검사 등을 테스트하세요.

### 호환성 유지

이 샘플은 자동으로 구버전 방식으로 전환하는 대신 기존 협상을 거부합니다.
클라이언트와 서버를 함께 마이그레이션하세요. 별도의 프로덕션 호환성
엔드포인트가 필요한 경우 이를 격리하고 폐기 계획을 문서화하세요. 해당 엔드포인트는
현재 사양을 따르는 이 샘플에 포함되지 않습니다.

### 과제

마이그레이션 중 다음 과제를 해결해야 합니다.

- 모든 클라이언트가 업데이트되었는지 확인
- 알림 전달 방식의 차이 처리

### 과제: 직접 스트리밍 MCP 앱 만들기

**시나리오:**
서버가 항목 목록을 처리하고 처리된 각 항목마다 알림을 보내는 (예: 파일 또는 문서) MCP 서버와 클라이언트를 만드세요. 클라이언트는 각 알림이 도착하는 즉시 표시해야 합니다.

**단계:**

1. 목록을 처리하고 각 항목에 대해 알림을 보내는 서버 도구를 구현하세요.
2. 업데이트를 표시하도록 호출별 진행 상황 콜백을 사용하는 클라이언트를 구현하세요.
3. 서버와 클라이언트를 모두 실행하고 알림을 확인하여 구현을 테스트하세요.

[솔루션](./solution/README.md)

## 요약

Streamable HTTP는 독립적인 요청을 전송하며 요청이 실행되는 동안 진행 상황
알림을 반환할 수 있습니다. 로컬 루프백 예제를 원격 배포하기 전에는
추가 보안 제어가 필요합니다.

## 이해도 확인

요청 범위 진행 상황 알림은 어디에 도착하나요? 알림을 발생시킨 요청의
응답 스트림에서 최종 응답 전에 도착합니다.

## 더 읽을거리 및 다음 단계

MCP 스트리밍 여정을 이어가고 지식을 넓힐 수 있도록, 이 섹션에서는 더 고급 애플리케이션을 구축하기 위한 추가 자료와 권장되는 다음 단계를 제공합니다.

### 더 읽을거리

- [Microsoft: .NET에서 HTTP 응답 스트림 읽기](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: 서버 전송 이벤트 (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: ASP.NET Core의 CORS](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: 스트리밍 요청](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### 다음 단계

- 실시간 분석, 채팅 또는 공동 편집에 스트리밍을 사용하는 더 고급 MCP 도구를 만들어 보세요.
- MCP 스트리밍을 프런트엔드 프레임워크와 통합하는 방법을 살펴보세요 (React, Vue 등) 실시간 UI 업데이트에 활용할 수 있습니다.
- 다음: [MCP Inspector로 디버깅](../13-mcp-inspector/README.md).
- 선택 사항: [Microsoft Foundry Toolkit 사용](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->