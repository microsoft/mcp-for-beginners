# Konfigurera populära MCP-värdklienter

Den här lektionen utgår från [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Nybörjare; valfritt. **Planerad tidsåtgång:** 45–90 minuter, exklusive
konfiguration. **Förkunskaper:** [Din första server](../01-first-server/README.md).

**Valfri väg:** Från [din första server](../01-first-server/README.md);
och återgå sedan till [lärvägen](../README.md#your-learning-path).

> [!NOTE]
> HTTP-exemplen i den här guiden använder transporten **Streamable HTTP** på adressen
> serverns `/mcp` slutpunkt (till exempel `http://localhost:8080/mcp`). Den
> äldre transporten HTTP+SSE (`/sse` slutpunkt) har tagits bort i MCP-specifikationen
> `2025-03-26`; använd den bara för äldre servrar som ännu inte har migrerats.
> Exemplen `localhost` är endast lokala. Fjärrservrar behöver HTTPS och
> lämplig autentisering och auktorisering.

Den här guiden beskriver hur du konfigurerar och använder MCP-servrar med populära AI-värd
program. Varje värd har sitt eget konfigurationssätt. Läs dess
dokumentation för information om stöd för serverns protokollversion och funktioner.

## Det här får du lära dig

Identifiera en värd och dess MCP-klienter, välja en lokal anslutning eller HTTP-anslutning och
granska vilka behörigheter en server behöver innan du ansluter den.

## Vad är en MCP-värd?

En **MCP-värd** är ett AI-program som skapar en MCP-klient för varje
server som den ansluter till. Värden är gränssnittet du använder; klienterna
utbyter meddelanden med servrar som tillhandahåller verktyg och data.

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

## Förutsättningar

- En MCP-server att ansluta till (se [Modul 3.1 – Första servern](../01-first-server/README.md))
- Värdprogrammet installerat på ditt system
- Grundläggande vana vid JSON-konfigurationsfiler

---

## 1. Claude Desktop

**Claude Desktop** är Anthropics officiella skrivbordsprogram med inbyggt stöd för MCP.

### Installera Claude Desktop

1. Ladda ned Claude Desktop från [claude.ai/nedladdning](https://claude.ai/download)
2. Installera programmet och logga in med ditt Anthropic-konto

### Konfigurera Claude Desktop

Claude Desktop använder en JSON-konfigurationsfil för att definiera MCP-servrar.
Sökvägarna och exempelservernamnen nedan är platshållare; ersätt dem med
kommandon för servrar som du har installerat. Granska varje kommando innan du kör det.

**Konfigurationsfilens plats:**
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **Linux**: `~/.config/Claude/claude_desktop_config.json`

**Exempelkonfiguration:**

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

### Konfigurationsalternativ

| Fält | Beskrivning | Exempel |
|-------|-------------|---------|
| `command` | Det körbara programmet som ska startas | `"python"`, `"node"`, `"npx"` |
| `args` | Kommandoradsargument | `["-m", "my_server"]` |
| `env` | Miljövariabler | `{"API_KEY": "xxx"}` |
| `cwd` | Arbetskatalog | `"/path/to/server"` |

> **Fjärrservrar:** `claude_desktop_config.json` startar lokala (stdio)
> servrar. Om du vill ansluta Claude Desktop till en fjärrserver med Streamable HTTP öppnar du
> **Inställningar → Anslutningar → Lägg till anpassad anslutning** och anger serverns
> `https://.../mcp` URL. Se [Ansluta till fjärranslutna MCP-servrar](https://modelcontextprotocol.io/docs/develop/connect-remote-servers).

### Testa konfigurationen

1. Spara konfigurationsfilen
2. Starta om Claude Desktop helt (avsluta och öppna igen)
3. Öppna en ny konversation
4. Leta efter ikonen 🔌 som visar anslutna servrar
5. Be Claude att använda ett av dina verktyg

### Felsökning av Claude Desktop

**Servern visas inte:**
- Kontrollera konfigurationsfilens syntax med en JSON-validator
- Kontrollera att sökvägen till kommandot är korrekt
- Kontrollera Claude Desktop-loggarna: Hjälp → Visa loggar

**Servern kraschar vid start:**
- Testa först servern manuellt i terminalen
- Kontrollera att miljövariablerna är korrekt inställda
- Kontrollera att alla beroenden är installerade

---

## 2. VS Code med GitHub Copilot

VS Code stöder MCP via GitHub Copilot Chat-tillägg.

### Förutsättningar för VS Code

1. VS Code 1.99+ installerat
2. GitHub Copilot-tillägget installerat
3. GitHub Copilot Chat-tillägget installerat

### Konfigurera VS Code

Följ [VS Code-lektionen](../04-vscode/README.md)
för en ny Copilot-session och använd den inbyggda Copilot-konfigurationen. Exemplen nedan använder det äldre
redigerarhanterade formatet för den utfasade Local-hanteraren; befintliga
berättigade poster kan vidarebefordras till Copilot. Se [konfigurationsreferensen](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
för information om olika format och begränsningar.

**Äldre konfiguration för arbetsytan** (`.vscode/mcp.json`):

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

Använd `"type": "http"` för servrar som använder transporten Streamable HTTP, och `"type": "sse"` endast för servrar som fortfarande använder den äldre transporten HTTP+SSE.

**Äldre användarkonfiguration:** redigerarhanterade användarposter använder samma
`servers` format, till exempel:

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

Se [Använda MCP-servrar i VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) för alla alternativ.

### Använda MCP i VS Code

1. Öppna en chattsession och välj **Copilot** som sessionsmål.
2. Välj **Konfigurera verktyg** i chattfältet för att visa MCP-verktygen och aktivera eller inaktivera dem
3. Använd naturligt språk för att anropa verktyg: ”Beräkna 25 * 48 med hjälp av miniräknaren”

### Felsökning av VS Code

**MCP-servrar läses inte in:**
- Kontrollera panelen Utdata → ”MCP” efter felloggar
- Läs in fönstret igen: Ctrl+Shift+P → ”Developer: Reload Window”
- Kontrollera först att servern fungerar fristående

---

## 3. Cursor

**Cursor** är en AI-fokuserad kodredigerare med inbyggt MCP-stöd.

### Installera Cursor

1. Ladda ned Cursor från [cursor.com](https://cursor.com)
2. Installera programmet och logga in

### Konfigurera Cursor

Cursor använder ett konfigurationsformat som liknar Claude Desktops.

**Konfigurationsfilens plats:**
- **macOS**: `~/.cursor/mcp.json`
- **Windows**: `%USERPROFILE%\.cursor\mcp.json`
- **Linux**: `~/.cursor/mcp.json`

**Exempelkonfiguration:**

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

Posten `github` använder GitHubs officiella fjärranslutna MCP-server ([github/github-mcp-server](https://github.com/github/github-mcp-server)); det äldre `@modelcontextprotocol/server-github` npm-paketet är arkiverat och underhålls inte längre. `${env:GITHUB_PAT}` läser en personlig GitHub-åtkomsttoken från din miljö, så tokenen lagras inte i filen.

### Använda MCP i Cursor

1. Öppna Cursors AI-chatt (Ctrl+L / Cmd+L)
2. MCP-verktygen visas automatiskt bland förslagen
3. Be AI:n utföra uppgifter med de anslutna servrarna

---

## 4. Cline

**Cline** är en kodningsagent med öppen källkod som körs som ett VS Code-tillägg, ett JetBrains-plugin och ett kommandoradsverktyg. Alla har samma MCP-stöd. Avsnitten nedan använder CLI:t.

### Installera Cline

```bash
npm install -g cline
```

### Konfigurera Cline

Logga in eller konfigurera först en modellleverantör:

```bash
cline auth
```

Lägg till MCP-servrar med den interaktiva guiden. För en stdio-server är allt efter `--` kommandot och dess argument; fjärrservrar kräver en transport och en URL:

```bash
# stdio server started by Cline
cline mcp install calculator -- python /path/to/server.py

# remote Streamable HTTP server
cline mcp install my-remote-server --transport http http://localhost:8080/mcp

# open the MCP settings wizard
cline mcp
```

Guiden kräver en interaktiv terminal (TTY).

### Använda Cline

```bash
# Start an interactive session
cline -i

# Single task
cline "Calculate the square root of 144 using the calculator"
```

Se `cline --help` och [cline.bot](https://cline.bot) för alla alternativ.

---

## 5. Windsurf

**Windsurf** är ännu en AI-driven kodredigerare med MCP-stöd.

### Konfigurera Windsurf

Windsurf ingår nu i Devin Desktop och konfigurationen av MCP har ändrats. MCP-servrar konfigureras i en `mcp_config.json` fil, antingen för ett projekt (som checkats in i kodarkivet) eller för din användare. Filplatserna och formatet beskrivs i [MCP-dokumentationen](https://docs.windsurf.com/windsurf/cascade/mcp). Den stöder transporterna stdio, Streamable HTTP och SSE.

---

## Jämförelse av transporttyper

Kontrollera värdens aktuella dokumentation för information om vilka transporter och protokoll
versioner som stöds. MCP definierar två standardtransporter:

- **stdio** (standardinmatning/och standardutmatning) ansluter en värd till en lokal process som den startar.
- **Streamable HTTP** kan ansluta till en lokal eller fjärransluten server (slutpunkten är vanligtvis
  `/mcp`).

Äldre HTTP+SSE (`/sse`) är utfasad. Vissa värdar stöder den fortfarande för äldre
servrar, men nya servrar bör använda Streamable HTTP.

---

## Vanlig felsökning

### Servern startar inte

1. **Testa först servern manuellt:**
   ```bash
   # For Python
   python -m your_server_module
   
   # For Node.js
   node /path/to/server/index.js
   ```

2. **Kontrollera sökvägen till kommandot:**
   - Använd absoluta sökvägar när det är möjligt
   - Kontrollera att det körbara programmet finns i PATH

3. **Kontrollera beroenden:**
   ```bash
   # Python
   pip list | grep mcp
   
   # Node.js
   npm list @modelcontextprotocol/server @modelcontextprotocol/client @modelcontextprotocol/core
   ```

### Servern ansluter, men verktygen fungerar inte

1. **Kontrollera serverloggarna** – De flesta värdar har loggningsalternativ
2. **Kontrollera verktygsregistreringen** – Testa med MCP Inspector
3. **Kontrollera behörigheterna** – Vissa verktyg behöver åtkomst till filer eller/nätverk

### Miljövariabler skickas inte med

- Vissa värdar filtrerar miljövariabler
- Använd fältet `env` i konfigurationen uttryckligen
- Undvik känsliga uppgifter i konfigurationsfiler (använd hemlighetshantering)

---

## Bästa säkerhetspraxis

1. **Lägg aldrig in API-nycklar** i konfigurationsfiler
2. **Använd miljövariabler** för känsliga uppgifter
3. **Begränsa serverbehörigheter** till det som behövs
4. **Granska serverkoden** innan du ger den åtkomst till ditt system
5. **Använd tillåtelselistor** för filsystem- och nätverksåtkomst

## Kontrollera vad du har lärt dig

Varför bör du granska en server innan du lägger till den i en värd? Serverns verktyg kan komma åt
filer eller nätverk med de behörigheter som beviljats på din dator.

## Sammanfattning

En MCP-värd ansluter till varje server via en klient. Välj en transport
som stöds av båda sidor och granska serverns behörigheter innan du ansluter den.

---

## Nästa steg

Gå tillbaka till [lärvägen](../README.md#your-learning-path). Mer relaterat
material finns i [MCP Inspector](../13-mcp-inspector/README.md),
[din första server](../01-first-server/README.md), eller
[avancerade ämnen](../../05-AdvancedTopics/README.md).

---

## Ytterligare resurser

- [MCP-dokumentation för Claude Desktop](https://docs.anthropic.com/en/docs/claude-desktop/mcp)
- [Använda MCP-servrar i VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)
- [MCP-specifikationen – transporter](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/)
- [MCP-dokumentation för Cursor](https://cursor.com/docs/context/mcp)
- [Officiellt register över MCP-servrar](https://github.com/modelcontextprotocol/servers)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->