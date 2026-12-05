using System.Diagnostics;
using System.Text.Json;
using System.Text.Json.Nodes;
using ModelContextProtocol;
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;
using static MigrationLab.LabPolicy;

namespace MigrationLab;

/// <summary>
/// Seven checks that drive the frozen Python peers with the C# SDK and prove, from the
/// recorded wire, which protocol revision ran. Exits with 1 if any check fails.
/// </summary>
public static class SelfTest
{
    private static readonly TimeSpan Silent = TimeSpan.FromSeconds(0.5);
    private static readonly TimeSpan DeadPeerBound = TimeSpan.FromSeconds(6);
    private static readonly Dictionary<string, object?> Seattle = new() { ["city"] = "Seattle" };
    private static readonly List<(string Name, Trace Trace)> Captured = [];

    public static async Task<int> RunAsync(string? traceDir = null)
    {
        Console.WriteLine($"Peers: {Peers.Directory} (Python: {Peers.Python})");
        var clock = Stopwatch.StartNew();
        var failures = new List<string>();

        await Check("1 modern peer, no initialize", failures, ModernPeerAsync);
        await Check("2 old peer falls back", failures, OldPeerFallsBackAsync);
        await Check("3 pinned client refuses downgrade", failures, PinnedRefusesDowngradeAsync);
        await Check("4 silent and dead peers are bounded", failures, SilentAndDeadPeersAsync);
        await Check("5 auth never selects an era", failures, AuthNeverSelectsAnEraAsync);
        await Check("6 unsupported is not failed", failures, UnsupportedIsNotFailedAsync);
        await Check("7 output schema negative case", failures, BadOutputAsync);

        if (traceDir is not null)
        {
            Directory.CreateDirectory(traceDir);
            foreach (var (name, trace) in Captured)
            {
                trace.WriteJsonLines(Path.Combine(traceDir, $"{name}.jsonl"));
            }

            Console.WriteLine($"Wrote {Captured.Count} traces to {Path.GetFullPath(traceDir)}");
        }

        if (failures.Count > 0)
        {
            Console.WriteLine($"FAIL Migration lab self-test: {string.Join(", ", failures)}");
            return 1;
        }

        Console.WriteLine(
            $"PASS Migration lab self-test: 7 checks in {clock.Elapsed.TotalSeconds:0.0}s, protocol {Modern}, ModelContextProtocol 2.4.1.");
        return 0;
    }

    // The default client probes server/discover first and never sends initialize to a modern peer.
    private static async Task<string> ModernPeerAsync()
    {
        using var cts = Deadline();
        var trace = NewTrace("1-modern-peer");
        await using (var client = await McpClient.CreateAsync(
            Peers.Stdio("auth_error_peer.py", null, trace, Peers.Token), Options(), cancellationToken: cts.Token))
        {
            Expect(client.NegotiatedProtocolVersion == Modern, $"negotiated {client.NegotiatedProtocolVersion}");
            Expect(client.ServerInfo?.Name == "guarded-weather", $"server info {client.ServerInfo?.Name}");

            var outcome = await TryToolAsync(client, "get_forecast", Seattle, cts.Token);
            Expect(outcome.Status == "ok", $"get_forecast: {outcome.Status} {outcome.Detail}");
            Expect(outcome.Structured?.GetProperty("temperature_c").GetDouble() == 21.5, "unexpected forecast");
        }

        Expect(trace.Summary() == "server/discover, tools/list, tools/call", $"sent {trace.Summary()}");
        var unstamped = trace.Records.Where(r => r.IsRequest && StampedVersion(r) != Modern).Select(r => r.Method).ToList();
        Expect(unstamped.Count == 0, $"requests without _meta {Modern}: {string.Join(", ", unstamped)}");

        var proof = RequireModern(trace);
        return $"{proof.Era} {proof.Version}; sent {trace.Summary()}; structuredContent matches outputSchema";
    }

