# Praktisk TypeScript-server

Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Använd Node.js `26.14.0`, `@modelcontextprotocol/server` `2.4.0`och Zod
`4.6.7`. Det här är ett alternativ i den
[praktiska implementeringslektionen](../../README.md), beräknad till 60–120
minuter, exklusive installation och nedladdningar. Du bör kunna grunderna i TypeScript och MCP-verktyg.
Du ska bygga och köra servern, testa dess typade verktyg och resurs samt
ta reda på vilka svar som är simulerade.
SDK:t är biblioteket som används för att bygga servern. En resursmall definierar
adresser med en variabel del, och validering kontrollerar typerna för verktygsargument.
Övervakningshändelser är meddelanden som programmet skickar ut för att registrera vad som har hänt.

[src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts) visar registrering av typade verktyg, validering,
övervakningshändelser och `test://{query}` resursmallen. Dess `demo-model`
kompletterings- och sökresultat är simulerade; inga autentiseringsuppgifter för en leverantör
behövs. Kompletteringsalternativen utgör inte en verklig implementering av strömning eller
modellgenerering.

## Installera, bygg och kör

Från den här katalogen:

```powershell
npm ci
npm run build
npm start
```

Servern väntar på en klient via standard in-/utdata (stdio). Den använder
`serveStdio` för att starta det aktuella protokollet och avvisa anslutningsförsök med äldre
versioner. Loggar skickas till standardfelutdata (stderr), inte standardutdata (stdout),
som används för protokollmeddelanden.
Tryck på Ctrl+C för att stoppa den. Om du vill testa utan Inspector stoppar du den och kör
de gemensamma testerna nedan; de startar en egen server.

## Testa båda Node-implementationerna

Den gemensamma testsviten finns i
[../javascript/protocol.test.mjs](../../../../../04-PracticalImplementation/samples/javascript/protocol.test.mjs).
Installera även dess klientberoende:

```powershell
Push-Location ..\javascript
npm ci
Pop-Location
npm ci
npm run build
npm test
```

Med upptäckt kan en klient ta reda på vad servern stöder. De fyra kontrollerna startar
båda servrarna och täcker upptäckt, verktygs- och resursåtgärder, ogiltiga modeller
och versioner som inte stöds. De granskar också
resultat- och cachemetadata: cachemetadata beskriver om ett resultat får
lagras och återanvändas.
Räkna med fyra godkända tester och inga fel. Om ett beroende saknas kontrollerar du
att `npm ci` lyckades i båda katalogerna. Om bygget saknas kör du
`npm run build` igen i den här katalogen.

## Granska den kompilerade servern

Följ först [konfigurationen av Inspector CLI](../../README.md#inspector-cli-setup) :

```powershell
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Exemplet har ingen HTTP-lyssnare eller OAuth-implementation. OAuth är ett
ramverk för att ge åtkomst till tjänster. Exponera inte denna delprocessbaserade
transport som en fjärrtjänst utan autentisering.

## Kontrollera och fortsätt

Hitta registreringen av typade `completion` i [src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts).
Vad returnerar den utan att kontakta en modell?

Servern använder registrering av typade verktyg och validerar indata. Dess kompletterings-
och resursresultat är simulerade; ingen leverantör kontaktas. Gå tillbaka till
[lektionsövningen](../../README.md#exercise) eller prova
[paginering](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->