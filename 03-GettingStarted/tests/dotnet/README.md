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

The runner also compiles the actual `02-client/client_example_csharp.cs`
in a temporary project and executes it against the real stdio server.
Changes to that aggregate source must select this suite in CI.

These samples advertise no resources, prompts, or multi-round-trip input requests, so those operations aren't applicable. Live cloud calls, Docker, deployment, interactive editors, and native AOT publishing are **UNVERIFIED** by this suite. No credentials or chargeable services are required.

## Inspector CLI checks

Inspector 2.17.0 with Node.js 26.14.0 LTS passed `tools/list` and all 12 exposed tool calls across this module's four stdio servers and one HTTP server on 2026-12-03. These checks used the CLI built from the [official source tag](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0), commit `2069a1a4d8c777360621f4c90c04017012bd5fae`, not an npm tarball. The automated SDK suite above is separate evidence.

Always pass `--protocol-era modern`: ad-hoc Inspector CLI commands otherwise default to the legacy protocol. Launch a compiled DLL rather than `dotnet run` so package restoration or build output doesn't interfere with the protocol or exceed the connection timeout. The sample guides use the pinned npm release where available. If your registry returns 404 for that version, don't silently substitute an older Inspector.

To use the source CLI, clone that tag and run `npm ci` in its root, then `npm ci` and `npm run build` in `clients/cli`. Set `MCP_INSPECTOR_CLI` to the absolute path of the resulting `clients/cli/build/index.js`. After building the .NET projects above, run these commands from this repository's root:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
node $env:MCP_INSPECTOR_CLI $dotnet "03-GettingStarted\01-first-server\solution\dotnet\bin\Debug\net10.0\dotnet.dll" --method tools/list --protocol-era modern --connect-timeout 15000 --format json
node $env:MCP_INSPECTOR_CLI $dotnet "03-GettingStarted\01-first-server\solution\dotnet\bin\Debug\net10.0\dotnet.dll" --method tools/call --tool-name add --tool-arg a=2 b=4 --protocol-era modern --connect-timeout 15000 --format json
```

The listing contains `add`; the call returns text `Sum 6`. For HTTP, start the HTTP sample first and replace the executable and DLL arguments with `http://127.0.0.1:3001/mcp --transport http`. Use tool name `add_numbers`; its result text is `6`. The CLI's JSON output wraps the tool data in `result`. Interactive Inspector UI checks remain **UNVERIFIED**.

## Native dependency scan

```powershell
foreach ($project in $projects) {
    dotnet list $project package --vulnerable --include-transitive
    if ($LASTEXITCODE -ne 0) { throw "NuGet scan failed: $project" }
}
```

Review the scanner output as well as its exit code: a successful command can still report vulnerable packages. An unavailable advisory source isn't a clean scan.
