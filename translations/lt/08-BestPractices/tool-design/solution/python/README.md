# Įrankių kūrimas naudojant Python

> Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sukurkite užsakymų valdymo sistemą, kurios įrankius modelis gali pasirinkti, o klientas gali
patikrinti prieš jais pasitikėdamas. Pirmiausia perskaitykite [pamokos apžvalgą](../../README.md) .

## Būtinosios sąlygos ir sąranka

Naudokite Python 3.13.17. Šiame kataloge:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS/Linux aplinkoje aktyvinkite naudodami `source .venv/bin/activate` vietoj to.
`requirements.txt` fiksuoja MCP SDK 2.3.0 versiją, taip pat Pydantic ir `jsonschema`
versijas, kurias jis parenka, kad sugeneruotos schemos ir maišos, esančios
`tool_pins.json` , išliktų stabilios.

## Vykdymas

```powershell
python -W error demo.py
python pin_tools.py --check
```

demonstracinė programa prisijungia prie `server.py` ir `untrusted_server.py` proceso viduje, tada išveda
JSON ataskaitą. Palyginkite ją su [tikėtina išvestimi](../../README.md#run-the-lab).
Versijų patikra išveda `All 4 tool definitions match their pins.` ir baigia darbą su
kodu 0. Ji baigia darbą su kodu 1, jei pasikeitė bet kurio įrankio apibrėžtis arba įrankių tvarka.

Norėdami paleisti užsakymų valdymo sistemą per stdio, pavyzdžiui, naudodami MCP Inspector, vykdykite:

```powershell
python server.py
```

Jei tyčia pakeičiate įrankio pavadinimą, antraštę, aprašą, schemas ar anotacijas
peržiūrėkite naują apibrėžtį, tada paleiskite `python pin_tools.py` kad perrašytumėte
`tool_pins.json`.

## Patikrinkite

```powershell
python -W error -m unittest -v test_tool_design
```

Tikėkitės 37 sėkmingų testų. Dauguma tiesiogiai prisijungia prie proceso viduje veikiančio serverio. Vienas
paleidžia `server.py` du kartus kaip stdio antrinį procesą, kad patikrintų, ar įrankių sąrašas yra
toks pats po paleidimo iš naujo. Tinklo testas blokuoja DNS užklausas, ne loopback
lizdų jungtis ir URL užklausas, tikrindamas nuotolines `$ref` reikšmes.

Jei turite `pytest` įdiegtą, jis vykdo tą patį testų rinkinį:

```powershell
python -m pytest -q test_tool_design.py
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->