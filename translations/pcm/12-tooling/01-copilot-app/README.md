# How to use MCP servers for GitHub Copilot app

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Previous:** [Module 12 overview](../README.md)

**Level:** Intermediate. **Time:** 45–90 minutes, no include installation,
dependency downloads, and cloud provisioning.

Connect documentation server and local calculator to di
[GitHub Copilot app](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
Di app na di **host**: wey im MCP client dey connect to each server and make some
tools dey available to di agent. One **tool** na operation wey server dey offer, like
to add two numbers. Prompt by itself no prove say tool run; check di
tool call and wetin e return.

Di exercises dey use two ways to communicate, wey dem dey call **transports**. HTTP dey connect
to network endpoint, or URL. For **stdio**, di app dey start local server
process and exchange messages through im standard input and output.

## Wetin you go learn

- Find and manage MCP servers for di app.
- Connect hosted documentation server and check wetin im tools return.
- Register local stdio server with executable and arguments.
- Know di difference between transport settings, authentication, and protocol compatibility.

## Before you start

You need di [GitHub Copilot app](https://docs.github.com/en/copilot/get-started/quickstart-copilot-app),
account wey you don sign into and get permission to use am, plus permission to add MCP servers.
Di Microsoft Learn exercise need internet access. Di calculator exercise
need local session, clone of dis repository, and CPython 3.13.17.
You no need cloud resources or API keys.

For di local exercise, create virtual environment and install di
[calculator sample dependencies](../../03-GettingStarted/samples/python/README.md).
Di app fit no inherit di environment wey you activate for terminal or di working
directory, so write down di full paths to im Python executable and
`mcp_calculator_server.py`.

Di steps follow di [app customization instructions](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
Screenshots show older layout. Nobody don test di current app interface or how e connect
to these servers here, so labels and prompts fit different.
If organization policy block you, ask your administrator.

## Step 1: Find di MCP controls

1. For di app sidebar, select **Customize**, then **MCP**.
2. Browse di servers wey dey available or choose option to add custom server.
3. To manage server wey don already install, open **Installed**.

According to di official instructions, MCP servers wey repository or CLI configure fit also dey available for di app,
Check di configuration scope before
you change am: personal installation and server wey repository define no be di
same setting. No copy VS Code settings enter di app or assume say every client
dey use di same configuration schema.

Check di server publisher, source, access wey e request, and launch command
before installation. Local server dey run code for di machine wey launch am.
Enable only tools wey you need for di exercise and check tool permissions before
you allow them run. No assume say adding server give am unrestricted access
or say every app version need restart; check im status and any reload
instructions.

## Step 2: Connect Microsoft Learn

Di [Microsoft Learn MCP Server](https://learn.microsoft.com/en-us/training/support/mcp)
dey search official documentation and retrieve articles and code samples. Im
published endpoint dey use Streamable HTTP and no need authentication.
Streamable HTTP fit return response as stream of events. Server-sent events
(SSE) na di format wey dem dey use for dis kind stream; di older SSE transport na
different option.

1. For **Customize** > **MCP**, search for Microsoft Learn. If e dey list, select
   am and check di installation prompts. If e no dey list, add custom
   server with these values:

   | Setting | Value |
   | --- | --- |
   | Name | `Microsoft Learn` |
   | Transport | HTTP (Streamable HTTP), no be di old SSE transport |
   | URL | `https://learn.microsoft.com/api/mcp` |
   | Authentication | None; no add credentials |

2. Confirm di endpoint and finish installation. For **Installed**, check
   di connection status and any error wey e report.
3. For chat wey get access to di server, send dis:

   ```text
   Use Microsoft Learn's microsoft_docs_search tool to find the current
   guidance for Azure Blob Storage retries with the .NET SDK.
   Include the documentation links returned by the tool.
   ```

4. Check di tool invocation, im arguments, and di documentation
   links wey e return. If model answer without tool result, e no prove say
   dis connection work. If tool no dey available, check server status,
   policy restrictions, and errors; no treat di answer as success.

Di endpoint don return results with di old `2025-03-26` revision.
Dem never confirm say e support `2026-07-28` ; successful search
no show which revision your app use.

To open di endpoint for browser no be MCP test. Di Learn documentation
say browser access fit return HTTP 405. Connection failure no mean say you should
disable TLS verification or add credentials to dis public endpoint.

## Step 3: Connect your own stdio server

Use di [Python calculator](../../03-GettingStarted/samples/python/README.md).
E dey provide `add`, `subtract`, `multiply`, and `divide`, and e no need API key
or database.

1. For terminal, change directory go `03-GettingStarted/samples/python` inside your clone,
   activate di virtual environment wey di sample README describe, then run:

   ```powershell
   python -m pip install pytest==9.2.0
   python -m pytest -q test_calculator.py
   ```

   Di same commands dey work for macOS and Linux after you activate di environment.
   You suppose see `1 passed`. Di test dey start calculator with Python `-u` option
   for unbuffered output. E dey test di calculator through stdio, no be im connection
   to di app. Fix any dependency or test failure before you continue.
2. For **Customize** > **MCP**, add custom server with these settings.
   Exact field names depend on di app version; di older screenshot below
   dey call di stdio transport **Local**.

   | Setting | Value |
   | --- | --- |
   | Name | `Calculator` |
   | Transport | stdio (Local), no be HTTP or old SSE |
   | Command | Full path to Python executable wey dey inside your virtual environment |
   | Arguments | `-u`, then full path to `mcp_calculator_server.py`, as two arguments |
   | Environment variables | Dis sample no need any |

   For example, for Windows di command fit be
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\.venv\Scripts\python.exe`
   and di script argument fit be
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\mcp_calculator_server.py`.
   Change both to your real paths. If path get spaces, keep di
   executable separate from im arguments. Enter `-u` before di script path,
   and keep di script path as one argument, using di form's argument-entry
   rules. Dis one configure di app server process separate from di test.

   ![Screenshot of older custom-server form wey show Local transport, command, arguments, and environment variables.](../../../../translated_images/pcm/config-stdio.7f605ca4d41a23a1.webp)

   Di filesystem-server placeholders wey dey for di screenshot no be values for dis
   calculator exercise. Di host dey start di stdio process; no start
   separate HTTP listener or enter URL. If you no dey use Windows, choose your virtual
   environment Python executable for dat operating system.

3. Save di configuration and check di server status and tools wey e expose.
4. For chat wey get access to di server, send dis:

   ```text
   Use the Calculator server's add tool with a=5 and b=3.
   Show the tool result, not a mental calculation.
   ```

5. Confirm say di `add` invocation really run with those arguments and
   return `8`. If you like, do am again with `divide`, using `a=10` and `b=0`, to
   check di tool error instead of thinking say e be correct result.

For stdio, stdout carry MCP messages. Server diagnostics suppose go stderr
instead. If process dey wait for MCP input for terminal, e no prove say e don fail or
work; use MCP client to check discovery, listing, and invocation.

Dem never test di app-to-calculator connection or how e show errors here.
Di standalone test no show which revision your
installed app go use.

## Step 4: Set up authentication and environment variables

For HTTP server wey need authentication, follow im provider instructions.
If provider need OAuth, use di host-supported OAuth sign-in flow when possible.
OAuth na protocol wey dey give limited access to service. An OAuth
client ID dey identify client; e no be access
token, and entering am alone no complete authorization.

If provider clearly need API-key header, enter am only for di
correct server configuration and confirm how di host dey store am. No paste
tokens inside prompts, screenshots, source code, or shared configuration. Use
HTTPS for remote endpoints; make any development HTTP listener stay bound to
loopback for di machine wey dey run di client.

![Screenshot of older HTTP-server form wey show URL, headers, and optional OAuth client ID field.](../../../../translated_images/pcm/config-http.b30537274d2c549a.webp)

Dis old form dey show fields wey depend on transport; e no confirm say
every provider OAuth flow dey supported. Dem never test credential storage, OAuth registration,
token refresh, or authenticated connections here.

For stdio, give di child process any environment variables wey e need
instead of putting secrets inside im command arguments. No assume say e go inherit any
variables from interactive shell. Di calculator no need secrets.
Check server permissions even when credentials no dey needed.

## Check protocol compatibility separately

Di [MCP 2026-07-28 specification](https://modelcontextprotocol.io/specification/2026-07-28/)
na di baseline; e no mean say every host and external service dey supported.

- [Versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning):
  every modern request dey carry protocol metadata; no `initialize`
  handshake dey. Servers dey implement `server/discover`, wey clients fit use to
  learn di versions and capabilities wey dem support.
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http):
  requests dey use POST, version and method headers, and matching request metadata.
  `tools/call` also need `Mcp-Name`. Protocol sessions and di old GET SSE
  stream don comot. Response to request fit still be SSE stream.
- [stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio):
  local child process dey communicate through stdin and stdout. If you select stdio,
  e no automatically select di modern protocol.

Di old **SSE** transport option no be di same thing as SSE response to
Streamable HTTP request. Use am only if you purposely dey connect legacy
service with client wey fit work with am. Record any legacy connection as legacy,
no be evidence say e dey compatible with modern protocol.

Di calculator standalone test dey check modern discovery and calls; e no
prove which revision di app select. For your own connection, write down di host
build, server version, transport, protocol revision wey you observe, tool arguments,
and result or error. SDK versions and green connection indicator no be proof of wetin happen on di wire.
evidence.

## How to fix common problems

| Problem | Wetin to check |
| --- | --- |
| Microsoft Learn no dey list | Add am as custom HTTP server with di URL above; check your organization policy and network access. |
| Calculator no go start | Check di full Python and script paths, confirm say you select stdio transport, and check say you install di dependencies inside dat Python environment. Run pytest command again. |
| Calculator test dey time out on `server/discover` | Check your Python and SDK versions and run di test again. Di test dey start server with `-u`; if e still fail, write down di error instead of assuming say connection dey work. |
| Di app connection to calculator dey time out | Check say `-u` dey come before di script path inside di app server arguments. If connection still fail, check di server status and error. |
| Tool no dey available for chat | Check server status and tools wey you enable for **Installed**, then check any permission prompt or error. Confirm say chat dey use environment wey server dey available in. |
| Response no get tool call | Ask clearly for di tool by name and check di invocation. No treat answer wey tool no help with as successful connection. |
| Division by zero dey return error | Dis na wetin suppose happen: di sample no accept zero as divisor. Try nonzero divisor to get correct result. |

No disable TLS verification or share credentials to work around error.

## Summary

You don learn how to configure hosted HTTP server and local stdio server,
then tell di difference between real tool invocation and answer wey nobody verify. Keep
authentication, tool permissions, and protocol compatibility as separate checks
when you dey connect your own services.

As final check, explain why successful `add` result no prove say di app
use `2026-07-28`: compatible legacy connection fit give di same result.
When you finish, disable or remove calculator server for **Customize** >
**Installed** if you no need am again.

Go back to di [module overview](../README.md#finish-the-journey) to choose
next project or share wetin you learn.

## More resources

- [Customize di GitHub Copilot app](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app)
- [App repository configuration reference](https://docs.github.com/en/copilot/reference/github-copilot-app-reference/repository-configuration)
  E dey use `.github/github-app.yml` for app repository settings; no assume say na
  MCP server configuration schema.
- [Microsoft Learn MCP Server](https://learn.microsoft.com/en-us/training/support/mcp)
- [MCP community communication channels](https://modelcontextprotocol.io/community/communication)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->