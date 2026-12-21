# Input med flere roundtrips med .NET

Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lær `InputRequiredException`, tidsbegrænset beskyttet tilstand og en SDK
elicitation-handler, der beder om en reel beslutning fra brugeren. Læs
[grænserne for identitet og replay](../../README.md#protect-continuation-state).

## Forudsætninger og opsætning

Brug .NET SDK 10.0.404 og Python 3.13.17 til standardbibliotekets testrunner.
I denne mappe:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` og `ModelContextProtocol.AspNetCore` er fastlåst til
2.4.1 med målretning mod `net10.0`. Minimumskravet til SDK-understøttelse er 2.0.0; dette eksempel bruger
det nyere mål i repositoriet. Kompilering behandler advarsler som fejl.

## Kør

```powershell
dotnet run --no-build -- --client
```

Forvent `input_required: original request has ended`. Skriv `brief` når
du bliver bedt om det, og forvent derefter `complete: brief note about MCP`. Gentag med `decline`
eller `cancel`; forvent ingen note. SDK'et gensender tilstanden og prøver først igen, når
handleren returnerer brugerens beslutning.

For HTTP skal denne server køre:

```powershell
dotnet run --no-build -- --http
```

I en anden terminal:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

Interaktionen er den samme. Stop serveren med Ctrl+C.

## Bekræft

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Forvent fem beståede tests og `preview_note` værktøjet. Testene starter og stopper
deres egne servere. Inspector kontrollerer discovery; SDK-klienttestene afprøver
hele roundtrip-forløbet. Se [API-kilder og evidens](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->