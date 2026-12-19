# Input med flere roundtrips i Python

Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lær at returnere `input_required`, beskytte tilstanden, indhente en beslutning fra brugeren og
forsøge igen med et præcist ekko af tilstanden. Læs lektionens
[identitets- og replaygrænser](../../README.md#protect-continuation-state).

## Forudsætninger og opsætning

Brug Python 3.13.17. I denne mappe:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

På macOS/Linux skal du aktivere med `source .venv/bin/activate` i stedet.
Versionerne er fastlåst til MCP SDK 2.3.0, Uvicorn 0.54.0 og httpx2 2.17.0.
SDK'ets minimumskrav til understøttelse er 2.0.0; dette eksempel bruger det nyere mål fra repositoriet.

## Kør

```powershell
python -W error client.py
```

Forvent `input_required: original request has ended`. Skriv `brief` når
du bliver bedt om det, og forvent derefter `complete: brief note about MCP`. Gentag med `decline`
eller `cancel`; forvent ingen note. Klienten giver aldrig automatisk samtykke.

Ved HTTP skal du lade denne server køre:

```powershell
python -W error server.py --http
```

I en anden terminal med det samme miljø:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

Interaktionen er den samme. Stop serveren med Ctrl+C.

## Kør URL-tilstandsøvelsen

`url_server.py` eksponerer `demo_forecast`, som indsamler en opdigtet API-nøgle på
sin egen loopback-side. `url_client.py` viser den nøjagtige URL, spørger, før den
åbner en browser, henter aldrig selv URL'en og forsøger igen at foretage det oprindelige kald
for at få resultatet. Læs først
[lektionens gennemgang](../../README.md#ask-in-the-browser-without-exposing-credentials)
.

```powershell
python -W error url_client.py
```

Skriv `open`, log ind på siden som `local-process`, indtast en nøgle som
`demo-key-12345`, og tryk derefter på Enter i terminalen. Forvent
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
Skriv `decline` i stedet for at se
`error: decline: the demo service isn't connected, so no forecast was fetched`.
Tilføj `--no-browser` for at udskrive URL'en i stedet for at åbne en browser.

Ved HTTP skal du lade `python -W error url_server.py --http` køre og derefter køre:

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

Log ind på siden som `local-alice`, den identitet, som denne klient sender.

Begge klienter afviser en `resultType` de ikke genkender, i stedet for at behandle den
som fuldført; se
[Kontrollér resultType, før du handler](../../README.md#check-resulttype-before-you-act).

## Bekræft

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

Forvent fem beståede protokoltests, `Ran 27 tests` med `OK` til URL-tilstand
og `resultType` tests, og `preview_note` værktøjet. Testene starter og stopper
deres egne servere og venter på, at hver HTTP-server svarer, før de går i gang.
Inspector kontrollerer discovery; SDK-klienttestene afprøver hele rundrejsen.
Se [API-kilder og evidens](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->