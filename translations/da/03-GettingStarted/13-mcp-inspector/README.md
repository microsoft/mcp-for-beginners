# Fejlsøgning med MCP Inspector

Denne lektion følger [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Begynder. **Tidsestimat:** 30–45 minutter, eksklusive opsætning.
**Forudsætning:** [Din første server](../01-first-server/README.md) og
[Streamable HTTP](../06-http-streaming/README.md).

**Forløb:** [Forrige: Streamable HTTP](../06-http-streaming/README.md) |
[Næste: MCP-sikkerhed](../../02-Security/README.md).

> [!NOTE]
> Netværkseksemplerne i denne vejledning bruger **Streamable HTTP** transporten
> (`--transport http`) og serverens `/mcp` endpoint. Den ældre HTTP+SSE
> transport (`/sse` endpoint) blev forældet i MCP-specifikationen `2025-03-26`; brug
> `--transport sse` kun til at teste ældre servere, der endnu ikke er migreret.

MCP Inspector er et vigtigt **MCP Inspector** fejlfindingsværktøj, der giver dig mulighed for interaktivt at teste og fejlfinde dine MCP-servere uden at skulle bruge et komplet AI-værtsprogram. Tænk på det som »Postman til MCP« – det giver dig en visuel grænseflade til at sende anmodninger, se svar og forstå, hvordan din server opfører sig.

## Det lærer du

Tilslut Inspector til en server, undersøg dens værktøjer og svar, og brug fejloplysninger
til at fejlfinde en anmodning.

## Hvorfor bruge MCP Inspector?

Når du bygger MCP-servere, støder du ofte på følgende udfordringer:

- **"Kører min server overhovedet?"** – Inspector viser forbindelsesstatus
- **"Er mine værktøjer registreret korrekt?"** – Inspector viser alle tilgængelige værktøjer
- **"Hvilket format har svaret?"** – Inspector viser komplette JSON-svar
- **"Hvorfor virker dette værktøj ikke?"** – Inspector viser detaljerede fejlmeddelelser

## Forudsætninger

- Node.js 26.14.0 LTS (bruges til kontrol af kommandolinjen)
- npm (følger med Node.js)
- En MCP-server, der skal testes (se [Modul 3.1 – Første server](../01-first-server/README.md))

## Installation

Inspector 2.17.0 er berørt af en [sikkerhedsadvisory fra upstream](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
Brug i stedet den rettede version 2.18.0.

Disse kommandoer kræver, at Inspector 2.18.0 er tilgængelig i dit npm-register.
Hvis registret ikke kan finde den version, kan du bruge
[vejledningen til at bygge fra kildekoden](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
som et alternativ, der kun bruger CLI, i stedet for at erstatte den med en ældre version.

### Mulighed 1: Kør med npx (Anbefales til hurtig test)

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

### Mulighed 2: Installer globalt

```bash
npm install -g @modelcontextprotocol/inspector@2.18.0
mcp-inspector
```

### Mulighed 3: Føj til dit projekt

```bash
cd your-mcp-server-project
npm install --save-dev @modelcontextprotocol/inspector@2.18.0
```

Føj til `package.json`:
```json
{
  "scripts": {
    "inspector": "mcp-inspector"
  }
}
```

---

## Opret forbindelse til din server

Vælg protokolgeneration **moderne** i brugergrænsefladen. CLI-kommandoer skal indeholde
`--protocol-era modern`; standardværdien for et ad hoc-mål kan være ældre.
Alternativet med at bygge fra kildekoden ovenfor gælder CLI, ikke webbrugergrænsefladen.

Følg
[vejledningen til den første TypeScript-server](../01-first-server/solution/typescript/README.md):
for et komplet lokalt eksempel: installer og byg den, og brug derefter dens Inspector CLI-kommando til at vise `add`
værktøjet. Kommandoerne nedenfor bruger pladsholderstier til serveren; erstat dem med stier
til din egen server.

### stdio-servere (Lokal proces)

For servere, der kommunikerer via standardinput/og -output:

Inspector starter serveren med et minimalt miljø, så shellvariabler
overføres ikke automatisk. Brug `-e` kun til ikke-følsomme værdier.
Til servere, der kræver legitimationsoplysninger, skal du bruge en sikker metode til håndtering af legitimationsoplysninger,
der passer til dit miljø, i stedet for at angive hemmeligheder som argumenter.

```bash
# Python server
npx @modelcontextprotocol/inspector@2.18.0 python -m your_server_module

# Node.js server
npx @modelcontextprotocol/inspector@2.18.0 node ./build/index.js

# With a non-sensitive environment variable for the server (-e is repeatable)
npx @modelcontextprotocol/inspector@2.18.0 -e LOG_LEVEL=info python server.py
```

Kommandoargumenter kan vises i proceslister og shellhistorik. Angiv ikke
rigtige legitimationsoplysninger på kommandolinjen.

### Streamable HTTP-servere (Netværk)

For servere, der kører som HTTP-tjenester:

1. Start serveren først:
   ```bash
   python server.py  # Streamable HTTP endpoint at http://localhost:8080/mcp
   ```

2. Start Inspector, og opret forbindelse:
   ```bash
   # Streamable HTTP server
   npx @modelcontextprotocol/inspector@2.18.0 --transport http --server-url http://localhost:8080/mcp

   # Legacy HTTP+SSE server (only exposes /sse)
   npx @modelcontextprotocol/inspector@2.18.0 --transport sse --server-url http://localhost:8080/sse
   ```

---

## Oversigt over Inspector-grænsefladen

Følgende konceptuelle diagram illustrerer en Inspector-session; det er ikke
et nøjagtigt skærmbillede af den aktuelle brugergrænseflade:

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

## Test af værktøjer

### Visning af tilgængelige værktøjer

Et inputskema beskriver de parametre, et værktøj accepterer.

1. Klik på fanen **Værktøjer** i
2. Inspector kalder automatisk `tools/list`
3. Du får vist alle registrerede værktøjer med:
   - Værktøjsnavn
   - Beskrivelse
   - Inputskema (parametre)

### Kald af et værktøj

1. Vælg et værktøj på listen
2. Udfyld de påkrævede parametre i formularen
3. Klik på **Kør værktøj**
4. Se svaret i resultatpanelet

**Eksempel: Test af et regneværktøj**

Dette er et illustrativt resultat; den nøjagtige tekst afhænger af serveren.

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

### Fejlfinding af værktøjsfejl

Når et værktøj fejler, viser Inspector:

Følgende er en illustrativ protokolfejl. Nogle værktøjsfejl
returnerer i stedet et værktøjsresultat med `isError: true`.

```
Error Response:
{
  "error": {
    "code": -32602,
    "message": "Invalid params: 'b' is required"
  }
}
```

Almindelige fejlkoder:
| Kode | Betydning |
|------|---------|
| -32700 | Fortolkningsfejl (ugyldig JSON) |
| -32600 | Ugyldig anmodning |
| -32601 | Metoden blev ikke fundet |
| -32602 | Ugyldige parametre |
| -32603 | Intern fejl |

---

## Test af ressourcer

### Visning af ressourcer

En URI identificerer en ressource; dens MIME-type beskriver typen af indhold, den
returnerer, f.eks. `application/json`.

1. Klik på fanen **Ressourcer** i
2. Inspector kalder `resources/list`
3. Du får vist:
   - Ressource-URI'er
   - Navne og beskrivelser
   - MIME-typer

### Læsning af en ressource

1. Vælg en ressource
2. Klik på **Læs ressource**
3. Se det returnerede indhold

**Illustrativt output:** Din servers ressource og indhold vil være anderledes.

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

## Test af prompts

### Visning af prompts

1. Klik på fanen **Prompts** i
2. Inspector kalder `prompts/list`
3. Se tilgængelige promptskabeloner

### Hentning af en prompt

1. Vælg en prompt
2. Udfyld eventuelle påkrævede argumenter
3. Klik på **Hent prompt**
4. Se de gengivne promptmeddelelser

---

## Analyse af meddelelsesloggen

Meddelelsesloggen viser MCP-protokolmeddelelser. `2026-07-28` har ingen
`initialize` håndtryk, og der behøver ikke komme en anmodning først. Alle servere SKAL
implementere `server/discover`; en klient KAN kalde den eller KAN sende en almindelig
anmodning først, fordi hver anmodning indeholder sin egen version og sine egne funktioner
i `_meta`.

De to transskriptioner nedenfor er **eksempler på to gyldige rækkefølger**, ikke en regel
som Inspector eller en anden klient følger. De er forkortede: De udelader
obligatoriske anmodningsmetadata og indhold for at gøre dem lettere at læse. Brug det komplette
[manuelle HTTP-eksempel](../08-testing/README.md#manual-testing) til rå anmodninger.

**Eksempel A: Denne klient foretager først en opdagelse.**

```
14:32:01 → {"jsonrpc":"2.0","id":1,"method":"server/discover",...}
14:32:01 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","supportedVersions":["2026-07-28"],...}}
14:32:02 → {"jsonrpc":"2.0","id":2,"method":"tools/list",...}
14:32:02 ← {"jsonrpc":"2.0","id":2,"result":{"resultType":"complete","tools":[...],...}}
14:32:05 → {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add",...}}
14:32:05 ← {"jsonrpc":"2.0","id":3,"result":{"resultType":"complete","content":[...]}}
```

**Eksempel B: Denne klient springer opdagelsen over.** `tools/list` er den første moderne
anmodning, og den lykkes:

```text
14:40:10 → {"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
14:40:10 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","tools":[...]}}
```

Trinnet `first-request-without-discovery` i den fælles
[3.17-wiretransskription](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) kontrollerer
eksempel B mod en rigtig server. Kør det med
`python 03-GettingStarted/17-stateless-core/test_transcript.py -- python 03-GettingStarted/17-stateless-core/solution/python/server.py`.

### Hvad du skal se efter

- **Anmodning/par af svar**: Hver `→` skal have et tilsvarende `←`
- **Fejlmeddelelser**: Se efter `"error"` i svarene
- **Timing**: Store forsinkelser kan tyde på problemer med ydeevnen
- **Protokolversion**: Hver anmodnings `_meta` angiver en version fra serverens `supportedVersions`; en version, der ikke understøttes, giver fejlen `-32022`

---

## VS Code-integration

Du kan køre Inspector direkte fra VS Code:

### Brug af launch.json

Åbn den byggede [TypeScript-eksempelserver](../01-first-server/solution/typescript/README.md)
som VS Code-arbejdsområde. Følgende konfigurationer bruger dens
`build/index.js`; byg eksemplet først.

Generér først et nyt tilfældigt `MCP_INSPECTOR_API_TOKEN` i miljøet
der bruges til at starte VS Code. For eksempel i en shell med Node.js tilgængelig:

```sh
export MCP_INSPECTOR_API_TOKEN="$(node -e 'console.log(require("crypto").randomBytes(32).toString("hex"))')"
```

Start VS Code fra det miljø, så dets opgaver og startkonfiguration
arver den samme værdi. Del ikke tokenet.

Føj til `.vscode/launch.json`:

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

### Brug af Tasks

Føj til `.vscode/tasks.json`:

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

Opgaven og browseren bruger det samme token, der leveres via miljøet. Opgaven slår
Inspectors eget browservindue fra; dens `endsPattern` venter på web
tjenestens klar-meddelelse. Hold tokenet og den lokale URL privat.

---

## Almindelige fejlfindingsscenarier

### Scenarie 1: Serveren kan ikke oprette forbindelse

**Symptomer:** Inspector viser »Afbrudt« eller hænger ved »Opretter forbindelse...«

**Tjekliste:**
1. ✅ Er serverkommandoen korrekt?
2. ✅ Er alle afhængigheder installeret?
3. ✅ Er serverstien absolut eller relativ til den aktuelle mappe?
4. ✅ Er de nødvendige miljøvariabler angivet?

**Fejlfindingstrin:**
```bash
# Test server manually first
python -c "import your_server_module; print('OK')"

# Start the server and check for import errors; stop it with Ctrl+C
python -m your_server_module

# Verify MCP SDK is installed
pip show mcp
```

### Scenarie 2: Værktøjer vises ikke

**Symptomer:** Fanen Værktøjer viser en tom liste

**Mulige årsager:**
1. Værktøjer blev ikke registreret under serverinitialiseringen
2. Serveren gik ned efter opstart
3. `tools/list` handleren returnerer et tomt array

**Fejlfindingstrin:**
1. Kontrollér meddelelsesloggen for et `tools/list` svar
2. Føj logning til koden, der registrerer dine værktøjer
3. Kontrollér, at `@mcp.tool()` dekoratorer er til stede (Python)

### Scenarie 3: Værktøjet returnerer en fejl

**Symptomer:** Værktøjskaldet returnerer et fejlsvar

**Fejlfindingsmetode:**
1. Læs fejlmeddelelsen omhyggeligt
2. Kontrollér, at parametertyperne stemmer overens med skemaet
3. Tilføj try/catch med detaljerede fejlmeddelelser
4. Kontrollér serverloggene for stackspor

**Eksempel på forbedret fejlhåndtering:**

```python
from mcp.server.mcpserver.exceptions import ToolError

@mcp.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b
```

### Scenarie 4: Ressourceindholdet er tomt

**Symptomer:** Ressourcen returneres, men indholdet er tomt eller null

**Tjekliste:**
1. ✅ Filstien eller URI'en er korrekt
2. ✅ Serveren har tilladelse til at læse ressourcen
3. ✅ Ressourceindholdet returneres korrekt

---

## Avancerede Inspector-funktioner

### Brugerdefinerede headere (HTTP og SSE)

Disse kommandoer bruger et pladsholdertoken. Undgå at angive rigtige legitimationsoplysninger på
kommandolinjen, hvor andre processer eller shellhistorikken kan afsløre dem.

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

### Stackspor for Inspector-fejl

```bash
MCP_DEBUG=1 npx @modelcontextprotocol/inspector@2.18.0 python server.py
```

`MCP_DEBUG` (eller `DEBUG`) får Inspector til at udskrive komplette stackspor, når den fejler. Se, hvad serveren foretager sig, ved at undersøge dens stderr-output, som Inspector viser i webbrugergrænsefladen, samt meddelelserne i historikpanelet.

### Optagelse af sessioner

Inspector kan eksportere meddelelseslogge til senere analyse:
1. Klik på **Eksportér log** i meddelelsespanelet
2. Gem JSON-filen
3. Fjern legitimationsoplysninger, tokens, personoplysninger og andre
   følsomme oplysninger fra loggen, før du deler den.

---

## Bedste praksis

1. **Test tidligt og ofte** – Brug Inspector under udviklingen, ikke kun når noget går galt
2. **Begynd enkelt** – Test grundlæggende forbindelse, før du foretager komplekse værktøjskald
3. **Kontrollér skemaet** – Mange fejl skyldes uoverensstemmelser i parametertyper
4. **Læs fejlmeddelelserne** – MCP-fejl er som regel beskrivende
5. **Lad Inspector være åben** – Det hjælper med at opdage problemer, mens du udvikler

---

## Opsummering

Inspector hjælper dig med at finde og kalde serverfunktioner samt undersøge
svar. Brug moderne protokoltilstand til eksemplerne i denne lektion.

## Tjek din forståelse

1. Hvad viser Inspector, når du viser værktøjer?
2. Beviser et vellykket lokalt værktøjskald, at en ekstern implementering er sikker?

Værktøjslisten beskriver serverens tilgængelige værktøjer. Et vellykket kald hjælper med at
kontrollere funktionsmåden, men fastslår ikke, at en ekstern implementering er sikker.

## Næste trin

Fortsæt til [MCP-sikkerhed](../../02-Security/README.md). Gennemgå derefter
[enkel godkendelse](../11-simple-auth/README.md),
[OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md), og
[Microsoft Entra-sikkerhed](../../05-AdvancedTopics/mcp-security-entra/README.md).
Vend derefter tilbage til [test](../08-testing/README.md) og
[implementering](../09-deployment/README.md).

---

## Yderligere ressourcer

- [MCP Inspector GitHub-arkiv](https://github.com/modelcontextprotocol/inspector)
- [MCP-specifikation – protokolmeddelelser](https://modelcontextprotocol.io/specification/2026-07-28/)
- [JSON-RPC 2.0-specifikation](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->