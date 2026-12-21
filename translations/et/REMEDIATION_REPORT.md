<!-- markdownlint-configure-file { "MD013": { "tables": false } } -->

# MCP-i õppekava paranduste aruanne

## Hinnang ja ulatus

**Olekut värskendati 3. detsembril 2026, võrreldes `main` seisuga
`5fea3b7f8d0919dd089a52c916daa0c89d44602c`.** allpool kirjeldatud migratsiooni PR-id
(#1277 kuni #1302) ja algaja teekonna PR-id (#1318 kuni #1332) on
liidetud harusse `main`; selle oleku kontrollimise ajal polnud ühtegi muud PR-i avatud. Esimese osapoole
näited on mõeldud MCP-i jaoks `2026-07-28`, kusjuures allpool toodud
ulatuste kohta on olemas loomuliku võrguühenduseta täitmise tõendid. See **ei ole turvakontroll ega kõigi
SDK-de, juurutuste, väliste integratsioonide või dokumentatsiooninäidete sertifikaat**.

Algne audit algas versioonist `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`.
Ühendatud lähtekoodi valideerimise redaktsioon on
`a76d99d1aab0efa8b4cfeb7089c8808d2970fd81`. Allpool toodud moodulipõhised tõendid
salvestati nende ühinemiseelsete redaktsioonide põhjal ja on **ajaloolised**; praegused
majutatud tõendid leiate jaotisest [CI, uuenduste katvus ja
taastootmine](#ci-update-coverage-and-reproduction). See aruanne asendab kuupäevaga märgitud
ajaloolises auditile esitatud [migratsiooni olekut puudutavad väited](AUDIT_REPORT.md); see
ei kirjuta ümber auditi algseid tulemusi.

Moodulid **00 kuni 12** on kaetud. Genereeritud `translations/` ja
`translated_images/` ei olnud muudetud ega arvestatud esimese osapoole programmidena.
Autenditud turvaekspordi algandmed, täielik hoiatuste register, lähtekoodi turbe
tõendid ja üksikasjalikud käsulogi jäävad piiratud juurdepääsuga seansiartefaktidesse, mitte
sellesse avalikku hoidlasse.

## Ametlik lähtealus

Ametlikud väljalaske/spetsifikatsiooniallikad kontrolliti 2.–3. detsembril 2026. Täielikus
spetsifikatsiooni väljalasete ajaloos polnud uuemat stabiilset versiooni ega
uuemat RC-versiooni. Vanem `2026-07-28-RC` ei ole lõplik redaktsioon.

| Komponent                            | Vaadeldud sihtversioon                                          | Ametlikud tõendid                                                                          |
| ------------------------------------ | -------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| MCP                                  | `2026-07-28`, lõplik                                      | [Spetsifikatsioon][spec], [väljalase][spec-release], [muudatuste logi][spec-changelog]                |
| Pythoni SDK                           | `mcp==2.3.0`                                             | [Väljalase][python-release]                                                                  |
| TypeScripti SDK                       | Modulaarne klient/server/tuum `2.4.0`; Node'i adapter `2.1.2` | [Väljalase][typescript-release]                                                              |
| Pärandlik monoliitne TypeScripti pakett | `@modelcontextprotocol/sdk` väljalase `1.32.2`             | [Väljalase][legacy-typescript-release]; mitte monoliitne SDK `2.4.0`                         |
| C# SDK                               | `ModelContextProtocol` `2.4.0`                           | [Väljalase][csharp-release]                                                                  |
| Java SDK / Spring AI                 | `2.2.0` / `2.1.0`                                        | [Java][java-release], [Spring AI][spring-release]                                          |
| Rusti SDK                             | `rmcp` `3.12.1`                                          | [Väljalase][rust-release]                                                                    |
| Go                                   | Ei kohaldu                                           | Jälgitavat Go lähtekoodi ega `go.mod` pole ulatuses                                                  |
| MCP Inspector                        | Ametlik lähtekoodi väljalase `2.17.0`                         | [Väljalase][inspector-release]; lähtekoodi käivitamine, mitte edukas npm-i artefakti paigaldus |
| Turbe / autoriseerimine             | Redaktsioon `2026-07-28`                                    | [Turbejuhised][security-spec], [autoriseerimine][authorization-spec]                    |

Testitud tööriistaahelates olid Node `26.14.0`, CPython `3.13.17`, .NET SDK `10.0.404` /
käituskeskkond `10.0.15`, Temurin `25.0.5.1+2`, Maven `3.9.16`ja Rust `1.100.1`.
Need on **testitud versioonid**, ega tõenda, et kõik deklareeritud minimaalsed käituskeskkonna versioonid
töötavad. Tööriistad ja keskkonnad olid isoleeritud; globaalseid käituskeskkondi, mandaate,
turbesätteid ega sertifikaatide valideerimist ei muudetud.

## Ajalooline turvahoiatuste hetkeseis ja kohaliku kohaldatavuse hinnang

> **Ajalooline hetkeseis, mitte hoiatuste praegune olek.** Kõik selle jaotise andmed
> koguti 3. detsembril 2026 umbes kell 02.00–02.32 UTC, enne
> migratsiooni PR-ide ühinemist. Hoiatuste praegust olekut selle
> aruande jaoks uuesti ei päringustatud ja siin selle kohta väiteid ei esitata. Ühendatud muudatused ei tõenda, et ükski
> GitHubi hoiatus oleks suletud. Volitatud haldaja peaks avama vahekaardi Security
> ja käivitama uuesti lehekülgedega päringud (vt [operaatori ülejäänud
> ülesanded](#documentation-and-remaining-operator-work)).

Lõplik lehekülgedega API-kogumine **3. detsembril 2026 ligikaudu kell 02.00
UTC**, tagastas esialgu samad **185 kirje ID-d** mis algne
kogumine. Kõik leheküljed koguti. Oluline on, et päringupunkt, mida küsitleti koos
`state=open` sisaldas **ühte kirjet, mis oli juba 23. oktoobril parandatuks märgitud**. Seda
lahknevust kinnitas sõltumatu korduspäring. Kirjete tegelikke
olekuid loendades saadi **184 avatud hoiatust**, mitte 185. Ajalooline eksport säilitati
ilma parandatud kirjet vaikselt kustutamata. Lõplik päring kell **02.32 UTC**
tagastas **182 avatud kirjet ja selle juba parandatud kirje**. Üksikute kirjete
API otsepäringud kinnitasid, et ülejäänud kaks lähteolekus aegunud kriitilist kirjet märgiti parandatuks
kell 02.28 UTC. Parandusi ei omistata migratsiooni PR-idele, mis polnud selleks ajaks veel
ühendatud.

| Tõsidus  | Varem avatud | Lõplikult avatud | Kohalikult algsest vahemikust välja jäänud | Auditi ajal parandatuks märgitud lähteoleku kirjed | Kohalikult algses vahemikus alles |
| --------- | -----------: | ---------: | -----------------------------------: | --------------------------------: | ------------------------------: |
| Kriitiline  |           21 |         19 |                                   19 |                                 2 |                               0 |
| Kõrge      |           45 |         45 |                                   45 |                                 0 |                               0 |
| Keskmine    |           96 |         96 |                                   96 |                                 0 |                               0 |
| Madal       |           22 |         22 |                                   22 |                                 0 |                               0 |
| **Kokku** |      **184** |    **182** |                              **182** |                             **2** |                           **0** |

Need on **hoiatuse eksemplaride arvud**, mitte kordumatute nõuannete ega tõendatud ärakasutamis
teede arv. Kooskõlastamisel võrreldi iga nõuande esitatud vahemikku algsete
ja ühendatud integratsiooni lukufailidega:

- **75** eksemplaril on säilinud paketid, mis jäävad algsest vahemikust välja.
- **98** eksemplari puhul puuduvad paketid uuesti genereeritud sõltuvuspuudest.
- **9** eksemplari puudutavad eemaldatud aegunud komplekteeritud sõltuvuste manifeste.
- **2 algselt avatud kirjet** olid lähteversioonis juba lahendatud ning
  GitHub märkis need hetkeseisu kogumise ajal parandatuks.
- **1 täiendav parandatud kirje** oli samuti lähteversioonis juba lahendatud.

Puudumine ei ole testitulemus: asendusprogrammide tõendid on esitatud
eraldi. Kohalik vahemikuvõrdlus ei ole kõigi nõuannete uus skannimine, hoiatuse
eiramise märkimine ega GitHubi sulgemine. Tõuketeavituse loendused kattusid vastavate
tegelike avatud olekutega, mitte filtreerimata tagastatud ridade arvuga.

| Allikas või säte                  | Vaadeldud tulemus ((hetkeseis))                   | Järelejäänud tegevus                                                                          |
| ---------------------------------- | -------------------------------------------- | ----------------------------------------------------------------------------------------- |
| Avatud Dependaboti / eiratuks märgitud        | `182` / `0`; tagastati üks lisaks parandatud kirje | Käivitage nüüd, pärast PR-ide ühinemist, lehekülgedega päring uuesti ja kontrollige olekuid                  |
| Avatud koodiskannimise hoiatused          | `0`                                          | Ärge järeldage tühja loendi põhjal, et skanneri seadistus on täielik                            |
| Hoidla nõuanded              | `0`                                          | Ei tõenda, et avaldamata vigu pole                                               |
| Saladuste skannimise hoiatused             | **KINNITAMATA**, HTTP `404`                   | Haldaja peab eristama ligipääsu puudumist keelatud skannimisest                  |
| Avatud Dependaboti loodud PR-id       | `0`                                          | Parandus-PR-id koostati käsitsi, need polnud roboti PR-id                                   |
| CodeQL-i vaikehäälestuse konfiguratsioon | **KINNITAMATA**, HTTP `403`                   | Haldaja peab kontrollima kehtivaid sätteid                                             |
| Turvauuenduste / hoiatuste sätted | **KINNITAMATA**, HTTP `404`                   | Sätteid ei muudetud                                                                  |
| Privaatne teatamine                  | API tagastas `enabled: false`                | Järgige [faili SECURITY.md](SECURITY.md) ja MSRC-i juhiseid; ärge lubage alternatiivi ilma heakskiiduta |

Privaatne **185-realine hoiatuste register** säilitab kõik 182 kirjet, mis olid hetkeseisu ajal avatud,
ning kolm lähteolekus aegunud ja parandatuks märgitud kirjet. See sisaldab allika/ID-d,
GHSA-d,/CVE-d, CVSS-i, paketi/ökosüsteemi, manifesti ja lähteversiooni ridu, näidist, mõjutatud
vahemikku, esimest parandatud versiooni, sõltuvussuhet, roboti PR-i olekut, vanust UTC-s,
lähteversiooni/ja praeguseid versioone, GitHubi olekut, paranduste rühma ning käsitlust. Puuduvad API
andmed on sõnaselgelt märgitud **KINNITAMATA**. Kolme lähteolekus aegunud kirjeid ei omistata
neile muudatustele ning neid ei märgitud eiratuks. Ühtegi jooksvalt tuvastatud sulgemist ei arvestata
selle töö tulemuseks.

### Sõltuvuste parandusrühmad

Kõik alltoodud kaheksa PR-i liideti harusse `main` 3. detsembril 2026.

| Ulatus                     | Algseisus äsja käsitletud eksemplarid | Turbe-PR     | Praegune migratsioon |
| ------------------------- | ---------------------------------: | --------------- | ----------------- |
| Moodul 02                 |                                 14 | [#1278][pr1278] | [#1284][pr1284]   |
| Moodul 03, sealhulgas Rust |                                156 | [#1279][pr1279] | [#1289][pr1289]   |
| Moodul 04                 |                                  3 | [#1282][pr1282] | [#1301][pr1301]   |
| Moodul 10                 |                                  9 | [#1277][pr1277] | [#1290][pr1290]   |

Mooduli 04 täielik migratsioon (#1301) asendab pärandliku sõltuvuse minimaalse
uuenduse (#1282); mõlemad liideti. Eksemplaride arvud põhinevad algse vahemiku
kooskõlastusel, mis on talletatud ülaltoodud hetkeseisus, ega näita praeguste hoiatuste arvu.

## Migratsiooni ja loomuliku käivitamise jälgija

Kõik selle tabeli PR-id on liidetud harusse `main` (3. detsembril 2026). Kohalikud
tõendid salvestati iga PR-i ühinemiseelse lähtekoodi kohta, mitte versiooni `main`; hilisemat
majutatud käivitust kuupäeval `main` kirjeldatakse jaotises [CI, uuenduste katvus ja
taastootmine](#ci-update-coverage-and-reproduction). **LÄBITUD** tähendab, et nimetatud
kohalik kontroll läbis selle salvestatud lähtekoodiga. Teenusepakkuja võltsingud kontrollivad SDK
integratsiooni, kuid ei tõenda tegelikku ligipääsu teenusepakkujale. Jagatud testikomplekte ega kattuvaid
loomuliku käivitamise/Inspectori kontrolle ei tohi liita kokku sõltumatute rakenduste
arvuna.

| Moodul | Tegevus ja tõendid                                                                                                                                                                                                                   | Ühendatud PR       | Selgesõnaline piirang                                                                                                             |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| 00     | Parandatud hosti/kliendi/mudelrollid, avastamine, MRTR, föderatsioon ja andmekontrolli väited; neli kohalikku viidet ja piiratud Markdowni lintimine läbitud                                                                                           | [#1293][pr1293] | Kolm diagrammi vaadati lähtekoodi põhjal üle, kuid neid ei renderdatud                                                                                  |
| 01     | Asendati väljamõeldud/aegunud nelja keele API-d; C#/Java kompileerimine, Python/JS-i laadimine/süntaksikontroll läbitud; 36 piiratud tegeliku võrguvahetust; lõplikud JSON-skeemi kontrollid                                                                                | [#1302][pr1302] | Tekstisisesed näited testiti eraldi; täielikku ülesvoolu vastavust pole sertifitseeritud                                                    |
| 02     | Praegused OAuthi/turvatunnid ja ametliku SDK kaitstud näide; puhas npm-i paigaldus/järk, 21 testi ja Inspectori eraldi kaitstud loend/kaks päringut                                                                                      | [#1284][pr1284] | Brauseri/teenusepakkuja/CIMD/pilveintegratsioon ja nõuannete lõplik värskendamine pole kontrollitud                                          |
| 03     | Kõik 14 npm-i juurt taastuvad; 13 järku koos JS-i süntaksikontrolliga, kuus sihttestikomplekti ja 14 keskset protokollikontrolli; seitse .NET-i järku/ühine suitsutest; kuus Java juurt/19 testi; kuus Rusti loomuliku käivitamise rühma; 46 Pythoni kontrolli                              | [#1289][pr1289] | Ühel Pythoni alamprotsessi käivitamisel tekkis ajalõpp; muutmata täielik korduskäivitus õnnestus; reaalajas mudelite/identiteet/redaktor/juurutus kontrollimata |
| 04     | JS-i/TS-i neli tegeliku protokolli testi; Pythoni/lehekülgjaotuse viis testi ja mõlemad dokumenteeritud kliendid; .NET-i eraldiseisev ja Aspire'i hallatav HTTP suitsutest; kolm Java testi ja puhas verify; kaheksa Inspectori toimingut                                | [#1301][pr1301] | Lõpetamisandmed on selgesõnaliselt simuleeritud; pilve juurutamine ja npm-auditi lõplik värskendamine on kontrollimata                              |
| 05     | Pärandlikud tagakanalid asendati selgesõnaliste praeguste voogude, teenusepakkuja hallatavate päringute ja käivitatavate näidetega; 31 Pythoni kontrolli, neli Java testi, sülearvuti võrguühenduseta kontrollid ja viis Inspectori toimingut                                      | [#1285][pr1285] | Reaalajas Azure'i/Foundry/otsingu/vahendajad/kvaliteet ja NVD skannimine kontrollimata                                                             |
| 06     | Asendati väljamõeldud standardteegi/panustamise API-d piiratud tegeliku CSV-serveriga; kuus testi, dokumenteeritud klient ja Inspectori loend/filtri päring läbitud                                                                                   | [#1296][pr1296] | URL-i-/faililigipääs puudub; avaldamine ja muud platvormid kontrollimata                                                                 |
| 07     | Asendas toetamata API-d/statistika/vastavusväidetega, kasutades kolme sünteetilist, lähtekoodiga põhjendatud stsenaariumi; üheksa testi, klient ja Inspectori loend/kümnendkao kontroll läbitud                                                                  | [#1298][pr1298] | Kliiniline kehtivus ja reaalne EHR puuduvad/rahastaja/pakkuja nõue; välise serveri redaktsiooni tuge pole kontrollitud                          |
| 08     | Asendas puuduliku pseudokoodi praeguse dokumendiotsingu ja kliendi töövooga; seitse uut testi, kuus säilitatud SQLite'i kõrvalfaili testi ja Inspectori loend/otsingukutse läbitud                                                               | [#1297][pr1297] | Kõrvalfail on tavaline Pythoni abifunktsioon, mitte MCP lõpp-punkt                                                                     |
| 09     | Eemaldas Chainliti/Semantic Kerneli `mcp<2` tõkke; praegune kohalik stdio/HTTP vaikevalik ja piiratud õppeplaani CLI; 11 unittest-kontrolli, kompileerimine ja dokumenteeritud käsud läbitud                                                           | [#1286][pr1286] | Avalik Learn-lõpp-punkt lükkas tänapäevase tuvastuse tagasi; valikuline sõnaselge pärandühilduvus on sellest eraldi                        |
| 10     | Ühtlustas praegused SDK õppelaborid ja eemaldas aegunud komplektis olnud Inspectori puud. 17 testi räsiga lukustatud pip- ja külmutatud uv-keskkondades; päris kuulajad, Chromium, ajutine Git ja salvestatud redaktori käivitus; CLI ja tegeliku Inspectori GUI tõendus | [#1290][pr1290] | Reaalajas järeldamine, autentitud Toolkiti/Copiloti kasutajaliides, väline kloon ja tegelik redaktori GUI kontrollimata                             |
| 11     | Lisas ühe kanoonilise andmebaasi/RAG-rakenduse 13 õppetunni jaoks; 39 testi läbitud, üks reaalajas andmebaasi test vahele jäetud; tegeliku tuvastuse regressiooni- ja Inspectori tööriistakontrollid                                                                                 | [#1283][pr1283] | Reaalajas PostgreSQL-i/RLS, identiteet, manused, juurutus ja koormus kontrollimata                                                     |
| 12     | Parandas tööriistade seadistuse ja ühilduvuse/turvapiire; kohalikud ja välised sihtkohad läbitud; olemasoleva kalkulaatori ja tänapäevased toortestid läbitud                                                                                   | [#1288][pr1288] | Praeguse rakenduse kasutajaliides/OAuthi/pilvesamme ei käivitatud                                                                                 |

Piiratud praegune inventar täiendab algset 77 kandidaatsisendi juurt
äsja lisatud ühiste komplektide ja asendusnäidetega. See eristab
deklareeritud sõltuvused testitud käituskeskkondadest ja vaadeldud võrguprotokolli
käitumisest. Dokumenteerivad õppetunnid, koondjuured, märkmikud, abifunktsioonid, kliendid ja
eemaldatud käivituskomplektid pole esitatud iseseisvalt töötavate serveritena.
Praegused SDK deklaratsioonid ja lukufailid on säilitatud reprodutseeritavuse huvides, et võrrelda neid
salvestatud natiivsete tõenditega, mitte püsivate ühilduvusgarantiidena. Mooduli
09 vaikevaliku vana `mcp<2` piirang eemaldati. Ükski säilitatud deklaratsioon
ei takista algsete hoiatuste vahemike parandamist; see järeldus ei asenda blokeeritud värskeid nõrkuste skaneeringuid. Privaatne tihvtide otsuste inventar
eristab tegelikke SDK deklaratsioone projekti nimede või
omaduste laia otsingu vastetest.
omadustest.

## Protokolli ja turvajuhiste muudatused

| Nõue             | Rakendatud või katsetatud                                                                                                             | Piirang                                                                                                       |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------- |
| Olekuta tuum          | Tegelik tuvastus; päring `_meta`, serveri identiteet, täielikud tulemused; pärandkäepigistus puudub/seansi päisega tänapäevastes testitud radades        | See pole kõikehõlmav ülesvoolu SDK vastavustestide komplekt                                                            |
| Edastusviis               | Natiivsed stdio ja Streamable HTTP kliendid/serverid; tänapäevane HTTP marsruutimine/tulemuste kontrollid                                                  | Tootmisproksi, brauser, juurutus ja päritolupoliitikad vajavad keskkonnapõhist valideerimist              |
| MRTR                    | Tegelik kliendi hallatav sisendi lahendamine/pakkuja integreerimine, tüübistatud vastused ja kaitstud olek kohaldatavates näidetes                 | Terviklus ei tähenda ühekordset tarbimist ega mõju idempotentsust; sama täpselt lubatud päring võib mõju korrata |
| Tuvastuse tõendus      | Pythoni kliendid saadavad tuvastuspäringu sõnaselgelt, valideerivad `DiscoverResult`, seejärel võtavad selle kasutusele                                                   | Ainult sundrežiim `discover()` võib tagastada sünteetilisi vahemällu salvestatud andmeid ega tõenda võrguprotokolli                       |
| Tulemuse/vahemällukäitumine   | Toorkontrollid hõlmavad `resultType`, vahemäluvälju, serveri identiteeti, deterministlikku loendit ja vigaseid/nimetatud komplektides puuduvaid sisendeid       | Inspectori normaliseerimine ei tõenda iga toorvälja korrektsust                                                 |
| Lehitsemine              | Muutumatu 12 ressursiga kataloog, nelja üksusega lehed, kursori valideerimine, loetavad kirjed ja aegunud/vigase kursori vead                  | Tootmise mitme kirjutajaga hetktõmmise semantika kohta väidet ei esitata                                                      |
| Aegunud funktsioonid     | Sämplimine/Juured/Logimise eristused, praegused asendused, valikulised tellimused/edenemise ja Tasksi laienduse märgistamine                | Ei väideta, et iga valikulist laiendust juurutati või katsetati                                            |
| OAuth ja autoriseerimine | Ressursiserveri ja kliendi/pakkuja vastutusalad, sihtrühm/väljastaja/ulatuse kontrollid, märgipääsu edastamise puudumine, CIMD/PKCE/SSRF-i juhised | Interaktiivse väljastaja integreerimine ja tootmiskeskkonna mitme rentnikuga juhtelemendid kontrollimata                              |
| Usaldus ja kõrvalmõjud  | Kutsega seotud autoriseerimine, piiratud sisendid, vähimad õigused, ebausaldusväärne tööriista sisu ja kooskõlastusjuhised                      | Üldist väidet, et käepidemed, märkused või sisufiltrid autoriseerimist tagavad, ei esitata                         |

Jälgitava lähtekoodi aegunud mustrite otsing andis **19** vastet, mis liigitati, mitte ei eemaldatud pimesi: neli kehtivat C
stdio ehitaja kutset, kuus väidet selle kohta, et# seansi päised puuduvad, üks manustatud MRTR-i sämplimismeetodi väide, üks RSA
võtmegeneraatori lähtestamine ja seitse kasutust
SDK klassi/testides. Need ei tõenda pärandprotokolli käitumist. Ajaloolised võrdlused, `ClientSession`
selgesõnalised välised ühilduvusrežiimid, CLI varjunimed ja aegunud funktsioonide
selgitused jäävad teadlikult vastavalt märgistatud.
selgitused jäävad teadlikult vastavalt märgistatud.

Muudetud tootmise usalduspiiride kitsas sõltumatu staatiline ülevaatus
ei tuvastanud **ülevaadatud ulatuses uusi suure usaldusväärsusega lähtekoodi haavatavusi
selle ülevaatuse ulatuses**. See polnud kogu baasi, käitusaja, sõltuvuste, juurutuse ega formaalne
turbehinnang. Piiratud tõendusmaterjalis on alles SDK äärejuhtude piirangud; ühtki
tundlikku leidu ei avaldatud avaliku turvateatisena.

## Skannerite tõendus ja lüngad

| Kontroll                           | Praegune tõendus                                                                                                              | Täpsustus                                                                                                |
| ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Algsete GitHubi hoiatuste vahemikud    | Kõik 185 algset ID-d kooskõlastati 3. detsembri hetkeseisuga: 182 avatud ja kolm baasversioonis aegununa parandatud; 182 puhastati kohapeal       | Ajalooline, mitte praegune hoiatuste olek; ei hõlma uusi hoiatusi ega anna sellele tööle omistatavat reaalajas sulgemist         |
| npm-i auditid                      | Mitu piiratud ulatusega auditit läbis; mitmed lõplikud värskendused tagastasid HTTP `429`; otsesed lõpp-punktide TLS-tõrked säilitati            | **KONTROLLIMATA** tõrgete korral; varasemad ainult turbele keskendunud sõltuvusgraafikud pole tänapäevase migratsiooni audititulemused             |
| NuGet                           | Kaksteist projekti skaneeringut ei teatanud kompileeritud omanike kontrollides teadaolevatest haavatavustest                                           | See ei tõenda kogu rakenduse turvalisust                                                                        |
| Cargo                           | Kuus omapärast auditit läbis pärast parandusi; informatiivsed hooldushoiatused jäeti alles                                       | Nõrkuste vasted ja GitHubi hoiatuse eksemplaride arvud on erinevad mõõdikud                                     |
| Java sõltuvuste kontroll           | NVD andmebaasi/API ligipääs puudulik                                                                                            | **KONTROLLIMATA**, mitte puhas skaneering                                                                             |
| Python                          | Varasem natiivse auditi tõendus säilitati; uued kinnitatud keskkonnad taastati ja läbisid kontrollid `pip check`                                  | Sõltuvuste kooskõla ei ole nõrkuste skaneerimine; varasemad tulemused ei tõenda kõigi lõplike keskkondade turvalisust |
| Inspectori valikuline lähtekoodi ehitus | Mooduli 10 selgesõnalised ülekirjutused: juure, veebi ja käivitaja auditid tagastasid nulli; eraldi CLI alamprojekti värskendus ebaõnnestus `429`/TLS-i | Lähtekoodiväljalase, npm-i avaldamine, CLI, GUI ja kogu puu audit on eraldi väited                           |
| CodeQL                          | Mooduli 03 PR-kontrollid läbisid viie keele analüüsid; [`main` käivitus `5fea3b7`][main-codeql] läbis kõik kuus (lisab toimingud)   | Vaadeldud käivitused ei tõenda kogu hoidla konfiguratsiooni; vaikeseadistuse sätted on **KONTROLLIMATA**       |
| Saladused                         | Lõplik redigeeritud tööpuu skaneering leidis ühe muutmata aegunud labori JWT; kinnitatud kehtivaid mandaate polnud; API-le ligipääs puudus         | See pole kehtiva mandaadi kontroll reaalajas ega täieliku ajaloo skaneering; roteerimist ega ajaloo ümberkirjutamist ei tehtud                      |

Inspectori CLI-kontrollid kasutasid ametlikku lähtekoodi commit'i
`2069a1a4d8c777360621f4c90c04017012bd5fae`. Versiooni `2.17.0` käitamine
tuvastati selle lähtekoodi põhjal. npm-i avaldamise vastavus jäi kättesaamatuks.
Moodul 10 dokumenteerib kitsad, reprodutseeritavad valikuliste tööriistade ülekirjutused ja eraldi
GUI tõenduse; need tulemused ei tõenda mujal kasutatud puutumata CLI puu korrektsust.

## CI, uuenduste katvus ja kordamine

[PR #1281][pr1281] lisas teekonnapõhise natiivse valideerimise, manifestide tuvastamise,
ühiste komplektide sõltuvusservad ja Dependaboti katvuse. See liideti harusse
`main`.

### Praegune majutatud tõendus kuupäeval `main`

Commit'il `main` commit `5fea3b7f8d0919dd089a52c916daa0c89d44602c`, mis hõlmab kõiki
migratsiooni ja algajate teekonna PR-e:

- Näidisvalideerimise [näidiskäivitus][main-ci] (push-sündmus; [töövoo
  määratlus](.github/workflows/samples-ci.yml)) **õnnestus: 29 tööst 29
  läbisid**. Need hõlmavad valikutööd ja **28 natiivset käitusüksust**
  (6 Cargo, 8 Maven, 3 npm, 2 NuGet ja 9 pip). Ühtegi ei jäetud vahele.
- CodeQL-i [käivitus][main-codeql] läbis kõik **kuus** analüüsitööd: Rust,
  Actions, Python, JavaScript,/TypeScript, Java,/Kotlin ja C#. GitHub teatas,
  et selle sündmus oli `dynamic`; tegelik vaikeseadistuse konfiguratsioon jääb
  **KONTROLLIMATA** (vt [sätete tabelit](#historical-security-alert-snapshot-and-local-applicability)).
- Kohalik korduskäivitus samal commit'il läbis **50** taristu regressioonid
  (varasemas hetkeseisus registreeriti allpool 49). Täielik valikuaruanne
  tuvastas taas **71** ökosüsteemi/kataloogikirjet, mis hõlmavad **99** jälgitavaid
  manifesti- ja lukufaile, **28** käivitatavaid üksusi ja **43** ühise komplektiga kaetud liikmeid.
  ühise komplektiga kaetud liikmeid.

Hilisemad algaja teekonna PR-id on enamasti dokumentatsioon, kuid neli neist
(#1323, #1325, #1329 ja #1332) muutsid ka märkmikke, koodi või teste ning
PR #1332 muutis näidisregistrit. Need muudatused tehti pärast mooduli
jälgija ühinemiseelset tõendusmaterjali; edukas majutatud käivitus kuupäeval `main` hõlmab neid.
See käivitus ei tõenda reaalajas juurdepääsu pakkujale, graafiliste tööriistade ega
abitehnoloogia käitumist, Windowsi märgifaili privaatsust ega iga tekstisisest
dokumentatsiooninäidet.
Moodulitel 00, 01 ja 12 pole majutatud käitusüksust; nende tõendus on
ülal kirjas olev varasem kohalik ja tekstisisene kontroll, mitte majutatud maatriks.

### Ajalooline ühinemiseelne tõendus

Varasema integreeritud lähtekoodi hetkeseisu järgi (`a76d99d1…`):

- **77** algsetele auditikandidaatidele on antud selgesõnalised liigitused.
- **71** tuvastatud ökosüsteemi/kataloogikirjet hõlmavad **99** jälgitavaid manifeste
  ja lukufaile.
- **28** Natiivsed käitusüksused hõlmavad endid ja **43** ühise komplekti
  liikmeid; ühtki neist 71 kirjest ei jäeta vaikselt välja.
- **49** taristu regressiooni läbisid, sealhulgas tegelik Dependaboti YAML-i
  katvus, iseseisva kliendi/lehitsemine,/abifunktsiooni marsruutimine ja jälgitavad lahenduse
  teed.
- Uuesti loodud staatiline inventar leidis **72** sõltuvusdeklaratsiooni ja
  parsitud **96** Pythoni faili. Süntaksi parsimine pole programmi käitamine.

Arvud kasutavad eri, selgesõnaliselt määratletud nimetajaid. Ühist komplekti ei loeta iga tootmisprojekti puhul korduvalt. Kõiki tekstisiseseid Markdowni näiteid töövoos ei käivitata; mooduli 01 eraldi nelja keele tõendust ei tohi
esitada majutatud maatriksi katvusena.
esitada majutatud maatriksi katvusena.
esitada majutatud maatriksi katvusena.

Iga käitusüksuse täpsed installi-,/ehituse- ja/testikäsu argumentide massiivid on
[näidisregistris](../../.github/samples.json) ja selgitatud
[käivitaja dokumentatsioonis](.github/scripts/README.md). Puuduvad käsud, nullist erinevad
väljumiskoodid ja tühjalt leitud testikomplektid põhjustavad tõrke, mitte vahelejätu.

```powershell
python -m unittest discover -s .github/scripts -p "test_*.py" -v
python .github/scripts/samples_ci.py --full --report sample-selection.json
python .github/scripts/samples_ci.py --run 03-GettingStarted/tests/python
```

Ülaltoodud käsk loob kohaliku valikuaruande; ära salvesta genereeritud logisid
ega autentitud ekspordifaile. Pythoni süntaksi kompileerimine pole paketi ehitus
ning edukas valija pole edukas rakenduse maatriks.

Esimene [integratsioonikäivitus][initial-ci] ebaõnnestus vale mooduli 04 lahenduse
tee ja varasemate mooduli 08/10 manifesti puudumise tõttu. Viimased lisati
migratsioonidega. Teine käivitus kinnitas lahenduse tee vea. See
parandati PR-is #1281 koos regressioonitestiga, mis nurjub enne parandust. Teise
käivituse ülejäänud 28 tööd läbisid, sealhulgas mooduli 08/10 asendust.
Parandatud [ühendatud lähtekoodi käivitus][final-ci] valideeris ühinemiseelse versiooni
`a76d99d1…`: **EDUKAS, 29 tööd 29-st läbitud**. Need hõlmasid tuvastamise
ja taristu tööd ning kõiki **28 natiivset käitusüksust**. Ükski töö polnud
lõpptulemuse lugemise ajal ootel, tühistatud, ebaõnnestunud ega vahele jäetud. Dokumenteeritud
testjuhtumite vahelejätud, näiteks reaalajas andmebaasi juhtum, kehtivad endiselt; edukad tööd ei
tõenda reaalajas integreerimise katvust ega kõiki tekstisiseseid dokumentatsiooninäiteid.

### Integratsiooniajalugu

Mooduli PR-id valmistati ette natiivsete virnade ja sõltumatute PR-idena ning liideti harusse
harusse `main` 3. detsembril 2026. Varasem ülevaatusjärjekord on säilitatud
viiteks:

- Natiivne virn **1287**: [#1278][pr1278] seejärel [#1284][pr1284].
- Natiivne virn **1299**: [#1279][pr1279], [#1289][pr1289], seejärel [#1301][pr1301];
  Mooduli 04 .NET-i komplekt kasutab mooduli 03 abifunktsiooni.
- Natiivne virn **1300**: [#1277][pr1277] seejärel [#1290][pr1290].
- Ülejäänud mooduli PR-id olid sõltumatud. Juure ajaloolise dokumentatsiooni uuendused
  on asukohas [#1280][pr1280]; see aruanne ja CI taristu on asukohas
  [#1281][pr1281].

Virna alus/järjekord/tipu/järjekorra kaitsed kontrolliti enne registreerimist ning täpsed
järeltingimused kontrolliti pärast seda. Virna registreerimine **ise** ei liitnud
PR-e, ei lubanud automaatset liitmist, ei sulgenud hoiatusi, ei rebase'inud teiste omanike harusid ega muutnud
seadistused. Järgnevad ühendamised on kirjas PR-i ajaloos.

## Dokumentatsioon ja ülejäänud operaatoritööd

Algselt kinnitatud puuduvad kohalikud viited ja aegunud sihtkohad
parandati või eemaldati neid haldavate moodulite PR-ides. Asenduslingid
kontrolliti, mitte ei arvatud ära. Ligipääsupiiranguga/tingimuslikud sihtkohad jäävad
selgesõnaliselt kontrollimata. Piiratud ulatusega lintimise tõendid ei tähenda, et kogu repositoorium oleks puhas:
alles jäetud vormindusprobleemid, eelkõige pikad read moodulites 01/02/–04 ja
mõnes edasijõudnutele mõeldud materjalis, on üksikutes PR-ides avalikustatud. Ühendamiseelne Markdowni linkide täielik kontroll tuvastas
kohalikku viidet **818** kokku **174
dokumendis**. Neist **välisest sihtkohast**, **441** andis vastuse edukalt; kaheksa jäävad
kontrollimata keelatud/tingimuslike vastuste, võrgu ajalõppude või kahe
GitHubi anonüümsele kasutajale HTTP 404 vastuse andva sotsiaalse navigatsiooni lehe tõttu. Ankrute, toore HTML-i, käitusaja URL-ide ega sisselogitud kasutajaliidese käitumise vastavust ei kinnitatud. Eraldi ainult kohalikke faile hõlmav
ingliskeelsete dokumentide kontroll selle värskenduse käigus
näitas, et väljaspool (ja `translations/` asuvatest dokumentidest
`translated_images/`) leiti **1 520 kohalikku failiviidet** kokku **175 dokumendis**
ning ühtegi tegelikult puuduvat sihtkohta ei leitud; ainus märgitud üksus on koodiploki
valepositiivne tulemus failis `03-GettingStarted/10-advanced/README.md`. Selle kontrolli
loendusmeetod erines eespool toodud ajalooliste arvude meetodist, mistõttu need kaks kogumit pole
võrreldavad; välislinke uuesti ei kontrollitud ja need jäävad **KONTROLLIMATA**
ühendatud oleku puhul.

Iga muudetud ingliskeelne Markdowni lähtefail tuleb pärast ülevaatamist uuesti tõlkida. Iga
mooduli ja algaja teekonna PR loetleb täpsed lähtefailide teed; piiratud
lõplik fail `retranslation-paths.json` sisaldab migratsiooni PR-ide kõigi failide ühendloendit. See
värskendus muudab ka faile `README.md`, `changelog.md` ja `REMEDIATION_REPORT.md`.
Ärge muutke genereeritud tõlkeid käsitsi. Seisuga `main` commit `5fea3b7`, pole ükski commit
muutnud faili `translations/` alates 2. detsembrist 2026, mistõttu tõlgitud koopiad ei kajasta
ühendatud ingliskeelseid muudatusi. Ainult `samples-ci.yml` on jälgitav failis
`.github/workflows/`; tõlketöövoogu, mis `AGENTS.md` sellele viitab,
selles töökoopias pole. Haldajad peavad kontrollima kasutusel olevat
Co-op Translatori protsessi, mitte eeldama, et tõlgete uuesti genereerimine toimus.

Ülejäänud toimingud peab tegema volitatud haldaja või heakskiidetud keskkonnas:

1. Nüüd, kui PR-id on ühendatud, käivitage uuesti kõik lehekülgede kaupa eksporditavad hoiatuste loendid ja tehke uued
   natiivsed turvanõuannete skannimised ning võrrelge neid eespool toodud ajaloolise hetkeseisuga.
   Ärge käsitlege ühendatud paiku suletud hoiatustena. Enne hoiatuste sulgemist viige kooskõlla kolm
   lähteandmete põhjal aegunud kirjet.
2. Kinnitage saladuste skannimine, tõukekaitse, turvavärskenduste seaded ja
   CodeQL-i tegelik katvus. Tundliku teabe edastamisel järgige MSRC juhiseid.
3. Viige lõpule reaalajas väljastaja/PKCE/CIMD-i ja andmebaasi/RLS-i, mudeli ja pilve/puhverserveri, kasutajaliidese ning
   juurutamise kontrollid heakskiidetud ressursside ja mandaatidega. Ärge käsitlege mõistatusandmeid
   ega loopback-testseadistusi nende integratsioonidena.
4. Uurige SDK-de ülesvoolu piiranguid ja blokeeritud skanneri tõendeid ning kontrollige
   kogu vastavustestide komplekti enne täieliku vastavuse väitmist.
5. Genereerige tõlked kasutusel oleva protsessi kaudu uuesti ja kinnitage, et see
   käivitus, sest ühendatud ingliskeelsed muudatused pole tõlgetes veel kajastatud.

**Kokkuvõtteks:** migratsiooni ja algaja teekonna muudatused on ühendatud harusse
`main`. `5fea3b7`, hostitud Sample'i valideerimine (29 tööd 29-st) ja CodeQL-i
(kuus analüüsi kuuest) käivitust õnnestusid, esimese osapoole õppematerjalide näited on saanud ajakohased
võrguta töötavad asendused ning ülejäänud puudujäägid on kirja pandud. Praegust
vahekaardi Security olekut pole selle aruande jaoks uuesti kontrollitud: ajaloolise hetkeseisu 182 avatud hoiatust
pärinevad ühendamiseelsest ajast ega näita praegust arvu.
Juurutamise, skannerite ja protokollide täielik sertifitseerimine **pole kinnitatud**.

[spec]: https://modelcontextprotocol.io/specification/2026-07-28
[spec-release]:
  https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28
[spec-changelog]:
  https://modelcontextprotocol.io/specification/2026-07-28/changelog
[python-release]:
  https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0
[typescript-release]:
  https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0
[legacy-typescript-release]:
  https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2
[csharp-release]:
  https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0
[java-release]:
  https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0
[spring-release]:
  https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0
[rust-release]:
  https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1
[inspector-release]:
  https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0
[security-spec]:
  https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[authorization-spec]:
  https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[initial-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47016674150
[final-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47019905957
[main-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840
[main-codeql]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357
[pr1277]: https://github.com/microsoft/mcp-for-beginners/pull/1277
[pr1278]: https://github.com/microsoft/mcp-for-beginners/pull/1278
[pr1279]: https://github.com/microsoft/mcp-for-beginners/pull/1279
[pr1280]: https://github.com/microsoft/mcp-for-beginners/pull/1280
[pr1281]: https://github.com/microsoft/mcp-for-beginners/pull/1281
[pr1282]: https://github.com/microsoft/mcp-for-beginners/pull/1282
[pr1283]: https://github.com/microsoft/mcp-for-beginners/pull/1283
[pr1284]: https://github.com/microsoft/mcp-for-beginners/pull/1284
[pr1285]: https://github.com/microsoft/mcp-for-beginners/pull/1285
[pr1286]: https://github.com/microsoft/mcp-for-beginners/pull/1286
[pr1288]: https://github.com/microsoft/mcp-for-beginners/pull/1288
[pr1289]: https://github.com/microsoft/mcp-for-beginners/pull/1289
[pr1290]: https://github.com/microsoft/mcp-for-beginners/pull/1290
[pr1293]: https://github.com/microsoft/mcp-for-beginners/pull/1293
[pr1296]: https://github.com/microsoft/mcp-for-beginners/pull/1296
[pr1297]: https://github.com/microsoft/mcp-for-beginners/pull/1297
[pr1298]: https://github.com/microsoft/mcp-for-beginners/pull/1298
[pr1301]: https://github.com/microsoft/mcp-for-beginners/pull/1301
[pr1302]: https://github.com/microsoft/mcp-for-beginners/pull/1302

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->