# MCP 2026-07-28-migrationsoversigt

Denne lektion retter sig mod [MCP-specifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Dato for oversigten:** 2026-12-04.
**Baseline:** `752147d06c4577ba597d187625e29159ffa7b783`.
**Status:** oversigt med migrationsresultater for lag 1, fjernelse for lag 2 og eksempler for lag 3;
ikke et certifikat for fuldførelse af hele repositoryet.
Resultater for lag 1 (migration) er registreret i
[Resultater for lag 1](#layer-1-outcomes-migration-pr). Faktiske sletninger er registreret
i [fjernelsesregistret](#removal-ledger) og
[Resultater for lag 2](#layer-2-outcomes-removal-pr). Nye eksempler, der kan køres, og
resterende mangler er registreret i [Resultater for lag 3](#layer-3-outcomes-feature-pr).

## Omfang og metode

Før nogen filer i repositoryet blev redigeret, blev alle 13.887 sporede stier opregnet.
Der blev søgt i tekstfiler, herunder alle sporede oversættelser, efter de ønskede
mønstre for version, livscyklus, Roots, Sampling, Logging, transport, Tasks og status
for fremdrift. Afhængighedsmanifester blev opgjort uafhængigt af søgeordstræffene.
Oversigten fandt 77 manifester, 160 engelske lektioner/eksempel-README-filer eller modul
Markdown-poster, 156 engelske filer med gamle eller nye protokoltermer og
2.896 matchende oversatte filer i 55 sprogmapper.
Det er filantal, ikke antal defekte eksempler.

Søgningerne omfattede `2025-11-25`, `protocolVersion`, `MCP-Protocol-Version`,
`initialize`, `notifications/initialized`, `Mcp-Session-Id`, sessionslagre,
sticky routing, `roots/list`, `list_roots`, `listRoots`, roots-callbacks/ændrings
notifikationer, `sampling/createMessage`, `create_message`, `createMessage`,
`sampling_callback`, `logging/setLevel`, `set_logging_level`,
`ctx.log/debug/info/warning/error`, `send_log_message`, `notifications/message`,
`ping`, `send_ping`, ressourceabonnementer, `Last-Event-ID`, `tasks/result`,
`tasks/list`, `-32002`og fremdrift fra klient til server.
Udvidelsessættet omfattede også notebooks, scripts, manifester og låsefiler.

De fleste eksempler er allerede blevet porteret i tidligere ændringer. Et matchende ord er ikke
bevis på ældre adfærd på wire-niveau. Negative tests kontrollerer eksempelvis, at en fjernet
header mangler; Apps-lektionen har et almindeligt værktøj ved navn `ping`; og Java
bruger `initialize` til en nøglegenerator. Ingen af delene er en keep-alive-mekanisme i protokollen.

## Autoritative kilder og forskelle i forhold til anmodningen

Læs dette, før eksempler klassificeres:

- [Endelig ændringslog](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Register over forældede funktioner](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Blogindlæg om release candidate](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)
- [Udfasninger i Python SDK](https://py.sdk.modelcontextprotocol.io/deprecated/)
- [Eksisterende migrationslektion](../01-CoreConcepts/mcp-2026-07-28.md)
- [Endelige regler for versionering](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Endelige MRTR-regler](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Tasks-udvidelse](https://modelcontextprotocol.io/extensions/tasks)

| Anmodet funktionsgruppe | Bekræftet status og konsekvens for implementeringen |
| --- | --- |
| Handshake, protokolheader for sessioner, keep-alive i protokollen | Fjernet fra den moderne kerne; bevar negative tests og tilsigtet kompatibilitetsdokumentation, ikke aktiv anbefalet brug. |
| Roots-, Sampling- og Logging-funktioner | Forældet, ikke fjernet; tidligste mulige fjernelse er en revision den 2027-07-28 eller senere. Introducer dem ikke i nye eksempler. |
| Erstatning for Sampling | Det normative register anbefaler direkte udbyder-API'er. MRTR ændrer leveringen af den stadig forældede Sampling-payload; det gør ikke Sampling til en aktiv, ikke-forældet funktion. Foretræk eksisterende eksempler med direkte udbyderintegration. |
| Elicitation | Brug MRTR. De endelige `inputRequests` værdier indeholder `method` og `params`; kopier ikke det forældede fra RC-blogindlægget `type`/`schema` format. |
| Erstatning for Roots | Brug eksplicitte værktøjsargumenter, ressource-URI'er eller serverkonfiguration. En indlejret Roots-anmodning understøttes af kompatibilitetshensyn, men er ikke det foretrukne nye design. |
| Anmodningsmetadata | Protokolversion og klientfunktioner er påkrævet; klientidentitet er SHOULD, ikke MUST. Medtag identitet i disse eksempler. Det er ikke godkendelse. |
| Opdagelse og HTTP-routing | Implementer opdagelse; afspejl metode og protokolversion i HTTP-headere. `Mcp-Name` gælder for navngivne operationer, ikke vilkårligt for alle RPC'er. |
| Resultater og cachehint | Almindelige kerneresultater bruger `complete`; MRTR bruger `input_required`. Cachelagrede, fuldførte opdagelses/liste-/og læseresultater kræver `ttlMs` og `cacheScope`; ikke alle resultater kan cachelagres. |
| Tasks | Udvidelsen introducerer `resultType: "task"`. Bevar den i stedet for at tvinge alle svar til at `complete`. Brug get/update/cancel; fjernede list/resultatoperationer er ikke erstatninger. |
| Notifikationer og streaming | Brug tilmeldte POST-svar-abonnementer ved ændringer. Fremdrift går fra server til klient og er knyttet til en anmodning. Ingen selvstændig GET eller genafspilning af hændelser/genoptagelse. |
| Logfiler | Foretræk sprogets logning til stderr og OpenTelemetry. Protokollogning pr. anmodning er stadig forældet kompatibilitetsadfærd, ikke et nyt eksempel på observerbarhed. |
| Autorisation og skemaer | Valider en tilstedeværende udsteder før indløsning af kode; bind legitimationsoplysninger til udstederen; foretræk CIMD/forhåndsregistrering frem for DCR. Brug faktisk understøttelse af JSON Schema 2020-12, herunder lokale referencer og begrænset validering. |
| Revision af bogstaveligt nul matches | Er uforenelig med bevarede oversættelser, de krævede historiske migrationsrapport/bemærkninger, negative tests og gyldige indlejrede kompatibilitetspayloads. Rapportér rå match, og klassificér hver undtagelse; slet ikke nyttige tests, og omskriv ikke historikken for at fremtvinge nul. |

Det forældede registers udsagn om, at ingen funktioner er blevet fjernet *under
livscykluspolitikken* ophæver ikke de brud med bagudkompatibiliteten, der blev indført ved fjernelserne i ændringsloggen.
Det er den endelige specifikation, ikke det historiske blogindlæg om release candidate, der gælder.

## SDK-understøttelse

Versionsnoter blev kontrolleret i stedet for at udlede protokolunderstøttelse ud fra en større
version. Minimumsversionen for understøttelse og repositoryets testede/fastlåste målversion er separate.
Bevar de aktuelle målversioner, som kræves af [AGENTS.md](../AGENTS.md), i stedet for at
nedgradere allerede migrerede eksempler til den første version med understøttelse.
Intet eksempel er LEGACY, blot fordi en lokal compiler eller pakkespejl mangler.

| SDK | Første stabile understøttelse dokumenteret i versionsnoter | Eksisterende målversion i repositoryet | Forbehold |
| --- | --- | --- | --- |
| Python | [2.0.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.0.0) | 2.3.0 | Brug `MCPServer` og moderne `Client`; undersøg den faktiske opdagelsestrafik. |
| TypeScript/modulært JavaScript-SDK | [2.0.0 core](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol%2Fcore%402.0.0) og tilsvarende modulære pakker | 2.4.0; Node-adapter 2.1.2 | Det gamle monolitiske/legacy-adapter er ikke målversionen. Pakkerne har uafhængige adapterversioner. |
| C# | [2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | 2.4.0, net10.0 | Kontrollér opdagelse/forhandling pr. anmodning, ikke kun pakkehenvisninger. |
| Java | [2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | 2.2.0 | Brug `io.modelcontextprotocol.modern`. Versionsnoterne siger udtrykkeligt, at moderne klientudvidelser endnu ikke understøttes. |
| Spring AI | [2.1.0 verificeret understøttende version](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) | 2.1.0 | Eksplicit `MODERN` findes i serverkonfigurationerne. Den tidligste understøttende version er ikke fastslået uafhængigt. |
| Rust | [rmcp 3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | 3.12.1 | `serve()` vælger stadig alene den ældre livscyklus; brug den eksplicitte opdagelseslivscyklus. |
| Inspector | [2.17.0, nuværende stabile version](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0) | 2.17.0 | Versionen indeholder sikkerhedsrettelser. Erstat den ikke med en ældre standardversion fra et spejl. |

## Eksempelinventar og beslutninger

Stier med klammer angiver søskendemapper, ikke yderligere projekter, der ikke er undersøgt.
`ok` betyder, at der ikke blev identificeret aktiv forbudt brug i den statiske oversigt; kørsel
forbliver **UNVERIFIED** indtil det registreres nedenfor. En understøttende SDK-version er ikke en
påstand om, at alle valgfrie udvidelser er implementeret. Delte testmanifester arver
deres SDK fra det tilhørende eksempel; eksempler, der kun bruger cloud-SDK'er, er ikke MCP-server-SDK'er.

| fil/mappe | lektion | sprog/SDK | anvendte funktioner | status (fjernet/forældet/ok) | understøtter SDK'et 2026-07-28? (J/N + version) | beslutning (MIGRATE / REMOVE / LEGACY / KEEP) |
| --- | --- | --- | --- | --- | --- | --- |
| `02-Security/samples/cimd-dcr-auth` | Sikkerhed | modulært TypeScript-SDK | Moderne HTTP, CIMD, udstederkontroller, eksplicit DCR-kompatibilitet | ok | J, 2.4.0 | KEEP |
| `03-GettingStarted/01-first-server/solution/{dotnet,java,python,rust,typescript}` | Første server | C#, Spring AI, Python, Rust, TypeScript | Opdagelse, værktøjer, stdio/HTTP, metadata | ok | J, 2.4.0 / 2.1.0 med Java 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | KEEP |
| `03-GettingStarted/02-client/solution/{dotnet,java,python,rust,server,typescript}` | Klient | C#, Java, Python, Rust, TypeScript | Moderne opdagelse og lommeregnerkald | ok | J, 2.4.0 / 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | KEEP |
| `03-GettingStarted/02-client/client_example_{csharp.cs,java.java,python.py,typescript.ts}` | Klientoversigter | C#, Java, Python, TypeScript | Moderne klienteksempler dækket af testpakker | ok | J, målversion fastlåst af den tilhørende testpakke | KEEP |
| `03-GettingStarted/02-client/client_example_rust.rs` | Forældet klientoversigt | Rust | Legacy `serve()` og ikke-eksisterende søskendesti til lommeregneren | fjernet | J, rmcp 3.12.1 understøtter erstatningen | REMOVE: udført i lag 2; dublet af den kørbare Rust-løsning |
| `03-GettingStarted/03-llm-client/solution/{dotnet,java,python,rust,typescript}` | Modelklient | C#, Java, Python, Rust, TypeScript | Direkte udbyderintegration og værktøjsafsendelse | ok | J, de tilhørende manifester bruger aktuelle målversioner | KEEP |
| `03-GettingStarted/04-vscode/solution` | VS Code | Værtskonfiguration | Start lokal lommeregner | ok | J, refererer til moderne servere; værtsunderstøttelse er separat | KEEP |
| `03-GettingStarted/05-stdio-server/solution/{dotnet,python}` | Stdio | C#, Python | Moderne lokal transport | ok | J, 2.4.0 / 2.3.0 | KEEP |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Stdio | TypeScript | Aktuel modulær server, men forældet pakkebeskrivelse | ok | J, 2.4.0 | MIGRATE: ret specifikationsetiketten, og verificér den eksekverbare fil. **Udført i lag 1:** `package.json` beskrivelsen angiver nu 2026-07-28; build, rå stdio-wire og Inspector 2.17.0 verificeret (se resultater) |
| `03-GettingStarted/06-http-streaming/solution/{dotnet,python}` | Streamable HTTP | C#, Python | Anmodningsafgrænset fremdrift og tilstandsløse kald | ok | J, 2.4.0 / 2.3.0 | KEEP |
| `03-GettingStarted/06-http-streaming/solution/java/{calculator-client,calculator-server}` | Streamable HTTP | Java/Spring AI | Moderne klient, MODERN-server, fremdrift | ok | J, 2.2.0 / Spring AI 2.1.0 | KEEP |
| `03-GettingStarted/06-http-streaming/solution/rust/{calculator-httpclient,calculator-httpserver}` | Streamable HTTP | Rust | Eksplicit opdagelse, tilstandsløs HTTP | ok | J, 3.12.1 | KEEP |
| `03-GettingStarted/07-aitk/solution` | Tildeling af værktøjssæt | Python-oversigt | Kvadratrodsværktøj til lommeregner | ok | J, refereret Python 2.3.0-løsning | KEEP |
| `03-GettingStarted/10-advanced/code/{python,typescript}` | Avanceret server | Python/TypeScript | Skemaer og lavniveauværktøjshåndterere | ok | J, 2.3.0 / 2.4.0 | KEEP |
| `03-GettingStarted/11-simple-auth/code/basic/{python,typescript}` | Lokal bearer-godkendelse | Python/TypeScript | Beskyttet moderne endpoint | ok | J, 2.3.0 / 2.4.0 | KEEP |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/{python,typescript}` | JWT-laboratorium | JWT-biblioteker, intet MCP-SDK | Øvelser i tokenverifikation | ok | J via tilhørende moderne godkendelseseksempler; ingen selvstændig MCP-afhængighed | KEEP |
| `03-GettingStarted/11-simple-auth/solution/{python,typescript}` | Afgrænset godkendelse | Python/TypeScript | JWT-adgangstokener og moderne værktøjer | ok | J, 2.3.0 / 2.4.0 | KEEP |
| `03-GettingStarted/14-sampling/code/python` | Klientejede modelanmodninger | Python | MRTR med indlejret forældet Sampling, udbyder-callback, sammenligning med direkte LLM | forældet | J, 2.3.0; ikke en undtagelse på grund af manglende SDK-understøttelse | REMOVE: udført i lag 2; direkte udbyder- og elicitationserstatninger er linket |
| `03-GettingStarted/14-sampling/solution/python` | Tildeling af produktbeskrivelse | Python | Samme udfasede Sampling-payload via MRTR | udfaset | Y, 2.3.0 | FJERN: udført i lag 2; nyttige læringspunkter bevaret i erstatningsnoten |
| `03-GettingStarted/15-mcp-apps/{assignment/typescript/my-app,code/typescript/my-app,ext-apps/examples/basic-host}` | MCP Apps | TypeScript; ext-apps | UI-ressourcer, sandboxet vært, appværktøjskald | ok | Y, core 2.4.0; ext-apps 2.0.4 | BEVAR; skeln mellem applikationsværktøjets navn og fjernet core-RPC |
| `03-GettingStarted/15-mcp-apps/code/typescript` | Apps-startprogram | npm-wrapper | Start underprojekt | ok | Y via underprojektets manifest | BEVAR |
| `03-GettingStarted/16-foundry-toolbox/python` | Foundry Toolbox | Python/provider-SDK | Opdagelse af Toolbox hos ekstern tjeneste | ok | Y, MCP 2.3.0; live-tjeneste ikke verificeret | BEVAR |
| `03-GettingStarted/samples/{csharp,java/calculator,javascript,python,rust,typescript}` | Beregnere | Alle seks hovedsprog | Værktøjer, opdagelse, moderne transportmekanismer | ok | Y, aktuelle målversioner | BEVAR |
| `03-GettingStarted/tests/{dotnet,javascript,python}` | Fælles kontroller | C#, Node, Python | Positiv moderne adfærd og negative påstande om fjernede metoder | ok | Y, versioner fastlagt af det tilhørende eksempel | MIGRÉR kun tests, der er koblet til ændrede/fjernede eksempler; bevar negative påstande |
| `04-PracticalImplementation/samples/csharp/{src/AppHost,src/Calculator,src/ServiceDefaults,tests}` | Praktisk implementering | C#/Aspire | Moderne HTTP og standardindstillinger for tjenester | ok | Y, MCP 2.4.0; infrastrukturprojekter har ingen MCP-afhængighed | BEVAR |
| `04-PracticalImplementation/samples/java/containerapp` | Indholdssikkerhed | Java/LangChain4j | Moderne værktøjskald og ekstern sikkerhedsudbyder | ok | Y, moderne klient konfigureret; udbyderen kræver legitimationsoplysninger | BEVAR |
| `04-PracticalImplementation/samples/{javascript,typescript,python}` | Praktiske servere | JavaScript, TypeScript, Python | Moderne værktøjer/ressourcer/prompter | ok | Y, 2.4.0 / 2.3.0 | BEVAR |
| `04-PracticalImplementation/pagination` | Sideinddeling | Python | Begrænset listning og markører | ok | Y, fælles Python 2.3.0-testsuite | BEVAR |
| `05-AdvancedTopics/samples` og root requirements | Fælles avanceret suite | Python | Eksplicitte handles, MRTR-elicitering, status, direkte udbyder, køtransport | ok | Y, 2.3.0 | BEVAR; udvid sprogunderstøttelsen separat |
| `05-AdvancedTopics/mcp-root-contexts` | Eksplicit kontekst | Fælles Python-suite | Eksplicitte argumenter/ressourcer og autoriserede handles, ikke Roots-funktionalitet | ok | Y, 2.3.0 | BEVAR: allerede en nyttig erstatning |
| `05-AdvancedTopics/mcp-sampling` | Direkte generering via udbyder | Fælles Python-suite | Udbyderens Responses API, ikke protokollens Sampling | ok | Y, 2.3.0 | BEVAR: erstatning anbefalet af registry |
| `05-AdvancedTopics/mcp-oauth2-demo` | OAuth | Java/Spring AI | MODERNE beskyttet server | ok | Y, 2.2.0 / 2.1.0 | BEVAR |
| `05-AdvancedTopics/web-search-mcp` | Websøgning | Fælles Python-suite | Søgeværktøjer og direkte kald til udbyder | ok | Y, 2.3.0 | BEVAR |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Agentintegration | Python/notebook | Lokal MCP-bro og cloudgrænse | ok | Y, fælles 2.3.0-version; live-tjeneste ikke verificeret | BEVAR |
| `05-AdvancedTopics/mcp-foundry-toolbox/{python,dotnet/Caller,dotnet/HostedAgent,dotnet/tests}` | Hostet agent | Udbyder/agent-SDK'er | Godkendelse af ekstern Toolbox og værktøjssøgning | ok | Intet direkte MCP-server-SDK; ekstern protokol ikke verificeret | BEVAR, og behold udtrykkeligt forbehold om tjenesteversion |
| `06-CommunityContributions/samples/python` | CSV-bidrag | Python | Moderne værktøjer og begrænset CSV-input | ok | Y, 2.3.0 | BEVAR |
| `07-LessonsfromEarlyAdoption/samples/python` | Scenarier for tidlig anvendelse | Python | Moderne værktøjer og tests isoleret fra udbyderen | ok | Y, 2.3.0 | BEVAR |
| `08-BestPractices/samples/python` | Bedste praksis | Python | Validering af værktøjer, begrænset adfærd, moderne metadata | ok | Y, 2.3.0 | BEVAR |
| `08-BestPractices/reliability-sidecars/python` | Sidevogn til pålidelighed | Python, ingen MCP-afhængighed | Genforsøg og idempotens på applikationsniveau | ok | Intet wire-SDK; kan bruges sammen med moderne servere | BEVAR |
| `09-CaseStudy/docs-mcp/solution/python` | Dokumentationssøgning | Python | Moderne dokumentationsværktøjer og studieplaner | ok | Y, 2.3.0 | BEVAR |
| `09-CaseStudy/docs-mcp/solution/scenario3` | Redaktørdokumentation | Værtskonfiguration | Ekstern server i VS Code | ok | Ekstern vært/serveradfærd ikke verificeret | BEVAR |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/{lab2/code,lab3/code/weather_mcp,lab4/code/github_mcp_server}` og root pyproject | Arbejdsgangslaboratorier | Python | Browser/vejr/GitHub-værktøjer, opdagelse, eksplicitte godkendelser | ok | Y, 2.3.0 | BEVAR |
| `11-MCPServerHandsOnLabs/solution` og requirements-test | Database/RAG-laboratorier | Python | Moderne værktøjer, MRTR, udfaset protokollogkald | udfaset | Y, 2.3.0 | MIGRÉR logudskrivning til stderr, og opdater afhængige kontroller/dokumenter. **Udført i lag 1:** `sales_summary` logger til stderr via `logging`; wire-test, fem laboratoriers README-filer og `VALIDATION.md` opdateret (se resultater) |
| `00-Introduction`, `01-CoreConcepts`, `02-Security`, `03-GettingStarted`, `04-PracticalImplementation`, `05-AdvancedTopics`, `06-CommunityContributions`, `07-LessonsfromEarlyAdoption`, `08-BestPractices`, `09-CaseStudy`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit`, `11-MCPServerHandsOnLabs`, `12-tooling` Engelsk undervisningstekst | Pensum | Dokumentation og indlejrede kodestykker | Aktuelle forklaringer samt historiske/henvisninger til udfasning | ok | Anvend tabellen for det tilhørende SDK på kodestykker | MIGRÉR resterende anbefalinger/kun navigation; bevar præcise advarsler |
| `01-CoreConcepts/mcp-2026-07-28.md` | Hvad er ændret | Historisk sammenligning | Tilsigtede før/og efter-eksempler på wire-format | ok | Ikke et eksekverbart ældre eksempel | BEVAR; slet aldrig |
| `AUDIT_REPORT.md`, `REMEDIATION_REPORT.md`, `changelog.md` | Historisk dokumentation | Dokumentation | Tidligere revisioner og registrerede begrænsninger | ok | Ikke kørbare eksempler | BEVAR historikken; tilføj aktuelle resultater |
| `translations/**`, `translated_images/**` | Genereret pensum | Genererede kopier | Ældre protokolhenvisninger, herunder allerede fjernede engelske lektioner | udfaset/fjernede henvisninger | Udled ikke SDK-understøttelse ud fra oversat prosa | BEVAR uændret; generér igen fra de berørte engelske kilder |

Der er ingen bekræftede LEGACY-eksempler med ikke-understøttede SDK'er i denne første fortegnelse.
Tilføj ikke et falsk legacy-banner til et SDK med moderne funktioner, fordi eksekvering fejler
på denne maskine. Manglende funktionsunderstøttelse hører hjemme i mangeltabellen.

## Oversigt over fjernelser

Lag 2 sletter følgende filer fra grundlaget i lag 1. Stierne nedenfor er
historiske optegnelser, ikke links til filer, der ikke længere findes. Den beskyttede
lektion om ændringer og de genererede oversættelser er uændrede.

| Faktisk fjernet eller bevaret område | Begrundelse | Hvad erstatter det |
| --- | --- | --- |
| SLET `03-GettingStarted/02-client/client_example_rust.rs` | Ældre livscyklus; duplikerer den kørbare, moderne Rust-klient og har ikke noget selvstændigt manifest/testindgang; henviser til en ikkeeksisterende serversøskende | [Moderne Rust-løsning](../03-GettingStarted/02-client/solution/rust/README.md); klientlektionen bevarer dette link og tilføjer en erstatningsnote |
| SLET `03-GettingStarted/14-sampling/code/python/{.env.example,README.md,client.py,provider.py,requirements.txt,server.py,server_direct_llm.py}` | MRTR-transporten er moderne, men Sampling er stadig udfaset; sammenligningen med direkte udbyder duplikerer eksisterende undervisning i generering | [Modelklienter med direkte udbyder](../03-GettingStarted/03-llm-client/README.md), [direkte generering](../05-AdvancedTopics/mcp-sampling/README.md), og [MRTR-elicitering](../05-AdvancedTopics/mcp-protocol-features/README.md) |
| SLET `03-GettingStarted/14-sampling/solution/README.md` og `solution/python/{.env.example,README.md,client.py,requirements.txt,server.py}` | Produktopgaven gentager den samme udfasede funktion og afhænger af den slettede udbyderhjælper | [Erstatningsnote til lektionen](../03-GettingStarted/14-sampling/README.md); ingen dubleret opgave eller ødelagt link til et fremtidigt eksempel |
| FJERN vejledningsafsnit og kodestykker fra `03-GettingStarted/14-sampling/README.md` | Den gamle tekst fremstillede fejlagtigt MRTR, som om det gjorde Sampling aktuelt | Kort erstatningsnote på den eksisterende rute med direkte udbyder,/aktuel elicitering og normative henvisninger til udfasnings-/ændringsloggen |
| SLET `03-GettingStarted/tests/python/test_sampling.py`; erstat kun beskyttelseskontroller, der er uafhængige af funktioner | Eksempelspecifikke kontroller af katalogets/udbyder er ikke længere knyttet til et eksempel; sletning af uafhængig beskyttelse af fortsættelse ville forringe dækningen | [Test-fixture til elicitering](../../../03-GettingStarted/tests/python/mrtr_fixture.py), [MRTR-regressioner](../../../03-GettingStarted/tests/python/test_mrtr.py), og eksisterende [tests af direkte udbyder](../../../03-GettingStarted/tests/python/test_llm.py); `test_auth.py` bevarer bindingen til det autentificerede subjekt |
| Selvstændige Roots/mappenavne til Sampling-lektioner i modul 05 | Ikke kandidater til fjernelse: indholdet lærer allerede eksplicit kontekst/direkte API'er | Behold aktuelle erstatninger, og tydeliggør noter om udfasning |
| Applikationsværktøjet i Apps hedder `ping` | Ikke et fjernet core-RPC; almindelige `tools/call` navne defineres af applikationen | Behold Apps-funktionaliteten; tydeliggør eller omdøb kun ved behov for at undgå forvirring |

I alt 15 filer fjernet: Rust-fortegnelsen, 13 kode- og/dokumentationsfiler til lektion 14 samt Sampling-testfilen. Lektionsruten er stadig en kort note.
Ingen SDK-versioner blev ændret; fjernelse af to forældede manifests er ikke en versionsopgradering.
Indgående navigationsrettelser dækker root

, klient- og avanceret-serverlektionerne, Apps- `README.md`, `study_guide.md`,
`03-GettingStarted/README.md`navigation, dokumentation for fælles Python-tests og den aktuelle
indgang. Historiske henvisninger til ændringslog `changelog.md`
og revisionsstier/er fortsat historik, ikke aktive
links eller instruktioner. `.github/samples.json` registrerer ikke længere nogen af de
slettede eksempler; kontroller af dokumentationskodestykker forventer ikke længere Python-hegn
i erstatningsnoten, og CI-regressioner for udvælgelse afviser udgåede rødder.

Integritet af fortsættelse, udløb, binding til/anmoder og identisk genafspilning
er stadig dækket via elicitering med det rigtige SDK. Test-fixturet er ikke et
nyt manglende eksempel, et produktionsgodkendelsessystem eller en erstatning for lag 3.

## Pensumoversigt

Sprog angiver kørbar kildekode eller demonstrerede kodestykker, ikke oversættelser.
Modul 03 understøtter normalt Python, TypeScript, C#, Java og Rust; JavaScript-beregneren
er også et førsteklasses eksempel. Modul 05 består hovedsageligt af Python plus Java
OAuth og Python/C# til hostede agenter. Manglende sprog nedenfor er ikke SDK-fejl.

| Modul/lektion | Begreber | Sprog eller format |
| --- | --- | --- |
| 00 Introduktion; ordliste | Værter, klienter, servere, terminologi | Begrebsstof |
| 01 Grundbegreber; hvad er ændret | Værktøjer/ressourcer/prompter, metadata, opdagelse, historisk sammenligning | Python, JavaScript, C#, Java-kodestykker; migrationsdiagrammer |
| 02 Sikkerhed; sikkerhedskontroller; bedste praksis og hurtigreferencer | Autorisationens grænser, promptinjektion, tillid, scopes | Begrebsstof, TypeScript-CIMD-eksempel |
| 02 Azure Content Safety og implementeringsvejledning | Sikkerhedsgrænse for udbyder | Begreber knyttet til praktiske eksempler |
| 03.01 Første server | Værktøjer og transportmekanismer | Python, TypeScript, C#, Java, Rust |
| 03.02 Klient | Opdagelse, værktøjslistning/kald | Python, TypeScript, C#, Java, Rust |
| 03.03 LLM-klient | Direkte udbyderintegration styret af klienten | Python, TypeScript, C#, Java, Rust |
| 03.04 VS Code | Værtskonfiguration | JSON og links til kørbare servere |
| 03.05 Stdio | Lokal procestransport, disciplin for stderr | Python, TypeScript, C# |
| 03.06 HTTP-streaming | Tilstandsløs HTTP, status afgrænset til anmodningen | Python, C#, Java, Rust |
| 03.07 Toolkit | Vært/model-eksperimenter | Python-opgave og vejledning til vært |
| 03.08 Test | Wire-påstande og udbyder-mocks | Fælles suiter for Python, Node, C#, Java, Rust |
| 03.09 Implementering | Tilstandsløs implementering og autorisation | Begrebsstof |
| 03.10 Avanceret | Værktøjer på lavt niveau og validering | Python, TypeScript |
| 03.11 Enkel godkendelse | Bearer/JWT-adgangstokens, scopes | Python, TypeScript |
| 03.12 Værter | Værtspecifik konfiguration | JSON og vejledning |
| 03.13 Inspector | Opdagelse, kørsel og fejlfinding af værktøjer | Inspector-kommandoer |
| 03.14 Erstatningsnote til Sampling | Henvisninger til direkte udbyder og elicitering; udfaset vejledning fjernet i lag 2 | Kun reference; ingen kørbar Sampling-demo |
| 03.15 Apps | UI-ressource, værktøjer, sandboxet vært | Kun TypeScript |
| 03.16 Foundry Toolbox | Eksterne Toolbox-værktøjer | Python; cloud påkrævet |
| 03.17 Tilstandsløs kerne | Opdagelse, metadata, eksplicitte handles, round-robin-lyttere, private cachehint | Python, TypeScript, C# |
| 03.18 Input med flere rundrejser | Elicitering, brugerbeslutninger, beskyttet tilstand, genforsøgs-id'er, grænser for genafspilning | Python, TypeScript, C# |
| 03 Beregnere | Værktøjsimplementeringer, fejl, moderne wire-kontroller | Python, TypeScript, JavaScript, C#, Java, Rust |
| 04 Praktisk implementering; sideinddeling | Værktøjer/ressourcer/prompter, indholdssikkerhed, implementering, sideinddeling | Python, TypeScript, JavaScript, C#, Java; sideinddeling i Python |
| 05.01 Integration | Udbydergrænser | Fælles Python |
| 05.02 Multimodal | Typet billede/lyd/tekstindhold | Fælles Python |
| 05.03 OAuth | Moderne MCP beskyttet med OAuth | Java/Spring AI |
| 05.04 Eksplicit kontekst | Tilladelseslistede argumenter, ressource-URI'er, handles med udløb | Fælles Python |
| 05.05 Routing | Applikationsrouting; vejledning om headers | Fælles Python; ingen kørbar header-gateway |
| 05.06 Direkte generering | Direkte udbyder-API, budgetter, fejlhåndtering | Fælles Python |
| 05.07 Skalering | Replikaer og applikationstilstand | Konceptuelt; intet kørbart round-robin-eksempel |
| 05.08 Sikkerhed | Autorisation pr. operation | Python-links og vejledning |
| 05.09 Websøgning | Udbyderbaserede værktøjer | Python |
| 05.10 Streaming i realtid | Begrænset status/annullering | Delt Python; intet kørbart abonnementseksempel |
| 05.11 Realtidssøgning | Kontekstbevidste forespørgsler | Delt Python |
| 05.12 Entra | Identitet og autorisation | Vejledning; cloud-grænse |
| 05.13 Foundry-agentintegration | MCP-bro og udbyderisolering | Python/notesbog |
| 05.14 Kontekstteknik | Kontekstbudgetter og hentning | Delt Python |
| 05.15 Brugerdefineret transport | In-process-kø, der bærer faktiske MCP-meddelelser | Python |
| 05.16 Protokolfunktioner | Opdagelse, MRTR-indhentning, status, cachetip | Delt Python |
| 05.17 Modstridende agenter | Delte værktøjer, modsatrettede ræsonneringsroller | Delt Python |
| 05.18 Hostet agent | Værktøjsopdagelse, godkendelser, værktøjssøgning | Python, C#; cloud kræves |
| 06 Fællesskab | Bidragsdesign og afgrænsede CSV-værktøjer | Python |
| 07 Tidlig anvendelse; Microsoft-servere | Scenariernes afvejninger og host/servicegrænser | Python-scenarier og konceptuel vejledning |
| 08 Bedste praksis; pålidelighedssidevogne | Validering, gentagelser, idempotens, annullering | Python |
| 09 Indeks over casestudier | Produktionsmønstre og forbehold | Konceptuelt |
| 09 Azure DevOps/YouTube | Ekstern automatisering og godkendelse af skrivninger | Konceptuelt/ekstern |
| 09 API Management | API-til-værktøj-gateway | Ekstern/cloudvejledning |
| 09 Docs MCP, scenarie 1-3 | Hentning, studieplaner, editorintegration | Python og hostkonfiguration |
| 09 Publora | Fjernpublicering og autorisation | Vejledning til ekstern tjeneste |
| 09 Rejseagenter | Agentorkestrering | Vejledning til eksternt eksempel |
| 10 Laboratorium 1 | Modeller og hosts | Værktøjskassekonfiguration |
| 10 Laboratorium 2 | Browser-værktøjer og modelklient | Python |
| 10 Laboratorium 3 | Vejrserver og Inspector | Python |
| 10 Laboratorium 4 | Autoriseret GitHub/VS Code-automatisering | Python |
| 11.00 Introduktion | Databaseintegration | Delt Python-løsning til detailhandel |
| 11.01 Arkitektur | Repository/udbydergrænser | Delt Python-løsning til detailhandel |
| 11.02 Sikkerhed | Butiksautorisation og lejeropdeling | Delt Python-løsning til detailhandel |
| 11.03 Opsætning | Afhængigheder og lokale tjenester | Python, SQL, containere |
| 11.04 Database | Skema, rækkesikkerhed, vektorer | SQL |
| 11.05 MCP-server | Moderne livscyklus og MRTR | Python |
| 11.06 Værktøjer | Afgrænsede detailhandelsforespørgsler | Python |
| 11.07 Semantisk søgning | Grænse for indlejring og hentning | Python, PostgreSQL/pgvector |
| 11.08 Test | Protokol- og databaseintegration | Python |
| 11.09 VS Code | Lokal hostkonfiguration | JSON |
| 11.10 Udrulning | Beskyttet fjernadgangsgrænse | Vejledning; det lokale eksempel bruger stdio |
| 11.11 Overvågning | Applikationslogge og målepunkter | Python; protokollogning kræver migrering |
| 11.12 Bedste praksis | Autorisation, fejlhåndtering, drift | Delt Python-løsning |
| 12 Værktøjer; 12.01 Copilot-app | Hostopsætning og værktøjsgodkendelse | Konfiguration og vejledning |

## Analyse af mangler

P1 er den centrale server/klientkorrekthed og erstatning af fjernet undervisningsmateriale.
P2 er valgfrie udvidelser, driftsmæssig dybde og yderligere sproglig paritet.
P3 er supplerende pædagogik. Foreslåede stier er ikke links, før de findes.
En søgning i hele repositoryets kilder fandt ingen eksplicit kørbar `subscriptions/listen`,
`tasks/get`, `tasks/update`, `traceparent`, eller JSON Schema `2020-12` øvelse.
Implicit SDK-understøttelse er ikke det samme som en lektion, der afprøver funktionen.

| koncept | dækket i øjeblikket? (hvor) | mangel | foreslået eksempel | målmodul | sprog | prioritet (P1/P2/P3) |
| --- | --- | --- | --- | --- | --- | --- |
| Tilstandsløse forespørgsler og eksplicitte handles | [03.17](../03-GettingStarted/17-stateless-core/README.md), tilføjet i lag 3 | Lukket for tre sprog; distribueret persistens er fortsat uden for omfanget | Delt applikationslager, eksplicit kurvhandle, to lyttere, ingen sessionsbinding | 03 | Python, TypeScript, C# | P1 |
| Opdagelse og versionsvalg | [03.17](../03-GettingStarted/17-stateless-core/README.md), tilføjet i lag 3 | Lukket for tre sprog; præcise Python-pins verificeret i CI | Ægte STDIO-opdagelse, fejl ved ikke-understøttede åbningsversioner, HTTP-gendannelse, kun moderne SDK-klienter | 03 | Python, TypeScript, C# | P1 |
| MRTR-indhentning | [03.18](../03-GettingStarted/18-multi-round-trip/README.md), tilføjet i lag 3 | Lukket for tre sprog; præcise Python-pins verificeret i CI | Ikke-følsomme brugerinput, accept/afvis/annullér, beskyttet tilstand, præcist ekko og nye ID'er | 03 | Python, TypeScript, C# | P1 |
| Erstatning for Roots | [03.17](../03-GettingStarted/17-stateless-core/README.md), tilføjet i lag 3 | Lukket for tre sprog | Tilladte dokumentnøgler som almindelige argumenter; ingen vilkårlige stier eller Roots-funktion | 03 | Python, TypeScript, C# | P1 |
| Erstatning for Sampling | Direkte udbyderklienter i 03.03; generering i 05.06; [erstatningsnote](../03-GettingStarted/14-sampling/README.md) | Lukket gennem genbrug og nye links til brugerinput på tværs af sprog/kontekstlinks | Intet dubleret Sampling-payload-eksempel; MRTR ophæver ikke udfasningen af Sampling | 03 og 05 | Eksisterende Python-, TypeScript- og C-klienter#, Java- og Rust-klienter | P1 |
| Ændringsabonnementer | Prosa i protokol-/og streaminglektioner | Intet kørbart tilvalgt stream, ingen kvittering, mærkning af meddelelser eller oprydning ved afbrydelse | `mcp-subscriptions` | 05 | Python, TypeScript, C# efter kildeverifikation | P2 |
| Tasks-udvidelse | Prosa i lektioner om kernebegreber og migrering | Ingen kørbar varig opgave/hent/opdatér/annullér livscyklus | `mcp-tasks` med eksplicit forhandling af udvidelser og terminale fejl | 05 | Python, TypeScript, C# efter kildeverifikation; bekræftet mangel på moderne klientudvidelse i Java 2.2 | P2 |
| MCP Apps | Kørbar TypeScript-server/host i 03.15 | Python/C# paritet og hostmatrix | Udvid den eksisterende lektion, ikke endnu en TypeScript-kopi | 03.15 | Python, C# kun hvis SDK-API'er til udvidelsen er verificeret | P2 |
| Cacheomfang og routing-headere | [03.17](../03-GettingStarted/17-stateless-core/README.md) gateway- og wirekontroller | Konsistens mellem headere/private nul-TTL-hint dækket; isolering af cachehit er stadig udskudt | Ingen cacheimplementering eller påstand om testet genbrug af cache | 03/05 | Python, TypeScript, C# | P2 |
| OpenTelemetry og stderr | stderr-loggere og overvågningsprosa | Ingen øvelse i propagation af sporingskontekst; detailhandelsløsningen udsender stadig udfasede protokollogge | `mcp-observability`, eksplicit `_meta` kontekst plus indfangning af stderr | 05 | Python, TypeScript, C# efter kildeverifikation | P2 |
| Hærdning af autorisation | TypeScript-CIMD-eksempel og udstedertest | Yderligere sproglig paritet; det kan ikke antages, at ekstern auth-tjeneste er testet | Udvid den eksisterende auth-lektion i stedet for at duplikere den | 02 | Python, C# efter verificeret understøttelse i auth-SDK | P2 |
| Fuldt JSON Schema 2020-12 | Almindelige genererede skemaer | Ingen fokuseret `$defs`/`$ref`/demonstration af sammensætning og ikke-objektoutput | `mcp-json-schema` med lokal-only referenceresolution og valideringsgrænser | 05 | Python, TypeScript, C# efter kildeverifikation | P2 |
| Før/efter migrering | Beskyttet eksisterende lektion om ændringer i 01 | Ingen kørbar side-om-side-migreringsdiff | Tilføj annoteret diff til den eksisterende lektion, efter at erstatningseksemplerne er afprøvet | 01 | Python først; genindfør ikke gamle anbefalinger | P3 |

## Verifikationsplan og evidens

**Inventar fuldført:** fuld scanning af sporede filer, SDK-manifester, engelsk emnekort,
sammenligning med den officielle specifikation og kontrol af understøttelse i versionsnoter.
**Udførelsesevidens for lag 1:** registreret i
[Resultater for lag 1](#layer-1-outcomes-migration-pr). Eksempler, som lag 1 ikke
ændrede, blev ikke kørt igen, og tidligere påstande om test af repositoryet er ikke ny
evidens.

Den indledende miljøundersøgelse fandt kun en Python-starter fra Windows Store, ingen
Node/npm/Java/Maven/Rust-kommandoer på PATH og en .NET-starter uden installeret
SDK ifølge rapporten. Forsøget på Python-inventar startede ikke en Python-proces og
blev stoppet; det færdige inventar brugte PowerShell/i stedet for .NET.
Forsøg på isoleret værktøjsprovisionering efter konkrete fejl på grund af manglende værktøjer, uden at
ændre delte maskinindstillinger. Giv ikke et utilgængeligt runtime-miljø skylden for en
sandbox, og mærk ikke eksemplet forkert som LEGACY.

For hver ændret/nyt eksempel skal registrere: præcis SDK/runtime, build-/testkommando,
afslutningskode, protokol-/versionsfejl, anmodningsmetadata, `resultType`, cachehint,
dets eksponerede funktioner og Inspector 2.17.0-resultatet. Fejl ved advarsler om udfasning.
For rå HTTP skal de påkrævede headere og fraværet af protokoltilstand for sessioner valideres.
Mock kun udbydergrænser i test; rapportér kontroller af liveudbydere separat.
Ryd op efter alle processer, der startes til verifikation.

Kør validering af lokale linkmål og fragmenter på engelsk og oversættelser,
og adskil allerede eksisterende oversættelsesfejl fra regressioner. Oversættelsesfiler
kan ikke repareres manuelt. Tilgængelighed af eksterne links er en separat netværks-
kontrol; en syntakskontrol med Markdown grep er ikke en linkkontrol.
Påstå ikke, at der ingen ødelagte links er, så længe en kategori ikke er kontrolleret eller fejler.

## Resultater for lag 1 (migrerings-PR)

Dato: 2026-12-04. Gren `leestott-migrate-samples-mcp-2026-07-28`.

### Foretagne ændringer

| Sti | Ændring | Begrundelse |
| --- | --- | --- |
| `11-MCPServerHandsOnLabs/solution/server.py` | `sales_summary` logge `sales_summary row_count=<n>` via Python `logging` (stderr) i stedet for `ctx.session.send_log_message` | protokollens Logging-funktion er udfaset pr. 2026-07-28; SDK-hjælpefunktionen udløste `MCPDeprecationWarning` (4 advarsler i baselinekørslen) |
| `11-MCPServerHandsOnLabs/solution/tests/stdio_server.py` | Kald `logging.basicConfig(level=logging.INFO)` i testserverens indgangspunkt | Gør stderr-linjen synlig i wire-testen |
| `11-MCPServerHandsOnLabs/solution/tests/test_stdio.py` | `wire` fixture indfanger stderr; `test_wire_mrtr_and_stderr_logging` bekræfter fravær af `notifications/message` selv med `io.modelcontextprotocol/logLevel: info`, bekræfter stderr-linjen og bekræfter, at gentagelsen ikke sender nogen logmeddelelse | Erstatter påstanden om, at der modtages en protokollogmeddelelse |
| `11-MCPServerHandsOnLabs/{README.md,01-Architecture,05-MCP-Server,08-Testing,11-Monitoring}/README.md` | Lektionsteksten siger nu, at operatørlogge sendes til stderr, og at protokollogmeddelelser ikke udsendes; `08-Testing` viser en `-W error` pytest-kommando | Hold de engelske lektioner i overensstemmelse med koden |
| `11-MCPServerHandsOnLabs/solution/VALIDATION.md` | Opdaterede rækker samt et underafsnit med "2026-12-04 genvalidering" | Registrer afvigelsen og evidensen |
| `03-GettingStarted/05-stdio-server/solution/typescript/package.json` | `description` siger 2026-07-28 (var 2025-11-25) | Forældet mærkat; koden brugte allerede `serveStdio` med `legacy: "reject"` |
| `changelog.md` | Ny post for "4. december 2026" | Repository-konvention for betydelige ændringer |

### SDK-versionsopgraderinger

Ingen. Alle manifester stemmer allerede overens med målversionerne i AGENTS.md (Python `mcp`
2.3.0, TypeScript 2.4.0 med Node-adapter 2.1.2, C# 2.4.0 på net10.0, Java SDK
2.2.0 med Spring AI 2.1.0, `rmcp` 3.12.1, Inspector 2.17.0). Understøttelsesminimummerne i
SDK-tabellen ovenfor rapporteres separat, og intet blev nedgraderet.

### Verificerede indgangspunkter (statisk gennemgang, ingen ændring nødvendig)

| Område | Evidens | Resultat |
| --- | --- | --- |
| TypeScript/JavaScript-klienter | `versionNegotiation` fastlåst til 2026-07-28 | Moderne; ingen ændring |
| TypeScript/JavaScript-stdio-servere | `serveStdio(..., { legacy: "reject" })` | Moderne; ingen ændring |
| TypeScript/JavaScript-HTTP-servere | `createMcpHandler` transport pr. anmodning | Moderne; ingen ændring |
| C# | Hver klient angiver `McpClientOptions { ProtocolVersion = "2026-07-28" }`; HTTP-servere bruger `WithHttpTransport(o => o.Stateless = true)` | Moderne; ingen ændring |
| Java | Hvert import er `io.modelcontextprotocol.modern.*`; Spring AI-servere vælger `MODERN` | Moderne; ingen ændring |
| Rust-stdio-servere (`01-first-server/solution/rust`, `samples/rust`) | De kalder `.serve(stdio())` men overskriver `supported_protocol_versions()` til `[V_2026_07_28]` kun. I rmcp 3.12.1 `serve_server_with_ct_inner` svar `server/discover`, accepterer den den første anmodning med komplet indlejret `_meta`og afviser `initialize` fordi `negotiate_protocol_version` ikke finder nogen version med et handshake. Forbeholdet i inventaret om `serve()` gælder klientsiden. | Moderne ifølge kildegennemgang; **IKKE VERIFICERET ved udførelse** (ingen Rust-værktøjskæde klargjort; ingen Rust-fil ændret) |
| Python `docs_client.py` | Standard er `PROTOCOL_VERSION` med en reel `send_discover`; `--legacy-server` er tilvalgsbaseret for et eksplicit eksternt slutpunkt, udskriver en meddelelse til stderr og afvises for den medfølgende demo | Bevidst kompatibilitetsmulighed; ingen ændring |
| Python `ClientSession(*streams)` i `05-AdvancedTopics/samples/queue_transport.py` | Kørt med `python -W error`: discovery viser 2026-07-28, `tools/list` og `tools/call` lykkes, afslutningskode 0 | Moderne; ingen ændring |
| Forældreløs `client_example_rust.rs`, mapperne til lektion 14 Sampling | Ikke berørt | Hører til fjernelseslaget |

### Valideringsresultater

Værtsruntime-miljøer blev klargjort i en isoleret sessionsmappe; intet delt
miljø blev ændret. Python 3.13.17 (officielle NuGet-pakke), Node 26.14.0
(SHA-256 verificeret mod den officielle `SHASUMS256.txt`) og npm 11.21.3.

| Kontrol | Kommando (fra den angivne mappe) | Resultat |
| --- | --- | --- |
| Labs-baseline før rettelsen | `pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning` i `11-MCPServerHandsOnLabs/solution` | 39 bestået, 1 sprunget over, 4 `MCPDeprecationWarning` fra `server.py:99` |
| Filteret fanger den gamle kode | Samme kommando med den gamle `server.py` gendannet | 4 fejlede |
| Labs efter rettelsen | Samme kommando | 39 bestået, 1 sprunget over, ingen advarsler (endelig kørsel 2026-12-04 16:42 UTC) |
| Installation og kompilering af Labs (`.github/samples.json`) | `pip check`; `python -m compileall -q .` | Ingen ødelagte krav; afslutningskode 0 |
| TypeScript stdio-build | `npm ci` derefter `npm run build` i `03-GettingStarted/05-stdio-server/solution/typescript` | Afslutningskode 0 |
| TypeScript stdio-ledning | Rå JSON-RPC over stdio | `server/discover` returnerer `resultType: "complete"` med `supportedVersions: ["2026-07-28"]`; `tools/list` og `tools/call` lykkes; `ping` og `initialize` returnerer -32601; stdout indeholder ren JSON-RPC |
| TypeScript stdio Inspector | Inspector 2.17.0 CLI, `--protocol-era modern`, `tools/list` og `tools/call` | Lykkes |
| Eksempel på køtransport | `python -W error queue_transport.py` i `05-AdvancedTopics/samples` | Afslutningskode 0 |
| Markdown-lint | `markdownlint-cli2` på de 7 ændrede Markdown-filer sammenlignet med basen | 351 fund før og efter; ingen nye fund (alle allerede til stede, hovedsageligt MD013/MD022/MD032 i gamle `changelog.md` poster) |
| Lokale links og fragmenter | Script kørt på de 7 ændrede Markdown-filer | 80 lokale links kontrolleret, 0 manglende, 0 ugyldige fragmenter |

### IKKE VERIFICEREDE punkter og blokeringer

- **Labs-databasetests.** Én test springes over, fordi `TEST_DATABASE_URL` ikke er angivet. Ingen aktiv PostgreSQL/pgvector var tilgængelig.
- **Lokal `httpx2` fastlåsning.** `requirements-test.txt` fastlåser version 2.17.0; det eneste tilgængelige indeks (en forældet Microsoft-pakkefuldmagt) går kun op til 2.16.2 og `files.pythonhosted.org` TLS-håndtrykket fra denne vært mislykkes. Den lokale Labs-testpakke blev kørt med 2.16.2. Der blev ikke brugt TLS-omgåelsesflag eller globale installationer. **Opdatering af upstream-CI meldt af koordinatoren:** [Linux Labs-jobbet i lag 1](https://github.com/microsoft/mcp-for-beginners/actions/runs/47380283122/job/145206990877) installerede præcis `mcp==2.3.0` og `httpx2==2.17.0`; `python -m pytest -q` returnerede `39 passed, 1 skipped in 3.00s` ved `2026-12-04T16:51:34.6614726Z`. Dette løser offlinekørsel af Labs med præcis fastlåst version i CI, ikke begrænsningen i det lokale spejl.
- **Inspector til Labs-serveren.** Ikke kørt igen for denne ændring; den tidligere registrerede kørsel findes i `VALIDATION.md`. stdio-ledningstesten afprøver den samme adfærd.
- **Inspectors webtilstand.** Inspector 2.17.0 bruger som standard den ældre protokolperiode, så ad hoc CLI-kørsler mod servere, der kun understøtter moderne protokoller, afvises, medmindre `--protocol-era modern` videregives. De eksisterende `npm run inspector` scripts og README-filer blev ikke ændret; brugerne vælger den moderne periode i brugergrænsefladen. Kun registreret som en observation.
- **Fastlåsning af TypeScript stdio-version.** `serveStdio` fastlåser forbindelsen til versionen i den første anmodning. En ugyldig `protocolVersion` som første anmodning returnerer -32022, men en anden version efter en gyldig første anmodning afvises ikke. Dette stemmer overens med migreringsnoten til TypeScript SDK 2.4.0 og er ikke en fejl i eksemplet.
- **Ikke kørt i lag 1:** Java, C# og Rust-eksempler (ingen JDK/Maven, .NET SDK eller Rust-værktøjskæde klargjort, og ingen af de pågældende koder blev ændret), samt de eksempelsuiter, som lag 1 ikke berørte. Læs ikke dette som manglende understøttelse eller LEGACY-status.
- **Baseline for links i arkivet (rapporteret af koordinatoren).** 8.375 sporede Markdown-filer og 36.470 kandidater til lokale mål blev undersøgt, og 56 falske positiver i inline-kode blev filtreret fra. Manglende lokale mål: engelsk 0, genererede oversættelser 2.413 (for eksempel `translations/ar/01-CoreConcepts/README.md:71` til `./mcp-2026-07-28-release-candidate.md`, og `translations/ar/02-Security/README.md:492` til `./mcp-security-best-practices-2025.md`). Disse er ældre end dette arbejde og kan ikke redigeres manuelt. Eksterne HTTP-links (54.630 forekomster) og 973 links med fragmenter blev ikke kontrolleret, så der fremsættes ikke en påstand om "nul ødelagte links" i hele arkivet.

### Klassificerede grep-undtagelser

Et grep-resultat med bogstaveligt nul match genereres bevidst ikke. De resterende forekomster uden for
den beskyttede migreringslektion er:

- Negative påstande om, at `Mcp-Session-Id` ikke er til stede: `03-GettingStarted/tests/*`, `02-Security/samples/cimd-dcr-auth/test/server.test.ts`, `05-AdvancedTopics/tests/test_advanced.py`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/.../test_protocol.py`, `09-CaseStudy/docs-mcp/.../test_scenarios.py`, samt Java- og Rust-testene.
- `05-AdvancedTopics/tests/test_advanced.py:195`, som hævder, at `ping` og `logging/setLevel` afvises.
- Historisk eller forklarende `2025-11-25` tekst i `01-CoreConcepts/mcp-2026-07-28.md`, `01-CoreConcepts/README.md`, `08-BestPractices/README.md`, `changelog.md`, `AUDIT_REPORT.md` og `05-AdvancedTopics/mcp-foundry-toolbox/README.md`.
- Lektion 14 `sampling_callback` og `03-GettingStarted/tests/python/test_sampling.py` var til stede i lag 1; begge fjernes i lag 2.
- Alt `translations/` indhold, som gendannes i stedet for at blive redigeret.

### Engelske filer, der kræver ny generering af oversættelser

Kun Markdown oversættes. `translations/` blev ikke ændret.

- `11-MCPServerHandsOnLabs/README.md`
- `11-MCPServerHandsOnLabs/01-Architecture/README.md`
- `11-MCPServerHandsOnLabs/05-MCP-Server/README.md`
- `11-MCPServerHandsOnLabs/08-Testing/README.md`
- `11-MCPServerHandsOnLabs/11-Monitoring/README.md`
- `11-MCPServerHandsOnLabs/solution/VALIDATION.md`
- `changelog.md`

Ændringer uden for Markdown (`server.py`, `tests/stdio_server.py`, `tests/test_stdio.py`,
`package.json`) og denne arbejdsrapport kræver ikke ny generering.

## Resultater fra lag 2 (PR for fjernelsen)

Dato: 2026-12-04. Gren `leestott-mcp-invalid-sample-removals`.
Base: `leestott-migrate-samples-mcp-2026-07-28` ved
`1b97fd49ed6dfffbc6413ac81d1bd95d509f9261`.

Den [fjernelsesoversigt](#removal-ledger) registrerer hver faktisk sletning og dens
erstatning. Ingen SDK-opgradering, nyt undervisningseksempel eller manuel oversættelsesredigering.

### Valideringsresultater for fjernelser

Lokalt runtime-miljø: isoleret CPython 3.13.17; MCP 2.3.0, pytest 9.2.0,
PyJWT 2.15.1, python-dotenv 1.2.2, OpenAI **3.60.0**, og httpx2 **2.16.2**.
Udbyderversionen er en diagnostisk erstatning, ikke arkivets
OpenAI 3.61.0-fastlåsning; se begrænsningen nedenfor. Intet manifest blev nedgraderet.
Node 26.14.0 kører den cachelagrede Inspector 2.17.0-starter direkte med
`MCP_CATALOG_PATH` begrænset til sessionsartefakter i stedet for brugerens hjemmemappe.
Alle kommandoer nedenfor køres fra arkivets rodmappe, medmindre andet er angivet.

| Kontrol | Kommando eller dokumentation | Resultat |
| --- | --- | --- |
| Målrettet fortsættelse/auth-regressioner | `python -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning 03-GettingStarted/tests/python/test_mrtr.py 03-GettingStarted/tests/python/test_auth.py --tb=short` | 11 bestået på 4,20 s; ingen advarsler |
| Overlevende Python-testsuite for modul 03 | Samme advarselsflag med `03-GettingStarted/tests/python 03-GettingStarted/samples/python --tb=short` | 47 bestået på 39,72 s; ægte SDK-stdio/HTTP, grænsen til den direkte udbyder simuleret, ingen advarsler |
| Testindsamling, afhængigheder, syntaks | `python -m pytest -q --collect-only 03-GettingStarted/tests/python 03-GettingStarted/samples/python`; `python -m pip check`; `python -m compileall -q 03-GettingStarted` | 47 indsamlet; ingen ødelagte krav; afslutningskode 0 |
| Valg af suite og register | `python -m unittest discover -s .github/scripts -p "test_*.py" -v`; `python .github/scripts/samples_ci.py --full --report <session-artifact>` | 51 bestået; 30 eksekverbare suitemapper valgt; ingen udfaset eksempelmappe |
| Eksisterende aktuel MRTR-erstatning | `python -W error 05-AdvancedTopics/samples/advanced_client.py` | Afslutningskode 0; `Protocol: 2026-07-28 complete`, syv værktøjer, ressource/promptresultater, `beginner brief about weather`, tre observationer |
| Inspector, test-only-fixture | `node $Inspector --cli --protocol-era modern --transport stdio --method tools/list $Python 03-GettingStarted/tests/python/mrtr_fixture.py`; gentag med `--method tools/call --tool-name list_records` | Viser `record` og `list_records`; returnerer en tom liste, `isError: false`; afslutningskode 0 |
| Inspector, overlevende MRTR-server | Samme `tools/list` kommando med `05-AdvancedTopics/samples/advanced_server.py` | Syv aktuelle værktøjer; afslutningskode 0. Interaktiv elicitering blev afprøvet af SDK-klienttestene/ikke dette CLI-kald |
| Alle engelske lokale links og ankre | Skrivebeskyttet `md_link_audit.py --english` fra lag 1-sessionen med JSON-rapport i denne session | 177 engelske Markdown-filer, 1.696 lokale links, 0 manglende mål, 0 ugyldige fragmenter; 1.061 eksterne links blev ikke hentet |
| Lokale mål i hele arkivet | Koordinatorens inline-/referenceaudit i PowerShell efter klargøring af sletninger | 8.372 Markdown-filer, 36.370 kandidater til lokale destinationer, engelsk: 0 manglende; genererede oversættelser: 2.468 manglende |
| Beskyttede filer og sletninger | `git diff --cached --exit-code` for oversættelser, oversatte billeder, lektionen om hvad der er ændret og begge erstatningslektioner til modul 05; kontrol af, at alle slettede stier findes på filsystemet | Beskyttet indhold uændret; slettede mål findes ikke |

Dækning bevaret: foreløbige `input_required` og afsluttede resultater, discovery,
cachestik, fejl for ikke-understøttede versioner, manglende eliciteringsfunktionalitet,
manipuleret/udløbet tilstand, ændrede argumenter, genbrug med forkert værktøj, godkendt
subjekttilknytning, accepteret/afvist/annulleret input og identisk genafspilning.
De rå godkendelsesgentagelser bruger nu nye JSON-RPC-id'er. Eksisterende negative
wire-påstande for fjernede headere/metoder er bevaret.

### Resterende begrænsninger ved fjernelser

- **Markdown-lint er ikke fejlfri.** Standard `markdownlint-cli2` på de ti
  ændrede Markdown-filer viser 757 fund mod 747 i lag 1-baselinen
  Kun MD013 (linjelængde på 80 tegn) forekommer på tilføjede linjer, primært
  de krævede oversigtstabeller/med dokumentation; ingen nye fejl i andre regler.
  Arkivet anbefaler rimelige længder, ikke en hård grænse. Eksisterende
  formatering blev ikke omskrevet som del af dette fjernelseslag.
- **Præcist lokalt afhængighedssæt: IKKE VERIFICERET.** Den konfigurerede pakkefuldmagt
  har kun OpenAI op til version 3.60.0, så installation af det uændrede
  `openai==3.61.0` krav mislykkes. Direkte PyPI fejler TLS-håndtrykket til
  `files.pythonhosted.org`. Testkørslen med 47 tests bruger diagnostisk OpenAI 3.60.0;
  den fastslår ikke den præcise fastlåste udbyderversion. Der blev ikke brugt nogen usikker TLS-tilsidesættelse,
  ændring af indstillinger på den delte maskine eller ændring af fastlåsningen i arkivet.
- **Genererede oversættelser skal genereres igen.** De 2.468 manglende lokale
  mål består af de 2.413 mål fra baselinen plus **55 nye forældede links**:
  `translations/<language>/03-GettingStarted/02-client/README.md` linker stadig
  til `../../../../03-GettingStarted/02-client/client_example_rust.rs`.
  Den engelske klientkilde peger nu på den kørbare løsning. Generér
  alle 55 modstykker igen i stedet for at redigere dem manuelt eller beholde en ugyldig kodeomgåelse.
- **Linkomfang.** Regulærudtryksrevisionen af hele arkivet henter ikke sine 54.491
  kandidater til eksterne links eller validerer sine 981 kandidater med fragmenter.
  Den separate engelske revision validerer lokale Markdown-fragmenter, ikke alle
  oversatte ankre eller et fuldt renderet websted. Antallet af kandidater afviger fra
  den indledende revision, fordi falske positiver i inline-kode filtreres tidligere fra.
  Dette betyder nul ødelagte lokale referencer på engelsk, ikke nul i hele arkivet.
- **Uændrede eksemplers runtime-miljøer.** Rust, Java og C# blev ikke kørt lokalt;
  ingen tilsvarende SDK er installeret, og kildekoden blev ikke ændret.
  Aktive udbyderkald og cloudgodkendelse er fortsat **IKKE VERIFICERET** uden
  legitimationsoplysninger. Den nye fixture er kun til test og ikke en ny lektion, der kan implementeres.
- **Der hævdes bevidst ikke bogstaveligt nul grep-resultater.** ord for fjernede funktioner
  findes stadig i negative tests, historiske registreringer, forklaringer på udfasning,
  den beskyttede what's-changed-lektion, uforanderlige oversættelser og Apps
  -værktøjets navn. Aktive Sampling-implementeringer i lektion 14 er slettet; navnene
  blev ikke sløret for at fremtvinge et nulresultat.

### Engelske kilder til regenerering af lag 2

Regenerér disse ændrede engelske kilder på de genererede sprog, der er angivet
nedenfor; redigér ikke oversatte filer manuelt:

- `README.md`
- `study_guide.md`
- `changelog.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/02-client/README.md`
- `03-GettingStarted/10-advanced/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/15-mcp-apps/README.md`
- `03-GettingStarted/tests/python/README.md`

Afstem eller fjern forældede genererede modstykker til disse slettede kilder
via oversættelsesarbejdsgangen:

- `03-GettingStarted/14-sampling/code/python/README.md`
- `03-GettingStarted/14-sampling/solution/README.md`
- `03-GettingStarted/14-sampling/solution/python/README.md`

Denne arbejdsrapport og ikke-Markdown-fixturets/konfiguration/testfiler behøver ikke
at få regenereret oversættelser. Eksisterende genererede links kan forblive forældede
indtil arbejdsgangen køres; de fremstilles ikke som rettet i denne PR.

### Anmodning om oprydning i oversættelser: blokeret

En opfølgning anmodede om sletning af forældede oversættelser. Et tjek af sporede stier
fandt **165 reelt forældreløse oversatte filer**: de tre slettede engelske
README-stier har hver modstykker på alle 55 genererede sprog.
De 55 oversatte rod-README'er til lektion 14 har stadig en engelsk kilde (nu
erstatningsnoten), og det samme gælder de 55 klientlektioner med forældede Rust
links. Disse 110 filer skal regenereres, ikke slettes i deres helhed.

Den dokumenterede Co-op Translator-arbejdsgang findes ikke på denne branch:
`.github/workflows/` indeholder kun `samples-ci.yml`. Repositoriets aktive
liste over workflows har heller ingen workflow til oprydning i oversættelser. Derfor/kunne
automatisk oprydning ikke køres. Ingen manuelle ændringer af genererede filer eller
omvej med et sletningsscript blev brugt. Vedligeholderne af repositoriet skal gendanne
den godkendte oversættelsesproces for at afstemme de 165 forældreløse filer og
regenerere de berørte kilder; denne PR hævder ikke, at det er sket.

## Resultater for lag 3 (funktions-PR)

Dato: 2026-12-04. Nye eksempler bruger repositoriets eksisterende målpins i stedet
for at nedgradere til minimumsversionerne med første understøttelse. Ingen genererede oversættelser er redigeret.

### Tilstandsløst kerneeksempel

Tilføjet [03.17](../03-GettingStarted/17-stateless-core/README.md) med Python-
TypeScript- og C# servere og SDK-klienter. To uafhængige HTTP-lyttere
deler et afgrænset lager i processen; en tredje lytter videresender round-robin.
Dette demonstrerer handles på tværs af lyttere, ikke holdbar lagring i separate processer.
Alle lyttere er begrænset til loopback. Offentlige undervisningsoplysninger er ikke ægte
godkendelsesoplysninger, og `clientInfo` leverer aldrig ejeren.

| Implementering | Nye pins | Bygge-/og kørselsbevis | Inspector 2.17.0, moderne STDIO |
| --- | --- | --- | --- |
| Python | mcp 2.3.0; uvicorn 0.54.0; httpx2 2.17.0 | Fem tests bestod på Python 3.13.17 med `-W error`; den lokale httpx2 var 2.16.2, så HTTP-validering med præcis pin er **IKKE VERIFICERET** | `tools/list` og `tools/call create_basket` bestod i det samme diagnostiske miljø |
| TypeScript | modulær klient/server/core 2.4.0; node adapter 2.1.2; zod 4.6.7; TypeScript 6.0.3 | `npm run build`; fem tests bestod på Node 26.14.0 | `tools/list` og `tools/call create_basket` bestod |
| C# | ModelContextProtocol / AspNetCore 2.4.0; net10.0 | SDK 10.0.404-build: nul advarsler/fejl; fem tests bestod | `tools/list` og `tools/call create_basket` bestod |

Kommandoerne findes i README-filen for hvert sprog. Den fælles testdriver, som kun bruger standardbiblioteket,
udfører faktiske SDK-implementeringer og registrerer faktisk HTTP-trafik fra SDK-klienter.
Den verificerer opdagelse, metadata på hver anmodning, matchende routing
headere, `complete`, private/værktøjslistehint med TTL nul, stabil værktøjsrækkefølge,
ikke-understøttet version (`-32022`), manglende metadata (`-32602`), navngivet-header-
uoverensstemmelse (`-32020`), fortsættelse på tværs af replikaer, afvisning af forkert ejer, ikke-tilladte
dokumentnøgler, idempotente tilføjelser og afvisning ved den lokale HTTP-grænse.
Nye STDIO-processer tester afvisning af åbningsversion uafhængigt.

Gennemgangen fandt en TypeScript-gatewayfejl, som blev skjult af testoptagerens
normalisering af headers. Direkte chunked-anmodninger genskabte HTTP 500 før
rettelsen. Gatewayen fjerner nu den indgående `Transfer-Encoding` header
sammen med `Content-Length` før den videresender sin bufferlagrede body med `fetch`.
Den fælles test på tværs af replikaer sender ægte chunked-anmodninger om oprettelse og fortsættelse
direkte gennem alle tre gateways, uden optageren.

Gendannelse af den præcise Python-pin mislykkedes mod den konfigurerede proxy, fordi den stopper
ved httpx2 2.16.2. Et sikkert nyt forsøg mod PyPI fandt 2.17.0, men TLS
handshaket til files.pythonhosted.org mislykkedes. Pins blev ikke sænket, og TLS-verificering
blev ikke deaktiveret. CI med præcis pin bestod efterfølgende, som anført nedenfor. Inspectors C# nedlukningslogge
omfatter annullering af dets automatiske abonnement; kommandoerne afsluttes med kode nul.
Dette er ikke en udfasningsadvarsel eller en testet lektion om abonnementer.

### Eksempel med flere rundrejser

Tilføjet [03.18](../03-GettingStarted/18-multi-round-trip/README.md) på de samme tre
sprog med de samme SDK-/og runtime-pins. Det skrivebeskyttede `preview_note` værktøj
anmoder om et ikke-følsomt stilvalg. Python/og TypeScript viser eksplicitte gentagelser;
C# bruger SDK'ets inputhandler. Alle klienter afventer et valg.

| Implementering | Tilstandsbeskyttelse og håndtering af funktioner | Bygge-/og kørselsbevis | Inspector 2.17.0 |
| --- | --- | --- | --- |
| Python | SDK `RequestStateSecurity`, tilfældig nøgle, binding til den kaldende/anmodning, TTL på ti minutter; eksplicit kontrol af formularkapacitet | Fem tests bestod med `-W error`; lokal httpx2 2.16.2 betyder, at validering med præcis 2.17.0 er **IKKE VERIFICERET** | Opdagelse via moderne STDIO og `tools/list` bestod |
| TypeScript | SDK-signeret codec, tilfældig nøgle, binding til den kaldendes/metode, kontrolleret værktøjs-/topic, TTL; SDK'et kontrollerer hver ny inputanmodning | Bygning bestod; fem tests bestod | Opdagelse via moderne STDIO og `tools/list` bestod |
| C# | Flygtig, tidsbegrænset databeskyttelse, binding til den kaldendes/metode-/værktøjs-/topic; eksplicit undtagelse for kapacitet | Bygning: nul advarsler/fejl; fem tests bestod | Opdagelse via moderne STDIO og `tools/list` bestod |

Dækningen omfatter rå `input_required` og `complete` resultater, manglende/URL-baseret
formularkapacitet, gentagne kontroltjek af promptkapacitet, accept/afvisning/annullering, ugyldig
stil, manglende svar, ændret tilstand, udløb, anden kaldende/topic og
sikker genafspilning af den skrivebeskyttede forhåndsvisning. Faktiske SDK-klienter afprøves over
STDIO og HTTP, herunder afvisning/annullering/ukendt input. Registreret HTTP
trafik beviser nye gentagelses-id'er, præcist tilstandsekko, uændrede argumenter,
`inputResponses`, formularkapaciteter, metadata og routing-headere.
Inspector-kørslerne demonstrerer opdagelse, **ikke** interaktiv fuldførelse.

Python og C# afviser manglende formularkapacitet ved hvert værktøjskald. TypeScript
kontrollerer en ny inputanmodning; et fuldstændigt resultat efter et eksisterende svar behøver ikke
endnu et inputkapacitetstjek. Intet sprog behandler tilstandsintegritet som
håndhævelse af engangsbrug. TypeScript-tokens er signerede, ikke krypterede. Alle nøgler
er lokale for processen; der hævdes ikke at være testet nogen produktionsidentitet, varig nonce-lagring, distribueret
nøgletjeneste eller ekstern udbyder.

### Resterende mangler og valideringsgrænser

- P1-implementering og paritet for de primære sprog er på plads. Præcis eksekvering af Python-afhængigheder
  er fortsat en lokal miljøblokering, ikke et SDK-hul;
  Linux-CI med præcis pin for begge nye Python-eksempler bestod efterfølgende.
  Linux-CI for lag 2 installerede separat mcp 2.3.0 og bestod 47 fælles tests
  ([kørsel 47383895934](https://github.com/microsoft/mcp-for-beginners/actions/runs/47383895934));
  det er ikke bevis for disse nye eksempler eller httpx2 2.17.0.
- P2-abonnementer, Tasks, OpenTelemetry-propagation, avancerede JSON Schema-
  øvelser, isolation af cachehits og yderligere paritet mellem Apps-/godkendelsessprog er udskudt.
  Eksisterende TypeScript-Apps-/CIMD-eksempler duplikeres ikke.
  Begrænsningen i Java 2.2's udvidelse af moderne klienter er fortsat det særskilt
  fastslåede hul i udgivelsesnoterne; der blev ikke udledt nye påstande om SDK'er, der ikke understøttes.
- Begge eksempelfamilier er registreret i den eksisterende mekanisme for eksempel-CI. Fælles
  driverændringer vælger alle seks eksempler; lektionsspecifikke tests vælger de
  tilsvarende tre sprogvarianter. Vælgersuiten består 53 tests.
- Alle otte nye README-filer består markdownlint-cli2 0.24.2 med MD013 deaktiveret,
  fordi dette repository ikke har en fast linjegrænse. Afhængighedernes
  `node_modules` dokumentation er udeladt.
- Engelske lokale mål og overskriftsfragmenter kontrolleres separat fra
  eksterne URL'er og genererede oversættelser. Gennemgangen af de klargjorte kilder kontrollerede
  185 engelske filer og 1.748 lokale links: nul manglende mål og nul ugyldige
  fragmenter; 1.087 eksterne links blev ikke hentet. Ekstern HTTP-tilgængelighed og
  reparation af genererede oversættelser er fortsat **IKKE VERIFICERET** her; blokeringsproblemet for oprydning i lag 2
  gælder stadig. Der fremsættes ingen påstand om nul ødelagte links i hele repositoriet.
- Den gentagne mønsterkontrol af sporede filer finder stadig historiske forklaringer,
  negative tests, eksisterende kompatibilitetsindhold og genererede oversættelser.
  Nye servere implementerer ikke fjernede operationer; fraværsassertionerne i den
  fælles driver er tilsigtede. Den historiske oversigt er ikke slettet for at
  fremtvinge et bogstaveligt resultat med nul fund.

### Sikkerhedsopfølgning

Gennemgangen af åbne issues fandt ingen almindelige åbne issues, der rapporterede en sikkerhedsfejl.
Dependabot-advarslerne 1599/og 1601 identificerer `python-dotenv==1.2.1` i Python-
modelklient- og afgrænsede godkendelsesløsninger. En separat commit pinner begge til 1.2.2,
den første rettede udgivelse for
[GHSA-mf9w-mj56-hr94 / CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
De seks målrettede modelklient-/og godkendelsestests bestod med advarsler behandlet som fejl.
Disse eksempler indlæser dotenv-filer; brug af de berørte omskrivnings-API'er fra sikkerhedsadvarslen
blev ikke fundet, så der hævdes ikke, at eksemplerne kan udnyttes.

Aktive GitHub-kontroller viser, at 1599/og 1601 stadig er åbne, indtil denne rettelse når standard-
branchen og scannes igen. Advarslerne 1602/og 1603 er nu rettet, efter at fjernelsen i lektion 14
nåede main; 1310 er allerede rettet. Ingen advarsler blev manuelt afvist.

Den endelige npm-gendannelse afslørede også to transitive `cross-spawn` sikkerhedsadvarsler i
begge nye TypeScript-lockfiler: kritisk
[GHSA-ghv9-86vm-4v8m](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
og høj [GHSA-m6qr-m48x-3xhh](https://github.com/advisories/GHSA-m6qr-m48x-3xhh).
Begge påvirker den løste version 7.0.6 og er rettet i 7.1.0. Eksempelklienterne
starter rettede eksekverbare filer i stedet for at acceptere vilkårlige kommandoer;
afhængighedsfundet er ikke en påstand om en påvist udnyttelse af eksemplerne.

Det konfigurerede npm-spejl mangler 7.1.0, og TLS til det direkte npm-register mislykkedes.
I overensstemmelse med den eksisterende konvention fra lektion 3.05 tilsidesætter begge nye manifester nu
`cross-spawn` med upstream-udgivelsesarkivet 7.1.0 ved den uforanderlige commit
`515dc55a97592a3d96745b8ed47d084baff00f1f`. Det annoterede udgivelsestag blev kontrolleret
via GitHub; tagget er ikke GPG-verificeret. npm genererede lock-posterne og
SHA-512-integritetsværdierne, og `npm ci` verificerede arkivet. `npm ls cross-spawn`
rapporterer kun 7.1.0 i hvert eksempel. Begge bygninger og alle ti TypeScript-tests
bestod igen. MCP SDK-pins er uændrede.

En efterfølgende `npm audit --json` mislykkedes med HTTP 429 ved den konfigurerede audit-
proxy. Audit af det andet eksempel blev ikke forsøgt efter den hastighedsbegrænsning.
Derfor er en ny fuld npm-audit **IKKE VERIFICERET**, og der hævdes ikke nul sårbarheder
; de to konkrete intervaller i sikkerhedsadvarslerne og den rettede upstream-version blev
verificeret uafhængigt via GitHub.

### CI-bevis efter åbningen af funktions-PR'en

[Kørsel 47389520063](https://github.com/microsoft/mcp-for-beginners/actions/runs/47389520063)
blev gennemført med succes ved revision `271314b463f09e460101b68ab10130c1373491f5`,
før den separate opfølgning på cross-spawn. Alle seks nye eksempeljobs bestod.
Python-jobbet for det tilstandsløse eksempel `145239511138` installerede `httpx2==2.17.0` og bestod
fem tests på 5.978s; MRTR-jobbet `145239511018` installerede den samme præcise pin og
bestod fem tests på 9.536s. Dette afklarer eksekvering med præcis pin for de
uændrede Python-kilder uden at skjule begrænsningen ved det lokale spejl.
Det fælles Python-job `145239515462` installerede dotenv 1.2.2 og bestod 47 tests.
De efterfølgende TypeScript-ændringer, som kun vedrører afhængigheder, blev bygget og testet igen
lokalt; denne tidligere CI-kørsel er ikke bevis for deres endelige lockfiler.

### Engelske kilder til regenerering af lag 3

- `README.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/17-stateless-core/README.md`
- `03-GettingStarted/17-stateless-core/solution/python/README.md`
- `03-GettingStarted/17-stateless-core/solution/typescript/README.md`
- `03-GettingStarted/17-stateless-core/solution/dotnet/README.md`
- `03-GettingStarted/18-multi-round-trip/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/python/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/typescript/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/dotnet/README.md`
- `study_guide.md`
- `changelog.md`

Arbejdsrapporten og kode/konfigurations/testfiler kræver ikke oversættelse.
Fjernelseslaget er allerede blevet flettet ind via PR 1353; funktions-PR'en er rettet mod main
uden rebase eller at inkludere sletningerne igen.

## Opdeling af PR'er og regenerering af oversættelser

1. `chore(samples): migrate to MCP spec 2026-07-28`: denne oversigt, resterende
   migreringer, afhængige tests/dokumentation og faktiske valideringsresultater.
2. `chore(content): remove samples invalid under MCP 2026-07-28`: fjernelser inden for det godkendte omfang
   erstatningsnoter, links og registreringer af testpakker; angiv begrundelser.
3. `feat(samples): add MCP 2026-07-28 samples`: P1-eksempler først, én commit pr.
   nyt eksempel, kørbar sprogparitet, derefter kun P2, hvor det understøttes og er verificeret.

Hver PR skal indeholde de relevante tabeller, faktiske versionsændringer (herunder
"ingen", hvis de fastlåste versioner allerede stemmer overens), kørselsresultater, uafklarede mangler og de
præcise engelske filer, der kræver regenerering af oversættelser.
Senere PR'er afhænger af det foregående lag; indarbejd ikke nyt indhold, før
fjernels laget er blevet gennemgået. Flet ikke nogen PR automatisk.

Den faktiske liste over engelske kilder i lag 1 findes under
[Resultater for lag 1](#english-files-needing-translation-regeneration); lag 2's
liste findes under [Resultater for lag 2](#english-sources-for-layer-2-regeneration).
Lag 3 skal tilføje sin egen `git diff --name-only` liste. De tilsvarende genererede
sprog er: ar, bg, bn, cs, da, de, el, en, es, et, fa, fi, fr, he, hi, hr,
hu, id, it, ja, km, kn, ko, lt, ml, mr, ms, my, ne, nl, no, pa, pcm, pl, pt-BR,
pt-PT, ro, ru, sk, sl, sr, sv, sw, ta, te, th, tl, tr, uk, ur, vi, zh-CN,
zh-HK, zh-MO, zh-TW.

Det kan også være nødvendigt at regenerere engelske migreringer, der går forud for dette øjebliksbillede:
2.896 tilsvarende oversættelser indeholder stadig protokolterminologi. Dette tal er
en markering i oversigten, ikke et bevis på, at alle disse oversættelser er forkerte.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->