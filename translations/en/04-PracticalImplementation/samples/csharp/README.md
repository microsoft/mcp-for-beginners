# C# calculator over HTTP

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) with the official C# SDK 2.4.1.

Use the [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime 10.0.15) and a full repository clone. An SDK is a set of tools and
libraries for building software. The automated test shares a helper with
Module 03, so copying only this directory isn't sufficient.

This is one option in the [practical implementation lesson](../../README.md),
estimated at 60–120 minutes excluding setup and downloads. First complete the
[first server](../../../03-GettingStarted/01-first-server/README.md) lesson
and learn how to run a .NET project.
You'll run the calculator over HTTP, call its tools, and identify the
additional controls needed for remote access.

Unlike a server launched over standard input/output (`stdio`), this example
listens locally over HTTP. A network transport doesn't itself make a server
safe to expose remotely.

The `src/Calculator` project reuses the earlier sample's arithmetic tools
and adds `next_five_prime_numbers`. It uses `ModelContextProtocol.AspNetCore`
to handle HTTP requests. Its prime-checking helper is private rather than
exposed as a tool.

The [Aspire](https://aspire.dev/get-started/what-is-aspire/) projects
orchestrate the local server and provide a dashboard. Aspire isn't required
to run the calculator directly.

Discovery lets a client learn what the server supports. The SDK handles
discovery and independent requests: each request carries protocol details and
the required HTTP `Mcp-Method`/`Mcp-Name` headers. A header is information
attached to an HTTP request. The current protocol doesn't establish a
connection-level session.

## Build and test without Azure

From the repository root:

```powershell
dotnet build 04-PracticalImplementation/samples/csharp/Calculator.sln --configuration Debug
if ($LASTEXITCODE -ne 0) { throw "Build failed" }
dotnet run --project 04-PracticalImplementation/samples/csharp/tests/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

The tests check arithmetic and use an official SDK client over loopback HTTP,
which stays on your machine. They discover the server, list and call every
tool, and check errors and HTTP headers. They also check cache fields, which
describe whether a client may reuse a result. The server doesn't expose
resources or prompts.

The suite launches `Calculator` directly, then starts the Aspire AppHost and
repeats the checks through its assigned HTTP address.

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

The default address is `http://127.0.0.1:5058/mcp`. The server accepts only
configured local Host names and addresses. An `Origin` header identifies the
scheme, host, and port of the page that initiated a browser request. A request
may omit `Origin`; if it supplies one, it must match the request's scheme and
address. This is an unauthenticated local demo. Before remote deployment, add
authorization and
an appropriate origin policy. Set `AllowedHosts` to your deployment hostname
rather than `*`.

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

   ![Screenshot of the Aspire dashboard showing the running calculator and its endpoint.](../../../../../translated_images/en/dotnet-aspire-dashboard.0a7095710e9301e9.webp)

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
port matches.

## Test with GitHub Copilot Chat in VS Code

With the standalone server running, select the Copilot harness in VS Code.
Run **Chat: Open Customizations**, select **MCP Servers**, then **Add Server**.
Choose an HTTP server and enter `http://127.0.0.1:5058/mcp`. Choose the
workspace-root `.mcp.json` destination when offered, or **Global** >
**Copilot Global** for your personal configuration.

Alternatively, add this entry to the `mcpServers` object in the workspace-root
`.mcp.json` or your Copilot user configuration. Preserve any existing entries;
see the [configuration reference](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
for file locations and setup:

```json
{
  "mcpServers": {
    "calc-mcp": {
      "type": "http",
      "url": "http://127.0.0.1:5058/mcp",
      "tools": ["*"]
    }
  }
}
```

The older `.vscode/mcp.json` uses the editor-managed `servers` format for
Local compatibility; eligible definitions may be forwarded to Copilot, but
the Copilot harness doesn't read that file directly.

In chat, ask for "3 prime numbers after 6780" and approve the tool call if
prompted. Check the returned values: the tool returns five primes, so the
assistant must select the first three. If the tool isn't available, confirm
the server is running and inspect the server's status in **MCP Servers**.
Adding a configuration alone doesn't confirm that a tool call works.
You can also ask for seven primes after 111, or ask how to share 24 lollies
equally among three children, and inspect which tools the assistant uses.

## Consider Azure deployment

The local tests don't deploy to Azure or exercise live cloud calls. Deployment
can incur charges. Configure authorization before making this demo publicly
reachable, and verify cloud behavior separately.

The included `azure.yaml` describes an Azure Container Apps deployment, but
the local sample doesn't provide remote authentication or authorization.
Don't publish it as-is or use an example deployment URL as your own. Follow
the [remote deployment checklist](../../README.md#secure-a-remote-deployment),
configure and verify access controls, and arrange resource cleanup before
provisioning.

## What's next?

**Check:** Does an HTTP address authorize a caller to use these tools? No.
HTTP carries the requests; a remotely accessible server also needs to
authenticate callers and authorize their operations.

The HTTP server exposes arithmetic tools locally; HTTP alone doesn't secure
them for remote users. Return to the [lesson exercise](../../README.md#exercise)
or continue to [best practices](../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->