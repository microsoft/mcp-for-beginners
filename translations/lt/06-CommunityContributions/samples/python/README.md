# Vietinio CSV įnašo pavyzdys

Ši pamoka skirta [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Lygis:** Vidutinis. **Numatoma trukmė:** 45–90 minučių, neįskaitant parengimo ir
priklausomybių atsisiuntimo.

Šis pagal mokymo programą sukurtas serveris naudoja oficialų Python SDK, kad pademonstruotų
naudingą įnašą be duomenų bazės, modelio, API rakto ar tinklo paslaugos.
Jis naudoja `mcp==2.3.0` ir CPython `3.13.17`. Minimali SDK palaikoma Python versija
yra 3.10; kitos vykdymo aplinkos šiam pavyzdžiui nėra iki galo patikrintos.

## Ką darysite

Paleisite klientą, kuris paleidžia vietinį serverį, aptinka jo įrankį ir paprašo jo
apibendrinti, filtruoti ir konvertuoti CSV (kableliais atskirtų reikšmių) tekstą. Tada pakeisite
kliento filtrą ir numatysite rezultatą. Reikės pagrindinių Python, JSON,
terminalo ir MCP įrankių iškvietimo žinių iš
[bendruomenės pamokos](../../README.md).

Reikės vietinės šios saugyklos kopijos, CPython `3.13.17`, terminalo
ir tinklo prieigos prisegtiesiems paketams įdiegti. Paskyros ar API rakto
nereikia. Naudokite sintetinius duomenis: neįtraukite asmeninių ar konfidencialių CSV duomenų į
pavyzdinį kodą, viešas problemas ar žurnalus.

## Sąranka ir paleidimas

Saugyklos šakniniame kataloge eikite į pavyzdžio katalogą ir sukurkite izoliuotą
Python aplinką. Paketams įdiegti reikalinga tinklo prieiga; pavyzdžiui paleisti
nereikia.

Windows PowerShell aplinkoje, kai pasirinktas CPython yra `PATH`:

```powershell
Set-Location 06-CommunityContributions\samples\python
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe client.py
```

macOS arba Linux:

```bash
cd 06-CommunityContributions/samples/python
python3.13 --version
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements-test.txt
.venv/bin/python -m pytest -q
.venv/bin/python client.py
```

Prieš tęsdami patikrinkite versijos išvestį. Testai ir klientas buvo paleisti
Linux sistemoje su CPython `3.13.17`. Tikslūs naujos virtualios aplinkos kūrimo veiksmai ir
CPython `3.13.17` macOS ir Windows aplinkose yra **NEPATIKRINTI** nes jie nebuvo
paleisti. Windows aplinkoje su CPython `3.13.14`kartais pasitaikė aptikimo ir
išjungimo skirtųjų laikų viršijimų; tai nebūtinai reiškia sąrankos klaidą.
Jei norite tik vykdymo, įdiekite `requirements.txt` vietoj to; testavimo komandai
reikia `requirements-test.txt`.

Klientas paleidžia `csv_server.py` naudodamas tą patį interpretatorių, siunčia tikrą
`server/discover`, patikrina ir pritaiko jos rezultatą, išvardija įrankį ir iškviečia visas
tris operacijas. Jis prisega modernią versiją; negrįžta prie
senosios inicijavimo rankos paspaudimo. Klaidos perduodamos toliau, o ne išvedamos
kaip sėkmingi rezultatai. Serveris protokolo pranešimus rašo tik į stdout;
SDK diagnostika siunčiama į stderr.

JSON išvestyje yra `protocol: "2026-07-28"`, įrankis pavadinimu
`csv_processor`, santrauka su `rowCount: 2`, filtras, grąžinantis Grace Niujorke
ir du konvertuoti įrašai. `supported_versions` yra tikrasis
serverio paskelbtas sąrašas, o ne užkoduota prielaida, kad jis palaiko
tik vieną versiją.

## Išbandykite kitą filtrą

1. Atidarykite `client.py` teksto redaktoriuje. Raskite `filter_value="York"` ir pakeiskite
   `York` į `London`. Išsaugokite failą.
2. Iš pavyzdžio katalogo vėl paleiskite klientą naudodami tą patį interpretatorių:
   `.\.venv\Scripts\python.exe client.py` PowerShell aplinkoje arba
   `.venv/bin/python client.py` macOS/Linux aplinkoje.
3. Į `results.filter`tikėkitės, kad `filteredRowCount` bus `1` o `data` bus
   Ada Londone, o ne Grace Niujorke. Santraukoje ir
   konvertavime vis dar bus abu įrašai.
4. Pakeiskite `London` atgal į `York` ir išsaugokite. Vėl paleiskite klientą ir testus, kad
   atkurtumėte ir patikrintumėte pradinį pavyzdį.

Kodėl filtras atitiko Londoną? Jis tikrina, ar filtro reikšmė pasitaiko
kaip didžiųjų ir mažųjų raidžių registrui jautri pažodinė poeilutė `city` lauke.

## Trikčių šalinimas

- **Python versija skiriasi arba komanda nerasta:** įdiekite CPython
  `3.13.17` ir įsitikinkite, kad versijuotas interpretatorius yra terminalo PATH kelyje.
  Iš naujo sukurkite virtualią aplinką naudodami tą interpretatorių.
- **Nepavyksta įdiegti paketų:** patikrinkite tinklo prieigą ir dar kartą paleiskite diegimo
  komandą šiame kataloge. Testavimo priklausomybės taip pat įdiegia SDK.
- **`No module named mcp` arba `pytest`:** naudokite virtualios aplinkos Python
  interpretatorių, parodytą aukščiau, ir įdiekite `requirements-test.txt` į tą aplinką.
- **`server/discover` baigiasi skirtasis laikas:** įsitikinkite, kad virtualioje aplinkoje naudojama
  dokumentuota Python versija ir priklausomybės, tada bandykite dar kartą. Klientas laukia
  atsakymo dešimt sekundžių; lėtas serverio paleidimas gali viršyti šią ribą.
- **Klaida dėl CSV antraščių ar eilučių pločio:** pateikite unikalias, netuščias antraštes
  ir vienodą laukų skaičių kiekvienoje eilutėje. Žr. toliau pateiktas ribas.
- **Klientas arba testai neveikia po filtro bandymo:** atkurkite `York` faile
  `client.py`; dokumentuoto kliento testas tikisi pradinio pavyzdžio.

## Įrankio sutartis

Visiems iškvietimams būtinas `csv_data` (CSV tekstas) ir `operation`.

| Operacija | Papildomi argumentai | Struktūrizuotas rezultatas |
| --- | --- | --- |
| `summary` | Nėra | Stulpeliai, skaičiai, pirmosios penkios pavyzdinės eilutės |
| `filter` | `filter_column`, `filter_value` | Skaičiai ir atitinkantys įrašai |
| `convert` | Nėra | `columns`, `rowCount`, visos eilutės iš `data` |

Santraukos laukai yra `columns`, `columnCount`, `rowCount`, ir `sampleRows`.
Filtro laukai yra `originalRowCount`, `filteredRowCount`, ir `data`.

Filtravimas atlieka **pažodinės poeilutės** atitiktį, o ne įprastąją
išraišką. Tuščia filtro reikšmė atitinka visas eilutes. Kitos operacijos filtro argumentai
yra klaidos. Konvertuojant reikšmės išsaugomos kaip eilutės,
įskaitant tokius identifikatorius kaip `"001"`. Tik antraštes turintis CSV yra tinkamas ir grąžina
nulį duomenų eilučių.

Serveris priima daugiausia 16 384 UTF-8 baitus, 100 duomenų eilučių ir 32 stulpelius.
Antraštės turi būti netuščios ir unikalios, o kiekvienas įrašas turi atitikti antraščių
plotį. Palaikomi kableliai ir naujos eilutės kabutėse. Tušti įrašai be laukų
atmetami dėl pločio neatitikimo. Trūkstami įvesties duomenys, nepalaikomos operacijos,
netaisyklingas CSV ir viršytos ribos pateikia matomus įrankio klaidų rezultatus.

Serveris nepriima URL, neatidaro failų, nevertina formulių ir nenustato
skaitinių duomenų tipų. Konvertuojant grąžinami su JSON suderinami įrašai; tai nėra
skaičiuoklės eksportavimas. Tai programos lygmens, o ne transporto lygmens
pranešimo dydžio ar dažnio ribos. Pagrindinė sistema vis tiek turėtų riboti gaunamų pranešimų
skaičių, lygiagretumą ir bendrus proceso išteklius. Šis vietinis pratimas
neparodo nuotolinio HTTP diegimo, autentifikavimo, paskelbimo registre
ar integravimo su pagrindinės sistemos sąsaja.

## Testai

`python -m pytest -q` naudoja įdiegtą oficialų SDK su tikru papildomo proceso
stdio, o ne imituotu transportu. Jie apima aptikimą, sugeneruotą įvesties
schemą, visas tris operacijas, pažodinį filtravimą, kabutėmis pažymėtus laukus, išsaugotas
eilutines reikšmes, tuščius rezultatus, netaisyklingą įvestį, tikslias ribas ir jų
pažeidimus bei dokumentuotą klientą. Neapdoroto protokolo testas patikrina modernią
metainformaciją, pilnus rezultatų vokus ir nepalaikomos versijos atmetimą
nesiųsdamas `initialize`.

Šiems Python šaltinio failams nėra kompiliavimo/kūrimo etapo. Diegimas,
importai, testai ir kliento vykdymas nuo pradžios iki galo yra svarbios vykdomos
patikros; tai nėra supakuoto platinamojo paketo kūrimas.

## Nuorodos

CSV veikimas yra mokymo programos kodas, o ne integruota MCP standartinė biblioteka.
Norėdami susipažinti su čia naudojamomis SDK API, žr.:

- [`README.md`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/README.md):
  `MCPServer`, `@mcp.tool()`, iš tipų išvestas schemas ir oficialų paketo pavadinimą.
- [`src/mcp/server/mcpserver/server.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py):
  įrankių registravimą ir stdio aptarnavimą.
- [`src/mcp/server/mcpserver/exceptions.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/exceptions.py):
  `ToolError` matomoms programos klaidoms.
- [`src/mcp/client/client.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py):
  prisegtą kliento režimą ir tipizuotą aptikimą/sąrašą/iškvietimų rezultatus.
- [`src/mcp/client/session.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py):
  `send_discover` ir `adopt`.

Protokolo nuoroda:
[MCP versijų nustatymas ir suderinamumas](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

## Svarbiausios išvados

Klientas aptinka vietinį įrankį ir iškviečia jį su CSV tekstu. Serveris
grąžina struktūrizuotus rezultatus, išsaugo eilutes ir atmeta netinkamą įvestį.

## Kas toliau

Grįžkite į [bendruomenės pamoką](../../README.md), arba tęskite į
[Ankstyvojo diegimo pamokos](../../../07-LessonsfromEarlyAdoption/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->