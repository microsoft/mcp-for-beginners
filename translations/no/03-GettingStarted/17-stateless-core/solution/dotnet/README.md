# Tilstandsløs kjerne med .NET

Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lær om reell oppdagelse, metadata per forespørsel, eksplisitte håndtak og tverrreplikabasert
autorisasjon. Les [leksjonen og advarselen om identitet som bare gjelder lokalt](../../README.md)
før du kjører HTTP-modus.

## Forutsetninger og oppsett

Bruk .NET SDK 10.0.404 og Python 3.13.17 for testkjøreren som bruker standardbiblioteket.
I denne katalogen:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` og `ModelContextProtocol.AspNetCore` er låst til
2.4.1, med målretting mot `net10.0`. Minimumskravet til SDK-støtte er 2.0.0; dette eksemplet bruker
det nyere målet som er satt i repositoriet. Kompileringen behandler advarsler som feil.

## Kjør

```powershell
dotnet run --no-build -- --client
```

Forvent `Discovered 2026-07-28`, begge verktøynavnene og et resultat som inneholder `guide`.
Klienten låser revisjonen og utfører reell oppdagelse uten tilbakefall til eldre løsninger.

For HTTP må denne serveren kjøre:

```powershell
dotnet run --no-build -- --http
```

I en annen terminal:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

Forvent et JSON-resultat som inneholder `guide`. Testene bekrefter at opprettelse og
fortsettelse bruker forskjellige replikaer. Stopp serveren med Ctrl+C.

## Kontroller

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

Forvent fem beståtte tester og to oppførte verktøy. Testene starter og stopper sine
egne servere. API-opphav og begrensningene for evidens er omtalt i [leksjonen](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->