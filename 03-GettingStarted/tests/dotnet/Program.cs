using Calculator.Tools;

var root = Path.GetFullPath(Path.Combine(AppContext.BaseDirectory, "../../../../../"));
var dotnet = Environment.GetEnvironmentVariable("DOTNET_HOST_PATH") ?? "dotnet";

ProtocolSmoke.Require(McpCalculatorServer.Add(2, 4) == 6, "Unit: add");
ProtocolSmoke.Require(McpCalculatorServer.Subtract(2, 4) == -2, "Unit: subtract");
ProtocolSmoke.Require(McpCalculatorServer.Multiply(2, 4) == 8, "Unit: multiply");
ProtocolSmoke.Require(McpCalculatorServer.Divide(8, 2) == 4, "Unit: divide");
ProtocolSmoke.Require(McpCalculatorServer.IsPrime(97) && !McpCalculatorServer.IsPrime(1) &&
    !McpCalculatorServer.IsPrime(49), "Unit: prime and composite");
try
{
    McpCalculatorServer.Divide(8, 0);
    throw new InvalidOperationException("Unit: division by zero was accepted");
}
catch (ArgumentException) { }

await SdkContractSmoke.RunAsync();

await ProtocolSmoke.StdioAsync(dotnet, Path.Combine(root,
    "01-first-server/solution/dotnet/bin/Debug/net10.0/dotnet.dll"),
    new() { ["add"] = (new { a = 2, b = 4 }, "Sum 6") });
await ProtocolSmoke.StdioAsync(dotnet, Path.Combine(root,
    "02-client/solution/server/bin/Debug/net10.0/server.dll"),
    new() { ["add"] = (new { a = 2, b = 4 }, "Sum 6") });
await ProtocolSmoke.StdioAsync(dotnet, Path.Combine(root,
    "05-stdio-server/solution/dotnet/bin/Debug/net10.0/mcp-stdio-server.dll"),
    new()
    {
        ["add_numbers"] = (new { a = 2, b = 4 }, "2 + 4 = 6"),
        ["multiply_numbers"] = (new { a = 2, b = 4 }, "2 × 4 = 8"),
        ["get_greeting"] = (new { name = "Learner" }, "Hello, Learner! Welcome to the MCP stdio server."),
        ["get_server_info"] = (new { }, "2026-07-28")
    });
await ProtocolSmoke.StdioAsync(dotnet, Path.Combine(root,
    "samples/csharp/src/bin/Debug/net10.0/calculator.dll"),
    new()
    {
        ["add"] = (new { numberA = 2, numberB = 4 }, "6"),
        ["subtract"] = (new { numberA = 2, numberB = 4 }, "-2"),
        ["multiply"] = (new { numberA = 2, numberB = 4 }, "8"),
        ["divide"] = (new { numberA = 8, numberB = 2 }, "4"),
        ["is_prime"] = (new { number = 97 }, "true")
    }, divisionByZero: true);
await ProtocolSmoke.HttpAsync(dotnet, Path.Combine(root,
    "06-http-streaming/solution/dotnet/bin/Debug/net10.0/server.dll"),
    new() { ["add_numbers"] = (new { a = 2, b = 4 }, "6") });
await ClientSmoke.RunAsync(dotnet, root);
Console.WriteLine("PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.");
