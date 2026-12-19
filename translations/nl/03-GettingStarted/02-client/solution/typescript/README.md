# Dit voorbeeld uitvoeren

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Voer een client uit die een lokale MCP-server start en ermee communiceert.

## Wat je leert

Een prompt ophalen, een resource lezen en een tool aanroepen.

## Vereisten

Je hebt [Node.js](https://nodejs.org/) 26.14.0 LTS. Gebruik een ondersteunde LTS-release.
Dit voorbeeld hoort bij de [clientles](../../README.md).
Voer de onderstaande opdrachten vanuit deze map uit.

## -1- De afhankelijkheden installeren

```bash
npm ci
```

## -2- Het voorbeeld bouwen

```bash
npm run build
```

Hiermee wordt de server (`src/index.ts`) en de client (`src/client.ts`)
gecompileerd naar `build/`.

## -3- De client uitvoeren

```sh
npm run client
```

De client start de server via standaardinvoer en -uitvoer (stdio), dus je
hebt geen aparte serverterminal nodig. De client haalt een prompt op (een herbruikbaar bericht),
somt resource-sjablonen op (patronen voor resourceadressen), leest de
`greeting://hello` resource, roept de `add` tool aan en sluit daarna af.

Je zou een vergelijkbaar resultaat moeten zien:

```text
Prompt:  {
  type: 'text',
  text: 'Please review this code:\n\nconsole.log("hello");'
}
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { content: [ { type: 'text', text: '9' } ] }
```

Het toolresultaat kan aanvullende metadata bevatten.

## Problemen oplossen

Als de client de server niet kan vinden, voer dan `npm ci` en `npm run build` eerst in deze
map uit. De client start `build/index.js` zelf.

## Controleer of je het begrijpt

Heb je een aparte serverterminal nodig? Nee. De client start de stdio-server.

## Samenvatting

De client start een server, gebruikt de prompt, resource en tool ervan en sluit de server daarna af.

## Volgende stap

Ga verder met de [LLM-clientles](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->