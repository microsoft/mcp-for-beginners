# Kelių ciklų įvestis Python aplinkoje

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Išmokite grąžinti `input_required`, apsaugoti būseną, gauti naudotojo sprendimą ir
pakartoti užklausą tiksliai atkartojant būseną. Perskaitykite
[pamokos tapatybę ir pakartojimo ribas](../../README.md#protect-continuation-state).

## Būtinosios žinios ir sąranka

Naudokite Python 3.13.17. Šiame kataloge:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS/Linux sistemoje aktyvinkite naudodami `source .venv/bin/activate` vietoj to.
Prisegtos versijos: MCP SDK 2.3.0, Uvicorn 0.54.0 ir httpx2 2.17.0.
SDK palaikymo žemiausia versija yra 2.0.0; šiame pavyzdyje naudojama naujesnė tikslinė saugyklos versija.

## Paleiskite

```powershell
python -W error client.py
```

Tikėkitės `input_required: original request has ended`. Įveskite `brief` kai
paraginti įvesti, tada tikėkitės `complete: brief note about MCP`. Pakartokite naudodami `decline`
arba `cancel`; tikėkitės, kad pastaba nebus pateikta. Klientas niekada automatiškai nepateikia sutikimo.

HTTP atveju palikite šį serverį veikti:

```powershell
python -W error server.py --http
```

Kitame terminale, naudodami tą pačią aplinką:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

Sąveika tokia pati. Sustabdykite serverį paspausdami Ctrl+C.

## Paleiskite URL režimo laboratorinį darbą

`url_server.py` pateikia `demo_forecast`, kuri surenka išgalvotą API raktą
atskirame vietinio grįžtamojo ryšio puslapyje. `url_client.py` rodo tikslų URL, prieš jį
atidaro naršyklę, niekada pati negauna URL ir pakartoja pradinį kvietimą
dėl rezultato. Perskaitykite
[pamokos apžvalgą](../../README.md#ask-in-the-browser-without-exposing-credentials)
pirmiausia.

```powershell
python -W error url_client.py
```

Įveskite `open`, prisijunkite puslapyje kaip `local-process`, įveskite, pavyzdžiui, raktą
`demo-key-12345`, tada terminale paspauskite Enter. Tikėkitės
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
Įveskite `decline` vietoj to, kad pamatytumėte
`error: decline: the demo service isn't connected, so no forecast was fetched`.
Pridėkite `--no-browser` kad būtų atspausdintas URL, o ne atidaryta naršyklė.

HTTP atveju palikite `python -W error url_server.py --http` veikiantį, tada paleiskite:

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

Prisijunkite puslapyje kaip `local-alice`, tapatybę, kurią siunčia šis klientas.

Abu klientai atmeta `resultType` kurios neatpažįsta, užuot laikę ją
užbaigta; žr.
[Prieš veikdami patikrinkite resultType](../../README.md#check-resulttype-before-you-act).

## Patikrinkite

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

Tikėkitės, kad visi penki protokolo testai bus sėkmingi, `Ran 27 tests` su `OK` URL režimo
ir `resultType` testais bei `preview_note` įrankiu.
Jie paleidžia ir sustabdo savo serverius ir prieš paleisdami palaukia, kol kiekvienas HTTP serveris atsakys.
Inspector tikrina aptikimą; SDK kliento testai patikrina visą ciklą.
Žr. [API šaltinius ir įrodymus](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->