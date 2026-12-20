# .NET-server med Streamable HTTP

Den här lektionen riktar sig mot [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) med den officiella C# SDK 2.4.1.

Kör en lokal kalkylatorserver via Streamable HTTP.

## Det här får du lära dig

Upptäck och anropa ett HTTP-serververktyg för addition.

## Förkunskaper

Använd [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15) och [Node.js 26.14.0 LTS](https://nodejs.org/) (för Inspector 2.18.0).
Kör kommandona nedan från den här katalogen.
Läs igenom [lektionen om Streamable HTTP](../../README.md).

SDK:t hanterar tillståndslösa förfrågningar med `server/discover`, versions- och funktionsmetadata per förfrågan samt `resultType` fält. Aktuella HTTP-klienter skickar `Mcp-Method` och, vid verktygsanrop, `Mcp-Name`; det finns ingen initieringshandshake eller protokollsession.

## -1- Installera beroendena

```bash
dotnet restore
```

## -2- Kör exemplet

```bash
dotnet run
```

Servern binds till `127.0.0.1:3001` som standard och tillhandahåller MCP via Streamable
HTTP på `/mcp`. Standardlistan över tillåtna värdnamn tillåter endast loopback-namn och
adresser. Förfrågningar utan en `Origin` rubrik godtas; en angiven
`Origin` måste exakt matcha förfrågans schema och auktoritet. Den här lokala
demonstrationen har ingen autentisering. Lägg till HTTPS och auktorisering och konfigurera
`AllowedHosts` för värdnamnet för din driftsättning innan du exponerar den externt.

## -3- Testa exemplet

Starta en separat terminal innan du kör kommandot nedan ((se till att servern fortfarande körs)).

När servern körs i en terminal öppnar du en annan terminal och kör följande kommando:

```bash
npx @modelcontextprotocol/inspector@2.18.0 http://127.0.0.1:3001/mcp
```

Detta bör starta en webbserver med ett visuellt gränssnitt där du kan testa exemplet.

> Välj **Streamable HTTP** som transporttyp och ange URL:en `http://127.0.0.1:3001/mcp`.

När servern är ansluten: 

- prova att lista verktyg och kör `add_numbers`, med argumenten 2 och 4 bör du se 6 i resultatet.

> [!NOTE]
> C# #-metoden anropas `AddNumbers`#; MCP C# SDK:t publicerar den i snake_case som `add_numbers`.

### Testa i CLI-läge

Du kan starta det direkt i CLI-läge genom att köra följande kommando:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/list --protocol-era modern
```

Listan bör innehålla `add_numbers` med heltalsindata `a` och `b`. Fullständiga
svar innehåller också `resultType`, `ttlMs`, och `cacheScope`.

Så här anropar du ett verktyg:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/call --tool-name add_numbers --tool-arg a=1 b=2 --protocol-era modern
```

Verktygsresultatet bör innehålla `3`.

> [!TIP]
> Läs mer om [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Automatiserat protokolltest

Från en fullständig klon av lagringsplatsen följer du [testanvisningarna för .NET](../../../tests/dotnet/README.md). Testsviten kontrollerar identifiering, listning, `add_numbers`, fel för versioner som inte stöds, HTTP-metadatarubriker, avsaknad av protokollsessioner samt avvisning av opålitliga ursprung, värdar som inte finns med i listan och fristående GET-strömmar.

Om ditt npm-register inte innehåller den fastlåsta Inspector-versionen förklarar de länkade
testanvisningarna hur du bygger den från källkod. Behåll
`--protocol-era modern` för att undvika CLI:ns äldre standardvärde.

## Felsökning

Om Inspector inte kan ansluta kontrollerar du att servern körs på port 3001 och
att du har valt Streamable HTTP med slutpunkten som visas ovan.

## Kontrollera dina kunskaper

Autentiserar den här loopback-demonstrationen anropare? Nej. Lägg till lämplig auktorisering
och driftsättningskontroller innan den görs tillgänglig externt.

## Sammanfattning

Den lokala servern hanterar anrop till kalkylatorverktyget via Streamable HTTP.

## Nästa steg

Fortsätt med [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->