    // A 2025-11-25 peer that rejects server/discover gets the initialize handshake instead.
    private static async Task<string> OldPeerFallsBackAsync()
    {
        var results = new List<string>();
        foreach (var (flavor, code) in new[] { ("method-not-found", -32601), ("invalid-params", -32602), ("implementation-defined", -32000) })
        {
            using var cts = Deadline();
            var trace = NewTrace($"2-fallback-{flavor}");
            await using (var client = await McpClient.CreateAsync(
                Peers.Stdio("legacy_peer.py", ["--discover-error", flavor], trace), Options(), cancellationToken: cts.Token))
            {
                Expect(client.NegotiatedProtocolVersion == Legacy, $"{flavor}: negotiated {client.NegotiatedProtocolVersion}");
                var outcome = await TryToolAsync(client, "get_forecast", Seattle, cts.Token);
                Expect(outcome.Status == "ok", $"{flavor}: get_forecast {outcome.Status} {outcome.Detail}");
            }

            Expect(trace.ErrorCodeFor("server/discover") == code, $"{flavor}: discover error {trace.ErrorCodeFor("server/discover")}");
            Expect(trace.SentMethods().Take(3).SequenceEqual(["server/discover", "initialize", "notifications/initialized"]),
                $"{flavor}: sent {trace.Summary()}");
            var proof = ProveRevision(trace);
            Expect(proof is { Era: "legacy", Version: Legacy }, $"{flavor}: proof {proof}");
            ExpectThrows<SilentDowngradeException>(() => RequireModern(trace), $"{flavor}: the trace guard missed the downgrade");
            results.Add($"{flavor} ({code})");
        }

        // An empty discover result isn't an error reply, so the SDK doesn't treat it as an old peer.
        using (var cts = Deadline())
        {
            var trace = NewTrace("2-empty-result");
            var error = await ExpectThrowsAsync<JsonException>(() => McpClient.CreateAsync(
                Peers.Stdio("legacy_peer.py", ["--discover-error", "empty-result"], trace), Options(), cancellationToken: cts.Token));
            Expect(trace.ReplyTo("server/discover")?["result"] is JsonObject { Count: 0 }, "empty-result: the peer didn't answer {}");
            Expect(!trace.SentMethods().Contains("initialize"), $"empty-result: sent {trace.Summary()}");
            results.Add($"empty-result fails loudly ({error.GetType().Name}, no initialize)");
        }

        return $"{string.Join(", ", results.Take(3))} -> {Legacy}, call works, trace guard flags it; {results[3]}";
    }

    // ProtocolVersion = "2026-07-28" forbids the fallback: no initialize goes out.
    private static async Task<string> PinnedRefusesDowngradeAsync()
    {
        using var cts = Deadline();
        var trace = NewTrace("3-pinned-old-peer");
        var error = await ExpectThrowsAsync<McpException>(() => McpClient.CreateAsync(
            Peers.Stdio("legacy_peer.py", ["--discover-error", "method-not-found"], trace),
            Options(pinned: true), cancellationToken: cts.Token));

        Expect(error.Message.Contains($"does not support the requested protocol version '{Modern}'"), error.Message);
        Expect(trace.Summary() == "server/discover", $"sent {trace.Summary()}");
        var proof = ProveRevision(trace);
        Expect(proof.Era == "unproven", $"proof {proof}");
        return $"{error.GetType().Name} before initialize; sent {trace.Summary()}; proof {proof.Era}";
    }

