using System.ComponentModel;
using System.Net;
using System.Security.Cryptography;
using System.Text.Json;
using System.Text.Json.Nodes;
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;
using ModelContextProtocol.Server;

static bool IsAllowedOrigin(string? origin)
{
    if (origin is null) return true;
    if (!Uri.TryCreate(origin, UriKind.Absolute, out var parsed)) return false;
    return parsed.Scheme == Uri.UriSchemeHttp
        && (parsed.Host.Equals("localhost", StringComparison.OrdinalIgnoreCase)
            || parsed.Host.Equals("127.0.0.1", StringComparison.Ordinal))
        && parsed.UserInfo.Length == 0
        && origin.Equals(parsed.GetLeftPart(UriPartial.Authority), StringComparison.OrdinalIgnoreCase);
}

if (args.Contains("--client"))
{
    await SampleClient.Run(args);
    return;
}

var store = new Store();
void Configure(IServiceCollection services, ILoggingBuilder logging, string replica)
{
    logging.ClearProviders();
    logging.AddConsole(o => o.LogToStandardErrorThreshold = LogLevel.Trace);
    services.AddSingleton(store);
    services.AddSingleton(new Replica(replica));
    services.AddHttpContextAccessor();
}

if (!args.Contains("--http"))
{
    var builder = Host.CreateApplicationBuilder();
    Configure(builder.Services, builder.Logging, "stdio");
    builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
        .WithStdioServerTransport().WithTools<BasketTools>();
    await builder.Build().RunAsync();
    return;
}

WebApplication CreateApp(int port, string replica, bool mcp)
{
    var builder = WebApplication.CreateBuilder();
    builder.WebHost.UseUrls($"http://127.0.0.1:{port}");
    builder.Configuration["AllowedHosts"] = "127.0.0.1;localhost";
    Configure(builder.Services, builder.Logging, replica);
    if (mcp)
        builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
            .WithHttpTransport(o => o.Stateless = true).WithTools<BasketTools>();
    var app = builder.Build();
    app.Use(async (context, next) =>
    {
        var origin = context.Request.Headers.TryGetValue("Origin", out var values) ? values.ToString() : null;
        if (!IsAllowedOrigin(origin))
        {
            context.Response.StatusCode = 403;
            await context.Response.WriteAsync("Use a loopback host and origin");
            return;
        }
        var caller = context.Request.Headers.Authorization.ToString() switch
        {
            "Bearer local-alice" => "alice",
            "Bearer local-bob" => "bob",
            _ => null
        };
        if (caller is null)
        {
            context.Response.StatusCode = 401;
            await context.Response.WriteAsync("Use a documented local teaching credential");
            return;
        }
        context.Items["caller"] = caller;
        await next(context);
    });
    if (mcp) app.MapMcp("/mcp");
    return app;
}

await using var replicaA = CreateApp(0, "A", true);
await using var replicaB = CreateApp(0, "B", true);
await replicaA.StartAsync();
await replicaB.StartAsync();
var upstreams = new[] { replicaA.Urls.Single(), replicaB.Urls.Single() };
var portIndex = Array.IndexOf(args, "--port");
var port = portIndex < 0 ? 8017 : int.Parse(args[portIndex + 1]);
await using var gateway = CreateApp(port, "gateway", false);
using var http = new HttpClient(new SocketsHttpHandler { UseProxy = false });
var nextReplica = -1;
gateway.Map("/mcp", async context =>
{
    var index = (int)((uint)Interlocked.Increment(ref nextReplica) % 2);
    using var request = new HttpRequestMessage(new HttpMethod(context.Request.Method), upstreams[index] + "/mcp");
    if (context.Request.Method == "POST") request.Content = new StreamContent(context.Request.Body);
    foreach (var header in context.Request.Headers)
    {
        if (header.Key.Equals("Host", StringComparison.OrdinalIgnoreCase) ||
            header.Key.Equals("Content-Length", StringComparison.OrdinalIgnoreCase) ||
            header.Key.Equals("Connection", StringComparison.OrdinalIgnoreCase)) continue;
        if (!request.Headers.TryAddWithoutValidation(header.Key, header.Value.ToArray()))
            request.Content?.Headers.TryAddWithoutValidation(header.Key, header.Value.ToArray());
    }
    using var response = await http.SendAsync(request, context.RequestAborted);
    context.Response.StatusCode = (int)response.StatusCode;
    context.Response.ContentType = response.Content.Headers.ContentType?.ToString();
    context.Response.Headers["X-Replica"] = index == 0 ? "A" : "B";
    await response.Content.CopyToAsync(context.Response.Body, context.RequestAborted);
});
try
{
    await gateway.StartAsync();
    Console.WriteLine(JsonSerializer.Serialize(new { url = gateway.Urls.Single() + "/mcp" }));
    await gateway.WaitForShutdownAsync();
}
finally
{
    await replicaA.StopAsync();
    await replicaB.StopAsync();
}

