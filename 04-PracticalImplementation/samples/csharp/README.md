# C# calculator over HTTP

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) with the official C# SDK 2.4.0.

Use the [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15) and a full repository clone. The automated test shares a helper with Module 03; copying only this directory isn't sufficient. This is one option in the [practical implementation lesson](../../README.md), estimated at 60–120 minutes excluding setup and downloads. Before starting, complete the [first server](../../../03-GettingStarted/01-first-server/README.md) and know how to run a .NET project.

Unlike a server launched over standard input/output (`stdio`), this example
listens locally over HTTP. A network transport doesn't itself make a server
safe to expose remotely.

The `src/Calculator` project reuses the earlier sample's arithmetic tools, adds `next_five_prime_numbers`, and uses `ModelContextProtocol.AspNetCore` for HTTP requests. Its prime-checking helper is private rather than exposed as a tool.

The [Aspire](https://aspire.dev/get-started/what-is-aspire/) projects
orchestrate the local server and provide a dashboard. Aspire isn't required
to run the calculator directly.

The SDK handles discovery and stateless requests, including per-request protocol metadata and HTTP `Mcp-Method`/`Mcp-Name` headers. The current protocol doesn't create a connection-level handshake or session.

## Build and test without Azure

From the repository root:

```powershell
dotnet build 04-PracticalImplementation/samples/csharp/Calculator.sln --configuration Debug
if ($LASTEXITCODE -ne 0) { throw "Build failed" }
dotnet run --project 04-PracticalImplementation/samples/csharp/tests/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

The test runner checks arithmetic units and uses a strict `2026-07-28` official SDK client over loopback HTTP. It discovers the server, lists and calls every tool, checks result and cache fields, rejects unsupported versions, and verifies HTTP metadata headers and absence of session headers. It also checks rejected cross-origin requests, unlisted hosts, and standalone GET streams. The server exposes no resources, prompts, or multi-round-trip input requests.

The suite first launches `Calculator` directly, then uses `Aspire.Hosting.Testing` 13.6.5 to start the real AppHost and repeat the same checks through its dynamically assigned HTTP endpoint. It waits for the endpoint to serve requests before probing discovery.

If you're using a portable SDK, set `DOTNET_HOST_PATH` to its executable, `DOTNET_ROOT` to its installation directory, and prepend that directory to the current process's `PATH`. Aspire's child processes invoke `dotnet`; `DOTNET_ROOT` alone doesn't select the SDK executable. Don't change the machine-wide `PATH`.

Expected summary:

```text
PASS Aspire-managed calculator: dynamic endpoint and complete MCP HTTP checks.
PASS Module 04: calculator units, standalone and Aspire HTTP MCP tools, protocol 2026-07-28.
```

To run just the calculator without Aspire, use this command from this directory:

```shell
dotnet run --project src/Calculator --launch-profile http
```

The default listener is `http://127.0.0.1:5058/mcp`, with a Host allowlist restricted to loopback names and addresses. Requests without an `Origin` header are accepted; a supplied `Origin` must exactly match the request's scheme and authority. This is an unauthenticated local demo: add authorization and a suitable origin policy before exposing it remotely. Explicit hosting configuration can override the loopback binding for deployment; set `AllowedHosts` to your deployment hostname rather than `*`.
Keep the terminal open while testing and press Ctrl+C to stop the server. If
the port is occupied, stop the other process or configure a different
loopback port, then use that same port in your client. If the build reports
an SDK error, check `dotnet --list-sdks` for the required SDK.

## Start the server locally

1. In a terminal, navigate to the `04-PracticalImplementation/samples/csharp` directory.
1. Execute the following command to start the server:

   ```bash
   dotnet watch run --project ./src/AppHost --launch-profile http
   ```

   The `http` profile needs no HTTPS certificate. To use the default `https` profile instead, trust the .NET development certificate first with `dotnet dev-certs https --trust`.

1. Open the Aspire dashboard using the login link printed in the terminal.
   In the **Resources** list, note the endpoint URL of `calc-mcp`. The port
   can differ from the standalone server's port.

   ![Screenshot of the Aspire dashboard showing the running calculator and its endpoint.](./images/dotnet-aspire-dashboard.png)

## Test Streamable HTTP with the MCP Inspector

Use [Node.js 26.14.0](https://nodejs.org/) and the
[source-built Inspector CLI](../../README.md#inspector-cli-setup). With the
standalone calculator running, open a second PowerShell terminal, set
`INSPECTOR_CLI` as described in that setup, and run:

```powershell
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/list --protocol-era modern --connect-timeout 15000 --format json
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/call --tool-name next_five_prime_numbers --tool-arg startNumber=10 --protocol-era modern --connect-timeout 15000 --format json
```

The listing contains five tools; the prime call returns `[11,13,17,19,23]`.
Use the actual dashboard endpoint and append `/mcp` if testing Aspire
instead. If the connection fails, confirm that the server is running and the
port matches. Interactive Inspector UI operation remains **UNVERIFIED**.

## Test MCP Server with GitHub Copilot Chat in VS Code

To use the Streamable HTTP transport with GitHub Copilot Chat, change the configuration of the `calc-mcp` server created previously to look like this:

```jsonc
// .vscode/mcp.json
{
  "servers": {
    "calc-mcp": {
      "type": "http",
      "url": "http://127.0.0.1:5058/mcp"
    }
  }
}
```

Do some tests:

- Ask for "3 prime numbers after 6780". Note how Copilot will use the new tool `next_five_prime_numbers` and only return the first 3 prime numbers.
- Ask for "7 prime numbers after 111", to see what happens.
- Ask for "John has 24 lollies and wants to distribute them all to his 3 kids. How many lollies does each kid have?", to see what happens.

## Consider Azure deployment

Azure deployment and live cloud calls are **UNVERIFIED** by the local test suite. Deployment can incur charges. Configure authorization before making this demo publicly reachable.

The included `azure.yaml` describes an Azure Container Apps deployment, but
the local sample doesn't provide remote authentication or authorization.
Don't publish it as-is or use an example deployment URL as your own. Follow
the [remote deployment checklist](../../README.md#secure-a-remote-deployment),
configure and verify access controls, and arrange resource cleanup before
provisioning.

## What's next?

The HTTP server exposes arithmetic tools locally; HTTP alone doesn't secure
them for remote users. Return to the [lesson exercise](../../README.md#exercise)
or continue to [best practices](../../../08-BestPractices/README.md).
