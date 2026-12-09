# Debugging with MCP Inspector

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Beginner. **Planning estimate:** 30–45 minutes, excluding setup.
**Prerequisite:** [Your first server](../01-first-server/README.md) and
[Streamable HTTP](../06-http-streaming/README.md).

**Journey:** [Previous: Streamable HTTP](../06-http-streaming/README.md) |
[Next: MCP security](../../02-Security/README.md).

> [!NOTE]
> Network examples in this guide use the **Streamable HTTP** transport
> (`--transport http`) and the server's `/mcp` endpoint. The older HTTP+SSE
> transport (`/sse` endpoint) was deprecated in MCP spec `2025-03-26`; use
> `--transport sse` only to test legacy servers that have not migrated yet.

The **MCP Inspector** is an essential debugging tool that lets you interactively test and troubleshoot your MCP servers without needing a full AI host application. Think of it as "Postman for MCP" - it provides a visual interface to send requests, view responses, and understand how your server behaves.

## What you'll learn

Connect Inspector to a server, inspect its tools and responses, and use error
details to troubleshoot a request.

## Why Use MCP Inspector?

When building MCP servers, you'll often encounter these challenges:

- **"Is my server even running?"** - Inspector shows connection status
- **"Are my tools registered correctly?"** - Inspector lists all available tools
- **"What's the response format?"** - Inspector displays full JSON responses
- **"Why isn't this tool working?"** - Inspector shows detailed error messages

## Prerequisites

- Node.js 26.14.0 LTS (used for command-line checks)
- npm (comes with Node.js)
- An MCP server to test (see [Module 3.1 - First Server](../01-first-server/README.md))

## Installation

