using System.Diagnostics;
using System.Net;
using System.Net.Sockets;
using System.Text;
using System.Text.Json;
using System.Text.Json.Nodes;
using System.Threading.Channels;
using ModelContextProtocol;
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;

public static class ProtocolSmoke
{
    private const string Version = "2026-07-28";

    public static void Require(bool condition, string message)
    {
        if (!condition) throw new InvalidOperationException(message);
    }

    public static async Task StdioAsync(string dotnet, string assembly,
        Dictionary<string, (object Arguments, string Expected)> tools, bool divisionByZero = false)
    {
        Require(File.Exists(assembly), $"Build the server first: {assembly}");
        await CheckAsync(new StdioClientTransport(new()
        {
            Command = dotnet,
            Arguments = [assembly],
            InheritEnvironmentVariables = false,
            EnvironmentVariables = new Dictionary<string, string?>
            {
                ["DOTNET_ROOT"] = Environment.GetEnvironmentVariable("DOTNET_ROOT")
            }
        }), tools, divisionByZero);
        Console.WriteLine($"PASS stdio {assembly}");
    }

    public static async Task HttpAsync(string dotnet, string assembly,
        Dictionary<string, (object Arguments, string Expected)> tools, bool divisionByZero = false)
    {
        using var listener = new TcpListener(IPAddress.Loopback, 0);
        listener.Start();
        var port = ((IPEndPoint)listener.LocalEndpoint).Port;
        listener.Stop();
        var address = $"http://127.0.0.1:{port}";
        var start = new ProcessStartInfo(dotnet)
        {
            RedirectStandardOutput = true,
            RedirectStandardError = true,
            UseShellExecute = false
        };
        start.ArgumentList.Add(assembly);
        start.ArgumentList.Add("--urls");
        start.ArgumentList.Add(address);
        using var server = Process.Start(start) ?? throw new InvalidOperationException("Cannot start HTTP server");
        var stdout = server.StandardOutput.ReadToEndAsync();
        var stderr = server.StandardError.ReadToEndAsync();
        try
        {
            using var timeout = new CancellationTokenSource(TimeSpan.FromSeconds(30));
            using var http = new HttpClient(new WireHandler());
            while (true)
            {
                timeout.Token.ThrowIfCancellationRequested();
                if (server.HasExited) throw new InvalidOperationException(await stderr + await stdout);
                try
                {
                    using var ready = await http.GetAsync(address, timeout.Token);
                    break;
                }
                catch (HttpRequestException)
                {
                    await Task.Delay(100, timeout.Token);
                }
            }
            var endpoint = new Uri($"{address}/mcp");
            await CheckHttpEndpointAsync(endpoint, tools, divisionByZero);
            Console.WriteLine($"PASS HTTP {assembly}: request headers, no session, Origin/Host policy");
        }
        finally
        {
            if (!server.HasExited) server.Kill(entireProcessTree: true);
            await server.WaitForExitAsync();
            await Task.WhenAll(stdout, stderr);
        }
    }

    public static async Task CheckHttpEndpointAsync(Uri endpoint,
        Dictionary<string, (object Arguments, string Expected)> tools, bool divisionByZero = false,
        CancellationToken cancellationToken = default)
    {
        using var http = new HttpClient(new WireHandler());
        await CheckAsync(new HttpClientTransport(new()
        {
            Endpoint = endpoint,
            TransportMode = HttpTransportMode.StreamableHttp
        }, http), tools, divisionByZero, cancellationToken);
        using var forbidden = new HttpRequestMessage(HttpMethod.Post, endpoint);
        forbidden.Headers.Add("Origin", "https://untrusted.invalid");
        forbidden.Content = new StringContent("{}", Encoding.UTF8, "application/json");
        using var response = await http.SendAsync(forbidden, cancellationToken);
        Require(response.StatusCode == HttpStatusCode.Forbidden, "HTTP must reject an untrusted Origin");
        using var get = await http.GetAsync(endpoint, cancellationToken);
        Require(get.StatusCode == HttpStatusCode.MethodNotAllowed, "No standalone GET stream");
        using var invalidHost = new HttpRequestMessage(HttpMethod.Get, endpoint);
        invalidHost.Headers.Host = "untrusted.invalid";
        using var hostResponse = await http.SendAsync(invalidHost, cancellationToken);
        Require(hostResponse.StatusCode == HttpStatusCode.BadRequest, "HTTP Host allowlist");
    }

