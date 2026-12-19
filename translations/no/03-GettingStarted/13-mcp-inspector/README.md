# Feilsøking med MCP Inspector

Denne leksjonen tar utgangspunkt i [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Nybegynner. **Anslått tidsbruk:** 30–45 minutter, oppsett ikke medregnet.
**Forutsetning:** [Din første server](../01-first-server/README.md) og
[Streamable HTTP](../06-http-streaming/README.md).

**Reise:** [Forrige: Streamable HTTP](../06-http-streaming/README.md) |
[Neste: MCP-sikkerhet](../../02-Security/README.md).

> [!NOTE]
> Nettverkseksemplene i denne veiledningen bruker **Streamable HTTP** transporten
> (`--transport http`) og serverens `/mcp` endepunkt. Den eldre HTTP+SSE-
> transporten (`/sse` endepunkt) ble avskrevet i MCP-spesifikasjonen `2025-03-26`; bruk
> `--transport sse` bare for å teste eldre servere som ennå ikke er migrert.

Den **MCP Inspector** er et viktig feilsøkingsverktøy som lar deg teste og feilsøke MCP-serverne dine interaktivt uten at du trenger et fullverdig AI-vertsprogram. Tenk på det som «Postman for MCP» – det gir deg et visuelt grensesnitt for å sende forespørsler, vise svar og forstå hvordan serveren oppfører seg.

## Dette lærer du

Koble Inspector til en server, undersøk verktøyene og svarene dens, og bruk feilmeldings-
detaljer til å feilsøke en forespørsel.

## Hvorfor bruke MCP Inspector?

Når du bygger MCP-servere, vil du ofte støte på disse utfordringene:

- **"Kjører serveren min i det hele tatt?"** – Inspector viser tilkoblingsstatus
- **"Er verktøyene mine registrert riktig?"** – Inspector viser alle tilgjengelige verktøy
- **"Hva er svarformatet?"** – Inspector viser fullstendige JSON-svar
- **"Hvorfor fungerer ikke dette verktøyet?"** – Inspector viser detaljerte feilmeldinger

## Forutsetninger

- Node.js 26.14.0 LTS (brukes til kommandolinjekontroller)
- npm (følger med Node.js)
- En MCP-server å teste (se [Modul 3.1 – Første server](../01-first-server/README.md))

## Installasjon

Inspector 2.17.0 er berørt av en [sikkerhetsadvarsel fra oppstrømsprosjektet](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
Bruk i stedet den korrigerte versjonen 2.18.0.

Disse kommandoene krever at Inspector 2.18.0 er tilgjengelig i npm-registeret ditt.
Hvis registeret ikke finner denne versjonen, kan du bruke
[instruksjonene for å bygge fra kildekoden](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
som et alternativ med bare CLI, i stedet for å bruke en eldre versjon.

### Alternativ 1: Kjør med npx (Anbefales for rask testing)

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

### Alternativ 2: Installer globalt

```bash
npm install -g @modelcontextprotocol/inspector@2.18.0
mcp-inspector
```

### Alternativ 3: Legg til i prosjektet

```bash
cd your-mcp-server-project
npm install --save-dev @modelcontextprotocol/inspector@2.18.0
```

Legg til i `package.json`:
```json
{
  "scripts": {
    "inspector": "mcp-inspector"
  }
}
```

---

## Koble til serveren din

Velg protokollgenerasjon **moderne** i brukergrensesnittet. CLI-kommandoer må inneholde
`--protocol-era modern`; standardverdien for et mål angitt ad hoc kan være eldre.
Alternativet med bygging fra kildekoden ovenfor gjelder CLI, ikke nettgrensesnittet.

Følg
[veiledningen for TypeScript og den første serveren](../01-first-server/solution/typescript/README.md):
for et fullstendig lokalt eksempel. Installer og bygg den, og bruk deretter Inspector CLI-kommandoen for å vise `add`
verktøyet. Kommandoene nedenfor bruker plassholderbaner til serveren; erstatt dem med baner
til din egen server.

### stdio-servere (Lokal prosess)

For servere som kommuniserer via standard inn/og ut:

Inspector starter serveren med et minimalt miljø, så skallvariabler
videreformidles ikke automatisk. Bruk `-e` bare for ikke-sensitive verdier.
For servere som krever legitimasjon, bruk en sikker metode for håndtering av legitimasjon
som passer for miljøet ditt, i stedet for å legge hemmeligheter i argumenter.

```bash
# Python server
npx @modelcontextprotocol/inspector@2.18.0 python -m your_server_module

# Node.js server
npx @modelcontextprotocol/inspector@2.18.0 node ./build/index.js

# With a non-sensitive environment variable for the server (-e is repeatable)
npx @modelcontextprotocol/inspector@2.18.0 -e LOG_LEVEL=info python server.py
```

Kommandoargumenter kan vises i prosesslister og skallhistorikk. Ikke
legg ekte legitimasjon på kommandolinjen.

### Streamable HTTP-servere (Nettverk)

For servere som kjører som HTTP-tjenester:

1. Start serveren først:
   ```bash
   python server.py  # Streamable HTTP endpoint at http://localhost:8080/mcp
   ```

2. Start Inspector og koble til:
   ```bash
   # Streamable HTTP server
   npx @modelcontextprotocol/inspector@2.18.0 --transport http --server-url http://localhost:8080/mcp

   # Legacy HTTP+SSE server (only exposes /sse)
   npx @modelcontextprotocol/inspector@2.18.0 --transport sse --server-url http://localhost:8080/sse
   ```

---

## Oversikt over Inspector-grensesnittet

Følgende konseptuelle diagram illustrerer en Inspector-økt; det er ikke
et nøyaktig skjermbilde av det nåværende brukergrensesnittet:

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

## Teste verktøy

### Vise tilgjengelige verktøy

Et inndataskjema beskriver parameterne et verktøy godtar.

1. Klikk på **Verktøy** -fanen
2. Inspector kaller automatisk `tools/list`
3. Du ser alle registrerte verktøy med:
   - Verktøynavn
   - Beskrivelse
   - Inndataskjema (parametere)

### Kalle et verktøy

1. Velg et verktøy fra listen
2. Fyll ut de nødvendige parameterne i skjemaet
3. Klikk på **Kjør verktøy**
4. Vis svaret i resultatpanelet

**Eksempel: Testing av et kalkulatorverktøy**

Dette er et illustrerende resultat; den nøyaktige teksten avhenger av serveren.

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

### Feilsøke verktøyfeil

Når et verktøy mislykkes, viser Inspector:

Følgende er en illustrerende protokollfeil. Noen verktøyfeil
returnerer i stedet et verktøyresultat med `isError: true`.

```
Error Response:
{
  "error": {
    "code": -32602,
    "message": "Invalid params: 'b' is required"
  }
}
```

Vanlige feilkoder:
| Kode | Betydning |
|------|---------|
| -32700 | Analysefeil (ugyldig JSON) |
| -32600 | Ugyldig forespørsel |
| -32601 | Metoden ble ikke funnet |
| -32602 | Ugyldige parametere |
| -32603 | Intern feil |

---

## Teste ressurser

### Vise ressurser

En URI identifiserer en ressurs; MIME-typen beskriver hva slags innhold den
returnerer, for eksempel `application/json`.

1. Klikk på **Ressurser** -fanen
2. Inspector kaller `resources/list`
3. Du ser:
   - Ressurs-URI-er
   - Navn og beskrivelser
   - MIME-typer

### Lese en ressurs

1. Velg en ressurs
2. Klikk på **Les ressurs**
3. Vis innholdet som returneres

**Illustrerende resultat:** Ressursen og innholdet på serveren din vil være annerledes.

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

## Teste ledetekster

### Vise ledetekster

1. Klikk på **Ledetekster** -fanen
2. Inspector kaller `prompts/list`
3. Vis tilgjengelige ledetekstmaler

### Hente en ledetekst

1. Velg en ledetekst
2. Fyll ut eventuelle nødvendige argumenter
3. Klikk på **Hent ledetekst**
4. Se de gjengitte ledetekstmeldingene

---

## Analyse av meldingsloggen

Meldingsloggen viser MCP-protokollmeldinger. `2026-07-28` har ingen
`initialize` håndtrykk, og ingen forespørsel trenger å komme først. Alle servere MÅ
implementere `server/discover`; en klient KAN kalle den, eller KAN sende en vanlig
forespørsel først, fordi hver forespørsel inneholder sin egen versjon og sine egne funksjoner
i `_meta`.

De to transkripsjonene nedenfor er **eksempler på to gyldige rekkefølger**, ikke en regel
som Inspector eller en annen klient følger. De er forkortet: obligatoriske
metadata for forespørsler og innhold er utelatt for å gjøre dem lettere å lese. Bruk det fullstendige
[manuelle HTTP-eksempelet](../08-testing/README.md#manual-testing) for rå forespørsler.

**Eksempel A: denne klienten oppdager først.**

```
14:32:01 → {"jsonrpc":"2.0","id":1,"method":"server/discover",...}
14:32:01 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","supportedVersions":["2026-07-28"],...}}
14:32:02 → {"jsonrpc":"2.0","id":2,"method":"tools/list",...}
14:32:02 ← {"jsonrpc":"2.0","id":2,"result":{"resultType":"complete","tools":[...],...}}
14:32:05 → {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add",...}}
14:32:05 ← {"jsonrpc":"2.0","id":3,"result":{"resultType":"complete","content":[...]}}
```

**Eksempel B: denne klienten hopper over oppdagelse.** `tools/list` er den første moderne
forespørselen, og den lykkes:

```text
14:40:10 → {"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
14:40:10 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","tools":[...]}}
```

Trinnet `first-request-without-discovery` i den felles
[3.17-trådløse transkripsjonen](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) kontrollerer
eksempel B mot en ekte server. Kjør det med
`python 03-GettingStarted/17-stateless-core/test_transcript.py -- python 03-GettingStarted/17-stateless-core/solution/python/server.py`.

### Hva du bør se etter

- **Forespørsel/svar-par**: Hver `→` bør ha et tilsvarende `←`
- **Feilmeldinger**: Se etter `"error"` i svarene
- **Tidsbruk**: Lange opphold kan tyde på ytelsesproblemer
- **Protokollversjon**: Hver forespørsels `_meta` angir en versjon fra serverens `supportedVersions`; en versjon som ikke støttes, returnerer en feil `-32022`

---

## VS Code-integrasjon

Du kan kjøre Inspector direkte fra VS Code:

### Bruke launch.json

Åpne den bygde [TypeScript-eksempelserveren](../01-first-server/solution/typescript/README.md)
som VS Code-arbeidsområde. Følgende konfigurasjoner bruker dens
`build/index.js`; bygg eksempelkoden først.

Generer først et nytt tilfeldig `MCP_INSPECTOR_API_TOKEN` i miljøet
som brukes til å starte VS Code. For eksempel i et skall der Node.js er tilgjengelig:

```sh
export MCP_INSPECTOR_API_TOKEN="$(node -e 'console.log(require("crypto").randomBytes(32).toString("hex"))')"
```

Start VS Code fra dette miljøet, slik at oppgavene og startkonfigurasjonen
arver den samme verdien. Ikke del tokenet.

Legg til i `.vscode/launch.json`:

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

### Bruke oppgaver

Legg til i `.vscode/tasks.json`:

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

Oppgaven og nettleseren bruker det samme tokenet fra miljøet. Oppgaven slår
av Inspector sitt eget nettleservindu; dens `endsPattern` venter på at nett-
tjenesten sender meldingen om at den er klar. Hold tokenet og den lokale URL-en privat.

---

## Vanlige feilsøkingsscenarioer

### Scenario 1: Serveren kobler ikke til

**Symptomer:** Inspector viser «Frakoblet» eller blir stående på «Kobler til …»

**Sjekkliste:**
1. ✅ Er serverkommandoen riktig?
2. ✅ Er alle avhengigheter installert?
3. ✅ Er serverbanen absolutt eller relativ til gjeldende katalog?
4. ✅ Er nødvendige miljøvariabler angitt?

**Feilsøkingstrinn:**
```bash
# Test server manually first
python -c "import your_server_module; print('OK')"

# Start the server and check for import errors; stop it with Ctrl+C
python -m your_server_module

# Verify MCP SDK is installed
pip show mcp
```

### Scenario 2: Verktøy vises ikke

**Symptomer:** Verktøy-fanen viser en tom liste

**Mulige årsaker:**
1. Verktøyene ble ikke registrert under initialiseringen av serveren
2. Serveren krasjet etter oppstart
3. `tools/list` handleren returnerer en tom matrise

**Feilsøkingstrinn:**
1. Kontroller meldingsloggen for et `tools/list` svar
2. Legg til logging i koden for verktøyregistrering
3. Kontroller at `@mcp.tool()` dekoratører er til stede (Python)

### Scenario 3: Verktøyet returnerer en feil

**Symptomer:** Verktøykallet returnerer et feilsvar

**Feilsøkingsmetode:**
1. Les feilmeldingen nøye
2. Kontroller at parametertypene samsvarer med skjemaet
3. Legg til try/catch med detaljerte feilmeldinger
4. Se etter stakkspor i serverloggene

**Eksempel på forbedret feilhåndtering:**

```python
from mcp.server.mcpserver.exceptions import ToolError

@mcp.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b
```

### Scenario 4: Ressursinnholdet er tomt

**Symptomer:** Ressursen returneres, men innholdet er tomt eller null

**Sjekkliste:**
1. ✅ Filbanen eller URI-en er riktig
2. ✅ Serveren har tillatelse til å lese ressursen
3. ✅ Ressursinnholdet returneres riktig

---

## Avanserte Inspector-funksjoner

### Egendefinerte headere (HTTP og SSE)

Disse kommandoene bruker et plassholdertoken. Unngå å sende ekte legitimasjon på
kommandolinjen, der andre prosesser eller skallhistorikken kan eksponere den.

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

### Stakkspor for Inspector-feil

```bash
MCP_DEBUG=1 npx @modelcontextprotocol/inspector@2.18.0 python server.py
```

`MCP_DEBUG` (eller `DEBUG`) får Inspector til å skrive ut fullstendige stakkspor når den mislykkes. Se på stderr-utdataene for å finne ut hva serveren gjør; Inspector viser dem i nettgrensesnittet sammen med meldingene i historikkpanelet.

### Ta opp økter

Inspector kan eksportere meldingslogger for senere analyse:
1. Klikk på **Eksporter logg** i meldingspanelet
2. Lagre JSON-filen
3. Fjern legitimasjon, token, personopplysninger og annen
   sensitiv informasjon fra loggen før du deler den.

---

## Beste praksis

1. **Test tidlig og ofte** – Bruk Inspector under utviklingen, ikke bare når noe går galt
2. **Begynn enkelt** – Test grunnleggende tilkobling før du prøver komplekse verktøykall
3. **Kontroller skjemaet** – Mange feil skyldes at parametertyper ikke samsvarer
4. **Les feilmeldingene** – MCP-feil er vanligvis beskrivende
5. **La Inspector være åpen** – Den hjelper deg med å fange opp problemer mens du utvikler

---

## Sammendrag

Inspector hjelper deg med å finne og kalle serverfunksjoner og undersøke
svar. Bruk moderne protokollmodus for eksemplene i denne leksjonen.

## Test forståelsen din

1. Hva viser Inspector når du viser verktøyene?
2. Beviser et vellykket lokalt verktøykall at en ekstern utrulling er sikker?

Verktøylisten beskriver hvilke verktøy serveren har tilgjengelig. Et vellykket kall hjelper deg med å
kontrollere funksjonaliteten, men fastslår ikke sikkerheten til en ekstern utrulling.

## Neste

Fortsett til [MCP-sikkerhet](../../02-Security/README.md). Gå deretter gjennom
[enkel autentisering](../11-simple-auth/README.md),
[OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md), og
[Microsoft Entra-sikkerhet](../../05-AdvancedTopics/mcp-security-entra/README.md).
Gå deretter tilbake til [testing](../08-testing/README.md) og
[utrulling](../09-deployment/README.md).

---

## Flere ressurser

- [MCP Inspector på GitHub](https://github.com/modelcontextprotocol/inspector)
- [MCP-spesifikasjonen – protokollmeldinger](https://modelcontextprotocol.io/specification/2026-07-28/)
- [JSON-RPC 2.0-spesifikasjonen](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->