These commands require Inspector 2.17.0 to be available from your npm registry.
If the registry can't find that version, use the
[source-build instructions](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
for a CLI-only alternative instead of substituting an older version.

### Option 1: Run with npx (Recommended for Quick Testing)

```bash
npx @modelcontextprotocol/inspector@2.17.0
```

### Option 2: Install Globally

```bash
npm install -g @modelcontextprotocol/inspector@2.17.0
mcp-inspector
```

### Option 3: Add to Your Project

```bash
cd your-mcp-server-project
npm install --save-dev @modelcontextprotocol/inspector@2.17.0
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

Select protocol era **modern** in the UI. CLI commands must include
`--protocol-era modern`; the default for an ad-hoc target can be legacy.
The source-build alternative above covers the CLI, not the web UI.

For a complete local example, follow the
[TypeScript first-server guide](../01-first-server/solution/typescript/README.md):
install and build it, then use its Inspector CLI command to list the `add`
tool. The commands below use placeholder server paths; replace them with paths
for your own server.

### stdio Servers (Local Process)

For servers that communicate via standard input/output:

Inspector starts the server with a minimal environment, so shell variables
aren't automatically forwarded. Use `-e` only for non-sensitive values.
For servers that require credentials, use a secure credential mechanism
appropriate to your environment rather than putting secrets in arguments.

```bash
# Python server
npx @modelcontextprotocol/inspector@2.17.0 python -m your_server_module

# Node.js server
npx @modelcontextprotocol/inspector@2.17.0 node ./build/index.js

# With a non-sensitive environment variable for the server (-e is repeatable)
npx @modelcontextprotocol/inspector@2.17.0 -e LOG_LEVEL=info python server.py
```

Command arguments can appear in process listings and shell history. Don't
put real credentials on the command line.

### Streamable HTTP Servers (Network)

For servers running as HTTP services:

1. Start your server first:
   ```bash
   python server.py  # Streamable HTTP endpoint at http://localhost:8080/mcp
   ```

2. Launch Inspector and connect:
   ```bash
   # Streamable HTTP server
   npx @modelcontextprotocol/inspector@2.17.0 --transport http --server-url http://localhost:8080/mcp

   # Legacy HTTP+SSE server (only exposes /sse)
   npx @modelcontextprotocol/inspector@2.17.0 --transport sse --server-url http://localhost:8080/sse
   ```

---

## Inspector Interface Overview

The following conceptual diagram illustrates an Inspector session; it isn't
an exact screenshot of the current UI:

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

An input schema describes the parameters a tool accepts.

1. Click the **Tools** tab
2. Inspector automatically calls `tools/list`
3. You'll see all registered tools with:
   - Tool name
   - Description
   - Input schema (parameters)

### Invoking a Tool

1. Select a tool from the list
2. Fill in the required parameters in the form
3. Click **Run Tool**
4. View the response in the results panel

**Example: Testing a calculator tool**

This is an illustrative result; the exact text depends on the server.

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

When a tool fails, Inspector shows:

The following is an illustrative protocol error. Some tool failures instead
return a tool result with `isError: true`.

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

A URI identifies a resource; its MIME type describes the kind of content it
returns, such as `application/json`.

1. Click the **Resources** tab
2. Inspector calls `resources/list`
3. You'll see:
   - Resource URIs
   - Names and descriptions
   - MIME types

### Reading a Resource

1. Select a resource
2. Click **Read Resource**
3. View the content returned

**Illustrative output:** Your server's resource and content will differ.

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
2. Inspector calls `prompts/list`
3. View available prompt templates

### Getting a Prompt

1. Select a prompt
2. Fill in any required arguments
3. Click **Get Prompt**
4. See the rendered prompt messages

---

## Message Log Analysis

The message log shows MCP protocol messages. `2026-07-28` has no
`initialize` handshake, and no request has to come first. Every server MUST
implement `server/discover`; a client MAY call it, or MAY send an ordinary
request first, because each request carries its own version and capabilities
in `_meta`.

The two transcripts below are **examples of two valid orderings**, not a rule
that Inspector or any other client follows. They're abbreviated: they omit
mandatory request metadata and content for readability. Use the complete
[manual HTTP example](../08-testing/README.md#manual-testing) for raw requests.

**Example A: this client discovers first.**

```
14:32:01 → {"jsonrpc":"2.0","id":1,"method":"server/discover",...}
14:32:01 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","supportedVersions":["2026-07-28"],...}}
14:32:02 → {"jsonrpc":"2.0","id":2,"method":"tools/list",...}
14:32:02 ← {"jsonrpc":"2.0","id":2,"result":{"resultType":"complete","tools":[...],...}}
14:32:05 → {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add",...}}
14:32:05 ← {"jsonrpc":"2.0","id":3,"result":{"resultType":"complete","content":[...]}}
```

**Example B: this client skips discovery.** `tools/list` is the first modern
request, and it succeeds:

```text
14:40:10 → {"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
14:40:10 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","tools":[...]}}
```

The `first-request-without-discovery` step in the shared
[3.17 wire transcript](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) checks
Example B against a real server. Run it with
`python 03-GettingStarted/17-stateless-core/test_transcript.py -- python 03-GettingStarted/17-stateless-core/solution/python/server.py`.

### What to Look For

- **Request/Response pairs**: Each `→` should have a matching `←`
- **Error messages**: Look for `"error"` in responses
- **Timing**: Large gaps might indicate performance issues
- **Protocol version**: Each request's `_meta` declares a version from the server's `supportedVersions`; an unsupported version returns error `-32022`

---

## VS Code Integration

You can run Inspector directly from VS Code:

### Using launch.json

Open the built [TypeScript first-server sample](../01-first-server/solution/typescript/README.md)
as the VS Code workspace. The following configurations use its
`build/index.js`; build the sample first.

First, generate a fresh random `MCP_INSPECTOR_API_TOKEN` in the environment
used to start VS Code. For example, in a shell with Node.js available:

```sh
export MCP_INSPECTOR_API_TOKEN="$(node -e 'console.log(require("crypto").randomBytes(32).toString("hex"))')"
```

Start VS Code from that environment so its tasks and launch configuration
inherit the same value. Don't share the token.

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
        "@modelcontextprotocol/inspector@2.17.0",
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
      "command": "npx @modelcontextprotocol/inspector@2.17.0 node ${workspaceFolder}/build/index.js",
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

The task and browser use the same environment-provided token. The task turns
off Inspector's own browser window; its `endsPattern` waits for the web
service's ready message. Keep the token and local URL private.

---

## Common Debugging Scenarios

### Scenario 1: Server Won't Connect

**Symptoms:** Inspector shows "Disconnected" or hangs on "Connecting..."

**Checklist:**
1. ✅ Is the server command correct?
2. ✅ Are all dependencies installed?
3. ✅ Is the server path absolute or relative to current directory?
4. ✅ Are required environment variables set?

**Debug steps:**
```bash
# Test server manually first
python -c "import your_server_module; print('OK')"

# Start the server and check for import errors; stop it with Ctrl+C
python -m your_server_module

# Verify MCP SDK is installed
pip show mcp
```

### Scenario 2: Tools Not Appearing

**Symptoms:** Tools tab shows empty list

**Possible causes:**
1. Tools not registered during server initialization
2. Server crashed after startup
3. `tools/list` handler returning empty array

**Debug steps:**
1. Check message log for `tools/list` response
2. Add logging to your tool registration code
3. Verify `@mcp.tool()` decorators are present (Python)

### Scenario 3: Tool Returns Error

**Symptoms:** Tool call returns error response

**Debug approach:**
1. Read the error message carefully
2. Check parameter types match schema
3. Add try/catch with detailed error messages
4. Check server logs for stack traces

**Example improved error handling:**

```python
from mcp.server.mcpserver.exceptions import ToolError

@mcp.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b
```

### Scenario 4: Resource Content Empty

**Symptoms:** Resource returns but content is empty or null

**Checklist:**
1. ✅ File path or URI is correct
2. ✅ Server has permission to read the resource
3. ✅ Resource content is being returned correctly

---

## Advanced Inspector Features

### Custom Headers (HTTP and SSE)

These commands use a placeholder token. Avoid passing real credentials on the
command line, where other processes or shell history may expose them.

```bash
# Web UI, preconfigured for an SSE server
npx @modelcontextprotocol/inspector@2.17.0 \
  --transport sse \
  --server-url http://localhost:8080/sse \
  --header "Authorization: Bearer your-token"

# CLI mode against a Streamable HTTP server
npx @modelcontextprotocol/inspector@2.17.0 --cli http://localhost:8080/mcp \
  --transport http \
  --header "Authorization: Bearer your-token" \
  --protocol-era modern \
  --method tools/list
```

### Stack Traces for Inspector Errors

```bash
MCP_DEBUG=1 npx @modelcontextprotocol/inspector@2.17.0 python server.py
```

`MCP_DEBUG` (or `DEBUG`) makes the Inspector print full stack traces when it fails. To see what your server is doing, look at its stderr output, which the Inspector shows in the web UI, and the messages in the history panel.

### Recording Sessions

Inspector can export message logs for later analysis:
1. Click **Export Log** in the message panel
2. Save the JSON file
3. Before sharing, remove credentials, tokens, personal data, and other
   sensitive information from the log.

---

## Best Practices

1. **Test early and often** - Use Inspector during development, not just when things break
2. **Start simple** - Test basic connectivity before complex tool calls
3. **Check the schema** - Many errors come from parameter type mismatches
4. **Read error messages** - MCP errors are usually descriptive
5. **Keep Inspector open** - It helps catch issues as you develop

---

## Summary

Inspector helps you discover and call server features and investigate
responses. Use modern protocol mode for the examples in this lesson.

## Check your understanding

1. What does Inspector show when you list tools?
2. Does a successful local tool call prove a remote deployment is secure?

The tool list describes the server's available tools. A successful call helps
check behavior, but it doesn't establish the security of a remote deployment.

## What's Next

Continue to [MCP security](../../02-Security/README.md). Then work through
[simple authentication](../11-simple-auth/README.md),
[OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md), and
[Microsoft Entra security](../../05-AdvancedTopics/mcp-security-entra/README.md).
After that, return to [testing](../08-testing/README.md) and
[deployment](../09-deployment/README.md).

---

## Additional Resources

- [MCP Inspector GitHub Repository](https://github.com/modelcontextprotocol/inspector)
- [MCP Specification - Protocol Messages](https://modelcontextprotocol.io/specification/2026-07-28/)
- [JSON-RPC 2.0 Specification](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->