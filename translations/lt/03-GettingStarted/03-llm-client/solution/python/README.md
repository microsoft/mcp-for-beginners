# Sujunkite modelį su MCP įrankiais

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sujunkite modelį su vietiniu MCP skaičiuotuvu naudodami Python klientą.

## Ko išmoksite

Leisti modeliui pasirinkti įrankį ir pateikti jo rezultatą galutiniam atsakymui.

## Būtinosios sąlygos

Naudokite CPython **3.13.17**, **mcp==2.3.0**, ir **openai==3.44.0**.
Jums reikia su OpenAI suderinamo teikėjo ir sukonfigūruoto modelio.
Peržiūrėkite [Python kliento pavyzdį](../../../02-client/solution/python/README.md)
įrankių aptikimui ir stdio (standartinei įvesčiai ir išvesčiai).

## Sąranka ir paleidimas

Šiame kataloge:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

macOS arba Linux sistemoje naudokite `source .venv/bin/activate` ir
`[ -e .env ] || cp .env.example .env`. Kopijavimo veiksmas išsaugo esamą
`.env` failą.
Užpildykite `OPENAI_BASE_URL`, `OPENAI_API_KEY`, o `OPENAI_MODEL` faile `.env`.
Naudokite su OpenAI suderinamą galinį tašką, pavyzdžiui, savo Azure OpenAI ištekliaus
`https://<resource>.openai.azure.com/openai/v1/`ir įdiegto modelio pavadinimą.
Niekada neįkelkite į saugyklą `.env` arba nesiųskite teikėjo prisijungimo duomenų MCP serveriui.
Laikykite failą privačiai; užklausos teikėjui gali būti apmokestinamos.
Teikėjas gauna užklausą, įrankių aprašus ir įrankių rezultatus. Naudokite
nejautrius pavyzdžius ir peržiūrėkite teikėjo duomenų tvarkymo politiką.

```powershell
python client.py
```

Peržiūrėkite siūlomą įrankio pavadinimą ir argumentus, tada įveskite `y` kad patvirtintumėte
iškvietimą. Atmetus arba įvesties sąsajai neveikiant interaktyviuoju režimu, veiksmas saugiai nutraukiamas ir įrankis neiškviečiamas. Klientas atspausdina galutinį modelio atsakymą į
. Teisingas `Add 2 to 20`aritmetinis rezultatas yra
, tačiau modelio formuluotė ir elgsena gali skirtis. `22`Klientas paleidžia

naudodamas stdio, aiškiai aptinka šiuolaikinį `server.py` serverį, pateikia modeliui jo įrankių schemas, prieš vykdydamas pasirinktą MCP
įrankį paprašo patvirtinimo, o tada grąžina įrankio rezultatą teikėjui, kad būtų pateiktas galutinis atsakymas.
Nežinomi įrankių pavadinimai ir netaisyklingi JSON argumentai aiškiai atmetami.
Trikčių šalinimas

## Jei trūksta privalomo

kintamojo, patikrinkite, ar `OPENAI_` jis yra šiame `.env` kataloge ir jame yra galinis taškas, API raktas bei įdiegto modelio pavadinimas. Jei
teikėjas atmeta užklausą, patikrinkite šias reikšmes ir diegimo
pasiekiamumą, neatskleisdami rakto.
Ką išmoksite ir patikrinsite

## Modelis pasirenka įrankį, o MCP klientas jį vykdo. Įrankio schema aprašo

jo įvesties parametrus. Išsaugojus pradinį asistento įrankio iškvietimą ir jo
identifikatorių, susiejantį rezultatą su iškvietimu
`tool_call_id` (teikėjo) pokalbyje, modelis gali panaudoti rezultatą, o ne spėlioti.
Paleiskite

bendruosius Python testus [iš](../../../tests/python/README.md) saugyklos šakninio katalogo. Neprisijungęs teikėjo imitatorius siunčia užklausas
per `add(2, 20)` tikrą SDK klientą ir patikrina, kad
rezultatas grąžinamas teikėjui. `22` Tiesioginiam vykdymui debesyje reikalingi teikėjo prisijungimo duomenys ir įdiegtas modelis.
Šaltinio šablonas:

oficialus SDK klientas [Pasitikrinkite, ar supratote](https://py.sdk.modelcontextprotocol.io/client/).

## Kas vykdo modelio pasirinktą įrankį? MCP klientas iškviečia MCP serverį,

tada grąžina rezultatą modeliui.
Santrauka

## Klientas vykdo modelio pasirinktą įrankį ir grąžina jo rezultatą modeliui.

Kas toliau

## Tęskite

naudodami serverį programoje VS Code [naudodami serverį programoje VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->