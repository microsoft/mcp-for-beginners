# Flera rundresor med indata i Python

Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lär dig att returnera `input_required`, skydda tillstånd, inhämta ett användarbeslut och
försöka igen med en exakt återgivning av tillståndet. Läs om
[lektionens identitet och gränser för återspelning](../../README.md#protect-continuation-state).

## Förkunskaper och konfiguration

Använd Python 3.13.17. I den här katalogen:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

På macOS/Linux aktiverar du med `source .venv/bin/activate` i stället.
Versionerna är låsta till MCP SDK 2.3.0, Uvicorn 0.54.0 och httpx2 2.17.0.
SDK:ns lägsta stödda version är 2.0.0; det här exemplet använder den nyare målversionen från repot.

## Kör

```powershell
python -W error client.py
```

Förvänta dig `input_required: original request has ended`. Skriv `brief` när
när du blir tillfrågad och förvänta dig `complete: brief note about MCP`. Upprepa med `decline`
eller `cancel`; ingen notering ska visas. Klienten tillhandahåller aldrig samtycke automatiskt.

För HTTP låter du den här servern fortsätta köras:

```powershell
python -W error server.py --http
```

I en annan terminal med samma miljö:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

Interaktionen är densamma. Stoppa servern med Ctrl+C.

## Kör labben i URL-läge

`url_server.py` tillhandahåller `demo_forecast`, som samlar in en påhittad API-nyckel på
en egen loopback-sida. `url_client.py` visar den exakta URL:en och frågar innan den
öppnar en webbläsare, hämtar aldrig URL:en själv och försöker igen med det ursprungliga anropet
för utfallet. Läs
[lektionens genomgång](../../README.md#ask-in-the-browser-without-exposing-credentials)
först.

```powershell
python -W error url_client.py
```

Skriv `open`, logga in på sidan som `local-process`, ange en nyckel som
`demo-key-12345`, och tryck sedan på Retur i terminalen. Förvänta dig
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
Skriv `decline` i stället för att se
`error: decline: the demo service isn't connected, so no forecast was fetched`.
Lägg till `--no-browser` för att skriva ut URL:en i stället för att öppna en webbläsare.

För HTTP låter du `python -W error url_server.py --http` fortsätta köras och kör sedan:

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

Logga in på sidan som `local-alice`, identiteten som den här klienten skickar.

Båda klienterna avvisar ett `resultType` som de inte känner igen i stället för att behandla det
som slutfört; se
[Kontrollera resultType innan du agerar](../../README.md#check-resulttype-before-you-act).

## Verifiera

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

Förvänta dig fem godkända protokolltester, `Ran 27 tests` med `OK` för URL-läget
och `resultType` tester, samt `preview_note` verktyget.
Tester startar och stoppar sina egna servrar och väntar på att varje HTTP-server ska svara innan de startar.
Inspector kontrollerar upptäckt; SDK-klienttesterna testar hela rundresan.
Se [API-källor och belägg](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->