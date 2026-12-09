# Test the .NET samples locally

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
It uses the official C# SDK 2.4.1.

## What you'll learn

Use this optional, intermediate reference with
[Testing and debugging](../../08-testing/README.md).
It's part of that lesson's 45–90 minute estimate, excluding setup.
You'll build the samples, run one local check across five servers, and tell a
tool result from a test of a live model.

## Prerequisites

Complete the [.NET first server](../../01-first-server/solution/dotnet/README.md).
For a refresher on clients, tools and transports, see
[Core concepts](../../../01-CoreConcepts/README.md).
Use a full repository clone, PowerShell 7, and the
[.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime 10.0.15). The runtime alone can't build the samples.

If the SDK isn't on `PATH`, set `DOTNET_HOST_PATH` to its `dotnet`
executable and `DOTNET_ROOT` to its installation directory.

## How the check works

A *smoke test* checks a few essential operations end to end. This one starts
the compiled Debug assemblies (DLLs), discovers each server's features, and
calls its tools. A local stand-in answers the model request; no cloud
credentials are needed.

## Build and run

### Step 1: Build the samples

From the repository root, run this PowerShell block:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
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
    & $dotnet build $project --configuration Debug
    if ($LASTEXITCODE -ne 0) { throw "Build failed: $project" }
}
```

### Step 2: Run the smoke test

In the same terminal, run:

```powershell
& $dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

The last two lines of a successful run are:

```text
PASS clients: stdio Sum 4; unapproved model tool call rejected (no cloud request).
PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.
```

If PowerShell can't find an SDK, run `& $dotnet --list-sdks` and look for
`10.0.404`. If a DLL is missing, rerun step 1 from the repository root:
the runner looks for `bin/Debug/net10.0`, not a Release build.

## What the tests cover

The client requests `2026-07-28` without falling back to an older version.
It uses `server/discover` to learn what each server supports, `tools/list`
to list its tools, and `tools/call` to invoke each one. The tests also check
result types, cache information, repeatable ordering and the unsupported
version error (`-32022`). HTTP requests carry their own routing information;
they don't need a legacy initialization handshake or a session header.

Arithmetic unit tests check the calculator directly, including prime numbers
and division by zero. The basic client must print `Result: Sum 4`. For the
model client, the stand-in asks to call `add`; without interactive approval
the client rejects the call before sending it to the MCP server.

The runner also compiles the actual `02-client/client_example_csharp.cs`
in a temporary project and executes it against the real stdio server.

Three contract checks pin down SDK behavior that a version bump could change.
Each one runs an in-process server and client and reads the JSON on the wire:

- **Protocol pin.** A client with `McpClientOptions.ProtocolVersion` set to
  `2026-07-28` sends that version in each request's `_meta`. Against a server
  that only supports `2025-11-25`, it fails instead of falling back to
  `initialize`.
- **Nullable structured output.** A `null` member that the tool's output
  schema requires is written as `null`, and a scalar `null` result is
  accepted. A schema that doesn't allow `null` rejects it.
- **Annotated content.** Content `annotations` (audience and priority) and
  resource-link `icons` round-trip. An unknown audience role is rejected.

The nullable and annotated checks fail on C# SDK 2.4.0, which dropped
required `null` members and returned `-32603` for annotated content. Version
2.4.1 fixed both.

These servers advertise tools, not resources or prompts. The suite doesn't
check live cloud calls, Docker, deployment, interactive editors or native
ahead-of-time publishing (building a standalone executable).
No credentials or chargeable services are required.

## Inspector CLI checks

To inspect an individual result yourself, use Node.js 26.14.0 LTS and
[Inspector 2.17.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0).
This optional step is separate from the SDK tests.

Pass `--protocol-era modern` to test this lesson's protocol. Launch a
compiled DLL rather than `dotnet run` so that build output doesn't appear
on the connection. If your registry doesn't have the pinned Inspector
version, use the matching source release rather than an older version.

Follow the [Inspector source-build guide](../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)
through the version check. In that PowerShell session, `$inspector` holds
the absolute path of the built CLI file. Return to this repository's root,
then list the first server's tools and call `add`:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$assembly = "03-GettingStarted\01-first-server\solution\dotnet\bin\Debug\net10.0\dotnet.dll"
$cli = @($inspector, $dotnet, $assembly)
$options = @("--protocol-era", "modern", "--connect-timeout", "15000",
    "--format", "json")
node @cli --method tools/list @options
node @cli --method tools/call --tool-name add --tool-arg a=2 b=4 @options
```

The listing contains `add`; the call returns text `Sum 6`. For HTTP, start the
HTTP sample first and replace the executable and DLL arguments with
`http://127.0.0.1:3001/mcp --transport http`. Use tool name `add_numbers`;
its result text is `6`. The CLI's JSON output wraps the tool data in `result`.
These commands don't check the interactive Inspector UI.

## Native dependency scan

To check the projects and the packages they depend on, use the same
PowerShell session as step 1:

```powershell
foreach ($project in $projects) {
    & $dotnet list $project package --vulnerable --include-transitive
    if ($LASTEXITCODE -ne 0) { throw "NuGet scan failed: $project" }
}
```

Read the scanner output as well as its exit code. A successful command can
still report vulnerable packages; an unavailable advisory source isn't a
clean scan.

## Check your understanding

Why doesn't the mocked model call run the tool? The test runs without
interactive approval, so the client rejects the proposed call.

## Summary and next step

The local checks connect a real client to the samples without calling a live
model. Return to [Testing and debugging](../../08-testing/README.md) to
choose a check for your own server.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->