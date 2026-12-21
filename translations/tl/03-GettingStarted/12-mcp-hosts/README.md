# Pag-set Up ng Mga Sikat na MCP Host Client

Tinutukoy ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Antas:** Baguhan; opsyonal. **Tinatayang tagal:** 45–90 minuto, hindi kasama ang
pag-set up. **Kinakailangan:** [Ang una mong server](../01-first-server/README.md).

**Opsyonal na landas:** Mula sa [una mong server](../01-first-server/README.md);
pagkatapos ay bumalik sa [landas ng pagkatuto](../README.md#your-learning-path).

> [!NOTE]
> Ginagamit ng mga HTTP halimbawa sa gabay na ito ang **Streamable HTTP** transport, na inihahatid sa
> ng server na `/mcp` endpoint (halimbawa, `http://localhost:8080/mcp`). Ang
> mas lumang HTTP+SSE transport (`/sse` endpoint) ay hindi na ginagamit ayon sa MCP spec
> `2025-03-26`; gamitin lamang ito para sa mga lumang server na hindi pa lumilipat.
> Ang `localhost` mga halimbawa ay para lamang sa lokal na paggamit. Kailangan ng mga remote server ang HTTPS at
> naaangkop na pagpapatotoo at awtorisasyon.

Saklaw ng gabay na ito kung paano mag-configure at gumamit ng mga MCP server sa mga sikat na AI host
application. May sariling paraan ng configuration ang bawat host. Tingnan ang
dokumentasyon nito para sa suporta sa rebisyon ng protocol at mga feature ng server.

## Ang matututunan mo

Tukuyin ang host at mga MCP client nito, pumili ng lokal o HTTP na koneksyon, at
suriin ang mga pahintulot na kailangan ng server bago kumonekta.

## Ano ang MCP Host?

Ang **MCP host** ay isang AI application na gumagawa ng MCP client para sa bawat
server na kinokonektahan nito. Ang host ang interface na ginagamit mo; ang mga client
ay nagpapalitan ng mga mensahe sa mga server na nagbibigay ng mga tool at data.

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

## Mga Kinakailangan

- Isang MCP server na kokonektahan (tingnan ang [Module 3.1 - First Server](../01-first-server/README.md))
- Naka-install na host application sa iyong system
- Pangunahing kaalaman sa mga JSON configuration file

---

## 1. Claude Desktop

**Claude Desktop** ang opisyal na desktop application ng Anthropic na may likas na suporta sa MCP.

### I-install ang Claude Desktop

1. I-download ang Claude Desktop mula sa [claude.ai/download](https://claude.ai/download)
2. I-install ito at mag-sign in gamit ang iyong Anthropic account

### I-configure ang Claude Desktop

Gumagamit ang Claude Desktop ng JSON configuration file para tukuyin ang mga MCP server.
Mga placeholder ang mga path at halimbawang pangalan ng server sa ibaba; palitan ang mga ito ng
mga command para sa mga server na na-install mo. Suriin ang bawat command bago ito patakbuhin.

**Lokasyon ng configuration file:**
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **Linux**: `~/.config/Claude/claude_desktop_config.json`

**Halimbawang configuration:**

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

### Mga Opsyon sa Configuration

| Field | Paglalarawan | Halimbawa |
|-------|-------------|---------|
| `command` | Executable na tatakbuhin | `"python"`, `"node"`, `"npx"` |
| `args` | Mga argumento ng command line | `["-m", "my_server"]` |
| `env` | Mga environment variable | `{"API_KEY": "xxx"}` |
| `cwd` | Working directory | `"/path/to/server"` |

> **Mga remote server:** `claude_desktop_config.json` ang nagpapatakbo ng mga lokal na (stdio)
> server. Para ikonekta ang Claude Desktop sa isang remote na Streamable HTTP server, buksan ang
> **Settings → Connectors → Add custom connector** at ilagay ang
> `https://.../mcp` URL nito. Tingnan ang [Kumonekta sa mga remote na MCP server](https://modelcontextprotocol.io/docs/develop/connect-remote-servers).

### Pagsubok sa Iyong Setup

1. I-save ang configuration file
2. I-restart nang tuluyan ang Claude Desktop (isara at buksan muli)
3. Magbukas ng bagong pag-uusap
4. Hanapin ang 🔌 icon na nagpapahiwatig ng mga konektadong server
5. Subukang hilingin kay Claude na gumamit ng isa sa mga tool mo

### Pag-troubleshoot sa Claude Desktop

**Hindi lumalabas ang server:**
- Suriin ang syntax ng configuration file gamit ang JSON validator
- Tiyaking tama ang path ng command
- Tingnan ang mga log ng Claude Desktop: Help → Show Logs

**Nagka-crash ang server sa pagsisimula:**
- Subukan munang patakbuhin nang mano-mano ang server sa terminal
- Tiyaking tama ang pagkaka-set ng mga environment variable
- Tiyaking naka-install ang lahat ng dependency

---

## 2. VS Code gamit ang GitHub Copilot

Sinusuportahan ng VS Code ang MCP sa pamamagitan ng mga extension ng GitHub Copilot Chat.

### Mga kinakailangan para sa VS Code

1. Naka-install ang VS Code 1.99+
2. Naka-install ang GitHub Copilot extension
3. Naka-install ang GitHub Copilot Chat extension

### I-configure ang VS Code

Para sa bagong Copilot session, sundin ang [aralin sa VS Code](../04-vscode/README.md)
at gamitin ang native Copilot configuration. Ginagamit ng mga halimbawa sa ibaba ang mas lumang
format na pinamamahalaan ng editor para sa hindi na ginagamit na Local harness; maaaring ipasa sa Copilot ang mga kwalipikadong kasalukuyang
entry. Tingnan ang [sanggunian sa configuration](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
para sa iba't ibang format at limitasyon.

**Lumang workspace configuration** (`.vscode/mcp.json`):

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

Gamitin ang `"type": "http"` para sa mga server na gumagamit ng Streamable HTTP transport, at `"type": "sse"` para lamang sa mga server na gumagamit pa rin ng lumang HTTP+SSE transport.

**Lumang user configuration:** gumagamit ang mga entry ng user na pinamamahalaan ng editor ng parehong
`servers` format, halimbawa:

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

Tingnan ang [Gumamit ng mga MCP server sa VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) para sa lahat ng opsyon.

### Paggamit ng MCP sa VS Code

1. Magbukas ng chat session at piliin ang **Copilot** bilang target ng session.
2. Piliin ang **Configure Tools** sa input ng chat para makita ang mga MCP tool at paganahin o huwag paganahin ang mga ito
3. Gumamit ng natural na wika para tawagin ang mga tool: “Kalkulahin ang 25 * 48 gamit ang calculator”

### Pag-troubleshoot sa VS Code

**Hindi naglo-load ang mga MCP server:**
- Tingnan ang Output panel → “MCP” para sa mga error log
- I-reload ang window: Ctrl+Shift+P → “Developer: Reload Window”
- Tiyaking tumatakbo muna nang mag-isa ang server

---

## 3. Cursor

**Ang Cursor** ay isang code editor na pangunahing nakatuon sa AI at may built-in na suporta sa MCP.

### I-install ang Cursor

1. I-download ang Cursor mula sa [cursor.com](https://cursor.com)
2. I-install ito at mag-sign in

### I-configure ang Cursor

Gumagamit ang Cursor ng format ng configuration na katulad ng Claude Desktop.

**Lokasyon ng configuration file:**
- **macOS**: `~/.cursor/mcp.json`
- **Windows**: `%USERPROFILE%\.cursor\mcp.json`
- **Linux**: `~/.cursor/mcp.json`

**Halimbawang configuration:**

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

Ang `github` entry ay gumagamit ng opisyal na remote MCP server ng GitHub ([github/github-mcp-server](https://github.com/github/github-mcp-server)); ang mas lumang `@modelcontextprotocol/server-github` npm package ay naka-archive na at hindi na pinananatili. `${env:GITHUB_PAT}` kumukuha ng GitHub personal access token mula sa iyong environment, kaya hindi nakaimbak sa file ang token.

### Paggamit ng MCP sa Cursor

1. Buksan ang AI chat ng Cursor (Ctrl+L / Cmd+L)
2. Awtomatikong lumalabas ang mga MCP tool sa mga mungkahi
3. Hilingin sa AI na magsagawa ng mga gawain gamit ang mga konektadong server

---

## 4. Cline

**Ang Cline** ay isang open-source coding agent na tumatakbo bilang VS Code extension, JetBrains plugin, at command-line tool. Pare-pareho ang suporta ng mga ito sa MCP. CLI ang ginagamit sa mga seksyon sa ibaba.

### I-install ang Cline

```bash
npm install -g cline
```

### I-configure ang Cline

Mag-sign in o mag-configure muna ng model provider:

```bash
cline auth
```

Magdagdag ng mga MCP server gamit ang interactive wizard. Para sa stdio server, ang lahat ng kasunod ng `--` ay ang command at mga argumento nito; kailangang tukuyin sa mga remote server ang transport at URL:

```bash
# stdio server started by Cline
cline mcp install calculator -- python /path/to/server.py

# remote Streamable HTTP server
cline mcp install my-remote-server --transport http http://localhost:8080/mcp

# open the MCP settings wizard
cline mcp
```

Kailangan ng wizard ng interactive na terminal (TTY).

### Paggamit ng Cline

```bash
# Start an interactive session
cline -i

# Single task
cline "Calculate the square root of 144 using the calculator"
```

Tingnan ang `cline --help` at [cline.bot](https://cline.bot) para sa lahat ng opsyon.

---

## 5. Windsurf

**Ang Windsurf** ay isa pang code editor na pinapagana ng AI at may suporta sa MCP.

### I-configure ang Windsurf

Bahagi na ngayon ng Devin Desktop ang Windsurf, at nagbago na ang pag-set up nito para sa MCP. Kino-configure ang mga MCP server sa isang `mcp_config.json` file, para man ito sa isang proyekto (na naka-check in sa repository) o para sa iyong user. Inilalarawan sa [dokumentasyon ng MCP](https://docs.windsurf.com/windsurf/cascade/mcp)ang mga lokasyon at format ng file. Sinusuportahan nito ang mga stdio, Streamable HTTP, at SSE transport.

---

## Paghahambing ng mga Uri ng Transport

Tingnan ang kasalukuyang dokumentasyon ng host para malaman ang mga sinusuportahang transport at bersyon ng
protocol. Tinutukoy ng MCP ang dalawang karaniwang transport:

- **stdio** (standard input/output) ikinokonekta ang host sa isang lokal na prosesong sinisimulan nito.
- **Streamable HTTP** maaaring kumonekta sa lokal o remote na server (karaniwang endpoint
  `/mcp`).

Legacy HTTP+SSE (`/sse`) ay hindi na ginagamit. Tinatanggap pa rin ito ng ilang host para sa mga mas lumang
server, pero dapat Streamable HTTP ang gamitin ng mga bagong server.

---

## Karaniwang Pag-troubleshoot

### Hindi nagsisimula ang server

1. **Subukan muna ang server nang mano-mano:**
   ```bash
   # For Python
   python -m your_server_module
   
   # For Node.js
   node /path/to/server/index.js
   ```

2. **Suriin ang path ng command:**
   - Gumamit ng mga absolute path kung maaari
   - Tiyaking nasa PATH mo ang executable

3. **Tiyaking naroon ang mga dependency:**
   ```bash
   # Python
   pip list | grep mcp
   
   # Node.js
   npm list @modelcontextprotocol/server @modelcontextprotocol/client @modelcontextprotocol/core
   ```

### Kumokonekta ang server pero hindi gumagana ang mga tool

1. **Suriin ang mga log ng server** - Karamihan sa mga host ay may mga opsyon sa pag-log
2. **Tiyaking nakarehistro ang mga tool** - Gamitin ang MCP Inspector para subukan
3. **Suriin ang mga pahintulot** - Nangangailangan ang ilang tool ng access sa mga file/at network

### Hindi naipapasa ang mga environment variable

- Sinasala ng ilang host ang mga environment variable
- Gamitin nang tahasan ang field na `env` configuration
- Iwasang maglagay ng sensitibong data sa mga configuration file (gumamit ng pamamahala ng mga lihim)

---

## Mga Pinakamahusay na Kasanayan sa Seguridad

1. **Huwag kailanman mag-commit ng mga API key** sa mga configuration file
2. **Gumamit ng mga environment variable** para sa sensitibong data
3. **Limitahan ang mga pahintulot ng server** sa mga kailangan lamang
4. **Suriin ang code ng server** bago bigyan ito ng access sa iyong system
5. **Gumamit ng mga allowlist** para sa access sa file system at network

## Suriin ang iyong pagkaunawa

Bakit dapat suriin ang isang server bago idagdag ito sa host? Maaaring mag-access ang mga tool ng server sa
mga file o network gamit ang mga pahintulot na ibinigay sa iyong makina.

## Buod

Kumokonekta ang isang MCP host sa bawat server sa pamamagitan ng client. Pumili ng transport na
sinusuportahan ng magkabilang panig at suriin ang mga pahintulot ng server bago kumonekta.

---

## Ano ang Susunod

Bumalik sa [landas ng pagkatuto](../README.md#your-learning-path). Para sa mga kaugnay na
materyal, tingnan ang [MCP Inspector](../13-mcp-inspector/README.md),
[ang una mong server](../01-first-server/README.md), o
[mga advanced na paksa](../../05-AdvancedTopics/README.md).

---

## Mga Karagdagang Mapagkukunan

- [Dokumentasyon ng MCP para sa Claude Desktop](https://docs.anthropic.com/en/docs/claude-desktop/mcp)
- [Gumamit ng mga MCP server sa VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)
- [MCP Specification - Transports](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/)
- [Dokumentasyon ng Cursor MCP](https://cursor.com/docs/context/mcp)
- [Opisyal na Registry ng mga MCP Server](https://github.com/modelcontextprotocol/servers)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->