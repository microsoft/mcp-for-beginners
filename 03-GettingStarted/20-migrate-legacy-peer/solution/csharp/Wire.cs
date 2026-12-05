using System.Diagnostics;
using System.Text.Encodings.Web;
using System.Text.Json;
using System.Text.Json.Nodes;
using System.Text.RegularExpressions;
using System.Threading.Channels;
using ModelContextProtocol;
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;

namespace MigrationLab;

/// <summary>One JSON-RPC message on the wire. HTTP records also keep the status code.</summary>
public sealed record WireRecord(string Direction, JsonObject Message, int? HttpStatus = null)
{
    public const string ToServer = "client->server";
    public const string ToClient = "server->client";

    public string? Method => Message["method"]?.GetValue<string>();
    public string? Id => Message["id"]?.ToJsonString();
    public bool IsRequest => Direction == ToServer && Method is not null && Id is not null;
}

/// <summary>Everything the client sent and received, in order. The proof works from this alone.</summary>
public sealed class Trace
{
    private readonly List<WireRecord> _records = [];

    public IReadOnlyList<WireRecord> Records
    {
        get { lock (_records) return [.. _records]; }
    }

    public void Add(WireRecord record)
    {
        lock (_records) _records.Add(record);
    }

    public List<string> SentMethods() =>
        Records.Where(r => r.Direction == WireRecord.ToServer && r.Method is not null).Select(r => r.Method!).ToList();

    public List<WireRecord> Requests(string method) => Records.Where(r => r.IsRequest && r.Method == method).ToList();

    public JsonObject? ReplyTo(WireRecord request) =>
        Records.FirstOrDefault(r => r.Direction == WireRecord.ToClient && r.Method is null && r.Id == request.Id)?.Message;

    public JsonObject? ReplyTo(string method) => Requests(method).Select(ReplyTo).LastOrDefault(reply => reply is not null);

    public int? ErrorCodeFor(string method) => ReplyTo(method)?["error"]?["code"]?.GetValue<int>();

    public int? HttpStatusFor(string method) => Requests(method).LastOrDefault()?.HttpStatus;

    public string Summary() => string.Join(", ", SentMethods());

    /// <summary>Writes one JSON object per line, numbered in wire order.</summary>
    public void WriteJsonLines(string path)
    {
        using var writer = new StreamWriter(path) { NewLine = "\n" };
        var seq = 0;
        foreach (var record in Records)
        {
            var line = new JsonObject { ["seq"] = ++seq, ["dir"] = record.Direction };
            if (record.HttpStatus is { } status)
            {
                line["http"] = status;
            }

            line["message"] = record.Message.DeepClone();
            writer.WriteLine(line.ToJsonString(Readable));
        }
    }

    // Keeps "->" and quotes readable in the .jsonl files; they're never embedded in HTML.
    private static readonly JsonSerializerOptions Readable = new() { Encoder = JavaScriptEncoder.UnsafeRelaxedJsonEscaping };
}

/// <summary>
/// Wraps any SDK client transport and records each message. It uses only the public
/// <see cref="IClientTransport"/> and <see cref="ITransport"/> interfaces.
/// </summary>
public sealed class RecordingClientTransport(IClientTransport inner, Trace trace) : IClientTransport
{
    public string Name => inner.Name;

    public async Task<ITransport> ConnectAsync(CancellationToken cancellationToken = default) =>
        new RecordingTransport(await inner.ConnectAsync(cancellationToken), trace);

    private sealed class RecordingTransport : ITransport
    {
        private readonly ITransport _inner;
        private readonly Trace _trace;
        private readonly Channel<JsonRpcMessage> _received = Channel.CreateUnbounded<JsonRpcMessage>();
        private readonly Task _pump;

        public RecordingTransport(ITransport inner, Trace trace)
        {
            _inner = inner;
            _trace = trace;
            _pump = PumpAsync();
        }

        public string? SessionId => _inner.SessionId;

        public ChannelReader<JsonRpcMessage> MessageReader => _received.Reader;

        public Task SendMessageAsync(JsonRpcMessage message, CancellationToken cancellationToken = default)
        {
            _trace.Add(new WireRecord(WireRecord.ToServer, Snapshot(message)));
            return _inner.SendMessageAsync(message, cancellationToken);
        }

        public async ValueTask DisposeAsync()
        {
            await _inner.DisposeAsync();
            await _pump;
        }

        private async Task PumpAsync()
        {
            try
            {
                await foreach (var message in _inner.MessageReader.ReadAllAsync())
                {
                    _trace.Add(new WireRecord(WireRecord.ToClient, Snapshot(message)));
                    await _received.Writer.WriteAsync(message);
                }

                await _inner.MessageReader.Completion;
                _received.Writer.TryComplete();
            }
            catch (Exception error)
            {
                // Keep the transport's closing reason so the SDK can still report it.
                _received.Writer.TryComplete(error);
            }
        }

        private static JsonObject Snapshot(JsonRpcMessage message) =>
            JsonSerializer.SerializeToNode(message, McpJsonUtilities.DefaultOptions)!.AsObject();
    }
}

