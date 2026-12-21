# Aplinkos paruošimas

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naudokite CPython **3.13.17**, **mcp 2.3.0**, ir pasirinktinį Inspector **2.18.0**.
Sprendimo [sąranka](../solution/README.md) yra autoritetingas veiksmų vadovas.
Skirkite laboratoriniam darbui 45–90 minučių, neskaitant atsisiuntimų ir debesijos išteklių parengimo.
Pirmiausia perskaitykite [saugos informaciją](../02-Security/README.md) ir pasirūpinkite, kad būtų įdiegti Python, Git ir
teksto rengyklė. Duomenų bazė ir Azure neprisijungus atliekamam pratimui nebūtini.

## Mokymosi tikslai

- Įdiegti ir sukonfigūruoti kūrimo įrankius.
- Parengti Azure išteklius, reikalingus pasirinktiniams teikėjų pratimams.
- Paruošti PostgreSQL ir pasirinktinius konteinerius.
- Prieš naudojant MCP patikrinti ryšį.
- Šalinti konfigūracijos ir priklausomybių klaidas.
- Suprasti failų struktūrą ir kūrimo darbo eigą.

## Pradėkite neprisijungę

Įdiekite palaikomą CPython versiją iš
[Python atsisiuntimai](https://www.python.org/downloads/release/python-31317/).
Naudokite Git ir teksto rengyklę. Iš saugyklos šakninio katalogo PowerShell aplinkoje:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Patikrinkite, ar interpretatorius pateikia versiją `3.13.17`. Neprisijungus vykdomame testų rinkinyje naudojamos tik testavimui skirtos
išorinės priklausomybės su tikruoju MCP SDK. Jam nereikia duomenų bazės/debesijos
kredencialų. Jei nėra
`TEST_DATABASE_URL`, tiesioginis RLS testas turėtų būti aiškiai praleistas; tai nereiškia, kad RLS veikimas patvirtintas.

Jei naudojate macOS arba/Linux, naudokite tas pačias komandas, tik `.venv/bin/python` vietoj
Windows vykdomojo failo kelio naudokite savo apvalkalo katalogo/aplinkos sintaksę.
Nebandykite ištaisyti paketo atsisiuntimo išjungdami sertifikatų tikrinimą.

## Sukonfigūruokite tikrą duomenų bazę

Naudokite **specialiai tam skirtą, lengvai pašalinamą** PostgreSQL duomenų bazę su įdiegta pgvector plėtiniu.
PostgreSQL ir pgvector versijų prieinamumas priklauso nuo teikėjo ir
diegimo būdo. Naudokite
[duomenų bazės laboratorinį darbą](../04-Database/README.md) schemai sukurti ir duomenimis užpildyti, taip pat
ribotų teisių prisijungimo paskyrai sukurti. Transport Layer Security (TLS) apsaugo tinklu perduodamą
srautą tarp programos ir duomenų bazės paslaugos.

Nukopijuokite `.env.example` į `.env` kaip savo konfigūracijos pavyzdį. Python
šio failo automatiškai neįkelia. Nurodykite reikšmes per apvalkalą arba naudokite savo
platformos aplinkos/paslapčių valdymo mechanizmą. `.env` Git ignoruoja šį failą, o konteinerio kūrimo kontekste jis neįtraukiamas.
Aplinkos kintamasis yra procesui perduodama pavadinta reikšmė; duomenų šaltinio pavadinimas
procesui; duomenų šaltinio pavadinimas (DSN) yra prisijungimo eilutė, nurodanti
duomenų bazę ir prisijungimo paskyrą.

Nustatykite `DATABASE_URL` kaip ribotų teisių vykdymo aplinkos paskyros DSN, o
`ALLOWED_STORES=seattle` nurodykite patikimoje proceso konfigūracijoje. Nedėkite slaptažodžių
komandų istorijoje ar sekamame faile. VS Code naudokite raginimais pagrįstą
konfigūraciją, aprašytą [09 laboratoriniame darbe](../09-VS-Code/README.md).

## Microsoft Foundry pridėkite tik tada, kai reikia

Pardavimo/schemos/būklės tikrinimo įrankiams nereikia įterpinių modelio diegimo. Paieškai ir
duomenų įkėlimui jo reikia. Naudodamiesi organizacijos patvirtintu išteklių parengimo procesu:

1. Pasirinkite numatytą Azure prenumeratą, regioną, išteklių grupę ir biudžetą.
1. Parenkite Azure OpenAI išteklių Microsoft Foundry aplinkoje ir įdiekite
   įterpinių modelį, palaikantį pavyzdyje prašomą 1536 matmenų skaičių.
1. Suteikite vykdymo aplinkos/duomenų įkėlimo tapatybei tik būtiniausias teises, pavyzdžiui,
   `Cognitive Services OpenAI User`, apribotas tuo ištekliumi.
1. Nustatykite `AZURE_OPENAI_ENDPOINT` į ištekliaus galinio punkto adresą, o
   `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` į **savo diegimo pavadinimą**.
1. Prisijunkite vietoje naudodami patvirtintą Azure CLI tapatybę arba naudokite valdomą
   tapatybę patvirtintoje Azure aplinkoje.

Ištekliaus galinio punkto adresas nėra Foundry projekto URL. Nespręskite apie modelio
diegimo pavadinimą, prieinamumą, žetonų limitus ar kainą pagal pavyzdį.
Vadovaukitės [naujausiomis įterpinių kūrimo gairėmis](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).
Debesijos išteklių parengimas ir mokami iškvietimai yra pasirinktiniai pratimai, neįtraukti į
numatytąją testavimo komandą.

## Pasirenkama darbo eiga su konteineriais

Naudokite [pateiktą Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) kaip vietinį stdio
pakavimo pratimą. Prieš vykdydami perskaitykite [diegimo apribojimus](../10-Deployment/README.md)
Diegti Docker, įjungti virtualizaciją ar diegti debesijos infrastruktūrą
neprivaloma, jei dirbate neprisijungę.

## Šalinkite triktis po vieną sluoksnį

| Požymis | Ką patikrinti |
| --- | --- |
| SDK importavimo klaida | Patikrinkite pasirinktą interpretatorių ir `mcp==2.3.0` toje aplinkoje. |
| Trūksta aplinkos kintamojo | Nurodykite patikimus `DATABASE_URL` ir `ALLOWED_STORES`; nepridėkite pernelyg liberalių numatytųjų reikšmių. |
| Nepavyksta pasiekti duomenų bazės | Atskirai patikrinkite slaptažodį, TLS, tinklo maršrutą, vaidmenų narystę, schemą ir pgvector diegimą. |
| Tuščia ataskaita | Patikrinkite sintetinius pradinius duomenis, datas ir leidžiamą parduotuvę. Neišjunkite RLS. |
| Teikėjo 401 klaida/403 | Patikrinkite atskirai teikėjo žetono auditoriją ir tapatybės ištekliui priskirtą vaidmenį. |
| Teikėjo 404 klaida | Patikrinkite ištekliaus galinio punkto adresą ir tikrąjį diegimo pavadinimą. |
| Vektoriaus matmenų klaida | Suderinkite schemą, duomenų įkėlimo procesą, užklausų vektorius ir diegimo konfigūraciją. Pakeitę modelį, įkelkite duomenis iš naujo. |
| Pagrindinė programa naudoja seną protokolą | Atnaujinkite pagrindinę programą arba naudokite oficialų klientą; negrąžinkite šio pavyzdžio prie rankos paspaudimo. |

## Praktinis darbas

Naujoje virtualiojoje aplinkoje atlikite veiksmus neprisijungus. Užrašykite interpretatorių,
SDK versiją, komandos rezultatą ir aiškiai nurodytus praleistus testus. Tada nuspręskite, ar
parengti išorinius paslaugų išteklius; šiuos rezultatus atskirkite nuo neprisijungus gautų įrodymų.

Patikrinkite rezultatą: pytest turėtų baigti darbą be klaidų. Jei nėra
`TEST_DATABASE_URL`, tiesioginis duomenų bazės testas praleidžiamas; šis praleidimas neįrodo,
kad PostgreSQL izoliavimas veikia.

## Ką išmokote

Naudingą aplinką pradėkite nuo pakartojamo vietinio patikrinimo, o ne nuo debesijos diegimo.
[Ankstesnė tema: sauga](../02-Security/README.md) |
[Kita tema: duomenų bazės projektavimas](../04-Database/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->