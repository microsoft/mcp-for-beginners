# MCP stdio Server - Python Solution

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

> **⚠️ Important**: This solution has been updated to use the **stdio transport** as recommended by MCP Specification 2025-06-18. The original SSE transport has been deprecated.

## Overview

This Python solution demonstrates how to build an MCP server using the current stdio transport. The stdio transport is simpler, more secure, and provides better performance than the deprecated SSE approach.

## Prerequisites

- Python 3.10 or later
- You're recommended to install `uv` for package management, see [instructions](https://docs.astral.sh/uv/#highlights)

## Setup Instructions

### Step 1: Create a virtual environment

```bash
python -m venv venv
```

### Step 2: Activate the virtual environment

**Windows:**
```bash
venv\Scripts\activate
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

### Step 3: Install the dependencies

```bash
pip install "mcp[cli]>=2.3.0,<3"
```

## Running the Server

The stdio server runs differently than the old SSE server. Instead of starting a web server, it communicates through stdin/stdout:

```bash
python server.py
```

**Important**: The server will appear to hang - this is normal! It's waiting for JSON-RPC messages from stdin.

## Testing the Server

### Method 1: Using the MCP Inspector (Recommended)

```bash
npx @modelcontextprotocol/inspector python server.py
```

This will:
1. Launch your server as a subprocess
2. Open a web interface for testing
3. Allow you to test all server tools interactively

### Method 2: Direct JSON-RPC testing

You can also test by sending JSON-RPC messages directly. A client must first send `initialize` and the `notifications/initialized` notification; a `tools/list` sent on its own is rejected with an "Invalid request parameters" error.

1. Start the server: `python server.py`
2. Send these messages, one per line:

```json
{"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "manual-test", "version": "1.0"}}}
{"jsonrpc": "2.0", "method": "notifications/initialized"}
{"jsonrpc": "2.0", "id": 2, "method": "tools/list"}
```

3. The server answers `initialize` with its capabilities and `tools/list` with the available tools

On macOS/Linux you can send all three in one go:

```bash
printf '%s\n' \
  '{"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "manual-test", "version": "1.0"}}}' \
  '{"jsonrpc": "2.0", "method": "notifications/initialized"}' \
  '{"jsonrpc": "2.0", "id": 2, "method": "tools/list"}' \
  | python server.py
```

### Available Tools

The server provides these tools:

- **add(a, b)**: Add two numbers together
- **multiply(a, b)**: Multiply two numbers together  
- **get_greeting(name)**: Generate a personalized greeting
- **get_server_info()**: Get information about the server

### Testing with Claude Desktop

To use this server with Claude Desktop, add this configuration to your `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "example-stdio-server": {
      "command": "/absolute/path/to/venv/bin/python",
      "args": ["/absolute/path/to/server.py"]
    }
  }
}
```

Use the Python from the virtual environment you installed `mcp` into (on Windows `venv\Scripts\python.exe`), and absolute paths, because Claude Desktop doesn't start the server from this folder.

## Key Differences from SSE

**stdio transport (Current):**
- ✅ Simpler setup - no web server needed
- ✅ Better security - no HTTP endpoints
- ✅ Subprocess-based communication
- ✅ JSON-RPC over stdin/stdout
- ✅ Better performance

**SSE transport (Deprecated):**
- ❌ Required HTTP server setup
- ❌ Needed web framework (Starlette/FastAPI)
- ❌ More complex routing and session management
- ❌ Additional security considerations
- ❌ Now deprecated in MCP 2025-06-18

## Debugging Tips

- Use `stderr` for logging (never `stdout`)
- Test with the Inspector for visual debugging
- Ensure all JSON messages are newline-delimited
- Check that the server starts without errors

This solution follows the current MCP specification and demonstrates best practices for stdio transport implementation.