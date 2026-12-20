# Pakeitimų žurnalas: MCP pradedantiesiems mokymo programa

Šiame dokumente registruojami visi reikšmingi Model Context Protocol pakeitimai (MCP) pradedantiesiems skirtoje mokymo programoje. Pakeitimai pateikiami atvirkštine chronologine tvarka (pirmiausia – naujausi).

## 2026 m. gruodžio 10 d.

### Atnaujinti įrankiai, modelių pavyzdžiai ir priklausomybės

- Pridėtas pasirenkamas [vietinės kodo paieškos pratimas](./03-GettingStarted/02-client/solution/python/code-lookup/README.md)
  naudojant laikiną saugyklą ir Python stdio klientą bei serverį. Jame
  paaiškinami procesų leidimai, vietinės podėlio talpyklos ir modelio duomenų atskleidimas.
- Atnaujintos dabartinės Inspector gairės ir vykdomos komandos, naudojant pataisytą
  [Inspector 2.18.0](./03-GettingStarted/13-mcp-inspector/README.md).
  Ankstesnę 2.17.0 versiją veikia
  [aukštesnio lygio saugumo rekomendacija](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
  Istoriniuose patvirtinimo įrašuose išsaugotos juose tikrintos versijos.
- Pakeisti pasenusio modelio pavyzdžiai Foundry Toolbox konfigūracijoje
  ir [tiesioginio generavimo pamokoje](./05-AdvancedTopics/mcp-sampling/README.md)
  į `gpt-5.6-sol`. Generavimo pavyzdyje naudojamos Responses API samprotavimo
  pastangos, o ne temperatūra, ir paaiškinami išvesties žetonų apribojimai.
- Atnaujintos paveiktų pavyzdžių OpenAI, httpx2 ir Azure Identity priklausomybės.
  10 modulyje dabar tikrinamas užrakinimo failo nuoseklumas ir patvirtinamas užfiksuotas `uv` ir
  maišos reikšmėmis patikrintas `pip` diegimas CI aplinkoje.
- Prisegta 11 modulio `httpx2` priklausomybė prie `2.17.1`, suderinamos su dokumentuota
  Python 3.13 vykdymo aplinka, ir pridėtas `aiohttp`, reikalingas asinchroninei Azure Identity.
- Pataisytos [C# kliento pamokos](./03-GettingStarted/02-client/README.md)
  nuorodos į oficialius raginimų ir išteklių pavyzdžius.

## 2026 m. gruodžio 5 d.

### Išspręsti viešam naudojimui parengtos versijos trūkumai

- Atnaujintas nekintamas `cross-spawn` pakeitimas į upstream 7.1.1 versijos
  įrašą, taip pat atnaujinti paveikti npm užrakinimo failai, skirti
  [GHSA-w3gc-668g-rf8f](https://github.com/advisories/GHSA-w3gc-668g-rf8f).
  Tai pakeičia ankstesnį 7.1.0 versijos mažinimo veiksmą, skirtą naujai paskelbtai rekomendacijai;
  datą turintis migravimo įrašas lieka nepakeistas.
- Prieš persiunčiant teikėjų užklausas pašalintos nepatvirtintos perteklinės savybės,
  o abiejuose vietinio žetono
  galiniuose taškuose atmesti keli kliento autentifikavimo metodai. Python ir TypeScript regresijos atvejai apima šiuos pataisymus.
- Atnaujintas Microsoft saugumo ataskaitų šablonas ir ignoruojami vietiniai
  aplinkos variantai, įdėtinė kompiliavimo išvestis bei pytest podėlio talpyklos, išsaugant
  aplinkos šablonus.
- Iš šaltinio kodo valdymo pašalinti trys sugeneruoti MCP Apps failai. Pavyzdžio
  instrukcijose dabar nurodoma prieš paleidžiant sukurti jo sąsajos rinkinį; švarus kompiliavimas ir
  išteklių testas, pagrįstas SDK, sugeneruoja reikiamą išvestį.
- Pataisytos dabartinės atitikties suvestinės, atnaujinti README pavyzdžio CI
  įrodymai pagal naujausią 37/37 pagrindinės šakos paleidimą ir pakeistos dvi neveikiančios Watch
  ir Star ženklelių paskirties vietos. Ankstesni datuoti audito rezultatai lieka nepakeisti.

### Užbaigti kliento/ir serverio atitikties vartus

- Pridėta tik su loopback veikiančio Python SDK tvarkyklė, skirta visiems 32 privalomiems upstream kliento
  scenarijams, be nesėkmių bazinės linijos, išsaugant kiekvieno scenarijaus perdavimo įrašus.
- Pridėtas neigiamas kliento testas, kuris turi nepavykti atliekant tikslų metaduomenų trūkumo patikrinimą.
  Vykdyklės testai atmeta trūkstamus įrodymus, netikėtus sėkmingus rezultatus ir nesusijusias nesėkmes.
- Pataisytas kanoninis Python šliuzas, buferizuojantis prenumeratos atsakymus, ir pridėti
  replikos tapatybės metaduomenys. Dabar išlaikomi keturi patikrinimai, todėl bazinė linija sumažėjo nuo
  34 iki 30; likusios spragos aiškiai nurodytos, todėl negalima teigti, kad atitiktis visiška.
- Vėlesnis loopback-Origin pataisymas sumažina bazinę liniją iki 29 patikrinimų,
  kiekvienas pažymėtas kaip `not implemented in lesson scope`. Atskirai pateikiamas atskaitos
  rinkinys išlaiko 37/37 privalomus serverio scenarijus be bazinės linijos; jo
  rezultatas nepatvirtina krepšelio pamokos pavyzdžio atitikties.
- Atnaujinta [atitikties vartų dokumentacija](./.github/conformance/README.md), išbandant
  pamoką, galimybių matricą ir įgyvendinimo ataskaitą. Tai pakeičia
  ankstesnį tik serverio atitikties vartų teiginį; istoriniai rezultatai lieka Git istorijoje.

### Išsaugoti datuoti nuotolinio sąveikumo įrodymai

- Pridėti [Microsoft Learn perdavimo stebėjimai](./03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md):
  atmestas liepos mėnesio aptikimo bandymas ir atskiras, aiškiai nurodytas senasis ryšys,
  kuris suderino 2025-06-18 versiją ir išvardijo įrankius. Įrankiai nekviesti, kredencialai nenaudoti.
- Pridėtas pasirinktinai įjungiamas stebėtojas ir penki testai neprisijungus, atmetantys tylų perėjimą prie senesnės versijos,
  atskiriantys autorizavimo klaidas ir neleidžiantys seno katalogo
  apibūdinti kaip liepos mėnesio įrodymo. Pavyzdžio CI taip pat iš naujo paleidžia testus, kai keičiasi įrašas.
- Atnaujinta galimybių matrica ir įgyvendinimo ataskaita, išsaugant
  Foundry talpinamo galinio taško išlygas ir gruodžio 3 d. stebėjimą.

## 2026 m. gruodžio 4 d.

### Pašalinti gamybinės aplinkos spragas sprendimo apžvalgoje

- Pridėtos praktinės laboratorijos, kiekvienai parengus vietinius duomenis ir neigiamus testus:
  - [Patvarios užduotys](./05-AdvancedTopics/mcp-tasks/README.md): pasirenkama,
    išsaugotos identifikatorių reikšmės, `tasks/update` įvestis, atšaukimo ketinimas ir
    kitas skambintojas, kuriam prieiga nesuteikiama.
  - [Šliuzo politika](./05-AdvancedTopics/mcp-gateway-policy/README.md):
    maršrutizavimas ir `Mcp-Param-*` antraštės, tikrinamos pagal turinį, prieigos apimties pakėlimas,
    ir W3C sekimo kontekstas.
  - [Įmonių autentifikavimo pasirenkamasis kursas](./05-AdvancedTopics/mcp-enterprise-auth/README.md):
    naudotojo delegavimas, kliento kredencialai ir EMA ID-JAG apsikeitimas, su
    trimis skirtingomis auditorijomis.
  - [Aptikimas nėra pasitikėjimas](./06-CommunityContributions/discover-vs-trust/README.md):
    vietinis `server.json` tikrinimas, pagal etapą pažymėti Beta plėtiniai ir
    Skills pasirenkamasis kursas, kuriame lyginamas patikimas įgūdis su pakeistu.
  - [Migruoti lapkričio mėnesio partnerį](./03-GettingStarted/20-migrate-legacy-peer/README.md):
    senieji ir naujieji sekimo įrašai, nesėkmė tyliai pereinant prie senesnės versijos ir migravimo kortelė
    kiekvienai kalbai. Python, TypeScript, C#, Rust ir Java sprendimai naudoja tuos pačius užfiksuotus partnerius su savo SDK ir kiekvienas įrodo, kad leidimo
    klaida niekada nepasirenka senesnės versijos.
    Dviejų realių replikų
  - [ir](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md)
    įrankių projektavimas [Išplėstos esamos pamokos:](./08-BestPractices/tool-design/README.md).
- 3.18 pamokoje pridėtas sutikimo srautas su URL režimu.
  - 3.19 pamokoje pridėta programos lygmens deduplikacija ir perdavimo įrašymo priemonė.
  - 5.4 pamokoje dabar pirmiausia aptariami aiškūs argumentai, išteklių URI ir autorizavimas.
  - 5.6 pamoka pervadinta į „Tiesiogiai iškviesti modelį“.
  - 3.2 ir 3.13 pamokų gyvavimo ciklo sakiniuose nebeteigiama, kad pirmoji
  - užklausa visada yra tokia pati.
    Java kalba perkelta pamoka apie būsenos neturintį branduolį, o į Java perkelta kelių užklausų ir atsakymų ciklo
- pamoka. Dabar visos penkios kalbos pakartoja tą patį perdavimo įrašą
  pavyzdžio CI aplinkoje.
  Nustatyta, kad TypeScript SDK 2.4.0
- nustoja tikrinti protokolo `serveStdio` versiją po pirmosios modernios užklausos. TypeScript būsenos neturinčio branduolio pavyzdyje
  pridėtas pažymėtas kiekvienos užklausos tikrinimas, kuris grąžina
  , o `-32022`TypeScript migravimo kortelėje
  [paaiškinama kodėl.](./03-GettingStarted/20-migrate-legacy-peer/cards/typescript.md)
  Atnaujinti C
- pavyzdžiai ir testai iš# 2.4.0 į 2.4.1. `ModelContextProtocol` Pridėta upstream atitikties darbo eiga, prisegta prie
- . Ji paleidžia 3.17 pamokos
  `@modelcontextprotocol/conformance@0.2.0-alpha.12`serverį pagal užfiksuotą žinomų nesėkmių bazinę liniją, reikalauja, kad bandomasis
  serveris išlaikytų visus privalomus scenarijus, ir kad tyčia sugadintas
  serveris nepraeitų versijos patikrinimų.
  Atnaujinta
- : 00–12 apimtis, datuota SDK matrica ir `AGENTS.md`skirtumas tarp Inspector, paketų atkūrimo ir atitikties rezultatų.
  Pridėtos TypeScript versijos
- podėlio talpyklos laboratorijos
  [ir](./04-PracticalImplementation/caching/typescript/README.md),
  šliuzo politikos laboratorijos [bei pagrindinės](./05-AdvancedTopics/mcp-gateway-policy/README.md),
  įmonių autentifikavimo pasirenkamojo kurso
  [sutarties. Kiekviena vykdoma pavyzdžio CI aplinkoje.](./05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/README.md).
  Pridėti įrašyti sekimo duomenys
- realaus laiko srautiniam perdavimui [ir](./05-AdvancedTopics/mcp-realtimestreaming/README.md)
  patikimumo papildomoms priemonėms [„paklausti dar kartą vėliau“, „pranešti, kai pasikeis katalogas“ ir „pranešti, kaip vyksta ši](./08-BestPractices/reliability-sidecars/README.md):
  užklausa“ – greta, su po vieną nesėkmės sekimo įrašą kiekvienam variantui.
  Pridėta
- galimybių matrica [kurioje kiekvienai kalbos langelio reikšmei nurodomi įrodymai arba priežastis, kodėl ji NEPATVIRTINTA.](./03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md)
  Pridėti prenumeratų ir podėlio talpyklos laboratoriniai darbai

### Pridėta

- 3.19 pamoka [į](./03-GettingStarted/19-subscriptions/README.md) Python:
  srautas su išteklių filtru, `subscriptions/listen` patvirtintas filtras ir prenumeratos ID, podėlio talpyklos išvalymas tvarkingai išjungus serverį
  ir pakartotinis klausymasis su duomenų gavimu iš naujo, nes praleisti `ResourceUpdated`,
  įvykiai neatkuriami. CI vykdomi aštuoni SDK testai, įskaitant netikėtą transporto
  EOF, naują ryšį, pasenusios podėlio talpyklos suderinimą ir atkūrimo būsenos atnaujinimus.
  Pridėta
- podėlio talpyklos laboratorija [į](./04-PracticalImplementation/caching/README.md) 4 modulį:
  ir `ttlMs` užuominos, `cacheScope` podėlio talpyklos `use`/`refresh`/`bypass` režimai, pasenusio žymeklio išvalymas ir skaidytos bendrinamos saugyklos. Privačios podėlio talpyklos
  skaidiniuose yra patvirtinti kredencialai ir veiksmingas autorizavimo
  kontekstas, ne vien naudotojo ID. Regresijos testai apima sumažintas prieigos apimtis, žetonų kaitą,
  politikos pakeitimus ir to paties subjekto nuomininko pakeitimus.
  Pataisytas Inspector pranešimų žurnalas
- : pavyzdyje pirmiausia atliekamas aptikimas, o ne privalomas (paslaugų derinimas
  , taip pat kliento pamokos)ir aptikimo pastabos, `ping` saugumo pamokos
  reikalavimai ir OAuth sustiprinimo punktai, taip pat `_meta` 2026-07-28 vadovo prenumeratos atkūrimo formuluotė ir plėtinių etapai.
  Geroji praktika dabar nurodo
  Tasks plėtinio rezultatų tipą. `task` Perduoti segmentuotas užklausas per naująjį šliuzą

### Pataisyta 3.17 pamoka: TypeScript šliuzas grąžindavo HTTP 500, kai gaudavo tinkamas segmentuotas

- užklausas. Prieš persiunčiant buferizuotą turinį pašalinta gaunama transfer-encoding antraštė.
  Replikų tarpusavio testai dabar siunčia segmentuotas užklausas tiesiai
  per kiekvienos kalbos šliuzą, nenaudodami testų įrašymo priemonės.
  Pataisyti naujų pavyzdžių procesus paleidžianti priklausomybė

### Prisegta abiejų naujų TypeScript pavyzdžių pereinamoji

- priklausomybė prie `cross-spawn` patikrinto upstream 7.1.0 versijos įrašo, kaip ir esamuose pavyzdžiuose.
  Taip ištaisomas
  Windows paketinio failo komandų įterpimas [ir](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
  Windows argumentų įterpimas [nekeičiant MCP SDK versijų prisegimų.](https://github.com/advisories/GHSA-m6qr-m48x-3xhh)
  Pridėti kelių užklausų ir atsakymų ciklo täpsinimo pavyzdžiai

### Pridėta

- 3.18 pamoka [į](./03-GettingStarted/18-multi-round-trip/README.md) Python, TypeScript ir C
  : nejautrios informacijos stiliaus pasirinkimas su aiškiais naudotojo#sprendimais, apsaugota būsena, naujais bandymo ID ir tiksliu būsenos aido patikrinimu.
  Pridėti galimybių, priėmimo
- atsisakymo/atšaukimo, netaisyklingos įvesties, klastojimo, galiojimo pabaigos,/skambintojo
  argumentų susiejimo ir pakartojimo patikrinimai, atliekami su tikrais SDK serveriais ir/klientais. Peržiūra yra tik skaitoma; būsenos apsauga neužtikrina vienkartinio naudojimo.
  Nuorodos į naujas täpsinimo ir aiškaus konteksto pamokas įtrauktos į
- Sampling pakeitimo pastabą
  [Tiesioginio teikėjo pavyzdžiai tebėra rekomenduojamas generavimo pakaitalas.](./03-GettingStarted/14-sampling/README.md).
  Pridėti modernūs būsenos neturintys pavyzdžiai

### Pridėta

- 3.17 pamoka [į Python,](./03-GettingStarted/17-stateless-core/README.md) TypeScript ir C
  : tikras aptikimas, nepriklausomi užklausos metaduomenys, aiškiai#su skambintoju susietos krepšelio nuorodos, leidžiamų dokumentų sąrašas ir du SDK klausytojai
  už apvalaus ciklo šliuzo.
  Pridėti perdavimo ir SDK kliento testai, tikrinantys tęsimą kitoje replikoje, nuosavybę,
- antraščių nuoseklumą, versijos klaidas ir privačios podėlio talpyklos užuominas. Pavyzdyje naudojamos
  loopback mokomosios tapatybės ir proceso viduje bendrinama saugykla, o ne gamybinis
  autentifikavimas ar paskirstytasis saugojimas.
  Pataisytos pažeidžiamos dotenv priklausomybės

### Atnaujinti Python modelio kliento ir apribotos autentifikacijos sprendimai iš

- į
  `python-dotenv==1.2.1` , pirmąją pataisytą versiją, skirtą `1.2.2`CVE-2026-28684
  [Rekomendacija susijusi su simbolinių nuorodų sekimu](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
  perrašant; šie `.env` pavyzdžiai įkelia aplinkos failus, o ne kviečia paveiktas įrašymo API.
  Kiti du dotenv įspėjimai buvo susiję su 3.14 pamokos aprašais, ištrintais
- pašalinimo pakeitime. Dabar GitHub praneša, kad įspėjimai 1602
  1603 ištaisyti po pašalinimų/įtraukimo į numatytąją šaką; jie nebuvo atmesti rankiniu būdu.
  Pašalinti negaliojantys atskiri MCP pavyzdžiai

### Pašalintas atskirai likęs Rust kliento sąrašas: jo senasis gyvavimo ciklas ir neegzistuojantis

- gretimas kelias pakeisti vykdomu
  moderniu Rust klientu
  [Pašalintas 3.14 pamokos atskiras Sampling kodas, produkto užduotis ir](./03-GettingStarted/02-client/solution/rust/README.md).
- dubliuojamas tiesioginio teikėjo palyginimas. Sampling tebėra pasenęs net
  MRTR aplinkoje;
  kas jį pakeitė [yra nuorodos į tiesioginio teikėjo klientus, tiesioginį generavimą ir dabartinį täpsinimą.](./03-GettingStarted/14-sampling/README.md)
  Pateiktos nuorodos į tiesioginio teikėjo klientus, tiesioginį generavimą ir dabartinį elicitation.
- Atnaujinta navigacija ir pavyzdžių rinkinio sudėtis. Tęstinumo vientisumas,
  galiojimo pabaiga, užklausos/kvietėjo susiejimo ir pakartojimo patikros lieka tik iškvietimo funkcijai skirtame testiniame rinkinyje; pasenusio Sampling turinio nereikia.
  Išsaugota
- Išsaugota [„kas pasikeitė“ pamoka](./01-CoreConcepts/mcp-2026-07-28.md),
  5 modulio aiškaus konteksto ir tiesioginio generavimo pamokos bei toliau pateikti istoriniai
  įrašai. SDK versijos nepasikeitė ir naujų mokymo programos pavyzdžių nepridėta.
- Vertimo failai nebuvo redaguoti. Tikslūs pašalinimai, pakeistos nuorodos,
  tikrinimo apribojimai ir šaltiniai, iš kurių atkuriamas turinys, nurodyti
  [migravimo žurnale](./working/mcp-2026-07-28-migration.md#removal-ledger).

### MCP 2026-07-28 pavyzdžių migravimo auditas

Atlikus kiekvieno pavyzdžio auditą pagal [MCP specifikaciją 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)
nustatyta, kad saugykloje jau naudojami tiksliniai SDK, todėl migracija nedidelė. Visas
inventorius ir rezultatai pateikti
[darbiniame faile/mcp-2026-07-28-migration.md](./working/mcp-2026-07-28-migration.md).

- **Duomenų bazių laboratorijos serveris (`11-MCPServerHandsOnLabs/solution`)** nebenaudoja
  pasenusios SDK protokolo žurnalų funkcijos. Ataskaitų įrankis per Python
  modulį į stderr įrašo nuasmenintą eilučių skaičių, nes 2026-07-28 specifikacijoje Logging `logging` galimybė yra pasenusi. Vielinio protokolo testai ir laboratorijos tekstas anglų kalba
  atnaujinti, kad tai atspindėtų, o testų rinkinys dabar praeina, kai pasenusių funkcijų
  įspėjimai laikomi klaidomis.
  Įspėjimai laikomi klaidomis.
- **TypeScript stdio serverio (`03-GettingStarted/05-stdio-server/solution/typescript`)**
  paketo apraše dabar nurodoma 2026-07-28 specifikacija, o ne 2025-11-25.
  Kode jau naudotas šiuolaikinis `serveStdio` įėjimo taškas.
- SDK versijos nepasikeitė; esamos fiksuotos versijos jau atitinka dabartinius tikslus.

## 2026 m. gruodžio 3 d.

Šios dienos įrašai pateikti nuo naujausio iki seniausio.

### Microsoft Foundry Toolbox aprėpties (1–3 etapai)

Sujungta 2026 m. gruodžio 3 d. trimis nuosekliai sudėtais PR:
[#1335](https://github.com/microsoft/mcp-for-beginners/pull/1335) (1 etapas),
[#1336](https://github.com/microsoft/mcp-for-beginners/pull/1336) (2 etapas) ir
[#1337](https://github.com/microsoft/mcp-for-beginners/pull/1337) (3 etapas),
kiekvienas paremtas ankstesniuoju.

- **Paaiškinti Foundry Toolkit, Toolbox ir MCP tilto skirtumai** 3.7 pamokoje ir
  5.13 pamokoje. Pridėti tarpusavyje susieti Foundry Toolkit, Foundry
  Toolbox ir MCP tilto žodyno įrašai, todėl žodyne dabar yra
  [45 terminai](./00-Introduction/glossary.md) 45 terminai (#1335).
- **Pridėta pasirenkama 3.16 pamoka,
  [Kas yra Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md)**,
  pažymėta *Pasirenkama – reikalinga debesija*. Joje MCP
  Inspector ir Python klientu išvardijami įrankių rinkinio įrankiai, paaiškinama, kad `require_approval=always`
  neblokuoja iškvietimo galiniame taške, ir pateikiami išvalymo veiksmai. Neprisijungus atliekami
  testai pateikti `03-GettingStarted/tests/python/test_toolbox.py`; tiesioginiai bandymai
  su tikru įrankių rinkiniu nebuvo atlikti (#1336).
- **Pridėta pasirenkama 5.18 pamoka,
  [Priglobtas agentas su Foundry Toolbox](./05-AdvancedTopics/mcp-foundry-toolbox/README.md)**,
  pažymėta *Pasirenkama – reikalinga debesija*, pateikiami tik Python ir .NET pavyzdžiai. Prieš naudodamas bet kurį įrankį, kuriam reikia patvirtinimo,
  kvietėjas paklausia naudotojo ir atsisako, jei niekas negali atsakyti. Pamokoje taip pat aptariamas versijų fiksavimas, įrankių paieška ir
  prisijungimas naudotojo vardu, „Preview“ funkcijos pažymėtos, taip pat pateikiami
  išvalymo veiksmai. CI vykdomi patvirtinimo testai be interneto ryšio
  „pytest“, skirtu Python, ir („pytest“, skirtu Python, ir
  .NET bandomąja programa); tiesioginiai bandymai su tikru įrankių rinkiniu nebuvo atlikti
  (#1337).
- **Abi pamokos įtrauktos kaip *Pasirenkama – reikalinga debesija*** pagrindiniame README faile,
  mokymosi vadove ir 03 bei 05 modulių pamokų sąrašuose. Kiekviename įraše
  nurodyta, kad pamokai reikia mokamų (Azure išteklių). Pavyzdžių tikrinimo registras
  (`.github/samples.json`) dabar apima 3.16 pamokos Python pavyzdį ir
  5.18 pamokos .NET projektus, o „Dependabot“ tikrina „NuGet“ paketus
  `05-AdvancedTopics`.
- **Pagrindinės šakos tikrinimas:** Ties `main` komitavimo `8c13e61`tašku
  [Pavyzdžių tikrinimo vykdymas](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199705659)
  sėkmingai užbaigė visas 31 užduotį (vieną pasirinkimo užduotį ir 30 pavyzdžių projektų užduočių). Į jas
  įtraukti 03 modulio Python testai, apimantys 3.16 pamoką, bei 5.18 pamokos
  Python ir .NET užduotys. „CodeQL“
  [vykdymas](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199704093)
  sėkmingai atliko visas šešias kalbų analizes. Dviejų ankstesnių sujungimo
  komitavimų pavyzdžių tikrinimo vykdymai buvo atšaukti, nes darbo eiga atšaukia vykdomą užduotį
  gavusi naujesnį pakeitimą. Pavyzdžių testai vykdomi neprisijungus; nė viename nebuvo naudojamas tiesioginis
  įrankių rinkinys, Azure ištekliai ar įdiegtas modelis.
- Toolbox suderinamumas su MCP `2026-07-28` šiame
  kurse nebuvo išbandytas. Stebėjimo problema,
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334), buvo
  uždaryta, pažymėjus, kad suderinamumo tikrinimas bus tęsiamas kartu su Toolbox
  komanda. Suderinamumo bandymų rezultatų čia nepateikta.
- Pakeitus šaltinio tekstą anglų kalba, reikia automatiškai iš naujo versti, įskaitant naują
  pamoką ir pavyzdžių README failus. Sugeneruoti vertimai ir išversti vaizdai
  nebuvo redaguoti.

### Pradedančiųjų mokymosi kelias ir dabartinė padėtis

Sujungta PR [#1318](https://github.com/microsoft/mcp-for-beginners/pull/1318)
iki [#1332](https://github.com/microsoft/mcp-for-beginners/pull/1332)kiekvienai sričiai skirtu atskiru PR. Daugiausia keista dokumentacija, tačiau keturiuose PR taip pat
buvo pakeistas kodas, užrašinės arba testai
(išvardyti toliau) ((išvardyti toliau)).

- **Pagrindinis README failas pertvarkytas** taip, kad jame būtų greitoji pradžia, mokymosi tikslai, penkių etapų
  mokymosi kelias, lygio ir trukmės įverčiai bei būtinos pradinės žinios.
  Prižiūrėtojų būsenos informacija perkelta iš mokiniams skirto teksto į šį
  pakeitimų žurnalą ir [taisymo ataskaitą](./REMEDIATION_REPORT.md).
- **Pridėtas 42 pagrindinių terminų žodynas** su 42 pagrindiniais terminais
  [`00-Introduction/glossary.md`](./00-Introduction/glossary.md) ir atnaujintas
  mokymosi vadovas [mokymosi vadovas](./study_guide.md) mokymosi keliais, įskaitant
  greitąjį kelią (00, 01, 03.01, 03.02, 03.13, tada 02) su laiko įverčiais.
- **Peržiūrėta visų 13 modulių medžiaga (00-12)** pritaikant ją pradedantiesiems ir aiškiau apibrėžiant tikslus,
  būtinas žinias ir tolesnius veiksmus. Kiekviename modulio PR išvardyti pakeisti šaltiniai
  anglų kalba.
- **Kartu su pamokomis pakeistas kodas ir testai:**
  - Visų penkių kalbų LLM klientų sprendimuose modelio pasiūlytiems įrankių iškvietimams dabar reikia patvirtinimo, o MCP Apps pamokoje valdikliai žymimi
    Visų penkių kalbų LLM klientų sprendimuose modelio pasiūlytiems įrankių iškvietimams dabar reikia patvirtinimo, o MCP Apps pamokoje valdikliai žymimi
    (#1332).
  - Paprasto autentifikavimo TypeScript sprendime prieigos raktų failai tvarkomi atskirame
    modulyje, o prieigos raktai testuojami (#1332).
  - Pridėtas Python skaičiuotuvo testas
    (`03-GettingStarted/samples/python/test_calculator.py`, #1325) ir
    duomenų bazių laboratorijos dokumento testas
    (`11-MCPServerHandsOnLabs/solution/tests/test_documents.py`, #1329).
  - Peržiūrėtos dvi 05 modulio užrašinės (#1323) ir atnaujintas pavyzdžių tikrinimo
    registras (`.github/samples.json`) bei jo testai (#1332).
- **Pagrindinės šakos tikrinimas:** Ties `main` komitavimo `5fea3b7`tašku
  [Pavyzdžių tikrinimo vykdymas](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840)
  sėkmingai užbaigė visas 29 užduotis (vieną pasirinkimo užduotį ir 28 pavyzdžių projektų užduotis), o
  [„CodeQL“ vykdymas](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357)
  sėkmingai atliko visas šešias kalbų analizes. Šie skaičiai apima tik tas darbo eigas.
  Jie neįrodo, kad veikia kiekvienas pamokos kodo fragmentas, ir neapima tiesioginių
  paslaugų teikėjų, grafinių įrankių ar pagalbinių technologijų, „Windows“ prieigos rakto failų
  privatumo ar bet kokio saugos įspėjimo uždarymo.
- Pakeitus šaltinio tekstą anglų kalba, reikia jį automatiškai iš naujo versti. Nuo gruodžio 2 d. vertimo pakeitimai
  nebuvo sujungti, todėl išverstos kopijos gali neatitikti šių
  atnaujinimų. Sugeneruoti vertimai ir išversti vaizdai nebuvo redaguoti.

### MCP 2026-07-28 migracija, CI aprėptis ir priklausomybių naujinimai

Sujungta 2026 m. gruodžio 3 d. PR
[#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) iki
[#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302).

- **Pirmiausia perkelti 00–12 modulių pirmosios šalies pamokų ir pavyzdžių** pavyzdžiai į MCP
  `2026-07-28`: būsenos neturinčios užklausos, `server/discover`, užklausos metaduomenys,
  `resultType`, atnaujintos autorizavimo ir saugos gairės. Modulių
  PR: [#1293](https://github.com/microsoft/mcp-for-beginners/pull/1293) (00),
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
  [#1283](https://github.com/microsoft/mcp-for-beginners/pull/1283) (11), ir
  [#1288](https://github.com/microsoft/mcp-for-beginners/pull/1288) (12).
- **Pasenę arba nepalaikomi pavyzdžiai pakeisti** (išgalvotas API, senos
  atsarginės ryšio priemonės bei nepagrįsti statistikos ir atitikties teiginiai) pakeisti
  vykdomais, šiuolaikiniais pavyzdžiais.
- **Sujungti moduliams skirti priklausomybių naujinimai** 02, 03, 04 ir
  10 ([#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278),
  [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279),
  [#1282](https://github.com/microsoft/mcp-for-beginners/pull/1282), taip pat
  [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277)). 04 modulio
  visavertė migracija, atlikta #1301 PR, pakeičia minimalų #1282 PR naujinimą.
- **Pridėta pavyzdžių tikrinimo ir naujinimų aprėptis** PR
  [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281): pavyzdžių registras, pagal kelius filtruojamas natyvus tikrinimas, manifestų paieška ir
  „Dependabot“ aprėptis. Taip pat pridėta
  taisymo ataskaita [taisymo ataskaita](./REMEDIATION_REPORT.md).
  Trūkstamos komandos, nenuliniai išėjimo kodai ir nerasti testai sukelia klaidą, o ne
  yra praleidžiami.
- **Sujungti istorinių dokumentų naujinimai** PR
  [PR #1280](https://github.com/microsoft/mcp-for-beginners/pull/1280).
- **Sujungti įprasti priklausomybių naujinimai:** `@modelcontextprotocol/node` 2.1.0 versija
  CIMD/DCR autentifikavimo pavyzdyje (#1304), „Spring Boot starter parent“ 4.2.0 (#1313),
  ir „pydantic“, „httpx“ bei „python-dotenv“ (#1314– #1317).
- Sujungti pataisymai neįrodo, kad „GitHub“ saugos įspėjimai uždaryti.
  Prižiūrėtojai, turėdami prieigą prie skirtuko „Security“, turėtų patikrinti įspėjimų būsenas, slaptųjų duomenų skenavimą ir galiojančius
  „CodeQL“ nustatymus. Išsami informacija nepateikiama šiame viešame
  faile.

### Istorinė atskaitos padėtis ir taisymų navigacija

- Pažymėta [audito ataskaita](./AUDIT_REPORT.md) kaip istorinė gruodžio 2 d.
  atskaitos padėtis, neperrašant pradinių skaičių ar pavyzdžių rezultatų.
- Pateikta nuoroda į [taisymo ataskaitą](./REMEDIATION_REPORT.md) apie vėlesnius
  pakeitimus, dabartinę tikrinimo aprėptį ir likusias kliūtis. Šis
  susijęs dokumentas sujungtas
  [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281).
- Pagrindiniame README faile ir mokymosi vadove paaiškinti pagrindinio kompiuterio, kliento, serverio ir modelio vaidmenys.
  Vien SDK versijos neatspindi atitikties.
- Užfiksuota gruodžio 3 d. pradžioje gauta puslapiuojama „Dependabot“ įspėjimų momentinė kopija (185
  grąžinti įrašai, iš kurių vienas jau buvo ištaisytas) kaip istorinė, o ne dabartinė
  įspėjimų būsena. Atviros pataisos nereiškia, kad jos pritaikytos veikiančioje sistemoje; nepasiekiamos slaptųjų duomenų skenavimo
  ir saugos nuostatos lieka nepatikrintos.

## 2026 m. gruodžio 2 d.

### Tikrinimo auditas ir protokolo paaiškinimai

- Pridėta datuota [audito ataskaita](./AUDIT_REPORT.md) su oficialiais šaltiniais pagrįsta
  atskaitos padėtimi, pavyzdžių inventoriumi, stebėtais komandų rezultatais, aprėpties spragomis ir
  prioritetiniais tolesniais darbais. Tai dalinis auditas, o ne saugumo patvirtinimas
  arba teiginys, kad veikia kiekvienas pavyzdys.
- Pataisytas `2026-07-28` MRTR pavyzdys, privalomi rezultatų ir talpyklos laukai,
  transporto pašalinimai, aptikimo reikalavimai ir autorizavimo atsakymo išdavėjo
  patikros. Paaiškinta atkartojamos būsenos vientisumo apsauga ir kvietėjo susiejimas.
- Atskirti sąmoningai palikti senieji SDK pavyzdžiai nuo dabartinio SDK
  prieinamumo ir pataisytos mokymosi vadovo „Tasks“ bei SSE žymos.
- Parengti atskiri modulio apimties priklausomybių ir skaičiuotuvo pataisymai; jų
  patikros ir sujungimo būsena užfiksuotos audito ataskaitoje, o vėlesnės
  migracijos atveju – [taisymo ataskaitoje](./REMEDIATION_REPORT.md).
- Taip pat gruodžio 2 d. sujungta: Python klientas dabar seka įrankių katalogo
  puslapiavimą ([#1270](https://github.com/microsoft/mcp-for-beginners/pull/1270)),
  pataisytos neveikiančios advanced-security išteklių nuorodos
  ([#1271](https://github.com/microsoft/mcp-for-beginners/pull/1271)), Python
  pavyzdžiai suderinti su palaikomomis MCP SDK versijomis
  ([#1272](https://github.com/microsoft/mcp-for-beginners/pull/1272)), o
  įprasti priklausomybių atnaujinimai įtraukti (#1257– #1269 ir #1273–
  #1276).
- Angliško šaltinio pakeitimus reikia automatiškai išversti iš naujo. Sugeneruoti vertimai
  ir išversti vaizdai nebuvo redaguojami.

## 2026 m. rugsėjo 9 d.

### MCP 2026-07-28 galutinės specifikacijos suderinimas

Atnaujinta anglų kalbos mokymo medžiaga: leidimo kandidato ir `2025-11-25`
bazinės rekomendacijos pakeistos galutinės MCP `2026-07-28` specifikacijos gairėmis.

- **Atnaujintos**: dabartinės versijos nuorodos, specifikacijos nuorodos, nuorodos dėl būsenos neturinčių
  užklausų, `server/discover`„Streamable HTTP“ antraštės ir „Tasks“
  plėtinio gyvavimo ciklas 38 anglų kalbos dokumentacijos failuose.
- **Pataisyta**: „Elicitation“ dabar naudoja `elicitation/create`, „Sampling“ naudoja
  `sampling/createMessage`, o `InputRequiredResult.resultType` naudoja
  `"input_required"`.
- **Pakeista**: netiksli „Root Context“ pokalbio būsenos pamoka į
  protokolą atitinkančią „Roots“ pamoką, kurioje aptariamos informacinės failų sistemos užuominos,
  dabartinis kelių užklausų ir atsakymų ciklų procesas, saugumo ribos ir migravimo parinktys.
- **Patikslinta**: „Roots“, „Sampling“, „Logging“ ir „Dynamic Client Registration“ yra
  nebenaudojami `2026-07-28`, nurodytos rekomenduojamos alternatyvos ir ankstyviausia
  pašalinimo data.
- **Pažymėta**: Pavyzdžiai, kurie vis dar priklauso nuo MCP `2025-11-25`, HTTP+SSE,
  inicijavimo veiksmų sekų ar protokolo seansų, išsaugoti kaip pasenusio suderinamumo
  pavyzdžiai, o ne pateikiami kaip dabartiniai įgyvendinimai.
- **Saugumo gairės**: Atskirieji saugumo vadovai atnaujinti, kad juose būtų naudojama
  kiekvienos užklausos autorizacija ir aiškios programos būsenos nuorodos, o ne
  pašalinti protokolo seansų ID. „Client ID Metadata Documents“ dabar yra
  rekomenduojamas registravimo būdas, o DCR aprašytas tik kaip suderinamumo sprendimas.
- **Papildoma medžiaga**: Atnaujinti mokymosi vadovas, bendradarbių kontrolinis sąrašas,
  „Publora“ atvejo analizė ir APIM atvejo analizė. APIM instrukcijose dabar rekomenduojamas
  dabartinis „Streamable HTTP“ `/mcp` galinis taškas, o ne nebenaudojamas `/sse`.
- **Nuolatinės nuorodos**: Anglų kalbos šaltinio Markdown failuose pasenusios ir juodraštinės specifikacijų URL nuorodos pakeistos
  versijuotomis `2026-07-28` nuorodomis, išsaugant aiškias
  nuorodas į senesnes versijas, kai pavyzdys vis dar susietas su senesniais įrankiais.
- **Stabilūs failų pavadinimai**: Galutinės specifikacijos vadovas ir du saugumo vadovai pervadinti, pašalinant leidimo kandidato ir metų priesagas, tada atnaujintos visos anglų kalbos
  hipersaitai į stabilius kelius.
  Nuorodos į stabilius kelius.
- **Naujas autorizacijos pavyzdys**: Pridėtas patikrintas
  [TypeScript MCP `2026-07-28` išteklių serveris,](./02-Security/samples/cimd-dcr-auth/README.md)
  kuris palygina rekomenduojamus „Client ID Metadata Documents“ su nebenaudojama „Dynamic
  Client Registration“ atsargine parinktimi. Pavyzdyje yra RFC 9728 aptikimas, JWKS
  tikrinimas, kiekvieno įrankio aprėptys, dvylika testų ir „Auth0“ konfigūravimo instrukcija.
- **Vertimo apimtis**: Redaguoti tik angliški šaltinio failai; sugeneruoti
  vertimai ir išversti vaizdai nepakeisti, nes jie verčiami automatiškai.

## 2026 m. liepos 29 d.

### Naujas 08 modulio priedas: patikimumo šalutiniai komponentai ir saugūs pakartotiniai bandymai

Pridėta nuo konkretaus tiekėjo nepriklausoma papildoma pamoka MCP įrankiams, kurie sukelia realaus pasaulio
pasekmes, suderinta su galutine `2026-07-28` specifikacija.

- **Nauja**: Papildomoje pamokoje apie [patikimumo šalutinius komponentus][reliability-sidecar]
  naudojama viena pagalbos užklausos istorija, dvi „Mermaid“ diagramos ir pakartotinio bandymo sprendimų
  seka, kurioje aiškinami stabilūs operacijų raktai, atominis pasikartojančių užklausų priėmimas,
  sutikrinimas, įrodymai ir „Tasks“ plėtinio ribos.
- **Naujas**: standartinės Python bibliotekos ir SQLite gedimų imitavimo pratimas
  atskirai naudoja operacijų ir užklausų saugyklas, kad parodytų, kaip prarandamas atsakymas
  po išorinio veiksmo patvirtinimo. Šeši deterministiniai testai apima naivų
  dubliavimą, apsaugotą atkūrimą po paleidimo iš naujo, turinio konfliktus, talpykloje saugomus rezultatus,
  aktyvias pretenzijas ir pasikartojančių užklausų priėmimą vienu metu.
- **Atnaujinta**: 08 modulis dabar pateikia nuorodą į papildomą pamoką, nurodo
  galutinį `2026-07-28` būsenos neturinčių užklausų modelį, atskiria „OpenTelemetry“
  stebimumą nuo nebenaudojamos MCP registravimo funkcijos ir apriboja bendrąjį
  pakartotinio bandymo pavyzdį tik skaitymo operacijoms.
- **Pasirinktinai**: Pamokoje jos perkeliamas koncepcijas susiejamos su viena pažymėta bendruomenės
  implementacija, tačiau priglobta paslauga ar tinklo iškvietimas nėra pratimo
  dalis.

[reliability-sidecar]: ./08-BestPractices/reliability-sidecars/README.md

## 2026 m. liepos 2 d.

### Nauja pamoka: 2026-07-28 MCP specifikacijos leidimo kandidatas

Pridėta būsimojo `2026-07-28` MCP specifikacijos leidimo kandidato (apžvalga, paskelbta 2026 m. gegužės 21 d.; galutinė versija numatyta 2026 m. liepos 28 d.), apibendrinta iš [oficialaus pranešimo tinklaraščio įrašo](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/). Mokymo programos bazinė versija lieka **MCP Specification 2025-11-25** iki naujos versijos išleidimo, todėl ši medžiaga pateikiama kaip į ateitį orientuotos gairės, o ne esamų pamokų perrašymas.

- **Nauja**: [01-CoreConcepts/mcp-2026-07-28.md](./01-CoreConcepts/mcp-2026-07-28.md) — išsami pamoka apie būsenos neturintį protokolo branduolį (pašalinimą `initialize` ir `Mcp-Session-Id`), naujas `Mcp-Method`/`Mcp-Name` maršrutizavimo antraštes, `ttlMs`/`cacheScope` spartinančiosios talpyklos metaduomenis, W3C Trace Context antraštėje `_meta`, oficialią „Extensions“ sistemą, (MCP Apps ir naują „Tasks“ plėtinį), šešis autorizacijos stiprinimo SEP, „Roots“ funkcijos nebenaudojimą,/„Sampling“ ir/„Logging“ nebenaudojimą bei perėjimą prie visapusiško JSON Schema 2020-12 naudojimo įrankių schemoms.
- **Atnaujinta** įtraukiant į ateitį orientuotas nuorodas į naują pamoką:
  - [01-CoreConcepts/README.md](./01-CoreConcepts/README.md): protokolo versijos pastaba, „Sampling“/„Roots“/„Logging“/„Tasks“ skyriai ir skiltis „Kas toliau“
  - [02-Security/README.md](./02-Security/README.md): autorizacijos stiprinimo pastaba
  - [03-GettingStarted/06-http-streaming/README.md](./03-GettingStarted/06-http-streaming/README.md): pastaba apie būsenos neturintį transportą
  - [03-GettingStarted/14-sampling/README.md](./03-GettingStarted/14-sampling/README.md): pastaba apie „Sampling“ nebenaudojimą
  - [05-AdvancedTopics/mcp-protocol-features/README.md](./05-AdvancedTopics/mcp-protocol-features/README.md): pastaba apie „Logging“ nebenaudojimą ir „Tasks“ plėtinį
  - [05-AdvancedTopics/mcp-transport/README.md](./05-AdvancedTopics/mcp-transport/README.md): būsenos neturinčio/seanso maršrutizavimo pastaba
  - [README.md](./README.md): pastaba „Žvilgsnis į ateitį“ specifikacijos skiltyje ir naujas `1.1` įrašas mokymo programos modulių lentelėje
  - [study_guide.md](./study_guide.md): į ateitį orientuotas punktas pagrindinių koncepcijų apžvalgoje ir datuota papildoma pastaba
  - [03-GettingStarted/11-simple-auth/README.md](./03-GettingStarted/11-simple-auth/README.md): pastaba apie `mcp-session-id` transporto žemėlapį prieš būsenos neturintį užklausų modelį
  - [05-AdvancedTopics/README.md](./05-AdvancedTopics/README.md): modulio apžvalgos pastaba apie „Root Contexts“/„Sampling“ nebenaudojimą ir „Tasks“ plėtinį
  - [05-AdvancedTopics/mcp-security/README.md](./05-AdvancedTopics/mcp-security/README.md): autorizacijos stiprinimo pastaba

## 2026 m. birželio 24 d.

### Nauja pamoka: MCP naudojimas „Copilot“ programoje

- [Įrankių skiltis](./12-tooling/README.md) Pridėta įrankių skiltis.
- [MCP „Copilot“ programoje](./12-tooling/01-copilot-app/README.md)

## 2026 m. birželio 16 d.

### MCP specifikacijos suderinimas ir pavyzdžių patikra

Mokymo programa patikrinta pagal dabartinę **MCP Specification 2025-11-25** ir naujausius oficialius SDK, tada pataisytos likusios pasenusios specifikacijų nuorodos ir patvirtinta, kad pagrindiniai pavyzdžiai vis dar sukuriami ir veikia.

#### Specifikacijos versijų pataisymai (2025-06-18 / 2025-03-26 → 2025-11-25)

Atnaujintas angliškas turinys, kuriame vis dar buvo teigiama, kad senesnė specifikacijos versija yra *dabartinis/naujausias* standartas, o nuorodos nukreiptos į kanoninius `modelcontextprotocol.io` specifikacijų kelius:
- **05-AdvancedTopics/mcp-security/README.md**: Atnaujinta reklamjuostė „Dabartinis standartas“, įžanga, pagrindinių saugumo principų antraštė, privalomų reikalavimų antraštė, „Microsoft Entra ID“ skiltis, nuorodos į skiltį „Nuorodos ir ištekliai“ ir baigiamasis saugumo pranešimas (8 nuorodos) į 2025-11-25
- **05-AdvancedTopics/mcp-transport/README.md**: Atnaujinta nuoroda į specifikaciją skiltyje „Papildomi ištekliai“ ir reklamjuostė „Dabartinis standartas“ į 2025-11-25
- **05-AdvancedTopics/mcp-realtimesearch/README.md**: Pasenusi nuoroda į `2025-03-26` security-and-trust pakeista nuoroda į dabartinį 2025-11-25 saugumo geriausios praktikos puslapį
- **03-GettingStarted/14-sampling/README.md**: Oficialios „Sampling“ dokumentacijos nuoroda atnaujinta į 2025-11-25
- **03-GettingStarted/05-stdio-server/README.md**: Dabarties laiku išreikšta nuoroda į „dabartinę MCP specifikaciją“ ir nuoroda į specifikaciją skiltyje „Papildomi ištekliai“ atnaujintos į 2025-11-25 (istorinės pastabos apie SSE nebenaudojimą paliktos nepakeistos dėl tikslumo)

#### Pavyzdžių patikra pagal dabartinius SDK

- **TypeScript (03-GettingStarted/01-first-server/solution/typescript)**: `npm install` išspręsta `@modelcontextprotocol/sdk@1.29.0`; `tsc --noEmit` sėkmingai, be tipų klaidų — esamos `McpServer`/`StdioServerTransport` API išlieka tinkamos
- **Python (03-GettingStarted/01-first-server/solution/python)**: Patikrinta izoliuotoje aplinkoje `.venv` su `mcp[cli]` (1.27.2); `py_compile` sėkmingai, ir tinkamai grąžino `FastMCP.list_tools()` bei `add` įrankius `subtract` įrankius
- Patvirtinta, kad visų pavyzdžių `@modelcontextprotocol/sdk` versijų intervalai (`>=1.26.0` / `^1.26.0` / `^1.27.0`) be problemų parenkami pagal dabartinę `1.29.0` versiją ir nėra nesuderinamų API pakeitimų

#### Priklausomybių versijų fiksavimo suderinimas (uždarant versijų neatitikimus)

Pasenusios SDK versijos atnaujintos, kad kiekviename pavyzdyje būtų naudojama dabartinė MCP versija, laikantis visame repozitoriume taikomos konvencijos:
- **03-GettingStarted/05-stdio-server/solution/typescript/package.json**: Atnaujinta versija `@modelcontextprotocol/sdk` iš `^1.8.0` → `>=1.26.0` ir pasenęs `"updated for MCP 2025-06-18"` paketo aprašas atnaujintas į `"aligned with MCP Specification 2025-11-25"`
- **10-StreamliningAIWorkflows.../lab3/code/weather_mcp/pyproject.toml** ir **lab4/code/github_mcp_server/pyproject.toml**: Atnaujinta tiksli fiksuota versija į `mcp==1.23.0` → `mcp>=1.26.0`; iš naujo sugeneruoti abu `uv.lock` failai (`uv lock`) taip, kad užrakinimo failuose būtų dabartinė `mcp 1.27.2` versija ir jie išliktų suderinti su manifestais

#### Mokymo programos spragų analizė — naujausių specifikacijos funkcijų aprėptis

Patikrinta, kad mokymo programa jau apima visas pradėtas naudoti/ir išplėstas MCP 2025-11-25 bazines priemones, todėl turinio spragų neliko:
- **Sampling**: Pamoka 03-GettingStarted/14-sampling ir 05-AdvancedTopics/mcp-sampling
- **Elicitation (įskaitant URL režimą)**: Aprašyta 01-CoreConcepts ir 05-AdvancedTopics/mcp-protocol-features
- **Roots**: Aprašyta 00-Introduction, 01-CoreConcepts ir 05-AdvancedTopics/mcp-root-contexts
- **Tasks (eksperimentinės, ilgai trunkančios operacijos)**: Aprašyta 01-CoreConcepts ir 05-AdvancedTopics/mcp-protocol-features
- **Įrankių anotacijos** (`readOnlyHint` / `destructiveHint`): aprašyta 01-CoreConcepts ir 05-AdvancedTopics/mcp-protocol-features

### Saugumo stiprinimas ir priklausomybių pažeidžiamumų šalinimas

Atlikta visų priklausomybių manifestų ir pavyzdžių šaltinio kodo saugumo patikra, tada pašalintos visos nurodytos npm rekomendacijų problemos ir viena kodo lygmens klaida. Pašalinus problemas, `npm audit` ataskaitose **nurodyta 0 pažeidžiamumų** kiekviename patikrintame kataloge.

#### npm priklausomybių pažeidžiamumai (tranzityvinės) — Ištaisyta

Patikrinti visi 15 įtrauktų į repozitoriumą `package-lock.json` failų. Pažeidžiamumų buvo tik tranzityvinėse priklausomybėse, kurias įtraukia MCP Inspector kūrimo įrankis, OpenAI klientas ir MCP SDK; dabar visos jos atnaujintos ir pavyzdžiai veikia be trikdžių:
- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/inspector** ir **lab3/code/weather_mcp/inspector**: Atnaujinta `@modelcontextprotocol/inspector` (`0.16.6` / `0.14.1` → `0.22.0`), taip pašalinant iš rinkinio `ajv`, `brace-expansion`, `diff`, `path-to-regexp` ir `ws` advisories. Pridėtas npm `overrides` įrašas, kuris priverstinai naudoja pataisytą `shell-quote@1.8.4` siekiant pašalinti likusį kritinį pažeidžiamumą, kurį turėjo `concurrently`; iš naujo sugeneruoti abu užrakinimo failai (dabar pažeidžiamumų nėra)
- **03-GettingStarted/samples/typescript**: `npm audit fix` netiesioginė priklausomybė atnaujinta `qs` (vidutinio pavojingumo pažeidžiamumo) iki pataisytos versijos
- **03-GettingStarted/samples/javascript**: `npm audit fix` netiesioginė priklausomybė atnaujinta `hono` (vidutinio pavojingumo pažeidžiamumo) iki pataisytos versijos
- **03-GettingStarted/03-llm-client/solution/typescript**: `npm audit fix` netiesioginė priklausomybė atnaujinta `form-data` (didelio pavojingumo pažeidžiamumo) iki pataisytos versijos
- **03-GettingStarted/11-simple-auth/solution/typescript**: Sugeneruotas trūkstamas `package-lock.json` failas, kad projektą būtų galima atkurti ir patikrinti (pažeidžiamumų nėra)

#### Kodo lygmens saugos pataisa (OWASP A03: įterpimas)

- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/src/server.py**: Pašalintas `shell=True` iš `open_in_vscode` įrankio. Ankstesnis `subprocess.run(["start", "", vscode_path, folder_path], shell=True)` leido aplanko kelio apvalkalo metasimbolius interpretuoti kaip `cmd.exe` (komandų įterpimo vektorių). Dabar paleidžiama išspręsta programa `Code.exe` tiesiogiai, perduodant aplanką kaip argumentą — be apvalkalo — funkciniu požiūriu tai lygiavertis ir saugus būdas

#### Python priklausomybių auditas

- Patikrinti visi Python reikalavimų rinkiniai naudojant `pip-audit`. `05-AdvancedTopics` ir `03-GettingStarted/samples/python` nustatyta **žinomų pažeidžiamumų nėra** (jų `mcp` / `httpx` / `pydantic` / `python-dotenv` versijų intervalai atitinka šiuo metu pataisytas versijas)
- **09-CaseStudy/docs-mcp/solution/python/requirements.txt**: `pip-audit` aptiko netiesioginę priklausomybę **`werkzeug` 3.1.1** su trimis `safe_join` „Windows“ įrenginių pavadinimų paslaugos trikdymo (DoS) įspėjimais — `CVE-2025-66221`, `CVE-2026-21860`, ir `CVE-2026-27199` (visi pataisyti 3.1.6 versijoje). Pridėtas aiškus saugos apribojimas `werkzeug>=3.1.6` kad būtų parenkama pataisyta versija; patikrinta, kad apribojimas sprendžiamas sklandžiai naudojant `chainlit` / `mcp` / `semantic-kernel` stebėsenos priemonių rinkinį

### Produkto pavadinimo pakeitimas

Atnaujintas visas mokymo programos turinys, kad atspindėtų „Microsoft“ produktų pavadinimų pakeitimus:

#### Azure AI Foundry → Microsoft Foundry
- **SUPPORT.md**: Atnaujinta „Discord“ bendruomenės nuoroda
- **AGENTS.md**: Atnaujinta nuoroda į „Discord“ serverį
- **README.md**: Atnaujintos technologijų ekosistemos nuorodos
- **study_guide.md**: Atnaujintos atvejų analizės nuorodos
- **05-AdvancedTopics/README.md**: Atnaujintas 5.13 modulio pavadinimas ir aprašas
- **05-AdvancedTopics/mcp-integration/README.md**: Atnaujinta skyriaus antraštė ir aprašas
- **05-AdvancedTopics/mcp-foundry-agent-integration/README.md**: Atnaujintas visas modulio pavadinimas ir turinys
- **05-AdvancedTopics/mcp-security-entra/README.md**: Atnaujinta kryžminė nuoroda
- **07-LessonsfromEarlyAdoption/README.md**: Atnaujintos atvejų analizės nuorodos
- **07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md**: Atnaujinta 9 skyriaus antraštė, ženkleliai ir galimybės
- **08-BestPractices/README.md**: Atnaujinta „Discord“ bendruomenės nuoroda
- **09-CaseStudy/docs-mcp/solution/scenario3/README.md**: Atnaujinta nuoroda į „Discord“ kanalą
- **09-CaseStudy/docs-mcp/solution/python/README.md**: Atnaujinta modelio diegimo nuoroda
- **11-MCPServerHandsOnLabs/00-Introduction/README.md**: Atnaujinta AI paslaugų lentelė
- **11-MCPServerHandsOnLabs/03-Setup/README.md**: Atnaujintos išteklių nuorodos

#### AI Toolkit / AITK → „Microsoft Foundry Toolkit“ plėtinys, skirtas „VS Code“
- **README.md**: Atnaujintos pagrindinės mokymo programos nuorodos
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md**: Atnaujintas modulio pavadinimas, apžvalga ir visos modulio antraštės
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md**: Atnaujintas pavadinimas, mokymosi tikslai, parengimo instrukcijos ir ištekliai
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md**: Atnaujintas pavadinimas, mokymosi tikslai, MCP prieglobų lentelė ir kryžminės nuorodos
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md**: Atnaujintas pavadinimas, ženkleliai, būtinosios sąlygos ir ištekliai
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md**: Atnaujintos „Agent Builder“ nuorodos ir atsiliepimų nuoroda
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md**: Atnaujintos būtinosios sąlygos ir plėtinių nuorodos

---

## 2026 m. balandžio 11 d.

### Nauja pamoka, dokumentacijos pataisos ir priklausomybių atnaujinimai

#### Pridėtas naujas mokymo programos turinys

**05 modulis – Išplėstinės temos**
- **5.17 pamoka: priešiškas daugelio agentų samprotavimas naudojant MCP** (`05-AdvancedTopics/mcp-adversarial-agents/README.md`): išsamus naujas vadovas, kuriame aptariamas priešiškų debatų šablonas kelių agentų sistemoms
  - „Mermaid“ architektūros diagrama: du agentai → bendras MCP serveris → debatų stenograma → teisėjas → verdiktas
  - Bendras MCP įrankių serveris (`web_search` + `run_python`) įgyvendintas naudojant Python ir TypeScript
  - Priešingi sistemos raginimai (UŽ / PRIEŠ / Teisėjas) su aiškiais įrankių naudojimo reikalavimais
  - Debatų orkestratorius Python, TypeScript ir C kalbomis# valdantis etapus ir nukreipiantis argumentus
  - MCP `ClientSession` orkestratoriaus prijungimas prie tikrųjų įrankių iškvietimų
  - Naudojimo atvejų lentelė (haliucinacijų aptikimas, grėsmių modeliavimas, API projektavimo peržiūra, faktų tikrinimas, technologijų pasirinkimas)
  - Saugos aspektai: izoliuotas vykdymas, įrankių iškvietimų tikrinimas, spartos ribojimas, audito registravimas
  - Struktūruota užduotis su trimis praktiniais scenarijais (kodo peržiūra, architektūrinis sprendimas, turinio moderavimas)

#### Dokumentacijos pataisos

**03 modulis – Pradžia**
- **05-stdio-server/README.md**: Pataisytas neužbaigtas TypeScript stdio serverio pavyzdys — pridėta trūkstama transporto priemonės egzemplioriaus kūrimo dalis (`new StdioServerTransport()`) ir `server.connect(transport)` iškvietimas, kad pavyzdys atitiktų tame pačiame skyriuje pateiktus Python ir .NET pavyzdžius
- **14-sampling/README.md**: Pataisyta rašybos klaida — pataisytas `"Sampling is an davanced features"` → `"Sampling is an advanced feature"`

#### Mokymo programos atnaujinimai

**Pagrindinis README.md**
- Pridėtas 5.17 įrašas (Priešiškas daugelio agentų samprotavimas naudojant MCP) į mokymo programos lentelę su tiesiogine nuoroda į naują pamoką

**05-AdvancedTopics/README.md**
- Į pamokų lentelę įtraukta 5.17 pamoka

**study_guide.md**
- Į minčių žemėlapį ir išplėstinių temų aprašą įtraukta priešiško daugelio agentų samprotavimo tema

#### Kodo ir saugos pataisos

**05 modulis – priešiški agentai (`mcp-adversarial-agents`)**
- **Saugos pataisa – komandų įterpimas**: Pakeista `execSync` apvalkalo interpoliacija į `execFile` + `promisify` TypeScript `run_python` įrankyje, pašalinant komandų įterpimo galimybę (LLM valdomas kodas dabar perduodamas kaip pažodinis argv elementas, nenaudojant apvalkalo)
- **MCP įrankių ciklo sujungimas**: Atnaujintas Python debatų orkestratorius, kad naudotų `AsyncAnthropic` klientą (vietoje blokuojančių sinchroninių iškvietimų `Anthropic`), kiekvienam agento ėjimui tiesiogiai perduotų aktyvų `ClientSession` gautų įrankių apibrėžtis naudodamas `session.list_tools()` kiekviename ėjime ir išsiųstų `tool_use` blokus naudodamas `session.call_tool()` cikle, kol modelis pateiks galutinį tekstinį atsakymą

#### Priklausomybių atnaujinimai

- Atnaujinta `hono` iki 4.12.12 keliose pakuotėse (03-GettingStarted, 04-PracticalImplementation, 10-StreamliningAIWorkflows)
- Atnaujinta `@hono/node-server` iš 1.19.11 į 1.19.13 TypeScript pakuotėse
- Atnaujinta `cryptography` iš 46.0.5 į 46.0.7 Python pakuotėse (10-StreamliningAIWorkflows 3 ir 4 laboratoriniai darbai)
- Atnaujinta `lodash` iš 4.17.23 į 4.18.1 10-StreamliningAIWorkflows inspektoriuje

#### Vertimai

- Sinchronizuoti 48 ir daugiau kalbų vertimai su naujausiais šaltinio pakeitimais (i18n atnaujinimas)

---

## 2026 m. vasario 5 d.

### Visos saugyklos patikra ir naršymo patobulinimai

#### Pridėtas naujas mokymo programos turinys

**03 modulis – Pradžia**
- **12-mcp-hosts/README.md**: Naujas išsamus vadovas, kaip nustatyti MCP prieglobas
  - „Claude Desktop“, „VS Code“, „Cursor“, „Cline“ ir „Windsurf“ konfigūravimo pavyzdžiai
  - JSON konfigūracijos šablonai visoms pagrindinėms priegloboms
  - Transporto tipų palyginimo lentelė (stdio, SSE/HTTP, WebSocket)
  - Dažniausių ryšio problemų trikčių šalinimas
  - Geriausia prieglobos konfigūracijos saugos praktika

- **13-mcp-inspector/README.md**: Naujas MCP Inspector derinimo vadovas
  - Diegimo būdai (npx, npm global, iš šaltinio kodo)
  - Prisijungimas prie serverių naudojant stdio ir HTTP/SSE
  - Įrankių, išteklių ir raginimų darbo sekų testavimas
  - „VS Code“ integracija su MCP Inspector
  - Dažniausi derinimo scenarijai ir jų sprendimai

**04 modulis – Praktinis įgyvendinimas**
- **pagination/README.md**: Naujas puslapiavimo įgyvendinimo vadovas
  - Žymekliais pagrįsti puslapiavimo šablonai Python, TypeScript ir Java kalbomis
  - Puslapiavimo tvarkymas kliento pusėje
  - Žymeklių projektavimo strategijos (nepermatomi ar struktūruoti)
  - Našumo optimizavimo rekomendacijos

**05 modulis – Išplėstinės temos**
- **mcp-protocol-features/README.md**: Išsamus naujas vadovas apie protokolo funkcijas
  - Eigos pranešimų įgyvendinimas
  - Užklausų atšaukimo šablonai
  - Išteklių šablonai su URI šablonais
  - Serverio gyvavimo ciklo valdymas
  - Registravimo lygio valdymas
  - Klaidų tvarkymo šablonai su JSON-RPC kodais

#### Naršymo pataisos (Atnaujinta daugiau nei 24 failai)

**Pagrindiniai modulių README failai**
 Dabar pateikiamos nuorodos ir į pirmą pamoką, ir į kitą modulį

**02-Security poaplankio failai**
- Visuose 5 papildomuose saugos dokumentuose dabar yra naršymo skiltis „Kas toliau“:

**09-CaseStudy failai**
- Visuose atvejų analizės failuose dabar pateikiama nuosekli naršymo seka:

**10-StreamliningAI laboratoriniai darbai**
Modulio 10 apžvalgoje ir 11 modulyje pridėta skiltis „Kas toliau“

#### Kodo ir turinio pataisos

**SDK ir priklausomybių atnaujinimai**
Pataisyta tuščia openai versija į `^4.95.0`
SDK atnaujintas iš `^1.8.0` į `>=1.26.0`
mcp versijos apribojimai atnaujinti į `>=1.26.0`

**Kodo pataisos**
Pataisytas netinkamas modelis `gpt-4o-mini` į `gpt-4.1-mini`

**Turinio pataisos**
Pataisyta neveikianti nuoroda `READMEmd` → `README.md`, pataisyta mokymo programos antraštė `Module 1-3` → `Module 0-3`, pataisytas didžiųjų ir mažųjų raidžių paisantis kelias
Pašalintas sugadintas pasikartojantis 5-osios atvejo analizės turinys

**Pradedančiųjų vadovo patobulinimai**
Pridėta tinkama įžanga, mokymosi tikslai ir būtinosios sąlygos pradedantiesiems

#### Mokymo programos atnaujinimai

**Pagrindinis README.md**
- Pridėti 3.12 įrašai (MCP prieglobos), 3.13 (MCP Inspector), 4.1 (Puslapiavimas), 5.16 (Protokolo funkcijos) į mokymo programos lentelę

**Modulių README failai**
Į pamokų sąrašą įtrauktos 12 ir 13 pamokos
Pridėtas praktinių vadovų skyrius su nuoroda į puslapiavimą
Pridėtos 5.15 pamokos (Pasirinktinis transportas) ir 5.16 pamokos (Protokolo funkcijos)

**study_guide.md**
- Atnaujintas minčių žemėlapis, įtraukiant visas naujas temas: MCP prieglobų sąranka, MCP Inspector, puslapiavimo strategijos, išsamus protokolo funkcijų aptarimas

## 2026 m. sausio 28 d.

### MCP specifikacijos 2025-11-25 atitikties peržiūra

#### Pagrindinių sąvokų papildymas (01-CoreConcepts/)
- **Nauja kliento primityvo funkcija – Roots**: Pridėta išsami dokumentacija apie Roots kliento primityvą, leidžiantį serveriams suprasti failų sistemos ribas ir prieigos teises
- **Įrankių anotacijos**: Pridėta dokumentacija apie įrankių elgsenos anotacijas (`readOnlyHint`, `destructiveHint`) kad būtų galima geriau nuspręsti, kaip vykdyti įrankius
- **Įrankių iškvietimas atrankos metu**: Atnaujinta atrankos dokumentacija, įtraukiant `tools` ir `toolChoice` parametrus, skirtus modelio valdomam įrankių iškvietimui atrankos užklausų metu
- **URL režimo elicitation**: Pridėta dokumentacija apie URL pagrįstą elicitation, skirtą išoriniam žiniatinklio sąveikos inicijavimui iš serverio pusės
- **Užduotys (Eksperimentinė)**: Pridėtas naujas skyrius, kuriame aprašoma eksperimentinė užduočių funkcija, skirta patvaraus vykdymo apvalkalams ir atidėtam rezultatų gavimui
- **Piktogramų palaikymas**: Pažymėta, kad įrankiuose, ištekliuose, išteklių šablonuose ir raginimuose dabar kaip papildomi metaduomenys gali būti pateikiamos piktogramos

#### Dokumentacijos atnaujinimai
- **README.md**: Pridėta nuoroda į MCP specifikacijos 2025-11-25 versiją ir paaiškinta versijų numeracija pagal datas
- **study_guide.md**: Atnaujintas mokymo programos žemėlapis: pagrindinių koncepcijų skyriuje įtrauktos užduotys ir įrankių anotacijos; atnaujinta dokumento data

#### Specifikacijos atitikties patikra
- **Protokolo versija**: Patikrinta, kad visose dokumentacijos nuorodose pateikiama dabartinė MCP specifikacija 2025-11-25
- **Architektūros atitiktis**: Patvirtinta dviejų sluoksnių architektūra (Duomenų sluoksnis + transporto sluoksnis) dokumentacijos tikslumas
- **Primitivų dokumentacija**: Patikrinti serverio primityvai (Ištekliai, raginimai, įrankiai) ir kliento primityvai (Atranka, duomenų pateikimas, registravimas, šaknys)
- **Transporto mechanizmai**: Patikrintas STDIO ir srautiniu HTTP transportu pagrįstos dokumentacijos tikslumas
- **Saugumo gairės**: Patvirtinta, kad jos atitinka dabartinę MCP saugumo geriausios praktikos dokumentaciją

#### Pagrindinės MCP 2025-11-25 funkcijos, aprašytos dokumentacijoje
- **OpenID Connect aptikimas**: Autorizacijos serverio aptikimas per OIDC
- **OAuth kliento ID metaduomenų dokumentai**: Rekomenduojamas kliento registravimo mechanizmas
- **JSON Schema 2020-12**: Numatytoji MCP schemų aprašų tarmė
- **SDK pakopų sistema**: Formalizuoti SDK funkcijų palaikymo ir priežiūros reikalavimai
- **Valdymo struktūra**: Formalizuotos MCP valdymo darbo grupės ir interesų grupės

### Didelis saugumo dokumentacijos atnaujinimas (02-Security/)

#### MCP saugumo aukščiausiojo lygio susitikimo seminaras (Gidas) Integracija
- **Naujas praktinio mokymo išteklius**: Pridėta išsami integracija su [MCP saugumo aukščiausiojo lygio susitikimo seminaras (Gidas)](https://azure-samples.github.io/sherpa/) visoje saugumo dokumentacijoje
- **Ekspedicijos maršruto aprėptis**: Aprašytas visas žygio per stovyklas maršrutas nuo bazinės stovyklos iki viršūnės
- **OWASP atitiktis**: Visos saugumo gairės dabar susietos su OWASP MCP Azure saugumo vadovo rizikomis

#### OWASP MCP Top 10 integracija
- **Naujas skyrius**: Pagrindiniame saugumo README pridėta OWASP MCP Top 10 saugumo rizikų lentelė su Azure mažinimo priemonėmis
- **Rizika pagrįsta dokumentacija**: Atnaujintas mcp-security-controls-2025.md: pateiktos OWASP MCP rizikų nuorodos kiekvienai saugumo sričiai
- **Etaloninė architektūra**: Pateikta nuoroda į OWASP MCP Azure saugumo vadovo etaloninę architektūrą ir įgyvendinimo šablonus

#### Atnaujinti saugumo failai
- **README.md**: Pridėta „Sherpa“ seminaro apžvalga, ekspedicijos maršruto lentelė, OWASP MCP Top 10 rizikų santrauka ir praktinio mokymo skyrius
- **mcp-security-controls-2025.md**: Antraštė atnaujinta į 2026 m. vasarį, pridėtos OWASP rizikų nuorodos (MCP01-MCP08), ištaisytas specifikacijos versijų neatitikimas
- **mcp-security-best-practices-2025.md**: Pridėtas „Sherpa“ ir OWASP išteklių skyrius, atnaujinta data
- **mcp-best-practices.md**: Pridėtas praktinio mokymo skyrius su „Sherpa“ ir OWASP nuorodomis
- **azure-content-safety-implementation.md**: Pridėta nuoroda į OWASP MCP06, sąsaja su „Sherpa“ 3-iąja stovykla ir papildomų išteklių skyrius

#### Pridėtos naujų išteklių nuorodos
- [MCP saugumo aukščiausiojo lygio susitikimo seminaras (Gidas)](https://azure-samples.github.io/sherpa/)
- [OWASP MCP Azure saugumo vadovas](https://microsoft.github.io/mcp-azure-security-guide/)
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/)
- Atskiri OWASP MCP rizikų puslapiai (MCP01-MCP10)

### Visos mokymo programos suderinimas su MCP specifikacija 2025-11-25

#### 03 modulis – Pradžia
- **SDK dokumentacija**: Oficialių SDK sąrašas papildytas Go SDK; visos SDK nuorodos atnaujintos, kad atitiktų MCP specifikaciją 2025-11-25
- **Transporto paaiškinimas**: STDIO ir HTTP srautinio perdavimo transportų aprašai atnaujinti pateikiant aiškias nuorodas į specifikaciją

#### 04 modulis – Praktinis įgyvendinimas
- **SDK atnaujinimai**: Pridėtas Go SDK; SDK sąrašas atnaujintas pateikiant specifikacijos versijos nuorodą
- **Autorizacijos specifikacija**: MCP autorizacijos specifikacijos nuoroda atnaujinta į dabartinę 2025-11-25 versiją

#### 05 modulis – Išplėstinės temos
- **Naujos funkcijos**: Pridėta pastaba apie naujas MCP specifikacijos 2025-11-25 funkcijas (Užduotys, įrankių anotacijos, URL režimo duomenų pateikimas, šaknys)
- **Saugumo ištekliai**: Prie papildomų nuorodų pridėtos OWASP MCP Top 10 ir „Sherpa“ seminaro nuorodos

#### 06 modulis – Bendruomenės indėlis
- **SDK sąrašas**: Pridėti Swift ir Rust SDK; specifikacijos nuoroda atnaujinta į 2025-11-25 versiją
- **Specifikacijos nuoroda**: MCP specifikacijos nuoroda atnaujinta į tiesioginį specifikacijos URL

#### 07 modulis – Ankstyvojo diegimo pamokos
- **Išteklių atnaujinimai**: Prie papildomų išteklių pridėta MCP specifikacijos 2025-11-25 nuoroda ir OWASP MCP Top 10

#### 08 modulis – Geriausia praktika
- **Specifikacijos versija**: MCP specifikacijos nuoroda atnaujinta į 2025-11-25 versiją
- **Saugumo ištekliai**: Prie papildomų nuorodų pridėtos OWASP MCP Top 10 ir „Sherpa“ seminaro nuorodos

#### 10 modulis – DI darbo eigų supaprastinimas
- **Ženklelio atnaujinimas**: MCP versijos ženklelis pakeistas iš SDK versijos (1.9.3) į specifikacijos versiją (2025-11-25)
- **Išteklių nuorodos**: Atnaujinta MCP specifikacijos nuoroda; pridėta OWASP MCP Top 10

#### 11 modulis – Praktinės MCP serverio laboratorinės užduotys
- **Specifikacijos nuoroda**: MCP specifikacijos nuoroda atnaujinta į 2025-11-25 versiją
- **Saugumo ištekliai**: Prie oficialių išteklių pridėta OWASP MCP Top 10

## 2025 m. gruodžio 18 d.

### Saugumo dokumentacijos atnaujinimas – MCP specifikacija 2025-11-25

#### MCP saugumo geriausia praktika (02-Security/mcp-best-practices.md) – Specifikacijos versijos atnaujinimas
- **Protokolo versijos atnaujinimas**: Atnaujinta nuoroda į naujausią MCP specifikaciją 2025-11-25 (išleistą 2025 m. lapkričio 25 d.)
  - Visos specifikacijos versijų nuorodos atnaujintos iš 2025-06-18 į 2025-11-25
  - Dokumento datų nuorodos atnaujintos iš 2025 m. rugpjūčio 18 d. į 2025 m. gruodžio 18 d.
  - Patikrinta, kad visos specifikacijų URL nuorodos veda į dabartinę dokumentaciją
- **Turinio patvirtinimas**: Atliktas išsamus saugumo geriausios praktikos patikrinimas pagal naujausius standartus
  - **„Microsoft“ saugos sprendimai**: Patikrinta, ar dabartinė terminija ir nuorodos į „Prompt Shields“ yra teisingos (anksčiau vadinta „Jailbreak risk detection“), „Azure Content Safety“, „Microsoft Entra ID“ ir „Azure Key Vault“
  - **OAuth 2.1 saugumas**: Patvirtinta atitiktis naujausiai OAuth saugumo geriausiai praktikai
  - **OWASP standartai**: Patikrinta, ar nuorodos į OWASP Top 10 for LLMs tebėra aktualios
  - **Azure paslaugos**: Patikrintos visos „Microsoft Azure“ dokumentacijos nuorodos ir geriausia praktika
- **Atitiktis standartams**: Patvirtinta, kad visi nurodyti saugumo standartai yra aktualūs
  - NIST dirbtinio intelekto rizikos valdymo sistema
  - ISO 27001:2022
  - OAuth 2.1 saugumo geriausia praktika
  - Azure saugumo ir atitikties sistemos
- **Įgyvendinimo ištekliai**: Patikrintos visos įgyvendinimo vadovų nuorodos ir ištekliai
  - Azure API Management autentifikavimo šablonai
  - „Microsoft Entra ID“ integravimo vadovai
  - „Azure Key Vault“ slaptųjų duomenų valdymas
  - DevSecOps konvejeriai ir stebėjimo sprendimai

### Dokumentacijos kokybės užtikrinimas
- **Specifikacijos atitiktis**: Užtikrinta, kad visi privalomi MCP saugumo reikalavimai (PRIVALO/PRIVALOMA NE) atitiktų naujausią specifikaciją
- **Išteklių aktualumas**: Patikrintos visos išorinės nuorodos į „Microsoft“ dokumentaciją, saugumo standartus ir įgyvendinimo vadovus
- **Geriausios praktikos aprėptis**: Patvirtinta išsami autentifikavimo, autorizavimo, konkrečiai DI skirtų grėsmių, tiekimo grandinės saugumo ir įmonių šablonų aprėptis

## 2025 m. spalio 6 d.

### Pradžios skyriaus plėtra – išplėstinis serverio naudojimas ir paprastas autentifikavimas

#### Išplėstinis serverio naudojimas (03-GettingStarted/10-advanced)
- **Pridėtas naujas skyrius**: Pateiktas išsamus vadovas apie išplėstinį MCP serverio naudojimą, apimantis įprastas ir žemo lygio serverių architektūras.
  - **Įprasti ir žemo lygio serveriai**: Išsamus abiejų metodų palyginimas ir kodo pavyzdžiai Python bei TypeScript kalbomis.
  - **Apdorojimo tvarkyklėmis pagrįstas projektavimas**: Įrankių tvarkymo, pagrįsto apdorojimo tvarkyklėmis, paaiškinimas/išteklių/ir raginimų valdymas, skirtas keičiamo mastelio ir lanksčiam serverių įgyvendinimui.
  - **Praktiniai šablonai**: Tikroviški scenarijai, kai žemo lygio serverių šablonai naudingi išplėstinėms funkcijoms ir architektūrai.

#### Paprastas autentifikavimas (03-GettingStarted/11-simple-auth)
- **Pridėtas naujas skyrius**: Nuoseklus vadovas, kaip MCP serveriuose įgyvendinti paprastą autentifikavimą.
  - **Autentifikavimo sąvokos**: Aiškus autentifikavimo ir autorizavimo bei prisijungimo duomenų tvarkymo paaiškinimas.
  - **Paprasto autentifikavimo įgyvendinimas**: Tarpine programine įranga pagrįsti autentifikavimo šablonai Python kalba (Starlette) ir TypeScript kalba (Express), pateikiant kodo pavyzdžius.
  - **Perėjimas prie išplėstinio saugumo**: Rekomendacijos, kaip pradėti nuo paprasto autentifikavimo ir pereiti prie OAuth 2.1 bei RBAC, su nuorodomis į išplėstinius saugumo modulius.

Šie papildymai pateikia praktines, nuoseklias rekomendacijas, kaip kurti patikimesnius, saugesnius ir lankstesnius MCP serverius, susiedami pagrindines sąvokas su pažangiais gamybinės aplinkos šablonais.

## 2025 m. rugsėjo 29 d.

### MCP serverio duomenų bazių integravimo laboratorinės užduotys – išsamus praktinio mokymosi kelias

#### 11-MCPServerHandsOnLabs – nauja išsami duomenų bazių integravimo mokymo programa
- **Išsamus 13 laboratorinių užduočių mokymosi kelias**: Pridėta išsami praktinė mokymo programa, skirta gamybinei aplinkai paruoštiems MCP serveriams su PostgreSQL duomenų bazių integracija kurti
  - **Realus įgyvendinimas**: „Zava Retail“ analitikos naudojimo atvejis, kuriame demonstruojami įmonių lygio šablonai
  - **Nuosekli mokymosi eiga**:
    - **00–03 laboratorinės užduotys: pagrindai** – Įvadas, pagrindinė architektūra, saugumas ir kelių nuomininkų palaikymas, aplinkos nustatymas
    - **04–06 laboratorinės užduotys: MCP serverio kūrimas** – Duomenų bazės projektavimas ir schema, MCP serverio įgyvendinimas, įrankių kūrimas  
    - **07–09 laboratorinės užduotys: išplėstinės funkcijos** – Semantinės paieškos integravimas, testavimas ir derinimas, integravimas su VS Code
    - **10–12 laboratorinės užduotys: gamybinė aplinka ir geriausia praktika** – Diegimo strategijos, stebėsena ir stebimumas, geriausia praktika ir optimizavimas
  - **Įmonių technologijos**: FastMCP sistema, PostgreSQL su pgvector, Azure OpenAI įterpiniai, Azure Container Apps, Application Insights
  - **Išplėstinės funkcijos**: Eilutės lygmens sauga (RLS), semantinė paieška, kelių nuomininkų duomenų prieiga, vektoriniai įterpiniai, stebėjimas realiuoju laiku

#### Terminijos standartizavimas – modulių keitimas laboratorinėmis užduotimis
- **Išsamus dokumentacijos atnaujinimas**: Visi 11-MCPServerHandsOnLabs README failai sistemingai atnaujinti: vietoj termino „Module“ vartojamas terminas „Lab“
  - **Skyrių antraštės**: Visose 13 laboratorinių užduočių „What This Module Covers“ pakeista į „What This Lab Covers“
  - **Turinio aprašas**: Visoje dokumentacijoje „This module provides...“ pakeista į „This lab provides...“
  - **Mokymosi tikslai**: „By the end of this module...“ pakeista į „By the end of this lab...“ 
  - **Naršymo nuorodos**: Visos „Module XX:“ nuorodos kryžminėse nuorodose ir naršymo elementuose pakeistos į „Lab XX:“
  - **Užbaigimo stebėjimas**: „After completing this module...“ pakeista į „After completing this lab...“
  - **Išsaugotos techninės nuorodos**: Konfigūracijos failuose išsaugotos Python modulių nuorodos (pvz., `"module": "mcp_server.main"`)

#### Mokymosi vadovo papildymas (study_guide.md)
- **Vaizdinis mokymo programos žemėlapis**: Pridėtas naujas skyrius „11. Duomenų bazių integravimo laboratorinės užduotys“ su išsamia laboratorinių užduočių struktūros vizualizacija
- **Saugyklos struktūra**: Atnaujinta: dabar yra vienuolika pagrindinių skyrių, pateiktas išsamus 11-MCPServerHandsOnLabs aprašas
- **Mokymosi kelio gairės**: Patobulintos naršymo instrukcijos, apimančios 00–11 skyrius
- **Technologijų aprėptis**: Pridėta informacijos apie FastMCP, PostgreSQL ir Azure paslaugų integraciją
- **Mokymosi rezultatai**: Pabrėžiamas gamybinei aplinkai paruoštų serverių kūrimas, duomenų bazių integravimo šablonai ir įmonių saugumas

#### Pagrindinio README struktūros patobulinimas
- **Laboratorinėmis užduotimis pagrįsta terminija**: Pagrindinis 11-MCPServerHandsOnLabs README.md atnaujintas, nuosekliai vartojant laboratorinių užduočių struktūrą
- **Mokymosi kelio organizavimas**: Aiški eiga nuo pagrindinių sąvokų per išplėstinį įgyvendinimą iki diegimo gamybinėje aplinkoje
- **Dėmesys realiems atvejams**: Pabrėžiamas praktinis mokymasis atliekant užduotis ir taikant įmonių lygio šablonus bei technologijas

### Dokumentacijos kokybės ir nuoseklumo patobulinimai
- **Praktinio mokymosi akcentavimas**: Visoje dokumentacijoje dar kartą pabrėžiamas praktinis, laboratorinėmis užduotimis pagrįstas metodas
- **Dėmesys įmonių šablonams**: Akcentuojami gamybinei aplinkai paruošti įgyvendinimai ir įmonių saugumo aspektai
- **Technologijų integracija**: Išsamiai aprėptos šiuolaikinės Azure paslaugos ir DI integravimo šablonai
- **Mokymosi eiga**: Aiškus, struktūruotas kelias nuo pagrindinių sąvokų iki diegimo gamybinėje aplinkoje

## 2025 m. rugsėjo 26 d.

### Atvejų analizės papildymas – integracija su GitHub MCP Registry

#### Atvejų analizės (09-CaseStudy/) – Dėmesys ekosistemos plėtrai
- **README.md**: Išplėsta pateikiant išsamią GitHub MCP Registry atvejo analizę
  - **GitHub MCP Registry atvejo analizė**: Nauja išsami atvejo analizė, kurioje nagrinėjamas GitHub MCP Registry pristatymas 2025 m. rugsėjį
    - **Problemos analizė**: Išsamiai nagrinėjami fragmentuotos MCP serverių paieškos ir diegimo iššūkiai
    - **Sprendimo architektūra**: „GitHub“ centralizuoto registro metodas su vieno spustelėjimo diegimu programoje VS Code
    - **Poveikis verslui**: Išmatuojami kūrėjų įvedimo į darbą ir produktyvumo patobulinimai
    - **Strateginė vertė**: Dėmesys moduliniam agentų diegimui ir skirtingų įrankių sąveikumui
    - **Ekosistemos plėtra**: Pozicionavimas kaip pamatinės agentinės integracijos platformos
  - **Patobulinta atvejų analizės struktūra**: Visos septynios atvejų analizės atnaujintos taikant nuoseklų formatavimą ir pateikiant išsamius aprašus
    - Azure AI kelionių agentai: dėmesys kelių agentų orkestravimui
    - Azure DevOps integracija: dėmesys darbo eigos automatizavimui
    - Dokumentacijos gavimas realiuoju laiku: Python konsolės kliento įgyvendinimas
    - Interaktyvus mokymosi plano generatorius: Chainlit pokalbių žiniatinklio programa
    - In-Editor Documentation: VS Code and GitHub Copilot integration
    - Azure API Management: Enterprise API integration patterns
    - GitHub MCP Registry: Ecosystem development and community platform
  - **Išsami išvada**: Perrašytas išvados skyrius, kuriame aptariamos septynios atvejų analizės, apimančios įvairius MCP diegimo aspektus
    - Įmonių integracija, kelių agentų orkestravimas, kūrėjų produktyvumas
    - Ekosistemos plėtra, edukacinės programos
    - Išsamesnės įžvalgos apie architektūros šablonus, diegimo strategijas ir geriausią praktiką
    - Pabrėžiama, kad MCP yra brandus, paruoštas naudoti gamyboje protokolas

#### Mokymosi vadovo atnaujinimai (study_guide.md)
- **Vaizdinis mokymo programos žemėlapis**: Atnaujintas minčių žemėlapis: į atvejų analizės skyrių įtrauktas GitHub MCP Registry
- **Atvejų analizės aprašymas**: Bendrieji aprašymai pakeisti išsamia septynių atvejų analizių apžvalga
- **Saugyklos struktūra**: Atnaujintas 10 skyrius, kad atspindėtų išsamią atvejų analizę su konkrečia diegimo informacija
- **Pakeitimų žurnalo integravimas**: Pridėtas 2025 m. rugsėjo 26 d. įrašas apie GitHub MCP Registry įtraukimą ir atvejų analizės patobulinimus
- **Datos atnaujinimai**: Atnaujinta poraštės laiko žyma, kad atspindėtų naujausią redakciją (2025 m. rugsėjo 26 d.)

### Dokumentacijos kokybės patobulinimai
- **Nuoseklumo didinimas**: Standartizuotas visų septynių atvejų analizės pavyzdžių formatas ir struktūra
- **Išsami aprėptis**: Atvejų analizės dabar apima įmonių, kūrėjų produktyvumo ir ekosistemos plėtros scenarijus
- **Strateginis pozicionavimas**: Daugiau dėmesio skiriama MCP kaip pamatinei agentinių sistemų diegimo platformai
- **Išteklių integravimas**: Atnaujintas papildomų išteklių sąrašas, įtraukiant GitHub MCP Registry nuorodą

## 2025 m. rugsėjo 15 d.

### Išplėstinės temos – tinkintos transporto priemonės ir konteksto inžinerija

#### Tinkintos MCP transporto priemonės (05-AdvancedTopics/mcp-transport/) – naujas išsamus diegimo vadovas
- **README.md**: Išsamus tinkintų MCP transporto mechanizmų diegimo vadovas
  - **Azure Event Grid transportas**: Išsamus įvykių valdomo transporto be serverių diegimas
    - C#, TypeScript ir Python pavyzdžiai su Azure Functions integracija
    - Įvykiais valdomos architektūros šablonai keičiamo mastelio MCP sprendimams
    - Webhook imtuvai ir pranešimų apdorojimas, kai jie siunčiami į išorę
  - **Azure Event Hubs transportas**: Didelio našumo srautinis transportas
    - Realaus laiko srautinio duomenų perdavimo galimybės mažos delsos scenarijams
    - Skirstymo į skaidinius strategijos ir kontrolinių taškų valdymas
    - Pranešimų paketinis apdorojimas ir našumo optimizavimas
  - **Įmonių integravimo šablonai**: Gamybai paruošti architektūros pavyzdžiai
    - Paskirstytas MCP apdorojimas keliose Azure Functions funkcijose
    - Hibridinės transporto architektūros, apjungiančios kelis transporto tipus
    - Pranešimų patvarumo, patikimumo ir klaidų apdorojimo strategijos
  - **Sauga ir stebėsena**: Azure Key Vault integracija ir stebimumo šablonai
    - Valdomosios tapatybės autentifikavimas ir mažiausių teisių suteikimas
    - Application Insights telemetrija ir našumo stebėsena
    - Grandinės pertraukikliai ir atsparumo gedimams šablonai
  - **Testavimo sistemos**: Išsamios tinkintų transporto priemonių testavimo strategijos
    - Vienetų testavimas naudojant testinius objektus ir imitavimo sistemas
    - Integracinis testavimas naudojant Azure Test Containers
    - Našumo ir apkrovos testavimo aspektai

#### Konteksto inžinerija (05-AdvancedTopics/mcp-contextengineering/) – besiformuojanti dirbtinio intelekto disciplina
- **README.md**: Išsamus konteksto inžinerijos, kaip besiformuojančios srities, nagrinėjimas
  - **Pagrindiniai principai**: Visapusiškas konteksto bendrinimas, veiksmų pasirinkimo suvokimas ir konteksto lango valdymas
  - **MCP protokolo atitiktis**: Kaip MCP projektavimas sprendžia konteksto inžinerijos iššūkius
    - Konteksto lango apribojimai ir laipsniško įkėlimo strategijos
    - Aktualumo nustatymas ir dinaminis konteksto gavimas
    - Daugiarūšio konteksto apdorojimas ir saugumo aspektai
  - **Diegimo metodai**: Vienos gijos ir kelių agentų architektūros
    - Konteksto skaidymo į dalis ir prioritetų nustatymo metodai
    - Laipsniško konteksto įkėlimo ir glaudinimo strategijos
    - Sluoksniuoti konteksto metodai ir gavimo optimizavimas
  - **Matavimo sistema**: Besiformuojančios konteksto veiksmingumo vertinimo metrikos
    - Įvesties efektyvumo, našumo, kokybės ir naudotojo patirties aspektai
    - Eksperimentiniai konteksto optimizavimo metodai
    - Nesėkmių analizės ir tobulinimo metodikos

#### Mokymo programos navigacijos atnaujinimai (README.md)
- **Patobulinta modulių struktūra**: Atnaujinta mokymo programos lentelė, įtraukiant naujas išplėstines temas
  - Pridėta konteksto inžinerijos (5.14) ir tinkintų transporto priemonių (5.15) įrašų
  - Nuoseklus visų modulių formatavimas ir navigacijos nuorodos
  - Atnaujinti aprašymai, kad atspindėtų dabartinę turinio aprėptį

### Katalogų struktūros patobulinimai
- **Pavadinimų standartizavimas**: Pervadintas „mcp transport“ į „mcp-transport“, kad pavadinimas atitiktų kitus išplėstinių temų aplankus
- **Turinio tvarkymas**: Visuose 05-AdvancedTopics aplankuose dabar taikomas nuoseklus pavadinimų šablonas (mcp-[topic])

### Dokumentacijos kokybės patobulinimai
- **Atitiktis MCP specifikacijai**: Visame naujame turinyje pateikiamos nuorodos į dabartinę MCP specifikaciją 2025-06-18
- **Kelių programavimo kalbų pavyzdžiai**: Išsamūs kodo pavyzdžiai C#, TypeScript ir Python kalbomis
- **Dėmesys įmonėms**: Gamybai paruošti šablonai ir Azure debesijos integracija visame turinyje
- **Vaizdinė dokumentacija**: Mermaid diagramos architektūrai ir srautams vaizduoti

## 2025 m. rugpjūčio 18 d.

### Išsamus dokumentacijos atnaujinimas – MCP 2025-06-18 standartai

#### Geriausia MCP saugos praktika (02-Security/) – visiška modernizacija
- **MCP-SECURITY-BEST-PRACTICES-2025.md**: Visiškai perrašyta pagal MCP specifikaciją 2025-06-18
  - **Privalomi reikalavimai**: Pridėti aiškiai pažymėti reikalavimai MUST/ir MUST NOT iš oficialios specifikacijos
  - **12 pagrindinių saugos praktikų**: 15 punktų sąrašas pertvarkytas į išsamias saugos sritis
    - Prieigos raktų sauga ir autentifikavimas su išorinio tapatybės teikėjo integracija
    - Seansų valdymas ir transporto sauga su kriptografiniais reikalavimais
    - Dirbtiniam intelektui būdingų grėsmių apsauga integruojant Microsoft Prompt Shields
    - Prieigos kontrolė ir teisės pagal mažiausių teisių principą
    - Turinio sauga ir stebėsena integruojant Azure Content Safety
    - Tiekimo grandinės sauga ir išsamus komponentų tikrinimas
    - OAuth sauga ir „painioto pavaduotojo“ atakų prevencija, įgyvendinant PKCE
    - Reagavimas į incidentus ir atkūrimas naudojant automatizuotas galimybes
    - Atitiktis ir valdymas pagal teisės aktų reikalavimus
    - Pažangios saugos kontrolės priemonės ir nulinio pasitikėjimo architektūra
    - Microsoft saugos ekosistemos integracija su išsamiais sprendimais
    - Nuolatinė saugos raida taikant adaptyvią praktiką
  - **Microsoft saugos sprendimai**: Patobulintos Prompt Shields, Azure Content Safety, Entra ID ir GitHub Advanced Security integravimo gairės
  - **Diegimo ištekliai**: Išsamios išteklių nuorodos suskirstytos į oficialią MCP dokumentaciją, Microsoft saugos sprendimus, saugos standartus ir diegimo vadovus

#### Pažangios saugos kontrolės priemonės (02-Security/) – diegimas įmonėse
- **MCP-SECURITY-CONTROLS-2025.md**: Visiškai pertvarkyta įmonių lygmens saugos sistema
  - **9 išsamios saugos sritys**: Pagrindinės kontrolės priemonės išplėstos į išsamią įmonėms skirtą sistemą
    - Pažangus autentifikavimas ir autorizavimas integruojant Microsoft Entra ID
    - Prieigos raktų sauga ir jų persiuntimo prevencijos kontrolės priemonės su išsamia patikra
    - Seansų saugos kontrolės priemonės, apsaugančios nuo užgrobimo
    - Dirbtiniam intelektui skirtos saugos kontrolės priemonės, apsaugančios nuo prompt injection ir įrankių užnuodijimo
    - „Painioto pavaduotojo“ atakų prevencija ir OAuth tarpinio serverio sauga
    - Įrankių vykdymo sauga, naudojant smėlio dėžes ir izoliavimą
    - Tiekimo grandinės saugos kontrolės priemonės ir priklausomybių tikrinimas
    - Stebėsenos ir aptikimo kontrolės priemonės su SIEM integracija
    - Reagavimas į incidentus ir atkūrimas naudojant automatizuotas galimybes
  - **Diegimo pavyzdžiai**: Pridėti išsamūs YAML konfigūracijos blokai ir kodo pavyzdžiai
  - **Microsoft sprendimų integracija**: Išsamiai aptariamos Azure saugos paslaugos, GitHub Advanced Security ir įmonių tapatybės valdymas

#### Išplėstinių temų sauga (05-AdvancedTopics/mcp-security/) – paruoštas naudoti gamyboje diegimas
- **README.md**: Visiškai perrašyta įmonių saugos diegimui
  - **Atitiktis dabartinei specifikacijai**: Atnaujinta pagal MCP specifikaciją 2025-06-18, įtraukiant privalomus saugos reikalavimus
  - **Patobulintas autentifikavimas**: Microsoft Entra ID integracija su išsamiais .NET ir Java Spring Security pavyzdžiais
  - **Dirbtinio intelekto saugos integracija**: Microsoft Prompt Shields ir Azure Content Safety diegimas su išsamiais Python pavyzdžiais
  - **Pažangi grėsmių mažinimo strategija**: Išsamūs diegimo pavyzdžiai, skirti
    - „Painioto pavaduotojo“ atakų prevencijai naudojant PKCE ir naudotojo sutikimo patikrą
    - Prieigos raktų persiuntimo prevencijai, tikrinant auditoriją ir saugiai valdant prieigos raktus
    - Seansų užgrobimo prevencijai, naudojant kriptografinį susiejimą ir elgsenos analizę
  - **Įmonių saugos integracija**: Azure Application Insights stebėsena, grėsmių aptikimo konvejeriai ir tiekimo grandinės sauga
  - **Diegimo kontrolinis sąrašas**: Aiškiai atskirtos privalomos ir rekomenduojamos saugos kontrolės priemonės, nurodant Microsoft saugos ekosistemos teikiamą naudą

### Dokumentacijos kokybė ir atitiktis standartams
- **Nuorodos į specifikaciją**: Visos nuorodos atnaujintos į dabartinę MCP specifikaciją 2025-06-18
- **Microsoft saugos ekosistema**: Visoje saugos dokumentacijoje pateiktos išsamesnės integravimo gairės
- **Praktinis diegimas**: Pridėti išsamūs .NET, Java ir Python kodo pavyzdžiai su įmonėms skirtais šablonais
- **Išteklių tvarkymas**: Išsamus oficialios dokumentacijos, saugos standartų ir diegimo vadovų kategorizavimas
- **Vaizdiniai indikatoriai**: Aiškiai pažymėti privalomi reikalavimai ir rekomenduojama praktika


#### Pagrindinės sąvokos (01-CoreConcepts/) – visiška modernizacija
- **Protokolo versijos atnaujinimas**: Atnaujinta nuoroda į dabartinę MCP specifikaciją 2025-06-18, naudojant datomis pagrįstą versijų numeravimą (YYYY-MM-DD formatas)
- **Architektūros patikslinimas**: Patobulinti Hosts, Clients ir Servers aprašymai, kad atspindėtų dabartinius MCP architektūros šablonus
  - Hosts dabar aiškiai apibrėžti kaip DI programos, koordinuojančios kelis MCP klientų ryšius
  - Clients apibūdinti kaip protokolo jungtys, palaikančios ryšį „vienas su vienu“ su serveriais
  - Servers papildyti vietinio ir nuotolinio diegimo scenarijais
- **Primitivų pertvarkymas**: Visiškai pertvarkyti serverio ir kliento primityvai
  - Serverio primityvai: ištekliai (duomenų šaltiniai), užklausos (šablonai), įrankiai (vykdomos funkcijos) su išsamiais paaiškinimais ir pavyzdžiais
  - Kliento primityvai: atranka (LLM sugeneruoti atsakymai), duomenų užklausa (naudotojo įvestis), registravimas (derinimas/stebėsena)
  - Atnaujinta pagal dabartinius aptikimo (`*/list`), gavimo (`*/get`)ir vykdymo (`*/call`) metodus
- **Protokolo architektūra**: Pristatytas dviejų sluoksnių architektūros modelis
  - Duomenų sluoksnis: JSON-RPC 2.0 pagrindas su gyvavimo ciklo valdymu ir primityvais
  - Transporto sluoksnis: STDIO (vietinis) ir Streamable HTTP su SSE (nuotolinis) transporto mechanizmai
- **Saugos sistema**: Išsamūs saugos principai: aiškus naudotojo sutikimas, duomenų privatumo apsauga, saugus įrankių vykdymas ir transporto sluoksnio sauga
- **Ryšio šablonai**: Atnaujinti protokolo pranešimai, iliustruojantys inicijavimo, aptikimo, vykdymo ir pranešimų srautus
- **Kodo pavyzdžiai**: Atnaujinti kelių programavimo kalbų pavyzdžiai (.NET, Java, Python, JavaScript) kad atspindėtų dabartinius MCP SDK šablonus

#### Sauga (02-Security/) – išsamus saugos pertvarkymas  
- **Atitiktis standartams**: Visiškai atitinka MCP specifikacijos 2025-06-18 saugos reikalavimus
- **Autentifikavimo raida**: Aprašyta raida nuo tinkintų OAuth serverių iki delegavimo išoriniams tapatybės teikėjams (Microsoft Entra ID)
- **Dirbtiniam intelektui būdingų grėsmių analizė**: Išsamiau aptariami šiuolaikiniai DI atakų vektoriai
  - Išsamūs prompt injection atakų scenarijai su realiais pavyzdžiais
  - Įrankių užnuodijimo mechanizmai ir „rug pull“ atakų šablonai
  - Konteksto lango užnuodijimo ir modelio klaidinimo atakos
- **Microsoft DI saugos sprendimai**: Išsamiai aprašyta Microsoft saugos ekosistema
  - AI Prompt Shields su pažangiais aptikimo, išryškinimo ir skirtukų naudojimo metodais
  - Azure Content Safety integravimo šablonai
  - GitHub Advanced Security tiekimo grandinės apsaugai
- **Pažangi grėsmių mažinimo strategija**: Išsamios saugos kontrolės priemonės, skirtos
  - Seansų užgrobimui: MCP būdingi atakų scenarijai ir kriptografiniai seansų ID reikalavimai
  - „Painioto pavaduotojo“ problemoms MCP tarpinių serverių scenarijuose, kai būtinas aiškus sutikimas
  - Prieigos raktų persiuntimo pažeidžiamumams ir privalomoms tikrinimo kontrolės priemonėms
- **Tiekimo grandinės sauga**: Išplėsta DI tiekimo grandinės aprėptis, įskaitant pamatinius modelius, įterpinių paslaugas, konteksto teikėjus ir trečiųjų šalių API
- **Pamatinė sauga**: Patobulinta integracija su įmonių saugos šablonais, įskaitant nulinio pasitikėjimo architektūrą ir Microsoft saugos ekosistemą
- **Išteklių tvarkymas**: Išsamios išteklių nuorodos suskirstytos pagal tipą (Oficiali dokumentacija, standartai, tyrimai, Microsoft sprendimai, diegimo vadovai)

### Dokumentacijos kokybės patobulinimai
- **Struktūruoti mokymosi tikslai**: Patobulinti mokymosi tikslai, apibrėžiant konkrečius ir įgyvendinamus rezultatus 
- **Kryžminės nuorodos**: Pridėtos susijusias saugos ir pagrindinių sąvokų temas jungiančios nuorodos
- **Aktuali informacija**: Atnaujintos visos datos ir nuorodos į specifikacijas, kad atitiktų galiojančius standartus
- **Diegimo gairės**: Abiejuose skyriuose pateiktos konkrečios ir įgyvendinamos diegimo gairės

## 2025 m. liepos 16 d.

### README ir navigacijos patobulinimai
- Visiškai pertvarkyta mokymo programos navigacija faile README.md
- Pakeistos `<details>` žymos prieinamesniu lentelės formatu
- Sukurti alternatyvūs maketai naujame „alternative_layouts“ aplanke
- Pridėti kortelių, skirtukų ir išskleidžiamųjų skilčių navigacijos pavyzdžiai
- Atnaujintas saugyklos struktūros skyrius, įtraukiant visus naujausius failus
- Patobulintas skyrius „Kaip naudotis šia mokymo programa“, pateikiant aiškias rekomendacijas
- Atnaujintos MCP specifikacijos nuorodos į teisingus URL adresus
- Pridėtas konteksto inžinerijos skyrius (5.14) į mokymo programos struktūrą

### Mokymosi vadovo atnaujinimai
- Visiškai peržiūrėtas mokymosi vadovas, kad atitiktų dabartinę saugyklos struktūrą
- Pridėti nauji skyriai apie MCP klientus ir įrankius bei populiarius MCP serverius
- Atnaujintas vaizdinis mokymo programos žemėlapis, kad tiksliai atspindėtų visas temas
- Išplėstinių temų aprašymai papildyti visomis specializuotomis sritimis
- Atnaujintas atvejų analizės skyrius, kad atspindėtų tikrus pavyzdžius
- Pridėtas šis išsamus pakeitimų žurnalas

### Bendruomenės indėlis (06-CommunityContributions/)
- Pridėta išsami informacija apie MCP serverius, skirtus vaizdams generuoti
- Pridėtas išsamus skyrius apie Claude naudojimą VSCode
- Pridėtos Cline terminalo kliento nustatymo ir naudojimo instrukcijos
- Atnaujintas MCP klientų skyrius, įtraukiant visas populiarias klientų parinktis
- Patobulinti indėlio pavyzdžiai, pateikiant tikslesnius kodo pavyzdžius

### Išplėstinės temos (05-AdvancedTopics/)
- Visi specializuotų temų aplankai sutvarkyti, taikant nuoseklius pavadinimus
- Pridėta konteksto inžinerijos medžiaga ir pavyzdžiai
- Pridėta Foundry agentų integravimo dokumentacija
- Patobulinta Entra ID saugos integravimo dokumentacija

## 2025 m. birželio 11 d.

### Pradinis sukūrimas
- Išleista pirmoji MCP pradedantiesiems mokymo programos versija
- Sukurta pagrindinė visų 10 skyrių struktūra
- Navigacijai įdiegtas vizualus mokymo programos žemėlapis
- Pridėti pradiniai pavyzdiniai projektai keliomis programavimo kalbomis

### Pradžia (03-GettingStarted/)
- Sukurti pirmieji serverio įgyvendinimo pavyzdžiai
- Pridėtos gairės, kaip kurti klientus
- Įtrauktos LLM klientų integravimo instrukcijos
- Pridėta VS Code integravimo dokumentacija
- Įgyvendinti Server-Sent Events (SSE) serverio pavyzdžiai

### Pagrindinės sąvokos (01-CoreConcepts/)
- Pridėtas išsamus kliento ir serverio architektūros paaiškinimas
- Sukurta pagrindinių protokolo komponentų dokumentacija
- Dokumentuoti MCP pranešimų šablonai

## 2025 m. gegužės 23 d.

### Saugyklos struktūra
- Inicijuota saugykla su pagrindine aplankų struktūra
- Sukurti kiekvieno pagrindinio skyriaus README failai
- Sukurta vertimo infrastruktūra
- Pridėti vaizdų ištekliai ir diagramos

### Dokumentacija
- Sukurtas pradinis README.md su mokymo programos apžvalga
- Pridėta CODE_OF_CONDUCT.md ir SECURITY.md
- Sukurtas SUPPORT.md su gairėmis, kaip gauti pagalbos
- Sukurta preliminari mokymosi vadovo struktūra

## 2025 m. balandžio 15 d.

### Planavimas ir struktūra
- Pradėtas MCP pradedantiesiems mokymo programos planavimas
- Apibrėžti mokymosi tikslai ir tikslinė auditorija
- Sudarytas mokymo programos planas iš 10 skyrių
- Sukurta pavyzdžių ir atvejų analizės koncepcinė struktūra
- Sukurti pradiniai pagrindinių sąvokų pavyzdžių prototipai

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->