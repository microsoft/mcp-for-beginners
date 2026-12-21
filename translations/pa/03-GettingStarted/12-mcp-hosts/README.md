# ਪ੍ਰਸਿੱਧ MCP ਹੋਸਟ ਕਲਾਇੰਟ ਸੈੱਟ ਅੱਪ ਕਰਨਾ

ਇਹ ਪਾਠ ਇਸ ਲਈ ਹੈ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ਪੱਧਰ:** ਸ਼ੁਰੂਆਤੀ; ਵਿਕਲਪਿਕ। **ਅਨੁਮਾਨਿਤ ਸਮਾਂ:** 45–90 ਮਿੰਟ, ਇਸ ਵਿੱਚ ਸ਼ਾਮਲ ਨਹੀਂ
ਸੈੱਟਅੱਪ। **ਪੂਰਵ-ਲੋੜ:** [ਤੁਹਾਡਾ ਪਹਿਲਾ ਸਰਵਰ](../01-first-server/README.md).

**ਵਿਕਲਪਿਕ ਰਾਹ:** ਇੱਥੋਂ [ਤੁਹਾਡਾ ਪਹਿਲਾ ਸਰਵਰ](../01-first-server/README.md);
ਫਿਰ ਵਾਪਸ ਜਾਓ [ਸਿੱਖਣ ਦੇ ਰਾਹ 'ਤੇ](../README.md#your-learning-path).

> [!NOTE]
> ਇਸ ਗਾਈਡ ਵਿੱਚ HTTP ਉਦਾਹਰਨਾਂ ਵਰਤਦੀਆਂ ਹਨ **Streamable HTTP** ਟ੍ਰਾਂਸਪੋਰਟ, ਜੋ ਇੱਥੇ ਦਿੱਤਾ ਜਾਂਦਾ ਹੈ
> ਸਰਵਰ ਦਾ `/mcp` ਐਂਡਪੌਇੰਟ (ਉਦਾਹਰਨ ਲਈ `http://localhost:8080/mcp`)।
> ਪੁਰਾਣਾ HTTP+SSE ਟ੍ਰਾਂਸਪੋਰਟ (`/sse` ਐਂਡਪੌਇੰਟ) MCP ਵਿਸ਼ੇਸ਼ਤਾ ਵਿੱਚ ਅਪ੍ਰਚਲਿਤ ਘੋਸ਼ਿਤ ਕੀਤਾ ਗਿਆ ਸੀ
> `2025-03-26`; ਇਸਨੂੰ ਸਿਰਫ਼ ਉਹਨਾਂ ਪੁਰਾਣੇ ਸਰਵਰਾਂ ਲਈ ਵਰਤੋ ਜੋ ਹਾਲੇ ਮਾਈਗਰੇਟ ਨਹੀਂ ਹੋਏ।
> ਇਹ `localhost` ਉਦਾਹਰਨਾਂ ਸਿਰਫ਼ ਲੋਕਲ ਹਨ। ਰਿਮੋਟ ਸਰਵਰਾਂ ਲਈ HTTPS ਅਤੇ
> ਢੁਕਵੀਂ ਪ੍ਰਮਾਣਿਕਤਾ ਅਤੇ ਅਧਿਕਾਰ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ।

ਇਹ ਗਾਈਡ ਦੱਸਦੀ ਹੈ ਕਿ ਪ੍ਰਸਿੱਧ AI ਹੋਸਟ
ਐਪਲੀਕੇਸ਼ਨਾਂ ਨਾਲ MCP ਸਰਵਰਾਂ ਨੂੰ ਕਿਵੇਂ ਕੌਂਫਿਗਰ ਕਰਨਾ ਅਤੇ ਵਰਤਣਾ ਹੈ। ਹਰ ਹੋਸਟ ਦਾ ਆਪਣਾ ਕੌਂਫਿਗਰੇਸ਼ਨ ਤਰੀਕਾ ਹੁੰਦਾ ਹੈ। ਇਸ ਦੇ
ਦਸਤਾਵੇਜ਼ਾਂ ਵਿੱਚ ਸਰਵਰ ਦੇ ਪ੍ਰੋਟੋਕੋਲ ਸੰਸਕਰਣ ਅਤੇ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਲਈ ਸਹਾਇਤਾ ਜਾਂਚੋ।

## ਤੁਸੀਂ ਕੀ ਸਿੱਖੋਗੇ

ਹੋਸਟ ਅਤੇ ਇਸਦੇ MCP ਕਲਾਇੰਟਾਂ ਦੀ ਪਛਾਣ ਕਰੋ, ਲੋਕਲ ਜਾਂ HTTP ਕਨੈਕਸ਼ਨ ਚੁਣੋ, ਅਤੇ
ਕਨੈਕਟ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਸਰਵਰ ਨੂੰ ਲੋੜੀਂਦੀਆਂ ਅਨੁਮਤੀਆਂ ਦੀ ਸਮੀਖਿਆ ਕਰੋ।

## MCP ਹੋਸਟ ਕੀ ਹੁੰਦਾ ਹੈ?

ਇੱਕ **MCP ਹੋਸਟ** ਇੱਕ AI ਐਪਲੀਕੇਸ਼ਨ ਹੁੰਦੀ ਹੈ ਜੋ ਹਰੇਕ ਸਰਵਰ ਲਈ MCP ਕਲਾਇੰਟ ਬਣਾਉਂਦੀ ਹੈ
ਜਿਸ ਨਾਲ ਇਹ ਕਨੈਕਟ ਹੁੰਦੀ ਹੈ। ਹੋਸਟ ਉਹ ਇੰਟਰਫੇਸ ਹੈ ਜੋ ਤੁਸੀਂ ਵਰਤਦੇ ਹੋ; ਕਲਾਇੰਟ
ਸਰਵਰਾਂ ਨਾਲ ਸੁਨੇਹਿਆਂ ਦਾ ਅਦਾਨ-ਪ੍ਰਦਾਨ ਕਰਦੇ ਹਨ, ਜੋ ਟੂਲ ਅਤੇ ਡਾਟਾ ਮੁਹੱਈਆ ਕਰਦੇ ਹਨ।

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

## ਪੂਰਵ-ਲੋੜਾਂ

- ਕਨੈਕਟ ਕਰਨ ਲਈ ਇੱਕ MCP ਸਰਵਰ (ਵੇਖੋ [ਮੋਡੀਊਲ 3.1 - ਪਹਿਲਾ ਸਰਵਰ](../01-first-server/README.md))
- ਤੁਹਾਡੇ ਸਿਸਟਮ 'ਤੇ ਹੋਸਟ ਐਪਲੀਕੇਸ਼ਨ ਇੰਸਟਾਲ ਹੋਵੇ
- JSON ਕੌਂਫਿਗਰੇਸ਼ਨ ਫਾਈਲਾਂ ਦੀ ਮੁੱਢਲੀ ਜਾਣਕਾਰੀ

---

## 1. Claude Desktop

**Claude Desktop** Anthropic ਦੀ ਅਧਿਕਾਰਤ ਡੈਸਕਟੌਪ ਐਪਲੀਕੇਸ਼ਨ ਹੈ ਜੋ ਮੂਲ ਰੂਪ ਵਿੱਚ MCP ਦਾ ਸਮਰਥਨ ਕਰਦੀ ਹੈ।

### Claude Desktop ਇੰਸਟਾਲ ਕਰੋ

1. Claude Desktop ਇੱਥੋਂ ਡਾਊਨਲੋਡ ਕਰੋ [claude.ai/ਡਾਊਨਲੋਡ](https://claude.ai/download)
2. ਇੰਸਟਾਲ ਕਰੋ ਅਤੇ ਆਪਣੇ Anthropic ਖਾਤੇ ਨਾਲ ਸਾਈਨ ਇਨ ਕਰੋ

### Claude Desktop ਕੌਂਫਿਗਰ ਕਰੋ

Claude Desktop MCP ਸਰਵਰਾਂ ਨੂੰ ਪਰਿਭਾਸ਼ਿਤ ਕਰਨ ਲਈ JSON ਕੌਂਫਿਗਰੇਸ਼ਨ ਫਾਈਲ ਵਰਤਦਾ ਹੈ।
ਹੇਠਾਂ ਦਿੱਤੇ ਪਾਥ ਅਤੇ ਸਰਵਰ ਨਾਂ ਦੀਆਂ ਉਦਾਹਰਨਾਂ ਸਿਰਫ਼ ਨਮੂਨੇ ਹਨ; ਇਨ੍ਹਾਂ ਦੀ ਥਾਂ ਉਹ
ਕਮਾਂਡਾਂ ਵਰਤੋ ਜੋ ਤੁਹਾਡੇ ਇੰਸਟਾਲ ਕੀਤੇ ਸਰਵਰਾਂ ਲਈ ਹਨ। ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ ਹਰ ਕਮਾਂਡ ਦੀ ਸਮੀਖਿਆ ਕਰੋ।

**ਕੌਂਫਿਗਰੇਸ਼ਨ ਫਾਈਲ ਦਾ ਟਿਕਾਣਾ:**
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **Linux**: `~/.config/Claude/claude_desktop_config.json`

**ਕੌਂਫਿਗਰੇਸ਼ਨ ਦੀ ਉਦਾਹਰਨ:**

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

### ਕੌਂਫਿਗਰੇਸ਼ਨ ਵਿਕਲਪ

| ਫੀਲਡ | ਵੇਰਵਾ | ਉਦਾਹਰਨ |
|-------|-------------|---------|
| `command` | ਚਲਾਉਣ ਲਈ ਐਗਜ਼ਿਕਿਊਟੇਬਲ | `"python"`, `"node"`, `"npx"` |
| `args` | ਕਮਾਂਡ ਲਾਈਨ ਆਰਗੂਮੈਂਟ | `["-m", "my_server"]` |
| `env` | ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ | `{"API_KEY": "xxx"}` |
| `cwd` | ਕਾਰਜਕਾਰੀ ਡਾਇਰੈਕਟਰੀ | `"/path/to/server"` |

> **ਰਿਮੋਟ ਸਰਵਰ:** `claude_desktop_config.json` ਲਾਂਚ ਕਰਦਾ ਹੈ ਲੋਕਲ (stdio)
> ਸਰਵਰਾਂ ਨੂੰ। Claude Desktop ਨੂੰ ਰਿਮੋਟ Streamable HTTP ਸਰਵਰ ਨਾਲ ਕਨੈਕਟ ਕਰਨ ਲਈ ਖੋਲ੍ਹੋ
> **Settings → Connectors → Add custom connector** ਅਤੇ ਸਰਵਰ ਦਾ
> `https://.../mcp` URL ਦਰਜ ਕਰੋ। ਵੇਖੋ [ਰਿਮੋਟ MCP ਸਰਵਰਾਂ ਨਾਲ ਕਨੈਕਟ ਕਰੋ](https://modelcontextprotocol.io/docs/develop/connect-remote-servers).

### ਸੈੱਟਅੱਪ ਦੀ ਜਾਂਚ ਕਰੋ

1. ਕੌਂਫਿਗਰੇਸ਼ਨ ਫਾਈਲ ਸੰਭਾਲੋ
2. Claude Desktop ਨੂੰ ਪੂਰੀ ਤਰ੍ਹਾਂ ਰੀਸਟਾਰਟ ਕਰੋ (ਬੰਦ ਕਰਕੇ ਮੁੜ ਖੋਲ੍ਹੋ)
3. ਨਵੀਂ ਗੱਲਬਾਤ ਖੋਲ੍ਹੋ
4. ਕਨੈਕਟ ਕੀਤੇ ਸਰਵਰਾਂ ਨੂੰ ਦਰਸਾਉਂਦਾ 🔌 ਆਈਕਨ ਲੱਭੋ
5. Claude ਨੂੰ ਆਪਣੇ ਕਿਸੇ ਟੂਲ ਦੀ ਵਰਤੋਂ ਕਰਨ ਲਈ ਕਹਿ ਕੇ ਵੇਖੋ

### Claude Desktop ਦੀ ਸਮੱਸਿਆ-ਨਿਵਾਰਨ

**ਸਰਵਰ ਦਿਖਾਈ ਨਹੀਂ ਦੇ ਰਿਹਾ:**
- JSON ਵੈਲੀਡੇਟਰ ਨਾਲ ਕੌਂਫਿਗਰੇਸ਼ਨ ਫਾਈਲ ਦਾ ਸਿੰਟੈਕਸ ਜਾਂਚੋ
- ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਕਮਾਂਡ ਦਾ ਪਾਥ ਸਹੀ ਹੈ
- Claude Desktop ਦੇ ਲੌਗ ਜਾਂਚੋ: Help → Show Logs

**ਸ਼ੁਰੂ ਹੋਣ ਵੇਲੇ ਸਰਵਰ ਕਰੈਸ਼ ਹੋ ਜਾਂਦਾ ਹੈ:**
- ਪਹਿਲਾਂ ਟਰਮੀਨਲ ਵਿੱਚ ਆਪਣੇ ਸਰਵਰ ਦੀ ਦਸਤੀ ਜਾਂਚ ਕਰੋ
- ਜਾਂਚੋ ਕਿ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਸਹੀ ਤਰ੍ਹਾਂ ਸੈੱਟ ਹਨ
- ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਸਾਰੀਆਂ ਨਿਰਭਰਤਾਵਾਂ ਇੰਸਟਾਲ ਹਨ

---

## 2. GitHub Copilot ਨਾਲ VS Code

VS Code, GitHub Copilot Chat ਐਕਸਟੈਂਸ਼ਨਾਂ ਰਾਹੀਂ MCP ਦਾ ਸਮਰਥਨ ਕਰਦਾ ਹੈ।

### VS Code ਦੀਆਂ ਪੂਰਵ-ਲੋੜਾਂ

1. VS Code 1.99+ ਇੰਸਟਾਲ ਹੋਵੇ
2. GitHub Copilot ਐਕਸਟੈਂਸ਼ਨ ਇੰਸਟਾਲ ਹੋਵੇ
3. GitHub Copilot Chat ਐਕਸਟੈਂਸ਼ਨ ਇੰਸਟਾਲ ਹੋਵੇ

### VS Code ਕੌਂਫਿਗਰ ਕਰੋ

ਨਵੇਂ Copilot ਸੈਸ਼ਨ ਲਈ, ਇਹ ਪਾਠ ਵੇਖੋ [VS Code ਪਾਠ](../04-vscode/README.md)
ਅਤੇ ਮੂਲ Copilot ਕੌਂਫਿਗਰੇਸ਼ਨ ਵਰਤੋ। ਹੇਠਾਂ ਦਿੱਤੀਆਂ ਉਦਾਹਰਨਾਂ ਪੁਰਾਣੇ
ਐਡੀਟਰ-ਪ੍ਰਬੰਧਿਤ ਫਾਰਮੈਟ ਦੀ ਵਰਤੋਂ ਕਰਦੀਆਂ ਹਨ, ਜੋ ਅਪ੍ਰਚਲਿਤ Local harness ਲਈ ਹੈ; ਯੋਗ ਪੁਰਾਣੀਆਂ
ਐਂਟਰੀਆਂ Copilot ਵੱਲ ਭੇਜੀਆਂ ਜਾ ਸਕਦੀਆਂ ਹਨ। ਵੇਖੋ [ਕੌਂਫਿਗਰੇਸ਼ਨ ਹਵਾਲਾ](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
ਵੱਖ-ਵੱਖ ਫਾਰਮੈਟਾਂ ਅਤੇ ਪਾਬੰਦੀਆਂ ਬਾਰੇ।

**ਪੁਰਾਣੀ ਵਰਕਸਪੇਸ ਕੌਂਫਿਗਰੇਸ਼ਨ** (`.vscode/mcp.json`):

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

ਵਰਤੋ `"type": "http"` ਉਹਨਾਂ ਸਰਵਰਾਂ ਲਈ ਜੋ Streamable HTTP ਟ੍ਰਾਂਸਪੋਰਟ ਵਰਤਦੇ ਹਨ, ਅਤੇ `"type": "sse"` ਸਿਰਫ਼ ਉਹਨਾਂ ਸਰਵਰਾਂ ਲਈ ਜੋ ਹਾਲੇ ਪੁਰਾਣਾ HTTP+SSE ਟ੍ਰਾਂਸਪੋਰਟ ਵਰਤਦੇ ਹਨ।

**ਪੁਰਾਣੀ ਯੂਜ਼ਰ ਕੌਂਫਿਗਰੇਸ਼ਨ:** ਐਡੀਟਰ-ਪ੍ਰਬੰਧਿਤ ਯੂਜ਼ਰ ਐਂਟਰੀਆਂ ਵੀ ਇਹੀ
`servers` ਫਾਰਮੈਟ ਵਰਤਦੀਆਂ ਹਨ, ਉਦਾਹਰਨ ਲਈ:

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

ਵੇਖੋ [VS Code ਵਿੱਚ MCP ਸਰਵਰ ਵਰਤੋ](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) ਸਾਰੇ ਵਿਕਲਪਾਂ ਲਈ।

### VS Code ਵਿੱਚ MCP ਵਰਤਣਾ

1. ਚੈਟ ਸੈਸ਼ਨ ਖੋਲ੍ਹੋ ਅਤੇ ਚੁਣੋ **Copilot** ਸੈਸ਼ਨ ਦੇ ਟੀਚੇ ਵਜੋਂ।
2. ਚੁਣੋ **Configure Tools** ਚੈਟ ਇਨਪੁੱਟ ਵਿੱਚ MCP ਟੂਲ ਵੇਖਣ ਅਤੇ ਉਨ੍ਹਾਂ ਨੂੰ ਚਾਲੂ ਜਾਂ ਬੰਦ ਕਰਨ ਲਈ
3. ਟੂਲ ਚਲਾਉਣ ਲਈ ਸਧਾਰਨ ਭਾਸ਼ਾ ਵਰਤੋ: "ਕੈਲਕੁਲੇਟਰ ਨਾਲ 25 * 48 ਦਾ ਹਿਸਾਬ ਕਰੋ"

### VS Code ਦੀ ਸਮੱਸਿਆ-ਨਿਵਾਰਨ

**MCP ਸਰਵਰ ਲੋਡ ਨਹੀਂ ਹੋ ਰਹੇ:**
- ਗਲਤੀ ਲੌਗਾਂ ਲਈ Output ਪੈਨਲ → "MCP" ਜਾਂਚੋ
- ਵਿੰਡੋ ਮੁੜ ਲੋਡ ਕਰੋ: Ctrl+Shift+P → "Developer: Reload Window"
- ਪਹਿਲਾਂ ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ ਸਰਵਰ ਇਕੱਲਾ ਚੱਲਦਾ ਹੈ

---

## 3. Cursor

**Cursor** AI-ਕੇਂਦਰਿਤ ਕੋਡ ਐਡੀਟਰ ਹੈ ਜਿਸ ਵਿੱਚ MCP ਦਾ ਸਮਰਥਨ ਮੌਜੂਦ ਹੈ।

### Cursor ਇੰਸਟਾਲ ਕਰੋ

1. Cursor ਇੱਥੋਂ ਡਾਊਨਲੋਡ ਕਰੋ [cursor.com](https://cursor.com)
2. ਇੰਸਟਾਲ ਕਰੋ ਅਤੇ ਸਾਈਨ ਇਨ ਕਰੋ

### Cursor ਕੌਂਫਿਗਰ ਕਰੋ

Cursor, Claude Desktop ਵਰਗਾ ਹੀ ਕੌਂਫਿਗਰੇਸ਼ਨ ਫਾਰਮੈਟ ਵਰਤਦਾ ਹੈ।

**ਕੌਂਫਿਗਰੇਸ਼ਨ ਫਾਈਲ ਦਾ ਟਿਕਾਣਾ:**
- **macOS**: `~/.cursor/mcp.json`
- **Windows**: `%USERPROFILE%\.cursor\mcp.json`
- **Linux**: `~/.cursor/mcp.json`

**ਕੌਂਫਿਗਰੇਸ਼ਨ ਦੀ ਉਦਾਹਰਨ:**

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

ਇਹ `github` ਐਂਟਰੀ GitHub ਦਾ ਅਧਿਕਾਰਤ ਰਿਮੋਟ MCP ਸਰਵਰ ਵਰਤਦੀ ਹੈ ([github/github-mcp-server](https://github.com/github/github-mcp-server)); ਪੁਰਾਣਾ `@modelcontextprotocol/server-github` npm ਪੈਕੇਜ ਆਰਕਾਈਵ ਕੀਤਾ ਗਿਆ ਹੈ ਅਤੇ ਹੁਣ ਸੰਭਾਲਿਆ ਨਹੀਂ ਜਾਂਦਾ। `${env:GITHUB_PAT}` ਤੁਹਾਡੇ ਵਾਤਾਵਰਣ ਵਿੱਚੋਂ GitHub ਨਿੱਜੀ ਪਹੁੰਚ ਟੋਕਨ ਲੈਂਦਾ ਹੈ, ਇਸ ਲਈ ਟੋਕਨ ਫਾਈਲ ਵਿੱਚ ਸੰਭਾਲਿਆ ਨਹੀਂ ਜਾਂਦਾ।

### Cursor ਵਿੱਚ MCP ਵਰਤਣਾ

1. Cursor ਦੀ AI ਚੈਟ ਖੋਲ੍ਹੋ (Ctrl+L / Cmd+L)
2. MCP ਟੂਲ ਆਪਣੇ ਆਪ ਸੁਝਾਵਾਂ ਵਿੱਚ ਦਿਖਾਈ ਦੇਣਗੇ
3. AI ਨੂੰ ਕਨੈਕਟ ਕੀਤੇ ਸਰਵਰਾਂ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੰਮ ਕਰਨ ਲਈ ਕਹੋ

---

## 4. Cline

**Cline** ਇੱਕ ਓਪਨ-ਸੋਰਸ ਕੋਡਿੰਗ ਏਜੰਟ ਹੈ ਜੋ VS Code ਐਕਸਟੈਂਸ਼ਨ, JetBrains ਪਲੱਗਇਨ ਅਤੇ ਕਮਾਂਡ-ਲਾਈਨ ਟੂਲ ਵਜੋਂ ਚੱਲਦਾ ਹੈ। ਤਿੰਨਾਂ ਵਿੱਚ MCP ਦਾ ਇੱਕੋ ਜਿਹਾ ਸਮਰਥਨ ਹੈ। ਹੇਠਾਂ ਦਿੱਤੇ ਭਾਗ CLI ਦੀ ਵਰਤੋਂ ਕਰਦੇ ਹਨ।

### Cline ਇੰਸਟਾਲ ਕਰੋ

```bash
npm install -g cline
```

### Cline ਕੌਂਫਿਗਰ ਕਰੋ

ਪਹਿਲਾਂ ਸਾਈਨ ਇਨ ਕਰੋ ਜਾਂ ਮਾਡਲ ਪ੍ਰਦਾਤਾ ਕੌਂਫਿਗਰ ਕਰੋ:

```bash
cline auth
```

ਇੰਟਰਐਕਟਿਵ ਵਿਜ਼ਾਰਡ ਨਾਲ MCP ਸਰਵਰ ਜੋੜੋ। stdio ਸਰਵਰ ਲਈ, ਇਸ ਤੋਂ ਬਾਅਦ ਆਉਣ ਵਾਲੀ ਹਰ ਚੀਜ਼ `--` ਕਮਾਂਡ ਅਤੇ ਇਸਦੇ ਆਰਗੂਮੈਂਟ ਹੁੰਦੇ ਹਨ; ਰਿਮੋਟ ਸਰਵਰਾਂ ਲਈ ਟ੍ਰਾਂਸਪੋਰਟ ਅਤੇ URL ਦਿਓ:

```bash
# stdio server started by Cline
cline mcp install calculator -- python /path/to/server.py

# remote Streamable HTTP server
cline mcp install my-remote-server --transport http http://localhost:8080/mcp

# open the MCP settings wizard
cline mcp
```

ਵਿਜ਼ਾਰਡ ਲਈ ਇੰਟਰਐਕਟਿਵ ਟਰਮੀਨਲ ਦੀ ਲੋੜ ਹੈ (TTY).

### Cline ਵਰਤਣਾ

```bash
# Start an interactive session
cline -i

# Single task
cline "Calculate the square root of 144 using the calculator"
```

ਵੇਖੋ `cline --help` ਅਤੇ [cline.bot](https://cline.bot) ਸਾਰੇ ਵਿਕਲਪਾਂ ਲਈ।

---

## 5. Windsurf

**Windsurf** ਇੱਕ ਹੋਰ AI-ਸੰਚਾਲਿਤ ਕੋਡ ਐਡੀਟਰ ਹੈ ਜੋ MCP ਦਾ ਸਮਰਥਨ ਕਰਦਾ ਹੈ।

### Windsurf ਕੌਂਫਿਗਰ ਕਰੋ

Windsurf ਹੁਣ Devin Desktop ਦਾ ਹਿੱਸਾ ਹੈ, ਅਤੇ ਇਸਦਾ MCP ਸੈੱਟਅੱਪ ਬਦਲ ਗਿਆ ਹੈ। MCP ਸਰਵਰ ਇੱਕ `mcp_config.json` ਫਾਈਲ ਵਿੱਚ ਕੌਂਫਿਗਰ ਕੀਤੇ ਜਾਂਦੇ ਹਨ, ਜੋ ਕਿਸੇ ਪ੍ਰੋਜੈਕਟ ਲਈ ਹੋ ਸਕਦੀ ਹੈ (ਅਤੇ ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ ਕਮਿਟ ਕੀਤੀ ਹੋਵੇ) ਜਾਂ ਤੁਹਾਡੇ ਯੂਜ਼ਰ ਲਈ। ਫਾਈਲ ਦੇ ਟਿਕਾਣੇ ਅਤੇ ਫਾਰਮੈਟ ਦਾ ਵੇਰਵਾ [MCP ਦਸਤਾਵੇਜ਼ਾਂ](https://docs.windsurf.com/windsurf/cascade/mcp)ਵਿੱਚ ਦਿੱਤਾ ਗਿਆ ਹੈ। ਇਹ stdio, Streamable HTTP ਅਤੇ SSE ਟ੍ਰਾਂਸਪੋਰਟਾਂ ਦਾ ਸਮਰਥਨ ਕਰਦਾ ਹੈ।

---

## ਟ੍ਰਾਂਸਪੋਰਟ ਕਿਸਮਾਂ ਦੀ ਤੁਲਨਾ

ਸਮਰਥਿਤ ਟ੍ਰਾਂਸਪੋਰਟਾਂ ਅਤੇ ਪ੍ਰੋਟੋਕੋਲ
ਸੰਸਕਰਣਾਂ ਲਈ ਹੋਸਟ ਦੇ ਮੌਜੂਦਾ ਦਸਤਾਵੇਜ਼ ਵੇਖੋ। MCP ਦੋ ਮਿਆਰੀ ਟ੍ਰਾਂਸਪੋਰਟ ਪਰਿਭਾਸ਼ਿਤ ਕਰਦਾ ਹੈ:

- **stdio** (ਸਟੈਂਡਰਡ ਇਨਪੁੱਟ/ਆਉਟਪੁੱਟ) ਹੋਸਟ ਨੂੰ ਉਸ ਵੱਲੋਂ ਸ਼ੁਰੂ ਕੀਤੀ ਲੋਕਲ ਪ੍ਰਕਿਰਿਆ ਨਾਲ ਕਨੈਕਟ ਕਰਦਾ ਹੈ।
- **Streamable HTTP** ਲੋਕਲ ਜਾਂ ਰਿਮੋਟ ਸਰਵਰ ਨਾਲ ਕਨੈਕਟ ਕਰ ਸਕਦਾ ਹੈ (ਐਂਡਪੌਇੰਟ ਆਮ ਤੌਰ 'ਤੇ
  `/mcp`).

ਪੁਰਾਣਾ HTTP+SSE (`/sse`) ਅਪ੍ਰਚਲਿਤ ਹੈ। ਕੁਝ ਹੋਸਟ ਪੁਰਾਣੇ
ਸਰਵਰਾਂ ਲਈ ਹਾਲੇ ਵੀ ਇਸਨੂੰ ਸਵੀਕਾਰਦੇ ਹਨ, ਪਰ ਨਵੇਂ ਸਰਵਰਾਂ ਨੂੰ Streamable HTTP ਵਰਤਣਾ ਚਾਹੀਦਾ ਹੈ।

---

## ਆਮ ਸਮੱਸਿਆ-ਨਿਵਾਰਨ

### ਸਰਵਰ ਸ਼ੁਰੂ ਨਹੀਂ ਹੁੰਦਾ

1. **ਪਹਿਲਾਂ ਸਰਵਰ ਦੀ ਦਸਤੀ ਜਾਂਚ ਕਰੋ:**
   ```bash
   # For Python
   python -m your_server_module
   
   # For Node.js
   node /path/to/server/index.js
   ```

2. **ਕਮਾਂਡ ਦਾ ਪਾਥ ਜਾਂਚੋ:**
   - ਜਿੱਥੇ ਸੰਭਵ ਹੋਵੇ ਪੂਰੇ ਪਾਥ ਵਰਤੋ
   - ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਐਗਜ਼ਿਕਿਊਟੇਬਲ ਤੁਹਾਡੇ PATH ਵਿੱਚ ਹੈ

3. **ਨਿਰਭਰਤਾਵਾਂ ਦੀ ਜਾਂਚ ਕਰੋ:**
   ```bash
   # Python
   pip list | grep mcp
   
   # Node.js
   npm list @modelcontextprotocol/server @modelcontextprotocol/client @modelcontextprotocol/core
   ```

### ਸਰਵਰ ਕਨੈਕਟ ਹੁੰਦਾ ਹੈ ਪਰ ਟੂਲ ਕੰਮ ਨਹੀਂ ਕਰਦੇ

1. **ਸਰਵਰ ਲੌਗ ਜਾਂਚੋ** - ਜ਼ਿਆਦਾਤਰ ਹੋਸਟਾਂ ਵਿੱਚ ਲੌਗਿੰਗ ਦੇ ਵਿਕਲਪ ਹੁੰਦੇ ਹਨ
2. **ਟੂਲ ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਦੀ ਜਾਂਚ ਕਰੋ** - ਜਾਂਚ ਲਈ MCP Inspector ਵਰਤੋ
3. **ਅਨੁਮਤੀਆਂ ਦੀ ਜਾਂਚ ਕਰੋ** - ਕੁਝ ਟੂਲਾਂ ਨੂੰ ਫਾਈਲਾਂ ਜਾਂ/ਨੈੱਟਵਰਕ ਤੱਕ ਪਹੁੰਚ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ

### ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਅੱਗੇ ਨਹੀਂ ਭੇਜੇ ਜਾਂਦੇ

- ਕੁਝ ਹੋਸਟ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲਾਂ ਨੂੰ ਫਿਲਟਰ ਕਰਦੇ ਹਨ
- ਵਰਤੋ `env` ਕੌਂਫਿਗਰੇਸ਼ਨ ਫੀਲਡ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ
- ਕੌਂਫਿਗਰੇਸ਼ਨ ਫਾਈਲਾਂ ਵਿੱਚ ਸੰਵੇਦਨਸ਼ੀਲ ਡਾਟਾ ਨਾ ਰੱਖੋ (ਸੀਕ੍ਰੇਟ ਪ੍ਰਬੰਧਨ ਵਰਤੋ)

---

## ਸੁਰੱਖਿਆ ਦੇ ਉੱਤਮ ਤਰੀਕੇ

1. **ਕਦੇ ਵੀ API ਕੁੰਜੀਆਂ ਕਮਿਟ ਨਾ ਕਰੋ** ਕੌਂਫਿਗਰੇਸ਼ਨ ਫਾਈਲਾਂ ਵਿੱਚ
2. **ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਵਰਤੋ** ਸੰਵੇਦਨਸ਼ੀਲ ਡਾਟਾ ਲਈ
3. **ਸਰਵਰ ਦੀਆਂ ਅਨੁਮਤੀਆਂ ਸੀਮਤ ਰੱਖੋ** ਸਿਰਫ਼ ਲੋੜੀਂਦੀਆਂ ਅਨੁਮਤੀਆਂ ਤੱਕ
4. **ਸਰਵਰ ਕੋਡ ਦੀ ਸਮੀਖਿਆ ਕਰੋ** ਆਪਣੇ ਸਿਸਟਮ ਤੱਕ ਪਹੁੰਚ ਦੇਣ ਤੋਂ ਪਹਿਲਾਂ
5. **ਮਨਜ਼ੂਰਸ਼ੁਦਾ ਸੂਚੀਆਂ ਵਰਤੋ** ਫਾਈਲ ਸਿਸਟਮ ਅਤੇ ਨੈੱਟਵਰਕ ਪਹੁੰਚ ਲਈ

## ਆਪਣੀ ਸਮਝ ਪਰਖੋ

ਕਿਸੇ ਸਰਵਰ ਨੂੰ ਹੋਸਟ ਨਾਲ ਜੋੜਨ ਤੋਂ ਪਹਿਲਾਂ ਉਸਦੀ ਸਮੀਖਿਆ ਕਿਉਂ ਕਰੋ? ਸਰਵਰ ਦੇ ਟੂਲ ਤੁਹਾਡੀ ਮਸ਼ੀਨ 'ਤੇ ਦਿੱਤੀਆਂ
ਅਨੁਮਤੀਆਂ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਫਾਈਲਾਂ ਜਾਂ ਨੈੱਟਵਰਕਾਂ ਤੱਕ ਪਹੁੰਚ ਕਰ ਸਕਦੇ ਹਨ।

## ਸਾਰ

ਇੱਕ MCP ਹੋਸਟ ਹਰ ਸਰਵਰ ਨਾਲ ਕਲਾਇੰਟ ਰਾਹੀਂ ਕਨੈਕਟ ਹੁੰਦਾ ਹੈ। ਅਜਿਹਾ ਟ੍ਰਾਂਸਪੋਰਟ ਚੁਣੋ
ਜਿਸਦਾ ਦੋਵੇਂ ਪਾਸੇ ਸਮਰਥਨ ਕਰਦੇ ਹੋਣ, ਅਤੇ ਕਨੈਕਟ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਸਰਵਰ ਦੀਆਂ ਅਨੁਮਤੀਆਂ ਦੀ ਸਮੀਖਿਆ ਕਰੋ।

---

## ਅੱਗੇ ਕੀ ਹੈ

ਵਾਪਸ ਜਾਓ [ਸਿੱਖਣ ਦੇ ਰਾਹ 'ਤੇ](../README.md#your-learning-path)। ਸੰਬੰਧਿਤ
ਸਮੱਗਰੀ ਲਈ ਵੇਖੋ [MCP Inspector](../13-mcp-inspector/README.md),
[ਤੁਹਾਡਾ ਪਹਿਲਾ ਸਰਵਰ](../01-first-server/README.md)ਜਾਂ
[ਉੱਨਤ ਵਿਸ਼ੇ](../../05-AdvancedTopics/README.md).

---

## ਵਾਧੂ ਸਰੋਤ

- [Claude Desktop MCP ਦਸਤਾਵੇਜ਼](https://docs.anthropic.com/en/docs/claude-desktop/mcp)
- [VS Code ਵਿੱਚ MCP ਸਰਵਰ ਵਰਤੋ](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)
- [MCP ਵਿਸ਼ੇਸ਼ਤਾ - ਟ੍ਰਾਂਸਪੋਰਟ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/)
- [Cursor MCP ਦਸਤਾਵੇਜ਼](https://cursor.com/docs/context/mcp)
- [ਅਧਿਕਾਰਤ MCP ਸਰਵਰ ਰਜਿਸਟਰੀ](https://github.com/modelcontextprotocol/servers)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->