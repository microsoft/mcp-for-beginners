# Ændringslog: MCP for begyndere – pensum

Dette dokument registrerer alle væsentlige ændringer af pensummet om Model Context Protocol (MCP) for begyndere. Ændringerne er dokumenteret i omvendt kronologisk rækkefølge (nyeste ændringer først).

## 10. december 2026

### Opdater værktøjer, modelekspler og afhængigheder

- Tilføjet en valgfri [øvelse i lokalt kodesøgning](./03-GettingStarted/02-client/solution/python/code-lookup/README.md)
  med et midlertidigt repository samt en Python-stdio-klient og -server. Den
  forklarer procesrettigheder, lokale cacher og eksponering af modeldata.
- Opdateret den aktuelle Inspector-vejledning og kørbare kommandoer til den opdaterede
  [Inspector 2.18.0](./03-GettingStarted/13-mcp-inspector/README.md).
  Den tidligere version 2.17.0 er berørt af en
  [rådgivning fra upstream](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
  Historiske valideringsregistreringer beholder de versioner, de testede.
- Erstattet eksempler med forældede modeller i Foundry Toolbox-konfigurationen
  og [lektionen om direkte generering](./05-AdvancedTopics/mcp-sampling/README.md)
  med `gpt-5.6-sol`. Genereringseksemplet bruger Responses API's reasoning effort i stedet for temperature og forklarer begrænsningerne for outputtokens.
  indsats i stedet for temperature og forklarer begrænsningerne for outputtokens.
- Opdateret afhængighederne til OpenAI, httpx2 og Azure Identity i berørte eksempler.
  Modul 10 kontrollerer nu, at lockfilen er konsistent, og validerer frosne `uv` og
  hashverificerede `pip` installationer i CI.
- Fastlåst Modul 11's `httpx2` til `2.17.1`, kompatibel med den dokumenterede
  Python 3.13-runtime, og tilføjet `aiohttp`, som kræves af asynkron Azure Identity.
- Rettet [C# klientlektionens](./03-GettingStarted/02-client/README.md)
  links til de officielle eksempler på prompts og ressourcer.

## 5. december 2026

### Håndter fund fra gennemgangen af offentliggørelsesparathed

- Opdateret den uforanderlige `cross-spawn` override til upstream-version 7.1.1
  commit og opdateret berørte npm-lockfiler for
  [GHSA-w3gc-668g-rf8f](https://github.com/advisories/GHSA-w3gc-668g-rf8f).
  Dette afløser den tidligere afhjælpning med version 7.1.0 for den nyligt offentliggjorte sikkerhedsmeddelelse;
  den daterede migreringsregistrering er uændret.
- Fjernede ikke-godkendte baggage-egenskaber, før providerforespørgsler blev videresendt,
  og afviste flere klientgodkendelsesmetoder ved begge lokale token
  slutpunkter. Regressionstests i Python og TypeScript dækker rettelserne.
- Opdaterede Microsofts skabelon til sikkerhedsrapportering og ignorerede lokale
  miljøvarianter, indlejret buildoutput og pytest-cacher, samtidig med at
  miljøskabelonerne blev bevaret.
- Fjernede tre genererede MCP Apps-filer fra versionsstyring. Eksemplets
  vejledning bygger nu UI-bundtet før opstart; den rene build og
  den ressourceprøve, der bruger SDK'et, genererer det påkrævede output igen.
- Rettede aktuelle overensstemmelsesoversigter, opdaterede README'ens eksempel-CI
  dokumentation til den seneste 37/37-kørsel på hovedgrenen og erstattede to ødelagte Watch-
  og Star-badgeadresser. Tidligere daterede revisionsresultater er uændrede.

### Fuldfør overensstemmelsesporten for klienten/og serveren

- Tilføjet en Python-SDK-driver, der kun bruger loopback, til alle 32 påkrævede upstream-klientscenarier uden en fejlbaseline, og bevaret wire-registreringer for hvert scenario.
  Tilføjet en negativ klient, der skal fejle den præcise kontrol for manglende metadata.
- Runner-tests afviser manglende dokumentation, uventede beståede tests og uvedkommende fejl.
  Rettet den kanoniske Python-gateway, så den bufferer abonnementsvar, og tilføjet
- replikidentitetsmetadata. Fire kontroller består nu, hvilket reducerer dens baseline fra
  34 til 30; de resterende mangler er tydelige og udgør ikke en påstand om fuld overensstemmelse.
  Den efterfølgende rettelse af loopback-Origin reducerer denne baseline til 29 kontroller,
- hver mærket
  . Den separate reference `not implemented in lesson scope`fixture består 37
  37 påkrævede serverscenarier uden en baseline; dens/resultat certificerer ikke lektionseksemplet med kurven.
  Opdateret
- dokumentationen til porten [, testende](./.github/conformance/README.md)lektion, egenskabsmatrix og implementeringsrapport. Dette afløser den
  tidligere påstand om en port, der kun dækkede serveren; de historiske resultater findes stadig i Git-historikken.
  Bevar dateret fjerninteroperabilitetsdokumentation

### Tilføjet

- wire-observationer fra Microsoft Learn [en afvist opdagelsesforespørgsel fra juli og en separat, udtrykkelig ældre forbindelse](./03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md):
  der forhandlede 2025-06-18 og oplistede værktøjer. Ingen værktøjskald eller legitimationsoplysninger.
  Tilføjet en tilvalgsbaseret observatør og fem offline-tests, der afviser lydløs nedgradering,
- adskiller autorisationsfejl og forhindrer, at et ældre katalog beskrives som
  dokumentation fra juli. Eksempel-CI kører dem også igen, når en optagelse ændres.
  Opdateret egenskabsmatricen og implementeringsrapporten, samtidig med at
- forbeholdene for Foundrys hostede slutpunkt og observationen fra 3. december blev bevaret.
  4. december 2026

## Luk produktionshullerne i beslutningsnotatet

### Tilføjet praktiske laboratorieøvelser, hver med lokale fixtures og negative tests:

- Varige opgaver
  - [: valgfrit,](./05-AdvancedTopics/mcp-tasks/README.md)vedvarende håndtag,
    input, hensigt om annullering og en `tasks/update` anden kaldende part afvist.
    Gatewaypolitik
  - [routing og](./05-AdvancedTopics/mcp-gateway-policy/README.md):
    headere kontrolleret mod brødteksten, optrapning af scope, `Mcp-Param-*` og W3C-tracekontekst.
    Valgfrit modul om virksomhedsgodkendelse
  - [brugerdelegering, klientlegitimationsoplysninger og EMA ID-JAG-udvekslingen med](./05-AdvancedTopics/mcp-enterprise-auth/README.md):
    tre forskellige målgrupper.
    Opdagelse er ikke tillid
  - [lokal](./06-CommunityContributions/discover-vs-trust/README.md):
    validering, Beta-udvidelser mærket med deres fase og et `server.json` valgfrit Skills-modul, der sammenligner en betroet skill med en ændret udgave.
    Migrér en november-peer
  - [gamle og nye traces, en fejl ved lydløs nedgradering og et migreringskort](./03-GettingStarted/20-migrate-legacy-peer/README.md):
    for hvert sprog. Python-, TypeScript-, C-
    -, Rust- og Java-løsninger driver de#samme fastfrosne peers med deres eget SDK, og hver løsning beviser, at en tilladelses
    fejl aldrig vælger den ældre revision.
    To reelle replikaer
  - [og](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md)
    værktøjsdesign [Udvidede eksisterende lektioner:](./08-BestPractices/tool-design/README.md).
- 3.18 får et samtykkeforløb i URL-tilstand.
  - 3.19 får deduplikering på applikationsniveau og en wire-optager.
  - 5.4 indleder nu med eksplicitte argumenter, ressource-URI'er og autorisation.
  - 5.6 har fået titlen »Kald en model direkte«.
  - Livscyklussætningerne i 3.2 og 3.13 hævder ikke længere, at den første
  - forespørgsel altid er den samme.
    Porterede lektionen om den tilstandsløse kerne til Java og Rust og lektionen om flere rundrejser
- til Java. Alle fem sprog afspiller nu ét fælles wire-transkript i
  eksempel-CI.
  Fandt ud af, at
- i TypeScript SDK 2.4.0 holder op med at kontrollere protokol `serveStdio` versionen efter den første moderne forespørgsel. TypeScript-eksemplet på den tilstandsløse kerne
  tilføjer en mærket kontrol pr. forespørgsel, der returnerer
  , og `-32022`TypeScript-migreringskortet
  [forklarer hvorfor.](./03-GettingStarted/20-migrate-legacy-peer/cards/typescript.md)
  Opdaterede C
- eksemplerne og testene fra# 2.4.0 til 2.4.1. `ModelContextProtocol` Tilføjet et upstream-workflow til overensstemmelsestest, fastlåst til
- . Det kører serveren fra lektion 3.17
  `@modelcontextprotocol/conformance@0.2.0-alpha.12`mod en registreret baseline over kendte fejl, kræver, at en fixture-server
  består alle påkrævede scenarier, og kræver, at en med vilje fejlbehæftet
  server fejler versionskontrollerne.
  Opdateret
- : omfanget 00–12, den daterede SDK-matrice og `AGENTS.md`forskellen mellem Inspector, gendannelse af pakker og resultater af overensstemmelsestests.
  Tilføjet TypeScript-porteringer af
- cacheøvelsen
  [gatewaypolitikøvelsen](./04-PracticalImplementation/caching/typescript/README.md),
  og kernekontrakten i det [valgfrie modul om virksomhedsgodkendelse](./05-AdvancedTopics/mcp-gateway-policy/README.md),
  Hver øvelse køres i eksempel-CI.
  [Tilføjet optagede traces til](./05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/README.md).
  realtidsstreaming
- og [sidevogne for pålidelighed](./05-AdvancedTopics/mcp-realtimestreaming/README.md)
  »spørg igen senere«, »fortæl mig, når kataloget ændres« og »fortæl mig, hvordan denne [forespørgsel forløber«, side om side, hver med et fejltrace.](./08-BestPractices/reliability-sidecars/README.md):
  Tilføjet en
  egenskabsmatrice
- der angiver dokumentationen eller en grund til, at den er IKKE VERIFICERET, for hver sprog-celle. [Tilføj øvelser om abonnementer og caching](./03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md)
  Tilføjet

### lektion 3.19

- i [Python: en](./03-GettingStarted/19-subscriptions/README.md) strøm med et ressourcefilter, det
  bekræftede filter og abonnements-id, cachetømning ved `subscriptions/listen` en kontrolleret serverlukning og ny lytning med genhentning, fordi oversete
  hændelser ikke afspilles igen. Otte SDK-tests køres i CI, herunder pludselig transport `ResourceUpdated`,
  EOF, en ny forbindelse, afstemning af forældet cache og opdateringer efter gendannelse.
  Tilføjet
  cacheøvelsen
- til [modul 4:](./04-PracticalImplementation/caching/README.md) og
  hints, `ttlMs` cache `cacheScope` tilstande, fjernelse af forældede markører og partitionerede delte lagre. Private cachepartitioner `use`/`refresh`/`bypass` omfatter de validerede legitimationsoplysninger og den gældende autorisations
  kontekst, ikke kun et bruger-id. Regressionstests dækker reducerede scopes, tokenrotation,
  politikændringer og ændringer af lejer for samme subjekt.
  Rettede Inspector-meddelelsesloggen
  et eksempel, der starter med opdagelse, ikke et
- obligatorisk håndtryk (, klientlektionens
  bemærkninger om opdagelse, sikkerhedslektionens)krav og punkter om OAuth-hærdning samt abonnementsgendannelsesformuleringen og udvidelsesfaserne i `ping` vejledningen fra 2026-07-28.
  Bedste praksis angiver nu `_meta` resultattypen fra Tasks-udvidelsen.
  Videresend anmodninger i bidder gennem den nye gateway
  Rettede, at TypeScript-gatewayen i lektion 3.17 returnerede HTTP 500 for gyldige anmodninger i bidder, `task` ved at fjerne den indgående transfer-encoding-header, før den bufferlagte body videresendes.

### Tests på tværs af replikaer sender nu anmodninger i bidder direkte

- gennem hvert sprogs gateway uden testoptageren.
  Ret den processtartende afhængighed i nye eksempler
  Fastlåste begge nye TypeScript-eksemplers transitive
  afhængighed til

### det verificerede upstream-commit for version 7.1.0, som matcher de eksisterende eksempler.

- Dette retter `cross-spawn` injektion af batchfilkommandoer i Windows
  og
  argumentinjektion i Windows [uden at ændre fastlåsningerne af MCP SDK.](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
  Tilføj eksempler på elicitering med flere rundrejser [Tilføjet](https://github.com/advisories/GHSA-m6qr-m48x-3xhh)
  lektion 3.18

### i

- Python, TypeScript og C: [valg af ikke-følsom stil med eksplicitte bruger](./03-GettingStarted/18-multi-round-trip/README.md) beslutninger, beskyttet tilstand, nye id'er ved gentagne forsøg og præcist ekko af tilstanden.
  Tilføjet kontroller af funktioner, accept#afslag
  annullering, ugyldigt input, manipulation, udløb,
- kalderens/argumentbinding og genafspilning mod faktiske SDK-servere og/klienter. Forhåndsvisningen er skrivebeskyttet; tilstandsbeskyttelse håndhæver ikke engangsbrug.
  Linket de nye lektioner om elicitering og eksplicit kontekst fra/bemærkningen om erstatning af Sampling
  Eksempler med direkte providere er fortsat den anbefalede erstatning til generering.
- Tilføj moderne tilstandsløse eksempler
  [Tilføjet](./03-GettingStarted/14-sampling/README.md).
  lektion 3.17

### i Python,

- TypeScript og C: [reel opdagelse, uafhængige metadata for forespørgsler, eksplicitte](./03-GettingStarted/17-stateless-core/README.md) kurvehåndtag bundet til kalderen, tilladelseslistede dokumenter og to SDK-lyttere
  bag en gateway med round-robin.#Tilføjet wire- og SDK-klienttests for fortsættelse på tværs af replikaer, ejerskab,
  konsistens mellem headere, versionsfejl og private cachehints. Eksemplet bruger
  undervisningsidentiteter via loopback og delt lagring i processen, ikke produktions
- godkendelse eller distribueret persistens.
  Ret sårbare dotenv-afhængigheder
  Opdaterede Python-løsningerne til modelklient og begrænset godkendelse fra
  til

### , den første rettede version for

- CVE-2026-28684
  `python-dotenv==1.2.1` Sikkerhedsmeddelelsen vedrører symlink-følgning under `1.2.2`omskrivning; disse
  [eksempler indlæser miljøfiler i stedet for at kalde de berørte skrive-API'er.](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
  De to andre dotenv-advarsler henviste til manifests for lektion 3.14, der blev slettet i `.env` fjernelseslaget. GitHub rapporterer nu, at advarslerne 1602
  og 1603 blev rettet, efter at fjernelserne
- nåede standardgrenen; de blev ikke afvist manuelt.
  Fjern ugyldige selvstændige MCP-eksempler/Fjernede den forældreløse Rust-klientliste: dens ældre livscyklus og ikke-eksisterende
  søstersti erstattes af den kørbare

### moderne Rust-klient

- Fjernede selvstændig Sampling-kode, produktopgave og
  duplikeret sammenligning med direkte providere fra lektion 3.14. Sampling er fortsat forældet, selv
  [i MRTR;](./03-GettingStarted/02-client/solution/rust/README.md).
- det, der erstattede dette,
  linker til klienter med direkte providere, direkte generering og aktuel elicitering.
  Det, der erstattede dette, linker til klienter med direkte providere, direkte generering og aktuel elicitering. [linker til klienter med direkte providere, direkte generering og aktuel elicitering.](./03-GettingStarted/14-sampling/README.md)
  .
- Opdaterede navigationen og medlemskabet af eksempelsuiten. Integritetskontrol af fortsættelse,
  udløb, anmodnings-/binding til kalder og replay-kontroller forbliver i en
  testfixture, der kun bruges til elicitering; ingen forældet Sampling-payload er nødvendig.
- Bevarede [lektionen om, hvad der er ændret](./01-CoreConcepts/mcp-2026-07-28.md),
  lektionerne i modul 05 om eksplicit kontekst og direkte generering samt historiske
  poster nedenfor. Ingen SDK-versioner blev ændret, og der blev ikke tilføjet nye kursuseksempler.
- Oversættelsesfiler blev ikke redigeret. Præcise fjernelser, erstatningslinks,
  valideringsbegrænsninger og kilder til regenerering er dokumenteret i
  [migrationsloggen](./working/mcp-2026-07-28-migration.md#removal-ledger).

### Migrationsrevision af MCP-eksempler 2026-07-28

En revision af alle eksempler i forhold til [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)
viste, at repositoryet allerede bruger målets SDK'er, så migreringen er lille. Den
fulde oversigt og resultater findes i
[arbejdsdokumentet/mcp-2026-07-28-migration.md](./working/mcp-2026-07-28-migration.md).

- **Server til databaseøvelser (`11-MCPServerHandsOnLabs/solution`)** bruger ikke længere
  SDK'ets forældede hjælper til protokollogning. Rapportværktøjet logger et renset
  antal rækker til stderr via Pythons `logging` modul, fordi Logging-
  funktionaliteten er forældet i 2026-07-28. Wire-testene og den engelske øvelsestekst blev opdateret, så de stemmer overens, og suiten består nu med forældelses-
  advarsler behandlet som fejl.
  JavaScript
- **TypeScript-stdio-server (`03-GettingStarted/05-stdio-server/solution/typescript`)**
  pakkebeskrivelsen nævner nu specifikation 2026-07-28 i stedet for 2025-11-25.
  Koden brugte allerede det moderne `serveStdio` indgangspunkt.
- Ingen SDK-versioner blev ændret; de eksisterende versionsbindinger stemmer allerede overens med de aktuelle mål.

## 3. december 2026

Poster for denne dato vises med de nyeste først.

### Dækning af Microsoft Foundry Toolbox (fase 1–3)

Flettet den 3. december 2026 som tre stablede PR'er:
[#1335](https://github.com/microsoft/mcp-for-beginners/pull/1335) (fase 1),
[#1336](https://github.com/microsoft/mcp-for-beginners/pull/1336) (fase 2) og
[#1337](https://github.com/microsoft/mcp-for-beginners/pull/1337) (fase 3),
der hver bygger videre på den foregående.

- **Forklarede forskellene mellem Foundry Toolkit, Toolbox og MCP-broen** i lektion 3.7 og
  lektion 5.13. Tilføjede krydslinkede ordlisteopslag for Foundry Toolkit, Foundry
  Toolbox og MCP-broen, så
  [ordlisten](./00-Introduction/glossary.md) nu omfatter 45 termer (#1335).
- **Tilføjede den valgfrie lektion 3.16,
  [Hvad er Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md)**,
  markeret som *Valgfri – kræver cloud*. Den oplister en toolbox' værktøjer med MCP
  Inspector og en Python-klient, forklarer, at `require_approval=always`
  ikke blokerer et kald ved slutpunktet, og indeholder trin til oprydning. Offline-
  test findes i `03-GettingStarted/tests/python/test_toolbox.py`; livekørsler
  mod en rigtig toolbox blev ikke udført (#1336).
- **Tilføjede den valgfrie lektion 5.18,
  [Hostet agent med Foundry Toolbox](./05-AdvancedTopics/mcp-foundry-toolbox/README.md)**,
  markeret som *Valgfri – kræver cloud*, med kun Python- og .NET-eksempler. En
  kalder spørger brugeren, før et værktøj, der kræver godkendelse, bruges, og afviser, hvis ingen
  kan svare. Lektionen dækker også versionsbinding, værktøjssøgning og
  logon på brugerens vegne, mærker Preview-funktioner og indeholder
  trin til oprydning. Offline-godkendelsestestene køres i CI med (pytest til Python og en
  .NET-smoke runner); livekørsler mod en rigtig toolbox blev ikke udført
  (#1337).
- **Oplistede begge lektioner som *Valgfri – kræver cloud*** i rodens README,
  studievejledningen og lektionslisterne for modul 03 og modul 05. Hver liste
  angiver, at lektionen kræver betalte (Azure-ressourcer). Registeret til eksempelvalidering
  (`.github/samples.json`) omfatter nu Python-eksemplet fra lektion 3.16 og
  .NET-projekterne fra lektion 5.18, og Dependabot kontrollerer NuGet-pakker under
  `05-AdvancedTopics`.
- **Validering af hovedgrenen:** Ved `main` commit `8c13e61`bestod
  [kørslen af eksempelvalidering](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199705659)
  alle 31 jobs (ét udvælgelsesjob og 30 jobs for eksempelprojekter). Disse
  omfatter Python-testene for modul 03, som dækker lektion 3.16, samt Python- og .NET-jobbene for lektion 5.18. Kørslen af
  CodeQL
  [bestod](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199704093)
  alle seks sproganalyser. Eksempelvalideringskørslerne for de to tidligere
  merge-commits blev annulleret, fordi workflowet annullerer en igangværende kørsel,
  når der kommer et nyere push. Eksempeltestene køres offline; ingen brugte en live-
  toolbox, Azure-ressourcer eller en udrullet model.
- Kompatibilitet mellem Toolbox og MCP `2026-07-28` er ikke blevet testet i dette
  kursus. Sporingssagen
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334), blev
  lukket med en note om, at valideringen følges op med Toolbox-
  teamet. Der er ikke registreret noget resultat af en kompatibilitetstest her.
- Ændringer i den engelske kildetekst kræver automatisk nyoversættelse, herunder den nye
  lektion og eksempel-README-filerne. Genererede oversættelser og oversatte billeder
  blev ikke redigeret.

### Læringsforløb for begyndere og aktuel status

Flettet i PR'er [#1318](https://github.com/microsoft/mcp-for-beginners/pull/1318)
til og med [#1332](https://github.com/microsoft/mcp-for-beginners/pull/1332), én
PR pr. område. Dette var hovedsageligt en dokumentationsændring, men fire af PR'erne ændrede også
kode, notebooks eller test (angivet nedenfor).

- **Omlagde rodens README** med fokus på en hurtig start, læringsmål, et læringsforløb i fem faser,
  niveau- og tidsestimater samt nødvendig baggrundsviden.
  Materiale om vedligeholderstatus blev flyttet ud af elevteksten og ind i denne
  ændringslog og [afhjælpningsrapporten](./REMEDIATION_REPORT.md).
- **Tilføjede en ordliste** med 42 centrale termer i
  [`00-Introduction/glossary.md`](./00-Introduction/glossary.md) og opdaterede
  studie- [vejledningen](./study_guide.md) med læringsforløb, herunder en
  hurtig rute (00, 01, 03.01, 03.02, 03.13 og derefter 02) med tidsestimater.
- **Reviderede alle 13 moduler (00-12)** til begyndere med tydeligere mål,
  forudsætninger og næste trin. PR'en for hvert modul oplister de ændrede engelske
  kilder.
- **Ændrede kode og test sammen med lektionerne:**
  - Værktøjskald foreslået af modellen kræver nu godkendelse i LLM-klientløsningerne
    på alle fem sprog, og lektionen om MCP Apps mærker sine kontrolelementer
    (#1332).
  - TypeScript-løsningen med enkel autentificering håndterer tokenfiler i et dedikeret
    modul og har tokentest (#1332).
  - Tilføjede en Python-test for lommeregneren
    (`03-GettingStarted/samples/python/test_calculator.py`, #1325) og en
    dokumenttest for databaseøvelsen
    (`11-MCPServerHandsOnLabs/solution/tests/test_documents.py`, #1329).
  - Reviderede to notebooks i modul 05 (#1323) og opdaterede registeret til eksempelvalidering
    samt (`.github/samples.json`) dets test (#1332).
- **Validering af hovedgrenen:** Ved `main` commit `5fea3b7`bestod
  [kørslen af eksempelvalidering](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840)
  alle 29 jobs (ét udvælgelsesjob og 28 jobs for eksempelprojekter), og
  [CodeQL-kørslen](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357)
  bestod alle seks sproganalyser. Disse tal dækker kun disse workflows.
  De beviser ikke, at alle uddrag i lektionerne kan køres, og de dækker ikke live-
  udbydere, grafiske værktøjer eller hjælpemidler, privatliv for tokenfiler i Windows
  eller lukning af sikkerhedsadvarsler.
- Ændringer i den engelske kildetekst kræver automatisk nyoversættelse. Ingen ændringer i oversættelser
  er blevet flettet siden 2. december, så oversatte kopier kan være bagefter disse
  opdateringer. Genererede oversættelser og oversatte billeder blev ikke redigeret.

### MCP-migrering 2026-07-28, CI-dækning og afhængighedsopdateringer

Flettet den 3. december 2026 i PR'er
[#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) til og med
[#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302).

- **Migrerede førstepartslektioner og -eksempler i modul 00-12** til MCP
  `2026-07-28`: tilstandsløse anmodninger, `server/discover`, metadata for anmodninger,
  `resultType`, samt den reviderede vejledning om autorisation og sikkerhed. Modul-
  PR'er: [#1293](https://github.com/microsoft/mcp-for-beginners/pull/1293) (00),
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
  [#1283](https://github.com/microsoft/mcp-for-beginners/pull/1283) (11), og
  [#1288](https://github.com/microsoft/mcp-for-beginners/pull/1288) (12).
- **Erstattede forældede eller ikke-understøttede eksempler** (opdigtede API'er, ældre
  bagkanaler samt ikke-understøttede statistikker og påstande om overholdelse) med
  eksempler, der kan køres og er aktuelle.
- **Flettede de modulafgrænsede afhængighedsopdateringer** for modul 02, 03, 04 og
  10 ([#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278),
  [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279),
  [#1282](https://github.com/microsoft/mcp-for-beginners/pull/1282), samt
  [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277)). Den
  fuldstændige migrering af modul 04 i #1301 afløser den minimale #1282-opdatering.
- **Tilføjede dækning af eksempelvalidering og opdateringer** i
  [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281): et
  eksempelregister, indbygget validering filtreret efter stier, manifestopdagelse og
  Dependabot-dækning. Den tilføjede også [afhjælpningsrapporten](./REMEDIATION_REPORT.md).
  Manglende kommandoer, afslutninger med statuskode forskellig fra nul og tom testopdagelse medfører fejl i stedet for
  at blive sprunget over.
- **Flettede opdateringer af historiske dokumenter** i
  [PR #1280](https://github.com/microsoft/mcp-for-beginners/pull/1280).
- **Flettede rutinemæssige afhængighedsopdateringer:** `@modelcontextprotocol/node` 2.1.0 i
  CIMD/DCR-autentificeringseksemplet (#1304), Spring Boot starter parent 4.2.0 (#1313),
  samt pydantic, httpx og python-dotenv (#1314 til og med #1317).
- Flettede programrettelser dokumenterer ikke, at GitHubs sikkerhedsadvarsler er lukket.
  Vedligeholdere bør bekræfte advarslernes status, scanning efter hemmeligheder og de effektive
  CodeQL-indstillinger med autoriseret adgang til fanen Security. Detaljer holdes ude af denne
  offentlige fil.

### Historisk udgangspunkt og navigation til afhjælpning

- Markerede [revisionsrapporten](./AUDIT_REPORT.md) som et historisk udgangspunkt fra 2. december
  uden at omskrive dens oprindelige tal eller resultater for eksemplerne.
- Linkede til [afhjælpningsrapporten](./REMEDIATION_REPORT.md) om efterfølgende
  ændringer, aktuel verifikationsdækning og resterende blokeringer. Dette
  tilhørende dokument blev flettet i
  [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281).
- Præciserede værts-, klient-, server- og modelansvar i rodens
  README og studievejledningen. SDK-versioner alene dokumenterer ikke overensstemmelse.
- Registrerede et pagineret øjebliksbillede af Dependabot-advarsler fra begyndelsen af 3. december (185
  returnerede poster, hvoraf én allerede var rettet,) som historisk og ikke som den aktuelle
  advarselsstatus. Åbne programrettelser er ikke det samme som lukninger i produktion; utilgængelige indstillinger for scanning efter hemmeligheder
  og sikkerhed forbliver ubekræftede.

## 2. december 2026

### Valideringsrevision og præciseringer af protokollen

- Tilføjede en dateret [revisionsrapport](./AUDIT_REPORT.md) med et udgangspunkt baseret på officielle kilder,
  oversigt over eksempler, observerede kommandresultater, dækningshuller og
  prioriteret opfølgningsarbejde. Dette er en delvis revision, ikke en sikkerhedsgodkendelse
  eller en påstand om, at alle eksempler fungerer.
- Rettede `2026-07-28` MRTR-eksemplet, felterne for påkrævede resultater og cache,
  fjernelse af transport, krav til opdagelse og kontrol af udsteder i autorisationssvar
  checks. Præciserede integritetsbeskyttelse og binding til kalder for ekkoet tilstand.
- Adskilte bevidst bevarede eksempler med ældre SDK'er fra tilgængeligheden af aktuelle SDK'er
  og rettede studievejledningens betegnelser for Tasks og SSE.
- Forberedte separate modulafgrænsede afhængigheds- og beregningsrettelser; deres
  verificering og sammenlægningsstatus er registreret i revisionsrapporten og, for den
  senere migrering, i [afhjælpningsrapporten](./REMEDIATION_REPORT.md).
- Blev også sammenlagt den 2. december: Python-klienten følger nu værktøjskatalogets
  sideinddeling ([#1270](https://github.com/microsoft/mcp-for-beginners/pull/1270)),
  ødelagte links til ressourcer for avanceret sikkerhed blev rettet
  ([#1271](https://github.com/microsoft/mcp-for-beginners/pull/1271)), Python-
  eksempler blev tilpasset understøttede MCP SDK-versioner
  ([#1272](https://github.com/microsoft/mcp-for-beginners/pull/1272)), og
  rutinemæssige afhængighedsopdateringer blev integreret (#1257 til #1269 og #1273 til
  #1276).
- Engelske kildeændringer kræver automatisk nyoversættelse. Genererede oversættelser
  og oversatte billeder blev ikke redigeret.

## 9. september 2026

### MCP-tilpasning til den endelige specifikation 2026-07-28

Opdaterede det engelske pensum fra vejledning til release candidate og `2025-11-25`
baseline til den endelige MCP- `2026-07-28` specifikation.

- **Opdaterede**: referencer til den aktuelle version, specifikationslinks, vejledning om tilstandsløse
  anmodninger, `server/discover`Streamable HTTP-headere og Tasks-
  udvidelsens livscyklus i 38 engelske dokumentationsfiler.
- **Rettede**: Elicitation bruger nu `elicitation/create`, Sampling bruger
  `sampling/createMessage`, og `InputRequiredResult.resultType` bruger
  `"input_required"`.
- **Erstattede**: den unøjagtige lektion om Root Context-samtaletilstand med en
  protokolkorrekt Roots-lektion, der dækker informative filsystemtips, det
  aktuelle forløb med flere rundrejser, sikkerhedsgrænser og migreringsmuligheder.
- **Præciserede**: Roots, Sampling, Logging og Dynamic Client Registration er
  forældede i `2026-07-28`, og deres anbefalede erstatninger samt tidligste
  fjernelsesdato er dokumenteret.
- **Mærkede**: eksempler, der stadig afhænger af MCP `2025-11-25`, HTTP+SSE,
  initialiseringshåndtryk eller protokolsessioner, som ældre
  kompatibilitetseksempler i stedet for at præsentere dem som aktuelle implementeringer.
- **Sikkerhedsvejledning**: Opdaterede de selvstændige sikkerhedsvejledninger, så de bruger
  autorisation pr. anmodning og eksplicitte applikationstilstandshåndtag i stedet for
  fjernede protokolsessions-id'er. Client ID Metadata Documents er nu den
  foretrukne registreringsmetode, mens DCR kun er dokumenteret af hensyn til kompatibilitet.
- **Supplerende materiale**: Opdaterede studieguide, bidragyderens tjekliste,
  Publora-casestudiet og APIM-casestudiet. APIM-gennemgangen anbefaler nu
  det aktuelle Streamable HTTP- `/mcp` endpoint i stedet for det forældede `/sse`.
- **Kanoniske links**: Erstattede udfasede specifikations-URL'er og URL'er til udkast i engelske
  Markdown-kildefiler med versionsbestemte `2026-07-28` links, samtidig med at eksplicitte
  links til ældre versioner blev bevaret, hvor et eksempel stadig er låst til ældre værktøjer.
- **Stabile filnavne**: Omdøbte vejledningen til den endelige specifikation og to sikkerheds-
  vejledninger for at fjerne suffikser for release candidate og årstal og opdaterede derefter alle engelske
  hyperlinks til deres stabile stier.
- **Nyt eksempel på autorisation**: Tilføjede en testet
  [TypeScript MCP `2026-07-28` ressourceserver](./02-Security/samples/cimd-dcr-auth/README.md)
  der sammenligner foretrukne Client ID Metadata Documents med forældet Dynamic
  Client Registration som reserve. Eksemplet omfatter RFC 9728-opdagelse, JWKS-
  validering, omfang pr. værktøj, tolv tests og en Auth0-konfigurationsgennemgang.
- **Oversættelsens omfang**: Kun engelske kildefiler blev redigeret; genererede
  oversættelser og oversatte billeder er uændrede, da de oversættes automatisk.

## 29. juli 2026

### Nyt ledsagende modul 08: Reliability Sidecars og sikre gentagelser

Tilføjede en leverandøruafhængig ledsagende lektion om MCP-værktøjer, der skaber virkninger
i den virkelige verden, tilpasset den endelige `2026-07-28` specifikation.

- **Ny**: Den [ledsagende lektion om reliability sidecar][reliability-sidecar]
  bruger én historie om supportsager, to Mermaid-diagrammer og et beslutningsforløb for gentagelse
  til at forklare stabile operationsnøgler, atomisk optagelse af dubletter,
  afstemning, dokumentation og grænsen for Tasks-udvidelsen.
- **Ny**: En fejlindsprøjtningsøvelse med Python-standardbiblioteket og SQLite
  bruger separate operations- og sagsdatabaser til at demonstrere, at et svar går tabt,
  efter at en ekstern effekt er gennemført. Seks deterministiske tests dækker naiv
  duplikering, beskyttet gendannelse efter genstart, konflikter mellem indhold, cachelagrede resultater,
  aktive krav og samtidig optagelse af dubletter.
- **Opdateret**: Modul 08 linker nu til den ledsagende lektion, identificerer den
  endelige `2026-07-28` tilstandsløse anmodningsmodel, skelner mellem OpenTelemetry
  observerbarhed og den forældede MCP-logningsfunktion og begrænser sit
  generiske eksempel på gentagelse til skrivebeskyttede operationer.
- **Valgfrit**: Lektionen kobler sine flytbare begreber til én mærket community-
  implementering uden at gøre den hostede tjeneste eller et netværkskald til en del af
  øvelsen.

[reliability-sidecar]: ./08-BestPractices/reliability-sidecars/README.md

## 2. juli 2026

### Ny lektion: MCP-specifikationens release candidate 2026-07-28

Tilføjede dækning af den kommende `2026-07-28` release candidate for MCP-specifikationen (annonceret 21. maj 2026; endelig udgivelse planlagt til 28. juli 2026), sammenfattet ud fra [det officielle blogindlæg med annonceringen](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/). Pensummets baseline forbliver **MCP-specifikationen 2025-11-25** indtil den nye version udkommer, så dette præsenteres som fremadrettet vejledning snarere end som en omskrivning af eksisterende lektioner.

- **Ny**: [01-CoreConcepts/mcp-2026-07-28.md](./01-CoreConcepts/mcp-2026-07-28.md) — en komplet lektion om den tilstandsløse protokolkerne (fjernelse af `initialize` håndtrykket og `Mcp-Session-Id`), de nye `Mcp-Method`/`Mcp-Name` routing-headere, `ttlMs`/`cacheScope` cachemetadata, W3C Trace Context i `_meta`, det formelle framework for Extensions (MCP Apps og den nye Tasks-udvidelse), seks SEP'er til styrkelse af autorisation, udfasningen af Roots/Sampling/Logging og overgangen til fuld JSON Schema 2020-12 for værktøjsskemaer.
- **Opdateret** med fremadrettede henvisninger til den nye lektion:
  - [01-CoreConcepts/README.md](./01-CoreConcepts/README.md): note om protokolversion, afsnittene Sampling/Roots/Logging/Tasks og "What's next"
  - [02-Security/README.md](./02-Security/README.md): henvisning om styrkelse af autorisation
  - [03-GettingStarted/06-http-streaming/README.md](./03-GettingStarted/06-http-streaming/README.md): henvisning om tilstandsløs transport
  - [03-GettingStarted/14-sampling/README.md](./03-GettingStarted/14-sampling/README.md): henvisning om udfasning af Sampling
  - [05-AdvancedTopics/mcp-protocol-features/README.md](./05-AdvancedTopics/mcp-protocol-features/README.md): henvisning om udfasning af Logging og Tasks-udvidelsen
  - [05-AdvancedTopics/mcp-transport/README.md](./05-AdvancedTopics/mcp-transport/README.md): tilstandsløs/henvisning om sessionsrouting
  - [README.md](./README.md): note om "Looking ahead" i specifikationsafsnittet og et nyt `1.1` punkt i tabellen over pensummoduler
  - [study_guide.md](./study_guide.md): fremadrettet punkt under oversigten over Core Concepts og en dateret tilføjelse
  - [03-GettingStarted/11-simple-auth/README.md](./03-GettingStarted/11-simple-auth/README.md): henvisning om `mcp-session-id` transportoversigten før den tilstandsløse anmodningsmodel
  - [05-AdvancedTopics/README.md](./05-AdvancedTopics/README.md): henvisning i moduloversigten om Root Contexts/udfasning af Sampling og Tasks-udvidelsen
  - [05-AdvancedTopics/mcp-security/README.md](./05-AdvancedTopics/mcp-security/README.md): henvisning om styrkelse af autorisation

## 24. juni 2026

### Ny lektion: Brug af MCP i Copilot-appen

- [værktøjsafsnit](./12-tooling/README.md) Tilføjede værktøjsafsnit.
- [MCP i Copilot-appen](./12-tooling/01-copilot-app/README.md)

## 16. juni 2026

### Tilpasning til MCP-specifikationen og validering af eksempler

Validerede pensummet i forhold til den aktuelle **MCP-specifikation 2025-11-25** og de nyeste officielle SDK'er, rettede derefter de resterende forældede specifikationsreferencer og bekræftede, at kerneeksemplerne stadig kan bygges og køres.

#### Rettelser af specifikationsversioner (2025-06-18 / 2025-03-26 → 2025-11-25)

Opdaterede engelsk indhold, hvor der stadig stod, at en ældre specifikationsrevision var den *aktuelle/seneste* standard, og ændrede links til de kanoniske `modelcontextprotocol.io` specifikationsstier:
- **05-AdvancedTopics/mcp-security/README.md**: Opdaterede banneret "Current Standard", introduktionen, overskriften om centrale sikkerhedsprincipper, overskriften om obligatoriske krav, afsnittet om Microsoft Entra ID, linksene under References & Resources og den afsluttende sikkerhedsmeddelelse (8 referencer) til 2025-11-25
- **05-AdvancedTopics/mcp-transport/README.md**: Opdaterede specifikationslinket under Additional Resources og banneret "Current Standard" til 2025-11-25
- **05-AdvancedTopics/mcp-realtimesearch/README.md**: Erstattede det forældede `2025-03-26` link til security-and-trust med den aktuelle side med bedste sikkerhedspraksis for 2025-11-25
- **03-GettingStarted/14-sampling/README.md**: Opdaterede linket til den officielle Sampling-dokumentation til 2025-11-25
- **03-GettingStarted/05-stdio-server/README.md**: Opdaterede referencen i nutid til "current MCP specification" og specifikationslinket under Additional Resources til 2025-11-25 (historiske noter om udfasning af SSE blev bevaret af hensyn til nøjagtigheden)

#### Validering af eksempler mod aktuelle SDK'er

- **TypeScript (03-GettingStarted/01-first-server/solution/typescript)**: `npm install` blev løst `@modelcontextprotocol/sdk@1.29.0`; `tsc --noEmit` bestod uden typefejl — eksisterende `McpServer`/`StdioServerTransport` API'er er fortsat gyldige
- **Python (03-GettingStarted/01-first-server/solution/python)**: Valideret i et isoleret `.venv` med `mcp[cli]` (1.27.2); `py_compile` bestod og `FastMCP.list_tools()` returnerede korrekt `add` samt `subtract` værktøjerne
- Bekræftede, at alle eksempel- `@modelcontextprotocol/sdk` versionsintervaller (`>=1.26.0` / `^1.26.0` / `^1.27.0`) løses korrekt til den aktuelle `1.29.0` uden ændringer, der bryder API-kompatibiliteten

#### Tilpasning af afhængighedslåsninger (lukning af versionsgab)

Opgraderede forældede SDK-låsninger, så hvert eksempel følger den aktuelle MCP-udgivelse i overensstemmelse med konventionen for hele lageret:
- **03-GettingStarted/05-stdio-server/solution/typescript/package.json**: Opgraderede `@modelcontextprotocol/sdk` fra `^1.8.0` → `>=1.26.0` og opdaterede den forældede `"updated for MCP 2025-06-18"` pakke beskrivelse til `"aligned with MCP Specification 2025-11-25"`
- **10-StreamliningAIWorkflows.../lab3/code/weather_mcp/pyproject.toml** og **lab4/code/github_mcp_server/pyproject.toml**: Opgraderede den præcise låste version `mcp==1.23.0` → `mcp>=1.26.0`; genererede begge `uv.lock` filer (`uv lock`) så låsefilerne løses til den aktuelle `mcp 1.27.2` og forbliver synkroniserede med manifestfilerne

#### Analyse af mangler i pensummet — dækning af funktioner i den nyeste specifikation

Bekræftede, at pensummet allerede dækker alle primitiver, der blev introduceret/eller udvidet i MCP 2025-11-25, så der ikke er nogen mangler i indholdet:
- **Sampling**: Lektion 03-GettingStarted/14-sampling samt 05-AdvancedTopics/mcp-sampling
- **Elicitation (herunder URL-tilstand)**: Dokumenteret i 01-CoreConcepts og 05-AdvancedTopics/mcp-protocol-features
- **Roots**: Dokumenteret i 00-Introduction, 01-CoreConcepts og 05-AdvancedTopics/mcp-root-contexts
- **Tasks (eksperimentelle operationer med lang varighed)**: Dokumenteret i 01-CoreConcepts og 05-AdvancedTopics/mcp-protocol-features
- **Værktøjsannoteringer** (`readOnlyHint` / `destructiveHint`): Dokumenteret i 01-CoreConcepts og 05-AdvancedTopics/mcp-protocol-features

### Sikkerhedshærdning og afhjælpning af sårbarheder i afhængigheder

Gennemførte en fuld sikkerhedsgennemgang af alle afhængighedsmanifestfiler og eksempelkildekoden og afhjælpede derefter alle rapporterede npm-advarsler samt ét fund på kodeniveau. Efter afhjælpningen viste `npm audit` rapporterne **0 sårbarheder** i alle reviderede mapper.

#### Sårbarheder i npm-afhængigheder (transitive) — Rettet

Gennemgik alle 15 indtjekkede `package-lock.json` filer. Sårbarhederne var begrænset til transitive afhængigheder hentet ind af udviklingsværktøjet MCP Inspector, OpenAI-klienten og MCP SDK; alle er nu løst uden at ødelægge eksemplerne:
- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/inspector** og **lab3/code/weather_mcp/inspector**: Opgraderede `@modelcontextprotocol/inspector` (`0.16.6` / `0.14.1` → `0.22.0`), hvilket fjernede de medfølgende `ajv`, `brace-expansion`, `diff`, `path-to-regexp` og `ws` advarsler. Tilføjede en npm `overrides` post, der tvinger den rettede `shell-quote@1.8.4` til at eliminere den resterende kritiske advarsel fra `concurrently`; begge lockfiler blev genskabt (nu 0 sårbarheder)
- **03-GettingStarted/samples/typescript**: `npm audit fix` opdaterede den transitive afhængighed `qs` (moderat) til en rettet version
- **03-GettingStarted/samples/javascript**: `npm audit fix` opdaterede den transitive afhængighed `hono` (moderat) til en rettet version
- **03-GettingStarted/03-llm-client/solution/typescript**: `npm audit fix` opdaterede den transitive afhængighed `form-data` (høj) til en rettet version
- **03-GettingStarted/11-simple-auth/solution/typescript**: Genererede den manglende `package-lock.json` så projektet kan genskabes og auditeres (0 sårbarheder)

#### Sikkerhedsrettelse på kodeniveau (OWASP A03: Injektion)

- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/src/server.py**: Fjernede `shell=True` fra værktøjet `open_in_vscode` Den tidligere `subprocess.run(["start", "", vscode_path, folder_path], shell=True)` lod shell-metategn i en mappesti blive fortolket af `cmd.exe` (vektor for kommandoinjektion). Nu startes den opløste `Code.exe` direkte med mappen som argument — uden shell — hvilket er funktionelt tilsvarende og sikkert

#### Python-afhængighedsaudit

- Auditerede alle Python-requirements-sæt med `pip-audit`. `05-AdvancedTopics` og `03-GettingStarted/samples/python` rapporterede **ingen kendte sårbarheder** (deres `mcp` / `httpx` / `pydantic` / `python-dotenv` intervaller opløses til aktuelle, rettede versioner)
- **09-CaseStudy/docs-mcp/solution/python/requirements.txt**: `pip-audit` markerede den transitive afhængighed **`werkzeug` 3.1.1** med tre `safe_join` DoS-advarsler om Windows-enhedsnavne — `CVE-2025-66221`, `CVE-2026-21860`, og `CVE-2026-27199` (alle rettet i 3.1.6). Tilføjede en eksplicit sikkerhedslåsning `werkzeug>=3.1.6` så den rettede version vælges; bekræftede, at begrænsningen opløses korrekt med `chainlit` / `mcp` / `semantic-kernel` stakken

### Omprofilering af produktnavne

Alt pensumindhold blev opdateret, så det afspejler Microsofts omprofilering af produkter:

#### Azure AI Foundry → Microsoft Foundry
- **SUPPORT.md**: Opdaterede Discord-fællesskabslinket
- **AGENTS.md**: Opdaterede henvisningen til Discord-serveren
- **README.md**: Opdaterede henvisninger til teknologiøkosystemet
- **study_guide.md**: Opdaterede henvisninger til casestudier
- **05-AdvancedTopics/README.md**: Opdaterede titel og beskrivelse for modul 5.13
- **05-AdvancedTopics/mcp-integration/README.md**: Opdaterede sektionsoverskrift og beskrivelse
- **05-AdvancedTopics/mcp-foundry-agent-integration/README.md**: Opdaterede hele modulets titel og indhold
- **05-AdvancedTopics/mcp-security-entra/README.md**: Opdaterede krydshenvisningslinket
- **07-LessonsfromEarlyAdoption/README.md**: Opdaterede henvisninger til casestudier
- **07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md**: Opdaterede overskrift, badges og funktioner i afsnit 9
- **08-BestPractices/README.md**: Opdaterede Discord-fællesskabslinket
- **09-CaseStudy/docs-mcp/solution/scenario3/README.md**: Opdaterede henvisningen til Discord-kanalen
- **09-CaseStudy/docs-mcp/solution/python/README.md**: Opdaterede henvisningen til modelimplementering
- **11-MCPServerHandsOnLabs/00-Introduction/README.md**: Opdaterede tabellen over AI-tjenester
- **11-MCPServerHandsOnLabs/03-Setup/README.md**: Opdaterede ressourcehenvisninger

#### AI Toolkit / AITK → Microsoft Foundry Toolkit-udvidelse til VS Code
- **README.md**: Opdaterede henvisninger i hovedpensummet
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md**: Opdaterede modulets titel, oversigt og alle moduloverskrifter
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md**: Opdaterede titel, læringsmål, installationsvejledning og ressourcer
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md**: Opdaterede titel, læringsmål, tabel over MCP-værter og krydshenvisninger
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md**: Opdaterede titel, badges, forudsætninger og ressourcer
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md**: Opdaterede henvisninger til Agent Builder og feedbacklinket
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md**: Opdaterede forudsætninger og henvisninger til udvidelser

---

## 11. april 2026

### Ny lektion, dokumentationsrettelser og afhængighedsopdateringer

#### Nyt pensumindhold tilføjet

**Modul 05 - Avancerede emner**
- **Lektion 5.17: Adversarial ræsonnement med flere agenter og MCP** (`05-AdvancedTopics/mcp-adversarial-agents/README.md`): Ny omfattende vejledning, der gennemgår debatmønstret med modsatrettede synspunkter i multiagentsystemer
  - Mermaid-arkitekturdiagram: to agenter → delt MCP-server → debattransskription → dommer → afgørelse
  - Delt MCP-værktøjsserver (`web_search` + `run_python`) implementeret i Python og TypeScript
  - Modstridende systemprompter (FOR / IMOD / Dommer) med eksplicitte krav til brug af værktøjer
  - Debatorchestrator i Python, TypeScript og C# der styrer runder og videresender argumenter
  - MCP `ClientSession` tilkobling af orchestratoren til reelle værktøjskald
  - Tabel over anvendelsestilfælde (hallucinationsdetektion, trusselsmodellering, gennemgang af API-design, faktatjek, teknologivalg)
  - Sikkerhedshensyn: sandkassekørsel, validering af værktøjskald, hastighedsbegrænsning, revisionslogning
  - Struktureret øvelse med tre praktiske scenarier (kodegennemgang, arkitekturbeslutning, indholdsmoderering)

#### Dokumentationsrettelser

**Modul 03 - Kom godt i gang**
- **05-stdio-server/README.md**: Rettede det ufuldstændige TypeScript-eksempel på en stdio-server — tilføjede den manglende instansiering af transporten (`new StdioServerTransport()`) og `server.connect(transport)` kald, så det svarer til Python- og .NET-eksemplerne i samme afsnit
- **14-sampling/README.md**: Rettede slåfejl — rettede `"Sampling is an davanced features"` → `"Sampling is an advanced feature"`

#### Opdateringer af pensum

**README.md for hovedsiden**
- Tilføjede punkt 5.17 (Adversarial ræsonnement med flere agenter og MCP) til pensumtabellen med et direkte link til den nye lektion

**05-AdvancedTopics/README.md**
- Tilføjede en række for lektion 5.17 i lektionstabellen

**study_guide.md**
- Tilføjede emnet adversarial ræsonnement med flere agenter til mindmappet og prosabeskrivelsen af avancerede emner

#### Kode- og sikkerhedsrettelser

**Modul 05 - Adversarial Agents (`mcp-adversarial-agents`)**
- **Sikkerhedsrettelse — kommandoinjektion**: Erstattede `execSync` shell-interpolation med `execFile` + `promisify` i TypeScript- `run_python` værktøjet, hvilket eliminerede risikoen for kommandoinjektion (LLM-styret kode sendes nu som et bogstaveligt argv-element uden brug af shell)
- **Kobling af MCP-værktøjssløjfen**: Opdaterede Python-debatorchestratoren til at bruge `AsyncAnthropic` klienten (i stedet for blokerende synkron `Anthropic`), videregive en aktiv `ClientSession` direkte til hver agenttur, hente værktøjsdefinitioner via `session.list_tools()` hver tur og afsende `tool_use` blokke via `session.call_tool()` i en løkke, indtil modellen udsender et endeligt tekstsvar

#### Afhængighedsopdateringer

- Opgraderede `hono` til 4.12.12 på tværs af flere pakker (03-GettingStarted, 04-PracticalImplementation, 10-StreamliningAIWorkflows)
- Opgraderede `@hono/node-server` fra 1.19.11 til 1.19.13 i TypeScript-pakker
- Opgraderede `cryptography` fra 46.0.5 til 46.0.7 i Python-pakker (lab 3 og 4 i 10-StreamliningAIWorkflows)
- Opgraderede `lodash` fra 4.17.23 til 4.18.1 i inspector i 10-StreamliningAIWorkflows

#### Oversættelser

- Synkroniserede oversættelser for mere end 48 sprog med de seneste kildeændringer (i18n-opdatering)

---

## 5. februar 2026

### Validering på tværs af hele repositoryet og forbedringer af navigationen

#### Nyt pensumindhold tilføjet

**Modul 03 - Kom godt i gang**
- **12-mcp-hosts/README.md**: Ny omfattende vejledning til opsætning af MCP-værter
  - Konfigurationseksempler til Claude Desktop, VS Code, Cursor, Cline og Windsurf
  - JSON-konfigurationsskabeloner til alle større værter
  - Sammenligningstabel over transporttyper (stdio, SSE/HTTP, WebSocket)
  - Fejlfinding af almindelige forbindelsesproblemer
  - Bedste sikkerhedspraksis for værtskonfiguration

- **13-mcp-inspector/README.md**: Ny fejlfindingsvejledning til MCP Inspector
  - Installationsmetoder (npx, global npm-installation, fra kildekode)
  - Oprettelse af forbindelse til servere via stdio og HTTP/SSE
  - Arbejdsgange til test af værktøjer, ressourcer og prompter
  - VS Code-integration med MCP Inspector
  - Almindelige fejlfindingsscenarier med løsninger

**Modul 04 - Praktisk implementering**
- **pagination/README.md**: Ny vejledning til implementering af sideinddeling
  - Markørbaserede mønstre for sideinddeling i Python, TypeScript og Java
  - Håndtering af sideinddeling på klientsiden
  - Strategier for markørdesign (ugennemsigtig kontra struktureret)
  - Anbefalinger til ydeevneoptimering

**Modul 05 - Avancerede emner**
- **mcp-protocol-features/README.md**: Ny dybdegående gennemgang af protokolfunktioner
  - Implementering af statusmeddelelser
  - Mønstre for annullering af anmodninger
  - Ressourceskabeloner med URI-mønstre
  - Administration af serverens livscyklus
  - Styring af logningsniveau
  - Mønstre for fejlhåndtering med JSON-RPC-koder

#### Navigationsrettelser (Mere end 24 filer opdateret)

**README-filer for hovedmodulerne**
 Indeholder nu links til både den første lektion OG det næste modul

**02-Security-underfiler**
- Alle fem supplerende sikkerhedsdokumenter har nu navigationen "Hvad er det næste?":

**09-CaseStudy-filer**
- Alle casestudiefiler har nu sekventiel navigation:

**10-StreamliningAI-laboratorier**
Tilføjede afsnittet "Hvad er det næste?" til oversigten over modul 10 og til modul 11

#### Kode- og indholdsrettelser

**SDK- og afhængighedsopdateringer**
Rettede den tomme openai-version til `^4.95.0`
Opdaterede SDK fra `^1.8.0` til `>=1.26.0`
Opdaterede mcp-versionslåsninger til `>=1.26.0`

**Kod rettelser**
Rettede ugyldig model `gpt-4o-mini` til `gpt-4.1-mini`

**Indholdsrettelser**
Rettede ødelagt link `READMEmd` → `README.md`, rettede pensumoverskrift `Module 1-3` → `Module 0-3`, rettede sti med forskel på store og små bogstaver
Fjernede ødelagt, duplikeret indhold fra casestudie 5

**Forbedringer af vejledningen til begyndere**
Tilføjede en fyldestgørende introduktion, læringsmål og forudsætninger for begyndere

#### Opdateringer af pensum

**README.md for hovedsiden**
- Tilføjede punkterne 3.12 (MCP-værter), 3.13 (MCP Inspector), 4.1 (Sideinddeling), 5.16 (Protokolfunktioner) til pensumtabellen

**Modulernes README-filer**
Tilføjede lektion 12 og 13 til lektionslisten
Tilføjede afsnittet Praktiske vejledninger med et link til sideinddeling
Tilføjede lektion 5.15 (Brugerdefineret transport) og 5.16 (Protokolfunktioner)

**study_guide.md**
- Opdaterede mindmappet med alle nye emner: opsætning af MCP-værter, MCP Inspector, strategier for sideinddeling, dybdegående gennemgang af protokolfunktioner

## 28. jan. 2026

### Gennemgang af overensstemmelse med MCP-specifikationen 2025-11-25

#### Udvidelse af kernebegreber (01-CoreConcepts/)
- **Ny klientprimitiv – Roots**: Tilføjede omfattende dokumentation om klientprimitiven Roots, der gør det muligt for servere at forstå filsystemets grænser og adgangstilladelser
- **Værktøjsannoteringer**: Tilføjede dokumentation om annoteringer af værktøjers adfærd (`readOnlyHint`, `destructiveHint`) for at træffe bedre beslutninger om værktøjsudførelse
- **Værktøjskald i sampling**: Opdaterede dokumentationen om sampling, så den omfatter `tools` og `toolChoice` parametre til modelstyrede værktøjskald under samplinganmodninger
- **URL-tilstandsbaseret elicitering**: Tilføjede dokumentation om URL-baseret elicitering til eksterne webinteraktioner, der initieres af serveren
- **Opgaver (Eksperimentel)**: Tilføjet et nyt afsnit, der dokumenterer den eksperimentelle funktion Opgaver til wrappers for varig udførelse og hentning af udskudte resultater
- **Understøttelse af ikoner**: Bemærket, at værktøjer, ressourcer, ressourceskabeloner og prompts nu kan indeholde ikoner som yderligere metadata

#### Dokumentationsopdateringer
- **README.md**: Tilføjet en reference til MCP-specifikationsversionen 2025-11-25 og en forklaring af versionsstyring baseret på datoer
- **study_guide.md**: Opdateret læseplansoversigten, så den omfatter Opgaver og værktøjsannoteringer i afsnittet om kernekoncepter; opdateret dokumentets tidsstempel

#### Verificering af overensstemmelse med specifikationen
- **Protokolversion**: Kontrolleret, at alle dokumentationsreferencer peger på den aktuelle MCP-specifikation 2025-11-25
- **Overensstemmelse med arkitekturen**: Bekræftet arkitektur med to lag (datalag + transportlag) dokumentationens nøjagtighed
- **Dokumentation af primitiver**: Valideret serverprimitiver (ressourcer, prompts, værktøjer) og klientprimitiver (sampling, elicitering, logføring, rødder)
- **Transportmekanismer**: Kontrolleret, at dokumentationen om STDIO- og Streamable HTTP-transport er korrekt
- **Sikkerhedsvejledning**: Bekræftet overensstemmelse med den aktuelle dokumentation om bedste praksis for MCP-sikkerhed

#### Vigtige funktioner i MCP 2025-11-25, der er dokumenteret
- **OpenID Connect-opdagelse**: Opdagelse af godkendelsesservere via OIDC
- **OAuth-dokumenter med klient-id-metadata**: Anbefalet mekanisme til klientregistrering
- **JSON Schema 2020-12**: Standardsproget til MCP-skemadefinitioner
- **SDK-niveausystem**: Formaliserede krav til understøttelse og vedligeholdelse af SDK-funktioner
- **Styringsstruktur**: Formaliserede arbejdsgrupper og interessegrupper i MCP-styringen

### Større opdatering af sikkerhedsdokumentationen (02-Security/)

#### Workshop om MCP Security Summit (Sherpa) integration
- **Ny praktisk træningsressource**: Tilføjet omfattende integration med [Workshop om MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) i al sikkerhedsdokumentationen
- **Dækning af ekspeditionsruten**: Dokumenteret den fulde progression fra lejr til lejr, fra Base Camp til Summit
- **Overensstemmelse med OWASP**: Al sikkerhedsvejledning er nu knyttet til risiciene i OWASP MCP Azure Security Guide

#### Integration af OWASP MCP Top 10
- **Nyt afsnit**: Tilføjet en tabel over sikkerhedsrisici i OWASP MCP Top 10 med Azure-afværgeforanstaltninger i den primære Security README
- **Risikobaseret dokumentation**: Opdateret mcp-security-controls-2025.md med referencer til OWASP MCP-risici for hvert sikkerhedsområde
- **Referencearkitektur**: Linket til referencearkitekturen og implementeringsmønstrene i OWASP MCP Azure Security Guide

#### Opdaterede sikkerhedsfiler
- **README.md**: Tilføjet en oversigt over Sherpa-workshoppen, en tabel over ekspeditionsruten, et sammendrag af OWASP MCP Top 10-risiciene og et afsnit om praktisk træning
- **mcp-security-controls-2025.md**: Opdateret overskriften til februar 2026, tilføjet referencer til OWASP-risici (MCP01-MCP08), rettet uoverensstemmelse i specifikationsversionen
- **mcp-security-best-practices-2025.md**: Tilføjet et afsnit med Sherpa- og OWASP-ressourcer, opdateret tidsstempel
- **mcp-best-practices.md**: Tilføjet et afsnit om praktisk træning med links til Sherpa og OWASP
- **azure-content-safety-implementation.md**: Tilføjet en reference til OWASP MCP06, overensstemmelse med Sherpa Camp 3 og et afsnit med yderligere ressourcer

#### Nye resourcelinks tilføjet
- [Workshop om MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/)
- Individuelle sider om OWASP MCP-risici (MCP01-MCP10)

### Tilpasning af hele læseplanen til MCP-specifikationen 2025-11-25

#### Modul 03 – Kom godt i gang
- **SDK-dokumentation**: Tilføjet Go SDK til den officielle SDK-liste; opdateret alle SDK-referencer, så de stemmer overens med MCP-specifikationen 2025-11-25
- **Præcisering af transport**: Opdateret beskrivelserne af STDIO- og HTTP Streaming-transport med eksplicitte referencer til specifikationen

#### Modul 04 – Praktisk implementering
- **SDK-opdateringer**: Tilføjet Go SDK; opdateret SDK-listen med reference til specifikationsversionen
- **Godkendelsesspecifikation**: Opdateret linket til MCP-godkendelsesspecifikationen til den aktuelle version fra 2025-11-25

#### Modul 05 – Avancerede emner
- **Nye funktioner**: Tilføjet en note om nye funktioner i MCP-specifikationen 2025-11-25 (Opgaver, værktøjsannoteringer, URL Mode-elicitering, rødder)
- **Sikkerhedsressourcer**: Tilføjet links til OWASP MCP Top 10 og Sherpa-workshoppen under yderligere referencer

#### Modul 06 – Bidrag fra fællesskabet
- **SDK-liste**: Tilføjet Swift- og Rust-SDK'er; opdateret specifikationslinket til 2025-11-25
- **Specifikationsreference**: Opdateret linket til MCP-specifikationen, så det går direkte til specifikations-URL'en

#### Modul 07 – Erfaringer fra tidlig anvendelse
- **Ressourceopdateringer**: Tilføjet et link til MCP-specifikationen 2025-11-25 og OWASP MCP Top 10 under yderligere ressourcer

#### Modul 08 – Bedste praksis
- **Specifikationsversion**: Opdateret referencen til MCP-specifikationen til 2025-11-25
- **Sikkerhedsressourcer**: Tilføjet OWASP MCP Top 10 og Sherpa-workshoppen under yderligere referencer

#### Modul 10 – Effektivisering af AI-arbejdsgange
- **Opdatering af badge**: Ændret MCP-versionsbadget fra SDK-version (1.9.3) til specifikationsversion (2025-11-25)
- **Resourcelinks**: Opdateret linket til MCP-specifikationen; tilføjet OWASP MCP Top 10

#### Modul 11 – Praktiske laboratorieøvelser med MCP-servere
- **Specifikationsreference**: Opdateret linket til MCP-specifikationen til versionen fra 2025-11-25
- **Sikkerhedsressourcer**: Tilføjet OWASP MCP Top 10 til de officielle ressourcer

## 18. december 2025

### Opdatering af sikkerhedsdokumentationen – MCP-specifikationen 2025-11-25

#### Bedste praksis for MCP-sikkerhed (02-Security/mcp-best-practices.md) - Opdatering af specifikationsversion
- **Opdatering af protokolversion**: Opdateret til at henvise til den nyeste MCP-specifikation 2025-11-25 (udgivet 25. november 2025)
  - Opdateret alle referencer til specifikationsversioner fra 2025-06-18 til 2025-11-25
  - Opdateret datoerne i dokumentet fra 18. august 2025 til 18. december 2025
  - Kontrolleret, at alle specifikations-URL'er peger på den aktuelle dokumentation
- **Validering af indhold**: Omfattende validering af bedste praksis for sikkerhed i forhold til de nyeste standarder
  - **Microsofts sikkerhedsløsninger**: Kontrolleret aktuel terminologi og links til Prompt Shields (tidligere »registrering af jailbreak-risiko«), Azure Content Safety, Microsoft Entra ID og Azure Key Vault
  - **OAuth 2.1-sikkerhed**: Bekræftet overensstemmelse med den nyeste bedste praksis for OAuth-sikkerhed
  - **OWASP-standarder**: Valideret, at referencerne til OWASP Top 10 for LLM'er stadig er aktuelle
  - **Azure-tjenester**: Kontrolleret alle links til Microsoft Azure-dokumentation og bedste praksis
- **Overensstemmelse med standarder**: Bekræftet, at alle de omtalte sikkerhedsstandarder er aktuelle
  - NIST's rammeværk for risikostyring af AI
  - ISO 27001:2022
  - Bedste praksis for OAuth 2.1-sikkerhed
  - Azures sikkerheds- og overholdelsesrammer
- **Implementeringsressourcer**: Valideret alle links og ressourcer til implementeringsvejledninger
  - Godkendelsesmønstre for Azure API Management
  - Integrationsvejledninger til Microsoft Entra ID
  - Håndtering af hemmeligheder i Azure Key Vault
  - DevSecOps-pipelines og overvågningsløsninger

### Kvalitetssikring af dokumentation
- **Overensstemmelse med specifikationen**: Sikret, at alle obligatoriske MCP-sikkerhedskrav (SKAL/MÅ IKKE) stemmer overens med den nyeste specifikation
- **Aktualitet af ressourcer**: Kontrolleret alle eksterne links til Microsoft-dokumentation, sikkerhedsstandarder og implementeringsvejledninger
- **Dækning af bedste praksis**: Bekræftet omfattende dækning af godkendelse, autorisation, AI-specifikke trusler, forsyningskædesikkerhed og virksomhedsmønstre

## 6. oktober 2025

### Udvidelse af afsnittet Kom godt i gang – avanceret serverbrug og enkel godkendelse

#### Avanceret serverbrug (03-GettingStarted/10-advanced)
- **Nyt kapitel tilføjet**: Introduceret en omfattende vejledning i avanceret brug af MCP-servere, der dækker både almindelige serverarkitekturer og serverarkitekturer på lavt niveau.
  - **Almindelige servere kontra servere på lavt niveau**: Detaljeret sammenligning og kodeeksempler i Python og TypeScript for begge tilgange.
  - **Handlerbaseret design**: Forklaring af handlerbaseret håndtering af værktøjer/ressourcer/og promptstyring til skalerbare, fleksible serverimplementeringer.
  - **Praktiske mønstre**: Virkelige scenarier, hvor servermønstre på lavt niveau er nyttige til avancerede funktioner og arkitekturer.

#### Enkel godkendelse (03-GettingStarted/11-simple-auth)
- **Nyt kapitel tilføjet**: Trinvis vejledning i implementering af enkel godkendelse i MCP-servere.
  - **Godkendelseskoncepter**: Tydelig forklaring af forskellen mellem godkendelse og autorisation samt håndtering af legitimationsoplysninger.
  - **Implementering af grundlæggende godkendelse**: Middlewarebaserede godkendelsesmønstre i Python (Starlette) og TypeScript (Express), med kodeeksempler.
  - **Videre til avanceret sikkerhed**: Vejledning i at begynde med enkel godkendelse og gå videre til OAuth 2.1 og RBAC med henvisninger til avancerede sikkerhedsmoduler.

Disse tilføjelser giver praktisk, direkte anvendelig vejledning i at bygge mere robuste, sikre og fleksible MCP-serverimplementeringer og bygger bro mellem grundlæggende koncepter og avancerede produktionsmønstre.

## 29. september 2025

### Laboratorieøvelser i databaseintegration med MCP-servere – omfattende praktisk læringsforløb

#### 11-MCPServerHandsOnLabs – nyt, komplet pensum i databaseintegration
- **Komplet læringsforløb med 13 laboratorieøvelser**: Tilføjet et omfattende praktisk pensum til at bygge produktionsklare MCP-servere med PostgreSQL-databaseintegration
  - **Implementering fra den virkelige verden**: Zava Retails analysebrugsscenarie demonstrerer mønstre på virksomhedsniveau
  - **Struktureret læringsforløb**:
    - **Laboratorieøvelser 00-03: Grundlag** - Introduktion, kernearkitektur, sikkerhed og multitenancy, miljøopsætning
    - **Laboratorieøvelser 04-06: Opbygning af MCP-serveren** - Databasedesign og -skema, implementering af MCP-server, udvikling af værktøjer  
    - **Laboratorieøvelser 07-09: Avancerede funktioner** - Integration af semantisk søgning, test og fejlfinding, VS Code-integration
    - **Laboratorieøvelser 10-12: Produktion og bedste praksis** - Implementeringsstrategier, overvågning og observerbarhed, bedste praksis og optimering
  - **Virksomhedsteknologier**: FastMCP-framework, PostgreSQL med pgvector, Azure OpenAI-embeddings, Azure Container Apps, Application Insights
  - **Avancerede funktioner**: RLS på rækkeniveau (RLS), semantisk søgning, adgang til data med flere lejere, vektorembeddings, overvågning i realtid

#### Standardisering af terminologi – konvertering fra moduler til laboratorieøvelser
- **Omfattende dokumentationsopdatering**: Opdaterede systematisk alle README-filer i 11-MCPServerHandsOnLabs, så terminologien »laboratorieøvelse« bruges i stedet for »modul«
  - **Afsnitsoverskrifter**: Ændrede »Dette modul dækker« til »Denne laboratorieøvelse dækker« i alle 13 laboratorieøvelser
  - **Indholdsbeskrivelser**: Ændrede »Dette modul giver ...« til »Denne laboratorieøvelse giver ...« i hele dokumentationen
  - **Læringsmål**: Ændrede »Ved afslutningen af dette modul ...« til »Ved afslutningen af denne laboratorieøvelse ...« 
  - **Navigationslinks**: Ændrede alle forekomster af »Modul XX:« til »Laboratorieøvelse XX:« i krydshenvisninger og navigation
  - **Registrering af gennemførelse**: Ændrede »Når du har gennemført dette modul ...« til »Når du har gennemført denne laboratorieøvelse ...«
  - **Bevarede tekniske referencer**: Bevarede Python-modulreferencer i konfigurationsfiler (f.eks. `"module": "mcp_server.main"`)

#### Forbedring af studievejledningen (study_guide.md)
- **Visuel oversigt over pensum**: Tilføjet et nyt afsnit »11. Laboratorieøvelser i databaseintegration« med en omfattende visualisering af laboratorieøvelsernes struktur
- **Lagringsstruktur**: Udvidet fra ti til elleve hovedafsnit med en detaljeret beskrivelse af 11-MCPServerHandsOnLabs
- **Vejledning til læringsforløbet**: Forbedrede navigationsinstruktioner, så de dækker afsnit 00-11
- **Teknologidækning**: Tilføjet detaljer om integration af FastMCP, PostgreSQL og Azure-tjenester
- **Læringsudbytte**: Fremhævede udvikling af produktionsklare servere, mønstre for databaseintegration og sikkerhed på virksomhedsniveau

#### Forbedring af strukturen i den primære README
- **Terminologi baseret på laboratorieøvelser**: Opdateret den primære README.md i 11-MCPServerHandsOnLabs, så strukturen konsekvent beskrives med »laboratorieøvelse«
- **Organisering af læringsforløbet**: Tydelig progression fra grundlæggende koncepter via avanceret implementering til produktionsimplementering
- **Fokus på virkelige anvendelser**: Vægt på praktisk, direkte anvendelig læring med mønstre og teknologier på virksomhedsniveau

### Forbedringer af dokumentationens kvalitet og ensartethed
- **Vægt på praktisk læring**: Styrkede den praktiske tilgang baseret på laboratorieøvelser i hele dokumentationen
- **Fokus på virksomhedsmønstre**: Fremhævede produktionsklare implementeringer og sikkerhedshensyn på virksomhedsniveau
- **Teknologiintegration**: Omfattende dækning af moderne Azure-tjenester og integrationsmønstre for AI
- **Læringsforløb**: Tydeligt, struktureret forløb fra grundlæggende koncepter til produktionsimplementering

## 26. september 2025

### Forbedring af casestudier – integration af GitHub MCP Registry

#### Casestudier (09-CaseStudy/) - Fokus på økosystemudvikling
- **README.md**: Betydelig udvidelse med et omfattende casestudie af GitHub MCP Registry
  - **Casestudie af GitHub MCP Registry**: Nyt omfattende casestudie, der undersøger lanceringen af GitHubs MCP Registry i september 2025
    - **Problemanalyse**: Detaljeret undersøgelse af udfordringerne ved fragmenteret søgning efter MCP-servere og implementering
    - **Løsningsarkitektur**: GitHubs tilgang med et centraliseret register og installation med ét klik i VS Code
    - **Forretningspåvirkning**: Målbare forbedringer af udvikleres introduktion og produktivitet
    - **Strategisk værdi**: Fokus på modulær implementering af agenter og interoperabilitet på tværs af værktøjer
    - **Økosystemudvikling**: Positionering som grundlæggende platform for agentisk integration
  - **Forbedret struktur for casestudier**: Opdateret alle syv casestudier med ensartet formatering og omfattende beskrivelser
    - Azure AI Travel Agents: fokus på orkestrering af flere agenter
    - Azure DevOps-integration: fokus på automatisering af arbejdsgange
    - Hentning af dokumentation i realtid: implementering af Python-konsolklient
    - Interaktiv generator til studieplaner: konversationsbaseret webapp med Chainlit
    - In-Editor Documentation: VS Code and GitHub Copilot integration
    - Azure API Management: Enterprise API integration patterns
    - GitHub MCP Registry: Ecosystem development and community platform
  - **Omfattende konklusion**: Omskrevet konklusionsafsnit med syv casestudier, der dækker flere dimensioner af MCP-implementering
    - Enterpriseintegration, orkestrering af flere agenter, udviklerproduktivitet
    - Kategorisering af økosystemudvikling og uddannelsesapplikationer
    - Forbedret indsigt i arkitekturmønstre, implementeringsstrategier og bedste praksis
    - Fokus på MCP som en moden, produktionsklar protokol

#### Opdateringer af studievejledningen (study_guide.md)
- **Visuelt pensumkort**: Opdateret mindmap med GitHub MCP Registry i afsnittet om casestudier
- **Beskrivelse af casestudier**: Udvidet fra generiske beskrivelser til detaljerede gennemgange af syv omfattende casestudier
- **Arkivstruktur**: Opdateret afsnit 10, så det afspejler den omfattende dækning af casestudier med specifikke implementeringsdetaljer
- **Integration af ændringslog**: Tilføjet en post for 26. september 2025, der dokumenterer tilføjelsen af GitHub MCP Registry og forbedringerne af casestudierne
- **Datoopdateringer**: Opdateret tidsstemplet i sidefoden, så det afspejler den seneste revision (26. september 2025)

### Forbedringer af dokumentationskvaliteten
- **Forbedret konsistens**: Standardiseret formatering og struktur for casestudier på tværs af alle syv eksempler
- **Omfattende dækning**: Casestudierne dækker nu scenarier inden for enterprise, udviklerproduktivitet og økosystemudvikling
- **Strategisk positionering**: Større fokus på MCP som grundlæggende platform til implementering af agentbaserede systemer
- **Integration af ressourcer**: Opdaterede yderligere ressourcer med et link til GitHub MCP Registry

## 15. september 2025

### Udvidelse af avancerede emner – brugerdefinerede transportmekanismer og kontekstteknik

#### Brugerdefinerede MCP-transportmekanismer (05-AdvancedTopics/mcp-transport/) – ny avanceret implementeringsvejledning
- **README.md**: Komplet implementeringsvejledning til brugerdefinerede MCP-transportmekanismer
  - **Azure Event Grid-transport**: Omfattende serverløs, hændelsesdrevet implementering af transportmekanismen
    - C#, TypeScript- og Python-eksempler med Azure Functions-integration
    - Mønstre for hændelsesdrevet arkitektur til skalerbare MCP-løsninger
    - Webhook-modtagere og push-baseret meddelelseshåndtering
  - **Azure Event Hubs-transport**: Implementering af transportmekanisme til streaming med høj gennemstrømning
    - Streaming i realtid til scenarier med lav latenstid
    - Partitioneringsstrategier og håndtering af kontrolpunkter
    - Meddelelsesbatching og optimering af ydeevne
  - **Enterprise-integrationsmønstre**: Produktionsklare arkitektureksempler
    - Distribueret MCP-behandling på tværs af flere Azure Functions
    - Hybride transportarkitekturer, der kombinerer flere typer transportmekanismer
    - Strategier for meddelelsesbestandighed, pålidelighed og fejlhåndtering
  - **Sikkerhed og overvågning**: Integrering af Azure Key Vault og mønstre for observerbarhed
    - Godkendelse med administreret identitet og adgang efter princippet om færrest mulige privilegier
    - Telemetri med Application Insights og overvågning af ydeevne
    - Mønstre for kredsløbsafbrydere og fejltolerance
  - **Testframeworks**: Omfattende teststrategier for brugerdefinerede transportmekanismer
    - Enhedstest med testdubletter og mocking-frameworks
    - Integrationstest med Azure Test Containers
    - Overvejelser vedrørende ydeevne- og belastningstest

#### Kontekstteknik (05-AdvancedTopics/mcp-contextengineering/) – et fremspirende AI-fagområde
- **README.md**: Omfattende gennemgang af kontekstteknik som et fremspirende fagområde
  - **Grundprincipper**: Fuldstændig kontekstdeling, bevidsthed om handlingsbeslutninger og håndtering af kontekstvinduer
  - **Overensstemmelse med MCP-protokollen**: Hvordan MCP-designet håndterer udfordringer inden for kontekstteknik
    - Begrænsninger i kontekstvinduer og strategier for progressiv indlæsning
    - Bestemmelse af relevans og dynamisk hentning af kontekst
    - Håndtering af multimodal kontekst og sikkerhedsovervejelser
  - **Implementeringstilgange**: Enkelttrådede arkitekturer kontra arkitekturer med flere agenter
    - Teknikker til opdeling og prioritering af kontekst
    - Strategier for progressiv indlæsning og komprimering af kontekst
    - Lagdelte konteksttilgange og optimering af hentning
  - **Målingsramme**: Fremspirende målinger til evaluering af konteksteffektivitet
    - Overvejelser om inputeffektivitet, ydeevne, kvalitet og brugeroplevelse
    - Eksperimentelle tilgange til optimering af kontekst
    - Metoder til fejlanalyse og forbedring

#### Opdateringer af navigeringen i pensum (README.md)
- **Forbedret modulstruktur**: Opdateret pensumtabellen med nye avancerede emner
  - Tilføjet kontekstteknik (5.14) og brugerdefineret transport (5.15) poster
  - Ensartet formatering og navigationslinks på tværs af alle moduler
  - Opdaterede beskrivelser, så de afspejler det aktuelle indholdsomfang

### Forbedringer af mappestrukturen
- **Standardisering af navngivning**: Omdøbt "mcp transport" til "mcp-transport" for at sikre ensartethed med andre mapper for avancerede emner
- **Organisering af indhold**: Alle mapper i 05-AdvancedTopics følger nu et ensartet navngivningsmønster (mcp-[topic])

### Forbedringer af dokumentationskvalitet
- **Overensstemmelse med MCP-specifikationen**: Alt nyt indhold henviser til den aktuelle MCP Specification 2025-06-18
- **Eksempler på flere programmeringssprog**: Omfattende kodeeksempler i C#, TypeScript og Python
- **Fokus på enterprise**: Produktionsklare mønstre og Azure-cloudintegration overalt
- **Visuel dokumentation**: Mermaid-diagrammer til visualisering af arkitektur og dataflow

## 18. august 2025

### Omfattende dokumentationsopdatering – MCP 2025-06-18-standarder

#### Bedste praksis for MCP-sikkerhed (02-Security/) – komplet modernisering
- **MCP-SECURITY-BEST-PRACTICES-2025.md**: Komplet omskrivning i overensstemmelse med MCP Specification 2025-06-18
  - **Obligatoriske krav**: Tilføjet eksplicitte MUST/og MUST NOT-krav fra den officielle specifikation med tydelige visuelle markeringer
  - **12 grundlæggende sikkerhedspraksisser**: Omstruktureret fra en liste med 15 punkter til omfattende sikkerhedsdomæner
    - Tokensikkerhed og godkendelse med integration af ekstern identitetsudbyder
    - Sessionshåndtering og transportsikkerhed med kryptografiske krav
    - AI-specifik trusselsbeskyttelse med integration af Microsoft Prompt Shields
    - Adgangskontrol og tilladelser efter princippet om færrest mulige privilegier
    - Indholdssikkerhed og overvågning med integration af Azure Content Safety
    - Forsyningskædesikkerhed med omfattende komponentverifikation
    - OAuth-sikkerhed og forebyggelse af forvirret stedfortræder med PKCE-implementering
    - Hændelsesrespons og genoprettelse med automatiserede funktioner
    - Overholdelse og styring i overensstemmelse med lovgivningskrav
    - Avancerede sikkerhedskontroller med nul tillid-arkitektur
    - Integration med Microsofts sikkerhedsøkosystem og omfattende løsninger
    - Løbende udvikling af sikkerhed med adaptive praksisser
  - **Microsofts sikkerhedsløsninger**: Forbedret integrationsvejledning til Prompt Shields, Azure Content Safety, Entra ID og GitHub Advanced Security
  - **Implementeringsressourcer**: Omfattende ressourcehenvisninger kategoriseret efter officiel MCP-dokumentation, Microsofts sikkerhedsløsninger, sikkerhedsstandarder og implementeringsvejledninger

#### Avancerede sikkerhedskontroller (02-Security/) – enterprise-implementering
- **MCP-SECURITY-CONTROLS-2025.md**: Fuldstændig revision med et sikkerhedsframework i enterpriseklasse
  - **9 omfattende sikkerhedsdomæner**: Udvidet fra grundlæggende kontroller til et detaljeret enterprise-framework
    - Avanceret godkendelse og autorisation med integration af Microsoft Entra ID
    - Tokensikkerhed og kontroller mod videresendelse med omfattende validering
    - Sikkerhedskontroller for sessioner med beskyttelse mod sessionskapring
    - AI-specifikke sikkerhedskontroller med beskyttelse mod prompt-injektion og værktøjsforgiftning
    - Forebyggelse af angreb med forvirret stedfortræder og sikkerhed for OAuth-proxyer
    - Sikkerhed for værktøjsudførelse med sandboxing og isolering
    - Sikkerhedskontroller for forsyningskæden med afhængighedsverifikation
    - Overvågnings- og detektionskontroller med SIEM-integration
    - Hændelsesrespons og genoprettelse med automatiserede funktioner
  - **Implementeringseksempler**: Tilføjet detaljerede YAML-konfigurationsblokke og kodeeksempler
  - **Integration med Microsoft-løsninger**: Omfattende dækning af Azure-sikkerhedstjenester, GitHub Advanced Security og enterprise-identitetsstyring

#### Sikkerhed i avancerede emner (05-AdvancedTopics/mcp-security/) – produktionsklar implementering
- **README.md**: Komplet omskrivning med fokus på sikkerhedsimplementering i enterprise-miljøer
  - **Overensstemmelse med den aktuelle specifikation**: Opdateret til MCP Specification 2025-06-18 med obligatoriske sikkerhedskrav
  - **Forbedret godkendelse**: Integration af Microsoft Entra ID med omfattende eksempler på .NET og Java Spring Security
  - **Integration af AI-sikkerhed**: Implementering af Microsoft Prompt Shields og Azure Content Safety med detaljerede Python-eksempler
  - **Avanceret trusselsafværgelse**: Omfattende implementeringseksempler på
    - Forebyggelse af angreb med forvirret stedfortræder ved hjælp af PKCE og validering af brugersamtykke
    - Forebyggelse af videresendelse af tokens med målgruppevalidering og sikker tokenhåndtering
    - Forebyggelse af sessionskapring med kryptografisk binding og adfærdsanalyse
  - **Integration af enterprise-sikkerhed**: Overvågning med Azure Application Insights, pipelines til trusselsdetektion og forsyningskædesikkerhed
  - **Implementeringstjekliste**: Tydelig skelnen mellem obligatoriske og anbefalede sikkerhedskontroller samt fordelene ved Microsofts sikkerhedsøkosystem

### Dokumentationskvalitet og overensstemmelse med standarder
- **Henvisninger til specifikationer**: Opdateret alle henvisninger til den aktuelle MCP Specification 2025-06-18
- **Microsofts sikkerhedsøkosystem**: Forbedret integrationsvejledning gennem al sikkerhedsdokumentation
- **Praktisk implementering**: Tilføjet detaljerede kodeeksempler i .NET, Java og Python med enterprise-mønstre
- **Organisering af ressourcer**: Omfattende kategorisering af officiel dokumentation, sikkerhedsstandarder og implementeringsvejledninger
- **Visuelle markeringer**: Tydelig markering af obligatoriske krav kontra anbefalet praksis


#### Grundlæggende begreber (01-CoreConcepts/) – komplet modernisering
- **Opdatering af protokolversion**: Opdateret til at henvise til den aktuelle MCP Specification 2025-06-18 med datobaseret versionsstyring (formatet ÅÅÅÅ-MM-DD)
- **Forfining af arkitekturen**: Forbedrede beskrivelser af værter, klienter og servere, så de afspejler aktuelle MCP-arkitekturmønstre
  - Værter er nu tydeligt defineret som AI-applikationer, der koordinerer flere MCP-klientforbindelser
  - Klienter beskrives som protokolforbindelser, der opretholder en én-til-én-relation til servere
  - Serverbeskrivelserne er udvidet med scenarier for lokal og fjern implementering
- **Omstrukturering af primitiver**: Fuldstændig revision af server- og klientprimitiver
  - Serverprimitiver: Ressourcer (datakilder), prompts (skabeloner), værktøjer (kørbare funktioner) med detaljerede forklaringer og eksempler
  - Klientprimitiver: Sampling (LLM-fuldførelser), indhentning (brugerinput), logning (fejlsøgning/overvågning)
  - Opdateret med aktuel opdagelse (`*/list`), hentning (`*/get`)og udførelse (`*/call`) metodemønstre
- **Protokolarkitektur**: Introducerede en arkitekturmodel med to lag
  - Datalag: JSON-RPC 2.0-grundlag med livscyklusstyring og primitiver
  - Transportlag: STDIO (lokal) og Streamable HTTP med SSE (fjern) transportmekanismer
- **Sikkerhedsframework**: Omfattende sikkerhedsprincipper, herunder eksplicit brugersamtykke, beskyttelse af databeskyttelse, sikker udførelse af værktøjer og sikkerhed på transportlaget
- **Kommunikationsmønstre**: Opdaterede protokolmeddelelserne, så de viser forløb for initialisering, opdagelse, udførelse og notifikationer
- **Kodeeksempler**: Opdaterede eksempler på flere programmeringssprog (.NET, Java, Python, JavaScript) så de afspejler aktuelle MCP SDK-mønstre

#### Sikkerhed (02-Security/) – omfattende sikkerhedsrevision  
- **Overensstemmelse med standarder**: Fuld overensstemmelse med sikkerhedskravene i MCP Specification 2025-06-18
- **Udvikling af godkendelse**: Dokumenteret udviklingen fra brugerdefinerede OAuth-servere til delegering via eksterne identitetsudbydere (Microsoft Entra ID)
- **AI-specifik trusselsanalyse**: Udvidet dækning af moderne AI-angrebsvektorer
  - Detaljerede scenarier for prompt-injektionsangreb med eksempler fra den virkelige verden
  - Mekanismer til værktøjsforgiftning og angrebsmønstre med "rug pull"
  - Forgiftning af kontekstvinduer og angreb, der forvirrer modeller
- **Microsofts AI-sikkerhedsløsninger**: Omfattende dækning af Microsofts sikkerhedsøkosystem
  - AI Prompt Shields med avanceret detektion, fremhævning og afgrænsningsteknikker
  - Integrationsmønstre for Azure Content Safety
  - GitHub Advanced Security til beskyttelse af forsyningskæden
- **Avanceret trusselsafværgelse**: Detaljerede sikkerhedskontroller for
  - sessionskapring med MCP-specifikke angrebsscenarier og krav til kryptografiske sessions-id'er
  - problemer med forvirret stedfortræder i MCP-proxy-scenarier med eksplicitte krav om samtykke
  - sårbarheder ved videresendelse af tokens med obligatoriske valideringskontroller
- **Forsyningskædesikkerhed**: Udvidet dækning af AI-forsyningskæden, herunder grundmodeller, embeddingtjenester, kontekstudbydere og tredjeparts-API'er
- **Grundlæggende sikkerhed**: Forbedret integration med enterprise-sikkerhedsmønstre, herunder nul tillid-arkitektur og Microsofts sikkerhedsøkosystem
- **Organisering af ressourcer**: Omfattende ressourcehenvisninger kategoriseret efter type (Officiel dokumentation, standarder, forskning, Microsoft-løsninger, implementeringsvejledninger)

### Forbedringer af dokumentationskvaliteten
- **Strukturerede læringsmål**: Forbedrede læringsmål med specifikke, handlingsorienterede resultater 
- **Krydsreferencer**: Tilføjet links mellem beslægtede emner inden for sikkerhed og grundlæggende begreber
- **Aktuelle oplysninger**: Opdaterede alle datoangivelser og specifikationslinks til aktuelle standarder
- **Implementeringsvejledning**: Tilføjet specifikke, handlingsorienterede implementeringsretningslinjer i begge afsnit

## 16. juli 2025

### Forbedringer af README og navigering
- Pensumnavigeringen i README.md er blevet fuldstændig redesignet
- Erstattede `<details>` tags med et mere tilgængeligt tabelbaseret format
- Oprettede alternative layoutmuligheder i den nye mappe "alternative_layouts"
- Tilføjet eksempler på kortbaseret, fanebaseret og harmonikaformet navigering
- Opdaterede afsnittet om arkivstrukturen, så det omfatter alle de nyeste filer
- Forbedrede afsnittet "Sådan bruger du dette pensum" med tydelige anbefalinger
- Opdaterede links til MCP-specifikationen, så de peger på de korrekte URL'er
- Tilføjet afsnit om kontekstteknik (5.14) til pensumstrukturen

### Opdateringer af studievejledningen
- Studievejledningen er blevet fuldstændig revideret, så den stemmer overens med den aktuelle arkivstruktur
- Tilføjet nye afsnit om MCP-klienter og -værktøjer samt populære MCP-servere
- Opdaterede det visuelle pensumkort, så det præcist afspejler alle emner
- Forbedrede beskrivelserne af avancerede emner, så de dækker alle specialiserede områder
- Opdaterede afsnittet om casestudier, så det afspejler de faktiske eksempler
- Tilføjet denne omfattende ændringslog

### Bidrag fra fællesskabet (06-CommunityContributions/)
- Tilføjet detaljerede oplysninger om MCP-servere til billedgenerering
- Tilføjet et omfattende afsnit om brug af Claude i VSCode
- Tilføjet vejledning i opsætning og brug af Cline-terminalklienten
- Opdaterede afsnittet om MCP-klienter, så det omfatter alle populære klientmuligheder
- Forbedrede bidragseksemplerne med mere præcise kodeeksempler

### Avancerede emner (05-AdvancedTopics/)
- Organiserede alle mapper med specialiserede emner efter en ensartet navngivning
- Tilføjet materialer og eksempler om kontekstteknik
- Tilføjet dokumentation om integration af Foundry-agenter
- Forbedret dokumentation om sikkerhedsintegration med Entra ID

## 11. juni 2025

### Oprindelig oprettelse
- Udgav den første version af læseplanen MCP for begyndere
- Oprettede den grundlæggende struktur for alle 10 hovedafsnit
- Tilføjede et visuelt oversigtskort over læseplanen til navigation
- Tilføjede indledende eksempelprojekter i flere programmeringssprog

### Kom godt i gang (03-GettingStarted/)
- Oprettede de første eksempler på serverimplementeringer
- Tilføjede vejledning i klientudvikling
- Inkluderede instruktioner til integration af LLM-klienter
- Tilføjede dokumentation om VS Code-integration
- Implementerede Server-Sent Events (SSE) servereksempler

### Grundlæggende begreber (01-CoreConcepts/)
- Tilføjede en detaljeret forklaring af klient-server-arkitekturen
- Oprettede dokumentation om vigtige protokolkomponenter
- Dokumenterede beskedmønstre i MCP

## 23. maj 2025

### Lagerstruktur
- Initialiserede lageret med en grundlæggende mappestruktur
- Oprettede README-filer til hvert hovedafsnit
- Opsatte oversættelsesinfrastruktur
- Tilføjede billedmateriale og diagrammer

### Dokumentation
- Oprettede den første README.md med en oversigt over læseplanen
- Tilføjede CODE_OF_CONDUCT.md og SECURITY.md
- Opsatte SUPPORT.md med vejledning i at få hjælp
- Oprettede en foreløbig struktur til en studievejledning

## 15. april 2025

### Planlægning og rammeværk
- Indledende planlægning af læseplanen MCP for begyndere
- Definerede læringsmål og målgruppe
- Skitserede læseplanens struktur med 10 afsnit
- Udviklede en begrebsramme for eksempler og casestudier
- Oprettede indledende prototypeeksempler på centrale begreber

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->