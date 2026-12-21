# Praktische TypeScript-server

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gebruik Node.js `26.14.0`, `@modelcontextprotocol/server` `2.4.0`, en Zod
`4.6.7`. Dit is één optie in de
[praktische implementatieles](../../README.md), naar schatting 60–120
minuten, exclusief installatie en downloads. Ken de basis van TypeScript en MCP-tools.
Je bouwt en start de server, test de getypeerde tool en resource, en
stelt vast welke antwoorden gesimuleerd zijn.
De SDK is de bibliotheek waarmee de server wordt gebouwd. Een resourcetemplate definieert
adressen met een variabel deel, en validatie controleert de argumenttypen van tools.
Monitoringgebeurtenissen zijn berichten die het programma verstuurt om vast te leggen wat er is gebeurd.

[src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts) demonstreert getypeerde toolregistratie, validatie,
monitoringgebeurtenissen en de `test://{query}` resourcetemplate. De `demo-model`
aanvullings- en zoekresultaten zijn gesimuleerd; er zijn geen providerreferenties
vereist. Aanvullingsopties vormen geen echte streaming- of modelgeneratie-
implementatie.

## Installeren, bouwen en starten

Voer vanuit deze map het volgende uit:

```powershell
npm ci
npm run build
npm start
```

De server wacht op een client via standaardinvoer/uitvoer (stdio). Het gebruikt
`serveStdio` om het huidige protocol te starten en oudere verbindingspogingen af te wijzen.
Logboeken gaan naar standaardfout (stderr), niet naar standaarduitvoer (stdout),
, die protocolberichten bevat.
Druk op Ctrl+C om de server te stoppen. Als je deze zonder Inspector wilt testen, stop je de server en voer je
de gedeelde tests hieronder uit; die starten hun eigen server.

## Test beide Node-implementaties

De gedeelde suite staat in
[../javascript/protocol.test.mjs](../../../../../04-PracticalImplementation/samples/javascript/protocol.test.mjs).
Installeer ook de clientafhankelijkheid:

```powershell
Push-Location ..\javascript
npm ci
Pop-Location
npm ci
npm run build
npm test
```

Dankzij discovery kan een client achterhalen wat de server ondersteunt. De vier controles starten
beide servers en testen discovery, tool- en resourcebewerkingen, ongeldige modellen
en niet-ondersteunde versies. Ook controleren ze
resultaat- en cachemetadata: cachemetadata geeft aan of een resultaat mag worden
opgeslagen en hergebruikt.
Verwacht vier geslaagde tests en geen fouten. Controleer bij een ontbrekende afhankelijkheid of
de opdracht `npm ci` in beide mappen is geslaagd. Als de build ontbreekt, voer je de opdracht opnieuw uit
`npm run build` in deze map.

## Bekijk de gecompileerde server

Volg eerst de [installatie van Inspector CLI](../../README.md#inspector-cli-setup) :

```powershell
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Het voorbeeld heeft geen HTTP-listener of OAuth-implementatie. OAuth is een
framework voor het verlenen van toegang tot services. Stel dit subprocess-transport niet beschikbaar
als een externe service zonder authenticatie.

## Controleren en doorgaan

Zoek de getypeerde `completion` registratie in [src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts).
Wat retourneert dit zonder een model te benaderen?

De server gebruikt getypeerde toolregistratie en valideert invoer. De aanvullings-
en resourceresultaten zijn gesimuleerd; er wordt geen provider benaderd. Ga terug naar de
[lesoefening](../../README.md#exercise) of probeer
[paginering](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->