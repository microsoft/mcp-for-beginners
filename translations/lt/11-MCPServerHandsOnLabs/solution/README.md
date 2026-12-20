# Mažmeninės prekybos duomenų bazės ir paieškos sprendimas

Ši pamoka skirta [MCP specifikacija 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naudokite **CPython 3.13.17**, **mcp 2.3.0**, ir pasirinktinai **Inspector 2.18.0**.
Tai bendra paleidžiama programa, skirta
[visoms 13 modulio 11 laboratorinių darbų užduočių](../README.md). Pradėkite nuo
[įvado](../00-Introduction/README.md), tada naudokite šį vadovą sąrankai.
Kiekvienas laboratorinis darbas trunka 45–90 minučių, neįskaitant sąrankos, atsisiuntimų ir išteklių parengimo.

## Ką sukursite

Programa pateikia tik skaitymui skirtus būsenos, schemos, pardavimų suvestinės, semantinės/hibridinės paieškos ir
rekomendacijų įrankius. Serveris naudoja oficialų `MCPServer` maršrutizatorių.
Klientai aiškiai aptinka įrankius naudodami `mode="2026-07-28"`. Jei parduotuvė nenurodoma,
naudojama kelių užklausų užklausa (MRTR): serveris paprašo įvesties, o klientas
bando dar kartą, pateikęs atsakymą. Testai tikrina užbaigtus ir įvesties reikalaujančius rezultatus
tikroje stdio sąsajoje.

Produkcijoje naudojama PostgreSQL/pgvector ir Azure OpenAI sistemoje Microsoft Foundry.
Testai išorinėms sąsajoms pakeisti naudoja tik konstruktoriaus įterpimą.
Produkcijoje nėra imitavimo perjungiklio, fiktyvaus vektorių pakaitalo, savavališko SQL įrankio
arba neautentifikuoto HTTP klausytojo.

## Paleidimas be išorinių paslaugų

PowerShell aplinkoje, iš saugyklos šakninio katalogo:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Patikrinkite, ar Python pateikia `3.13.17`. Jei naudojate macOS,/Linux sistemoje vietoj to naudokite
`.venv/bin/python` ir atitinkamą apvalkalo sintaksę.

Testavimo reikalavimai apima vykdymo aplinkos reikalavimus. Visos tiesioginės vykdymo aplinkos
versijos prisegtos faile [requirements.txt](../../../../11-MCPServerHandsOnLabs/solution/requirements.txt). Testavimo reikalavimai
taip pat įdiegia PostgreSQL analizatorių SQL sintaksės patikroms. Nereikia prisijungti prie debesijos, turėti
duomenų bazės, Docker tarnybos, mokamos paslaugos ar darbalaukio pagrindinės programos.

Jei nėra `TEST_DATABASE_URL` , aiškiai praleidžiamas vienas tiesioginės duomenų bazės testas. Sėkmingai
atlikus bandymą neprisijungus, nepavykusių testų nebūna; praleistas testas nepatikrina RLS.
Neprisijungus naudojami netikri objektai yra tik testavimo kodas, esantis `tests/fakes.py` ir
`tests/stdio_server.py`; nepaleiskite jų kaip produkcinio serverio.

## Realios programos konfigūravimas

Peržiūrėkite [.env.example](../../../../11-MCPServerHandsOnLabs/solution/.env.example). Jei norite, nukopijuokite jį vietoje, bet atminkite, kad
Python jo neįkelia `.env` automatiškai. Pateikite reikšmes per apvalkalą
arba pagrindinę programą. Niekada neįkelkite į saugyklą užpildytų prisijungimo eilučių ar prieigos raktų.

| Parametras | Reikšmė |
| --- | --- |
| `DATABASE_URL` | Apribota, slaptažodžiu apsaugota asinchroninė asyncpg PostgreSQL DSN; ne parengimo/supernaudotojo prisijungimas |
| `ALLOWED_STORES` | Kableliais atskirti parduotuvių ID, kuriuos pasirenka patikimas vietinis operatorius, pavyzdžiui, `seattle` |
| `AZURE_OPENAI_ENDPOINT` | Neprivaloma iki paieškos/duomenų įkėlimo: HTTPS ištekliaus galinis taškas be projekto kelio |
| `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` | Jūsų tikro suderinamo įterpinių diegimo pavadinimas |
| `EMBEDDING_DIMENSIONS` | `1536`, atitinkantis schemą ir adapterį |
| `INGEST_DATABASE_URL` | Tik operatoriui skirta duomenų įkėlimo DSN; niekada neteikiama MCP pagrindinei programai |
| `TEST_DATABASE_URL` | Pasirinktinai įjungiama laikina duomenų bazė su pradiniais duomenimis, naudojanti apribotą vykdymo aplinkos prisijungimą |

Tai yra **vietinė stdio pasitikėjimo riba**. Nepriimkite `ALLOWED_STORES` iš
įrankių iškvietėjų, kliento metaduomenų ar nepatikrintų HTTP antraščių. Nuotoliniam/kelių naudotojų
aptarnavimui užbaikite [papildomą autorizavimo projektą](../02-Security/README.md)
prieš atverdami klausytoją.

## PostgreSQL parengimas

Naudokite naują, dedikuotą laikiną duomenų bazę su prieinamu pgvector ir tinkamai sukonfigūruotu
slaptažodžiu,/TLS/ir tinklu. Kaip parengimo operatorius, pritaikykite
[schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) vieną kartą, tada [seed.sql](../../../../11-MCPServerHandsOnLabs/solution/seed.sql).
Vadovaukitės [duomenų bazės laboratoriniu darbu](../04-Database/README.md) ir atlikite vaidmens/slaptažodžio nustatymo veiksmus.

Schemoje sukuriamas tik SELECT leidžiantis `mcp_reader` vaidmuo ir visoms nuomininkų
lentelėms priverstinai įjungiama RLS. Suteikite programai atskirą ne savininko prisijungimą, paveldintį šį vaidmenį. Niekada
nesuteikite jam supernaudotojo teisių, `BYPASSRLS`rašymo teisių ar galimybės savavališkai kurti schemas.
Paleidimas atsisako veikti, jei aptinka akivaizdžius RLS apėjimo vaidmenis; duomenų bazės teisių/savininkystę vis tiek turi
peržiūrėti operatorius ir patikrinti tiesiogiai.

Pradiniai duomenys yra sintetiniai, o jų sumos žinomos: lietpalčių pajamos Sietle yra
`"160.00"` už du vienetus; sodo pirštinių pajamos Redmonde yra `"36.00"` už tris.
Pradinio duomenų įkėlimo scenarijuje įterpiniai nesukuriami.

## Paleidimas su tikromis priklausomybėmis

Kai pateikti `DATABASE_URL` ir `ALLOWED_STORES=seattle` , paleiskite:

```powershell
$dsn = Read-Host "Restricted PostgreSQL DSN" -AsSecureString
$env:DATABASE_URL = [System.Net.NetworkCredential]::new('', $dsn).Password
Remove-Variable dsn
$env:ALLOWED_STORES = 'seattle'
.\.venv\Scripts\python.exe client.py
```

Užmaskuotoje eilutėje įveskite visą vykdymo aplinkos DSN, pavyzdžiui,
`postgresql://zava_app:<password>@<host>:5432/zava_lab` naudodami savo tikrąjį
slaptažodį ir pagrindinio kompiuterio adresą. Rezervuotuosius slaptažodžio simbolius procentais koduokite
pagal PostgreSQL prisijungimo URI reikalavimus. Neįklijuokite prisijungimo duomenų į sekamą
failą ar užklausą.
Šis aplinkos kintamasis prieinamas šiam procesui ir jo
antriniams procesams; naudokite patikimą terminalą ir baigę jį išvalykite
`Remove-Item Env:DATABASE_URL`.

Klientas naudoja šios aplinkos Python, kad paleistų `server.py`, aiškiai
aptinka įrankius ir užklausia Sietlo pardavimų ataskaitos. Pačiam
serveriui paleisti naudojama komanda `python server.py` iš šios virtualiosios aplinkos.
Ji laukia MCP įvesties per stdio; tai nėra naršyklės URL.

Tik paieškai ir duomenų įkėlimui reikalinga Foundry konfigūracija. Vadovaukitės
[paieškos laboratoriniu darbu](../07-Semantic-Search/README.md) , kad suteiktumėte atskiram teikėjo
tapatybės objektui prieigą, sugeneruotumėte tikrus vektorius naudodami `python ingest.py`ir palygintumėte
semantinės/hibridinės paieškos/ir rekomendacijų rezultatus. Pakeitus modelį, reikia iš naujo įkelti duomenis, kad
nebūtų maišomos vektorių erdvės.

## Tikros PostgreSQL izoliacijos tikrinimas

Nustatykite `TEST_DATABASE_URL` apriboto vykdymo aplinkos prisijungimo duomenis jau užpildytai
dedikuotai duomenų bazei. Tada paleiskite iš `solution`:

```powershell
$env:TEST_DATABASE_URL = $env:DATABASE_URL
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
Remove-Item Env:TEST_DATABASE_URL
```

Pirmiausia, naudodami pirmiau pateiktą užmaskuotą eilutę, nustatykite `DATABASE_URL` . Tiesioginiam testui reikia
leidimo pasiekti abi parduotuves su pradiniais duomenimis, todėl naudokite apribotos duomenų bazės prisijungimą
iš 04 laboratorinio darbo, o ne parengimo prisijungimą. Baigę tiesioginius pratimus, išvalykite abu aplinkos kintamuosius.
Baigę tiesioginius pratimus, išvalykite abu aplinkos kintamuosius.

Testas neparengia ir/neištrina duomenų bazių, nesukuria vaidmenų ir nieko neįdiegia.
Jis tikrina tikrą RLS atsisakymą be konteksto, abi parduotuves pakartotinai naudojant ryšį,
lygiagrečias operacijas, atšaukus atliekamą operaciją vykdomą valymą ir uždraustą rašymą. Be DSN
pytest praleidžia šias patikras; imitacijos neįrodo tikro RLS veikimo.

## Ką išmokote

Viena nuosekli programa gali padėti išmokti protokolo maršrutizavimo, saugios prieigos prie duomenų bazės, paieškos
ir veikimo ribų, nedubliuojant neišbaigtų kodo fragmentų.
Grįžkite į [pamokų žemėlapį](../README.md) arba pradėkite nuo
[įvado](../00-Introduction/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->