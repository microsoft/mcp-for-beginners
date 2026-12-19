# TypeScript-stdio-server

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Voer een lokale MCP-server uit die communiceert via standaardinvoer en -uitvoer.
De host start de server als subprocess en wisselt gestructureerde JSON-RPC-
verzoeken en antwoorden uit via die streams.

## Wat je leert

Tools ontdekken en aanroepen met het stdio-transport.

## Vereisten

Gebruik Node.js 26.14.0 LTS en de modulaire SDK 2.4.0.
Dit voorbeeld hoort bij de [stdio-les](../../README.md).

## Instellen en uitvoeren

Voer vanuit deze map uit:

```sh
npm ci
npm run build
npm run inspector
```

Selecteer het moderne protocollera in Inspector. Voor een controle met alleen de CLI:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

De lijst met tools bevat `add`, `multiply`, `get_greeting`, en `get_server_info`.
Bijvoorbeeld, `add` met `a` ingesteld op `2` en `b` ingesteld op `3` geeft terug
`2 + 3 = 5`.

Als uw pakketregister Inspector 2.18.0 niet kan vinden, gebruikt u de
[instructies voor bouwen vanuit de broncode](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
als alternatief dat alleen de CLI gebruikt.

Roep `add(a,b)`, `multiply(a,b)`, `get_greeting(name)`, en `get_server_info()`.
`serveStdio(createServer)` regelt de detectie en moderne aanvraag-enveloppen
(de informatie die bij elk verzoek hoort). De SDK voegt wire- `resultType`
en cachevelden toe om de volledigheid en het hergebruik van antwoorden te beschrijven; aanroepers
initialiseren geen MCP-sessie. Opstartdiagnostiek gaat naar stderr, nooit naar stdout.

`npm start` wacht op JSON-RPC-invoer en opent geen HTTP-poort. Een host
start dit proces normaal gesproken zelf. Gebruik een host die ondersteuning biedt voor `2026-07-28`
detectie en zet die versie vast in plaats van uit te gaan van de standaardinstelling van een SDK.

## Problemen oplossen

Als Inspector de server niet kan starten, controleer dan of `npm ci` en `npm run build`
zijn voltooid in deze map voordat u het opnieuw probeert.

## Test je begrip

Opent `npm start` een HTTP-poort? Nee. De server wacht op stdio-berichten.

## Samenvatting

Een MCP-host start de server als subprocess en wisselt berichten uit via stdio.

## Volgende stap

Ga verder met [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->