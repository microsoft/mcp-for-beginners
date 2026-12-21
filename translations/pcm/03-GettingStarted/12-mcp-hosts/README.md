# How to Set Up Popular MCP Host Clients

Dis lesson focus on [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Beginner; no be compulsory. **Estimated time:** 45–90 minutes, no include
setup. **Wetin you need before:** [Your first server](../01-first-server/README.md).

**Optional path:** From [your first server](../01-first-server/README.md);
then come back to [the learning path](../README.md#your-learning-path).

> [!NOTE]
> HTTP examples for dis guide dey use di **Streamable HTTP** transport, wey dey run for
> di server `/mcp` endpoint (for example `http://localhost:8080/mcp`). Di
> older HTTP+SSE transport (`/sse` endpoint) dem deprecate am for MCP spec
> `2025-03-26`; use am only for old servers wey never migrate yet.
> Di `localhost` examples na only for local use. Remote servers need HTTPS and
> correct authentication and authorization.

Dis guide show you how to configure and use MCP servers with popular AI host
applications. Each host get im own configuration method. Check im
documentation to confirm support for di server protocol revision and features.

## Wetin you go learn

Identify host and im MCP clients, choose local or HTTP connection, and
check di permissions wey server need before you connect am.

## Wetin be MCP Host?

An **MCP host** na AI application wey dey create one MCP client for each
server wey e connect to. Di host na di interface wey you dey use; di clients
dey exchange messages with servers, wey dey provide tools and data.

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

## Wetin You Need Before You Start

- One MCP server to connect to (see [Module 3.1 - First Server](../01-first-server/README.md))
- Di host application don install for your system
- Small understanding of JSON configuration files

---

## 1. Claude Desktop

**Claude Desktop** na Anthropic official desktop application wey support MCP directly.

### Install Claude Desktop

1. Download Claude Desktop from [claude.ai/download](https://claude.ai/download)
2. Install am and sign in with your Anthropic account

### Configure Claude Desktop

Claude Desktop dey use JSON configuration file to define MCP servers.
Di paths and example server names wey dey below na placeholders; replace dem with
commands for servers wey you don install. Check each command before you run am.

**Where configuration file dey:**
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

| Field | Wetin e mean | Example |
|-------|-------------|---------|
| `command` | Di executable wey you go run | `"python"`, `"node"`, `"npx"` |
| `args` | Command line arguments | `["-m", "my_server"]` |
| `env` | Environment variables | `{"API_KEY": "xxx"}` |
| `cwd` | Working directory | `"/path/to/server"` |

> **Remote servers:** `claude_desktop_config.json` dey launch local (stdio)
> servers. To connect Claude Desktop to remote Streamable HTTP server, open
> **Settings → Connectors → Add custom connector** and enter di server
> `https://.../mcp` URL. See [Connect to remote MCP servers](https://modelcontextprotocol.io/docs/develop/connect-remote-servers).

### Test Your Setup

1. Save di configuration file
2. Restart Claude Desktop completely (close am and open am again)
3. Open new conversation
4. Look for 🔌 icon wey show say servers don connect
5. Try ask Claude to use one of your tools

### How to Fix Claude Desktop Problems

**Server no dey show:**
- Check di configuration file syntax with JSON validator
- Make sure say di command path correct
- Check Claude Desktop logs: Help → Show Logs

**Server dey crash as e start:**
- Test your server manually for terminal first
- Check say you set environment variables correctly
- Make sure say you install all dependencies

---

## 2. VS Code with GitHub Copilot

VS Code dey support MCP through GitHub Copilot Chat extensions.

### Wetin VS Code Need Before You Start

1. Install VS Code 1.99+
2. Install GitHub Copilot extension
3. Install GitHub Copilot Chat extension

### Configure VS Code

For new Copilot session, follow di [VS Code lesson](../04-vscode/README.md)
and use di native Copilot configuration. Di examples below dey use di older
editor-managed format for di deprecated Local harness; entries wey qualify
fit forward go Copilot. See di [configuration reference](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
for di different formats and limitations.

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

Use `"type": "http"` for servers wey dey use Streamable HTTP transport, and `"type": "sse"` only for servers wey still dey use legacy HTTP+SSE transport.

**Legacy user configuration:** editor-managed user entries dey use di same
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

### Use MCP for VS Code

1. Open chat session and select **Copilot** as di session target.
2. Select **Configure Tools** inside chat input to see MCP tools and turn dem on or off
3. Use everyday language to call tools: "Calculate 25 * 48 with calculator"

### How to Fix VS Code Problems

**MCP servers no dey load:**
- Check Output panel → "MCP" for error logs
- Reload window: Ctrl+Shift+P → "Developer: Reload Window"
- First, confirm say di server fit run by itself

---

## 3. Cursor

**Cursor** na AI-first code editor wey get MCP support inside am.

### Install Cursor

1. Download Cursor from [cursor.com](https://cursor.com)
2. Install am and sign in

### Configure Cursor

Cursor dey use configuration format wey resemble Claude Desktop own.

**Where configuration file dey:**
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

Di `github` entry dey use GitHub official remote MCP server ([github/github-mcp-server](https://github.com/github/github-mcp-server)); dem don archive di older `@modelcontextprotocol/server-github` npm package and dem no dey maintain am again. `${env:GITHUB_PAT}` dey read GitHub personal access token from your environment, so e no dey store di token for file.

### Use MCP for Cursor

1. Open Cursor AI chat (Ctrl+L / Cmd+L)
2. MCP tools go show by themselves for suggestions
3. Ask di AI to do tasks with connected servers

---

## 4. Cline

**Cline** na open-source coding agent wey dey run as VS Code extension, JetBrains plugin, and command-line tool. All of dem get di same MCP support. Di sections below dey use di CLI.

### Install Cline

```bash
npm install -g cline
```

### Configure Cline

First, sign in or configure model provider:

```bash
cline auth
```

Add MCP servers with interactive wizard. For stdio server, everything after `--` na di command and im arguments; remote servers need transport and URL:

```bash
# stdio server started by Cline
cline mcp install calculator -- python /path/to/server.py

# remote Streamable HTTP server
cline mcp install my-remote-server --transport http http://localhost:8080/mcp

# open the MCP settings wizard
cline mcp
```

Di wizard need interactive terminal (TTY).

### Use Cline

```bash
# Start an interactive session
cline -i

# Single task
cline "Calculate the square root of 144 using the calculator"
```

See `cline --help` and [cline.bot](https://cline.bot) for all options.

---

## 5. Windsurf

**Windsurf** na another AI-powered code editor wey get MCP support.

### Configure Windsurf

Windsurf don become part of Devin Desktop, and dem don change how to set up im MCP. Dem dey configure MCP servers inside an `mcp_config.json` file, either for project (wey dem don check into di repository) or for your user. Di MCP documentation describe di file locations and format [MCP documentation](https://docs.windsurf.com/windsurf/cascade/mcp). E support stdio, Streamable HTTP, and SSE transports.

---

## Compare Transport Types

Check di host current documentation to see supported transports and protocol
versions. MCP get two standard transports:

- **stdio** (standard input/output) dey connect host to local process wey e start.
- **Streamable HTTP** fit connect to local or remote server (endpoint usually
  `/mcp`).

Legacy HTTP+SSE (`/sse`) dem don deprecate am. Some hosts still accept am for older
servers, but new servers suppose use Streamable HTTP.

---

## Common Problems and How to Fix Dem

### Server no go start

1. **First, test di server manually:**
   ```bash
   # For Python
   python -m your_server_module
   
   # For Node.js
   node /path/to/server/index.js
   ```

2. **Check di command path:**
   - Use absolute paths if you fit
   - Make sure di executable dey inside your PATH

3. **Check dependencies:**
   ```bash
   # Python
   pip list | grep mcp
   
   # Node.js
   npm list @modelcontextprotocol/server @modelcontextprotocol/client @modelcontextprotocol/core
   ```

### Server connect but tools no dey work

1. **Check server logs** - Most hosts get logging options
2. **Check say tools register correctly** - Use MCP Inspector to test
3. **Check permissions** - Some tools need file/and network access

### Environment variables no dey pass through

- Some hosts dey clean environment variables
- Use di `env` configuration field directly
- No put sensitive data inside configuration files (use secrets management)

---

## Security Best Practices

1. **No ever commit API keys** to configuration files
2. **Use environment variables** for sensitive data
3. **Limit server permissions** to only wetin e need
4. **Check server code** before you give am access to your system
5. **Use allowlists** for file system and network access

## Check wetin you don understand

Why you suppose check server before you add am to host? Di tools for server fit access
files or networks with permissions wey your machine give dem.

## Summary

MCP host dey connect to each server through client. Choose transport wey both sides
support, and check server permissions before you connect am.

---

## Wetin Next

Go back to [the learning path](../README.md#your-learning-path). For related
information, see [MCP Inspector](../13-mcp-inspector/README.md),
[your first server](../01-first-server/README.md), or
[advanced topics](../../05-AdvancedTopics/README.md).

---

## Extra Resources

- [Claude Desktop MCP Documentation](https://docs.anthropic.com/en/docs/claude-desktop/mcp)
- [Use MCP servers in VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)
- [MCP Specification - Transports](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/)
- [Cursor MCP documentation](https://cursor.com/docs/context/mcp)
- [Official MCP Servers Registry](https://github.com/modelcontextprotocol/servers)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->