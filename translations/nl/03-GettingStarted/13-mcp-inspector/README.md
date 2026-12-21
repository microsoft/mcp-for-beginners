# Debuggen met MCP Inspector

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Beginner. **Geschatte tijdsduur:** 30–45 minuten, exclusief installatie.
**Vereiste voorkennis:** [Je eerste server](../01-first-server/README.md) en
[Streamable HTTP](../06-http-streaming/README.md).

**Leertraject:** [Vorige: Streamable HTTP](../06-http-streaming/README.md) |
[Volgende: MCP-beveiliging](../../02-Security/README.md).

> [!NOTE]
> De netwerkvoorbeelden in deze handleiding gebruiken het **Streamable HTTP** transport
> (`--transport http`) en het `/mcp` eindpunt. Het oudere HTTP+SSE-
> transport (`/sse` eindpunt) is verouderd verklaard in de MCP-specificatie `2025-03-26`; gebruik
> `--transport sse` alleen om verouderde servers te testen die nog niet zijn gemigreerd.

De **MCP Inspector** is een onmisbare tool voor foutopsporing waarmee je je MCP-servers interactief kunt testen en problemen kunt oplossen, zonder dat je een volledige AI-hosttoepassing nodig hebt. Zie het als "Postman voor MCP": het biedt een visuele interface om verzoeken te verzenden, antwoorden te bekijken en te begrijpen hoe je server zich gedraagt.

## Wat je leert

Verbind Inspector met een server, bekijk de tools en antwoorden ervan en gebruik fout
details om een verzoek op te lossen.

## Waarom MCP Inspector gebruiken?

Bij het bouwen van MCP-servers kom je vaak de volgende uitdagingen tegen:

- **"Draait mijn server eigenlijk wel?"** - Inspector toont de verbindingsstatus
- **"Zijn mijn tools correct geregistreerd?"** - Inspector geeft alle beschikbare tools weer
- **"Wat is de antwoordindeling?"** - Inspector toont volledige JSON-antwoorden
- **"Waarom werkt deze tool niet?"** - Inspector toont gedetailleerde foutmeldingen

## Vereisten

- Node.js 26.14.0 LTS (gebruikt voor controles via de opdrachtregel)
- npm (wordt meegeleverd met Node.js)
- Een MCP-server om te testen (zie [Module 3.1 - Eerste server](../01-first-server/README.md))

## Installatie