    private static async Task CheckAsync(IClientTransport transport,
        Dictionary<string, (object Arguments, string Expected)> tools, bool divisionByZero,
        CancellationToken cancellationToken = default)
    {
        using var timeout = CancellationTokenSource.CreateLinkedTokenSource(cancellationToken);
        timeout.CancelAfter(TimeSpan.FromSeconds(45));
        var recording = new RecordingTransport(transport);
        await using var client = await McpClient.CreateAsync(recording,
            new McpClientOptions { ProtocolVersion = Version }, cancellationToken: timeout.Token);

        async Task<JsonElement> Request(string method, object? parameters = null, string version = Version)
        {
            var node = parameters is null ? new JsonObject() : JsonSerializer.SerializeToNode(parameters)!.AsObject();
            node["_meta"] = new JsonObject
            {
                ["io.modelcontextprotocol/protocolVersion"] = version,
                ["io.modelcontextprotocol/clientCapabilities"] = new JsonObject(),
                ["io.modelcontextprotocol/clientInfo"] = new JsonObject
                {
                    ["name"] = "curriculum-smoke", ["version"] = "1.0"
                }
            };
            JsonRpcResponse response;
            recording.ProtocolVersionOverride = version == Version ? null : version;
            try
            {
                response = await client.SendRequestAsync(new JsonRpcRequest
                {
                    Method = method, Params = node
                }, timeout.Token);
            }
            finally
            {
                recording.ProtocolVersionOverride = null;
            }
            var result = JsonSerializer.SerializeToElement(response.Result);
            Require(result.GetProperty("resultType").GetString() == "complete", $"{method}: resultType");
            if (method is "server/discover" or "tools/list" or "resources/list" or "prompts/list")
            {
                Require(result.GetProperty("ttlMs").GetDouble() >= 0, $"{method}: ttlMs");
                Require(result.GetProperty("cacheScope").GetString() is "public" or "private", $"{method}: cacheScope");
            }
            return result;
        }

        var discover = await Request("server/discover");
        Require(discover.GetProperty("supportedVersions").EnumerateArray().Any(v => v.GetString() == Version),
            "Discovery must advertise the target protocol");
        var capabilities = discover.GetProperty("capabilities");
        Require(!capabilities.TryGetProperty("resources", out _) && !capabilities.TryGetProperty("prompts", out _),
            "Add resource/prompt tests if the sample exposes these capabilities");
        var listed = await Request("tools/list");
        var names = listed.GetProperty("tools").EnumerateArray().Select(t => t.GetProperty("name").GetString()!).ToArray();
        Require(names.Order(StringComparer.Ordinal).SequenceEqual(tools.Keys.Order(StringComparer.Ordinal)),
            $"Unexpected tools: {string.Join(", ", names)}");
        var again = await Request("tools/list");
        Require(names.SequenceEqual(again.GetProperty("tools").EnumerateArray()
            .Select(t => t.GetProperty("name").GetString()!)), "Tool ordering must be deterministic");
        foreach (var (name, check) in tools)
        {
            var result = await Request("tools/call", new { name, arguments = check.Arguments });
            Require(!result.TryGetProperty("isError", out var error) || !error.GetBoolean(), $"{name}: tool error");
            var text = string.Join("", result.GetProperty("content").EnumerateArray()
                .Where(c => c.GetProperty("type").GetString() == "text").Select(c => c.GetProperty("text").GetString()));
            var matches = name == "get_server_info"
                ? JsonNode.Parse(text)!["description"]!.GetValue<string>().Contains(check.Expected, StringComparison.Ordinal)
                : text == check.Expected;
            Require(matches, $"{name}: expected {check.Expected}, got {text}");
        }
        if (divisionByZero)
        {
            var result = await Request("tools/call", new { name = "divide", arguments = new { numberA = 1, numberB = 0 } });
            Require(result.GetProperty("isError").GetBoolean(), "Division by zero must return a tool error");
        }
        try
        {
            await Request("tools/list", version: "2099-01-01");
            throw new InvalidOperationException("Unsupported protocol was accepted");
        }
        catch (McpProtocolException ex) when (ex.ErrorCode == (McpErrorCode)(-32022)) { }
        Require(recording.Methods[0] == "server/discover" &&
            !recording.Methods.Contains("initialize") &&
            !recording.Methods.Contains("notifications/initialized"), "Must not use a handshake");
    }

