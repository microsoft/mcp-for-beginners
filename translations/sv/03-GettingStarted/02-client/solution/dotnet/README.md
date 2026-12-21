# .NET-kalkylatorklient

Den här lektionen är inriktad på [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) med det officiella C# SDK:t 2.4.1.

Kör en klient som startar en lokal .NET-kalkylatorserver.

## Det här får du lära dig

Identifiera servern och anropa dess additionsverktyg via stdio.

## Förkunskaper

Använd [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (körningsmiljö 10.0.15).
Använd en fullständig klon av kodförrådet och kör kommandona från den här katalogen.
Gå igenom [den första klientlektionen](../../README.md).

Klienten låser `McpClientOptions.ProtocolVersion` till `2026-07-28`, vilket förhindrar återgång till en äldre handskakning. SDK:t identifierar servern och skickar versions- och funktionsmetadata med varje begäran.

## –1– Bygg servern

Klienten startar den kompilerade servern från det intilliggande
[servern](../server/README.md) projektet, så bygg det först:

```bash
cd ../server
dotnet build
cd ../dotnet
```

## –2– Installera beroendena

```bash
dotnet restore
```

## –3– Kör exemplet

```bash
dotnet run
```

Klienten listar `add` och rapporterar `Result: Sum 4`. Serverlogg
meddelanden kan också visas på stderr.

## Automatiserat test

Från en fullständig klon av kodförrådet följer du [instruktionerna för .NET-tester](../../../tests/dotnet/README.md). Testsviten kör den här klienten och kontrollerar `Result: Sum 4` utöver serverns protokollsvar.

## Felsökning

Om klienten inte kan starta servern, bygg det intilliggande `server` projektet enligt
beskrivningen ovan och kontrollera SDK-versionen. Kör sedan klienten från den här katalogen.

## Kontrollera dina kunskaper

Varför ska servern byggas först? Den här klienten startar den kompilerade serverassemblyn.

## Sammanfattning

Klienten startar servern, identifierar dess verktyg och anropar det.

## Nästa steg

Fortsätt med [lektionen om LLM-klienten](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->