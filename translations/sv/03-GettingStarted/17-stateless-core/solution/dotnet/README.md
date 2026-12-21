# Tillståndslös kärna med .NET

Den här lektionen riktar in sig på [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lär dig verklig upptäckt, metadata för varje begäran, explicita handtag och
autentisering mellan repliker. Läs [lektionen och varningen om identitet som bara gäller lokalt](../../README.md)
innan du kör HTTP-läget.

## Förutsättningar och konfiguration

Använd .NET SDK 10.0.404 och Python 3.13.17 för testköraren som använder standardbiblioteket.
I den här katalogen:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` och `ModelContextProtocol.AspNetCore` är låsta till
2.4.1, med målramverket `net10.0`. Lägsta version som stöds av SDK:t är 2.0.0; det här exemplet använder
det nyare målet i lagringsplatsen. Kompileringen behandlar varningar som fel.

## Kör

```powershell
dotnet run --no-build -- --client
```

Förvänta dig `Discovered 2026-07-28`, båda verktygsnamnen och ett resultat som innehåller `guide`.
Klienten låser revisionen och utför verklig upptäckt utan äldre reservlösning.

För HTTP ska du låta den här servern vara igång:

```powershell
dotnet run --no-build -- --http
```

I en annan terminal:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

Förvänta dig ett JSON-resultat som innehåller `guide`. Tester verifierar att skapandet och
fortsättningen använder olika repliker. Stoppa servern med Ctrl+C.

## Verifiera

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

Förvänta dig fem godkända tester och två listade verktyg. Testerna startar och stoppar sina
egna servrar. API-proveniens och begränsningar i evidensen beskrivs i [lektionen](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->