using System.IO.Pipelines;
using System.Text;
using System.Text.Json;
using System.Text.Json.Nodes;
using ModelContextProtocol;
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;
using ModelContextProtocol.Server;

// In-process contract checks for SDK behavior the samples rely on. Each check
// inspects the raw JSON-RPC lines and has a negative case that must fail.
public static class SdkContractSmoke
{
    private const string Version = "2026-07-28";
    private const string VersionKey = "io.modelcontextprotocol/protocolVersion";

    public sealed record Lookup(string Id, string? Note);
    public sealed record StrictLookup(string Id, string Note);

    public static int? MaybeCount() => null;

    private static McpServerOptions WithTool(McpServerOptions options)
    {
        options.ToolCollection = [];
        options.ToolCollection.Add(McpServerTool.Create(() => "pong", new() { Name = "ping" }));
        return options;
    }

    public static async Task RunAsync()
    {
        var failures = new List<string>();
        foreach (var (name, check) in new (string, Func<Task>)[]
        {
            ("protocol version pin", ProtocolVersionPinAsync),
            ("nullable structured output", NullableStructuredOutputAsync),
            ("annotated content", AnnotatedContentAsync)
        })
        {
            try
            {
                await check();
            }
            catch (Exception ex)
            {
                Console.WriteLine($"FAIL contract {name}: {ex.GetType().Name}: {ex.Message}");
                failures.Add(name);
            }
        }
        ProtocolSmoke.Require(failures.Count == 0, $"SDK contract checks failed: {string.Join(", ", failures)}");
    }

    private static async Task ProtocolVersionPinAsync()
    {
        await WithServerAsync(WithTool(new McpServerOptions()), Version, async (client, wire) =>
        {
            await client.ListToolsAsync();
            var requests = wire.Requests();
            ProtocolSmoke.Require(requests[0]["method"]!.GetValue<string>() == "server/discover",
                "Pinned client must open with server/discover");
            ProtocolSmoke.Require(requests.All(r => r["params"]?["_meta"]?[VersionKey]?.GetValue<string>() == Version),
                "Every request must carry _meta protocolVersion 2026-07-28 on the wire");
            ProtocolSmoke.Require(!wire.Methods().Contains("initialize"), "Pinned client must not send initialize");
        });

        // Negative: a server that only speaks 2025-11-25 rejects the pinned
        // request, and the pin must refuse the initialize fallback.
        var legacy = WithTool(new McpServerOptions { ProtocolVersion = "2025-11-25" });
        Exception? refused = null;
        Wire? refusedWire = null;
        try
        {
            await WithServerAsync(legacy, Version, (_, wire) =>
            {
                refusedWire = wire;
                return Task.CompletedTask;
            }, wire => refusedWire = wire);
        }
        catch (Exception ex) when (ex is not TimeoutException and not OperationCanceledException)
        {
            refused = ex;
        }
        ProtocolSmoke.Require(refused is not null, "Pinned client accepted a server without 2026-07-28");
        ProtocolSmoke.Require(refusedWire!.Methods().SequenceEqual(["server/discover"]),
            $"Pinned client must stop after discovery, sent: {string.Join(", ", refusedWire.Methods())}");
        ProtocolSmoke.Require(refusedWire.ErrorCodes().Contains(-32022),
            "Server must answer the pinned request with -32022");

        // Control: without the pin, the same server is reached through initialize.
        await WithServerAsync(legacy, null, (_, wire) =>
        {
            ProtocolSmoke.Require(wire.Methods().Contains("initialize"), "Unpinned client should fall back to initialize");
            return Task.CompletedTask;
        });
        Console.WriteLine($"PASS contract protocol pin: _meta {VersionKey}={Version}; pinned client refused " +
            $"2025-11-25-only server ({refused!.GetType().Name}) without initialize.");
    }

