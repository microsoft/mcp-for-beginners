# Kalkylatorserver för .NET-klienten

Den här lektionen gäller [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) med det officiella C# SDK 2.4.1.

Bygg kalkylatorservern som används av .NET-klienten.

## Det här får du lära dig

Starta en stdio-server och anslut den till den tillhörande klienten.

## Förkunskaper

Använd [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15) och en fullständig klon av repot.
Gå igenom [den första klientlektionen](../../README.md).

## Bygg och kör

Från den här katalogen:

```shell
dotnet build
dotnet run --no-build
```

Servern väntar på stdio-förfrågningar och loggar till stderr. SDK:t hanterar identifiering, protokollmetadata per förfrågan och resultatomslag. Dess `add` verktyg tar heltalsargument `a` och `b`; `a=2, b=4` returnerar `Sum 6`.

Den [grundläggande klienten](../dotnet/README.md) startar den byggda servern automatiskt. Låt inte en separat serverprocess vara igång när du använder den.

## Testa

Följ instruktionerna [för .NET-testerna](../../../tests/dotnet/README.md). Testsviten använder en strikt `2026-07-28` klient för att identifiera servern, lista och anropa `add`, och verifiera fel för versioner som inte stöds utan en initieringshandskakning.

## Felsökning

Om klienten inte kan starta servern kör du `dotnet build` i den här katalogen
och kontrollerar att .NET 10 SDK är valt.

## Kontrollera vad du har lärt dig

Behöver du en separat serverprocess för .NET-klienten? Nej. Klienten
startar den kompilerade servern automatiskt.

## Sammanfattning

Den tillhörande klienten startar den här kompilerade servern som en underprocess.

## Nästa steg

Kör den [grundläggande .NET-klienten](../dotnet/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->