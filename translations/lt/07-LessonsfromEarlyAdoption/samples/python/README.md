# Vykdykite iliustracinius scenarijus

Ši vietinė programa demonstruoja klientų aptarnavimo nuorodų paiešką,
sveikatos priežiūros mokymo atvejų paiešką ir finansinius skaičiavimus naudojant
oficialų MCP Python SDK. Visi bandymų duomenys išgalvoti. Ji nekviečia modelio,
nesiunčia užklausos, nepasiekia elektroninio sveikatos įrašo (ESI), nepriima finansinio
sprendimo ir nesinaudoja išorine paslauga.

Ši pamoka skirta [MCP specifikacija 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tai vietinis pratimas, skirtas [Ankstyvosios diegimo pamokos](../../README.md).
Skirkite 10–15 minučių jam paleisti ir peržiūrėti, neskaičiuojant Python diegimo ir
priklausomybių atsisiuntimo.

Ankstesnėje pamokoje paaiškinami stdio, JSON-RPC, schemos ir kiti MCP terminai.
Python kalboje dekoratorius užregistruoja funkciją serveryje, o Pydantic
modelis aprašo ir patvirtina struktūrizuotus duomenis.

## Mokymosi tikslai

- Paleisti klientą ir nustatyti trijų sintetinių įrankių rezultatus.
- Paaiškinti, kodėl gauta užklausa pati savaime neužtikrina žmogaus atliekamos peržiūros.

## Reikalavimai

- Python 3.10 arba naujesnė versija; pavyzdyje naudojamas CPython `3.13.17`.
- `mcp==2.3.0`, prisegtas faile `requirements.txt`.
- `pytest==9.2.0` testams, prisegtas faile `requirements-test.txt`.

SDK ir protokolo versijos yra atskiros.

## Diegimas ir paleidimas

Atidarykite terminalą saugyklos šakniniame kataloge, tada pereikite į pavyzdžio katalogą:

```powershell
cd 07-LessonsfromEarlyAdoption\samples\python
```

„Windows“ sistemoje, naudodami „PowerShell“:

```powershell
python -m venv .venv
$env:PYTHONUNBUFFERED = "1"
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe client.py
.\.venv\Scripts\python.exe -m pytest tests -q
```

„macOS“ arba „Linux“ sistemoje pereikite į `07-LessonsfromEarlyAdoption/samples/python`,
naudokite `python3` aplinkai sukurti, paleiskite `export PYTHONUNBUFFERED=1`, o tada
pakeiskite `.\.venv\Scripts\python.exe` į `./.venv/bin/python`.
Kredencialų nereikia. Klientas paleidžia ir uždaro stdio
antrinį procesą; jis nepalieka veikiančios tinklo paslaugos.

Sėkmingai paleidus klientas pateikia JSON, kuriame, be kitų laukų, yra šios reikšmės:
be kitų laukų:

| Laukas | Tikėtina reikšmė |
| --- | --- |
| `protocol_version` | `"2026-07-28"` |
| `support.article_id` | `"KB-DEMO-001"` |
| `healthcare.case_id` | `"DEMO-001"` |
| `healthcare.synthetic` | `true` |
| `finance.expected_loss_usd` | `"12.00"` |
| `catalog.external_systems` | `[]` |

Testavimo komanda turėtų baigtis nurodydama, kad išlaikytas ne nulinis testų skaičius, ir be
klaidų. Vieno paleidimo metu klientas iškviečia tris įrankius, perskaito išteklių ir gauna
peržiūros užklausą; jis modelio nekviečia.

Paleiskite `server.py` tiesiogiai tik tada, kai prijungiate stdio MCP klientą. Jis laukia
JSON-RPC duomenų per stdin; tai nėra interaktyvi terminalo programa. Niekada nerašykite
diagnostikos duomenų į stdout, nes šiuo srautu perduodami protokolo pranešimai.

## Trikčių šalinimas

- **Python nerandama:** Įdiekite Python ir iš naujo atidarykite terminalą; naudokite
  `python --version` (arba `python3 --version` „macOS“ sistemoje/„Linux“) tai patikrinti.
- **Nepavyksta įdiegti priklausomybės:** Patikrinkite tinklo ryšį ir paketo
  prieinamumą, tada iš naujo vykdykite diegimo komandą pavyzdžio kataloge. requirements failuose
  nurodytos tiesioginės priklausomybės, bet ne visos tranzityviosios.
- **Modulis nerandamas:** Diegimo ir kliento komandas vykdykite naudodami
  virtualiosios aplinkos Python, o ne sistemos interpretatorių.
- **Atrodo, kad serveris laukia:** Sustabdykite tiesiogiai paleistą `server.py` naudodami
  Ctrl+C ir vietoj jo paleiskite `client.py` Serveris tikisi protokolo pranešimų per
  stdin, o ne įvestų komandų.
- **`server/discover` baigiasi skirtasis laikas:** Patikrinkite, ar `PYTHONUNBUFFERED=1` nustatytas
  terminale, ir bandykite klientą dar kartą. Nežinoma, ar tai padės: SDK šio
  kintamojo neperduoda serverio antriniam procesui, o skirtasis laikas baigėsi net
  kai jis nustatytas. Jei problema išlieka, užrašykite visą klaidą, Python versiją
  ir įdiegtų paketų versijas. Neprisegtos tranzityviosios priklausomybės gali skirtis
  skirtinguose diegimuose.
- **Nepavyksta testas arba skiriasi išvestis:** Patikrinkite Python ir įdiegto SDK
  versijas bei perskaitykite pateiktą klaidos pranešimą.

## Įgyvendinimo peržiūra

[server.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/server.py) dekoratoriais registruoja įrankius, išteklių ir užklausą
`MCPServer` . Pydantic modeliai sukuria struktūrizuotų įrankių išvesties schemas.
Python `Literal` tipai apriboja palaikymo ir sveikatos priežiūros įvestis konkrečiomis
reikšmėmis; dešimtainių skaičių eilučių schemos apriboja finansines įvestis. Serveris grąžina
aiškias įrankio klaidas, kai įvestys netinkamos. Įrankių anotacijos aprašo elgseną,
bet nesuteikia ir neužtikrina leidimų.

[client.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/client.py) naudoja pačios aplinkos `sys.executable` antriniam procesui.
Vien tik prisegtas kliento režimas šiame SDK pateikia sintetinį aptikimą,
todėl jis aiškiai siunčia `server/discover`, patvirtina grąžintas versijas,
ir perima tikrąjį rezultatą. Talpykloje esantis aptikimas nelaikomas įrodymu.

[tests/test_scenarios.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) apima abi palaikymo temas,
sveikatos priežiūros atvejį, visas skelbiamas primityvias operacijas, tikslias nuostolių ir apvalinimo
ribas, netinkamus argumentus, trūkstamą išteklių `-32602`, dokumentuotą
klientą, neapdorotus šiuolaikinio rezultato metaduomenis ir nepalaikomos versijos `-32022`.

## Kilmė ir apribojimai

Registracija atitinka oficialų šaltinį:
`modelcontextprotocol/python-sdk@2118f14f8a19bc158d8a1cf90af58d85d187f849`:

- [Įrankio ir ištekliaus pavyzdys](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py).
- [Užklausos pavyzdys](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/prompts/tutorial001.py).
- [Kliento įgyvendinimas](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/client.py).
- [Aptikimo ir perėmimo įgyvendinimas](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/session.py).

Domeno duomenų rinkiniai ir aritmetiniai pavyzdžiai sukurti mokymo tikslais, jie nėra nukopijuoti iš
klientų įgyvendinimų ar klinikinių/finansinių modelių. Išbandytas tik vietinis stdio. HTTP, autentifikavimas, diegimas, modelių maršrutizavimas, atitiktis, išoriniai
serveriai ir vykdymas ne „Windows“ sistemose nebuvo išbandyti. SDK senasis
suderinamumas nėra išjungtas ir šie testai jo neapima.
SDK senasis suderinamumas nėra išjungtas ir šie testai jo neapima.

## Santrauka ir tolesni veiksmai

Grįžkite prie [trijų scenarijų](../../README.md#three-illustrative-scenarios)
ir palyginkite jų aprašus su išvestimi. Pavyzdys gauna sintetinius
duomenis ir peržiūros užklausą; jis neužtikrina patvirtinimo ir nekviečia modelio. Tada
atlikite žinių patikrinimą ankstesnėje pamokoje.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->