    // A probe timeout is a fallback signal; a dead peer still fails inside a bound.
    private static async Task<string> SilentAndDeadPeersAsync()
    {
        var results = new List<string>();

        using (var cts = Deadline())
        {
            var trace = NewTrace("4-silent-discover");
            var clock = Stopwatch.StartNew();
            await using (var client = await McpClient.CreateAsync(
                Peers.Stdio("legacy_peer.py", ["--discover-error", "silent"], trace),
                Options(probe: Silent, initialization: TimeSpan.FromSeconds(5)), cancellationToken: cts.Token))
            {
                Expect(client.NegotiatedProtocolVersion == Legacy, $"silent: negotiated {client.NegotiatedProtocolVersion}");
            }

            var sent = trace.SentMethods();
            Expect(sent.SequenceEqual(["server/discover", "notifications/cancelled", "initialize", "notifications/initialized"]),
                $"silent: sent {trace.Summary()}");
            Expect(clock.Elapsed < DeadPeerBound, $"silent: took {clock.Elapsed}");
            results.Add($"silent discover -> cancelled, {Legacy} in {clock.Elapsed.TotalSeconds:0.0}s");
        }

        using (var cts = Deadline())
        {
            var trace = NewTrace("4-pinned-silent-discover");
            var clock = Stopwatch.StartNew();
            var error = await ExpectThrowsAsync<McpException>(() => McpClient.CreateAsync(
                Peers.Stdio("legacy_peer.py", ["--discover-error", "silent"], trace),
                Options(pinned: true, probe: Silent, initialization: TimeSpan.FromSeconds(5)), cancellationToken: cts.Token));
            Expect(clock.Elapsed < DeadPeerBound, $"pinned silent: took {clock.Elapsed}");
            Expect(error.Message.Contains($"does not support the requested protocol version '{Modern}'"), error.Message);
            Expect(!trace.SentMethods().Contains("initialize"), $"pinned silent: sent {trace.Summary()}");
            results.Add($"pinned refuses in {clock.Elapsed.TotalSeconds:0.0}s ({error.GetType().Name})");
        }

        foreach (var mode in new[] { "silent", "garbage" })
        {
            using var cts = Deadline();
            var trace = NewTrace($"4-dead-peer-{mode}");
            var clock = Stopwatch.StartNew();
            var error = await ExpectThrowsAsync<TimeoutException>(() => McpClient.CreateAsync(
                Peers.Stdio("broken_peer.py", ["--mode", mode], trace),
                Options(probe: Silent, initialization: TimeSpan.FromSeconds(1.5)), cancellationToken: cts.Token));
            Expect(clock.Elapsed < DeadPeerBound, $"dead {mode}: took {clock.Elapsed}");
            var proof = ProveRevision(trace);
            Expect(proof.Era == "unproven", $"dead {mode}: proof {proof}");
            // The SDK's stdio reader drops lines that aren't JSON, so garbage looks like silence.
            Expect(trace.Records.All(r => r.Direction == WireRecord.ToServer), $"dead {mode}: the client saw a reply");
            results.Add($"dead {mode} fails in {clock.Elapsed.TotalSeconds:0.0}s ({error.GetType().Name}, {proof.Era})");
        }

        return string.Join("; ", results);
    }

