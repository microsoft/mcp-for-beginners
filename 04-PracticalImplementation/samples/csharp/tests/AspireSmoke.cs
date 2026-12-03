using Aspire.Hosting;
using Aspire.Hosting.Testing;
using System.Net;

public static class AspireSmoke
{
    public static async Task RunAsync(Dictionary<string, (object Arguments, string Expected)> tools)
    {
        using var timeout = new CancellationTokenSource(TimeSpan.FromSeconds(90));
        var builder = await DistributedApplicationTestingBuilder.CreateAsync<Projects.AppHost>(
            cancellationToken: timeout.Token);
        await using var app = await builder.BuildAsync(timeout.Token);
        await app.StartAsync(timeout.Token);
        await app.ResourceNotifications.WaitForResourceHealthyAsync("calc-mcp", timeout.Token);
        var endpoint = new Uri(app.GetEndpoint("calc-mcp", "http"), "/mcp");
        using var http = app.CreateHttpClient("calc-mcp", "http");
        while (true)
        {
            timeout.Token.ThrowIfCancellationRequested();
            try
            {
                using var response = await http.GetAsync("/mcp", timeout.Token);
                if (response.StatusCode == HttpStatusCode.MethodNotAllowed) break;
                ProtocolSmoke.Require((int)response.StatusCode >= 500, $"Aspire endpoint {endpoint}: {response.StatusCode}");
            }
            catch (HttpRequestException) when (!timeout.IsCancellationRequested) { }
            await Task.Delay(100, timeout.Token);
        }
        await ProtocolSmoke.CheckHttpEndpointAsync(endpoint, tools, divisionByZero: true, timeout.Token);
        Console.WriteLine("PASS Aspire-managed calculator: dynamic endpoint and complete MCP HTTP checks.");
    }
}
