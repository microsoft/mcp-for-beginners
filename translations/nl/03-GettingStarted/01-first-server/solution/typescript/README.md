# Dit voorbeeld uitvoeren

Deze les is gericht op de [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Wat je leert

Start een server en bekijk de tool, resource en prompt ervan.

## Vereisten

Je hebt [Node.js](https://nodejs.org/) 26.14.0 LTS nodig, met daarin `npm` en `npx`. Gebruik een ondersteunde LTS-release.
Dit voorbeeld hoort bij [je eerste server](../../README.md). Het bevat een
opteltool, een begroetingsresource en een codebeoordelingsprompt. Voer de opdrachten
hieronder vanuit deze map uit.

## Concepten

Een tool voert een actie uit, een resource levert gegevens en een prompt biedt een
herbruikbaar bericht. Stdio transporteert MCP-berichten via de standaardinvoer en
standaarduitvoer van een proces.

## -1- De afhankelijkheden installeren

```bash
npm ci
```

## -2- Het voorbeeld bouwen

```bash
npm run build
```

Dit compileert `src/index.ts` naar `build/index.js`.

## -3- Het voorbeeld uitvoeren

```bash
npm start
```

De server gebruikt het stdio-transport, dus er wordt niets weergegeven en de server wacht op een client via stdin. Druk op `Ctrl+C` om de server te stoppen.

## -4- Het voorbeeld testen

Je hoeft de server uit stap 3 niet actief te laten: de inspector start zelf een exemplaar van de server. Voer de volgende opdracht uit:

```bash
npm run inspector
```

Hiermee wordt een webserver gestart met een visuele interface waarmee je het voorbeeld kunt testen.

Zodra de server is verbonden:

- probeer de tools weer te geven en voer `add`uit; met de argumenten 2 en 4 zou je als resultaat 6 moeten zien.
- ga naar Resources en resource templates en selecteer `greeting`, voer een naam in en je zou een begroeting met de opgegeven naam moeten zien.
- ga naar Prompts en selecteer `review-code`, voer wat code in en je zou een prompt moeten zien waarin wordt gevraagd de code te beoordelen.

### Testen in de CLI-modus

De inspector die je hebt gestart, is een Node.js-app. Je kunt deze ook starten in de CLI-modus door de volgende opdracht uit te voeren:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/list
```

Hiermee worden de tools van de server weergegeven. De uitvoer bevat een `add` tool met numerieke
`a` en `b` invoerwaarden, zoals hieronder; er kunnen aanvullende metagegevens worden weergegeven:

```text
{
  "tools": [
    {
      "name": "add",
      "inputSchema": {
        "type": "object",
        "properties": {
          "a": {
            "type": "number"
          },
          "b": {
            "type": "number"
          }
        },
        "required": [
          "a",
          "b"
        ],
        "$schema": "https://json-schema.org/draft/2020-12/schema"
      }
    }
  ]
}
```

Voer het volgende in om een tool aan te roepen:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

De geretourneerde tekst bevat `3`, zoals hieronder; er kunnen aanvullende metagegevens
worden weergegeven:

```text
{
  "content": [
    {
      "type": "text",
      "text": "3"
    }
  ]
}
```

Voer het volgende in om de begroetingsresource te lezen:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method resources/read --uri greeting://Alice
```

De geretourneerde inhoud bevat een begroeting, zoals hieronder; er kunnen aanvullende
metagegevens worden weergegeven:

```text
{
  "contents": [
    {
      "uri": "greeting://Alice",
      "text": "Hello, Alice!"
    }
  ]
}
```

> [!TIP]
> Lees meer over de [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

## Probleemoplossing

Als je npm-register Inspector 2.18.0 niet kan vinden, gebruik dan de
[instructies voor het bouwen vanuit de broncode](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
om in plaats daarvan de CLI te bouwen. De CLI die vanuit de broncode is gebouwd, staat los van de webinterface.

## Test je begrip

Moet de server uit stap 3 actief blijven voor Inspector? Nee. Inspector
start zelf een server.

## Samenvatting

De server biedt via stdio een tool, een resourcesjabloon en een prompt.

## Wat nu

Ga verder met [je eerste client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->