# Felsökning med MCP Inspector

Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Nybörjare. **Beräknad tidsåtgång:** 30–45 minuter, exklusive installation.
**Förkunskaper:** [Din första server](../01-first-server/README.md) och
[Streamable HTTP](../06-http-streaming/README.md).

**Resa:** [Föregående: Streamable HTTP](../06-http-streaming/README.md) |
[Nästa: MCP-säkerhet](../../02-Security/README.md).

> [!NOTE]
> Nätverksexemplen i den här guiden använder **Streamable HTTP** transporten
> (`--transport http`) och serverns `/mcp` slutpunkt. Den äldre HTTP+SSE-
> transportens (`/sse` slutpunkt) var föråldrad i MCP-specifikationen `2025-03-26`; använd
> `--transport sse` bara för att testa äldre servrar som ännu inte har migrerat.

är **MCP Inspector** ett oumbärligt felsökningsverktyg som låter dig interaktivt testa och felsöka dina MCP-servrar utan att behöva ett fullständigt AI-värdprogram. Tänk på det som ”Postman för MCP” – det erbjuder ett visuellt gränssnitt där du kan skicka förfrågningar, visa svar och förstå hur servern fungerar.

## Det här får du lära dig

Anslut Inspector till en server, granska dess verktyg och svar och använd fel
information för att felsöka en förfrågan.

## Varför använda MCP Inspector?

När du bygger MCP-servrar stöter du ofta på följande utmaningar:

- **"Kör min server över huvud taget?"** – Inspector visar anslutningsstatus
- **"Är mina verktyg registrerade på rätt sätt?"** – Inspector visar alla tillgängliga verktyg
- **"Vilket format har svaret?"** – Inspector visar fullständiga JSON-svar
- **"Varför fungerar inte det här verktyget?"** – Inspector visar detaljerade felmeddelanden

## Förkunskaper

- Node.js 26.14.0 LTS (används för kommandoradskontroller)
- npm (ingår i Node.js)
- En MCP-server att testa (se [Modul 3.1 – Första servern](../01-first-server/README.md))

## Installation

