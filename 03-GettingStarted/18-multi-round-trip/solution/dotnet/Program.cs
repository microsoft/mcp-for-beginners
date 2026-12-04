using System.ComponentModel;
using System.Security.Cryptography;
using System.Text.Json;
using Microsoft.AspNetCore.DataProtection;
using ModelContextProtocol;
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;
using ModelContextProtocol.Server;

if (args.Contains("--client"))
{
    await SampleClient.Run(args);
    return;
}

void Configure(IServiceCollection services, ILoggingBuilder logging)
{
    logging.ClearProviders();
    logging.AddConsole(o => o.LogToStandardErrorThreshold = LogLevel.Trace);
    services.AddHttpContextAccessor();
    services.AddSingleton(new StateProtector());
}

if (!args.Contains("--http"))
{
    var builder = Host.CreateApplicationBuilder();
    Configure(builder.Services, builder.Logging);
    builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
        .WithStdioServerTransport().WithTools<NoteTools>();
    await builder.Build().RunAsync();
    return;
}

var web = WebApplication.CreateBuilder();
var portIndex = Array.IndexOf(args, "--port");
var port = portIndex < 0 ? 8018 : int.Parse(args[portIndex + 1]);
web.WebHost.UseUrls($"http://127.0.0.1:{port}");
web.Configuration["AllowedHosts"] = "127.0.0.1;localhost";
Configure(web.Services, web.Logging);
web.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true).WithTools<NoteTools>();
await using var app = web.Build();
app.Use(async (context, next) =>
{
    if (context.Request.Headers.ContainsKey("Origin"))
    {
        context.Response.StatusCode = 403;
        await context.Response.WriteAsync("Local non-browser clients only");
        return;
    }
    var caller = context.Request.Headers.Authorization.ToString() switch
    {
        "Bearer local-alice" => "alice", "Bearer local-bob" => "bob", _ => null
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
app.MapMcp("/mcp");
await app.StartAsync();
Console.WriteLine(JsonSerializer.Serialize(new { url = app.Urls.Single() + "/mcp" }));
await app.WaitForShutdownAsync();

sealed record NoteState(string Caller, string Method, string Tool, string Topic);

sealed class StateProtector
{
    // Ephemeral protection never writes keys to the user's profile.
    readonly ITimeLimitedDataProtector protector = new EphemeralDataProtectionProvider()
        .CreateProtector("mcp-note-preview-v1").ToTimeLimitedDataProtector();
    readonly double ttl = double.Parse(Environment.GetEnvironmentVariable("SAMPLE_STATE_TTL_SECONDS") ?? "600",
        System.Globalization.CultureInfo.InvariantCulture);

    public string Mint(NoteState state)
    {
        if (!(ttl > 0 && ttl <= 600)) throw new InvalidOperationException("State TTL must be between 0 and 600 seconds");
        return protector.Protect(JsonSerializer.Serialize(state), TimeSpan.FromSeconds(ttl));
    }

    public void Verify(string token, NoteState expected)
    {
        try
        {
            if (JsonSerializer.Deserialize<NoteState>(protector.Unprotect(token)) != expected)
                throw new CryptographicException("Binding mismatch");
        }
        catch (Exception error) when (error is CryptographicException or JsonException)
        {
            Console.Error.WriteLine("Rejected invalid or expired requestState");
            throw new McpProtocolException("Invalid or expired requestState", McpErrorCode.InvalidParams);
        }
    }
}

[McpServerToolType]
sealed class NoteTools
{
    static CallToolResult Result(string text, bool error = false) => new()
    {
        Content = [new TextContentBlock { Text = text }], IsError = error
    };

    [McpServerTool(Name = "preview_note"), Description("Preview a note after the user chooses brief or detailed; saves nothing.")]
    public static CallToolResult Preview(string topic, McpServer server, RequestContext<CallToolRequestParams> context,
        StateProtector protector, IHttpContextAccessor http)
    {
        if (topic.Length is < 1 or > 80) return Result("Topic must contain 1-80 characters", true);
        var elicitation = server.ClientCapabilities?.Elicitation;
        if (elicitation is null || (elicitation.Form is null && elicitation.Url is not null))
            throw new MissingRequiredClientCapabilityException(new() { Elicitation = new() { Form = new() } });
        var caller = http.HttpContext?.Items["caller"] as string ?? "local-process";
        var expected = new NoteState(caller, "tools/call", "preview_note", topic);
        if (context.Params.RequestState is { } state)
        {
            protector.Verify(state, expected);
            if (context.Params.InputResponses?.TryGetValue("style", out var response) == true)
            {
                var answer = response.Deserialize(InputResponse.ElicitResultJsonTypeInfo);
                if (answer?.Action is "decline" or "cancel")
                    return Result($"{answer.Action}: no note generated", true);
                if (answer?.Action != "accept" || answer.Content?.TryGetValue("style", out var value) != true ||
                    value.ValueKind != JsonValueKind.String || value.GetString() is not ("brief" or "detailed"))
                    return Result("Invalid style; choose brief or detailed", true);
                return Result($"{value.GetString()} note about {topic}");
            }
        }
        // The capability check above applies independently on every retry.
        throw new InputRequiredException(inputRequests: new Dictionary<string, InputRequest>
        {
            ["style"] = InputRequest.ForElicitation(new ElicitRequestParams
            {
                Message = $"Choose a style for a note about {topic}.",
                RequestedSchema = new()
                {
                    Required = ["style"],
                    Properties = new Dictionary<string, ElicitRequestParams.PrimitiveSchemaDefinition>
                    {
                        ["style"] = new ElicitRequestParams.UntitledSingleSelectEnumSchema { Enum = ["brief", "detailed"] }
                    }
                }
            })
        }, requestState: protector.Mint(expected));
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
                Arguments = [typeof(SampleClient).Assembly.Location], Name = "note-learner"
            })
            : new HttpClientTransport(new()
            {
                Endpoint = new Uri(args[urlIndex + 1]), TransportMode = HttpTransportMode.StreamableHttp,
                AdditionalHeaders = new Dictionary<string, string> { ["Authorization"] = "Bearer local-alice" }
            });
        await using var client = await McpClient.CreateAsync(transport, new McpClientOptions
        {
            ProtocolVersion = "2026-07-28",
            Capabilities = new() { Elicitation = new() { Form = new() } },
            Handlers = new()
            {
                ElicitationHandler = (request, cancellationToken) =>
                {
                    if (request?.Mode != "form") throw new InvalidOperationException("Only form input is supported");
                    Console.WriteLine("input_required: original request has ended");
                    Console.WriteLine(request.Message);
                    Console.Write("brief / detailed / decline / cancel: ");
                    var answer = Console.ReadLine()?.Trim();
                    var result = answer is "brief" or "detailed"
                        ? new ElicitResult
                        {
                            Action = "accept", Content = new Dictionary<string, JsonElement>
                            {
                                ["style"] = JsonSerializer.SerializeToElement(answer)
                            }
                        }
                        : new ElicitResult { Action = answer == "decline" ? "decline" : "cancel" };
                    return ValueTask.FromResult(result);
                }
            }
        });
        // The SDK echoes the protected state and uses a fresh id for the retry.
        var result = await client.CallToolAsync("preview_note", new Dictionary<string, object?> { ["topic"] = "MCP" });
        Console.WriteLine("complete: " + ((TextContentBlock)result.Content[0]).Text);
    }
}
