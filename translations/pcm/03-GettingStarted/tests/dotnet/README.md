# Test .NET samples dem for your local machine

Dis lesson na about [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
E dey use official C# SDK 2.4.1.

## Wetin you go learn

Use dis optional, intermediate reference together wit
[Testing and debugging](../../08-testing/README.md).
E dey part of dat lesson wey dem estimate say e go take 45–90 minutes, no include setup.
You go build the samples, run one local check for five servers, and sabi tell
tool result from test of live model.

## Wetin you need before you start

Finish [.NET first server](../../01-first-server/solution/dotnet/README.md).
If you wan refresh your memory about clients, tools and transports, see
[Core concepts](../../../01-CoreConcepts/README.md).
Use full clone of the repository, PowerShell 7, and
[.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime 10.0.15). The runtime by itself no fit build the samples.

If the SDK no dey for `PATH`, set `DOTNET_HOST_PATH` make e point to the `dotnet`
executable and `DOTNET_ROOT` make e point to where you install am.

## How the check dey work

One *smoke test* dey check small number of important operations from beginning to end. Dis one dey start
the compiled Debug assemblies (DLLs), find out wetin each server fit do, and
call the tools wey e get. Local stand-in dey answer the model request; no cloud
credentials dey needed.

## Build am and run am

### Step 1: Build the samples

From the repository root, run dis PowerShell block:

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

For the same terminal, run:

```powershell
& $dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

The last two lines for successful run na:

```text
PASS clients: stdio Sum 4; unapproved model tool call rejected (no cloud request).
PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.
```

If PowerShell no fit find SDK, run `& $dotnet --list-sdks` and check for
`10.0.404`. If DLL no dey, run step 1 again from the repository root:
the runner dey look for `bin/Debug/net10.0`, no be Release build.

## Wetin the tests dey check

The client dey request `2026-07-28` without falling back to older version.
E dey use `server/discover` to find out wetin each server fit support, `tools/list`
to list the tools wey e get, and `tools/call` to call each one. The tests dey also check
result types, cache information, order wey dey repeat the same way and the unsupported
version error (`-32022`). HTTP requests carry their own routing information;
dem no need old-style initialization handshake or session header.

Arithmetic unit tests dey check the calculator directly, including prime numbers
and division by zero. The basic client suppose print `Result: Sum 4`. For the
model client, the stand-in dey ask to call `add`; if nobody approve am interactively
the client go reject the call before e send am to the MCP server.

The runner dey also compile the actual `02-client/client_example_csharp.cs`
inside temporary project and run am against the real stdio server.

Three contract checks dey lock down SDK behavior wey version upgrade fit change.
Each one dey run in-process server and client, then read the JSON wey dem send:

- **Protocol pin.** A client wey get `McpClientOptions.ProtocolVersion` set to
  `2026-07-28` dey send dat version for every request's `_meta`. Against server
  wey only support `2025-11-25`, e go fail instead of falling back to
  `initialize`.
- **Nullable structured output.** A `null` member wey the tool's output
  schema require, dey write am as `null`, and scalar `null` result dey
  accepted. Schema wey no allow `null` go reject am.
- **Annotated content.** Content `annotations` (audience and priority) and
  resource-link `icons` dey round-trip. Dem go reject audience role wey dem no know.

The nullable and annotated checks dey fail for C# SDK 2.4.0, wey drop
required `null` members and return `-32603` for annotated content. Version
2.4.1 fix both.

These servers dey advertise tools, no be resources or prompts. The suite no dey
check live cloud calls, Docker, deployment, interactive editors or native
ahead-of-time publishing (building of standalone executable).
No credentials or services wey dey charge money dey needed.

## Inspector CLI checks

If you wan inspect one result by yourself, use Node.js 26.14.0 LTS and
[Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0).
Dis optional step dey separate from the SDK tests.

Pass `--protocol-era modern` to test this lesson's protocol. Launch
compiled DLL instead of `dotnet run` so build output no go show
for the connection. If your registry no get the pinned Inspector
version, use the matching source release instead of older version.

Follow the [Inspector source-build guide](../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)
go as far as the version check. For that PowerShell session, `$inspector` dey hold
the absolute path of the built CLI file. Go back to this repository's root,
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

The listing get `add`; the call dey return text `Sum 6`. For HTTP, start the
HTTP sample first, then replace the executable and DLL arguments with
`http://127.0.0.1:3001/mcp --transport http`. Use tool name `add_numbers`;
the result text na `6`. The CLI JSON output dey wrap the tool data inside `result`.
These commands no dey check the interactive Inspector UI.

## Native dependency scan

To check the projects and the packages wey dem depend on, use the same
PowerShell session wey you use for step 1:

```powershell
foreach ($project in $projects) {
    & $dotnet list $project package --vulnerable --include-transitive
    if ($LASTEXITCODE -ne 0) { throw "NuGet scan failed: $project" }
}
```

Read the scanner output together with the exit code. Even if command succeed, e fit
still report packages wey get security problem; if advisory source no dey available, e no mean say the
scan clean.

## Check wetin you understand

Why the mocked model call no run the tool? The test dey run without
interactive approval, so the client dey reject the call wey dem propose.

## Summary and next step

The local checks dey connect real client to the samples without calling live
model. Go back to [Testing and debugging](../../08-testing/README.md) to
choose check for your own server.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->