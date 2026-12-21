# Streamable HTTP wit Model Context Protocol (MCP)

Dis lesson na for [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Beginner. **Estimated time to plan:** 45–90 minutes, no include setup.
**Wetin you need know before:** [The stdio transport](../05-stdio-server/README.md) and
small-small familiarity wit HTTP.

**Journey:** [Previous: stdio transport](../05-stdio-server/README.md) |
[Next: MCP Inspector](../13-mcp-inspector/README.md).

Dis lesson go introduce streaming wit Streamable HTTP. Di local examples dey use
HTTP for loopback; remote deployment need HTTPS and correct authorization
and network controls. You go explore transports, progress notifications, and
how to migrate from di old HTTP+SSE transport.

## Wetin you go learn

- Choose between stdio and Streamable HTTP for deployment.
- Explain request-scoped progress notifications.
- Run local HTTP example and identify di controls wey remote deployment need.

> [!NOTE]
> Di solutions wey dey inside di repository target **MCP Specification `2026-07-28`**.
> Current Streamable HTTP requests dey stand on dia own
> POST requests wit `MCP-Protocol-Version` and `Mcp-Method` headers, plus
> `Mcp-Name` when e dey required. See
> [Wetin Don Change for MCP: Di 2026-07-28 Specification](../../01-CoreConcepts/mcp-2026-07-28.md)
> before you use dese examples for new implementation.

## Transport Mechanisms and Streaming for MCP

Dis section go explore di different transport mechanisms wey dey available for MCP and how dem dey help make streaming possible for real-time communication between clients and servers.

### Wetin Be Transport Mechanism?

Transport mechanism dey define how client and server dey exchange data. MCP support different transport types to fit different environments and needs:

- **stdio**: Standard input/and output, e dey good for local and CLI-based tools. E simple but e no fit web or cloud.
- **HTTP+SSE**: Di old remote transport, wey MCP don deprecate for `2025-03-26`
    and replace wit Streamable HTTP. No use am for new implementations.
- **Streamable HTTP**: Modern HTTP-based streaming transport, wey support notifications and better scalability. Na wetin dem recommend for most production and cloud situations.

### Comparison Table

Look di comparison table below to understand di difference between dese transport mechanisms:

| Transport | Status | Notifications | Where dem dey use am usually |
|---|---|---|---|
| stdio | Current | Yes | Local subprocesses |
| HTTP+SSE | Deprecated | Yes | Old remote implementations |
| Streamable HTTP | Current | Yes | Remote and cloud servers |

> **Tip:** Di transport wey you choose dey affect performance, scalability, and how users experience am. **Streamable HTTP** na wetin dem recommend for modern, scalable, and cloud-ready applications.

Di standard transports na stdio and Streamable HTTP. HTTP+SSE dey appear for
old examples only.

## Streaming: Concepts and Why E Matter

E important make you understand di main concepts and reasons behind streaming if you wan build effective real-time communication systems.

**Streaming** na one technique for network programming wey dey allow data to send and receive in small, manageable chunks or as series of events, instead make person wait make complete response ready. E dey especially useful for:

- Big files or datasets.
- Real-time updates (for example, chat, progress bars).
- Long-running computations wey you wan keep user updated about.

Na wetin you need know about streaming for general:

- Dem dey deliver data gradually, no be all at once.
- Client fit process data as e dey arrive.
- E dey reduce how long delay feel and improve user experience.

### Why use streaming?

Na dese reasons make people use streaming:

- Users dey get feedback immediately, no be only for di end
- E dey make real-time applications and responsive UIs possible
- E dey use network and compute resources more efficiently

### Example: current MCP and general HTTP streaming

Di Python example dey use current MCP. Di short Java WebFlux comparison
wey dey below na general HTTP, **e no be MCP implementation**: di GET endpoint
no dey implement discovery, tools, or request metadata. For complete current
Java MCP implementations, use di [server and client guide](solution/java/README.md),
wey dey report progress during `calculate` tool call.

#### Python

**Server (Python, wey dey use official MCP HTTP app):**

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

**Client (Python, wey dey use official MCP client):**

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

Di server dey report three progress notifications before e return one complete
tool result. Di SDK dey manage di POST response stream and connect progress
to di call callback. No `requests` or FastAPI dependency dey needed.

#### Java

**Server (Java, wey dey use Spring Boot and Server-Sent Events):**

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

**Client (Java, wey dey use Spring WebFlux WebClient):**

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

- E dey use Spring Boot reactive stack wit `Flux` for streaming
- `ServerSentEvent` e dey provide structured event streaming wit event types
- `WebClient` wit `bodyToFlux()` e dey enable reactive streaming consumption
- `delayElements()` e dey imitate processing time between events
- Events fit get types (`info`, `result`) to make client handle dem better

### Comparison: Classic Streaming and MCP Streaming

We fit show di difference between how streaming dey work for "classical" style and how e dey work for MCP like dis:

| Feature                | Classic HTTP Streaming         | MCP Streaming (Notifications)      |
|------------------------|-------------------------------|-------------------------------------|
| Main response          | Chunked                       | One, for di end                      |
| Progress updates       | Dem dey send am as data chunks           | Dem dey send am as notifications               |
| Wetin client need do    | E must process stream           | Progress callback for each call wit SDK      |
| Wetin dem dey use am for               | Big files, AI token streams | Progress wey belong to one request             |

### Recommendations

Choose between general HTTP endpoint, like di Java `/calculate`
comparison, and MCP based on di client contract. General endpoint fit work for
simple data streams; MCP progress notifications dey help report how
long-running tool calls dey go, while di final result remain separate.

## Streaming for MCP

For MCP, di final tool response still be complete JSON-RPC result.
As request dey run, di response stream fit carry
`notifications/progress` messages wey dey connect to di progress token for dat request.

### How e dey work

Dem still dey send di main result as one response. But dem fit send notifications as separate messages during processing, to update client as things dey happen. Client must fit handle and show dese notifications.

### Exercise: receive progress wey belong to one request

Start di [local Python server](./solution/python/README.md). Dis client
dey use di `process_files` tool wey dey inside di repository, instead make e assume say external
hosted service dey support current specification. No data dey leave loopback.

Wit CPython 3.13.17 and virtual environment wey don activate, install di SDK:

```sh
python -m pip install "mcp==2.3.0"
```

Save dis as `progress_client.py` and run am `python progress_client.py`:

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

Expect three progress updates wey dey increase, then di complete file result.
Di script dey check `is_error` because tool fit fail even when HTTP work.
Progress belong to dis POST response; no persistent protocol session,
standalone GET stream, or session identifier dey needed.

## Wetin Be Notification?

We talk say "Notification"; wetin dat one mean for MCP?

Notification na JSON-RPC message wey no get `id` and e no
receive response. MCP dey use notifications for progress, cancellation, and
other one-way events.

MCP `2026-07-28` no get initialization handshake or
`notifications/initialized`. Di SDK dey send request metadata separately
for each operation.

Notification dey look like dis as JSON message:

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

Client dey provide progress token for metadata of di request wey start am.
Use SDK progress callbacks instead of creating tokens by hand.
Progress no be out-of-band channel: e belong to di request wey dey active.
For diagnostics, use stderr wit stdio or structured observability like
OpenTelemetry, no be di protocol Logging feature wey dem don deprecate.

## How to Implement Notifications for MCP

To implement notifications for MCP, you need set up both server and client sides to handle real-time updates. Dis one go allow your application give users immediate feedback during long-running operations.

### Server side: Sending Notifications

Make we start wit server side. For MCP, you dey define tools wey fit send notifications as dem dey process requests. Di server dey use context object (wey usually be `ctx`) to send messages to di client.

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

Di `process_files` tool dey report progress as e dey process files.
`ctx.report_progress(...)` dey send `notifications/progress`; e no dey use
di logging callback wey dem don deprecate.

Make HTTP response streaming stay enabled for progress, and provide
`progress_callback` when you dey call di tool. Di server wey dey inside di repository dey run like dis:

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

For dis .NET example, dem mark di `ProcessFiles` tool wit di `[McpServerTool]` attribute, and e dey send three progress notifications to di client as e dey process each file. Di SDK dey inject di `IProgress<ProgressNotificationValue>` parameter automatically (e no dey show for di tool input schema), and each `progress.Report(...)` call dey send one `notifications/progress` message to di client.

To enable notifications for your .NET MCP server, make sure say you dey use Streamable HTTP transport from di `ModelContextProtocol.AspNetCore` package:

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

### Client side: Receiving Notifications

Di client must implement message handler to process and show notifications as dem dey arrive.

#### Python

For di [exercise client](#exercise-consume-request-scoped-progress),
`show_progress` dey handle progress for di call. Explicit wire discovery dey install
server capabilities before `call_tool`; SDK dey connect updates to
di request wey start am.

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

For dis .NET example, di client dey pass one `IProgress<ProgressNotificationValue>`
handler to `CallToolAsync`. Di SDK dey attach progress token to di request
and dey route matching `notifications/progress` messages go dat handler.
How callback dey schedule fit affect when output go show. For other notification
types, you fit register handler wit `client.RegisterNotificationHandler(...)`.

For Streamable HTTP, make response streaming stay enabled and provide progress
callback for di request. Stdio sef dey support notifications.

## Progress Notifications and Situations

Dis section dey explain progress notifications for MCP, why dem matter, and how to implement dem wit Streamable HTTP. You go also find practical assignment wey go help make you understand am well.

Progress notifications na real-time messages wey server dey send to client during long-running operations. Instead make everybody wait for di whole process to finish, server dey update client about current status. Dis one dey improve transparency and user experience, and e dey make debugging easier.

**Example:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### How to Implement Progress Notifications

Na so you fit implement progress notifications for MCP:

- **For server:** Use `ctx.report_progress(progress, total, message)` as
  e dey process each item, before e return di final result.
- **For client:** Implement message handler wey dey listen and show notifications as dem dey arrive. Dis handler dey tell notifications apart from di final result.

Di [exercise](#exercise-consume-request-scoped-progress) get complete
Python client and links go di server.

## Security Considerations

Security suppose be top priority when you dey implement any server, especially when you dey use HTTP-based transports like Streamable HTTP for MCP.

When you dey implement MCP servers wit HTTP-based transports, security become very important, and e need careful attention to different attack vectors and protection methods.

### Overview

Security dey very important when you expose MCP servers over HTTP. Streamable HTTP dey bring new attack surfaces, so e need careful configuration.

Na some important security things to consider:

- **Host and Origin validation**: Validate HTTP host and any `Origin`
  header as di transport require, to help protect against DNS rebinding.
  Origin checks no be authentication; non-browser clients fit leave out di header.
- **Loopback binding**: For local development, bind to loopback address
  like `127.0.0.1` instead of public interface.
- **Authentication**: Implement authentication (for example, API keys, OAuth) for production deployments.
- **CORS**: Set up Cross-Origin Resource Sharing (CORS) policies to restrict access.
- **HTTPS**: Use HTTPS for production to encrypt traffic.

### Best Practices

Plus, na some best practices to follow when you dey add security to your MCP streaming server:

- No ever trust incoming requests before validation.
- Monitor access and errors, but no log credentials or sensitive inputs.
- Update dependencies regularly to patch security vulnerabilities.

### Challenges

You go face some challenges when you dey add security to MCP streaming servers:

- Balance security wit how easy development be
- Make sure say e dey work wit different client environments

## Upgrade from SSE to Streamable HTTP

For applications wey dey use old HTTP+SSE transport, migrate go Streamable
HTTP. Server-Sent Events (SSE) still dey remain response format inside Streamable HTTP.

### Why Upgrade?

Use modern Streamable HTTP for remote MCP servers. SSE still fit encode
progress for POST response; e no be reason to keep the deprecated
standalone HTTP+SSE transport or protocol session.

### Steps to Migrate

Na so you go migrate from HTTP+SSE go Streamable HTTP:

- **Update the server** make e use the stateless HTTP app wey dey for the solution wey dem check in.
- **Set the client** make e use `2026-07-28` and discover the real capabilities directly.
- **Add progress callback** to each tool call wey go take long time.
- **Test the wire contract**: request metadata, routing headers, complete results,
  unsupported-version errors, and Host/Origin checks.

### Keeping Compatibility

These samples reject old negotiation instead of quietly downgrading.
Migrate clients and servers together. If you need a separate production compatibility
endpoint, keep am separate and document when dem go retire am; e no be part
of these samples wey follow the current specification.

### Challenges

Make sure say you handle these challenges as you migrate:

- Making sure say you update all clients
- Handling differences for how notifications dey reach

### Assignment: Build Your Own Streaming MCP App

**Scenario:**
Build MCP server and client wey the server go use process a list of items (for example, files or documents) and send notification for every item wey e process. The client suppose show each notification as e arrive.

**Steps:**

1. Build server tool wey dey process a list and send notification for every item.
2. Build client wey get progress callback for each call to show updates.
3. Test wetin you build by running both server and client, then watch the notifications.

[Solution](./solution/README.md)

## Summary

Streamable HTTP send requests wey stand by demself and fit return progress
notifications while request dey run. Local loopback examples need
extra security controls before you deploy dem remotely.

## Check Wetin You Understand

Where request-scoped progress notifications dey arrive? For the response stream
for the request wey produce dem, before the final response.

## More Reading & Wetin Next?

To continue your journey with MCP streaming and grow your knowledge, this section get extra resources and suggested next steps for building more advanced applications.

### More Reading

- [Microsoft: Read HTTP response streams in .NET](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: Server-Sent Events (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: CORS in ASP.NET Core](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: Streaming Requests](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### Wetin Next?

- Try to build more advanced MCP tools wey use streaming for real-time analytics, chat, or collaborative editing.
- Explore how to integrate MCP streaming with frontend frameworks (like React, Vue, and others) for live UI updates.
- Next: [Debugging with MCP Inspector](../13-mcp-inspector/README.md).
- Optional: [Use Microsoft Foundry Toolkit](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->