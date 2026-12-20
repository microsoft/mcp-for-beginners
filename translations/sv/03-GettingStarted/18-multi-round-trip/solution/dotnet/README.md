# Indata över flera rundresor med .NET

Den här lektionen riktar in sig på [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lär dig `InputRequiredException`, tidsbegränsat skyddat tillstånd och en SDK
elicitation-hanterare som ber om ett verkligt användarbeslut. Läs om
[identitets- och återspelningsgränser](../../README.md#protect-continuation-state).

## Förkunskaper och konfiguration

Använd .NET SDK 10.0.404 och Python 3.13.17 för standardbibliotekets testkörning.
I den här katalogen:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` och `ModelContextProtocol.AspNetCore` är låsta till
2.4.1, med målplattformen `net10.0`. Den lägsta SDK-version som stöds är 2.0.0; det här exemplet använder
det nyare målet i kodarkivet. Kompileringen behandlar varningar som fel.

## Kör

```powershell
dotnet run --no-build -- --client
```

Förvänta dig `input_required: original request has ended`. Ange `brief` när
du uppmanas till det, och förvänta dig sedan `complete: brief note about MCP`. Upprepa med `decline`
eller `cancel`; förvänta dig ingen notering. SDK:t återger tillståndet och försöker igen först när
hanteraren har returnerat användarens beslut.

För HTTP ska du låta den här servern vara igång:

```powershell
dotnet run --no-build -- --http
```

I en annan terminal:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

Interaktionen är densamma. Stoppa servern med Ctrl+C.

## Verifiera

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Förvänta dig fem godkända tester och `preview_note` verktyget. Testerna startar och stoppar
sina egna servrar. Inspector kontrollerar identifieringen; SDK-klienttesterna testar
hela rundresan. Se [API-källor och belägg](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->