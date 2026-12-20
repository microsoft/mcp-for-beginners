# Pasirenkamas pratimas: vietinė kodo paieška per stdio

Šioje pamokoje naudojama [MCP specifikacija 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Naudokite CPython **3.13.17** ir **mcp==2.3.0**, kaip nurodyta
[Python kliento sąrankos instrukcijose](../README.md). Taip pat reikės Git.

Sukurkite laikiną „Git“ saugyklą, aiškiai ją pasirinkite ir naudokite MCP
klientą vietiniam paieškos įrankiui aptikti ir iškviesti. Debesijos paskyros nereikia.
Įdiegus nurodytą priklausomybę, pratimui nereikia tinklo prieigos.

## Paruoškite laikiną saugyklą

Šiame kataloge pasirinkite **naują, tuščią** aplanką. Šiuose pavyzdžiuose sukuriamas
aplankas pavadinimu `lookup-fixture` jūsų sistemos laikinajame kataloge ir nukopijuojamas
tik kartu pateiktas pavyzdys. Jei šis kelias jau naudojamas, pasirinkite kitą.

PowerShell:

```powershell
$env:LOOKUP_REPO = Join-Path $env:TEMP "lookup-fixture"
New-Item -ItemType Directory -Path $env:LOOKUP_REPO -ErrorAction Stop
git init $env:LOOKUP_REPO
Copy-Item fixture\example.py $env:LOOKUP_REPO
python client.py
```

macOS arba Linux:

```bash
export LOOKUP_REPO="$(mktemp -d)"
git init "$LOOKUP_REPO"
cp fixture/example.py "$LOOKUP_REPO/"
python client.py
```

Klientas paleidžia `server.py` pasirinktame kataloge ir siunčia tikrą
`server/discover`, išvardija `find_symbol`, o tada iškviečia jį su `parse_config`.
Rezultate nurodoma jo apibrėžtis 1 eilutėje ir iškvietimas 6 eilutėje, esančiame
`load_config`Pabandykite redaguoti laikiną `example.py` ir iš naujo paleisti klientą.
Baigę pašalinkite tik savo sukurtą laikiną aplanką.

## Supraskite ribas

- Aplanko pasirinkimas nėra smėliadėžė. Serverio procesas turi tokias operacinės
  sistemos teises kaip jį paleidęs naudotojas. Naudokite laikiną aplanką,
  prieš paleisdami patikrinkite bet kurį serverį ir, jei reikia, taikykite OS lygmens izoliavimą.
- Šis pavyzdys skaito tik `example.py` ir nesukuria indekso ar podėlio.
  Kiti vietiniai kodo paieškos serveriai gali rašyti indeksus arba podėlius. `git init`
  pats įrašo `.git` katalogą.
- Šis klientas neprisijungia prie modelio. Prie modelio prijungtas klientas gali siųsti
  grąžintas šaltinio kodo eilutes savo paslaugos teikėjui. Prieš
  įjungdami tokią integraciją, peržiūrėkite duomenis ir teises; nesiųskite paslapčių.
- Įrankis analizuoja Python sintaksę nevykdydamas failo. Jis pateikia tiesioginius
  vardų iškvietimus, o ne išsamų ar patikrintą iškvietimų grafą: slapyvardžiams, metodams,
  dinaminiams iškvietimams, importams ir vykdymo aplinkos veikimui reikia atskiros analizės.
  Iškvietimai funkcijų dekoratoriuose ir numatytosiose reikšmėse priskiriami jas apgaubiančiai
  funkcijai arba modulio sričiai, jei tokios funkcijos nėra. Nuskaitoma ne daugiau kaip 64 KiB,
  o simbolinės nuorodos atmetamos `example.py`.

Paleiskite [bendrus 03 modulio Python testus](../../../../tests/python/README.md)
ir patikrinkite aptikimą, iškvietimus bei klaidų apdorojimą. Kaip bendruomenės pavyzdys,
[Sem](https://github.com/Ataraxy-Labs/sem) yra atvirojo kodo kodo paieškos
serveris, taikantis panašias idėjas tikroms saugykloms. Šiam pratimui jis nėra būtinas ir
šis pratimas jo nerekomenduoja.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->