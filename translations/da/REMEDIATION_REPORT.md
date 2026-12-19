<!-- markdownlint-configure-file { "MD013": { "tables": false } } -->

# Rapport om afhjælpning af MCP-pensum

## Konklusion og omfang

**Status opdateret 3. december 2026, baseret på `main` på
`5fea3b7f8d0919dd089a52c916daa0c89d44602c`.** De nedenfor beskrevne migrerings-PR'er
(#1277 til #1302) og PR'erne for begynderforløbet (#1318 til #1332) er
merget ind i `main`; ingen andre PR'er var åbne, da denne status blev kontrolleret. Førsteparts
eksempler retter sig mod MCP `2026-07-28`, med dokumentation for indbygget offlinekørsel af
omfangene nedenfor. Dette er **ikke en sikkerhedsgodkendelse eller certificering af alle
SDK'er, udrulninger, eksterne integrationer eller dokumentationsudsnit**.

Den oprindelige audit begyndte ved `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`. Den
samlede revision af kildevalideringen er
`a76d99d1aab0efa8b4cfeb7089c8808d2970fd81`. Dokumentationen nedenfor for hvert modul blev
registreret mod disse revisioner før merge og er **historisk**; den aktuelle
hostede dokumentation findes under [CI, opdateringsdækning og
reproduktion](#ci-update-coverage-and-reproduction). Denne rapport erstatter
påstandene om migreringsstatus i den daterede [historiske audit](AUDIT_REPORT.md); den
ændrer ikke resultaterne fra den oprindelige audit.

Modulerne **00 til 12** er dækket. Genererede `translations/` og
`translated_images/` blev hverken redigeret eller talt med som førstepartsprogrammer.
Rå, autentificerede sikkerhedseksporter, det komplette alarmregister, dokumentation for kildesikkerhed
og detaljerede kommandologfiler findes fortsat i begrænsede sessionsartefakter, ikke i
dette offentlige repository.

## Officielt grundlag

Officielle udgivelses-/specifikationskilder blev kontrolleret den 2.-3. december 2026. Den
fulde historik over specifikationsudgivelser indeholdt ingen nyere stabil revision eller
nyere RC. Den ældre `2026-07-28-RC` er ikke den endelige revision.

| Komponent                            | Observeret mål                                          | Officiel dokumentation                                                                          |
| ------------------------------------ | -------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| MCP                                  | `2026-07-28`, endelig                                      | [Specifikation][spec], [udgivelse][spec-release], [ændringslog][spec-changelog]                |
| Python SDK                           | `mcp==2.3.0`                                             | [Udgivelse][python-release]                                                                  |
| TypeScript SDK                       | Modulær klient/server/kerne `2.4.0`; Node-adapter `2.1.2` | [Udgivelse][typescript-release]                                                              |
| Ældre monolitisk TypeScript-pakke | `@modelcontextprotocol/sdk` udgivelse `1.32.2`             | [Udgivelse][legacy-typescript-release]; ikke et monolitisk SDK `2.4.0`                         |
| C# SDK                               | `ModelContextProtocol` `2.4.0`                           | [Udgivelse][csharp-release]                                                                  |
| Java SDK / Spring AI                 | `2.2.0` / `2.1.0`                                        | [Java][java-release], [Spring AI][spring-release]                                          |
| Rust SDK                             | `rmcp` `3.12.1`                                          | [Udgivelse][rust-release]                                                                    |
| Go                                   | Ikke relevant                                           | Ingen sporet Go-kildekode eller `go.mod` inden for omfanget                                                  |
| MCP Inspector                        | Officiel kildeudgivelse `2.17.0`                         | [Udgivelse][inspector-release]; kildekodekørsel, ikke en vellykket installation af npm-artefaktet |
| Sikkerhed / autorisation             | Revision `2026-07-28`                                    | [Sikkerhedsvejledning][security-spec], [autorisation][authorization-spec]                    |

Testede værktøjskæder var Node `26.14.0`, CPython `3.13.17`, .NET SDK `10.0.404` /
runtime `10.0.15`, Temurin `25.0.5.1+2`, Maven `3.9.16`, og Rust `1.100.1`.
Dette er **testede versioner**, ikke dokumentation for, at alle erklærede minimale runtime-versioner
virker. Værktøjer og miljøer var isoleret; ingen globale runtimes, legitimationsoplysninger,
sikkerhedsindstillinger eller certifikatvalidering blev ændret.

## Historisk øjebliksbillede af sikkerhedsalarmer og lokal relevans

> **Historisk øjebliksbillede, ikke aktuel alarmstatus.** Alt i dette afsnit
> blev indsamlet den 3. december 2026 cirka kl. 02.00-02.32 UTC, før
> migrerings-PR'erne blev merget. Den aktuelle alarmstatus er ikke blevet forespurgt igen for denne
> rapport og hævdes ikke her. De mergede ændringer dokumenterer ikke, at nogen
> GitHub-alarm er lukket. En autoriseret vedligeholder bør undersøge fanen Security
> og gentage de paginerede forespørgsler (se [resterende arbejde for operatøren
> opgaver](#documentation-and-remaining-operator-work)).

Den endelige paginerede API-indsamling den **3. december 2026, cirka kl. 02.00
UTC**, returnerede indledningsvis de samme **185 post-id'er** som den oprindelige
indsamling. Alle sider blev indsamlet. Vigtigt: endpointet, der blev forespurgt med
`state=open` inkluderede **én post, der allerede var markeret som rettet den 23. oktober**. En
uafhængig gentaget forespørgsel bekræftede denne uoverensstemmelse. Optælling af posternes faktiske
statusser gav **184 åbne alarmer**, ikke 185. Den historiske eksport er bevaret
uden stiltiende at slette den rettede post. En endelig forespørgsel kl. **02.32 UTC**
returnerede **182 åbne poster samt den allerede rettede post**. Direkte individuelle
API-opslag bekræftede, at de to øvrige kritiske poster, som var forældede i grundlaget, blev rettet
kl. 02.28 UTC. Ingen lukning tilskrives migrerings-PR'erne, som stadig ikke var
merget på det tidspunkt.

| Alvorlighed  | Tidligere åbne | Endeligt åbne | Nye, lokalt uden for det oprindelige interval | Forældede i grundlaget, rettet under auditten | Stadig inden for det oprindelige interval lokalt |
| --------- | -----------: | ---------: | -----------------------------------: | --------------------------------: | ------------------------------: |
| Kritisk  |           21 |         19 |                                   19 |                                 2 |                               0 |
| Høj      |           45 |         45 |                                   45 |                                 0 |                               0 |
| Mellem    |           96 |         96 |                                   96 |                                 0 |                               0 |
| Lav       |           22 |         22 |                                   22 |                                 0 |                               0 |
| **I alt** |      **184** |    **182** |                              **182** |                             **2** |                           **0** |

Dette er **antal alarmforekomster**, ikke unikke sikkerhedsråd eller dokumenterede udnyttelses-
veje. Afstemningen sammenlignede hvert sikkerhedsråds angivne interval med de oprindelige
og de committede integrations-lockfiler:

- **75** forekomster havde pakker uden for deres oprindelige intervaller.
- **98** forekomster havde pakker, som manglede i de regenererede afhængighedstræer.
- **9** forekomster vedrører fjernede, forældede manifester for bundtede afhængigheder.
- **2 poster, der oprindeligt var åbne,** var allerede afklaret i grundlaget og blev
  markeret som rettet af GitHub under øjebliksbilledet.
- **1 yderligere rettet post** var også allerede afklaret i grundlaget.

Fravær er ikke et testresultat: dokumentation for erstatningsprogrammer registreres
separat. En lokal sammenligning af intervaller er ikke en ny scanning af alle sikkerhedsråd, en alarm
afvist eller en lukning hos GitHub. Antallene i push-bannere stemte overens med de respektive
faktiske åbne statusser, ikke antallet af rækker, der blev returneret uden filtrering.

| Kilde eller indstilling                  | Observeret resultat ((øjebliksbillede))                   | Resterende handling                                                                          |
| ---------------------------------- | -------------------------------------------- | ----------------------------------------------------------------------------------------- |
| Åbne Dependabot- / afviste        | `182` / `0`; én ekstra rettet post blev returneret | Gentag den paginerede forespørgsel, og kontrollér statusserne nu, hvor PR'erne er merget                  |
| Åbne Code-scanning-alarmer          | `0`                                          | Udled ikke fuld scannersammensætning af en tom liste                            |
| Repository-sikkerhedsråd              | `0`                                          | Ikke bevis for, at der ikke findes uoplyste fejl                                               |
| Secret-scanning-alarmer             | **UVERIFICERET**, HTTP `404`                   | Administrator skal skelne mellem manglende adgang og deaktiveret scanning                  |
| Åbne PR'er oprettet af Dependabot       | `0`                                          | Afhjælpnings-PR'erne blev udarbejdet manuelt, ikke af en bot                                   |
| CodeQL-konfiguration for standardopsætning | **UVERIFICERET**, HTTP `403`                   | Administrator skal kontrollere de effektive indstillinger                                             |
| Sikkerhedsopdateringer / alarmindstillinger | **UVERIFICERET**, HTTP `404`                   | Ingen indstillinger blev ændret                                                                  |
| Privat indberetning                  | API'et returnerede `enabled: false`                | Følg [SECURITY.md](SECURITY.md) og MSRC; aktivér ikke et alternativ uden godkendelse |

Det private **alarmregister med 185 rækker** bevarer alle 182 poster, der var åbne på
tidspunktet for øjebliksbilledet, samt de tre poster, der var forældede i grundlaget og rettet. Det indeholder kilde-/ID,
GHSA/CVE, CVSS, pakke-/økosystem, manifest- og grundlagslinjer, eksempel, berørt
interval, første rettede version, afhængighedsrelation, bot-PR-status, alder i UTC,
grundlags-/og aktuelle versioner, GitHub-status, rettelsesgruppe og disposition. Manglende API-
data er udtrykkeligt angivet som **UVERIFICERET**. De tre poster, der var forældede i grundlaget, tilskrives ikke
disse ændringer og blev ikke afvist. Ingen aktuel lukning tilskrives
dette arbejde.

### Grupper for afhjælpning af afhængigheder

Alle otte PR'er nedenfor blev merget ind i `main` den 3. december 2026.

| Omfang                     | Nyligt håndterede oprindelige forekomster | Sikkerheds-PR     | Aktuel migrering |
| ------------------------- | ---------------------------------: | --------------- | ----------------- |
| Modul 02                 |                                 14 | [#1278][pr1278] | [#1284][pr1284]   |
| Modul 03, inklusive Rust |                                156 | [#1279][pr1279] | [#1289][pr1289]   |
| Modul 04                 |                                  3 | [#1282][pr1282] | [#1301][pr1301]   |
| Modul 10                 |                                  9 | [#1277][pr1277] | [#1290][pr1290]   |

Modul 04's fuldstændige migrering (#1301) erstatter den minimale ældre afhængigheds-
opdatering (#1282); begge blev merget. Antallene for forekomster er afstemningen mod de oprindelige intervaller
registreret i øjebliksbilledet ovenfor, ikke et aktuelt alarmantal.

## Sporing af migrering og indbygget kørsel

Alle PR'er i denne tabel er merget ind i `main` (den 3. december 2026). Den lokale
dokumentation blev registreret på kilden før merge for hver PR, ikke på `main`; den senere
hostede kørsel den `main` beskrives under [CI, opdateringsdækning og
reproduktion](#ci-update-coverage-and-reproduction). **BESTÅET** betyder, at den navngivne
lokale kontrol bestod på den registrerede kilde. Providermocks afprøver SDK-
integration uden at dokumentere liveadgang til udbyderen. Delte testserier og overlappende
indbyggede/Inspector-kontroller må ikke lægges sammen som uafhængige applikations-
antal.

| Modul | Handling og dokumentation                                                                                                                                                                                                                   | Merget PR       | Udtrykkelig begrænsning                                                                                                             |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| 00     | Rettet vært/klient/modelroller, discovery, MRTR, federation og påstande om datastyring; fire lokale referencer og afgrænset Markdown-lint bestod                                                                                           | [#1293][pr1293] | Tre diagrammer gennemgået i kilden, ikke gengivet                                                                                  |
| 01     | Erstattede opdigtede/forældede API'er for fire sprog; C#/Java-kompilering, Python/JS-indlæsning/syntakskontrol bestod; 36 afgrænsede udvekslinger over faktisk wire; endelige JSON-skemaer kontrolleret                                                                                | [#1302][pr1302] | Indlejrede eksempler testet separat; fuld upstream-konformitet ikke certificeret                                                    |
| 02     | Aktuelle OAuth-/sikkerhedslæringer og beskyttet eksempel med officielt SDK; ren npm-installation/build, 21 tests, separat beskyttet Inspector/liste med to kald                                                                                      | [#1284][pr1284] | Browser/udbyder/CIMD/cloudintegration og endelig opdatering af sikkerhedsråd forbliver uverificeret                                          |
| 03     | Alle 14 npm-rødder gendannet; 13 builds plus JS-syntaks, seks fokuserede testserier og 14 centrale protokolkontroller; syv .NET-builds/delt smoke-test; seks Java-rødder/19 tests; seks indbyggede Rust-grupper; 46 Python-kontroller                              | [#1289][pr1289] | Én timeout ved opstart af et Python-underprogram; uændret fuld genkørsel bestod; live-modellers/identitet/editor/udrulning uverificeret |
| 04     | JS/TS fire reelle protokoltests; Python-/paginering med fem tests og begge dokumenterede klienter; selvstændig .NET- og Aspire-administreret HTTP-smoketest; tre Java-tests og ren verify; otte Inspector-handlinger                                | [#1301][pr1301] | Fuldførelsesdata er udtrykkeligt simulerede; cloududrulning og endelig opdatering af npm-audit er uverificeret                              |
| 05     | Erstattede ældre bagkanaler med udtrykkelige aktuelle flows, kald styret af udbyderen og eksekverbare eksempler; 31 Python-kontroller, fire Java-tests, offlinekontroller af notebook og fem Inspector-handlinger                                      | [#1285][pr1285] | Live Azure/Foundry/search/brokere/kvalitet og NVD-scanning uverificeret                                                             |
| 06     | Erstattede opdigtede standardbiblioteks-/bidrags-API'er med en afgrænset CSV-server med faktisk funktionalitet; seks tests, dokumenteret klient og Inspector-liste/filterkald bestået                                                                                   | [#1296][pr1296] | Ingen URL-/filadgang; publicering og andre platforme uverificeret                                                                 |
| 07     | Erstattede ikke-understøttede API'er/statistik/overensstemmelsesudsagn med tre syntetiske, kildebaserede scenarier; ni tests, klient- og Inspector-liste/bestået decimal-tabs-kald                                                                  | [#1298][pr1298] | Ingen klinisk validitet eller live-EHR/finansiel/udbyderpåstand; understøttelse af eksterne serverrevisioner ikke verificeret                          |
| 08     | Erstattede ufuldstændig pseudokode med aktuel dokumentopslagning og klientworkflow; syv nye tests, seks bevarede SQLite-sidecar-tests og Inspector-liste/bestået opslagkald                                                               | [#1297][pr1297] | Sidecar er en almindelig Python-hjælper, ikke et MCP-endpoint                                                                     |
| 09     | Fjernede Chainlit/Semantic Kernel `mcp<2` blokering; aktuelt lokalt stdio/HTTP-standard og afgrænset studieplan-CLI; 11 unittest-kontroller, kompilering og dokumenterede kommandoer består                                                           | [#1286][pr1286] | Det offentlige Learn-endpoint afviste moderne discovery; valgfri eksplicit ældre interoperabilitet er adskilt                        |
| 10     | Samlede aktuelle SDK-labs og fjernede forældede medfølgende Inspector-træer; 17 tests i hashlåste pip- og frosne uv-miljøer; faktiske lyttere, Chromium, midlertidigt Git og registrering af editorstart; CLI- og faktisk Inspector-GUI-dokumentation | [#1290][pr1290] | Live-inferens, godkendt Toolkit/Copilot-UI, ekstern klon og faktisk editor-GUI ikke verificeret                             |
| 11     | Tilføjede én kanonisk database/RAG-app til de 13 lektioner; 39 tests består, én live-database-test sprunget over; regressionstest af faktisk discovery og Inspector-værktøjskontroller                                                                                 | [#1283][pr1283] | Live PostgreSQL/RLS, identitet, embeddings, udrulning og belastning ikke verificeret                                                     |
| 12     | Rettede opsætning af værktøjer og kompatibilitet/sikkerhedsgrænser; lokale og eksterne destinationer består; eksisterende lommeregner- og rå moderne kontroller består                                                                                   | [#1288][pr1288] | Aktuel app-UI/OAuth/cloud-trin ikke udført                                                                                 |

Den begrænsede aktuelle opgørelse supplerer de oprindelige 77 kandidatrodmapper
med nyligt tilføjede delte suiter og erstatningseksempler. Den registrerer
deklarerede afhængigheder separat fra testede kørselsmiljøer og observeret wire-
adfærd. Dokumentationslektioner, samlede rodmapper, notesbøger, hjælpere, klienter og
fjernede startpakker rapporteres ikke som selvstændigt kørende servere.
Aktuelle SDK-deklarationer og låsefiler bevares for reproducerbarhed i forhold til
den registrerede native dokumentation, ikke som permanente kompatibilitetsgarantier. Den
gamle `mcp<2` begrænsning for standarden i modul 09 blev fjernet. Ingen bevaret deklaration
forhindrer en rettelse af de oprindelige advarselsintervaller; den konklusion erstatter ikke
blokerede nye rådgivningsscanninger. Den private oversigt over pin-beslutninger
skelner mellem faktiske SDK-deklarationer og brede søgeresultater på projektnavne eller
egenskaber.

## Ændringer af protokol og sikkerhedsvejledning

| Krav             | Implementeret eller afprøvet                                                                                                             | Begrænsning                                                                                                       |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------- |
| Tilstandsløs kerne          | Faktisk discovery; anmodning `_meta`, serveridentitet, komplette resultater; intet ældre håndtryk/sessionsheader i testede moderne forløb        | Ikke en udtømmende overensstemmelsestest af upstream-SDK'et                                                            |
| Transport               | Native stdio- og Streamable HTTP-klienter/servere; moderne HTTP-routing/resultatkontroller                                                  | Produktionsproxy, browser, udrulning og oprindelsespolitikker kræver miljøspecifik validering              |
| MRTR                    | Faktisk klientejet inputopløsning/udbyderintegration, typede svar og beskyttet tilstand i relevante eksempler                 | Integritet er ikke engangsforbrug eller idempotens af effekter; en nøjagtig autoriseret gentagelse kan gentage en effekt |
| Discovery-dokumentation      | Python-klienter sender eksplicit discovery, validerer `DiscoverResult`, og tager derefter dette i brug                                                   | Tvangstilstand `discover()` alene kan returnere syntetiske cachelagrede data og er ikke dokumentation for wire-adfærd                       |
| Resultat/cacheadfærd   | Rå kontroller dækker `resultType`, cachefelter, serveridentitet, deterministisk listevisning og ugyldige/manglende input i navngivne suiter       | Inspektor-normalisering er ikke dokumentation for hvert råt felt                                                 |
| Sideinddeling              | Uforanderligt katalog med 12 ressourcer, sider med fire elementer, markørvalidering, læsbare poster og fejl for forældede/ugyldige markører                  | Ingen påstand om snapshot-semantik for flere produktionsskrivere                                                      |
| Udfasede funktioner     | Sampling/Roots/Logningsforskelle, aktuelle erstatninger, tilmeldinger efter tilvalg/fremskridt og mærkning af Tasks-udvidelse                | Ingen påstand om, at alle valgfrie udvidelser blev udrullet eller afprøvet                                            |
| OAuth og autorisation | Ressourceserver kontra klient/udbyderansvar, målgruppe/udsteder/omfangskontroller, ingen videregivelse af token, CIMD/PKCE/SSRF-vejledning | Interaktiv udstederintegration og kontroller til flere produktionslejere ikke verificeret                              |
| Tillid og sideeffekter  | Autorisation bundet til kaldende part, afgrænset input, mindst mulige privilegier, ikke-betroet værktøjsindhold og vejledning om afstemning                      | Ingen generel påstand om, at handles, annoteringer eller indholdsfiltre håndhæver autorisation                         |

En søgning efter forældede mønstre i sporede kilder gav **19** forekomster, der blev klassificeret i stedet for
at blive fjernet ukritisk: fire gyldige kald til C# stdio-builder, seks påstande om, at
sessionsheadere mangler, én indlejret MRTR-påstand om samplingmetoden, én initialisering af RSA
nøgleopretter og syv anvendelser/tests af SDK'ets `ClientSession`
klasse. Disse fastslår ikke ældre wire-adfærd. Historiske sammenligninger,
eksplicitte eksterne kompatibilitetstilstande, CLI-aliaser og forklaringer af udfasede funktioner
er fortsat bevidst mærket.

En fokuseret, uafhængig statisk gennemgang af ændrede tillidsgrænser i produktionen
rapporterede **ingen nye sårbarheder med høj sikkerhed i kilderne inden for det gennemgåede
omfang**. Det var ikke en vurdering af hele grundlaget, køretid, afhængigheder, udrulning eller formel
sikkerhed. Begrænset dokumentation fastholder begrænsninger ved SDK'ets randtilfælde; ingen
følsom konstatering blev offentliggjort som en offentlig sikkerhedsadvisering.

## Scannerdokumentation og mangler

| Kontrol                           | Aktuel dokumentation                                                                                                              | Forbehold                                                                                                |
| ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Oprindelige GitHub-advarselsintervaller    | Alle 185 oprindelige ID'er afstemt ved øjebliksbilledet fra 3. dec.: 182 åbne og tre forældede, rettet i grundlaget; 182 nyligt ryddet lokalt       | Historisk, ikke aktuel advarselsstatus; ikke dækning af nye adviseringer eller lukninger live tilskrevet dette arbejde         |
| npm-audits                      | Flere afgrænsede audits bestod; flere endelige opdateringer returnerede HTTP `429`; TLS-fejl ved direkte endpoint bevaret            | **IKKE VERIFICERET** hvor fejlede; tidligere sikkerhedsgrafer alene er ikke auditresultater for moderne migrering             |
| NuGet                           | Tolv projektscanninger rapporterede ingen kendte sårbarheder i kontrollerne af kompilerede ejere                                           | Ikke bevis for al applikationssikkerhed                                                                        |
| Cargo                           | Seks native audits bestod efter afhjælpning; informative vedligeholdelsesadvarsler bevaret                                       | Advarselsmatch og antal GitHub-advarselsinstanser er forskellige måleenheder                                     |
| Java dependency-check           | NVD-database/API-adgang ufuldstændig                                                                                            | **IKKE VERIFICERET**, ikke en ren scanning                                                                             |
| Python                          | Tidligere native auditdokumentation bevaret; nye fastlåste miljøer gendannes og består `pip check`                                  | Afhængighedskonsistens er ikke sårbarhedsscanning; tidligere resultater certificerer ikke alle endelige miljøer |
| Valgfri kildebuild af Inspector | Modul 10's eksplicitte tilsidesættelser: audits af root, web og launcher returnerede nul; opdatering af separat CLI-undermodul fejlede `429`/TLS | Kildeudgivelse, npm-publicering, CLI, GUI og audit af hele træet er separate påstande                           |
| CodeQL                          | PR-kontroller for modul 03 bestod fem sproganalyser; [`main` kørslen ved `5fea3b7`][main-codeql] bestod alle seks (tilføjer Actions)   | Observerede kørsler beviser ikke konfigurationen for hele repositoriet; indstillinger for standardopsætning er **IKKE VERIFICERET**       |
| Hemmeligheder                         | Endelig redigeret scanning af arbejdstræet fandt én uændret, udløbet lab-JWT; ingen bekræftet aktiv legitimationsoplysning; API utilgængelig         | Ikke en kontrol af gyldigheden af aktive legitimationsoplysninger eller en fuldstændig historikscanning; ingen rotation eller omskrivning af historik                      |

Inspector CLI-kontroller brugte den officielle kildekode-commit
`2069a1a4d8c777360621f4c90c04017012bd5fae`. Versions `2.17.0` kørsel blev
fastslået ud fra denne kildekode. Overensstemmelse med npm-publicering var fortsat utilgængelig.
Modul 10 dokumenterer snævre, reproducerbare tilsidesættelser af valgfrie værktøjer og separat
GUI-dokumentation; disse resultater certificerer ikke det uberørte CLI-træ, der bruges andre steder.

## CI, opdateringsdækning og reproduktion

[PR #1281][pr1281] tilføjede native validering filtreret efter sti, manifestopdagelse,
afhængighedskanter for delte suiter og Dependabot-dækning. Den er flettet ind i
`main`.

### Aktuel hostet dokumentation den `main`

Ved `main` commit `5fea3b7f8d0919dd089a52c916daa0c89d44602c`, som omfatter alle
migrerings- og begynderrejse-PR'er:

- Kørslen for [eksempelvalidering][main-ci] (push-hændelse; [workflow-
  definition](.github/workflows/samples-ci.yml)) **lykkedes: 29 af 29 jobs
  bestod**. Disse omfatter udvælgelsesjobbet plus **28 native kørselsenheder**
  (6 Cargo, 8 Maven, 3 npm, 2 NuGet og 9 pip). Ingen blev sprunget over.
- Kørslen for [CodeQL][main-codeql] bestod alle **seks** analysejobs: Rust,
  Actions, Python, JavaScript/TypeScript, Java/Kotlin og C#. GitHub rapporterede
  dens hændelse som `dynamic`; den effektive standardopsætningskonfiguration er fortsat
  **IKKE VERIFICERET** (se [tabellen med indstillinger](#historical-security-alert-snapshot-and-local-applicability)).
- En lokal genkørsel ved samme commit bestod **50** infrastrukturregressioner
  (det tidligere øjebliksbillede nedenfor registrerede 49). Den fulde udvælgelsesrapport
  opdagede igen **71** økosystem-/mappeposter, der dækker **99** sporede
  manifest- og låsefiler, **28** eksekverbare enheder og **43** medlemmer dækket
  af en delt suite.

De senere begynderrejse-PR'er er for det meste dokumentation, men fire af dem
(#1323, #1325, #1329 og #1332) ændrede også notesbøger, kode eller tests, og
PR #1332 ændrede eksempelregistret. Disse ændringer er nyere end modulets
sporingsdokumentation fra før sammenfletningen; den vellykkede hostede kørsel den `main` dækker dem.
Denne kørsel fastslår ikke liveadgang til udbydere, grafiske værktøjer eller
hjælpemidlers adfærd, privatliv for Windows-tokenfiler eller alle indlejrede
dokumentationseksempler.
Modul 00, 01 og 12 har ingen hostet kørselsenhed; deres dokumentation er de
tidligere lokale kontroller og inline-kontroller anført ovenfor, ikke den hostede matrix.

### Historisk dokumentation fra før sammenfletningen

Ved det tidligere integrerede kildesnapshot (`a76d99d1…`):

- **77** beholder de oprindelige auditkandidater deres eksplicitte klassifikationer.
- **71** opdagede poster i økosystem-/mapper dækker **99** sporede manifest-
  og låsefiler.
- **28** native kørselsenheder dækker sig selv og **43** medlemmer af
  delte suiter; ingen af disse 71 poster er udeladt uden videre.
- **49** infrastrukturregressioner bestod, herunder faktisk dækning af Dependabot-YAML
  selvstændig klient-/sideinddeling/hjælper-routing og sporede løsnings-
  stier.
- Den gendannede statiske opgørelse fandt **72** afhængighedsdeklarationer og
  fortolkede **96** Python-filer. Syntaksfortolkning er ikke programkørsel.

Antallene bruger forskellige, eksplicitte nævnere. En delt suite gentages ikke
for hvert produktionsprojekt. Inline Markdown-eksempler køres ikke alle af
workflowet; modul 01's separate dokumentation på fire sprog må ikke
fremstilles som dækning i den hostede matrix.

Præcise argumentlister til installation/build/og test for hver enhed vedligeholdes i
[eksempelregistret](../../.github/samples.json) og forklares i
[runner-dokumentationen](.github/scripts/README.md). Manglende kommandoer, afslutninger med statuskode forskellig fra nul
og tom testopdagelse medfører fejl frem for at blive sprunget over.

```powershell
python -m unittest discover -s .github/scripts -p "test_*.py" -v
python .github/scripts/samples_ci.py --full --report sample-selection.json
python .github/scripts/samples_ci.py --run 03-GettingStarted/tests/python
```

Kommandoen ovenfor opretter en lokal udvælgelsesrapport; indsend ikke genererede logfiler
eller godkendte eksporter. Python-syntakskompilering er ikke et pakke-build,
og en vellykket vælger er ikke en vellykket applikationsmatrix.

Den [første integrationskørsel][initial-ci] fejlede på grund af en forkert løsningssti for modul 04
og manglende tidligere modul 08-/10-manifester. Sidstnævnte blev leveret af
deres migreringer. En anden kørsel bekræftede fejlen i løsningsstien. Den blev
rettet i PR #1281 med en regressionstest, der fejler før rettelsen. Den
anden kørsel bestod sine øvrige 28 jobs, herunder modul 08-/10-erstatninger.
Den [rettede kørsel med samlet kildekode][final-ci] validerede revisionen fra før sammenfletningen
`a76d99d1…`: **BESTÅET, 29 af 29 jobs bestod**. Disse omfattede discovery-
og infrastrukturjobbet samt alle **28 native kørselsenheder**. Intet job var
afventende, annulleret, fejlet eller sprunget over, da det endelige resultat blev aflæst. Dokumenterede
udeladelser af testtilfælde, såsom live-databasetilfældet, gælder stadig; vellykkede jobs
fastslår ikke live-integrationsdækning eller hvert indlejret dokumentationseksempel.

### Integrationshistorik

Modul-PR'erne blev forberedt som native stakke og uafhængige PR'er og derefter flettet
ind i `main` den 3. december 2026. Den tidligere rækkefølge for gennemgang bevares som
reference:

- Native stak **1287**: [#1278][pr1278] derefter [#1284][pr1284].
- Native stak **1299**: [#1279][pr1279], [#1289][pr1289], derefter [#1301][pr1301];
  Modul 04's .NET-suite bruger modul 03's hjælper.
- Native stak **1300**: [#1277][pr1277] derefter [#1290][pr1290].
- De resterende modul-PR'er var uafhængige. Opdateringer af historiske dokumenter i rodmappen
  findes i [#1280][pr1280]; denne rapport og CI-infrastrukturen findes i
  [#1281][pr1281].

Stakgrundlag/rækkefølge/head/køkontroller blev tjekket før registrering, og nøjagtige
efterbetingelser blev verificeret bagefter. Stakregistrering **sammenflettede ikke** i sig selv
PR'er, aktiverede automatisk sammenfletning, afviste advarsler, rebaserede andre ejeres grene eller ændrede
indstillinger. De efterfølgende sammenfletninger er registreret i PR-historikken.

## Dokumentation og resterende operatørarbejde

De oprindeligt bekræftede manglende lokale referencer og forældede destinationer blev
repareret eller fjernet via de tilhørende modul-PR'er. Erstatningslinks blev
kontrolleret, ikke gættet. Adgangsbegrænsede/betingede destinationer er fortsat
udtrykkeligt ubekræftede. Dokumentation fra afgrænset linting er ikke en påstand om, at hele repositoryet er fejlfrit
: bevarede formateringsproblemer, især lange linjer i modulerne 01/02/04 og
noget avanceret materiale, er oplyst i de enkelte PR'er. En komplet
gennemgang af Markdown-links før sammenfletning fandt **818 lokale referencer** i **174
dokumenter**. Af **449 eksterne mål**, **441** gav 441 et vellykket resultat; otte er fortsat
ubekræftede på grund af afviste/betingede svar, netværkstimeouts eller to
GitHub-sider med social navigation, der returnerede anonym HTTP 404. Ankre, rå HTML,
runtime-URL'er og adfærd i UI efter login blev ikke certificeret. En separat, kun lokal
gennemgang af de engelske dokumenter ved denne opdatering (uden for `translations/` og
`translated_images/`) fandt **1.520 lokale filreferencer** i **175 dokumenter**
og intet reelt manglende mål; det ene markerede element er en falsk positiv fra en kodeblok
i `03-GettingStarted/10-advanced/README.md`. Den brugte en anden
optællingsmetode end de historiske tal ovenfor, så de to sæt kan ikke
sammenlignes, og eksterne links blev ikke kontrolleret igen; de er fortsat **UBEKRÆFTEDE**
for den sammenflettede tilstand.

Hver ændret engelsk Markdown-kilde skal oversættes igen efter gennemgang. Hvert
modul og hver PR for begynderruten angiver de præcise kildestier; den begrænsede
endelige `retranslation-paths.json` indeholder samlet oversigt over migrerings-PR'erne. Denne
opdatering ændrer også `README.md`, `changelog.md` og `REMEDIATION_REPORT.md`.
Redigér ikke genererede oversættelser manuelt. Ved `main` commit `5fea3b7`var ingen commit
blevet foretaget `translations/` siden 2. december 2026, så de oversatte kopier er bagefter
de sammenflettede engelske ændringer. Kun `samples-ci.yml` er registreret under
`.github/workflows/`; den oversættelsesarbejdsgang, der `AGENTS.md` henviser til
findes ikke i denne checkout. Vedligeholderne skal bekræfte den vedligeholdte
Co-op Translator-proces i stedet for at antage, at genereringen blev kørt.

De resterende handlinger kræver en autoriseret vedligeholder eller et godkendt miljø:

1. Nu hvor PR'erne er sammenflettet, skal alle sideinddelte alarmeksporter og nye
   native rådgivningsscanninger køres igen og sammenlignes med det historiske øjebliksbillede ovenfor.
   Betragt ikke sammenflettede rettelser som lukkede alarmer. Afstem de tre
   forældede baseline-poster, før noget afvises.
2. Bekræft hemmelighedsscanning, push-beskyttelse, indstillinger for sikkerhedsopdateringer og
   den effektive CodeQL-dækning. Følg MSRC ved følsom rapportering.
3. Gennemfør livekontroller af issuer/PKCE/CIMD, database/RLS, model, cloud/proxy, UI og
   implementering med godkendte ressourcer og legitimationsoplysninger. Betragt ikke mocks
   eller loopback-fixtures som disse integrationer.
4. Undersøg begrænsninger i upstream-SDK'er og blokeret dokumentation fra scannere, og verificér den
   fulde konformitetstestpakke, før der fremsættes en påstand om fuld konformitet.
5. Generér oversættelserne igen via den vedligeholdte proces, og bekræft, at den
   blev kørt, da de sammenflettede engelske ændringer endnu ikke er afspejlet.

**Kort sagt:** er migreringsændringerne og ændringerne for begynderruten sammenflettet i
`main`. Ved `5fea3b7`var den hostede Sample-validering (29 af 29 jobs) og CodeQL
(seks ud af seks analyser) kørsler vellykkede; førstepartsundervisningseksemplerne har aktuelle
fungerende offlinealternativer, og de resterende mangler er dokumenteret. Den aktuelle
tilstand på fanen Security er ikke blevet kontrolleret igen til denne rapport: de 182 åbne alarmer
i det historiske øjebliksbillede er fra før sammenfletningerne og udgør ikke et aktuelt antal.
Fuld certificering af implementering, scanning og protokoller er **ikke fastslået**.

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
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->