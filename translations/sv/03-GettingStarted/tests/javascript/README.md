# Protokollkontroller för JavaScript och TypeScript

Den här lektionen följer [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Det här får du lära dig

Använd den här valfria referensen på mellannivå tillsammans med
[Testning och felsökning](../../08-testing/README.md).
Den ingår i lektionens uppskattade tidsåtgång på 45–90 minuter, exklusive installation.
Du kör exempeltesterna och kontrollerar sedan om servrarna svarar korrekt
till en riktig MCP-klient.

## Förkunskaper

Slutför [TypeScript: den första servern](../../01-first-server/solution/typescript/README.md).
Se
[Grundläggande begrepp](../../../01-CoreConcepts/README.md).
Använd Node.js 26.14.0 LTS och npm. Kommandona nedan använder Bash (Git Bash i
Windows) från arkivets rot. Läs [Modul 02](../../../02-Security/README.md)
innan du arbetar med autentiseringsexemplen. Testerna kräver inga riktiga autentiseringsuppgifter.

## Så fungerar kontrollerna

Varje exempel har sina egna beroenden. Den gemensamma testköraren importerar SDK 2.4.0
från exemplet first-server i stället för att installera en extra kopia. Node
adaptern är version 2.1.2; exempel som använder MCP Apps-tillägget låser versionen till 2.0.4.

## Steg 1: Installera och bygg

Installera de exakta paketen i varje lockfil innan du bygger. Den överordnade
[MCP Apps](../../15-mcp-apps/README.md) startprogrammet bygger `my-app` också, så båda
behöver först sina paket. Kör det här blocket i Bash:

```bash
(
set -e
cd 03-GettingStarted
projects=(
01-first-server/solution/typescript
02-client/solution/typescript
03-llm-client/solution/typescript
05-stdio-server/solution/typescript
10-advanced/code/typescript
11-simple-auth/code/basic/typescript
11-simple-auth/code/jwt-lab/typescript
11-simple-auth/solution/typescript
15-mcp-apps/assignment/typescript/my-app
15-mcp-apps/code/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" ci
done
for project in "${projects[@]}"; do
  if [ "$project" = samples/javascript ]; then
    node --check "$project/index.js"
  else
    npm --prefix "$project" run build
  fi
done
)
```

## Steg 2: Testa de enskilda exemplen

Kör exempelprojektens egna tester från arkivets rot:

```bash
(
set -e
cd 03-GettingStarted
projects=(
03-llm-client/solution/typescript
10-advanced/code/typescript
11-simple-auth/solution/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" test
done
)
```

## Steg 3: Testa servrarna tillsammans

Kör den gemensamma protokolltestsviten en gång från arkivets rot:

```sh
node --test 03-GettingStarted/tests/javascript/protocol.test.mjs
```

Kontrollera att den avslutande testsammanfattningen från Node visar noll fel. Om testköraren rapporterar
att ett SDK-paket saknas eller `build/index.js`, kontrollera vilket exempel felet
anger. Slutför båda looparna i steg 1 innan du kör steg 3 igen.

Testköraren startar nio servrar som använder standardinmatning och standardutmatning (stdio),
tre HTTP-mål och en testvärd för MCP Apps. Klienterna använder
`2026-07-28` protokollrevisionen utan att falla tillbaka på en äldre version. De upptäcker
funktioner, listar och anropar verktyg samt läser resurser, mallar och prompter
där sådana finns. Andra kontroller granskar meddelandena direkt: till exempel
returneras `-32022` vid en resurs som saknas returneras `-32602`.

Samma testsvit transkompilerar och kör den faktiska fristående
`02-client/client_example_typescript.ts`samt kör den byggda grundläggande
klienten.

HTTP-kontrollerna omfattar routningshuvuden, lokala kontroller av Host och Origin,
autentiseringsfel och tokenkontrollerna från
[Enkel autentisering](../../11-simple-auth/README.md):
omfång, användare, utfärdare, målgrupp och utgångstid. De kontrollerar också
att protokollsessionens huvuden saknas och verifierar att det inte finns någon fristående
GET-ström.
JWT-övningen använder uttryckligen angivna filnamn, inte anslutningstillstånd.
Den fristående JWT-labben handlar om att signera token, inte om en MCP-server.

Modellklienttesterna simulerar providern medan den riktiga MCP-servern körs.
Molnautentiseringsuppgifter, driftsättning eller avgiftsbelagda tjänster behövs inte.
Webbläsarrendering, anrop till en aktiv provider, externa editorintegrationer och
container/molndistribution kräver separat verifiering.

## Inspector

Använd Inspector 2.18.0 med `--protocol-era modern`. Om ett register returnerar 404
för den här versionen bygger du den
[officiella utgåvan](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
i stället för att ersätta den med ett äldre paket. SDK-tester är inte Inspector-körningar.

Inspector förenklar utdata som visas. De gemensamma testerna kontrollerar också
fält i de ursprungliga protokollmeddelandena.

## Kontrollera att du förstått

Innebär ett godkänt modellklienttest att din aktiva provider är konfigurerad?
Nej. Modellsvaret simuleras; klienten anropar fortfarande en riktig lokal
MCP-server.

## Sammanfattning och nästa steg

De riktade testerna kontrollerar enskilda exempel. Den gemensamma testsviten kontrollerar
meddelandena som klienter och servrar utbyter. Gå tillbaka till
[Testning och felsökning](../../08-testing/README.md) för att planera dina egna tester.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->