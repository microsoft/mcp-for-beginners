# MCP mokymo programos validavimo auditas

> **Istorinė pradinė ataskaita, 2026 m. gruodžio 2 d.:** Šioje dalinėje ataskaitoje išsaugomos
> originalios audito momentinės kopijos ir pavyzdžių rezultatai; tai nėra dabartinės migracijos
> būsenos ataskaita ar saugumo patvirtinimas. Žr.
> [taisymo ataskaitą](./REMEDIATION_REPORT.md) apie vėlesnius pakeitimus, dabartinę
> patikros aprėptį ir likusias kliūtis. Šis papildomas dokumentas pateikiamas
> atskirai, pateikiant [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281);
> jo santykinei nuorodai reikia, kad šis PR būtų integruotas.
>
> **Pataisymas, 2026 m. gruodžio 3 d.:** Koordinuojančio audito metu tikrinant
> faktinę kiekvieno įrašo būseną nustatyta, kad abiejose 185 įrašų eksportuotose kopijose buvo
> **184 atviri įspėjimai** (21 kritinis, 45 didelio, 96 vidutinio, 22 mažo prioriteto) ir vienas vidutinio prioriteto
> įspėjimas, jau ištaisytas spalio 23 d., prieš šį auditą. Nepriklausoma
> puslapiuojama užklausa patvirtino šias būsenas. 184 įspėjimų skaičius pranešime apie pateikimą
> buvo teisingas; 185 grąžinti įrašai nereiškė, kad buvo 185 atviri įspėjimai. Jokie realiai uždaryti įspėjimai
> nepriskiriami siūlomiems pataisymams. Toliau pateikiami pirminiai skaičiai išsaugoti
> kaip istorinė ataskaita, o ne pataisyti dabartinės būsenos skaičiai; žr.
> [taisymo ataskaitą](./REMEDIATION_REPORT.md) galutiniam suderinimui.
> Atmesti Dependabot
> įspėjimai, atviri kodo analizės įspėjimai ir saugyklos saugumo pranešimai grąžino
> nulį; šie skaičiai nepatvirtina skaitytuvų aprėpties. Paslapčių nuskaitymas
> grąžino HTTP 404, o saugos parametrai – HTTP 403/404, todėl jie
> lieka **NEPATIKRINTI**. Atviruose PR esančiais pataisymais įspėjimai realiai neuždaromi.

## Santrauka vadovybei

**Būsena: dalinė; tai nėra saugumo patvirtinimas.** Šis auditas prasidėjo nuo
`main` adresu `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b` 2026 m. gruodžio 2 d.,
2026. automatiškai sugeneruoti vertimai ir išversti vaizdai neįtraukti.
Pataisymų aprašai susiję su parengtais užklausų dėl pakeitimų (PR), o ne su jau
integruotais pakeitimais į `main`.

Dabartinė specifikacija vis dar yra **2026-07-28**. Keli išbandyti pavyzdžiai
naudoja šią versiją; aštuoni išbandyti JavaScript/ir TypeScript serveriai vis dar derasi dėl
2025-11-25 versijos. Tai senosios versijos suderinamumo pavyzdžiai, o ne dabartinio protokolo
įgyvendinimai.

Abiejose puslapiuojamose GitHub momentinėse kopijose yra **185 atviri Dependabot įspėjimai**.
Jokie įspėjimai nebuvo atmesti, jokie PR nebuvo integruoti ir jokia paslaptis nebuvo
pakeista. Paslapčių nuskaitymas buvo neprieinamas; tuščias kodo analizės įspėjimų
atsakymas nepatvirtina, kad CodeQL aprėpia saugyklą.

| Rimtas | Aktyvūs prieš | Aktyvūs po | Vietoje naujai už pradinio diapazono ribų | Jau nėra audituotoje pagrindinėje šakoje | Vietoje vis dar paveikti arba neatnaujinti |
|---|---:|---:|---:|---:|---:|
| Kritinis | 21 | 21 | 4 | 2 | 15 |
| Didelis | 45 | 45 | 36 | 0 | 9 |
| Vidutinis | 97 | 97 | 89 | 1 | 7 |
| Mažas | 22 | 22 | 20 | 0 | 2 |
| Iš viso | 185 | 185 | 149 | 3 | 33 |

Tai yra **įspėjimų egzempliorių skaičiai,**, o ne unikalių pažeidžiamumų skaičiai. Vietiniai
versijų diapazonų palyginimai nėra GitHub patvirtinimai, naujas išsamus pažeidžiamumų
nuskaitymas ar pažeidžiamumo išnaudojamumo įrodymas. GitHub skaičiai nesikeis, kol
prižiūrėtojai neintegruos taikomų pakeitimų ir GitHub neperskaičiuos įspėjimų.

Apribotos prieigos papildomoje ataskaitoje pateiktas 185 eilučių įspėjimų registras, pradiniai
ir galutiniai versijų palyginimai, saugumo pranešimų identifikatoriai, taisymų grupės, atskiros
kliūtys ir visas inventorius. Neapdoroti autentifikuoti įspėjimų eksportai ir
redaguoti galimi paslapčių nuskaitymo rezultatai sąmoningai **neįtraukti į šią
viešą saugyklą**, pagal [SECURITY.md](./SECURITY.md).
Papildoma ataskaita ir komandų vykdymo įrodymai saugomi audito sesijoje.

## Pradinė atskaita

Oficialūs šaltiniai patikrinti **2026-12-02 UTC**. Paketo versija nėra
protokolo versija, o pranešimas apie leidimą neįrodo, kad pavyzdys sukuriamas.

