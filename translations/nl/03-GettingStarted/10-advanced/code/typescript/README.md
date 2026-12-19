# Handlers voor tools op laag niveau

Deze les richt zich op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Voer een lokale server uit met een getypeerd toolregister en handlers voor verzoeken op laag niveau.

## Wat je leert

Tools weergeven en hun argumenten valideren voordat een handler wordt aangeroepen.

## Vereisten

Gebruik Node.js 26.14.0 LTS en modulaire SDK 2.4.0. Dit voorbeeld behoudt een getypeerd
toolregister en installeert handlers op laag niveau voor stringmethoden voor `tools/list`
en `tools/call` via `McpServer.server`. Zod valideert argumenten voordat
callbacks worden uitgevoerd; de SDK voegt de moderne verzoek- en antwoordomhulling toe.
Bekijk de [geavanceerde serverles](../../README.md) eerst.

## Installeren, bouwen en uitvoeren

Voer vanuit deze map het volgende uit:

```sh
npm ci
npm run build
npm start
```

De server schrijft diagnostische opstartinformatie naar stderr en wacht op JSON-RPC op
stdin. Geen uitvoer op stdout betekent niet dat er iets mis is. Stop de server met **Ctrl+C**.

## Testen

```sh
npm test
```

De test bouwt het voorbeeld, controleert rekenkundige callbacks en JSON-schema's,
en roept beide tools aan via de officiële SDK-client, vastgezet op `2026-07-28`.

Met Inspector 2.18.0:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/list
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

De lijst bevat `add` en `subtract`, waarvoor elk een numerieke `a` en `b`.
De aanroep retourneert een tekstresultaat met het antwoord van de callback `3`.
Het toolresultaat bevat ook de opgegeven argumenten; gebruik niet-gevoelige
waarden wanneer je het voorbeeld uitprobeert.

Gebruik `--tool-name add2` om een onbekende tool uit te proberen, of `--tool-arg a=1 c=2`
om een verplicht `b`weg te laten. Inspector kan onbekende namen afwijzen voordat ze worden doorgestuurd;
een rechtstreekse aanroep bereikt het `isError: true` resultaat van de server. Ongeldige
argumenten leveren een toolfout met de Zod-diagnose op, geen geslaagd
rekenresultaat.

Zie de [gedeelde protocoltestsuite](../../../tests/javascript/README.md) voor
controles van de ruwe gegevensoverdracht en de Inspector-terugvaloptie met officiële broncode wanneer een register
de vastgezette release niet bevat.

## Probleemoplossing

Als een opdracht een gebouwd bestand of pakket niet kan vinden, voer dan `npm ci` en
`npm run build` in deze map uit voordat je het opnieuw probeert.

## Controleer je begrip

Wat gebeurt er als een aanroeper een verplicht argument weglaat? De validator meldt
een toolfout in plaats van een rekenresultaat terug te geven.

## Samenvatting

Het register beschrijft tools en valideert hun argumenten voordat ze worden doorgestuurd.

## Volgende stap

Ga terug naar de [geavanceerde serverles](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->