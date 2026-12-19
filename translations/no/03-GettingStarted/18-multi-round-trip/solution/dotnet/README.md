# Inndata med flere tur-returer med .NET

Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lær `InputRequiredException`, tidsbegrenset beskyttet tilstand og en SDK
handler for elisitering som ber om en reell brukerbeslutning. Les om
[identitets- og replaygrensene](../../README.md#protect-continuation-state).

## Forutsetninger og oppsett

Bruk .NET SDK 10.0.404 og Python 3.13.17 for testkjøreren i standardbiblioteket.
I denne katalogen:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` og `ModelContextProtocol.AspNetCore` er låst til
2.4.1, rettet mot `net10.0`. Den laveste støttede SDK-versjonen er 2.0.0; dette eksemplet bruker
det nyere målet i repositoriet. Kompilering behandler advarsler som feil.

## Kjør

```powershell
dotnet run --no-build -- --client
```

Forvent `input_required: original request has ended`. Skriv `brief` når
du blir bedt om det, forvent deretter `complete: brief note about MCP`Gjenta med `decline`
eller `cancel`; forvent ingen merknad. SDK-en gjengir tilstanden og prøver på nytt først etter at
behandleren returnerer brukerens beslutning.

For HTTP må denne serveren fortsette å kjøre:

```powershell
dotnet run --no-build -- --http
```

I en annen terminal:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

Samhandlingen er den samme. Stopp serveren med Ctrl+C.

## Bekreft

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Forvent fem tester som består, og verktøyet `preview_note` Testene starter og stopper
sine egne servere. Inspector sjekker oppdagelse; SDK-klienttestene utøver
hele tur-retur-forløpet. Se [API-kilder og dokumentasjon](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->