/// <summary>Records every HTTP exchange: the JSON-RPC body, the status, and any JSON reply.</summary>
public sealed class RecordingHandler(Trace trace) : DelegatingHandler(new SocketsHttpHandler())
{
    protected override async Task<HttpResponseMessage> SendAsync(HttpRequestMessage request, CancellationToken cancellationToken)
    {
        JsonObject? body = null;
        if (request.Content is not null)
        {
            body = JsonNode.Parse(await request.Content.ReadAsStringAsync(cancellationToken)) as JsonObject;
        }

        var response = await base.SendAsync(request, cancellationToken);
        trace.Add(new WireRecord(WireRecord.ToServer,
            body ?? new JsonObject { ["http"] = request.Method.Method }, (int)response.StatusCode));

        if (response.Content.Headers.ContentType?.MediaType == "application/json")
        {
            await response.Content.LoadIntoBufferAsync(cancellationToken);
            if (JsonNode.Parse(await response.Content.ReadAsStringAsync(cancellationToken)) is JsonObject reply)
            {
                trace.Add(new WireRecord(WireRecord.ToClient, reply, (int)response.StatusCode));
            }
        }

        return response;
    }
}

/// <summary>Starts the frozen, standard-library Python peers from <c>../python</c>.</summary>
public static class Peers
{
    public const string Token = "let-me-in";

    public static string Python { get; } = Environment.GetEnvironmentVariable("PYTHON") is { Length: > 0 } python ? python : "python";

    public static string Directory { get; } = FindPeers();

    public static IClientTransport Stdio(string script, IEnumerable<string>? args, Trace trace, string? token = null) =>
        new RecordingClientTransport(new StdioClientTransport(new StdioClientTransportOptions
        {
            Command = Python,
            Arguments = [Path.Combine(Directory, script), .. args ?? []],
            WorkingDirectory = Directory,
            Name = script,
            // null removes an inherited value, so a token in your shell can't leak into a "no token" check.
            EnvironmentVariables = new Dictionary<string, string?>
            {
                ["WEATHER_TOKEN"] = token,
                ["PYTHONDONTWRITEBYTECODE"] = "1",
            },
            StandardErrorLines = _ => { },
            ShutdownTimeout = TimeSpan.FromSeconds(2),
        }), trace);

    private static string FindPeers()
    {
        for (var dir = new DirectoryInfo(AppContext.BaseDirectory); dir is not null; dir = dir.Parent)
        {
            var candidate = Path.Combine(dir.FullName, "python");
            if (File.Exists(Path.Combine(candidate, "legacy_peer.py")))
            {
                return candidate;
            }
        }

        throw new DirectoryNotFoundException("Can't find ../python/legacy_peer.py. Run this project from solution/csharp.");
    }
}

/// <summary>Runs <c>http_peer.py</c>, reads the URL it prints, and stops it on dispose.</summary>
public sealed partial class HttpPeer : IAsyncDisposable
{
    private readonly Process _process;

    private HttpPeer(Process process, Uri url)
    {
        _process = process;
        Url = url;
    }

    public Uri Url { get; }

    public static async Task<HttpPeer> StartAsync(int discoverStatus)
    {
        var start = new ProcessStartInfo(Peers.Python)
        {
            ArgumentList = { Path.Combine(Peers.Directory, "http_peer.py"), "--discover-status", discoverStatus.ToString() },
            WorkingDirectory = Peers.Directory,
            RedirectStandardInput = true,
            RedirectStandardOutput = true,
            RedirectStandardError = true,
            UseShellExecute = false,
        };
        // The peer prints its URL with a plain print(), so turn off Python's output buffering.
        start.Environment["PYTHONUNBUFFERED"] = "1";
        start.Environment["PYTHONDONTWRITEBYTECODE"] = "1";

        var process = Process.Start(start) ?? throw new InvalidOperationException("Couldn't start http_peer.py");
        process.ErrorDataReceived += (_, _) => { };
        process.BeginErrorReadLine();
        try
        {
            using var timeout = new CancellationTokenSource(TimeSpan.FromSeconds(10));
            var line = await process.StandardOutput.ReadLineAsync(timeout.Token) ?? "";
            var match = ServingLine().Match(line);
            if (!match.Success)
            {
                throw new InvalidOperationException($"http_peer.py printed '{line}' instead of its URL");
            }

            return new HttpPeer(process, new Uri(match.Groups[1].Value));
        }
        catch
        {
            process.Kill(entireProcessTree: true);
            process.Dispose();
            throw;
        }
    }

    public async ValueTask DisposeAsync()
    {
        if (!_process.HasExited)
        {
            _process.Kill(entireProcessTree: true);
        }

        using var timeout = new CancellationTokenSource(TimeSpan.FromSeconds(5));
        await _process.WaitForExitAsync(timeout.Token);
        _process.Dispose();
    }

    [GeneratedRegex(@"Serving (http://\S+)")]
    private static partial Regex ServingLine();
}
