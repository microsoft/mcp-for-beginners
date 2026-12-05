using System.Collections.Concurrent;
using System.Text.Json;
using ModelContextProtocol;
using ModelContextProtocol.Extensions.Tasks;
using ModelContextProtocol.Protocol;

namespace TasksReport;

/// <summary>
/// Binds every task to the caller that created it. <see cref="InMemoryMcpTaskStore"/> has no
/// notion of a caller, so on its own any client that learns a task ID can read or cancel it.
/// </summary>
/// <remarks>
/// Create one instance per authenticated caller over a shared inner store and owner map.
/// Another caller's task gets the same error as a missing task, so task IDs can't be probed.
/// The SDK's tasks/cancel handler ignores <see cref="SetCancelledAsync"/>'s return value and then
/// cancels the running work, so a denial must throw rather than return <see langword="false"/>.
/// </remarks>
public sealed class OwnedTaskStore(
    IMcpTaskStore inner,
    ConcurrentDictionary<string, string> owners,
    string caller) : IMcpTaskStore
{
    public event Action<InputResponseReceivedEventArgs>? InputResponseReceived
    {
        add => inner.InputResponseReceived += value;
        remove => inner.InputResponseReceived -= value;
    }

    public async Task<McpTaskInfo> CreateTaskAsync(CancellationToken cancellationToken = default)
    {
        var task = await inner.CreateTaskAsync(cancellationToken);
        // Recorded before the handle is returned, so the caller's first tasks/get resolves.
        owners[task.TaskId] = caller;
        return task;
    }

    public async Task<McpTaskInfo?> GetTaskAsync(string taskId, CancellationToken cancellationToken = default)
    {
        if (!IsOwned(taskId))
        {
            return null; // The SDK answers -32602 "Unknown task", exactly as for a missing ID.
        }

        var task = await inner.GetTaskAsync(taskId, cancellationToken);
        if (task is null)
        {
            owners.TryRemove(taskId, out _); // Expired in the inner store.
        }
        return task;
    }

    public Task<bool> SetCancelledAsync(string taskId, CancellationToken cancellationToken = default)
    {
        DemandOwned(taskId);
        return inner.SetCancelledAsync(taskId, cancellationToken);
    }

    public Task ResolveInputRequestsAsync(
        string taskId, IDictionary<string, InputResponse> inputResponses, CancellationToken cancellationToken = default)
    {
        DemandOwned(taskId);
        return inner.ResolveInputRequestsAsync(taskId, inputResponses, cancellationToken);
    }

    // The remaining writes come from the server's own background work for a task it created.
    public Task SetCompletedAsync(string taskId, JsonElement result, CancellationToken cancellationToken = default) =>
        inner.SetCompletedAsync(taskId, result, cancellationToken);

    public Task SetFailedAsync(string taskId, JsonElement error, CancellationToken cancellationToken = default) =>
        inner.SetFailedAsync(taskId, error, cancellationToken);

    public Task SetInputRequestsAsync(
        string taskId, IDictionary<string, InputRequest> inputRequests, CancellationToken cancellationToken = default) =>
        inner.SetInputRequestsAsync(taskId, inputRequests, cancellationToken);

    private bool IsOwned(string taskId) => owners.TryGetValue(taskId, out var owner) && owner == caller;

    private void DemandOwned(string taskId)
    {
        if (!IsOwned(taskId))
        {
            throw new McpProtocolException($"Unknown task: '{taskId}'", McpErrorCode.InvalidParams);
        }
    }
}