Inspector 2.17.0 påverkas av ett [säkerhetsmeddelande från uppströmsprojektet](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
Använd i stället den korrigerade versionen 2.18.0.

För de här kommandona måste Inspector 2.18.0 finnas tillgängligt i ditt npm-register.
Om registret inte hittar den versionen kan du använda
[instruktionerna för att bygga från källkod](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
som ett alternativ med enbart CLI, i stället för att använda en äldre version.

### Alternativ 1: Kör med npx (Rekommenderas för snabba tester)

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

### Alternativ 2: Installera globalt

```bash
npm install -g @modelcontextprotocol/inspector@2.18.0
mcp-inspector
```

### Alternativ 3: Lägg till i projektet

```bash
cd your-mcp-server-project
npm install --save-dev @modelcontextprotocol/inspector@2.18.0
```

Lägg till i `package.json`:
```json
{
  "scripts": {
    "inspector": "mcp-inspector"
  }
}
```

---

## Ansluta till servern

Välj protokollgeneration **modernt läge** i användargränssnittet. CLI-kommandon måste innehålla
`--protocol-era modern`; standardinställningen för ett tillfälligt mål kan vara äldre.
Alternativet att bygga från källkod ovan gäller CLI, inte webbgränssnittet.

Följ
[guiden till den första TypeScript-servern](../01-first-server/solution/typescript/README.md):
för ett fullständigt lokalt exempel: installera och bygg den, och använd sedan dess Inspector CLI-kommando för att visa `add`
verktyget. Kommandona nedan använder platshållarsökvägar till servern; ersätt dem med sökvägar
till din egen server.

### stdio-servrar (Lokal process)

För servrar som kommunicerar via standardindata/och standardutdata:

Inspector startar servern med en minimal miljö, så skalvariabler
vidarebefordras inte automatiskt. Använd `-e` bara för icke-känsliga värden.
För servrar som kräver autentiseringsuppgifter bör du använda en säker metod
som passar din miljö, i stället för att lägga hemligheter i argument.

```bash
# Python server
npx @modelcontextprotocol/inspector@2.18.0 python -m your_server_module

# Node.js server
npx @modelcontextprotocol/inspector@2.18.0 node ./build/index.js

# With a non-sensitive environment variable for the server (-e is repeatable)
npx @modelcontextprotocol/inspector@2.18.0 -e LOG_LEVEL=info python server.py
```

Kommandoradsargument kan visas i processlistor och skalthistorik. Lägg inte
riktiga autentiseringsuppgifter på kommandoraden.

### Streamable HTTP-servrar (Nätverk)

För servrar som körs som HTTP-tjänster:

1. Starta servern först:
   ```bash
   python server.py  # Streamable HTTP endpoint at http://localhost:8080/mcp
   ```

2. Starta Inspector och anslut:
   ```bash
   # Streamable HTTP server
   npx @modelcontextprotocol/inspector@2.18.0 --transport http --server-url http://localhost:8080/mcp

   # Legacy HTTP+SSE server (only exposes /sse)
   npx @modelcontextprotocol/inspector@2.18.0 --transport sse --server-url http://localhost:8080/sse
   ```

---

## Översikt över Inspector-gränssnittet

Följande konceptuella diagram illustrerar en Inspector-session; det är inte
en exakt skärmbild av det aktuella användargränssnittet:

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

## Testa verktyg

### Visa tillgängliga verktyg

Ett indataschema beskriver vilka parametrar ett verktyg accepterar.

1. Klicka på fliken **Verktyg** i Inspector
2. Inspector anropar automatiskt `tools/list`
3. Du ser alla registrerade verktyg med följande information:
   - Verktygsnamn
   - Beskrivning
   - Indataschema (parametrar)

### Anropa ett verktyg

1. Välj ett verktyg i listan
2. Fyll i de obligatoriska parametrarna i formuläret
3. Klicka på **Kör verktyg**
4. Visa svaret i resultatpanelen

**Exempel: Testa ett kalkylatorverktyg**

Det här är ett exempelresultat; den exakta texten beror på servern.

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

### Felsöka verktygsfel

När ett verktyg misslyckas visar Inspector:

Följande är ett exempel på ett protokollfel. Vissa verktygsfel returnerar i stället
ett verktygsresultat med `isError: true`.

```
Error Response:
{
  "error": {
    "code": -32602,
    "message": "Invalid params: 'b' is required"
  }
}
```

Vanliga felkoder:
| Kod | Betydelse |
|------|---------|
| -32700 | Tolkningsfel (ogiltig JSON) |
| -32600 | Ogiltig förfrågan |
| -32601 | Metoden hittades inte |
| -32602 | Ogiltiga parametrar |
| -32603 | Internt fel |

---

## Testa resurser

### Visa resurser

En URI identifierar en resurs; dess MIME-typ beskriver vilken typ av innehåll den
returnerar, till exempel `application/json`.

1. Klicka på fliken **Resurser** i Inspector
2. Inspector anropar `resources/list`
3. Du ser följande:
   - Resurs-URI:er
   - Namn och beskrivningar
   - MIME-typer

### Läsa en resurs

1. Välj en resurs
2. Klicka på **Läs resurs**
3. Visa innehållet som returneras

**Exempelutdata:** Serverns resurs och innehåll kommer att skilja sig åt.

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

## Testa promptar

### Visa promptar

1. Klicka på fliken **Promptar** i Inspector
2. Inspector anropar `prompts/list`
3. Visa tillgängliga promptmallar

### Hämta en prompt

1. Välj en prompt
2. Fyll i eventuella obligatoriska argument
3. Klicka på **Hämta prompt**
4. Visa de renderade promptmeddelandena

---

## Analysera meddelandeloggen

Meddelandeloggen visar MCP-protokollmeddelanden. `2026-07-28` har ingen
`initialize` handskakning, och ingen förfrågan behöver komma först. Varje server MÅSTE
implementera `server/discover`; en klient KAN anropa den eller KAN skicka en vanlig
förfrågan först, eftersom varje förfrågan innehåller sin egen version och sina egna funktioner
i `_meta`.

De två transkriptionerna nedan är **exempel på två giltiga ordningsföljder**, inte en regel
som Inspector eller någon annan klient följer. De är förkortade: obligatoriska metadata för förfrågningar och innehåll har utelämnats för att göra dem lättare att läsa. Använd det fullständiga
manuella HTTP-exemplet
[för råa förfrågningar.](../08-testing/README.md#manual-testing) Exempel A: den här klienten gör först en upptäckt

**Exempel B: den här klienten hoppar över upptäckten.**

```
14:32:01 → {"jsonrpc":"2.0","id":1,"method":"server/discover",...}
14:32:01 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","supportedVersions":["2026-07-28"],...}}
14:32:02 → {"jsonrpc":"2.0","id":2,"method":"tools/list",...}
14:32:02 ← {"jsonrpc":"2.0","id":2,"result":{"resultType":"complete","tools":[...],...}}
14:32:05 → {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add",...}}
14:32:05 ← {"jsonrpc":"2.0","id":3,"result":{"resultType":"complete","content":[...]}}
```

**är den första moderna.** `tools/list` förfrågan, och den lyckas:
Steget

```text
14:40:10 → {"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
14:40:10 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","tools":[...]}}
```

i den gemensamma `first-request-without-discovery` 3.17-trådlösa transkriptionen
[kontrollerar](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) Exempel B mot en riktig server. Kör det med
Vad du ska hålla utkik efter
`python 03-GettingStarted/17-stateless-core/test_transcript.py -- python 03-GettingStarted/17-stateless-core/solution/python/server.py`.

### Förfrågan

- **Svarpar/Varje**: bör ha ett motsvarande `→` Felmeddelanden `←`
- **Håll utkik efter**: i svaren `"error"` Tidsåtgång
- **Stora mellanrum kan tyda på prestandaproblem**: Protokollversion
- **Varje förfrågans**: anger en version från serverns `_meta` ; en version som inte stöds ger felet `supportedVersions`VS Code-integrering `-32022`

---

## Du kan köra Inspector direkt från VS Code:

Använda launch.json

### Öppna det byggda

TypeScript-exemplet på den första servern [som arbetsyta i VS Code. Följande konfigurationer använder dess](../01-first-server/solution/typescript/README.md)
; bygg exemplet först.
`build/index.js`Generera först en ny slumpmässig

i miljön `MCP_INSPECTOR_API_TOKEN` som används för att starta VS Code. Till exempel i ett skal där Node.js är tillgängligt:
Starta VS Code från den miljön så att dess uppgifter och startkonfiguration

```sh
export MCP_INSPECTOR_API_TOKEN="$(node -e 'console.log(require("crypto").randomBytes(32).toString("hex"))')"
```

ärver samma värde. Dela inte tokenen.
Lägg till i

Använda Tasks `.vscode/launch.json`:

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

### Lägg till i

Uppgiften och webbläsaren använder samma token som tillhandahålls via miljön. Uppgiften stänger `.vscode/tasks.json`:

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

av Inspectors eget webbläsarfönster; dess
väntar på att webbtjänsten ska visa meddelandet om att den är klar. Håll tokenen och den lokala URL:en privata. `endsPattern` Vanliga felsökningsscenarier
Scenario 1: Servern kan inte ansluta

---

## Symtom

### Inspector visar ”Frånkopplad” eller fastnar på ”Ansluter...”

**Checklista:** ✅ Är serverkommandot korrekt?

**✅ Är alla beroenden installerade?:**
1. ✅ Är serversökvägen absolut eller relativ till den aktuella katalogen?
2. ✅ Är obligatoriska miljövariabler angivna?
3. Felsökningssteg
4. Scenario 2: Verktyg visas inte

**Symtom:**
```bash
# Test server manually first
python -c "import your_server_module; print('OK')"

# Start the server and check for import errors; stop it with Ctrl+C
python -m your_server_module

# Verify MCP SDK is installed
pip show mcp
```

### Fliken Verktyg visar en tom lista

**Möjliga orsaker:** Verktygen registrerades inte när servern initierades

**Servern kraschade efter start:**
1. hanteraren returnerar en tom array
2. Felsökningssteg
3. `tools/list` Kontrollera om meddelandeloggen innehåller ett

**svar:**
1. Lägg till loggning i koden som registrerar verktygen `tools/list` Kontrollera att
2. dekoratörerna finns
3. Python `@mcp.tool()` Scenario 3: Verktyget returnerar ett fel (Symtom)

### Verktygsanropet returnerar ett felsvar

**Felsökningsmetod:** Läs felmeddelandet noggrant

**Kontrollera att parametertyperna stämmer överens med schemat:**
1. Lägg till try
2. catch med detaljerade felmeddelanden
3. Kontrollera serverloggarna efter stackspårningar/Exempel på förbättrad felhantering
4. Scenario 4: Resursinnehållet är tomt

**Symtom:**

```python
from mcp.server.mcpserver.exceptions import ToolError

@mcp.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b
```

### Resursen returneras, men innehållet är tomt eller null

**Checklista:** ✅ Filsökvägen eller URI:n är korrekt

**✅ Servern har behörighet att läsa resursen:**
1. ✅ Resursinnehållet returneras korrekt
2. Avancerade Inspector-funktioner
3. Anpassade headers

---

## HTTP och SSE

### De här kommandona använder en platshållartoken. Undvik att skicka riktiga autentiseringsuppgifter på (kommandoraden, där andra processer eller skalthistoriken kan exponera dem.)

Stackspårningar för Inspector-fel
eller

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

### gör att Inspector skriver ut fullständiga stackspårningar när ett fel uppstår. Om du vill se vad servern gör kan du titta på dess stderr-utdata, som Inspector visar i webbgränssnittet, och på meddelandena i historikpanelen.

```bash
MCP_DEBUG=1 npx @modelcontextprotocol/inspector@2.18.0 python server.py
```

`MCP_DEBUG` (Spela in sessioner `DEBUG`) Inspector kan exportera meddelandeloggar för senare analys:

### Klicka på

Exportera logg
1. i meddelandepanelen **Spara JSON-filen** Ta bort autentiseringsuppgifter, token, personuppgifter och annan
2. känslig information från loggen innan du delar den.
3. Bästa praxis
   Testa tidigt och ofta

---

## – Använd Inspector under utvecklingen, inte bara när något går sönder

1. **Börja enkelt** – Testa grundläggande anslutning innan du gör komplexa verktygsanrop
2. **Kontrollera schemat** – Många fel beror på att parametertyperna inte stämmer överens
3. **Läs felmeddelanden** – MCP-fel är vanligtvis beskrivande
4. **Låt Inspector vara öppet** – Det hjälper dig att upptäcka problem medan du utvecklar
5. **Sammanfattning** Inspector hjälper dig att upptäcka och anropa serverfunktioner samt undersöka

---

## svar. Använd det moderna protokollläget för exemplen i den här lektionen.

Kontrollera vad du har lärt dig
Vad visar Inspector när du listar verktyg?

## Bevisar ett lyckat lokalt verktygsanrop att en fjärrdistribution är säker?

1. Verktygslistan beskriver vilka verktyg som finns tillgängliga på servern. Ett lyckat anrop hjälper
2. dig att kontrollera beteendet, men fastställer inte säkerheten för en fjärrdistribution.

Nästa steg
Fortsätt till

## MCP-säkerhet

. Gå sedan igenom [enkel autentisering](../../02-Security/README.md)OAuth
[, och](../11-simple-auth/README.md),
[Microsoft Entra-säkerhet](../../05-AdvancedTopics/mcp-oauth2-demo/README.md)Gå därefter tillbaka till
[testning](../../05-AdvancedTopics/mcp-security-entra/README.md).
och [distribution](../08-testing/README.md) Ytterligare resurser
[MCP Inspector GitHub-arkiv](../09-deployment/README.md).

---

## MCP-specifikationen – protokollmeddelanden

- [JSON-RPC 2.0-specifikationen](https://github.com/modelcontextprotocol/inspector)
- [MCP Inspector GitHub-arkiv](https://modelcontextprotocol.io/specification/2026-07-28/)
- [JSON-RPC 2.0-specifikationen](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->