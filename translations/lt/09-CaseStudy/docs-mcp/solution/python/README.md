# Dokumentacijos paieška ir mokymosi planai naudojant MCP

Naudokite oficialų MCP Python SDK dokumentacijai ieškoti ir sudaryti
savaitėmis suskirstytą mokymosi planą. Abu komandinės eilutės scenarijai pagal numatytuosius nustatymus veikia su tikru vietiniu
MCP serveriu – po įdiegimo nereikia nei prisijungimo duomenų, nei tinklo prieigos.
Tie patys klientai palaiko nuotolinius Streamable HTTP galinius punktus.

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Šis sprendimas palaiko [dokumentacijos naudojimo atvejį](../../README.md), tai
vidutinio sudėtingumo užduotis, kuriai, neskaičiuojant paruošimo, reikia 45–90 minučių. Pirmiausia užbaikite
įvadą į [klientą](../../../../03-GettingStarted/02-client/README.md)
. Klientas pateikia paieškos užklausą, o vietinis serveris pateikia nedidelį
atrinktų nuorodų rinkinį. Toliau pateiktame aprašyme prie vietinio serverio jungiamasi
per Streamable HTTP, naudojant `--server`. Jei nėra `--server` (arba yra
`--server demo`), klientas paleidžia vietinį serverį ir bendrauja per
standartinę įvestį ir išvestį (stdio) vietoj to.

## Būtinosios sąlygos ir diegimas

Naudokite Python 3.10 arba naujesnę versiją. Šis pavyzdys išbandytas su Python 3.13.17 ir
`mcp==2.3.0`. Šiame kataloge atlikite šiuos veiksmus:

```shell
python -m venv .venv
```

Aktyvinkite aplinką:

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

```bash
# macOS or Linux
source .venv/bin/activate
```

```shell
python -m pip install -r requirements.txt
python -m pip check
```

Azure OpenAI modelio, Azure prisijungimo duomenų ar mokamos diegimo aplinkos nereikia.

## Paleiskite neprisijungus veikiantį serverį

Šiame kataloge aktyvinkite terminalą ir paleiskite demonstracinę versiją per loopback sąsają:

```shell
python -c "from demo_server import server; server.run(transport='streamable-http', host='127.0.0.1', port=8000)"
```

Palikite jį veikti atlikdami užduotis, o toliau pateiktas kliento komandas vykdykite
antrame aktyvintame terminale tame pačiame kataloge. Baigę sustabdykite serverį paspausdami Ctrl+C.
Loopback priima ryšius tik iš jūsų kompiuterio; ši demonstracinė versija
neturi autentifikavimo ir nėra skirta naudoti produkcinėje aplinkoje.

## 1 scenarijus: dokumentacijos paieška

Atlikite interaktyvią paiešką:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp
```

Įveskite `Azure Functions`, `Key Vault`arba `MCP`; norėdami sustabdyti, įveskite `exit` arba `quit` .
Norėdami pateikti vieną atkuriamą užklausą:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

Serveris `demo_server.py` pateikia įrankį `microsoft_docs_search` naudodamas
`MCPServer`. Jis ieško nedideliame atrinktų nuorodų rinkinyje ir pažymi
kiekvieną atsakymą `OFFLINE DEMO`; jis neapsimeta gaunantis tiesioginį Learn turinį.
Jei atitinkančios temos nėra, aiškiai parodomas pranešimas „Vietinių nuorodų, atitinkančių užklausą, nėra“.
Vykdydami vienos užklausos komandą tikėkitės `MCP 2026-07-28: server discovery verified.`
ir rezultato, `OFFLINE DEMO` kuriame pateikiamas Azure Functions apžvalgos URL.

## 2 scenarijus: mokymosi plano sudarymas

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

Nenurodykite argumentų, jei norite interaktyviai įvesti temą ir trukmę. Trukmė
ribojama nuo 1 iki 12 savaičių, kad būtų apribotos nuotolinės užklausos. Klientas ieško
pagrindų pirmąją savaitę, mokomųjų vadovų tarpinėmis savaitėmis ir projekto/apžvalgos
paskutinę savaitę. Vienos savaitės planas pradedamas nuo pagrindų.

Išvestyje pateikiamas atskiras skyrius kiekvienai savaitei ir įrankio dokumentacijos turinys,
įskaitant šaltinių URL. Tai deterministinis paieška pagrįstas planas, **o ne**
LLM sugeneruotas atsakymas ar patvirtinta sertifikavimo programa. Rezultatai gali kartotis
keliose savaitėse; neprisijungus veikianti demonstracinė versija sąmoningai turi tik kelias nuorodas. Peržiūrėkite
šaltinius ir pritaikykite užduotis savo mokymosi tikslams.
Vykdydami pirmiau pateiktą komandą patikrinkite, ar yra `# Study plan: Azure Functions` ir skyriai nuo
`## Week 1` iki `## Week 4`. Nulinės savaitės reikšmė atmetama dar prieš prisijungiant.