    private static async Task NullableStructuredOutputAsync()
    {
        var options = new McpServerOptions { ToolCollection = [] };
        options.ToolCollection.Add(McpServerTool.Create((string id) => new Lookup(id, null),
            new() { Name = "lookup", UseStructuredContent = true }));
        options.ToolCollection.Add(McpServerTool.Create((Func<int?>)MaybeCount,
            new() { Name = "maybe_count", UseStructuredContent = true }));
        options.ToolCollection.Add(McpServerTool.Create((string id) => new StrictLookup(id, null!),
            new() { Name = "strict_lookup", UseStructuredContent = true }));

        await WithServerAsync(options, Version, async (client, wire) =>
        {
            var schemas = (await client.ListToolsAsync()).ToDictionary(t => t.Name, t => t.ProtocolTool.OutputSchema);

            var lookup = await client.CallToolAsync("lookup", new Dictionary<string, object?> { ["id"] = "a1" });
            ProtocolSmoke.Require(lookup.IsError != true, "lookup returned a tool error");
            var lookupWire = wire.LastResult()["structuredContent"];
            ProtocolSmoke.Require(lookupWire is JsonObject, "lookup must return structuredContent");
            var lookupSchema = schemas["lookup"]!.Value;
            ProtocolSmoke.Require(lookupSchema.GetProperty("required").EnumerateArray().Any(r => r.GetString() == "note"),
                "lookup schema must require the positional record property note");
            ProtocolSmoke.Require(AllowsNull(lookupSchema.GetProperty("properties").GetProperty("note")),
                "lookup schema must allow null for note");
            ProtocolSmoke.Require(Violation(lookupSchema, lookupWire, "$") is null,
                $"lookup structuredContent must match its schema: {Violation(lookupSchema, lookupWire, "$")} in {lookupWire!.ToJsonString()}");

            var maybe = await client.CallToolAsync("maybe_count");
            ProtocolSmoke.Require(maybe.IsError != true, "maybe_count returned a tool error");
            var maybeSchema = schemas["maybe_count"]!.Value;
            ProtocolSmoke.Require(AllowsNull(maybeSchema), $"maybe_count schema must allow null: {maybeSchema}");
            var maybeResult = wire.LastResult();
            var maybeWire = maybeResult["structuredContent"];
            ProtocolSmoke.Require(maybeWire is null && Violation(maybeSchema, maybeWire, "$") is null,
                $"maybe_count null structuredContent must be accepted: {maybeResult.ToJsonString()}");

            // Negative: the schema says note can't be null, so the null the tool
            // returned must be reported as a schema violation, not ignored.
            var strict = await client.CallToolAsync("strict_lookup", new Dictionary<string, object?> { ["id"] = "a1" });
            ProtocolSmoke.Require(strict.IsError != true, "strict_lookup returned a tool error");
            var strictWire = wire.LastResult()["structuredContent"];
            var strictViolation = Violation(schemas["strict_lookup"]!.Value, strictWire, "$");
            ProtocolSmoke.Require(strictViolation == "$.note: null not allowed by schema type \"string\"",
                $"strict_lookup must fail on its null note, got: {strictViolation ?? "no violation"} in {strictWire?.ToJsonString()}");
            Console.WriteLine($"PASS contract nullable structured output: {lookupWire!.ToJsonString()} matches schema; " +
                $"scalar null accepted; strict schema rejected ({strictViolation}).");
        });
    }

