# .NET sample tests

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) with the official C# SDK 2.4.0.

## Prerequisites

Use a full repository clone and the [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15). Run the commands below from the repository root with PowerShell 7. The test runner launches the compiled Debug assemblies, not `dotnet run` server processes, so build them first.

For a session-local SDK outside `PATH`, set `DOTNET_HOST_PATH` to its `dotnet` executable and `DOTNET_ROOT` to its installation directory. The runners and clients honor that host path.

## Build and run

```powershell
$projects = @(
    "03-GettingStarted/01-first-server/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/02-client/solution/server/server.csproj",
    "03-GettingStarted/02-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/03-llm-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/05-stdio-server/solution/dotnet/server.csproj",
    "03-GettingStarted/06-http-streaming/solution/dotnet/server.csproj",
    "03-GettingStarted/samples/csharp/src/calculator.csproj"
)
foreach ($project in $projects) {
    dotnet build $project --configuration Debug
    if ($LASTEXITCODE -ne 0) { throw "Build failed: $project" }
}
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

The runner exits nonzero on any failed assertion or timeout. Expected summary:

```text
PASS clients: stdio Sum 4; mocked model tool call Sum 6 (no cloud request).
PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.
```

## Coverage

The official SDK client is pinned to `2026-07-28` without downgrade. The tests check `server/discover`, repeated `tools/list`, and a successful `tools/call` for every exposed tool on all five servers. They verify `resultType`, cache metadata, deterministic tool ordering, and error code `-32022` for an unsupported version. A recording transport checks per-request metadata and absence of an initialization handshake; HTTP checks also validate `Mcp-Method` and `Mcp-Name`, no session headers, rejected cross-origin requests and unlisted hosts, and no standalone GET stream.

Arithmetic unit cases cover the calculator, including prime/composite inputs and division by zero. The real basic client must print `Result: Sum 4`. The real LLM client uses a loopback mock OpenAI endpoint and synthetic credentials: the mock checks the tool definition and returns an `add` tool call, which must produce `Sum 6` from the MCP server.

These samples advertise no resources, prompts, or multi-round-trip input requests, so those operations aren't applicable. Live cloud calls, Docker, deployment, interactive editors, and native AOT publishing are **UNVERIFIED** by this suite. No credentials or chargeable services are required.

## Optional Inspector checks

The sample guides pin Inspector 2.17.0 and Node.js 26.14.0 LTS. Use a package registry that contains that Inspector release, or build its [official source release](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0). If your registry returns 404 for the pinned version, don't silently substitute an older Inspector when validating the current protocol. The automated SDK suite above is independent of the Inspector; passing it doesn't count as an Inspector run.

## Native dependency scan

```powershell
foreach ($project in $projects) {
    dotnet list $project package --vulnerable --include-transitive
    if ($LASTEXITCODE -ne 0) { throw "NuGet scan failed: $project" }
}
```

Review the scanner output as well as its exit code: a successful command can still report vulnerable packages. An unavailable advisory source isn't a clean scan.
