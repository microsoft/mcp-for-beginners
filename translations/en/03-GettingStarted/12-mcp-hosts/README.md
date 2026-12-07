# Setting Up Popular MCP Host Clients

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Beginner; optional. **Planning estimate:** 45–90 minutes, excluding
setup. **Prerequisite:** [Your first server](../01-first-server/README.md).

**Optional path:** From [your first server](../01-first-server/README.md);
then return to [the learning path](../README.md#your-learning-path).

> [!NOTE]
> HTTP examples in this guide use the **Streamable HTTP** transport, served at
> the server's `/mcp` endpoint (for example `http://localhost:8080/mcp`). The
> older HTTP+SSE transport (`/sse` endpoint) was deprecated in MCP spec
> `2025-03-26`; only use it for legacy servers that have not migrated yet.
> The `localhost` examples are local only. Remote servers need HTTPS and
> appropriate authentication and authorization.

This guide covers how to configure and use MCP servers with popular AI host
applications. Each host has its own configuration approach. Check its
documentation for support for the server's protocol revision and features.

## What you'll learn

Identify a host and its MCP clients, choose a local or HTTP connection, and
review the permissions a server needs before connecting.

## What is an MCP Host?

An **MCP host** is an AI application that creates an MCP client for each
server it connects to. The host is the interface you use; the clients
exchange messages with servers, which provide tools and data.

```mermaid
flowchart LR
    User[👤 User] --> Host[🖥️ MCP Host]
    Host --> C1[MCP Client A] --> S1[MCP Server A]
    Host --> C2[MCP Client B] --> S2[MCP Server B]
    Host --> C3[MCP Client C] --> S3[MCP Server C]
    
    subgraph "Popular Hosts"
        H1[Claude Desktop]
        H2[VS Code]
        H3[Cursor]
        H4[Cline]
        H5[Windsurf]
    end
```

## Prerequisites

- An MCP server to connect to (see [Module 3.1 - First Server](../01-first-server/README.md))
- The host application installed on your system
- Basic familiarity with JSON configuration files

---

## 1. Claude Desktop

**Claude Desktop** is Anthropic's official desktop application that natively supports MCP.

### Install Claude Desktop

1. Download Claude Desktop from [claude.ai/download](https://claude.ai/download)
2. Install and sign in with your Anthropic account

### Configure Claude Desktop

Claude Desktop uses a JSON configuration file to define MCP servers.
The paths and example server names below are placeholders; replace them with
commands for servers you have installed. Review each command before running it.

**Configuration file location:**
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **Linux**: `~/.config/Claude/claude_desktop_config.json`

**Example configuration:**

```json
{
  "mcpServers": {
    "calculator": {
      "command": "python",
      "args": ["-m", "mcp_calculator_server"],
      "env": {
        "PYTHONPATH": "/path/to/your/server"
      }
    },
    "weather": {
      "command": "node",
      "args": ["/path/to/weather-server/build/index.js"]
    },
    "memory": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"]
    }
  }
}
```

### Configuration Options

| Field | Description | Example |
|-------|-------------|---------|
| `command` | The executable to run | `"python"`, `"node"`, `"npx"` |
| `args` | Command line arguments | `["-m", "my_server"]` |
| `env` | Environment variables | `{"API_KEY": "xxx"}` |
| `cwd` | Working directory | `"/path/to/server"` |

> **Remote servers:** `claude_desktop_config.json` launches local (stdio)
> servers. To connect Claude Desktop to a remote Streamable HTTP server, open
> **Settings → Connectors → Add custom connector** and enter the server's
> `https://.../mcp` URL. See [Connect to remote MCP servers](https://modelcontextprotocol.io/docs/develop/connect-remote-servers).

### Testing Your Setup

1. Save the configuration file
2. Restart Claude Desktop completely (quit and reopen)
3. Open a new conversation
4. Look for the 🔌 icon indicating connected servers
5. Try asking Claude to use one of your tools

### Troubleshooting Claude Desktop

**Server not appearing:**
- Check the configuration file syntax with a JSON validator
- Ensure the command path is correct
- Check Claude Desktop logs: Help → Show Logs

**Server crashes on startup:**
- Test your server manually in terminal first
- Check environment variables are set correctly
- Ensure all dependencies are installed

---

## 2. VS Code with GitHub Copilot

VS Code supports MCP through GitHub Copilot Chat extensions.

### VS Code prerequisites

1. VS Code 1.99+ installed
2. GitHub Copilot extension installed
3. GitHub Copilot Chat extension installed

### Configure VS Code

For a new Copilot session, follow the [VS Code lesson](../04-vscode/README.md)
and use the native Copilot configuration. The examples below use the older
editor-managed format for the deprecated Local harness; eligible existing
entries can be forwarded to Copilot. See the [configuration reference](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
for the different formats and limitations.

**Legacy workspace configuration** (`.vscode/mcp.json`):

```json
{
  "servers": {
    "my-calculator": {
      "type": "stdio",
      "command": "python",
      "args": ["-m", "mcp_calculator_server"]
    },
    "my-remote-server": {
      "type": "http",
      "url": "http://localhost:8080/mcp"
    }
  }
}
```

Use `"type": "http"` for servers that use the Streamable HTTP transport, and `"type": "sse"` only for servers that still use the legacy HTTP+SSE transport.

**Legacy user configuration:** editor-managed user entries use the same
`servers` format, for example:

```json
{
  "servers": {
    "memory": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"]
    }
  }
}
```

See [Use MCP servers in VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) for all options.

### Using MCP in VS Code

1. Open a chat session and select **Copilot** as the session target.
2. Select **Configure Tools** in the chat input to see the MCP tools and enable or disable them
3. Use natural language to invoke tools: "Calculate 25 * 48 using the calculator"

### Troubleshooting VS Code

**MCP servers not loading:**
- Check Output panel → "MCP" for error logs
- Reload window: Ctrl+Shift+P → "Developer: Reload Window"
- Verify the server runs standalone first

---

## 3. Cursor

**Cursor** is an AI-first code editor with built-in MCP support.

### Install Cursor

1. Download Cursor from [cursor.com](https://cursor.com)
2. Install and sign in

### Configure Cursor

Cursor uses a similar configuration format to Claude Desktop.

**Configuration file location:**
- **macOS**: `~/.cursor/mcp.json`
- **Windows**: `%USERPROFILE%\.cursor\mcp.json`
- **Linux**: `~/.cursor/mcp.json`

**Example configuration:**

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "/path/to/allowed/directory"]
    },
    "github": {
      "url": "https://api.githubcopilot.com/mcp/",
      "headers": {
        "Authorization": "Bearer ${env:GITHUB_PAT}"
      }
    }
  }
}
```

The `github` entry uses GitHub's official remote MCP server ([github/github-mcp-server](https://github.com/github/github-mcp-server)); the older `@modelcontextprotocol/server-github` npm package is archived and unmaintained. `${env:GITHUB_PAT}` reads a GitHub personal access token from your environment, so the token isn't stored in the file.

### Using MCP in Cursor

1. Open Cursor's AI chat (Ctrl+L / Cmd+L)
2. MCP tools appear automatically in suggestions
3. Ask the AI to perform tasks using connected servers

---

## 4. Cline

**Cline** is an open-source coding agent that runs as a VS Code extension, a JetBrains plugin, and a command-line tool. All of them share the same MCP support. The sections below use the CLI.

### Install Cline

```bash
npm install -g cline
```

### Configure Cline

Sign in or configure a model provider first:

```bash
cline auth
```

Add MCP servers with the interactive wizard. For a stdio server, everything after `--` is the command and its arguments; remote servers take a transport and a URL:

```bash
# stdio server started by Cline
cline mcp install calculator -- python /path/to/server.py

# remote Streamable HTTP server
cline mcp install my-remote-server --transport http http://localhost:8080/mcp

# open the MCP settings wizard
cline mcp
```

The wizard needs an interactive terminal (TTY).

### Using Cline

```bash
# Start an interactive session
cline -i

# Single task
cline "Calculate the square root of 144 using the calculator"
```

See `cline --help` and [cline.bot](https://cline.bot) for all options.

---

## 5. Windsurf

**Windsurf** is another AI-powered code editor with MCP support.

### Configure Windsurf

Windsurf is now part of Devin Desktop, and its MCP setup has changed. MCP servers are configured in an `mcp_config.json` file, either for a project (checked into the repository) or for your user. The file locations and format are described in the [MCP documentation](https://docs.windsurf.com/windsurf/cascade/mcp). It supports the stdio, Streamable HTTP, and SSE transports.

---

## Transport Types Comparison

Check the host's current documentation for supported transports and protocol
versions. MCP defines two standard transports:

- **stdio** (standard input/output) connects a host to a local process it starts.
- **Streamable HTTP** can connect to a local or remote server (endpoint usually
  `/mcp`).

Legacy HTTP+SSE (`/sse`) is deprecated. Some hosts still accept it for older
servers, but new servers should use Streamable HTTP.

---

## Common Troubleshooting

### Server won't start

1. **Test the server manually first:**
   ```bash
   # For Python
   python -m your_server_module
   
   # For Node.js
   node /path/to/server/index.js
   ```

2. **Check the command path:**
   - Use absolute paths when possible
   - Ensure the executable is in your PATH

3. **Verify dependencies:**
   ```bash
   # Python
   pip list | grep mcp
   
   # Node.js
   npm list @modelcontextprotocol/server @modelcontextprotocol/client @modelcontextprotocol/core
   ```

### Server connects but tools don't work

1. **Check server logs** - Most hosts have logging options
2. **Verify tool registration** - Use MCP Inspector to test
3. **Check permissions** - Some tools need file/network access

### Environment variables not passed

- Some hosts sanitize environment variables
- Use the `env` configuration field explicitly
- Avoid sensitive data in config files (use secrets management)

---

## Security Best Practices

1. **Never commit API keys** to configuration files
2. **Use environment variables** for sensitive data
3. **Limit server permissions** to only what's needed
4. **Review server code** before granting access to your system
5. **Use allowlists** for file system and network access

## Check your understanding

Why review a server before adding it to a host? A server's tools may access
files or networks using permissions granted on your machine.

## Summary

An MCP host connects to each server through a client. Choose a transport
supported by both sides and review the server's permissions before connecting.

---

## What's Next

Return to [the learning path](../README.md#your-learning-path). For related
material, see [MCP Inspector](../13-mcp-inspector/README.md),
[your first server](../01-first-server/README.md), or
[advanced topics](../../05-AdvancedTopics/README.md).

---

## Additional Resources

- [Claude Desktop MCP Documentation](https://docs.anthropic.com/en/docs/claude-desktop/mcp)
- [Use MCP servers in VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)
- [MCP Specification - Transports](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/)
- [Cursor MCP documentation](https://cursor.com/docs/context/mcp)
- [Official MCP Servers Registry](https://github.com/modelcontextprotocol/servers)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->