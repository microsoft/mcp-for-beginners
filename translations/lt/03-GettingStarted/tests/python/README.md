# Patikrinkite 03 modulio Python pavyzdžius

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Naudokite CPython **3.13.17** ir MCP Python SDK **2.3.0**.

## Ką išmoksite

Naudokite šią pasirenkamą tarpinio lygio nuorodą kartu su
[Testavimu ir derinimu](../../08-testing/README.md).
Ši veikla įskaičiuota į tos pamokos 45–90 minučių trukmę, neįskaitant paruošimo.
Paleisite Python pavyzdžių patikras ir atskirsite tikrą MCP srautą nuo
imituojamų teikėjo atsakymų.

## Būtinosios sąlygos

Užbaikite [Pirmojo Python serverio kūrimo pamoką](../../01-first-server/solution/python/README.md)
ir perskaitykite [02 modulį](../../../02-Security/README.md) prieš autorizavimo
pavyzdžius. Jei norite prisiminti, kaip veikia klientai, įrankiai ir transportai, žr.
[Pagrindinės sąvokos](../../../01-CoreConcepts/README.md). Pradėkite saugyklos
šakniniame kataloge, aktyvinę pirmojo serverio pamokos virtualiąją aplinką. Vykdykite
`python --version` ir patikrinkite interpretatorių.

## Kaip veikia patikros

A *testinis objektas* paruošia testą ir po jo sutvarko aplinką. Šie testiniai objektai paleidžia
serverius vietiniame kompiuteryje ir sugeneruoja laikinus pasirašymo raktus. Modelio
teikėjas imituojamas, o užklausos į MCP serverius yra tikros. Jums nereikia
debesijos paskyros ar prieigos rakto.

## Paleiskite testų rinkinį

### 1 veiksmas. Įdiekite testavimo paketus

Aktyvioje aplinkoje vykdykite:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
```

### 2 veiksmas. Paleiskite abiejų rinkinių testus

Perduokite pytest abiejų katalogų kelius, kad patikrintumėte pavyzdžius ir skaičiuotuvą:

```powershell
python -m pytest -q `
  -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning `
  03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

Sėkmingo vykdymo pabaigoje pytest parodo `passed` skaičių, o nesėkmių nebūna. Jei
pytest negali importuoti paketo, naudokite `python -m pip --version` ir patikrinkite
aplinką prieš pakartodami 1 veiksmą. Jei testas nepavyksta, dar kartą vykdykite 2 veiksmą su
`-x` kad būtų sustota po pirmosios nesėkmės ir parodytas jos pavadinimas.

## Pavyzdžių šakninių katalogų aprėptis

Visi toliau nurodyti keliai yra santykiniai nuo `03-GettingStarted`. Daugiau apie žetonų terminiją
(JWT ir viešuosius raktus, kuriais jis tikrinamas), žr.
[Paprastasis autentifikavimas](../../11-simple-auth/README.md).
MRTR reiškia [kelių ciklų užklausą][mrtr]:
serveris gali paprašyti kliento papildomos informacijos.

[mrtr]: ../../../05-AdvancedTopics/mcp-protocol-features/README.md

| Pavyzdžio šakninis katalogas | Aprėptis |
| --- | --- |
| `01-first-server/solution/python` | Aptikimas, abu įrankiai ir šablonas |
| `02-client/solution/python` | Klientas paleidžiamas ne iš savo katalogo; pasirenkama kodo paieška per stdio |
| `03-llm-client/solution/python` | Įrankio rezultatas grąžinamas imituojamam modeliui |
| `05-stdio-server/solution/python` | Keturi įrankiai ir netinkami argumentai |
| `06-http-streaming/solution/python` | Eigos pranešimai, maršrutizavimas ir HTTP antraštės |
| `10-advanced/code/python` | Įrankių aprašai, tikrinimas ir klientas |
| `11-simple-auth/code/basic/python` | Žetono tikrinimas ir `mcp:read` |
| `11-simple-auth/code/jwt-lab/python` | Žetono pasirašymas; MCP serverio nėra |
| `11-simple-auth/solution/python` | Žetono tikrinimas ir `Admin.Write` |
| `16-foundry-toolbox/python` | Nešiklio antraštė, įrankių sąrašas ir patvirtinimo metaduomenys, tikrinami su vietiniu pakaitalu; Azure nenaudojama |
| `samples/python` | Skaičiuotuvo įrankiai, dalyba iš nulio ir klientas |

