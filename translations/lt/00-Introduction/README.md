# Įvadas į Model Context Protocol (MCP)

[![Pasirenkamas vaizdo įrašas: įvadas į Model Context Protocol](../../../translated_images/lt/01.a467036d886b5fb5.webp)](https://youtu.be/agBbdiOPLQA)

Vaizdo įrašas neprivalomas; šioje rašytinėje pamokoje pateikta visa reikalinga informacija.
Vaizdo įraše yra automatiniai subtitrai anglų kalba, tačiau jų tikslumas
nepatikrintas. Jame gali būti aprašyta ankstesnė protokolo versija.

Ši pamoka parengta pagal [MCP specifikaciją 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Prieš atsakydamas dirbtinio intelekto asistentas gali turėti surasti dokumentą arba apskaičiuoti rezultatą. Kaip programa gali prisijungti prie šių funkcijų,
nekurdama atskiros integracijos kiekvienai iš jų? MCP suteikia bendrą būdą, kuriuo programa gali bendrauti su jas teikiančia programine įranga.
MCP suteikia bendrą būdą, kuriuo programa gali bendrauti su jas teikiančia programine įranga.
MCP suteikia bendrą būdą, kuriuo programa gali bendrauti su jas teikiančia programine įranga.

**Numatoma trukmė:** 20–40 minučių sąvokoms, neįskaitant parengimo. Norint perskaityti pamoką ar atlikti apmąstymo užduotį,
nereikia nieko diegti, turėti paskyros ar API rakto, taip pat nereikia programavimo patirties.
Pažintis su dirbtinio intelekto asistentu praverstų, bet nėra būtina.
Pasirenkama praktinė užduotis pabaigoje užtrunka dar
45–90 minučių, neįskaitant paketų atsisiuntimo.

## Mokymosi tikslai

Baigę šią pamoką galėsite:

- Paaiškinti, ką sujungia MCP ir kuo naudingas bendras protokolas.
- Paprastoje sąveikoje atpažinti pagrindinę programą, klientą, serverį ir modelį.
- Atskirti įrankius, išteklius ir raginimus.
- Apibūdinti, kaip įrankio užklausoje taikomi leidimai ir naudotojo patvirtinimas.

## Kas yra Model Context Protocol?

„ **Model Context Protocol (MCP)** yra **atvirasis protokolas** dirbtinio intelekto programos gali
prisijungti prie duomenų ir operacijų. „ **protokolas** – tai taisyklių rinkinys
pranešimams keistis. „ **didelis kalbos modelis (LLM)** – tai modelis, išmokytas
suprasti ir generuoti kalbą. „ **įrankis** – tai operacija, kurios gali paprašyti programa,
pavyzdžiui, paieška ar skaičiavimas. MCP **serveris** – tai programa,
teikianti įrankius arba duomenis. MCP **klientas** – tai programos dalis, kuri siunčia užklausas serveriui. „
taikomųjų programų programavimo sąsaja (API) – tai
būdas, kuriuo programinė įranga gali prašyti kito komponento funkcijų. LLM gali
pasiūlyti veiksmą, tačiau programa nusprendžia, ar jį atlikti ir kokiais
rezultatais pasidalyti su modeliu.

---

## Kodėl svarbus bendras protokolas

Augant dirbtinio intelekto programoms, bendras protokolas gali palengvinti integracijų
kūrimą, keitimą ir pakartotinį naudojimą. MCP padeda:

- suteikdamas bendrą sąsają programų klientams ir serveriams
- mažindamas trapių, vienkartinių individualių sprendimų poreikį
- leisdamas suderinamus serverius pakartotinai naudoti skirtingose pagrindinėse programose

Sekite
[oficialią MCP saugyklą](https://github.com/modelcontextprotocol/modelcontextprotocol)
ir sužinokite apie protokolo pakeitimus bei valdymą. Atvirasis protokolas negarantuoja,
kad kiekviena realizacija palaiko tą pačią versiją ar pasirenkamas funkcijas.

## Kaip MCP mažina pasikartojančio integravimo darbą

Neturėdama bendro protokolo, programa gali turėti atskirai integruotis
su kiekvienu įrankiu ar duomenų šaltiniu. MCP dalį šio pasikartojančio darbo pakeičia
bendrais pranešimais. Kiekvieną serverį vis tiek reikia atskirai integruoti su jo teikiama paslauga,
be to, svarbus išlieka suderinamumas ir priežiūra.

### Bendro protokolo pranašumai

| Pranašumas | Aprašymas |
| --- | --- |
| Suderinamumas | Bendras būdas skirtingoms programoms bendrauti |
| Nuoseklumas | Bendri pranešimų formatai |
| Pakartotinis naudojimas | Serveriais galima dalytis su pagrindinėmis programomis, turinčiomis leidimą juos naudoti |
| Spartesnis kūrimas | Bendros bibliotekos sumažina pasikartojantį integravimo darbą |

---

## MCP architektūra

MCP grindžiamas **kliento ir serverio modeliu**, kuriame:

- **MCP pagrindinės programos** yra programos, pavyzdžiui, kodo rengyklė arba asistentas, koordinuojančios
  prieigą prie modelio, naudotojo sąveiką ir leidimus. Pagrindinė programa gali naudoti vietinį modelį
  arba nuotolinio modelio teikėją.
- **MCP klientai** yra protokolo komponentai pagrindinėje programoje, siunčiantys užklausas
  MCP serveriams.
- **MCP serveriai** teikia įrankius, išteklius, raginimus ir kitas protokolo funkcijas.

### Ką gali teikti serveris

- **Ištekliai** – duomenys, kuriuos klientas gali skaityti, pavyzdžiui, dokumentas.
- **Raginimai** – pakartotinai naudojami pranešimų šablonai, padedantys naudotojams ar programoms
  nukreipti modelį.
- **Įrankiai** – operacijos, kurių gali paprašyti klientas, pavyzdžiui, paieška ar skaičiavimas.

Šios pasirenkamos protokolo detalės užduočiai atlikti nebūtinos:

- **Papildoma įvestis** – jei serveriui reikia daugiau informacijos, kad užbaigtų
  operaciją, jis gali paprašyti pagrindinės programos jos pareikalauti. Pagrindinė programa gali paklausti
  naudotojo, patikrinti savo taisykles ir išsiųsti naują užklausą su patvirtintu atsakymu.
- **Atranka** – senesnė funkcija, leidusi serveriui paprašyti pagrindinės programos naudoti jos
  modelį. Atranka nebenaudojama (ir neberekomenduojama naujoms
  realizacijoms) MCP `2026-07-28`. Nauji serveriai neturėtų naudoti atrankos.
  Serveris, kuriam reikia modelio, gali naudoti atskirą, patvirtintą ryšį su
  modelį teikiančia paslauga. MCP modelių nevykdo.
- **Šakniniai katalogai** – senesnė funkcija, skirta dalytis failų sistemos vietomis su serveriu.
  Šakniniai katalogai nebenaudojami (ir neberekomenduojami naujoms realizacijoms) MCP
  `2026-07-28`. Vietoj jų naudokite įrankių įvesties duomenis, išteklių identifikatorius arba patikimą serverio
  konfigūraciją.

### Kaip keliauja pranešimai

MCP apibrėžia ir pranešimus, ir jų perdavimo būdą:

- **Pranešimai**: MCP naudoja JSON-RPC 2.0 – bendrą būdą programinei įrangai siųsti
  užklausas ir atsakymus.
- **Perdavimo būdas**: Standartinė įvestis ir išvestis (stdio) leidžia pagrindinei programai bendrauti
  su vietine programa. „Streamable HTTP“ per HTTP jungiasi prie serverio;
  serveris gali veikti tame pačiame arba kitame kompiuteryje. Atsakymui siųsti dalimis, kai jos parengiamos, jis gali naudoti
  serverio siunčiamus įvykius (SSE) . Senesnis HTTP+SSE perdavimo būdas
  nebenaudojamas (ir neberekomenduojamas naujoms realizacijoms).

Pranešimų detalių kol kas įsiminti nereikia. MCP sistemoje `2026-07-28`kiekvienoje
užklausoje metaduomenyse pateikiama protokolo ir kliento informacija (papildoma
prie užklausos pridėta informacija). Serveris gali pranešti klientui, kokias
funkcijas jis palaiko. Jei jų protokolo versijos nesutampa, serveris
grąžina klaidą. Programa ir toliau atsako už savo būsenos sekimą ir sprendimą,
kam leidžiama atlikti kiekvieną veiksmą.

---

## Kaip veikia MCP užklausa

Pavyzdžiui, asistentas gali pasitelkti skaičiuotuvo serverį, kad atsakytų į klausimą:

1. Naudotojas užduoda klausimą pagrindinei programai. Ji patikrina, kokias funkcijas serveris
   teikia, ir per savo MCP klientą išvardija galimus įrankius.
2. Modelis gauna leistiną kontekstą ir įrankių aprašus, tada gali pasiūlyti
   iškviesti įrankį.
3. Pagrindinė programa patikrina savo leidžiamų veiksmų taisykles, gauna reikiamą patvirtinimą
   ir per klientą išsiunčia iškvietimą. Serveris atskirai patikrina,
   ar užklausa leidžiama.
4. Serveris atlieka operaciją ir grąžina rezultatą pagrindinei programai. Ji
   gali pasidalyti rezultatu su modeliu, o tada pateikia atsakymą naudotojui.

Toliau pateiktoje diagramoje taip pat parodytas pasirenkamas antras serveris. Pagrindinė programa
su modeliu bendrauja atskirai nuo savo MCP klientų.

```mermaid
---
title: How an application uses MCP
description: >-
  An application connects separately to its AI model and to local or remote
  MCP servers.
---
graph TD
    accTitle: How an application uses MCP
    accDescr: The application connects to an AI model separately from two MCP clients. One client connects to a local calculator server over standard input and output; the other connects to a remote search server over Streamable HTTP.
    User[User] <-->|Question and answer| H[Application and permission rules]
    H <-->|Model connection| A[Local or remote AI model]
    subgraph Host["Application's MCP clients"]
        H <-->|MCP messages| C1[MCP client A]
        H <-->|MCP messages| C2[MCP client B]
    end
    C1 <-->|MCP over stdio| S1[Local calculator server]
    C2 <-->|MCP over Streamable HTTP| S2[Remote search server]
```

**Tekstinis aprašymas:** Programa su dirbtinio intelekto modeliu bendrauja atskirai. Ji
vienu MCP klientu jungiasi prie vietinio skaičiuotuvo serverio, o kitu MCP klientu
– prie nuotolinio paieškos serverio. Naudotojas užduoda klausimą programai
ir gauna jos atsakymą.

## Vėliau sukurkite serverį

MCP serveriai leidžia dirbtinio intelekto programoms naudoti daugiau įrankių ir duomenų.

Baigę pagrindinių sąvokų pamoką, pradžiamokslio pamokose galėsite išmokti
kurti serverį ir klientą. Programinės įrangos kūrimo rinkinys (SDK) suteikia
bibliotekas ir pavyzdžius darbui su MCP:

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)

- [Java SDK](https://github.com/modelcontextprotocol/java-sdk)

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

Pamoka apie [pirmąjį serverį](../03-GettingStarted/01-first-server/README.md) yra
praktinė pradžia baigus pagrindinių sąvokų pamoką. Vėlesniam laikui skirti
[praktinio įgyvendinimo pavyzdžiai](../04-PracticalImplementation/README.md) yra
pasirenkama nuoroda. Laikykitės kiekvienos pamokos parengimo ir suderinamumo
rekomendacijų; vien SDK versija protokolo suderinamumo negarantuoja.

## MCP naudojimo pavyzdžiai

MCP leidžia dirbtinio intelekto programoms naudoti įvairius įrankius ir duomenis:

| Programa | Aprašymas |
| --- | --- |
| Verslo informacija | Rasti informaciją patvirtintose verslo sistemose |
| Kelių etapų užduotys | Sujungti leidžiamus įrankius užduočiai atlikti |
| Teksto, vaizdo ir garso programos | Dirbti su palaikomais turinio tipais |
| Naujausi duomenys | Gauti naujausią informaciją iš duomenų šaltinio |

### Bendra sąsaja, o ne modelio API

USB-C analogija padeda suprasti bendrą sąsają, tačiau turi
ribų. MCP standartizuoja programų klientų ir serverių bendravimą,
o ne tai, kaip kalbos modelis sukuria atsakymą ar kaip veikia kiekviena paslauga. Serveriui
vis tiek reikia kodo, kad jis prisijungtų prie savo duomenų šaltinio, o pagrindinei programai reikia
prisijungti prie kalbos modelio, patikrinti jo leidimus ir palaikyti tą pačią MCP
versiją kaip ir jos serveriai.

Serveris gali teikti kelis įrankius. Kiekvienas įrankis turi pavadinimą, aprašą ir
įvesties schemą (– aprašą, kokios informacijos jis tikisi). Suderinamas
klientas gali išvardyti įrankius ir paprašyti serverio paleisti vieną iš jų. Įrankis yra viena
serverio teikiama operacija, o ne kitas serverio pavadinimas.

### Prieiga prie informacijos

Serveris taip pat gali padaryti informaciją prieinamą programai. Pavyzdžiui,
serveris gali leisti programai ieškoti dokumentų įmonės bibliotekoje. Kitas
serveris gali teikti įrankius el. laiškams siųsti arba įrašams atnaujinti. Klientas gali perskaityti
dokumentą kaip išteklių arba paprašyti serverio paleisti paieškos įrankį; ištekliai ir
įrankiai yra skirtingos funkcijos.

Nustačius serverį ir patvirtinus jo naudojimą, pagrindinė programa gali sužinoti, kokias
funkcijas jis teikia, ir standartiniu formatu išvardyti leidžiamus įrankius ar išteklius.
Vis tiek gali reikėti konfigūracijos, prisijungimo duomenų, naudotojo patvirtinimo arba palaikomo modelio.
Grąžinti aprašai ir turinys yra nepatikimi duomenys, o ne
leidimas nepaisyti pagrindinės programos taisyklių.

Toliau pateiktoje diagramoje parodyta programa, naudojanti du serverius skirtingai
informacijai ir operacijoms.

### Pavyzdys: programa su dviem serveriais

```mermaid
---
title: An application connected to two MCP servers
description: >-
  An application connects to its AI model and to two servers that offer
  information and tools.
---
graph TD
    accTitle: An application connected to two MCP servers
    accDescr: The user asks the application a question. The application connects to its AI model and separately connects to two MCP servers that provide information and tools. The application controls which results it shares with the model.
    User <-->|Prompt and response| Host
    Host <-->|Model connection| LLM
    Host <-->|MCP client A| ServerA
    Host <-->|MCP client B| ServerB
    subgraph ServerA["MCP server A"]
        KnowledgeA[Information A]
        ToolsA[Tools]
    end

    subgraph ServerB["MCP server B"]
        KnowledgeB[Information B]
        ToolsB[Tools]
    end
```

**Tekstinis aprašymas:** Naudotojas užduoda programai klausimą. Programa
naudoja ryšį su dirbtinio intelekto modeliu ir atskirus MCP klientus dviem
serveriams. Kiekvienas serveris gali teikti informaciją ir įrankius. Programa
kontroliuoja, kokiais rezultatais dalytis su modeliu.

Pagrindinė programa sujungia leidžiamus įrankius ir duomenis iš kelių serverių. MCP automatiškai
serverių tarpusavyje nesujungia. Serveris taip pat gali naudoti MCP
klientą, kad prisijungtų prie kito serverio, tačiau tam reikia atskiro parengimo,
prisijungimo duomenų, leidimų ir saugumo patikrų.

Sujungus serverius jų leidimai nesusijungia. Kiekvienai jungčiai suteikite tik tiek prieigos,
kiek reikia. Niekada neperduokite vienos paslaugos prieigos žetono (– kredencialo, kuris
įrodo prieigą) prie kitos paslaugos.

### Pasirinktinai: papildoma įvestis iškviečiant įrankį

Šiame pasirenkamame pavyzdyje išsamiau aptariama anksčiau minėta papildomos įvesties funkcija. Jei
serveris negali užbaigti operacijos neturėdamas daugiau informacijos, jis jos paprašo pagrindinės programos.
Pagrindinė programa nusprendžia, ar klausti naudotojo ir ar atsakymas
leistinas. Tada ji išsiunčia serveriui naują užklausą. Serveris grąžina
rezultatą pagrindinei programai, kuri nusprendžia, kokia informacija dalytis su modeliu.

## Praktinė nauda ir ribotumai

MCP gali padėti programai:

- **Rasti naujausią informaciją**: Modeliai gali naudoti informaciją iš šaltinio, kuris nėra jų
  mokymo duomenys.
- **Naudoti specializuotas operacijas**: Modeliai gali paprašyti įrankių atlikti užduotis, kurių patys negali
  atlikti.
- **Naudoti papildomą kontekstą**: Gauta informacija gali padėti atsakyti į klausimą,
  tačiau ji gali būti neišsami, neteisinga ar kenkėjiška, todėl ją reikia patikrinti.
- **Kontroliuoti bendrinamus duomenis**: Pagrindinė programa gali apriboti, kokie duomenys pasiekia modelį.
  Vien MCP negarantuoja privatumo ir neapsaugo nuo jautrių duomenų patekimo į
  raginimus, žurnalus ar įrankių rezultatus

## Pasirenkama praktinė užduotis: paleiskite vietinį skaičiuotuvo serverį

Toliau pateiktai apmąstymo užduočiai nereikia jokios programinės įrangos. Jei norėtumėte pamatyti, kaip MCP
klientas bendrauja su tikru serveriu, paleiskite saugykloje esantį Python skaičiuotuvo
testą. Testas paleidžia serverį kaip vietinį procesą, patikrina jo protokolo
palaikymą ir iškviečia jo skaičiuotuvo įrankius naudodamas standartinę įvestį ir išvestį
(stdio). Jis nesikreipia į debesijos paslaugą ir jam nereikia API rakto. Serverio
išeities kodas ir testai yra
[`03-GettingStarted/samples/python`](../03-GettingStarted/samples/python/README.md).

**Reikalavimai:** Vietinė šios saugyklos kopija, CPython 3.13.17 ir
interneto ryšys paketams atsisiųsti. Atsisiųskite ir išskleiskite saugyklą
arba naudokite jau turimą jos kopiją. Šiose komandose saugyklos šakninis katalogas yra
aplankas, kuriame yra `03-GettingStarted`; pradėkite nuo jo. Pavyzdyje Python
MCP SDK versija užfiksuota ties 2.3.0. Šios komandos sukuria virtualiąją aplinką pavyzdžio aplanke,
todėl paketai neįdiegiami į sistemos Python aplinką. Jums
nereikia aktyvinti aplinkos ar patiems paleisti serverio.

1. Pereikite į pavyzdžio aplanką ir patikrinkite, ar Python įdiegtas. Versijos
   komanda turėtų pateikti `Python 3.13.17`.
2. Sukurkite izoliuotą aplinką, įdiekite pavyzdžio ir testo priklausomybes
   ir paleiskite testą.

**PowerShell (Windows):**

```powershell
cd 03-GettingStarted
cd samples\python
python --version
python -m venv .venv
$d = '.\.venv\Scripts'
$p = "$d\python.exe"
& $p -m pip install `
  -r requirements.txt `
  'pytest>=9.2.0,<10'
& $p -m pytest -q `
  test_calculator.py
```

**Bash (macOS ir Linux):**

```bash
cd 03-GettingStarted
cd samples/python
python3 --version
python3 -m venv .venv
p=.venv/bin/python
"$p" -m pip install \
  -r requirements.txt \
  'pytest>=9.2.0,<10'
"$p" -m pytest -q \
  test_calculator.py
```

**Tikėtinas rezultatas:** Pytest pateikia `1 passed`. Testas patvirtina, kad
klientas aptinka serverio MCP palaikymą `2026-07-28`, tada iškviečia
skaičiuotuvo įrankius, kad patikrintumėte, ar sudėtis, atimtis, daugyba ir
dalyba pateikia tikėtinus rezultatus, o dalyba iš nulio grąžina klaidą.

**Trikčių šalinimas:** Jei Python nurodo kitą versiją, įdiekite CPython
3.13.17 ir naudokite tą interpretatorių aplinkai sukurti. Jei matote
`ModuleNotFoundError` for `mcp` arba `pytest`, paleiskite dar kartą `pip install` komandą
iš viršaus, tada paleiskite testą naudodami tą patį virtualiosios aplinkos Python
vykdomąjį failą. Jei pavyzdžio aplanko nepavyksta rasti, grįžkite į saugyklos šakninį katalogą
ir bandykite dar kartą. Nepavykus atlikti testo, pateikiamas dėmesio reikalaujantis teiginio arba serverio klaidos pranešimas; nelaikykite tokio rezultato sėkmingu.
ir bandykite dar kartą. Nepavykus atlikti testo, pateikiamas dėmesio reikalaujantis teiginio arba serverio klaidos pranešimas; nelaikykite tokio rezultato sėkmingu.

## Užduotis: atsekite užklausą

Šiai užduočiai nereikia jokios programinės įrangos ar paskyros. Įsivaizduokite, kad prašote asistento
apskaičiuoti `12 + 8`. Jo pagrindinė programa turi prieigą prie MCP skaičiuotuvo serverio.

1. Nustatykite, kas šiame scenarijuje yra pagrindinė programa, klientas, serveris ir modelis.
2. Atsekite užklausą nuo naudotojo klausimo iki atsakymo. Kas nusprendžia,
   ar siūlomas skaičiavimas bus vykdomas?
3. Jei serveris taip pat siūlo įrankį, kuris ištrina failą, ar vien modelio
   pasiūlymo pakanka šiam veiksmui leisti?

### Pasitikrinkite, kaip supratote

1. Asistento programa yra **pagrindinė programa**. Jos MCP **klientas** siunčia
   užklausas skaičiuotuvo **serveriui**. Kalbos **modelis** interpretuoja
   klausimą ir gali pasiūlyti atlikti skaičiavimą.
2. Pagrindinė programa pateikia modeliui leidžiamų naudoti įrankių aprašus. Jei modelis
   pasiūlo atlikti skaičiavimą, pagrindinė programa patikrina politiką ir, jei reikia, gauna patvirtinimą,
   tada jos klientas siunčia užklausą serveriui. Serveris grąžina `20`;
   pagrindinė programa gali perduoti šį rezultatą modeliui ir parodyti atsakymą. Šiame mintiniame pratime serveris
   iš tikrųjų nebuvo paleistas.
3. Ne. Pagrindinė programa privalo užtikrinti, kad būtų laikomasi jos politikos, ir gauti visus reikiamus patvirtinimus;
   serveris atskirai užtikrina prieigos kontrolę. Įrankių rezultatus laikykite
   nepatikimais duomenimis, o ne nurodymais, kaip apeiti šiuos patikrinimus.

Jei supainiojote klientą ir serverį, dar kartą peržiūrėkite [MCP architektūrą](#mcp-architecture)
ir perskaitykite tekstinį alternatyvų aprašą po diagrama. Jei abejojate dėl
patvirtinimo, peržiūrėkite [Kaip veikia MCP užklausa](#how-an-mcp-request-works).

## Svarbiausios išvados

Toliau pateikiamos svarbiausios MCP naudojimo išvados:

- **MCP** suvienodina tai, kaip programų klientai bendrauja su serveriais, kurie
  teikia įrankius ir duomenis; modelio integravimas yra atskiras
- Palengvina **įrankių ir duomenų įtraukimą** į programą
- Naudoja **nuoseklius pranešimus** komunikacijai
- Leidžia programoms **pakartotinai naudoti suderinamus serverius** atliekant daugiau užduočių

## Papildomi ištekliai

- [MCP „GitHub“ saugykla](https://github.com/modelcontextprotocol)

## Tęskite kelionę

Ankstesnis: [Mokymo programos apžvalga](../README.md) · Kitas:
[Pagrindinės sąvokos](../01-CoreConcepts/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->