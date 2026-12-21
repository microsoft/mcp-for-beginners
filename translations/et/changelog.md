# Muudatuste logi: MCP algajatele mõeldud õppekava

See dokument kajastab kõiki olulisi muudatusi, mis on tehtud Model Context Protocoli (MCP) algajatele mõeldud õppekavas. Muudatused on esitatud pöördkronoloogilises järjestuses (uusimad muudatused ees).

## 10. detsember 2026

### Tööriistade, mudelinäidete ja sõltuvuste värskendamine

- Lisati valikuline [kohaliku koodiotsingu harjutus](./03-GettingStarted/02-client/solution/python/code-lookup/README.md)
  ajutise hoidla ning Pythoni stdio-kliendi ja -serveri abil. See
  selgitab protsessi õigusi, kohalikke vahemäluandmeid ja mudeliandmete avaldumist.
- Inspectorit puudutavad praegused juhised ja käivitatavad käsud uuendati parandatud versioonile
  [Inspector 2.18.0](./03-GettingStarted/13-mcp-inspector/README.md).
  Varasemat versiooni 2.17.0 puudutab
  [ülesvoolu turvateade](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
  Ajaloolistes valideerimiskirjetes on alles testitud versioonid.
- Foundry Toolboxi konfiguratsioonis asendati aegunud mudelite näited
  ja [otsese genereerimise õppetunnis](./05-AdvancedTopics/mcp-sampling/README.md)
  järgmisega `gpt-5.6-sol`. Genereerimisnäites kasutatakse Responses API arutluspingutuse
  parameetrit temperature asemel ning selgitatakse väljundtokenite piiranguid.
- Mõjutatud näidetes uuendati OpenAI, httpx2 ja Azure Identity sõltuvusi.
  Moodulis 10 kontrollitakse nüüd lukufaili kooskõla ning valideeritakse külmutatud `uv` ja
  räsidega kontrollitud `pip` paigaldusi CI-s.
- Mooduli 11 `httpx2` versioon kinnitati väärtusele `2.17.1`, mis ühildub dokumenteeritud
  Pythoni 3.13 käituskeskkonnaga, ning lisati `aiohttp`, mida Azure Identity asünkroonsus nõuab.
- Parandati [C# kliendi õppetunni](./03-GettingStarted/02-client/README.md)
  lingid ametlike prompt’i- ja ressursinäidete juurde.

## 5. detsember 2026

### Avaldamisvalmiduse puuduste kõrvaldamine

- Muutumatu `cross-spawn` ülekirjutus uuendati ülesvoolu versioonile 7.1.1
  commit ning mõjutatud npm-i lukufailid värskendati
  [GHSA-w3gc-668g-rf8f](https://github.com/advisories/GHSA-w3gc-668g-rf8f).
  See asendab varem kasutatud versiooni 7.1.0 leevendust uue turvateate puhul;
  kuupäevaga migratsioonikirje jääb muutmata.
- Enne teenusepakkuja päringute edastamist eemaldatakse heakskiitmata pagasi omadused
  ning mõlemas kohalikus tokeni
  otspunktis lükatakse tagasi kliendi mitu autentimismeetodit. Parandusi katavad Pythoni ja TypeScripti regressioonitestid.
- Värskendati Microsofti turvateate malli ning jäeti eiramisloendisse kohalikud
  keskkonnavariandid, pesastatud ehitusväljund ja pytesti vahemälud, säilitades samal ajal
  keskkonnamallid.
- Lähtekoodihoidlast eemaldati kolm genereeritud MCP Appsi faili. Näite
  juhised ehitavad nüüd kasutajaliidese komplekti enne käivitamist; puhas ehitus ja
  SDK-l põhinev ressursitest genereerivad vajalikud väljundfailid uuesti.
- Parandati praegused vastavuse kokkuvõtted, uuendati README näidis-CI
  tõendusmaterjal uusima 37/37 peaharu käivituse andmetega ning asendati kahe katkise Watchi
  ja Stari märgi sihtkohad. Varasemad kuupäevaga audititulemused jäävad muutmata.

### Kliendi-/ja serveri vastavuskontrolli läbimine

- Lisati ainult loopback-liidest kasutav Pythoni SDK draiver kõigi 32 ülesvoolu nõutava kliendistsenaariumi jaoks, ilma tõrgete baasnäitajata; iga stsenaariumi juhtmetasandi kirjed säilitati.
  Lisati negatiivne klient, mis peab täpselt puuduva metaandme kontrolli tõttu läbi kukkuma.
- Käivitaja testid lükkavad tagasi puuduva tõendusmaterjali, ootamatud õnnestumised ja mitteseotud tõrked.
  Parandati kanooniline Pythoni lüüs, mis puhverdab tellimuste vastuseid, ning lisati
- koopia identiteedi metaandmed. Nüüd läbitakse neli kontrolli ja baasnäitaja väheneb
  34-lt 30-le; ülejäänud lüngad on selgesõnalised, mitte väide täieliku vastavuse kohta.
  Järgnev loopback-Origin-parandus vähendab baasnäitaja 29 kontrollini,
- millest igaüks on märgitud
  . Eraldi viite `not implemented in lesson scope`testandmestik läbib 37
  37 nõutavat serveristsenaariumi ilma baasnäitajata; selle/tulemus ei tõenda korvinäite vastavust.
  Uuendati
- kontrollvärava dokumentatsiooni [, testides](./.github/conformance/README.md)õppetundi, võimekuste maatriksit ja teostusaruannet. See asendab
  varasema väite ainult serverit hõlmava kontrollvärava kohta; ajaloolised tulemused jäävad Git-ajaloos alles.
  Kaugkoostalitlusvõime kuupäevaga tõendusmaterjali säilitamine

### Lisati

- Microsoft Learni juhtmetasandi vaatlused [tagasilükatud juulikuu avastamiskatse ning eraldi selgesõnaline pärandühendus,](./03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md):
  mis leppis kokku kuupäeva 2025-06-18 ja loetles tööriistad. Tööriistakutseid ega mandaate ei kasutatud.
  Lisati valikuline jälgija ja viis võrguühenduseta testi, mis lükkavad tagasi vaikse allapoole ühilduvusrežiimi lülitumise,
- eristavad autoriseerimistõrkeid ning takistavad pärandkataloogi
  kirjeldamist juulikuu tõendusmaterjalina. Näidiste CI käivitab need uuesti ka siis, kui salvestis muutub.
  Uuendati võimekuste maatriksit ja teostusaruannet, säilitades
- Foundry hostitud otspunktide piirangud ja 3. detsembri vaatluse.
  4. detsember 2026

## Otsustusülevaate tootmisvalmiduse puuduste kõrvaldamine

### Lisati praktilised laborid, kõigil kohalikud testandmed ja negatiivsed testid:

- Püsivad ülesanded
  - [: valikuline,](./05-AdvancedTopics/mcp-tasks/README.md)püsivad käepidemed,
    sisend, tühistamise kavatsus ja `tasks/update` teistsugune helistaja, kellele juurdepääs keelatakse.
    Lüüsi poliitika
  - [marsruutimine ja](./05-AdvancedTopics/mcp-gateway-policy/README.md):
    päised, mida kontrollitakse sisu järgi, ulatuse suurendamine, `Mcp-Param-*` ja W3C jälgimiskontekst.
    Ettevõtte autentimise valikaine
  - [kasutaja delegeerimine, kliendi mandaadid ja EMA ID-JAG-vahetus kolme](./05-AdvancedTopics/mcp-enterprise-auth/README.md):
    eraldiseisva sihtrühmaga.
    Avastamine ei tähenda usaldamist
  - [kohalik](./06-CommunityContributions/discover-vs-trust/README.md):
    valideerimine, etapi järgi märgistatud beetalaiendused ning `server.json` oskuste valikaine, kus võrreldakse usaldatud oskust muudetud versiooniga.
    Migreeri novembrikuu partner
  - [vanad ja uued jäljed, vaikse allapoole ühilduvusrežiimi lülitumise korral tekkiv tõrge ning migratsioonikaart](./03-GettingStarted/20-migrate-legacy-peer/README.md):
    iga keele jaoks. Pythoni, TypeScripti, C
    , Rusti ja Java lahendused kasutavad sama külmutatud partnerite komplekti, igaüks oma SDK-ga, ning tõendavad, et õiguste#tõrge ei vali kunagi vanemat redaktsiooni.
    Kaks päris koopiat
    ja
  - [tööriistade kujundamine](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md)
    Olemasolevaid õppetunde täiendati: [3.18 sai URL-režiimi nõusolekuvoo.](./08-BestPractices/tool-design/README.md).
- 3.19 sai rakendustaseme duplikaatide kõrvaldamise ja juhtmetasandi salvesti.
  - 5.4 keskendub nüüd selgesõnalistele argumentidele, ressursi URI-dele ja autoriseerimisele.
  - 5.6 sai uue pealkirja „Mudeli otsekutse”.
  - 3.2 ja 3.13 elutsüklit puudutavad laused ei väida enam, et esimene
  - päring oleks alati samasugune.
  - Olekuta tuuma õppetund porditi Java ja Rusti ning mitme edasi-tagasi päringu
    õppetund Java keelde. Kõik viis keelt esitavad nüüd näidis-CI-s uuesti ühe ühise juhtmetasandi transkriptsiooni.
- Selgus, et TypeScripti SDK 2.4.0
  ei kontrolli enam protokolli versiooni
  pärast esimest tänapäevast päringut. TypeScripti olekuta tuuma näide
- lisab iga päringu jaoks märgistatud kontrolli, mis tagastab `serveStdio` , ja
  TypeScripti migratsioonikaart
  selgitab põhjust. `-32022`Uuendati C
  [näidised ja testid versioonilt](./03-GettingStarted/20-migrate-legacy-peer/cards/typescript.md)
  versioonile 2.4.1.
- Lisati ülesvoolu vastavuse töövoog, mille versioon on kinnitatud väärtusele# . See käivitab õppetunni 3.17 `ModelContextProtocol` serveri teadaolevate tõrgete salvestatud baasnäitaja alusel, nõuab testserverilt kõigi nõutavate stsenaariumide läbimist ning nõuab tahtlikult vigase serveri versioonikontrollide läbikukkumist.
- Uuendati
  `@modelcontextprotocol/conformance@0.2.0-alpha.12`: ulatus 00–12, kuupäevaga SDK-maatriks ning
  Inspectori, paketi taastamise ja vastavustulemuste eristamine.
  Lisati TypeScripti versioonid
  vahemällu salvestamise laborist
- lüüsipoliitika laborist `AGENTS.md`ning ettevõtte autentimise valikaine põhilepingust
  Kõik need käivitatakse näidis-CI-s.
- Salvestatud jäljed lisati
  [reaalaja voogedastuse](./04-PracticalImplementation/caching/typescript/README.md),
  ja [töökindluse lisamoodulitesse](./05-AdvancedTopics/mcp-gateway-policy/README.md),
  „küsi hiljem uuesti”, „anna mulle teada, kui kataloog muutub” ja „anna mulle teada, kuidas selle
  [päringuga läheb” kõrvuti, igaühe juures üks tõrkejälg.](./05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/README.md).
  Lisati
- võimekuste maatriks [mis nimetab iga keele lahtri kohta tõendusmaterjali või põhjuse, miks see on kontrollimata.](./05-AdvancedTopics/mcp-realtimestreaming/README.md)
  Tellimuste ja vahemällu salvestamise laborite lisamine [Lisati](./08-BestPractices/reliability-sidecars/README.md):
  õppetund 3.19
  moodulisse
- Pythonis: [voog ressursifiltriga,](./03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md)
  kinnitatud filter ja tellimuse ID, vahemälu tühjendamine serveri

### korrapärasel sulgemisel ning uuesti kuulamine koos andmete uuesti toomisega, sest vahele jäänud

- sündmusi uuesti ei esitata. CI-s käivitatakse kaheksa SDK-testi, sealhulgas ootamatu transpordi [EOF, uus ühendus, aegunud vahemälu kooskõlastamine ja taastumisjärgsed uuendused.](./03-GettingStarted/19-subscriptions/README.md) Lisati
  vahemällu salvestamise labor `subscriptions/listen` moodulisse 4:
  ja `ResourceUpdated`,
  vihjed,
  vahemälurežiimid, aegunud kursori eemaldamine ja jaotatud ühiskasutusega salvestid. Privaatse vahemälu
  jaotised sisaldavad valideeritud mandaati ja tegelikku autoriseerimiskonteksti,
- mitte ainult kasutaja ID-d. Regressioonitestid katavad sama subjekti puhul vähendatud ulatused, tokeni vahetamise, [poliitikamuudatused ja rentniku vahetumise.](./04-PracticalImplementation/caching/README.md) Inspectori sõnumilogi parandamine
  avastamisel põhinev näide, mitte `ttlMs` kohustuslik käepigistus `cacheScope` , kliendi õppetunni `use`/`refresh`/`bypass` ja avastamise märkused,
  turbeõppetunni
  nõuded ja OAuthi tugevdamise punktid ning
  2026-07-28 juhendi tellimuse taastamise sõnastus ja laienduste etapid.
  Parimate tavade loendis on nüüd Tasks-laienduse
- tulemitüüp. (Tükeldatud päringute edastamine uue lüüsi kaudu
  Parandati õppetunni 3.17 TypeScripti lüüsi, mis tagastas kehtivate tükeldatud)päringute korral HTTP 500, eemaldades enne puhverdada keha edastamist sissetuleva transfer-encoding päise. Koopiatevahelised testid saadavad nüüd tükeldatud päringud `ping` otse läbi iga keele lüüsi, ilma testisalvestita.
  Uute näidiste protsesside käivitamise sõltuvuse parandamine `_meta` Mõlema uue TypeScripti näite siirde-
  sõltuvuse versioon kinnitati väärtusele
  kontrollitud ülesvoolu versiooni 7.1.0 commit, nagu olemasolevates näidetes. `task` See parandab

### Windowsi pakifaili käsusüsti

- ja
  Windowsi argumendisüsti
  ilma MCP SDK versioonipiiranguid muutmata.
  Mitme edasi-tagasi päringuga küsitlusnäidete lisamine

### Lisati

- õppetund 3.18 `cross-spawn` moodulisse
  Pythonis, TypeScriptis ja C
  : mittetundliku stiili valik koos selgesõnaliste kasutaja [otsustega, kaitstud oleku, uute korduskatse ID-de ja oleku täpse kajastamisega.](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
  Lisati võimekuse, nõustumise [keeldumise](https://github.com/advisories/GHSA-m6qr-m48x-3xhh)
  tühistamise, vigase sisendi, rikkumise, aegumise,

### helistaja

- argumentide sidumise ja taasesituse kontrollid päris SDK-serverite ning [klientide vastu. Eelvaade on kirjutuskaitstud; oleku kaitse ei taga ühekordset kasutust.](./03-GettingStarted/18-multi-round-trip/README.md) Lingiti uus küsitluse ja selgesõnalise konteksti õppetund
  Samplingu asendamise märkest#Genereerimise asendamiseks soovitatakse endiselt otse teenusepakkujaga suhtlevaid näiteid.
  Tänapäevaste olekuta näidiste lisamine
- Lisati/õppetund 3.17/Pythonis,
  TypeScriptis ja C/: päris avastamine, päringupõhised metaandmed, selgesõnaliselt
  helistajaga seotud korvikäepidemed, lubatud dokumentide loend ja kaks SDK kuulajat
- koormust jagava lüüsi taga.
  [Lisati juhtmetasandi ja SDK-kliendi testid koopiatevahelise jätkamise, omandiõiguse,](./03-GettingStarted/14-sampling/README.md).
  päiste kooskõla, versioonitõrgete ja privaatsete vahemälusvihjete jaoks. Näites kasutatakse

### õpetamise tarbeks loopback-identiteete ja protsessisisest ühist salvestusruumi, mitte tootmise

- autentimist ega hajutatud püsimälu. [Haavatavate dotenv-sõltuvuste parandamine](./03-GettingStarted/17-stateless-core/README.md) Pythoni mudelikliendi ja piiratud ulatusega autentimise lahendusi uuendati versioonilt
  versioonile#, mis on esimene parandatud väljalase turvanõude
  CVE-2026-28684
  jaoks. Turvateade käsitleb sümbollinkide järgimist
- ümberkirjutamise ajal; need
  näited laadivad keskkonnafaile ega kutsu mõjutatud kirjutusliideseid.
  Ülejäänud kaks dotenv-hoiatust viitasid õppetunni 3.14 manifestidele, mis eemaldati
  eemalduskihis. GitHub märgib nüüd hoiatused 1602

### ja 1603 pärast eemalduste

- vaikimisi harusse jõudmist parandatuks; neid ei suletud käsitsi.
  `python-dotenv==1.2.1` Kehtetute eraldiseisvate MCP-näidiste eemaldamine `1.2.2`Eemaldati mahajäänud Rusti kliendi kirje: selle pärand-elutsükli ja olematu
  [sõsartetee asemel on käivitatav](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
  tänapäevane Rusti klient `.env` Eemaldati õppetunni 3.14 eraldiseisev Samplingu kood, toote määramine ja
  duplitseeritud otse teenusepakkujaga võrdlus. Sampling on endiselt aegunud
- ka MRTR-is;
  selle asemele tulnud lahendus/viitab otse teenusepakkujaga suhtlevatele klientidele, otsesele genereerimisele ja praegusele küsitlusele.
  Lisati

### õppetund 3.19

- sisse
  Python:
  [voog ressursifiltriga](./03-GettingStarted/02-client/solution/rust/README.md).
- kinnitatud filter ja tellimuse ID
  vahemälu tühjendamine serveri korrapärasel sulgemisel
  ning uuesti kuulamine [koos andmete uuesti toomisega](./03-GettingStarted/14-sampling/README.md)
  sest vahele jäänud sündmusi uuesti ei esitata.
- Uuendatud navigeerimist ja näidiskomplekti liikmesust&#46; Jätku tervikluse,
  aegumise, päringu/kutsuja sidumise ja kordusründe kontrollid jäävad ainult küsitluse jaoks mõeldud testfikstuuri; aegunud Samplingu kasulikku koormust pole vaja&#46;
  Säilitati
- muudatuste ülevaate õppetund, [mooduli 05 selgesõnalise konteksti ja otsegenereerimise õppetunnid ning varasemad](./01-CoreConcepts/mcp-2026-07-28.md),
  kirjed allpool&#46; SDK versioone ei muudetud ja uut õppekava näidet ei lisatud&#46;
  Tõlkefaile ei muudetud&#46; Täpsed eemaldamised, asenduslingid,
- valideerimise piirangud ja taastamise lähteallikad on kirjas
  migratsioonilogis
  [MCP 2026&#45;07&#45;28 näidete migratsiooni audit](./working/mcp-2026-07-28-migration.md#removal-ledger).

### Iga näidise audit vastavalt

MCP spetsifikatsioonile 2026&#45;07&#45;28 [näitas, et hoidlas on juba siht&#45;SDK&#45;d kasutusel, seega on migratsioon väike&#46; Kogu](https://modelcontextprotocol.io/specification/2026-07-28)
inventar ja tulemused on kirjas failis
töömärkmed
[mcp&#45;2026&#45;07&#45;28&#45;migration&#46;md/Andmebaasilabori server](./working/mcp-2026-07-28-migration.md).

- **ei kasuta enam (`11-MCPServerHandsOnLabs/solution`)** SDK aegunud protokolli logimise abifunktsiooni&#46; Aruandetööriist logib puhastatud
  ridade arvu Pythoni kaudu stderr&#45;väljundisse, kasutades
  moodulit, sest Logging `logging` võime on spetsifikatsioonis 2026&#45;07&#45;28 aegunud&#46; Juhtmetaseme testid ja ingliskeelse labori
  tekst uuendati selle järgi ning testikomplekt läbib nüüd kontrolli, kui aegumishoiatusi
  käsitletakse vigadena&#46;
  TypeScripti stdio&#45;serveri
- **paketi kirjelduses nimetatakse nüüd spetsifikatsiooni 2026&#45;07&#45;28, mitte 2025&#45;11&#45;25&#46; (`03-GettingStarted/05-stdio-server/solution/typescript`)**
  Kood kasutas juba tänapäevast
  sisendpunkti&#46; `serveStdio` SDK versioone ei muudetud; olemasolevad fikseeritud versioonid vastavad juba praegustele sihtversioonidele&#46;
- 3&#46; detsember 2026

## Selle kuupäeva kirjed on loetletud uuemad eespool&#46;

Microsoft Foundry Toolboxi katvus

### etapid 1–3 (Ühendati 3&#46; detsembril 2026 kolme järjestikuse PR&#45;ina&#58;)

etapp 1
[#1335](https://github.com/microsoft/mcp-for-beginners/pull/1335) (etapp 2),
[#1336](https://github.com/microsoft/mcp-for-beginners/pull/1336) (ja) etapp 3
[#1337](https://github.com/microsoft/mcp-for-beginners/pull/1337) (ning igaüks tugineb eelmisele&#46;),
Selgitati Foundry Toolkiti, Toolboxi ja MCP&#45;silla erinevust

- **õppetundides 3&#46;7 ja** 5&#46;13&#46; Lisati ristviidetega sõnastikukirjed Foundry Toolkiti, Foundry
  Toolboxi ja MCP&#45;silla kohta, kasvatades
  sõnastiku
  [45 terminini](./00-Introduction/glossary.md) Lisati valikuline õppetund 3&#46;16, (#1335).
- **Mis on Foundry Toolbox?
  [tähisega](./03-GettingStarted/16-foundry-toolbox/README.md)**,
  Valikuline – nõuab pilve *Selles loetletakse Toolboxi tööriistad MCP*. Inspectori ja Pythoni kliendiga, selgitatakse, et
  ei takista lõpp&#45;punktis kutse tegemist, ning lisatakse koristamise toimingud&#46; Võrguühenduseta `require_approval=always`
  testid on failis
  ; reaalajas käivitusi `03-GettingStarted/tests/python/test_toolbox.py`päris Toolboxi vastu ei tehtud
  Lisati valikuline õppetund 5&#46;18, (#1336).
- **Majutatud agent Foundry Toolboxiga
  [tähisega](./05-AdvancedTopics/mcp-foundry-toolbox/README.md)**,
  Valikuline – nõuab pilve *ainult Pythoni ja &#46;NET&#45;i näidetega&#46; Kutsuja*, küsib kasutajalt enne iga heakskiitu vajava tööriista kasutamist ning keeldub, kui keegi ei saa vastata&#46; Õppetund käsitleb ka versioonide fikseerimist, tööriistaotsingut ja
  kasutaja nimel sisselogimist, märgib eelvaatefunktsioonid ning sisaldab
  koristamise toiminguid&#46; Võrguühenduseta heakskiidutestid käitatakse CI&#45;s&#58;
  Pythoni pytest ja
  &#46;NET&#45;i suitsutestide käivitaja (; reaalajas käivitusi päris Toolboxi vastu ei tehtud
  Mõlemad õppetunnid märgiti)Valikuline – nõuab pilve
  (#1337).
- **juur&#45;README&#45;s, *õpijuhendis ning moodulite 03 ja 05 õppetundide loendites&#46; Iga loend*** ütleb, et õppetund vajab Azure&#39;i
  tasulisi ressursse
  &#46; Näidiste valideerimise register (sisaldab nüüd õppetunni 3&#46;16 Pythoni näidet ja õppetunni 5&#46;18 &#46;NET&#45;i projekte ning Dependabot kontrollib NuGeti pakette)Peaharu valideerimine
  (`.github/samples.json`) Sooritamisel
  kontrolli
  `05-AdvancedTopics`.
- **läbis:** Näidiste valideerimise käivitus `main` kõik 31 tööd&#58; `8c13e61`üks valikutöö ja 30 näidisprojekti tööd
  [&#46; Nende hulka](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199705659)
  kuuluvad mooduli 03 Pythoni testid, mis katavad õppetunni 3&#46;16, ning 5&#46;18 (Pythoni ja &#46;NET&#45;i tööd&#46; Ka)CodeQL&#45;i käivitus
  läbis kõik kuus keeleanalüüsi&#46; Kahe varasema
  ühendamise sissekande näidiste valideerimise käivitused tühistati, sest töövoog tühistab poolelioleva käivituse, kui saabub uuem muudatus&#46; Näidisteste käitatakse võrguühenduseta; ükski neist ei kasutanud reaalajas
  [Toolboxi, Azure&#39;i ressursse ega juurutatud mudelit&#46;](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199704093)
  Toolboxi ühilduvust MCP&#45;ga
  pole selles kursuses testitud&#46; Jälgimisprobleem
  , suleti märkusega, et valideerimise järeltegevusi kooskõlastatakse Toolboxi
  meeskonnaga&#46; Siin pole ühtegi ühilduvustesti tulemust kirjas&#46;
- Ingliskeelse lähte teksti muudatused tuleb automaatselt uuesti tõlkida, sealhulgas uus `2026-07-28` õppetund ja näidiste README&#45;failid&#46; Genereeritud tõlkeid ja tõlgitud pilte
  ei muudetud&#46;
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)Algajate õpiteekond ja hetkeseis
  Ühendati PR&#45;ides
  kuni
- — üks
  PR iga valdkonna kohta&#46; Enamasti oli tegemist dokumentatsiooni muudatustega, kuid neli PR&#45;i muutsid ka koodi, märkmikke või teste,
  nagu allpool loetletud

### Juur&#45;README suunati ümber

kiirkäivitusele, õpieesmärkidele, viieastmelisele [#1318](https://github.com/microsoft/mcp-for-beginners/pull/1318)
õpiteekonnale, taseme&#45; ja ajahinnangutele ning vajalikele eelteadmistele&#46; [#1332](https://github.com/microsoft/mcp-for-beginners/pull/1332)Hooldaja staatust käsitlev materjal viidi õppetekstist välja ning lisati sellesse
muudatuste logisse ja
parandusaruandesse (Lisati 42 põhiterminiga sõnastik).

- **õppematerjali** ning uuendati
  õpijuhendit
  õpiteekondadega, sealhulgas
  kiirrajaga [00, 01, 03&#46;01, 03&#46;02, 03&#46;13 ja seejärel 02](./REMEDIATION_REPORT.md).
- **koos ajahinnangutega&#46;** Kõik 13 moodulit vaadati läbi
  [`00-Introduction/glossary.md`](./00-Introduction/glossary.md) algajatele, lisades selgemad eesmärgid,
  eeldused ja järgmised sammud&#46; Iga mooduli PR loetleb muudetud ingliskeelsed [lähtefailid&#46;](./study_guide.md) Õppetundide kõrval muudeti koodi ja teste
  Mudelipõhise tööriistakutse kasutamiseks on nüüd vaja heakskiitu LLM&#45;kliendi lahendustes (kõigis viies keeles ning MCP Appsi õppetunnis kirjeldatakse selle juhtnuppe) Lihtsa autentimise TypeScripti lahendus käsitleb tokenifaile eraldi
- **moodulis ning sisaldab tokenite teste (00-12)** Lisati Pythoni kalkulaatori test
  ja
  andmebaasilabori dokumenditest
- **Vaadati läbi kaks mooduli 05 märkmikku:**
  - ning uuendati näidiste valideerimise
    registrit
    (#1332).
  - ja selle teste
    Peaharu valideerimine (#1332).
  - Sooritamisel
    (`03-GettingStarted/samples/python/test_calculator.py`, #1325) kontrolli
    läbis
    (`11-MCPServerHandsOnLabs/solution/tests/test_documents.py`, #1329).
  - Näidiste valideerimise käivitus (#1323) kõik 29 tööd&#58;
    üks valikutöö ja 28 näidisprojekti tööd (`.github/samples.json`) , ning (#1332).
- **CodeQL&#45;i käivitus:** läbis kõik kuus keeleanalüüsi&#46; Need arvud hõlmavad ainult neid töövooge&#46; `main` Need ei tõenda, et iga õppetunni koodinäide töötab, ega hõlma reaalajas `5fea3b7`teenusepakkujaid, graafilisi tööriistu või abitehnoloogiaid, Windowsi tokenifailide
  [privaatsust ega ühegi turvahoiatuse sulgemist&#46;](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840)
  Ingliskeelse lähte teksti muudatused tuleb automaatselt uuesti tõlkida&#46; Alates 2&#46; detsembrist pole tõlkemuudatusi (ühendatud, seega võivad tõlgitud koopiad neist)uuendustest maha jääda&#46; Genereeritud tõlkeid ja tõlgitud pilte ei muudetud&#46;
  [MCP 2026&#45;07&#45;28 migratsioon, CI&#45;katvus ja sõltuvuste uuendused](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357)
  Ühendati 3&#46; detsembril 2026 PR&#45;ides
  kuni
  —
  Esimese osapoole õppetunnid ja näited moodulites 00–12 migreeriti
- MCP&#45;le
  &#58; olekuvabad päringud,
  päringu metaandmed,

### ning muudetud autoriseerimis&#45; ja turvajuhised&#46; Moodulite

PR&#45;id&#58;
[#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) ja
[#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302).

- **Asendati aegunud või toetamata näited** väljamõeldud API&#45;d, pärandkanalid ning toetamata statistika&#45; ja vastavusväited
  `2026-07-28`teostatavate ajakohaste näidetega&#46; `server/discover`Ühendati moodulipõhised sõltuvuste uuendused
  `resultType`moodulitele 02, 03, 04 ja
  , ning [#1293](https://github.com/microsoft/mcp-for-beginners/pull/1293) (00),
  [#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302) (01),
  [#1284](https://github.com/microsoft/mcp-for-beginners/pull/1284) (02),
  [#1289](https://github.com/microsoft/mcp-for-beginners/pull/1289) (03),
  [#1301](https://github.com/microsoft/mcp-for-beginners/pull/1301) (04),
  [#1285](https://github.com/microsoft/mcp-for-beginners/pull/1285) (05),
  [#1296](https://github.com/microsoft/mcp-for-beginners/pull/1296) (06),
  [#1298](https://github.com/microsoft/mcp-for-beginners/pull/1298) (07),
  [#1297](https://github.com/microsoft/mcp-for-beginners/pull/1297) (08),
  [#1286](https://github.com/microsoft/mcp-for-beginners/pull/1286) (09),
  [#1290](https://github.com/microsoft/mcp-for-beginners/pull/1290) (10),
  [#1283](https://github.com/microsoft/mcp-for-beginners/pull/1283) (11)&#46; Mooduli 04
  [#1288](https://github.com/microsoft/mcp-for-beginners/pull/1288) (12).
- **täielik migratsioon PR&#45;is** (1301 asendab minimaalse
  uuenduse PR&#45;is 1282&#46;) Lisati näidiste valideerimise ja uuenduste katvus
  PR&#45;is
- **&#58; näidiste register, teeraja alusel filtreeritud loomulik valideerimine, manifestide tuvastamine ja** Dependaboti katvus&#46; Lisaks lisati
  10 ([#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278),
  [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279),
  [#1282](https://github.com/microsoft/mcp-for-beginners/pull/1282)parandusaruanne
  [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277))Puuduvad käsud, nullist erinevad väljumiskoodid ja tühjad testide avastamise tulemused põhjustavad vea, mitte vahelejätmise&#46;
  Ühendati ajalooliste dokumentide uuendused #PR&#45;is #Ühendati tavapärased sõltuvuste uuendused
- **versioonile 2&#46;1&#46;0** CIMD
  [DCR&#45;i autentimisnäites #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281), Spring Boot starter parent versioonile 4&#46;2&#46;0
  ning pydantic, httpx ja python&#45;dotenv
  PR&#45;ides 1314 kuni [Ühendatud paigad ei tõenda, et GitHubi turvahoiatused on suletud&#46;](./REMEDIATION_REPORT.md).
  Hooldajad peaksid volitatud juurdepääsuga Security vaates kontrollima hoiatuste olekut, saladuste skannimist ja tegelikke
  CodeQL&#45;i sätteid&#46; Üksikasjad jäetakse sellest avalikust failist välja&#46;
- **Ajalooline lähteolukord ja paranduste navigeerimine** Audit
  [märgiti 2&#46; detsembri ajalooliseks #1280](https://github.com/microsoft/mcp-for-beginners/pull/1280).
- **lähteolukorraks, algseid arve ega näidiste tulemusi ümber kirjutamata&#46;:** `@modelcontextprotocol/node` Lingiti
  parandusaruandele/järgnevate (#1304)muudatuste, praeguse kontrollikatvuse ja allesjäänud takistuste kohta&#46; See (#1313),
  kaasdokument ühendati (#PR&#45;is #1317).
- Selgitati juur&#45;README&#45;s ja õpijuhendis hosti, kliendi, serveri ja mudeli vastutusalasid&#46; Ainuüksi SDK versioonid ei tõenda vastavust&#46;
  Kirjeldati detsembri alguse pagineeritud Dependaboti hoiatuste hetktõmmist
  tagastatud kirjeid, millest üks oli juba parandatud,
  ajaloolise, mitte praeguse

### hoiatuste seisuna&#46; Avatud paikade põhjal ei saa järeldada, et hoiatused on tegelikkuses suletud; ligipääsmatud saladuste skannimise ja turbesätted on endiselt kontrollimata&#46;

- 2&#46; detsember 2026 [Valideerimise audit ja protokolli täpsustused](./AUDIT_REPORT.md) Lisati kuupäevaga
  audit
- koos ametlikel allikatel põhineva [lähteolukorra, näidiste inventari, täheldatud käskude tulemuste, katvuslünkade ja](./REMEDIATION_REPORT.md) prioriseeritud järeltegevustega&#46; See on osaline audit, mitte turvakinnitus
  ega väide, et kõik näited töötavad&#46;
  Parandati
  [MRTR&#45;i näidet, nõutud tulemuse ja vahemälu välju, #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281).
- transpordikihtide eemaldamist, avastamisnõudeid ja autoriseerimisvastuse väljastaja
  kontrolle&#46; Täpsustati kajastatud oleku tervikluskaitset ja kutsuja sidumist&#46;
- Eristati teadlikult säilitatud SDK pärandnäiteid praeguse SDK (185
  saadavusest ning parandati õpijuhendi Taski ja SSE sildid&#46;) asjakohasest kättesaadavusest ning parandati õpijuhendi Taski ja SSE silte&#46;
  Puudub?
  &#46;

## 2&#46; detsember 2026

### Valideerimise audit ja protokolli täpsustused

- Lisati kuupäevaga [audit](./AUDIT_REPORT.md) ametlikel allikatel põhineva
  lähteolukorra, näidiste inventari, täheldatud käskude tulemuste, katvuslünkade ja
  prioriseeritud järeltegevustega&#46; See on osaline audit, mitte turvakinnitus
  ega väide, et kõik näited töötavad&#46;
- Parandati `2026-07-28` MRTR&#45;i näidet, nõutud tulemuse ja vahemälu välju,
  transpordikihtide eemaldamist, avastamisnõudeid ja autoriseerimisvastuse väljastaja
  kontrolle&#46; Täpsustati kajastatud oleku tervikluskaitset ja kutsuja sidumist&#46;
- Eristati teadlikult säilitatud SDK pärandnäiteid praegusest SDK
  saadavusest ning parandati õpijuhendi Taski ja SSE silte&#46;
- Valmistati ette eraldi moodulipõhised sõltuvuste ja kalkulaatori parandused; nende
  kontrolli- ja ühendamisolek on kirjas auditiaruandes ning hilisema migratsiooni puhul
  parandusaruandes [parandusaruandes](./REMEDIATION_REPORT.md).
- Samuti ühendati 2. detsembril: Pythoni klient järgib nüüd tööriistakataloogi
  lehekülgede kaupa laadimist ([#1270](https://github.com/microsoft/mcp-for-beginners/pull/1270)),
  parandati katkised Advanced Security ressursilingid
  ([#1271](https://github.com/microsoft/mcp-for-beginners/pull/1271)), Pythoni
  näited viidi kooskõlla toetatud MCP SDK versioonidega
  ([#1272](https://github.com/microsoft/mcp-for-beginners/pull/1272))ja
  ühendati rutiinsed sõltuvuste uuendused (#1257 kuni #1269 ja #1273 kuni
  #1276).
- Ingliskeelse lähteteksti muudatused vajavad automaatset uuesti tõlkimist. Genereeritud tõlkeid
  ja tõlgitud pilte ei muudetud.

## 9. september 2026

### MCP 2026-07-28 lõpliku spetsifikatsiooniga kooskõlla viimine

Uuendati ingliskeelne õppekava väljalaskekandidaadi ja `2025-11-25`
baasjuhistelt lõplikule MCP `2026-07-28` spetsifikatsioonile.

- **Uuendati**: kehtiva versiooni viiteid, spetsifikatsioonilinke, olekuta
  päringute juhiseid, `server/discover`Streamable HTTP päiseid ja Tasks-laienduse elutsüklit 38 ingliskeelses dokumentatsioonifailis.
  38 ingliskeelses dokumentatsioonifailis.
- **Parandati**: Elicitation kasutab nüüd `elicitation/create`Sampling kasutab
  `sampling/createMessage`ja `InputRequiredResult.resultType` kasutab
  `"input_required"`.
- **Asendati**: ebatäpne Root Contexti vestluse oleku õppetund
  protokollitäpse Roots-õppetunniga, mis käsitleb informatiivseid failisüsteemi vihjeid,
  praegust mitme edasi-tagasi päringuga töövoogu, turvapiire ja migratsioonivõimalusi.
- **Täpsustati**: Roots, Sampling, Logging ja Dynamic Client Registration on
  aegunud versioonis `2026-07-28`ning dokumenteeriti nende soovitatavad asendused ja varaseim
  eemaldamise kuupäev.
- **Märgistati**: näited, mis sõltuvad endiselt MCP-st `2025-11-25`, HTTP+SSE-st,
  initsialiseerimise käepigistustest või protokolliseanssidest, pärandühilduvuse näidetena
  ega esitata neid praeguste teostustena.
- **Turvajuhised**: Eraldiseisvaid turvajuhendeid uuendati nii, et need kasutaksid
  päringupõhist autoriseerimist ja selgesõnalisi rakenduse oleku tunnuseid
  eemaldatud protokolli seansi ID-de asemel. Client ID Metadata Documents on nüüd
  eelistatud registreerimistee; DCR-i käsitletakse ainult ühilduvuse tagamiseks.
- **Lisamaterjalid**: Uuendati õppejuhendit, kaasautorite kontroll-loendit,
  Publora juhtumiuuringut ja APIM-i juhtumiuuringut. APIM-i läbivaatus soovitab nüüd
  selle praegust Streamable HTTP `/mcp` lõpp-punkti aegunud asemel `/sse`.
- **Kanoonilised lingid**: Asendati ingliskeelses lähteteksti Markdownis aegunud ja mustandis olevad
  spetsifikatsiooni URL-id versioonitud `2026-07-28` linkidega, säilitades selgesõnalised
  lingid pärandversioonidele seal, kus näide on endiselt seotud vanema tööriistakomplektiga.
- **Püsivad failinimed**: Lõpliku spetsifikatsiooni juhendi ja kaks turvajuhendit nimetati ümber, eemaldades väljalaskekandidaadi ja aasta sufiksid, ning seejärel uuendati kõik ingliskeelsed
  hüperlingid püsivatele asukohtadele.
  hüperlingid püsivatele asukohtadele.
- **Uus autoriseerimisnäide**: Lisati testitud
  [TypeScripti MCP `2026-07-28` ressursiserver](./02-Security/samples/cimd-dcr-auth/README.md)
  mis võrdleb eelistatud Client ID Metadata Documents lahendust aegunud Dynamic
  Client Registrationi varuvariandiga. Näide sisaldab RFC 9728 avastamist, JWKS-i
  valideerimist, tööriistapõhiseid skoobe, kahtteist testi ja Auth0 seadistamise juhendit.
- **Tõlgete ulatus**: Muudeti ainult ingliskeelseid lähtefaile; genereeritud
  tõlked ja tõlgitud pildid jäid muutmata, kuna need tõlgitakse automaatselt.

## 29. juuli 2026

### Uus mooduli 08 lisatund: töökindluse kõrvalteenused ja ohutud korduskatsed

Lisati müüjaneutraalne lisatund MCP tööriistade kohta, mis tekitavad päriselus
mõjusid, kooskõlas lõpliku `2026-07-28` spetsifikatsiooniga.

- **Uus**: Töökindluse kõrvalteenuse lisatund [Töökindluse kõrvalteenuse lisatund][reliability-sidecar]
  kasutab üht tugipileti lugu, kahte Mermaid diagrammi ja korduskatsete otsustusvoogu, et selgitada stabiilseid toimingu võtmeid, atomaarset duplikaatide vastuvõtmist,
  kooskõlastamist, tõendeid ja Tasks-laienduse piire.
  kooskõlastamist, tõendeid ja Tasks-laienduse piire.
- **Uus**: Tavalise Pythoni standardteegi ja SQLite'i tõrgete süstimise harjutus
  kasutab eraldi toimingute ja piletite andmehoidlaid, et näidata vastuse kadumist
  pärast välise mõju kinnitamist. Kuus deterministlikku testi katavad naiivse
  duplitseerimise, kaitstud taaskäivituse taastamise, koorma konfliktid, vahemällu salvestatud tulemused,
  aktiivsed reserveeringud ja samaaegse duplikaadi vastuvõtmise.
- **Uuendatud**: Moodul 08 lingib nüüd lisatunnile ja määratleb
  lõpliku `2026-07-28` olekuta päringumudeli, eristab OpenTelemetry
  vaadeldavust aegunud MCP logimisfunktsioonist ning piirab oma
  üldise korduskatsete näite kirjutuskaitstud toimingutega.
- **Valikuline**: Õppetund seob selle kaasaskantavad mõisted ühe märgistatud kogukonna
  teostusega, muutmata majutatud teenust ega võrgupäringut
  harjutuse osaks.

[reliability-sidecar]: ./08-BestPractices/reliability-sidecars/README.md

## 2. juuli 2026

### Uus õppetund: 2026-07-28 MCP spetsifikatsiooni väljalaskekandidaat

Lisati käsitlus peatsest `2026-07-28` MCP spetsifikatsiooni väljalaskekandidaadist (millest teatati 21. mail 2026; lõplik väljalase on kavandatud 28. juuliks 2026)ning mis on kokku võetud [ametlikus teadaande blogipostituses](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/). Õppekava baasversioon jääb **MCP spetsifikatsiooniks 2025-11-25** kuni uue versiooni avaldamiseni, seega esitatakse seda tulevikku vaatava juhisena, mitte olemasolevate õppetundide ümberkirjutusena.

- **Uus**: [01-CoreConcepts/mcp-2026-07-28.md](./01-CoreConcepts/mcp-2026-07-28.md) — põhjalik õppetund, mis käsitleb protokolli olekuta tuuma (käepigistuse `initialize` eemaldamist ja `Mcp-Session-Id`)uusi `Mcp-Method`/`Mcp-Name` marsruutimise päiseid, `ttlMs`/`cacheScope` vahemällu salvestamise metaandmeid, W3C Trace Contexti `_meta`ning vormilist Extensions raamistikku (MCP Appsi ja uut Tasks-laiendust)kuut autoriseerimist tugevdavat SEP-i ning Rootsi aegumist/Samplingu/ja Loggimise ning tööriistade skeemide täielikule JSON Schema 2020-12-le üleviimist.
- **Uuendatud** tulevikku vaatavate märkustega, mis viitavad uuele õppetunnile:
  - [01-CoreConcepts/README.md](./01-CoreConcepts/README.md): protokolliversiooni märkus ning Samplingu/Rootsi/Loggimise/ja Tasksi jaotised ning „Mis edasi?”
  - [02-Security/README.md](./02-Security/README.md): autoriseerimise tugevdamise märkus
  - [03-GettingStarted/06-http-streaming/README.md](./03-GettingStarted/06-http-streaming/README.md): olekuta transpordi märkus
  - [03-GettingStarted/14-sampling/README.md](./03-GettingStarted/14-sampling/README.md): Samplingu aegumise märkus
  - [05-AdvancedTopics/mcp-protocol-features/README.md](./05-AdvancedTopics/mcp-protocol-features/README.md): Loggimise aegumise ja Tasksi laienduse märkus
  - [05-AdvancedTopics/mcp-transport/README.md](./05-AdvancedTopics/mcp-transport/README.md): olekuta/seansi marsruutimise märkus
  - [README.md](./README.md): spetsifikatsiooni jaotise „Vaade tulevikku” märkus ja uus `1.1` kirje õppekava moodulite tabelis
  - [study_guide.md](./study_guide.md): tulevikku vaatav punkt Core Concepts ülevaate all ja kuupäevaga lisa märkus
  - [03-GettingStarted/11-simple-auth/README.md](./03-GettingStarted/11-simple-auth/README.md): märkus `mcp-session-id` transpordikaardil enne olekuta päringumudelit
  - [05-AdvancedTopics/README.md](./05-AdvancedTopics/README.md): mooduli ülevaate märkus Root Contextide kohta/Samplingu aegumise ja Tasksi laienduse kohta
  - [05-AdvancedTopics/mcp-security/README.md](./05-AdvancedTopics/mcp-security/README.md): autoriseerimise tugevdamise märkus

## 24. juuni 2026

### Uus õppetund: MCP kasutamine Copiloti rakenduses

- [Tööriistade jaotis](./12-tooling/README.md) Lisati tööriistade jaotis.
- [MCP Copiloti rakenduses](./12-tooling/01-copilot-app/README.md)

## 16. juuni 2026

### MCP spetsifikatsiooniga kooskõlla viimine ja näidete valideerimine

Õppekava valideeriti kehtiva **MCP spetsifikatsiooni 2025-11-25** ja uusimate ametlike SDK-de järgi, seejärel parandati ülejäänud aegunud spetsifikatsiooniviited ning kinnitati, et põhinäited endiselt kompileeruvad ja töötavad.

#### Spetsifikatsiooni versiooni parandused (2025-06-18 / 2025-03-26 → 2025-11-25)

Uuendati ingliskeelset sisu, kus väideti endiselt, et vanem spetsifikatsiooni versioon on *kehtiv/uusim* standard, ning lingid suunati kanoonilistele `modelcontextprotocol.io` spetsifikatsiooni asukohtadele:
- **05-AdvancedTopics/mcp-security/README.md**: Uuendati „Kehtiva standardi” bännerit, sissejuhatust, turbe põhiprintsiipide pealkirja, kohustuslike nõuete pealkirja, Microsoft Entra ID jaotist, viiteid ja ressursilinke ning lõpus olevat turvateadet (8 viidet) kuupäevale 2025-11-25
- **05-AdvancedTopics/mcp-transport/README.md**: Uuendati lisamaterjalide spetsifikatsioonilinki ja „Kehtiva standardi” bännerit, et need viitaksid kuupäevale 2025-11-25
- **05-AdvancedTopics/mcp-realtimesearch/README.md**: Asendati aegunud `2025-03-26` security-and-trust link praeguse 2025-11-25 turbe parimate tavade lehega
- **03-GettingStarted/14-sampling/README.md**: Uuendati ametliku Samplingu dokumentatsiooni linki, et see viitaks kuupäevale 2025-11-25
- **03-GettingStarted/05-stdio-server/README.md**: Uuendati olevikuvormis viidet „kehtivale MCP spetsifikatsioonile” ja lisamaterjalide spetsifikatsioonilinki, et need viitaksid kuupäevale 2025-11-25 (ajaloolised SSE aegumise märkused jäeti täpsuse huvides muutmata)

#### Näidete valideerimine kehtivate SDK-dega

- **TypeScript (03-GettingStarted/01-first-server/solution/typescript)**: `npm install` lahendati `@modelcontextprotocol/sdk@1.29.0`; `tsc --noEmit` läbis kontrolli ilma tüübivigadeta — olemasolevad `McpServer`/`StdioServerTransport` API-d kehtivad endiselt
- **Python (03-GettingStarted/01-first-server/solution/python)**: valideeriti isoleeritud keskkonnas `.venv` versiooniga `mcp[cli]` (1.27.2); `py_compile` läbis kontrolli ja `FastMCP.list_tools()` tagastas õigesti `add` ning `subtract` tööriistad
- Kinnitati, et kõigi näidete `@modelcontextprotocol/sdk` versioonivahemikud (`>=1.26.0` / `^1.26.0` / `^1.27.0`) lahenevad korrektselt kehtivale `1.29.0` versioonile ilma ühildumatute API muudatusteta

#### Sõltuvuste versioonide joondamine (versioonilünkade sulgemine)

Aegunud SDK versioonikinnitusi uuendati, et kõik näited kasutaksid kehtivat MCP väljalaset, järgides kogu hoidlas kasutatavat tava:
- **03-GettingStarted/05-stdio-server/solution/typescript/package.json**: Uuendati `@modelcontextprotocol/sdk` versioonilt `^1.8.0` → `>=1.26.0` ja ajakohastati aegunud `"updated for MCP 2025-06-18"` paketi kirjeldus versioonile `"aligned with MCP Specification 2025-11-25"`
- **10-StreamliningAIWorkflows.../lab3/code/weather_mcp/pyproject.toml** ja **lab4/code/github_mcp_server/pyproject.toml**: Täpset versioonikinnitust uuendati `mcp==1.23.0` → `mcp>=1.26.0`; mõlemad `uv.lock` failid (`uv lock`) genereeriti uuesti, et lukufailid kasutaksid kehtivat `mcp 1.27.2` versiooni ja oleksid manifestidega sünkroonis

#### Õppekava lünkade analüüs — uusima spetsifikatsiooni funktsioonide katvus

Kontrolliti, et õppekava käsitleb juba kõiki algseid elemente, mis/lisati MCP 2025-11-25 versioonis; sisulünki ei ole:
- **Sampling**: Õppetund 03-GettingStarted/14-sampling ja 05-AdvancedTopics/mcp-sampling
- **Elicitation (sh URL-režiim)**: Dokumenteeritud jaotistes 01-CoreConcepts ja 05-AdvancedTopics/mcp-protocol-features
- **Roots**: Dokumenteeritud jaotistes 00-Introduction, 01-CoreConcepts ja 05-AdvancedTopics/mcp-root-contexts
- **Tasks (eksperimentaalsed pikaajalised toimingud)**: Dokumenteeritud jaotistes 01-CoreConcepts ja 05-AdvancedTopics/mcp-protocol-features
- **Tööriista annotatsioonid** (`readOnlyHint` / `destructiveHint`): dokumenteeritud jaotistes 01-CoreConcepts ja 05-AdvancedTopics/mcp-protocol-features

### Turbe tugevdamine ja sõltuvuste haavatavuste kõrvaldamine

Kõigi sõltuvuste manifestide ja näidete lähtekoodi turvakontroll tehti läbi ning seejärel kõrvaldati kõik teatatud npm-i turvahoiatused ja üks kooditaseme leid. Pärast parandusi näitasid `npm audit` aruanded **0 haavatavust** kõigis auditeeritud kataloogides.

#### npm-i sõltuvuste haavatavused (transitiivsed) — parandati

Auditeeriti kõiki 15 sissekannatud `package-lock.json` faili. Haavatavused piirdusid MCP Inspectori arendustööriista, OpenAI kliendi ja MCP SDK kaasatoodud transitiivsete sõltuvustega; need kõik on nüüd kõrvaldatud ilma näiteid rikkumata:
- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/inspector** ja **lab3/code/weather_mcp/inspector**: Uuendati `@modelcontextprotocol/inspector` (`0.16.6` / `0.14.1` → `0.22.0`), millega kõrvaldati komplektis olnud `ajv`, `brace-expansion`, `diff`, `path-to-regexp` ja `ws` kirje, mis sunnib kasutama parandatud `overrides` versiooni, et kõrvaldada `shell-quote@1.8.4` allesjäänud kriitiline turvanõrkus, mis sisaldus paketis `concurrently`; mõlemad lukufailid genereeriti uuesti (nüüd 0 turvaauku)
- **03-GettingStarted/samples/typescript**: `npm audit fix` transitiivne sõltuvus `qs` (mõõduka raskusastmega turvanõrkuse) parandatud versioonile
- **03-GettingStarted/samples/javascript**: `npm audit fix` transitiivne sõltuvus `hono` (mõõduka raskusastmega turvanõrkuse) parandatud versioonile
- **03-GettingStarted/03-llm-client/solution/typescript**: `npm audit fix` transitiivne sõltuvus `form-data` (kõrge raskusastmega turvanõrkuse) parandatud versioonile
- **03-GettingStarted/11-simple-auth/solution/typescript**: Loodi puuduv `package-lock.json` et projekt oleks taastekitav ja auditeeritav (0 turvaauku)

#### Kooditaseme turvaparandus (OWASP A03: süstimine)

- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/src/server.py**: Eemaldati `shell=True` elemendist `open_in_vscode` tööriist. Eelmine `subprocess.run(["start", "", vscode_path, folder_path], shell=True)` võimaldas kaustatees olevatel shelli meta-märkidel käivituda käsuna `cmd.exe` (käsusüstimise ründevektor). Nüüd käivitatakse lahendatud `Code.exe` otse, nii et kaust antakse argumendina – shelli kasutamata. Funktsionaalsus on sama, kuid lahendus turvaline

#### Pythoni sõltuvuste audit

- Auditeeriti kõik Pythoni requirements-komplektid käsuga `pip-audit`. `05-AdvancedTopics` ja `03-GettingStarted/samples/python` tuvastati **teadaolevate turvaaukude puudumine** (nende `mcp` / `httpx` / `pydantic` / `python-dotenv` versioonivahemikud lahenevad praegusteks parandatud versioonideks)
- **09-CaseStudy/docs-mcp/solution/python/requirements.txt**: `pip-audit` tuvastas transitiivses sõltuvuses **`werkzeug` 3.1.1** kolm `safe_join` Windowsi seadmenimedega seotud DoS-turvanõrkust — `CVE-2025-66221`, `CVE-2026-21860`, ning `CVE-2026-27199` (kõik need on parandatud versioonis 3.1.6). Lisati selgesõnaline turvapiirang `werkzeug>=3.1.6` parandatud versiooni kasutuselevõtuks; kontrolliti, et piirang lahenduks õigesti koos `chainlit` / `mcp` / `semantic-kernel` teegistikuga

### Tootenime muutmine

Kogu õppematerjal uuendati, et kajastada Microsofti toodete ümbernimetamist:

#### Azure AI Foundry → Microsoft Foundry
- **SUPPORT.md**: Uuendati Discordi kogukonna linki
- **AGENTS.md**: Uuendati Discordi serveri viidet
- **README.md**: Uuendati tehnoloogiaökosüsteemi viiteid
- **study_guide.md**: Uuendati juhtumiuuringute viiteid
- **05-AdvancedTopics/README.md**: Uuendati mooduli 5.13 pealkirja ja kirjeldust
- **05-AdvancedTopics/mcp-integration/README.md**: Uuendati jaotise päist ja kirjeldust
- **05-AdvancedTopics/mcp-foundry-agent-integration/README.md**: Uuendati kogu mooduli pealkirja ja sisu
- **05-AdvancedTopics/mcp-security-entra/README.md**: Uuendati ristviidet
- **07-LessonsfromEarlyAdoption/README.md**: Uuendati juhtumiuuringute viiteid
- **07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md**: Uuendati 9. jaotise päist, märke ja võimalusi
- **08-BestPractices/README.md**: Uuendati Discordi kogukonna linki
- **09-CaseStudy/docs-mcp/solution/scenario3/README.md**: Uuendati Discordi kanali viidet
- **09-CaseStudy/docs-mcp/solution/python/README.md**: Uuendati mudeli juurutamise viidet
- **11-MCPServerHandsOnLabs/00-Introduction/README.md**: Uuendati AI-teenuste tabelit
- **11-MCPServerHandsOnLabs/03-Setup/README.md**: Uuendati ressursside viiteid

#### AI Toolkit / AITK → Microsoft Foundry Toolkit Extension for VS Code
- **README.md**: Uuendati õppekava peamisi viiteid
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md**: Uuendati mooduli pealkirja, ülevaadet ja kõiki mooduli päiseid
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md**: Uuendati pealkirja, õpieesmärke, häälestusjuhiseid ja ressursse
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md**: Uuendati pealkirja, õpieesmärke, MCP-hostide tabelit ja ristviiteid
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md**: Uuendati pealkirja, märke, eeltingimusi ja ressursse
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md**: Uuendati Agent Builderi viiteid ja tagasisidelinki
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md**: Uuendati eeltingimuste ja laienduste viiteid

---

## 11. aprill 2026

### Uus õppetund, dokumentatsiooniparandused ja sõltuvuste uuendused

#### Lisatud uus õppematerjal

**Moodul 05 – edasijõudnutele mõeldud teemad**
- **Õppetund 5.17: vastandlik arutlus mitme agendiga MCP abil** (`05-AdvancedTopics/mcp-adversarial-agents/README.md`): uus põhjalik juhend, mis käsitleb mitme agendiga süsteemide vastandliku väitluse mustrit
  - Mermaid-arhitektuuriskeem: kaks agenti → ühine MCP-server → väitluse transkript → kohtunik → otsus
  - Ühine MCP-tööriistaserver (`web_search` + `run_python`) teostatud Pythonis ja TypeScriptis
  - Vastandlikud süsteemiviibad (POOL / VASTU / Kohtunik) koos selgesõnaliste tööriistakasutuse nõuetega
  - Väitluse korraldaja Pythonis, TypeScriptis ja C-s# voorude haldamiseks ja argumentide suunamiseks
  - MCP `ClientSession` korraldaja ühendamiseks päris tööriistakutsetega
  - Kasutusjuhtude tabel (hallutsinatsioonide tuvastamine, ohumudeldus, API disaini ülevaatus, faktide kontrollimine, tehnoloogia valimine)
  - Turvakaalutlused: isoleeritud käivitamine, tööriistakutsete valideerimine, päringumäära piiramine, auditilogimine
  - Struktureeritud harjutus kolme praktilise stsenaariumiga (koodi ülevaatus, arhitektuuriotsus, sisu modereerimine)

#### Dokumentatsiooni parandused

**Moodul 03 – alustamine**
- **05-stdio-server/README.md**: Parandati TypeScripti stdio-serveri mittetäielik näide – lisati puuduv transpordiobjekti loomine (`new StdioServerTransport()`) ja `server.connect(transport)` väljakutse, et see vastaks sama jaotise Pythoni ja .NET-i näidetele
- **14-sampling/README.md**: Parandati kirjaviga – parandati `"Sampling is an davanced features"` → `"Sampling is an advanced feature"`

#### Õppematerjali uuendused

**Peamine README.md**
- Lisati kirje 5.17 (Vastandlik arutlus mitme agendiga MCP abil) õppekava tabelisse koos otselingiga uuele õppetunnile

**05-AdvancedTopics/README.md**
- Lisati õppetund 5.17 tundide tabelisse

**study_guide.md**
- Lisati teema „Vastandlik arutlus mitme agendiga” mõttekaardile ja edasijõudnute teemade kirjeldusse

#### Koodi- ja turvaparandused

**Moodul 05 – vastandlikud agendid (`mcp-adversarial-agents`)**
- **Turvaparandus – käsusüstimine**: Asendati `execSync` shelli interpolatsiooniga `execFile` + `promisify` TypeScripti `run_python` tööriistas, kõrvaldades käsusüstimise võimaluse (LLM-i juhitav kood edastatakse nüüd sõnasõnalise argv-elemendina, shelli kasutamata)
- **MCP-tööriistatsükli ühendamine**: Pythoni väitluse korraldajat uuendati kasutama `AsyncAnthropic` klienti (blokeeriva sünkroonse `Anthropic`)asemel; edastatakse aktiivne `ClientSession` otse igale agendi voorule, hangitakse tööriistade määratlused käsuga `session.list_tools()` igal voorul ning käivitatakse `tool_use` plokid käsuga `session.call_tool()` tsüklis, kuni mudel tagastab lõpliku tekstvastuse

#### Sõltuvuste uuendused

- Uuendati `hono` versioonile 4.12.12 mitmes paketis (03-GettingStarted, 04-PracticalImplementation, 10-StreamliningAIWorkflows)
- Uuendati `@hono/node-server` versioonilt 1.19.11 versioonile 1.19.13 TypeScripti pakettides
- Uuendati `cryptography` versioonilt 46.0.5 versioonile 46.0.7 Pythoni pakettides (10-StreamliningAIWorkflowsi laborid 3 ja 4)
- Uuendati `lodash` versioonilt 4.17.23 versioonile 4.18.1 10-StreamliningAIWorkflowsi inspectoris

#### Tõlked

- Sünkrooniti tõlked enam kui 48 keeles uusimate lähteteksti muudatustega (i18n-i uuendus)

---

## 5. veebruar 2026

### Kogu hoidla valideerimine ja navigeerimise täiustused

#### Lisatud uus õppematerjal

**Moodul 03 – alustamine**
- **12-mcp-hosts/README.md**: Uus põhjalik juhend MCP-hostide häälestamiseks
  - Claude Desktopi, VS Code'i, Cursori, Cline'i ja Windsurfi konfiguratsiooninäited
  - JSON-konfiguratsioonimallid kõigi peamiste hostide jaoks
  - Transporditüüpide võrdlustabel (stdio, SSE/HTTP, WebSocket)
  - Levinud ühendusprobleemide tõrkeotsing
  - Hostide konfiguratsiooni turvalisuse head tavad

- **13-mcp-inspector/README.md**: Uus MCP Inspectori silumisjuhend
  - Paigaldusmeetodid (npx, npm globaalselt, lähtekoodist)
  - Serveritega ühenduse loomine stdio ja HTTP kaudu/SSE
  - Tööriistade, ressursside ja viipade töövoogude testimine
  - VS Code'i integreerimine MCP Inspectoriga
  - Levinud silumisstsenaariumid koos lahendustega

**Moodul 04 – praktiline teostus**
- **pagination/README.md**: Uus lehekülgede kaupa laadimise teostusjuhend
  - Kursoripõhise lehekülgede kaupa laadimise mustrid Pythonis, TypeScriptis ja Javas
  - Kliendipoolne lehekülgede kaupa laadimise käsitlemine
  - Kursorite kujundamise strateegiad (läbipaistmatu vs. struktureeritud)
  - Soovitused jõudluse optimeerimiseks

**Moodul 05 – edasijõudnutele mõeldud teemad**
- **mcp-protocol-features/README.md**: Uus põhjalik ülevaade protokolli funktsioonidest
  - Edenemisteavituste teostus
  - Päringute tühistamise mustrid
  - URI-mustritega ressursimallid
  - Serveri elutsükli haldamine
  - Logimistaseme juhtimine
  - JSON-RPC koodidega veakäsitluse mustrid

#### Navigeerimise parandused (Uuendati enam kui 24 faili)

**Moodulite peamised README-failid**
 Nüüd lingivad nii esimese õppetunni KUI KA järgmise mooduliga

**02-Security alamfailid**
- Kõigile viiele täiendavale turvadokumendile lisati nüüd jaotis „Mis järgmiseks?”:

**09-CaseStudy failid**
- Kõigile juhtumiuuringute failidele lisati nüüd järjestikune navigeerimine:

**10-StreamliningAI laborid**
Mooduli 10 ülevaatele ja moodulile 11 lisati jaotis „Mis järgmiseks?”

#### Koodi- ja sisuparandused

**SDK ja sõltuvuste uuendused**
Parandati tühi openai versioon, määrates selleks `^4.95.0`
Uuendati SDK versioonilt `^1.8.0` versioonile `>=1.26.0`
Uuendati mcp versioonipiiranguid väärtusele `>=1.26.0`

**Koodiparandused**
Parandati vigane mudel `gpt-4o-mini` väärtusele `gpt-4.1-mini`

**Sisumuudatused**
Parandati katkine link `READMEmd` → `README.md`, parandati õppekava päis `Module 1-3` → `Module 0-3`, parandati tõstutundlik failitee
Eemaldati rikutud juhtumiuuringu 5 duplikaatsisu

**Algajatele mõeldud juhiste täiustused**
Lisati algajatele sobiv sissejuhatus, õpieesmärgid ja eeltingimused

#### Õppematerjali uuendused

**Peamine README.md**
- Lisati kirjed 3.12 (MCP-hostid), 3.13 (MCP Inspector), 4.1 (Lehekülgede kaupa laadimine), 5.16 (Protokolli funktsioonid) õppekava tabelisse

**Moodulite README-failid**
Lisati õppetunnid 12 ja 13 õppetundide loendisse
Lisati praktiliste juhendite jaotis koos lehekülgede kaupa laadimise lingiga
Lisati õppetunnid 5.15 (Kohandatud transport) ja 5.16 (Protokolli funktsioonid)

**study_guide.md**
- Uuendati mõttekaarti kõigi uute teemadega: MCP-hostide häälestamine, MCP Inspector, lehekülgede kaupa laadimise strateegiad, protokolli funktsioonide põhjalik käsitlus

## 28. jaanuar 2026

### MCP spetsifikatsiooni 2025-11-25 vastavuse ülevaatus

#### Põhimõistete täiendused (01-CoreConcepts/)
- **Uus kliendiprimitiiv – Roots**: Lisati põhjalik dokumentatsioon Roots-kliendiprimitiivi kohta, mis võimaldab serveritel mõista failisüsteemi piire ja juurdepääsuõigusi
- **Tööriistade annotatsioonid**: Lisati dokumentatsioon tööriistade käitumisannotatsioonide kohta (`readOnlyHint`, `destructiveHint`) tööriistade käivitamise paremaks otsustamiseks
- **Tööriistakutsed Samplingus**: Samplingu dokumentatsiooni uuendati, lisades `tools` ja `toolChoice` parameetrid mudeli juhitud tööriistakutse jaoks sampling-päringute ajal
- **URL-režiimis päring**: Lisati dokumentatsioon URL-põhise päringu kohta serveri algatatud väliste veebisuhtluste jaoks
- **Ülesanded (Eksperimentaalne)**: Lisati uus jaotis, mis dokumenteerib eksperimentaalset funktsiooni Tasks püsiva täitmise ümbriste ja edasilükatud tulemuste hankimise jaoks
- **Ikoonide tugi**: Märgiti, et tööriistad, ressursid, ressursimallid ja viibad võivad nüüd sisaldada ikoone täiendavate metaandmetena

#### Dokumentatsiooni uuendused
- **README.md**: Lisati viide MCP Specification 2025-11-25 versioonile ja selgitus kuupäevapõhise versioonimise kohta
- **study_guide.md**: Uuendati õppekava kaarti, lisades jaotisesse Core Concepts teemad Tasks ja Tool Annotations; uuendati dokumendi ajatempel

#### Spetsifikatsioonile vastavuse kontrollimine
- **Protokolli versioon**: Kontrolliti, et kõik dokumentatsioonis olevad viited osutavad kehtivale spetsifikatsioonile MCP Specification 2025-11-25
- **Arhitektuuri vastavus**: Kinnitati kahekihiline arhitektuur (andmekiht + transpordikiht) dokumentatsiooni täpsus
- **Primitiivide dokumentatsioon**: Valideeriti serveri primitiivid (Ressursid, viibad, tööriistad) ja kliendi primitiivid (valim, esilekutsumine, logimine, juured)
- **Transpordimehhanismid**: Kontrolliti STDIO ja Streamable HTTP transpordi dokumentatsiooni täpsust
- **Turvajuhised**: Kinnitati vastavus kehtivatele MCP turbe parimate tavade dokumentatsioonile

#### MCP 2025-11-25 dokumenteeritud põhifunktsioonid
- **OpenID Connecti avastamine**: Autentimisserveri avastamine OIDC kaudu
- **OAuthi kliendi ID metaandmete dokumendid**: Soovitatav kliendi registreerimise mehhanism
- **JSON Schema 2020-12**: MCP skeemimääratluste vaikimisi dialekt
- **SDK tasemete süsteem**: SDK funktsioonide toe ja hoolduse nõuete formaliseerimine
- **Juhtimisstruktuur**: MCP juhtimises töörühmade ja huvirühmade formaliseerimine

### Turbedokumentatsiooni ulatuslik uuendus (02-Turvalisus/)

#### MCP turbetippkohtumise töötuba (Sherpa) lõiming
- **Uus praktiline koolitusmaterjal**: Lisati põhjalik lõiming teemaga [MCP turbetippkohtumise töötuba (Sherpa)](https://azure-samples.github.io/sherpa/) kogu turbedokumentatsioonis
- **Ekspeditsioonimarsruudi katvus**: Dokumenteeriti täielik laagrilt laagrisse kulgev teekond baaslaagrist tippu
- **OWASP-iga kooskõla**: Kõik turvajuhised on nüüd seostatud OWASP MCP Azure Security Guide'i riskidega

#### OWASP MCP Top 10 lõiming
- **Uus jaotis**: Turvalisuse README põhiossa lisati Azure'i leevendusmeetmetega OWASP MCP Top 10 turberiskide tabel
- **Riskipõhine dokumentatsioon**: Uuendati faili mcp-security-controls-2025.md, lisades iga turbevaldkonna juurde OWASP MCP riskide viited
- **Viitearhitektuur**: Lisati lingid OWASP MCP Azure Security Guide'i viitearhitektuurile ja teostusmustritele

#### Uuendatud turbefailid
- **README.md**: Lisati Sherpa töötoa ülevaade, ekspeditsioonimarsruudi tabel, OWASP MCP Top 10 riskide kokkuvõte ja praktilise koolituse jaotis
- **mcp-security-controls-2025.md**: Päises kuupäevaks määrati veebruar 2026, lisati OWASP-i riskiviited (MCP01-MCP08), parandati spetsifikatsiooni versiooni vastuolu
- **mcp-security-best-practices-2025.md**: Lisati Sherpa ja OWASP-i ressursside jaotis ning uuendati ajatemplit
- **mcp-best-practices.md**: Lisati praktilise koolituse jaotis koos Sherpa ja OWASP-i linkidega
- **azure-content-safety-implementation.md**: Lisati OWASP MCP06 viide, Sherpa Camp 3 kooskõla ja lisaressursside jaotis

#### Lisatud uued ressursilingid
- [MCP turbetippkohtumise töötuba (Sherpa)](https://azure-samples.github.io/sherpa/)
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/)
- OWASP MCP riskide üksiklehed (MCP01-MCP10)

### MCP Specification 2025-11-25 üle õppekava hõlmav kooskõlastamine

#### Moodul 03 – alustamine
- **SDK dokumentatsioon**: Ametlikku SDK-de loendisse lisati Go SDK; kõik SDK-viited viidi vastavusse MCP Specification 2025-11-25-ga
- **Transpordi täpsustus**: STDIO ja HTTP Streaming transpordikirjeldusi uuendati, lisades selgesõnalised viited spetsifikatsioonile

#### Moodul 04 – praktiline teostus
- **SDK uuendused**: Lisati Go SDK; SDK-de loendit uuendati, lisades viite spetsifikatsiooni versioonile
- **Autoriseerimise spetsifikatsioon**: MCP autoriseerimise spetsifikatsiooni link uuendati kehtivale versioonile 2025-11-25

#### Moodul 05 – edasijõudnud teemad
- **Uued funktsioonid**: Lisati märkus MCP Specification 2025-11-25 uute funktsioonide kohta (Tasks, Tool Annotations, URL Mode Elicitation, Roots)
- **Turberessursid**: Lisati OWASP MCP Top 10 ja Sherpa töötoa lingid täiendavate viidete hulka

#### Moodul 06 – kogukonna panused
- **SDK-de loend**: Lisati Swift ja Rust SDK-d; spetsifikatsiooni link uuendati versioonile 2025-11-25
- **Spetsifikatsiooni viide**: MCP Specificationi link uuendati otse spetsifikatsiooni URL-ile

#### Moodul 07 – varase kasutuselevõtu õppetunnid
- **Ressursside uuendused**: Täiendavate ressursside hulka lisati MCP Specification 2025-11-25 link ja OWASP MCP Top 10

#### Moodul 08 – parimad tavad
- **Spetsifikatsiooni versioon**: MCP Specificationi viide uuendati versioonile 2025-11-25
- **Turberessursid**: Täiendavate viidete hulka lisati OWASP MCP Top 10 ja Sherpa töötuba

#### Moodul 10 – tehisintellekti töövoogude sujuvamaks muutmine
- **Märgise uuendus**: MCP versioonimärgis muudeti SDK versioonilt (1.9.3) spetsifikatsiooni versioonile (2025-11-25)
- **Ressursilingid**: MCP Specificationi linki uuendati; lisati OWASP MCP Top 10

#### Moodul 11 – MCP serveri praktilised laborid
- **Spetsifikatsiooni viide**: MCP Specificationi link uuendati versioonile 2025-11-25
- **Turberessursid**: Ametlike ressursside hulka lisati OWASP MCP Top 10

## 18. detsember 2025

### Turbedokumentatsiooni uuendus – MCP Specification 2025-11-25

#### MCP turbe parimad tavad (02-Turvalisus/mcp-best-practices.md) – spetsifikatsiooni versiooni uuendus
- **Protokolli versiooni uuendus**: Uuendati viide uusimale spetsifikatsioonile MCP Specification 2025-11-25 (avaldatud 25. novembril 2025)
  - Kõik spetsifikatsiooni versiooni viited uuendati 2025-06-18 versioonilt 2025-11-25 versioonile
  - Dokumendi kuupäevaviited uuendati 18. augustilt 2025 18. detsembrile 2025
  - Kontrolliti, et kõik spetsifikatsiooni URL-id viitavad kehtivale dokumentatsioonile
- **Sisu valideerimine**: Turbe parimate tavade põhjalik valideerimine uusimate standardite alusel
  - **Microsofti turbelahendused**: Kontrolliti Prompt Shieldsi ajakohast terminoloogiat ja linke (varem „Jailbreak risk detection“), Azure Content Safety, Microsoft Entra ID ja Azure Key Vault
  - **OAuth 2.1 turvalisus**: Kinnitati vastavus uusimatele OAuthi turbe parimatele tavadele
  - **OWASP-i standardid**: Valideeriti, et OWASP Top 10 for LLMs viited on ajakohased
  - **Azure'i teenused**: Kontrolliti kõiki Microsoft Azure'i dokumentatsiooni linke ja parimaid tavasid
- **Standarditele vastavus**: Kinnitati, et kõik viidatud turbestandardid on ajakohased
  - NISTi tehisintellekti riskihalduse raamistik
  - ISO 27001:2022
  - OAuth 2.1 turbe parimad tavad
  - Azure'i turbe- ja vastavusraamistikud
- **Teostusressursid**: Valideeriti kõiki teostusjuhendite linke ja ressursse
  - Azure API Managementi autentimismustrid
  - Microsoft Entra ID lõimingu juhendid
  - Azure Key Vaulti saladuste haldus
  - DevSecOpsi konveierid ja seirelahendused

### Dokumentatsiooni kvaliteedi tagamine
- **Vastavus spetsifikatsioonile**: Tagati, et kõik MCP kohustuslikud turbenõuded (PEAB/EI TOHI) on uusima spetsifikatsiooniga kooskõlas
- **Ressursside ajakohasus**: Kontrolliti kõiki väliseid linke Microsofti dokumentatsioonile, turbestandarditele ja teostusjuhenditele
- **Parimate tavade hõlmavus**: Kinnitati autentimise, autoriseerimise, tehisintellektiga seotud ohtude, tarneahela turbe ja ettevõttemustrite põhjalik käsitlus

## 6. oktoober 2025

### Alustamise jaotise laiendus – serveri täpsem kasutus ja lihtne autentimine

#### Serveri täpsem kasutus (03-GettingStarted/10-advanced)
- **Lisati uus peatükk**: Lisati põhjalik juhend MCP-serveri täiustatud kasutamise kohta, käsitledes nii tavalist kui ka madala taseme serveriarhitektuuri.
  - **Tavaline server ja madala taseme server**: Üksikasjalik võrdlus ja koodinäited Pythonis ning TypeScriptis mõlema lähenemisviisi kohta.
  - **Käitlejapõhine disain**: Käitlejapõhise tööriista selgitus/ressursi/ja viiba haldus skaleeritavate ning paindlike serverite teostamiseks.
  - **Praktilised mustrid**: Tõsielulised olukorrad, kus madala taseme serverimustrid on kasulikud täiustatud funktsioonide ja arhitektuuri jaoks.

#### Lihtne autentimine (03-GettingStarted/11-simple-auth)
- **Lisati uus peatükk**: Samm-sammuline juhend lihtsa autentimise rakendamiseks MCP-serverites.
  - **Autentimise mõisted**: Selge selgitus autentimise ja autoriseerimise erinevuse ning mandaatide käsitlemise kohta.
  - **Lihtautentimise teostus**: Vahevara põhised autentimismustrid Pythonis (Starlette) ja TypeScriptis (Express), koos koodinäidetega.
  - **Üleminek täiustatud turbele**: Juhised lihtsa autentimisega alustamiseks ja OAuth 2.1 ning RBAC-i juurde liikumiseks koos viidetega täiustatud turbe moodulitele.

Need täiendused pakuvad praktilisi juhiseid töökindlamate, turvalisemate ja paindlikumate MCP-serverite loomiseks, ühendades põhikontseptsioonid täiustatud tootmiskeskkonna mustritega.

## 29. september 2025

### MCP-serveri andmebaasilõimingu laborid – põhjalik praktiline õpitee

#### 11-MCPServerHandsOnLabs – uus terviklik andmebaasilõimingu õppekava
- **13 laborist koosnev täielik õpitee**: Lisati põhjalik praktiline õppekava PostgreSQL-i andmebaasilõiminguga tootmisvalmis MCP-serverite loomiseks
  - **Tõsieluline teostus**: Zava Retaili analüütika kasutusjuhtum, mis demonstreerib ettevõttetaseme mustreid
  - **Struktureeritud õppeprogressioon**:
    - **Laborid 00–03: põhialused** – sissejuhatus, põhikujundus, turvalisus ja mitme rentniku tugi, keskkonna seadistamine
    - **Laborid 04–06: MCP-serveri loomine** – andmebaasi disain ja skeem, MCP-serveri teostus, tööriistade arendus  
    - **Laborid 07–09: täiustatud funktsioonid** – semantiline otsing, testimine ja silumine, VS Code'i lõiming
    - **Laborid 10–12: tootmiskeskkond ja parimad tavad** – juurutusstrateegiad, seire ja jälgitavus, parimad tavad ja optimeerimine
  - **Ettevõttetehnoloogiad**: FastMCP raamistik, PostgreSQL koos pgvectoriga, Azure OpenAI manustused, Azure Container Apps, Application Insights
  - **Täiustatud funktsioonid**: Reataseme turve (RLS), semantiline otsing, mitme rentniku andmetele juurdepääs, vektormanustused, reaalajas seire

#### Terminoloogia ühtlustamine – moodulite muutmine laboriteks
- **Dokumentatsiooni põhjalik uuendus**: Kõiki kausta 11-MCPServerHandsOnLabs README-faile uuendati süstemaatiliselt, asendades termini „Module“ terminiga „Lab“
  - **Jaotiste pealkirjad**: Kõigis 13 laboris asendati „What This Module Covers“ fraasiga „What This Lab Covers“
  - **Sisu kirjeldus**: Dokumentatsioonis asendati läbivalt „This module provides...“ fraasiga „This lab provides...“
  - **Õpieesmärgid**: „By the end of this module...“ asendati fraasiga „By the end of this lab...“ 
  - **Navigeerimislingid**: Kõik viidete ja navigeerimise „Module XX:“ viited muudeti kujule „Lab XX:“
  - **Läbimise jälgimine**: „After completing this module...“ asendati fraasiga „After completing this lab...“
  - **Tehnilised viited säilitati**: Säilitati Pythoni mooduliviited konfiguratsioonifailides (nt `"module": "mcp_server.main"`)

#### Õppejuhendi täiendus (study_guide.md)
- **Õppekava visuaalne kaart**: Lisati uus jaotis „11. Database Integration Labs“, kus on põhjalik laborite struktuuri visualiseering
- **Hoidla struktuur**: Uuendati kümnelt põhijaotiselt üheteistkümnele, lisades üksikasjaliku kirjelduse jaotisest 11-MCPServerHandsOnLabs
- **Õpitee juhised**: Täiustati navigeerimisjuhiseid, et need hõlmaksid jaotisi 00–11
- **Tehnoloogiate hõlmatus**: Lisati FastMCP, PostgreSQL-i ja Azure'i teenuste lõimingu üksikasjad
- **Õpitulemused**: Rõhutati tootmisvalmis serverite arendamist, andmebaasilõimingu mustreid ja ettevõtteturvet

#### Peamise README struktuuri täiustamine
- **Laboripõhine terminoloogia**: Kausta 11-MCPServerHandsOnLabs peamist faili README.md uuendati, et kasutada järjepidevalt laboripõhist struktuuri
- **Õpitee korraldus**: Selge edenemine põhikontseptsioonidest täiustatud teostuse ja tootmiskeskkonda juurutamiseni
- **Tõsieluline fookus**: Rõhk praktilisel, käed-külge õppel ettevõttetaseme mustrite ja tehnoloogiatega

### Dokumentatsiooni kvaliteedi ja järjepidevuse parandamine
- **Praktilise õppe rõhutamine**: Praktilist, laboripõhist lähenemist tugevdati kogu dokumentatsioonis
- **Ettevõttemustrite fookus**: Tõsteti esile tootmisvalmis teostusi ja ettevõtteturbe kaalutlusi
- **Tehnoloogiate lõiming**: Moodsaid Azure'i teenuseid ja tehisintellekti lõimingu mustreid käsitletakse põhjalikult
- **Õppeprogressioon**: Selge ja struktureeritud tee põhikontseptsioonidest tootmiskeskkonda juurutamiseni

## 26. september 2025

### Juhtumiuuringute täiendus – GitHub MCP Registry lõiming

#### Juhtumiuuringud (09-CaseStudy/) – ökosüsteemi arendamise fookus
- **README.md**: Täiendati oluliselt, lisades põhjaliku GitHub MCP Registry juhtumiuuringu
  - **GitHub MCP Registry juhtumiuuring**: Uus põhjalik juhtumiuuring GitHubi MCP Registry käivitamisest 2025. aasta septembris
    - **Probleemi analüüs**: MCP-serverite killustunud avastamise ja juurutamise raskuste üksikasjalik uurimine
    - **Lahenduse arhitektuur**: GitHubi tsentraliseeritud registri lähenemine koos VS Code'i ühe klõpsuga installimisega
    - **Ärimõju**: Arendajate sisseelamise ja tootlikkuse mõõdetav paranemine
    - **Strateegiline väärtus**: Keskendumine modulaarsete agentide juurutamisele ja tööriistadevahelisele koostalitlusvõimele
    - **Ökosüsteemi arendamine**: Positsioneerimine agentsete süsteemide lõimingu alusplatvormina
  - **Täiustatud juhtumiuuringute struktuur**: Kõiki seitset juhtumiuuringut uuendati, kasutades ühtset vormingut ja põhjalikke kirjeldusi
    - Azure AI Travel Agents: mitme agendi orkestreerimise rõhuasetus
    - Azure DevOpsi lõiming: töövoogude automatiseerimise fookus
    - Reaalajas dokumentatsiooni hankimine: Pythoni konsoolikliendi teostus
    - Interaktiivne õppeplaani generaator: Chainliti vestluslik veebirakendus
    - In-Editor Documentation: VS Code and GitHub Copilot integration
    - Azure API Management: Enterprise API integration patterns
    - GitHub MCP Registry: Ecosystem development and community platform
  - **Põhjalik kokkuvõte**: Ümber kirjutatud kokkuvõtteosa, mis toob esile seitse juhtumiuuringut, mis hõlmavad MCP juurutamise mitut mõõdet
    - Ettevõtete integratsioon, mitme agendi orkestreerimine, arendajate tootlikkus
    - Ökosüsteemi arendamine, hariduslikud rakendused kategooriatena
    - Täiendatud ülevaade arhitektuurimustritest, rakendusstrateegiatest ja headest tavadest
    - Rõhuasetus MCP-le kui küpsele ja tootmiskeskkonnas kasutamiseks valmis protokollile

#### Õppematerjali uuendused (study_guide.md)
- **Visuaalne õppekava kaart**: Uuendatud mõistekaart, kuhu lisati GitHub MCP Registry jaotisse „Juhtumiuuringud“
- **Juhtumiuuringute kirjeldus**: Üldistelt kirjeldustelt mindi üle seitsme põhjaliku juhtumiuuringu üksikasjalikule ülevaatele
- **Andmehoidla struktuur**: Jaotist 10 uuendati, et kajastada juhtumiuuringute põhjalikku käsitlust koos konkreetsete juurutusüksikasjadega
- **Muudatuste logi integreerimine**: Lisati 26. septembri 2025 kirje GitHub MCP Registry lisamise ja juhtumiuuringute täiustuste kohta
- **Kuupäevade uuendamine**: Jaluse ajatempel uuendati, et kajastada viimast redaktsiooni (26. september 2025)

### Dokumentatsiooni kvaliteedi parandamine
- **Järjepidevuse parandamine**: Juhtumiuuringute vorming ja struktuur ühtlustati kõigis seitsmes näites
- **Põhjalik käsitlus**: Juhtumiuuringud hõlmavad nüüd ettevõtete, arendajate tootlikkuse ja ökosüsteemi arendamise stsenaariume
- **Strateegiline positsioneerimine**: Suurem rõhk MCP-l kui agentsete süsteemide juurutamise alusplatvormil
- **Ressursside integreerimine**: Täiendatud ressursse, et lisada link GitHub MCP Registryle

## 15. september 2025

### Edasijõudnute teemade laiendamine – kohandatud transpordid ja konteksti kujundamine

#### MCP kohandatud transpordid (05-AdvancedTopics/mcp-transport/) - uus täiustatud juurutusjuhend
- **README.md**: Täielik juurutusjuhend kohandatud MCP transpordimehhanismide kohta
  - **Azure Event Grid Transport**: Põhjalik serverita sündmuspõhise transpordi juurutus
    - C#, TypeScripti ja Pythoni näited koos Azure Functionsi integratsiooniga
    - Sündmuspõhise arhitektuuri mustrid skaleeritavate MCP-lahenduste jaoks
    - Veebikonksude vastuvõtjad ja tõukepõhine sõnumitöötlus
  - **Azure Event Hubs Transport**: Suure läbilaskevõimega voogedastustranspordi juurutus
    - Reaalajas voogedastus väikese latentsusega kasutusjuhtude jaoks
    - Sektsioonimisstrateegiad ja kontrollpunktide haldamine
    - Sõnumite rühmitamine ja jõudluse optimeerimine
  - **Ettevõtete integratsioonimustrid**: Tootmiskeskkonnaks valmis arhitektuurinäited
    - MCP hajutatud töötlemine mitmes Azure Functionsis
    - Hübriidsed transpordiarhitektuurid, mis ühendavad mitut transporditüüpi
    - Sõnumite püsivus, töökindlus ja veakäsitluse strateegiad
  - **Turve ja seire**: Azure Key Vaulti integratsioon ja jälgitavuse mustrid
    - Hallatava identiteedi autentimine ja vähimate õiguste põhimõte
    - Application Insightsi telemeetria ja jõudluse seire
    - Kaitselülitid ja tõrketaluvuse mustrid
  - **Testimisraamistikud**: Kohandatud transpordi põhjalikud testimisstrateegiad
    - Ühiktestimine testasendajate ja matkimisraamistikega
    - Integratsioonitestimine Azure Test Containersiga
    - Jõudlus- ja koormustestimise kaalutlused

#### Konteksti kujundamine (05-AdvancedTopics/mcp-contextengineering/) - kujunemisjärgus tehisintellekti valdkond
- **README.md**: Põhjalik käsitlus konteksti kujundamisest kui kujunemisjärgus valdkonnast
  - **Aluspõhimõtted**: Konteksti täielik jagamine, teadlikkus tegevusotsustest ja kontekstiakna haldamine
  - **MCP-protokolliga kooskõla**: Kuidas MCP disain lahendab konteksti kujundamisega seotud väljakutseid
    - Kontekstiakna piirangud ja järkjärgulise laadimise strateegiad
    - Asjakohasuse kindlakstegemine ja dünaamiline konteksti toomine
    - Multimodaalse konteksti käsitlemine ja turvalisuse kaalutlused
  - **Juurutusviisid**: Ühelõimelised ja mitme agendiga arhitektuurid
    - Konteksti tükeldamise ja tähtsuse järjekorda seadmise võtted
    - Konteksti järkjärguline laadimine ja tihendamise strateegiad
    - Kihilised kontekstilahendused ja otsingu optimeerimine
  - **Mõõtmisraamistik**: Uued mõõdikud konteksti tõhususe hindamiseks
    - Sisendi tõhususe, jõudluse, kvaliteedi ja kasutajakogemuse kaalutlused
    - Konteksti optimeerimise katsemeetodid
    - Tõrgete analüüsi ja täiustamise metoodikad

#### Õppekava navigeerimise uuendused (README.md)
- **Täiustatud moodulistruktuur**: Õppekava tabelit uuendati, et lisada uued edasijõudnute teemad
  - Lisati konteksti kujundamise (5.14) ja kohandatud transpordi (5.15) kirjed
  - Kõigi moodulite ühtne vorming ja navigeerimislingid
  - Kirjeldusi uuendati, et need kajastaksid praegust sisuulatust

### Kataloogistruktuuri täiustused
- **Nimede ühtlustamine**: „mcp transport“ nimetati järjepidevuse huvides ümber „mcp-transport“-iks, nagu teisedki edasijõudnute teemade kaustad
- **Sisu korraldus**: Kõigis kaustades 05-AdvancedTopics kasutatakse nüüd ühtset nimemustrit (mcp-[topic])

### Dokumentatsiooni kvaliteedi täiustused
- **Kooskõla MCP spetsifikatsiooniga**: Kogu uus sisu viitab kehtivale MCP Specification 2025-06-18 spetsifikatsioonile
- **Mitmekeelsed näited**: Põhjalikud koodinäited keeltes C#, TypeScript ja Python
- **Ettevõtetele suunatus**: Läbivalt tootmiskeskkonnaks valmis mustrid ja Azure’i pilveintegratsioon
- **Visuaalne dokumentatsioon**: Mermaid-diagrammid arhitektuuri ja voogude visualiseerimiseks

## 18. august 2025

### Dokumentatsiooni põhjalik uuendus – MCP 2025-06-18 standardid

#### MCP turvalisuse head tavad (02-Security/) - täielik ajakohastamine
- **MCP-SECURITY-BEST-PRACTICES-2025.md**: Täielikult ümber kirjutatud kooskõlas MCP Specification 2025-06-18 spetsifikatsiooniga
  - **Kohustuslikud nõuded**: Lisati ametliku spetsifikatsiooni selgesõnalised MUST/ja MUST NOT nõuded koos selgete visuaalsete tähistega
  - **12 peamist turvatava**: 15 punktiga loend asendati turbevaldkondade põhjaliku käsitlusega
    - Tõkestite turvalisus ja autentimine koos välise identiteedipakkuja integratsiooniga
    - Seansihaldus ja transporditurve krüptograafiliste nõuetega
    - Tehisintellektispetsiifiline ohtude eest kaitse koos Microsoft Prompt Shieldsi integratsiooniga
    - Juurdepääsu kontroll ja õigused vähimate õiguste põhimõtte alusel
    - Sisu ohutus ja seire koos Azure Content Safety integratsiooniga
    - Tarneahela turvalisus koos komponentide põhjaliku kontrollimisega
    - OAuthi turve ja segaduses asetäitja rünnakute ennetamine PKCE juurutusega
    - Intsidentidele reageerimine ja taastamine automatiseeritud võimalustega
    - Vastavus ja juhtimine kooskõlas õigusnormidega
    - Täiustatud turvakontrollid nullusalduse arhitektuuriga
    - Microsofti turbeökosüsteemi integreerimine terviklike lahendustega
    - Turbe pidev arendamine kohanduvate tavade abil
  - **Microsofti turbelahendused**: Täiustatud integratsioonijuhised Prompt Shieldsi, Azure Content Safety, Entra ID ja GitHub Advanced Security jaoks
  - **Juurutusressursid**: Põhjalikud ressursilingid on liigitatud ametliku MCP dokumentatsiooni, Microsofti turbelahenduste, turbestandardite ja juurutusjuhendite järgi

#### Täiustatud turvakontrollid (02-Security/) - juurutus ettevõtetes
- **MCP-SECURITY-CONTROLS-2025.md**: Täielikult ümber töötatud, lisatud ettevõtetele mõeldud turberaamistik
  - **9 põhjalikku turbevaldkonda**: Lihtsatest kontrollidest arendati välja üksikasjalik ettevõtetele mõeldud raamistik
    - Täiustatud autentimine ja autoriseerimine koos Microsoft Entra ID integratsiooniga
    - Tõkestite turvalisuse ja edasisaatmise vältimise kontrollid koos põhjaliku valideerimisega
    - Seansiturbe kontrollid kaaperdamise ennetamiseks
    - Tehisintellektispetsiifilised turbekontrollid viipainjektsiooni ja tööriistade mürgitamise ennetamiseks
    - Segaduses asetäitja rünnakute ennetamine OAuthi puhverserveri turvalisusega
    - Tööriistade käivitamise turvalisus liivakastide ja isoleerimisega
    - Tarneahela turvakontrollid sõltuvuste kontrollimisega
    - Seire- ja tuvastuskontrollid koos SIEM-i integratsiooniga
    - Intsidentidele reageerimine ja taastamine automatiseeritud võimalustega
  - **Juurutuse näited**: Lisati üksikasjalikud YAML-i konfiguratsiooniplokid ja koodinäited
  - **Microsofti lahenduste integreerimine**: Azure’i turbetalitluste, GitHub Advanced Security ja ettevõtte identiteedihalduse põhjalik käsitlus

#### Edasijõudnute teemade turve (05-AdvancedTopics/mcp-security/) - tootmiskeskkonnaks valmis juurutus
- **README.md**: Täielikult ümber kirjutatud ettevõtte turvalisuse juurutamiseks
  - **Kooskõla kehtiva spetsifikatsiooniga**: Uuendatud vastavaks MCP Specification 2025-06-18 spetsifikatsioonile koos kohustuslike turbenõuetega
  - **Täiustatud autentimine**: Microsoft Entra ID integratsioon koos põhjalike .NET-i ja Java Spring Security näidetega
  - **Tehisintellekti turbe integreerimine**: Microsoft Prompt Shieldsi ja Azure Content Safety juurutus koos üksikasjalike Pythoni näidetega
  - **Täiustatud ohtude leevendamine**: Põhjalikud juurutusnäited järgmistest teemadest:
    - segaduses asetäitja rünnakute ennetamine PKCE ja kasutaja nõusoleku valideerimisega
    - tõkestite edasisaatmise ennetamine auditooriumi valideerimise ja turvalise tõkestihaldusega
    - seansside kaaperdamise ennetamine krüptograafilise sidumise ja käitumisanalüüsiga
  - **Ettevõtte turbe integreerimine**: Azure Application Insightsi seire, ohtude tuvastamise konveierid ja tarneahela turvalisus
  - **Juurutuse kontroll-loend**: Kohustuslikud ja soovituslikud turbekontrollid on selgelt eristatud ning esile on toodud Microsofti turbeökosüsteemi eelised

### Dokumentatsiooni kvaliteet ja vastavus standarditele
- **Viited spetsifikatsioonidele**: Kõik viited uuendati kehtivale MCP Specification 2025-06-18 spetsifikatsioonile
- **Microsofti turbeökosüsteem**: Kogu turbedokumentatsioonis täiustati integratsioonijuhiseid
- **Praktiline juurutus**: Lisati üksikasjalikud koodinäited .NET-is, Javas ja Pythonis koos ettevõttetaseme mustritega
- **Ressursside korraldus**: Ametlik dokumentatsioon, turbestandardid ja juurutusjuhendid liigitati põhjalikult
- **Visuaalsed tähised**: Kohustuslikud nõuded ja soovituslikud tavad on selgelt eristatud


#### Põhimõisted (01-CoreConcepts/) - täielik ajakohastamine
- **Protokolli versiooni uuendamine**: Uuendati nii, et viidataks kehtivale MCP Specification 2025-06-18 spetsifikatsioonile kuupäevapõhise versioonimisega (vorming YYYY-MM-DD)
- **Arhitektuuri täpsustamine**: Hostide, klientide ja serverite kirjeldusi täiustati, et kajastada MCP praeguseid arhitektuurimustreid
  - Hostid on nüüd selgelt määratletud tehisintellektirakendustena, mis koordineerivad mitut MCP kliendiühendust
  - Kliente kirjeldatakse protokolliühendustena, mis haldavad üks-ühele seoseid serveritega
  - Serverite kirjeldust täiendati kohaliku ja kaugjuurutuse stsenaariumidega
- **Primitiivide ümberkorraldamine**: Serveri ja kliendi primitiivid tehti täielikult ümber
  - Serveri primitiivid: ressursid (andmeallikad), viibad (mallid), tööriistad (käivitatavad funktsioonid) koos üksikasjalike selgituste ja näidetega
  - Kliendi primitiivid: sämplimine (LLM-i täiendused), esilekutsumine (kasutaja sisend), logimine (silumine/seire)
  - Uuendati, et hõlmata praegused avastamise (`*/list`), toomise (`*/get`)ja käivitamise (`*/call`) meetodimustrid
- **Protokolli arhitektuur**: Tutvustati kahekihilist arhitektuurimudelit
  - Andmekiht: JSON-RPC 2.0 alus koos elutsüklihalduse ja primitiividega
  - Transpordikiht: STDIO (kohalik) ja voogedastatav HTTP koos SSE-ga (kaugühenduse) transpordimehhanismid
- **Turberaamistik**: Põhjalikud turvapõhimõtted, sealhulgas kasutaja selgesõnaline nõusolek, andmete privaatsuse kaitse, tööriistade käivitamise turvalisus ja transpordikihi turvalisus
- **Suhtlusmustrid**: Protokolli sõnumeid uuendati, et näidata lähtestamise, avastamise, käivitamise ja teavituste vooge
- **Koodinäited**: Uuendatud mitmekeelsed näited (.NET, Java, Python, JavaScript) et kajastada praeguseid MCP SDK mustreid

#### Turve (02-Security/) - põhjalik turbeuuendus  
- **Vastavus standarditele**: Täielik vastavus MCP Specification 2025-06-18 turbenõuetele
- **Autentimise areng**: Dokumenteeriti areng kohandatud OAuthi serveritelt välistele identiteedipakkujatele delegeerimise suunas (Microsoft Entra ID)
- **Tehisintellektispetsiifiliste ohtude analüüs**: Täiendati tänapäevaste tehisintellektirünnete käsitlust
  - Üksikasjalikud viipainjektsiooni rünnakustsenaariumid koos tegelike näidetega
  - Tööriistade mürgitamise mehhanismid ja „vaiba alt tõmbamise“ ründemustrid
  - Kontekstiakna mürgitamine ja mudeli segadusse ajamise ründed
- **Microsofti tehisintellekti turbelahendused**: Microsofti turbeökosüsteemi põhjalik käsitlus
  - AI Prompt Shields koos täiustatud tuvastus-, esiletõstu- ja eraldajatehnikatega
  - Azure Content Safety integratsioonimustrid
  - GitHub Advanced Security tarneahela kaitseks
- **Täiustatud ohtude leevendamine**: Üksikasjalikud turbekontrollid järgmistele teemadele:
  - seansside kaaperdamine MCP-spetsiifiliste ründestsenaariumide ja krüptograafiliste seansi ID nõuetega
  - segaduses asetäitja probleemid MCP puhverserveri stsenaariumides koos selgesõnalise nõusoleku nõuetega
  - tõkestite edasisaatmise haavatavused koos kohustuslike valideerimiskontrollidega
- **Tarneahela turvalisus**: Tehisintellekti tarneahela käsitlust laiendati, hõlmates alusmudeleid, manustusteenuseid, kontekstipakkujaid ja kolmandate osapoolte API-sid
- **Turvalisuse alused**: Täiustatud integratsioon ettevõtete turbemustritega, sealhulgas nullusalduse arhitektuuri ja Microsofti turbeökosüsteemiga
- **Ressursside korraldus**: Põhjalikud ressursilingid liigitati tüübi järgi (Ametlikud dokumendid, standardid, uuringud, Microsofti lahendused, juurutusjuhendid)

### Dokumentatsiooni kvaliteedi parandamine
- **Struktureeritud õpieesmärgid**: Õpieesmärke täiustati konkreetsete ja rakendatavate tulemustega 
- **Ristviited**: Lisati lingid seotud turbe- ja põhimõistete teemade vahel
- **Ajakohane teave**: Kõik kuupäevaviited ja spetsifikatsioonilingid uuendati kehtivate standardite järgi
- **Juurendusjuhised**: Mõlemasse jaotisse lisati konkreetsed ja rakendatavad juurutusjuhised

## 16. juuli 2025

### README ja navigeerimise täiustused
- README.md õppekava navigeerimine kujundati täielikult ümber
- Asendati `<details>` sildid ligipääsetavama tabelipõhise vorminguga
- Loodi alternatiivsed paigutusvalikud uues kaustas „alternative_layouts“
- Lisati kaartide, sakkide ja akordioni stiilis navigeerimisnäited
- Andmehoidla struktuuri jaotist uuendati kõigi uusimate failide lisamiseks
- Jaotist „Kuidas seda õppekava kasutada“ täiendati selgete soovitustega
- MCP spetsifikatsiooni lingid uuendati õigetele URL-idele
- Lisati konteksti kujundamise jaotis (5.14) õppekava struktuuri

### Õppejuhendi uuendused
- Õppejuhend vaadati täielikult läbi, et viia see vastavusse andmehoidla praeguse struktuuriga
- Lisati uued jaotised MCP klientide ja tööriistade ning populaarsete MCP serverite kohta
- Visuaalset õppekava kaarti uuendati, et see kajastaks täpselt kõiki teemasid
- Edasijõudnute teemade kirjeldusi täiendati kõigi erivaldkondade käsitlemiseks
- Juhtumiuuringute jaotist uuendati tegelike näidete kajastamiseks
- Lisati see põhjalik muudatuste logi

### Kogukonna panus (06-CommunityContributions/)
- Lisati üksikasjalik teave piltide genereerimiseks mõeldud MCP serverite kohta
- Lisati põhjalik jaotis Claude’i kasutamise kohta VSCode’is
- Lisati juhised Cline’i terminalikliendi seadistamise ja kasutamise kohta
- MCP klientide jaotist uuendati kõigi populaarsete kliendivalikutega
- Panustamisnäiteid täiustati täpsemate koodinäidetega

### Edasijõudnute teemad (05-AdvancedTopics/)
- Kõik eriteemade kaustad korraldati ühtsete nimede järgi
- Lisati konteksti kujundamise materjale ja näiteid
- Lisati Foundry agendi integreerimise dokumentatsioon
- Täiustati Entra ID turbeintegratsiooni dokumentatsiooni

## 11. juuni 2025

### Esmane loomine
- Väljastati MCP for Beginnersi õppekava esimene versioon
- Loodi kõigi 10 põhiosa põhistruktuur
- Lisati navigeerimiseks visuaalne õppekava kaart
- Lisati esialgsed näidisprojektid mitmes programmeerimiskeeles

### Alustamine (03-GettingStarted/)
- Loodi esimesed serveri teostuse näited
- Lisati juhised kliendi arendamiseks
- Lisati juhised LLM-kliendi integreerimiseks
- Lisati VS Code’i integratsiooni dokumentatsioon
- Lisati serveri saadetud sündmuste (SSE) serverinäited

### Põhimõisted (01-CoreConcepts/)
- Lisati üksikasjalik selgitus klient-serveri arhitektuuri kohta
- Loodi võtmeprotokolli komponentide dokumentatsioon
- Dokumenteeriti MCP sõnumivahetuse mustrid

## 23. mai 2025

### Hoidla struktuur
- Hoidla lähtestati põhikaustade struktuuriga
- Loodi iga põhiosa jaoks README-failid
- Seadistati tõlketaristu
- Lisati pildimaterjalid ja diagrammid

### Dokumentatsioon
- Loodi esialgne README.md koos õppekava ülevaatega
- Lisati CODE_OF_CONDUCT.md ja SECURITY.md
- Seadistati SUPPORT.md juhistega abi saamiseks
- Loodi esialgne õppejuhendi struktuur

## 15. aprill 2025

### Planeerimine ja raamistik
- Alustati MCP for Beginnersi õppekava esialgset planeerimist
- Määratleti õpieesmärgid ja sihtrühm
- Kavandati õppekava 10-osaline struktuur
- Töötati välja näidete ja juhtumiuuringute kontseptuaalne raamistik
- Loodi võtmemõistete esialgsed prototüüpnäited

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->