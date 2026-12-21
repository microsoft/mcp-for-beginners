# Debugging wit MCP Inspector

Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Beginner. **Estimated time to plan:** 30–45 minutes, no include setup.
**Wetin you need know first:** [Your first server](../01-first-server/README.md) and
[Streamable HTTP](../06-http-streaming/README.md).

**Journey:** [Previous: Streamable HTTP](../06-http-streaming/README.md) |
[Next: MCP security](../../02-Security/README.md).

> [!NOTE]
> Network examples for dis guide dey use **Streamable HTTP** transport
> (`--transport http`) and the server `/mcp` endpoint. Dem don deprecate the old HTTP+SSE
> transport (`/sse` endpoint) for MCP spec `2025-03-26`; use
> `--transport sse` am only to test legacy servers wey never migrate yet.

The **MCP Inspector** na important debugging tool wey allow you test and troubleshoot your MCP servers interactively without needing full AI host application. Think of am as "Postman for MCP" - e get visual interface to send requests, see responses, and understand how your server dey behave.

## Wetin you go learn

Connect Inspector to server, check im tools and responses, and use error
details to troubleshoot request.

## Why Use MCP Inspector?

When you dey build MCP servers, you go often face these challenges:

- **"My server even dey run?"** - Inspector dey show connection status
- **"My tools register well?"** - Inspector dey list all available tools
- **"Wetin be the response format?"** - Inspector dey show full JSON responses
- **"Why dis tool no dey work?"** - Inspector dey show detailed error messages

## Wetin You Need First

- Node.js 26.14.0 LTS (to use for command-line checks)
- npm (wey dey come with Node.js)
- MCP server wey you fit test (see [Module 3.1 - First Server](../01-first-server/README.md))

## Installation

