using System.Diagnostics;
using System.Text.Json;
using Microsoft.AspNetCore.Builder;
using Microsoft.AspNetCore.Hosting;
using Microsoft.AspNetCore.Hosting.Server;
using Microsoft.AspNetCore.Hosting.Server.Features;
using Microsoft.AspNetCore.Http;
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Logging;
using System.Xml.Linq;

public static class ClientSmoke
{
    public static async Task RunAsync(string dotnet, string root)
    {
        await RunClient("02-client", "Result: Sum 4", null);
        var standaloneDirectory = Directory.CreateTempSubdirectory("mcp-module03-client-").FullName;
        try
        {
            var project = Path.Combine(standaloneDirectory, "Standalone.csproj");
            new XElement("Project", new XAttribute("Sdk", "Microsoft.NET.Sdk"),
                new XElement("PropertyGroup",
                    new XElement("OutputType", "Exe"),
                    new XElement("TargetFramework", "net10.0"),
                    new XElement("ImplicitUsings", "enable"),
                    new XElement("Nullable", "enable")),
                new XElement("ItemGroup",
                    new XElement("PackageReference", new XAttribute("Include", "ModelContextProtocol"),
                        new XAttribute("Version", "2.4.0")),
                    new XElement("Compile",
                        new XAttribute("Include", Path.Combine(root, "02-client/client_example_csharp.cs")),
                        new XAttribute("Link", "Program.cs")))).Save(project);
            await RunClient("standalone C#", "Add 5 + 3 = Sum 8", null,
                ["run", "--project", project, "--",
                    Path.Combine(root, "01-first-server/solution/dotnet/bin/Debug/net10.0/dotnet.dll")]);
        }
        finally
        {
            Directory.Delete(standaloneDirectory, recursive: true);
        }

        var builder = WebApplication.CreateSlimBuilder();
        builder.WebHost.UseUrls("http://127.0.0.1:0");
        builder.Logging.ClearProviders();
        await using var mock = builder.Build();
        var requests = 0;
        mock.MapPost("/openai/v1/chat/completions", async (HttpContext context) =>
        {
            using var body = await JsonDocument.ParseAsync(context.Request.Body);
            ProtocolSmoke.Require(body.RootElement.GetProperty("model").GetString() == "mock-deployment",
                "Mock deployment must be used");
            var function = body.RootElement.GetProperty("tools")[0].GetProperty("function");
            ProtocolSmoke.Require(function.GetProperty("name").GetString() == "add", "MCP tool must reach the model");
            var parameters = function.GetProperty("parameters");
            ProtocolSmoke.Require(parameters.GetProperty("type").GetString() == "object" &&
                parameters.GetProperty("required").EnumerateArray().Select(p => p.GetString()).SequenceEqual(["a", "b"]),
                "The complete MCP input schema, including required arguments, must reach the model");
            Interlocked.Increment(ref requests);
            await context.Response.WriteAsJsonAsync(new
            {
                id = "chatcmpl-mock", @object = "chat.completion", created = 0, model = "mock-deployment",
                choices = new[]
                {
                    new
                    {
                        index = 0, finish_reason = "tool_calls",
                        message = new
                        {
                            role = "assistant",
                            tool_calls = new[]
                            {
                                new { id = "call_add", type = "function",
                                    function = new { name = "add", arguments = "{\"a\":2,\"b\":4}" } }
                            }
                        }
                    }
                },
                usage = new { prompt_tokens = 1, completion_tokens = 1, total_tokens = 2 }
            });
        });
        await mock.StartAsync();
        try
        {
            var address = mock.Services.GetRequiredService<IServer>().Features
                .Get<IServerAddressesFeature>()!.Addresses.Single();
            await RunClient("03-llm-client", "Tool call was not approved", address, expectFailure: true);
            ProtocolSmoke.Require(requests == 1, "Exactly one mocked model request is expected");
        }
        finally
        {
            await mock.StopAsync();
        }
        Console.WriteLine("PASS clients: stdio Sum 4; unapproved model tool call rejected (no cloud request).");

        async Task RunClient(string lesson, string expected, string? endpoint, string[]? arguments = null, bool expectFailure = false)
        {
            var start = new ProcessStartInfo(dotnet)
            {
                RedirectStandardOutput = true, RedirectStandardError = true,
                RedirectStandardInput = expectFailure, UseShellExecute = false
            };
            foreach (var argument in arguments ??
                [Path.Combine(root, lesson, "solution/dotnet/bin/Debug/net10.0/dotnet.dll")])
                start.ArgumentList.Add(argument);
            start.Environment["DOTNET_HOST_PATH"] = dotnet;
            start.Environment["AZURE_OPENAI_ENDPOINT"] = endpoint ?? "";
            start.Environment["AZURE_OPENAI_API_KEY"] = endpoint is null ? "" : "mock-key-not-a-credential";
            start.Environment["AZURE_OPENAI_DEPLOYMENT"] = "mock-deployment";
            using var process = Process.Start(start) ?? throw new InvalidOperationException("Cannot start client");
            var stdout = process.StandardOutput.ReadToEndAsync();
            var stderr = process.StandardError.ReadToEndAsync();
            using var timeout = new CancellationTokenSource(TimeSpan.FromSeconds(arguments is null ? 45 : 120));
            try
            {
                await process.WaitForExitAsync(timeout.Token);
                var output = await stdout;
                var errors = await stderr;
                ProtocolSmoke.Require((expectFailure ? process.ExitCode != 0 : process.ExitCode == 0)
                    && (output + errors).Contains(expected, StringComparison.Ordinal),
                    $"{lesson}: {output}\n{errors}");
            }
            finally
            {
                if (!process.HasExited) process.Kill(entireProcessTree: true);
                await process.WaitForExitAsync();
                await Task.WhenAll(stdout, stderr);
            }
        }
    }
}
