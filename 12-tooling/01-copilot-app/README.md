# Using MCP servers in the GitHub Copilot app

Connect a documentation server and a local calculator to the
[GitHub Copilot app](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
The app is the **host**: its MCP client connects to each server and makes selected
tools available to the agent. A prompt alone doesn't prove a tool ran; inspect
the tool call and its result.

## Learning objectives

- Find and manage MCP servers in the app.
- Connect a hosted documentation server and check its tool results.
- Register a local stdio server with an executable and arguments.
- Distinguish transport settings, authentication, and protocol compatibility.

## Before you start

Use an installed Copilot app with access permitted by your organization's
policies. For the local exercise, clone this curriculum and install the
[Python calculator sample's dependencies](../../03-GettingStarted/samples/python/README.md)
in a virtual environment. Record the absolute paths to that environment's Python
executable and to `mcp_calculator_server.py`; the app might not inherit your
terminal's activated environment or working directory.

The steps below follow the
[official app customization instructions](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app),
checked on **December 3, 2026**. The retained screenshots show an older layout,
not a new execution of these steps. **UNVERIFIED:** installing servers through
the current app UI, account sign-in, permission dialogs, and cloud-session
connectivity weren't exercised in this validation. Follow your installed
version's prompts and record its version when reporting a problem.

## Step 1: Find the MCP controls

1. In the app sidebar, select **Customize**, then **MCP**.
2. Browse the available servers or choose the option to add a custom server.
3. To manage a server already installed, open **Installed**.

Repository- and CLI-configured MCP servers are also available to the app,
according to the official instructions. Check the configuration's scope before
changing it: a personal installation and a repository-defined server aren't the
same setting. Don't copy VS Code settings into the app or assume every client
uses the same configuration schema.

Review the server's publisher, source, requested access, and launch command
before installation. A local server runs code on the machine that launches it.
Only enable tools needed for the exercise and review tool permissions before
allowing execution. Don't assume that adding a server grants unrestricted access
or that every app version requires a restart; inspect its status and any reload
instructions.

## Step 2: Connect Microsoft Learn

The [Microsoft Learn MCP Server](https://learn.microsoft.com/en-us/training/support/mcp)
searches official documentation and retrieves articles and code samples. Its
published endpoint uses Streamable HTTP and requires no authentication.

1. In **Customize** > **MCP**, search for Microsoft Learn. If it's listed, select
   it and review the installation prompts. If it isn't listed, add a custom
   server using these values:

   | Setting | Value |
   | --- | --- |
   | Name | `Microsoft Learn` |
   | Transport | HTTP (Streamable HTTP), not the legacy SSE transport |
   | URL | `https://learn.microsoft.com/api/mcp` |
   | Authentication | None; don't add a token or OAuth client ID |

2. Confirm the endpoint and complete installation. In **Installed**, inspect
   the connection status and any reported error.
3. In a chat where the server is available, submit:

   ```text
   Use Microsoft Learn's microsoft_docs_search tool to find the current
   guidance for Azure Blob Storage retries with the .NET SDK.
   Include the documentation links returned by the tool.
   ```

4. Inspect the tool invocation, its arguments, and returned documentation
   links. An answer from the model without a tool result isn't evidence that
   this connection worked. If the tool isn't available, inspect server status,
   policy restrictions, and errors rather than treating the answer as success.

**Observed endpoint behavior (December 3, 2026):** a direct HTTP probe returned
HTTP 200 with JSON-RPC error `-32601` for `server/discover` carrying
`2026-07-28` request metadata and headers. A separate legacy `initialize` request
returned `protocolVersion: "2025-03-26"`; `tools/list` and a read-only
`microsoft_docs_search` call then returned results at that revision. This verifies
those public endpoint operations, not the app workflow or support for the latest
protocol. Don't describe the endpoint as 2026-07-28-compatible from this evidence.

Opening the endpoint in a browser isn't an MCP test. The Learn documentation
notes that browser access may return HTTP 405. A failed connection also isn't a
reason to disable TLS verification or add credentials to this public endpoint.

## Step 3: Connect your own stdio server

Use the [Python calculator](../../03-GettingStarted/samples/python/README.md).
It exposes `add`, `subtract`, `multiply`, and `divide`, and needs no API key
or database.

1. In the sample directory, use your virtual environment's Python to run
   `test_calculator.py`. Resolve dependency or test failures before adding it
   to the app. A successful function test alone isn't an app connection test.
2. In **Customize** > **MCP**, add a custom server with the following settings.
   Exact field names depend on the app version; the older screenshot below
   calls the stdio transport **Local**.

   | Setting | Value |
   | --- | --- |
   | Name | `Calculator` |
   | Transport | stdio (Local), not HTTP or legacy SSE |
   | Command | Absolute path to your virtual environment's Python executable |
   | Arguments | Absolute path to `mcp_calculator_server.py`, as one argument |
   | Environment variables | None required by this sample |

   For example, on Windows the command might be
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\.venv\Scripts\python.exe`
   and the script argument might be
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\mcp_calculator_server.py`.
   Replace both with your actual paths. If a path contains spaces, keep the
   executable separate from its arguments and preserve the script as one
   argument using the form's argument-entry rules.

   ![Screenshot of an older custom-server form showing Local transport, command, arguments, and environment variables.](./assets/config-stdio.png)

   The screenshot's filesystem-server placeholders aren't values for this
   calculator exercise. The host starts the stdio process; don't start a
   separate HTTP listener or enter a URL. Outside Windows, select your virtual
   environment's Python executable for that operating system.

3. Save the configuration and inspect the server status and exposed tools.
4. In a chat where the server is available, submit:

   ```text
   Use the Calculator server's add tool with a=5 and b=3.
   Show the tool result, not a mental calculation.
   ```

5. Confirm that the `add` invocation actually ran with those arguments and
   returned `8`. Optionally repeat with `divide`, using `a=10` and `b=0`, to
   inspect the tool error rather than interpreting it as a valid result.

For stdio, stdout carries MCP messages. Send server diagnostics to stderr, not
stdout. A process waiting for MCP input in a terminal doesn't prove failure or
success; use an MCP client to check discovery, listing, and invocation.

**UNVERIFIED:** the app-to-calculator connection and its error presentation
weren't exercised here. The standalone sample and protocol checks described
below don't establish what revision your installed app will use.

## Step 4: Configure authentication and environment variables

For an HTTP server that requires authentication, follow its provider's
instructions. Prefer the host's supported OAuth sign-in flow when the provider
requires OAuth. An OAuth client ID identifies a client; it isn't an access
token and entering it alone doesn't complete authorization.

If a provider explicitly requires an API-key header, enter it only in the
intended server configuration and confirm how the host stores it. Don't paste
tokens into prompts, screenshots, source code, or shared configuration. Use
HTTPS for remote endpoints; keep any development HTTP listener bound to
loopback on the machine running the client.

![Screenshot of an older HTTP-server form showing URL, headers, and an optional OAuth client ID field.](./assets/config-http.png)

This older form illustrates transport-specific fields, not verified support
for every provider's OAuth flow. **UNVERIFIED:** credential storage, OAuth
registration, token refresh, and authenticated server connections weren't
tested in this lesson.

For stdio, supply required environment variables to the child process rather
than putting secrets in its command arguments. Don't assume arbitrary variables
from an interactive shell are inherited. The calculator needs none. Review a
server's permissions even when no credentials are required.

## Check protocol compatibility separately

The [MCP 2026-07-28 specification](https://modelcontextprotocol.io/specification/2026-07-28/)
is the baseline, not a blanket claim about every host and external service.

- [Versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning):
  each modern request carries protocol metadata; there is no `initialize`
  handshake. Servers implement `server/discover`, which clients may use to
  learn supported versions and capabilities.
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http):
  requests use POST, version and method headers, and matching request metadata.
  `tools/call` also requires `Mcp-Name`. Protocol sessions and the old GET SSE
  stream are removed. A request's response may still be an SSE stream.
- [stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio):
  a local child process communicates over stdin and stdout. Selecting stdio
  doesn't by itself select the modern protocol.

The legacy **SSE** transport option isn't the same as an SSE response to a
Streamable HTTP request. Use it only when intentionally connecting a legacy
service with a compatible client. Record any legacy connection as legacy,
not as evidence of modern compatibility.

Validation on December 3, 2026 used CPython 3.13.17 and Python `mcp` 2.3.0
in an isolated environment. The referenced calculator's function and protocol
tests passed, including modern discovery and legacy initialization. These are
supplemented by raw stdio requests carrying `2026-07-28` metadata: discovery,
tool listing, `add(5, 3)` returning `8`, and `divide(10, 0)` returning a tool
error all passed. These are sample-level checks, not a complete protocol
conformance audit or app UI test.
When reporting your own result, record the host build, server version, transport,
observed protocol revision, tool arguments, result or error, and any untested
behavior. SDK versions and a green connection indicator aren't wire evidence.

## Summary

You've learned how to configure a hosted HTTP server and a local stdio server,
then distinguish a real tool invocation from an unverified answer. Keep
authentication, tool permissions, and protocol compatibility as separate checks
when connecting your own services.

## Additional resources

- [Customize the GitHub Copilot app](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app)
- [App repository configuration reference](https://docs.github.com/en/copilot/reference/github-copilot-app-reference/repository-configuration)
  Uses `.github/github-app.yml` for app repository settings; don't assume it is
  an MCP server configuration schema.
- [Microsoft Learn MCP Server](https://learn.microsoft.com/en-us/training/support/mcp)
- [MCP community communication channels](https://modelcontextprotocol.io/community/communication)
- [Sample issue tracker](https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail/issues)
  Report problems with the retail reference implementation.
