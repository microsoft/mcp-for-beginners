# 基于模型上下文协议的流式 HTTP (MCP)

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**级别:** 初级。 **预计用时:** 45–90 分钟，不包括环境设置。
**前置要求:** [stdio 传输](../05-stdio-server/README.md) 以及
对 HTTP 的基本了解。

**学习路径:** [上一步：stdio 传输](../05-stdio-server/README.md) |
[下一步：MCP Inspector](../13-mcp-inspector/README.md).

本课程将介绍使用 Streamable HTTP 进行流式传输。本地示例使用
环回地址上的 HTTP；远程部署则需要 HTTPS、适当的授权
和网络控制。你将了解传输方式、进度通知，以及
如何从旧版 HTTP+SSE 传输迁移。

## 你将学到什么

- 为部署选择 stdio 或 Streamable HTTP。
- 说明请求范围内的进度通知。
- 运行本地 HTTP 示例，并了解远程部署所需的控制措施。

> [!NOTE]
> 仓库中的解决方案面向 **MCP 规范 `2026-07-28`**.
> 当前的 Streamable HTTP 请求是自包含的
> POST 请求，带有 `MCP-Protocol-Version` 和 `Mcp-Method` 标头，以及
> `Mcp-Name` （需要时）。请参阅
> [MCP 有何变化：2026-07-28 规范](../../01-CoreConcepts/mcp-2026-07-28.md)
> 再将这些示例用于新的实现。

## MCP 中的传输机制与流式传输

本节将探讨 MCP 中可用的不同传输机制，以及它们在实现客户端与服务器之间实时通信的流式传输能力方面所发挥的作用。

### 什么是传输机制？

传输机制定义了客户端与服务器之间如何交换数据。MCP 支持多种传输类型，以适应不同的环境和需求：

- **stdio**: 标准输入/输出，适用于本地工具和命令行工具。简单易用，但不适用于 Web 或云环境。
- **HTTP+SSE**: 旧版远程传输方式，已在 MCP 中弃用 `2025-03-26`
    并由 Streamable HTTP 取代。不要将其用于新的实现。
- **Streamable HTTP**: 基于现代 HTTP 的流式传输方式，支持通知且可扩展性更佳。建议用于大多数生产和云场景。

### 对比表

请查看下方的对比表，了解这些传输机制之间的差异：

| 传输方式 | 状态 | 通知 | 典型用途 |
|---|---|---|---|
| stdio | 当前 | 是 | 本地子进程 |
| HTTP+SSE | 已弃用 | 是 | 旧版远程实现 |
| Streamable HTTP | 当前 | 是 | 远程和云服务器 |

> **提示:** 选择合适的传输方式会影响性能、可扩展性和用户体验。 **Streamable HTTP** 推荐用于现代化、可扩展且适用于云环境的应用。

标准传输方式是 stdio 和 Streamable HTTP。HTTP+SSE 只会出现在
较旧的示例中。

## 流式传输：概念与动机

了解流式传输的基本概念和动机，对于实现有效的实时通信系统至关重要。

<strong>流式传输</strong> 是网络编程中的一种技术，它允许数据以小块、易于处理的形式发送和接收，或以一系列事件的形式传输，而不必等待整个响应准备就绪。这对于以下情况尤其有用：

- 大型文件或数据集。
- 实时更新 (例如聊天、进度条).
- 需要让用户随时了解进展的长时间运行计算。

以下是你需要了解的流式传输概述：

- 数据逐步交付，而不是一次性全部交付。
- 客户端可以在数据到达时进行处理。
- 降低感知延迟并改善用户体验。

### 为什么要使用流式传输？

使用流式传输的原因如下：

- 用户能立即获得反馈，而不必等到最后
- 支持实时应用和响应迅速的用户界面
- 更有效地利用网络和计算资源

### 示例：当前 MCP 与通用 HTTP 流式传输

