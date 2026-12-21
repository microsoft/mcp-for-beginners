# Populaire MCP-hostclients instellen

Deze les is gebaseerd op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Beginner; optioneel. **Geschatte planning:** 45–90 minuten, exclusief
de installatie. **Vereiste voorkennis:** [Je eerste server](../01-first-server/README.md).

**Optioneel traject:** Ga vanaf [je eerste server](../01-first-server/README.md);
en keer daarna terug naar [het leertraject](../README.md#your-learning-path).

> [!NOTE]
> De HTTP-voorbeelden in deze handleiding gebruiken het **Streamable HTTP** transport, beschikbaar op
> het `/mcp` endpoint (bijvoorbeeld `http://localhost:8080/mcp`). Het
> oudere HTTP+SSE-transport (`/sse` endpoint) is verouderd volgens de MCP-specificatie
> `2025-03-26`; gebruik het alleen voor oudere servers die nog niet zijn gemigreerd.
> De `localhost` voorbeelden zijn alleen lokaal. Externe servers hebben HTTPS en
> geschikte authenticatie en autorisatie nodig.

Deze handleiding legt uit hoe je MCP-servers configureert en gebruikt met populaire AI-host
toepassingen. Elke host heeft een eigen configuratieaanpak. Raadpleeg de
documentatie voor ondersteuning van de protocolversie en functies van de server.

## Wat je leert

Een host en de bijbehorende MCP-clients herkennen, een lokale of HTTP-verbinding kiezen en
de benodigde machtigingen van een server controleren voordat je verbinding maakt.

## Wat is een MCP-host?

Een **MCP-host** is een AI-toepassing die voor elke server waarmee deze verbinding maakt een MCP-client aanmaakt. De host is de interface die je gebruikt; de clients
wisselen berichten uit met servers, die tools en gegevens leveren.
Prerequisites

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

## Vereisten

- Een MCP-server om verbinding mee te maken (zie [Module 3.1 - Eerste server](../01-first-server/README.md))
- De hosttoepassing is op je systeem geïnstalleerd
- Basiskennis van JSON-configuratiebestanden

---

## 1. Claude Desktop

**Claude Desktop** is de officiële desktoptoepassing van Anthropic met ingebouwde ondersteuning voor MCP.

### Claude Desktop installeren

1. Download Claude Desktop van [claude.ai/download](https://claude.ai/download)
2. Installeer de toepassing en meld je aan met je Anthropic-account

### Claude Desktop configureren

Claude Desktop gebruikt een JSON-configuratiebestand om MCP-servers te definiëren.
De onderstaande paden en voorbeeldservernamen zijn tijdelijke aanduidingen; vervang ze door
opdrachten voor servers die je hebt geïnstalleerd. Controleer elke opdracht voordat je deze uitvoert.

**Locatie van het configuratiebestand:**
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **Linux**: `~/.config/Claude/claude_desktop_config.json`

**Voorbeeldconfiguratie:**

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

### Configuratieopties

| Veld | Beschrijving | Voorbeeld |
|-------|-------------|---------|
| `command` | Het uit te voeren uitvoerbare bestand | `"python"`, `"node"`, `"npx"` |
| `args` | Opdrachtregelargumenten | `["-m", "my_server"]` |
| `env` | Omgevingsvariabelen | `{"API_KEY": "xxx"}` |
| `cwd` | Werkmap | `"/path/to/server"` |

> **Externe servers:** `claude_desktop_config.json` start lokale (stdio)
> servers. Om Claude Desktop te verbinden met een externe Streamable HTTP-server, open je
> **Instellingen → Connectors → Aangepaste connector toevoegen** en voer je de
> `https://.../mcp` URL in. Zie [Verbinding maken met externe MCP-servers](https://modelcontextprotocol.io/docs/develop/connect-remote-servers).

### Je configuratie testen

1. Sla het configuratiebestand op
2. Start Claude Desktop volledig opnieuw op (sluit de toepassing af en open deze opnieuw)
3. Open een nieuw gesprek
4. Zoek naar het 🔌-pictogram dat aangeeft dat er servers zijn verbonden
5. Vraag Claude een van je tools te gebruiken

### Problemen met Claude Desktop oplossen

**Server wordt niet weergegeven:**
- Controleer de syntaxis van het configuratiebestand met een JSON-validator
- Controleer of het pad naar de opdracht correct is
- Controleer de Claude Desktop-logboeken: Help → Logboeken weergeven

**Server loopt vast bij het opstarten:**
- Test eerst je server handmatig in de terminal
- Controleer of de omgevingsvariabelen correct zijn ingesteld
- Controleer of alle afhankelijkheden zijn geïnstalleerd

---

## 2. VS Code met GitHub Copilot

VS Code ondersteunt MCP via GitHub Copilot Chat-extensies.

### Vereisten voor VS Code

1. VS Code 1.99+ geïnstalleerd
2. GitHub Copilot-extensie geïnstalleerd
3. GitHub Copilot Chat-extensie geïnstalleerd

### VS Code configureren

Volg voor een nieuwe Copilot-sessie de [VS Code-les](../04-vscode/README.md)
en gebruik de native Copilot-configuratie. De onderstaande voorbeelden gebruiken de oudere
door de editor beheerde indeling voor de verouderde Local-harness; daarvoor in aanmerking komende bestaande
vermeldingen kunnen worden doorgestuurd naar Copilot. Zie de [configuratiereferentie](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
voor de verschillende indelingen en beperkingen.

**Verouderde configuratie op werkruimteniveau** (`.vscode/mcp.json`):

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

Gebruik `"type": "http"` voor servers die het Streamable HTTP-transport gebruiken, en `"type": "sse"` alleen voor servers die nog het verouderde HTTP+SSE-transport gebruiken.

**Verouderde gebruikersconfiguratie:** Door de editor beheerde gebruikersvermeldingen gebruiken dezelfde
`servers` indeling, bijvoorbeeld:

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

Zie [MCP-servers gebruiken in VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) voor alle opties.

### MCP gebruiken in VS Code

1. Open een chatsessie en selecteer **Copilot** als sessiedoel.
2. Selecteer **Tools configureren** in het chatinvoerveld om de MCP-tools te bekijken en ze in of uit te schakelen
3. Roep tools aan met natuurlijke taal: "Bereken 25 * 48 met de rekenmachine"

### Problemen met VS Code oplossen

**MCP-servers worden niet geladen:**
- Controleer het deelvenster Uitvoer → "MCP" op foutenlogboeken
- Laad het venster opnieuw: Ctrl+Shift+P → "Developer: Reload Window"
- Controleer eerst of de server zelfstandig werkt

---

## 3. Cursor

**Cursor** is een code-editor met AI als uitgangspunt en ingebouwde MCP-ondersteuning.

### Cursor installeren

1. Download Cursor van [cursor.com](https://cursor.com)
2. Installeer de toepassing en meld je aan

### Cursor configureren

Cursor gebruikt een vergelijkbare configuratie-indeling als Claude Desktop.

**Locatie van het configuratiebestand:**
- **macOS**: `~/.cursor/mcp.json`
- **Windows**: `%USERPROFILE%\.cursor\mcp.json`
- **Linux**: `~/.cursor/mcp.json`

**Voorbeeldconfiguratie:**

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

De `github` vermelding gebruikt de officiële externe MCP-server van GitHub ([github/github-mcp-server](https://github.com/github/github-mcp-server)); het oudere `@modelcontextprotocol/server-github` npm-pakket is gearchiveerd en wordt niet meer onderhouden. `${env:GITHUB_PAT}` leest een persoonlijk toegangstoken van GitHub uit je omgeving, zodat het token niet in het bestand wordt opgeslagen.

### MCP gebruiken in Cursor

1. Open de AI-chat van Cursor (Ctrl+L / Cmd+L)
2. MCP-tools verschijnen automatisch in de suggesties
3. Vraag de AI taken uit te voeren met verbonden servers

---

## 4. Cline

**Cline** is een open-source codeeragent die beschikbaar is als VS Code-extensie, JetBrains-plug-in en opdrachtregelprogramma. Ze bieden allemaal dezelfde MCP-ondersteuning. De onderstaande gedeelten gebruiken de CLI.

### Cline installeren

```bash
npm install -g cline
```

### Cline configureren

Meld je eerst aan of configureer een modelprovider:

```bash
cline auth
```

Voeg MCP-servers toe met de interactieve wizard. Bij een stdio-server is alles na `--` de opdracht met de bijbehorende argumenten; voor externe servers geef je een transport en URL op:

```bash
# stdio server started by Cline
cline mcp install calculator -- python /path/to/server.py

# remote Streamable HTTP server
cline mcp install my-remote-server --transport http http://localhost:8080/mcp

# open the MCP settings wizard
cline mcp
```

De wizard vereist een interactieve terminal (TTY).

### Cline gebruiken

```bash
# Start an interactive session
cline -i

# Single task
cline "Calculate the square root of 144 using the calculator"
```

Zie `cline --help` en [cline.bot](https://cline.bot) voor alle opties.

---

## 5. Windsurf

**Windsurf** is een andere AI-code-editor met MCP-ondersteuning.

### Windsurf configureren

Windsurf maakt nu deel uit van Devin Desktop en de MCP-configuratie is gewijzigd. MCP-servers worden geconfigureerd in een `mcp_config.json` bestand, voor een project (dat is ingecheckt in de repository) of voor je gebruiker. De bestandslocaties en indeling worden beschreven in de [MCP-documentatie](https://docs.windsurf.com/windsurf/cascade/mcp). Het ondersteunt de transports stdio, Streamable HTTP en SSE.

---

## Vergelijking van transporttypen

Raadpleeg de actuele documentatie van de host voor ondersteunde transports en protocol
versies. MCP definieert twee standaardtransports:

- **stdio** (standaardinvoer/uitvoer) verbindt een host met een lokaal proces dat deze start.
- **Streamable HTTP** kan verbinding maken met een lokale of externe server (endpoint meestal
  `/mcp`).

Verouderd HTTP+SSE (`/sse`) is verouderd. Sommige hosts accepteren het nog voor oudere
servers, maar nieuwe servers moeten Streamable HTTP gebruiken.

---

## Veelvoorkomende problemen oplossen

### Server start niet

1. **Test de server eerst handmatig:**
   ```bash
   # For Python
   python -m your_server_module
   
   # For Node.js
   node /path/to/server/index.js
   ```

2. **Controleer het pad naar de opdracht:**
   - Gebruik waar mogelijk absolute paden
   - Controleer of het uitvoerbare bestand in je PATH staat

3. **Controleer de afhankelijkheden:**
   ```bash
   # Python
   pip list | grep mcp
   
   # Node.js
   npm list @modelcontextprotocol/server @modelcontextprotocol/client @modelcontextprotocol/core
   ```

### Server maakt verbinding, maar tools werken niet

1. **Controleer de serverlogboeken** - De meeste hosts hebben opties voor logboekregistratie
2. **Controleer de toolregistratie** - Test met MCP Inspector
3. **Controleer de machtigingen** - Sommige tools hebben toegang nodig tot bestanden of/het netwerk

### Omgevingsvariabelen worden niet doorgegeven

- Sommige hosts filteren omgevingsvariabelen
- Gebruik het `env` configuratieveld expliciet
- Vermijd gevoelige gegevens in configuratiebestanden (gebruik geheimenbeheer)

---

## Aanbevolen beveiligingspraktijken

1. **Sla API-sleutels nooit op** in configuratiebestanden
2. **Gebruik omgevingsvariabelen** voor gevoelige gegevens
3. **Beperk de machtigingen van servers** tot wat strikt noodzakelijk is
4. **Controleer de servercode** voordat je toegang tot je systeem verleent
5. **Gebruik toelatingslijsten** voor toegang tot het bestandssysteem en het netwerk

## Controleer je begrip

Waarom moet je een server controleren voordat je deze aan een host toevoegt? De tools van een server kunnen toegang krijgen tot
bestanden of netwerken met machtigingen die op je computer zijn verleend.

## Samenvatting

Een MCP-host maakt via een client verbinding met elke server. Kies een transport dat
door beide partijen wordt ondersteund en controleer de machtigingen van de server voordat je verbinding maakt.

---

## Wat nu?

Ga terug naar [het leertraject](../README.md#your-learning-path). Bekijk voor verwant
materiaal ook [MCP Inspector](../13-mcp-inspector/README.md),
[je eerste server](../01-first-server/README.md), of
[geavanceerde onderwerpen](../../05-AdvancedTopics/README.md).

---

## Aanvullende bronnen

- [MCP-documentatie voor Claude Desktop](https://docs.anthropic.com/en/docs/claude-desktop/mcp)
- [MCP-servers gebruiken in VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)
- [MCP-specificatie - Transports](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/)
- [MCP-documentatie van Cursor](https://cursor.com/docs/context/mcp)
- [Officiële MCP-servercatalogus](https://github.com/modelcontextprotocol/servers)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->