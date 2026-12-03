using Calculator.Tools;
using ModelContextProtocol;

var calculator = new CalculatorTool();
ProtocolSmoke.Require(calculator.Add(2, 4) == 6, "Unit: add");
ProtocolSmoke.Require(calculator.Subtract(2, 4) == -2, "Unit: subtract");
ProtocolSmoke.Require(calculator.Multiply(2, 4) == 8, "Unit: multiply");
ProtocolSmoke.Require(calculator.Divide(8, 2) == 4, "Unit: divide");
ProtocolSmoke.Require(calculator.NextFivePrimeNumbers(10).SequenceEqual([11L, 13L, 17L, 19L, 23L]),
    "Unit: next five primes");
try
{
    calculator.Divide(8, 0);
    throw new InvalidOperationException("Unit: division by zero was accepted");
}
catch (McpException) { }

var root = Path.GetFullPath(Path.Combine(AppContext.BaseDirectory, "../../../../"));
Dictionary<string, (object Arguments, string Expected)> tools = new()
    {
        ["add"] = (new { numberA = 2, numberB = 4 }, "6"),
        ["subtract"] = (new { numberA = 2, numberB = 4 }, "-2"),
        ["multiply"] = (new { numberA = 2, numberB = 4 }, "8"),
        ["divide"] = (new { numberA = 8, numberB = 2 }, "4"),
        ["next_five_prime_numbers"] = (new { startNumber = 10 }, "[11,13,17,19,23]")
    };
await ProtocolSmoke.HttpAsync(Environment.GetEnvironmentVariable("DOTNET_HOST_PATH") ?? "dotnet",
    Path.Combine(root, "src/Calculator/bin/Debug/net10.0/Calculator.dll"), tools, divisionByZero: true);
await AspireSmoke.RunAsync(tools);
Console.WriteLine("PASS Module 04: calculator units, standalone and Aspire HTTP MCP tools, protocol 2026-07-28.");
