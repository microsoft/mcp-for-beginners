# Sample

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) with the official C# SDK 2.4.0.

Use the [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15) and a full repository clone. The automated test shares a helper with Module 03; copying only this directory isn't sufficient.

The previous example shows how to use a local .NET project with the `stdio` type. And how to run the server locally in a container. This is a good solution in many situations. However, it can be useful to have the server running remotely, like in a cloud environment. This is where the `http` type comes in.

The `src/Calculator` project reuses the earlier sample's arithmetic tools, adds `next_five_prime_numbers`, and uses `ModelContextProtocol.AspNetCore` for HTTP requests. Its prime-checking helper is private rather than exposed as a tool.

The other projects are from [Aspire](https://aspire.dev/get-started/what-is-aspire/). Having Aspire in the solution will improve the experience of the developer while developing and testing and help with observability. It is not required to run the server, but it is a good practice to have it in your solution.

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

## Start the server locally

1. From VS Code (with the C# DevKit extension), navigate down to the `04-PracticalImplementation/samples/csharp` directory.
1. Execute the following command to start the server:

   ```bash
   dotnet watch run --project ./src/AppHost --launch-profile http
   ```

   The `http` profile needs no HTTPS certificate. To use the default `https` profile instead, trust the .NET development certificate first with `dotnet dev-certs https --trust`.

1. A web browser opens the Aspire dashboard (`http://localhost:15047`, the login link is printed in the terminal). In the **Resources** list, note the endpoint URL of `calc-mcp`. It should be something like `http://127.0.0.1:5058`.

   ![Aspire Dashboard](./images/dotnet-aspire-dashboard.png)

## Test Streamable HTTP with the MCP Inspector

Use [Node.js 26.14.0 LTS](https://nodejs.org/) to run Inspector 2.17.0.

Start the server and run the following command in a terminal:

```bash
npx @modelcontextprotocol/inspector@2.17.0 --transport http --server-url http://127.0.0.1:5058/mcp
```

![MCP Inspector](./images/mcp-inspector.png)

- Check that the Transport type is `Streamable HTTP`.
- Check that the URL is the `calc-mcp` URL noted earlier with `/mcp` appended. It should be `http` (not `https`), something like `http://127.0.0.1:5058/mcp`.
- Select the Connect button.

A nice thing about the Inspector is that it provide a nice visibility on what is happening.

- Try listing the available tools
- Try some of them, it should works just like before.

### Inspector CLI checks

For command-line checks against the running server:

```shell
npx @modelcontextprotocol/inspector@2.17.0 --cli http://127.0.0.1:5058/mcp --transport http --method tools/list --protocol-era modern
npx @modelcontextprotocol/inspector@2.17.0 --cli http://127.0.0.1:5058/mcp --transport http --method tools/call --tool-name next_five_prime_numbers --tool-arg startNumber=10 --protocol-era modern
```

Always pass `--protocol-era modern`: ad-hoc Inspector CLI commands otherwise default to the legacy protocol. The listing contains five tools; the prime call returns `[11,13,17,19,23]`.

On 2026-12-03, the CLI built from [official Inspector 2.17.0 source](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0), commit `2069a1a4d8c777360621f4c90c04017012bd5fae`, passed listing and all five tool calls against the standalone loopback calculator. This was a source build, not an npm tarball. If your registry returns 404 for the pinned version, follow the [source CLI instructions](../../../03-GettingStarted/tests/dotnet/README.md) instead of substituting an older Inspector. Set `MCP_INSPECTOR_CLI` as described there; from the repository root, with the calculator running:

```powershell
node $env:MCP_INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/call --tool-name next_five_prime_numbers --tool-arg startNumber=10 --protocol-era modern --connect-timeout 15000 --format json
```

The Aspire-managed endpoint has separate official-SDK coverage above; it wasn't part of this Inspector CLI run. Interactive Inspector UI checks remain **UNVERIFIED**.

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

## Deploy the server to Azure

Azure deployment and live cloud calls are **UNVERIFIED** by the local test suite. Deployment can incur charges. Configure authorization before making this demo publicly reachable.

Let's deploy the server to Azure so more people can use it.

From a terminal, navigate to the folder `04-PracticalImplementation/samples/csharp` and run the following command:

```bash
azd up
```

Once the deployment is over, you should see a message like this:

![Azd deployment success](./images/azd-deployment-success.png)

Grab the URL and use it in the MCP Inspector and in the GitHub Copilot Chat.

```jsonc
// .vscode/mcp.json
{
  "servers": {
    "calc-mcp": {
      "type": "http",
      "url": "https://calc-mcp.gentleriver-3977fbcf.australiaeast.azurecontainerapps.io/mcp"
    }
  }
}
```

## What's next?

We try different transport types and testing tools. We also deploy your MCP server to Azure. But what if our server needs to access to private resources? For example, a database or a private API? In the next chapter, we will see how we can improve the security of our server.