| Komponentas | Naujausia stebėta stabili versija | Šaltinis ir kvalifikacija |
|---|---|---|
| MCP specifikacija | 2026-07-28 | [Specifikacijos](https://modelcontextprotocol.io/specification), [leidimo](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28), [pakeitimų žurnale](https://modelcontextprotocol.io/specification/2026-07-28/changelog). Visoje puslapiuojamoje leidimų istorijoje naujesnio leidimo ar RC nebuvo; 2026-07-28-RC išleistas prieš galutinę versiją. |
| Python `mcp` | 2.3.0 | [Oficialus leidimas](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0); Python 3.10 arba naujesnė versija. |
| TypeScript atskiri SDK paketai | 2.4.0 | [Oficialus leidimas](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0); client, server, core ir server-legacy yra atskiri paketai. Node adapterio leidimas yra 2.1.2. |
| TypeScript monolitinis SDK `@modelcontextprotocol/sdk` | 1.32.2 | [Oficialus leidimas](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2). Neįdiekite neegzistuojančio monolitinio SDK 2.4.0. |
| C# `ModelContextProtocol` | 2.4.0 | [Oficialus leidimas](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0). Vykdymas čia nepatikrintas. |
| Java SDK | 2.2.0 | [Oficialus leidimas](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0). |
| Spring AI | 2.1.0 | [Oficialus leidimas](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0). Spring AI ir pagrindinio Java SDK versijų numeriai skiriasi. |
| Rust `rmcp` | 3.12.1 | [Oficialus leidimas](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1). |
| Go | Nerasta | Audituotuose anglų kalbos moduliuose nerasta stebimų Go priklausomybių aprašų. |
| MCP Inspector | 2.17.0 leidimas | [Oficialus leidimas](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0). Konfigūruotas npm veidrodis nurodė 2.16.0; publikavimo atitiktis ir Inspector 2.17.0 vykdymas yra **NEPATIKRINTI**. |
| Autorizacija | 2026-07-28 | [Oficialūs autorizacijos reikalavimai](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization). |
| Saugumo geriausios praktikos | 2026-07-28 | [Oficialios saugumo gairės](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices). |

## Įspėjimų registras

Apribotos prieigos registre yra po vieną eilutę kiekvienam aktyviam įspėjimui, įskaitant šaltinį,
numerį, GHSA/CVE, rimtumą ir nurodytą CVSS balą, paketą, ekosistemą, aprašą,
modulį, paveiktą versijų diapazoną, pataisytą versiją, priklausomybės ryšį ir apimtį,
Dependabot PR, amžių UTC dienomis, pradines versijas, galutines versijas ir būseną.
Trūkstami laukai pažymėti kaip **NEPATIKRINTI**, jų nespėjant.

Eksportas apima visus atvirų ir atmestų Dependabot įspėjimų puslapius, atvirus
kodo analizės įspėjimus ir saugyklos saugumo pranešimus. Abi momentinės kopijos grąžino:

| Šaltinis | Stebėtas rezultatas |
|---|---|
| Atviri Dependabot įspėjimai | 185: 179 npm, 2 pip, 4 Rust |
| Atmesti Dependabot įspėjimai | 0 |
| Atviri kodo analizės įspėjimai | 0; skaitytuvo įjungimas ir kalbų aprėptis nepatikrinti |
| Atviri paslapčių nuskaitymo įspėjimai | **NEPATIKRINTA: HTTP 404**, išjungta arba neprieinama |
| Saugyklos saugumo pranešimai | 0 |
| Atviri Dependabot PR | 0; nėra Dependabot PR, kuriuos reikėtų peržiūrėti ar integruoti |

Trys aktyvūs įspėjimai yra pasenę, palyginti su audituotais `main` užrakto failais. Apribotos prieigos
priede užfiksuoti tikslūs įrodymai ir rekomenduojama perskaičiuoti prieš svarstant
įspėjimo `inaccurate` atmetimą. Šie įspėjimai nepriskiriami šiems pataisymams.
Kitoms neišspręstoms grupėms nurodytas atsakingas vaidmuo, aiški kliūtis ir
laikina rizikos mažinimo priemonė; saugyklos valdytojai konkrečių asmenų nepaskyrė.

### Parengti užklausų dėl pakeitimų (PR)

| Apimtis | Užklausa dėl pakeitimų | Naujai pašalinti pradiniai įspėjimų egzemplioriai | Ribojimai |
|---|---|---:|---|
| 02 modulis, npm | [#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278) | 13 | Visi 12 autentifikavimo testų sėkmingi; tai nereiškia, kad npm-audit nerado nieko. |
| 03 modulis, npm ir skaičiuotuvai | [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279) | 129 | Dvi vietaženklio testavimo komandos nepavyksta; basic-host švarus įdiegimas užblokuotas; senasis SDK dar nemigruotas. |
| 10 modulio laboratorijų užraktų failai | [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) | 7 | Taip pat pašalinti du našlaičiai užrakto įrašai su jau pataisytomis versijomis; išoriniai Git/darbalaukio veiksmai nebuvo vykdyti. |

Naudotas savasis paketų tvarkytuvo priklausomybių parinkimas. Nepakeistų npm artefaktų SHA512 vientisumo reikšmės
išsaugotos. Python užraktų failuose palikti jų pradiniai
viešųjų artefaktų URL ir maišos reikšmės; jų priklausomybių grafai sutampa su savaiminio `uv`
atnaujinimo rezultatu. Veidrodžiui būdingi registrų URL sąmoningai nebuvo įtraukti.
04 modulyje priklausomybės iš esmės nepasikeitė: bandytas atnaujinimas nepašalino
likusių įspėjimų.

## Inventorius

Statiniame inventoriuje yra **77 galimos pavyzdžių/laboratorijų šakniniai katalogai** ir **46
priklausomybių aprašai** nuo 00 iki 12 modulių. Kai kurie šakniniai katalogai yra apibendrinantys
mokymai arba įterpto kodo laboratorijos; tai nėra teiginys, kad yra 77 savarankiškai paleidžiamos
programos ar kad išvardyti visi aptverti kodo fragmentai.

<!-- audit:inventory-summary -->

| Aptiktas tipas | Galimi šakniniai katalogai |
|---|---|
| C# | 10 |
| C#, Java, Python, Rust, TypeScript | 1 |
| Java | 8 |
| JavaScript | 2 |
| Markdown/įterpti fragmentai | 16 |
| Užrašinė | 1 |
| Python | 19 |
| Rust | 6 |
| TypeScript | 14 |

<!-- /audit:inventory-summary -->

Apribotos prieigos inventoriuje pateikti prašyti kiekvieno šakninio katalogo laukai: modulis, kelias,
kalba, deklaruota vykdymo aplinka, MCP SDK deklaracija ir išspręsta versija, jei
prieinama, nurodytos ir stebėtos protokolo versijos, transporto požymiai, autorizacijos
peržiūros būsena, testų aptikimas, README/vykdymo žingsnių peržiūros būsena ir įspėjimų skaičius
pagal rimtumą. Aiškiai nurodoma, kad raktinių žodžių atitikmenys neįrodo tinkamos autorizacijos
ar transporto veikimo.

### Versijų fiksavimas ir suderinamumo sprendimai

- Dabartiniai moduliniai TypeScript paketai autentifikavimo pavyzdyje naudoja SDK 2.4.0;
  jo aprašo versijų intervalai suderinami su šia stabilia versijų seka.
- Išbandyti monolitinio SDK 1.x pavyzdžiai lieka senieji. Palikite jų žymas, kol
  importai, API, aprašai, klientai ir protokolo patikros bus migruoti kartu; vien to, kad
  TypeScript projektas sukuriamas be klaidų, nepakanka.
- Atvejo analizės Python `<2` apribojimas apsaugo Chainlit/suderinamumą su Semantic Kernel.
  Naujas apribotas priklausomybių parinkimas pavyko `pip-audit`. Pašalinus
  apribojimą, neišbandžius integracijos, būsena būtų **NEPATIKRINTA**.
- Rust `rmcp` 2.1.0 deklaracijos atsilieka nuo stabilios 3.12.1 versijos. Java pavyzdžiai, naudojantys Spring
  AI 2.0.2, atsilieka nuo 2.1.0. Suderinamumui ir taisymui tokiomis sąlygomis
  reikalingi trūkstami įrankių rinkiniai; nepatikrintas pagrindinis naujinimas neatliktas.
- C# 2.4.0 deklaracijos atitinka stebėtą SDK pradinę versiją, tačiau paketų atkūrimas,
  komponavimas, testai ir protokolo vykdymas lieka **NEPATIKRINTI**.
- Inspector priklausomybės apima senesnius ir išankstinio leidimo SDK komponentus.
  Veidrodžio neatitikimas neleidžia teigti, kad įdiegtas naujausias Inspector.

Apribotos prieigos priede pateiktas šaltinio eilučių versijų fiksavimo indeksas ir sprendimai.
Tekste paminėtos versijos automatiškai nelaikomos privalomais priklausomybių apribojimais.

## Atitiktis specifikacijai

Toliau nurodytos būsenos taikomos **cituojamiems įrodymams,**, o ne kiekvienam atvejui
saugykloje. Taisyklinga dokumentacija nėra tas pats, kas atitiktis vykdymo metu.

<!-- audit:conformance -->

| Reikalavimas | Vertinimas | Failo/eilučių įrodymai | Kvalifikacija |
|---|---|---|---|
| Būsenos neturintis branduolys ir užklausos metaduomenys | Vadove aprašyta teisingai; senasis kodas išlieka | `01-CoreConcepts/mcp-2026-07-28.md:73` | Septynios šiuolaikinės Python aptikimo patikros sėkmingos; aštuoni išbandyti JS/ir TS tikslai vis dar naudoja senąjį rankos paspaudimo procesą. |
| Aptikimo ir versijų klaidos | Vadove ir išbandytame šiuolaikiniame pogrupyje aprašyta teisingai | `01-CoreConcepts/mcp-2026-07-28.md:73` | Septyni taikiniai atmetė nepalaikomą versiją su klaida -32022. |
| Maršrutizavimo antraštės ir pašalintas GET/atnaujinamumas | Vadove aprašyta teisingai; kitų HTTP pavyzdžių būsena NEPATIKRINTA | `01-CoreConcepts/mcp-2026-07-28.md:59`; `01-CoreConcepts/mcp-2026-07-28.md:147` | Autentifikavimo HTTP testai sėkmingi; nėra visą saugyklą apimančio HTTP atitikties patvirtinimo. |
| MRTR įvesties užklausos ir atsakymai | Neteisingas pavyzdys ištaisytas | `01-CoreConcepts/mcp-2026-07-28.md:106` | Pavyzdyje dabar naudojami metodas/params ir objekto schema; InputRequiredResult patikrintas pagal MCP 2.3.0 tipus. |
| Privalomas resultType | Pridėtas trūkstamas paaiškinimas; išbandytas pogrupis teisingas | `01-CoreConcepts/mcp-2026-07-28.md:135` | Visi stebėti sėkmingi šiuolaikiniai bandomieji atsakymai turi complete. |
| Pašalinti ping ir žurnalų registravimo/setLevel | Pridėtas trūkstamas paaiškinimas | `01-CoreConcepts/mcp-2026-07-28.md:151` | Dokumentuotas kiekvienos užklausos žurnalo lygis; šių metodų nebuvimas nebuvo išsamiai tikrintas. |
| Užduotys ir plėtiniai | Vadove aprašyta teisingai; mokomojo vadovo žymos pataisytos | `01-CoreConcepts/mcp-2026-07-28.md:170` | Eksperimentinės Tasks integracijos nebuvo visiškai vykdomos. |
| Talpyklos laukai ir deterministiniai sąrašai | Ištaisytas neišsamus paaiškinimas; išbandytas pogrupis patikrintas | `01-CoreConcepts/mcp-2026-07-28.md:144` | Patikrinti šiuolaikiniai talpykloje saugomi bandomieji atsakymai; pasikartojantys įrankių sąrašai kiekvieno proceso metu išlaikė tvarką. |
| Trūkstamo ištekliaus klaida -32602 | Vadove aprašyta teisingai; vykdymo klaidų aprėptis NEPATIKRINTA | `01-CoreConcepts/mcp-2026-07-28.md:225` | Netvirtinama, kad buvo išbandyta kiekvieno serverio trūkstamo ištekliaus šaka. |
| 3.14 Atranka | Teisingas pranešimas apie nebenaudojimą ir pakaitalas | `03-GettingStarted/14-sampling/README.md:4` | Pakaitinių iškvietimų su teikėju veikimas NEPATIKRINTAS, nes nėra prisijungimo duomenų. |
| 5.4 Šaknys | Teisingas pranešimas apie nebenaudojimą ir pakaitalas | `05-AdvancedTopics/mcp-root-contexts/README.md:4` | Aiškiai nurodyta, kad šaknys nėra prieigos kontrolės mechanizmas. |
| 5.6 Atranka | Teisingas pranešimas apie nebenaudojimą ir pakaitalas | `05-AdvancedTopics/mcp-sampling/README.md:4` | Derinimo/teikėjų pavyzdžiai nebuvo išsamiai vykdyti. |
| Aiškios tarp iškvietimų naudojamos nuorodos | Vadove nurodyta teisingai; pridėtas paaiškinimas apie autorizavimą | `01-CoreConcepts/mcp-2026-07-28.md:93` | Dokumentuoti iškvietėjo susiejimas, autorizavimas kiekvienai operacijai, galiojimo pabaiga ir atšaukimas. |
| Pagrindinio kompiuterio/kliento/serverio/modelio terminija | Pagrindinėse atrinktose apibrėžtyse teisinga; bendra peržiūra NEPATIKRINTA | `01-CoreConcepts/README.md:91`; `01-CoreConcepts/README.md:109` | Pagrindinis kompiuteris sukuria kliento komponentus; modelio numatoma paskirtis savaime nereiškia MCP transporto įgyvendinimo. |

<!-- /audit:conformance -->

Septyni Python tikslai priėmė 2026-07-28 aptikimą ir atmetė nepalaikomą
versiją su `-32022`; aštuoni JavaScript/TypeScript tikslai suderino ankstesnę
lygiavertę versiją. Pasikartojančios `tools/list` užklausos kiekviename išbandytame procese buvo pateikiamos stabilia tvarka. Tai neįrodo tvarkos tarp egzempliorių ar visų
atitikties rinkinio scenarijų.
scenarijų.

## Atrinktų bandymų rezultatai

**PRAĖJO** toliau reiškia, kad nurodytas patikrinimas buvo sėkmingas, o ne kad buvo sėkmingai įvykdytas kiekvienas prašytas
nuo pradžios iki pabaigos scenarijus. **IŠTAISYTA** žymi atkurtą ir ištaisytą
defektą. **NEPAVYKO** reiškia, kad vykdytas patikrinimas nepavyko. **UŽBLOKUOTA** reiškia, kad būtina
aprėptis yra neišsami. Toliau pateikiama visa kiekvienos šaknies matrica.

<!-- audit:sample-results -->

| Šaknis | Vykdyti patikrinimai | Būsena | Paaiškinimas |
|---|---|---|---|
| `02-Security/samples/cimd-dcr-auth` | npm paketas PRAĖJO | UŽBLOKUOTA | Kūrimo/ir diegimo patikrinimai sėkmingi; visapusiška pavyzdžių/integravimo aprėptis tebėra neišsami |
| `03-GettingStarted/01-first-server/solution/dotnet` | Vykdymo aplinka NEPATIKRINTA; tik statinis inventorius | UŽBLOKUOTA | Nevisiškai išbandyta būtina švari, tik README paremta sąranka, vykdymo aplinka,/įrankių iškvietimai arba integracijos |
| `03-GettingStarted/01-first-server/solution/java` | Vykdymo aplinka NEPATIKRINTA; tik statinis inventorius | UŽBLOKUOTA | Nevisiškai išbandyta būtina švari, tik README paremta sąranka, vykdymo aplinka,/įrankių iškvietimai arba integracijos |
| `03-GettingStarted/01-first-server/solution/python` | stdio PRAĖJO (2026-07-28) | UŽBLOKUOTA | stdio dūmų bandymas sėkmingas; tai nėra visapusiškas README/debesijos/HTTP tikrinimas |
| `03-GettingStarted/01-first-server/solution/rust` | Vykdymo aplinka NEPATIKRINTA; tik statinis inventorius | UŽBLOKUOTA | Nevisiškai išbandyta būtina švari, tik README paremta sąranka, vykdymo aplinka,/įrankių iškvietimai arba integracijos |
| `03-GettingStarted/01-first-server/solution/typescript` | npm paketas PRAĖJO; stdio PRAĖJO (2025-11-25) | UŽBLOKUOTA | stdio dūmų bandymas sėkmingas; tai nėra visapusiškas README/debesijos/HTTP tikrinimas |
| `03-GettingStarted/02-client` | Vykdymo aplinka NEPATIKRINTA; tik statinis inventorius | UŽBLOKUOTA | Nevisiškai išbandyta būtina švari, tik README paremta sąranka, vykdymo aplinka,/įrankių iškvietimai arba integracijos |
| `03-GettingStarted/02-client/solution/dotnet` | Vykdymo aplinka NEPATIKRINTA; tik statinis inventorius | UŽBLOKUOTA | Nevisiškai išbandyta būtina švari, tik README paremta sąranka, vykdymo aplinka,/įrankių iškvietimai arba integracijos |
| `03-GettingStarted/02-client/solution/java` | Vykdymo aplinka NEPATIKRINTA; tik statinis inventorius | UŽBLOKUOTA | Nevisiškai išbandyta būtina švari, tik README paremta sąranka, vykdymo aplinka,/įrankių iškvietimai arba integracijos |
| `03-GettingStarted/02-client/solution/python` | Vykdymo aplinka NEPATIKRINTA; tik statinis inventorius | UŽBLOKUOTA | Nevisiškai išbandyta būtina švari, tik README paremta sąranka, vykdymo aplinka,/įrankių iškvietimai arba integracijos |
| `03-GettingStarted/02-client/solution/rust` | Vykdymo aplinka NEPATIKRINTA; tik statinis inventorius | UŽBLOKUOTA | Nevisiškai išbandyta būtina švari, tik README paremta sąranka, vykdymo aplinka,/įrankių iškvietimai arba integracijos |
| `03-GettingStarted/02-client/solution/server` | Vykdymo aplinka NEPATIKRINTA; tik statinis inventorius | UŽBLOKUOTA | Nevisiškai išbandyta būtina švari, tik README paremta sąranka, vykdymo aplinka,/įrankių iškvietimai arba integracijos |
| `03-GettingStarted/02-client/solution/typescript` | npm paketas PRAĖJO; stdio PRAĖJO (2025-11-25) | UŽBLOKUOTA | stdio dūmų bandymas sėkmingas; tai nėra visapusiškas README/debesijos/HTTP tikrinimas |
| `03-GettingStarted/03-llm-client/solution/dotnet` | Vykdymo aplinka NEPATIKRINTA; tik statinis inventorius | UŽBLOKUOTA | Nevisiškai išbandyta būtina švari, tik README paremta sąranka, vykdymo aplinka,/įrankių iškvietimai arba integracijos |
| `03-GettingStarted/03-llm-client/solution/java` | Vykdymo aplinka NEPATIKRINTA; tik statinis inventorius | UŽBLOKUOTA | Nevisiškai išbandyta būtina švari, tik README paremta sąranka, vykdymo aplinka,/įrankių iškvietimai arba integracijos |
| `03-GettingStarted/03-llm-client/solution/python` | Vykdymo aplinka NEPATIKRINTA; tik statinis inventorius | UŽBLOKUOTA | Nevisiškai išbandyta būtina švari, tik README paremta sąranka, vykdymo aplinka,/įrankių iškvietimai arba integracijos |
| `03-GettingStarted/03-llm-client/solution/rust` | Vykdymo aplinka NEPATIKRINTA; tik statinis inventorius | UŽBLOKUOTA | Nevisiškai išbandyta būtina švari, tik README paremta sąranka, vykdymo aplinka,/įrankių iškvietimai arba integracijos |
| `03-GettingStarted/03-llm-client/solution/typescript` | npm paketas PRAĖJO; stdio PRAĖJO (2025-11-25) | UŽBLOKUOTA | stdio dūmų bandymas sėkmingas; tai nėra visapusiškas README/debesijos/HTTP tikrinimas |
| `03-GettingStarted/05-stdio-server/solution/dotnet` | Vykdymo aplinka NEPATIKRINTA; tik statinis inventorius | UŽBLOKUOTA | Nevisiškai išbandyta būtina švari, tik README paremta sąranka, vykdymo aplinka,/įrankių iškvietimai arba integracijos |
| `03-GettingStarted/05-stdio-server/solution/python` | stdio PRAĖJO (2026-07-28) | UŽBLOKUOTA | stdio dūmų bandymas sėkmingas; tai nėra visapusiškas README/debesijos/HTTP tikrinimas |
| `03-GettingStarted/05-stdio-server/solution/typescript` | npm paketas PRAĖJO; stdio PRAĖJO (2025-11-25) | UŽBLOKUOTA | stdio dūmų bandymas sėkmingas; tai nėra visapusiškas README/debesijos/HTTP tikrinimas |
| `03-GettingStarted/06-http-streaming/solution/dotnet` | Vykdymo aplinka NEPATIKRINTA; tik statinis inventorius | UŽBLOKUOTA | Nevisiškai išbandyta būtina švari, tik README paremta sąranka, vykdymo aplinka,/įrankių iškvietimai arba integracijos |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-client` | Vykdymo aplinka NEPATIKRINTA; tik statinis inventorius | UŽBLOKUOTA | Nevisiškai išbandyta būtina švari, tik README paremta sąranka, vykdymo aplinka,/įrankių iškvietimai arba integracijos |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-server` | Vykdymo aplinka NEPATIKRINTA; tik statinis inventorius | UŽBLOKUOTA | Nevisiškai išbandyta būtina švari, tik README paremta sąranka, vykdymo aplinka,/įrankių iškvietimai arba integracijos |
| `03-GettingStarted/06-http-streaming/solution/python` | Vykdymo aplinka NEPATIKRINTA; tik statinis inventorius | UŽBLOKUOTA | Nevisiškai išbandyta būtina švari, tik README paremta sąranka, vykdymo aplinka,/įrankių iškvietimai arba integracijos |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient` | Vykdymo aplinka NEPATIKRINTA; tik statinis inventorius | UŽBLOKUOTA | Nevisiškai išbandyta būtina švari, tik README paremta sąranka, vykdymo aplinka,/įrankių iškvietimai arba integracijos |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpserver` | Vykdymo aplinka NEPATIKRINTA; tik statinis inventorius | UŽBLOKUOTA | Nevisiškai išbandyta būtina švari, tik README paremta sąranka, vykdymo aplinka,/įrankių iškvietimai arba integracijos |
| `03-GettingStarted/10-advanced/code/python` | stdio PRAĖJO (2026-07-28) | UŽBLOKUOTA | stdio dūmų bandymas sėkmingas; tai nėra visapusiškas README/debesijos/HTTP tikrinimas |
| `03-GettingStarted/10-advanced/code/typescript` | npm paketas NEPAVYKO | NEPAVYKO | Kūrimas sėkmingas; deklaruotas testas yra nepavykstantis pakaitinis testas |
| `03-GettingStarted/11-simple-auth/code/basic/python` | Vykdymo aplinka NEPATIKRINTA; tik statinis inventorius | UŽBLOKUOTA | Nevisiškai išbandyta būtina švari, tik README paremta sąranka, vykdymo aplinka,/įrankių iškvietimai arba integracijos |
| `03-GettingStarted/11-simple-auth/code/basic/typescript` | npm paketas PRAĖJO | UŽBLOKUOTA | Kūrimo/ir diegimo patikrinimai sėkmingi; visapusiška pavyzdžių/integravimo aprėptis tebėra neišsami |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/python` | Vykdymo aplinka NEPATIKRINTA; tik statinis inventorius | UŽBLOKUOTA | Nevisiškai išbandyta būtina švari, tik README paremta sąranka, vykdymo aplinka,/įrankių iškvietimai arba integracijos |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/typescript` | npm paketas PRAĖJO | UŽBLOKUOTA | Kūrimo/ir diegimo patikrinimai sėkmingi; visapusiška pavyzdžių/integravimo aprėptis tebėra neišsami |
| `03-GettingStarted/11-simple-auth/solution/python` | Vykdymo aplinka NEPATIKRINTA; tik statinis inventorius | UŽBLOKUOTA | Nevisiškai išbandyta būtina švari, tik README paremta sąranka, vykdymo aplinka,/įrankių iškvietimai arba integracijos |
| `03-GettingStarted/11-simple-auth/solution/typescript` | npm paketas PRAĖJO | UŽBLOKUOTA | Kūrimo/ir diegimo patikrinimai sėkmingi; visapusiška pavyzdžių/integravimo aprėptis tebėra neišsami |
| `03-GettingStarted/14-sampling/code/python` | Vykdymo aplinka NEPATIKRINTA; tik statinis inventorius | UŽBLOKUOTA | Nevisiškai išbandyta būtina švari, tik README paremta sąranka, vykdymo aplinka,/įrankių iškvietimai arba integracijos |
| `03-GettingStarted/14-sampling/solution/python` | Vykdymo aplinka NEPATIKRINTA; tik statinis inventorius | UŽBLOKUOTA | Nevisiškai išbandyta būtina švari, tik README paremta sąranka, vykdymo aplinka,/įrankių iškvietimai arba integracijos |
| `03-GettingStarted/15-mcp-apps/assignment/typescript` | Vykdymo aplinka NEPATIKRINTA; tik statinis inventorius | UŽBLOKUOTA | Nevisiškai išbandyta būtina švari, tik README paremta sąranka, vykdymo aplinka,/įrankių iškvietimai arba integracijos |
| `03-GettingStarted/15-mcp-apps/code/typescript/my-app` | npm paketas NEPAVYKO | NEPAVYKO | Kūrimas sėkmingas; deklaruotas testas yra nepavykstantis pakaitinis testas |
| `03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host` | npm paketas NEPAVYKO | UŽBLOKUOTA | Švarų diegimą blokavo nepasiekiamas būtinas veidrodinės saugyklos artefaktas |
| `03-GettingStarted/samples/csharp/src` | Vykdymo aplinka NEPATIKRINTA; tik statinis inventorius | UŽBLOKUOTA | Nevisiškai išbandyta būtina švari, tik README paremta sąranka, vykdymo aplinka,/įrankių iškvietimai arba integracijos |
| `03-GettingStarted/samples/java/calculator` | Vykdymo aplinka NEPATIKRINTA; tik statinis inventorius | UŽBLOKUOTA | Nevisiškai išbandyta būtina švari, tik README paremta sąranka, vykdymo aplinka,/įrankių iškvietimai arba integracijos |
| `03-GettingStarted/samples/javascript` | npm paketas PRAĖJO; stdio PRAĖJO (2025-11-25) | IŠTAISYTA | Atkurta stdout protokolo klaida ištaisyta; aritmetikos ir dalybos iš nulio regresijos bandymas sėkmingas |
| `03-GettingStarted/samples/python` | stdio PRAĖJO (2026-07-28); 2 pytest testai ir tiesioginiai protokolo/funkcijų patikrinimai PRAĖJO | PRAĖJO | Skaičiuotuvo stdio patikrinimai sėkmingi; tai nėra bendras atitikties sertifikavimas |
| `03-GettingStarted/samples/rust` | Vykdymo aplinka NEPATIKRINTA; tik statinis inventorius | UŽBLOKUOTA | Nevisiškai išbandyta būtina švari, tik README paremta sąranka, vykdymo aplinka,/įrankių iškvietimai arba integracijos |
| `03-GettingStarted/samples/typescript` | npm paketas PRAĖJO; stdio PRAĖJO (2025-11-25) | IŠTAISYTA | Atkurta stdout protokolo klaida ištaisyta; aritmetikos ir dalybos iš nulio regresijos bandymas sėkmingas |
| `04-PracticalImplementation/samples/csharp/src/AppHost` | Vykdymo aplinka NEPATIKRINTA; tik statinis inventorius | UŽBLOKUOTA | Nevisiškai išbandyta būtina švari, tik README paremta sąranka, vykdymo aplinka,/įrankių iškvietimai arba integracijos |
| `04-PracticalImplementation/samples/csharp/src/Calculator` | Vykdymo aplinka NEPATIKRINTA; tik statinis inventorius | UŽBLOKUOTA | Nevisiškai išbandyta būtina švari, tik README paremta sąranka, vykdymo aplinka,/įrankių iškvietimai arba integracijos |
| `04-PracticalImplementation/samples/csharp/src/ServiceDefaults` | Vykdymo aplinka NEPATIKRINTA; tik statinis inventorius | UŽBLOKUOTA | Nevisiškai išbandyta būtina švari, tik README paremta sąranka, vykdymo aplinka,/įrankių iškvietimai arba integracijos |
| `04-PracticalImplementation/samples/java/containerapp` | Vykdymo aplinka NEPATIKRINTA; tik statinis inventorius | UŽBLOKUOTA | Nevisiškai išbandyta būtina švari, tik README paremta sąranka, vykdymo aplinka,/įrankių iškvietimai arba integracijos |
| `04-PracticalImplementation/samples/javascript` | npm paketas PRAĖJO; stdio PRAĖJO (2025-11-25) | UŽBLOKUOTA | stdio dūmų bandymas sėkmingas; tai nėra visapusiškas README/debesijos/HTTP tikrinimas |
| `04-PracticalImplementation/samples/python` | stdio PRAĖJO (2026-07-28) | UŽBLOKUOTA | stdio dūmų bandymas sėkmingas; tai nėra visapusiškas README/debesijos/HTTP tikrinimas |
| `04-PracticalImplementation/samples/typescript` | npm paketas PRAĖJO; stdio PRAĖJO (2025-11-25) | UŽBLOKUOTA | stdio dūmų bandymas sėkmingas; tai nėra visapusiškas README/debesijos/HTTP tikrinimas |
| `05-AdvancedTopics` | Vykdymo aplinka NEPATIKRINTA; tik statinis inventorius | UŽBLOKUOTA | Nevisiškai išbandyta būtina švari, tik README paremta sąranka, vykdymo aplinka,/įrankių iškvietimai arba integracijos |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Vykdymo aplinka NEPATIKRINTA; tik statinis inventorius | UŽBLOKUOTA | Nevisiškai išbandyta būtina švari, tik README paremta sąranka, vykdymo aplinka,/įrankių iškvietimai arba integracijos |
| `05-AdvancedTopics/mcp-oauth2-demo` | Vykdymo aplinka NEPATIKRINTA; tik statinis inventorius | UŽBLOKUOTA | Nevisiškai išbandyta būtina švari, tik README paremta sąranka, vykdymo aplinka,/įrankių iškvietimai arba integracijos |
| `05-AdvancedTopics/web-search-mcp` | Vykdymo aplinka NEPATIKRINTA; tik statinis inventorius | UŽBLOKUOTA | Nevisiškai išbandyta būtina švari, tik README paremta sąranka, vykdymo aplinka,/įrankių iškvietimai arba integracijos |
| `08-BestPractices/reliability-sidecars/python` | 6 unittest atvejai PRAĖJO | PRAĖJO | Išbandytas dokumentuotas vietinio patikimumo scenarijus; integracija su priglobta paslauga neteigta |
| `09-CaseStudy/docs-mcp/solution/python` | Vykdymo aplinka NEPATIKRINTA; tik statinis inventorius | UŽBLOKUOTA | Nevisiškai išbandyta būtina švari, tik README paremta sąranka, vykdymo aplinka,/įrankių iškvietimai arba integracijos |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code` | Vykdymo aplinka NEPATIKRINTA; tik statinis inventorius | UŽBLOKUOTA | Nevisiškai išbandyta būtina švari, tik README paremta sąranka, vykdymo aplinka,/įrankių iškvietimai arba integracijos |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp` | stdio PRAĖJO (2026-07-28) | UŽBLOKUOTA | stdio dūmų bandymas sėkmingas; tai nėra visapusiškas README/debesijos/HTTP tikrinimas |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/inspector` | npm paketas PRAĖJO | UŽBLOKUOTA | Kūrimo/ir diegimo patikrinimai sėkmingi; visapusiška pavyzdžių/integravimo aprėptis tebėra neišsami |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server` | stdio UŽBLOKUOTA (2026-07-28) | UŽBLOKUOTA | Aptikimas/bandomoji orų funkcija sėkminga; išoriniai Git ir VS Code įrankiai sąmoningai nekviesti |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/inspector` | npm paketas PRAĖJO | UŽBLOKUOTA | Kūrimo/ir diegimo patikrinimai sėkmingi; visapusiška pavyzdžių/integravimo aprėptis tebėra neišsami |
| `11-MCPServerHandsOnLabs/00-Introduction` | Vykdymo aplinka NEPATIKRINTA; tik statinis inventorius | UŽBLOKUOTA | Nevisiškai išbandyta būtina švari, tik README paremta sąranka, vykdymo aplinka,/įrankių iškvietimai arba integracijos |
| `11-MCPServerHandsOnLabs/01-Architecture` | Vykdymo aplinka NEPATIKRINTA; tik statinis inventorius | UŽBLOKUOTA | Nevisiškai išbandyta būtina švari, tik README paremta sąranka, vykdymo aplinka,/įrankių iškvietimai arba integracijos |
| `11-MCPServerHandsOnLabs/02-Security` | Vykdymo aplinka NEPATIKRINTA; tik statinis inventorius | UŽBLOKUOTA | Nevisiškai išbandyta būtina švari, tik README paremta sąranka, vykdymo aplinka,/įrankių iškvietimai arba integracijos |
| `11-MCPServerHandsOnLabs/03-Setup` | Vykdymo aplinka NEPATIKRINTA; tik statinis inventorius | UŽBLOKUOTA | Nevisiškai išbandyta būtina švari, tik README paremta sąranka, vykdymo aplinka,/įrankių iškvietimai arba integracijos |
| `11-MCPServerHandsOnLabs/04-Database` | Vykdymo aplinka NEPATIKRINTA; tik statinis inventorius | UŽBLOKUOTA | Nevisiškai išbandyta būtina švari, tik README paremta sąranka, vykdymo aplinka,/įrankių iškvietimai arba integracijos |
| `11-MCPServerHandsOnLabs/05-MCP-Server` | Vykdymo aplinka NEPATIKRINTA; tik statinis inventorius | UŽBLOKUOTA | Nevisiškai išbandyta būtina švari, tik README paremta sąranka, vykdymo aplinka,/įrankių iškvietimai arba integracijos |
| `11-MCPServerHandsOnLabs/06-Tools` | NEPATIKRINTA vykdymo aplinka; atlikta tik statinė inventorizacija | UŽBLOKUOTA | Reikalinga švari tik README pagrįsta sąranka, vykdymo aplinkos/įrankių iškvietimai arba integracijos nebuvo visiškai išbandyti |
| `11-MCPServerHandsOnLabs/07-Semantic-Search` | NEPATIKRINTA vykdymo aplinka; atlikta tik statinė inventorizacija | UŽBLOKUOTA | Reikalinga švari tik README pagrįsta sąranka, vykdymo aplinkos/įrankių iškvietimai arba integracijos nebuvo visiškai išbandyti |
| `11-MCPServerHandsOnLabs/08-Testing` | NEPATIKRINTA vykdymo aplinka; atlikta tik statinė inventorizacija | UŽBLOKUOTA | Reikalinga švari tik README pagrįsta sąranka, vykdymo aplinkos/įrankių iškvietimai arba integracijos nebuvo visiškai išbandyti |
| `11-MCPServerHandsOnLabs/09-VS-Code` | NEPATIKRINTA vykdymo aplinka; atlikta tik statinė inventorizacija | UŽBLOKUOTA | Reikalinga švari tik README pagrįsta sąranka, vykdymo aplinkos/įrankių iškvietimai arba integracijos nebuvo visiškai išbandyti |
| `11-MCPServerHandsOnLabs/10-Deployment` | NEPATIKRINTA vykdymo aplinka; atlikta tik statinė inventorizacija | UŽBLOKUOTA | Reikalinga švari tik README pagrįsta sąranka, vykdymo aplinkos/įrankių iškvietimai arba integracijos nebuvo visiškai išbandyti |
| `11-MCPServerHandsOnLabs/11-Monitoring` | NEPATIKRINTA vykdymo aplinka; atlikta tik statinė inventorizacija | UŽBLOKUOTA | Reikalinga švari tik README pagrįsta sąranka, vykdymo aplinkos/įrankių iškvietimai arba integracijos nebuvo visiškai išbandyti |
| `11-MCPServerHandsOnLabs/12-Best-Practices` | NEPATIKRINTA vykdymo aplinka; atlikta tik statinė inventorizacija | UŽBLOKUOTA | Reikalinga švari tik README pagrįsta sąranka, vykdymo aplinkos/įrankių iškvietimai arba integracijos nebuvo visiškai išbandyti |

<!-- /audit:sample-results -->

### Komandos ir stebėta išvestis

| Patikra | Komandos | Stebėti įrodymai |
|---|---|---|
| npm projekto patikros | Kiekviename iš 17 projektų: `npm ci --ignore-scripts --no-audit --no-fund`, apibrėžta build komanda ir apibrėžti testai, jei jų yra | 14 komandų rinkinių pavyko, 3 nepavyko. Dauguma projektų neturi testų. Gyvavimo ciklo scenarijai buvo sąmoningai išjungti, todėl tai nėra pažodinis visų README sąrankos procedūrų vykdymas. |
| Skaičiuotuvo regresija | JavaScript `npm test`; TypeScript `npm test` kompiliuoja, tada vykdo bendrą testą | Abu pavyko. Prieš pataisymą paleidimo metu išvestas stdout tekstas sukėlė JSON analizės klaidą. Patikrinti visi keturi aritmetikos įrankiai ir dalyba iš nulio. |
| TypeScript autentifikavimas | `npm run build` ir `npm test` | Kompiliavimas ir 12 testų pavyko. Išorinio autorizavimo teikėjo prisijungimas nebuvo išbandytas. |
| Python skaičiuotuvas | `python -m pytest -q`; esami `test_calculator.py` | du pytest testai ir tiesioginės protokolo/funkcijų patikros pavyko. |
| Patikimumo papildomas komponentas | `python -m unittest discover` jo pavyzdžio kataloge | Pavyko atlikti šešis testus, įskaitant nesėkmės/ir paleidimo iš naujo/bei lygiagretumo atvejus. |
| Stdio protokolo greitoji patikra | Sesijos vietinis `smoke-stdio.py` paleidžia kiekvieną serverį ir siunčia JSON-RPC | 14 PAVYKO, 1 UŽBLOKUOTA. Išbandytas aptikimas arba senasis inicijavimas, pakartotinis įrankių sąrašo pateikimas, peržiūrėti saugūs įrankių iškvietimai, pateikti ištekliai/šablonai ir raginimai. Patikrinti reikalingi naujieji `resultType` ir talpyklos laukai. |
| Python sintaksė | Išanalizuoti visus stebimus angliškus Python failus naudojant `ast.parse` | Išanalizuoti 39 failai. Tai nepatvirtina vykdymo aplinkos teisingumo. |
| Laboratorijos užrakto atkūrimas | `python -m uv sync --project <lab> --frozen --offline --no-dev --python <audit-python>` | Atkurti abu galutiniai kanoniniai užraktai; po 38 paketus. Greitosios patikros naudojo būtent šias laboratorijos aplinkas. |

Išplėstiniai TypeScript ir MCP Apps my-app projektai kompiliuojami, bet jų apibrėžti
test scenarijai yra neveikiantys pakaitalai. Basic-host negali užbaigti švaraus
diegimo, nes sukonfigūruotas veidrodis grąžina 404 atsakymą į reikalingą artefaktą.
Neslėpkite šių nesėkmių ir neteigkite, kad pavyzdžiai visiškai išbandyti.

Izoliuotiems audito įrankiams naudotos Node 24.23.0 ir Python 3.13.14 versijos. Kompiuteryje
buvo .NET vykdymo aplinka, bet nebuvo .NET SDK, taip pat nebuvo Java/Maven ar Rust/Cargo įrankių grandinės.
Šie kompiliavimai, testai, savieji skeneriai ir tiesioginės protokolo patikros yra **NEPATIKRINTI**.
Bendrame kompiuteryje nebuvo atlikta jokių visuotinių vykdymo aplinkos pakeitimų.

Debesija grindžiamas kodas, modelių atsisakymas/diegimo pasiekiamumas, Azure
konfigūracija, tiesioginiai OAuth teikėjų srautai, duomenų bazės RLS izoliacija, VS Code
sąveika ir HTTP veikimas už autentifikavimo testų ribų lieka **NEPATIKRINTI**.
Jokių prisijungimo duomenų nepateikta. Negalima manyti, kad diegimo pseudonimai yra
kanoniniai modelių ID. Ne kiekvienas README fragmentas buvo kompiliuotas ar palygintas su
jo realizacija, o trūkstami greitieji testai nebuvo įtraukti į visas laboratorijas.

## Saugumo išvados

### Turinio peržiūra

Šaltinio [saugumo vadove](./02-Security/mcp-security-best-practices.md)
jau aptariamas žetono auditorijos tikrinimas, duomenų neperdavimas, su iškvietėju susietos nuorodos,
mažiausios privilegijos, įvesties ribos, įrankių aprašų pakeitimai ir tarpinio serverio sutikimas.
Pavyzdyje [auth](./02-Security/samples/cimd-dcr-auth/README.md) atskiriama
išteklių serverio validavimo ir kliento/autorizavimo serverio atsakomybė,
pirmenybė teikiama CIMD, aprašyti PKCE ir SSRF valdikliai, atlikti JWT ir
apimties testai. Šie pastebėjimai nėra išsami visų saugumo fragmentų peržiūra.

<!-- audit:security-coverage -->

| Tema | Įvertinimas | Failo/eilutės įrodymai |
|---|---|---|
| OAuth 2.1 / PKCE | Yra autentifikavimo sąrankoje; tiesioginis teikėjo srautas NEPATIKRINTAS | `02-Security/samples/cimd-dcr-auth/README.md:88` |
| Apsaugotų išteklių metaduomenys ir išteklių indikatoriai | Yra autentifikavimo gairėse; sąveika tarp teikėjų NEPATIKRINTA | `02-Security/samples/cimd-dcr-auth/README.md:25`; `02-Security/samples/cimd-dcr-auth/README.md:160` |
| Auditorijos tikrinimas / duomenų neperdavimas | Yra; JWT/apimties testai autentifikavimo pavyzdyje pavyksta | `02-Security/mcp-security-best-practices.md:42` |
| RFC 9207 išdavėjo tikrinimas | Pataisyta sąlyginė taisyklė dėl trūkstamo išdavėjo; kliento naršyklės srautas NEPATIKRINTAS | `01-CoreConcepts/mcp-2026-07-28.md:184` |
| Pirmenybė teikiama CIMD / DCR nebenaudojamas | Yra; mechanizmo klasifikavimas išbandytas | `02-Security/samples/cimd-dcr-auth/README.md:7` |
| Pavaduotojo painiojimas | Yra; visas tarpinio serverio įgyvendinimas NEPATIKRINTAS | `02-Security/mcp-security-best-practices.md:124` |
| SSRF | Dokumentuota kaip autorizavimo serverio atsakomybė; įgyvendinimo aprėptis NEPATIKRINTA | `02-Security/samples/cimd-dcr-auth/README.md:263` |
| Sesijų ir nuorodų užgrobimas | Nuorodoms taikoma; visos išlaikytos senosios sesijos NEPATIKRINTOS | `02-Security/mcp-security-best-practices.md:56` |
| Raginimų injekcija, užnuodijimas ir „rug pull“ atakos | Ribos/metaduomenų pakeitimų valdikliai yra; veiksmingumas NEPATIKRINTAS | `02-Security/mcp-security-best-practices.md:76` |
| Mažiausios privilegijos ir įvesties validavimas | Yra; tai neįrodo, kad jų laikomasi kiekviename įterptajame pavyzdyje | `02-Security/mcp-security-best-practices.md:83` |
| Ciklinės sąsajos adresas / Kilmė / DNS perrišimas | NEPATIKRINTA visuose HTTP pavyzdžiuose | `03-GettingStarted/11-simple-auth/README.md:235` |
| Paslapčių tvarkymas ir žetonų/asmens duomenų registravimas | Dalinė skenerio aprėptis; istorija ir visi registravimo keliai NEPATIKRINTI | `02-Security/mcp-security-best-practices.md:45` |
| Entra ID ir duomenų bazės RLS | Peržiūrėtas pasirinktas tekstas; nuomininkų izoliacija ir tiesioginis tapatybės srautas NEPATIKRINTI | `05-AdvancedTopics/mcp-security-entra/README.md:85`; `11-MCPServerHandsOnLabs/02-Security/README.md:80` |

<!-- /audit:security-coverage -->

Pataisytame mokomajame tekste paaiškinamas sąlyginis trūkstamo`iss` atmetimas,
vientisumu apsaugota MRTR būsena ir autorizavimas atliekant kiekvieną nuorodos operaciją.
Duomenų bazės, išplėstiniai OAuth, Entra ID ir kiti dideli įterptieji pavyzdžiai
vis dar turi būti patikrinti vykdymo metu ir eilutė po eilutės semantiškai. Netvirtinama, kad
visas autorizavimas, apvalkalo komandos, SQL, failų keliai, Origin, žetonų registravimas ar asmens duomenų tvarkymas
yra saugūs.

### Kodo peržiūros aprėptis

Šioje aplinkoje pasiekiama saugumo peržiūros pagalbinė priemonė priėmė tik pakeistus
failus ir atsisakė peržiūrėti pradinę būseną, kai pradinis skirtumas buvo tuščias. Todėl
jos atsakymas apie tuščią skirtumą **nėra** pradinės būsenos pažeidžiamumų vertinimas.
Čia neteigiama, kad nepriklausomai patvirtintas naujas pradinis šaltinio pažeidžiamumas.

| # | Rimtumas | Failas | Eilutės | Pažeidžiamumas | Patikimumas |
|---|----------|------|-------|---------------|------------|

Tuščia lentelė reiškia **neužbaigtą pradinės būsenos peržiūrą,**, o ne tai, kad saugykla nekelia jokios rizikos.
Žinomi priklausomybių įspėjimai išsamiai išvardyti ribotos prieigos įspėjimų registre.
Galimai jautrūs šaltinio radiniai turi būti perduodami MSRC, o ne skelbiami viešose problemose.

### Priklausomybių ir paslapčių skeneriai

| Skeneris | Rezultatas | Aprėpties ribos |
|---|---|---|
| `npm audit --package-lock-only --json` | Bandymas atlikti visų 17 npm manifestų patikrą buvo iš esmės užblokuotas, nes sukonfigūruota audito paslauga grąžino HTTP 429 | Vėliau sėkmingai atliktas auth projekto auditas vis dar nurodo neišspręstą žinomą įspėjimą. Tiesioginė prieiga prie registro nepavyko dėl TLS klaidos. Nesėkmė nereiškia, kad pažeidžiamumų nėra; naujų įspėjimų aprėptis lieka nepatikrinta. |
| `pip-audit` | Visose penkiose Python manifestų/rezoliucijos tikslinėse aplinkose žinomų pažeidžiamumų nenustatyta | Skaičiuotuvo aplinka, išplėstiniai reikalavimai, apriboti atvejo analizės reikalavimai ir abi tikslios užšaldytos laboratorijos aplinkos. Įrankių aplinkoje iš pradžių pasenusi pip versija buvo atnaujinta izoliuotoje aplinkoje ir patikrinta iš naujo. Tai naujos priklausomybių rezoliucijos arba tikslios aplinkų patikros, kaip nurodyta, o ne visų istorinių užraktų skenavimas. |
| NuGet savasis skenavimas | **NEPATIKRINTA** | `dotnet list package --vulnerable --include-transitive` reikalingas trūkstamas SDK. |
| OWASP dependency-check | **NEPATIKRINTA** | Java/Maven įrankių nėra. |
| `cargo audit` | **NEPATIKRINTA** | Rust/Cargo įrankių nėra. Dokumentuoti keturi Rust įspėjimai. |
| `govulncheck` | Netaikoma | Go manifestų neaptikta. |
| Gitleaks 8.30.1 | Trys redaguoti darbiniame medyje rasti kandidatai | Atliekant privatų pirminį vertinimą nustatyta, kad viena apvalkalo komandų substitucija nėra paslaptis, o du dokumentacijos JWT yra pasibaigusio galiojimo. Parašo galiojimas ir tai, ar šiuo metu šie žetonai priimami, lieka nepatikrinta; nė vienas nepatvirtintas kaip galiojantis prisijungimo duomuo. Sugeneruoti vertimai, priklausomybės ir kompiliavimo rezultatai neįtraukti. Git istorija nebuvo skenuota. |

Atlikus papildomus skenavimus, nebuvo patvirtinta jokių naujų programos įspėjimų, išskyrus aktyviajame registre nurodytus
įspėjimus. Neužbaigti savųjų komponentų skenavimai reiškia, kad tai nėra
įrodymas, jog GitHub aptiko visas problemas. Jei kandidatas yra tikras prisijungimo duomuo, laikykite
jį pažeistu: savininkas turi nedelsdamas jį pakeisti ir nuspręsti dėl istorijos
perrašymo. Nekopijuokite žetonų reikšmių į problemas, PR ar šią ataskaitą.

### Saugyklos saugos nustatymai

Nustatymai tik peržiūrėti; nė vienas nebuvo pakeistas.

| Nustatymas | Pastebėjimas | Rekomenduojamas veiksmas |
|---|---|---|
| Dependabot įspėjimai | Veikianti skaitymo prieiga prie 185 aktyvių įspėjimų; nustatymų galinis punktas grąžino HTTP 404 | Administratorius turėtų patvirtinti nustatymus ir po sujungimų leisti perskaičiuoti. |
| Saugos naujinimai | **NEPATIKRINTA: HTTP 404** | Reikalingas administratoriaus patvirtinimas; tai, kad nėra atvirų Dependabot PR, neįrodo, jog naujinimai išjungti. |
| Versijų naujinimai | Nerasta stebimų `.github/dependabot.yml` arba `.yaml` failų | Prižiūrėtojui peržiūrėjus, įtraukite aprėptį kiekvienam manifestų katalogui ir ekosistemai. |
| Numatytoji CodeQL sąranka/kalbos | **NEPATIKRINTA: HTTP 403**, reikalinga administratoriaus autorizacija; nerasta stebimos CodeQL darbo eigos | Patvirtinkite faktinę konfigūraciją ir esamų kalbų aprėptį. |
| Paslapčių skenavimas/įkėlimo apsauga | **NEPATIKRINTA**: įspėjimų galinis punktas grąžino 404, saugyklos saugumo nustatymų atsakyme nėra | Administratorius turi atskirti išjungtas funkcijas nuo nepakankamų prieigos teisių. |
| Privatus pranešimas apie pažeidžiamumą | API aiškiai grąžino `enabled: false` | Suderinkite politiką su prižiūrėtojais; dokumentuose nurodytas pranešimo kanalas yra MSRC. Be patvirtinimo neįjunkite konkuruojančio pranešimų teikimo kanalo. |

## Dokumentacijos problemos

Nuorodų tikrintuvas išanalizavo **158 angliškus Markdown failus**, ir rado **599 vietinių
nuorodų pasikartojimų** bei **601 unikalų išorinį adresą** iki naujosios ataskaitos.
Jis aptiko 583 esamus vietinius kelius ir 16 trūkstamų kelių pasikartojimų. Išorinių
rezultatų: 530 pasiekiami, 34 atsakymai HTTP 404/ir 410 kandidatų patvirtinti GET užklausa,
27 nepatikrinti HTTP atsakymai, 9 tinklo klaidos ir 1 praleistas pavyzdinis/vietinis URL.
Autentifikavimo ar nuo konteksto priklausantis 404 atsakymas nebūtinai reiškia, kad išteklius panaikintas.

<!-- audit:links -->

| Šaltinis | Paskirties vieta | Radimas |
|---|---|---|
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/tasks.json` | Trūkstamas kelias (4 pasikartojimai) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/launch.json` | Trūkstamas kelias (2 pasikartojimai) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.aitk/mcp.json` | Trūkstamas kelias (2 pasikartojimai) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/tasks.json` | Trūkstamas kelias (4 pasikartojimai) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/launch.json` | Trūkstamas kelias (2 pasikartojimai) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.aitk/mcp.json` | Trūkstamas kelias (2 pasikartojimai) |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/prompt-shield | GET grąžino 404; pakaitalas NEPATIKRINTAS |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/rest/api/contentsafety/ | GET grąžino 404; pakaitalas NEPATIKRINTAS |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-csharp | GET grąžino 404; pakaitalas NEPATIKRINTAS |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-client-libraries-rest-api | GET grąžino 404; pakaitalas NEPATIKRINTAS |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/best-practices | GET grąžino 404; pakaitalas NEPATIKRINTAS |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/example-scenario/confidential/end-to-end-encryption | GET grąžino 404; pakaitalas NEPATIKRINTAS |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/guide/responsible-ai/responsible-ai-overview | GET grąžino 404; pakaitalas NEPATIKRINTAS |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/devsecops | GET grąžino 404; pakaitalas NEPATIKRINTAS |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/infrastructure-security | GET grąžino 404; pakaitalas NEPATIKRINTAS |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/mcp-container-ts/mcp-container-ts/ | GET grąžino 404; pakaitalas NEPATIKRINTAS |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/openai-mcp-agent-dotnet/openai-mcp-agent-dotnet/ | GET grąžino 404; pakaitalas NEPATIKRINTAS |
| `03-GettingStarted/02-client/README.md` | https://github.com/modelcontextprotocol/csharp-sdk/blob/main/src/ModelContextProtocol/Client/ | GET grąžino 404; pakaitalas NEPATIKRINTAS |
| `03-GettingStarted/03-llm-client/README.md` | https://platform.openai.com/docs/libraries/rust#rust | GET grąžino 404; pakaitalas NEPATIKRINTAS |
| `04-PracticalImplementation/README.md` | https://github.com/orgs/modelcontextprotocol/discussions/246 | GET grąžino 404; pakaitalas NEPATIKRINTAS |
| `05-AdvancedTopics/README.md` | https://learn.microsoft.com/en-us/ai-services/ | GET 404; pakaitalas NEPATVIRTINTAS |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/context-window | GET 404; pakaitalas NEPATVIRTINTAS |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://www.microsoft.com/en-us/research/blog/retrieval-augmented-generation-rag-and-frontier-models/ | GET 404; pakaitalas NEPATVIRTINTAS |
| `06-CommunityContributions/README.md`; `11-MCPServerHandsOnLabs/README.md`; `11-MCPServerHandsOnLabs/README.md`; `12-tooling/README.md`; `12-tooling/README.md`; `README.md` | https://github.com/orgs/modelcontextprotocol/discussions | GET 404; pakaitalas NEPATVIRTINTAS |
| `07-LessonsfromEarlyAdoption/README.md`; `07-LessonsfromEarlyAdoption/README.md`; `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md` | https://github.com/microsoft/files-mcp-server | GET 404; pakaitalas NEPATVIRTINTAS |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`; `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://code.visualstudio.com/docs/copilot/copilot-mcp | GET 404; pakaitalas NEPATVIRTINTAS |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://devblogs.microsoft.com/azure-sql/introducing-mssql-mcp-server/ | GET 404; pakaitalas NEPATVIRTINTAS |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md`; `11-MCPServerHandsOnLabs/09-VS-Code/README.md` | https://modelcontextprotocol.io/docs/best-practices | GET 404; pakaitalas NEPATVIRTINTAS |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://modelcontextprotocol.io/docs/sdk/python | GET 404; pakaitalas NEPATVIRTINTAS |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://code.visualstudio.com/docs/ai/ai-toolkit | GET 404; pakaitalas NEPATVIRTINTAS |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md`; `11-MCPServerHandsOnLabs/06-Tools/README.md` | https://www.postgresql.org/docs/current/security.html | GET 404; pakaitalas NEPATVIRTINTAS |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md` | https://docs.microsoft.com/azure/architecture/patterns/multitenancy | GET 404; pakaitalas NEPATVIRTINTAS |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://platform.openai.com/docs/guides/embeddings/what-are-embeddings | GET 404; pakaitalas NEPATVIRTINTAS |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://www.pinecone.io/learn/vector-search-optimization/ | GET 404; pakaitalas NEPATVIRTINTAS |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://weaviate.io/blog/vector-search-best-practices | GET 404; pakaitalas NEPATVIRTINTAS |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://blog.vespa.ai/hybrid-search/ | GET 404; pakaitalas NEPATVIRTINTAS |
| `11-MCPServerHandsOnLabs/11-Monitoring/README.md` | https://cloud.google.com/architecture/framework/reliability/monitoring-alerting-logging | GET 404; pakaitalas NEPATVIRTINTAS |
| `11-MCPServerHandsOnLabs/12-Best-Practices/README.md`; `12-tooling/01-copilot-app/README.md` | https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail/discussions | GET 404; pakaitalas NEPATVIRTINTAS |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/watchers | GET 404; pakaitalas NEPATVIRTINTAS |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/stargazers | GET 404; pakaitalas NEPATVIRTINTAS |

<!-- /audit:links -->

Neapima išsamaus neapdorotų HTML nuorodų, antraščių inkarų, dinamiškai generuojamų URL ir URL, esančių
aptvertuose pavyzdžiuose, patikrinimo. Ribotos prieigos įrodymuose išsaugoti
visi URL/šaltinio susiejimai. Pakaitinis URL nebuvo spėjamas vien tam, kad būtų nutildyta
patikra.

Pagrindiniame README ir mokymosi vadove dabar pateikiamos nuorodos į šį auditą ir atskiriami senieji
pavyzdžiai nuo dabartinio SDK prieinamumo. Pakeitimai taip pat įrašyti pakeitimų žurnale.
Abiejuose skaičiuotuvų README dokumentuose aprašytas tikrasis senasis protokolas, testavimas ir
stderr reikalavimai. Kiti fragmentai ir visa mokymo programa dar nėra
išsamiai sutikrinti su kiekviena pakeista priklausomybe.

PR #1279 padidina pirmojo serverio, kliento ir LLM kliento TypeScript README
minimalią Node.js versiją iki 20, kad ji atitiktų užrakintą Hono adapterį, o ne žadėtų
suderinamumą su Node.js 18. Visi užrakinti šių projektų Node versijų intervalai
apima 20.0.0; tai metaduomenų patikra, o ne vykdymas su Node.js 20.

## Prioritetiniai taisomieji veiksmai

| Prioritetas | Veiksmas | Atsakingas modulis/vaidmuo | Apimtis |
|---|---|---|---|
| Kritinis | Peržiūrėti ir sujungti tris apibrėžtos apimties PR, tada dar kartą patikrinti įspėjimus; nemanyti, kad jie užsidarys automatiškai | 02, 03 ir 10 modulių prižiūrėtojai | M |
| Kritinis | Išspręsti likusias patariamųjų pranešimų grupes ir patikrinti kiekvieną paveiktą kelią; kliūtys nurodytos ribotos prieigos registre | 03, 04 ir 10 modulių bei Rust pavyzdžių prižiūrėtojai | L |
| Aukštas | Konfidencialiai įvertinti galimas paslaptis ir neprieinamus paslapčių skenavimo įspėjimus; keisti duomenis tik nustačius tikrus prisijungimo duomenis | Saugyklos saugumo atsakingasis, prisijungimo duomenų savininkai | M |
| Aukštas | Užbaigti pradinę šaltinio saugumo peržiūrą, vietinių ekosistemų skenavimą, HTTP patikras ir debesijos/duomenų bazių patikras bei švarius diegimus, atliekamus tik pagal README | Visų pavyzdžių savininkai | L |
| Aukštas | Perkelti senuosius SDK pavyzdžius ir atlikti protokolo lygmens regresijos testus; aiškiai žymėti juos kaip senuosius, kol tai nebus patikrinta | 03, 04, 09 ir 10 moduliai | L |
| Vidutinis | Pakeisti neveikiančius bandomuosius testus ir pridėti trūkstamus greituosius testus; surinkti kiekvieno pavyzdžio vykdymo įrodymus | 03 modulis ir likusios praktinės užduotys | L |
| Vidutinis | Prieš bet kokį pagrįstą atmetimą sutikrinti tris pasenusius įspėjimus su numatytosios šakos priklausomybių diagramomis | Saugyklos saugumo administratorius | S |
| Vidutinis | Patvirtinti saugumo nustatymus ir, prižiūrėtojui peržiūrėjus, pridėti versijų atnaujinimų aprėptį | Saugyklos administratoriai | M |
| Žemas | Sutaisyti patvirtintas vietines nuorodas ir patikrinti pakaitalus išoriniams URL, grąžinantiems 404 | 02–12 moduliai ir pagrindinė navigacija | M |
| Žemas | Patvirtinus ir sujungus anglų kalbos šaltinio pakeitimus, iš naujo sugeneruoti vertimus | Vertimų automatizavimo atsakingieji | S |

## Žmonių sprendimai

- Paskirti atsakingus savininkus neišspręstoms įspėjimų grupėms ir neužbaigtam pavyzdžių
  vykdymui; šiame pranešime nurodyti vaidmenys nėra konkrečių žmonių paskyrimai.
- Nuspręsti, ar išsaugoti senąsias pamokas, ar skirti lėšų visiškai patikrintam SDK perkėlimui.
- Atkurti prieigą prie neprieinamų pataisytų artefaktų arba pasirinkti palaikomus
  pakaitalus, atlikus suderinamumo peržiūrą. Neapeiti sertifikatų patikrų.
- Sprendimus dėl įspėjimų atmetimo priimti tik peržiūrėjus ribotos prieigos taikytinumo
  įrodymus; šiame audite tai nebuvo daroma.
- Jei kuri nors galima paslaptis yra tikra, pakeisti ją ir nuspręsti, ar reikia
  perrašyti istoriją. Prisijungimo duomenys nebuvo keičiami ir nebuvo atlikta jokių destruktyvių veiksmų su istorija.
- Paprašyti administratoriaus patikrinti neprieinamus skenerio nustatymus ir nuspręsti, ar
  ataskaitų teikimo išjungimas privačiu režimu pagal MSRC politiką yra tyčinis.
- Pateikti patvirtintas debesijos/duomenų bazių testavimo aplinkas ir prisijungimo duomenis per
  saugius kanalus likusiems tiesioginiams patikrinimams atlikti.

## Įrodymai ir išvada

Audito sesijoje saugomi laiko žymomis pažymėti įspėjimų eksportai prieš/ir po to, API klaidos,
oficialūs leidimų metaduomenys, inventoriaus ir pin JSON failai, npm komandų žurnalai,
`pip-audit` išvestys, tikslūs stdio užklausų patikros rezultatai, nuorodų patikros rezultatai ir
redaguota Gitleaks ataskaita. Ribotos prieigos papildomame dokumente pateikiamos nuorodos į šiuos artefaktus
neįtraukiant į saugyklą prisijungimo duomenų ar neapdorotų autentifikuotų saugumo įrašų.

**Atitinka naujausią MCP specifikaciją: iš dalies. Ar visi pavyzdžiai veikia:
nenustatyta. Ar saugu: nenustatyta.** Pagrindas atnaujintas, o
konkrečios mokymo ir skaičiuotuvų klaidos ištaisytos, tačiau nustatyta, kad aštuoni
serveriai vis dar naudoja senąjį protokolą, o didelė vykdymo/saugumo patikrų aprėpties dalis
nepatvirtinta. Paskutinė tiesioginė užklausa vis dar rodo **185 atvirus Dependabot įspėjimus:
21 kritinį, 45 aukšto, 97 vidutinio ir 22 žemo prioriteto**. Trys PR vietoje naujai perkelia 149 pirminius
įspėjimų atvejus už nurodytų intervalų ribų; dar trys aktyvūs įspėjimai jau buvo išspręsti audituotoje main šakoje, o 33 atvejai vietoje tebėra paveikti arba neišspręsti
vietoje tebėra paveikti arba neišspręsti
Paslapčių skenavimo skaičiai nežinomi, o ne lygūs nuliui.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->