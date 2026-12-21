# Praktisk JavaScript-server

Den här lektionen är avsedd för [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Använd Node.js `26.14.0`, `@modelcontextprotocol/server` och testklienten `2.4.0`,
och Zod `4.6.7`. Det här är ett alternativ i
[den praktiska implementeringslektionen](../../README.md), uppskattad till 60–120
minuter, exklusive installation och nedladdningar. Ha grundläggande kunskaper i JavaScript och MCP-verktyg.
Du kör servern, testar ett verktyg och en resurs och tar reda på vilka
svar som är simulerade.
SDK:n är biblioteket som används för att bygga servern. En resursmall definierar
adresser med en variabel del; schemavalidering kontrollerar att verktygsargumenten
har förväntad form. En övervakningshändelse är ett meddelande som programmet skickar
för att registrera vad som har hänt.

[index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js) visar ett kompletteringsverktyg, en mallbaserad
`search://{query}` resurs, schemavalidering och lokala övervakningshändelser.
Modellidentifieraren är `demo-model`: svar, tokenantal och fördröjningar är
simulerade. Ingen AI- eller sökleverantör kontaktas, och det här är inget exempel på strömmande
generering. Token är textbitar som används av en modell; tokenantalen i det här exemplet
är simulerade, inte mätningar av modellens användning.

## Installera och kör

Från den här katalogen:

```powershell
npm ci
npm start
```

Servern väntar på en klient via standard in-/utmatning (stdio). Skriv inte
skalkommandon i den. Loggar skickas till standardfel (stderr); standardutmatning
(stdout) är reserverad för MCP-meddelanden.
Tryck på Ctrl+C för att stoppa servern. Om du vill testa den utan Inspector stoppar du den
och kör den gemensamma testsviten nedan; sviten startar en egen server.

Implementeringen använder SDK:ns `registerTool` och `registerResource`
metoder. `serveStdio` startar kommunikationen med det aktuella protokollet och
avvisar äldre anslutningsöppningar. En lista över protokollversioner som stöds
avgör inte hur meddelanden skickas.

## Kör de gemensamma protokolltesterna

Sviten startar både den här servern och den byggda TypeScript-varianten:

```powershell
npm ci
Push-Location ..\typescript
npm ci
npm run build
Pop-Location
npm test
```

Upptäckt gör det möjligt för en klient att ta reda på vad servern stöder. De fyra testerna
testar faktisk upptäckt, kompletteringsverktyget, ogiltiga modellindata,
resursmallar och läsningar, konsekvent verktygslistning, metadata för begäranden och
cache, versioner som inte stöds och avsaknad av äldre handskakningar. Cache
metadata beskriver om ett resultat får lagras och återanvändas.
De använder den officiella SDK:n på riktigt och råa stdio-meddelanden, inte ett simulerat protokoll.
Räkna med fyra godkända tester och inga fel. Om `npm ci` misslyckas kontrollerar du Nodes
version och anslutningen till paketregistret. Om sviten inte hittar
TypeScript-bygget upprepar du installations- och byggstegen innan du kör `npm test`.

## Granska servern

Följ först [installationsanvisningarna för Inspector CLI](../../README.md#inspector-cli-setup) .
Från den här katalogen:

```powershell
node $env:INSPECTOR_CLI node index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Inspector-kommandon som körs direkt använder annars den äldre protokollversionen som standard.
Det här exemplet har ingen fjärrlyssnare eller OAuth-implementation. OAuth är ett
ramverk för att bevilja åtkomst till tjänster; här är förtroendegränsen den
lokala processen som startar servern.

## Kontrollera och fortsätt

Hitta `completion` registreringen i [index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js). Vad
returnerar den utan att kontakta en modell?

Servern validerar verktygsindata och tillhandahåller en resursmall; både dess
kompletterings- och söksvar är simulerade. Gå tillbaka till
[lektionsövningen](../../README.md#exercise) eller prova
[paginering.](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->