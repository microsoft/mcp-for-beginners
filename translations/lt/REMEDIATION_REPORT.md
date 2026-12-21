<!-- markdownlint-configure-file { "MD013": { "tables": false } } -->

# MCP mokymo programos taisymo ataskaita

## Verdiktas ir aprėptis

**Būsena atnaujinta 2026 m. gruodžio 3 d., patikrinus `main` ties
`5fea3b7f8d0919dd089a52c916daa0c89d44602c`.** Toliau aprašyti migracijos PR
(#nuo 1277 iki #1302) ir pradedančiųjų mokymosi kelio PR (#nuo 1318 iki #1332) yra
sujungti su `main`; tikrinant šią būseną kitų atvirų PR nebuvo. Tiesiogiai prižiūrimi
pavyzdžiai skirti MCP `2026-07-28`, o toliau nurodytoms
sritims pateikti natyvaus vykdymo neprisijungus įrodymai. Tai **nėra saugumo patvirtinimas ar kiekvieno
SDK, diegimo, išorinės integracijos ar dokumentacijos fragmento sertifikavimas**.

Pirminis auditas pradėtas ties `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`.
Bendra pirminio kodo tikrinimo revizija yra
`a76d99d1aab0efa8b4cfeb7089c8808d2970fd81`. Toliau pateikti atskirų modulių įrodymai
užfiksuoti pagal šias iki sujungimo buvusias revizijas ir yra **istoriniai**; dabartiniai
prieglobos aplinkoje gauti įrodymai pateikti skyriuje [CI, naujinimų aprėptis ir
atkūrimas](#ci-update-coverage-and-reproduction). Ši ataskaita pakeičia
migracijos būsenos teiginius datuotame [istoriniame audite](AUDIT_REPORT.md); ji
nekeičia pirminių to audito rezultatų.

Apimami **00–12** moduliai. Sugeneruoti `translations/` ir
`translated_images/` nebuvo nei redaguoti, nei skaičiuoti kaip tiesiogiai prižiūrimos programos.
Neapdoroti autentifikuoti saugumo eksportai, visas perspėjimų registras, pirminio kodo saugumo
įrodymai ir išsamūs komandų žurnalai lieka ribotos prieigos sesijos artefaktuose, o ne
šioje viešoje saugykloje.

## Oficialus atskaitos taškas

Oficialių leidimų/specifikacijų šaltiniai patikrinti 2026 m. gruodžio 2–3 d.
Visoje specifikacijos leidimų istorijoje nerasta naujesnės stabilios revizijos ar
naujesnio RC. Senesnė `2026-07-28-RC` nėra galutinė revizija.

| Komponentas                            | Nustatyta tikslinė versija                                          | Oficialūs įrodymai                                                                          |
| ------------------------------------ | -------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| MCP                                  | `2026-07-28`, galutinė                                      | [Specifikacija][spec], [leidimas][spec-release], [pakeitimų žurnalas][spec-changelog]                |
| Python SDK                           | `mcp==2.3.0`                                             | [Leidimas][python-release]                                                                  |
| TypeScript SDK                       | Modulinis klientas/serveris/branduolys `2.4.0`; Node adapteris `2.1.2` | [Leidimas][typescript-release]                                                              |
| Senasis monolitinis TypeScript paketas | `@modelcontextprotocol/sdk` leidimas `1.32.2`             | [Leidimas][legacy-typescript-release]; ne monolitinis SDK `2.4.0`                         |
| C# SDK                               | `ModelContextProtocol` `2.4.0`                           | [Leidimas][csharp-release]                                                                  |
| Java SDK / Spring AI                 | `2.2.0` / `2.1.0`                                        | [Java][java-release], [Spring AI][spring-release]                                          |
| Rust SDK                             | `rmcp` `3.12.1`                                          | [Leidimas][rust-release]                                                                    |
| Go                                   | Netaikoma                                           | Į aprėptį nepatenka nei sekamas Go pirminis kodas, nei `go.mod` failas                                                  |
| MCP Inspector                        | Oficialus pirminio kodo leidimas `2.17.0`                         | [Leidimas][inspector-release]; vykdytas pirminis kodas, o ne sėkmingai įdiegtas npm artefaktas |
| Saugumas / autorizavimas             | Revizija `2026-07-28`                                    | [Saugumo gairės][security-spec], [autorizavimas][authorization-spec]                    |

Išbandyti įrankių rinkiniai: Node `26.14.0`, CPython `3.13.17`, .NET SDK `10.0.404` /
vykdymo aplinka `10.0.15`, Temurin `25.0.5.1+2`, Maven `3.9.16`ir Rust `1.100.1`.
Tai yra **išbandytos versijos**, o ne įrodymas, kad veikia kiekviena deklaruota minimali vykdymo
aplinka. Įrankiai ir aplinkos buvo izoliuoti; visuotinės vykdymo aplinkos, prisijungimo duomenys,
saugumo nuostatos ir sertifikatų tikrinimas nebuvo keičiami.

## Istorinė saugumo perspėjimų momentinė kopija ir vietinis taikomumas

> **Istorinė momentinė kopija, o ne dabartinė perspėjimų būsena.** Visa šiame skyriuje pateikta informacija
> surinkta 2026 m. gruodžio 3 d. maždaug nuo 02:00 iki 02:32 UTC, prieš
> sujungiant migracijos PR. Rengiant šią ataskaitą dabartinė perspėjimų būsena nebuvo pakartotinai patikrinta,
> todėl čia apie ją neteigiama. Sujungti pakeitimai neįrodo, kad kuris nors
> GitHub perspėjimas uždarytas. Įgaliotasis prižiūrėtojas turėtų peržiūrėti saugumo
> skirtuką ir iš naujo vykdyti puslapiais pateikiamas užklausas (žr. [likusius operatoriaus
> darbus](#documentation-and-remaining-operator-work)).

Galutinė puslapiais pateikiamų API duomenų užklausa **2026 m. gruodžio 3 d., maždaug 02:00
UTC**, iš pradžių grąžino tuos pačius **185 įrašų ID** kaip ir pirminė
užklausa. Buvo surinkti visi puslapiai. Svarbu tai, kad naudojant
`state=open` užklaustas galinis taškas įtraukė **vieną įrašą, kuris jau buvo pažymėtas kaip ištaisytas spalio 23 d.**. Nepriklausoma
pakartotinė užklausa patvirtino šį neatitikimą. Suskaičiavus faktines įrašų
būsenas gauti **184 atviri perspėjimai**, o ne 185. Istorinis eksportas išsaugotas
tyliai neištrinant ištaisyto įrašo. Galutinė užklausa **02:32 UTC**
grąžino **182 atvirus įrašus ir tą jau ištaisytą įrašą**. Tiesioginės atskiros
API užklausos patvirtino, kad kiti du atskaitos būsenoje jau nebeaktualūs kritiniai įrašai buvo ištaisyti
02:28 UTC. Joks uždarymas nepriskiriamas migracijos PR, kurie tuo metu dar
nebuvo sujungti.

| Rimtumas  | Anksčiau atvirų | Galiausiai atvirų | Naujai už pradinio intervalo ribų vietinėje aplinkoje | Atskaitos būsenoje nebeaktualūs, ištaisyti per auditą | Vis dar pradiniame intervale vietinėje aplinkoje |
| --------- | -----------: | ---------: | -----------------------------------: | --------------------------------: | ------------------------------: |
| Kritinis  |           21 |         19 |                                   19 |                                 2 |                               0 |
| Aukštas      |           45 |         45 |                                   45 |                                 0 |                               0 |
| Vidutinis    |           96 |         96 |                                   96 |                                 0 |                               0 |
| Žemas       |           22 |         22 |                                   22 |                                 0 |                               0 |
| **Iš viso** |      **184** |    **182** |                              **182** |                             **2** |                           **0** |

Tai yra **atskirų perspėjimų skaičiai**, o ne unikalūs saugumo pranešimai ar įrodyti išnaudojimo
būdai. Sutikrinant kiekviename saugumo pranešime nurodytas intervalas palygintas su pradiniais
ir įtrauktais integracijos priklausomybių fiksavimo failais:

- **75** atvejų išsaugoti paketai nepatenka į pradinius intervalus.
- **98** atvejais paketų nėra iš naujo sugeneruotuose priklausomybių medžiuose.
- **9** atvejai susiję su pašalintais pasenusių kartu platinamų priklausomybių manifestais.
- **2 iš pradžių atviri įrašai** jau buvo nebeaktualūs atskaitos būsenoje ir
  momentinės kopijos sudarymo metu GitHub juos pažymėjo kaip ištaisytus.
- **1 papildomas ištaisytas įrašas** taip pat jau buvo nebeaktualus atskaitos būsenoje.

Nebuvimas nėra testo rezultatas: pakaitinių programų įrodymai užfiksuoti
atskirai. Vietinis intervalų palyginimas nėra nauja visų saugumo pranešimų patikra, perspėjimo
atmetimas ar uždarymas GitHub sistemoje. Pranešimo po pakeitimų išsiuntimo skaičiai atitiko atitinkamas
faktines atvirų įrašų būsenas, o ne nefiltruotų grąžintų eilučių skaičių.

| Šaltinis arba nuostata                  | Nustatytas rezultatas (momentinė kopija)                   | Liekantis veiksmas                                                                          |
| ---------------------------------- | -------------------------------------------- | ----------------------------------------------------------------------------------------- |
| Dependabot atviri / atmesti        | `182` / `0`; grąžintas vienas papildomas ištaisytas įrašas | Sujungus PR, iš naujo vykdyti puslapiais pateikiamą užklausą ir patikrinti būsenas                  |
| Atviri kodo skenavimo perspėjimai          | `0`                                          | Iš tuščio sąrašo negalima spręsti apie visą skenerio konfigūraciją                            |
| Saugyklos saugumo pranešimai              | `0`                                          | Neįrodo, kad nėra neatskleistų defektų                                               |
| Slaptųjų duomenų skenavimo perspėjimai             | **NEPATIKRINTA**, HTTP `404`                   | Administratorius turi nustatyti, ar prieiga negalima, ar skenavimas išjungtas                  |
| Atviri Dependabot sukurti PR       | `0`                                          | Taisymo PR parengti rankiniu būdu, o ne robotų                                   |
| Numatytosios CodeQL sąrankos konfigūracija | **NEPATIKRINTA**, HTTP `403`                   | Administratorius turi patikrinti taikomas nuostatas                                             |
| Saugumo naujinimų / perspėjimų nuostatos | **NEPATIKRINTA**, HTTP `404`                   | Jokios nuostatos nebuvo pakeistos                                                                  |
| Privatus pranešimas                  | API grąžino `enabled: false`                | Vadovautis [SECURITY.md](SECURITY.md) ir MSRC; be patvirtinimo neįjungti alternatyvos |

Privačiame **185 eilučių perspėjimų registre** išsaugoti visi 182 įrašai, kurie momentinės kopijos
sudarymo metu buvo atviri, ir trys atskaitos būsenoje nebeaktualūs ištaisyti įrašai. Jame pateikti šaltinio/ID,
GHSA/CVE, CVSS, paketo/ekosistema, manifesto ir atskaitos būsenos eilutės, pavyzdys, paveiktas
intervalas, pirmoji pataisyta versija, priklausomybės ryšys, roboto PR būsena, amžius pagal UTC,
atskaitos būsenos/dabartinės versijos, GitHub būsena, pataisų grupė ir sprendimas. Trūkstami API
duomenys aiškiai pažymėti kaip **NEPATIKRINTA**. Trys atskaitos būsenoje nebeaktualūs įrašai
nepriskiriami šiems pakeitimams ir nebuvo atmesti. Jokie faktiniai uždarymai nepriskiriami
šiam darbui.

### Priklausomybių taisymo grupės

Visi aštuoni toliau nurodyti PR buvo sujungti su `main` 2026 m. gruodžio 3 d.

| Aprėptis                     | Naujai išspręsti pradiniai atvejai | Saugumo PR     | Dabartinė migracija |
| ------------------------- | ---------------------------------: | --------------- | ----------------- |
| 02 modulis                 |                                 14 | [#1278][pr1278] | [#1284][pr1284]   |
| 03 modulis, įskaitant Rust |                                156 | [#1279][pr1279] | [#1289][pr1289]   |
| 04 modulis                 |                                  3 | [#1282][pr1282] | [#1301][pr1301]   |
| 10 modulis                 |                                  9 | [#1277][pr1277] | [#1290][pr1290]   |

Visa 04 modulio migracija (#1301) pakeičia minimalų senosios priklausomybės
naujinimą (#1282); abu PR sujungti. Atvejų skaičiai atspindi pradinio intervalo
sutikrinimą pirmiau pateiktoje momentinėje kopijoje ir nėra dabartinis perspėjimų skaičius.

## Migracijos ir natyvaus vykdymo stebėjimas

Visi šios lentelės PR sujungti su `main` (2026 m. gruodžio 3 d.). Vietiniai
įrodymai užfiksuoti pagal kiekvieno PR pirminį kodą prieš sujungimą, o ne pagal `main`; vėlesnis
vykdymas prieglobos aplinkoje pagal `main` aprašytas skyriuje [CI, naujinimų aprėptis ir
atkūrimas](#ci-update-coverage-and-reproduction). **IŠLAIKYTA** reiškia, kad nurodyta
vietinė patikra buvo sėkminga pagal užfiksuotą pirminį kodą. Teikėjų imitacijos tikrina SDK
integraciją, bet neįrodo prieigos prie veikiančių teikėjų. Bendrų rinkinių ir persidengiančių
natyvių/Inspector patikrų negalima sumuoti kaip nepriklausomų programų
skaičių.

| Modulis | Veiksmas ir įrodymai                                                                                                                                                                                                                   | Sujungtas PR       | Aiški riba                                                                                                             |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| 00     | Pataisyti teiginiai apie pagrindinio kompiuterio/kliento/modelio vaidmenis, aptikimą, MRTR, federaciją ir duomenų valdymą; keturios vietinės nuorodos ir apibrėžtos aprėpties Markdown sintaksės patikra sėkmingos                                                                                           | [#1293][pr1293] | Trijų diagramų pirminis kodas peržiūrėtas, bet jos neatvaizduotos                                                                                  |
| 01     | Pakeistos išgalvotos/pasenusios keturių kalbų API; C#/Java kompiliavimas, Python/JS įkėlimas/sintaksės patikra sėkmingi; 36 riboti faktinių ryšio kanalų apsikeitimai; galutinės JSON schemos patikros                                                                                | [#1302][pr1302] | Įterptiniai pavyzdžiai išbandyti atskirai; visiška atitiktis pirminiam projektui nesertifikuota                                                    |
| 02     | Dabartinės OAuth/saugumo pamokos ir apsaugotas oficialaus SDK pavyzdys; švarus npm diegimas/komponavimas, 21 testas, atskiras apsaugotas Inspector sąrašo gavimas/du iškvietimai                                                                                      | [#1284][pr1284] | Naršyklės/teikėjo/CIMD/debesijos integracija ir galutinis saugumo pranešimų atnaujinimas lieka nepatikrinti                                          |
| 03     | Atkuriami visi 14 npm šakninių projektų; 13 komponavimų ir JS sintaksės patikra, šeši tiksliniai rinkiniai ir 14 pagrindinių protokolo patikrų; septyni .NET komponavimai/bendroji bazinė patikra; šeši Java šakniniai projektai/19 testų; šešios natyvios Rust grupės; 46 Python patikros                              | [#1289][pr1289] | Vieną kartą baigėsi Python antrinio proceso paleidimo laukimo laikas; pakartotinai be pakeitimų atliktas visas vykdymas buvo sėkmingas; veikiantys modeliai/tapatybė/redaktorius/diegimas nepatikrinti |
| 04     | JS/TS keturi tikro protokolo testai; Python/puslapiavimo penki testai ir abu dokumentuoti klientai; atskiros .NET ir Aspire valdomos HTTP bazinės patikros; trys Java testai ir švarus patikrinimas; aštuonios Inspector operacijos                                | [#1301][pr1301] | Užbaigimo duomenys aiškiai nurodyti kaip imituoti; debesijos diegimas ir galutinis npm-audit atnaujinimas nepatikrinti                              |
| 05     | Pasenę šalutiniai kanalai pakeisti aiškiais dabartiniais procesais, teikėjų valdomais iškvietimais ir vykdomais pavyzdžiais; 31 Python patikra, keturi Java testai, bloknotų patikros neprisijungus ir penkios Inspector operacijos                                      | [#1285][pr1285] | Veikiančios Azure/Foundry/paieškos/tarpininkų/kokybė ir NVD skenavimas nepatikrinti                                                             |
| 06     | Išgalvotos standartinės bibliotekos/indėlio API pakeistos ribotu veikiančiu CSV serveriu; šeši testai, dokumentuotas klientas ir Inspector sąrašo gavimas/filtro iškvietimas sėkmingi                                                                                   | [#1296][pr1296] | Nėra URL/prieigos prie failų; publikavimas ir kitos platformos nepatikrinti                                                                 |
| 07     | Pakeistos nepalaikomos API/statistikos/atitikties teiginius trimis sintetiniais, šaltiniais pagrįstais scenarijais; devyni testai, klientų ir Inspector sąrašas/iškvietimo patikra, apsauganti nuo dešimtainės dalies praradimo                                                                  | [#1298][pr1298] | Klinikinis pagrįstumas ar tiesioginė EHR sąsaja nepatvirtinti/finansų/teikėjo pretenzija; išorinio serverio versijos palaikymas nepatvirtintas                          |
| 08     | Neužbaigtas pseudokodas pakeistas dabartine dokumentų paieška ir kliento darbo eiga; septyni nauji testai, išsaugoti šeši SQLite papildomų failų testai ir Inspector sąrašas/paieškos iškvietimo patikra                                                               | [#1297][pr1297] | Papildomas failas yra įprastas Python pagalbinis įrankis, o ne MCP galinis taškas                                                                     |
| 09     | Pašalintas Chainlit/Semantic Kernel `mcp<2` blokavimo veiksnys; dabartinis vietinis stdio/numatytasis HTTP ir apribotos apimties studijų plano CLI; 11 unittest patikrų, kompiliavimas ir dokumentuotos komandos veikia                                                           | [#1286][pr1286] | Viešasis Learn galinis taškas atmetė šiuolaikinį aptikimą; pasirenkamas aiškiai nurodytas senasis sąveikumas yra atskiras                        |
| 10     | Suvienodintos dabartinės SDK laboratorinės pamokos ir pašalinti pasenę įtraukti Inspector katalogai; 17 testų aplinkose su pip maišos užraktu ir fiksuota uv versija; tikri klausytojai, Chromium, laikinas Git ir užfiksuotas redaktoriaus paleidimas; CLI ir tikrosios Inspector grafinės sąsajos įrodymas | [#1290][pr1290] | Tiesioginė išvada, autentifikuota Toolkit/Copilot sąsaja, išorinis klonavimas ir tikroji redaktoriaus grafinė sąsaja nepatvirtinti                             |
| 11     | Pridėta viena kanoninė duomenų bazė/RAG programa 13 pamokų; 39 testai sėkmingi, vienas praleistas dėl tiesioginės duomenų bazės; tikrojo aptikimo regresijos ir Inspector įrankių patikros                                                                                 | [#1283][pr1283] | Tiesioginė PostgreSQL/RLS, tapatybė, įterpiniai, diegimas ir apkrova nepatvirtinti                                                     |
| 12     | Pataisyta įrankių sąranka ir suderinamumas/saugumo ribos; vietinės ir išorinės paskirties vietos veikia; esami skaičiuotuvo ir neapdoroti šiuolaikiniai patikrinimai sėkmingi                                                                                   | [#1288][pr1288] | Dabartinės programos sąsajos/OAuth/debesijos veiksmai neatlikti                                                                                 |

Ribotos apimties dabartinis inventorius papildo pradinius 77 kandidatus turinčius šakninius katalogus
naujai įtrauktais bendraisiais rinkiniais ir pakaitiniais pavyzdžiais. Jame
deklaruotos priklausomybės nurodomos atskirai nuo išbandytų vykdymo aplinkų ir užfiksuotos
perduodamos elgsenos. Dokumentinės pamokos, apibendrinti šakniniai katalogai, užrašinės, pagalbiniai įrankiai, klientai ir
pašalinti paleidimo paketai nepateikiami kaip atskirai veikiantys serveriai.
Dabartinės SDK deklaracijos ir užrakinimo failai išsaugoti, kad būtų galima atkurti aplinką pagal
užfiksuotus gimtosios aplinkos įrodymus, o ne kaip nuolatinės suderinamumo garantijos. Senasis
09 modulio numatytojo nustatymo senasis `mcp<2` apribojimas buvo pašalintas. Nė viena išsaugota deklaracija
netrukdo pataisyti pradinių įspėjimų intervalų; ši išvada nepakeičia užblokuotų naujų patarimų skenavimų.
Privatus pin sprendimų inventorius
atskiria tikrąsias SDK deklaracijas nuo plačios paieškos rezultatų, kuriuose aptinkami projektų pavadinimai ar
ypatybės.

## Protokolo ir saugumo gairių pakeitimai

| Reikalavimas             | Įgyvendinta arba išbandyta                                                                                                             | Ribojimas                                                                                                       |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------- |
| Bepopis branduolys          | Tikras aptikimas; užklausa `_meta`, serverio tapatybė, išsamūs rezultatai; nėra senojo rankos paspaudimo/seanso antraštės išbandytuose šiuolaikiniuose scenarijuose        | Tai nėra išsamus pirminio SDK atitikties testų rinkinys                                                            |
| Transportas               | Gimtieji stdio ir Streamable HTTP klientai/serveriai; šiuolaikinis HTTP maršrutizavimas/rezultatų patikros                                                  | Gamybinį tarpinį serverį, naršyklę, diegimą ir kilmės politiką reikia tikrinti pagal konkrečią aplinką              |
| MRTR                    | Faktinis kliento valdomas įvesties reikšmių nustatymas/teikėjo integracija, tipizuoti atsakymai ir apsaugota būsena taikomuose pavyzdžiuose                 | Vientisumas nereiškia vienkartinio panaudojimo ar poveikio idempotentiškumo; tiksliai pakartojus autorizuotą užklausą, poveikis gali pasikartoti |
| Atradimo įrodymai      | Python klientai aiškiai siunčia atradimo užklausą, patikrina `DiscoverResult`tada jį priima                                                   | Priverstinio režimo `discover()` pats savaime gali pateikti sintetinius podėlyje saugomus duomenis ir neįrodo, kas vyko tinkle                       |
| Rezultato/podėlio veikimas   | Tiesioginės patikros apima `resultType`, podėlio laukus, serverio tapatybę, deterministinį sąrašą ir netinkamus/trūkstamus įvesties duomenis įvardytuose rinkiniuose       | Inspektoriaus normalizavimas nėra kiekvieno tiesioginio lauko įrodymas                                                 |
| Puslapiavimas              | Nekintamas 12 išteklių katalogas, keturių elementų puslapiai, žymeklių tikrinimas, skaitomi įrašai ir pasenusių/netinkamų žymeklių klaidos                  | Netvirtinama, kad tai atitinka kelių rašytojų produkcinės aplinkos momentinės kopijos semantiką                                                      |
| Nebenaudojamos funkcijos     | Atranka/Šakniniai katalogai/Registravimo skirtumai, dabartiniai pakaitalai, pasirinktinai įjungiamos prenumeratos/eigos ir Tasks plėtinio žymėjimas                | Netvirtinama, kad kiekvienas pasirinktinis plėtinys buvo įdiegtas ar išbandytas                                            |
| OAuth ir autorizavimas | Išteklių serverio ir kliento/teikėjo atsakomybės, auditorija/išdavėjas/apimties patikros, žetonų persiuntimo nebuvimas, CIMD/PKCE/SSRF gairės | Interaktyvi integracija su išdavėju ir produkcinės aplinkos kelių nuomininkų valdikliai nepatikrinti                              |
| Pasitikėjimas ir šalutinis poveikis  | Skambinančiajam susietas autorizavimas, apribotos įvestys, mažiausios privilegijos principas, nepatikimas įrankių turinys ir suderinimo gairės                      | Netvirtinama bendrai, kad nuorodos, anotacijos ar turinio filtrai užtikrina autorizavimą                         |

Stebimoje šaltinio bazėje atlikus pasenusių šablonų paiešką rasta **19** atitikmenų; jie buvo klasifikuoti, o ne
aklai pašalinti: keturi galiojantys C# stdio-builder iškvietimai, šeši teiginiai, kad
sesijos antraščių nėra, vienas įterptasis MRTR atrankos metodo teiginys, vienas RSA
raktų generatoriaus inicijavimas ir septyni naudojimo atvejai/SDK klasės testuose `ClientSession`
Tai neįrodo pasenusios elgsenos tinkle. Istoriniai palyginimai,
aiškūs išorinio suderinamumo režimai, CLI alternatyvūs pavadinimai ir nebenaudojamų funkcijų
paaiškinimai sąmoningai taip ir įvardyti.

Tikslinė nepriklausoma pakeistų produkcinės aplinkos pasitikėjimo ribų statinė peržiūra
pranešė, kad **jos peržiūrėtoje aprėptyje nerasta naujų didelio patikimumo šaltinio kodo pažeidžiamumų
apimtyje**. Tai nebuvo visos bazinės versijos, vykdymo aplinkos, priklausomybių, diegimo ar formalus
saugumo vertinimas. Ribotos prieigos įrodymai atskleidžia SDK kraštinių atvejų apribojimus; jokia
jautri išvada nebuvo paskelbta viešu saugumo pranešimu.

## Skaitytuvų įrodymai ir spragos

| Patikra                           | Dabartiniai įrodymai                                                                                                              | Išlyga                                                                                                |
| ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Pradiniai „GitHub“ įspėjimų intervalai    | 2025 m. gruodžio 3 d. momentinėje kopijoje sutikrinti visi 185 pradiniai ID: 182 atviri ir trys sutvarkyti dar iki bazinės versijos; vietinėje aplinkoje naujai pašalinti 182       | Istoriniai, ne dabartinė įspėjimų būsena; tai nėra naujų saugumo pranešimų aprėptis ir šis darbas nelaikomas įspėjimų uždarymu         |
| npm audit patikros                      | Kelios aprėptį turinčios patikros sėkmingos; keli galutiniai atnaujinimai grąžino HTTP `429`; tiesioginio galinio taško TLS klaidos išsaugotos            | **NEPATVIRTINTA** ten, kur patikra nepavyko; ankstesni tik saugumo duomenų grafai nėra šiuolaikinės migracijos auditų rezultatai             |
| NuGet                           | Dvylika projektų patikrų, atliktų sukompiliuotų komponentų savininkų tikrinimo priemonėmis, nepranešė apie žinomus pažeidžiamumus                                           | Tai neįrodo visos programos saugumo                                                                        |
| Cargo                           | Po taisymų sėkmingai atlikti šeši savieji auditai; informaciniai priežiūros įspėjimai palikti                                       | Saugumo biuletenių atitikmenys ir „GitHub“ įspėjimų egzempliorių skaičius yra skirtingi rodikliai                                     |
| Java priklausomybių patikra           | NVD duomenų bazės/API prieiga nebuvo visiškai pasiekiama                                                                                            | **NEPATVIRTINTA**, tai nėra švari patikra                                                                             |
| Python                          | Išsaugoti ankstesni savosios patikros įrodymai; naujos prisegtos aplinkos atkuriamos ir patikros sėkmingos `pip check`                                  | Priklausomybių nuoseklumas nėra pažeidžiamumų paieška; ankstesni rezultatai nepatvirtina kiekvienos galutinės aplinkos saugumo |
| „Inspector“ pasirenkamas kompiliavimas iš šaltinio | 10 modulyje aiškiai nurodyti nepaisymo parametrai: šakninio katalogo, žiniatinklio ir paleidimo komponento auditų rezultatai buvo nuliniai; atskiro CLI paprojekčio atnaujinimas nepavyko `429`/TLS | Šaltinio leidimas, paskelbimas npm, CLI, GUI ir viso medžio auditas yra atskiri teiginiai                           |
| CodeQL                          | 03 modulio PR patikros sėkmingai atliko penkias kalbų analizes; vykdymas [`main` ties `5fea3b7`][main-codeql] sėkmingai atliko visas šešias (prideda Actions)   | Stebimi vykdymai neįrodo visos saugyklos konfigūracijos; numatytosios sąrankos nustatymai yra **NEPATVIRTINTI**       |
| Paslaptys                         | Galutiniu redaguotos darbinio medžio kopijos patikrinimu rastas vienas nepakeistas, pasibaigusio galiojimo laboratorijos JWT; patvirtintų galiojančių prisijungimo duomenų nerasta; API nepasiekiama         | Tai nėra galiojančių prisijungimo duomenų patikra realiuoju laiku ar išsami istorijos patikra; raktai neatnaujinti ir istorija neperrašyta                      |

„Inspector“ CLI patikros atliktos naudojant oficialų šaltinio komitą
`2069a1a4d8c777360621f4c90c04017012bd5fae`. Versijos `2.17.0` vykdymas buvo
nustatytas pagal tą šaltinį. Nepavyko patikrinti, ar npm paskelbtas paketas atitinka šį šaltinį.
10 modulyje aprašyti siauri, atkuriami pasirenkamų įrankių nepaisymo parametrai ir atskiras
GUI įrodymas; šie rezultatai nepatvirtina kitur naudoto švaraus CLI medžio.

## CI, atnaujinimų aprėptis ir atkūrimas

[PR #1281][pr1281] pridėjo pagal kelius filtruojamą savąjį tikrinimą, manifestų aptikimą,
bendro rinkinio priklausomybių ryšius ir Dependabot aprėptį. Jis sujungtas į
`main`.

### Dabartiniai priglobtos aplinkos įrodymai ties `main`

komitu `main` komite `5fea3b7f8d0919dd089a52c916daa0c89d44602c`, į kurį įtraukti visi
migracijos ir pradedančiųjų kelio PR:

- Šis [pavyzdinis patvirtinimo vykdymas][main-ci] (įvykus „push“ įvykiui; [darbo eigos
  apibrėžtis](.github/workflows/samples-ci.yml)) **buvo sėkminga: sėkmingai įvykdytos 29 iš 29 užduočių
  buvo sėkmingos**. Tai apima atrankos užduotį ir **28 savųjų vykdymo vienetų**
  (6 Cargo, 8 Maven, 3 npm, 2 NuGet ir 9 pip). Nė vienas nebuvo praleistas.
- Šis [CodeQL vykdymas][main-codeql] sėkmingai atliko visas **šešias** analizės užduotis: Rust,
  Actions, Python, JavaScript/TypeScript, Java/Kotlin ir C#. „GitHub“ nurodė, kad
  jo įvykis buvo `dynamic`; faktinė numatytosios sąrankos konfigūracija tebėra
  **NEPATVIRTINTA** (žr. [nustatymų lentelę](#historical-security-alert-snapshot-and-local-applicability)).
- Pakartotinis vietinis vykdymas tame pačiame komite sėkmingai įveikė **50** infrastruktūros regresijas
  (toliau pateiktame ankstesniame momentiniame vaizde užfiksuota 49). Visa atrankos ataskaita vėl
  aptiko **71** ekosistemų/katalogų įrašus, apimančius **99** sekamus
  manifestų ir užrakinimo failus, **28** vykdomuosius vienetus ir **43** narius, kuriuos apima
  bendras rinkinys.

Vėlesni pradedančiųjų kelio PR daugiausia susiję su dokumentacija, tačiau keturi iš jų
(#1323, #1325, #1329 ir #1332) taip pat pakeitė bloknotus, kodą arba testus, o
PR #1332 pakeitė pavyzdžių registrą. Šie pakeitimai atsirado po modulio
sekiklio prieš sujungimą surinktų įrodymų; sėkmingas priglobtos aplinkos vykdymas ties `main` juos apima.
Šis vykdymas nepatvirtina prieigos prie teikėjų realiuoju laiku, grafinio įrankio ar
pagalbinių technologijų veikimo, „Windows“ prieigos rakto failo privatumo ar visų įterptinių
dokumentacijos pavyzdžių.
00, 01 ir 12 moduliai neturi priglobto vykdymo vieneto; jų įrodymai yra
anksčiau užfiksuotos vietinės ir įterptinės patikros, o ne priglobta matrica.

### Istoriniai įrodymai iki sujungimo

Ankstesnėje integruoto šaltinio momentinėje kopijoje (`a76d99d1…`):

- **77** pirminiai audito kandidatai išlaiko aiškias klasifikacijas.
- **71** aptikti ekosistemos/katalogų įrašai apima **99** sekamus manifestus
  ir užrakto failus.
- **28** vietiniai vykdymo vienetai apima save ir **43** bendro rinkinio
  narius; nė vienas iš tų 71 įrašų nėra tyliai išmetamas.
- **49** infrastruktūros regresijos buvo sėkmingos, įskaitant tikrą Dependabot-YAML
  aprėptį, atskiro kliento/puslapiavimą/pagalbinės funkcijos maršrutizavimą ir sekamus sprendimo
  kelius.
- Atnaujintas statinis inventorius aptiko **72** priklausomybių deklaracijas ir
  išanalizavo **96** Python failus. Sintaksės analizė nėra programos vykdymas.

Skaičiai remiasi skirtingais, aiškiai apibrėžtais vardikliais. Bendras rinkinys neskaičiuojamas pakartotinai
kiekvienam gamybos projektui. Darbo eiga įvykdo ne visus įterptus Markdown pavyzdžius;
atskirų Module 01 keturių kalbų įrodymų negalima
pateikti kaip prieglobos aplinkoje vykdomos matricos aprėpties.

Tikslūs kiekvieno vieneto diegimo/kūrimo/ir testavimo argumentų masyvai saugomi
[pavyzdžių registre](../../.github/samples.json) ir paaiškinami
[vykdyklės dokumentacijoje](.github/scripts/README.md). Trūkstamos komandos, nenuliniai
išėjimo kodai ir nerasti testai laikomi klaidomis, o ne praleidimais.

```powershell
python -m unittest discover -s .github/scripts -p "test_*.py" -v
python .github/scripts/samples_ci.py --full --report sample-selection.json
python .github/scripts/samples_ci.py --run 03-GettingStarted/tests/python
```

Aukščiau pateikta komanda sukuria vietinę pasirinkimo ataskaitą; sugeneruotų žurnalų
arba autentifikuotų eksportų neįtraukite į saugyklą. Python sintaksės kompiliavimas nėra paketo kūrimas,
o sėkmingas pasirinkimas nereiškia, kad sėkmingai įvykdyta taikomosios programos matrica.

Šis [pirmasis integracijos bandymas][initial-ci] nepavyko dėl neteisingo Module 04 sprendimo
kelio ir trūkstamų ankstesnių Module 08/10 manifestų. Pastaruosius pateikė
jų perkėlimai. Antrasis bandymas patvirtino sprendimo kelio trūkumą. Jis buvo
ištaisytas PR #1281, įtraukus regresinį testą, kuris aptinka problemą prieš pataisymą. Antrasis
bandymas sėkmingai įvykdė kitus 28 darbus, įskaitant Module 08/10 pakaitalų.
Šis [pataisytas bendro šaltinio bandymas][final-ci] patvirtino versiją iki sujungimo
`a76d99d1…`: **SUCCESS, sėkmingai įvykdyti 29 iš 29 darbų**. Tai apėmė aptikimo
ir infrastruktūros užduotį bei visus **28 vietinius vykdymo vienetus**. Nė viena užduotis nebuvo
laukianti, atšaukta, nepavykusi ar praleista, kai buvo užfiksuotas galutinis rezultatas. Dokumentuoti
testų atvejų praleidimai, pavyzdžiui, atvejo su veikiančia duomenų baze, vis dar taikomi; sėkmingos užduotys
nepatvirtina tiesioginės integracijos aprėpties ar kiekvieno įterpto dokumentacijos pavyzdžio.

### Integracijos istorija

Modulių PR buvo parengti kaip vietiniai stekai ir nepriklausomi PR, tada sujungti
į `main` 2026 m. gruodžio 3 d. Ankstesnė peržiūros tvarka palikta kaip
nuoroda:

- Vietinis stekas **1287**: [#1278][pr1278] tada [#1284][pr1284].
- Vietinis stekas **1299**: [#1279][pr1279], [#1289][pr1289], tada [#1301][pr1301];
  Module 04 .NET rinkinys naudoja Module 03 pagalbinę funkciją.
- Vietinis stekas **1300**: [#1277][pr1277] tada [#1290][pr1290].
- Likę modulių PR buvo nepriklausomi. Šakninio katalogo istorinių dokumentų pakeitimai
  pateikti faile [#1280][pr1280]; ši ataskaita ir CI infrastruktūra pateiktos faile
  [#1281][pr1281].

Steko bazės/tvarkos/HEAD/eilės apsaugos buvo patikrintos prieš registraciją, o tikslūs
vėliau patikrintos sąlygos. Steko registravimas **ne** pats sujungė
PR, įjungė automatinį sujungimą, atmetė įspėjimus, perkėlė kitų savininkų šakas į naują bazę ar pakeitė
nustatymai. Vėlesni sujungimai užfiksuoti PR istorijoje.

## Dokumentacija ir likusios operatoriaus užduotys

Iš pradžių patvirtinti trūkstami vietiniai saitai ir nebeveikiantys adresai buvo
pataisyti arba pašalinti juos prižiūrinčių modulių PR. Pakaitiniai saitai buvo
patikrinti, o ne spėjami. Prieigos apriboti/sąlyginiai adresai lieka
aiškiai pažymėti kaip nepatikrinti. Apimties ribų lint patikros įrodymai nėra viso
repozitoriumo švaros įrodymas: išlikę formatavimo trūkumai, ypač ilgos eilutės moduliuose 01/02/04 ir
kai kuriose išplėstinėse temose, atskleisti atskiruose PR. Prieš sujungimą atlikus išsamią
Markdown saitų patikrą nustatyta **818 vietinių nuorodų** į **174
dokumentus**. Iš **449 išorinių adresų**, **441** buvo pasiekti sėkmingai; aštuoni lieka
nepatikrinti dėl atmestų/sąlyginių atsakymų, tinklo skirtųjų laikų arba dviejų
GitHub socialinės navigacijos puslapių, anoniminiams naudotojams grąžinančių HTTP 404. Prieraišos, neapdorotas HTML,
vykdymo metu naudojami URL ir prisijungusios sąsajos veikimas nebuvo patvirtinti. Atskira tik vietinė
angliškų dokumentų patikra šio atnaujinimo metu (už `translations/` ir
`translated_images/`) aptiko **1 520 nuorodų į vietinius failus** į **175 dokumentus**
ir nerado nė vieno iš tiesų trūkstamo taikinio; vienintelis pažymėtas elementas yra kodo bloko
klaidingai teigiamas radinys faile `03-GettingStarted/10-advanced/README.md`.
Jos skaičiavimo metodas skyrėsi nuo pirmiau pateiktų istorinių skaičių, todėl šių rinkinių
negalima lyginti, be to, išoriniai saitai nebuvo tikrinti iš naujo ir tebėra **NEPATIKRINTI**
sujungtoje būsenoje.

Po peržiūros kiekvieną pakeistą anglišką Markdown šaltinį būtina išversti iš naujo. Kiekvieno
modulio ir pradedančiųjų kelionės PR pateikiami tikslūs šaltinio keliai; apribotas
galutinis `retranslation-paths.json` pateikia visų migracijos PR jungtinį sąrašą. Šis
atnaujinimas taip pat keičia `README.md`, `changelog.md` ir `REMEDIATION_REPORT.md`.
Negalima rankiniu būdu redaguoti automatiškai sugeneruotų vertimų. Ties `main` commit `5fea3b7`, joks
commitas nepakeitė `translations/` nuo 2026 m. gruodžio 2 d., todėl išverstos kopijos atsilieka
Tik `samples-ci.yml` stebimas
`.github/workflows/`; vertimo darbo eiga, kuri `AGENTS.md` nurodo
šiame checkout nėra. Prižiūrėtojai turi patvirtinti naudojamą
Co-op Translator procesą, o ne manyti, kad vertimai buvo sugeneruoti.

Likusiems veiksmams reikia įgalioto prižiūrėtojo arba patvirtintos aplinkos:

1. Dabar, kai PR sujungti, iš naujo atlikite visų puslapių perspėjimų eksportus ir naujus
   vietinių saugumo pranešimų skenavimus, tada palyginkite juos su pirmiau pateikta istorine momentine kopija.
   Nelaikykite sujungtų pataisų perspėjimų uždarymu. Prieš atmetant perspėjimus, suderinkite tris
   pasenusius bazinės būsenos įrašus.
2. Patvirtinkite slaptųjų duomenų skenavimą, apsaugą nuo įkėlimo, saugumo naujinimų nustatymus ir
   faktinę CodeQL aprėptį. Dėl jautrių pranešimų vadovaukitės MSRC.
3. Atlikite realios aplinkos leidėjo/PKCE/CIMD, duomenų bazės/RLS, modelio, debesies/tarpinio serverio, sąsajos ir
   diegimo patikras naudodami patvirtintus išteklius ir kredencialus. Nelaikykite maketų
   arba loopback fikstūrų šiomis integracijomis.
4. Patikrinkite aukštesnio lygio SDK apribojimus ir užblokuotų skenerių įrodymus, taip pat įsitikinkite, kad
   visa atitikties testų seka atlikta prieš teigiant, kad pasiektas visiškas atitikimas.
5. Iš naujo sugeneruokite vertimus naudodami prižiūrimą procesą ir patvirtinkite, kad jis
   buvo paleistas, nes sujungti angliški pakeitimai dar neatsispindi vertimuose.

**Apibendrinant:** migracijos ir pradedančiųjų kelionės pakeitimai sujungti į
`main`. `5fea3b7`priglobtoji „Sample“ validacija (29 iš 29 užduočių) ir CodeQL
(šeši iš šešių analizės vykdymų) buvo sėkmingi, pirmosios šalies mokymo pavyzdžiai turi naujus
veikiančius sprendimus darbui neprisijungus, o likusios spragos užfiksuotos. Dabartinė
Saugumo skirtuko būsena šiai ataskaitai nebuvo patikrinta iš naujo: 182 atviri perspėjimai
istorinėje momentinėje kopijoje yra ankstesni už sujungimus ir nėra dabartinis skaičius.
Visiškas diegimo, skenerių ir protokolų sertifikavimas **nepatvirtintas**.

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
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->