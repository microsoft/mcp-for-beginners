# Praktische JavaScript-server

Deze les is gericht op [de MCP-specificatie van 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gebruik Node.js `26.14.0`, `@modelcontextprotocol/server` en een testclient `2.4.0`,
en Zod `4.6.7`. Dit is een optie binnen de
[praktische implementatieles](../../README.md), met een geschatte duur van 60–120
minuten, exclusief installatie en downloads. Ken de basis van JavaScript en MCP-tools.
Je start de server, gebruikt een tool en resource en stelt vast welke
reacties gesimuleerd zijn.
De SDK is de bibliotheek waarmee je de server bouwt. Een resourcesjabloon definieert
adressen met een variabel onderdeel; schemavalidatie controleert of de argumenten van een tool
de verwachte vorm hebben. Een monitoringgebeurtenis is een bericht dat het programma verstuurt
om vast te leggen wat er is gebeurd.

[index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js) demonstreert een voltooiingstool, een sjabloon voor een
`search://{query}` resource, schemavalidatie en lokale monitoringgebeurtenissen.
De model-ID is `demo-model`: reacties, tokentellingen en vertragingen zijn
gesimuleerd. Er wordt geen AI- of zoekprovider aangeroepen en dit is geen voorbeeld van
streaminggeneratie. Tokens zijn tekstdelen die door een model worden gebruikt; de tokentellingen in dit voorbeeld zijn
gesimuleerd en geen metingen van modelgebruik.

## Installeren en uitvoeren

Voer vanuit deze map het volgende uit:

```powershell
npm ci
npm start
```

De server wacht op een client via standaardinvoer en/uitvoer (stdio). Voer er geen
shellopdrachten in. Logboeken gaan naar standaardfout (stderr); standaarduitvoer
(stdout) is gereserveerd voor MCP-berichten.
Druk op Ctrl+C om de server te stoppen. Als je de server zonder Inspector wilt gebruiken, stop je hem
en voer je de gedeelde testsuite hieronder uit; de suite start zelf een server.

De implementatie gebruikt de `registerTool` en `registerResource`
methoden van de SDK. `serveStdio` start de communicatie met het huidige protocol en
weigert oudere verbindingsopeningen. Alleen een lijst met ondersteunde versies
bepaalt niet hoe berichten worden verzonden.

## De gedeelde protocoltests uitvoeren

De suite start zowel deze server als de gebouwde TypeScript-variant:

```powershell
npm ci
Push-Location ..\typescript
npm ci
npm run build
Pop-Location
npm test
```

Dankzij discovery kan een client ontdekken wat de server ondersteunt. De vier tests
testen daadwerkelijke discovery, de voltooiingstool, ongeldige modelinvoer,
resourcesjablonen en het uitlezen ervan, consistente toolvermeldingen, verzoek- en
cachemetadata, niet-ondersteunde versies en het ontbreken van oudere handshakes. Cache-
metadata geeft aan of een resultaat mag worden opgeslagen en hergebruikt.
Ze gebruiken de officiële SDK en ruwe stdio-berichten, geen nagebootst protocol.
Verwacht vier geslaagde tests en geen fouten. Als `npm ci` mislukt, controleer dan de Node-
versie en de verbinding met het pakketregister. Als de suite de
TypeScript-build niet kan vinden, herhaal dan de installatie- en buildstappen voordat je `npm test`.

## De server inspecteren

Volg eerst de [installatie van de Inspector CLI](../../README.md#inspector-cli-setup) .
Voer vanuit deze map het volgende uit:

```powershell
node $env:INSPECTOR_CLI node index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Ad-hoc Inspector-opdrachten gebruiken anders standaard de oude protocolversie.
Dit voorbeeld bevat geen externe listener of OAuth-implementatie. OAuth is een
raamwerk voor het verlenen van toegang tot diensten; hier wordt de vertrouwensgrens gevormd door het
lokale proces dat de server start.

## Controleren en verdergaan

Zoek de `completion` registratie in [index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js). Wat wordt er
geretourneerd zonder een model aan te roepen?

De server valideert toolinvoer en biedt een resourcesjabloon; zowel de antwoorden op voltooiings- als zoekverzoeken
zijn gesimuleerd. Ga terug naar de
[lesoefening](../../README.md#exercise) of probeer
[paginering](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->