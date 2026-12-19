# Flere tur-retur-runder i Python

Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lær å returnere `input_required`, beskytte tilstand, innhente en avgjørelse fra brukeren og
prøve på nytt med et nøyaktig ekko av tilstanden. Les
[leksjonens identitets- og gjenspillingsgrenser](../../README.md#protect-continuation-state).

## Forutsetninger og oppsett

Bruk Python 3.13.17. I denne katalogen:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

På macOS/Linux, aktiver med `source .venv/bin/activate` i stedet.
Låste versjoner er MCP SDK 2.3.0, Uvicorn 0.54.0 og httpx2 2.17.0.
SDK-ens nedre støtteversjon er 2.0.0; dette eksemplet bruker det nyere målet for repositoriet.

## Kjør

```powershell
python -W error client.py
```

Forvent `input_required: original request has ended`. Skriv `brief` når
du blir bedt om det, og forvent deretter `complete: brief note about MCP`. Gjenta med `decline`
eller `cancel`; forvent ingen melding. Klienten ber aldri automatisk om samtykke.

For HTTP, la denne serveren kjøre:

```powershell
python -W error server.py --http
```

I en annen terminal med samme miljø:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

Samhandlingen er den samme. Stopp serveren med Ctrl+C.

## Kjør laboratoriet for URL-modus

`url_server.py` eksponerer `demo_forecast`, som samler inn en oppdiktet API-nøkkel på
sin egen localhost-side. `url_client.py` viser den nøyaktige URL-en, spør før den
åpner en nettleser, henter aldri URL-en selv og prøver det opprinnelige kallet på nytt
for resultatet. Les
[gjennomgangen av leksjonen](../../README.md#ask-in-the-browser-without-exposing-credentials)
først.

```powershell
python -W error url_client.py
```

Skriv `open`, logg inn på siden som `local-process`, skriv inn en nøkkel som
`demo-key-12345`, og trykk deretter Enter i terminalen. Forvent
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
Skriv `decline` i stedet for å se
`error: decline: the demo service isn't connected, so no forecast was fetched`.
Legg til `--no-browser` for å skrive ut URL-en i stedet for å åpne en nettleser.

For HTTP, la `python -W error url_server.py --http` kjøre, og kjør deretter:

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

Logg inn på siden som `local-alice`, identiteten denne klienten sender.

Begge klientene avviser en `resultType` de ikke kjenner igjen, i stedet for å behandle den
som fullført; se
[Kontroller resultType før du handler](../../README.md#check-resulttype-before-you-act).

## Bekreft

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

Forvent fem beståtte protokolltester, `Ran 27 tests` med `OK` for URL-modus-
og `resultType` tester, og `preview_note` -verktøyet. Testene starter og stopper
sine egne servere og venter på at hver HTTP-server skal svare før de starter.
Inspector kontrollerer oppdagelse; SDK-klienttestene utøver hele tur-retur-runden.
Se [API-kilder og dokumentasjon](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->