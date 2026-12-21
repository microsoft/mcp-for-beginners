# Opdracht voor de steen-papier-schaar-app

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dit is een stdio-startproject, geen set bestanden om naar een ander project te kopiëren.

## Wat je leert

Breid de presentatie van een toolresultaat in een MCP-app uit.

## Vereisten

Bekijk de [MCP Apps-les](../../README.md) en gebruik Node.js 26.14.0 LTS
met een volledige kloon van de repository.

## Bouwen en uitvoeren

Vanuit deze map:

```sh
cd my-app
npm ci
npm run build
```

Vanuit `my-app`, configureer een moderne MCP Apps-compatibele host om de server te starten
met `node --import tsx main.ts`, of gebruik Inspector om deze te starten en aan te roepen:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node --import tsx main.ts \
  --protocol-era modern --method tools/call --tool-name play-rps \
  --tool-arg choice=rock
```

Het resultaat meldt een winst, verlies of gelijkspel; de keuze van de server is willekeurig.
De host of Inspector start de server via standaardinvoer en -uitvoer
(stdio), dus start geen aparte `npm start` voor die verbinding.

## Breid de app uit

De `play-rps` tool verwijst naar de meegeleverde `ui://get-time/mcp-app.html` resource.
Breid de resultaatweergave uit in `src/mcp-app.ts`, bouw daarna opnieuw. Gebruik het
[volledige HTTP-voorbeeld](../../code/typescript/README.md) om verbinding te maken met de
meegeleverde browserhost in plaats van een desktop-stdiohost te configureren.

## Probleemoplossing

Als de UI-resource niet kan worden geladen, bouw dan opnieuw vanaf `my-app` om de HTML ervan te genereren.
Als Inspector niet vanuit uw pakketregister kan worden geïnstalleerd, raadpleeg dan het
[alternatief voor bouwen vanuit de broncode](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md).

## Controleer je begrip

Bevat deze stdio-starter de browserhost? Nee. Gebruik het gekoppelde HTTP
voorbeeld en de bijbehorende host voor browsertests.

## Samenvatting

De host geeft een app-resource weer die is gekoppeld aan de `play-rps` tool.

## Wat is de volgende stap

Vergelijk je wijzigingen met het [volledige HTTP-voorbeeld](../../code/typescript/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->