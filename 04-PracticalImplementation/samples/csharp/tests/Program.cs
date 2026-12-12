using Calculator.Tools;
using ModelContextProtocol;

var calculator = new CalculatorTool();
ProtocolSmoke.Require(calculator.Add(2, 4) == 6, "Unit: add");
ProtocolSmoke.Require(calculator.Subtract(2, 4) == -2, "Unit: subtract");
ProtocolSmoke.Require(calculator.Multiply(2, 4) == 8, "Unit: multiply");
ProtocolSmoke.Require(calculator.Divide(8, 2) == 4, "Unit: divide");
ProtocolSmoke.Require(calculator.NextFivePrimeNumbers(10).SequenceEqual([11L, 13L, 17L, 19L, 23L]),
    "Unit: next five primes");
ProtocolSmoke.Require(calculator.NextFivePrimeNumbers(long.MinValue).SequenceEqual([2L, 3L, 5L, 7L, 11L]),
    "Unit: skip negative candidates without iterating through them");
ProtocolSmoke.Require(calculator.NextFivePrimeNumbers(1_000_000)
    .SequenceEqual([1_000_003L, 1_000_033L, 1_000_037L, 1_000_039L, 1_000_081L]),
    "Unit: next five primes at the supported upper bound");
foreach (var startNumber in new[] { 1_000_001L, 1L << 61, long.MaxValue - 1, long.MaxValue })
{
    try
    {
        calculator.NextFivePrimeNumbers(startNumber);
        throw new InvalidOperationException($"Unit: excessive prime-search input {startNumber} was accepted");
    }
    catch (McpException) { }
}
using (var cancellation = new CancellationTokenSource())
{
    cancellation.Cancel();
    try
    {
        calculator.NextFivePrimeNumbers(10, cancellation.Token);
        throw new InvalidOperationException("Unit: cancelled prime search was accepted");
    }
    catch (OperationCanceledException ex) when (ex.CancellationToken == cancellation.Token) { }
}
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
