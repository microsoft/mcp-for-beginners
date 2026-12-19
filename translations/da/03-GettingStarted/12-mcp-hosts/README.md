# Opsætning af populære MCP-værtsklienter

Denne lektion følger [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Begynder; valgfrit. **Planlagt tidsforbrug:** 45–90 minutter, eksklusive
opsætning. **Forudsætning:** [Din første server](../01-first-server/README.md).

**Valgfrit forløb:** Fra [din første server](../01-first-server/README.md);
vend derefter tilbage til [læringsforløbet](../README.md#your-learning-path).

> [!NOTE]
> HTTP-eksemplerne i denne vejledning bruger **Streamable HTTP** transporten, der leveres på
> serverens `/mcp` slutpunkt (for eksempel `http://localhost:8080/mcp`). Den
> ældre HTTP+SSE-transport (`/sse` slutpunkt) blev udfaset i MCP-specifikationen
> `2025-03-26`; brug den kun til ældre servere, der endnu ikke er migreret.
> De `localhost` eksempler er kun lokale. Fjernservere kræver HTTPS og
> passende godkendelse og autorisation.

Denne vejledning gennemgår, hvordan du konfigurerer og bruger MCP-servere med populære AI-værts
programmer. Hver vært har sin egen konfigurationstilgang. Se dens
dokumentation for understøttelse af serverens protokolrevision og funktioner.

## Det lærer du

Identificere en vært og dens MCP-klienter, vælge en lokal forbindelse eller HTTP-forbindelse og
gennemgå de tilladelser, en server har brug for, før du opretter forbindelse.

## Hvad er en MCP-vært?

En **MCP-vært** er et AI-program, der opretter en MCP-klient for hver
server, den opretter forbindelse til. Værten er den grænseflade, du bruger; klienterne
udveksler meddelelser med servere, som leverer værktøjer og data.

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

## Forudsætninger

- En MCP-server, du kan oprette forbindelse til (se [Modul 3.1 - Første server](../01-first-server/README.md))
- Værtsprogrammet installeret på dit system
- Grundlæggende kendskab til JSON-konfigurationsfiler

---

## 1. Claude Desktop

**Claude Desktop** er Anthropics officielle skrivebordsprogram med indbygget understøttelse af MCP.

### Installer Claude Desktop

1. Download Claude Desktop fra [claude.ai/download](https://claude.ai/download)
2. Installer, og log ind med din Anthropic-konto

### Konfigurer Claude Desktop

Claude Desktop bruger en JSON-konfigurationsfil til at definere MCP-servere.
Stierne og eksemplerne på servernavne nedenfor er pladsholdere; erstat dem med
kommandoer til servere, du har installeret. Gennemgå hver kommando, før du kører den.

**Konfigurationsfilens placering:**
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **Linux**: `~/.config/Claude/claude_desktop_config.json`

**Eksempel på konfiguration:**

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

### Konfigurationsmuligheder

| Felt | Beskrivelse | Eksempel |
|-------|-------------|---------|
| `command` | Det program, der skal køres | `"python"`, `"node"`, `"npx"` |
| `args` | Kommandolinjeargumenter | `["-m", "my_server"]` |
| `env` | Miljøvariabler | `{"API_KEY": "xxx"}` |
| `cwd` | Arbejdsmappe | `"/path/to/server"` |

> **Fjernservere:** `claude_desktop_config.json` starter lokale (stdio)
> servere. Hvis du vil forbinde Claude Desktop med en fjernserver via Streamable HTTP, skal du åbne
> **Indstillinger → Connectors → Add custom connector** og angive serverens
> `https://.../mcp` URL. Se [Opret forbindelse til fjern-MCP-servere](https://modelcontextprotocol.io/docs/develop/connect-remote-servers).

### Test din opsætning

1. Gem konfigurationsfilen
2. Genstart Claude Desktop helt (afslut programmet, og åbn det igen)
3. Åbn en ny samtale
4. Se efter ikonet 🔌, som angiver tilsluttede servere
5. Bed Claude om at bruge et af dine værktøjer

### Fejlfinding i Claude Desktop

**Serveren vises ikke:**
- Kontrollér konfigurationsfilens syntaks med en JSON-validator
- Sørg for, at kommandostien er korrekt
- Kontrollér Claude Desktop-logfilerne: Hjælp → Vis logfiler

**Serveren går ned under opstart:**
- Test først serveren manuelt i terminalen
- Kontrollér, at miljøvariablerne er indstillet korrekt
- Sørg for, at alle afhængigheder er installeret

---

## 2. VS Code med GitHub Copilot

VS Code understøtter MCP via GitHub Copilot Chat-udvidelser.

### Forudsætninger for VS Code

1. VS Code 1.99+ installeret
2. GitHub Copilot-udvidelsen installeret
3. GitHub Copilot Chat-udvidelsen installeret

### Konfigurer VS Code

Følg [VS Code-lektionen](../04-vscode/README.md)
for en ny Copilot-session, og brug den indbyggede Copilot-konfiguration. Eksemplerne nedenfor bruger det ældre
editoradministrerede format til den udfasede Local harness; kvalificerede eksisterende
poster kan videresendes til Copilot. Se [konfigurationsreferencen](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
for de forskellige formater og begrænsninger.

**Ældre konfiguration på arbejdsområdeniveau** (`.vscode/mcp.json`):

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

Brug `"type": "http"` til servere, der bruger Streamable HTTP-transporten, og `"type": "sse"` kun til servere, der stadig bruger den ældre HTTP+SSE-transport.

**Ældre brugerkonfiguration:** editoradministrerede brugerposter bruger samme
`servers` format, for eksempel:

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

Se [Brug MCP-servere i VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) for alle muligheder.

### Brug af MCP i VS Code

1. Åbn en chatsession, og vælg **Copilot** som sessionens mål.
2. Vælg **Konfigurer værktøjer** i chatfeltet for at se MCP-værktøjerne og aktivere eller deaktivere dem
3. Brug naturligt sprog til at aktivere værktøjer: "Beregn 25 * 48 med lommeregneren"

### Fejlfinding i VS Code

**MCP-servere indlæses ikke:**
- Kontrollér panelet Output → "MCP" for fejllogfiler
- Genindlæs vinduet: Ctrl+Shift+P → "Developer: Reload Window"
- Kontrollér først, at serveren kan køre selvstændigt

---

## 3. Cursor

**Cursor** er et AI-først-kodeværktøj med indbygget understøttelse af MCP.

### Installer Cursor

1. Download Cursor fra [cursor.com](https://cursor.com)
2. Installer, og log ind

### Konfigurer Cursor

Cursor bruger et konfigurationsformat, der minder om Claude Desktops.

**Konfigurationsfilens placering:**
- **macOS**: `~/.cursor/mcp.json`
- **Windows**: `%USERPROFILE%\.cursor\mcp.json`
- **Linux**: `~/.cursor/mcp.json`

**Eksempel på konfiguration:**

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

Posten `github` bruger GitHubs officielle fjern-MCP-server ([github/github-mcp-server](https://github.com/github/github-mcp-server)); den ældre `@modelcontextprotocol/server-github` npm-pakke er arkiveret og vedligeholdes ikke længere. `${env:GITHUB_PAT}` læser et personligt GitHub-adgangstoken fra dit miljø, så tokenet ikke gemmes i filen.

### Brug af MCP i Cursor

1. Åbn Cursors AI-chat (Ctrl+L / Cmd+L)
2. MCP-værktøjer vises automatisk i forslagene
3. Bed AI'en om at udføre opgaver ved hjælp af tilsluttede servere

---

## 4. Cline

**Cline** er en open source-kodeagent, der kører som en VS Code-udvidelse, et JetBrains-plugin og et kommandolinjeværktøj. De deler alle den samme MCP-understøttelse. Afsnittene nedenfor bruger CLI'en.

### Installer Cline

```bash
npm install -g cline
```

### Konfigurer Cline

Log først ind, eller konfigurer en modeludbyder:

```bash
cline auth
```

Tilføj MCP-servere med den interaktive guide. For en stdio-server er alt efter `--` kommandoen og dens argumenter; fjernservere kræver en transport og en URL:

```bash
# stdio server started by Cline
cline mcp install calculator -- python /path/to/server.py

# remote Streamable HTTP server
cline mcp install my-remote-server --transport http http://localhost:8080/mcp

# open the MCP settings wizard
cline mcp
```

Guiden kræver en interaktiv terminal (TTY).

### Brug af Cline

```bash
# Start an interactive session
cline -i

# Single task
cline "Calculate the square root of 144 using the calculator"
```

Se `cline --help` og [cline.bot](https://cline.bot) for alle muligheder.

---

## 5. Windsurf

**Windsurf** er endnu et AI-drevet kodeværktøj med understøttelse af MCP.

### Konfigurer Windsurf

Windsurf er nu en del af Devin Desktop, og opsætningen af MCP er ændret. MCP-servere konfigureres i en `mcp_config.json` fil, enten for et projekt (der er indtjekket i arkivet) eller for din bruger. Filplaceringerne og formatet er beskrevet i [MCP-dokumentationen](https://docs.windsurf.com/windsurf/cascade/mcp). Den understøtter transporterne stdio, Streamable HTTP og SSE.

---

## Sammenligning af transporttyper

Se værtens aktuelle dokumentation for understøttede transporter og protokol
versioner. MCP definerer to standardtransporter:

- **stdio** (standardindgang/standardudgang) forbinder en vært med en lokal proces, som den starter.
- **Streamable HTTP** kan oprette forbindelse til en lokal eller fjern server (slutpunktet er normalt
  `/mcp`).

Ældre HTTP+SSE (`/sse`) er udfaset. Nogle værter accepterer den stadig til ældre
servere, men nye servere bør bruge Streamable HTTP.

---

## Almindelig fejlfinding

### Serveren vil ikke starte

1. **Test først serveren manuelt:**
   ```bash
   # For Python
   python -m your_server_module
   
   # For Node.js
   node /path/to/server/index.js
   ```

2. **Kontrollér kommandostien:**
   - Brug absolutte stier, når det er muligt
   - Sørg for, at den eksekverbare fil findes i din PATH

3. **Kontrollér afhængighederne:**
   ```bash
   # Python
   pip list | grep mcp
   
   # Node.js
   npm list @modelcontextprotocol/server @modelcontextprotocol/client @modelcontextprotocol/core
   ```

### Serveren opretter forbindelse, men værktøjerne virker ikke

1. **Kontrollér serverlogfilerne** - De fleste værter har logføringsmuligheder
2. **Kontrollér værktøjsregistreringen** - Brug MCP Inspector til at teste
3. **Kontrollér tilladelserne** - Nogle værktøjer kræver adgang til filer/og netværk

### Miljøvariabler overføres ikke

- Nogle værter renser miljøvariabler
- Brug feltet `env` i konfigurationen eksplicit
- Undgå følsomme data i konfigurationsfiler (brug hemmelighedshåndtering)

---

## Sikkerhedsanbefalinger

1. **Indtjek aldrig API-nøgler** i konfigurationsfiler
2. **Brug miljøvariabler** til følsomme data
3. **Begræns servertilladelser** til det nødvendige
4. **Gennemgå serverkoden** før du giver adgang til dit system
5. **Brug tilladelseslister** til filsystem- og netværksadgang

## Kontrollér din forståelse

Hvorfor bør du gennemgå en server, før du føjer den til en vært? En servers værktøjer kan få adgang til
filer eller netværk ved hjælp af tilladelser, der er givet på din maskine.

## Opsummering

En MCP-vært opretter forbindelse til hver server via en klient. Vælg en transport,
der understøttes af begge sider, og gennemgå serverens tilladelser, før du opretter forbindelse.

---

## Hvad nu?

Vend tilbage til [læringsforløbet](../README.md#your-learning-path). Se også
relateret materiale: [MCP Inspector](../13-mcp-inspector/README.md),
[din første server](../01-first-server/README.md), eller
[avancerede emner](../../05-AdvancedTopics/README.md).

---

## Yderligere ressourcer

- [MCP-dokumentation til Claude Desktop](https://docs.anthropic.com/en/docs/claude-desktop/mcp)
- [Brug MCP-servere i VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)
- [MCP-specifikation - Transporter](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/)
- [Cursor MCP-dokumentation](https://cursor.com/docs/context/mcp)
- [Officielt register over MCP-servere](https://github.com/modelcontextprotocol/servers)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->