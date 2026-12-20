# Pirmasis MCP serveris Python kalba

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sukurkite vietinį serverį, kuris teikia aritmetikos įrankius ir pasisveikinimo išteklių.
Serveris naudoja standartinę įvestį ir išvestį (stdio) kad galėtų keistis struktūrizuotais
JSON-RPC pranešimais su klientu.

## Ko išmoksite

Paleisti stdio serverį ir prijungti klientą prie jo įrankių bei ištekliaus.

## Būtinosios sąlygos

Naudokite CPython **3.13.17** ir oficialų Python SDK **mcp==2.3.0**.

## Sąranka ir paleidimas

Šiame kataloge sukurkite ir aktyvinkite virtualiąją aplinką:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

macOS arba Linux sistemoje aktyvinkite naudodami `source .venv/bin/activate` vietoj to.
Serveris laukia JSON-RPC pranešimų per stdin; tuščias terminalas yra įprastas reiškinys.
Paspauskite Ctrl+C, kad jį sustabdytumėte. Norėdami išbandyti pavyzdinį klientą, atidarykite antrą terminalą,
aktyvinkite tą pačią virtualiąją aplinką ir paleiskite iš šio katalogo:

```sh
python ../../../02-client/client_example_python.py
```

Klientas paleidžia atskirą serverį, jį aptinka, iškviečia `add` ir `subtract`,
bei nuskaito `greeting://World`. Išvestyje pateikiami rezultatai `8` ir `6` bei
pasisveikinimas `Hello, World!`. Serverio kelią jis nustato nepriklausomai nuo jūsų
dabartinio katalogo. Baigę darbą, pirmąjį serverį sustabdykite atskirai.

## Ko išmokote

`MCPServer` išveda įrankių schemas iš tipų užuominų ir užregistruoja dinaminį
ištekliaus šabloną. Schema aprašo numatomas įrankio įvestis; ištekliaus
šablone yra kintamasis, pavyzdžiui, `{name}` iš `greeting://{name}`. Tipo
užuomina, tokia kaip `a: int`, deklaruoja numatomą Python reikšmės tipą. SDK pasirūpina
aptikimu, užklausos metaduomenimis (informacija, pateikiama kartu su užklausa)ir klaidomis.
Nereikia nei pasirinktinio protokolo srauto adapterio, nei pradinio ryšio užmezgimo.

Iš saugyklos šakninio katalogo vadovaukitės
[bendromis Python testavimo instrukcijomis](../../../tests/python/README.md).
Jos tikrina tikrąjį stdio serverį, abu įrankius, ištekliaus šabloną,
netinkamus argumentus, deterministinius sąrašus, podėlio užuominas ir nepalaikomas versijas.

Kodo šablonas: [oficialiojo SDK pirmieji žingsniai](https://py.sdk.modelcontextprotocol.io/get-started/first-steps/).

## Trikčių šalinimas

Jei klientas negali importuoti `mcp`, aktyvinkite aplinką, kurioje įdiegėte
priklausomybes. Jei atrodo, kad serveris neveikia, tai normalu, kol klientas
per stdio nesiunčia užklausos.

## Pasitikrinkite, ar supratote

Ar pavyzdiniam klientui reikia serverio, kurį paleidote pirmajame terminale?
Ne. Jis paleidžia atskirą serverio procesą.

## Santrauka

Serveris per stdio teikia aritmetikos įrankius ir pasisveikinimo išteklių.

## Kas toliau

Tęskite su [savo pirmuoju klientu](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->