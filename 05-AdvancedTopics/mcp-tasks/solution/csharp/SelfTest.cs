using System.Collections.Concurrent;
using System.IO.Pipelines;
using System.Reflection;
using System.Text;
using System.Text.Json;
using System.Text.Json.Nodes;
using Microsoft.Extensions.DependencyInjection;
using ModelContextProtocol;
using ModelContextProtocol.Client;
using ModelContextProtocol.Extensions.Tasks;
using ModelContextProtocol.Protocol;
using ModelContextProtocol.Server;

namespace TasksReport;

/// <summary>
/// Acceptance checks against the real SDK. Alice and Bob each get their own connection
/// (their own server instance) over one shared task store, like two authenticated callers
/// of one deployment. The last check starts this program as a stdio server.
/// </summary>
public static class SelfTest
{
    private const string Spec = "2026-07-28";
    private const string TasksExtension = "io.modelcontextprotocol/tasks";
    private static readonly TimeSpan Deadline = TimeSpan.FromSeconds(15);

    public static async Task<int> RunAsync()
    {
        var shared = new InMemoryMcpTaskStore { DefaultPollIntervalMs = 100 };
        var owners = new ConcurrentDictionary<string, string>();
        var failures = new List<string>();

        await using var alice = await Connection.OpenAsync("alice", shared, owners);
        await using var bob = await Connection.OpenAsync("bob", shared, owners);
        string? completedId = null;

        await Check("opt-in required", failures, () => OptInRequiredAsync(alice, owners));
        await Check("task handle and polling", failures, async () =>
        {
            (completedId, var summary) = await HandleAndPollAsync(alice, owners);
            return summary;
        });
        await Check("cancel intent", failures, () => CancelAsync(alice, completedId));
        await Check("different caller denied", failures, () => DifferentCallerAsync(alice, bob));
        await Check("stdio server", failures, StdioAsync);

        if (failures.Count > 0)
        {
            Console.WriteLine($"FAIL Tasks self-test: {string.Join(", ", failures)}");
            return 1;
        }

        Console.WriteLine($"PASS Tasks self-test: 5 checks, protocol {Spec}, ModelContextProtocol.Extensions.Tasks 2.4.1.");
        return 0;
    }

    private static async Task<string> OptInRequiredAsync(Connection alice, ConcurrentDictionary<string, string> owners)
    {
        Require(alice.Client.ServerCapabilities.Extensions?.ContainsKey(TasksExtension) is true,
            "server did not advertise the Tasks extension");

        var tasksBefore = owners.Count;
        var plain = await alice.Client.CallToolAsync("generate_report",
            new Dictionary<string, object?> { ["topic"] = "plain", ["workMs"] = 200 });

        Require(!alice.Wire.LastRequest("tools/call").ToJsonString().Contains(TasksExtension),
            "the plain request declared the Tasks extension");
        Require(plain.ResultType == "complete", $"plain call returned resultType '{plain.ResultType}'");
        Require(Text(plain) == "Report on plain: 3 findings, 0 blockers.", "plain call did not return the report inline");
        Require(owners.Count == tasksBefore, "a task was stored for a request that did not opt in");
        return "server advertises the extension, but a request without it gets resultType 'complete' inline and no task";
    }

    private static async Task<(string, string)> HandleAndPollAsync(Connection alice, ConcurrentDictionary<string, string> owners)
    {
        var created = await alice.Client.CallToolAsTaskAsync(Report("quarterly", 600));
        Require(alice.Wire.LastRequest("tools/call").ToJsonString().Contains(TasksExtension),
            "the opted-in request did not declare the Tasks extension");
        Require(created is { IsTask: true, TaskCreated: not null }, "opted-in call returned an inline result");

        var handle = created.TaskCreated!;
        Require(handle.ResultType == "task" && handle.Status == McpTaskStatus.Working,
            $"handle was resultType '{handle.ResultType}', status {handle.Status}");
        Require(owners.TryGetValue(handle.TaskId, out var owner) && owner == "alice", "task was not bound to its creator");

        var seen = new List<McpTaskStatus>();
        var final = await PollAsync(alice.Client, handle.TaskId, seen);
        Require(seen[0] == McpTaskStatus.Working, "the first tasks/get was already terminal; polling was not exercised");
        Require(final is CompletedTaskResult, $"task ended {final.Status}");

        var result = ((CompletedTaskResult)final).Result;
        var text = result.GetProperty("content")[0].GetProperty("text").GetString();
        Require(text == "Report on quarterly: 3 findings, 0 blockers.", $"completed result was {result}");

        return (handle.TaskId,
            $"resultType 'task' handle {handle.TaskId[..8]}…; tasks/get saw {string.Join(" -> ", seen.Distinct())}; result matches the inline report");
    }