sealed record Replica(string Name);
sealed record Basket(string Owner, DateTimeOffset Expires, List<string> Documents);
sealed class Store
{
    public object Gate { get; } = new();
    public Dictionary<string, Basket> Baskets { get; } = [];
}

[McpServerToolType]
sealed class BasketTools
{
    static string Owner(IHttpContextAccessor http) =>
        http.HttpContext?.Items["caller"] as string ?? "local-process";

    static CallToolResult Complete(object value) => new()
    {
        Content = [new TextContentBlock { Text = JsonSerializer.Serialize(value) }],
        StructuredContent = JsonSerializer.SerializeToElement(value)
    };

    [McpServerTool(Name = "create_basket"), Description("Create a short-lived basket belonging to the current caller.")]
    public static CallToolResult Create(Store store, Replica replica, IHttpContextAccessor http)
    {
        lock (store.Gate)
        {
            foreach (var key in store.Baskets.Where(pair => pair.Value.Expires <= DateTimeOffset.UtcNow)
                         .Select(pair => pair.Key).ToArray()) store.Baskets.Remove(key);
            if (store.Baskets.Count >= 100) throw new ModelContextProtocol.McpException("Basket limit reached; wait for expiry");
            var handle = Convert.ToHexString(RandomNumberGenerator.GetBytes(24));
            store.Baskets.Add(handle, new(Owner(http), DateTimeOffset.UtcNow.AddMinutes(5), []));
            return Complete(new { basket_id = handle, replica = replica.Name });
        }
    }

    [McpServerTool(Name = "add_document"), Description("Add an allowlisted document key, never a client-provided path.")]
    public static CallToolResult Add(Store store, Replica replica, IHttpContextAccessor http, string basket_id, string document)
    {
        lock (store.Gate)
        {
            if (!store.Baskets.TryGetValue(basket_id, out var basket) ||
                basket.Owner != Owner(http) || basket.Expires <= DateTimeOffset.UtcNow)
                throw new ModelContextProtocol.McpException("Basket unavailable");
            if (document != "guide") throw new ModelContextProtocol.McpException("Unknown document key; choose guide");
            if (!basket.Documents.Contains(document)) basket.Documents.Add(document);
            return Complete(new { documents = basket.Documents.ToArray(),
                text = "Pass document keys explicitly; the server controls access.", replica = replica.Name });
        }
    }
}

static class SampleClient
{
    public static async Task Run(string[] args)
    {
        var urlIndex = Array.IndexOf(args, "--url");
        IClientTransport transport = urlIndex < 0
            ? new StdioClientTransport(new()
            {
                Command = Environment.GetEnvironmentVariable("DOTNET_HOST_PATH") ?? "dotnet",
                Arguments = [typeof(SampleClient).Assembly.Location], Name = "stateless-learner"
            })
            : new HttpClientTransport(new()
            {
                Endpoint = new Uri(args[urlIndex + 1]),
                AdditionalHeaders = new Dictionary<string, string> { ["Authorization"] = "Bearer local-alice" },
                TransportMode = HttpTransportMode.StreamableHttp
            });
        // This performs a real discover probe and refuses legacy fallback.
        await using var client = await McpClient.CreateAsync(transport,
            new() { ProtocolVersion = "2026-07-28" });
        Console.WriteLine("Discovered 2026-07-28");
        Console.WriteLine("Tools: " + string.Join(", ", (await client.ListToolsAsync()).Select(t => t.Name)));
        var basket = await client.CallToolAsync("create_basket", new Dictionary<string, object?>());
        if (basket.IsError == true) throw new InvalidOperationException("Basket creation failed");
        var data = JsonNode.Parse(((TextContentBlock)basket.Content[0]).Text)!;
        var result = await client.CallToolAsync("add_document", new Dictionary<string, object?>
        {
            ["basket_id"] = data["basket_id"]!.GetValue<string>(), ["document"] = "guide"
        });
        if (result.IsError == true) throw new InvalidOperationException("Document addition failed");
        Console.WriteLine(((TextContentBlock)result.Content[0]).Text);
    }
}
