# Streamable HTTP with Model Context Protocol (MCP)

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Beginner. **Planning estimate:** 45–90 minutes, excluding setup.
**Prerequisite:** [The stdio transport](../05-stdio-server/README.md) and
basic familiarity with HTTP.

**Journey:** [Previous: stdio transport](../05-stdio-server/README.md) |
[Next: MCP Inspector](../13-mcp-inspector/README.md).

This lesson introduces streaming with Streamable HTTP. The local examples use
HTTP on loopback; a remote deployment needs HTTPS and appropriate authorization
and network controls. You'll explore transports, progress notifications, and
migration from the older HTTP+SSE transport.

## What you'll learn

- Choose between stdio and Streamable HTTP for a deployment.
- Explain request-scoped progress notifications.
- Run a local HTTP example and identify controls needed for remote deployment.

> [!NOTE]
> The checked-in solutions target **MCP Specification `2026-07-28`**.
> Current Streamable HTTP requests are self-contained
> POST requests with `MCP-Protocol-Version` and `Mcp-Method` headers, plus
> `Mcp-Name` where required. See
> [What's Changed in MCP: The 2026-07-28 Specification](../../01-CoreConcepts/mcp-2026-07-28.md)
> before using these examples in a new implementation.

## Transport Mechanisms and Streaming in MCP

This section explores the different transport mechanisms available in MCP and their role in enabling streaming capabilities for real-time communication between clients and servers.

### What is a Transport Mechanism?

A transport mechanism defines how data is exchanged between the client and server. MCP supports multiple transport types to suit different environments and requirements:

- **stdio**: Standard input/output, suitable for local and CLI-based tools. Simple but not suitable for web or cloud.
- **HTTP+SSE**: The legacy remote transport, deprecated in MCP `2025-03-26`
    and replaced by Streamable HTTP. Do not use it for new implementations.
- **Streamable HTTP**: Modern HTTP-based streaming transport, supporting notifications and better scalability. Recommended for most production and cloud scenarios.

### Comparison Table

Have a look at the comparison table below to understand the differences between these transport mechanisms:

| Transport | Status | Notifications | Typical use |
|---|---|---|---|
| stdio | Current | Yes | Local subprocesses |
| HTTP+SSE | Deprecated | Yes | Legacy remote implementations |
| Streamable HTTP | Current | Yes | Remote and cloud servers |

> **Tip:** Choosing the right transport impacts performance, scalability, and user experience. **Streamable HTTP** is recommended for modern, scalable, and cloud-ready applications.

The standard transports are stdio and Streamable HTTP. HTTP+SSE appears in
older examples only.

## Streaming: Concepts and Motivation

Understanding the fundamental concepts and motivations behind streaming is essential for implementing effective real-time communication systems.

**Streaming** is a technique in network programming that allows data to be sent and received in small, manageable chunks or as a sequence of events, rather than waiting for an entire response to be ready. This is especially useful for:

- Large files or datasets.
- Real-time updates (e.g., chat, progress bars).
- Long-running computations where you want to keep the user informed.

Here's what you need to know about streaming at high level:

- Data is delivered progressively, not all at once.
- The client can process data as it arrives.
- Reduces perceived latency and improves user experience.

### Why use streaming?

The reasons for using streaming are the following:

- Users get feedback immediately, not just at the end
- Enables real-time applications and responsive UIs
- More efficient use of network and compute resources

### Example: current MCP and generic HTTP streaming

The Python example uses current MCP. The short Java WebFlux comparison
below is generic HTTP, **not an MCP implementation**: its GET endpoint
doesn't implement discovery, tools, or request metadata. For complete current
Java MCP implementations, use the [server and client guide](solution/java/README.md),
which reports progress during a `calculate` tool call.

#### Python

**Server (Python, using the official MCP HTTP app):**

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

**Client (Python, using the official MCP client):**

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

The server reports three progress notifications before returning one complete
tool result. The SDK manages the POST response stream and associates progress
with the call's callback. No `requests` or FastAPI dependency is needed.

#### Java

**Server (Java, using Spring Boot and Server-Sent Events):**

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

**Client (Java, using Spring WebFlux WebClient):**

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

**Java Implementation Notes:**

- Uses Spring Boot's reactive stack with `Flux` for streaming
- `ServerSentEvent` provides structured event streaming with event types
- `WebClient` with `bodyToFlux()` enables reactive streaming consumption
- `delayElements()` simulates processing time between events
- Events can have types (`info`, `result`) for better client handling

### Comparison: Classic Streaming vs MCP Streaming

The differences between how streaming works in a "classical" manner versus how it works in MCP can be depicted like so:

| Feature                | Classic HTTP Streaming         | MCP Streaming (Notifications)      |
|------------------------|-------------------------------|-------------------------------------|
| Main response          | Chunked                       | Single, at end                      |
| Progress updates       | Sent as data chunks           | Sent as notifications               |
| Client requirements    | Must process stream           | Per-call SDK progress callback      |
| Use case               | Large files, AI token streams | Request-scoped progress             |

### Key Differences Observed

Additionally, here are some key differences:

- **Communication Pattern:**
  - Classic HTTP streaming: Uses simple chunked transfer encoding to send data in chunks
  - MCP streaming: Uses a structured notification system with JSON-RPC protocol

- **Message Format:**
  - Classic HTTP: Plain text chunks with newlines
  - MCP: Structured `notifications/progress` messages with a progress token

- **Client Implementation:**
  - Classic HTTP: Simple client that processes streaming responses
  - MCP: SDK client with a progress callback on the initiating request

- **Progress Updates:**
  - Classic HTTP: The progress is part of the main response stream
  - MCP: Progress is sent via separate notification messages while the main response comes at the end

### Recommendations

Choose between a generic HTTP endpoint, such as the Java `/calculate`
comparison, and MCP based on the client contract.

- **For simple streaming needs:** Classic HTTP streaming is simpler to implement and sufficient for basic streaming needs.

- **For complex, interactive applications:** MCP streaming provides a more structured approach with richer metadata and separation between notifications and final results.

- **For AI applications:** MCP's notification system is particularly useful for long-running AI tasks where you want to keep users informed of progress.

## Streaming in MCP

Ok, so you've seen some recommendations and comparisons so far on the difference between classical streaming and streaming in MCP. Let's get into detail exactly how you can leverage streaming in MCP.

Understanding how streaming works within the MCP framework is essential for building responsive applications that provide real-time feedback to users during long-running operations.

In MCP, the final tool response remains a complete JSON-RPC result.
While a request is running, its response stream can carry
`notifications/progress` messages correlated with that request's progress token.

### How it works

The main result is still sent as a single response. However, notifications can be sent as separate messages during processing and thereby update the client in real time. The client must be able to handle and display these notifications.

### Exercise: consume request-scoped progress

Start the [local Python server](./solution/python/README.md). This client
uses the checked-in `process_files` tool rather than assuming an external
hosted service supports the current specification. No data leaves loopback.

With CPython 3.13.17 and a virtual environment activated, install the SDK:

```sh
python -m pip install "mcp==2.3.0"
```

Save this as `progress_client.py` and run `python progress_client.py`:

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

Expect three increasing progress updates followed by the complete file result.
The script checks `is_error` because a tool can fail even when HTTP succeeds.
Progress belongs to this POST response; no persistent protocol session,
standalone GET stream, or session identifier is needed.

## What is a Notification?

We said "Notification", what does that mean in the context of MCP?

A notification is a JSON-RPC message that does not have an `id` and does not
receive a response. MCP uses notifications for progress, cancellation, and
other one-way events.

MCP `2026-07-28` has no initialization handshake or
`notifications/initialized`. The SDK sends request metadata independently
on each operation.

A notification looks like so as a JSON message:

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

The client supplies the progress token in the initiating request's metadata.
Use SDK progress callbacks rather than constructing tokens manually.
Progress isn't an out-of-band channel: it belongs to the active request.
For diagnostics, use stderr with stdio or structured observability such as
OpenTelemetry, not the deprecated protocol Logging feature.

## Implementing Notifications in MCP

To implement notifications in MCP, you need to set up both the server and client sides to handle real-time updates. This allows your application to provide immediate feedback to users during long-running operations.

### Server-side: Sending Notifications

Let's start with the server side. In MCP, you define tools that can send notifications while processing requests. The server uses the context object (usually `ctx`) to send messages to the client.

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

The `process_files` tool reports progress while processing files.
`ctx.report_progress(...)` sends `notifications/progress`; it doesn't use
the deprecated logging callback.

Keep HTTP response streaming enabled for progress, and supply a
`progress_callback` when calling the tool. The checked-in server runs as follows:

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

In this .NET example, the `ProcessFiles` tool is marked with the `[McpServerTool]` attribute and sends three progress notifications to the client as it processes each file. The SDK injects the `IProgress<ProgressNotificationValue>` parameter automatically (it doesn't appear in the tool's input schema), and each `progress.Report(...)` call sends a `notifications/progress` message to the client.

To enable notifications in your .NET MCP server, ensure you're using the Streamable HTTP transport from the `ModelContextProtocol.AspNetCore` package:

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

### Client-side: Receiving Notifications

The client must implement a message handler to process and display notifications as they arrive.

#### Python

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

The `show_progress` callback handles this call's progress. Explicit wire
discovery installs the server's real capabilities before `call_tool`;
the SDK associates updates with the initiating request.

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

In this .NET example, the client passes an `IProgress<ProgressNotificationValue>`
handler to `CallToolAsync`. The SDK attaches a progress token to the request
and routes matching `notifications/progress` messages to that handler.
Callback scheduling can affect when output appears. For other notification
types, you can register a handler with `client.RegisterNotificationHandler(...)`.

For Streamable HTTP, keep response streaming enabled and provide a progress
callback on the request. Stdio also supports notifications.

## Progress Notifications & Scenarios

This section explains the concept of progress notifications in MCP, why they matter, and how to implement them using Streamable HTTP. You'll also find a practical assignment to reinforce your understanding.

Progress notifications are real-time messages sent from the server to the client during long-running operations. Instead of waiting for the entire process to finish, the server keeps the client updated about the current status. This improves transparency, user experience, and makes debugging easier.

**Example:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### Why Use Progress Notifications?

Progress notifications are essential for several reasons:

- **Better user experience:** Users see updates as work progresses, not just at the end.
- **Real-time feedback:** Clients can display progress bars or logs, making the app feel responsive.
- **Easier debugging and monitoring:** Developers and users can see where a process might be slow or stuck.

### How to Implement Progress Notifications

Here's how you can implement progress notifications in MCP:

- **On the server:** Use `ctx.report_progress(progress, total, message)` as
  each item is processed, before returning the final result.
- **On the client:** Implement a message handler that listens for and displays notifications as they arrive. This handler distinguishes between notifications and the final result.

**Server Example:**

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

**Client Example:**

#### Python

```python
async def show_progress(progress: float, total: float | None, message: str | None) -> None:
    print(f"{progress}/{total}: {message}")
```

## Security Considerations

Security should be a top priority when implementing any server, especially when using HTTP-based transports like Streamable HTTP in MCP.

When implementing MCP servers with HTTP-based transports, security becomes a paramount concern that requires careful attention to multiple attack vectors and protection mechanisms.

### Overview

Security is critical when exposing MCP servers over HTTP. Streamable HTTP introduces new attack surfaces and requires careful configuration.

Here are some key security considerations:

- **Host and Origin validation**: Validate the HTTP host and any `Origin`
  header as required by the transport to help defend against DNS rebinding.
  Origin checks aren't authentication; non-browser clients can omit the header.
- **Loopback binding**: For local development, bind to a loopback address
  such as `127.0.0.1` rather than a public interface.
- **Authentication**: Implement authentication (e.g., API keys, OAuth) for production deployments.
- **CORS**: Configure Cross-Origin Resource Sharing (CORS) policies to restrict access.
- **HTTPS**: Use HTTPS in production to encrypt traffic.

### Best Practices

Additionally, here are some best practices to follow when implementing security in your MCP streaming server:

- Never trust incoming requests without validation.
- Monitor access and errors without logging credentials or sensitive inputs.
- Regularly update dependencies to patch security vulnerabilities.

### Challenges

You will face some challenges when implementing security in MCP streaming servers:

- Balancing security with ease of development
- Ensuring compatibility with various client environments

## Upgrading from SSE to Streamable HTTP

For applications using the legacy HTTP+SSE transport, migrate to Streamable
HTTP. Server-Sent Events (SSE) remain a response format within Streamable HTTP.

### Why Upgrade?

Use modern Streamable HTTP for remote MCP servers. SSE can still encode
progress on a POST response; it isn't a reason to retain the deprecated
standalone HTTP+SSE transport or a protocol session.

### Migration Steps

Here's how to migrate from HTTP+SSE to Streamable HTTP:

- **Update the server** to the stateless HTTP app shown in the checked-in solution.
- **Pin the client** to `2026-07-28` and explicitly discover real capabilities.
- **Attach a progress callback** to each long-running tool call.
- **Test the wire contract**: request metadata, routing headers, complete results,
  unsupported-version errors, and Host/Origin checks.

### Maintaining Compatibility

These samples reject legacy negotiation instead of silently downgrading.
Migrate clients and servers together. If a separate production compatibility
endpoint is required, isolate it and document its retirement; it isn't part
of these current-specification samples.

### Challenges

Ensure you address the following challenges during migration:

- Ensuring all clients are updated
- Handling differences in notification delivery

### Assignment: Build Your Own Streaming MCP App

**Scenario:**
Build an MCP server and client where the server processes a list of items (e.g., files or documents) and sends a notification for each item processed. The client should display each notification as it arrives.

**Steps:**

1. Implement a server tool that processes a list and sends notifications for each item.
2. Implement a client with a per-call progress callback to display updates.
3. Test your implementation by running both server and client, and observe the notifications.

[Solution](./solution/README.md)

## Summary

Streamable HTTP sends self-contained requests and can return progress
notifications while a request is running. Local loopback examples need
additional security controls before remote deployment.

## Check your understanding

Where do request-scoped progress notifications arrive? On the response stream
for the request that produced them, before its final response.

## Further Reading & What Next?

To continue your journey with MCP streaming and expand your knowledge, this section provides additional resources and suggested next steps for building more advanced applications.

### Further Reading

- [Microsoft: Introduction to HTTP Streaming](https://learn.microsoft.com/aspnet/core/fundamentals/http-requests?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430#streaming)
- [Microsoft: Server-Sent Events (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: CORS in ASP.NET Core](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: Streaming Requests](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### What Next?

- Try building more advanced MCP tools that use streaming for real-time analytics, chat, or collaborative editing.
- Explore integrating MCP streaming with frontend frameworks (React, Vue, etc.) for live UI updates.
- Next: [Debugging with MCP Inspector](../13-mcp-inspector/README.md).
- Optional: [Use Microsoft Foundry Toolkit](../07-aitk/README.md).