Inspector 2.17.0 is getroffen door een [beveiligingsadvies van upstream](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
Gebruik in plaats daarvan de gepatchte versie 2.18.0.

Voor deze opdrachten moet Inspector 2.18.0 beschikbaar zijn in je npm-register.
Als het register die versie niet kan vinden, gebruik dan de
[instructies voor het bouwen vanuit de broncode](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
als alternatief dat alleen de CLI gebruikt, in plaats van een oudere versie te installeren.

### Optie 1: Uitvoeren met npx (Aanbevolen voor snel testen)

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

### Optie 2: Globaal installeren

```bash
npm install -g @modelcontextprotocol/inspector@2.18.0
mcp-inspector
```

### Optie 3: Toevoegen aan je project

```bash
cd your-mcp-server-project
npm install --save-dev @modelcontextprotocol/inspector@2.18.0
```

Voeg toe aan `package.json`:
```json
{
  "scripts": {
    "inspector": "mcp-inspector"
  }
}
```

---

## Verbinding maken met je server

Selecteer de protocolgeneratie **modern** in de gebruikersinterface. CLI-opdrachten moeten
`--protocol-era modern`bevatten; voor een ad-hocdoel kan de standaardwaarde verouderd zijn.
Het bovenstaande alternatief op basis van de broncode geldt voor de CLI, niet voor de webinterface.

Volg voor een volledig lokaal voorbeeld de
[TypeScript-handleiding voor de eerste server](../01-first-server/solution/typescript/README.md):
installeer en bouw die, en gebruik daarna de Inspector CLI-opdracht om de `add`
tool weer te geven. De onderstaande opdrachten gebruiken tijdelijke serverpaden; vervang ze door paden
naar je eigen server.

### stdio-servers (Lokaal proces)

Voor servers die communiceren via standaardinvoer/en -uitvoer:

Inspector start de server met een minimale omgeving, dus shellvariabelen
worden niet automatisch doorgegeven. Gebruik `-e` alleen voor niet-gevoelige waarden.
Gebruik voor servers die inloggegevens vereisen een veilig mechanisme voor inloggegevens
dat geschikt is voor je omgeving, in plaats van geheimen in argumenten te zetten.

```bash
# Python server
npx @modelcontextprotocol/inspector@2.18.0 python -m your_server_module

# Node.js server
npx @modelcontextprotocol/inspector@2.18.0 node ./build/index.js

# With a non-sensitive environment variable for the server (-e is repeatable)
npx @modelcontextprotocol/inspector@2.18.0 -e LOG_LEVEL=info python server.py
```

Opdrachtregelargumenten kunnen zichtbaar zijn in proceslijsten en shellgeschiedenis. Zet
geen echte inloggegevens op de opdrachtregel.

### Streamable HTTP-servers (Netwerk)

Voor servers die als HTTP-services draaien:

1. Start eerst je server:
   ```bash
   python server.py  # Streamable HTTP endpoint at http://localhost:8080/mcp
   ```

2. Start Inspector en maak verbinding:
   ```bash
   # Streamable HTTP server
   npx @modelcontextprotocol/inspector@2.18.0 --transport http --server-url http://localhost:8080/mcp

   # Legacy HTTP+SSE server (only exposes /sse)
   npx @modelcontextprotocol/inspector@2.18.0 --transport sse --server-url http://localhost:8080/sse
   ```

---

## Overzicht van de Inspector-interface

Het volgende conceptuele diagram toont een Inspector-sessie; het is geen
exacte schermafbeelding van de huidige gebruikersinterface:

```
┌─────────────────────────────────────────────────────────────┐
│  MCP Inspector                              [Connected ✅]   │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐         │
│  │   🔧 Tools  │  │ 📄 Resources│  │ 💬 Prompts  │         │
│  │    (3)      │  │    (2)      │  │    (1)      │         │
│  └─────────────┘  └─────────────┘  └─────────────┘         │
│                                                             │
│  ┌───────────────────────────────────────────────────────┐ │
│  │  📋 Message Log (example ordering)                    │ │
│  │  ─────────────────────────────────────────────────── │ │
│  │  → server/discover                                    │ │
│  │  ← supported versions and capabilities                │ │
│  │  → tools/list                                         │ │
│  │  ← tools (3 tools)                                    │ │
│  └───────────────────────────────────────────────────────┘ │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## Tools testen

### Beschikbare tools weergeven

Een invoerschema beschrijft de parameters die een tool accepteert.

1. Klik op het tabblad **Tools** tabblad
2. Inspector roept automatisch `tools/list`
3. Je ziet alle geregistreerde tools met:
   - Toolnaam
   - Beschrijving
   - Invoerschema (parameters)

### Een tool aanroepen

1. Selecteer een tool in de lijst
2. Vul de vereiste parameters in het formulier in
3. Klik op **Run Tool**
4. Bekijk het antwoord in het resultatenvenster

**Voorbeeld: een calculatortool testen**

Dit is een illustratief resultaat; de exacte tekst hangt af van de server.

```
Tool: add
Parameters:
  a: 25
  b: 17

Response:
{
  "content": [
    {
      "type": "text",
      "text": "42"
    }
  ]
}
```

### Toolfouten opsporen

Wanneer een tool mislukt, toont Inspector:

Het volgende is een illustratieve protocolfout. Sommige toolfouten
geven in plaats daarvan een toolresultaat met `isError: true`.

```
Error Response:
{
  "error": {
    "code": -32602,
    "message": "Invalid params: 'b' is required"
  }
}
```

Veelvoorkomende foutcodes:
| Code | Betekenis |
|------|---------|
| -32700 | Parsefout (ongeldige JSON) |
| -32600 | Ongeldig verzoek |
| -32601 | Methode niet gevonden |
| -32602 | Ongeldige parameters |
| -32603 | Interne fout |

---

## Resources testen

### Resources weergeven

Een URI identificeert een resource; het MIME-type beschrijft het soort inhoud dat deze
teruggeeft, bijvoorbeeld `application/json`.

1. Klik op het tabblad **Resources** tabblad
2. Inspector roept `resources/list`
3. Je ziet:
   - Resource-URI's
   - Namen en beschrijvingen
   - MIME-typen

### Een resource lezen

1. Selecteer een resource
2. Klik op **Read Resource**
3. Bekijk de geretourneerde inhoud

**Illustratieve uitvoer:** De resource en inhoud van je server zullen anders zijn.

```
Resource: file:///config/settings.json
Content-Type: application/json

{
  "config": {
    "debug": true,
    "maxConnections": 10
  }
}
```

---

## Prompts testen

### Prompts weergeven

1. Klik op het tabblad **Prompts** tabblad
2. Inspector roept `prompts/list`
3. Bekijk de beschikbare promptsjablonen

### Een prompt ophalen

1. Selecteer een prompt
2. Vul eventuele vereiste argumenten in
3. Klik op **Get Prompt**
4. Bekijk de gerenderde promptberichten

---

## Berichtenlog analyseren

In de berichtenlog staan MCP-protocolberichten. `2026-07-28` heeft geen
`initialize` handshake nodig en er hoeft niet eerst een verzoek te worden gedaan. Elke server MOET
implementeren `server/discover`; een client MAG dit aanroepen of MAG eerst een gewoon
verzoek verzenden, omdat elk verzoek zijn eigen versie en mogelijkheden bevat
in `_meta`.

De twee onderstaande transcripten zijn **voorbeelden van twee geldige volgordes**, geen regel
die Inspector of een andere client volgt. Ze zijn verkort: verplichte metadata van verzoeken en inhoud zijn weggelaten
om ze leesbaar te houden. Gebruik het volledige
[handmatige HTTP-voorbeeld](../08-testing/README.md#manual-testing) voor onbewerkte verzoeken.

**Voorbeeld A: deze client voert eerst discovery uit.**

```
14:32:01 → {"jsonrpc":"2.0","id":1,"method":"server/discover",...}
14:32:01 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","supportedVersions":["2026-07-28"],...}}
14:32:02 → {"jsonrpc":"2.0","id":2,"method":"tools/list",...}
14:32:02 ← {"jsonrpc":"2.0","id":2,"result":{"resultType":"complete","tools":[...],...}}
14:32:05 → {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add",...}}
14:32:05 ← {"jsonrpc":"2.0","id":3,"result":{"resultType":"complete","content":[...]}}
```

**Voorbeeld B: deze client slaat discovery over.** `tools/list` is het eerste moderne
verzoek, en het slaagt:

```text
14:40:10 → {"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
14:40:10 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","tools":[...]}}
```

De `first-request-without-discovery` stap in het gedeelde
[3.17-wiretranscript](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) controleert
Voorbeeld B tegen een echte server. Voer het uit met
`python 03-GettingStarted/17-stateless-core/test_transcript.py -- python 03-GettingStarted/17-stateless-core/solution/python/server.py`.

### Waar je op moet letten

- **Verzoek/Antwoordparen**: Elk `→` moet een overeenkomstig `←`
- **Foutmeldingen**: Let op `"error"` in antwoorden
- **Timing**: Grote tussenpozen kunnen wijzen op prestatieproblemen
- **Protocolversie**: De `_meta` van elk verzoek vermeldt een versie uit de `supportedVersions`van de server; een niet-ondersteunde versie geeft een fout `-32022`

---

## VS Code-integratie

Je kunt Inspector rechtstreeks vanuit VS Code uitvoeren:

### launch.json gebruiken

Open het gebouwde [TypeScript-voorbeeld voor de eerste server](../01-first-server/solution/typescript/README.md)
als de VS Code-werkruimte. De volgende configuraties gebruiken de
`build/index.js`ervan; bouw het voorbeeld eerst.

Genereer eerst een verse, willekeurige `MCP_INSPECTOR_API_TOKEN` in de omgeving
die wordt gebruikt om VS Code te starten. Bijvoorbeeld, in een shell waarin Node.js beschikbaar is:

```sh
export MCP_INSPECTOR_API_TOKEN="$(node -e 'console.log(require("crypto").randomBytes(32).toString("hex"))')"
```

Start VS Code vanuit die omgeving, zodat de taken en startconfiguratie
dezelfde waarde overnemen. Deel het token niet.

Voeg toe aan `.vscode/launch.json`:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Debug with MCP Inspector",
      "type": "node",
      "request": "launch",
      "runtimeExecutable": "npx",
      "runtimeArgs": [
        "@modelcontextprotocol/inspector@2.18.0",
        "node",
        "${workspaceFolder}/build/index.js"
      ],
      "console": "integratedTerminal"
    },
    {
      "name": "Open MCP Inspector",
      "type": "chrome",
      "request": "launch",
      "url": "http://localhost:6274/?MCP_INSPECTOR_API_TOKEN=${env:MCP_INSPECTOR_API_TOKEN}",
      "preLaunchTask": "Start MCP Inspector"
    }
  ]
}
```

### Taken gebruiken

Voeg toe aan `.vscode/tasks.json`:

```json
{
  "version": "2.0.0",
  "tasks": [
    {
      "label": "Start MCP Inspector",
      "type": "shell",
      "command": "npx @modelcontextprotocol/inspector@2.18.0 node ${workspaceFolder}/build/index.js",
      "options": {
        "env": {
          "MCP_INSPECTOR_API_TOKEN": "${env:MCP_INSPECTOR_API_TOKEN}",
          "MCP_AUTO_OPEN_ENABLED": "false"
        }
      },
      "isBackground": true,
      "problemMatcher": {
        "pattern": {
          "regexp": "^$"
        },
        "background": {
          "activeOnStart": true,
          "beginsPattern": "Starting MCP inspector",
          "endsPattern": "is up and running"
        }
      }
    }
  ]
}
```

De taak en de browser gebruiken hetzelfde token dat via de omgeving wordt doorgegeven. De taak schakelt
het eigen browservenster van Inspector uit; de `endsPattern` wacht op het gereedbericht van de web
service. Houd het token en de lokale URL privé.

---

## Veelvoorkomende scenario's voor foutopsporing

### Scenario 1: Server maakt geen verbinding

**Symptomen:** Inspector toont "Verbinding verbroken" of blijft hangen op "Verbinding maken..."

**Checklist:**
1. ✅ Klopt de serveropdracht?
2. ✅ Zijn alle afhankelijkheden geïnstalleerd?
3. ✅ Is het serverpad absoluut of relatief ten opzichte van de huidige map?
4. ✅ Zijn de vereiste omgevingsvariabelen ingesteld?

**Stappen voor foutopsporing:**
```bash
# Test server manually first
python -c "import your_server_module; print('OK')"

# Start the server and check for import errors; stop it with Ctrl+C
python -m your_server_module

# Verify MCP SDK is installed
pip show mcp
```

### Scenario 2: Tools worden niet weergegeven

**Symptomen:** Het tabblad Tools toont een lege lijst

**Mogelijke oorzaken:**
1. Tools zijn niet geregistreerd tijdens de serverinitialisatie
2. De server is na het opstarten vastgelopen
3. `tools/list` handler geeft een lege array terug

**Stappen voor foutopsporing:**
1. Controleer de berichtenlog op een `tools/list` antwoord
2. Voeg logging toe aan de code voor toolregistratie
3. Controleer of de `@mcp.tool()` decorators aanwezig zijn (Python)

### Scenario 3: Tool geeft een fout

**Symptomen:** De toolaanroep geeft een foutantwoord terug

**Aanpak voor foutopsporing:**
1. Lees de foutmelding zorgvuldig
2. Controleer of de parametertypen overeenkomen met het schema
3. Voeg try/catch toe met gedetailleerde foutmeldingen
4. Controleer de serverlogboeken op stacktraces

**Voorbeeld van verbeterde foutafhandeling:**

```python
from mcp.server.mcpserver.exceptions import ToolError

@mcp.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b
```

### Scenario 4: Resource-inhoud is leeg

**Symptomen:** De resource wordt teruggegeven, maar de inhoud is leeg of null

**Checklist:**
1. ✅ Het bestandspad of de URI klopt
2. ✅ De server heeft toestemming om de resource te lezen
3. ✅ De resource-inhoud wordt correct teruggegeven

---

## Geavanceerde functies van Inspector

### Aangepaste headers (HTTP en SSE)

Deze opdrachten gebruiken een tijdelijk token. Geef geen echte inloggegevens mee op de
opdrachtregel, waar andere processen of de shellgeschiedenis ze kunnen blootleggen.

```bash
# Web UI, preconfigured for an SSE server
npx @modelcontextprotocol/inspector@2.18.0 \
  --transport sse \
  --server-url http://localhost:8080/sse \
  --header "Authorization: Bearer your-token"

# CLI mode against a Streamable HTTP server
npx @modelcontextprotocol/inspector@2.18.0 --cli http://localhost:8080/mcp \
  --transport http \
  --header "Authorization: Bearer your-token" \
  --protocol-era modern \
  --method tools/list
```

### Stacktraces voor fouten in Inspector

```bash
MCP_DEBUG=1 npx @modelcontextprotocol/inspector@2.18.0 python server.py
```

`MCP_DEBUG` (of `DEBUG`) zorgt ervoor dat Inspector bij fouten volledige stacktraces afdrukt. Bekijk de stderr-uitvoer om te zien wat je server doet; Inspector toont die in de webinterface, evenals de berichten in het geschiedenispaneel.

### Sessies opnemen

Inspector kan berichtenlogboeken exporteren voor latere analyse:
1. Klik op **Export Log** in het berichtenvenster
2. Sla het JSON-bestand op
3. Verwijder vóór het delen inloggegevens, tokens, persoonlijke gegevens en andere
   gevoelige informatie uit de log.

---

## Aanbevolen werkwijzen

1. **Test vroeg en vaak** - Gebruik Inspector tijdens de ontwikkeling, niet alleen wanneer er iets misgaat
2. **Begin eenvoudig** - Test de basisverbinding voordat je complexe toolaanroepen doet
3. **Controleer het schema** - Veel fouten komen door verschillen in parametertypen
4. **Lees foutmeldingen** - MCP-fouten zijn meestal informatief
5. **Houd Inspector geopend** - Zo spoor je problemen op tijdens het ontwikkelen

---

## Samenvatting

Met Inspector kun je serverfuncties ontdekken en aanroepen en antwoorden
onderzoeken. Gebruik voor de voorbeelden in deze les de moderne protocolmodus.

## Controleer je begrip

1. Wat toont Inspector wanneer je tools weergeeft?
2. Bewijst een geslaagde lokale toolaanroep dat een externe implementatie veilig is?

De toollijst beschrijft welke tools de server beschikbaar heeft. Een geslaagde aanroep helpt
het gedrag te controleren, maar bewijst niet dat een externe implementatie veilig is.

## Volgende stap

Ga verder met [MCP-beveiliging](../../02-Security/README.md). Doorloop daarna
[eenvoudige authenticatie](../11-simple-auth/README.md),
[OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md), en
[Microsoft Entra-beveiliging](../../05-AdvancedTopics/mcp-security-entra/README.md).
Ga daarna terug naar [testen](../08-testing/README.md) en
[implementatie](../09-deployment/README.md).

---

## Aanvullende bronnen

- [MCP Inspector GitHub-repository](https://github.com/modelcontextprotocol/inspector)
- [MCP-specificatie - Protocolberichten](https://modelcontextprotocol.io/specification/2026-07-28/)
- [JSON-RPC 2.0-specificatie](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->