    private static async Task AnnotatedContentAsync()
    {
        var options = new McpServerOptions { ToolCollection = [] };
        options.ToolCollection.Add(McpServerTool.Create(() => new CallToolResult
        {
            Content =
            [
                new TextContentBlock
                {
                    Text = "Read the guide first.",
                    Annotations = new() { Audience = [Role.User], Priority = 0.5f }
                },
                new ResourceLinkBlock
                {
                    Uri = "file:///docs/guide.md",
                    Name = "guide",
                    Icons = [new Icon { Source = "https://example.com/guide.png", MimeType = "image/png" }]
                }
            ]
        }, new() { Name = "annotated" }));

        await WithServerAsync(options, Version, async (client, wire) =>
        {
            var result = await client.CallToolAsync("annotated");
            ProtocolSmoke.Require(result.IsError != true, "annotated returned a tool error");
            var content = wire.LastResult()["content"]!.AsArray();
            ProtocolSmoke.Require(content[0]!["annotations"]!["audience"]!.AsArray().Single()!.GetValue<string>() == "user" &&
                content[0]!["annotations"]!["priority"]!.GetValue<double>() == 0.5,
                $"Annotations missing on the wire: {content[0]!.ToJsonString()}");
            ProtocolSmoke.Require(content[1]!["icons"]![0]!["src"]!.GetValue<string>() == "https://example.com/guide.png",
                $"Resource link icon missing on the wire: {content[1]!.ToJsonString()}");
            ProtocolSmoke.Require(result.Content[0].Annotations?.Audience?.SequenceEqual([Role.User]) == true &&
                result.Content[1] is ResourceLinkBlock { Icons.Count: 1 }, "Typed client result lost annotations or icons");
        });

        // Negative: an audience outside the Role enum must be rejected when read.
        try
        {
            JsonSerializer.Deserialize<ContentBlock>(
                """{"type":"text","text":"x","annotations":{"audience":["robot"]}}""", McpJsonUtilities.DefaultOptions);
            throw new InvalidOperationException("Content with audience \"robot\" was accepted");
        }
        catch (JsonException ex) when (ex.Path?.Contains("audience", StringComparison.Ordinal) == true ||
            ex.Message.Contains("Role", StringComparison.Ordinal))
        {
        }
        Console.WriteLine("PASS contract annotated content: audience/priority and resource-link icons round-trip; " +
            "unknown audience role rejected.");
    }

    private static bool AllowsNull(JsonElement schema) =>
        schema.TryGetProperty("type", out var type) &&
        (type.ValueKind == JsonValueKind.Array
            ? type.EnumerateArray().Any(t => t.GetString() == "null")
            : type.GetString() == "null");

    // Checks only what these contracts need: required keys and null against "type".
    private static string? Violation(JsonElement schema, JsonNode? value, string path)
    {
        if (value is null)
        {
            return !schema.TryGetProperty("type", out var type) || AllowsNull(schema)
                ? null
                : $"{path}: null not allowed by schema type {type.GetRawText()}";
        }
        if (value is not JsonObject obj) return null;
        if (schema.TryGetProperty("required", out var required))
        {
            foreach (var key in required.EnumerateArray().Select(k => k.GetString()!))
            {
                if (!obj.ContainsKey(key)) return $"{path}.{key}: required property missing";
            }
        }
        if (schema.TryGetProperty("properties", out var properties))
        {
            foreach (var (key, child) in obj)
            {
                if (properties.TryGetProperty(key, out var childSchema) &&
                    Violation(childSchema, child, $"{path}.{key}") is { } violation)
                    return violation;
            }
        }
        return null;
    }

    private static async Task WithServerAsync(McpServerOptions serverOptions, string? clientVersion,
        Func<McpClient, Wire, Task> body, Action<Wire>? onWire = null)
    {
        var toServer = new Pipe();
        var toClient = new Pipe();
        var wire = new Wire();
        onWire?.Invoke(wire);
        using var timeout = new CancellationTokenSource(TimeSpan.FromSeconds(30));
        await using var server = McpServer.Create(
            new StreamServerTransport(toServer.Reader.AsStream(), toClient.Writer.AsStream()), serverOptions);
        var run = server.RunAsync(timeout.Token);
        try
        {
            await using var client = await McpClient.CreateAsync(
                new StreamClientTransport(new RecordingStream(toServer.Writer.AsStream(), wire.Sent),
                    new RecordingStream(toClient.Reader.AsStream(), wire.Received)),
                new McpClientOptions { ProtocolVersion = clientVersion }, cancellationToken: timeout.Token);
            await body(client, wire);
        }
        finally
        {
            await toServer.Writer.CompleteAsync();
            await timeout.CancelAsync();
            try { await run; } catch (OperationCanceledException) { }
        }
    }

