# Första .NET-servern

Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) med officiella C# SDK 2.4.1.

Kör en lokal .NET-server som tillhandahåller ett additionsverktyg.

## Det här får du lära dig

Starta servern via stdio och granska verktyget.

## Förkunskaper

Använd [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (körmiljö 10.0.15). För Inspector 2.18.0 installerar du [Node.js 26.14.0 LTS](https://nodejs.org/).
Kör kommandona nedan från den här katalogen.
Läs igenom [lektionen om den första servern](../../README.md).

SDK:t hanterar `server/discover`, versions- och funktionsmetadata för varje begäran samt `resultType` fält. Det automatiserade testet låser protokollversionen så att den inte tyst kan falla tillbaka till en äldre handskakning.

## -1- Installera beroendena

```bash
dotnet restore
```

## -2- Kör exemplet

```bash
dotnet run
```

Servern använder stdio-transporten: den väntar på en klient på stdin och skriver loggmeddelanden till stderr. Tryck på `Ctrl+C` för att stoppa den.

## -3- Testa exemplet

Inspectorn startar en egen instans av servern, så du behöver inte låta den från steg 2 fortsätta köras. Kör följande kommando:

Bygg först och starta sedan den kompilerade servern, så att paketåterställning eller byggutdata inte stör protokollet:

```powershell
dotnet build --configuration Debug
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\dotnet.dll
```

Det här bör starta en webbserver med ett visuellt gränssnitt där du kan testa exemplet.

När servern är ansluten kan du prova att lista verktyg och köra `add`, med argumenten 2 och 4 bör du se `Sum 6` i resultatet.

### Testa i CLI-läge

Du kan starta den direkt i CLI-läge genom att köra följande kommando:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/list --protocol-era modern
```

Listan bör innehålla `add` och dess heltalsargument `a` och `b`. Fullständiga
svar innehåller protokollfält som `resultType`, `ttlMs`, och
`cacheScope`. Serverloggar kan också visas på stderr.

> [!NOTE]
> C-# metoden anropas `Add`, men MCP C-# SDK:t publicerar verktygsnamn i snake_case, så verktyget anropas `add`.

Så här anropar du ett verktyg:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
```

Verktygsresultatet bör innehålla `Sum 3`.

> [!TIP]
> Läs mer om [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Automatiserat protokolltest

Från en fullständig klon av kodarkivet följer du [testinstruktionerna för .NET](../../../tests/dotnet/README.md). De bygger den här servern och kontrollerar identifiering, verktygslistning, `add`samt att en protokollversion som inte stöds avvisas.

Om ditt npm-register inte innehåller den fastlåsta Inspector-versionen förklarar de länkade
testinstruktionerna hur du bygger den från källkod. Behåll
`--protocol-era modern` för att undvika CLI:ts äldre standardvärde.

## Felsökning

Om Inspector inte kan starta servern kontrollerar du att `dotnet build` har slutförts och att
den kompilerade DLL-filen finns på sökvägen ovan.

## Kontrollera dina kunskaper

Varför bygga innan Inspector startas? Genom att starta den kompilerade servern undviker du
att byggutdata hamnar i stdio-protokollströmmen.

## Sammanfattning

Inspector startar servern och anropar dess additionsverktyg via stdio.

## Nästa steg

Fortsätt med [din första klient](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->