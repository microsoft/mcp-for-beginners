# Python skaičiuotuvo MCP pavyzdys

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Naudokite CPython **3.13.17** ir **mcp==2.3.0**.

Šis pasirenkamas pavyzdys papildo [pirmojo serverio pamoką](../../01-first-server/README.md).
Jame pateikiami keturi aritmetiniai įrankiai per vietinį stdio ryšį; jam nereikia
AI paslaugos ar API rakto.

## Ko išmoksite

Paleiskite vietinį skaičiuotuvą ir išsiaiškinkite, kaip jis praneša apie negaliojančią dalybą.

## Būtinosios sąlygos

Peržiūrėkite pirmiau pateiktą pirmojo serverio pamoką ir naudokite CPython 3.13.17 su MCP
Python SDK.

## Paruošimas ir paleidimas

Šiame kataloge vykdykite:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python mcp_calculator_server.py
```

macOS arba Linux sistemoje aktyvinkite naudodami `source .venv/bin/activate`.
Serveris laukia JSON-RPC pranešimų per stdin. Sukonfigūruokite šiuolaikinį MCP pagrindinį procesą naudodami
šios aplinkos Python vykdomąjį failą ir absoliutų scenarijaus kelią.
Normalu, kad procesas laukia kliento, o ne rodo tinklalapį.
Paspauskite Ctrl+C, kad jį sustabdytumėte.

## Ko išmoksite ir ką patikrinsite

SDK sugeneruoja schemas šiems įrankiams `add`, `subtract`, `multiply`, ir `divide`.
Kiekviena schema aprašo numatomus įrankio įvesties duomenis. Stdio reiškia, kad klientas ir
serveris bendrauja per standartinę įvestį ir išvestį.
Dalyba iš nulio pateikia `isError: true`; tai nėra sėkmę imituojanti eilutė.
Pavyzdyje naudojami SDK integruoti aptikimo mechanizmai ir metaduomenys, o ne pasirinktinės srauto
apvalkalo priemonės, kurios įterpia versijas arba perrašo klaidų atsakymus.

Iš saugyklos šakninio katalogo:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
python -m pytest -q 03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

Daugiau informacijos rasite [bendroje testų matricoje](../../tests/python/README.md) apie protokolo lygmens aprėptį
ir apribojimus. `test_calculator.py` taip pat veikia atskirai, naudojant pytest.

## Trikčių šalinimas

Jei Python nepavyksta importuoti `mcp`, aktyvinkite virtualiąją aplinką ir įdiekite
`requirements.txt` iš šio pavyzdžio katalogo. Jei `pytest` trūksta, įdiekite
pirmiau nurodytas testavimo priklausomybes. Pagrindinė programa turėtų paleisti serverį kaip stdio
antrinį procesą, o ne jungtis prie HTTP prievado.

Šaltinio pavyzdys: [oficialūs SDK įrankiai](https://py.sdk.modelcontextprotocol.io/servers/tools/).

## Pasitikrinkite, ką išmokote

Kas nutinka, kai daliklis lygus nuliui? Įrankis pateikia klaidos rezultatą.

## Santrauka

Vietinis serveris pateikia keturis aritmetinius įrankius ir atmeta dalybą iš nulio.

## Kas toliau

Tęskite mokydamiesi kurti [pirmąjį klientą](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->