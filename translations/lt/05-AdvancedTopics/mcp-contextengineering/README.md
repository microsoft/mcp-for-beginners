# Konteksto inžinerija MCP ekosistemoje

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Vykdomuose konteksto pavyzdžiuose naudojama Python **3.13.17** ir oficialus
`mcp` SDK **2.3.0**, užfiksuotas faile [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**5 etapas · Pažengusiesiems · Numatyta trukmė – 60–120 min.**, neįskaitant sąrankos, atsisiuntimų
ir debesijos išteklių parengimo. Užbaikite [09 modulį](../../09-CaseStudy/README.md)
ir [aiškaus konteksto pamoką](../mcp-root-contexts/README.md).
Tokenizavimas suskaido tekstą į vienetus, kuriuos apdoroja modelis; tokenai ne visada
atitinka po vieną žodį.

MCP netvariai neišsaugo pokalbio ir neinicijuoja protokolo seanso.
Pasirinktą kontekstą perduokite įrankių argumentuose arba išteklių URI, o
programos būsenai tarp iškvietimų naudokite autorizuotus serverio sukurtus identifikatorius. Pamokoje apie
[aiškų kontekstą](../mcp-root-contexts/README.md) parodomos alternatyvos
pasenusiam Roots. Operaciniai žurnalai siunčiami į stderr arba
OpenTelemetry, o ne naudojant pasenusią protokolo registravimo galimybę.

## Apžvalga

Konteksto inžinerija yra nauja AI srities koncepcija, nagrinėjanti, kaip informacija struktūruojama, pateikiama ir tvarkoma bendraujant klientams su AI paslaugomis. Tobulėjant Model Context Protocol ((MCP)) ekosistemai, vis svarbiau suprasti, kaip veiksmingai valdyti kontekstą. Šiame modulyje pristatoma konteksto inžinerijos koncepcija ir nagrinėjamos galimos jos taikymo MCP realizacijose sritys.

## Mokymosi tikslai

Baigę šį modulį galėsite:

- Suprasti naują konteksto inžinerijos koncepciją ir galimą jos vaidmenį MCP programose
- Nustatyti pagrindinius konteksto valdymo iššūkius, kuriuos sprendžia MCP protokolo dizainas
- Išnagrinėti būdus, kaip pagerinti modelio veikimą geriau tvarkant kontekstą
- Apsvarstyti konteksto veiksmingumo matavimo ir vertinimo metodus
- Taikyti šias naujas koncepcijas ir tobulinti AI patirtį naudojant MCP sistemą

## Įvadas į konteksto inžineriją

Konteksto inžinerija yra nauja sritis, orientuota į sąmoningą informacijos srauto tarp naudotojų, programų ir AI modelių projektavimą bei valdymą. Skirtingai nuo nusistovėjusių sričių, tokių kaip užklausų inžinerija, konteksto inžinerija vis dar apibrėžiama praktikų, sprendžiančių unikalius iššūkius, kaip AI modeliams tinkamu laiku pateikti tinkamą informaciją.

Tobulėjant didiesiems kalbos modeliams ((LLM)) konteksto svarba tapo vis akivaizdesnė. Pateikiamo konteksto kokybė, aktualumas ir struktūra tiesiogiai veikia modelio rezultatus. Konteksto inžinerija nagrinėja šį ryšį ir siekia sukurti veiksmingo konteksto valdymo principus.

> „2025 m. egzistuojantys modeliai yra nepaprastai protingi. Tačiau net ir pats protingiausias žmogus negalėtų veiksmingai dirbti nežinodamas, kokią užduotį jam reikia atlikti... „Konteksto inžinerija“ yra kitas užklausų inžinerijos lygmuo. Tai dinaminėje sistemoje atliekamas automatiškai.“ — Walden Yan, Cognition AI

Konteksto inžinerija gali apimti:

1. **Konteksto parinkimą**: Nustatymą, kokia informacija aktuali konkrečiai užduočiai
2. **Konteksto struktūravimą**: Informacijos išdėstymą taip, kad modelis ją kuo geriau suprastų
3. **Konteksto pateikimą**: Pateikimo modeliams būdo ir laiko optimizavimą
4. **Konteksto priežiūrą**: Būsenos ir konteksto raidos laikui bėgant valdymą
5. **Konteksto vertinimą**: Konteksto veiksmingumo matavimą ir gerinimą

Šios sritys ypač aktualios MCP ekosistemai, kuri suteikia standartizuotą būdą programoms pateikti kontekstą LLM.


## Konteksto kelionės perspektyva

Vienas iš būdų įsivaizduoti konteksto inžineriją – atsekti informacijos kelią MCP sistemoje:

```mermaid
graph LR
    A[User Input] --> B[Context Assembly]
    B --> C[Model Processing]
    C --> D[Response Generation]
    D --> E[State Management]
    E -->|Next Interaction| A
    
    style A fill:#A8D5BA,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#7FB3D5,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F5CBA7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#C39BD3,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style E fill:#F9E79F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

### Pagrindiniai konteksto kelionės etapai:

1. **Naudotojo įvestis**: Neapdorota naudotojo pateikta informacija (tekstas, vaizdai, dokumentai)
2. **Konteksto surinkimas**: Naudotojo įvesties sujungimas su sistemos kontekstu, pokalbio istorija ir kita gauta informacija
3. **Modelio apdorojimas**: AI modelis apdoroja surinktą kontekstą
4. **Atsakymo generavimas**: Modelis pateikia rezultatus pagal pateiktą kontekstą
5. **Būsenos valdymas**: Sistema atnaujina savo vidinę būseną pagal sąveiką

Ši perspektyva atskleidžia dinamišką konteksto pobūdį AI sistemose ir kelia svarbių klausimų, kaip geriausiai valdyti informaciją kiekviename etape.

## Nauji konteksto inžinerijos principai

Konteksto inžinerijos sričiai formuojantis, praktikai ima siūlyti pirmuosius principus. Jie gali padėti priimti MCP realizavimo sprendimus:

### 1 principas. Dalinkitės aktualiu, autorizuotu kontekstu

Sprendimui reikalingus įrodymus nuosekliai pateikite visiems komponentams,
įgaliotiems priimti tą sprendimą. Nesidalykite visa istorija, prisijungimo duomenimis
ar privačiais dokumentais vien tam, kad išvengtumėte fragmentacijos. Pasirinkite aktualius įrodymus,
išsaugokite jų kilmę ir užtikrinkite kiekvieno gavėjo teises.

```mermaid
graph TD
    subgraph "Fragmented Context Approach"
    A1[Agent 1] --- C1[Context 1]
    A2[Agent 2] --- C2[Context 2]
    A3[Agent 3] --- C3[Context 3]
    end
    
    subgraph "Unified Context Approach"
    B1[Agent] --- D1[Authorized shared evidence]
    end
    
    style A1 fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style A2 fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style A3 fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B1 fill:#A9DFBF,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C1 fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C2 fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C3 fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D1 fill:#D7BDE2,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

MCP programose aiškius įrodymų rinkinius perduokite per autorizuotas
ribas. Nuoseklumas nepanaikina mažiausių privilegijų principo.

### 2 principas. Atpažinkite, kad veiksmai apima numanomus sprendimus

Kiekvienas modelio atliekamas veiksmas apima numanomus sprendimus, kaip interpretuoti kontekstą. Kai skirtingi komponentai veikia remdamiesi nevienodu kontekstu, šie numanomi sprendimai gali prieštarauti vieni kitiems ir lemti nenuoseklius rezultatus.

Šis principas turi svarbių pasekmių MCP programoms:
- Sudėtingas užduotis verčiau apdorokite nuosekliai, o ne lygiagrečiai su fragmentuotu kontekstu
- Kiekvienam sprendimo taškui pateikite aktualią informaciją, kurią jis turi teisę skaityti
- Išsaugokite ankstesnius sprendimus ir šaltinių identifikatorius, neperduodami slaptos informacijos

### 3 principas. Derinkite konteksto išsamumą su lango apribojimais

Pokalbiams ir procesams ilgėjant, konteksto langai galiausiai persipildo. Veiksminga konteksto inžinerija ieško būdų valdyti šią įtampą tarp išsamaus konteksto ir techninių apribojimų.

Nagrinėjami galimi metodai:
- Konteksto glaudinimas, išsaugantis svarbiausią informaciją ir mažinantis tokenų naudojimą
- Laipsniškas konteksto įkėlimas pagal aktualumą dabartiniams poreikiams
- Ankstesnių sąveikų apibendrinimas išsaugant svarbiausius sprendimus ir faktus

## Konteksto iššūkiai ir MCP protokolo dizainas

Model Context Protocol ((MCP)) buvo sukurtas atsižvelgiant į unikalius konteksto valdymo iššūkius. Supratimas apie šiuos iššūkius padeda paaiškinti svarbiausius MCP protokolo dizaino aspektus:


### 1 iššūkis. Konteksto lango apribojimai
Daugumos AI modelių konteksto lango dydis yra fiksuotas, todėl apribojamas vienu metu apdorojamos informacijos kiekis.

**MCP dizaino sprendimas:** 
- Protokolas palaiko struktūruotą, ištekliais pagrįstą kontekstą, į kurį galima efektyviai nukreipti nuorodomis
- Išteklius galima pateikti puslapiais ir įkelti palaipsniui

### 2 iššūkis. Aktualumo nustatymas
Sunku nustatyti, kuri informacija aktualiausia ir turėtų būti įtraukta į kontekstą.

**MCP dizaino sprendimas:**
- Lanksčios priemonės leidžia dinamiškai gauti informaciją pagal poreikį
- Struktūruotos užklausos leidžia nuosekliai organizuoti kontekstą

### 3 iššūkis. Konteksto išsaugojimas
Norint valdyti būseną tarp sąveikų, reikia atidžiai sekti kontekstą.

**MCP dizaino sprendimas:**
- Nėra numanomo protokolo seanso ar pokalbio istorijos
- Aiški programos būsena perduodama argumentais arba autorizuotais identifikatoriais
- Išsaugotas identifikatorius tikrinamas iš naujo, o jo galiojimas gali baigtis arba būti atšauktas

### 4 iššūkis. Daugiarūšis kontekstas
Skirtingų tipų duomenis (tekstą, vaizdus, struktūruotus duomenis) reikia tvarkyti skirtingai.

**MCP dizaino sprendimas:**
- Protokolo dizainas pritaikytas įvairių tipų turiniui
- Standartizuotas daugiarūšės informacijos pateikimas

### 5 iššūkis. Saugumas ir privatumas
Kontekste dažnai būna jautrios informacijos, kurią reikia apsaugoti.

**MCP dizaino sprendimas:**
- Aiškiai apibrėžtos kliento ir serverio atsakomybės ribos
- Vietinio apdorojimo galimybės, mažinančios duomenų atskleidimą

Supratimas apie šiuos iššūkius ir tai, kaip juos sprendžia MCP, sudaro pagrindą nagrinėti pažangesnius konteksto inžinerijos metodus.

## Nauji konteksto inžinerijos metodai

Plėtojantis konteksto inžinerijos sričiai, atsiranda keletas perspektyvių metodų. Tai dabartinės idėjos, o ne nusistovėjusi geriausia praktika; jos veikiausiai keisis, kai sukaupsime daugiau MCP realizavimo patirties.

### 1. Nuoseklus apdorojimas viena gija

Priešingai nei daugiaveikėjės architektūros, kuriose kontekstas paskirstomas, kai kurie praktikai pastebi, kad nuoseklus apdorojimas viena gija duoda nuoseklesnius rezultatus. Tai atitinka vientiso konteksto išsaugojimo principą.
Toliau pateiktoje diagramoje parodyta, kaip užduotis pereina tris nuoseklius apdorojimo
etapus, kol gaunamas rezultatas.

```mermaid
graph TD
    A[Task Start] --> B[Process Step 1]
    B --> C[Process Step 2]
    C --> D[Process Step 3]
    D --> E[Result]
    
    style A fill:#A9CCE3,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#A3E4D7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F9E79F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#F5CBA7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style E fill:#D2B4DE,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

Nuosekliai apdorojant kiekvienas etapas gauna ankstesnių etapų rezultatus. Ar
tai patikimiau arba efektyviau nei lygiagretus apdorojimas, priklauso nuo užduoties;
palyginkite abu metodus naudodami tą patį vertinimo rinkinį.

### 2. Konteksto skaidymas į dalis ir prioritetų nustatymas

Didelių kontekstų skaidymas į lengviau valdomas dalis ir svarbiausios informacijos prioritetizavimas.

Pradėkite nuo veikiančio [konteksto serverio](../../../../05-AdvancedTopics/samples/advanced_server.py) ir
[kliento](../../../../05-AdvancedTopics/samples/advanced_client.py). Serveris pateikia leidžiamų elementų
katalogą ir dokumento ištekliaus šabloną; klientas pasirenka dokumentą ir
perduoda aiškų identifikatorių tarp įrankių iškvietimų. Šis pavyzdys neįgyvendina skaidymo į dalis, reitingavimo ar generavimo.

Didesniame dokumentų rinkinyje prieš reitinguodami autorizuokite dokumentus, suskaidykite juos į
riboto dydžio dalis, įvertinkite jų atitiktį užklausai ir,
sudarydami pasirinktą kontekstą, išsaugokite šaltinių identifikatorius. Įvertinkite išsamumą ir tokenų naudojimą pagal
fiksuotą vertinimo rinkinį. Tai programos informacijos gavimo logika, o ne MCP
galimybė. Dalinkitės tik aktualiu, autorizuotu kontekstu, o ne visais prieinamais
dokumentais.

Nuo `05-AdvancedTopics`, paleiskite pavyzdį:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Pavyzdyje naudojami vieši vietiniai dokumentai; jis neteikia užklausų veikiančiam informacijos gavimo
indeksui ir nevertina modelio rezultatų. Norėdami tai įvertinti atskirai, sukonfigūruokite
teikėjus ir palyginkite rezultatus su vertinimo duomenų rinkiniu.

Patikrinkite, ar išvestyje yra katalogo įrašai `security` ir `weather`, o po jų
pasirinktas orų dokumentas ir pradedantiesiems skirtas aprašas. Konteksto identifikatorius
nurodo serveryje saugomą būseną; tai nėra prisijungimo duomuo ar protokolo seansas.
Jei klientui nepavyksta importuoti `mcp`, aktyvinkite aplinką pagal
[modulio sąrankos instrukcijas](../README.md#run-and-validate) ir paleiskite jį iš naujo.

Pabandykite atsakyti: jei klausimas susijęs su orais, kurį pavyzdinį dokumentą turėtumėte
pasirinkti ir ar reikėtų siųsti visą katalogą kaip privatų kontekstą? Pasirinkite
`weather` ir siųskite tik aktualią, autorizuotą informaciją. Katalogas yra
sintetinis; jo pasirinkimas neįrodo veikiančios informacijos gavimo sistemos kokybės.

### 3. Laipsniškas konteksto įkėlimas

Konteksto įkėlimas palaipsniui, pagal poreikį, o ne viso iš karto.
Toliau pateiktoje diagramoje programa siunčia pradinę užklausą, serveris
pateikia užklausą modeliui naudodamas minimalų kontekstą ir, jei reikia, prideda konteksto prieš
grąžindamas galutinį atsakymą naudotojui.

```mermaid
sequenceDiagram
    participant User
    participant App
    participant MCP Server
    participant AI Model

    User->>App: Ask Question
    App->>MCP Server: Initial Request
    MCP Server->>AI Model: Minimal Context
    AI Model->>MCP Server: Initial Response
    
    alt Needs More Context
        MCP Server->>MCP Server: Identify Missing Context
        MCP Server->>MCP Server: Load Additional Context
        MCP Server->>AI Model: Enhanced Context
        AI Model->>MCP Server: Final Response
    end
    
    MCP Server->>App: Response
    App->>User: Answer
```

Laipsniškai įkeliant kontekstą pradedama nuo minimalaus kiekio, o jis plečiamas tik prireikus. Taip galima gerokai sumažinti tokenų naudojimą atsakant į paprastas užklausas ir kartu išlaikyti galimybę atsakyti į sudėtingus klausimus.

### 4. Konteksto glaudinimas ir apibendrinimas

Konteksto apimties mažinimas išsaugant svarbiausią informaciją.

```mermaid
graph TD
    A[Full Context] --> B[Compression Model]
    B --> C[Compressed Context]
    C --> D[Main Processing Model]
    D --> E[Response]
    
    style A fill:#A9CCE3,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#A3E4D7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F5CBA7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#D2B4DE,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style E fill:#F9E79F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

Glaudinant kontekstą daugiausia dėmesio skiriama:
- Pasikartojančios informacijos šalinimui
- Ilgo turinio apibendrinimui
- Svarbiausių faktų ir detalių išskyrimui
- Esminių konteksto elementų išsaugojimui
- Tokenų naudojimo efektyvinimui

Šis metodas ypač naudingas norint išlaikyti ilgus pokalbius konteksto lango ribose arba efektyviai apdoroti didelius dokumentus. Kai kurie praktikai naudoja specializuotus modelius būtent kontekstui glaudinti ir pokalbių istorijai apibendrinti.


## Tiriant konteksto inžineriją verta atsižvelgti į

Nagrinėjant naują konteksto inžinerijos sritį ir dirbant su MCP realizacijomis, verta turėti omenyje keletą aspektų. Tai ne privalomos geriausios praktikos, o veikiau sritys, kurias verta tyrinėti ir kurios gali padėti pagerinti konkrečius naudojimo atvejus.

### Apsvarstykite savo konteksto tikslus

Prieš diegdami sudėtingus konteksto valdymo sprendimus, aiškiai įvardykite, ko siekiate:
- Kokios konkrečios informacijos reikia modeliui, kad jis sėkmingai atliktų užduotį?
- Kokia informacija būtina, o kokia tik papildoma?
- Kokie jūsų našumo apribojimai (delsa, tokenų limitai, išlaidos)?

### Išnagrinėkite sluoksniuoto konteksto metodus

Kai kuriems praktikams gerai sekasi kontekstą išdėstyti konceptualiais sluoksniais:
- **Pagrindinis sluoksnis**: Esminė informacija, kurios modeliui reikia visada
- **Situacinis sluoksnis**: Dabartinei sąveikai būdingas kontekstas
- **Palaikomasis sluoksnis**: Papildoma informacija, kuri gali būti naudinga
- **Atsarginis sluoksnis**: Tik prireikus pasiekiama informacija

### Tyrinėkite informacijos gavimo strategijas

Konteksto veiksmingumas dažnai priklauso nuo to, kaip gaunate informaciją:
Įterpinys yra skaitinis atvaizdavimas, naudojamas semantiniam panašumui palyginti.

- Semantinė paieška ir įterpiniai konceptualiai aktualiai informacijai rasti
- Raktažodžių paieška konkrečioms faktinėms detalėms rasti
- Mišrūs metodai, apjungiantys kelis informacijos gavimo būdus
- Metaduomenų filtravimas, siekiant apriboti paiešką pagal kategorijas, datas ar šaltinius

### Eksperimentuokite su konteksto nuoseklumu

Konteksto struktūra ir eiga gali paveikti tai, kaip modelis jį supranta:
- Susijusios informacijos grupavimas
- Nuoseklaus formatavimo ir išdėstymo naudojimas
- Loginės ar chronologinės tvarkos palaikymas, kai tai tinka
- Prieštaringos informacijos vengimas

### Įvertinkite daugiaveikėjų architektūrų kompromisus

Nors daugiaveikėjės architektūros populiarios daugelyje AI sistemų, jos kelia nemažų konteksto valdymo iššūkių:
- Dėl konteksto fragmentacijos skirtingi veikėjai gali priimti nenuoseklius sprendimus
- Lygiagretus apdorojimas gali sukelti konfliktų, kuriuos sunku išspręsti
- Veikėjų tarpusavio komunikavimo išlaidos gali panaikinti našumo pranašumus
- Nuoseklumui palaikyti reikia sudėtingai valdyti būseną

Daugeliu atvejų vieno veikėjo metodas su išsamiu konteksto valdymu gali duoti patikimesnių rezultatų nei keli specializuoti veikėjai, turintys fragmentuotą kontekstą.

### Sukurkite vertinimo metodus

Norėdami laikui bėgant tobulinti konteksto inžineriją, apsvarstykite, kaip matuosite sėkmę:
- A/B/testavimas lyginant skirtingas konteksto struktūras
- Tokenų naudojimo ir atsakymo laiko stebėjimas
- Naudotojų pasitenkinimo ir užduočių atlikimo rodiklių stebėjimas
- Analizė, kada ir kodėl konteksto strategijos neveikia

Šie aspektai yra aktyviai nagrinėjamos konteksto inžinerijos srities temos. Sričiai bręstant, tikėtina, atsiras aiškesnių dėsningumų ir praktikos pavyzdžių.

## Konteksto veiksmingumo matavimas: besiformuojanti sistema

Konteksto inžinerijai tampant pripažinta koncepcija, praktikai pradeda svarstyti, kaip būtų galima įvertinti jos veiksmingumą. Nusistovėjusios sistemos dar nėra, tačiau svarstomi įvairūs rodikliai, galintys padėti orientuoti būsimą darbą.

### Galimi matavimo aspektai


#### 1. Įvesties efektyvumo vertinimas

- **Konteksto ir atsakymo santykis**: Kiek konteksto reikia, palyginti su atsakymo apimtimi?
- **Žetonų panaudojimas**: Kokia pateiktų konteksto žetonų dalis, regis, turi įtakos atsakymui?
- **Konteksto mažinimas**: Kaip veiksmingai galima suspausti neapdorotą informaciją?

#### 2. Našumo aspektai

- **Poveikis delsai**: Kaip konteksto valdymas veikia atsakymo laiką?
- **Žetonų ekonomija**: Ar veiksmingai optimizuojame žetonų naudojimą?
- **Informacijos gavimo tikslumas**: Kiek aktuali yra gauta informacija?
- **Išteklių naudojimas**: Kokių skaičiavimo išteklių reikia?

#### 3. Kokybės aspektai

- **Atsakymo aktualumas**: Kaip gerai atsakymas atliepia užklausą?
- **Faktų tikslumas**: Ar konteksto valdymas padeda tiksliau pateikti faktus?
- **Nuoseklumas**: Ar atsakymai į panašias užklausas yra nuoseklūs?
- **Haliucinacijų dažnis**: Ar geresnis kontekstas sumažina modelio haliucinacijas?

#### 4. Naudotojo patirties aspektai

- **Papildomų klausimų dažnis**: Kaip dažnai naudotojams reikia patikslinimų?
- **Užduočių atlikimas**: Ar naudotojams pavyksta pasiekti savo tikslus?
- **Pasitenkinimo rodikliai**: Kaip naudotojai vertina savo patirtį?

### Tiriamieji vertinimo metodai

Eksperimentuodami su konteksto inžinerija MCP realizacijose, išbandykite šiuos tiriamuosius metodus:

1. **Palyginimas su pradine padėtimi**: Prieš išbandydami sudėtingesnius metodus, nustatykite pradinę padėtį naudodami paprastus konteksto metodus

2. **Laipsniški pakeitimai**: Vienu metu keiskite tik vieną konteksto valdymo aspektą, kad galėtumėte atskirti jo poveikį

3. **Vertinimas atsižvelgiant į naudotojus**: Derinkite kiekybinius rodiklius su kokybiniais naudotojų atsiliepimais

4. **Nesėkmių analizė**: Nagrinėkite atvejus, kai konteksto strategijos neveikia, kad nustatytumėte galimus patobulinimus

5. **Daugiamačio vertinimo metodas**: Atsižvelkite į veiksmingumo, kokybės ir naudotojo patirties kompromisus

Šis eksperimentinis, įvairiapusis vertinimo metodas atitinka besiformuojantį konteksto inžinerijos pobūdį.

## Baigiamosios mintys

Konteksto inžinerija yra nauja tyrinėjimų sritis, kuri gali tapti itin svarbi veiksmingoms MCP programoms. Apgalvotai įvertinę, kaip informacija keliauja jūsų sistemoje, galite sukurti veiksmingesnę, tikslesnę ir naudotojams vertingesnę DI patirtį.

Šiame modulyje aprašyti metodai ir būdai atspindi ankstyvąsias šios srities idėjas, o ne nusistovėjusią praktiką. Tobulėjant DI galimybėms ir gilėjant mūsų supratimui, konteksto inžinerija gali tapti aiškiau apibrėžta disciplina. Kol kas produktyviausias būdas, regis, yra eksperimentuoti ir atidžiai vertinti rezultatus.

## Galimos ateities kryptys

Konteksto inžinerijos sritis tebėra ankstyvoje raidos stadijoje, tačiau jau ryškėja kelios perspektyvios kryptys:

- Konteksto inžinerijos principai gali reikšmingai paveikti modelio našumą, veiksmingumą, naudotojo patirtį ir patikimumą
- Daugeliu atvejų vienos gijos metodai su visapusišku konteksto valdymu gali pranokti kelių agentų architektūras
- Specializuoti konteksto glaudinimo modeliai gali tapti įprastais DI grandinių komponentais
- Įtampa tarp visapusiško konteksto ir žetonų apribojimų greičiausiai skatins konteksto apdorojimo inovacijas
- Modeliams vis geriau gebant veiksmingai bendrauti kaip žmonėms, tikras kelių agentų bendradarbiavimas gali tapti labiau įgyvendinamas
- MCP realizacijos gali plėtotis taip, kad būtų standartizuojami konteksto valdymo šablonai, išryškėję per dabartinius eksperimentus

Toliau pateiktoje diagramoje pavaizduotas ciklas: tyrinėjimai skatina rastis naujiems
šablonams, patvirtinimas padeda įtvirtinti nusistovėjusią praktiką, taikymas nukreipia į naujus iššūkius,
o inovacijos vėl skatina tyrinėjimus.

```mermaid
graph TD
    A[Early Explorations] -->|Experimentation| B[Emerging Patterns]
    B -->|Validation| C[Established Practices]
    C -->|Application| D[New Challenges]
    D -->|Innovation| A
    
    style A fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#A9DFBF,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F4D03F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

## Ištekliai

### Oficialūs MCP ištekliai
- [Model Context Protocol svetainė](https://modelcontextprotocol.io/)
- [Model Context Protocol specifikacija](https://github.com/modelcontextprotocol/modelcontextprotocol)
- [MCP dokumentacija](https://modelcontextprotocol.io/docs)
- [MCP C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [MCP TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)
- [MCP Inspector](https://github.com/modelcontextprotocol/inspector) - MCP serverių vizualinio testavimo įrankis

### Konteksto inžinerijos straipsniai
- [Nekurkite kelių agentų: konteksto inžinerijos principai](https://cognition.ai/blog/dont-build-multi-agents) - Walden Yan įžvalgos apie konteksto inžinerijos principus
- [Praktinis agentų kūrimo vadovas](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) - „OpenAI“ veiksmingo agentų kūrimo vadovas
- [Veiksmingų agentų kūrimas](https://www.anthropic.com/engineering/building-effective-agents) - „Anthropic“ požiūris į agentų kūrimą

### Susiję tyrimai
- [Dinaminis didelių kalbos modelių papildymas informacijos gavimu](https://arxiv.org/abs/2310.01487) - Dinaminio informacijos gavimo metodų tyrimai
- [Pasiklydę viduryje: kaip kalbos modeliai naudoja ilgus kontekstus](https://arxiv.org/abs/2307.03172) - Svarbūs konteksto apdorojimo šablonų tyrimai
- [Hierarchinis vaizdų generavimas pagal tekstą naudojant CLIP latentinius kodus](https://arxiv.org/abs/2204.06125) - DALL-E 2 straipsnis su įžvalgomis apie konteksto struktūravimą
- [Konteksto vaidmens didelių kalbos modelių architektūrose tyrimas](https://aclanthology.org/2023.findings-emnlp.124/) - Naujausi konteksto apdorojimo tyrimai
- [Kelių agentų bendradarbiavimas: apžvalga](https://arxiv.org/abs/2304.03442) - Kelių agentų sistemų ir jų iššūkių tyrimai

### Papildomi ištekliai
- [Pokalbių istorijos ir konteksto langų valdymas](https://learn.microsoft.com/azure/foundry/openai/how-to/chatgpt)
- [GraphRAG: dinaminis bendruomenių parinkimas](https://www.microsoft.com/en-us/research/blog/graphrag-improving-global-search-via-dynamic-community-selection/)
- [Semantic Kernel dokumentacija](https://github.com/microsoft/semantic-kernel)
- [Microsoft Foundry Toolkit for Visual Studio Code](https://github.com/microsoft/foundry-dev-tools)

## Kas toliau 

**Ankstesnis:** [Foundry agento integravimas](../mcp-foundry-agent-integration/README.md) ·
**Kitas:** [Pasirinktinis MCP transportas](../mcp-transport/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->