Python 示例使用当前版本的 MCP。下面简短的 Java WebFlux 对比示例
是通用 HTTP， **并非 MCP 实现；**: 其 GET 端点
未实现发现、工具或请求元数据。有关完整的当前版本
Java MCP 实现，请参阅 [服务器和客户端指南](solution/java/README.md),
该指南会在一次 `calculate` 工具调用期间报告进度。

#### Python

**服务器 (Python，使用官方 MCP HTTP 应用):**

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

**客户端 (Python，使用官方 MCP 客户端):**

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

服务器在返回一个完整的工具结果之前，会报告三条进度通知。
SDK 会管理 POST 响应流，并将进度与调用的回调关联起来。无需
或 FastAPI `requests` 依赖项。

#### Java

**服务器 (Java，使用 Spring Boot 和服务器发送事件):**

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

**客户端 (Java，使用 Spring WebFlux WebClient):**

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

**Java 实现说明:**

- 使用 Spring Boot 的响应式技术栈和 `Flux` 进行流式传输
- `ServerSentEvent` 提供带事件类型的结构化事件流
- `WebClient` ，而 `bodyToFlux()` 支持响应式流式传输消费
- `delayElements()` 模拟事件之间的处理耗时
- 事件可以带有以下类型 (`info`, `result`) 以便客户端更好地处理

### 对比：传统流式传输与 MCP 流式传输

传统方式与 MCP 中的流式传输工作方式之间的差异如下：

| 特性                | 传统 HTTP 流式传输         | MCP 流式传输 (通知)      |
|------------------------|-------------------------------|-------------------------------------|
| 主要响应          | 分块                       | 仅在最后发送一次                      |
| 进度更新       | 作为数据块发送           | 作为通知发送               |
| 客户端要求    | 必须处理数据流           | 每次调用的 SDK 进度回调      |
| 用例               | 大型文件、AI 令牌流 | 请求范围内的进度             |

### 建议

根据客户端约定，在通用 HTTP 端点（例如 Java `/calculate`
对比示例）与 MCP 之间进行选择。通用端点可能适用于
简单的数据流；MCP 进度通知则有助于报告
长时间运行的工具调用状态，同时将最终结果单独返回。

## MCP 中的流式传输

在 MCP 中，最终工具响应仍然是一个完整的 JSON-RPC 结果。
请求运行期间，其响应流可以承载
`notifications/progress` 与该请求的进度令牌相关联的消息。

### 工作原理

主要结果仍作为单个响应发送。不过，处理期间可以发送单独的通知消息，从而实时更新客户端。客户端必须能够处理并显示这些通知。

### 练习：使用请求范围内的进度

启动 [本地 Python 服务器](./solution/python/README.md)。此客户端
使用仓库中提供的 `process_files` 工具，而不是假定某个外部托管服务支持当前规范。数据不会离开环回地址。
。

激活 CPython 3.13.17 和虚拟环境后，安装 SDK：

```sh
python -m pip install "mcp==2.3.0"
```

将其保存为 `progress_client.py` 并运行 `python progress_client.py`:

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

预期会收到三条递增的进度更新，随后是完整的文件结果。
该脚本会检查 `is_error` 因为即使 HTTP 请求成功，工具调用仍可能失败。
进度属于此 POST 响应；无需持久协议会话、
独立的 GET 数据流或会话标识符。

## 什么是通知？

我们说了“通知”，那么在 MCP 中这是什么意思？

通知是一种 JSON-RPC 消息，它没有 `id` ，也不会
收到响应。MCP 使用通知来传递进度、取消操作以及
其他单向事件。

MCP `2026-07-28` 没有初始化握手，也没有
`notifications/initialized`。SDK 会在每项操作中独立发送请求元数据。
。

通知的 JSON 消息形式如下：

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

客户端会在发起请求的元数据中提供进度令牌。
请使用 SDK 进度回调，而不要手动构造令牌。
进度不是带外通道：它属于当前活动请求。
进行诊断时，对于 stdio，请使用 stderr；也可以使用结构化可观测性工具，例如
OpenTelemetry，而不要使用已弃用的协议 Logging 功能。

