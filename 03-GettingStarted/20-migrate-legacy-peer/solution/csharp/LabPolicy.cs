using System.Net;
using System.Text.Json;
using System.Text.Json.Nodes;
using System.Threading.Channels;
using ModelContextProtocol;
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;

namespace MigrationLab;

/// <summary>What happened when the lab asked for a feature. Unsupported isn't a failure.</summary>
public sealed record Outcome(string Status, string Detail, JsonElement? Structured = null)
{
    public static Outcome Ok(string detail, JsonElement? structured = null) => new("ok", detail, structured);
    public static Outcome Unsupported(string detail) => new("unsupported", detail);
    public static Outcome Failed(string detail) => new("failed", detail);
}

/// <summary>Which revision a trace proves: modern, legacy, unproven, or conflict.</summary>
public sealed record Proof(string Era, string? Version, string Detail);

public class LabPolicyException(string message) : Exception(message);

/// <summary>The trace shows a client that needed 2026-07-28 ended up on something else.</summary>
public sealed class SilentDowngradeException(string message) : LabPolicyException(message);

/// <summary>A permission error (JSON-RPC -32010 or HTTP 401/403). It never selects an era.</summary>
public sealed class PermissionDeniedException(string message) : LabPolicyException(message);

/// <summary>
/// The lab's rules on top of the SDK. These are engineering practice for this lab, not
/// spec requirements: decide the era from the wire, keep permission errors out of
/// negotiation, and report a missing feature as unsupported rather than failed.
/// </summary>
public static class LabPolicy
{
    public const string Modern = "2026-07-28";
    public const string Legacy = "2025-11-25";
    public const string VersionKey = "io.modelcontextprotocol/protocolVersion";
    public const int PermissionDenied = -32010;

    /// <summary>Decides from the recorded wire alone which revision ran.</summary>
    public static Proof ProveRevision(Trace trace)
    {
        var records = trace.Records;
        var requests = records.Where(r => r.IsRequest).ToList();
        JsonObject? Succeeded(WireRecord request) => trace.ReplyTo(request)?["result"] as JsonObject;

        var initialized = requests.Where(r => r.Method == "initialize" && Succeeded(r) is not null).ToList();
        var discovered = requests.Where(r => r.Method == "server/discover" && Succeeded(r)?["supportedVersions"] is not null).ToList();

        if (initialized.Count > 0 && discovered.Count > 0)
        {
            return new("conflict", null, "both initialize and server/discover succeeded");
        }

        if (initialized.Count > 0)
        {
            var version = Succeeded(initialized[^1])!["protocolVersion"]?.GetValue<string>();
            return new("legacy", version, $"initialize negotiated {version}");
        }

        if (discovered.Count > 0)
        {
            var probe = discovered[^1];
            var later = requests.Skip(requests.IndexOf(probe) + 1).Where(r => r.Method != "server/discover").ToList();
            var stamped = later.Select(StampedVersion).Distinct().ToList();
            if (later.Count == 0)
            {
                return new("modern", StampedVersion(probe), "server/discover succeeded; no later requests");
            }

            if (stamped is [{ } version])
            {
                return new("modern", version, $"server/discover succeeded and every later request carried {version}");
            }

            return new("conflict", null, $"later requests carried mixed versions: {string.Join(", ", stamped)}");
        }

        return requests.Any(r => trace.ReplyTo(r) is not null)
            ? new("unproven", null, "requests were answered, but no handshake or discovery succeeded")
            : new("unproven", null, "the peer never answered");
    }

    public static string? StampedVersion(WireRecord request) =>
        request.Message["params"]?["_meta"]?[VersionKey]?.GetValue<string>();

    /// <summary>The trace guard: throws unless the wire proves 2026-07-28 ran.</summary>
    public static Proof RequireModern(Trace trace)
    {
        var proof = ProveRevision(trace);
        if (proof.Era != "modern" || proof.Version != Modern)
        {
            throw new SilentDowngradeException($"needed {Modern}, but the wire proves {proof.Era} ({proof.Detail})");
        }

        return proof;
    }