## Trikčių šalinimas

- **`No module named mcp`:** Aktyvinkite virtualiąją aplinką ir pakartokite pirmiau pateiktas
  diegimo komandas, naudodami tą patį `python` vykdomąjį failą.
- **PowerShell blokuoja aktyvinimą:** Tiesiogiai paleiskite virtualiosios aplinkos
  interpretatorių naudodami `-m pip` diegimui ir pirmiau pateiktoms serverio bei kliento komandoms, pakeisdami
  į `python` . `.\.venv\Scripts\python.exe`.
- **Nėra atitinkančių vietinių nuorodų:** Pabandykite `Azure Functions`, `Key Vault`arba `MCP`.
  Neprisijungus veikianti demonstracinė versija neieško bet kokių temų.
- **Nepavyksta aptikti nuotolinio serverio:** Patikrinkite URL ir teikėjo palaikomą versiją.
  Naudokite `--legacy-server` tik sąmoningai jungdamiesi prie senesnio galinio punkto; tai ne
  įrodo dabartinio protokolo palaikymą.
- **Paieškos įrankio nėra:** Patikrinkite, ar pasirinktas serveris pateikia
  `microsoft_docs_search`; ne kiekvienas MCP serveris turi šį įrankį.
- **Vietinio stdio aptikimo užklausa baigiasi skirtuoju laiku:** Windows sistemoje su Python 3.13.14 ir
  `mcp==2.3.0`numatytoji demonstracinė versija baigėsi skirtuoju laiku vykdant `server/discover` vienoje
  aplinkoje. Nustačius `$env:PYTHONUNBUFFERED = "1"` PowerShell aplinkoje,
  toje aplinkoje pavyko įvykdyti kai kuriuos stdio iškvietimus, tačiau ne visų
  skirtojo laiko pabaigų išvengta. Jei iškvietimas vis tiek nepavyksta, naudokite [loopback HTTP serverį](#start-the-offline-server) vietoj to
  . Kitoje konfigūracijoje rezultatai gali skirtis.

## Šiuolaikiniai nuotoliniai serveriai

Pasirinkite savo šiuolaikinį galinį punktą naudodami `--server`:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "MCP"
```

Pirmiau pateiktas [neprisijungus veikiantis serveris](#start-the-offline-server) yra vienas iš pavyzdžių. Palikite jį
pririštą prie loopback sąsajos; jis neturi autentifikavimo.

Klientas aiškiai naudoja **MCP 2026-07-28** . Jis perduoda `server/discover`,
patikrina serverio `supportedVersions`, priima tą rezultatą, pateikia įrankių sąrašą ir
tada iškviečia `microsoft_docs_search`. Vien SDK datos režimo pakanka aptikimui pradėti
vietoje, todėl aiškus `send_discover` pasirinkimas yra svarbus tikrinant serverį.
Šiuolaikinio `initialize` rankos paspaudimo nėra. SDK pateikia kiekvienos užklausos metaduomenis
ir HTTP maršrutizavimo antraštes, įskaitant `Mcp-Method` ir `Mcp-Name` įrankių iškvietimams.

Atmetus aptikimo užklausą, procesas baigiasi nulinio nelygiu išėjimo kodu. Klientas
automatiškai negrįžta prie senesnės versijos. Nelaikoma, kad tekstinis turinys yra JSON; vien struktūros
rezultatai serializuojami, o įrankio klaidos, tušti rezultatai ir nepalaikomas ne tekstinis
turinys aiškiai pateikiami kaip nesėkmės, o ne kaip sėkmingas mokymosi planas.

## Microsoft Learn: aiškus sąveikumas su senąja versija

2026 m. **gruodžio 3 d.**, tikra SDK užklausa į
`https://learn.microsoft.com/api/mcp` grąžino
`Method 'server/discover' is not available.` tiesioginę paiešką ir dviejų savaičių planą
pavyko gauti tik aiškiai pasirinkus sąveikumą su senąja versija ir susitarus dėl **2025-06-18**.
. Tai neįrodo, kad išorinė paslauga palaiko MCP 2026-07-28.

Gruodžio 5 d. [protokolo stebėjimai](../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
išlaiko šiuolaikinio aptikimo klaidą ir atskirą senosios versijos rankos paspaudimo/katalogo
sąrašą. Vėl buvo aptikta 2025-06-18 versija, neiškviečiant jokio įrankio. Šie datuoti
įrašai papildo gruodžio 3 d. stebėjimą, bet jo nepakeičia.

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions best practices"
python scenario2.py --server https://learn.microsoft.com/api/mcp --legacy-server --topic "Azure Functions" --weeks 2
```

Tai tik tinklo skaitymo užklausos. `--legacy-server` į stderr išveda faktiškai suderintą
versiją ir reikalauja aiškiai pasirinkti galinį punktą. Naudokite jį tik tada, kai
ketinate išbandyti senesnį išorinį serverį, o ne patvirtinti šiuolaikinės versijos palaikymą.
Teikėjui atnaujinus versiją, pašalinkite vėliavėlę ir dar kartą atlikite griežtą aptikimo patikrą.
Šioms Learn užklausoms nereikia nei API rakto, nei Azure paskyros.

## Atkuriamas tikrinimas neprisijungus

Įdiekite šio pavyzdžio reikalavimus ir vykdykite toliau pateiktą komandą iš saugyklos šakninio katalogo:

```shell
python -m unittest discover -s 09-CaseStudy/docs-mcp/solution/python -p "test_*.py" -v
python -m compileall -q 09-CaseStudy/docs-mcp/solution/python
```

Testai paleidžia tikrus `MCPServer` egzempliorius, naudoja įdiegtą `Client`ir
įterpia tik dokumentacijos teikėjo išvestį. HTTP testai tikrina per loopback faktiškai siunčiamas užklausas: aptikimą, įrankių sąrašo pateikimą,
kvietimus per/versijos metaduomenis,
`Mcp-Method`, `Mcp-Name`taip pat iniciavimo rankos paspaudimo ir sesijos antraštės nebuvimą.
Taip pat išbandomi CLI antriniai procesai, numatytoji stdio sąsaja, savaitinis turinys,
įvesties apribojimai ir klaidų perdavimas. Testai nesijungia prie debesijos paslaugų.

Neprisijungus vykdomi testai nepatvirtina, kad VS Code, autentifikuoti teikėjai ar
trečiųjų šalių debesijos diegimai palaiko tikslinę versiją.

## 3 scenarijus: dokumentacija redaktoriuje

Norėdami nustatyti Copilot savuoju būdu, žr. `mcpServers` pavyzdį, pateiktą
[naudojimo redaktoriuje vadove](../scenario3/README.md). Pridedamas
[konfigūracijos failas](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) naudoja redaktoriaus valdomą `servers`
formatą tik suderinamumui su esama Local aplinka; nenaudokite jo kaip savosios
darbo srities šakninio katalogo `.mcp.json`. VS Code pasirūpina savo protokolo suderinamumu, todėl
vien konfigūracija nepatvirtina tikslinės versijos palaikymo.

## Šaltiniai

- [Oficialus Python SDK, v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Kliento realizacija](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py)
- [Sesijos aptikimo realizacija](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py)
- [MCP 2026-07-28 versijavimas](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Microsoft Learn MCP serveris](https://github.com/MicrosoftDocs/mcp)

## Kas toliau

Grįžkite į [atvejo analizę](../../README.md#check-your-understanding) ir palyginkite
vietinę bei nuotolinę paiešką arba išbandykite pasirenkamą [VS Code šaką](../scenario3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->