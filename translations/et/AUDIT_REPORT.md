# MCP õppekava valideerimise audit

> **Ajalooline lähteolukord, 2. detsember 2026:** See osaline aruanne säilitab
> algsed auditi hetktõmmised ja näidistulemused; see ei ole praeguse migratsiooni
> olekuaruanne ega turvalisuse kinnitus. Vt
> [paranduste aruanne](./REMEDIATION_REPORT.md) hilisemate muudatuste, praeguse
> kontrollitud katvuse ja allesjäänud takistuste kohta. See kaasnev aruanne esitatakse
> eraldi [PR-is #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281);
> selle suhteline link toimib alles pärast selle PR-i ühendamist.
>
> **Parandus, 3. detsember 2026:** koordineeriva auditi kontroll
> iga kirje tegeliku oleku kohta tuvastas, et mõlemas 185 kirjet sisaldanud ekspordis oli
> **184 avatud hoiatust** (21 kriitilist, 45 kõrget, 96 keskmist, 22 madalat) ja üks keskmise tasemega
> hoiatus oli juba 23. oktoobril, enne seda auditit, parandatud. Sõltumatu
> lehekülgede kaupa tehtud päring kinnitas need olekud. 184 hoiatuse arvuga tõuketeavitus oli
> õige; 185 tagastatud kirjet ei tähendanud 185 avatud hoiatust. Ühtegi aktiivset sulgemist
> kavandatud paranduste arvele ei kirjutata. Allpool toodud algsed arvud säilitatakse
> ajaloolise aruandlusena, mitte praeguse oleku parandatud koguarvudena; vt
> [paranduste aruanne](./REMEDIATION_REPORT.md) lõpliku kooskõlastuse kohta.
> suletud Dependaboti
> hoiatusi, avatud koodianalüüsi hoiatusi ega hoidla turvateateid ei leitud; need arvud
> ei tõenda skanneri katvust. Salajaste andmete skannimine
> tagastas HTTP 404 ja turbesätted HTTP 403/404, seega jäävad need
> olekusse **KINNITAMATA**. Avatud PR-ides olevad parandused ei tähenda aktiivsete hoiatuste sulgemist.

## Kokkuvõte

**Olek: osaline; mitte turvalisuse kinnitus.** See audit algas kuupäeval
`main` kell `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b` 2. detsembril
2026. Genereeritud tõlked ja tõlgitud pildid jäeti välja.
Paranduste kirjeldused viitavad ettevalmistatud tõmbetaotlustele, mitte juba
ühendatud muudatustele `main`.

Praegune spetsifikatsioon on endiselt **2026-07-28**. Mitmes testitud näites
kasutatakse seda redaktsiooni; kaheksa testitud JavaScripti/TypeScripti serverit kasutavad endiselt läbirääkimistel versiooni
25.11.2025. Need on pärandühilduvuse näited, mitte praeguse protokolli
teostused.

Mõlemas GitHubi lehekülgede kaupa eksporditud hetktõmmises on **185 avatud Dependaboti hoiatust**.
Ühtegi hoiatust ei suletud, ühtegi tõmbetaotlust ei ühendatud ega ühtegi saladust
ei pööratud. Salajaste andmete skannimine polnud kättesaadav; tühi koodianalüüsi hoiatuste
vastus ei tõenda, et CodeQL katab hoidla.

| Tõsidus | Aktiivne enne | Aktiivne pärast | Algsest vahemikust väljas – kohalikult | Auditeeritud põhiharus juba parandatud | Kohalikult endiselt mõjutatud või uuendamata |
|---|---:|---:|---:|---:|---:|
| Kriitiline | 21 | 21 | 4 | 2 | 15 |
| Kõrge | 45 | 45 | 36 | 0 | 9 |
| Keskmine | 97 | 97 | 89 | 1 | 7 |
| Madal | 22 | 22 | 20 | 0 | 2 |
| Kokku | 185 | 185 | 149 | 3 | 33 |

Need on **hoiatuste esinemiskordade arvud**, mitte unikaalsete haavatavuste arv. Kohalikud
vahemikuvõrdlused ei tähenda GitHubi lahendusi, uut kõikehõlmavat turvateadete
skannimist ega tõendit ärakasutatavuse kohta. GitHubi arvud ei muutu enne, kui
hooldajad asjakohased muudatused ühendavad ja GitHub hoiatused uuesti arvutab.

Piiratud juurdepääsuga kaasnev aruanne sisaldab 185-realise hoiatuste registri, algsed
ja lõplikud versioonivõrdlused, turvateadete identifikaatorid, paranduste rühmad, üksikasjalikud
takistused ja täieliku inventari. Autenditud hoiatuste tooreksporte ning
salajaste andmete skannimisel leitud redigeeritud kandidaate ei lisata tahtlikult **sellesse avalikku
hoidlasse**, vastavalt failile [SECURITY.md](./SECURITY.md).
Kaasnev aruanne ja käsutõendid säilitatakse auditi seansiga.

## Lähteolukord

Ametlikke allikaid kontrolliti kuupäeval **2026-12-02 UTC**. Paketi versioon ei ole
protokolli versioon ning väljalasketeade ei tõenda, et näidis kompileerub.

| Komponent | Viimane vaadeldud stabiilne versioon | Allikas ja täpsustus |
|---|---|---|
| MCP spetsifikatsioon | 2026-07-28 | [Spetsifikatsiooni](https://modelcontextprotocol.io/specification), [väljalasketeade](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28), [muudatuste logi](https://modelcontextprotocol.io/specification/2026-07-28/changelog). Täielik lehekülgede kaupa väljalasete ajalugu ei sisaldanud uuemat väljalaset ega RC-d; 2026-07-28-RC eelnes lõplikule väljalaskele. |
| Python `mcp` | 2.3.0 | [Ametlik väljalase](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0); Python 3.10 või uuem. |
| TypeScripti eraldi SDK | 2.4.0 | [Ametlik väljalase](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0); client, server, core ja server-legacy on eraldi paketid. Node-adapteri väljalase on 2.1.2. |
| TypeScripti monoliitne SDK `@modelcontextprotocol/sdk` | 1.32.2 | [Ametlik väljalase](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2). Ärge installige olematut monoliitset SDK versiooni 2.4.0. |
| C# `ModelContextProtocol` | 2.4.0 | [Ametlik väljalase](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0). Käitusaegne täitmine jääb siin kinnitamata. |
| Java SDK | 2.2.0 | [Ametlik väljalase](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0). |
| Spring AI | 2.1.0 | [Ametlik väljalase](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0). Spring AI-l ja selle aluseks oleval Java SDK-l on erinevad versiooninumbrid. |
| Rust `rmcp` | 3.12.1 | [Ametlik väljalase](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1). |
| Go | Puudub | Auditeeritud ingliskeelsetest moodulitest ei leitud jälgitavaid Go sõltuvuste manifestifaile. |
| MCP Inspector | 2.17.0 väljalase | [Ametlik väljalase](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0). Seadistatud npm-peegel teatas versioonist 2.16.0; avaldamiste kooskõla ja Inspector 2.17.0 käivitamine on **KINNITAMATA**. |
| Autoriseerimine | 2026-07-28 | [Ametlikud autoriseerimisnõuded](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization). |
| Turvalisuse parimad tavad | 2026-07-28 | [Ametlikud turvajuhised](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices). |

## Hoiatuste register

Piiratud juurdepääsuga register sisaldab iga aktiivse hoiatuse kohta ühte rida, sh allikat,
numbrit, GHSA-d/CVE-d, tõsidust ja esitatud CVSS-skoori, paketti, ökosüsteemi, manifesti,
moodulit, mõjutatud vahemikku, parandatud versiooni, sõltuvussuhet ja ulatust,
Dependaboti PR-i, vanust UTC-päevades, lähteversioone, lõppversioone ja lahendust.
Puuduvad väljad on märgitud **KINNITAMATA**, mitte tuletatud.

Eksport hõlmab kõiki avatud ja suletud Dependaboti hoiatuste lehekülgi, avatud
koodianalüüsi hoiatusi ning hoidla turvateateid. Mõlemad hetktõmmised andsid järgmise tulemuse:

| Allikas | Vaadeldud tulemus |
|---|---|
| Avatud Dependaboti hoiatused | 185: 179 npm-i, 2 pip-i, 4 Rusti |
| Suletud Dependaboti hoiatused | 0 |
| Avatud koodianalüüsi hoiatused | 0; skanneri lubatus ja keelte katvus kinnitamata |
| Avatud salajaste andmete skannimise hoiatused | **KINNITAMATA: HTTP 404**, keelatud või ligipääsmatu |
| Hoidla turvateated | 0 |
| Avatud Dependaboti PR-id | 0; ülevaatamiseks ega ühendamiseks pole Dependaboti PR-e |

Kolm aktiivset hoiatust on auditeeritud `main` lukufailidega võrreldes aegunud. Piiratud juurdepääsuga
lisa sisaldab täpseid tõendeid ja soovitab enne
sulgemise kaalumist `inaccurate` uuesti arvutada. Neid ei arvestata nende paranduste hulka.
Teistel lahendamata rühmadel on määratud vastutaja roll, selgesõnaline takistus ja
ajutine leevendusmeede; hoidla pole määranud ühtegi konkreetset vastutajat.

### Ettevalmistatud tõmbetaotlused

| Ulatus | Tõmbetaotlus | Algsed hoiatuste esinemiskorrad, millele leiti uus lahendus | Piirangud |
|---|---|---:|---|
| Moodul 02, npm | [#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278) | 13 | Kõik 12 autentimistesti läbivad; see ei tähenda, et npm-audit oleks puhas. |
| Mooduli 03 npm ja kalkulaatorid | [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279) | 129 | Kaks kohatäitjaga testikäsku nurjuvad; basic-hosti puhas installimine on takistatud; pärand-SDK migratsioon on lõpetamata. |
| Mooduli 10 labori lukufailid | [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) | 7 | Samuti eemaldati kaks juba parandatud orvuks jäänud lukukirjet; välist Git-/desktopi toiminguid ei käivitatud. |

Kasutati paketihalduri algupärast sõltuvuste lahendamist. Muutmata npm-i artefaktide
olemasolevad SHA512 terviklusväärtused säilitati. Pythoni lukufailides jäeti alles algsed
avalike artefaktide URL-id ja räsid; nende sõltuvusgraafikud vastavad algupärasele `uv`
regenereerimisele. Peeglispetsiifilisi registri URL-e tahtlikult ei lisatud.
Moodulis 04 sõltuvused kokkuvõttes ei muutunud: proovitud uuendus ei lahendanud
selle allesjäänud hoiatusi.

## Inventar

Staatiline inventar sisaldab **77 näidislabori võimalikku/juurt** ja **46
sõltuvuste manifesti** moodulites 00 kuni 12. Mõned juured on koondõppetunnid
või manustatud koodiga laborid; see ei tähenda, et tegemist oleks 77 eraldi käivitatava
rakendusega või et kõik koodiplokid oleks ammendavalt loetletud.

<!-- audit:inventory-summary -->

| Tuvastatud tüüp | Võimalikke juuri |
|---|---|
| C# | 10 |
| C#, Java, Python, Rust, TypeScript | 1 |
| Java | 8 |
| JavaScript | 2 |
| Markdowni/manustatud koodilõigud | 16 |
| Märkmik | 1 |
| Python | 19 |
| Rust | 6 |
| TypeScript | 14 |

<!-- /audit:inventory-summary -->

Piiratud juurdepääsuga inventar sisaldab soovitud välju iga juure kohta: moodul, tee,
keel, deklareeritud käituskeskkond, MCP SDK deklaratsioon ja võimaluse korral lahendatud versioon,
mainitud ja vaadeldud protokolliversioonid, transpordiga seotud märksõnad, autentimise
ülevaatuse olek, testide tuvastus, README/käivitamisjuhiste ülevaatuse olek ja hoiatuste arvud
tõsiduse järgi. Märksõnade kokkulangemist ei käsitleta selgesõnaliselt tõendina korrektse autoriseerimise
ega transpordikäitumise kohta.

### Versioonipiirangud ja ühilduvusotsused

- Autentimisnäidise praeguste modulaarsete TypeScripti pakettide lahendatud versioon on SDK 2.4.0;
  selle manifesti versioonivahemikud ühilduvad selle stabiilse versioonireaga.
- Testitud monoliitse SDK 1.x näited on endiselt pärandnäited. Säilitage nende märgistus, kuni
  impordid, API-d, manifestid, kliendid ja protokollikontrollid viiakse ühiselt üle; üksnes
  edukast TypeScripti järgust ei piisa.
- Juhtumiuuringu Pythoni `<2` versioonipiirang kaitseb Chainliti/Semantic Kerneli
  ühilduvust. Uus piirangutega sõltuvuste lahendamine läbis kontrolli `pip-audit`. Piirangu
  eemaldamine ilma integratsiooni katsetamata on **KINNITAMATA**.
- Rusti `rmcp` 2.1.0 deklaratsioonid on stabiilsest versioonist 3.12.1 maha jäänud. Spring
  AI 2.0.2 kasutavad Java näited on versioonist 2.1.0 maha jäänud. Ühilduvuse ja paranduste kontrollimine nende piirangute korral
  eeldab puuduvaid tööriistakette; testimata põhiversiooni uuendusi ei tehtud.
- C# versiooni 2.4.0 deklaratsioonid vastavad vaadeldud SDK lähteversioonile, kuid paketi taastamine,
  järgud, testid ja protokolli käivitamine jäävad **KINNITAMATA**.
- Inspectori sõltuvuste hulgas on vanemaid ja eelväljalaske SDK komponente. Peegli lahknevus
  ei võimalda väita, et installiti Inspectori uusim versioon.

Piiratud juurdepääsuga lisa sisaldab lähtekoodi versioonipiirangute indeksit ja otsuseid.
Proosas mainitud versioonipiiranguid ei käsitleta automaatselt jõustatud sõltuvuspiirangutena.

## Spetsifikatsioonile vastavus

Alltoodud olekud kehtivad **viidatud tõendite kohta**, mitte hoidla iga esinemisjuhu kohta. Korrektsed juhised ei tähenda käitusajal vastavust.
Hoidla iga esinemisjuhu kohta. Korrektsed juhised ei tähenda käitusajal vastavust.

<!-- audit:conformance -->

| Nõue | Hinnang | Faili/reaviide | Täpsustus |
|---|---|---|---|
| Olekuta tuum ja päringu metaandmed | Juhendis korrektne; pärandkood on alles | `01-CoreConcepts/mcp-2026-07-28.md:73` | Seitse tänapäevast Pythoni tuvastuskontrolli läbisid; kaheksa testitud JS-i/TS-sihtmärki kasutavad endiselt pärandkäepigistust. |
| Tuvastamine ja versioonivead | Juhendis ja testitud tänapäevases alamhulgas korrektne | `01-CoreConcepts/mcp-2026-07-28.md:73` | Seitse sihtmärki lükkas toetamata versiooni tagasi veaga -32022. |
| Marsruutimise päised ja eemaldatud GET-i/jätkatavus | Juhendis korrektne; muude HTTP näidete olek KINNITAMATA | `01-CoreConcepts/mcp-2026-07-28.md:59`; `01-CoreConcepts/mcp-2026-07-28.md:147` | Autentimise HTTP-testid läbivad; kogu hoidlat hõlmav HTTP-vastavuse kontroll puudub. |
| MRTR-i sisendpäringud ja vastused | Vale näide parandatud | `01-CoreConcepts/mcp-2026-07-28.md:106` | Näide kasutab nüüd meetodit/params-i ja objekti skeemi; InputRequiredResult valideeriti MCP 2.3.0 tüüpide suhtes. |
| Kohustuslik resultType | Puuduv selgitus lisati; testitud alamhulk on korrektne | `01-CoreConcepts/mcp-2026-07-28.md:135` | Kõik vaadeldud edukad tänapäevased suitsutestide vastused sisaldavad välja complete. |
| Eemaldatud ping ja logimise/setLevel | Puuduv selgitus lisati | `01-CoreConcepts/mcp-2026-07-28.md:151` | Päringu logitaset on dokumenteeritud; nende meetodite puudumist ei testitud ammendavalt. |
| Ülesanded ja laiendused | Juhendis korrektne; õppejuhendi märgistused parandatud | `01-CoreConcepts/mcp-2026-07-28.md:170` | Eksperimentaalse Tasks-integratsiooni täitmist ei kontrollitud täielikult. |
| Vahemälu väljad ja deterministlikud loendid | Puudulik selgitus parandatud; testitud alamhulka vaadeldi | `01-CoreConcepts/mcp-2026-07-28.md:144` | Vaadeldi tänapäevaseid vahemällu salvestatavaid suitsutestide vastuseid; korduvad tööriistaloendid säilitasid protsessi piires järjestuse. |
| Puuduva ressursi viga -32602 | Juhendis korrektne; käitusaja veakatvus KINNITAMATA | `01-CoreConcepts/mcp-2026-07-28.md:225` | Ei väideta, et iga serveri puuduva ressursi haru käivitamist kontrolliti. |
| 3.14 Valimi võtmine | Aegunud teate parandus ja asenduse kirjeldus | `03-GettingStarted/14-sampling/README.md:4` | Pakkujapõhise asenduse kutsed ilma mandaatideta on KONTROLLIMATA. |
| 5.4 Juured | Aegunud teate parandus ja asenduse kirjeldus | `05-AdvancedTopics/mcp-root-contexts/README.md:4` | Juured ei ole sõnaselgelt juurdepääsu kontrollimise mehhanism. |
| 5.6 Valimi võtmine | Aegunud teate parandus ja asenduse kirjeldus | `05-AdvancedTopics/mcp-sampling/README.md:4` | Häälestamine/pakkuja näiteid ei ole ammendavalt käivitatud. |
| Selgesõnalised kutseteülesed käepidemed | Juhendis parandatud; lisatud selgitus autoriseerimise kohta | `01-CoreConcepts/mcp-2026-07-28.md:93` | Dokumenteeritud on kutsuja sidumine, toimingupõhine autoriseerimine, aegumine ja tühistamine. |
| Hosti/kliendi/serveri/ja mudeli terminoloogia | Põhimääratlustes valimi põhjal parandatud; üldine ülevaatus KONTROLLIMATA | `01-CoreConcepts/README.md:91`; `01-CoreConcepts/README.md:109` | Host loob kliendikomponendid; mudeli eesmärk ei tähenda iseenesest MCP transpordilahenduse rakendamist. |

<!-- /audit:conformance -->

Seitse Pythoni sihtmärki võtsid vastu 2026-07-28 avastuse ja lükkasid tagasi toetamata
versiooni, kasutades `-32022`; kaheksa JavaScripti/TypeScripti sihtmärki leppisid kokku pärandversioonis
samaväärses variandis. Korduvate `tools/list` päringute järjestus oli iga
testitud protsessi piires stabiilne. See ei tõenda eksemplaridevahelist järjestust ega kõiki
vastavustestide stsenaariume.

## Valimi tulemused

**LÄBITUD** allpool tähendab, et nimetatud kontroll läbis testi, mitte seda, et kõik taotletud
otsast lõpuni stsenaariumid läbisid testi. **PARANDATUD** tähistab taasloodud ja parandatud
defekti. **EBAÕNNESTUNUD** tähendab, et käivitatud kontroll ebaõnnestus. **BLOKEERITUD** tähendab, et nõutav
testide katvus on puudulik. Järgneb täielik juurepõhine maatriks.

<!-- audit:sample-results -->

| Juur | Käivitatud kontrollid | Olek | Täpsustus |
|---|---|---|---|
| `02-Security/samples/cimd-dcr-auth` | npm-i pakett LÄBITUD | BLOKEERITUD | Järgu/paigalduskontrollid läbitud; näidise täielik/integratsioonitestide katvus on endiselt puudulik |
| `03-GettingStarted/01-first-server/solution/dotnet` | Käitusaja kontrollimata; ainult staatiline loend | BLOKEERITUD | Nõutud puhast ainult README-l põhinevat seadistust, käitusaegseid/tööriistakutseid või integratsioone pole täielikult katsetatud |
| `03-GettingStarted/01-first-server/solution/java` | Käitusaja kontrollimata; ainult staatiline loend | BLOKEERITUD | Nõutud puhast ainult README-l põhinevat seadistust, käitusaegseid/tööriistakutseid või integratsioone pole täielikult katsetatud |
| `03-GettingStarted/01-first-server/solution/python` | stdio LÄBITUD (2026-07-28) | BLOKEERITUD | stdio suitsutest läbitud; see pole README täielik/pilve-/HTTP valideerimine |
| `03-GettingStarted/01-first-server/solution/rust` | Käitusaja kontrollimata; ainult staatiline loend | BLOKEERITUD | Nõutud puhast ainult README-l põhinevat seadistust, käitusaegseid/tööriistakutseid või integratsioone pole täielikult katsetatud |
| `03-GettingStarted/01-first-server/solution/typescript` | npm-i pakett LÄBITUD; stdio LÄBITUD (2025-11-25) | BLOKEERITUD | stdio suitsutest läbitud; see pole README täielik/pilve-/HTTP valideerimine |
| `03-GettingStarted/02-client` | Käitusaja kontrollimata; ainult staatiline loend | BLOKEERITUD | Nõutud puhast ainult README-l põhinevat seadistust, käitusaegseid/tööriistakutseid või integratsioone pole täielikult katsetatud |
| `03-GettingStarted/02-client/solution/dotnet` | Käitusaja kontrollimata; ainult staatiline loend | BLOKEERITUD | Nõutud puhast ainult README-l põhinevat seadistust, käitusaegseid/tööriistakutseid või integratsioone pole täielikult katsetatud |
| `03-GettingStarted/02-client/solution/java` | Käitusaja kontrollimata; ainult staatiline loend | BLOKEERITUD | Nõutud puhast ainult README-l põhinevat seadistust, käitusaegseid/tööriistakutseid või integratsioone pole täielikult katsetatud |
| `03-GettingStarted/02-client/solution/python` | Käitusaja kontrollimata; ainult staatiline loend | BLOKEERITUD | Nõutud puhast ainult README-l põhinevat seadistust, käitusaegseid/tööriistakutseid või integratsioone pole täielikult katsetatud |
| `03-GettingStarted/02-client/solution/rust` | Käitusaja kontrollimata; ainult staatiline loend | BLOKEERITUD | Nõutud puhast ainult README-l põhinevat seadistust, käitusaegseid/tööriistakutseid või integratsioone pole täielikult katsetatud |
| `03-GettingStarted/02-client/solution/server` | Käitusaja kontrollimata; ainult staatiline loend | BLOKEERITUD | Nõutud puhast ainult README-l põhinevat seadistust, käitusaegseid/tööriistakutseid või integratsioone pole täielikult katsetatud |
| `03-GettingStarted/02-client/solution/typescript` | npm-i pakett LÄBITUD; stdio LÄBITUD (2025-11-25) | BLOKEERITUD | stdio suitsutest läbitud; see pole README täielik/pilve-/HTTP valideerimine |
| `03-GettingStarted/03-llm-client/solution/dotnet` | Käitusaja kontrollimata; ainult staatiline loend | BLOKEERITUD | Nõutud puhast ainult README-l põhinevat seadistust, käitusaegseid/tööriistakutseid või integratsioone pole täielikult katsetatud |
| `03-GettingStarted/03-llm-client/solution/java` | Käitusaja kontrollimata; ainult staatiline loend | BLOKEERITUD | Nõutud puhast ainult README-l põhinevat seadistust, käitusaegseid/tööriistakutseid või integratsioone pole täielikult katsetatud |
| `03-GettingStarted/03-llm-client/solution/python` | Käitusaja kontrollimata; ainult staatiline loend | BLOKEERITUD | Nõutud puhast ainult README-l põhinevat seadistust, käitusaegseid/tööriistakutseid või integratsioone pole täielikult katsetatud |
| `03-GettingStarted/03-llm-client/solution/rust` | Käitusaja kontrollimata; ainult staatiline loend | BLOKEERITUD | Nõutud puhast ainult README-l põhinevat seadistust, käitusaegseid/tööriistakutseid või integratsioone pole täielikult katsetatud |
| `03-GettingStarted/03-llm-client/solution/typescript` | npm-i pakett LÄBITUD; stdio LÄBITUD (2025-11-25) | BLOKEERITUD | stdio suitsutest läbitud; see pole README täielik/pilve-/HTTP valideerimine |
| `03-GettingStarted/05-stdio-server/solution/dotnet` | Käitusaja kontrollimata; ainult staatiline loend | BLOKEERITUD | Nõutud puhast ainult README-l põhinevat seadistust, käitusaegseid/tööriistakutseid või integratsioone pole täielikult katsetatud |
| `03-GettingStarted/05-stdio-server/solution/python` | stdio LÄBITUD (2026-07-28) | BLOKEERITUD | stdio suitsutest läbitud; see pole README täielik/pilve-/HTTP valideerimine |
| `03-GettingStarted/05-stdio-server/solution/typescript` | npm-i pakett LÄBITUD; stdio LÄBITUD (2025-11-25) | BLOKEERITUD | stdio suitsutest läbitud; see pole README täielik/pilve-/HTTP valideerimine |
| `03-GettingStarted/06-http-streaming/solution/dotnet` | Käitusaja kontrollimata; ainult staatiline loend | BLOKEERITUD | Nõutud puhast ainult README-l põhinevat seadistust, käitusaegseid/tööriistakutseid või integratsioone pole täielikult katsetatud |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-client` | Käitusaja kontrollimata; ainult staatiline loend | BLOKEERITUD | Nõutud puhast ainult README-l põhinevat seadistust, käitusaegseid/tööriistakutseid või integratsioone pole täielikult katsetatud |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-server` | Käitusaja kontrollimata; ainult staatiline loend | BLOKEERITUD | Nõutud puhast ainult README-l põhinevat seadistust, käitusaegseid/tööriistakutseid või integratsioone pole täielikult katsetatud |
| `03-GettingStarted/06-http-streaming/solution/python` | Käitusaja kontrollimata; ainult staatiline loend | BLOKEERITUD | Nõutud puhast ainult README-l põhinevat seadistust, käitusaegseid/tööriistakutseid või integratsioone pole täielikult katsetatud |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient` | Käitusaja kontrollimata; ainult staatiline loend | BLOKEERITUD | Nõutud puhast ainult README-l põhinevat seadistust, käitusaegseid/tööriistakutseid või integratsioone pole täielikult katsetatud |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpserver` | Käitusaja kontrollimata; ainult staatiline loend | BLOKEERITUD | Nõutud puhast ainult README-l põhinevat seadistust, käitusaegseid/tööriistakutseid või integratsioone pole täielikult katsetatud |
| `03-GettingStarted/10-advanced/code/python` | stdio LÄBITUD (2026-07-28) | BLOKEERITUD | stdio suitsutest läbitud; see pole README täielik/pilve-/HTTP valideerimine |
| `03-GettingStarted/10-advanced/code/typescript` | npm-i pakett EBAÕNNESTUNUD | EBAÕNNESTUNUD | Järk läbitud; deklareeritud test on ebaõnnestuv kohatäide |
| `03-GettingStarted/11-simple-auth/code/basic/python` | Käitusaja kontrollimata; ainult staatiline loend | BLOKEERITUD | Nõutud puhast ainult README-l põhinevat seadistust, käitusaegseid/tööriistakutseid või integratsioone pole täielikult katsetatud |
| `03-GettingStarted/11-simple-auth/code/basic/typescript` | npm-i pakett LÄBITUD | BLOKEERITUD | Järgu/paigalduskontrollid läbitud; näidise täielik/integratsioonitestide katvus on endiselt puudulik |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/python` | Käitusaja kontrollimata; ainult staatiline loend | BLOKEERITUD | Nõutud puhast ainult README-l põhinevat seadistust, käitusaegseid/tööriistakutseid või integratsioone pole täielikult katsetatud |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/typescript` | npm-i pakett LÄBITUD | BLOKEERITUD | Järgu/paigalduskontrollid läbitud; näidise täielik/integratsioonitestide katvus on endiselt puudulik |
| `03-GettingStarted/11-simple-auth/solution/python` | Käitusaja kontrollimata; ainult staatiline loend | BLOKEERITUD | Nõutud puhast ainult README-l põhinevat seadistust, käitusaegseid/tööriistakutseid või integratsioone pole täielikult katsetatud |
| `03-GettingStarted/11-simple-auth/solution/typescript` | npm-i pakett LÄBITUD | BLOKEERITUD | Järgu/paigalduskontrollid läbitud; näidise täielik/integratsioonitestide katvus on endiselt puudulik |
| `03-GettingStarted/14-sampling/code/python` | Käitusaja kontrollimata; ainult staatiline loend | BLOKEERITUD | Nõutud puhast ainult README-l põhinevat seadistust, käitusaegseid/tööriistakutseid või integratsioone pole täielikult katsetatud |
| `03-GettingStarted/14-sampling/solution/python` | Käitusaja kontrollimata; ainult staatiline loend | BLOKEERITUD | Nõutud puhast ainult README-l põhinevat seadistust, käitusaegseid/tööriistakutseid või integratsioone pole täielikult katsetatud |
| `03-GettingStarted/15-mcp-apps/assignment/typescript` | Käitusaja kontrollimata; ainult staatiline loend | BLOKEERITUD | Nõutud puhast ainult README-l põhinevat seadistust, käitusaegseid/tööriistakutseid või integratsioone pole täielikult katsetatud |
| `03-GettingStarted/15-mcp-apps/code/typescript/my-app` | npm-i pakett EBAÕNNESTUNUD | EBAÕNNESTUNUD | Järk läbitud; deklareeritud test on ebaõnnestuv kohatäide |
| `03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host` | npm-i pakett EBAÕNNESTUNUD | BLOKEERITUD | Puhas paigaldus blokeerus, sest nõutav peegli artefakt polnud saadaval |
| `03-GettingStarted/samples/csharp/src` | Käitusaja kontrollimata; ainult staatiline loend | BLOKEERITUD | Nõutud puhast ainult README-l põhinevat seadistust, käitusaegseid/tööriistakutseid või integratsioone pole täielikult katsetatud |
| `03-GettingStarted/samples/java/calculator` | Käitusaja kontrollimata; ainult staatiline loend | BLOKEERITUD | Nõutud puhast ainult README-l põhinevat seadistust, käitusaegseid/tööriistakutseid või integratsioone pole täielikult katsetatud |
| `03-GettingStarted/samples/javascript` | npm-i pakett LÄBITUD; stdio LÄBITUD (2025-11-25) | PARANDATUD | Taasloodud stdout-protokolli viga parandati; aritmeetika ja nulliga jagamise regressioonitest läbitud |
| `03-GettingStarted/samples/python` | stdio LÄBITUD (2026-07-28); 2 pytest-testi ja otsesed protokolli/funktsioonide kontrollid LÄBITUD | LÄBITUD | Kalkulaatori stdio-kontrollid läbitud; see pole üldine vastavussertifikaat |
| `03-GettingStarted/samples/rust` | Käitusaja kontrollimata; ainult staatiline loend | BLOKEERITUD | Nõutud puhast ainult README-l põhinevat seadistust, käitusaegseid/tööriistakutseid või integratsioone pole täielikult katsetatud |
| `03-GettingStarted/samples/typescript` | npm-i pakett LÄBITUD; stdio LÄBITUD (2025-11-25) | PARANDATUD | Taasloodud stdout-protokolli viga parandati; aritmeetika ja nulliga jagamise regressioonitest läbitud |
| `04-PracticalImplementation/samples/csharp/src/AppHost` | Käitusaja kontrollimata; ainult staatiline loend | BLOKEERITUD | Nõutud puhast ainult README-l põhinevat seadistust, käitusaegseid/tööriistakutseid või integratsioone pole täielikult katsetatud |
| `04-PracticalImplementation/samples/csharp/src/Calculator` | Käitusaja kontrollimata; ainult staatiline loend | BLOKEERITUD | Nõutud puhast ainult README-l põhinevat seadistust, käitusaegseid/tööriistakutseid või integratsioone pole täielikult katsetatud |
| `04-PracticalImplementation/samples/csharp/src/ServiceDefaults` | Käitusaja kontrollimata; ainult staatiline loend | BLOKEERITUD | Nõutud puhast ainult README-l põhinevat seadistust, käitusaegseid/tööriistakutseid või integratsioone pole täielikult katsetatud |
| `04-PracticalImplementation/samples/java/containerapp` | Käitusaja kontrollimata; ainult staatiline loend | BLOKEERITUD | Nõutud puhast ainult README-l põhinevat seadistust, käitusaegseid/tööriistakutseid või integratsioone pole täielikult katsetatud |
| `04-PracticalImplementation/samples/javascript` | npm-i pakett LÄBITUD; stdio LÄBITUD (2025-11-25) | BLOKEERITUD | stdio suitsutest läbitud; see pole README täielik/pilve-/HTTP valideerimine |
| `04-PracticalImplementation/samples/python` | stdio LÄBITUD (2026-07-28) | BLOKEERITUD | stdio suitsutest läbitud; see pole README täielik/pilve-/HTTP valideerimine |
| `04-PracticalImplementation/samples/typescript` | npm-i pakett LÄBITUD; stdio LÄBITUD (2025-11-25) | BLOKEERITUD | stdio suitsutest läbitud; see pole README täielik/pilve-/HTTP valideerimine |
| `05-AdvancedTopics` | Käitusaja kontrollimata; ainult staatiline loend | BLOKEERITUD | Nõutud puhast ainult README-l põhinevat seadistust, käitusaegseid/tööriistakutseid või integratsioone pole täielikult katsetatud |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Käitusaja kontrollimata; ainult staatiline loend | BLOKEERITUD | Nõutud puhast ainult README-l põhinevat seadistust, käitusaegseid/tööriistakutseid või integratsioone pole täielikult katsetatud |
| `05-AdvancedTopics/mcp-oauth2-demo` | Käitusaja kontrollimata; ainult staatiline loend | BLOKEERITUD | Nõutud puhast ainult README-l põhinevat seadistust, käitusaegseid/tööriistakutseid või integratsioone pole täielikult katsetatud |
| `05-AdvancedTopics/web-search-mcp` | Käitusaja kontrollimata; ainult staatiline loend | BLOKEERITUD | Nõutud puhast ainult README-l põhinevat seadistust, käitusaegseid/tööriistakutseid või integratsioone pole täielikult katsetatud |
| `08-BestPractices/reliability-sidecars/python` | 6 unittest-juhtu LÄBITUD | LÄBITUD | Dokumenteeritud kohaliku töökindluse katse sooritati; hostitud teenuse integratsiooni ei väideta |
| `09-CaseStudy/docs-mcp/solution/python` | Käitusaja kontrollimata; ainult staatiline loend | BLOKEERITUD | Nõutud puhast ainult README-l põhinevat seadistust, käitusaegseid/tööriistakutseid või integratsioone pole täielikult katsetatud |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code` | Käitusaja kontrollimata; ainult staatiline loend | BLOKEERITUD | Nõutud puhast ainult README-l põhinevat seadistust, käitusaegseid/tööriistakutseid või integratsioone pole täielikult katsetatud |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp` | stdio LÄBITUD (2026-07-28) | BLOKEERITUD | stdio suitsutest läbitud; see pole README täielik/pilve-/HTTP valideerimine |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/inspector` | npm-i pakett LÄBITUD | BLOKEERITUD | Järgu/paigalduskontrollid läbitud; näidise täielik/integratsioonitestide katvus on endiselt puudulik |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server` | stdio BLOKEERITUD (2026-07-28) | BLOKEERITUD | Avastamine/ilmaandmete proov mockiga läbitud; väliseid Giti ja VS Code'i tööriistu teadlikult ei käivitatud |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/inspector` | npm-i pakett LÄBITUD | BLOKEERITUD | Järgu/paigalduskontrollid läbitud; näidise täielik/integratsioonitestide katvus on endiselt puudulik |
| `11-MCPServerHandsOnLabs/00-Introduction` | Käitusaja kontrollimata; ainult staatiline loend | BLOKEERITUD | Nõutud puhast ainult README-l põhinevat seadistust, käitusaegseid/tööriistakutseid või integratsioone pole täielikult katsetatud |
| `11-MCPServerHandsOnLabs/01-Architecture` | Käitusaja kontrollimata; ainult staatiline loend | BLOKEERITUD | Nõutud puhast ainult README-l põhinevat seadistust, käitusaegseid/tööriistakutseid või integratsioone pole täielikult katsetatud |
| `11-MCPServerHandsOnLabs/02-Security` | Käitusaja kontrollimata; ainult staatiline loend | BLOKEERITUD | Nõutud puhast ainult README-l põhinevat seadistust, käitusaegseid/tööriistakutseid või integratsioone pole täielikult katsetatud |
| `11-MCPServerHandsOnLabs/03-Setup` | Käitusaja kontrollimata; ainult staatiline loend | BLOKEERITUD | Nõutud puhast ainult README-l põhinevat seadistust, käitusaegseid/tööriistakutseid või integratsioone pole täielikult katsetatud |
| `11-MCPServerHandsOnLabs/04-Database` | Käitusaja kontrollimata; ainult staatiline loend | BLOKEERITUD | Nõutud puhast ainult README-l põhinevat seadistust, käitusaegseid/tööriistakutseid või integratsioone pole täielikult katsetatud |
| `11-MCPServerHandsOnLabs/05-MCP-Server` | Käitusaja kontrollimata; ainult staatiline loend | BLOKEERITUD | Nõutud puhast ainult README-l põhinevat seadistust, käitusaegseid/tööriistakutseid või integratsioone pole täielikult katsetatud |
| `11-MCPServerHandsOnLabs/06-Tools` | KÄITUSAEG KINNITAMATA; ainult staatiline inventuur | BLOKEERITUD | Nõutud puhast, ainult README-l põhinevat seadistust, käitusaja/tööriistakutseid või integratsioone ei testitud täielikult |
| `11-MCPServerHandsOnLabs/07-Semantic-Search` | KÄITUSAEG KINNITAMATA; ainult staatiline inventuur | BLOKEERITUD | Nõutud puhast, ainult README-l põhinevat seadistust, käitusaja/tööriistakutseid või integratsioone ei testitud täielikult |
| `11-MCPServerHandsOnLabs/08-Testing` | KÄITUSAEG KINNITAMATA; ainult staatiline inventuur | BLOKEERITUD | Nõutud puhast, ainult README-l põhinevat seadistust, käitusaja/tööriistakutseid või integratsioone ei testitud täielikult |
| `11-MCPServerHandsOnLabs/09-VS-Code` | KÄITUSAEG KINNITAMATA; ainult staatiline inventuur | BLOKEERITUD | Nõutud puhast, ainult README-l põhinevat seadistust, käitusaja/tööriistakutseid või integratsioone ei testitud täielikult |
| `11-MCPServerHandsOnLabs/10-Deployment` | KÄITUSAEG KINNITAMATA; ainult staatiline inventuur | BLOKEERITUD | Nõutud puhast, ainult README-l põhinevat seadistust, käitusaja/tööriistakutseid või integratsioone ei testitud täielikult |
| `11-MCPServerHandsOnLabs/11-Monitoring` | KÄITUSAEG KINNITAMATA; ainult staatiline inventuur | BLOKEERITUD | Nõutud puhast, ainult README-l põhinevat seadistust, käitusaja/tööriistakutseid või integratsioone ei testitud täielikult |
| `11-MCPServerHandsOnLabs/12-Best-Practices` | KÄITUSAEG KINNITAMATA; ainult staatiline inventuur | BLOKEERITUD | Nõutud puhast, ainult README-l põhinevat seadistust, käitusaja/tööriistakutseid või integratsioone ei testitud täielikult |

<!-- /audit:sample-results -->

### Käsud ja vaadeldud väljund

| Kontroll | Käsud | Vaadeldud tõendid |
|---|---|---|
| npm-projekti kontrollid | Kõigis 17 projektis: `npm ci --ignore-scripts --no-audit --no-fund`, määratud järk, olemasolu korral määratud testid | 14 käsukomplekti läbisid kontrolli, 3 ebaõnnestusid. Enamikus projektides teste pole. Elutsükli skriptid keelati sihilikult, seega ei tähenda see kõigi README seadistusprotseduuride sõnasõnalist käivitamist. |
| Kalkulaatori regressioonitest | JavaScripti `npm test`; TypeScripti `npm test` järgud ja seejärel käivitab ühise testi | Mõlemad läbisid kontrolli. Enne parandust põhjustas käivitamise ajal väljastatud tekst stdout-is JSON-i sõelumise tõrke. Kontrollitakse kõiki nelja aritmeetikatööriista ja jagamist nulliga. |
| TypeScripti autentimine | `npm run build` ja `npm test` | Järk ja 12 testi läbisid kontrolli. Välise autoriseerimisteenuse kaudu sisselogimist ei katsetatud. |
| Pythoni kalkulaator | `python -m pytest -q`; olemasolevat `test_calculator.py` | kaht pytest-testi ja protokolli otseseid/funktsiooni kontrolle katsetati edukalt. |
| Töökindluse lisakomponent | `python -m unittest discover` selle näidiskataloogis | Kuus testi läbisid kontrolli, sealhulgas tõrke/järelkäivitamise/ja samaaegsuse juhtumid. |
| Stdio-protokolli suitsutest | Seansipõhiselt `smoke-stdio.py` käivitab iga serveri ja saadab JSON-RPC | 14 LÄBITUD, 1 BLOKEERITUD. Avastus või pärandina kasutatav lähtestamine, korduv tööriistade loend, üle vaadatud ohutud tööriistakutsed, avatud ressursid/mallid ja viibad katsetati. Nõutud tänapäevased `resultType` ja vahemäluväljad kontrolliti. |
| Pythoni süntaks | Kõigi jälgitavate ingliskeelsete Pythoni failide parsimine käsuga `ast.parse` | Parseti 39 faili. See ei tõesta käitusaja korrektsust. |
| Labori lukufailide taastamine | `python -m uv sync --project <lab> --frozen --offline --no-dev --python <audit-python>` | Taastati mõlemad lõplikud kanoonilised lukufailid; kummaski 38 paketti. Suitsutestides kasutati täpselt neid laborikeskkondi. |

Täiustatud TypeScripti ja MCP Appsi my-app projektid ehitatakse, kuid nende määratud
testiskriptid on läbikukkuvad kohatäited. Basic-host ei saa puhast
paigaldust lõpule viia, sest seadistatud peegel tagastab nõutud artefakti kohta 404.
Ärge varjake neid tõrkeid ega nimetage näidiseid täielikult testituks.

Eraldatud auditeerimistööriistades kasutati Node 24.23.0 ja Python 3.13.14. Masinas
oli .NET-i käituskeskkond, kuid mitte .NET SDK-d, ning puudus Java/Maveni või Rusti/Cargo tööriistaahel.
Need järgud, testid, algkoodi skannerid ja reaalajas protokollikontrollid on **KINNITAMATA**.
Ühiskasutatavas masinas ei tehtud globaalseid käituskeskkonna muudatusi.

Pilvepõhine kood, mudelite kasutuselt kõrvaldamine,/juurutuse kättesaadavus, Azure'i
konfiguratsioon, reaalajas OAuth-teenuse töövood, andmebaasi RLS-i eraldatus, VS Code'i
kasutus ja HTTP-käitumine väljaspool autentimisteste jäävad **KINNITAMATA**.
Identimisteavet ei esitatud. Juurutuse aliaseid ei tohi pidada
kanoonilisteks mudeli ID-deks. Kõiki README koodinäiteid ei kompileeritud ega võrreldud
nende teostusega ning kõigis laborites puuduvaid suitsuteste ei lisatud.

## Turbeleiu tulemused

### Sisu ülevaatus

Lähtekoodi [turbejuhend](./02-Security/mcp-security-best-practices.md)
käsitleb juba tokeni sihtrühma valideerimist, edasisaatmise puudumist, helistajaga seotud käepidemeid,
vähimate õiguste põhimõtet, sisendpiire, tööriistade määratluste muudatusi ja puhverserveri nõusolekut.
Autentimise [näidis](./02-Security/samples/cimd-dcr-auth/README.md) eristab
ressursiserveri valideerimist kliendi/autoriseerimisserveri kohustustest,
eelistab CIMD-d, dokumenteerib PKCE ja SSRF kaitsemeetmeid ning sisaldab katsetatud JWT ja
ulatuse teste. Need tähelepanekud ei tähenda kõigi turbenäidete täielikku ülevaatust.

<!-- audit:security-coverage -->

| Teema | Hinnang | Faili/rea tõendid |
|---|---|---|
| OAuth 2.1 / PKCE | Autentimise seadistus olemas; reaalajas teenusevoog KINNITAMATA | `02-Security/samples/cimd-dcr-auth/README.md:88` |
| Kaitstud ressursi metaandmed ja ressursiindikaatorid | Autentimisjuhend olemas; teenuseülene koostalitlus KINNITAMATA | `02-Security/samples/cimd-dcr-auth/README.md:25`; `02-Security/samples/cimd-dcr-auth/README.md:160` |
| Sihtrühma valideerimine / edasisaatmise puudumine | Olemas; JWT/ulatuse testid läbivad autentimisnäidises | `02-Security/mcp-security-best-practices.md:42` |
| RFC 9207 väljaandja valideerimine | Tingimuslik puuduva väljaandja reegel parandatud; kliendi brauserivoog KINNITAMATA | `01-CoreConcepts/mcp-2026-07-28.md:184` |
| Eelistatud CIMD / DCR on aegunud | Olemas; mehhanismi liigitust testiti | `02-Security/samples/cimd-dcr-auth/README.md:7` |
| Segadusse aetud vahendaja | Olemas; puhverserveri täielik teostus KINNITAMATA | `02-Security/mcp-security-best-practices.md:124` |
| SSRF | Dokumenteeritud kui autoriseerimisserveri vastutus; teostuse ulatus KINNITAMATA | `02-Security/samples/cimd-dcr-auth/README.md:263` |
| Seansi ja käepideme kaaperdamine | Käepidemete puhul olemas; kõik säilitatud pärandseansid KINNITAMATA | `02-Security/mcp-security-best-practices.md:56` |
| Viiba süstimine, mürgitamine ja pahatahtlikud hilisemad muudatused | Piirid/metaandmete muutmise kontrollid olemas; tõhusus KINNITAMATA | `02-Security/mcp-security-best-practices.md:76` |
| Vähimate õiguste põhimõte ja sisendi valideerimine | Olemas; see ei tõesta, et iga manustatud näide neid rakendab | `02-Security/mcp-security-best-practices.md:83` |
| Tagasisidestusaadress / Origin / DNS-i sidumise muutmine | KINNITAMATA kõigis HTTP-näidetes | `03-GettingStarted/11-simple-auth/README.md:235` |
| Saladuste käsitlemine ja tokeni/PII logimine | Skanneri osaline katvus; ajalugu ja kõik logimisteed KINNITAMATA | `02-Security/mcp-security-best-practices.md:45` |
| Entra ID ja andmebaasi RLS | Valitud teksti kontrolliti; rentnike eraldatus ja reaalajas identiteedivoog KINNITAMATA | `05-AdvancedTopics/mcp-security-entra/README.md:85`; `11-MCPServerHandsOnLabs/02-Security/README.md:80` |

<!-- /audit:security-coverage -->

Parandatud õppematerjal selgitab tingimuslikku puuduva`iss` väljaandja tagasilükkamist,
tervikluskaitsega MRTR-olekut ja iga käepideme toimingu autoriseerimist.
Andmebaas, täiustatud OAuth, Entra ID ja muud mahukad manustatud näited
vajavad endiselt käitusaja- ja rida-realt semantilist ülevaatust. Ei väideta, et
kogu autoriseerimine, shelli, SQL-i, failitee, Origin'i, tokenite logimise või PII käsitlemine
oleks turvaline.

### Koodiülevaatuse katvus

Selles keskkonnas saadaolev turbeülevaatuse abivahend aktsepteeris ainult muudetud
faile ja keeldus lähteolukorra ülevaatusest, kui algne diff oli tühi. Seetõttu ei ole
selle tühja diffi vastus **lähteolukorra haavatavuste hinnang.** Ei
väideta, et siin oleks sõltumatult kinnitatud uusi lähteolukorra haavatavusi.

| # | Raskusaste | Fail | Read | Haavatavus | Usaldusväärsus |
|---|----------|------|-------|---------------|------------|

Tühi tabel märgib **lähteolukorra ülevaatuse mittetäielikkust,**, mitte seda, et hoidlas puuduks risk.
Teadaolevad sõltuvuste teated on piiratud juurdepääsuga hoiatuste registris täielikult loetletud.
Võimalikest tundliku lähtekoodiga seotud leidudest tuleb teatada MSRC-le, mitte avalikes probleemiteadetes.

### Sõltuvuste ja saladuste skannerid

| Skanner | Tulemus | Katvuse piirangud |
|---|---|---|
| `npm audit --package-lock-only --json` | Prooviti kõigi 17 npm-i manifesti puhul; konfiguratsioonis määratud auditeerimisteenus blokeeris selle valdavalt HTTP 429-ga | Hiljem edukalt käivitatud autentimisprojekti audit teatab endiselt lahendamata teadaolevast nõuandest. Otseühendus registriga ebaõnnestus TLS-i tõttu. Ebaõnnestumine ei tähenda null haavatavust; uute nõuannete katvus jääb kinnitamata. |
| `pip-audit` | Viies Pythoni manifestis pole teadaolevaid haavatavusi/läbivaadatud sõltuvuste lahenduse sihtvariantides | Kalkulaatori keskkond, täiustatud nõuded, piiratud juhtumiuuringu nõuded ja mõlemad täpsed fikseeritud laborikeskkonnad. Tööriistade algselt aegunud pip uuendati eraldatud keskkonnas ja auditeeriti uuesti. Need on värsked sõltuvuste lahendused või täpsed keskkonnakontrollid, nagu märgitud, mitte kõigi ajalooliste lukufailide skannimine. |
| NuGeti algkoodi skannimine | **KINNITAMATA** | `dotnet list package --vulnerable --include-transitive` vajab puuduvat SDK-d. |
| OWASP dependency-check | **KINNITAMATA** | Java/Maveni tööriistad puuduvad. |
| `cargo audit` | **KINNITAMATA** | Rusti/Cargo tööriistad puuduvad. Neli Rusti hoiatust on endiselt dokumenteeritud. |
| `govulncheck` | Ei kohaldu | Go manifeste ei tuvastatud. |
| Gitleaks 8.30.1 | Kolm redigeeritud töökataloogi kandidaati | Privaatse triaaži käigus tuvastati üks mittesaladuslik shelli asendus ja kaks aegunud dokumentatsiooni JWT-d. Nende allkirjade kehtivus ja tokenite praegune aktsepteerimine on kinnitamata; ühtki neist ei kinnitatud aktiivseks mandaadiks. Genereeritud tõlked, sõltuvused ja järgud jäeti välja. Giti ajalugu ei skannitud. |

Lõpetatud täiendavate skannimiste käigus ei tuvastatud ühtegi uut kinnitatud rakenduse nõuannet lisaks aktiivses registris olevale
teabele. Algkoodi skannimiste mittetäielikkus tähendab, et see ei tõesta,
et GitHub leidis kõik probleemid. Kui kandidaat on päris mandaat, käsitlege
seda kompromiteerituna: omanik peab selle kohe tühistama ja otsustama ajaloo
ümberkirjutamise üle. Ärge kopeerige tokenite väärtusi probleemiteadetesse, PR-idesse ega sellesse aruandesse.

### Hoidla turbesätted

Kontrolliti ainult sätteid; ühtki neist ei muudetud.

| Säte | Tähelepanek | Soovitatav tegevus |
|---|---|---|
| Dependaboti hoiatused | Toimiv kirjutuskaitstud ligipääs 185 aktiivsele hoiatusele; sätete lõpp-punkt tagastab HTTP 404 | Administraator peaks sätted üle kontrollima ja lubama pärast liitmisi ümberarvutuse. |
| Turvauuendused | **KINNITAMATA: HTTP 404** | Vajalik on administraatori kontroll; avatud Dependaboti PR-ide puudumine ei tõesta, et uuendused oleks keelatud. |
| Versiooniuuendused | Jälgitavaid `.github/dependabot.yml` ega `.yaml` ei leitud | Lisage pärast hooldaja ülevaatust katvus kõigile manifestikataloogidele ja ökosüsteemidele. |
| CodeQL-i vaikeseadistus/keeled | **KINNITAMATA: HTTP 403**, vajalik on administraatori autoriseerimine; jälgitavat CodeQL-i töövoogu ei leitud | Kinnitage olemasolevate keelte tegelik konfiguratsioon ja katvus. |
| Saladuste skannimine/tõukekaitse | **KINNITAMATA**: hoiatuste lõpp-punkt 404; hoidla turbesätted vastusest puuduvad | Administraator peab eristama keelatud funktsioone ebapiisavatest juurdepääsuõigustest. |
| Privaatne haavatavustest teatamine | API tagastas selgesõnaliselt `enabled: false` | Kinnitage poliitika hooldajatega; dokumenteeritud teatamiskanal on MSRC. Ärge lubage ilma heakskiiduta konkureerivat teatamisteed. |

## Dokumentatsiooni probleemid

Linkide kontrollija parsis läbi **158 ingliskeelset Markdown-faili**, ja leidis **599 kohalikku
lingiesinemust** ning **601 kordumatut välist sihtkohta** enne uut aruannet.
Leiti 583 olemasolevat kohalikku teed ja 16 puuduva tee esinemust. Väliste linkide
tulemused: 530 kättesaadavat, 34 HTTP 404/ja GET-päringuga kinnitatud 410 kandidaati,
27 kinnitamata HTTP-vastust, 9 võrgutõrget ja 1 vahele jäetud näide/kohaliku URL-iga.
Autenditud või kontekstist sõltuv 404 ei pruugi tähendada, et ressurss on kasutuselt kõrvaldatud.

<!-- audit:links -->

| Allikas | Sihtkoht | Leid |
|---|---|---|
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/tasks.json` | Puuduv tee (4 esinemust) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/launch.json` | Puuduv tee (2 esinemust) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.aitk/mcp.json` | Puuduv tee (2 esinemust) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/tasks.json` | Puuduv tee (4 esinemust) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/launch.json` | Puuduv tee (2 esinemust) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.aitk/mcp.json` | Puuduv tee (2 esinemust) |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/prompt-shield | GET tagastas 404; asendus KINNITAMATA |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/rest/api/contentsafety/ | GET tagastas 404; asendus KINNITAMATA |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-csharp | GET tagastas 404; asendus KINNITAMATA |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-client-libraries-rest-api | GET tagastas 404; asendus KINNITAMATA |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/best-practices | GET tagastas 404; asendus KINNITAMATA |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/example-scenario/confidential/end-to-end-encryption | GET tagastas 404; asendus KINNITAMATA |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/guide/responsible-ai/responsible-ai-overview | GET tagastas 404; asendus KINNITAMATA |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/devsecops | GET tagastas 404; asendus KINNITAMATA |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/infrastructure-security | GET tagastas 404; asendus KINNITAMATA |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/mcp-container-ts/mcp-container-ts/ | GET tagastas 404; asendus KINNITAMATA |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/openai-mcp-agent-dotnet/openai-mcp-agent-dotnet/ | GET tagastas 404; asendus KINNITAMATA |
| `03-GettingStarted/02-client/README.md` | https://github.com/modelcontextprotocol/csharp-sdk/blob/main/src/ModelContextProtocol/Client/ | GET tagastas 404; asendus KINNITAMATA |
| `03-GettingStarted/03-llm-client/README.md` | https://platform.openai.com/docs/libraries/rust#rust | GET tagastas 404; asendus KINNITAMATA |
| `04-PracticalImplementation/README.md` | https://github.com/orgs/modelcontextprotocol/discussions/246 | GET tagastas 404; asendus KINNITAMATA |
| `05-AdvancedTopics/README.md` | https://learn.microsoft.com/en-us/ai-services/ | GET 404; asendus pole KINNITATUD |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/context-window | GET 404; asendus pole KINNITATUD |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://www.microsoft.com/en-us/research/blog/retrieval-augmented-generation-rag-and-frontier-models/ | GET 404; asendus pole KINNITATUD |
| `06-CommunityContributions/README.md`; `11-MCPServerHandsOnLabs/README.md`; `11-MCPServerHandsOnLabs/README.md`; `12-tooling/README.md`; `12-tooling/README.md`; `README.md` | https://github.com/orgs/modelcontextprotocol/discussions | GET 404; asendus pole KINNITATUD |
| `07-LessonsfromEarlyAdoption/README.md`; `07-LessonsfromEarlyAdoption/README.md`; `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md` | https://github.com/microsoft/files-mcp-server | GET 404; asendus pole KINNITATUD |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`; `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://code.visualstudio.com/docs/copilot/copilot-mcp | GET 404; asendus pole KINNITATUD |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://devblogs.microsoft.com/azure-sql/introducing-mssql-mcp-server/ | GET 404; asendus pole KINNITATUD |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md`; `11-MCPServerHandsOnLabs/09-VS-Code/README.md` | https://modelcontextprotocol.io/docs/best-practices | GET 404; asendus pole KINNITATUD |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://modelcontextprotocol.io/docs/sdk/python | GET 404; asendus pole KINNITATUD |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://code.visualstudio.com/docs/ai/ai-toolkit | GET 404; asendus pole KINNITATUD |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md`; `11-MCPServerHandsOnLabs/06-Tools/README.md` | https://www.postgresql.org/docs/current/security.html | GET 404; asendus pole KINNITATUD |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md` | https://docs.microsoft.com/azure/architecture/patterns/multitenancy | GET 404; asendus pole KINNITATUD |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://platform.openai.com/docs/guides/embeddings/what-are-embeddings | GET 404; asendus pole KINNITATUD |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://www.pinecone.io/learn/vector-search-optimization/ | GET 404; asendus pole KINNITATUD |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://weaviate.io/blog/vector-search-best-practices | GET 404; asendus pole KINNITATUD |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://blog.vespa.ai/hybrid-search/ | GET 404; asendus pole KINNITATUD |
| `11-MCPServerHandsOnLabs/11-Monitoring/README.md` | https://cloud.google.com/architecture/framework/reliability/monitoring-alerting-logging | GET 404; asendus pole KINNITATUD |
| `11-MCPServerHandsOnLabs/12-Best-Practices/README.md`; `12-tooling/01-copilot-app/README.md` | https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail/discussions | GET 404; asendus pole KINNITATUD |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/watchers | GET 404; asendus pole KINNITATUD |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/stargazers | GET 404; asendus pole KINNITATUD |

<!-- /audit:links -->

Toor-HTML-linke, pealkirjade ankruid, dünaamiliselt loodud URL-e ja URL-e
piiratud näidetes ei kontrollitud ammendavalt. Piiratud tõendusmaterjal säilitab
kõik URL-i/ja lähteteksti vastendused. Ühtki asendus-URL-i ei oletatud pelgalt kontrolli
vaigistamiseks.

Juur-README ja õppejuhend viitavad nüüd sellele auditile ning eristavad pärandnäiteid
praegusest SDK saadavusest. Muudatuste logis on need parandused kirjas.
Kahe kalkulaatori README-failid kirjeldavad nende tegelikku pärandprotokolli ning testimise ja
stderr-i nõudeid. Teisi koodinäiteid ja kogu õppekava tabelit pole
ammendavalt kõigi muutunud sõltuvustega võrreldud.

PR #1279 tõstab esimese serveri, kliendi ja LLM-kliendi TypeScripti README-failides nõutava
Node.js-i versiooni tasemele 20, mis vastab lukustatud Hono-adapterile, selle asemel et lubada
ühilduvust Node.js 18-ga. Kõik nende projektide lukustatud Node'i versioonivahemikud
toetavad versiooni 20.0.0; see on metaandmete kontroll, mitte Node.js 20-ga käivitamine.

## Parandustööde tähtsuse järjekord

| Prioriteet | Tegevus | Vastutav moodul/roll | Töömaht |
|---|---|---|---|
| Kriitiline | Vaadake kolm piiratud ulatusega PR-i üle ja liitke need, seejärel kontrollige hoiatusi uuesti; ärge eeldage, et need sulguvad automaatselt | Moodulite 02, 03 ja 10 hooldajad | M |
| Kriitiline | Lahendage ülejäänud nõuanderühmad ja valideerige kõik mõjutatud rajad; takistused on kirjas piiratud ligipääsuga registris | Moodulite 03, 04 ja 10 ning Rusti näidete hooldajad | L |
| Kõrge | Triage'ige salajase teabe kandidaadid ja ligipääsmatud salajase teabe skannimise hoiatused privaatselt; vahetage saladused välja ainult siis, kui tuvastatakse tegelik mandaaditeave | Hoidla turbe eest vastutaja, mandaatide omanikud | M |
| Kõrge | Viige lõpule lähtekoodi turbe algülevaatus, algupärase ökosüsteemi skannimised, HTTP-kontrollid, pilve/ja andmebaasi kontrollid ning ainult README-failidega puhtad installid | Kõik näidete omanikud | L |
| Kõrge | Viige pärand-SDK näited üle protokollitaseme regressioonitestidega; jätke selgesõnalised pärandmärgendid alles, kuni üleviimine on kontrollitud | Moodulid 03, 04, 09, 10 | L |
| Keskmine | Asendage ebaõnnestuvad kohatäitjatestid ja lisage puuduvad suitsutestid; koguge iga näite käivitamise kohta tõendid | Moodul 03 ja ülejäänud laboritööd | L |
| Keskmine | Võrrelge kolme aegunud hoiatust vaikeharu sõltuvusgraafikutega enne nende põhjendatud kõrvaldamist | Hoidla turbeadministraator | S |
| Keskmine | Kontrollige turbesätteid ja lisage hooldaja ülevaatuse all versiooniuuenduste katvus | Hoidla administraatorid | M |
| Madal | Parandage kinnitatud kohalikud lingid ning kontrollige väliste 404-kandidaatide asenduslinke | Moodulid 02–12 ja juurnavigatsioon | M |
| Madal | Looge tõlkeversioonid uuesti pärast heakskiidetud ingliskeelse lähteteksti muudatuste liitmist | Tõlgete automatiseerimise eest vastutajad | S |

## Inimeste tehtavad otsused

- Määrake lahendamata hoiatusrühmadele ja pooleli olevatele näidete käivitustele vastutajad
  ; selles aruandes nimetatud rollid ei tähista konkreetseid inimesi.
- Otsustage, kas säilitada pärandtunnid või rahastada täielikult valideeritud SDK-le üleviimist.
- Taastage ligipääs kättesaamatutele parandatud teostele või valige toetatud
  asendused pärast ühilduvuse ülevaatust. Ärge eirake sertifikaadikontrolle.
- Otsustage hoiatuste kõrvaldamise üle alles pärast piiratud ligipääsuga kohaldatavustõendite
  uurimist; siin ei kõrvaldatud ühtegi hoiatust.
- Kui mõni saladuse kandidaat on ehtne, vahetage see välja ja otsustage, kas ajalugu tuleb
  ümber kirjutada. Mandaatide väljavahetamist ega hävitavat ajaloo muutmist ei proovitud.
- Laske administraatoril kontrollida ligipääsmatuid skannerisätteid ja otsustada, kas
  privaatsete aruannete keelamine on MSRC eeskirjade järgi taotluslik.
- Andke heakskiidetud pilve-/ja andmebaasi testkeskkonnad ning mandaadid
  allesjäänud reaalajas valideerimiste jaoks turvaliste kanalite kaudu.

## Tõendid ja järeldus

Auditisessioon säilitab ajatempliga enne/ja pärast tehtud hoiatuste eksportfailid, API vead,
ametlikud väljalaskemetaandmed, inventari- ja lukustus-JSON-failid, npm-i käskude logid,
`pip-audit` väljundid, täpsed stdio päringu-kontrolli tulemused, lingitulemused ja
Gitleaksi redigeeritud aruande. Piiratud ligipääsuga kaasdokument viitab neile artefaktidele
ilma mandaate või autentitud turbeandmete algkuju sisse kandmata.

**Vastab uusimale MCP spetsifikatsioonile: osaliselt. Kõik näited töötavad:
pole tõendatud. Turvalisus: pole tõendatud.** Alusolukord on ajakohane ning
konkreetsed õppe- ja kalkulaatoripuudused on parandatud, kuid kaheksa vaadeldud
serverit kasutavad endiselt pärandprotokolli ning käivitamise turbe/ulatus
pole kontrollitud. Viimase reaalajas päringu kohaselt on endiselt **185 avatud Dependaboti hoiatust:
21 kriitilist, 45 kõrget, 97 keskmist ja 22 madalat**. Kolm PR-i viivad algsest 149 hoiatusjuhtumist uutesse versioonivahemikesse
jäävaid juhtumeid kohalikus keskkonnas; kolm muud reaalajas hoiatust olid auditeeritud main-harus juba lahendatud ning 33 on endiselt mõjutatud või
kohalikus keskkonnas parandamata.
Salajase teabe skannimise arvud pole teada, mitte null.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->