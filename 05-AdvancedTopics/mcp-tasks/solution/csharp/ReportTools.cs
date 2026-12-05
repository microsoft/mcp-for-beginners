using System.Collections.Concurrent;
using System.ComponentModel;
using ModelContextProtocol.Server;

namespace TasksReport;

/// <summary>Records which reports stopped because their cancellation token fired.</summary>
public sealed class WorkJournal
{
    public ConcurrentQueue<string> Cancelled { get; } = new();
}

[McpServerToolType]
public sealed class ReportTools
{
    /// <summary>
    /// A slow tool. The SDK runs it in the background when the caller opts in to the
    /// Tasks extension and inline when it doesn't, so the tool itself knows nothing about tasks.
    /// </summary>
    [McpServerTool(Name = "generate_report"), Description("Builds a short report on a topic. Takes a while.")]
    public static async Task<string> GenerateReport(
        WorkJournal journal,
        [Description("What the report is about.")] string topic,
        [Description("Simulated work time in milliseconds, 0 to 60000.")] int workMs = 1_000,
        CancellationToken cancellationToken = default)
    {
        try
        {
            await Task.Delay(Math.Clamp(workMs, 0, 60_000), cancellationToken);
        }
        catch (OperationCanceledException)
        {
            journal.Cancelled.Enqueue(topic);
            throw;
        }

        return $"Report on {topic}: 3 findings, 0 blockers.";
    }
}
