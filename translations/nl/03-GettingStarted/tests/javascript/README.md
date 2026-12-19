# JavaScript- en TypeScript-protocolcontroles

Deze les richt zich op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Wat je leert

Gebruik deze optionele referentie op gemiddeld niveau samen met
[Testen en debuggen](../../08-testing/README.md).
Het maakt deel uit van de schatting van 45–90 minuten voor die les, exclusief installatie.
Je voert de voorbeeldtests uit en controleert vervolgens of de servers correct reageren
op een echte MCP-client.

## Vereisten

Rond de [TypeScript first server](../../01-first-server/solution/typescript/README.md).
Bekijk voor een opfrisser over tools, resources en prompts
[Kernconcepten](../../../01-CoreConcepts/README.md).
Gebruik Node.js 26.14.0 LTS en npm. De onderstaande opdrachten gebruiken Bash (Git Bash op
Windows) vanuit de hoofdmap van de repository. Lees [Module 02](../../../02-Security/README.md)
voordat je met de authenticatievoorbeelden aan de slag gaat. Voor de tests zijn geen echte inloggegevens nodig.

## Hoe de controles werken

Elk voorbeeld heeft eigen afhankelijkheden. De gedeelde runner importeert SDK 2.4.0
uit het first-server-voorbeeld in plaats van een extra kopie te installeren. De Node
adapter is 2.1.2; voorbeelden die de MCP Apps-extensie gebruiken, pinnen 2.0.4.

## Stap 1: Installeren en bouwen

Installeer de exacte pakketten uit elk lockfile voordat je bouwt. De bovenliggende
[MCP Apps](../../15-mcp-apps/README.md) launcher bouwt `my-app` ook, dus beide
moeten eerst hun pakketten hebben. Voer dit blok uit in Bash:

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

## Stap 2: Test de afzonderlijke voorbeelden

Voer de eigen tests van de voorbeelden uit vanuit de hoofdmap van de repository:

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

## Stap 3: Test de servers samen

Voer de gedeelde protocolsuite eenmaal uit vanuit de hoofdmap van de repository:

```sh
node --test 03-GettingStarted/tests/javascript/protocol.test.mjs
```

Let op nul fouten in het uiteindelijke testoverzicht van Node. Als de runner meldt
een ontbrekend SDK-pakket of `build/index.js`,
controleer dan welk voorbeeld de fout vermeldt. Rond beide lussen in stap 1 af voordat je stap 3 opnieuw uitvoert.

De runner start negen servers die standaardinvoer en -uitvoer gebruiken (stdio),
drie HTTP-doelen en een testhost voor MCP Apps. De clients gebruiken de
`2026-07-28` revisie zonder terug te vallen op een oudere versie. Ze ontdekken
functies, geven tools weer en roepen ze aan, en lezen resources, sjablonen en prompts
waar die beschikbaar zijn. Andere controles bekijken de berichten rechtstreeks: bijvoorbeeld,
een niet-ondersteunde versie retourneert `-32022` en een ontbrekende resource retourneert `-32602`.

Dezelfde suite transpileert en voert de daadwerkelijke zelfstandige
`02-client/client_example_typescript.ts`, en voert ook de gebouwde eenvoudige
client uit.

HTTP-controles omvatten routeringsheaders, lokale Host- en Origin-controles,
mislukte authenticatie en de tokencontroles uit
[Eenvoudige authenticatie](../../11-simple-auth/README.md):
scope, gebruiker, uitgever, doelgroep en vervaldatum. Ook wordt gecontroleerd of de
protocolsessieheaders ontbreken en geverifieerd dat er geen zelfstandige
GET-stream is.
De JWT-oefening gebruikt expliciet opgegeven bestandsnamen, niet de verbindingsstatus.
Het zelfstandige JWT-lab is een oefening in het ondertekenen van tokens, geen MCP-server.

De model-clienttests simuleren de provider terwijl de echte MCP-server
wordt uitgevoerd. Er zijn geen cloudreferenties, implementaties of betaalde services nodig.
Browserweergave, live aanroepen van providers, externe editorintegraties en
container/cloudimplementatie vereisen afzonderlijke verificatie.

## Inspector

Gebruik Inspector 2.18.0 met `--protocol-era modern`. Als een register 404 retourneert
voor deze versie, bouw dan de
[officiële release](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
in plaats van een ouder pakket te gebruiken. SDK-tests zijn geen Inspector-runs.

Inspector vereenvoudigt de uitvoer die het weergeeft. De gedeelde tests controleren ook
velden in de oorspronkelijke protocolberichten.

## Controleer je begrip

Betekent een geslaagde model-clienttest dat je liveprovider is geconfigureerd?
Nee. De modelreactie wordt gesimuleerd; de client roept nog steeds een echte lokale
MCP-server aan.

## Samenvatting en volgende stap

De gerichte tests controleren afzonderlijke voorbeelden. De gedeelde suite controleert de
berichten die clients en servers uitwisselen. Ga terug naar
[Testen en debuggen](../../08-testing/README.md) om je eigen test te plannen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->