Kai kuriuose pavyzdžiuose naudojamos bendros pagalbinės funkcijos: abiejuose autentifikavimo pavyzdžiuose naudojami tie patys
žetonų tikrinimai.
2 veiksme paleiskite abu kelius, kad išbandytumėte ir bendrą kodą, ir
skaičiuotuvą. Testų rinkinys taip pat sukompiliuoja pasirinktų pamokų Python fragmentus
ir neprisijungus paleidžia testavimo pavyzdį bei Toolkit skaičiuotuvą.

## Protokolo ir saugos patikros

Aptikimo metu serverio klausiama, ką jis palaiko. Klientai įrašo `mode="2026-07-28"`,
siunčia tikrą `server/discover` su
`client.session.send_discover("2026-07-28")`ir patikrina `DiscoverResult`, tada
jį naudoja. Šiame SDK `session.discover()` vienas grąžina sintetinį
rezultatą, kurį įdiegia prisegimo režimas. Automatinis grįžimas prie senosios versijos ir
sintetinis rezultatas neįrodo, kad palaikoma šiuolaikinė versija.
Kiti testai tiesiogiai tikrina pranešimus. Jie patikrina rezultato tipą,
ar rezultatus galima naudoti pakartotinai, ar pasikartojantys įrankių sąrašai išlieka ta pačia
tvarka ir ar nepalaikoma versija grąžina `-32022`.
Testai išbando įrankius, išteklius ir išteklių šablonus. Šie
serveriai nepalaiko raginimų.

HTTP patikroms reikia POST užklausų su sutampančiais versijos/metodo/ir pavadinimo metaduomenimis, be
senosios inicializacijos, seanso antraščių ar atskiro GET srauto.
Autorizavimo testai atskiria trūkstamus arba negaliojančius kredencialus (401)
nuo kredencialų, nesuteikiančių teisės atlikti operacijos (403). Taip pat
tikrinami parašai, galiojimo laikas, žetono išdavėjas ir numatytas gavėjas.
MRTR testuose naudojamas [`mrtr_fixture.py`](../../../../../03-GettingStarted/tests/python/mrtr_fixture.py), tik testavimui skirtas
užklausų serveris vietoj pašalintų Sampling pavyzdžių. Testai apima
tikrus stdio ir HTTP iškvietimus, patvirtinimo/atmetimą/atšaukimą, klastojimą, galiojimo pabaigą,
pakeistus argumentus, tęsinio atmetimą tarp įrankių ir iškvietėjų bei
identiškos užklausos pakartojimą. Autentifikuoto subjekto teste ir toliau naudojamas tikras JWT
tikrintuvas iš autentifikavimo sprendimo.

## Apribojimai

Testų rinkinys netikrina tikro modelio teikėjo, prisijungimo ar diegimo.
Testinis objektas saugo įrašus atmintyje; paleidus iš naujo, duomenys prarandami.
Užantspauduota būsena neapsaugo nuo to, kad pakartojus identišką užklausą būtų sukurtas dar vienas
įrašas. Gamybinėje aplinkoje pakeitimams reikia patvarių, su iškvietėju susietų idempotentiškumo mechanizmų ir
kiekvienos operacijos autorizavimo. Šis testinis objektas nėra diegimo pavyzdys.

Papildoma informacija: [oficialus SDK testavimo vadovas](https://py.sdk.modelcontextprotocol.io/get-started/testing/),
[MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/),
ir [autorizavimas](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Pasitikrinkite, ką išmokote

Jei modelio kliento testas pavyksta, kokį kelią jis patikrino? Imituojamas modelis
gali paprašyti įrankio ir gauti jo rezultatą per tikrą MCP klientą ir
serverį. Jis netikrino jūsų veikiančios teikėjo paskyros.

## Santrauka ir kitas žingsnis

Vietinėmis patikromis galite išbandyti įrankius, transportus ir autorizavimą
n siunčiant duomenų teikėjui. Grįžkite į
[Testavimą ir derinimą](../../08-testing/README.md) ir susikurkite savo patikrą.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->