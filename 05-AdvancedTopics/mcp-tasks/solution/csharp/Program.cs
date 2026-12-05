using System.Collections.Concurrent;
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Extensions.Tasks;
using ModelContextProtocol.Protocol;
using ModelContextProtocol.Server;
using TasksReport;

if (args.Contains("--self-test"))
{
    return await SelfTest.RunAsync();
}

var builder = Host.CreateApplicationBuilder(args);
// stdout carries JSON-RPC messages, so all logs go to stderr.
builder.Logging.ClearProviders();
builder.Logging.AddConsole(options => options.LogToStandardErrorThreshold = LogLevel.Trace);

// stdio has a single local user, so every task on this connection belongs to that caller.
builder.Services
    .AddReportServer(ReportServer.CreateStore(new ConcurrentDictionary<string, string>(), "local:stdio"), new WorkJournal())
    .WithStdioServerTransport();

await builder.Build().RunAsync();
return 0;

namespace TasksReport
{
    public static class ReportServer
    {
        // One shared store per process. Every caller sees it only through its own OwnedTaskStore.
        private static readonly InMemoryMcpTaskStore Shared = new()
        {
            DefaultPollIntervalMs = 250,
            DefaultTimeToLive = TimeSpan.FromMinutes(15),
        };

        public static IMcpTaskStore CreateStore(ConcurrentDictionary<string, string> owners, string caller, IMcpTaskStore? inner = null) =>
            new OwnedTaskStore(inner ?? Shared, owners, caller);

        public static IMcpServerBuilder AddReportServer(this IServiceCollection services, IMcpTaskStore store, WorkJournal journal)
        {
            services.AddSingleton(journal);
            return services
                .AddMcpServer(options => options.ServerInfo = new Implementation { Name = "tasks-report", Version = "1.0.0" })
                .WithTools<ReportTools>()
                // Every tool is task-capable; a call becomes a task only when the request opts in.
                .WithTasks(store);
        }
    }
}