Inspector 2.17.0 get [upstream security advisory](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
Use the patched 2.18.0 release instead.

You need Inspector 2.18.0 dey available from your npm registry for these commands to work.
If the registry no fit find dat version, use the
[source-build instructions](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
as CLI-only option instead of using older version.

### Option 1: Run wit npx (Recommended for Quick Testing)

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

### Option 2: Install Globally

```bash
npm install -g @modelcontextprotocol/inspector@2.18.0
mcp-inspector
```

### Option 3: Add to Your Project

```bash
cd your-mcp-server-project
npm install --save-dev @modelcontextprotocol/inspector@2.18.0
```

Add to `package.json`:
```json
{
  "scripts": {
    "inspector": "mcp-inspector"
  }
}
```

---

## Connecting to Your Server

Choose protocol era **modern** for the UI. CLI commands must include
`--protocol-era modern`; an ad-hoc target fit use legacy by default.
The source-build option above na for CLI, no be web UI.

For complete local example, follow the
[TypeScript first-server guide](../01-first-server/solution/typescript/README.md):
install and build am, then use im Inspector CLI command to list the `add`
tool. The commands below use placeholder server paths; replace dem wit paths
for your own server.

### stdio Servers (Local Process)

For servers wey dey communicate through standard input/output:

Inspector dey start the server wit minimal environment, so e no dey forward shell variables
automatically. Use `-e` only for values wey no sensitive.
For servers wey need credentials, use secure credential method
wey fit your environment, instead of putting secrets for arguments.

```bash
# Python server
npx @modelcontextprotocol/inspector@2.18.0 python -m your_server_module

# Node.js server
npx @modelcontextprotocol/inspector@2.18.0 node ./build/index.js

# With a non-sensitive environment variable for the server (-e is repeatable)
npx @modelcontextprotocol/inspector@2.18.0 -e LOG_LEVEL=info python server.py
```

Process listings and shell history fit show command arguments. No
put real credentials for command line.

### Streamable HTTP Servers (Network)

For servers wey dey run as HTTP services:

1. Start your server first:
   ```bash
   python server.py  # Streamable HTTP endpoint at http://localhost:8080/mcp
   ```

2. Launch Inspector and connect:
   ```bash
   # Streamable HTTP server
   npx @modelcontextprotocol/inspector@2.18.0 --transport http --server-url http://localhost:8080/mcp

   # Legacy HTTP+SSE server (only exposes /sse)
   npx @modelcontextprotocol/inspector@2.18.0 --transport sse --server-url http://localhost:8080/sse
   ```

---

## Inspector Interface Overview

The conceptual diagram below show how Inspector session dey work; e no be
exact screenshot of the current UI:

```
┌─────────────────────────────────────────────────────────────┐
│  MCP Inspector                              [Connected ✅]   │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐         │
│  │   🔧 Tools  │  │ 📄 Resources│  │ 💬 Prompts  │         │
│  │    (3)      │  │    (2)      │  │    (1)      │         │
│  └─────────────┘  └─────────────┘  └─────────────┘         │
│                                                             │
│  ┌───────────────────────────────────────────────────────┐ │
│  │  📋 Message Log (example ordering)                    │ │
│  │  ─────────────────────────────────────────────────── │ │
│  │  → server/discover                                    │ │
│  │  ← supported versions and capabilities                │ │
│  │  → tools/list                                         │ │
│  │  ← tools (3 tools)                                    │ │
│  └───────────────────────────────────────────────────────┘ │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## Testing Tools

### Listing Available Tools

Input schema dey describe the parameters wey tool dey accept.

1. Click the **Tools** tab
2. Inspector go call automatically `tools/list`
3. You go see all registered tools, including:
   - Tool name
   - Description
   - Input schema (parameters)

### Invoking a Tool

1. Choose tool from the list
2. Fill the required parameters for the form
3. Click **Run Tool**
4. See the response for the results panel

**Example: Testing calculator tool**

Na example result; the exact text depend on the server.

```
Tool: add
Parameters:
  a: 25
  b: 17

Response:
{
  "content": [
    {
      "type": "text",
      "text": "42"
    }
  ]
}
```

### Debugging Tool Errors

When tool no work, Inspector dey show:

The one below na example protocol error. Some tool failures instead
return tool result wit `isError: true`.

```
Error Response:
{
  "error": {
    "code": -32602,
    "message": "Invalid params: 'b' is required"
  }
}
```

Common error codes:
| Code | Meaning |
|------|---------|
| -32700 | Parse error (invalid JSON) |
| -32600 | Invalid request |
| -32601 | Method not found |
| -32602 | Invalid params |
| -32603 | Internal error |

---

## Testing Resources

### Listing Resources

URI dey identify resource; im MIME type dey describe the kind of content wey e
dey return, like `application/json`.

1. Click the **Resources** tab
2. Inspector dey call `resources/list`
3. You go see:
   - Resource URIs
   - Names and descriptions
   - MIME types

### Reading a Resource

1. Choose resource
2. Click **Read Resource**
3. See the content wey e return

**Example output:** Your server resource and content go different.

```
Resource: file:///config/settings.json
Content-Type: application/json

{
  "config": {
    "debug": true,
    "maxConnections": 10
  }
}
```

---

## Testing Prompts

### Listing Prompts

1. Click the **Prompts** tab
2. Inspector dey call `prompts/list`
3. See available prompt templates

### Getting a Prompt

1. Choose prompt
2. Fill any required arguments
3. Click **Get Prompt**
4. See the rendered prompt messages

---

## Message Log Analysis

The message log dey show MCP protocol messages. `2026-07-28` no get
`initialize` handshake, and no request need to come first. Every server MUST
implement `server/discover`; client MAY call am, or MAY send ordinary
request first, because every request carry im own version and capabilities
inside `_meta`.

The two transcripts below na **examples of two valid orderings**, no be rule
wey Inspector or any other client dey follow. Dem short: dem leave out
required request metadata and content so e go easy to read. Use the complete
[manual HTTP example](../08-testing/README.md#manual-testing) for raw requests.

**Example A: dis client dey discover first.**

```
14:32:01 → {"jsonrpc":"2.0","id":1,"method":"server/discover",...}
14:32:01 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","supportedVersions":["2026-07-28"],...}}
14:32:02 → {"jsonrpc":"2.0","id":2,"method":"tools/list",...}
14:32:02 ← {"jsonrpc":"2.0","id":2,"result":{"resultType":"complete","tools":[...],...}}
14:32:05 → {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add",...}}
14:32:05 ← {"jsonrpc":"2.0","id":3,"result":{"resultType":"complete","content":[...]}}
```

**Example B: dis client dey skip discovery.** `tools/list` na the first modern
request, and e work:

```text
14:40:10 → {"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
14:40:10 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","tools":[...]}}
```

The `first-request-without-discovery` step for the shared
[3.17 wire transcript](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) dey check
Example B against real server. Run am with
`python 03-GettingStarted/17-stateless-core/test_transcript.py -- python 03-GettingStarted/17-stateless-core/solution/python/server.py`.

### Wetin to Look For

- **Request/Response pairs**: Every `→` suppose get matching `←`
- **Error messages**: Look for `"error"` for responses
- **Timing**: Long gaps fit mean performance problems
- **Protocol version**: Every request `_meta` dey declare version from the server `supportedVersions`; version wey no support go return error `-32022`

---

## VS Code Integration

You fit run Inspector direct from VS Code:

### Using launch.json

Open the built [TypeScript first-server sample](../01-first-server/solution/typescript/README.md)
as VS Code workspace. The configurations below dey use im
`build/index.js`; build the sample first.

First, generate fresh random `MCP_INSPECTOR_API_TOKEN` inside the environment
wey dey start VS Code. For example, for shell wey Node.js dey available:

```sh
export MCP_INSPECTOR_API_TOKEN="$(node -e 'console.log(require("crypto").randomBytes(32).toString("hex"))')"
```

Start VS Code from dat environment so im tasks and launch configuration
go inherit the same value. No share the token.

Add to `.vscode/launch.json`:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Debug with MCP Inspector",
      "type": "node",
      "request": "launch",
      "runtimeExecutable": "npx",
      "runtimeArgs": [
        "@modelcontextprotocol/inspector@2.18.0",
        "node",
        "${workspaceFolder}/build/index.js"
      ],
      "console": "integratedTerminal"
    },
    {
      "name": "Open MCP Inspector",
      "type": "chrome",
      "request": "launch",
      "url": "http://localhost:6274/?MCP_INSPECTOR_API_TOKEN=${env:MCP_INSPECTOR_API_TOKEN}",
      "preLaunchTask": "Start MCP Inspector"
    }
  ]
}
```

### Using Tasks

Add to `.vscode/tasks.json`:

```json
{
  "version": "2.0.0",
  "tasks": [
    {
      "label": "Start MCP Inspector",
      "type": "shell",
      "command": "npx @modelcontextprotocol/inspector@2.18.0 node ${workspaceFolder}/build/index.js",
      "options": {
        "env": {
          "MCP_INSPECTOR_API_TOKEN": "${env:MCP_INSPECTOR_API_TOKEN}",
          "MCP_AUTO_OPEN_ENABLED": "false"
        }
      },
      "isBackground": true,
      "problemMatcher": {
        "pattern": {
          "regexp": "^$"
        },
        "background": {
          "activeOnStart": true,
          "beginsPattern": "Starting MCP inspector",
          "endsPattern": "is up and running"
        }
      }
    }
  ]
}
```

The task and browser dey use the same token from environment. The task dey turn
off Inspector own browser window; im `endsPattern` dey wait for the web
service ready message. Keep the token and local URL private.

---

## Common Debugging Scenarios

### Scenario 1: Server No Connect

**Symptoms:** Inspector dey show "Disconnected" or hang for "Connecting..."

**Checklist:**
1. ✅ The server command correct?
2. ✅ You don install all dependencies?
3. ✅ The server path absolute or relative to current directory?
4. ✅ You set the required environment variables?

**Debug steps:**
```bash
# Test server manually first
python -c "import your_server_module; print('OK')"

# Start the server and check for import errors; stop it with Ctrl+C
python -m your_server_module

# Verify MCP SDK is installed
pip show mcp
```

### Scenario 2: Tools No Show

**Symptoms:** Tools tab dey show empty list

**Possible causes:**
1. Tools no register during server initialization
2. Server crash after e start
3. `tools/list` handler dey return empty array

**Debug steps:**
1. Check message log for `tools/list` response
2. Add logging to your tool registration code
3. Make sure `@mcp.tool()` decorators dey present (Python)

### Scenario 3: Tool Return Error

**Symptoms:** Tool call dey return error response

**Debug approach:**
1. Read the error message well
2. Check say parameter types match schema
3. Add try/catch wit detailed error messages
4. Check server logs for stack traces

**Example of better error handling:**

```python
from mcp.server.mcpserver.exceptions import ToolError

@mcp.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b
```

### Scenario 4: Resource Content Empty

**Symptoms:** Resource return, but content dey empty or null

**Checklist:**
1. ✅ File path or URI correct
2. ✅ Server get permission to read the resource
3. ✅ Resource content dey return well

---

## Advanced Inspector Features

### Custom Headers (HTTP and SSE)

These commands dey use placeholder token. No pass real credentials for the
command line, where other processes or shell history fit expose dem.

```bash
# Web UI, preconfigured for an SSE server
npx @modelcontextprotocol/inspector@2.18.0 \
  --transport sse \
  --server-url http://localhost:8080/sse \
  --header "Authorization: Bearer your-token"

# CLI mode against a Streamable HTTP server
npx @modelcontextprotocol/inspector@2.18.0 --cli http://localhost:8080/mcp \
  --transport http \
  --header "Authorization: Bearer your-token" \
  --protocol-era modern \
  --method tools/list
```

### Stack Traces for Inspector Errors

```bash
MCP_DEBUG=1 npx @modelcontextprotocol/inspector@2.18.0 python server.py
```

`MCP_DEBUG` (or `DEBUG`) dey make Inspector print full stack traces when e fail. To see wetin your server dey do, check im stderr output, wey Inspector dey show for web UI, and the messages for history panel.

### Recording Sessions

Inspector fit export message logs so you fit analyze dem later:
1. Click **Export Log** for the message panel
2. Save the JSON file
3. Before you share am, remove credentials, tokens, personal data, and other
   sensitive information from the log.

---

## Best Practices

1. **Test early and often** - Use Inspector as you dey develop, no be only when wahala start
2. **Start simple** - Test basic connectivity before complex tool calls
3. **Check the schema** - Plenty errors dey come from parameter type mismatch
4. **Read error messages** - MCP errors dey usually explain themselves
5. **Keep Inspector open** - E dey help catch problems as you dey develop

---

## Summary

Inspector dey help you discover and call server features and investigate
responses. Use modern protocol mode for the examples for dis lesson.

## Check wetin you understand

1. Wetin Inspector dey show when you list tools?
2. If local tool call work, e prove say remote deployment secure?

The tool list dey describe the tools wey the server get. Successful call dey help
check how e dey behave, but e no prove say remote deployment secure.

## Wetin Next

Continue go [MCP security](../../02-Security/README.md). Then go through
[simple authentication](../11-simple-auth/README.md),
[OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md), and
[Microsoft Entra security](../../05-AdvancedTopics/mcp-security-entra/README.md).
After dat, return to [testing](../08-testing/README.md) and
[deployment](../09-deployment/README.md).

---

## Additional Resources

- [MCP Inspector GitHub Repository](https://github.com/modelcontextprotocol/inspector)
- [MCP Specification - Protocol Messages](https://modelcontextprotocol.io/specification/2026-07-28/)
- [JSON-RPC 2.0 Specification](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->