    private sealed class Wire
    {
        public StringBuilder Sent { get; } = new();
        public StringBuilder Received { get; } = new();

        public List<JsonObject> Requests() => Lines(Sent).Where(m => m["method"] is not null && m["id"] is not null).ToList();
        public List<string> Methods() => Lines(Sent).Where(m => m["method"] is not null)
            .Select(m => m["method"]!.GetValue<string>()).ToList();
        public List<int> ErrorCodes() => Lines(Received).Where(m => m["error"] is not null)
            .Select(m => m["error"]!["code"]!.GetValue<int>()).ToList();
        public JsonObject LastResult() => Lines(Received).Last(m => m["result"] is not null)["result"]!.AsObject();

        private static List<JsonObject> Lines(StringBuilder log)
        {
            string text;
            lock (log) text = log.ToString();
            return text.Split('\n', StringSplitOptions.RemoveEmptyEntries | StringSplitOptions.TrimEntries)
                .Select(line => JsonNode.Parse(line)!.AsObject()).ToList();
        }
    }

    // Copies every byte that crosses the transport into a log.
    private sealed class RecordingStream(Stream inner, StringBuilder log) : Stream
    {
        private readonly Decoder _decoder = Encoding.UTF8.GetDecoder();

        public override bool CanRead => inner.CanRead;
        public override bool CanSeek => false;
        public override bool CanWrite => inner.CanWrite;
        public override long Length => throw new NotSupportedException();
        public override long Position { get => throw new NotSupportedException(); set => throw new NotSupportedException(); }

        public override void Flush() => inner.Flush();
        public override Task FlushAsync(CancellationToken cancellationToken) => inner.FlushAsync(cancellationToken);
        public override long Seek(long offset, SeekOrigin origin) => throw new NotSupportedException();
        public override void SetLength(long value) => throw new NotSupportedException();

        public override int Read(byte[] buffer, int offset, int count)
        {
            var read = inner.Read(buffer, offset, count);
            Record(buffer.AsSpan(offset, read));
            return read;
        }

        public override async ValueTask<int> ReadAsync(Memory<byte> buffer, CancellationToken cancellationToken = default)
        {
            var read = await inner.ReadAsync(buffer, cancellationToken);
            Record(buffer.Span[..read]);
            return read;
        }

        public override Task<int> ReadAsync(byte[] buffer, int offset, int count, CancellationToken cancellationToken) =>
            ReadAsync(buffer.AsMemory(offset, count), cancellationToken).AsTask();

        public override void Write(byte[] buffer, int offset, int count)
        {
            Record(buffer.AsSpan(offset, count));
            inner.Write(buffer, offset, count);
        }

        public override ValueTask WriteAsync(ReadOnlyMemory<byte> buffer, CancellationToken cancellationToken = default)
        {
            Record(buffer.Span);
            return inner.WriteAsync(buffer, cancellationToken);
        }

        public override Task WriteAsync(byte[] buffer, int offset, int count, CancellationToken cancellationToken) =>
            WriteAsync(buffer.AsMemory(offset, count), cancellationToken).AsTask();

        protected override void Dispose(bool disposing)
        {
            if (disposing) inner.Dispose();
            base.Dispose(disposing);
        }

        private void Record(ReadOnlySpan<byte> bytes)
        {
            lock (log)
            {
                var chars = new char[_decoder.GetCharCount(bytes, flush: false)];
                _decoder.GetChars(bytes, chars, flush: false);
                log.Append(chars);
            }
        }
    }
}
