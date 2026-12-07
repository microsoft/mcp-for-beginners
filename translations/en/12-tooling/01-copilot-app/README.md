# Using MCP servers in the GitHub Copilot app

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Previous:** [Module 12 overview](../README.md)

**Level:** Intermediate. **Time:** 45–90 minutes, excluding installation,
dependency downloads, and cloud provisioning.

Connect a documentation server and a local calculator to the
[GitHub Copilot app](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
The app is the **host**: its MCP client connects to each server and makes selected
tools available to the agent. A **tool** is an operation a server offers, such
as adding two numbers. A prompt alone doesn't prove a tool ran; inspect the
tool call and its result.

The exercises use two ways to communicate, called **transports**. HTTP connects
to a network endpoint, or URL. With **stdio**, the app starts a local server
process and exchanges messages through its standard input and output.

## Learning objectives

- Find and manage MCP servers in the app.
- Connect a hosted documentation server and check its tool results.
- Register a local stdio server with an executable and arguments.
- Distinguish transport settings, authentication, and protocol compatibility.

## Before you start

You need the [GitHub Copilot app](https://docs.github.com/en/copilot/get-started/quickstart-copilot-app),
a signed-in account permitted to use it, and permission to add MCP servers.
The Microsoft Learn exercise needs internet access. The calculator exercise
needs a local session, a clone of this repository, and CPython 3.13.17.
Cloud resources and API keys aren't needed.

For the local exercise, create a virtual environment and install the
[calculator sample's dependencies](../../03-GettingStarted/samples/python/README.md).
The app might not inherit your terminal's activated environment or working
directory, so record the absolute paths to its Python executable and to
`mcp_calculator_server.py`.

The steps follow the [app customization instructions](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
Screenshots show an older layout. The current app interface and its connection
to these servers haven't been tested here, so labels and prompts may differ.
If you're blocked by organization policy, ask your administrator.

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
Streamable HTTP can return a response as a stream of events. Server-sent events
(SSE) is the format used for such a stream; the older SSE transport is a
separate option.

1. In **Customize** > **MCP**, search for Microsoft Learn. If it's listed, select
   it and review the installation prompts. If it isn't listed, add a custom
   server using these values:

   | Setting | Value |
   | --- | --- |
   | Name | `Microsoft Learn` |
   | Transport | HTTP (Streamable HTTP), not the legacy SSE transport |
   | URL | `https://learn.microsoft.com/api/mcp` |
   | Authentication | None; don't add credentials |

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

The endpoint has returned results using the legacy `2025-03-26` revision.
Its support for `2026-07-28` hasn't been established; a successful search
doesn't establish which revision your app used.

Opening the endpoint in a browser isn't an MCP test. The Learn documentation
notes that browser access may return HTTP 405. A failed connection also isn't a
reason to disable TLS verification or add credentials to this public endpoint.

## Step 3: Connect your own stdio server

Use the [Python calculator](../../03-GettingStarted/samples/python/README.md).
It exposes `add`, `subtract`, `multiply`, and `divide`, and needs no API key
or database.

1. In a terminal, change to `03-GettingStarted/samples/python` in your clone,
   activate the virtual environment described in the sample README, and run:

   ```powershell
   python -m pip install pytest==9.2.0
   python -m pytest -q test_calculator.py
   ```

   The same commands work on macOS and Linux after activating the environment.
   Expect `1 passed`. The test starts the calculator with Python's `-u` option
   for unbuffered output. It checks the calculator over stdio, not its connection
   to the app. Resolve any dependency or test failures before continuing.
2. In **Customize** > **MCP**, add a custom server with the following settings.
   Exact field names depend on the app version; the older screenshot below
   calls the stdio transport **Local**.

   | Setting | Value |
   | --- | --- |
   | Name | `Calculator` |
   | Transport | stdio (Local), not HTTP or legacy SSE |
   | Command | Absolute path to your virtual environment's Python executable |
   | Arguments | `-u`, then the absolute path to `mcp_calculator_server.py`, as two arguments |
   | Environment variables | None required by this sample |

   For example, on Windows the command might be
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\.venv\Scripts\python.exe`
   and the script argument might be
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\mcp_calculator_server.py`.
   Replace both with your actual paths. If a path contains spaces, keep the
   executable separate from its arguments. Enter `-u` before the script path,
   and preserve the script path as one argument using the form's argument-entry
   rules. This configures the app's server process separately from the test.

   ![Screenshot of an older custom-server form showing Local transport, command, arguments, and environment variables.](../../../../translated_images/en/config-stdio.7f605ca4d41a23a1.webp)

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

For stdio, stdout carries MCP messages. Server diagnostics belong on stderr
instead. A process waiting for MCP input in a terminal doesn't prove failure or
success; use an MCP client to check discovery, listing, and invocation.

The app-to-calculator connection and its error presentation haven't been
tested here. The standalone test doesn't establish what revision your
installed app will use.

## Step 4: Configure authentication and environment variables

For an HTTP server that requires authentication, follow its provider's
instructions. Prefer the host's supported OAuth sign-in flow when the provider
requires OAuth, a protocol for granting limited access to a service. An OAuth
client ID identifies a client; it isn't an access
token and entering it alone doesn't complete authorization.

If a provider explicitly requires an API-key header, enter it only in the
intended server configuration and confirm how the host stores it. Don't paste
tokens into prompts, screenshots, source code, or shared configuration. Use
HTTPS for remote endpoints; keep any development HTTP listener bound to
loopback on the machine running the client.

![Screenshot of an older HTTP-server form showing URL, headers, and an optional OAuth client ID field.](../../../../translated_images/en/config-http.b30537274d2c549a.webp)

This older form illustrates transport-specific fields, not verified support
for every provider's OAuth flow. Credential storage, OAuth registration,
token refresh, and authenticated connections haven't been tested here.

For stdio, supply required environment variables to the child process rather
than putting secrets in its command arguments. Don't assume arbitrary variables
from an interactive shell are inherited. The calculator requires no secrets.
Review a server's permissions even when no credentials are required.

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

The calculator's standalone test checks modern discovery and calls; it doesn't
prove which revision the app selected. For your own connection, record the host
build, server version, transport, observed protocol revision, tool arguments,
and result or error. SDK versions and a green connection indicator aren't wire
evidence.

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| Microsoft Learn isn't listed | Add it as a custom HTTP server using the URL above; check your organization's policy and network access. |
| The calculator won't start | Check the absolute Python and script paths, the selected stdio transport, and whether the dependencies are installed in that Python environment. Run the pytest command again. |
| The calculator test times out on `server/discover` | Check your Python and SDK versions and repeat the test. The test starts the server with `-u`; if it still fails, record the error rather than assuming the connection works. |
| The app's calculator connection times out | Check that `-u` precedes the script path in the app's server arguments. If the connection still fails, inspect the server status and error. |
| The tool isn't available in chat | Check the server status and enabled tools in **Installed**, then review any permission prompt or error. Confirm the chat uses the environment where the server is available. |
| A response has no tool call | Ask explicitly for the named tool and inspect the invocation. Don't treat an unaided answer as a successful connection. |
| Division by zero returns an error | This is expected: the sample rejects a zero divisor. Try a nonzero divisor for a successful result. |

Don't disable TLS verification or share credentials to work around an error.

## Summary

You've learned how to configure a hosted HTTP server and a local stdio server,
then distinguish a real tool invocation from an unverified answer. Keep
authentication, tool permissions, and protocol compatibility as separate checks
when connecting your own services.

As a final check, explain why a successful `add` result doesn't prove the app
used `2026-07-28`: a compatible legacy connection could produce the same result.
When finished, disable or remove the calculator server in **Customize** >
**Installed** if you no longer need it.

Return to the [module overview](../README.md#finish-the-journey) to choose a
next project or share what you learned.

## Additional resources

- [Customize the GitHub Copilot app](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app)
- [App repository configuration reference](https://docs.github.com/en/copilot/reference/github-copilot-app-reference/repository-configuration)
  Uses `.github/github-app.yml` for app repository settings; don't assume it is
  an MCP server configuration schema.
- [Microsoft Learn MCP Server](https://learn.microsoft.com/en-us/training/support/mcp)
- [MCP community communication channels](https://modelcontextprotocol.io/community/communication)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->