    /// <summary>
    /// Throws if the peer answered discovery with a permission error. The SDK may fall back
    /// to <c>initialize</c> after a JSON-RPC permission error; the lab refuses to let that pick an era.
    /// </summary>
    public static void RefusePermissionDowngrade(Trace trace)
    {
        var code = trace.ErrorCodeFor("server/discover");
        var status = trace.HttpStatusFor("server/discover");
        if (code == PermissionDenied || status is 401 or 403)
        {
            var reason = code == PermissionDenied ? $"JSON-RPC {code}" : $"HTTP {status}";
            var sentInitialize = trace.SentMethods().Contains("initialize");
            throw new PermissionDeniedException(
                $"server/discover was refused with {reason}; that's a permission error, not an old peer" +
                (sentInitialize ? " (the SDK sent initialize anyway)" : ""));
        }
    }

    /// <summary>Calls a tool only if the peer offers it, and checks the result against its outputSchema.</summary>
    public static async Task<Outcome> TryToolAsync(
        McpClient client, string name, Dictionary<string, object?> arguments, CancellationToken cancellationToken)
    {
        if (client.ServerCapabilities.Tools is null)
        {
            return Outcome.Unsupported("the peer doesn't advertise tools");
        }

        var tools = await client.ListToolsAsync(cancellationToken: cancellationToken);
        var tool = tools.FirstOrDefault(t => t.Name == name);
        if (tool is null)
        {
            return Outcome.Unsupported($"tools/list doesn't include {name}");
        }

        CallToolResult result;
        try
        {
            result = await client.CallToolAsync(name, arguments, cancellationToken: cancellationToken);
        }
        catch (McpProtocolException error)
        {
            return Outcome.Failed($"{(int)error.ErrorCode} {error.Message}");
        }

        if (result.IsError is true)
        {
            return Outcome.Failed("the tool returned isError: true");
        }

        if (tool.ProtocolTool.OutputSchema is { } schema)
        {
            if (result.StructuredContent is not { } structured)
            {
                return Outcome.Failed("the tool declares an outputSchema but returned no structuredContent");
            }

            var problems = SchemaCheck.Validate(schema, structured);
            if (problems.Count > 0)
            {
                return Outcome.Failed($"structuredContent breaks outputSchema: {string.Join("; ", problems)}");
            }

            return Outcome.Ok("structuredContent matches outputSchema", structured);
        }

        return Outcome.Ok("no outputSchema declared", result.StructuredContent);
    }

    /// <summary>Lists resources only if the peer advertises them.</summary>
    public static async Task<Outcome> TryResourcesAsync(McpClient client, CancellationToken cancellationToken)
    {
        if (client.ServerCapabilities.Resources is null)
        {
            return Outcome.Unsupported("the peer doesn't advertise resources");
        }

        try
        {
            var resources = await client.ListResourcesAsync(cancellationToken: cancellationToken);
            return Outcome.Ok($"{resources.Count} resources");
        }
        catch (McpProtocolException error)
        {
            return Outcome.Failed($"{(int)error.ErrorCode} {error.Message}");
        }
    }

    public static bool IsPermissionStatus(Exception error) =>
        error is HttpRequestException { StatusCode: HttpStatusCode.Unauthorized or HttpStatusCode.Forbidden };

    /// <summary>
    /// The lab's connect wrapper. With <paramref name="allowLegacy"/> it lets the SDK fall back to
    /// <c>initialize</c>, except after a permission error, which it stops before <c>initialize</c>
    /// reaches the wire. Without it, it pins 2026-07-28 so the SDK refuses any fallback.
    /// </summary>
    public static async Task<McpClient> ConnectAsync(
        IClientTransport transport, Trace trace, bool allowLegacy, McpClientOptions options, CancellationToken cancellationToken)
    {
        options.ProtocolVersion = allowLegacy ? null : Modern;
        try
        {
            return await McpClient.CreateAsync(new PermissionGuardTransport(transport, trace), options, cancellationToken: cancellationToken);
        }
        catch (Exception error) when (error is not PermissionDeniedException)
        {
            RefusePermissionDowngrade(trace);
            throw;
        }
    }

    /// <summary>Refuses to send <c>initialize</c> once <c>server/discover</c> got a permission error.</summary>
    private sealed class PermissionGuardTransport(IClientTransport inner, Trace trace) : IClientTransport
    {
        public string Name => inner.Name;