    private sealed class RecordingTransport(IClientTransport inner) : IClientTransport
    {
        public List<string> Methods { get; } = [];
        public string? ProtocolVersionOverride { get; set; }
        public string Name => inner.Name;

        public async Task<ITransport> ConnectAsync(CancellationToken cancellationToken = default)
            => new RecordingSession(await inner.ConnectAsync(cancellationToken), this);
    }

    private sealed class RecordingSession(ITransport inner, RecordingTransport recording) : ITransport
    {
        public string? SessionId => inner.SessionId;
        public ChannelReader<JsonRpcMessage> MessageReader => inner.MessageReader;
        public ValueTask DisposeAsync() => inner.DisposeAsync();

        public Task SendMessageAsync(JsonRpcMessage message, CancellationToken cancellationToken = default)
        {
            Require(SessionId is null, "Modern protocol must not establish a session");
            if (message is JsonRpcRequest request)
            {
                recording.Methods.Add(request.Method);
                var meta = request.Params!["_meta"]!;
                Require(meta["io.modelcontextprotocol/protocolVersion"]!.GetValue<string>() == Version,
                    $"{request.Method}: wrong version");
                Require(meta["io.modelcontextprotocol/clientCapabilities"] is not null, $"{request.Method}: missing capabilities");
                Require(meta["io.modelcontextprotocol/clientInfo"] is not null, $"{request.Method}: missing client info");
                // Change the serialized request after the SDK stamps its negotiated version.
                if (recording.ProtocolVersionOverride is { } version)
                    meta["io.modelcontextprotocol/protocolVersion"] = version;
            }
            if (message is JsonRpcNotification notification)
                recording.Methods.Add(notification.Method);
            return inner.SendMessageAsync(message, cancellationToken);
        }
    }

    private sealed class WireHandler() : DelegatingHandler(new HttpClientHandler())
    {
        protected override async Task<HttpResponseMessage> SendAsync(HttpRequestMessage request, CancellationToken cancellationToken)
        {
            if (request.Method == HttpMethod.Post && !request.Headers.Contains("Origin"))
            {
                var body = JsonNode.Parse(await request.Content!.ReadAsStringAsync(cancellationToken))!;
                var method = body["method"]!.GetValue<string>();
                Require(request.Headers.GetValues("Mcp-Method").Single() == method, "Mcp-Method header");
                if (method == "tools/call")
                    Require(request.Headers.GetValues("Mcp-Name").Single() == body["params"]!["name"]!.GetValue<string>(), "Mcp-Name header");
                Require(!request.Headers.Contains("Mcp-Session-Id"), "No HTTP session header");
            }
            var response = await base.SendAsync(request, cancellationToken);
            Require(!response.Headers.Contains("Mcp-Session-Id"), "Server must not mint a session header");
            return response;
        }
    }
}