    private static async Task<string> CancelAsync(Connection alice, string? completedId)
    {
        var created = await alice.Client.CallToolAsTaskAsync(Report("cancel-me", 60_000));
        var id = created.TaskCreated!.TaskId;

        await alice.Client.CancelTaskAsync(id); // An acknowledgement of intent, not a final status.
        var final = await PollAsync(alice.Client, id, []);
        Require(final is CancelledTaskResult, $"cancelled task ended {final.Status}");
        await EventuallyAsync(() => alice.Journal.Cancelled.Contains("cancel-me"), "the tool's cancellation token never fired");

        Require(completedId is not null, "no completed task from the previous check");
        await alice.Client.CancelTaskAsync(completedId!);
        var after = await alice.Client.GetTaskAsync(completedId!);
        Require(after is CompletedTaskResult, $"cancelling a completed task changed it to {after.Status}");

        return "tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed";
    }

    private static async Task<string> DifferentCallerAsync(Connection alice, Connection bob)
    {
        var created = await alice.Client.CallToolAsTaskAsync(Report("alice-only", 800));
        var id = created.TaskCreated!.TaskId;

        var missing = await ErrorAsync(() => bob.Client.GetTaskAsync("no-such-task"));
        var foreignGet = await ErrorAsync(() => bob.Client.GetTaskAsync(id));
        var foreignCancel = await ErrorAsync(() => bob.Client.CancelTaskAsync(id));

        foreach (var error in new[] { missing, foreignGet, foreignCancel })
        {
            Require(error.ErrorCode == McpErrorCode.InvalidParams, $"expected -32602, got {(int)error.ErrorCode}: {error.Message}");
        }
        Require(foreignGet.Message == missing.Message.Replace("no-such-task", id),
            $"a foreign task looked different from a missing one: '{foreignGet.Message}' vs '{missing.Message}'");

        var final = await PollAsync(alice.Client, id, []);
        Require(final is CompletedTaskResult, $"Bob's cancel changed Alice's task to {final.Status}");
        Require(!alice.Journal.Cancelled.Contains("alice-only"), "Bob's cancel stopped Alice's work");

        return $"Bob's tasks/get and tasks/cancel got -32602 '{foreignGet.Message}', same as a missing ID; Alice's task still completed";
    }

    private static async Task<string> StdioAsync()
    {
        var self = Environment.ProcessPath!;
        string[] selfArgs = Path.GetFileNameWithoutExtension(self) == "dotnet"
            ? [Assembly.GetExecutingAssembly().Location]
            : [];

        await using var client = await McpClient.CreateAsync(
            new StdioClientTransport(new StdioClientTransportOptions { Command = self, Arguments = selfArgs, Name = "tasks-report" }),
            new McpClientOptions
            {
                ProtocolVersion = Spec,
                // A pinned client never falls back, so give a cold-starting child process time to answer server/discover.
                DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
            });

        var created = await client.CallToolAsTaskAsync(Report("stdio", 300));
        Require(created.IsTask, "stdio server returned an inline result to an opted-in call");
        var final = await PollAsync(client, created.TaskCreated!.TaskId, []);
        Require(final is CompletedTaskResult, $"stdio task ended {final.Status}");

        var missing = await ErrorAsync(() => client.GetTaskAsync("no-such-task"));
        Require(missing.ErrorCode == McpErrorCode.InvalidParams, $"unknown task gave {(int)missing.ErrorCode}");
        return "a separate server process created, polled and completed a task; an unknown ID gave -32602";
    }

    private static async Task<GetTaskResult> PollAsync(McpClient client, string taskId, List<McpTaskStatus> seen)
    {
        using var timeout = new CancellationTokenSource(Deadline);
        while (true)
        {
            var state = await client.GetTaskAsync(taskId, timeout.Token);
            seen.Add(state.Status);
            if (state.Status is McpTaskStatus.Completed or McpTaskStatus.Failed or McpTaskStatus.Cancelled)
            {
                return state;
            }
            await Task.Delay(TimeSpan.FromMilliseconds(state.PollIntervalMs ?? 100), timeout.Token);
        }
    }

