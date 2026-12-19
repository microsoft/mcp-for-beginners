# Konfigurere populære MCP-vertsklienter

Denne leksjonen tar for seg [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Nybegynner; valgfritt. **Anslått tidsbruk:** 45–90 minutter, ikke inkludert
oppsett. **Forutsetning:** [Din første server](../01-first-server/README.md).

**Valgfri vei:** Fra [din første server](../01-first-server/README.md);
og gå deretter tilbake til [læringsløpet](../README.md#your-learning-path).

> [!NOTE]
> HTTP-eksemplene i denne veiledningen bruker **Streamable HTTP** -transporten, tilgjengelig på
> serverens `/mcp` endepunkt (for eksempel `http://localhost:8080/mcp`). Den
> eldre HTTP+SSE-transporten (`/sse` endepunkt) ble avviklet i MCP-spesifikasjonen
> `2025-03-26`; bruk den bare for eldre servere som ennå ikke er migrert.
> Disse `localhost` eksemplene gjelder bare lokalt. Eksterne servere trenger HTTPS og
> passende autentisering og autorisasjon.

Denne veiledningen beskriver hvordan du konfigurerer og bruker MCP-servere med populære AI-verts
programmer. Hvert vertprogram har sin egen konfigurasjonsmåte. Sjekk dokumentasjonen
for å se om serverens protokollversjon og funksjoner støttes.

## Dette lærer du

Identifisere en vert og MCP-klientene dens, velge en lokal tilkobling eller HTTP-tilkobling og
gå gjennom tillatelsene en server trenger før du kobler til.

## Hva er en MCP-vert?

En **MCP-vert** er et AI-program som oppretter en MCP-klient for hver
server det kobler seg til. Verten er grensesnittet du bruker; klientene
utveksler meldinger med servere, som leverer verktøy og data.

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

## Forutsetninger

- En MCP-server å koble til (se [Modul 3.1 – Første server](../01-first-server/README.md))
- Vertprogrammet er installert på systemet ditt
- Grunnleggende kjennskap til JSON-konfigurasjonsfiler

---

## 1. Claude Desktop

**Claude Desktop** er Anthropics offisielle skrivebordsprogram med innebygd støtte for MCP.

### Installer Claude Desktop

1. Last ned Claude Desktop fra [claude.ai/download](https://claude.ai/download)
2. Installer programmet og logg på med Anthropic-kontoen din

### Konfigurer Claude Desktop

Claude Desktop bruker en JSON-konfigurasjonsfil til å definere MCP-servere.
Banene og eksemplene på servernavn nedenfor er plassholdere; erstatt dem med
kommandoer for servere du har installert. Gå gjennom hver kommando før du kjører den.

**Plassering av konfigurasjonsfilen:**
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **Linux**: `~/.config/Claude/claude_desktop_config.json`

**Eksempel på konfigurasjon:**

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

### Konfigurasjonsalternativer

| Felt | Beskrivelse | Eksempel |
|-------|-------------|---------|
| `command` | Programmet som skal kjøres | `"python"`, `"node"`, `"npx"` |
| `args` | Kommandolinjeargumenter | `["-m", "my_server"]` |
| `env` | Miljøvariabler | `{"API_KEY": "xxx"}` |
| `cwd` | Arbeidskatalog | `"/path/to/server"` |

> **Eksterne servere:** `claude_desktop_config.json` starter lokale (stdio)
> servere. Hvis du vil koble Claude Desktop til en ekstern Streamable HTTP-server, åpner du
> **Innstillinger → Koblinger → Legg til egendefinert kobling** og oppgir serverens
> `https://.../mcp` URL. Se [Koble til eksterne MCP-servere](https://modelcontextprotocol.io/docs/develop/connect-remote-servers).

### Test oppsettet

1. Lagre konfigurasjonsfilen
2. Start Claude Desktop helt på nytt (avslutt programmet og åpne det på nytt)
3. Åpne en ny samtale
4. Se etter 🔌-ikonet som viser at serverne er tilkoblet
5. Be Claude prøve å bruke et av verktøyene dine

### Feilsøking av Claude Desktop

**Serveren vises ikke:**
- Kontroller syntaksen i konfigurasjonsfilen med en JSON-validator
- Kontroller at banen til kommandoen er riktig
- Sjekk loggene for Claude Desktop: Hjelp → Vis logger

**Serveren krasjer ved oppstart:**
- Test serveren manuelt i terminalen først
- Kontroller at miljøvariablene er riktig angitt
- Kontroller at alle avhengigheter er installert

---

## 2. VS Code med GitHub Copilot

VS Code støtter MCP gjennom GitHub Copilot Chat-utvidelser.

### Forutsetninger for VS Code

1. VS Code 1.99+ er installert
2. GitHub Copilot-utvidelsen er installert
3. GitHub Copilot Chat-utvidelsen er installert

### Konfigurer VS Code

For en ny Copilot-økt følger du [VS Code-leksjonen](../04-vscode/README.md)
og bruker den innebygde Copilot-konfigurasjonen. Eksemplene nedenfor bruker det eldre
redigereradministrerte formatet for det utdaterte Local-harnessemiljøet; kvalifiserte eksisterende
oppføringer kan videresendes til Copilot. Se [konfigurasjonsreferansen](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
for informasjon om de ulike formatene og begrensningene.

**Eldre arbeidsområdekonfigurasjon** (`.vscode/mcp.json`):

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

Bruk `"type": "http"` for servere som bruker Streamable HTTP-transporten, og `"type": "sse"` bare for servere som fortsatt bruker den eldre HTTP+SSE-transporten.

**Eldre brukerkonfigurasjon:** redigereradministrerte brukeroppføringer bruker det samme
`servers` formatet, for eksempel:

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

Se [Bruk MCP-servere i VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) for alle alternativene.

### Bruke MCP i VS Code

1. Åpne en chatøkt og velg **Copilot** som mål for økten.
2. Velg **Konfigurer verktøy** i chatfeltet for å se MCP-verktøyene og aktivere eller deaktivere dem
3. Bruk naturlig språk for å starte verktøy: «Beregn 25 * 48 med kalkulatoren»

### Feilsøking av VS Code

**MCP-servere lastes ikke inn:**
- Sjekk Utdata-panelet → «MCP» for feillogger
- Last vinduet inn på nytt: Ctrl+Shift+P → «Developer: Reload Window»
- Kontroller først at serveren kjører separat

---

## 3. Cursor

**Cursor** er et AI-først-kodeverktøy med innebygd MCP-støtte.

### Installer Cursor

1. Last ned Cursor fra [cursor.com](https://cursor.com)
2. Installer programmet og logg på

### Konfigurer Cursor

Cursor bruker et konfigurasjonsformat som ligner på Claude Desktop.

**Plassering av konfigurasjonsfilen:**
- **macOS**: `~/.cursor/mcp.json`
- **Windows**: `%USERPROFILE%\.cursor\mcp.json`
- **Linux**: `~/.cursor/mcp.json`

**Eksempel på konfigurasjon:**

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

Oppføringen `github` bruker GitHubs offisielle eksterne MCP-server ([github/github-mcp-server](https://github.com/github/github-mcp-server)); den eldre `@modelcontextprotocol/server-github` npm-pakken er arkivert og vedlikeholdes ikke lenger. `${env:GITHUB_PAT}` henter et GitHub-tilgangstoken fra miljøet, slik at tokenet ikke lagres i filen.

### Bruke MCP i Cursor

1. Åpne AI-chatten i Cursor (Ctrl+L / Cmd+L)
2. MCP-verktøy vises automatisk i forslagene
3. Be AI-en utføre oppgaver ved hjelp av tilkoblede servere

---

## 4. Cline

**Cline** er en åpen kildekode-kodeagent som kjører som en VS Code-utvidelse, en JetBrains-plugin og et kommandolinjeverktøy. Alle har samme MCP-støtte. Avsnittene nedenfor bruker CLI-en.

### Installer Cline

```bash
npm install -g cline
```

### Konfigurer Cline

Logg på eller konfigurer en modelltilbyder først:

```bash
cline auth
```

Legg til MCP-servere med den interaktive veiviseren. For en stdio-server er alt etter `--` kommandoen og argumentene; eksterne servere krever en transport og en URL:

```bash
# stdio server started by Cline
cline mcp install calculator -- python /path/to/server.py

# remote Streamable HTTP server
cline mcp install my-remote-server --transport http http://localhost:8080/mcp

# open the MCP settings wizard
cline mcp
```

Veiviseren krever en interaktiv terminal (TTY).

### Bruke Cline

```bash
# Start an interactive session
cline -i

# Single task
cline "Calculate the square root of 144 using the calculator"
```

Se `cline --help` og [cline.bot](https://cline.bot) for alle alternativene.

---

## 5. Windsurf

**Windsurf** er et annet AI-drevet kodeverktøy med MCP-støtte.

### Konfigurer Windsurf

Windsurf er nå en del av Devin Desktop, og MCP-oppsettet er endret. MCP-servere konfigureres i en `mcp_config.json` fil, enten for et prosjekt (som er sjekket inn i repositoriet) eller for brukeren din. Filplasseringene og formatet er beskrevet i [MCP-dokumentasjonen](https://docs.windsurf.com/windsurf/cascade/mcp). Den støtter stdio-, Streamable HTTP- og SSE-transportene.

---

## Sammenligning av transporttyper

Sjekk vertens gjeldende dokumentasjon for hvilke transporter og protokollversjoner
som støttes. MCP definerer to standardtransporter:

- **stdio** (standard inndata/og utdata) kobler en vert til en lokal prosess som den starter.
- **Streamable HTTP** kan koble til en lokal eller ekstern server (endepunktet vanligvis
  `/mcp`).

Eldre HTTP+SSE (`/sse`) er avviklet. Noen verter godtar det fortsatt for eldre
servere, men nye servere bør bruke Streamable HTTP.

---

## Vanlig feilsøking

### Serveren starter ikke

1. **Test serveren manuelt først:**
   ```bash
   # For Python
   python -m your_server_module
   
   # For Node.js
   node /path/to/server/index.js
   ```

2. **Kontroller banen til kommandoen:**
   - Bruk absolutte baner når det er mulig
   - Kontroller at den kjørbare filen finnes i PATH

3. **Kontroller avhengighetene:**
   ```bash
   # Python
   pip list | grep mcp
   
   # Node.js
   npm list @modelcontextprotocol/server @modelcontextprotocol/client @modelcontextprotocol/core
   ```

### Serveren kobler til, men verktøyene fungerer ikke

1. **Sjekk serverloggene** – De fleste verter har loggingsalternativer
2. **Kontroller verktøyregistreringen** – Bruk MCP Inspector til testing
3. **Kontroller tillatelsene** – Noen verktøy trenger tilgang til filer/og nettverk

### Miljøvariabler overføres ikke

- Noen verter filtrerer miljøvariabler
- Bruk `env` konfigurasjonsfeltet uttrykkelig
- Unngå sensitive data i konfigurasjonsfiler (bruk hemmelighetshåndtering)

---

## Anbefalt sikkerhetspraksis

1. **Ikke legg API-nøkler inn i** konfigurasjonsfiler
2. **Bruk miljøvariabler** for sensitive data
3. **Begrens servertillatelser** til det som er nødvendig
4. **Gå gjennom serverkoden** før du gir tilgang til systemet ditt
5. **Bruk tillatelseslister** for tilgang til filsystem og nettverk

## Test forståelsen din

Hvorfor bør du gå gjennom en server før du legger den til i en vert? Verktøyene på en server kan få tilgang til
filer eller nettverk ved hjelp av tillatelsene som er gitt på maskinen din.

## Sammendrag

En MCP-vert kobler seg til hver server gjennom en klient. Velg en transport
som støttes av begge parter, og gå gjennom serverens tillatelser før du kobler til.

---

## Hva nå?

Gå tilbake til [læringsløpet](../README.md#your-learning-path). Se også
materiell om [MCP Inspector](../13-mcp-inspector/README.md),
[din første server](../01-first-server/README.md)eller
[avanserte emner](../../05-AdvancedTopics/README.md).

---

## Flere ressurser

- [MCP-dokumentasjon for Claude Desktop](https://docs.anthropic.com/en/docs/claude-desktop/mcp)
- [Bruk MCP-servere i VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)
- [MCP-spesifikasjonen – Transporter](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/)
- [MCP-dokumentasjon for Cursor](https://cursor.com/docs/context/mcp)
- [Offisielt register over MCP-servere](https://github.com/modelcontextprotocol/servers)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->