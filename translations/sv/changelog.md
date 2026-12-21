# Ändringslogg&#58; MCP&#45;läroplan för nybörjare

Det här dokumentet dokumenterar alla betydande ändringar som gjorts i Model Context Protocol (MCP) &#45;läroplanen för nybörjare&#46; Ändringarna dokumenteras i omvänd kronologisk ordning (senaste ändringarna först).

## 10 december 2026

### Uppdatera verktyg, modellexempel och beroenden

- Lade till en valfri [övning i lokal kodsökning](./03-GettingStarted/02-client/solution/python/code-lookup/README.md)
  med ett kasserbart kodförråd och en Python&#45;klient och &#45;server via stdio&#46; Den
  förklarar processbehörigheter, lokala cacheminnen och exponering av modelldata&#46;
- Uppdaterade aktuell vägledning för Inspector och körbara kommandon till den korrigerade versionen
  [Inspector 2.18.0](./03-GettingStarted/13-mcp-inspector/README.md).
  Den tidigare versionen 2&#46;17&#46;0 berörs av ett
  [säkerhetsmeddelande från uppströmsprojektet](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
  Historiska valideringsposter behåller de versioner som testades&#46;
- Ersatte exemplen med föråldrade modeller i Foundry Toolbox&#45;konfigurationen
  och [lektionen om direkt generering](./05-AdvancedTopics/mcp-sampling/README.md)
  med `gpt-5.6-sol`&#46; Genereringsexemplet använder Responses API&#58;s resonemang
  i stället för temperatur och förklarar gränserna för antalet utdatatoken&#46;
- Uppdaterade beroendena OpenAI, httpx2 och Azure Identity i berörda exempel&#46;
  Modul 10 kontrollerar nu att låsfilen är konsekvent och validerar frysta `uv` och
  hashverifierade `pip` installationer i CI&#46;
- Låste versionen för modul 11&#58;s `httpx2` till `2.17.1`, kompatibel med den dokumenterade
  Python 3&#46;13&#45;körmiljön, och lade till `aiohttp`, vilket krävs av asynkrona Azure Identity&#46;
- Reparerade [C# klientlektionens](./03-GettingStarted/02-client/README.md)
  länkar till de officiella exemplen på prompts och resurser&#46;

## 5 december 2026

### Åtgärda resultat från granskningen inför offentlig lansering

- Uppdaterade den oföränderliga `cross-spawn` överskrivningen till uppströmsversion 7&#46;1&#46;1
  incheckningen och uppdaterade berörda npm&#45;låsfile för
  [GHSA-w3gc-668g-rf8f](https://github.com/advisories/GHSA-w3gc-668g-rf8f).
  Detta ersätter den tidigare åtgärden för 7&#46;1&#46;0 med anledning av det nyligen publicerade säkerhetsmeddelandet;
  den daterade migreringsposten är oförändrad&#46;
- Tog bort ej godkända baggage&#45;egenskaper innan providerförfrågningar vidarebefordrades
  och avvisade flera klientautentiseringsmetoder vid båda lokala token&#45;
  slutpunkterna&#46; Regressionstester för Python och TypeScript täcker korrigeringarna&#46;
- Uppdaterade Microsoft&#45;mallen för säkerhetsrapportering och ignorerade lokala
  miljövarianter, kapslade byggutdata och pytest&#45;cacheminnen, samtidigt som
  miljömallarna behölls&#46;
- Tog bort tre genererade MCP Apps&#45;filer från källkontrollen&#46; Exemplet visar nu
  hur UI&#45;paketet byggs före start; den rena bygget och
  resurstestet som använder SDK&#58;t återskapar nödvändiga utdata&#46;
- Korrigerade aktuella sammanfattningar av överensstämmelse, uppdaterade README&#45;filens CI&#45;
  bevis för exemplet till den senaste körningen 37/37 på huvudgrenen och ersatte två trasiga mål för Watch
  &#45; och Star&#45;märken&#46; Tidigare daterade granskningsresultat är oförändrade&#46;

### Slutför klientens/överensstämmelsegrind för servern

- Lade till en Python SDK&#45;drivrutin som endast använder loopback för alla 32 obligatoriska klientscenarier från uppströmsprojektet,
  utan baslinje för fel, och behöll trådposter för varje scenario&#46;
- Lade till en negativ klient som måste misslyckas med den exakta kontrollen av saknade metadata&#46;
  Körtester avvisar saknade bevis, oväntade godkännanden och orelaterade fel&#46;
- Korrigerade buffringen av prenumerationssvar i den kanoniska Python&#45;gatewayen och lade till
  metadata för replikidentitet&#46; Fyra kontroller godkänns nu, vilket minskar baslinjen från
  34 till 30; de återstående bristerna anges uttryckligen och påstås inte innebära full överensstämmelse&#46;
- Den efterföljande korrigeringen för loopback&#45;Origin minskar baslinjen till 29 kontroller,
  var och en märkt `not implemented in lesson scope`&#46; Den separata referens&#45;
  fixturen klarar 37/37 obligatoriska serverscenarier utan baslinje; dess
  resultat intygar inte att lektionsexemplet med basketkorgar uppfyller kraven&#46;
- Uppdaterade [dokumentationen för grinden](./.github/conformance/README.md), testning av
  lektionen, funktionsmatrisen och implementeringsrapporten&#46; Detta ersätter det
  tidigare påståendet om en grind enbart för servern; de historiska resultaten finns kvar i Git&#45;historiken&#46;

### Bevara daterade bevis på fjärrinteroperabilitet

- Lade till [trådobservationer från Microsoft Learn](./03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md):
  en avvisad upptäcktsprob i juli och en separat, uttrycklig äldre anslutning
  som förhandlade fram 2025&#45;06&#45;18 och listade verktyg&#46; Inga verktygsanrop eller autentiseringsuppgifter&#46;
- Lade till en valfri observatör och fem offline&#45;tester som avvisar tyst nedgradering,
  skiljer på auktoriseringsfel och förhindrar att en äldre katalog beskrivs som
  bevis från juli&#46; Exempel&#45;CI kör även om testerna när en insamling ändras&#46;
- Uppdaterade funktionsmatrisen och implementeringsrapporten, men behöll
  reservationerna för Foundrys värdbaserade slutpunkt och observationen från 3 december&#46;

## 4 december 2026

### Täppa till produktionsbristerna i beslutsunderlaget

- Lade till praktiska laborationer, var och en med lokala fixturer och negativa tester&#58;
  - [Beständiga Tasks](./05-AdvancedTopics/mcp-tasks/README.md)&#58; valfria,
    beständiga handtag, `tasks/update` indata, avsikt att avbryta och en
    annan anropare nekas&#46;
  - [Gateway&#45;policy](./05-AdvancedTopics/mcp-gateway-policy/README.md):
    routning och `Mcp-Param-*` rubriker kontrollerade mot brödtexten, upptrappning av behörighetsomfång,
    och W3C&#58;s spårningskontext&#46;
  - [Valbar modul om företagsautentisering](./05-AdvancedTopics/mcp-enterprise-auth/README.md):
    användardelegering, klientautentiseringsuppgifter och EMA ID&#45;JAG&#45;utbytet, med
    tre skilda målgrupper&#46;
  - [Upptäckt är inte förtroende](./06-CommunityContributions/discover-vs-trust/README.md):
    lokal `server.json` validering, Beta&#45;tillägg märkta med sitt stadium och en
    valbar Skills&#45;modul som jämför en betrodd färdighet med en ändrad&#46;
  - [Migrera en motpart från november](./03-GettingStarted/20-migrate-legacy-peer/README.md):
    gamla och nya spår, ett fel vid tyst nedgradering och ett migreringskort
    för varje språk&#46; Lösningar i Python, TypeScript, C#, Rust och Java använder samma frysta motparter med sitt eget SDK, och var och en visar att ett behörighets&#45;
    fel aldrig väljer den äldre versionen&#46;
    Två verkliga repliker
  - [och](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md)
    verktygsdesign [Utökade befintliga lektioner&#58;](./08-BestPractices/tool-design/README.md).
- 3&#46;18 får ett samtyckesflöde med URL&#45;läge&#46;
  - 3&#46;19 får deduplicering på applikationsnivå och en trådloggare&#46;
  - 5&#46;4 börjar nu med uttryckliga argument, resurs&#45;URI&#58;er och auktorisering&#46;
  - 5&#46;6 har fått den nya titeln ”Anropa en modell direkt”&#46;
  - Livscykelmeningarna i 3&#46;2 och 3&#46;13 påstår inte längre att det alltid finns en första
  - begäran&#46;
    Portade lektionen om den tillståndslösa kärnan till Java och Rust och lektionen med flera rundresor
- till Java&#46; Alla fem språk spelar nu upp samma delade trådtranskript i
  exempel&#45;CI&#46;
  Upptäckte att TypeScript SDK 2&#46;4&#46;0&#58;s
- slutar kontrollera protokollversionen `serveStdio` efter den första moderna begäran&#46; Det tillståndslösa TypeScript&#45;exemplet för kärnan
  lägger till en märkt kontroll för varje begäran som returnerar
  , och `-32022`migreringskortet för TypeScript
  [förklarar varför&#46;](./03-GettingStarted/20-migrate-legacy-peer/cards/typescript.md)
  Uppdaterade C
- exemplen och testerna från# 2&#46;4&#46;0 till 2&#46;4&#46;1&#46; `ModelContextProtocol` Lade till ett arbetsflöde för överensstämmelse från uppströmsprojektet, låst till
- &#46; Det kör servern i lektion 3&#46;17
  `@modelcontextprotocol/conformance@0.2.0-alpha.12`mot en registrerad baslinje med kända fel, kräver att en fixturserver klarar
  alla obligatoriska scenarier och kräver att en avsiktligt trasig server
  underkänns i versionskontrollerna&#46;
  Uppdaterade
- &#58; omfattningen 00–12, den daterade SDK&#45;matrisen och `AGENTS.md`skillnaden mellan Inspector, paketåterställning och resultat av överensstämmelsekontroller&#46;
  Lade till TypeScript&#45;porteringar av
- laborationen om cachelagring
  [laborationen om gateway&#45;policy](./04-PracticalImplementation/caching/typescript/README.md),
  och kärnkonceptet i den [valbara modulen om företagsautentisering](./05-AdvancedTopics/mcp-gateway-policy/README.md),
  Var och en körs i exempel&#45;CI&#46;
  [Lade till infångade spår till](./05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/README.md).
  direktuppspelning i realtid
- och [sidoprogram för tillförlitlighet](./05-AdvancedTopics/mcp-realtimestreaming/README.md)
  ”fråga igen senare”, ”meddela mig när katalogen ändras” och ”berätta hur det här [går med begäran”, sida vid sida, med ett felspår vardera&#46;](./08-BestPractices/reliability-sidecars/README.md):
  Lade till en
  funktionsmatris
- som anger bevisen, eller en orsak till att något är OBESTYRKT, för varje språkcell&#46; [Lägg till laborationer om prenumerationer och cachelagring](./03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md)
  Lade till

### lektion 3&#46;19

- i [Python&#58; en](./03-GettingStarted/19-subscriptions/README.md) ström med ett resursfilter, det
  bekräftade filtret och prenumerations&#45;ID&#58;t, tömning av cacheminnet när `subscriptions/listen` servern stängs ned på ett ordnat sätt och återanslutning med ny hämtning eftersom missade
  händelser inte spelas upp på nytt&#46; Åtta SDK&#45;tester körs i CI, inklusive plötslig transport&#45; `ResourceUpdated`,
  EOF, en ny anslutning, avstämning av inaktuellt cacheminne och uppdateringar efter återhämtning&#46;
  Lade till
  laborationen om cachelagring
- i [modul 4&#58;](./04-PracticalImplementation/caching/README.md) och
  ledtrådar, `ttlMs` cachelägen, `cacheScope` tömning av inaktuella markörer och partitionerade delade lagringsutrymmen&#46; Privata cache&#45; `use`/`refresh`/`bypass` partitioner omfattar den validerade autentiseringsuppgiften och den effektiva auktoriserings&#45;
  kontexten, inte bara ett användar&#45;ID&#46; Regressionstester täcker minskade behörighetsomfång, tokenrotation,
  policyändringar och ändringar av klientorganisation för samma subjekt&#46;
  Korrigerade Inspector&#45;meddelandeloggen
  ett upptäcktsförst&#45;exempel, inte en
- obligatorisk handskakning (, klientlektionens
  anteckningar om)och upptäckt, säkerhetslektionens `ping` krav och förstärkningsåtgärder för OAuth samt
  formuleringarna om prenumerationsåterhämtning och tilläggsstadier i guiden från 2026&#45;07&#45;28&#46; `_meta` Bästa praxis anger nu
  resultattypen från Tasks&#45;tillägget&#46;
  Vidarebefordra segmenterade begäranden genom den nya gatewayen `task` Korrigerade att TypeScript&#45;gatewayen i lektion 3&#46;17 returnerade HTTP 500 för giltiga segmenterade

### begäranden genom att ta bort den inkommande transfer&#45;encoding&#45;rubriken innan den buffrade

- brödtexten vidarebefordras&#46; Tester mellan repliker skickar nu segmenterade begäranden direkt
  genom varje språks gateway, utan testloggaren&#46;
  Korrigera beroendet som startar processer i nya exempel
  Låste de transitiva beroendena i båda nya TypeScript&#45;exemplen för

### till

- den verifierade uppströmsincheckningen för version 7&#46;1&#46;0, i enlighet med befintliga exempel&#46; `cross-spawn` Detta åtgärdar
  injektion av kommandon i Windows&#45;batchfiler
  och [injektion av Windows&#45;argument](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
  utan att ändra MCP SDK&#45;versionerna&#46; [Lägg till exempel på begäranden om flera rundresor](https://github.com/advisories/GHSA-m6qr-m48x-3xhh)
  Lade till

### lektion 3&#46;18

- i [Python, TypeScript och C](./03-GettingStarted/18-multi-round-trip/README.md) &#58; val av icke&#45;känslig stil med uttryckliga användar&#45;
  beslut, skyddat tillstånd, nya ID&#58;n för återförsök och exakt återgivning av tillstånd&#46;#Lade till kontroller av funktioner, godkännande
  avböjande
- avbrytande, felaktig indata, manipulering, utgångstid,/anroparens/argumentbindning och uppspelning mot faktiska SDK&#45;servrar och
  klienter&#46; Förhandsvisningen är skrivskyddad; tillståndsskydd innebär inte att tillståndet bara kan användas en gång&#46;/Länkade de nya lektionerna om begäranden och uttrycklig kontext från
  ersättningsanteckningen för Sampling
- Exempel med direktleverantörer är fortfarande den rekommenderade ersättningen för generering&#46;
  [Lägg till moderna tillståndslösa exempel](./03-GettingStarted/14-sampling/README.md).
  Lade till

### lektion 3&#46;17

- i Python, [TypeScript och C](./03-GettingStarted/17-stateless-core/README.md) &#58; faktisk upptäckt, oberoende metadata för begäranden, uttryckliga
  handtag för korgar knutna till anroparen, tillåtelselistebaserade dokument och två SDK&#45;lyssnare#bakom en round&#45;robin&#45;gateway&#46;
  Lade till tester av trådkommunikation och SDK&#45;klienter för fortsättning mellan repliker, ägarskap,
  konsekventa rubriker, versionsfel och privata cacheledtrådar&#46; Exemplet använder
- undervisningsidentiteter via loopback och delad lagring i processen, inte produktions&#45;
  autentisering eller distribuerad beständig lagring&#46;
  Korrigera sårbara dotenv&#45;beroenden
  Uppdaterade Python&#45;lösningarna för modellklienter och begränsad autentisering från

### till

- , den första korrigerade versionen för
  `python-dotenv==1.2.1` CVE&#45;2026&#45;28684 `1.2.2`Säkerhetsmeddelandet gäller följning av symboliska länkar vid
  [omskrivning; dessa](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
  exempel läser in miljöfiler i stället för att anropa de berörda skriv&#45;API&#58;erna&#46; `.env` De två andra dotenv&#45;aviseringarna gällde manifest för lektion 3&#46;14 som tagits bort i
  borttagningslagret&#46; GitHub rapporterar nu aviseringarna 1602
- och 1603 som åtgärdade efter att borttagningarna
  nått standardgrenen; de avfärdades inte manuellt&#46;/Ta bort ogiltiga fristående MCP&#45;exempel
  Tog bort den överblivna Rust&#45;klientlistningen&#58; dess äldre livscykel och obefintliga

### sökväg till motsvarande exempel ersätts av den körbara

- moderna Rust&#45;klienten
  Tog bort fristående Sampling&#45;kod, produktuppgift och
  [duplicerad jämförelse med direktleverantör från lektion 3&#46;14&#46; Sampling är fortsatt föråldrat, även](./03-GettingStarted/02-client/solution/rust/README.md).
- i MRTR;
  det här ersattes av
  länkar till klienter med direktleverantörer, direktgenerering och aktuell begärandehantering&#46; [ersättningen](./03-GettingStarted/14-sampling/README.md)
  länkar till klienter med direktleverantörer, direktgenerering och aktuell begärandehantering&#46;
- Uppdaterad navigering och medlemskap i exempelsviten. Kontinuitetsintegritet,
  utgångstid, begärans/bindning till anropare och replay-kontroller finns fortfarande i en
  testfixtur som endast används för elicitering; ingen inaktuell Sampling-payload behövs.
- Bevarade [lektionen om vad som har ändrats](./01-CoreConcepts/mcp-2026-07-28.md),
  lektionerna i modul 05 om explicit kontext och direkt generering samt de historiska
  posterna nedan. Inga SDK-versioner ändrades och inget nytt kursprov lades till.
- Översättningsfilerna redigerades inte. Exakta borttagningar, ersättningslänkar,
  valideringsbegränsningar och källor för återskapande finns dokumenterade i
  [migreringsloggen](./working/mcp-2026-07-28-migration.md#removal-ledger).

### Granskning av MCP-exempelmigreringen 2026-07-28

En granskning av samtliga exempel mot [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)
visade att arkivet redan använde mål-SDK:erna, så migreringen är liten. Den
fullständiga inventeringen och resultaten finns i
[arbetsdokumentet/mcp-2026-07-28-migration.md](./working/mcp-2026-07-28-migration.md).

- **Databaslabbservern (`11-MCPServerHandsOnLabs/solution`)** använder inte längre
  SDK:ns inaktuella hjälpfunktion för protokolloggar. Rapportverktyget loggar ett sanerat
  radantal till stderr via Pythons `logging` modul, eftersom loggnings-
  funktionen är inaktuell i 2026-07-28. Wire-testerna och den engelska labb-
  texten uppdaterades för att stämma överens, och testsviten klarar nu av att behandla varningar om inaktuella funktioner
  som fel.
- **TypeScript-stdio-servern (`03-GettingStarted/05-stdio-server/solution/typescript`)**
  har nu en paketbeskrivning som anger specifikationen 2026-07-28 i stället för 2025-11-25.
  Koden använde redan den moderna `serveStdio` ingångspunkten.
- Inga SDK-versioner ändrades; de befintliga versionslåsningarna motsvarar redan de aktuella målen.

## 3 december 2026

Posterna för detta datum visas med de senaste först.

### Täckning för Microsoft Foundry Toolbox (faserna 1–3)

Slogs samman den 3 december 2026 som tre staplade PR:er:
[#1335](https://github.com/microsoft/mcp-for-beginners/pull/1335) (fas 1),
[#1336](https://github.com/microsoft/mcp-for-beginners/pull/1336) (fas 2) och
[#1337](https://github.com/microsoft/mcp-for-beginners/pull/1337) (fas 3),
där varje fas bygger vidare på den föregående.

- **Förklarade skillnaderna mellan Foundry Toolkit, Toolbox och MCP-bryggan** i lektion 3.7 och
  lektion 5.13. Lade till korslänkade ordlisteposter för Foundry Toolkit, Foundry
  Toolbox och MCP-bryggan, vilket utökade
  [ordlistan](./00-Introduction/glossary.md) till 45 termer (#1335).
- **Lade till den valfria lektionen 3.16,
  [Vad är Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md)**,
  märkt *Valfri – moln krävs*. Den visar verktygen i en toolbox med MCP
  Inspector och en Python-klient, förklarar att `require_approval=always`
  inte blockerar ett anrop vid slutpunkten och innehåller steg för rensning. Offline-
  tester finns i `03-GettingStarted/tests/python/test_toolbox.py`; livekörningar
  mot en verklig toolbox genomfördes inte (#1336).
- **Lade till den valfria lektionen 5.18,
  [Agent med Foundry Toolbox som värd](./05-AdvancedTopics/mcp-foundry-toolbox/README.md)**,
  märkt *Valfri – moln krävs*, med endast Python- och .NET-exempel. En
  anropare frågar användaren innan ett verktyg som kräver godkännande används och nekar om ingen
  kan svara. Lektionen behandlar även versionslåsning, verktygssökning och
  inloggning på användarens vägnar, märker förhandsversioner och innehåller
  steg för rensning. Godkännandetester offline körs i CI (med pytest för Python och en
  .NET-rökningstestare); livekörningar mot en verklig toolbox genomfördes inte
  (#1337).
- **Angav båda lektionerna som *Valfri – moln krävs*** i rotens README,
  studiehandledningen och lektionslistorna för modul 03 och modul 05. Varje post
  anger att lektionen kräver betalda (Azure-resurser). Registret för exempelvalidering
  (`.github/samples.json`) omfattar nu Python-exemplet från lektion 3.16 och
  .NET-projekten från lektion 5.18, och Dependabot kontrollerar NuGet-paket under
  `05-AdvancedTopics`.
- **Validering av huvudgrenen:** Vid `main` incheckning `8c13e61`,
  [valideringskörningen för exempel](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199705659)
  klarade alla 31 jobb (ett urvalsjobb och 30 jobb för exempelprojekt). Dessa
  omfattar Python-testerna för modul 03, som täcker lektion 3.16, samt jobben för Python och .NET i lektion 5.18. Körningen av
  CodeQL
  [klarade alla sex språkanalyser. Exempelvalideringskörningarna för de två tidigare](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199704093)
  sammanfogningsincheckningarna avbröts eftersom arbetsflödet avbryter en pågående körning
  när en nyare push anländer. Exempeltesterna körs offline; inga använde en live-
  toolbox, Azure-resurser eller en distribuerad modell.
  Kompatibiliteten mellan Toolbox och MCP
- har inte testats i den här `2026-07-28` kursen. Uppföljningsärendet,
  , markerades som
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)stängt med en anteckning om att validering följs upp med Toolbox-
  teamet. Inget resultat från kompatibilitetstester dokumenteras här.
  Engelska källändringar kräver automatisk nyöversättning, inklusive den nya
- lektionen och exempelns README-filer. Genererade översättningar och översatta bilder
  redigerades inte.
  Nybörjarens läranderesa och aktuell status

### Slogs samman i PR:er

till och med [#1318](https://github.com/microsoft/mcp-for-beginners/pull/1318)
, en [#1332](https://github.com/microsoft/mcp-for-beginners/pull/1332)PR per område. Detta var huvudsakligen en dokumentationsändring, men fyra av PR:erna ändrade även
kod, anteckningsböcker eller tester
som listas nedan (Riktade om rotens README).

- **mot en snabbstart, lärandemål, en läranderesa i fem steg,** uppskattningar av nivå och tidsåtgång samt nödvändiga förkunskaper.
  Information om underhållarstatus flyttades från elevtexten till den här
  ändringsloggen och
  åtgärdsrapporten [Lade till en ordlista](./REMEDIATION_REPORT.md).
- **med 42 centrala termer i** och uppdaterade
  [`00-Introduction/glossary.md`](./00-Introduction/glossary.md) den
  studiehandledningen [med lärvägar, inklusive en](./study_guide.md) snabbspårsväg
  00, 01, 03.01, 03.02, 03.13 och därefter 02 (med tidsuppskattningar.) Reviderade alla 13 moduler
- **för nybörjare, med tydligare mål, (00-12)** förkunskaper och nästa steg. Varje modul-PR listar de engelska källor som
  ändrats.
  Ändrade kod och tester tillsammans med lektionerna
- **Verktygsanrop som föreslås av modellen kräver nu godkännande i LLM-klientlösningarna:**
  - för alla fem språk, och lektionen om MCP Apps beskriver kontrollerna
    TypeScript-lösningen för enkel autentisering hanterar tokenfiler i en separat
    (#1332).
  - modul och har token-tester
    Lade till ett Python-test för kalkylatorn (#1332).
  - och ett
    (`03-GettingStarted/samples/python/test_calculator.py`, #1325) dokumenttest för databaserlabbet
    Reviderade två anteckningsböcker för modul 05
    (`11-MCPServerHandsOnLabs/solution/tests/test_documents.py`, #1329).
  - och uppdaterade register för exempelvalidering (#1323) och dess tester
    Validering av huvudgrenen (`.github/samples.json`) Vid (#1332).
- **incheckning:** , `main` valideringskörningen för exempel `5fea3b7`klarade alla 29 jobb
  [ett urvalsjobb och 28 jobb för exempelprojekt](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840)
  , och (CodeQL-körningen)klarade alla sex språkanalyser. Antalen gäller endast dessa arbetsflöden.
  [De bevisar inte att varje lektionskodsnutt körs och omfattar inte live-](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357)
  leverantörer, grafiska verktyg eller hjälpmedelsteknik, sekretess för tokenfiler i Windows
  eller att säkerhetsaviseringar har stängts.
  Engelska källändringar kräver automatisk nyöversättning. Inga översättningsändringar
  har tillkommit sedan den 2 december, så översatta kopior kan släpa efter dessa
- uppdateringar. Genererade översättningar och översatta bilder redigerades inte.
  MCP-migrering 2026-07-28, CI-täckning och beroendeuppdateringar
  Slogs samman den 3 december 2026 i PR:er

### till och med

Migrerade förstapartlektioner och exempel i modulerna 00–12
[#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) till MCP
[#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302).

- **: tillståndslösa begäranden,** , begäransmetadata,
  `2026-07-28`och uppdaterad vägledning om auktorisering och säkerhet. Modul- `server/discover`PR:er:
  `resultType`samt
  Ersatte föråldrade eller ej stödda exempel [#1293](https://github.com/microsoft/mcp-for-beginners/pull/1293) (00),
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
  [#1283](https://github.com/microsoft/mcp-for-beginners/pull/1283) (11)på påhittade API:er, äldre
  [#1288](https://github.com/microsoft/mcp-for-beginners/pull/1288) (12).
- **sidokanaler samt ej underbyggd statistik och efterlevnadspåståenden** (med
  körbara, aktuella exempel.) Slog samman de modulavgränsade beroendeuppdateringarna
  för modulerna 02, 03, 04 och
- **, samt** . Modul 04:s
  10 ([#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278),
  [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279),
  [#1282](https://github.com/microsoft/mcp-for-beginners/pull/1282)fullständiga migrering i
  [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277))1301 ersätter den minimala
  uppdateringen i 1282. #Lade till validering av exempel och uppdateringstäckning #i
- **PR** : ett
  [exempelregister, inbyggd validering filtrerad efter filsökväg, manifestupptäckt och #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281)Dependabot-täckning. Den lade även till
  åtgärdsrapporten
  Saknade kommandon, avslut med felkod och tom testupptäckt leder till fel i stället för att [hoppas över.](./REMEDIATION_REPORT.md).
  Slog samman uppdateringarna av historiska dokument
  i
- **PR** Slog samman rutinmässiga beroendeuppdateringar
  [2.1.0 i #1280](https://github.com/microsoft/mcp-for-beginners/pull/1280).
- **CIMD-:** `@modelcontextprotocol/node` DCR-autentiseringsexemplet
  , Spring Boot starter parent 4.2.0/samt pydantic, httpx och python-dotenv (#1304)1314 till och med (#1313),
  Sammanslagna patchar bekräftar inte att GitHubs säkerhetsaviseringar är stängda. (#Underhållare bör bekräfta aviseringarnas status, hemlighetsskanning och effektiva #1317).
- CodeQL-inställningar med behörig åtkomst till fliken Security. Detaljerna ska inte finnas i den här
  offentliga filen.
  Historisk baslinje och navigering till åtgärder
  Markerade

### granskningsrapporten

- som en historisk baslinje från den 2 december [utan att skriva om dess ursprungliga antal eller resultat för exemplen.](./AUDIT_REPORT.md) Länkade till
  åtgärdsrapporten
- för efterföljande [ändringar, aktuell verifieringstäckning och återstående hinder. Detta](./REMEDIATION_REPORT.md) kompanjondokument slogs samman i
  PR
  Förtydligade ansvarsområden för värd, klient, server och modell i rotens
  [README och studiehandledningen. SDK-versioner i sig bekräftar inte överensstämmelse. #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281).
- Dokumenterade den tidiga, sidindelade ögonblicksbilden av Dependabot-aviseringar från den 3 december
  returnerade poster, varav en redan hade åtgärdats
- som historisk, inte som den aktuella (185
  aviseringens status. Öppna patchar innebär inte att ärenden faktiskt har stängts; oåtkomliga inställningar för hemlighetsskanning) och säkerhet är fortfarande overifierade.
  2 december 2026
  Valideringsgranskning och protokollförtydliganden

## Lade till en daterad

### granskningsrapport

- med en baslinje från officiella källor, [en exempelöversikt, observerade kommandresultat, täckningsluckor och](./AUDIT_REPORT.md) prioriterat uppföljningsarbete. Detta är en partiell granskning, inte ett säkerhetsgodkännande
  eller ett påstående om att alla exempel fungerar.
  Korrigerade
  MRTR-exemplet, obligatoriska resultat- och cachefält,
- borttagningar av transport, upptäcktskrav och kontroller av utfärdare i auktoriseringssvar `2026-07-28` . Förtydligade integritetsskydd och bindning till anropare för återgiven status.
  Skilde mellan avsiktligt bevarade äldre SDK-exempel och aktuellt SDK-
  stöd och korrigerade etiketterna Tasks och SSE i studiehandledningen.
- Skilde mellan avsiktligt bevarade äldre SDK-exempel och aktuellt SDK-stöd och korrigerade studiehandledningens etiketter för Tasks och SSE.
  Skilde mellan avsiktligt bevarade äldre SDK-exempel och aktuellt SDK-stöd och korrigerade studiehandledningens etiketter för Tasks och SSE.
- Förberedde separata korrigeringar av modulavgränsade beroenden och kalkylatorn; deras
  verifierings- och sammanslagningsstatus dokumenteras i granskningsrapporten och, för den
  senare migreringen, i [åtgärdsrapporten](./REMEDIATION_REPORT.md).
- Sammanslogs också den 2 december: Python-klienten följer nu verktygskatalogens
  paginering ([#1270](https://github.com/microsoft/mcp-for-beginners/pull/1270)),
  trasiga länkar till resurser för avancerad säkerhet korrigerades
  ([#1271](https://github.com/microsoft/mcp-for-beginners/pull/1271)), Python-
  exemplen anpassades till versioner av MCP SDK som stöds
  ([#1272](https://github.com/microsoft/mcp-for-beginners/pull/1272)), och
  rutinmässiga beroendeuppdateringar genomfördes (#1257 till #1269 och #1273 till
  #1276).
- Engelska källändringar behöver översättas automatiskt på nytt. Genererade översättningar
  och översatta bilder redigerades inte.

## 9 september 2026

### MCP 2026-07-28 – slutlig specifikationsanpassning

Uppdaterade den engelska läroplanen från vägledning för releasekandidaten och `2025-11-25`
baslinjen till den slutliga MCP- `2026-07-28` specifikationen.

- **Uppdaterade**: hänvisningar till aktuell version, specifikationslänkar, vägledning om tillståndslösa
  förfrågningar, `server/discover`Streamable HTTP-huvuden och Tasks-tilläggets
  livscykel i 38 engelska dokumentationsfiler.
- **Korrigerade**: Elicitation använder nu `elicitation/create`Sampling använder
  `sampling/createMessage`, och `InputRequiredResult.resultType` använder
  `"input_required"`.
- **Ersatte**: den felaktiga lektionen om Root Context-konversationstillstånd med en
  protokollenlig Roots-lektion som behandlar informativa filsystemstips, det
  aktuella flerrundeflödet, säkerhetsgränser och migreringsalternativ.
- **Förtydligade**: Roots, Sampling, Logging och Dynamic Client Registration är
  föråldrade i `2026-07-28`, med rekommenderade ersättningar och tidigaste
  datum för borttagning dokumenterade.
- **Märkte upp**: exempel som fortfarande är beroende av MCP `2025-11-25`, HTTP+SSE,
  initieringshandskakningar eller protokollsessioner som äldre
  kompatibilitetsexempel i stället för att presentera dem som aktuella implementationer.
- **Säkerhetsvägledning**: Uppdaterade de fristående säkerhetsguiderna så att de använder
  auktorisering per förfrågan och explicita referenser till applikationstillstånd i stället för
  borttagna protokollsessions-ID:n. Client ID Metadata Documents är nu den
  föredragna registreringsvägen, och DCR dokumenteras endast för kompatibilitet.
- **Stödmaterial**: Uppdaterade studiehandledningen, checklistan för bidragsgivare,
  Publora-fallstudien och APIM-fallstudien. APIM-genomgången rekommenderar nu dess
  aktuella Streamable HTTP- `/mcp` slutpunkt i stället för den föråldrade `/sse`.
- **Kanoniska länkar**: Ersatte inaktuella och utkastade specifikations-URL:er i engelsk
  käll-Markdown med versionshanterade `2026-07-28` länkar, samtidigt som explicita
  länkar till äldre versioner bevarades där ett exempel fortfarande är låst till äldre verktyg.
- **Stabila filnamn**: Bytte namn på guiden till den slutliga specifikationen och två säkerhets-
  guider för att ta bort suffix för releasekandidat och årtal, och uppdaterade sedan alla engelska
  hyperlänkar till deras stabila sökvägar.
- **Nytt auktoriseringsexempel**: Lade till en testad
  [TypeScript-baserad MCP- `2026-07-28` resursserver](./02-Security/samples/cimd-dcr-auth/README.md)
  som jämför föredragna Client ID Metadata Documents med den föråldrade reservlösningen Dynamic
  Client Registration. Exemplet innehåller RFC 9728-identifiering, JWKS-
  validering, omfång per verktyg, tolv tester och en konfigurationsgenomgång för Auth0.
- **Översättningens omfattning**: Endast engelska källfiler redigerades; genererade
  översättningar och översatta bilder förblir oförändrade eftersom de översätts automatiskt.

## 29 juli 2026

### Nytt tillägg till modul 08: tillförlitlighetssidoverktyg och säkra återförsök

Lade till en leverantörsneutral kompletterande lektion för MCP-verktyg som skapar effekter
i den verkliga världen, anpassad till den slutliga `2026-07-28` specifikationen.

- **Nytt**: Den [kompletterande lektionen om tillförlitlighetssidoverktyg][reliability-sidecar]
  använder en berättelse om ett supportärende, två Mermaid-diagram och ett flödesschema för beslut om återförsök
  för att förklara stabila operationsnycklar, atomär hantering av dubbletter,
  avstämning, bevis och gränsen för Tasks-tillägget.
- **Nytt**: En övning i felinjektion med Python-standardbiblioteket och SQLite
  använder separata operations- och ärendelager för att demonstrera att ett svar går förlorat
  efter att en extern effekt har genomförts. Sex deterministiska tester omfattar naiv
  duplicering, skyddad återställning efter omstart, konflikter i nyttolaster, cachade resultat,
  aktiva anspråk och samtidig hantering av dubbletter.
- **Uppdaterat**: Modul 08 länkar nu till den kompletterande lektionen, identifierar den
  slutliga `2026-07-28` modellen för tillståndslösa förfrågningar, skiljer mellan OpenTelemetry-
  observerbarhet och den föråldrade MCP-loggningsfunktionen och begränsar dess
  generiska exempel på återförsök till skrivskyddade operationer.
- **Valfritt**: Lektionen kopplar sina portabla koncept till en taggad implementation från communityn
  utan att göra den värdbaserade tjänsten eller ett nätverksanrop till en del av
  övningen.

[reliability-sidecar]: ./08-BestPractices/reliability-sidecars/README.md

## 2 juli 2026

### Ny lektion: MCP-specifikationens releasekandidat 2026-07-28

Lade till en genomgång av den kommande `2026-07-28` releasekandidaten för MCP-specifikationen (som tillkännagavs den 21 maj 2026; slutlig version planerad till den 28 juli 2026), sammanfattad från [det officiella blogginlägget med tillkännagivandet](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/). Läroplanens baslinje förblir **MCP Specification 2025-11-25** tills den nya versionen släpps, så detta presenteras som framåtblickande vägledning snarare än en omskrivning av befintliga lektioner.

- **Nytt**: [01-CoreConcepts/mcp-2026-07-28.md](./01-CoreConcepts/mcp-2026-07-28.md) — en fullständig lektion som behandlar protokollets tillståndslösa kärna (borttagningen av `initialize` handskakningen och `Mcp-Session-Id`), de nya `Mcp-Method`/`Mcp-Name` routningshuvudena, `ttlMs`/`cacheScope` cachningsmetadata, W3C Trace Context i `_meta`, det formella ramverket Extensions (MCP Apps och det nya Tasks-tillägget), sex SEP:er för förstärkt auktorisering, att Roots föråldras/Sampling/Logging samt övergången till fullständigt JSON Schema 2020-12 för verktygsscheman.
- **Uppdaterade** med framåtblickande hänvisningar till den nya lektionen:
  - [01-CoreConcepts/README.md](./01-CoreConcepts/README.md): anteckning om protokollversion, avsnitten Sampling/Roots/Logging/Tasks och ”Vad händer härnäst?”
  - [02-Security/README.md](./02-Security/README.md): hänvisning om förstärkt auktorisering
  - [03-GettingStarted/06-http-streaming/README.md](./03-GettingStarted/06-http-streaming/README.md): hänvisning om tillståndslös transport
  - [03-GettingStarted/14-sampling/README.md](./03-GettingStarted/14-sampling/README.md): hänvisning om att Sampling föråldras
  - [05-AdvancedTopics/mcp-protocol-features/README.md](./05-AdvancedTopics/mcp-protocol-features/README.md): hänvisning om att Logging föråldras och om Tasks-tillägget
  - [05-AdvancedTopics/mcp-transport/README.md](./05-AdvancedTopics/mcp-transport/README.md): tillståndslös/hänvisning om sessionsroutning
  - [README.md](./README.md): anteckning om ”Framåtblick” i specifikationsavsnittet och en ny `1.1` post i tabellen över läroplansmoduler
  - [study_guide.md](./study_guide.md): framåtblickande punkt under översikten över grundläggande koncept och en daterad tilläggsanteckning
  - [03-GettingStarted/11-simple-auth/README.md](./03-GettingStarted/11-simple-auth/README.md): hänvisning om `mcp-session-id` transportkartan före modellen för tillståndslösa förfrågningar
  - [05-AdvancedTopics/README.md](./05-AdvancedTopics/README.md): hänvisning i modulöversikten om Root Contexts/Sampling-funktioner som föråldras och Tasks-tillägget
  - [05-AdvancedTopics/mcp-security/README.md](./05-AdvancedTopics/mcp-security/README.md): hänvisning om förstärkt auktorisering

## 24 juni 2026

### Ny lektion: Använda MCP i Copilot-appen

- [Verktygsavsnitt](./12-tooling/README.md) Lade till ett verktygsavsnitt.
- [MCP i Copilot-appen](./12-tooling/01-copilot-app/README.md)

## 16 juni 2026

### Anpassning till MCP-specifikationen och validering av exempel

Validerade läroplanen mot den aktuella **MCP Specification 2025-11-25** och de senaste officiella SDK:erna, korrigerade sedan de återstående inaktuella hänvisningarna till specifikationen och bekräftade att kärnexemplen fortfarande kan byggas och köras.

#### Korrigeringar av specifikationsversioner (2025-06-18 / 2025-03-26 → 2025-11-25)

Uppdaterade engelskt innehåll där det fortfarande påstods att en äldre specifikationsversion var den *aktuella/senaste* standarden och styrde om länkar till de kanoniska `modelcontextprotocol.io` sökvägarna för specifikationerna:
- **05-AdvancedTopics/mcp-security/README.md**: Uppdaterade banderollen ”Aktuell standard”, introduktionen, rubriken om grundläggande säkerhetsprinciper, rubriken om obligatoriska krav, avsnittet om Microsoft Entra ID, länkarna under Referenser och resurser samt den avslutande säkerhetsnotisen (8 hänvisningar) till 2025-11-25
- **05-AdvancedTopics/mcp-transport/README.md**: Uppdaterade specifikationslänken under Ytterligare resurser och banderollen ”Aktuell standard” till 2025-11-25
- **05-AdvancedTopics/mcp-realtimesearch/README.md**: Ersatte den inaktuella `2025-03-26` länken till security-and-trust med den aktuella sidan med säkerhetsrekommendationer för 2025-11-25
- **03-GettingStarted/14-sampling/README.md**: Uppdaterade länken till den officiella dokumentationen för Sampling till 2025-11-25
- **03-GettingStarted/05-stdio-server/README.md**: Uppdaterade hänvisningen i presens till ”aktuell MCP-specifikation” och specifikationslänken under Ytterligare resurser till 2025-11-25 (historiska anteckningar om SSE-föråldring lämnades intakta för att bevara korrektheten)

#### Validering av exempel mot aktuella SDK:er

- **TypeScript (03-GettingStarted/01-first-server/solution/typescript)**: `npm install` löste beroenden `@modelcontextprotocol/sdk@1.29.0`; `tsc --noEmit` godkändes utan typfel — befintliga `McpServer`/`StdioServerTransport` API:er är fortsatt giltiga
- **Python (03-GettingStarted/01-first-server/solution/python)**: Validerades i en isolerad `.venv` med `mcp[cli]` (1.27.2); `py_compile` godkändes och `FastMCP.list_tools()` returnerade korrekt `add` och `subtract` verktyg
- Bekräftade att alla exempelversioners `@modelcontextprotocol/sdk` versionsintervall (`>=1.26.0` / `^1.26.0` / `^1.27.0`) löses utan problem till den aktuella `1.29.0` utan brytande API-ändringar

#### Anpassning av beroendeversioner (att täppa till versionsglapp)

Uppgraderade inaktuella SDK-versioner så att varje exempel använder den aktuella MCP-versionen, i enlighet med konventionen för hela kodförrådet:
- **03-GettingStarted/05-stdio-server/solution/typescript/package.json**: Uppgraderade `@modelcontextprotocol/sdk` från `^1.8.0` → `>=1.26.0` och uppdaterade den inaktuella `"updated for MCP 2025-06-18"` paketbeskrivningen till `"aligned with MCP Specification 2025-11-25"`
- **10-StreamliningAIWorkflows.../lab3/code/weather_mcp/pyproject.toml** och **lab4/code/github_mcp_server/pyproject.toml**: Uppgraderade den exakta versionen `mcp==1.23.0` → `mcp>=1.26.0`; genererade om båda `uv.lock` filerna (`uv lock`) så att låsfilerna använder den aktuella `mcp 1.27.2` och förblir synkroniserade med manifestfilerna

#### Analys av luckor i läroplanen — täckning av funktioner i den senaste specifikationen

Verifierade att läroplanen redan omfattar alla primitiver som introducerades/och utökades i MCP 2025-11-25, så det finns inga innehållsluckor kvar:
- **Sampling**: Lektion 03-GettingStarted/14-sampling samt 05-AdvancedTopics/mcp-sampling
- **Elicitation (inkl. URL-läge)**: Dokumenteras i 01-CoreConcepts och 05-AdvancedTopics/mcp-protocol-features
- **Roots**: Dokumenteras i 00-Introduction, 01-CoreConcepts och 05-AdvancedTopics/mcp-root-contexts
- **Tasks (experimentella, långvariga operationer)**: Dokumenteras i 01-CoreConcepts och 05-AdvancedTopics/mcp-protocol-features
- **Verktygsannoteringar** (`readOnlyHint` / `destructiveHint`): Dokumenteras i 01-CoreConcepts och 05-AdvancedTopics/mcp-protocol-features

### Förstärkning av säkerheten och åtgärdande av sårbarheter i beroenden

Genomförde en fullständig säkerhetsgranskning av alla beroendemanifest och exempelkällkod och åtgärdade sedan alla rapporterade npm-råd samt ett problem i koden. Efter åtgärderna `npm audit` rapporterade **0 sårbarheter** i varje granskad katalog.

#### Sårbarheter i npm-beroenden (transitiva) — Åtgärdade

Granskade alla 15 incheckade `package-lock.json` filer. Sårbarheterna fanns endast i transitiva beroenden som hämtades in av MCP Inspector-utvecklingsverktyget, OpenAI-klienten och MCP SDK; alla är nu åtgärdade utan att exemplen har gått sönder:
- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/inspector** och **lab3/code/weather_mcp/inspector**: Uppgraderade `@modelcontextprotocol/inspector` (`0.16.6` / `0.14.1` → `0.22.0`), vilket rensade bort de inkluderade `ajv`, `brace-expansion`, `diff`, `path-to-regexp` och `ws` lade till en npm- `overrides` post som tvingar fram den korrigerade `shell-quote@1.8.4` för att eliminera den återstående kritiska sårbarheten i `concurrently`; båda låsfilerna genererades på nytt (nu 0 sårbarheter)
- **03-GettingStarted/samples/typescript**: `npm audit fix` uppdaterade det transitiva beroendet `qs` (måttliga sårbarheter) till en korrigerad version
- **03-GettingStarted/samples/javascript**: `npm audit fix` uppdaterade det transitiva beroendet `hono` (måttliga sårbarheter) till en korrigerad version
- **03-GettingStarted/03-llm-client/solution/typescript**: `npm audit fix` uppdaterade det transitiva beroendet `form-data` (allvarlig sårbarhet) till en korrigerad version
- **03-GettingStarted/11-simple-auth/solution/typescript**: Genererade den saknade `package-lock.json` så att projektet kan reproduceras och granskas (0 sårbarheter)

#### Säkerhetsåtgärd på kodnivå (OWASP A03: Injektion)

- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/src/server.py**: Tog bort `shell=True` från `open_in_vscode` verktyget. Den tidigare `subprocess.run(["start", "", vscode_path, folder_path], shell=True)` gjorde att skalförändringstecken i en mappsökväg kunde tolkas av `cmd.exe` (som en vektor för kommandoinjektion). Nu startar det den lösta `Code.exe` direkt med mappen som argument – utan skal – vilket är funktionellt likvärdigt och säkert

#### Granskning av Python-beroenden

- Granskade alla Python-kravuppsättningar med `pip-audit`. `05-AdvancedTopics` och `03-GettingStarted/samples/python` rapporterade **inga kända sårbarheter** (deras `mcp` / `httpx` / `pydantic` / `python-dotenv` versioner löser sig till aktuella korrigerade versioner)
- **09-CaseStudy/docs-mcp/solution/python/requirements.txt**: `pip-audit` markerade det transitiva beroendet **`werkzeug` 3.1.1** med tre `safe_join` DoS-säkerhetsvarningar för Windows-enhetsnamn – `CVE-2025-66221`, `CVE-2026-21860`, och `CVE-2026-27199` (alla åtgärdade i 3.1.6). Lade till en uttrycklig säkerhetslåsning `werkzeug>=3.1.6` så att den korrigerade versionen väljs; verifierade att begränsningen löses utan problem med `chainlit` / `mcp` / `semantic-kernel` stacken

### Omprofilering av produktnamn

Uppdaterade allt kursinnehåll så att det återspeglar Microsofts omprofilering av produkter:

#### Azure AI Foundry → Microsoft Foundry
- **SUPPORT.md**: Uppdaterade Discord-länken till communityn
- **AGENTS.md**: Uppdaterade hänvisningen till Discord-servern
- **README.md**: Uppdaterade hänvisningar till teknikekosystem
- **study_guide.md**: Uppdaterade hänvisningar till fallstudier
- **05-AdvancedTopics/README.md**: Uppdaterade titel och beskrivning för modul 5.13
- **05-AdvancedTopics/mcp-integration/README.md**: Uppdaterade avsnittsrubrik och beskrivning
- **05-AdvancedTopics/mcp-foundry-agent-integration/README.md**: Uppdaterade hela modultiteln och innehållet
- **05-AdvancedTopics/mcp-security-entra/README.md**: Uppdaterade länken till korsreferensen
- **07-LessonsfromEarlyAdoption/README.md**: Uppdaterade hänvisningar till fallstudier
- **07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md**: Uppdaterade rubrik, märken och funktioner i avsnitt 9
- **08-BestPractices/README.md**: Uppdaterade Discord-länken till communityn
- **09-CaseStudy/docs-mcp/solution/scenario3/README.md**: Uppdaterade hänvisningen till Discord-kanalen
- **09-CaseStudy/docs-mcp/solution/python/README.md**: Uppdaterade hänvisningen till modelldistribution
- **11-MCPServerHandsOnLabs/00-Introduction/README.md**: Uppdaterade tabellen över AI-tjänster
- **11-MCPServerHandsOnLabs/03-Setup/README.md**: Uppdaterade resurshänvisningar

#### AI Toolkit / AITK → Microsoft Foundry Toolkit-tillägget för VS Code
- **README.md**: Uppdaterade hänvisningar i huvudkursmaterialet
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md**: Uppdaterade modultitel, översikt och alla modulrubriker
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md**: Uppdaterade titel, lärandemål, installationsanvisningar och resurser
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md**: Uppdaterade titel, lärandemål, tabellen över MCP-värdar och korsreferenser
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md**: Uppdaterade titel, märken, förkunskapskrav och resurser
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md**: Uppdaterade hänvisningar till Agent Builder och feedbacklänken
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md**: Uppdaterade förkunskapskrav och hänvisningar till tillägg

---

## 11 april 2026

### Ny lektion, dokumentationskorrigeringar och uppdateringar av beroenden

#### Nytt kursinnehåll tillagt

**Modul 05 – Avancerade ämnen**
- **Lektion 5.17: Adversariellt resonemang med flera agenter och MCP** (`05-AdvancedTopics/mcp-adversarial-agents/README.md`): Ny omfattande guide om adversariella debattmönster för system med flera agenter
  - Mermaid-arkitekturdiagram: två agenter → delad MCP-server → debatttranskription → domare → utslag
  - Delad MCP-verktygsserver (`web_search` + `run_python`) implementerad i Python och TypeScript
  - Motsatta systemprompter (FÖR / EMOT / Domare) med uttryckliga krav på verktygsanvändning
  - Debattorkestrerare i Python, TypeScript och C# som hanterar rundor och dirigerar argument
  - MCP `ClientSession` anslutning av orkestreraren till verkliga verktygsanrop
  - Tabell över användningsfall (hallucinationsdetektering, hotmodellering, granskning av API-design, faktaverifiering, teknikval)
  - Säkerhetsöverväganden: sandboxad körning, validering av verktygsanrop, hastighetsbegränsning, granskningsloggning
  - Strukturerad övning med tre praktiska scenarier (kodgranskning, arkitekturbeslut, innehållsmoderering)

#### Dokumentationskorrigeringar

**Modul 03 – Kom igång**
- **05-stdio-server/README.md**: Korrigerade ett ofullständigt TypeScript-exempel på en stdio-server – lade till saknad instansiering av transporten (`new StdioServerTransport()`) och `server.connect(transport)` anrop för att motsvara Python- och .NET-exemplen i samma avsnitt
- **14-sampling/README.md**: Korrigerade ett skrivfel – rättade `"Sampling is an davanced features"` → `"Sampling is an advanced feature"`

#### Kursuppdateringar

**Huvudfilen README.md**
- Lade till post 5.17 (Adversariellt resonemang med flera agenter och MCP) i kurstabellen med en direktlänk till den nya lektionen

**05-AdvancedTopics/README.md**
- Lade till en rad för lektion 5.17 i lektionstabellen

**study_guide.md**
- Lade till ämnet adversariellt resonemang med flera agenter i tankekartan och prosabeskrivningen av avancerade ämnen

#### Kod- och säkerhetskorrigeringar

**Modul 05 – Adversariella agenter (`mcp-adversarial-agents`)**
- **Säkerhetskorrigering – kommandoinjektion**: Ersatte `execSync` skalinmatning med `execFile` + `promisify` i TypeScript- `run_python` verktyget, vilket eliminerar risken för kommandoinjektion (LLM-styrd kod skickas nu som ett bokstavligt argv-element utan att använda skalet)
- **Koppling av MCP-verktygsslingan**: Uppdaterade Python-debattorkestreraren så att den använder `AsyncAnthropic` klienten (och ersätter synkrona blockerande anrop `Anthropic`), skickar en aktiv `ClientSession` direkt till varje agenttur, hämtar verktygsdefinitioner via `session.list_tools()` varje tur och skickar `tool_use` block med hjälp av `session.call_tool()` i en slinga tills modellen skickar ett slutligt textsvar

#### Uppdateringar av beroenden

- Uppgraderade `hono` till 4.12.12 i flera paket (03-GettingStarted, 04-PracticalImplementation, 10-StreamliningAIWorkflows)
- Uppgraderade `@hono/node-server` från 1.19.11 till 1.19.13 i TypeScript-paket
- Uppgraderade `cryptography` från 46.0.5 till 46.0.7 i Python-paket (labb 3 och 4 i 10-StreamliningAIWorkflows)
- Uppgraderade `lodash` från 4.17.23 till 4.18.1 i inspektören för 10-StreamliningAIWorkflows

#### Översättningar

- Synkroniserade översättningar för över 48 språk med de senaste källändringarna (i18n-uppdatering)

---

## 5 februari 2026

### Validering av hela databasen och förbättrad navigering

#### Nytt kursinnehåll tillagt

**Modul 03 – Kom igång**
- **12-mcp-hosts/README.md**: Ny omfattande guide för konfiguration av MCP-värdar
  - Konfigurationsexempel för Claude Desktop, VS Code, Cursor, Cline och Windsurf
  - JSON-konfigurationsmallar för alla större värdar
  - Jämförelsetabell över transporttyper (stdio, SSE/HTTP, WebSocket)
  - Felsökning av vanliga anslutningsproblem
  - Bästa säkerhetspraxis för konfiguration av värdar

- **13-mcp-inspector/README.md**: Ny felsökningsguide för MCP Inspector
  - Installationsmetoder (npx, global npm-installation, från källkod)
  - Anslutning till servrar via stdio och HTTP/SSE
  - Arbetsflöden för testning av verktyg, resurser och prompter
  - VS Code-integrering med MCP Inspector
  - Vanliga felsökningsscenarier med lösningar

**Modul 04 – Praktisk implementering**
- **pagination/README.md**: Ny guide till implementering av sidindelning
  - Mönster för markörbaserad sidindelning i Python, TypeScript och Java
  - Hantering av sidindelning på klientsidan
  - Strategier för utformning av markörer (opaka kontra strukturerade)
  - Rekommendationer för prestandaoptimering

**Modul 05 – Avancerade ämnen**
- **mcp-protocol-features/README.md**: Ny djupgående genomgång av protokollfunktioner
  - Implementering av förloppsaviseringar
  - Mönster för avbrytning av begäranden
  - Resursmallar med URI-mönster
  - Hantering av serverlivscykeln
  - Kontroll av loggningsnivå
  - Mönster för felhantering med JSON-RPC-koder

#### Navigeringskorrigeringar (över 24 filer uppdaterade)

**README-filer för huvudmodulerna**
 Innehåller nu länkar till både den första lektionen OCH nästa modul

**Underfiler för 02-Security**
- Alla fem kompletterande säkerhetsdokument har nu navigering av typen ”Vad händer härnäst?”:

**Filer för 09-CaseStudy**
- Alla fallstudiefiler har nu sekventiell navigering:

**Laborationer för 10-StreamliningAI**
Lade till avsnittet ”Vad händer härnäst?” i översikten för modul 10 och i modul 11

#### Kod- och innehållskorrigeringar

**SDK- och beroendeuppdateringar**
Korrigerade en tom openai-version till `^4.95.0`
Uppdaterade SDK från `^1.8.0` till `>=1.26.0`
Uppdaterade mcp-versionlåsningarna till `>=1.26.0`

**Korrigeringar av kod**
Korrigerade en ogiltig modell `gpt-4o-mini` till `gpt-4.1-mini`

**Innehållskorrigeringar**
Korrigerade en trasig länk `READMEmd` → `README.md`, korrigerade en kursrubrik `Module 1-3` → `Module 0-3`, korrigerade en skiftlägeskänslig sökväg
Tog bort duplicerat, felaktigt innehåll för fallstudie 5

**Förbättrad vägledning för nybörjare**
Lade till en lämplig introduktion, lärandemål och förkunskapskrav för nybörjare

#### Kursuppdateringar

**Huvudfilen README.md**
- Lade till posterna 3.12 (MCP-värdar), 3.13 (MCP Inspector), 4.1 (Sidindelning), 5.16 (Protokollfunktioner) i kurstabellen

**README-filer för moduler**
Lade till lektionerna 12 och 13 i lektionslistan
Lade till avsnittet Praktiska guider med en länk till sidindelning
Lade till lektionerna 5.15 (Anpassad transport) och 5.16 (Protokollfunktioner)

**study_guide.md**
- Uppdaterade tankekartan med alla nya ämnen: konfiguration av MCP-värdar, MCP Inspector, strategier för sidindelning och djupgående genomgång av protokollfunktioner

## 28 januari 2026

### Granskning av efterlevnad av MCP-specifikationen 2025-11-25

#### Utökning av kärnkoncept (01-CoreConcepts/)
- **Ny klientprimitiv – Roots**: Lade till omfattande dokumentation om klientprimitiven Roots, som gör det möjligt för servrar att förstå filsystemets gränser och åtkomstbehörigheter
- **Verktygsanteckningar**: Lade till dokumentation om verktygens beteendeanteckningar (`readOnlyHint`, `destructiveHint`) för bättre beslut om verktygskörning
- **Verktygsanrop vid sampling**: Uppdaterade dokumentationen om Sampling så att den omfattar `tools` och `toolChoice` parametrar för modellstyrda verktygsanrop under samplingbegäranden
- **URL-lägesbaserad inhämtning**: Lade till dokumentation om URL-baserad inhämtning för externa webbinteraktioner som initieras av servern
- **Uppgifter (Experimentell)**: Ett nytt avsnitt har lagts till som dokumenterar den experimentella funktionen Uppgifter för omslag med beständig körning och senare hämtning av resultat
- **Ikonstöd**: Noterade att verktyg, resurser, resursmallar och promptar nu kan innehålla ikoner som ytterligare metadata

#### Dokumentationsuppdateringar
- **README.md**: La till en referens till MCP-specifikationen 2025-11-25 och en förklaring av datum-baserad versionshantering
- **study_guide.md**: Uppdaterade kursöversikten så att Uppgifter och verktygsannoteringar ingår i avsnittet Kärnbegrepp; uppdaterade dokumentets tidsstämpel

#### Verifiering av specifikationsöverensstämmelse
- **Protokollversion**: Verifierade att alla dokumentationsreferenser hänvisar till den aktuella MCP-specifikationen 2025-11-25
- **Arkitekturöverensstämmelse**: Bekräftade arkitektur med två lager (Datalager + transportlager) dokumentationens riktighet
- **Dokumentation av primitiver**: Validerade serverprimitiver (Resurser, promptar, verktyg) och klientprimitiver (Sampling, elicitering, loggning, rötter)
- **Transportmekanismer**: Verifierade att dokumentationen om STDIO- och Streamable HTTP-transport är korrekt
- **Säkerhetsvägledning**: Bekräftade överensstämmelse med den aktuella dokumentationen om MCP:s säkerhetspraxis

#### Viktiga funktioner i MCP 2025-11-25 som dokumenteras
- **OpenID Connect Discovery**: Identifiering av autentiseringsserver via OIDC
- **OAuth-klient-ID-metadatadokument**: Rekommenderad mekanism för klientregistrering
- **JSON Schema 2020-12**: Standarddialekt för MCP-schemadefinitioner
- **SDK-nivåindelning**: Formaliserade krav på stöd för SDK-funktioner och underhåll
- **Styrningsstruktur**: Formaliserade arbetsgrupper och intressegrupper inom MCP-styrningen

### Större uppdatering av säkerhetsdokumentationen (02-Security/)

#### Workshop om MCP Security Summit (Sherpa) integration
- **Ny praktisk utbildningsresurs**: Lade till en omfattande integration med [Workshop om MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) i all säkerhetsdokumentation
- **Omfattning av expeditionsrutten**: Dokumenterade hela etappförloppet från läger till läger, från Base Camp till Summit
- **Överensstämmelse med OWASP**: All säkerhetsvägledning kopplas nu till riskerna i OWASP MCP Azure Security Guide

#### Integration med OWASP MCP Top 10
- **Nytt avsnitt**: Lade till en tabell över OWASP MCP Top 10-säkerhetsrisker med Azure-åtgärder i den huvudsakliga säkerhets-README-filen
- **Riskbaserad dokumentation**: Uppdaterade mcp-security-controls-2025.md med OWASP MCP-riskreferenser för varje säkerhetsdomän
- **Referensarkitektur**: Länkade till referensarkitekturen och implementeringsmönstren i OWASP MCP Azure Security Guide

#### Uppdaterade säkerhetsfiler
- **README.md**: Lade till en översikt över Sherpa Workshop, en tabell över expeditionsrutter, en sammanfattning av OWASP MCP Top 10-risker och ett avsnitt om praktisk utbildning
- **mcp-security-controls-2025.md**: Uppdaterade sidhuvudet till februari 2026 och lade till OWASP-riskreferenser (MCP01-MCP08), åtgärdade inkonsekvens i specifikationsversionen
- **mcp-security-best-practices-2025.md**: Lade till ett avsnitt om Sherpa- och OWASP-resurser samt uppdaterade tidsstämpeln
- **mcp-best-practices.md**: Lade till ett avsnitt om praktisk utbildning med länkar till Sherpa och OWASP
- **azure-content-safety-implementation.md**: Lade till en referens till OWASP MCP06, anpassning till Sherpa Camp 3 och ett avsnitt med ytterligare resurser

#### Nya resurslänkar
- [Workshop om MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/)
- Enskilda OWASP MCP-risksidor (MCP01-MCP10)

### Anpassning av hela kursplanen till MCP-specifikationen 2025-11-25

#### Modul 03 – Kom igång
- **SDK-dokumentation**: Lade till Go SDK i den officiella SDK-listan; uppdaterade alla SDK-referenser så att de överensstämmer med MCP-specifikationen 2025-11-25
- **Förtydligande av transport**: Uppdaterade beskrivningarna av STDIO- och HTTP Streaming-transport med uttryckliga specifikationsreferenser

#### Modul 04 – Praktisk implementering
- **SDK-uppdateringar**: Lade till Go SDK; uppdaterade SDK-listan med en referens till specifikationsversionen
- **Auktoriseringsspecifikation**: Uppdaterade länken till MCP-auktoriseringsspecifikationen till den aktuella versionen 2025-11-25

#### Modul 05 – Avancerade ämnen
- **Nya funktioner**: Lade till en notering om nya funktioner i MCP-specifikationen 2025-11-25 (Uppgifter, verktygsannoteringar, URL Mode-elicitering, rötter)
- **Säkerhetsresurser**: Lade till länkar till OWASP MCP Top 10 och Sherpa Workshop bland ytterligare referenser

#### Modul 06 – Bidrag från communityn
- **SDK-lista**: Lade till Swift- och Rust-SDK:er; uppdaterade specifikationslänken till 2025-11-25
- **Specifikationsreferens**: Uppdaterade länken till MCP-specifikationen så att den går direkt till specifikationen

#### Modul 07 – Erfarenheter från tidig användning
- **Resursuppdateringar**: Lade till en länk till MCP-specifikationen 2025-11-25 och OWASP MCP Top 10 bland ytterligare resurser

#### Modul 08 – Bästa praxis
- **Specifikationsversion**: Uppdaterade referensen till MCP-specifikationen till 2025-11-25
- **Säkerhetsresurser**: Lade till OWASP MCP Top 10 och Sherpa Workshop bland ytterligare referenser

#### Modul 10 – Effektivisering av AI-arbetsflöden
- **Uppdatering av märke**: Ändrade MCP-versionsmärket från SDK-version (1.9.3) till specifikationsversion (2025-11-25)
- **Resurslänkar**: Uppdaterade länken till MCP-specifikationen; lade till OWASP MCP Top 10

#### Modul 11 – Praktiska labbar med MCP-servrar
- **Specifikationsreferens**: Uppdaterade länken till MCP-specifikationen till versionen 2025-11-25
- **Säkerhetsresurser**: Lade till OWASP MCP Top 10 bland de officiella resurserna

## 18 december 2025

### Uppdatering av säkerhetsdokumentationen – MCP-specifikationen 2025-11-25

#### Bästa praxis för MCP-säkerhet (02-Security/mcp-best-practices.md) - Uppdatering av specifikationsversion
- **Uppdatering av protokollversion**: Uppdaterade referensen till den senaste MCP-specifikationen 2025-11-25 (släpptes den 25 november 2025)
  - Uppdaterade alla referenser till specifikationsversionen från 2025-06-18 till 2025-11-25
  - Uppdaterade dokumentets datumreferenser från 18 augusti 2025 till 18 december 2025
  - Verifierade att alla specifikations-URL:er leder till aktuell dokumentation
- **Innehållsvalidering**: Omfattande validering av bästa praxis för säkerhet mot de senaste standarderna
  - **Microsofts säkerhetslösningar**: Verifierade aktuell terminologi och aktuella länkar för Prompt Shields (tidigare ”Jailbreak-riskidentifiering”), Azure Content Safety, Microsoft Entra ID och Azure Key Vault
  - **OAuth 2.1-säkerhet**: Bekräftade överensstämmelse med de senaste riktlinjerna för OAuth-säkerhet
  - **OWASP-standarder**: Validerade att referenserna till OWASP Top 10 for LLMs fortfarande är aktuella
  - **Azure-tjänster**: Verifierade alla länkar till Microsoft Azure-dokumentation och all bästa praxis
- **Överensstämmelse med standarder**: Bekräftade att alla refererade säkerhetsstandarder är aktuella
  - NIST:s ramverk för hantering av AI-risker
  - ISO 27001:2022
  - Bästa praxis för OAuth 2.1-säkerhet
  - Ramverk för Azure-säkerhet och efterlevnad
- **Implementeringsresurser**: Validerade alla länkar och resurser till implementeringsguider
  - Autentiseringsmönster för Azure API Management
  - Integreringsguider för Microsoft Entra ID
  - Hantering av hemligheter i Azure Key Vault
  - DevSecOps-pipelines och övervakningslösningar

### Kvalitetssäkring av dokumentation
- **Överensstämmelse med specifikationen**: Säkerställde att alla obligatoriska MCP-säkerhetskrav (MÅSTE/FÅR INTE) överensstämmer med den senaste specifikationen
- **Aktualitet för resurser**: Verifierade alla externa länkar till Microsoft-dokumentation, säkerhetsstandarder och implementeringsguider
- **Täckning av bästa praxis**: Bekräftade omfattande täckning av autentisering, auktorisering, AI-specifika hot, säkerhet i leveranskedjan och företagsmönster

## 6 oktober 2025

### Utökning av avsnittet Kom igång – avancerad användning av servrar och enkel autentisering

#### Avancerad användning av servrar (03-GettingStarted/10-advanced)
- **Nytt kapitel tillagt**: Introducerade en omfattande guide till avancerad användning av MCP-servrar, som täcker både vanliga serverarkitekturer och lågnivåarkitekturer.
  - **Vanlig server jämfört med lågnivåserver**: Detaljerad jämförelse och kodexempel i Python och TypeScript för båda tillvägagångssätten.
  - **Hanterarbaserad design**: Förklaring av hanterarbaserad hantering av verktyg/resurs/och promptar för skalbara, flexibla serverimplementationer.
  - **Praktiska mönster**: Verkliga scenarier där servermönster på låg nivå är användbara för avancerade funktioner och arkitektur.

#### Enkel autentisering (03-GettingStarted/11-simple-auth)
- **Nytt kapitel tillagt**: Stegvis guide till implementering av enkel autentisering i MCP-servrar.
  - **Autentiseringsbegrepp**: Tydlig förklaring av skillnaden mellan autentisering och auktorisering samt hantering av inloggningsuppgifter.
  - **Grundläggande implementering av autentisering**: Middlewarebaserade autentiseringsmönster i Python (Starlette) och TypeScript (Express), med kodexempel.
  - **Vidare till avancerad säkerhet**: Vägledning om att börja med enkel autentisering och gå vidare till OAuth 2.1 och RBAC, med referenser till avancerade säkerhetsmoduler.

Dessa tillägg ger praktisk, konkret vägledning för att bygga robustare, säkrare och mer flexibla MCP-serverimplementationer och överbryggar grundläggande begrepp och avancerade produktionsmönster.

## 29 september 2025

### Labbar för databasintegration med MCP-servrar – omfattande praktisk inlärningsväg

#### 11-MCPServerHandsOnLabs – ny komplett läroplan för databasintegration
- **Komplett inlärningsväg med 13 labbar**: Lade till en omfattande praktisk läroplan för att bygga produktionsklara MCP-servrar med PostgreSQL-databasintegration
  - **Implementering i verkliga miljöer**: Användningsfall för Zava Retail-analys som visar mönster på företagsnivå
  - **Strukturerad inlärningsprogression**:
    - **Labbar 00–03: Grunder** - Introduktion, kärnarkitektur, säkerhet och flerklientstöd, miljökonfiguration
    - **Labbar 04–06: Bygga MCP-servern** - Databasdesign och schema, implementering av MCP-server, utveckling av verktyg  
    - **Labbar 07–09: Avancerade funktioner** - Integrering av semantisk sökning, testning och felsökning, VS Code-integrering
    - **Labbar 10–12: Produktion och bästa praxis** - Distributionsstrategier, övervakning och observerbarhet, bästa praxis och optimering
  - **Företagsteknik**: FastMCP-ramverket, PostgreSQL med pgvector, Azure OpenAI-inbäddningar, Azure Container Apps, Application Insights
  - **Avancerade funktioner**: Säkerhet på radnivå (RLS), semantisk sökning, åtkomst till data för flera klienter, vektorinbäddningar, övervakning i realtid

#### Standardisering av terminologi – konvertering från moduler till labbar
- **Omfattande dokumentationsuppdatering**: Uppdaterade systematiskt alla README-filer i 11-MCPServerHandsOnLabs så att termen ”Lab” används i stället för ”Modul”
  - **Avsnittsrubriker**: Ändrade ”Vad den här modulen omfattar” till ”Vad den här labben omfattar” i alla 13 labbar
  - **Innehållsbeskrivning**: Ändrade ”Den här modulen ger …” till ”Den här labben ger …” genom hela dokumentationen
  - **Lärandemål**: Ändrade ”I slutet av den här modulen …” till ”I slutet av den här labben …” 
  - **Navigeringslänkar**: Ändrade alla referenser av typen ”Modul XX:” till ”Labb XX:” i korsreferenser och navigering
  - **Uppföljning av slutförande**: Ändrade ”När du har slutfört den här modulen …” till ”När du har slutfört den här labben …”
  - **Tekniska referenser bevarades**: Bevarade referenser till Python-moduler i konfigurationsfiler (t.ex. `"module": "mcp_server.main"`)

#### Förbättrad studiehandledning (study_guide.md)
- **Visuell kursöversikt**: Lade till ett nytt avsnitt ”11. Labbar för databasintegration” med en omfattande visuell översikt över labbstrukturen
- **Katalogstruktur**: Utökade från tio till elva huvudavsnitt med en detaljerad beskrivning av 11-MCPServerHandsOnLabs
- **Vägledning för inlärningsvägen**: Förbättrade navigeringsinstruktioner så att de täcker avsnitt 00–11
- **Tekniktäckning**: Lade till detaljer om integrering av FastMCP, PostgreSQL och Azure-tjänster
- **Läranderesultat**: Betonade utveckling av produktionsklara servrar, mönster för databasintegration och företagssäkerhet

#### Förbättrad struktur i huvud-README-filen
- **Labb-baserad terminologi**: Uppdaterade huvudfilen README.md i 11-MCPServerHandsOnLabs så att labbstrukturen används konsekvent
- **Organisering av inlärningsvägen**: Tydlig progression från grundläggande begrepp via avancerad implementering till produktionsdistribution
- **Fokus på verkliga tillämpningar**: Tonvikt på praktiskt lärande med företagsmönster och företagsteknik

### Förbättringar av dokumentationens kvalitet och enhetlighet
- **Tonvikt på praktiskt lärande**: Förstärkte det praktiska, labbbaserade upplägget genom hela dokumentationen
- **Fokus på företagsmönster**: Framhävde produktionsklara implementationer och säkerhetsaspekter för företag
- **Teknikintegrering**: Omfattande täckning av moderna Azure-tjänster och AI-integreringsmönster
- **Inlärningsprogression**: Tydlig, strukturerad väg från grundläggande begrepp till produktionsdistribution

## 26 september 2025

### Förbättrade fallstudier – integrering med GitHub MCP Registry

#### Fallstudier (09-CaseStudy/) – fokus på ekosystemutveckling
- **README.md**: Utökades avsevärt med en omfattande fallstudie om GitHub MCP Registry
  - **Fallstudie om GitHub MCP Registry**: Ny omfattande fallstudie som granskar lanseringen av GitHubs MCP Registry i september 2025
    - **Problemanalys**: Detaljerad granskning av utmaningarna med fragmenterad upptäckt och distribution av MCP-servrar
    - **Lösningsarkitektur**: GitHubs centraliserade registerlösning med installation i VS Code med ett klick
    - **Verksamhetspåverkan**: Mätbara förbättringar av introduktion av utvecklare och produktivitet
    - **Strategiskt värde**: Fokus på modulär distribution av agenter och samverkan mellan verktyg
    - **Ekosystemutveckling**: Positionering som en grundläggande plattform för agentbaserad integrering
  - **Förbättrad struktur för fallstudier**: Uppdaterade alla sju fallstudier med enhetlig formatering och omfattande beskrivningar
    - Azure AI Travel Agents: tonvikt på orkestrering av flera agenter
    - Azure DevOps-integrering: fokus på automatisering av arbetsflöden
    - Dokumenthämtning i realtid: implementering av Python-konsolklient
    - Interaktiv generator för studieplaner: konversationsbaserad webbapp med Chainlit
    - In-Editor Documentation: VS Code and GitHub Copilot integration
    - Azure API Management: Enterprise API integration patterns
    - GitHub MCP Registry: Ecosystem development and community platform
  - **Omfattande slutsats**: Omskrivet slutsatsavsnitt med sju fallstudier som täcker flera dimensioner av MCP-implementering
    - Företagsintegration, orkestrering av flera agenter, utvecklarproduktivitet
    - Kategorisering av ekosystemutveckling och utbildningsapplikationer
    - Förbättrade insikter i arkitekturmönster, implementeringsstrategier och bästa praxis
    - Betoning på MCP som ett moget protokoll redo för produktion

#### Uppdateringar av studiehandledningen (study_guide.md)
- **Visuell läroplansöversikt**: Uppdaterad tankekarta med GitHub MCP Registry i avsnittet Fallstudier
- **Beskrivning av fallstudier**: Utökad från generiska beskrivningar till detaljerade genomgångar av sju omfattande fallstudier
- **Lagringsplatsens struktur**: Avsnitt 10 uppdaterat för att återspegla den omfattande fallstudietäckningen med specifika implementeringsdetaljer
- **Integrering av ändringslogg**: Tillagd post från 26 september 2025 som dokumenterar tillägget av GitHub MCP Registry och förbättringar av fallstudierna
- **Datumuppdateringar**: Tidsstämpeln i sidfoten uppdaterad för att återspegla den senaste revideringen (26 september 2025)

### Förbättringar av dokumentationens kvalitet
- **Ökad konsekvens**: Standardiserad formatering och struktur för fallstudierna i alla sju exemplen
- **Omfattande täckning**: Fallstudierna omfattar nu scenarier inom företag, utvecklarproduktivitet och ekosystemutveckling
- **Strategisk positionering**: Större fokus på MCP som grundläggande plattform för driftsättning av agentbaserade system
- **Resursintegrering**: Ytterligare resurser uppdaterade med en länk till GitHub MCP Registry

## 15 september 2025

### Utökning av avancerade ämnen – anpassade transporter och kontextteknik

#### Anpassade MCP-transporter (05-AdvancedTopics/mcp-transport/) – Ny guide för avancerad implementering
- **README.md**: Fullständig implementeringsguide för anpassade MCP-transportmekanismer
  - **Azure Event Grid-transport**: Omfattande implementering av serverlös, händelsestyrd transport
    - C#, TypeScript- och Python-exempel med Azure Functions-integrering
    - Mönster för händelsestyrd arkitektur för skalbara MCP-lösningar
    - Webhook-mottagare och pushbaserad meddelandehantering
  - **Azure Event Hubs-transport**: Implementering av transport med högt dataflöde för strömning
    - Strömningsfunktioner i realtid för scenarier med låg latens
    - Partitioneringsstrategier och hantering av kontrollpunkter
    - Meddelandebatchning och prestandaoptimering
  - **Integreringsmönster för företag**: Produktionsklara arkitekturexempel
    - Distribuerad MCP-bearbetning över flera Azure Functions
    - Hybrida transportarkitekturer som kombinerar flera transporttyper
    - Meddelandebeständighet, tillförlitlighet och felhanteringsstrategier
  - **Säkerhet och övervakning**: Integrering med Azure Key Vault och observerbarhetsmönster
    - Autentisering med hanterad identitet och åtkomst med minsta möjliga behörighet
    - Telemetri och prestandaövervakning med Application Insights
    - Mönster för kretsbrytare och feltolerans
  - **Testningsramverk**: Omfattande teststrategier för anpassade transporter
    - Enhetstestning med testdubblar och simuleringsramverk
    - Integrationstestning med Azure Test Containers
    - Överväganden kring prestanda- och belastningstestning

#### Kontextteknik (05-AdvancedTopics/mcp-contextengineering/) – Framväxande AI-disciplin
- **README.md**: Omfattande genomgång av kontextteknik som ett framväxande område
  - **Grundprinciper**: Fullständig kontextdelning, medvetenhet om handlingsbeslut och hantering av kontextfönster
  - **Anpassning till MCP-protokollet**: Hur MCP-designen hanterar utmaningar inom kontextteknik
    - Begränsningar för kontextfönster och strategier för progressiv inläsning
    - Relevansbedömning och dynamisk kontexthämtning
    - Hantering av multimodal kontext och säkerhetsöverväganden
  - **Implementeringsmetoder**: Entrådiga kontra multiagentarkitekturer
    - Metoder för kontextindelning i segment och prioritering
    - Strategier för progressiv kontextinläsning och komprimering
    - Skiktade kontextmetoder och optimering av hämtning
  - **Mätramverk**: Framväxande mätvärden för utvärdering av kontexteffektivitet
    - Överväganden kring indatans effektivitet, prestanda, kvalitet och användarupplevelse
    - Experimentella metoder för kontextoptimering
    - Metoder för felanalys och förbättring

#### Uppdateringar av kursnavigeringen (README.md)
- **Förbättrad modulstruktur**: Kurstabellen uppdaterad med nya avancerade ämnen
  - Tillagt kontextteknik (5.14) och anpassad transport (5.15) poster
  - Konsekvent formatering och navigeringslänkar i alla moduler
  - Beskrivningar uppdaterade för att återspegla det aktuella innehållet

### Förbättringar av katalogstrukturen
- **Standardiserade namn**: "mcp transport" bytt namn till "mcp-transport" för konsekvens med andra mappar för avancerade ämnen
- **Innehållsorganisation**: Alla mappar i 05-AdvancedTopics följer nu ett konsekvent namnformat (mcp-[topic])

### Förbättringar av dokumentationskvalitet
- **Anpassning till MCP-specifikationen**: Allt nytt innehåll hänvisar till den aktuella MCP-specifikationen 2025-06-18
- **Exempel på flera språk**: Omfattande kodexempel i C#, TypeScript och Python
- **Fokus på företag**: Produktionsklara mönster och Azure-molnintegrering genomgående
- **Visuell dokumentation**: Mermaid-diagram för visualisering av arkitektur och flöden

## 18 augusti 2025

### Omfattande dokumentationsuppdatering – MCP 2025-06-18-standarder

#### Bästa praxis för MCP-säkerhet (02-Security/) – Fullständig modernisering
- **MCP-SECURITY-BEST-PRACTICES-2025.md**: Fullständig omskrivning i enlighet med MCP-specifikationen 2025-06-18
  - **Obligatoriska krav**: Tydliga/MUST NOT-krav från den officiella specifikationen har lagts till med tydliga visuella markeringar
  - **12 grundläggande säkerhetsrutiner**: Omstrukturerat från en lista med 15 punkter till omfattande säkerhetsområden
    - Tokensäkerhet och autentisering med integrering av extern identitetsleverantör
    - Sessionshantering och transportsäkerhet med kryptografiska krav
    - AI-specifikt hotskydd med integrering av Microsoft Prompt Shields
    - Åtkomstkontroll och behörigheter enligt principen om minsta möjliga behörighet
    - Innehållssäkerhet och övervakning med integrering av Azure Content Safety
    - Säkerhet i leveranskedjan med omfattande komponentverifiering
    - OAuth-säkerhet och förebyggande av förvirrad ställföreträdare med PKCE-implementering
    - Incidenthantering och återställning med automatiserade funktioner
    - Efterlevnad och styrning i linje med regelverk
    - Avancerade säkerhetskontroller med nolltillitsarkitektur
    - Integrering med Microsofts säkerhetsekosystem och omfattande lösningar
    - Kontinuerlig säkerhetsutveckling med anpassningsbara rutiner
  - **Microsofts säkerhetslösningar**: Utökad vägledning om integrering av Prompt Shields, Azure Content Safety, Entra ID och GitHub Advanced Security
  - **Implementeringsresurser**: Omfattande resurslänkar kategoriserade efter officiell MCP-dokumentation, Microsofts säkerhetslösningar, säkerhetsstandarder och implementeringsguider

#### Avancerade säkerhetskontroller (02-Security/) – Implementering för företag
- **MCP-SECURITY-CONTROLS-2025.md**: Fullständig omarbetning med ett säkerhetsramverk av företagsklass
  - **9 omfattande säkerhetsområden**: Utökat från grundläggande kontroller till ett detaljerat ramverk för företag
    - Avancerad autentisering och auktorisering med integrering av Microsoft Entra ID
    - Tokensäkerhet och kontroller mot vidarebefordran av token med omfattande validering
    - Sessionssäkerhetskontroller med skydd mot kapning
    - AI-specifika säkerhetskontroller med skydd mot promptinjektion och verktygsförgiftning
    - Förebyggande av attacker med förvirrad ställföreträdare och OAuth-proxysäkerhet
    - Säkerhet vid verktygskörning med sandboxning och isolering
    - Säkerhetskontroller för leveranskedjan med verifiering av beroenden
    - Övervaknings- och detekteringskontroller med SIEM-integrering
    - Incidenthantering och återställning med automatiserade funktioner
  - **Implementeringsexempel**: Detaljerade YAML-konfigurationsblock och kodexempel har lagts till
  - **Integrering med Microsofts lösningar**: Omfattande täckning av Azures säkerhetstjänster, GitHub Advanced Security och identitetshantering för företag

#### Säkerhet för avancerade ämnen (05-AdvancedTopics/mcp-security/) – Produktionsklar implementering
- **README.md**: Fullständig omskrivning för implementering av säkerhet i företag
  - **Anpassning till aktuell specifikation**: Uppdaterad till MCP-specifikationen 2025-06-18 med obligatoriska säkerhetskrav
  - **Förbättrad autentisering**: Integrering med Microsoft Entra ID, med omfattande exempel för .NET och Java Spring Security
  - **Integrering av AI-säkerhet**: Implementering av Microsoft Prompt Shields och Azure Content Safety med detaljerade Python-exempel
  - **Avancerad hotreducering**: Omfattande implementeringsexempel för
    - Förebyggande av attacker med förvirrad ställföreträdare genom PKCE och validering av användarsamtycke
    - Förebyggande av vidarebefordran av token genom målgruppsvalidering och säker tokenhantering
    - Förebyggande av sessionskapning genom kryptografisk bindning och beteendeanalys
  - **Säkerhetsintegrering för företag**: Övervakning med Azure Application Insights, pipelines för hotdetektering och säkerhet i leveranskedjan
  - **Implementeringschecklista**: Tydlig åtskillnad mellan obligatoriska och rekommenderade säkerhetskontroller samt fördelarna med Microsofts säkerhetsekosystem

### Dokumentationskvalitet och anpassning till standarder
- **Specifikationshänvisningar**: Alla hänvisningar uppdaterade till den aktuella MCP-specifikationen 2025-06-18
- **Microsofts säkerhetsekosystem**: Utökad vägledning om integrering genom all säkerhetsdokumentation
- **Praktisk implementering**: Detaljerade kodexempel i .NET, Java och Python med företagsmönster har lagts till
- **Resursorganisation**: Omfattande kategorisering av officiell dokumentation, säkerhetsstandarder och implementeringsguider
- **Visuella markeringar**: Tydlig markering av obligatoriska krav kontra rekommenderad praxis


#### Grundläggande begrepp (01-CoreConcepts/) – Fullständig modernisering
- **Uppdatering av protokollversion**: Uppdaterad med hänvisning till den aktuella MCP-specifikationen 2025-06-18 och datum baserad versionshantering (formatet YYYY-MM-DD)
- **Förfinad arkitektur**: Förbättrade beskrivningar av värdar, klienter och servrar för att återspegla aktuella MCP-arkitekturmönster
  - Värdar definieras nu tydligt som AI-applikationer som samordnar flera MCP-klientanslutningar
  - Klienter beskrivs som protokollanslutningar som upprätthåller en-till-en-relationer med servrar
  - Servrarna har kompletterats med scenarier för lokal och fjärrdistribution
- **Omstrukturering av primitiver**: Fullständig omarbetning av server- och klientprimitiver
  - Serverprimitiver: resurser (datakällor), promptar (mallar), verktyg (körbara funktioner) med detaljerade förklaringar och exempel
  - Klientprimitiver: sampling (LLM-kompletteringar), begäran om information (användarinmatning), loggning (felsökning/övervakning)
  - Uppdaterat med aktuella metoder för identifiering (`*/list`), hämtning (`*/get`)och körning (`*/call`) av metoder
- **Protokollarkitektur**: En arkitekturmodell med två lager introducerades
  - Datalager: JSON-RPC 2.0-grund med livscykelhantering och primitiver
  - Transportlager: STDIO (lokal) och Streamable HTTP med SSE (fjärr) transportmekanismer
- **Säkerhetsramverk**: Omfattande säkerhetsprinciper, däribland uttryckligt användarsamtycke, skydd av datasekretess, säker verktygskörning och säkerhet på transportlagret
- **Kommunikationsmönster**: Protokollmeddelanden uppdaterade för att visa flöden för initiering, identifiering, körning och aviseringar
- **Kodexempel**: Exempel på flera språk uppdaterade (.NET, Java, Python, JavaScript) för att återspegla aktuella MCP SDK-mönster

#### Säkerhet (02-Security/) – Omfattande säkerhetsöversyn  
- **Anpassning till standarder**: Fullständig anpassning till säkerhetskraven i MCP-specifikationen 2025-06-18
- **Autentiseringens utveckling**: Utvecklingen från anpassade OAuth-servrar till delegering till externa identitetsleverantörer dokumenterades (Microsoft Entra ID)
- **AI-specifik hotanalys**: Utökad täckning av moderna AI-attackvektorer
  - Detaljerade scenarier för promptinjektionsattacker med verkliga exempel
  - Mekanismer för verktygsförgiftning och attackmönster av typen "rug pull"
  - Förgiftning av kontextfönster och attacker som förvirrar modellen
- **Microsofts AI-säkerhetslösningar**: Omfattande täckning av Microsofts säkerhetsekosystem
  - AI Prompt Shields med avancerad detektering, framhävning och avgränsningsteknik
  - Mönster för integrering av Azure Content Safety
  - GitHub Advanced Security för skydd av leveranskedjan
- **Avancerad hotreducering**: Detaljerade säkerhetskontroller för
  - Sessionskapning med MCP-specifika attackscenarier och krav på kryptografiska sessions-ID:n
  - Problem med förvirrad ställföreträdare i MCP-proxyscenarier, med uttryckliga krav på samtycke
  - Sårbarheter vid vidarebefordran av token med obligatoriska valideringskontroller
- **Säkerhet i leveranskedjan**: Utökad täckning av AI-leveranskedjan, inklusive grundmodeller, inbäddningstjänster, kontextleverantörer och API:er från tredje part
- **Grundläggande säkerhet**: Förbättrad integrering med säkerhetsmönster för företag, inklusive nolltillitsarkitektur och Microsofts säkerhetsekosystem
- **Resursorganisation**: Omfattande resurslänkar kategoriserade efter typ (Officiell dokumentation, standarder, forskning, Microsoft-lösningar, implementeringsguider)

### Förbättringar av dokumentationens kvalitet
- **Strukturerade lärandemål**: Förbättrade lärandemål med specifika, genomförbara resultat 
- **Korsreferenser**: Länkar mellan relaterade ämnen inom säkerhet och grundläggande begrepp har lagts till
- **Aktuell information**: Alla datumhänvisningar och specifikationslänkar uppdaterade till aktuella standarder
- **Implementeringsvägledning**: Specifika, genomförbara implementeringsriktlinjer har lagts till i båda avsnitten

## 16 juli 2025

### Förbättringar av README och navigering
- Kursnavigeringen i README.md har gjorts om helt
- Ersatte `<details>` taggar med ett mer tillgängligt tabellbaserat format
- Skapade alternativa layoutalternativ i den nya mappen "alternative_layouts"
- Exempel på kortbaserad, flikbaserad och dragspelsbaserad navigering har lagts till
- Avsnittet om lagringsplatsens struktur har uppdaterats med alla de senaste filerna
- Avsnittet "Så här använder du kursplanen" har förbättrats med tydliga rekommendationer
- MCP-specifikationslänkarna har uppdaterats så att de pekar på rätt URL:er
- Avsnitt om kontextteknik tillagt (5.14) i kursstrukturen

### Uppdateringar av studiehandledningen
- Studiehandledningen har reviderats helt för att anpassas till lagringsplatsens aktuella struktur
- Nya avsnitt om MCP-klienter och verktyg samt populära MCP-servrar har lagts till
- Den visuella läroplansöversikten har uppdaterats så att den korrekt återspeglar alla ämnen
- Beskrivningar av avancerade ämnen har utökats till att omfatta alla specialområden
- Avsnittet Fallstudier har uppdaterats så att det återspeglar de faktiska exemplen
- Den här omfattande ändringsloggen har lagts till

### Bidrag från communityn (06-CommunityContributions/)
- Detaljerad information om MCP-servrar för bildgenerering har lagts till
- Ett omfattande avsnitt om hur Claude används i VSCode har lagts till
- Anvisningar för konfigurering och användning av Cline-terminalklienten har lagts till
- Avsnittet om MCP-klienter har uppdaterats med alla populära klientalternativ
- Exempel på bidrag har förbättrats med mer korrekta kodexempel

### Avancerade ämnen (05-AdvancedTopics/)
- Alla mappar för specialiserade ämnen har organiserats med konsekventa namn
- Material och exempel om kontextteknik har lagts till
- Dokumentation om integrering av Foundry-agenter har lagts till
- Dokumentation om säkerhetsintegrering med Entra ID har förbättrats

## 11 juni 2025

### Första versionen
- Den första versionen av läroplanen MCP for Beginners släpptes
- Grundstrukturen för alla 10 huvudavsnitt skapades
- En visuell läroplansöversikt för navigering implementerades
- Inledande exempelprojekt i flera programmeringsspråk lades till

### Kom igång (03-GettingStarted/)
- Exempel på den första serverimplementeringen skapades
- Vägledning för klientutveckling lades till
- Instruktioner för integrering av LLM-klienter inkluderades
- Dokumentation om VS Code-integrering lades till
- Server-Sent Events implementerades (SSE) serverexempel

### Grundläggande koncept (01-CoreConcepts/)
- En detaljerad förklaring av klient-serverarkitekturen lades till
- Dokumentation om viktiga protokollkomponenter skapades
- Meddelandemönster i MCP dokumenterades

## 23 maj 2025

### Lagringsstruktur
- Lagringsplatsen initierades med en grundläggande mappstruktur
- README-filer för varje huvudavsnitt skapades
- Infrastruktur för översättning sattes upp
- Bildmaterial och diagram lades till

### Dokumentation
- En inledande README.md med en översikt över läroplanen skapades
- Lades till CODE_OF_CONDUCT.md och SECURITY.md
- SUPPORT.md med vägledning för att få hjälp sattes upp
- En preliminär struktur för studiehandledningen skapades

## 15 april 2025

### Planering och ramverk
- Den inledande planeringen av läroplanen MCP for Beginners
- Lärandemål och målgrupp fastställdes
- Läroplanens struktur med 10 avsnitt skisserades
- Ett konceptuellt ramverk för exempel och fallstudier utvecklades
- Inledande prototyp-exempel för nyckelbegrepp skapades

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->