## 在 MCP 中实现通知

要在 MCP 中实现通知，需要设置服务器端和客户端，以便处理实时更新。这样，应用程序就能在长时间运行的操作期间向用户提供即时反馈。

### 服务器端：发送通知

先从服务器端开始。在 MCP 中，你可以定义工具，使其在处理请求时发送通知。服务器会使用上下文对象 (通常是 `ctx`) 向客户端发送消息。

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

这个 `process_files` 工具会在处理文件时报告进度。
`ctx.report_progress(...)` 会发送 `notifications/progress`；它不会使用
已弃用的日志回调。

为支持进度通知，请保持 HTTP 响应流式传输处于启用状态，并在调用工具时提供一个
`progress_callback` 。仓库中的服务器按如下方式运行：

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

在这个 .NET 示例中， `ProcessFiles` 工具使用了 `[McpServerTool]` 属性，并在处理每个文件时向客户端发送三条进度通知。SDK 会自动注入 `IProgress<ProgressNotificationValue>` 参数 (它不会出现在工具的输入架构中)，并且每次 `progress.Report(...)` 调用都会向客户端发送一条 `notifications/progress` 消息。

要在 .NET MCP 服务器中启用通知，请确保使用来自 `ModelContextProtocol.AspNetCore` 包的 Streamable HTTP 传输：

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

### 客户端：接收通知

客户端必须实现消息处理程序，以便在通知到达时处理并显示它们。

#### Python

