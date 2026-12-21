# ಜನಪ್ರಿಯ MCP ಹೋಸ್ಟ್ ಕ್ಲೈಂಟ್‌ಗಳನ್ನು ಹೊಂದಿಸುವುದು

ಈ ಪಾಠವು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ಮಟ್ಟ:** ಆರಂಭಿಕ; ಐಚ್ಛಿಕ. **ಯೋಜಿತ ಸಮಯ:** 45–90 ನಿಮಿಷಗಳು, ಇದರಲ್ಲಿ
ಹೊಂದಿಸುವ ಸಮಯ ಸೇರಿಲ್ಲ. **ಪೂರ್ವಾಪೇಕ್ಷೆ:** [ನಿಮ್ಮ ಮೊದಲ ಸರ್ವರ್](../01-first-server/README.md).

**ಐಚ್ಛಿಕ ಮಾರ್ಗ:** ಇಲ್ಲಿಂದ [ನಿಮ್ಮ ಮೊದಲ ಸರ್ವರ್‌ಗೆ](../01-first-server/README.md);
ನಂತರ ಮರಳಿ [ಕಲಿಕಾ ಮಾರ್ಗಕ್ಕೆ](../README.md#your-learning-path).

> [!NOTE]
> ಈ ಮಾರ್ಗದರ್ಶಿಯಲ್ಲಿನ HTTP ಉದಾಹರಣೆಗಳು **Streamable HTTP** ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್ ಅನ್ನು ಬಳಸುತ್ತವೆ; ಇದು ಇಲ್ಲಿ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ:
> ಸರ್ವರ್‌ನ `/mcp` ಎಂಡ್‌ಪಾಯಿಂಟ್ (ಉದಾಹರಣೆಗೆ `http://localhost:8080/mcp`).
> ಹಳೆಯ HTTP+SSE ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್‌ನ (`/sse` ಎಂಡ್‌ಪಾಯಿಂಟ್) MCP ವಿವರಣೆಯಲ್ಲಿ ಅಸಮ್ಮತಿಗೊಂಡಿದೆ
> `2025-03-26`; ಇನ್ನೂ ವಲಸೆ ಮಾಡದ ಹಳೆಯ ಸರ್ವರ್‌ಗಳಿಗೆ ಮಾತ್ರ ಇದನ್ನು ಬಳಸಿ.
> ಈ `localhost` ಉದಾಹರಣೆಗಳು ಸ್ಥಳೀಯ ಬಳಕೆಗೆ ಮಾತ್ರ. ದೂರಸ್ಥ ಸರ್ವರ್‌ಗಳಿಗೆ HTTPS ಮತ್ತು
> ಸೂಕ್ತ ದೃಢೀಕರಣ ಮತ್ತು ಅಧಿಕಾರೀಕರಣ ಅಗತ್ಯ.

ಜನಪ್ರಿಯ AI ಹೋಸ್ಟ್ ಅಪ್ಲಿಕೇಶನ್‌ಗಳೊಂದಿಗೆ MCP ಸರ್ವರ್‌ಗಳನ್ನು ಹೇಗೆ ಸಂರಚಿಸಿ ಬಳಸಬೇಕು ಎಂಬುದನ್ನು ಈ ಮಾರ್ಗದರ್ಶಿ ವಿವರಿಸುತ್ತದೆ.
ಪ್ರತಿಯೊಂದು ಹೋಸ್ಟ್‌ಗೂ ತನ್ನದೇ ಸಂರಚನಾ ವಿಧಾನವಿದೆ. ಸರ್ವರ್‌ನ ಪ್ರೋಟೋಕಾಲ್ ಪರಿಷ್ಕರಣೆ ಮತ್ತು ವೈಶಿಷ್ಟ್ಯಗಳಿಗೆ ಬೆಂಬಲವಿದೆಯೇ ಎಂದು ಅದರ
ದಸ್ತಾವೇಜನ್ನು ಪರಿಶೀಲಿಸಿ.

## ನೀವು ಕಲಿಯುವ ವಿಷಯಗಳು

ಹೋಸ್ಟ್ ಮತ್ತು ಅದರ MCP ಕ್ಲೈಂಟ್‌ಗಳನ್ನು ಗುರುತಿಸಿ, ಸ್ಥಳೀಯ ಅಥವಾ HTTP ಸಂಪರ್ಕವನ್ನು ಆಯ್ಕೆಮಾಡಿ,
ಸಂಪರ್ಕಿಸುವ ಮೊದಲು ಸರ್ವರ್‌ಗೆ ಅಗತ್ಯವಿರುವ ಅನುಮತಿಗಳನ್ನು ಪರಿಶೀಲಿಸಿ.

## MCP ಹೋಸ್ಟ್ ಎಂದರೇನು?

ಒಂದು **MCP ಹೋಸ್ಟ್** ಎಂದರೆ ತಾನು ಸಂಪರ್ಕಿಸುವ ಪ್ರತಿಯೊಂದು
ಸರ್ವರ್‌ಗಾಗಿ MCP ಕ್ಲೈಂಟ್ ರಚಿಸುವ AI ಅಪ್ಲಿಕೇಶನ್. ನೀವು ಬಳಸುವ ಇಂಟರ್‌ಫೇಸ್ ಹೋಸ್ಟ್; ಕ್ಲೈಂಟ್‌ಗಳು
ಉಪಕರಣಗಳು ಮತ್ತು ಡೇಟಾವನ್ನು ಒದಗಿಸುವ ಸರ್ವರ್‌ಗಳೊಂದಿಗೆ ಸಂದೇಶಗಳನ್ನು ವಿನಿಮಯ ಮಾಡಿಕೊಳ್ಳುತ್ತವೆ.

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

## ಪೂರ್ವಾಪೇಕ್ಷೆಗಳು

- ಸಂಪರ್ಕಿಸಲು ಒಂದು MCP ಸರ್ವರ್ (ನೋಡಿ [Module 3.1 - First Server](../01-first-server/README.md))
- ನಿಮ್ಮ ಸಿಸ್ಟಂನಲ್ಲಿ ಹೋಸ್ಟ್ ಅಪ್ಲಿಕೇಶನ್ ಸ್ಥಾಪಿತವಾಗಿರಬೇಕು
- JSON ಸಂರಚನಾ ಫೈಲ್‌ಗಳ ಕುರಿತು ಮೂಲಭೂತ ಪರಿಚಯ

---

## 1. Claude Desktop

**Claude Desktop** MCPಗೆ ಸ್ಥಳೀಯ ಬೆಂಬಲವಿರುವ Anthropic‌ನ ಅಧಿಕೃತ ಡೆಸ್ಕ್‌ಟಾಪ್ ಅಪ್ಲಿಕೇಶನ್.

### Claude Desktop ಸ್ಥಾಪಿಸಿ

1. ಇಲ್ಲಿಂದ Claude Desktop ಡೌನ್‌ಲೋಡ್ ಮಾಡಿ: [claude.ai/ಡೌನ್‌ಲೋಡ್](https://claude.ai/download)
2. ಸ್ಥಾಪಿಸಿ, ನಿಮ್ಮ Anthropic ಖಾತೆಯೊಂದಿಗೆ ಸೈನ್ ಇನ್ ಮಾಡಿ

### Claude Desktop ಸಂರಚಿಸಿ

MCP ಸರ್ವರ್‌ಗಳನ್ನು ನಿರ್ದಿಷ್ಟಪಡಿಸಲು Claude Desktop JSON ಸಂರಚನಾ ಫೈಲ್ ಬಳಸುತ್ತದೆ.
ಕೆಳಗಿನ ಪಥಗಳು ಮತ್ತು ಉದಾಹರಣೆಯ ಸರ್ವರ್ ಹೆಸರುಗಳು ತಾತ್ಕಾಲಿಕವಾಗಿವೆ; ಅವುಗಳ ಬದಲು ನೀವು ಸ್ಥಾಪಿಸಿರುವ ಸರ್ವರ್‌ಗಳ
ಆಜ್ಞೆಗಳನ್ನು ನಮೂದಿಸಿ. ಪ್ರತಿ ಆಜ್ಞೆಯನ್ನು ಚಲಾಯಿಸುವ ಮೊದಲು ಪರಿಶೀಲಿಸಿ.

**ಸಂರಚನಾ ಫೈಲ್ ಸ್ಥಳ:**
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **Linux**: `~/.config/Claude/claude_desktop_config.json`

**ಸಂರಚನೆಯ ಉದಾಹರಣೆ:**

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

### ಸಂರಚನಾ ಆಯ್ಕೆಗಳು

| ಕ್ಷೇತ್ರ | ವಿವರಣೆ | ಉದಾಹರಣೆ |
|-------|-------------|---------|
| `command` | ಚಲಾಯಿಸಬೇಕಾದ ಎಕ್ಸಿಕ್ಯೂಟಬಲ್ | `"python"`, `"node"`, `"npx"` |
| `args` | ಆಜ್ಞಾ ಸಾಲಿನ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳು | `["-m", "my_server"]` |
| `env` | ಪರಿಸರ ವೇರಿಯೇಬಲ್‌ಗಳು | `{"API_KEY": "xxx"}` |
| `cwd` | ಕಾರ್ಯನಿರ್ವಹಣಾ ಡೈರೆಕ್ಟರಿ | `"/path/to/server"` |

> **ದೂರಸ್ಥ ಸರ್ವರ್‌ಗಳು:** `claude_desktop_config.json` ಸ್ಥಳೀಯ (stdio)
> ಸರ್ವರ್‌ಗಳನ್ನು ಪ್ರಾರಂಭಿಸುತ್ತದೆ. Claude Desktop ಅನ್ನು ದೂರಸ್ಥ Streamable HTTP ಸರ್ವರ್‌ಗೆ ಸಂಪರ್ಕಿಸಲು, ತೆರೆಯಿರಿ
> **Settings → Connectors → Add custom connector** ಮತ್ತು ಸರ್ವರ್‌ನ
> `https://.../mcp` URL ನಮೂದಿಸಿ. ನೋಡಿ [ದೂರಸ್ಥ MCP ಸರ್ವರ್‌ಗಳಿಗೆ ಸಂಪರ್ಕಿಸುವುದು](https://modelcontextprotocol.io/docs/develop/connect-remote-servers).

### ನಿಮ್ಮ ಸೆಟಪ್ ಪರೀಕ್ಷಿಸುವುದು

1. ಸಂರಚನಾ ಫೈಲ್ ಉಳಿಸಿ
2. Claude Desktop ಅನ್ನು ಸಂಪೂರ್ಣವಾಗಿ ಮರುಪ್ರಾರಂಭಿಸಿ (ನಿರ್ಗಮಿಸಿ ಮತ್ತೆ ತೆರೆಯಿರಿ)
3. ಹೊಸ ಸಂಭಾಷಣೆ ತೆರೆಯಿರಿ
4. ಸಂಪರ್ಕಿತ ಸರ್ವರ್‌ಗಳನ್ನು ಸೂಚಿಸುವ 🔌 ಐಕಾನ್‌ಗಾಗಿ ನೋಡಿ
5. ನಿಮ್ಮ ಉಪಕರಣಗಳಲ್ಲಿ ಒಂದನ್ನು ಬಳಸುವಂತೆ Claude‌ಗೆ ಕೇಳಿ

### Claude Desktop ದೋಷನಿವಾರಣೆ

**ಸರ್ವರ್ ಕಾಣಿಸುತ್ತಿಲ್ಲ:**
- JSON ವ್ಯಾಲಿಡೇಟರ್‌ನಿಂದ ಸಂರಚನಾ ಫೈಲ್‌ನ ಸಿಂಟ್ಯಾಕ್ಸ್ ಪರಿಶೀಲಿಸಿ
- ಆಜ್ಞೆಯ ಪಥ ಸರಿಯಾಗಿದೆಯೇ ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ
- Claude Desktop ಲಾಗ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಿ: Help → Show Logs

**ಪ್ರಾರಂಭಿಸುವಾಗ ಸರ್ವರ್ ಕ್ರ್ಯಾಶ್ ಆಗುತ್ತದೆ:**
- ಮೊದಲು ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ ಸರ್ವರ್ ಅನ್ನು ಕೈಯಾರೆ ಪರೀಕ್ಷಿಸಿ
- ಪರಿಸರ ವೇರಿಯೇಬಲ್‌ಗಳನ್ನು ಸರಿಯಾಗಿ ಹೊಂದಿಸಲಾಗಿದೆ ಎಂದು ಪರಿಶೀಲಿಸಿ
- ಎಲ್ಲ ಅವಲಂಬನೆಗಳನ್ನು ಸ್ಥಾಪಿಸಲಾಗಿದೆ ಎಂದು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ

---

## 2. GitHub Copilot ಜೊತೆಗೆ VS Code

GitHub Copilot Chat ವಿಸ್ತರಣೆಗಳ ಮೂಲಕ VS Code MCPಗೆ ಬೆಂಬಲ ನೀಡುತ್ತದೆ.

### VS Code ಪೂರ್ವಾಪೇಕ್ಷೆಗಳು

1. VS Code 1.99+ ಸ್ಥಾಪಿತವಾಗಿರಬೇಕು
2. GitHub Copilot ವಿಸ್ತರಣೆ ಸ್ಥಾಪಿತವಾಗಿರಬೇಕು
3. GitHub Copilot Chat ವಿಸ್ತರಣೆ ಸ್ಥಾಪಿತವಾಗಿರಬೇಕು

### VS Code ಸಂರಚಿಸಿ

ಹೊಸ Copilot ಸೆಷನ್‌ಗಾಗಿ, [VS Code ಪಾಠ](../04-vscode/README.md)
ಅನುಸರಿಸಿ ಮತ್ತು ಸ್ಥಳೀಯ Copilot ಸಂರಚನೆಯನ್ನು ಬಳಸಿ. ಕೆಳಗಿನ ಉದಾಹರಣೆಗಳು ಹಳೆಯ
ಎಡಿಟರ್-ನಿರ್ವಹಿತ ಸ್ವರೂಪವನ್ನು ಬಳಸುತ್ತವೆ; ಇದು ಅಸಮ್ಮತಿಗೊಂಡ Local harness‌ಗಾಗಿ. ಅರ್ಹವಾದ ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ
ಎಂಟ್ರಿಗಳನ್ನು Copilot‌ಗೆ ಫಾರ್ವರ್ಡ್ ಮಾಡಬಹುದು. ವಿಭಿನ್ನ ಸ್ವರೂಪಗಳು ಮತ್ತು ಮಿತಿಗಳಿಗಾಗಿ [ಸಂರಚನಾ ಉಲ್ಲೇಖ](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
ನೋಡಿ.

**ಹಳೆಯ ವರ್ಕ್‌ಸ್ಪೇಸ್ ಸಂರಚನೆ** (`.vscode/mcp.json`):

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

ಬಳಸಿ `"type": "http"` Streamable HTTP ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್ ಬಳಸುವ ಸರ್ವರ್‌ಗಳಿಗಾಗಿ, ಮತ್ತು `"type": "sse"` ಹಳೆಯ HTTP+SSE ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್ ಬಳಸುತ್ತಿರುವ ಸರ್ವರ್‌ಗಳಿಗೆ ಮಾತ್ರ ಬಳಸಿ.

**ಹಳೆಯ ಬಳಕೆದಾರ ಸಂರಚನೆ:** ಎಡಿಟರ್-ನಿರ್ವಹಿತ ಬಳಕೆದಾರ ಎಂಟ್ರಿಗಳು ಇದೇ
`servers` ಸ್ವರೂಪವನ್ನು ಬಳಸುತ್ತವೆ; ಉದಾಹರಣೆಗೆ:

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

ನೋಡಿ [VS Code‌ನಲ್ಲಿ MCP ಸರ್ವರ್‌ಗಳನ್ನು ಬಳಸಿ](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) ಎಲ್ಲ ಆಯ್ಕೆಗಳಿಗಾಗಿ.

### VS Code‌ನಲ್ಲಿ MCP ಬಳಸುವುದು

1. ಚಾಟ್ ಸೆಷನ್ ತೆರೆಯಿರಿ ಮತ್ತು ಆಯ್ಕೆಮಾಡಿ **Copilot** ಸೆಷನ್ ಗುರಿಯಾಗಿ.
2. ಚಾಟ್ ಇನ್‌ಪುಟ್‌ನಲ್ಲಿ **Configure Tools** ಆಯ್ಕೆಮಾಡಿ; MCP ಉಪಕರಣಗಳನ್ನು ವೀಕ್ಷಿಸಿ ಅವುಗಳನ್ನು ಸಕ್ರಿಯಗೊಳಿಸಿ ಅಥವಾ ನಿಷ್ಕ್ರಿಯಗೊಳಿಸಿ
3. ಉಪಕರಣಗಳನ್ನು ಬಳಸಲು ಸಹಜ ಭಾಷೆಯಲ್ಲಿ ಸೂಚಿಸಿ: "ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಬಳಸಿ 25 * 48 ಅನ್ನು ಲೆಕ್ಕಹಾಕಿ"

### VS Code ದೋಷನಿವಾರಣೆ

**MCP ಸರ್ವರ್‌ಗಳು ಲೋಡ್ ಆಗುತ್ತಿಲ್ಲ:**
- ದೋಷ ಲಾಗ್‌ಗಳಿಗಾಗಿ Output ಫಲಕ → "MCP" ಪರಿಶೀಲಿಸಿ
- ವಿಂಡೋ ಮರುಲೋಡ್ ಮಾಡಿ: Ctrl+Shift+P → "Developer: Reload Window"
- ಮೊದಲು ಸರ್ವರ್ ಸ್ವತಂತ್ರವಾಗಿ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆಯೇ ಪರಿಶೀಲಿಸಿ

---

## 3. Cursor

**Cursor** ಅಂತರ್ನಿರ್ಮಿತ MCP ಬೆಂಬಲವಿರುವ AI-ಕೇಂದ್ರಿತ ಕೋಡ್ ಎಡಿಟರ್ ಆಗಿದೆ.

### Cursor ಸ್ಥಾಪಿಸಿ

1. ಇಲ್ಲಿಂದ Cursor ಡೌನ್‌ಲೋಡ್ ಮಾಡಿ: [cursor.com](https://cursor.com)
2. ಸ್ಥಾಪಿಸಿ, ಸೈನ್ ಇನ್ ಮಾಡಿ

### Cursor ಸಂರಚಿಸಿ

Cursor, Claude Desktop‌ಗೆ ಹೋಲುವ ಸಂರಚನಾ ಸ್ವರೂಪವನ್ನು ಬಳಸುತ್ತದೆ.

**ಸಂರಚನಾ ಫೈಲ್ ಸ್ಥಳ:**
- **macOS**: `~/.cursor/mcp.json`
- **Windows**: `%USERPROFILE%\.cursor\mcp.json`
- **Linux**: `~/.cursor/mcp.json`

**ಸಂರಚನೆಯ ಉದಾಹರಣೆ:**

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

ಈ `github` ಎಂಟ್ರಿಯು GitHub‌ನ ಅಧಿಕೃತ ದೂರಸ್ಥ MCP ಸರ್ವರ್ ಅನ್ನು ಬಳಸುತ್ತದೆ ([github/github-mcp-server](https://github.com/github/github-mcp-server)); ಹಳೆಯ `@modelcontextprotocol/server-github` npm ಪ್ಯಾಕೇಜ್ ಆರ್ಕೈವ್ ಮಾಡಲ್ಪಟ್ಟಿದ್ದು, ನಿರ್ವಹಣೆಯಲ್ಲಿಲ್ಲ. `${env:GITHUB_PAT}` ಇದು GitHub ವೈಯಕ್ತಿಕ ಪ್ರವೇಶ ಟೋಕನ್ ಅನ್ನು ನಿಮ್ಮ ಪರಿಸರದಿಂದ ಓದುತ್ತದೆ; ಆದ್ದರಿಂದ ಟೋಕನ್ ಫೈಲ್‌ನಲ್ಲಿ ಸಂಗ್ರಹವಾಗುವುದಿಲ್ಲ.

### Cursor‌ನಲ್ಲಿ MCP ಬಳಸುವುದು

1. Cursor‌ನ AI ಚಾಟ್ ತೆರೆಯಿರಿ (Ctrl+L / Cmd+L)
2. MCP ಉಪಕರಣಗಳು ಸೂಚನೆಗಳಲ್ಲಿ ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಕಾಣಿಸುತ್ತವೆ
3. ಸಂಪರ್ಕಿತ ಸರ್ವರ್‌ಗಳನ್ನು ಬಳಸಿಕೊಂಡು ಕಾರ್ಯಗಳನ್ನು ನಿರ್ವಹಿಸಲು AIಗೆ ಕೇಳಿ

---

## 4. Cline

**Cline** VS Code ವಿಸ್ತರಣೆ, JetBrains ಪ್ಲಗಿನ್ ಮತ್ತು ಆಜ್ಞಾ ಸಾಲಿನ ಉಪಕರಣವಾಗಿ ಕಾರ್ಯನಿರ್ವಹಿಸುವ ಮುಕ್ತ-ಮೂಲ ಕೋಡಿಂಗ್ ಏಜೆಂಟ್. ಇವೆಲ್ಲವೂ ಒಂದೇ MCP ಬೆಂಬಲವನ್ನು ಹಂಚಿಕೊಳ್ಳುತ್ತವೆ. ಕೆಳಗಿನ ವಿಭಾಗಗಳು CLI ಅನ್ನು ಬಳಸುತ್ತವೆ.

### Cline ಸ್ಥಾಪಿಸಿ

```bash
npm install -g cline
```

### Cline ಸಂರಚಿಸಿ

ಮೊದಲು ಸೈನ್ ಇನ್ ಮಾಡಿ ಅಥವಾ ಮಾದರಿ ಪೂರೈಕೆದಾರರನ್ನು ಸಂರಚಿಸಿ:

```bash
cline auth
```

ಸಂವಾದಾತ್ಮಕ ವಿಝಾರ್ಡ್ ಬಳಸಿ MCP ಸರ್ವರ್‌ಗಳನ್ನು ಸೇರಿಸಿ. stdio ಸರ್ವರ್‌ಗಾಗಿ, ಇದರ ನಂತರದ ಎಲ್ಲವೂ `--` ಆಜ್ಞೆ ಮತ್ತು ಅದರ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳು; ದೂರಸ್ಥ ಸರ್ವರ್‌ಗಳಿಗೆ ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್ ಮತ್ತು URL ಅಗತ್ಯ:

```bash
# stdio server started by Cline
cline mcp install calculator -- python /path/to/server.py

# remote Streamable HTTP server
cline mcp install my-remote-server --transport http http://localhost:8080/mcp

# open the MCP settings wizard
cline mcp
```

ವಿಝಾರ್ಡ್‌ಗೆ ಸಂವಾದಾತ್ಮಕ ಟರ್ಮಿನಲ್ ಅಗತ್ಯವಿದೆ (TTY).

### Cline ಬಳಸುವುದು

```bash
# Start an interactive session
cline -i

# Single task
cline "Calculate the square root of 144 using the calculator"
```

ನೋಡಿ `cline --help` ಮತ್ತು [cline.bot](https://cline.bot) ಎಲ್ಲ ಆಯ್ಕೆಗಳಿಗಾಗಿ.

---

## 5. Windsurf

**Windsurf** MCP ಬೆಂಬಲವಿರುವ ಮತ್ತೊಂದು AI-ಚಾಲಿತ ಕೋಡ್ ಎಡಿಟರ್ ಆಗಿದೆ.

### Windsurf ಸಂರಚಿಸಿ

Windsurf ಈಗ Devin Desktop‌ನ ಭಾಗವಾಗಿದೆ; ಅದರ MCP ಸೆಟಪ್ ಬದಲಾಗಿದೆ. MCP ಸರ್ವರ್‌ಗಳನ್ನು ಒಂದು `mcp_config.json` ಫೈಲ್‌ನಲ್ಲಿ ಸಂರಚಿಸಲಾಗುತ್ತದೆ; ಅದು ಪ್ರಾಜೆಕ್ಟ್‌ಗಾಗಿ ಇರಬಹುದು (ಮತ್ತು ರೆಪೊಸಿಟರಿಗೆ ಸೇರಿಸಲ್ಪಟ್ಟಿರಬಹುದು) ಅಥವಾ ನಿಮ್ಮ ಬಳಕೆದಾರರಿಗಾಗಿ ಇರಬಹುದು. ಫೈಲ್ ಸ್ಥಳಗಳು ಮತ್ತು ಸ್ವರೂಪವನ್ನು [MCP ದಸ್ತಾವೇಜಿನಲ್ಲಿ](https://docs.windsurf.com/windsurf/cascade/mcp)ವಿವರಿಸಲಾಗಿದೆ. ಇದು stdio, Streamable HTTP ಮತ್ತು SSE ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್‌ಗಳನ್ನು ಬೆಂಬಲಿಸುತ್ತದೆ.

---

## ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್ ಪ್ರಕಾರಗಳ ಹೋಲಿಕೆ

ಬೆಂಬಲಿತ ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್‌ಗಳು ಮತ್ತು ಪ್ರೋಟೋಕಾಲ್
ಆವೃತ್ತಿಗಳಿಗಾಗಿ ಹೋಸ್ಟ್‌ನ ಪ್ರಸ್ತುತ ದಸ್ತಾವೇಜನ್ನು ಪರಿಶೀಲಿಸಿ. MCP ಎರಡು ಪ್ರಮಾಣಿತ ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್‌ಗಳನ್ನು ವ್ಯಾಖ್ಯಾನಿಸುತ್ತದೆ:

- **stdio** (ಪ್ರಮಾಣಿತ ಇನ್‌ಪುಟ್/ಔಟ್‌ಪುಟ್) ಹೋಸ್ಟ್ ಪ್ರಾರಂಭಿಸುವ ಸ್ಥಳೀಯ ಪ್ರಕ್ರಿಯೆಗೆ ಸಂಪರ್ಕಿಸುತ್ತದೆ.
- **Streamable HTTP** ಸ್ಥಳೀಯ ಅಥವಾ ದೂರಸ್ಥ ಸರ್ವರ್‌ಗೆ ಸಂಪರ್ಕಿಸಬಹುದು (ಎಂಡ್‌ಪಾಯಿಂಟ್ ಸಾಮಾನ್ಯವಾಗಿ
  `/mcp`).

ಹಳೆಯ HTTP+SSE (`/sse`) ಅಸಮ್ಮತಿಗೊಂಡಿದೆ. ಕೆಲವು ಹೋಸ್ಟ್‌ಗಳು ಹಳೆಯ
ಸರ್ವರ್‌ಗಳಿಗಾಗಿ ಇದನ್ನು ಇನ್ನೂ ಸ್ವೀಕರಿಸುತ್ತವೆ; ಆದರೆ ಹೊಸ ಸರ್ವರ್‌ಗಳು Streamable HTTP ಬಳಸಬೇಕು.

---

## ಸಾಮಾನ್ಯ ದೋಷನಿವಾರಣೆ

### ಸರ್ವರ್ ಪ್ರಾರಂಭವಾಗುತ್ತಿಲ್ಲ

1. **ಮೊದಲು ಸರ್ವರ್ ಅನ್ನು ಕೈಯಾರೆ ಪರೀಕ್ಷಿಸಿ:**
   ```bash
   # For Python
   python -m your_server_module
   
   # For Node.js
   node /path/to/server/index.js
   ```

2. **ಆಜ್ಞೆಯ ಪಥ ಪರಿಶೀಲಿಸಿ:**
   - ಸಾಧ್ಯವಾದಾಗ ಸಂಪೂರ್ಣ ಪಥಗಳನ್ನು ಬಳಸಿ
   - ಎಕ್ಸಿಕ್ಯೂಟಬಲ್ ನಿಮ್ಮ PATH‌ನಲ್ಲಿದೆ ಎಂದು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ

3. **ಅವಲಂಬನೆಗಳನ್ನು ಪರಿಶೀಲಿಸಿ:**
   ```bash
   # Python
   pip list | grep mcp
   
   # Node.js
   npm list @modelcontextprotocol/server @modelcontextprotocol/client @modelcontextprotocol/core
   ```

### ಸರ್ವರ್ ಸಂಪರ್ಕಗೊಳ್ಳುತ್ತದೆ, ಆದರೆ ಉಪಕರಣಗಳು ಕಾರ್ಯನಿರ್ವಹಿಸುವುದಿಲ್ಲ

1. **ಸರ್ವರ್ ಲಾಗ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಿ** - ಹೆಚ್ಚಿನ ಹೋಸ್ಟ್‌ಗಳಲ್ಲಿ ಲಾಗಿಂಗ್ ಆಯ್ಕೆಗಳಿವೆ
2. **ಉಪಕರಣಗಳ ನೋಂದಣಿಯನ್ನು ಪರಿಶೀಲಿಸಿ** - ಪರೀಕ್ಷಿಸಲು MCP Inspector ಬಳಸಿ
3. **ಅನುಮತಿಗಳನ್ನು ಪರಿಶೀಲಿಸಿ** - ಕೆಲವು ಉಪಕರಣಗಳಿಗೆ ಫೈಲ್/ಮತ್ತು ನೆಟ್‌ವರ್ಕ್ ಪ್ರವೇಶ ಬೇಕಾಗುತ್ತದೆ

### ಪರಿಸರ ವೇರಿಯೇಬಲ್‌ಗಳನ್ನು ರವಾನಿಸಲಾಗುತ್ತಿಲ್ಲ

- ಕೆಲವು ಹೋಸ್ಟ್‌ಗಳು ಪರಿಸರ ವೇರಿಯೇಬಲ್‌ಗಳನ್ನು ಶೋಧಿಸುತ್ತವೆ
- ಸ್ಪಷ್ಟವಾಗಿ `env` ಸಂರಚನಾ ಕ್ಷೇತ್ರವನ್ನು ಬಳಸಿ
- ಸಂರಚನಾ ಫೈಲ್‌ಗಳಲ್ಲಿ ಸೂಕ್ಷ್ಮ ಮಾಹಿತಿಯನ್ನು ಇರಿಸಬೇಡಿ (ರಹಸ್ಯ ನಿರ್ವಹಣೆಯನ್ನು ಬಳಸಿ)

---

## ಭದ್ರತಾ ಉತ್ತಮ ಅಭ್ಯಾಸಗಳು

1. **API ಕೀಗಳನ್ನು ಎಂದಿಗೂ ಕಮಿಟ್ ಮಾಡಬೇಡಿ** ಸಂರಚನಾ ಫೈಲ್‌ಗಳಿಗೆ
2. **ಪರಿಸರ ವೇರಿಯೇಬಲ್‌ಗಳನ್ನು ಬಳಸಿ** ಸೂಕ್ಷ್ಮ ಮಾಹಿತಿಗಾಗಿ
3. **ಸರ್ವರ್ ಅನುಮತಿಗಳನ್ನು ಮಿತಿಗೊಳಿಸಿ** ಅಗತ್ಯವಿರುವಷ್ಟಕ್ಕೆ ಮಾತ್ರ
4. **ಸರ್ವರ್ ಕೋಡ್ ಪರಿಶೀಲಿಸಿ** ನಿಮ್ಮ ಸಿಸ್ಟಂಗೆ ಪ್ರವೇಶ ನೀಡುವ ಮೊದಲು
5. **ಅನುಮತಿಪಟ್ಟಿಗಳನ್ನು ಬಳಸಿ** ಫೈಲ್ ಸಿಸ್ಟಂ ಮತ್ತು ನೆಟ್‌ವರ್ಕ್ ಪ್ರವೇಶಕ್ಕಾಗಿ

## ನಿಮ್ಮ ತಿಳುವಳಿಕೆಯನ್ನು ಪರಿಶೀಲಿಸಿ

ಹೋಸ್ಟ್‌ಗೆ ಸರ್ವರ್ ಸೇರಿಸುವ ಮೊದಲು ಅದನ್ನು ಏಕೆ ಪರಿಶೀಲಿಸಬೇಕು? ಸರ್ವರ್‌ನ ಉಪಕರಣಗಳು
ನಿಮ್ಮ ಯಂತ್ರದಲ್ಲಿ ನೀಡಿರುವ ಅನುಮತಿಗಳನ್ನು ಬಳಸಿಕೊಂಡು ಫೈಲ್‌ಗಳು ಅಥವಾ ನೆಟ್‌ವರ್ಕ್‌ಗಳನ್ನು ಪ್ರವೇಶಿಸಬಹುದು.

## ಸಾರಾಂಶ

MCP ಹೋಸ್ಟ್ ಪ್ರತಿ ಸರ್ವರ್‌ಗೆ ಕ್ಲೈಂಟ್ ಮೂಲಕ ಸಂಪರ್ಕಿಸುತ್ತದೆ. ಎರಡೂ ಬದಿಗಳು ಬೆಂಬಲಿಸುವ ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್ ಆಯ್ಕೆಮಾಡಿ
ಮತ್ತು ಸಂಪರ್ಕಿಸುವ ಮೊದಲು ಸರ್ವರ್‌ನ ಅನುಮತಿಗಳನ್ನು ಪರಿಶೀಲಿಸಿ.

---

## ಮುಂದೇನು

ಮರಳಿ ಹೋಗಿ [ಕಲಿಕಾ ಮಾರ್ಗಕ್ಕೆ](../README.md#your-learning-path). ಸಂಬಂಧಿತ
ವಿಷಯಗಳಿಗಾಗಿ ನೋಡಿ: [MCP Inspector](../13-mcp-inspector/README.md),
[ನಿಮ್ಮ ಮೊದಲ ಸರ್ವರ್](../01-first-server/README.md)ಅಥವಾ
[ಸುಧಾರಿತ ವಿಷಯಗಳು](../../05-AdvancedTopics/README.md).

---

## ಹೆಚ್ಚುವರಿ ಸಂಪನ್ಮೂಲಗಳು

- [Claude Desktop MCP ದಸ್ತಾವೇಜು](https://docs.anthropic.com/en/docs/claude-desktop/mcp)
- [VS Code‌ನಲ್ಲಿ MCP ಸರ್ವರ್‌ಗಳನ್ನು ಬಳಸಿ](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)
- [MCP Specification - Transports](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/)
- [Cursor MCP ದಸ್ತಾವೇಜು](https://cursor.com/docs/context/mcp)
- [ಅಧಿಕೃತ MCP ಸರ್ವರ್‌ಗಳ ನೋಂದಣಿ](https://github.com/modelcontextprotocol/servers)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->