    // 401/403 on server/discover means "you aren't allowed", not "I'm an old peer".
    private static async Task<string> AuthNeverSelectsAnEraAsync()
    {
        var results = new List<string>();

        foreach (var status in new[] { 401, 403 })
        {
            await using var peer = await HttpPeer.StartAsync(status);
            using var cts = Deadline();
            var trace = NewTrace($"5-http-{status}");
            var error = await ExpectThrowsAsync<HttpRequestException>(() => ConnectHttpAsync(peer, trace, pinned: false, cts.Token));
            Expect(IsPermissionStatus(error) && (int?)error.StatusCode == status, $"{status}: {error.StatusCode} {error.Message}");
            Expect(trace.Summary() == "server/discover", $"{status}: sent {trace.Summary()}");
            ExpectThrows<PermissionDeniedException>(() => RefusePermissionDowngrade(trace), $"{status}: not classified as permission");
            results.Add($"HTTP {status} -> {error.GetType().Name}, no initialize");
        }

        await using (var peer = await HttpPeer.StartAsync(400))
        {
            using var cts = Deadline();
            var trace = NewTrace("5-http-400");
            await using (var client = await ConnectHttpAsync(peer, trace, pinned: false, cts.Token))
            {
                Expect(client.NegotiatedProtocolVersion == Legacy, $"400: negotiated {client.NegotiatedProtocolVersion}");
                var outcome = await TryToolAsync(client, "get_forecast", Seattle, cts.Token);
                Expect(outcome.Status == "ok", $"400: get_forecast {outcome.Status} {outcome.Detail}");
            }

            Expect(trace.HttpStatusFor("server/discover") == 400, $"400: discover status {trace.HttpStatusFor("server/discover")}");
            Expect(ProveRevision(trace) is { Era: "legacy", Version: Legacy }, $"400: proof {ProveRevision(trace)}");

            var pinnedTrace = NewTrace("5-http-400-pinned");
            await ExpectThrowsAsync<McpException>(() => ConnectHttpAsync(peer, pinnedTrace, pinned: true, cts.Token));
            Expect(pinnedTrace.Summary() == "server/discover", $"400 pinned: sent {pinnedTrace.Summary()}");
            results.Add($"HTTP 400 -> {Legacy} (pinned refuses)");
        }

        // Over stdio, SDK 2.4.1 treats a JSON-RPC -32010 on discover like any other error and falls back.
        using (var cts = Deadline())
        {
            var trace = NewTrace("5-stdio-guarded-discover-sdk");
            var error = await ExpectThrowsAsync<UnsupportedProtocolVersionException>(() => McpClient.CreateAsync(
                Peers.Stdio("auth_error_peer.py", ["--guard-discover"], trace), Options(), cancellationToken: cts.Token));
            Expect(trace.ErrorCodeFor("server/discover") == PermissionDenied, $"sdk: discover {trace.ErrorCodeFor("server/discover")}");
            Expect(trace.Summary() == "server/discover, initialize", $"sdk: sent {trace.Summary()}");
            results.Add($"stdio -32010 -> SDK sends initialize, peer answers -32022 ({error.GetType().Name})");
        }

        using (var cts = Deadline())
        {
            var trace = NewTrace("5-stdio-guarded-discover-lab");
            var refused = await ExpectThrowsAsync<PermissionDeniedException>(() => LabPolicy.ConnectAsync(
                Peers.Stdio("auth_error_peer.py", ["--guard-discover"], trace), trace, allowLegacy: true, Options(), cts.Token));
            Expect(trace.Summary() == "server/discover", $"lab: sent {trace.Summary()}");

            // The same wrapper still lets a real old peer fall back.
            var oldTrace = NewTrace("5-lab-wrapper-old-peer");
            await using (var client = await LabPolicy.ConnectAsync(
                Peers.Stdio("legacy_peer.py", null, oldTrace), oldTrace, allowLegacy: true, Options(), cts.Token))
            {
                Expect(client.NegotiatedProtocolVersion == Legacy, $"lab old peer: negotiated {client.NegotiatedProtocolVersion}");
            }

            results.Add($"lab wrapper stops it before initialize ({refused.GetType().Name}) but lets -32601 fall back");
        }

        using (var cts = Deadline())
        {
            var trace = NewTrace("5-stdio-guarded-discover-pinned");
            var error = await ExpectThrowsAsync<McpException>(() => McpClient.CreateAsync(
                Peers.Stdio("auth_error_peer.py", ["--guard-discover"], trace), Options(pinned: true), cancellationToken: cts.Token));
            // The SDK reports a version mismatch here; only the trace shows it was really -32010.
            Expect(error.Message.Contains($"does not support the requested protocol version '{Modern}'"), error.Message);
            Expect(trace.Summary() == "server/discover", $"guarded pinned: sent {trace.Summary()}");
            ExpectThrows<PermissionDeniedException>(() => RefusePermissionDowngrade(trace), "guarded pinned: not classified");
            results.Add("pinned SDK sends no initialize but reports a version mismatch, so the trace classifies -32010");
        }

        return string.Join("; ", results);
    }

    // Missing capability or tool is "unsupported" and sends nothing; a -32010 call is "failed".
    private static async Task<string> UnsupportedIsNotFailedAsync()
    {
        using var cts = Deadline();
        var legacyTrace = NewTrace("6-unsupported-on-old-peer");
        Outcome resources, alerts;
        await using (var client = await McpClient.CreateAsync(
            Peers.Stdio("legacy_peer.py", null, legacyTrace), Options(), cancellationToken: cts.Token))
        {
            resources = await TryResourcesAsync(client, cts.Token);
            alerts = await TryToolAsync(client, "get_alerts", Seattle, cts.Token);
        }

        var legacySent = legacyTrace.SentMethods();
        Expect(resources.Status == "unsupported" && !legacySent.Contains("resources/list"), $"resources: {resources} sent {legacyTrace.Summary()}");
        Expect(alerts.Status == "unsupported" && legacySent.Contains("tools/list") && !legacySent.Contains("tools/call"),
            $"get_alerts: {alerts} sent {legacyTrace.Summary()}");

        var modernTrace = NewTrace("6-permission-denied-call");
        Outcome denied;
        string? version;
        await using (var client = await McpClient.CreateAsync(
            Peers.Stdio("auth_error_peer.py", null, modernTrace), Options(), cancellationToken: cts.Token))
        {
            denied = await TryToolAsync(client, "get_forecast", Seattle, cts.Token);
            version = client.NegotiatedProtocolVersion;
        }

        Expect(denied.Status == "failed" && denied.Detail.StartsWith($"{PermissionDenied} "), $"denied call: {denied}");
        Expect(version == Modern && !modernTrace.SentMethods().Contains("initialize"), $"denied call: {version}, sent {modernTrace.Summary()}");
        RequireModern(modernTrace);

        return $"resources {resources.Status}, get_alerts {alerts.Status} (no request sent); " +
            $"get_forecast without token {denied.Status} ({PermissionDenied}), still {version}";
    }