在 [练习客户端](#exercise-consume-request-scoped-progress),
`show_progress` 中，会处理调用的进度。显式的线路发现会在
之前安装服务器的能力；SDK 会将更新与 `call_tool`发起请求关联起来。
。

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

在这个 .NET 示例中，客户端将一个 `IProgress<ProgressNotificationValue>`
处理程序传递给 `CallToolAsync`。SDK 会为请求附加进度令牌
，并将匹配的 `notifications/progress` 消息路由到该处理程序。
回调调度可能会影响输出显示的时间。对于其他通知
类型，可以使用 `client.RegisterNotificationHandler(...)`.

注册处理程序。对于 Streamable HTTP，请保持响应流式传输处于启用状态，并为请求提供进度回调。stdio 也支持通知。
。

## 进度通知与使用场景

本节将介绍 MCP 中进度通知的概念、其重要性，以及如何使用 Streamable HTTP 实现进度通知。你还会看到一个实践任务，以巩固所学内容。

进度通知是服务器在长时间运行的操作期间发送给客户端的实时消息。客户端不必等待整个过程完成，服务器会持续更新当前状态。这能提高透明度和用户体验，也让调试变得更容易。

**示例:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### 如何实现进度通知

以下是在 MCP 中实现进度通知的方法：

- **在服务器端:** 使用 `ctx.report_progress(progress, total, message)` ，在处理每个项目时发送
  ，然后再返回最终结果。
- **在客户端:** 实现一个消息处理程序，用于监听并显示到达的通知。此处理程序会区分通知和最终结果。

此 [练习](#exercise-consume-request-scoped-progress) 提供了完整的
Python 客户端，并链接到对应的服务器。

## 安全注意事项

实现任何服务器时，安全都应是首要考虑因素；尤其是使用 MCP 中的 Streamable HTTP 等基于 HTTP 的传输方式时。

使用基于 HTTP 的传输方式实现 MCP 服务器时，安全至关重要，需要仔细考虑多种攻击途径和防护机制。

### 概述

通过 HTTP 暴露 MCP 服务器时，安全至关重要。Streamable HTTP 会带来新的攻击面，因此需要仔细配置。

以下是一些重要的安全注意事项：

- **Host 和 Origin 验证**: 验证 HTTP Host，以及传输方式要求的任何 `Origin`
  标头，以帮助防御 DNS 重绑定攻击。
  Origin 检查不等于身份验证；非浏览器客户端可以省略该标头。
- <strong>绑定到环回地址</strong>: 本地开发时，请绑定到环回地址
  例如 `127.0.0.1` 而不是公共网络接口。
- <strong>身份验证</strong>: 在生产部署中实现身份验证 (例如 API 密钥、OAuth) 。
- **CORS**: 配置跨源资源共享 (（CORS）) 策略以限制访问。
- **HTTPS**: 在生产环境中使用 HTTPS 加密流量。

### 最佳实践

此外，在为 MCP 流式服务器实现安全措施时，还应遵循以下最佳实践：

- 切勿未经验证就信任传入的请求。
- 监控访问情况和错误，但不要记录凭据或敏感输入。
- 定期更新依赖项，以修补安全漏洞。

### 挑战

在 MCP 流式服务器中实现安全措施时，你会面临一些挑战：

- 在安全性与开发便利性之间取得平衡
- 确保与各种客户端环境兼容

## 从 SSE 迁移到 Streamable HTTP

对于使用旧版 HTTP+SSE 传输的应用，请迁移到 Streamable
HTTP。服务器发送事件 (SSE) 仍是 Streamable HTTP 中的一种响应格式。

### 为何升级？

远程 MCP 服务器应使用现代的 Streamable HTTP。SSE 仍可用于编码
POST 响应中的进度；这并不是保留已弃用的独立 HTTP+SSE
传输或协议会话的理由。

### 迁移步骤

以下是从 HTTP+SSE 迁移到 Streamable HTTP 的方法：

- <strong>更新服务器</strong> 使用已检入解决方案中展示的无状态 HTTP 应用。
- <strong>固定客户端</strong> 到 `2026-07-28` ，并明确发现实际功能。
- <strong>附加进度回调</strong> 到每个长时间运行的工具调用。
- <strong>测试线路契约</strong>: 请求元数据、路由标头、完整结果、
  不支持的版本错误，以及 Host/和 Origin 检查。

### 保持兼容性

这些示例会拒绝旧版协商，而不会静默降级。
同时迁移客户端和服务器。如果需要单独的生产兼容性
端点，请将其隔离并记录其退役计划；它不属于这些当前规范的
示例。

### 挑战

迁移期间，请确保应对以下挑战：

- 确保所有客户端都已更新
- 处理通知传递方式的差异

### 作业：构建自己的流式 MCP 应用

**场景:**
构建一个 MCP 服务器和客户端，其中服务器会处理一系列项目， (例如文件或文档，) 并为每个已处理的项目发送一条通知。客户端应在每条通知到达时显示它。

**步骤:**

1. 实现一个服务器工具，用于处理列表并为每个项目发送通知。
2. 实现一个客户端，并为每次调用配置进度回调以显示更新。
3. 运行服务器和客户端来测试实现，并观察通知。

[解决方案](./solution/README.md)

## 总结

Streamable HTTP 会发送独立完整的请求，并可在请求运行期间返回进度
通知。本地回环示例在部署到远程环境之前需要
额外的安全控制。

## 检查你的理解

请求级进度通知会在哪里到达？在产生这些通知的请求对应的响应流中，
并且会先于该请求的最终响应到达。

## 延伸阅读与后续步骤

若要继续探索 MCP 流式传输并扩展知识，本节提供了更多资源和建议的后续步骤，助你构建更高级的应用程序。

### 延伸阅读

- [Microsoft：在 .NET 中读取 HTTP 响应流](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft：服务器发送事件 (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft：ASP.NET Core 中的 CORS](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests：流式请求](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### 接下来做什么？

- 尝试构建更高级的 MCP 工具，利用流式传输进行实时分析、聊天或协作编辑。
- 探索将 MCP 流式传输与前端框架集成 (React、Vue 等) 以实现实时 UI 更新。
- 下一节： [使用 MCP Inspector 进行调试](../13-mcp-inspector/README.md).
- 可选： [使用 Microsoft Foundry Toolkit](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->