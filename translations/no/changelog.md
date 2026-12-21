# Endringslogg: MCP for nybegynnere – læreplan

Dette dokumentet fungerer som en oversikt over alle vesentlige endringer som er gjort i læreplanen for Model Context Protocol (MCP) for nybegynnere. Endringer dokumenteres i omvendt kronologisk rekkefølge (nyeste endringer først).

## 10. desember 2026

### Oppdater verktøy, modele­ksempler og avhengigheter

- La til en valgfri [lokal øvelse i kodeoppslag](./03-GettingStarted/02-client/solution/python/code-lookup/README.md)
  med et midlertidig repository og en Python-klient og -server med stdio. Den
  forklarer prosesstillatelser, lokale cacher og eksponering av modelldata.
- Oppdaterte gjeldende Inspector-veiledning og kjørbare kommandoer til den oppdaterte
  [Inspector 2.18.0](./03-GettingStarted/13-mcp-inspector/README.md).
  Den tidligere versjonen 2.17.0 er berørt av en
  [rådgivning fra oppstrømsprosjektet](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
  Historiske valideringsoppføringer beholder versjonene de testet.
- Erstattet eksemplene med utgåtte modeller i Foundry Toolbox-konfigurasjonen
  og [leksjonen om direkte generering](./05-AdvancedTopics/mcp-sampling/README.md)
  med `gpt-5.6-sol`. Genereringseksemplet bruker reasoning effort i Responses API
  i stedet for temperature, og forklarer grenser for antall output-tokener.
- Oppdaterte avhengighetene til OpenAI, httpx2 og Azure Identity i berørte eksempler.
  Modul 10 kontrollerer nå samsvar i låsefilen og validerer fryste `uv` og
  hash-verifiserte `pip` installasjoner i CI.
- Festet Module 11s `httpx2` til `2.17.1`, som er kompatibel med den dokumenterte
  Python 3.13-kjøretiden, og la til `aiohttp`, som kreves av asynkron Azure Identity.
- Reparerte [C# klientleksjonens](./03-GettingStarted/02-client/README.md)
  lenker til de offisielle eksemplene på ledetekster og ressurser.

## 5. desember 2026

### Løs funnene om produksjonsberedskap

- Oppdaterte den uforanderlige `cross-spawn` overstyringen til oppstrømsversjon 7.1.1
  commit og oppdaterte berørte npm-låsefiler for
  [GHSA-w3gc-668g-rf8f](https://github.com/advisories/GHSA-w3gc-668g-rf8f).
  Dette erstatter det tidligere tiltaket for 7.1.0 for det nylig publiserte varselet;
  den daterte migreringsoppføringen er uendret.
- Fjernet ikke-godkjente baggage-egenskaper før videresending av leverandørforespørsler,
  og avviste flere klientautentiseringsmetoder på begge lokale token-
  endepunktene. Regresjonstester i Python og TypeScript dekker rettelsene.
- Oppdaterte Microsoft-malen for sikkerhetsrapportering og ignorerte lokale
  miljøvarianter, nestede byggefiler og pytest-cacher, samtidig som
  miljømaler ble beholdt.
- Fjernet tre genererte MCP Apps-filer fra kildekontrollen. Instruksjonene for eksemplet
  bygger nå brukergrensesnittets pakke før oppstart; den rene byggingen og
  ressurstesten basert på SDK-en genererer de nødvendige filene på nytt.
- Korrigerte gjeldende samsvarssammendrag, oppdaterte README-filens eksempel-CI-
  bevis til den nyeste kjøringen 37/37 på hovedgrenen og erstattet to ødelagte Watch-
  og Star-merkemål. Tidligere daterte revisjonsresultater er uendret.

### Fullfør samsvarskontrollen for klienten/og serveren

- La til en Python SDK-driver som kun bruker loopback for alle de 32 obligatoriske klientscenarioene fra oppstrømsprosjektet,
  uten en feilbaseline, og beholdt wire-oppføringer per scenario.
- La til en negativ klient som må feile den nøyaktige kontrollen for manglende metadata.
  Kjørertester avviser manglende bevis, uventede beståtte tester og uvedkommende feil.
- Fikset at den kanoniske Python-gatewayen bufret abonnementsvar, og la til
  metadata for replikaidentitet. Fire kontroller består nå, og baselinen er redusert fra
  34 til 30; de gjenværende hullene er uttrykkelige, ikke en påstand om fullt samsvar.
- Den etterfølgende rettingen av loopback-Origin reduserer denne baselinen til 29 kontroller,
  hver merket `not implemented in lesson scope`. Den separate referanse-
  fixturen består 37/av 37 obligatoriske serverscenarioer uten en baseline; resultatet
  sertifiserer ikke eksemplet med handlekurvleksjonen.
- Oppdaterte [dokumentasjonen for kontrollen](./.github/conformance/README.md), testene for
  leksjonen, kapabilitetsmatrisen og implementeringsrapporten. Dette erstatter den
  tidligere påstanden om en kontroll kun for server; de historiske resultatene finnes fortsatt i Git-historikken.

### Behold datert dokumentasjon på interoperabilitet over nettverk

- La til [wire-observasjoner fra Microsoft Learn](./03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md):
  en avvist oppdagingsforespørsel fra juli og en separat, uttrykkelig eldre tilkobling
  som forhandlet 2025-06-18 og listet opp verktøy. Ingen verktøykall eller legitimasjon.
- La til en observerer som er valgfri å aktivere, og fem offline-tester som avviser stille nedgradering,
  skiller mellom autorisasjonsfeil og hindrer at en eldre katalog blir
  beskrevet som dokumentasjon fra juli. Eksempel-CI kjører dem også på nytt når et opptak endres.
- Oppdaterte kapabilitetsmatrisen og implementeringsrapporten, samtidig som
  forbeholdene om Foundry-vertsendepunkter og observasjonen fra 3. desember ble beholdt.

## 4. desember 2026

### Lukk produksjonshullene i beslutningsnotatet

- La til praktiske laboratorieøvelser, hver med lokale fixturer og negative tester:
  - [Varige oppgaver](./05-AdvancedTopics/mcp-tasks/README.md): valgfritt,
    lagrede håndtak, `tasks/update` inndata, kanselleringshensikt og en
    annen anroper som avvises.
  - [Gateway-policy](./05-AdvancedTopics/mcp-gateway-policy/README.md):
    rutingsregler og `Mcp-Param-*` headere kontrollert mot innholdet, opptrapping av omfang,
    og W3C-sporingskontekst.
  - [Valgfritt emne om virksomhetsautentisering](./05-AdvancedTopics/mcp-enterprise-auth/README.md):
    brukerdelegering, klientlegitimasjon og EMA ID-JAG-utvekslingen, med
    tre ulike målgrupper.
  - [Oppdagelse er ikke tillit](./06-CommunityContributions/discover-vs-trust/README.md):
    lokal `server.json` validering, Beta-utvidelser merket etter stadium, og et
    valgfritt emne om Skills som sammenligner en betrodd ferdighet med en endret variant.
  - [Migrer en eldre motpart fra november](./03-GettingStarted/20-migrate-legacy-peer/README.md):
    gamle og nye spor, en feil ved stille nedgradering og et migreringskort
    per språk. Løsningene i Python, TypeScript, C#, Rust og Java bruker de samme fastlåste motpartene med hver sin SDK, og hver av dem beviser at en tillatelses-
    feil aldri velger den eldre revisjonen.
    To ekte replikaer
  - [og](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md)
    verktøydesign [Utvidet eksisterende leksjoner:](./08-BestPractices/tool-design/README.md).
- 3.18 får en samtykkeflyt i URL-modus.
  - 3.19 får deduplisering på applikasjonsnivå og en wire-opptaker.
  - 5.4 starter nå med eksplisitte argumenter, ressurs-URI-er og autorisasjon.
  - 5.6 har fått tittelen «Kall en modell direkte».
  - Livssyklusteksten i 3.2 og 3.13 hevder ikke lenger at den første
  - forespørselen er universell.
    Overførte den tilstandsløse kjerneleksjonen til Java og Rust, og leksjonen med flere rundturer
- til Java. Alle fem språk spiller nå av ett delt wire-transkript i
  eksempel-CI.
  Oppdaget at
- i TypeScript SDK 2.4.0 `serveStdio` slutter å kontrollere protokollversjonen
  etter den første moderne forespørselen. Det tilstandsløse TypeScript-kjerneeksemplet
  legger til en merket kontroll for hver forespørsel som returnerer `-32022`, og
  [TypeScript-migreringskortet](./03-GettingStarted/20-migrate-legacy-peer/cards/typescript.md)
  forklarer hvorfor.
- Oppdaterte# C-eksemplene og -testene fra `ModelContextProtocol` 2.4.0 til 2.4.1.
- La til en samsvarsarbeidsflyt fra oppstrømsprosjektet, festet til
  `@modelcontextprotocol/conformance@0.2.0-alpha.12`. Den kjører serveren i leksjon 3.17
  mot en registrert baseline med kjente feil, krever at en fixturserver består hvert påkrevde scenario,
  og krever at en bevisst ødelagt
  server feiler versjonskontrollene.
- Oppdaterte `AGENTS.md`: omfanget 00–12, den daterte SDK-matrisen og
  skillet mellom Inspector, gjenoppretting av pakker og samsvarsresultater.
- La til TypeScript-porter av
  [laboratorieøvelsen om bufring](./04-PracticalImplementation/caching/typescript/README.md),
  laboratorieøvelsen om [gateway-policy](./05-AdvancedTopics/mcp-gateway-policy/README.md),
  og kjerneavtalen for det
  [valgfrie emnet om virksomhetsautentisering](./05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/README.md).
  Hver av dem kjører i eksempel-CI.
- La til opptak av spor i [sanntidsstrømming](./05-AdvancedTopics/mcp-realtimestreaming/README.md)
  og [sidevognene for pålitelighet](./08-BestPractices/reliability-sidecars/README.md):
  «spør igjen senere», «si fra når katalogen endres» og «fortell meg hvordan denne
  forespørselen går», side om side, med ett feilspor hver.
- La til en [kapabilitetsmatrise](./03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md)
  som angir dokumentasjonen, eller en grunn til at den er IKKE VERIFISERT, for hver språkcelle.

### Legg til laboratorieøvelser for abonnementer og bufring

- La til [leksjon 3.19](./03-GettingStarted/19-subscriptions/README.md) i
  Python: en `subscriptions/listen` strøm med et ressursfilter, det
  bekreftede filteret og abonnements-ID-en, tømming av hurtigbufferen når `ResourceUpdated`,
  serveren stenges kontrollert, og ny lytting med ny henting fordi tapte
  hendelser ikke spilles av på nytt. Åtte SDK-tester kjøres i CI, inkludert plutselig transport-EOF,
  en ny tilkobling, avstemming av foreldet hurtigbuffer og oppdateringer etter gjenoppretting.
- La til [laboratorieøvelsen om bufring](./04-PracticalImplementation/caching/README.md) i
  modul 4: `ttlMs` og `cacheScope` hint, `use`/`refresh`/`bypass` hurtigbuffer
  moduser, tømming ved foreldet markør og partisjonerte delte lagre. Private hurtigbufferpartisjoner
  inkluderer den validerte legitimasjonen og den effektive autorisasjonskonteksten,
  ikke bare en bruker-ID. Regresjonstester dekker reduserte omfang, tokenrotasjon,
  policyendringer og endringer av leietaker for samme subjekt.
- Korrigerte Inspectors meldingslogg (et eksempel som starter med oppdagelse, ikke et
  obligatorisk håndtrykk), klientleksjonens `ping` notater om
  oppdagelse, sikkerhetsleksjonens `_meta` krav og punkter om OAuth-herding, og ordlyden om abonnementsgjenoppretting og utvidelsesstadier i
  veiledningen datert 2026-07-28.
  Beste praksis lister nå opp `task` resultattypen fra Tasks-utvidelsen.

### Videresend oppdelte forespørsler gjennom den nye gatewayen

- Fikset at TypeScript-gatewayen i leksjon 3.17 returnerte HTTP 500 for gyldige oppdelte
  forespørsler, ved å fjerne den innkommende transfer-encoding-headeren før den bufrede
  forespørselskroppen videresendes. Tester på tvers av replikaer sender nå oppdelte forespørsler direkte
  gjennom hvert språks gateway, uten testopptakeren.

### Oppdater avhengigheten som starter prosesser i nye eksempler

- Festet begge nye TypeScript-eksemplenes transitive `cross-spawn` avhengighet til
  det verifiserte oppstrømscommitet for versjon 7.1.0, i tråd med eksisterende eksempler.
  Dette retter [injeksjon av Windows-batchfilkommandoer](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
  og [injeksjon av Windows-argumenter](https://github.com/advisories/GHSA-m6qr-m48x-3xhh)
  uten å endre MCP SDK-festene.

### Legg til eksempler på innhenting med flere rundturer

- La til [leksjon 3.18](./03-GettingStarted/18-multi-round-trip/README.md) i
  Python, TypeScript og C#: valg av ufølsom stil med eksplisitte bruker-
  beslutninger, beskyttet tilstand, nye ID-er ved nye forsøk og nøyaktig gjengivelse av tilstanden.
- La til kontroller for kapabilitet, godta,/avslå,/avbryt, ugyldige inndata, manipulering og utløp,
  samt/binding av anroperargumenter og replay mot faktiske SDK-servere og
  klienter. Forhåndsvisningen er skrivebeskyttet; tilstandsbeskyttelse håndhever ikke engangsbruk.
- Lenket de nye leksjonene om innhenting og eksplisitt kontekst fra
  [merknaden om erstatning av Sampling](./03-GettingStarted/14-sampling/README.md).
  Eksempler med direkte leverandørtilgang er fortsatt anbefalt erstatning for generering.

### Legg til moderne tilstandsløse eksempler

- La til [leksjon 3.17](./03-GettingStarted/17-stateless-core/README.md) i Python,
  TypeScript og C#: reell oppdagelse, uavhengige metadata for forespørsler, eksplisitte
  handlekurvhåndtak knyttet til anroperen, dokumenter fra tillatelseslisten og to SDK-lyttere
  bak en gateway med rundgangsfordeling.
- La til wire- og SDK-klienttester for fortsettelse på tvers av replikaer, eierskap,
  konsistens mellom headere, versjonsfeil og private hurtigbufferhint. Eksemplet bruker
  undervisningsidentiteter med loopback og delt lagring i prosessen, ikke produksjons-
  autentisering eller distribuert persistens.

### Oppdater sårbare dotenv-avhengigheter

- Oppdaterte Python-løsningene for modellklient og avgrenset autentisering fra
  `python-dotenv==1.2.1` til `1.2.2`, den første oppdaterte versjonen for
  [CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
  Varslet gjelder følging av symbolske lenker under `.env` omskriving; disse
  eksemplene laster inn miljøfiler i stedet for å kalle de berørte skrive-API-ene.
- De to andre dotenv-varslene gjaldt manifester for leksjon 3.14 som ble slettet i
  fjerningslaget. GitHub rapporterer nå varslene 1602/og 1603 som rettet etter at fjerningene
  ble lagt inn i standardgrenen; de ble ikke avvist manuelt.

### Fjern ugyldige, frittstående MCP-eksempler

- Fjernet den foreldreløse Rust-klientoppføringen: den utdaterte livssyklusen og den ikke-eksisterende
  søsterbanen er erstattet av den kjørbare
  [moderne Rust-klienten](./03-GettingStarted/02-client/solution/rust/README.md).
- Fjernet frittstående Sampling-kode, produktoppgave og
  duplisert sammenligning med direkte leverandørtilgang fra leksjon 3.14. Sampling er fortsatt avskrevet, også
  i MRTR; [det som erstattet dette](./03-GettingStarted/14-sampling/README.md)
  lenker til klienter med direkte leverandørtilgang, direkte generering og gjeldende innhenting.
- Oppdatert navigasjon og medlemskap i eksempelpakken. Integritetskontroll for fortsettelse,
  utløp, forespørsels-/og kallertilordning samt replay-kontroller forblir i en
  testfixture kun for elicitering; ingen foreldet Sampling-nyttelast er nødvendig.
- Beholdt [leksjonen om hva som er endret](./01-CoreConcepts/mcp-2026-07-28.md),
  leksjonene i modul 05 om eksplisitt kontekst og direkte generering, samt historiske
  oppføringer nedenfor. Ingen SDK-versjoner ble endret, og ingen nye læreplaneksempler ble lagt til.
- Oversettelsesfilene ble ikke redigert. Nøyaktige fjerninger, erstatningslenker,
  valideringsbegrensninger og kilder for regenerering er dokumentert i
  [migreringsloggen](./working/mcp-2026-07-28-migration.md#removal-ledger).

### Revisjon av eksempelmigrering for MCP 2026-07-28

En revisjon av alle eksempler opp mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)
viste at repositoriet allerede bruker mål-SDK-ene, så migreringen er liten. Den
fullstendige oversikten og resultatene finnes i
[arbeidsdokumentet/mcp-2026-07-28-migration.md](./working/mcp-2026-07-28-migration.md).

- **Database Labs-serveren (`11-MCPServerHandsOnLabs/solution`)** bruker ikke lenger
  SDK-ens foreldede helper for protokollogging. Rapportverktøyet logger et renset
  radantall til stderr via Python- `logging` modulen, fordi Logging-
  funksjonaliteten er foreldet i 2026-07-28. Wire-testene og den engelske lab-
  teksten ble oppdatert i tråd med dette, og testpakken består nå når advarsler om foreldede funksjoner
  behandles som feil.
- **TypeScript-stdio-serverens (`03-GettingStarted/05-stdio-server/solution/typescript`)**
  pakke beskriver nå spesifikasjon 2026-07-28 i stedet for 2025-11-25.
  Koden brukte allerede det moderne `serveStdio` inngangspunktet.
- Ingen SDK-versjoner ble endret; de eksisterende versjonsbindingene samsvarer allerede med de gjeldende målene.

## 3. desember 2026

Oppføringene for denne datoen står i omvendt kronologisk rekkefølge.

### Dekning av Microsoft Foundry Toolbox (fase 1–3)

Slått sammen 3. desember 2026 som tre stablede PR-er:
[#1335](https://github.com/microsoft/mcp-for-beginners/pull/1335) (fase 1),
[#1336](https://github.com/microsoft/mcp-for-beginners/pull/1336) (fase 2) og
[#1337](https://github.com/microsoft/mcp-for-beginners/pull/1337) (fase 3),
der hver bygger videre på den forrige.

- **Forklarte forskjellen mellom Foundry Toolkit, Toolbox og MCP-broen** i leksjon 3.7 og
  leksjon 5.13. La til krysslenkede ordlisteoppføringer for Foundry Toolkit, Foundry
  Toolbox og MCP-broen, slik at
  [ordlisten](./00-Introduction/glossary.md) nå har 45 termer (#1335).
- **La til den valgfrie leksjon 3.16,
  [Hva er Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md)**,
  merket *Valgfritt – krever skytilgang*. Den lister opp verktøyene i en toolbox med MCP
  Inspector og en Python-klient, forklarer at `require_approval=always`
  ikke blokkerer et kall ved endepunktet, og inneholder trinn for opprydding. Frakoblede
  tester finnes i `03-GettingStarted/tests/python/test_toolbox.py`; tester mot
  en ekte toolbox ble ikke utført (#1336).
- **La til den valgfrie leksjon 5.18,
  [Vertsbasert agent med Foundry Toolbox](./05-AdvancedTopics/mcp-foundry-toolbox/README.md)**,
  merket *Valgfritt – krever skytilgang*, med bare Python- og .NET-eksempler. En
  kaller ber brukeren om godkjenning før ethvert verktøy som krever det, og avslår når ingen
  kan svare. Leksjonen dekker også versjonslåsing, verktøysøk og
  pålogging på vegne av brukeren, merker forhåndsvisningsfunksjoner og inneholder
  oppryddingstrinn. Frakoblede godkjenningstester kjøres i CI (pytest for Python og en
  .NET-røyktestkjører); tester mot en ekte toolbox ble ikke utført
  (#1337).
- **Oppførte begge leksjonene som *Valgfritt – krever skytilgang*** i rot-README-filen,
  studieveiledningen og leksjonslistene for modul 03 og modul 05. Hver oppføring
  sier at leksjonen krever betalte (Azure-ressurser). Registeret for eksempelvalidering
  (`.github/samples.json`) omfatter nå Python-eksempelet fra leksjon 3.16 og
  .NET-prosjektene fra leksjon 5.18, og Dependabot kontrollerer NuGet-pakker under
  `05-AdvancedTopics`.
- **Validering av hovedgrenen:** Ved `main` commit `8c13e61`bestod
  [kjøringen av eksempelvalidering](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199705659)
  alle 31 jobbene (én utvelgelsesjobb og 30 jobber for eksempelprosjekter). Disse
  inkluderer Python-testene for modul 03, som dekker leksjon 3.16, samt jobbene for Python og .NET i 5.18. Kjøringen av
  CodeQL
  [bestod](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199704093)
  alle seks språkanalysene. Eksempelvalideringene for de to tidligere
  flette-commitene ble avbrutt fordi arbeidsflyten avbryter en pågående kjøring
  når en nyere push kommer inn. Eksemp testene kjøres frakoblet; ingen brukte en aktiv
  toolbox, Azure-ressurser eller en utrullet modell.
- Kompatibilitet mellom Toolbox og MCP `2026-07-28` er ikke testet i dette
  kurset. Sporingsproblemet,
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)ble
  lukket med et notat om at valideringen følges opp med Toolbox-
  teamet. Ingen resultater fra kompatibilitetstester er dokumentert her.
- Endringer i den engelske kildeteksten krever automatisk nyoversettelse, inkludert den nye
  leksjonen og README-filene for eksemplene. Genererte oversettelser og oversatte bilder
  ble ikke redigert.

### Læringsløp for nybegynnere og gjeldende status

Slått sammen i PR-er [#1318](https://github.com/microsoft/mcp-for-beginners/pull/1318)
til og med [#1332](https://github.com/microsoft/mcp-for-beginners/pull/1332), én
PR per område. Dette var hovedsakelig en dokumentasjonsendring, men fire av PR-ene endret også
kode, notatbøker eller tester (oppført nedenfor).

- **Omstrukturerte rot-README-filen** med en hurtigstart, læringsmål, et læringsløp i fem trinn,
  nivå- og tidsanslag samt nødvendig bakgrunnskunnskap.
  Innhold om vedlikeholderstatus ble flyttet ut av læringsteksten og inn i denne
  endringsloggen og [utbedringsrapporten](./REMEDIATION_REPORT.md).
- **La til en ordliste** med 42 sentrale termer i
  [`00-Introduction/glossary.md`](./00-Introduction/glossary.md) og oppdaterte
  den [studieveiledningen](./study_guide.md) med læringsløp, blant annet en
  hurtigløype (00, 01, 03.01, 03.02, 03.13 og deretter 02) med tidsanslag.
- **Reviderte alle de 13 modulene (00-12)** for nybegynnere, med tydeligere mål,
  forutsetninger og neste steg. Hver modul-PR lister opp de endrede engelske
  kildene.
- **Endret kode og tester parallelt med leksjonene:**
  - Verktøykall foreslått av modellen krever nå godkjenning i LLM-klientløsningene
    for alle fem språk, og MCP Apps-leksjonen merker kontrollene sine
    (#1332).
  - TypeScript-løsningen for enkel autentisering håndterer tokenfiler i en egen
    modul og har tester for tokens (#1332).
  - La til en test for Python-kalkulatoren
    (`03-GettingStarted/samples/python/test_calculator.py`, #1325) og en
    dokumenttest for databaselaben
    (`11-MCPServerHandsOnLabs/solution/tests/test_documents.py`, #1329).
  - Reviderte to notatbøker i modul 05 (#1323) og oppdaterte registeret for eksempelvalidering
    og testene til dette (`.github/samples.json`) og testene (#1332).
- **Validering av hovedgrenen:** Ved `main` commit `5fea3b7`bestod
  [kjøringen av eksempelvalidering](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840)
  alle 29 jobbene (én utvelgelsesjobb og 28 jobber for eksempelprosjekter), og
  [CodeQL-kjøringen](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357)
  bestod alle seks språkanalysene. Disse antallene gjelder bare disse arbeidsflytene.
  De beviser ikke at hvert utdrag i leksjonene kjører, og de dekker ikke aktive
  leverandører, grafiske verktøy eller hjelpeteknologi, personvern for tokenfiler i
  Windows eller lukking av sikkerhetsvarsler.
- Endringer i den engelske kildeteksten krever automatisk nyoversettelse. Ingen oversettelsesendringer
  har blitt slått sammen siden 2. desember, så oversatte kopier kan ligge etter disse
  oppdateringene. Genererte oversettelser og oversatte bilder ble ikke redigert.

### MCP-migrering 2026-07-28, CI-dekning og avhengighetsoppdateringer

Slått sammen 3. desember 2026 i PR-er
[#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) til og med
[#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302).

- **Migrerte førstepartsleksjoner og eksempler i modulene 00–12** til MCP
  `2026-07-28`: tilstandsløse forespørsler, `server/discover`, metadata for forespørsler,
  `resultType`og revidert veiledning om autorisasjon og sikkerhet. Modul-
  PR-er: [#1293](https://github.com/microsoft/mcp-for-beginners/pull/1293) (00),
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
  [#1283](https://github.com/microsoft/mcp-for-beginners/pull/1283) (11)og
  [#1288](https://github.com/microsoft/mcp-for-beginners/pull/1288) (12).
- **Erstattet foreldede eller ustøttede eksempler** (oppdiktede API-er, eldre
  bakkanaler og ustøttede påstander om statistikk og samsvar) med
  kjørbare, oppdaterte eksempler.
- **Slo sammen de modulavgrensede avhengighetsoppdateringene** for modulene 02, 03, 04 og
  10 ([#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278),
  [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279),
  [#1282](https://github.com/microsoft/mcp-for-beginners/pull/1282), og
  [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277)). Den fullstendige
  migreringen av modul 04 i #1301 erstatter den minimale #1282-oppdateringen.
- **La til dekning for eksempelvalidering og oppdateringer** i
  [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281): et
  eksempelregister, opprinnelig validering filtrert etter filbane, oppdagelse av manifestfiler og
  Dependabot-dekning. Den la også til [utbedringsrapporten](./REMEDIATION_REPORT.md).
  Manglende kommandoer, avslutningskoder ulik null og tom testoppdagelse fører til feil i stedet for
  å bli hoppet over.
- **Slo sammen oppdateringene av historiske dokumenter** i
  [PR #1280](https://github.com/microsoft/mcp-for-beginners/pull/1280).
- **Slo sammen rutinemessige avhengighetsoppdateringer:** `@modelcontextprotocol/node` 2.1.0 i
  CIMD-/DCR-autentiseringseksempelet (#1304), Spring Boot starter parent 4.2.0 (#1313),
  og pydantic, httpx og python-dotenv (#1314 til og med #1317).
- Sammenslåtte oppdateringer fastslår ikke at GitHub-sikkerhetsvarsler er lukket.
  Vedlikeholdere bør bekrefte varselstatus, skanning etter hemmeligheter og gjeldende
  CodeQL-innstillinger med autorisert tilgang til Security-fanen. Detaljer holdes utenfor denne
  offentlige filen.

### Historisk utgangspunkt og navigasjon for utbedring

- Merket [revisjonsrapporten](./AUDIT_REPORT.md) som et historisk utgangspunkt per 2. desember
  uten å endre de opprinnelige antallene eller resultatene for eksemplene.
- Lenket til [utbedringsrapporten](./REMEDIATION_REPORT.md) for senere
  endringer, gjeldende verifiseringsdekning og gjenstående hindringer. Dette
  følgedokumentet ble slått sammen i
  [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281).
- Presiserte ansvarsområdene til vert, klient, server og modell i rot-
  README-filen og studieveiledningen. SDK-versjoner alene fastslår ikke samsvar.
- Dokumenterte et tidlig øyeblikksbilde av paginerte Dependabot-varsler fra 3. desember (185
  returnerte oppføringer, hvorav én allerede var rettet) som historisk, ikke som gjeldende
  varselstatus. Åpne oppdateringer betyr ikke at forholdene er lukket; utilgjengelige innstillinger for skanning etter hemmeligheter
  og sikkerhet er fortsatt ikke verifisert.

## 2. desember 2026

### Valideringsrevisjon og presiseringer av protokollen

- La til en datert [revisjonsrapport](./AUDIT_REPORT.md) med et utgangspunkt basert på offisielle
  kilder, en oversikt over eksemplene, observerte kommandoresultater, dekningshull og
  prioritert oppfølgingsarbeid. Dette er en delvis revisjon, ikke en sikkerhetsgodkjenning
  eller en påstand om at alle eksempler fungerer.
- Korrigerte `2026-07-28` MRTR-eksempelet, obligatoriske resultat- og hurtigbufferfelt,
  fjerning av transportmekanismer, krav til oppdagelse og kontroll av utsteder i autorisasjonssvar
  Presiserte integritetsbeskyttelse og kallertilordning for tilstand som sendes tilbake.
- Skilte mellom eldre SDK-eksempler som med hensikt er beholdt, og tilgjengeligheten til gjeldende SDK-er
  og korrigerte etikettene Tasks og SSE i studieveiledningen.
- Forberedte separate rettelser for modulavhengigheter og kalkulatoren; status for
  verifisering og sammenslåing er dokumentert i revisjonsrapporten og, for den
  senere migreringen, i [utbedringsrapporten](./REMEDIATION_REPORT.md).
- Også slått sammen 2. desember: Python-klienten følger nå verktøykatalogens
  paginering ([#1270](https://github.com/microsoft/mcp-for-beginners/pull/1270)),
  ødelagte ressurslenker for avansert sikkerhet ble rettet
  ([#1271](https://github.com/microsoft/mcp-for-beginners/pull/1271)), Python-
  eksemplene ble tilpasset støttede MCP SDK-versjoner
  ([#1272](https://github.com/microsoft/mcp-for-beginners/pull/1272)), og
  rutinemessige avhengighetsoppdateringer ble slått sammen (#1257 til og med #1269 og #1273 til og med
  #1276).
- Engelske kildeendringer må oversettes på nytt automatisk. Genererte oversettelser
  og oversatte bilder ble ikke redigert.

## 9. september 2026

### MCP 2026-07-28: Endelig spesifikasjonstilpasning

Oppdaterte det engelskspråklige pensumet fra veiledning for utgivelseskandidat og `2025-11-25`
grunnversjon til den endelige MCP- `2026-07-28` spesifikasjonen.

- **Oppdatert**: Referanser til gjeldende versjon, spesifikasjonslenker, veiledning for tilstandsløse
  forespørsler, `server/discover`Streamable HTTP-headere og Tasks-utvidelsens
  livssyklus i 38 engelskspråklige dokumentasjonsfiler.
- **Korrigert**: Elicitation bruker nå `elicitation/create`Sampling bruker
  `sampling/createMessage`, og `InputRequiredResult.resultType` bruker
  `"input_required"`.
- **Erstattet**: den unøyaktige leksjonen om samtaletilstand i Root Context med en
  protokollnøyaktig Roots-leksjon som dekker informative filsystemhint, den
  nåværende flyten med flere rundreiser, sikkerhetsgrenser og migreringsalternativer.
- **Presisert**: Roots, Sampling, Logging og Dynamic Client Registration er
  foreldet i `2026-07-28`, og anbefalte erstatninger samt tidligste
  dato for fjerning er dokumentert.
- **Merket**: eksempler som fortsatt er avhengige av MCP `2025-11-25`, HTTP+SSE,
  initialiseringshåndtrykk eller protokolløkter, som eldre
  kompatibilitetseksempler i stedet for å presentere dem som nåværende implementasjoner.
- **Sikkerhetsveiledning**: Oppdaterte de frittstående sikkerhetsveiledningene slik at de bruker
  autorisasjon per forespørsel og eksplisitte håndtak for applikasjonstilstand i stedet for
  fjernede protokolløkt-ID-er. Client ID Metadata Documents er nå den
  foretrukne registreringsmetoden, mens DCR bare er dokumentert for kompatibilitet.
- **Støttemateriell**: Oppdaterte studiehåndboken, sjekklisten for bidragsytere,
  Publora-eksemplet og APIM-eksemplet. APIM-gjennomgangen anbefaler nå
  det nåværende Streamable HTTP- `/mcp` endepunktet i stedet for det foreldede `/sse`.
- **Kanoniske lenker**: Erstattet foreldede og utkastbaserte spesifikasjonsadresser i engelsk
  kilde-Markdown med versjonerte `2026-07-28` lenker, samtidig som eksplisitte
  lenker til eldre versjoner ble beholdt der et eksempel fortsatt er låst til eldre verktøy.
- **Stabile filnavn**: Endret navn på den endelige spesifikasjonsveiledningen og to sikkerhets-
  veiledninger for å fjerne suffikser for utgivelseskandidat og årstall, og oppdaterte deretter alle engelske
  hyperlenker til de stabile banene.
- **Nytt autorisasjonseksempel**: La til en testet
  [TypeScript MCP- `2026-07-28` ressursserver](./02-Security/samples/cimd-dcr-auth/README.md)
  som sammenligner foretrukne Client ID Metadata Documents med foreldet Dynamic
  Client Registration som reserve. Eksemplet omfatter RFC 9728-oppdagelse, JWKS-
  validering, omfang per verktøy, tolv tester og en veiledning for konfigurering av Auth0.
- **Oversettelsesomfang**: Bare engelske kildefiler ble redigert; genererte
  oversettelser og oversatte bilder er uendret siden de oversettes automatisk.

## 29. juli 2026

### Nytt tillegg til modul 08: Pålitelighetssidevogner og trygge nye forsøk

La til en leverandørnøytral tilleggsleksjon for MCP-verktøy som skaper virkninger
i den virkelige verden, i samsvar med den endelige `2026-07-28` spesifikasjonen.

- **Ny**: Tilleggsleksjonen om [pålitelighetssidevogner][reliability-sidecar]
  bruker én historie om en supportsak, to Mermaid-diagrammer og en flyt for
  beslutninger om nye forsøk til å forklare stabile operasjonsnøkler, atomisk opptak av duplikater,
  avstemming, dokumentasjon og grensen for Tasks-utvidelsen.
- **Ny**: En Python- og SQLite-øvelse med standardbiblioteket og feilinjeksjon
  bruker separate operasjons- og supportsaklagre for å demonstrere et svar som går tapt
  etter at en ekstern effekt er bekreftet. Seks deterministiske tester dekker naiv
  duplisering, kontrollert gjenoppretting etter omstart, konflikter i nyttelast, bufrede resultater,
  aktive krav og samtidig opptak av duplikater.
- **Oppdatert**: Modul 08 lenker nå til tilleggsleksjonen, identifiserer den
  endelige `2026-07-28` modellen for tilstandsløse forespørsler, skiller OpenTelemetry-
  observerbarhet fra den foreldede MCP-loggingfunksjonen og begrenser eksemplet på
  generelle nye forsøk til skrivebeskyttede operasjoner.
- **Valgfritt**: Leksjonen knytter de overførbare konseptene til én merket implementasjon fra fellesskapet
  uten å gjøre den vertsbaserte tjenesten eller et nettverkskall til en del av
  øvelsen.

[reliability-sidecar]: ./08-BestPractices/reliability-sidecars/README.md

## 2. juli 2026

### Ny leksjon: MCP-spesifikasjonens utgivelseskandidat 2026-07-28

La til dekning av den kommende `2026-07-28` utgivelseskandidaten for MCP-spesifikasjonen (som ble kunngjort 21. mai 2026; endelig utgivelse planlagt 28. juli 2026), oppsummert fra [det offisielle kunngjøringsinnlegget](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/). Pensumets grunnlag forblir **MCP-spesifikasjon 2025-11-25** fram til den nye versjonen blir utgitt, så dette presenteres som framoverskuende veiledning i stedet for som en omskriving av eksisterende leksjoner.

- **Ny**: [01-CoreConcepts/mcp-2026-07-28.md](./01-CoreConcepts/mcp-2026-07-28.md) — en fullstendig leksjon som dekker den tilstandsløse protokollkjernen (fjerningen av `initialize` håndtrykket og `Mcp-Session-Id`), de nye `Mcp-Method`/`Mcp-Name` rutingsheaderne, `ttlMs`/`cacheScope` bufringsmetadata, W3C Trace Context i `_meta`, det formelle rammeverket Extensions (MCP Apps og den nye Tasks-utvidelsen), seks SEP-er for styrking av autorisasjon, foreldelsen av Roots/Sampling/Logging og overgangen til full JSON Schema 2020-12 for verktøyskjemaer.
- **Oppdatert** med framoverskuende merknader som lenker til den nye leksjonen:
  - [01-CoreConcepts/README.md](./01-CoreConcepts/README.md): merknad om protokollversjon, delene Sampling/Roots/Logging/Tasks og «Hva nå?»
  - [02-Security/README.md](./02-Security/README.md): merknad om styrking av autorisasjon
  - [03-GettingStarted/06-http-streaming/README.md](./03-GettingStarted/06-http-streaming/README.md): merknad om tilstandsløs transport
  - [03-GettingStarted/14-sampling/README.md](./03-GettingStarted/14-sampling/README.md): merknad om at Sampling er foreldet
  - [05-AdvancedTopics/mcp-protocol-features/README.md](./05-AdvancedTopics/mcp-protocol-features/README.md): merknad om at Logging er foreldet, og om Tasks-utvidelsen
  - [05-AdvancedTopics/mcp-transport/README.md](./05-AdvancedTopics/mcp-transport/README.md): tilstandsløs/merknad om øktruting
  - [README.md](./README.md): merknaden «Framoverblikk» i spesifikasjonsdelen og en ny `1.1` oppføring i pensummodultabellen
  - [study_guide.md](./study_guide.md): framoverskuende punkt under oversikten over kjernebegreper og en datert merknad i et tillegg
  - [03-GettingStarted/11-simple-auth/README.md](./03-GettingStarted/11-simple-auth/README.md): merknad om `mcp-session-id` transportkartet før modellen for tilstandsløse forespørsler
  - [05-AdvancedTopics/README.md](./05-AdvancedTopics/README.md): merknad i moduloversikten om Root Contexts/at Sampling er foreldet og om Tasks-utvidelsen
  - [05-AdvancedTopics/mcp-security/README.md](./05-AdvancedTopics/mcp-security/README.md): merknad om styrking av autorisasjon

## 24. juni 2026

### Ny leksjon: Bruk av MCP i Copilot-appen

- [Verktøydelen](./12-tooling/README.md) La til en verktøydel.
- [MCP i Copilot-appen](./12-tooling/01-copilot-app/README.md)

## 16. juni 2026

### Tilpasning til MCP-spesifikasjonen og validering av eksempler

Validerte pensumet mot den gjeldende **MCP-spesifikasjon 2025-11-25** og de nyeste offisielle SDK-ene, rettet deretter de gjenværende utdaterte spesifikasjonsreferansene og bekreftet at kjerneeksemplene fortsatt bygges og kjøres.

#### Korrigeringer av spesifikasjonsversjoner (2025-06-18 / 2025-03-26 → 2025-11-25)

Oppdaterte engelsk innhold der det fortsatt hevdet at en eldre spesifikasjonsrevisjon var den *gjeldende/nyeste* standarden, og endret lenkene til de kanoniske `modelcontextprotocol.io` spesifikasjonsbanene:
- **05-AdvancedTopics/mcp-security/README.md**: Oppdaterte banneret «Gjeldende standard», innledningen, overskriften for grunnleggende sikkerhetsprinsipper, overskriften for obligatoriske krav, Microsoft Entra ID-delen, lenkene under Referanser og ressurser samt den avsluttende sikkerhetsmerknaden (8 referanser) til 2025-11-25
- **05-AdvancedTopics/mcp-transport/README.md**: Oppdaterte spesifikasjonslenken under Ytterligere ressurser og banneret «Gjeldende standard» til 2025-11-25
- **05-AdvancedTopics/mcp-realtimesearch/README.md**: Erstattet den utdaterte `2025-03-26` lenken security-and-trust med den gjeldende siden for beste praksis innen sikkerhet for 2025-11-25
- **03-GettingStarted/14-sampling/README.md**: Oppdaterte lenken til den offisielle Sampling-dokumentasjonen til 2025-11-25
- **03-GettingStarted/05-stdio-server/README.md**: Oppdaterte referansen i presens til «gjeldende MCP-spesifikasjon» og spesifikasjonslenken under Ytterligere ressurser til 2025-11-25 (historiske merknader om foreldelsen av SSE ble beholdt av hensyn til nøyaktigheten)

#### Validering av eksempler mot gjeldende SDK-er

- **TypeScript (03-GettingStarted/01-first-server/solution/typescript)**: `npm install` ble løst `@modelcontextprotocol/sdk@1.29.0`; `tsc --noEmit` bestod uten typefeil — eksisterende `McpServer`/`StdioServerTransport` API-er er fortsatt gyldige
- **Python (03-GettingStarted/01-first-server/solution/python)**: Validert i et isolert `.venv` med `mcp[cli]` (1.27.2); `py_compile` bestod og `FastMCP.list_tools()` returnerte riktig `add` og `subtract` verktøy
- Bekreftet at alle eksemplenes `@modelcontextprotocol/sdk` versjonsintervaller (`>=1.26.0` / `^1.26.0` / `^1.27.0`) løses korrekt til den gjeldende `1.29.0` uten brudd på API-er

#### Tilpasning av avhengighetslåsing (lukking av versjonsgap)

Oppdaterte utdaterte SDK-låste versjoner slik at hvert eksempel følger den gjeldende MCP-utgivelsen, i tråd med praksisen i hele repositoriet:
- **03-GettingStarted/05-stdio-server/solution/typescript/package.json**: Oppdaterte `@modelcontextprotocol/sdk` fra `^1.8.0` → `>=1.26.0` og oppdaterte den utdaterte `"updated for MCP 2025-06-18"` pakke beskrivelsen til `"aligned with MCP Specification 2025-11-25"`
- **10-StreamliningAIWorkflows.../lab3/code/weather_mcp/pyproject.toml** og **lab4/code/github_mcp_server/pyproject.toml**: Oppdaterte den nøyaktige låste versjonen `mcp==1.23.0` → `mcp>=1.26.0`; genererte begge `uv.lock` filene på nytt (`uv lock`) slik at låsefilene løses til den gjeldende `mcp 1.27.2` og holdes synkronisert med manifestene

#### Analyse av pensumgap — dekning av funksjoner i den nyeste spesifikasjonen

Bekreftet at pensumet allerede dekker alle primitiver som ble introdusert/og utvidet i MCP 2025-11-25, så det gjenstår ingen innholdshull:
- **Sampling**: Leksjon 03-GettingStarted/14-sampling pluss 05-AdvancedTopics/mcp-sampling
- **Elicitation (inkl. URL-modus)**: Dokumentert i 01-CoreConcepts og 05-AdvancedTopics/mcp-protocol-features
- **Roots**: Dokumentert i 00-Introduction, 01-CoreConcepts og 05-AdvancedTopics/mcp-root-contexts
- **Tasks (eksperimentelle operasjoner som tar lang tid)**: Dokumentert i 01-CoreConcepts og 05-AdvancedTopics/mcp-protocol-features
- **Verktøyannotasjoner** (`readOnlyHint` / `destructiveHint`): Dokumentert i 01-CoreConcepts og 05-AdvancedTopics/mcp-protocol-features

### Styrking av sikkerheten og utbedring av sårbarheter i avhengigheter

Gjennomførte en fullstendig sikkerhetsgjennomgang av alle avhengighetsmanifestene og eksempelkildekoden, og utbedret deretter alle rapporterte npm-advarsler og ett funn i koden. Etter utbedringen viste `npm audit` rapportene **0 sårbarheter** i hver reviderte katalog.

#### Sårbarheter i npm-avhengigheter (transitive) — Rettet

Reviderte alle de 15 innsendte `package-lock.json` filene. Sårbarhetene var begrenset til transitive avhengigheter som ble hentet inn av MCP Inspector-utviklerverktøyet, OpenAI-klienten og MCP SDK; alle er nå løst uten å ødelegge eksemplene:
- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/inspector** og **lab3/code/weather_mcp/inspector**: Oppgraderte `@modelcontextprotocol/inspector` (`0.16.6` / `0.14.1` → `0.22.0`), noe som fjernet de medfølgende `ajv`, `brace-expansion`, `diff`, `path-to-regexp` og `ws` advarslene. La til en npm `overrides` oppføring som tvinger frem den oppdaterte `shell-quote@1.8.4` for å fjerne den gjenværende kritiske advarselen fra `concurrently`; genererte begge låsefiler på nytt (nå 0 sårbarheter)
- **03-GettingStarted/samples/typescript**: `npm audit fix` oppgraderte den transitive avhengigheten `qs` (moderat) til en oppdatert versjon
- **03-GettingStarted/samples/javascript**: `npm audit fix` oppgraderte den transitive avhengigheten `hono` (moderat) til en oppdatert versjon
- **03-GettingStarted/03-llm-client/solution/typescript**: `npm audit fix` oppgraderte den transitive avhengigheten `form-data` (høy) til en oppdatert versjon
- **03-GettingStarted/11-simple-auth/solution/typescript**: Genererte den manglende `package-lock.json` slik at prosjektet kan reproduseres og revideres (0 sårbarheter)

#### Sikkerhetsretting på kodenivå (OWASP A03: Injection)

- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/src/server.py**: Fjernet `shell=True` fra `open_in_vscode` verktøyet. Den forrige `subprocess.run(["start", "", vscode_path, folder_path], shell=True)` lot skallmetategn i en mappebane bli tolket av `cmd.exe` (som en kommandoinjeksjonsvektor). Nå startes den løste `Code.exe` direkte med mappen som argument — uten skall — noe som er funksjonelt likeverdig og trygt

#### Revisjon av Python-avhengigheter

- Reviderte alle Python-kravsett med `pip-audit`. `05-AdvancedTopics` og `03-GettingStarted/samples/python` rapporterte **ingen kjente sårbarheter** (deres `mcp` / `httpx` / `pydantic` / `python-dotenv` versjoner løses til gjeldende oppdaterte utgaver)
- **09-CaseStudy/docs-mcp/solution/python/requirements.txt**: `pip-audit` flagget den transitive avhengigheten **`werkzeug` 3.1.1** med tre `safe_join` DoS-advarsler knyttet til Windows-enhetsnavn — `CVE-2025-66221`, `CVE-2026-21860`, og `CVE-2026-27199` (alle rettet i 3.1.6). La til en eksplisitt sikkerhetslås `werkzeug>=3.1.6` slik at den oppdaterte versjonen velges; bekreftet at begrensningen løses uten problemer med `chainlit` / `mcp` / `semantic-kernel` stakken

### Omdøping av produktnavn

Oppdaterte alt læreplaninnhold for å gjenspeile Microsofts omprofilering av produktet:

#### Azure AI Foundry → Microsoft Foundry
- **SUPPORT.md**: Oppdaterte Discord-lenken til fellesskapet
- **AGENTS.md**: Oppdaterte referansen til Discord-serveren
- **README.md**: Oppdaterte referanser til teknologiøkosystemet
- **study_guide.md**: Oppdaterte referanser til casestudien
- **05-AdvancedTopics/README.md**: Oppdaterte tittel og beskrivelse for modul 5.13
- **05-AdvancedTopics/mcp-integration/README.md**: Oppdaterte seksjonsoverskrift og beskrivelse
- **05-AdvancedTopics/mcp-foundry-agent-integration/README.md**: Oppdaterte hele modultittelen og innholdet
- **05-AdvancedTopics/mcp-security-entra/README.md**: Oppdaterte lenke til kryssreferanse
- **07-LessonsfromEarlyAdoption/README.md**: Oppdaterte referanser til casestudien
- **07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md**: Oppdaterte overskrift, merker og funksjoner i del 9
- **08-BestPractices/README.md**: Oppdaterte Discord-lenken til fellesskapet
- **09-CaseStudy/docs-mcp/solution/scenario3/README.md**: Oppdaterte referansen til Discord-kanalen
- **09-CaseStudy/docs-mcp/solution/python/README.md**: Oppdaterte referansen til modelldistribusjon
- **11-MCPServerHandsOnLabs/00-Introduction/README.md**: Oppdaterte tabellen over AI-tjenester
- **11-MCPServerHandsOnLabs/03-Setup/README.md**: Oppdaterte referanser til ressurser

#### AI Toolkit / AITK → Microsoft Foundry Toolkit-utvidelse for VS Code
- **README.md**: Oppdaterte hovedreferansene i læreplanen
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md**: Oppdaterte modultittel, oversikt og alle moduloverskrifter
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md**: Oppdaterte tittel, læringsmål, oppsettinstruksjoner og ressurser
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md**: Oppdaterte tittel, læringsmål, tabell over MCP-verter og kryssreferanser
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md**: Oppdaterte tittel, merker, forutsetninger og ressurser
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md**: Oppdaterte referansene til Agent Builder og tilbakemeldingslenken
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md**: Oppdaterte forutsetninger og referanser til utvidelser

---

## 11. april 2026

### Ny leksjon, dokumentasjonsrettinger og oppdateringer av avhengigheter

#### Nytt læreplaninnhold lagt til

**Modul 05 – Avanserte emner**
- **Leksjon 5.17: Kontradiktorisk resonnering med flere agenter og MCP** (`05-AdvancedTopics/mcp-adversarial-agents/README.md`): Ny, omfattende veiledning som dekker mønsteret med kontradiktorisk debatt for systemer med flere agenter
  - Mermaid-arkitekturdiagram: to agenter → delt MCP-server → debattutskrift → dommer → avgjørelse
  - Delt MCP-verktøyserver (`web_search` + `run_python`) implementert i Python og TypeScript
  - Motstridende systemmeldinger (FOR / IMOT / Dommer) med eksplisitte krav til verktøybruk
  - Debattorkestrator i Python, TypeScript og C# som styrer runder og videresender argumenter
  - MCP `ClientSession` kobling av orkestratoren til faktiske verktøykall
  - Tabell over bruksområder (oppdagelse av hallusinasjoner, trusselmodellering, gjennomgang av API-design, faktaverifisering, valg av teknologi)
  - Sikkerhetshensyn: isolert kjøring, validering av verktøykall, hastighetsbegrensning, revisjonslogging
  - Strukturert øvelse med tre praktiske scenarioer (kodegjennomgang, arkitekturbeslutning, innholdsmoderering)

#### Dokumentasjonsrettinger

**Modul 03 – Kom i gang**
- **05-stdio-server/README.md**: Rettet et ufullstendig TypeScript-eksempel på en stdio-server — la til manglende instansiering av transporten (`new StdioServerTransport()`) og `server.connect(transport)` kall for å samsvare med Python- og .NET-eksemplene i samme del
- **14-sampling/README.md**: Rettet skrivefeil — korrigerte `"Sampling is an davanced features"` → `"Sampling is an advanced feature"`

#### Oppdateringer av læreplanen

**Hovedfilen README.md**
- La til oppføring 5.17 (Kontradiktorisk resonnering med flere agenter og MCP) i læreplantabellen med en direkte lenke til den nye leksjonen

**05-AdvancedTopics/README.md**
- La til en rad for leksjon 5.17 i leksjonstabellen

**study_guide.md**
- La til emnet kontradiktorisk resonnering med flere agenter i tankekartet og den løpende beskrivelsen av avanserte emner

#### Kode- og sikkerhetsrettinger

**Modul 05 – Kontradiktoriske agenter (`mcp-adversarial-agents`)**
- **Sikkerhetsretting — kommandoinjeksjon**: Erstattet `execSync` skallinterpolering med `execFile` + `promisify` i TypeScript- `run_python` verktøyet, noe som eliminerer muligheten for kommandoinjeksjon (LLM-kontrollert kode sendes nå som et bokstavelig argv-element uten bruk av skall)
- **Kobling av MCP-verktøysløyfen**: Oppdaterte Python-debattorkestratoren til å bruke `AsyncAnthropic` klienten (og erstatte blokkerende synkron `Anthropic`), sende en aktiv `ClientSession` direkte til hver agenttur, hente verktøydefinisjoner via `session.list_tools()` hver tur og sende `tool_use` blokker via `session.call_tool()` i en løkke til modellen gir et endelig tekstsvar

#### Oppdateringer av avhengigheter

- Oppgraderte `hono` til 4.12.12 i flere pakker (03-GettingStarted, 04-PracticalImplementation, 10-StreamliningAIWorkflows)
- Oppgraderte `@hono/node-server` fra 1.19.11 til 1.19.13 i TypeScript-pakker
- Oppgraderte `cryptography` fra 46.0.5 til 46.0.7 i Python-pakker (laboratorium 3 og 4 i 10-StreamliningAIWorkflows)
- Oppgraderte `lodash` fra 4.17.23 til 4.18.1 i inspector i 10-StreamliningAIWorkflows

#### Oversettelser

- Synkroniserte oversettelser for over 48 språk med de nyeste kildeendringene (i18n-oppdatering)

---

## 5. februar 2026

### Validering for hele repositoriet og forbedringer av navigasjonen

#### Nytt læreplaninnhold lagt til

**Modul 03 – Kom i gang**
- **12-mcp-hosts/README.md**: Ny, omfattende veiledning for oppsett av MCP-verter
  - Konfigurasjonseksempler for Claude Desktop, VS Code, Cursor, Cline og Windsurf
  - JSON-konfigurasjonsmaler for alle større verter
  - Sammenligningstabell for transporttyper (stdio, SSE/HTTP, WebSocket)
  - Feilsøking av vanlige tilkoblingsproblemer
  - Beste praksis for sikker konfigurasjon av verter

- **13-mcp-inspector/README.md**: Ny feilsøkingsveiledning for MCP Inspector
  - Installasjonsmetoder (npx, global npm-installasjon, fra kildekode)
  - Koble til servere via stdio og HTTP/SSE
  - Arbeidsflyter for testing av verktøy, ressurser og ledetekster
  - VS Code-integrasjon med MCP Inspector
  - Vanlige feilsøkingsscenarioer med løsninger

**Modul 04 – Praktisk implementering**
- **pagination/README.md**: Ny veiledning for implementering av paginering
  - Markørbaserte pagineringsmønstre i Python, TypeScript og Java
  - Håndtering av paginering på klientsiden
  - Strategier for utforming av markører (ugjennomsiktige kontra strukturerte)
  - Anbefalinger for ytelsesoptimalisering

**Modul 05 – Avanserte emner**
- **mcp-protocol-features/README.md**: Ny grundig gjennomgang av protokollfunksjoner
  - Implementering av fremdriftsvarsler
  - Mønstre for kansellering av forespørsler
  - Ressursmaler med URI-mønstre
  - Administrasjon av serverens livssyklus
  - Kontroll av loggingsnivå
  - Mønstre for feilhåndtering med JSON-RPC-koder

#### Navigasjonsrettinger (Over 24 filer oppdatert)

**README-filer for hovedmodulene**
 Lenker nå både til den første leksjonen OG den neste modulen

**Underdokumenter for 02-Security**
- Alle de fem supplerende sikkerhetsdokumentene har nå navigasjon for «Hva er det neste?»

**Filer for 09-CaseStudy**
- Alle casestudiefilene har nå sekvensiell navigasjon:

**Laboratorier i 10-StreamliningAI**
La til en «Hva er det neste?»-del i oversikten over modul 10 og i modul 11

#### Kode- og innholdsrettinger

**SDK- og avhengighetsoppdateringer**
Rettet tom openai-versjon til `^4.95.0`
Oppdaterte SDK fra `^1.8.0` til `>=1.26.0`
Oppdaterte mcp-versjonslåser til `>=1.26.0`

**Kodereparasjoner**
Rettet ugyldig modell `gpt-4o-mini` til `gpt-4.1-mini`

**Innholdsrettinger**
Rettet ødelagt lenke `READMEmd` → `README.md`, rettet overskrift i læreplanen `Module 1-3` → `Module 0-3`, rettet bane med feil bruk av store og små bokstaver
Fjernet ødelagt, duplisert innhold for casestudie 5

**Forbedringer av veiledningen for nybegynnere**
La til en god introduksjon, læringsmål og forutsetninger for nybegynnere

#### Oppdateringer av læreplanen

**Hovedfilen README.md**
- La til oppføringene 3.12 (MCP-verter), 3.13 (MCP Inspector), 4.1 (Paginering), 5.16 (Protokollfunksjoner) i læreplantabellen

**README-filer for modulene**
La til leksjon 12 og 13 i leksjonslisten
La til delen Praktiske veiledninger med lenke til paginering
La til leksjon 5.15 (Egendefinert transport) og 5.16 (Protokollfunksjoner)

**study_guide.md**
- Oppdaterte tankekartet med alle nye emner: oppsett av MCP-verter, MCP Inspector, pagineringsstrategier, grundig gjennomgang av protokollfunksjoner

## 28. januar 2026

### Gjennomgang av samsvar med MCP-spesifikasjonen 2025-11-25

#### Forbedring av kjernekonsepter (01-CoreConcepts/)
- **Ny klientprimitiv – Roots**: La til omfattende dokumentasjon om klientprimitiven Roots, som gjør det mulig for servere å forstå filsystemgrenser og tilgangstillatelser
- **Verktøyannotasjoner**: La til dokumentasjon om annotasjoner av verktøyatferd (`readOnlyHint`, `destructiveHint`) for bedre beslutninger om verktøyutførelse
- **Verktøykall i sampling**: Oppdaterte dokumentasjonen for sampling slik at den inkluderer `tools` og `toolChoice` parametere for modellstyrt verktøypåkalling i forespørsler om sampling
- **URL-modus for elicitering**: La til dokumentasjon om URL-basert elicitering for eksterne nettinteraksjoner initiert av serveren
- **Tasks (Eksperimentell)**: La til en ny del som dokumenterer den eksperimentelle Tasks-funksjonen for wrappers for varig kjøring og senere henting av resultater
- **Støtte for ikoner**: Presiserte at verktøy, ressurser, ressursmaler og ledetekster nå kan inkludere ikoner som ekstra metadata

#### Dokumentasjonsoppdateringer
- **README.md**: La til referanse til MCP-spesifikasjonen 2025-11-25 og en forklaring av datobasert versjonering
- **study_guide.md**: Oppdaterte læreplankartet med Tasks og verktøyannotasjoner i delen om grunnleggende konsepter; oppdaterte dokumentets tidsstempel

#### Verifisering av samsvar med spesifikasjonen
- **Protokollversjon**: Verifiserte at alle dokumentasjonsreferanser viser til den gjeldende MCP-spesifikasjonen 2025-11-25
- **Samsvar med arkitekturen**: Bekreftet arkitektur med to lag (datalag + transportlag) nøyaktighet i dokumentasjonen
- **Dokumentasjon av primitiver**: Validerte serverprimitiver (ressurser, ledetekster, verktøy) og klientprimitiver (sampling, innhenting av informasjon, logging, røtter)
- **Transportmekanismer**: Verifiserte at dokumentasjonen av STDIO- og Streamable HTTP-transport er korrekt
- **Sikkerhetsveiledning**: Bekreftet samsvar med den gjeldende dokumentasjonen om beste praksis for MCP-sikkerhet

#### Viktige MCP-funksjoner fra 2025-11-25 som er dokumentert
- **OpenID Connect Discovery**: Oppdagelse av autentiseringsservere via OIDC
- **OAuth-dokumenter med klient-ID**: Anbefalt mekanisme for klientregistrering
- **JSON Schema 2020-12**: Standarddialekt for MCP-schemadefinisjoner
- **SDK-nivåinndelingssystem**: Formaliserte krav til støtte for og vedlikehold av SDK-funksjoner
- **Styringsstruktur**: Formaliserte arbeidsgrupper og interessegrupper innen MCP-styring

### Større oppdatering av sikkerhetsdokumentasjonen (02-Security/)

#### Workshop for MCP-sikkerhetstoppmøtet (Sherpa) integrering
- **Ny praktisk opplæringsressurs**: La til en omfattende integrering av [Workshop for MCP-sikkerhetstoppmøtet (Sherpa)](https://azure-samples.github.io/sherpa/) i all sikkerhetsdokumentasjonen
- **Dekning av ekspedisjonsruten**: Dokumenterte hele forløpet fra leir til leir, fra Base Camp til Summit
- **Samsvar med OWASP**: All sikkerhetsveiledning er nå knyttet til risikoene i OWAP MCP Azure Security Guide

#### Integrering av OWASP MCP Top 10
- **Ny del**: La til en tabell over OWASP MCP Top 10-sikkerhetsrisikoer med Azure-tiltak i hoveddokumentet Security README
- **Risikobasert dokumentasjon**: Oppdaterte mcp-security-controls-2025.md med OWASP MCP-risikoreferanser for hvert sikkerhetsområde
- **Referansearkitektur**: Lenket til referansearkitekturen og implementeringsmønstrene i OWASP MCP Azure Security Guide

#### Oppdaterte sikkerhetsfiler
- **README.md**: La til en oversikt over Sherpa Workshop, en tabell over ekspedisjonsruten, et sammendrag av OWASP MCP Top 10-risikoene og en del om praktisk opplæring
- **mcp-security-controls-2025.md**: Oppdaterte overskriften til februar 2026 og la til OWASP-risikoreferanser (MCP01-MCP08), rettet uoverensstemmelse i spesifikasjonsversjonen
- **mcp-security-best-practices-2025.md**: La til en del med Sherpa- og OWASP-ressurser og oppdaterte tidsstempelet
- **mcp-best-practices.md**: La til en del om praktisk opplæring med lenker til Sherpa og OWASP
- **azure-content-safety-implementation.md**: La til en OWASP MCP06-referanse, tilpasning til Sherpa Camp 3 og en del med flere ressurser

#### Nye ressurslenker
- [Workshop for MCP-sikkerhetstoppmøtet (Sherpa)](https://azure-samples.github.io/sherpa/)
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/)
- Individuelle OWASP MCP-risikosider (MCP01-MCP10)

### Tilpasning av hele læreplanen til MCP-spesifikasjonen 2025-11-25

#### Modul 03 – Kom i gang
- **SDK-dokumentasjon**: La til Go SDK i den offisielle SDK-listen; oppdaterte alle SDK-referanser slik at de samsvarer med MCP-spesifikasjonen 2025-11-25
- **Presisering av transport**: Oppdaterte beskrivelsene av STDIO- og HTTP Streaming-transport med eksplisitte referanser til spesifikasjonen

#### Modul 04 – Praktisk implementering
- **SDK-oppdateringer**: La til Go SDK; oppdaterte SDK-listen med referanse til spesifikasjonsversjonen
- **Autorisasjonsspesifikasjon**: Oppdaterte lenken til MCP-autorisasjonsspesifikasjonen til den gjeldende versjonen 2025-11-25

#### Modul 05 – Avanserte emner
- **Nye funksjoner**: La til et notat om de nye funksjonene i MCP-spesifikasjonen 2025-11-25 (Tasks, verktøyannotasjoner, URL Mode-innhenting av informasjon, Roots)
- **Sikkerhetsressurser**: La til lenker til OWASP MCP Top 10 og Sherpa Workshop i flere referanser

#### Modul 06 – Bidrag fra fellesskapet
- **SDK-liste**: La til Swift- og Rust-SDK-er; oppdaterte spesifikasjonslenken til 2025-11-25
- **Spesifikasjonsreferanse**: Oppdaterte lenken til MCP-spesifikasjonen til den direkte URL-en for spesifikasjonen

#### Modul 07 – Lærdom fra tidlig innføring
- **Ressursoppdateringer**: La til lenke til MCP-spesifikasjonen 2025-11-25 og OWASP MCP Top 10 i flere ressurser

#### Modul 08 – Beste praksis
- **Spesifikasjonsversjon**: Oppdaterte referansen til MCP-spesifikasjonen til 2025-11-25
- **Sikkerhetsressurser**: La til OWASP MCP Top 10 og Sherpa Workshop i flere referanser

#### Modul 10 – Effektivisering av AI-arbeidsflyter
- **Oppdatering av merke**: Endret MCP-versjonsmerket fra SDK-versjon (1.9.3) til spesifikasjonsversjon (2025-11-25)
- **Ressurslenker**: Oppdaterte lenken til MCP-spesifikasjonen; la til OWASP MCP Top 10

#### Modul 11 – Praktiske MCP-serverlaboratorier
- **Spesifikasjonsreferanse**: Oppdaterte lenken til MCP-spesifikasjonen til versjonen 2025-11-25
- **Sikkerhetsressurser**: La til OWASP MCP Top 10 i de offisielle ressursene

## 18. desember 2025

### Oppdatering av sikkerhetsdokumentasjonen – MCP-spesifikasjonen 2025-11-25

#### Beste praksis for MCP-sikkerhet (02-Security/mcp-best-practices.md) – Oppdatering av spesifikasjonsversjon
- **Oppdatering av protokollversjon**: Oppdatert til å vise til den nyeste MCP-spesifikasjonen 2025-11-25 (utgitt 25. november 2025)
  - Oppdaterte alle referanser til spesifikasjonsversjonen fra 2025-06-18 til 2025-11-25
  - Oppdaterte dokumentets datoreferanser fra 18. august 2025 til 18. desember 2025
  - Verifiserte at alle URL-er til spesifikasjonen viser til gjeldende dokumentasjon
- **Validering av innhold**: Omfattende validering av beste praksis for sikkerhet mot de nyeste standardene
  - **Microsofts sikkerhetsløsninger**: Verifiserte gjeldende terminologi og lenker for Prompt Shields (tidligere «Jailbreak risk detection»), Azure Content Safety, Microsoft Entra ID og Azure Key Vault
  - **OAuth 2.1-sikkerhet**: Bekreftet samsvar med de nyeste anbefalte sikkerhetspraksisene for OAuth
  - **OWASP-standarder**: Validerte at referansene til OWASP Top 10 for LLM-er fortsatt er oppdaterte
  - **Azure-tjenester**: Verifiserte alle lenker til Microsoft Azure-dokumentasjon og beste praksis
- **Samsvar med standarder**: Bekreftet at alle refererte sikkerhetsstandarder er oppdaterte
  - NIST AI Risk Management Framework
  - ISO 27001:2022
  - Beste praksis for OAuth 2.1-sikkerhet
  - Rammeverk for Azure-sikkerhet og -samsvar
- **Implementeringsressurser**: Validerte alle lenker til implementeringsveiledninger og ressurser
  - Autentiseringsmønstre for Azure API Management
  - Veiledninger for integrering med Microsoft Entra ID
  - Håndtering av hemmeligheter i Azure Key Vault
  - DevSecOps-pipelines og overvåkingsløsninger

### Kvalitetssikring av dokumentasjon
- **Samsvar med spesifikasjonen**: Sikret at alle obligatoriske MCP-sikkerhetskrav (MÅ/MÅ IKKE) samsvarer med den nyeste spesifikasjonen
- **Oppdaterte ressurser**: Verifiserte alle eksterne lenker til Microsoft-dokumentasjon, sikkerhetsstandarder og implementeringsveiledninger
- **Dekning av beste praksis**: Bekreftet omfattende dekning av autentisering, autorisasjon, AI-spesifikke trusler, forsyningskjedesikkerhet og mønstre for virksomheter

## 6. oktober 2025

### Utvidelse av Kom i gang-delen – avansert serverbruk og enkel autentisering

#### Avansert serverbruk (03-GettingStarted/10-advanced)
- **Nytt kapittel lagt til**: Introduserte en omfattende veiledning i avansert bruk av MCP-servere, som dekker både vanlige serverarkitekturer og lavnivåarkitekturer.
  - **Vanlig server kontra lavnivåserver**: Detaljert sammenligning og kodeeksempler i Python og TypeScript for begge tilnærmingene.
  - **Håndtererbasert utforming**: Forklaring av verktøyhåndtering basert på håndterere/ressurs/håndtering av ledetekster for skalerbare og fleksible serverimplementeringer.
  - **Praktiske mønstre**: Virkelighetsnære scenarier der servermønstre på lavt nivå er nyttige for avanserte funksjoner og arkitektur.

#### Enkel autentisering (03-GettingStarted/11-simple-auth)
- **Nytt kapittel lagt til**: Trinnvis veiledning i implementering av enkel autentisering i MCP-servere.
  - **Grunnleggende om autentisering**: Tydelig forklaring av autentisering kontra autorisasjon og håndtering av legitimasjon.
  - **Implementering av grunnleggende autentisering**: Autentiseringsmønstre basert på mellomvare i Python (Starlette) og TypeScript (Express), med kodeeksempler.
  - **Videre til avansert sikkerhet**: Veiledning i å begynne med enkel autentisering og gå videre til OAuth 2.1 og RBAC, med referanser til avanserte sikkerhetsmoduler.

Disse tilleggene gir praktisk veiledning med eksempler for å bygge mer robuste, sikre og fleksible MCP-serverimplementeringer, og knytter sammen grunnleggende konsepter og avanserte mønstre for produksjonsmiljøer.

## 29. september 2025

### Laboratorier for databaseintegrering med MCP-servere – omfattende praktisk læringsløp

#### 11-MCPServerHandsOnLabs – nytt, komplett læreplanløp for databaseintegrering
- **Komplett læringsløp med 13 laboratorier**: La til et omfattende praktisk læreplanløp for å bygge produksjonsklare MCP-servere med PostgreSQL-databaseintegrering
  - **Implementering fra virkeligheten**: Brukstilfelle for Zava Retail-analyse som viser mønstre på virksomhetsnivå
  - **Strukturert læringsprogresjon**:
    - **Laboratorium 00–03: Grunnleggende** – Introduksjon, kjernearkitektur, sikkerhet og flerleietakerfunksjonalitet, miljøoppsett
    - **Laboratorium 04–06: Bygging av MCP-serveren** – Databasedesign og skjema, implementering av MCP-server, utvikling av verktøy  
    - **Laboratorium 07–09: Avanserte funksjoner** – Integrering av semantisk søk, testing og feilsøking, VS Code-integrering
    - **Laboratorium 10–12: Produksjon og beste praksis** – Distribusjonsstrategier, overvåking og observerbarhet, beste praksis og optimalisering
  - **Virksomhetsteknologier**: FastMCP-rammeverket, PostgreSQL med pgvector, Azure OpenAI-innbygginger, Azure Container Apps, Application Insights
  - **Avanserte funksjoner**: Sikkerhet på radnivå (RLS), semantisk søk, datatilgang for flere leietakere, vektorinnbygginger, sanntidsovervåking

#### Standardisering av terminologi – konvertering fra moduler til laboratorier
- **Omfattende dokumentasjonsoppdatering**: Oppdaterte systematisk alle README-filer i 11-MCPServerHandsOnLabs slik at de bruker terminologien «Laboratorium» i stedet for «Modul»
  - **Seksjonsoverskrifter**: Endret «Hva denne modulen dekker» til «Hva dette laboratoriet dekker» i alle 13 laboratoriene
  - **Innholdsbeskrivelser**: Endret «Denne modulen gir …» til «Dette laboratoriet gir …» gjennom hele dokumentasjonen
  - **Læringsmål**: Endret «Ved slutten av denne modulen …» til «Ved slutten av dette laboratoriet …» 
  - **Navigasjonslenker**: Endret alle referanser av typen «Modul XX:» til «Laboratorium XX:» i kryssreferanser og navigasjon
  - **Sporing av fullføring**: Endret «Etter at du har fullført denne modulen …» til «Etter at du har fullført dette laboratoriet …»
  - **Tekniske referanser bevart**: Beholdt referanser til Python-moduler i konfigurasjonsfiler (f.eks. `"module": "mcp_server.main"`)

#### Forbedring av studiehåndboken (study_guide.md)
- **Visuelt læreplankart**: La til en ny del kalt «11. Laboratorier for databaseintegrering» med en omfattende visualisering av laboratoriets struktur
- **Lagerstruktur**: Utvidet fra ti til elleve hoveddeler, med en detaljert beskrivelse av 11-MCPServerHandsOnLabs
- **Veiledning for læringsløpet**: Forbedret navigasjonsinstruksjonene slik at de dekker delene 00–11
- **Teknologidekning**: La til detaljer om integrering av FastMCP, PostgreSQL og Azure-tjenester
- **Læringsutbytte**: La vekt på utvikling av produksjonsklare servere, mønstre for databaseintegrering og sikkerhet på virksomhetsnivå

#### Forbedring av strukturen i hoved-README-filen
- **Terminologi basert på laboratorier**: Oppdaterte hovedfilen README.md i 11-MCPServerHandsOnLabs slik at den konsekvent bruker strukturen «Laboratorium»
- **Organisering av læringsløpet**: Tydelig progresjon fra grunnleggende konsepter via avansert implementering til produksjonsdistribusjon
- **Forankring i virkeligheten**: Vekt på praktisk læring med eksempler og teknologier på virksomhetsnivå

### Forbedringer av dokumentasjonskvalitet og konsistens
- **Vekt på praktisk læring**: Styrket den praktiske, laboratoriebaserte tilnærmingen gjennom hele dokumentasjonen
- **Fokus på mønstre for virksomheter**: Fremhevet produksjonsklare implementeringer og sikkerhetshensyn for virksomheter
- **Teknologiintegrering**: Omfattende dekning av moderne Azure-tjenester og mønstre for AI-integrering
- **Læringsprogresjon**: Tydelig, strukturert løp fra grunnleggende konsepter til produksjonsdistribusjon

## 26. september 2025

### Forbedring av casestudier – integrering med GitHub MCP Registry

#### Casestudier (09-CaseStudy/) – Fokus på utvikling av økosystemet
- **README.md**: Betydelig utvidelse med en omfattende casestudie av GitHub MCP Registry
  - **Casestudie av GitHub MCP Registry**: Ny, omfattende casestudie som undersøker lanseringen av GitHubs MCP Registry i september 2025
    - **Problemanalyse**: Detaljert gjennomgang av utfordringene med fragmentert oppdagelse og distribusjon av MCP-servere
    - **Løsningsarkitektur**: GitHubs sentraliserte registertilnærming med ettklikksinstallasjon i VS Code
    - **Forretningseffekt**: Målbare forbedringer i introduksjon av utviklere og produktivitet
    - **Strategisk verdi**: Fokus på modulær distribusjon av agenter og interoperabilitet på tvers av verktøy
    - **Utvikling av økosystemet**: Posisjonering som grunnleggende plattform for agentbasert integrering
  - **Forbedret struktur for casestudier**: Oppdaterte alle sju casestudiene med konsekvent formatering og omfattende beskrivelser
    - Azure AI Travel Agents: vekt på orkestrering av flere agenter
    - Azure DevOps-integrering: fokus på automatisering av arbeidsflyter
    - Henting av dokumentasjon i sanntid: implementering av Python-konsollklient
    - Interaktiv generator for studieplaner: samtalebasert webapp med Chainlit
    - In-Editor Documentation: VS Code and GitHub Copilot integration
    - Azure API Management: Enterprise API integration patterns
    - GitHub MCP Registry: Ecosystem development and community platform
  - **Omfattende konklusjon**: Omskrevet konklusjonsdel som fremhever sju casestudier på tvers av flere dimensjoner ved MCP-implementering
    - Enterprise-integrasjon, orkestrering av flere agenter, utviklerproduktivitet
    - Kategorisering av økosystemutvikling og pedagogiske applikasjoner
    - Forbedret innsikt i arkitekturmønstre, implementeringsstrategier og beste praksis
    - Vekt på MCP som en moden, produksjonsklar protokoll

#### Oppdateringer av studiehåndboken (study_guide.md)
- **Visuelt læreplankart**: Oppdatert tankekart for å inkludere GitHub MCP Registry i delen Casestudier
- **Beskrivelse av casestudier**: Utvidet fra generiske beskrivelser til detaljerte gjennomganger av sju omfattende casestudier
- **Repositorystruktur**: Oppdatert del 10 for å gjenspeile omfattende dekning av casestudier med spesifikke implementeringsdetaljer
- **Integrering av endringslogg**: Lagt til en oppføring datert 26. september 2025 som dokumenterer tilføyelsen av GitHub MCP Registry og forbedringene av casestudiene
- **Datooppdateringer**: Oppdatert tidsstempel i bunnteksten for å gjenspeile siste revisjon (26. september 2025)

### Forbedringer av dokumentasjonskvaliteten
- **Forbedret konsistens**: Standardisert formatering og struktur for casestudiene på tvers av alle sju eksemplene
- **Omfattende dekning**: Casestudiene dekker nå scenarioer innen enterprise, utviklerproduktivitet og økosystemutvikling
- **Strategisk posisjonering**: Større vekt på MCP som en grunnleggende plattform for utrulling av agentbaserte systemer
- **Ressursintegrering**: Oppdatert tilleggsressurser for å inkludere en lenke til GitHub MCP Registry

## 15. september 2025

### Utvidelse av avanserte emner – egendefinerte transporter og kontekstutvikling

#### Egendefinerte MCP-transporter (05-AdvancedTopics/mcp-transport/) – Ny veiledning for avansert implementering
- **README.md**: Komplett implementeringsveiledning for egendefinerte MCP-transportmekanismer
  - **Azure Event Grid-transport**: Omfattende implementering av serverløs, hendelsesdrevet transport
    - C#, TypeScript- og Python-eksempler med integrering av Azure Functions
    - Mønstre for hendelsesdrevet arkitektur for skalerbare MCP-løsninger
    - Webhook-mottakere og push-basert meldingshåndtering
  - **Azure Event Hubs-transport**: Transportimplementering for strømming med høy gjennomstrømming
    - Strømming i sanntid for scenarioer med lav forsinkelse
    - Partisjoneringsstrategier og håndtering av kontrollpunkter
    - Meldingsgruppering og ytelsesoptimalisering
  - **Integrasjonsmønstre for enterprise**: Produksjonsklare arkitektureksempler
    - Distribuert MCP-behandling på tvers av flere Azure Functions
    - Hybride transportarkitekturer som kombinerer flere transporttyper
    - Strategier for meldingsbestandighet, pålitelighet og feilhåndtering
  - **Sikkerhet og overvåking**: Integrering med Azure Key Vault og mønstre for observerbarhet
    - Autentisering med administrert identitet og tilgang med færrest mulige privilegier
    - Telemetri med Application Insights og ytelsesovervåking
    - Mønstre for kretsbrytere og feiltoleranse
  - **Testrammeverk**: Omfattende teststrategier for egendefinerte transporter
    - Enhetstesting med testdobler og rammeverk for mocking
    - Integrasjonstesting med Azure Test Containers
    - Hensyn ved ytelses- og belastningstesting

#### Kontekstutvikling (05-AdvancedTopics/mcp-contextengineering/) – Fremvoksende AI-fagfelt
- **README.md**: Omfattende utforskning av kontekstutvikling som et fremvoksende fagfelt
  - **Kjerneprinsipper**: Fullstendig kontekstdeling, bevissthet om handlingsbeslutninger og håndtering av kontekstvindu
  - **Tilpasning til MCP-protokollen**: Hvordan MCP-designet håndterer utfordringer innen kontekstutvikling
    - Begrensninger i kontekstvindu og strategier for gradvis innlasting
    - Fastsettelse av relevans og dynamisk innhenting av kontekst
    - Håndtering av multimodal kontekst og sikkerhetshensyn
  - **Implementeringstilnærminger**: Enkelttrådede arkitekturer kontra arkitekturer med flere agenter
    - Teknikker for oppdeling og prioritering av kontekst
    - Strategier for gradvis innlasting og komprimering av kontekst
    - Lagdelte konteksttilnærminger og optimalisering av innhenting
  - **Målingsrammeverk**: Fremvoksende måleverdier for evaluering av konteksteffektivitet
    - Hensyn knyttet til inndataeffektivitet, ytelse, kvalitet og brukeropplevelse
    - Eksperimentelle tilnærminger til kontekstoptimalisering
    - Metoder for feilanalyse og forbedring

#### Oppdateringer av navigasjonen i læreplanen (README.md)
- **Forbedret modulstruktur**: Oppdatert læreplantabell for å inkludere nye avanserte emner
  - La til kontekstutvikling (5.14) og egendefinert transport (5.15) oppføringer
  - Konsekvent formatering og navigasjonslenker på tvers av alle moduler
  - Oppdaterte beskrivelser slik at de gjenspeiler det gjeldende innholdsomfanget

### Forbedringer av katalogstrukturen
- **Standardisering av navngivning**: Endret navn fra «mcp transport» til «mcp-transport» for å samsvare med de andre mappene for avanserte emner
- **Innholdsorganisering**: Alle mappene i 05-AdvancedTopics følger nå et konsekvent navngivningsmønster (mcp-[topic])

### Forbedringer av dokumentasjonskvalitet
- **Samsvar med MCP-spesifikasjonen**: Alt nytt innhold viser til den gjeldende MCP-spesifikasjonen 2025-06-18
- **Eksempler på flere språk**: Omfattende kodeeksempler i C#, TypeScript og Python
- **Fokus på enterprise**: Produksjonsklare mønstre og integrering med Azure-skyen gjennom hele innholdet
- **Visuell dokumentasjon**: Mermaid-diagrammer for visualisering av arkitektur og flyt

## 18. august 2025

### Omfattende dokumentasjonsoppdatering – MCP 2025-06-18-standarder

#### Beste praksis for MCP-sikkerhet (02-Security/) – Fullstendig modernisering
- **MCP-SECURITY-BEST-PRACTICES-2025.md**: Fullstendig omskriving i samsvar med MCP-spesifikasjonen 2025-06-18
  - **Obligatoriske krav**: La til eksplisitte MUST/MUST NOT-krav fra den offisielle spesifikasjonen, med tydelige visuelle markører
  - **12 sentrale sikkerhetspraksiser**: Omstrukturert fra en liste med 15 punkter til omfattende sikkerhetsdomener
    - Tokensikkerhet og autentisering med integrering av ekstern identitetsleverandør
    - Øktadministrasjon og transportsikkerhet med kryptografiske krav
    - Beskyttelse mot AI-spesifikke trusler med integrering av Microsoft Prompt Shields
    - Tilgangskontroll og tillatelser med prinsippet om minste privilegium
    - Innholdssikkerhet og overvåking med integrering av Azure Content Safety
    - Sikkerhet i forsyningskjeden med omfattende verifisering av komponenter
    - OAuth-sikkerhet og forebygging av forvirret stedfortreder med PKCE-implementering
    - Hendelsesrespons og gjenoppretting med automatiserte funksjoner
    - Samsvar og styring med regulatorisk tilpasning
    - Avanserte sikkerhetskontroller med nulltillitsarkitektur
    - Integrering med Microsofts sikkerhetsøkosystem og omfattende løsninger
    - Kontinuerlig sikkerhetsutvikling med adaptive praksiser
  - **Microsofts sikkerhetsløsninger**: Forbedret veiledning for integrering av Prompt Shields, Azure Content Safety, Entra ID og GitHub Advanced Security
  - **Implementeringsressurser**: Omfattende ressurslenker kategorisert etter offisiell MCP-dokumentasjon, Microsofts sikkerhetsløsninger, sikkerhetsstandarder og implementeringsveiledninger

#### Avanserte sikkerhetskontroller (02-Security/) – Implementering for enterprise
- **MCP-SECURITY-CONTROLS-2025.md**: Fullstendig overhaling med et sikkerhetsrammeverk i enterprise-klassen
  - **9 omfattende sikkerhetsdomener**: Utvidet fra grunnleggende kontroller til et detaljert rammeverk for enterprise
    - Avansert autentisering og autorisering med integrering av Microsoft Entra ID
    - Tokensikkerhet og kontroller mot tokenvideresending med omfattende validering
    - Sikkerhetskontroller for økter med forebygging av kapring
    - AI-spesifikke sikkerhetskontroller for å forhindre prompt-injeksjon og verktøyforgiftning
    - Forebygging av angrep med forvirret stedfortreder og sikkerhet for OAuth-proxyer
    - Sikkerhet for verktøyutføring med sandkasse og isolering
    - Sikkerhetskontroller for forsyningskjeden med avhengighetsverifisering
    - Kontroller for overvåking og oppdagelse med SIEM-integrering
    - Hendelsesrespons og gjenoppretting med automatiserte funksjoner
  - **Implementeringseksempler**: La til detaljerte YAML-konfigurasjonsblokker og kodeeksempler
  - **Integrering med Microsoft-løsninger**: Omfattende dekning av Azure-sikkerhetstjenester, GitHub Advanced Security og administrasjon av bedriftsidentiteter

#### Sikkerhet for avanserte emner (05-AdvancedTopics/mcp-security/) – Produksjonsklar implementering
- **README.md**: Fullstendig omskriving for implementering av sikkerhet i enterprise
  - **Samsvar med gjeldende spesifikasjon**: Oppdatert til MCP-spesifikasjonen 2025-06-18 med obligatoriske sikkerhetskrav
  - **Forbedret autentisering**: Integrering med Microsoft Entra ID, med omfattende eksempler for .NET og Java Spring Security
  - **Integrering av AI-sikkerhet**: Implementering av Microsoft Prompt Shields og Azure Content Safety med detaljerte Python-eksempler
  - **Avansert trusselbekjempelse**: Omfattende implementeringseksempler for
    - Forebygging av angrep med forvirret stedfortreder ved hjelp av PKCE og validering av brukersamtykke
    - Forebygging av tokenvideresending med målgruppevalidering og sikker tokenadministrasjon
    - Forebygging av øktkapring med kryptografisk binding og atferdsanalyse
  - **Sikkerhetsintegrering for enterprise**: Overvåking med Azure Application Insights, pipelines for trusseloppdagelse og sikkerhet i forsyningskjeden
  - **Implementeringssjekkliste**: Tydelig skille mellom obligatoriske og anbefalte sikkerhetskontroller, med fordelene ved Microsofts sikkerhetsøkosystem

### Dokumentasjonskvalitet og standardtilpasning
- **Referanser til spesifikasjoner**: Oppdaterte alle referanser til den gjeldende MCP-spesifikasjonen 2025-06-18
- **Microsofts sikkerhetsøkosystem**: Forbedret veiledning for integrering gjennom all sikkerhetsdokumentasjon
- **Praktisk implementering**: La til detaljerte kodeeksempler i .NET, Java og Python med mønstre for enterprise
- **Organisering av ressurser**: Omfattende kategorisering av offisiell dokumentasjon, sikkerhetsstandarder og implementeringsveiledninger
- **Visuelle markører**: Tydelig merking av obligatoriske krav og anbefalt praksis


#### Grunnleggende konsepter (01-CoreConcepts/) – Fullstendig modernisering
- **Oppdatering av protokollversjon**: Oppdatert slik at den viser til den gjeldende MCP-spesifikasjonen 2025-06-18 med datobasert versjonering (formatet ÅÅÅÅ-MM-DD)
- **Forfining av arkitekturen**: Forbedrede beskrivelser av verter, klienter og servere for å gjenspeile gjeldende MCP-arkitekturmønstre
  - Verter er nå tydelig definert som AI-applikasjoner som koordinerer flere MCP-klienttilkoblinger
  - Klienter beskrives som protokollkoblinger som opprettholder én-til-én-forhold til servere
  - Serverbeskrivelser utvidet med scenarioer for lokal og ekstern distribusjon
- **Omstrukturering av primitiver**: Fullstendig overhaling av server- og klientprimitiver
  - Serverprimitiver: ressurser (datakilder), ledetekster (maler), verktøy (kjørbare funksjoner) med detaljerte forklaringer og eksempler
  - Klientprimitiver: sampling (LLM-fullføringer), forespørsel om informasjon (brukerinndata), logging (feilsøking/overvåking)
  - Oppdatert med gjeldende mønstre for oppdagelse (`*/list`), innhenting (`*/get`)og utføring (`*/call`) av metoder
- **Protokollarkitektur**: Introduserte en arkitekturmodell med to lag
  - Datalag: JSON-RPC 2.0-grunnlag med livssyklushåndtering og primitiver
  - Transportlag: STDIO (lokal) og Streamable HTTP med SSE (ekstern) transportmekanismer
- **Sikkerhetsrammeverk**: Omfattende sikkerhetsprinsipper, inkludert eksplisitt brukersamtykke, vern av personopplysninger, sikker verktøyutføring og sikkerhet på transportlaget
- **Kommunikasjonsmønstre**: Oppdaterte protokollmeldinger for å vise flyter for initialisering, oppdagelse, utføring og varsling
- **Kodeeksempler**: Oppdaterte flerspråklige eksempler (.NET, Java, Python, JavaScript) slik at de gjenspeiler gjeldende MCP SDK-mønstre

#### Sikkerhet (02-Security/) – Omfattende sikkerhetsoverhaling  
- **Samsvar med standarder**: Fullt samsvar med sikkerhetskravene i MCP-spesifikasjonen 2025-06-18
- **Utvikling av autentisering**: Dokumenterte utviklingen fra egendefinerte OAuth-servere til delegering via eksterne identitetsleverandører (Microsoft Entra ID)
- **AI-spesifikk trusselanalyse**: Utvidet dekning av moderne angrepsvektorer mot AI
  - Detaljerte scenarioer for prompt-injeksjonsangrep med eksempler fra virkeligheten
  - Mekanismer for verktøyforgiftning og angrepsmønstre av typen «rug pull»
  - Angrep med forgiftning av kontekstvindu og forvirring av modeller
- **Microsofts AI-sikkerhetsløsninger**: Omfattende dekning av Microsofts sikkerhetsøkosystem
  - AI Prompt Shields med avanserte teknikker for oppdagelse, fremheving og avgrensning
  - Mønstre for integrering av Azure Content Safety
  - GitHub Advanced Security for beskyttelse av forsyningskjeden
- **Avansert trusselbekjempelse**: Detaljerte sikkerhetskontroller for
  - øktkapring med MCP-spesifikke angrepsscenarioer og krav til kryptografiske økt-ID-er
  - problemer med forvirret stedfortreder i MCP-proxyscenarioer med eksplisitte samtykkekrav
  - sårbarheter ved tokenvideresending med obligatoriske valideringskontroller
- **Sikkerhet i forsyningskjeden**: Utvidet dekning av AI-forsyningskjeden, inkludert grunnmodeller, embedding-tjenester, kontekstleverandører og tredjeparts-API-er
- **Grunnleggende sikkerhet**: Forbedret integrering med sikkerhetsmønstre for enterprise, inkludert nulltillitsarkitektur og Microsofts sikkerhetsøkosystem
- **Organisering av ressurser**: Omfattende ressurslenker kategorisert etter type (Offisiell dokumentasjon, standarder, forskning, Microsoft-løsninger, implementeringsveiledninger)

### Forbedringer av dokumentasjonskvaliteten
- **Strukturerte læringsmål**: Forbedrede læringsmål med konkrete og handlingsrettede resultater 
- **Kryssreferanser**: La til lenker mellom relaterte emner innen sikkerhet og grunnleggende konsepter
- **Oppdatert informasjon**: Oppdaterte alle datoer og spesifikasjonslenker til gjeldende standarder
- **Implementeringsveiledning**: La til konkrete og handlingsrettede implementeringsretningslinjer gjennom begge delene

## 16. juli 2025

### Forbedringer av README og navigasjon
- Fullstendig redesignet navigasjonen i læreplanen i README.md
- Erstattet `<details>` -tagger med et mer tilgjengelig tabellbasert format
- Opprettet alternative layoutalternativer i den nye mappen «alternative_layouts»
- La til eksempler på kortbasert, fanebasert og trekkspillbasert navigasjon
- Oppdaterte repositorystruktur-delen slik at den omfatter alle de nyeste filene
- Forbedret delen «Slik bruker du denne læreplanen» med tydelige anbefalinger
- Oppdaterte lenkene til MCP-spesifikasjonen slik at de peker til riktige URL-er
- La til en del om kontekstutvikling (5.14) i læreplanstrukturen

### Oppdateringer av studiehåndboken
- Reviderte studiehåndboken fullstendig slik at den samsvarer med den gjeldende repositorystrukturen
- La til nye deler om MCP-klienter og -verktøy samt populære MCP-servere
- Oppdaterte det visuelle læreplankartet slik at det gjenspeiler alle emnene korrekt
- Forbedret beskrivelsene av avanserte emner slik at de dekker alle spesialiserte områder
- Oppdaterte delen Casestudier slik at den gjenspeiler de faktiske eksemplene
- La til denne omfattende endringsloggen

### Bidrag fra fellesskapet (06-CommunityContributions/)
- La til detaljert informasjon om MCP-servere for bildegenerering
- La til en omfattende del om bruk av Claude i VSCode
- La til instruksjoner for oppsett og bruk av Cline-terminalklienten
- Oppdaterte delen om MCP-klienter slik at den omfatter alle populære klientalternativer
- Forbedret bidragseksemplene med mer nøyaktige kodeeksempler

### Avanserte emner (05-AdvancedTopics/)
- Organiserte alle mappene for spesialiserte emner med konsekvent navngivning
- La til materiale og eksempler om kontekstutvikling
- La til dokumentasjon om integrering av Foundry-agenter
- Forbedret dokumentasjonen om sikkerhetsintegrering med Entra ID

## 11. juni 2025

### Første opprettelse
- Lanserte den første versjonen av MCP for Beginners-læreplanen
- Opprettet grunnstrukturen for alle de 10 hoveddelene
- Implementerte et visuelt oversiktskart over læreplanen for navigasjon
- La til innledende eksempelprosjekter i flere programmeringsspråk

### Kom i gang (03-GettingStarted/)
- Opprettet eksempler på den første serverimplementasjonen
- La til veiledning for klientutvikling
- Inkluderte instruksjoner for integrering av LLM-klienter
- La til dokumentasjon om VS Code-integrering
- Implementerte Server-Sent Events (SSE) servereksempler

### Kjernebegreper (01-CoreConcepts/)
- La til en detaljert forklaring av klient-server-arkitekturen
- Opprettet dokumentasjon om viktige protokollkomponenter
- Dokumenterte meldingsmønstre i MCP

## 23. mai 2025

### Lagringsstruktur
- Initialiserte repositoriet med en grunnleggende mappestruktur
- Opprettet README-filer for hver hoveddel
- Konfigurerte infrastrukturen for oversettelse
- La til bildefiler og diagrammer

### Dokumentasjon
- Opprettet en innledende README.md med en oversikt over læreplanen
- La til CODE_OF_CONDUCT.md og SECURITY.md
- Konfigurerte SUPPORT.md med veiledning for hvordan man får hjelp
- Opprettet en foreløpig struktur for studiehåndboken

## 15. april 2025

### Planlegging og rammeverk
- Innledende planlegging av MCP for Beginners-læreplanen
- Definerte læringsmål og målgruppe
- Skisserte læreplanens struktur med 10 deler
- Utviklet et konseptuelt rammeverk for eksempler og casestudier
- Opprettet innledende prototypeeksempler for sentrale konsepter

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->