        public async Task<ITransport> ConnectAsync(CancellationToken cancellationToken = default) =>
            new Guarded(await inner.ConnectAsync(cancellationToken), trace);

        private sealed class Guarded(ITransport inner, Trace trace) : ITransport
        {
            public string? SessionId => inner.SessionId;

            public ChannelReader<JsonRpcMessage> MessageReader => inner.MessageReader;

            public Task SendMessageAsync(JsonRpcMessage message, CancellationToken cancellationToken = default)
            {
                if (message is JsonRpcRequest { Method: "initialize" })
                {
                    RefusePermissionDowngrade(trace);
                }

                return inner.SendMessageAsync(message, cancellationToken);
            }

            public ValueTask DisposeAsync() => inner.DisposeAsync();
        }
    }
}

/// <summary>
/// A small JSON Schema checker for this lab: <c>type</c>, <c>properties</c>, <c>required</c>,
/// <c>items</c>, and <c>enum</c>. Use a full JSON Schema 2020-12 validator in production.
/// </summary>
public static class SchemaCheck
{
    public static List<string> Validate(JsonElement schema, JsonElement value)
    {
        var problems = new List<string>();
        Check(schema, value, "$", problems);
        return problems;
    }

    private static void Check(JsonElement schema, JsonElement value, string path, List<string> problems)
    {
        if (schema.ValueKind == JsonValueKind.False)
        {
            problems.Add($"{path}: schema is false");
            return;
        }

        if (schema.ValueKind != JsonValueKind.Object)
        {
            return;
        }

        if (schema.TryGetProperty("type", out var type))
        {
            var allowed = type.ValueKind == JsonValueKind.Array
                ? type.EnumerateArray().Select(t => t.GetString()!).ToList()
                : [type.GetString()!];
            if (!allowed.Any(t => Matches(t, value)))
            {
                problems.Add($"{path}: expected {string.Join(" or ", allowed)}, got {Describe(value)}");
                return;
            }
        }

        if (schema.TryGetProperty("enum", out var choices) &&
            !choices.EnumerateArray().Any(choice => JsonElement.DeepEquals(choice, value)))
        {
            problems.Add($"{path}: {value.GetRawText()} isn't one of {choices.GetRawText()}");
        }

        if (value.ValueKind == JsonValueKind.Object)
        {
            if (schema.TryGetProperty("required", out var required))
            {
                foreach (var name in required.EnumerateArray().Select(n => n.GetString()!))
                {
                    if (!value.TryGetProperty(name, out _))
                    {
                        problems.Add($"{path}: required property '{name}' is missing");
                    }
                }
            }

            if (schema.TryGetProperty("properties", out var properties))
            {
                foreach (var property in properties.EnumerateObject())
                {
                    if (value.TryGetProperty(property.Name, out var child))
                    {
                        Check(property.Value, child, $"{path}.{property.Name}", problems);
                    }
                }
            }
        }

        if (value.ValueKind == JsonValueKind.Array && schema.TryGetProperty("items", out var items))
        {
            var index = 0;
            foreach (var item in value.EnumerateArray())
            {
                Check(items, item, $"{path}[{index++}]", problems);
            }
        }
    }

    private static bool Matches(string type, JsonElement value) => type switch
    {
        "object" => value.ValueKind == JsonValueKind.Object,
        "array" => value.ValueKind == JsonValueKind.Array,
        "string" => value.ValueKind == JsonValueKind.String,
        "number" => value.ValueKind == JsonValueKind.Number,
        "integer" => value.ValueKind == JsonValueKind.Number && value.TryGetInt64(out _),
        "boolean" => value.ValueKind is JsonValueKind.True or JsonValueKind.False,
        "null" => value.ValueKind == JsonValueKind.Null,
        _ => false,
    };

    private static string Describe(JsonElement value) => value.ValueKind switch
    {
        JsonValueKind.String => $"string {value.GetRawText()}",
        JsonValueKind.Number => "number",
        JsonValueKind.True or JsonValueKind.False => "boolean",
        _ => value.ValueKind.ToString().ToLowerInvariant(),
    };
}