    // The SDK hands back structuredContent without checking outputSchema, so the helper must.
    private static async Task<string> BadOutputAsync()
    {
        var results = new List<string>();
        foreach (var (script, token) in new[] { ("legacy_peer.py", (string?)null), ("auth_error_peer.py", Peers.Token) })
        {
            using var cts = Deadline();
            var trace = NewTrace($"7-bad-output-{script[..^3]}");
            await using var client = await McpClient.CreateAsync(
                Peers.Stdio(script, ["--bad-output"], trace, token), Options(), cancellationToken: cts.Token);

            var raw = await client.CallToolAsync("get_forecast", Seattle, cancellationToken: cts.Token);
            Expect(raw.IsError is not true && raw.StructuredContent?.GetProperty("temperature_c").ValueKind == JsonValueKind.String,
                $"{script}: the SDK result changed: {raw.StructuredContent}");

            var outcome = await TryToolAsync(client, "get_forecast", Seattle, cts.Token);
            Expect(outcome.Status == "failed" && outcome.Detail.Contains("$.temperature_c: expected number")
                && outcome.Detail.Contains("'conditions' is missing"), $"{script}: {outcome}");
            results.Add($"{script} ({client.NegotiatedProtocolVersion}): SDK accepted it, helper failed it");
        }

        return string.Join("; ", results) + " -> $.temperature_c: expected number; 'conditions' is missing";
    }

    private static async Task<McpClient> ConnectHttpAsync(HttpPeer peer, Trace trace, bool pinned, CancellationToken cancellationToken)
    {
        var http = new HttpClient(new RecordingHandler(trace));
        var transport = new HttpClientTransport(new HttpClientTransportOptions
        {
            Endpoint = peer.Url,
            TransportMode = HttpTransportMode.StreamableHttp,
            Name = "http_peer.py",
            EnableStandaloneGetStream = false,
            ConnectionTimeout = TimeSpan.FromSeconds(10),
        }, http, ownsHttpClient: true);
        return await McpClient.CreateAsync(transport, Options(pinned), cancellationToken: cancellationToken);
    }

    private static McpClientOptions Options(bool pinned = false, TimeSpan? probe = null, TimeSpan? initialization = null) => new()
    {
        ClientInfo = new Implementation { Name = "migration-lab", Version = "1.0.0" },
        // null lets the SDK fall back to initialize; "2026-07-28" forbids that.
        ProtocolVersion = pinned ? Modern : null,
        DiscoverProbeTimeout = probe ?? TimeSpan.FromSeconds(10),
        InitializationTimeout = initialization ?? TimeSpan.FromSeconds(20),
    };

    private static CancellationTokenSource Deadline() => new(TimeSpan.FromSeconds(30));

    private static Trace NewTrace(string name)
    {
        var trace = new Trace();
        Captured.Add((name, trace));
        return trace;
    }

    private static void Expect(bool condition, string message)
    {
        if (!condition)
        {
            throw new InvalidOperationException(message);
        }
    }

    private static T ExpectThrows<T>(Action action, string message) where T : Exception
    {
        try
        {
            action();
        }
        catch (T error)
        {
            return error;
        }

        throw new InvalidOperationException(message);
    }

    private static async Task<T> ExpectThrowsAsync<T>(Func<Task> action) where T : Exception
    {
        try
        {
            await action();
        }
        catch (T error)
        {
            return error;
        }

        throw new InvalidOperationException($"expected {typeof(T).Name}, but the call succeeded");
    }

    private static async Task<T> ExpectThrowsAsync<T>(Func<Task<McpClient>> connect) where T : Exception =>
        await ExpectThrowsAsync<T>(async () =>
        {
            var client = await connect();
            await client.DisposeAsync();
        });

    private static async Task Check(string name, List<string> failures, Func<Task<string>> check)
    {
        try
        {
            Console.WriteLine($"PASS {name}: {await check()}");
        }
        catch (Exception error)
        {
            failures.Add(name);
            Console.WriteLine($"FAIL {name}: {error.GetType().Name}: {error.Message}");
        }
    }
}