    private static async Task EventuallyAsync(Func<bool> condition, string message)
    {
        var until = DateTime.UtcNow + Deadline;
        while (!condition())
        {
            Require(DateTime.UtcNow < until, message);
            await Task.Delay(50);
        }
    }

    private static async Task<McpProtocolException> ErrorAsync<T>(Func<ValueTask<T>> call)
    {
        try
        {
            await call();
        }
        catch (McpProtocolException error)
        {
            return error;
        }
        throw new InvalidOperationException("the request succeeded but should have been denied");
    }

    private static CallToolRequestParams Report(string topic, int workMs) => new()
    {
        Name = "generate_report",
        Arguments = new Dictionary<string, JsonElement>
        {
            ["topic"] = JsonSerializer.SerializeToElement(topic),
            ["workMs"] = JsonSerializer.SerializeToElement(workMs),
        },
    };

    private static string? Text(CallToolResult result) => result.Content.OfType<TextContentBlock>().SingleOrDefault()?.Text;

    private static void Require(bool condition, string message)
    {
        if (!condition)
        {
            throw new InvalidOperationException(message);
        }
    }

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

    private sealed class Connection : IAsyncDisposable
    {
        private readonly Pipe _toServer = new();
        private readonly Pipe _toClient = new();
        private readonly CancellationTokenSource _stop = new();
        private ServiceProvider? _provider;
        private Task? _run;

        public McpClient Client { get; private set; } = null!;
        public WorkJournal Journal { get; } = new();
        public Wire Wire { get; } = new();

        public static async Task<Connection> OpenAsync(
            string caller, IMcpTaskStore shared, ConcurrentDictionary<string, string> owners)
        {
            var connection = new Connection();
            var services = new ServiceCollection();
            services.AddReportServer(ReportServer.CreateStore(owners, caller, shared), connection.Journal)
                .WithStreamServerTransport(connection._toServer.Reader.AsStream(), connection._toClient.Writer.AsStream());

            connection._provider = services.BuildServiceProvider();
            connection._run = connection._provider.GetRequiredService<McpServer>().RunAsync(connection._stop.Token);
            connection.Client = await McpClient.CreateAsync(
                new StreamClientTransport(new RecordingStream(connection._toServer.Writer.AsStream(), connection.Wire.Sent),
                    connection._toClient.Reader.AsStream()),
                new McpClientOptions { ProtocolVersion = Spec });
            return connection;
        }

        public async ValueTask DisposeAsync()
        {
            await Client.DisposeAsync();
            await _toServer.Writer.CompleteAsync();
            await _stop.CancelAsync();
            try { await _run!; } catch (OperationCanceledException) { }
            await _provider!.DisposeAsync();
            _stop.Dispose();
        }
    }

    private sealed class Wire
    {
        public StringBuilder Sent { get; } = new();

        public JsonObject LastRequest(string method)
        {
            string text;
            lock (Sent) text = Sent.ToString();
            return text.Split('\n', StringSplitOptions.RemoveEmptyEntries | StringSplitOptions.TrimEntries)
                .Select(line => JsonNode.Parse(line)!.AsObject())
                .Last(message => message["method"]?.GetValue<string>() == method);
        }
    }

    // Copies every byte the client writes into a log, so checks can inspect the real request.
    private sealed class RecordingStream(Stream inner, StringBuilder log) : Stream
    {
        private readonly Decoder _decoder = Encoding.UTF8.GetDecoder();

        public override bool CanRead => false;
        public override bool CanSeek => false;
        public override bool CanWrite => true;
        public override long Length => throw new NotSupportedException();
        public override long Position { get => throw new NotSupportedException(); set => throw new NotSupportedException(); }

        public override void Flush() => inner.Flush();
        public override Task FlushAsync(CancellationToken cancellationToken) => inner.FlushAsync(cancellationToken);
        public override int Read(byte[] buffer, int offset, int count) => throw new NotSupportedException();
        public override long Seek(long offset, SeekOrigin origin) => throw new NotSupportedException();
        public override void SetLength(long value) => throw new NotSupportedException();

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
            if (disposing)
            {
                inner.Dispose();
            }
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
