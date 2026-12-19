# MCP 2026-07-28-migreringsoversikt

Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Oversiktsdato:** 2026-12-04.
**Grunnlinje:** `752147d06c4577ba597d187625e29159ffa7b783`.
**Status:** oversikt med migrering i lag 1, fjerning i lag 2 og eksempelresultater i lag 3;
ikke et sertifikat på at hele repositoriet er ferdigstilt.
Lag 1 (migrerings) resultater er registrert i
[Resultater for lag 1](#layer-1-outcomes-migration-pr). Faktiske slettinger er registrert
i [fjerningsloggen](#removal-ledger) og
[resultater for lag 2](#layer-2-outcomes-removal-pr). Nye kjørbare eksempler og
gjenstående mangler er registrert i [resultater for lag 3](#layer-3-outcomes-feature-pr).

## Omfang og metode

Før noen filer i repositoriet ble redigert, ble alle 13 887 sporede stier kartlagt.
Tekstfiler, inkludert alle sporede oversettelser, ble søkt gjennom etter forespurt
versjon, livssyklus, Roots, Sampling, Logging, transport, Tasks og mønstre for fremdrift
. Avhengighetsmanifestene ble kartlagt uavhengig av søkeordtreff.
Oversikten fant 77 manifester, 160 engelske leksjons-/eksempel-README-er eller modul-
Markdown-elementer, 156 engelske filer som samsvarer med gamle eller nye protokollbegreper, og
2 896 samsvarende oversatte filer i 55 språkkataloger.
Dette er filantall, ikke antall ødelagte eksempler.

Søkene omfattet `2025-11-25`, `protocolVersion`, `MCP-Protocol-Version`,
`initialize`, `notifications/initialized`, `Mcp-Session-Id`, øktlagre,
klebrig ruting, `roots/list`, `list_roots`, `listRoots`, roots-tilbakekall/endrings
varsler, `sampling/createMessage`, `create_message`, `createMessage`,
`sampling_callback`, `logging/setLevel`, `set_logging_level`,
`ctx.log/debug/info/warning/error`, `send_log_message`, `notifications/message`,
`ping`, `send_ping`, ressursabonnementer, `Last-Event-ID`, `tasks/result`,
`tasks/list`, `-32002`og fremdrift fra klient til server.
Utvidelsessettet omfattet også notatbøker, skript, manifester og låsefiler.

De fleste eksemplene er allerede portert i tidligere endringer. Et samsvarende ord er ikke
bevis på eldre virkemåte på ledningen. For eksempel bekrefter negative tester at en fjernet
header mangler; Apps-leksjonen har et vanlig verktøy kalt `ping`; og Java
bruker `initialize` for en nøkkelgenerator. Ingen av dem er en protokollbasert keep-alive.

## Autoritative kilder og avvik fra forespørselen

Les før eksemplene klassifiseres:

- [Endelig endringslogg](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Register over utdaterte funksjoner](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Blogginnlegg om utgivelseskandidaten](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)
- [Utfasingsvarsler for Python SDK](https://py.sdk.modelcontextprotocol.io/deprecated/)
- [Eksisterende migreringsleksjon](../01-CoreConcepts/mcp-2026-07-28.md)
- [Endelige versjoneringsregler](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Endelige MRTR-regler](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Tasks-utvidelsen](https://modelcontextprotocol.io/extensions/tasks)

| Forespurte funksjonsgrupper | Bekreftet status og konsekvens for implementeringen |
| --- | --- |
| Håndtrykk, protokolløkt-header, protokollbasert keep-alive | Fjernet fra den moderne kjernen; behold negative tester og tilsiktet kompatibilitetsdokumentasjon, ikke aktiv anbefalt bruk. |
| Roots-, Sampling- og Logging-funksjoner | Utdatert, ikke fjernet; tidligste mulige fjerning er en revisjon på eller etter 2027-07-28. Ikke innfør dem i nye eksempler. |
| Erstatning for Sampling | Det normative registeret anbefaler direkte leverandør-API-er. MRTR endrer leveringen av Sampling-nyttelasten, som fortsatt er utdatert; det gjør ikke Sampling til en aktiv, ikke-utdatert funksjon. Foretrekk eksisterende eksempler med direkte leverandørintegrasjon. |
| Elicitation | Bruk MRTR. Endelige `inputRequests` verdier inneholder `method` og `params`; ikke kopier det utdaterte `type`/`schema` formatet fra RC-bloggen. |
| Erstatning for Roots | Bruk eksplisitte verktøyargumenter, ressurs-URI-er eller serverkonfigurasjon. En innebygd Roots-forespørsel er kompatibilitetsstøtte, ikke den foretrukne nye utformingen. |
| Forespørselsmetadata | Protokollversjon og klientfunksjoner er påkrevd; klientidentitet er BØR, ikke MÅ. Send identitet i disse eksemplene. Det er ikke autentisering. |
| Oppdaging og HTTP-ruting | Implementer oppdaging; gjenspeil metode og protokollversjon i HTTP-headere. `Mcp-Name` gjelder navngitte operasjoner, ikke ukritisk alle RPC-er. |
| Resultater og cachehint | Vanlige kjerneresultater bruker `complete`; MRTR bruker `input_required`. Cachelagrede, fullførte oppdagings-/liste-/leseresultater krever `ttlMs` og `cacheScope`; ikke alle resultater kan mellomlagres. |
| Tasks | Utvidelsen innfører `resultType: "task"`. Behold dette i stedet for å tvinge alle svar til `complete`. Bruk get/update/cancel; fjernede list/resultatoperasjoner er ikke erstatninger. |
| Varsler og strømming | Bruk POST-svarabonnementer som er aktivert ved samtykke, for endringer. Fremdrift går fra server til klient og er knyttet til forespørselen. Ingen frittstående GET eller avspilling av hendelser/for å gjenoppta. |
| Logger | Foretrekk språkenes logging til stderr og OpenTelemetry. Protokollogging per forespørsel er fortsatt utdatert kompatibilitetsatferd, ikke et nytt eksempel på observerbarhet. |
| Autorisasjon og skjemaer | Valider en eventuell utsteder før kodeinnløsning; knytt legitimasjon til utstederen; foretrekk CIMD/forhåndsregistrering fremfor DCR. Bruk faktisk støtte for JSON Schema 2020-12, inkludert lokale referanser og avgrenset validering. |
| Revisjon med bokstavelig null treff | Uforenlig med oversettelser som skal beholdes, den påkrevde historiske migreringsrapporten/merknader, negative tester og gyldige innebygde kompatibilitetsnyttelaster. Rapporter råtreff og klassifiser hvert unntak; ikke slett nyttige tester eller skriv om historikken for å fremtvinge null treff. |

Registerets uttalelse om utdaterte funksjoner, om at ingen funksjoner er fjernet, *under
livssykluspolicyen* opphever ikke de inkompatible fjerningene i endringsloggen.
Den endelige spesifikasjonen, ikke den historiske bloggen om utgivelseskandidaten, er gjeldende.

## SDK-støtte

Versjonsmerknader ble kontrollert i stedet for å utlede protokollstøtte fra en hoved
versjon. Støttegulvet og repositoriets testede/fastlåste målversjon er separate.
Behold de gjeldende målversjonene som kreves av [AGENTS.md](../AGENTS.md), i stedet for å
nedgradere allerede migrerte eksempler til en første støttende utgave.
Ingen eksempler er ELDRE bare fordi en lokal kompilator eller pakkespeiling mangler.

| SDK | Første stabile støtte bekreftet av utgivelsesdokumentasjon | Eksisterende målversjon i repositoriet | Merknader |
| --- | --- | --- | --- |
| Python | [2.0.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.0.0) | 2.3.0 | Bruk `MCPServer` og moderne `Client`; undersøk faktisk oppdagings-trafikk. |
| TypeScript/JavaScript modulær SDK | [2.0.0 core](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol%2Fcore%402.0.0) og samsvarende modulære pakker | 2.4.0; Node-adapter 2.1.2 | Den gamle monolittiske/utdaterte adapteren er ikke målversjonen. Pakker har uavhengige adapterversjoner. |
| C# | [2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | 2.4.0, net10.0 | Bekreft oppdaging/og forhandling per forespørsel, ikke bare pakkehenvisninger. |
| Java | [2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | 2.2.0 | Bruk `io.modelcontextprotocol.modern`. Versjonsmerknadene sier uttrykkelig at moderne klientutvidelser ennå ikke støttes. |
| Spring AI | [2.1.0, bekreftet støttende utgave](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) | 2.1.0 | Eksplisitt `MODERN` finnes i serverkonfigurasjoner. Tidligste støttende utgave er ikke uavhengig fastslått. |
| Rust | [rmcp 3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | 3.12.1 | `serve()` velger alene fortsatt den gamle livssyklusen; bruk eksplisitt oppdagingslivssyklus. |
| Inspector | [2.17.0, gjeldende stabil utgave](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0) | 2.17.0 | Utgaven inneholder sikkerhetsrettinger. Ikke erstatt den med en eldre standardversjon fra et speil. |

## Eksempeloversikt og beslutninger

Stier med klammeparenteser angir søskenmapper, ikke flere uundersøkte prosjekter.
`ok` betyr at det ikke ble funnet aktiv forbudt bruk i den statiske oversikten; kjøring
forblir **IKKE VERIFISERT** inntil det er registrert nedenfor. En støttet SDK-versjon er ikke en
påstand om at alle valgfrie utvidelser er implementert. Delte testmanifester arver
SDK-en til eksempelet de tilhører; eksempler som bare bruker sky-SDK-er, bruker ikke MCP-server-SDK-er.

| fil/mappe | leksjon | språk/SDK | funksjoner som brukes | status (fjernet/utdatert/OK) | støtter SDK-en 2026-07-28? (J/N + versjon) | beslutning (MIGRER / FJERN / ELDRE / BEHOLD) |
| --- | --- | --- | --- | --- | --- | --- |
| `02-Security/samples/cimd-dcr-auth` | Sikkerhet | TypeScript modulær SDK | Moderne HTTP, CIMD, utstederkontroller, eksplisitt DCR-kompatibilitet | OK | J, 2.4.0 | BEHOLD |
| `03-GettingStarted/01-first-server/solution/{dotnet,java,python,rust,typescript}` | Første server | C#, Spring AI, Python, Rust, TypeScript | Oppdaging, verktøy, stdio/HTTP, metadata | OK | J, 2.4.0 / 2.1.0 med Java 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | BEHOLD |
| `03-GettingStarted/02-client/solution/{dotnet,java,python,rust,server,typescript}` | Klient | C#, Java, Python, Rust, TypeScript | Moderne oppdaging og kalkulatorkall | OK | J, 2.4.0 / 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | BEHOLD |
| `03-GettingStarted/02-client/client_example_{csharp.cs,java.java,python.py,typescript.ts}` | Klientoversikter | C#, Java, Python, TypeScript | Moderne klienteksempler dekkes av testpakkene | OK | J, målversjoner fastsatt av tilhørende testpakke | BEHOLD |
| `03-GettingStarted/02-client/client_example_rust.rs` | Foreldreløs klientoversikt | Rust | Utdatert `serve()` og ikke-eksisterende søskensti for kalkulator | fjernet | J, rmcp 3.12.1 støtter erstatningen | FJERN: fullført i lag 2; duplikat av kjørbar Rust-løsning |
| `03-GettingStarted/03-llm-client/solution/{dotnet,java,python,rust,typescript}` | Modellklient | C#, Java, Python, Rust, TypeScript | Direkte leverandørintegrasjon og verktøydistribusjon | OK | J, tilhørende manifester bruker gjeldende målversjoner | BEHOLD |
| `03-GettingStarted/04-vscode/solution` | VS Code | Vertskonfigurasjon | Start lokal kalkulator | OK | J, refererte moderne servere; vertsstøtte separat | BEHOLD |
| `03-GettingStarted/05-stdio-server/solution/{dotnet,python}` | Stdio | C#, Python | Moderne lokal transport | OK | J, 2.4.0 / 2.3.0 | BEHOLD |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Stdio | TypeScript | Gjeldende modulær server, men utdatert pakkebeskrivelse | OK | J, 2.4.0 | MIGRER: rett spesifikasjonsmerket og verifiser den kjørbare filen. **Fullført i lag 1:** `package.json` beskrivelsen sier nå 2026-07-28; bygging, rå stdio-trafikk og Inspector 2.17.0 verifisert (se resultater) |
| `03-GettingStarted/06-http-streaming/solution/{dotnet,python}` | Strømbar HTTP | C#, Python | Fremdrift knyttet til forespørsel og tilstandsløse kall | OK | J, 2.4.0 / 2.3.0 | BEHOLD |
| `03-GettingStarted/06-http-streaming/solution/java/{calculator-client,calculator-server}` | Strømbar HTTP | Java/Spring AI | Moderne klient, MODERN server, fremdrift | OK | J, 2.2.0 / Spring AI 2.1.0 | BEHOLD |
| `03-GettingStarted/06-http-streaming/solution/rust/{calculator-httpclient,calculator-httpserver}` | Strømbar HTTP | Rust | Eksplisitt oppdaging, tilstandsløs HTTP | OK | J, 3.12.1 | BEHOLD |
| `03-GettingStarted/07-aitk/solution` | Oppgavetildeling for verktøysett | Python-oversikt | Kvadratrotverktøy for kalkulator | OK | J, referert Python 2.3.0-løsning | BEHOLD |
| `03-GettingStarted/10-advanced/code/{python,typescript}` | Avansert server | Python/TypeScript | Skjemaer og lavnivåverktøybehandlere | OK | J, 2.3.0 / 2.4.0 | BEHOLD |
| `03-GettingStarted/11-simple-auth/code/basic/{python,typescript}` | Lokal bearer-autentisering | Python/TypeScript | Beskyttet moderne endepunkt | OK | J, 2.3.0 / 2.4.0 | BEHOLD |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/{python,typescript}` | JWT-lab | JWT-biblioteker, ingen MCP SDK | Øvelser i tokenverifisering | OK | J via tilhørende moderne auth-eksempler; ingen frittstående MCP-avhengighet | BEHOLD |
| `03-GettingStarted/11-simple-auth/solution/{python,typescript}` | Omfangsbegrenset autentisering | Python/TypeScript | JWT-tilgangstokener og moderne verktøy | OK | J, 2.3.0 / 2.4.0 | BEHOLD |
| `03-GettingStarted/14-sampling/code/python` | Modellforespørsler som eies av klienten | Python | MRTR som bygger inn utdatert Sampling, leverandørtilbakekall, direkte LLM-sammenligning | utdatert | J, 2.3.0; ikke et unntak for manglende SDK-støtte | FJERN: fullført i lag 2; erstatninger med direkte leverandørintegrasjon og elicitation er lenket |
| `03-GettingStarted/14-sampling/solution/python` | Tildeling av produktbeskrivelse | Python | Samme utdaterte Sampling-nyttelast via MRTR | utdatert | Y, 2.3.0 | FJERN: gjort i lag 2; nyttige læringspunkter beholdes i erstatningsmerknaden |
| `03-GettingStarted/15-mcp-apps/{assignment/typescript/my-app,code/typescript/my-app,ext-apps/examples/basic-host}` | MCP Apps | TypeScript; ext-apps | UI-ressurser, sandkasseisolert vert, appverktøykall | ok | Y, kjerne 2.4.0; ext-apps 2.0.4 | BEHOLD; skill applikasjonsverktøynavnet fra fjernet kjerne-RPC |
| `03-GettingStarted/15-mcp-apps/code/typescript` | Appstarter | npm-innpakning | Start underprosjekt | ok | Y via underprosjektets manifest | BEHOLD |
| `03-GettingStarted/16-foundry-toolbox/python` | Foundry Toolbox | Python/provider-SDK | Oppdagelse av Toolbox mot ekstern tjeneste | ok | Y, MCP 2.3.0; aktiv tjeneste ikke verifisert | BEHOLD |
| `03-GettingStarted/samples/{csharp,java/calculator,javascript,python,rust,typescript}` | Kalkulatorer | Alle de seks hovedspråkene | Verktøy, oppdagelse, moderne transporter | ok | Y, gjeldende målpinner | BEHOLD |
| `03-GettingStarted/tests/{dotnet,javascript,python}` | Delte kontroller | C#, Node, Python | Positiv moderne atferd og negative påstander om fjernede metoder | ok | Y, pinner for den tilhørende eksempelkoden | FLYTT bare tester som er koblet til endrede/fjernede eksempler; behold negative påstander |
| `04-PracticalImplementation/samples/csharp/{src/AppHost,src/Calculator,src/ServiceDefaults,tests}` | Praktisk utrulling | C#/Aspire | Moderne HTTP og tjenestestandarder | ok | Y, MCP 2.4.0; infrastrukturprosjekter har ingen MCP-avhengighet | BEHOLD |
| `04-PracticalImplementation/samples/java/containerapp` | Innholdssikkerhet | Java/LangChain4j | Moderne verktøykall og ekstern sikkerhetsleverandør | ok | Y, moderne klient konfigurert; leverandøren krever legitimasjon | BEHOLD |
| `04-PracticalImplementation/samples/{javascript,typescript,python}` | Praktiske servere | JavaScript, TypeScript, Python | Moderne verktøy/ressurser/prompter | ok | Y, 2.4.0 / 2.3.0 | BEHOLD |
| `04-PracticalImplementation/pagination` | Paginering | Python | Begrensede oppføringer og markører | ok | Y, delt Python 2.3.0-testpakke | BEHOLD |
| `05-AdvancedTopics/samples` og rotens krav | Delt avansert testpakke | Python | Eksplisitte håndtak, MRTR-elicitering, fremdrift, direkte leverandør, køtransport | ok | Y, 2.3.0 | BEHOLD; utvid språkdekningen separat |
| `05-AdvancedTopics/mcp-root-contexts` | Eksplisitt kontekst | Delt Python-testpakke | Eksplisitte argumenter/ressurser og autoriserte håndtak, ikke Roots-funksjonalitet | ok | Y, 2.3.0 | BEHOLD: allerede en nyttig erstatning |
| `05-AdvancedTopics/mcp-sampling` | Direkte generering fra leverandør | Delt Python-testpakke | Provider Responses API, ikke protokollens Sampling | ok | Y, 2.3.0 | BEHOLD: erstatning anbefalt av registeret |
| `05-AdvancedTopics/mcp-oauth2-demo` | OAuth | Java/Spring AI | MODERNE beskyttet server | ok | Y, 2.2.0 / 2.1.0 | BEHOLD |
| `05-AdvancedTopics/web-search-mcp` | Nettsøk | Delt Python-testpakke | Søkeverktøy og direkte leverandørkall | ok | Y, 2.3.0 | BEHOLD |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Agentintegrasjon | Python/notatbok | Lokal MCP-bro og skygrense | ok | Y, delt 2.3.0-pinne; aktiv tjeneste ikke verifisert | BEHOLD |
| `05-AdvancedTopics/mcp-foundry-toolbox/{python,dotnet/Caller,dotnet/HostedAgent,dotnet/tests}` | Vertet agent | Leverandør/agent-SDK-er | Godkjenning av ekstern verktøykasse og verktøysøk | ok | Ingen direkte MCP-server-SDK; ekstern protokoll ikke verifisert | BEHOLD, ta uttrykkelig vare på forbehold om tjenesteversjon |
| `06-CommunityContributions/samples/python` | CSV-bidrag | Python | Moderne verktøy og begrenset CSV-inndata | ok | Y, 2.3.0 | BEHOLD |
| `07-LessonsfromEarlyAdoption/samples/python` | Scenarier for tidlig bruk | Python | Moderne verktøy og tester isolert fra leverandør | ok | Y, 2.3.0 | BEHOLD |
| `08-BestPractices/samples/python` | Beste praksis | Python | Validering av verktøy, begrenset atferd, moderne metadata | ok | Y, 2.3.0 | BEHOLD |
| `08-BestPractices/reliability-sidecars/python` | Sidevogn for pålitelighet | Python, ingen MCP-avhengighet | Applikasjonsnivåbaserte nytt forsøk og idempotens | ok | Ingen SDK for ledningen; kan brukes sammen med moderne servere | BEHOLD |
| `09-CaseStudy/docs-mcp/solution/python` | Dokumentasjonshenting | Python | Moderne dokumentasjonsverktøy og studieplaner | ok | Y, 2.3.0 | BEHOLD |
| `09-CaseStudy/docs-mcp/solution/scenario3` | Redigeringsprogramdokumentasjon | Verts­konfigurasjon | Ekstern server i VS Code | ok | Ekstern vert/serveratferd ikke verifisert | BEHOLD |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/{lab2/code,lab3/code/weather_mcp,lab4/code/github_mcp_server}` og rotens pyproject | Arbeidsflytlaboratorier | Python | Nettleser/vær/GitHub-verktøy, oppdagelse, eksplisitte godkjenninger | ok | Y, 2.3.0 | BEHOLD |
| `11-MCPServerHandsOnLabs/solution` og requirements-test | Database/RAG-laboratorier | Python | Moderne verktøy, MRTR, utdatert protokollkall for logging | utdatert | Y, 2.3.0 | FLYTT loggutdata til stderr og oppdater avhengige kontroller/dokumenter. **Gjort i lag 1:** `sales_summary` logger til stderr via `logging`; ledningstest, fem README-filer for laboratoriene og `VALIDATION.md` oppdatert (se resultater) |
| `00-Introduction`, `01-CoreConcepts`, `02-Security`, `03-GettingStarted`, `04-PracticalImplementation`, `05-AdvancedTopics`, `06-CommunityContributions`, `07-LessonsfromEarlyAdoption`, `08-BestPractices`, `09-CaseStudy`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit`, `11-MCPServerHandsOnLabs`, `12-tooling` engelsk undervisningstekst | Læreplan | Dokumentasjon og innebygde kodeutdrag | Gjeldende forklaringer samt historiske/referanser til foreldelse | ok | Bruk tabellen for tilhørende SDK på kodeutdragene | FLYTT gjenværende anbefalinger/kun navigasjon; behold presise advarsler |
| `01-CoreConcepts/mcp-2026-07-28.md` | Hva er endret | Historisk sammenligning | Tilsiktet før/etter-eksempler på ledningen | ok | Ikke et kjørbart eldre eksempel | BEHOLD; slett aldri |
| `AUDIT_REPORT.md`, `REMEDIATION_REPORT.md`, `changelog.md` | Historisk dokumentasjon | Dokumentasjon | Tidligere revisjoner og registrerte begrensninger | ok | Ikke kjørbare eksempler | BEHOLD historikken; legg til gjeldende resultater |
| `translations/**`, `translated_images/**` | Generert læreplan | Genererte kopier | Eldre protokollreferanser, inkludert engelske leksjoner som allerede er fjernet | utdatert/fjernede referanser | Ikke utled SDK-støtte fra oversatt tekst | BEHOLD urørt; generer på nytt fra berørte engelske kilder |

Det finnes ingen bekreftede eksempler med ustøttet SDK i denne første oversikten.
Ikke legg til et falskt eldre-eksempel-banner for en SDK som støtter moderne funksjoner fordi kjøringen mislykkes
på denne maskinen. Manglende funksjonsstøtte hører hjemme i gap-tabellen.

## Oversikt over fjerninger

Lag 2 sletter følgende filer fra grunnlaget i lag 1. Banene nedenfor er
historiske oppføringer, ikke lenker til filer som ikke lenger finnes. Den beskyttede
leksjonen «Hva er endret» og de genererte oversettelsene er uendret.

| Faktisk fjerning eller område som beholdes | Begrunnelse | Hva erstatter det |
| --- | --- | --- |
| SLETT `03-GettingStarted/02-client/client_example_rust.rs` | Eldre livssyklus; dupliserer den kjørbare, moderne Rust-klienten og har ingen selvstendig manifest/testoppføring; viser til en søsterserver som ikke finnes | [Moderne Rust-løsning](../03-GettingStarted/02-client/solution/rust/README.md); klientleksjonen beholder den lenken og legger til en erstatningsmerknad |
| SLETT `03-GettingStarted/14-sampling/code/python/{.env.example,README.md,client.py,provider.py,requirements.txt,server.py,server_direct_llm.py}` | MRTR-transporten er moderne, men Sampling er fortsatt utdatert; sammenligningen med direkte leverandør dupliserer eksisterende opplæring i generering | [Modellklienter med direkte leverandør](../03-GettingStarted/03-llm-client/README.md), [direkte generering](../05-AdvancedTopics/mcp-sampling/README.md), og [MRTR-elicitering](../05-AdvancedTopics/mcp-protocol-features/README.md) |
| SLETT `03-GettingStarted/14-sampling/solution/README.md` og `solution/python/{.env.example,README.md,client.py,requirements.txt,server.py}` | Produktoppgaven gjentar den samme utdaterte funksjonen og avhenger av den slettede leverandørhjelperen | [Erstatningsmerknad i leksjonen](../03-GettingStarted/14-sampling/README.md); ingen duplisert oppgave eller ødelagt lenke til et fremtidig eksempel |
| FJERN veiledningsavsnitt og kodeutdrag fra `03-GettingStarted/14-sampling/README.md` | Den gamle teksten framstilte feilaktig MRTR som om det gjorde Sampling gjeldende | Kort erstatningsmerknad på den eksisterende plasseringen, med direkte leverandør/gjeldende elicitering og normative foreldelseslenker/endringslogglenker |
| SLETT `03-GettingStarted/tests/python/test_sampling.py`; erstatt bare beskyttelseskontroller som er uavhengige av funksjoner | Eksempelkatalogspesifikke/leverandørkontroller har ikke lenger et tilhørende eksempel; sletting av den urelaterte fortsettelsesbeskyttelsen ville redusere testdekningen | [Testbasert eliciteringsarmatur](../../../03-GettingStarted/tests/python/mrtr_fixture.py), [MRTR-regresjoner](../../../03-GettingStarted/tests/python/test_mrtr.py), og eksisterende [tester av direkte leverandør](../../../03-GettingStarted/tests/python/test_llm.py); `test_auth.py` beholder bindingen til det autentiserte emnet |
| Frittstående Roots/mappenavn for Sampling-leksjonen i modul 05 | Kandidater som ikke skal fjernes: innholdet lærer allerede eksplisitt kontekst/direkte API-er | Behold gjeldende erstatninger og presiser merknadene om foreldelse |
| Applikasjonsverktøy i Apps med navnet `ping` | Ikke en fjernet kjerne-RPC; vanlige `tools/call` navn defineres av applikasjonen | Behold Apps-funksjonaliteten; presiser eller gi nytt navn bare ved behov for å unngå forvirring |

Totalt 15 filer fjernet: Rust-oversikten, 13 kode- og dokumentasjonsfiler for leksjon 14/og dokumentasjonsfiler
samt Sampling-testfilen. Leksjonens plassering beholdes som en kort merknad.
Ingen SDK-versjoner ble endret; å fjerne to foreldede manifester er ikke en versjonsoppgradering.

Reparasjoner av inngående navigasjon dekker roten `README.md`, `study_guide.md`,
`03-GettingStarted/README.md`, klient- og avansert server-leksjon, Apps
navigasjon, delt Python-testdokumentasjon og gjeldende `changelog.md`
oppføring. Henvisninger til revisjonssporet i den historiske endringsloggen/beholdes som historikk, ikke som aktive
lenker eller instruksjoner. `.github/samples.json` registrerer ikke lenger noen av de
slettede eksemplene, kontroller av dokumentasjonsutdrag forventer ikke lenger Python-gjerder
i erstatningsmerknaden, og CI-regresjonstester for utvalg avviser utgåtte røtter.

Integritet for fortsettelse, utløp, forespørsels/binding til anroper og identisk avspilling
dekkes fortsatt gjennom elicitering med ekte SDK-er. Testarmaturet er ikke et
nytt gap-eksempel, et produksjonsgodkjenningssystem eller en erstatning for lag 3.

## Læreplankart

Språk viser til kjørbar kildekode eller demonstrerte kodeutdrag, ikke oversettelser.
Modul 03 støtter vanligvis Python, TypeScript, C#, Java og Rust; JavaScript-kalkulatoren
er også et fullverdig eksempel. Modul 05 består hovedsakelig av Python pluss Java
OAuth og Python/C# for vertede agenter. Manglende språk nedenfor betyr ikke SDK-feil.

| Modul/leksjon | Konsepter | Språk eller format |
| --- | --- | --- |
| 00 Introduksjon; ordliste | Verter, klienter, servere, terminologi | Konseptuelt |
| 01 Kjernebegreper; hva er endret | Verktøy/ressurser/prompter, metadata, oppdagelse, historisk differanse | Python, JavaScript, C#, Java-kodeutdrag; migreringsdiagrammer |
| 02 Sikkerhet; sikkerhetskontroller; sider om beste praksis og hurtigreferanse | Autorisasjonsgrenser, prompt-injeksjon, tillit, omfang | Konsepter, TypeScript CIMD-eksempel |
| 02 Azure Content Safety og implementeringsveiledning | Sikkerhetsgrense for leverandøren | Konsepter koblet til praktiske eksempler |
| 03.01 Første server | Verktøy og transporter | Python, TypeScript, C#, Java, Rust |
| 03.02 Klient | Oppdagelse, verktøyoppføring/kalling | Python, TypeScript, C#, Java, Rust |
| 03.03 LLM-klient | Direkte integrasjon med leverandør, styrt av klienten | Python, TypeScript, C#, Java, Rust |
| 03.04 VS Code | Vertskonfigurasjon | JSON og lenker til kjørbare servere |
| 03.05 Stdio | Lokal prosesstransport, disiplin for stderr | Python, TypeScript, C# |
| 03.06 HTTP-strømming | Tilstandsløs HTTP, forespørselsspesifikk fremdrift | Python, C#, Java, Rust |
| 03.07 Verktøykasse | Vert/modelleksperimenter | Python-oppgave og vertsinstruksjoner |
| 03.08 Testing | Påstander om ledningen og leverandørstubbeobjekter | Delte Python-, Node-, C#-, Java- og Rust-testpakker |
| 03.09 Utrulling | Tilstandsløs utrulling og autorisasjon | Konseptuelt |
| 03.10 Avansert | Verktøy på lavt nivå og validering | Python, TypeScript |
| 03.11 Enkel autentisering | Bearer/JWT-tilgangstokener, omfang | Python, TypeScript |
| 03.12 Verter | Vertsspesifikk konfigurasjon | JSON og veiledning |
| 03.13 Inspector | Verktøyoppdagelse, kjøring, feilsøking | Inspector-kommandoer |
| 03.14 Erstatningsmerknad for Sampling | Pekere til direkte leverandør og elicitering; utdatert veiledning fjernet i lag 2 | Kun referanse; ingen kjørbar Sampling-demo |
| 03.15 Apps | UI-ressurs, verktøy, sandkasseisolert vert | Kun TypeScript |
| 03.16 Foundry Toolbox | Eksterne verktøykasseverktøy | Python; sky kreves |
| 03.17 Tilstandsløs kjerne | Oppdagelse, metadata, eksplisitte håndtak, lyttere i rundgang, private cachehint | Python, TypeScript, C# |
| 03.18 Flertrinnsinndata | Elicitering, brukerbeslutninger, beskyttet tilstand, ID-er for nye forsøk, grenser for avspilling | Python, TypeScript, C# |
| 03 Kalkulatorer | Verktøyimplementeringer, feil, moderne kontroller av ledningen | Python, TypeScript, JavaScript, C#, Java, Rust |
| 04 Praktisk implementering; paginering | Verktøy/ressurser/prompter, innholdssikkerhet, utrulling, paginering | Python, TypeScript, JavaScript, C#, Java; paginering i Python |
| 05.01 Integrasjon | Leverandørgrenser | Delt Python |
| 05.02 Multimodalt | Typet bilde/lyd/tekstinnhold | Delt Python |
| 05.03 OAuth | OAuth-beskyttet moderne MCP | Java/Spring AI |
| 05.04 Eksplisitt kontekst | Tillatelseslistede argumenter, ressurs-URI-er, utløpende håndtak | Delt Python |
| 05.05 Ruting | Applikasjonsruting; veiledning om headere | Delt Python; ingen kjørbar header-gateway |
| 05.06 Direkte generering | Direkte leverandør-API, budsjetter, feilhåndtering | Delt Python |
| 05.07 Skalering | Replikaer og applikasjonstilstand | Konseptuelt; ingen kjørbart eksempel med round-robin |
| 05.08 Sikkerhet | Autorisasjon per operasjon | Python-lenker og veiledning |
| 05.09 Nettsøk | Leverandørbaserte verktøy | Python |
| 05.10 Sanntidsstrømming | Avgrenset fremdrift/kansellering | Delt Python; ingen kjørbart abonnementseksempel |
| 05.11 Sanntidssøk | Kontekstbevisste spørringer | Delt Python |
| 05.12 Entra | Identitet og autorisasjon | Veiledning; skygrense |
| 05.13 Foundry-agentintegrasjon | MCP-bro og leverandørisolering | Python/notatbok |
| 05.14 Kontekstutforming | Kontekstbudsjetter og innhenting | Delt Python |
| 05.15 Egendefinert transport | Prosessintern kø som frakter faktiske MCP-meldinger | Python |
| 05.16 Protokollfunksjoner | Oppdagelse, MRTR-forespørsler, fremdrift, cache-hint | Delt Python |
| 05.17 Adversarielle agenter | Delte verktøy, motstridende resonneringsroller | Delt Python |
| 05.18 Driftet agent | Verktøyoppdagelse, godkjenninger, verktøysøk | Python, C#; sky kreves |
| 06 Fellesskap | Bidragsutforming og avgrensede CSV-verktøy | Python |
| 07 Tidlig innføring; Microsoft-servere | Avveininger for scenarioer og verts-/tjenestegrenser | Python-scenarioer og konseptuell veiledning |
| 08 Anbefalte fremgangsmåter; sidevogn for pålitelighet | Validering, nye forsøk, idempotens, kansellering | Python |
| 09 Kasusstudieindeks | Produksjonsmønstre og forbehold | Konseptuelt |
| 09 Azure DevOps/YouTube | Ekstern automatisering og godkjenning av skriving | Konseptuelt/eksternt |
| 09 API Management | API-til-verktøy-gateway | Ekstern/skyveiledning |
| 09 Docs MCP, scenarioer 1–3 | Innhenting, studieplaner, editorintegrasjon | Python og vertskonfigurasjon |
| 09 Publora | Ekstern publisering og autorisasjon | Veiledning for ekstern tjeneste |
| 09 Reiseagenter | Agentorkestrering | Veiledning for eksternt eksempel |
| 10 Lab 1 | Modeller og verter | Verktøysett-konfigurasjon |
| 10 Lab 2 | Nettleserverktøy og modellklient | Python |
| 10 Lab 3 | Værserver og Inspector | Python |
| 10 Lab 4 | Autorisert GitHub/VS Code-automatisering | Python |
| 11.00 Innledning | Databaseintegrasjon | Delt Python-løsning for detaljhandel |
| 11.01 Arkitektur | Kodearkiv/leverandørgrenser | Delt Python-løsning for detaljhandel |
| 11.02 Sikkerhet | Butikkautorisasjon og leietakere | Delt Python-løsning for detaljhandel |
| 11.03 Oppsett | Avhengigheter og lokale tjenester | Python, SQL, containere |
| 11.04 Database | Skjema, sikkerhet på radnivå, vektorer | SQL |
| 11.05 MCP-server | Moderne livssyklus og MRTR | Python |
| 11.06 Verktøy | Avgrensede detaljhandelsspørringer | Python |
| 11.07 Semantisk søk | Grense for innebygging og innhenting | Python, PostgreSQL/pgvector |
| 11.08 Testing | Protokoll- og databaseintegrasjon | Python |
| 11.09 VS Code | Lokal vertskonfigurasjon | JSON |
| 11.10 Distribusjon | Beskyttet ekstern grense | Veiledning; det lokale eksemplet bruker stdio |
| 11.11 Overvåking | Applikasjonslogger og måltall | Python; protokolllogging må migreres |
| 11.12 Anbefalte fremgangsmåter | Autorisasjon, feilhåndtering, drift | Delt Python-løsning |
| 12 Verktøy; 12.01 Copilot-app | Vertsoppsett og verktøygodkjenning | Konfigurasjon og veiledning |

## Gapanalyse

P1 er kjerneserver/klientkorrekthet og erstatning av fjernet undervisningsmateriell.
P2 er valgfrie utvidelser, operasjonell dybde og ytterligere språkparitet.
P3 er supplerende pedagogikk. Foreslåtte stier er ikke lenker før de finnes.
Et søk i hele kildekodelageret fant ingen eksplisitt kjørbar `subscriptions/listen`,
`tasks/get`, `tasks/update`, `traceparent`, eller JSON Schema `2020-12` øvelse.
Implisitt SDK-støtte er ikke det samme som en leksjon som bruker funksjonen.

| konsept | dekket nå? (hvor) | gap | foreslått eksempel | målmodul | språk | prioritet (P1/P2/P3) |
| --- | --- | --- | --- | --- | --- | --- |
| Tilstandsløse forespørsler og eksplisitte håndtak | [03.17](../03-GettingStarted/17-stateless-core/README.md), lagt til i lag 3 | Lukket for tre språk; distribuert persistens er utenfor omfanget | Delt applikasjonslager, eksplisitt handlekurvhåndtak, to lyttere, ingen affinitet | 03 | Python, TypeScript, C# | P1 |
| Oppdagelse og versjonsvalg | [03.17](../03-GettingStarted/17-stateless-core/README.md), lagt til i lag 3 | Lukket for tre språk; eksakte Python-versjoner er kontrollert i CI | Ekte STDIO-oppdagelse, feil for versjoner som ikke støttes ved åpning, HTTP-gjenoppretting, moderne SDK-klienter | 03 | Python, TypeScript, C# | P1 |
| MRTR-forespørsel | [03.18](../03-GettingStarted/18-multi-round-trip/README.md), lagt til i lag 3 | Lukket for tre språk; eksakte Python-versjoner er kontrollert i CI | Ikke-sensitive brukerinndata, godta/avslå/avbryt, beskyttet tilstand, eksakt ekko og nye ID-er | 03 | Python, TypeScript, C# | P1 |
| Erstatning for Roots | [03.17](../03-GettingStarted/17-stateless-core/README.md), lagt til i lag 3 | Lukket for tre språk | Tillatelseslistede dokumentnøkler som vanlige argumenter; ingen vilkårlige stier eller Roots-funksjon | 03 | Python, TypeScript, C# | P1 |
| Erstatning for Sampling | Direkte leverandørklienter i 03.03; generering i 05.06; [merknad om erstatning](../03-GettingStarted/14-sampling/README.md) | Lukket gjennom gjenbruk og nye brukerinn-/datakontekstlenker på tvers av språk | Ingen duplisert eksempel på Sampling-nyttelast; MRTR opphever ikke avviklingen av Sampling | 03 og 05 | Eksisterende Python-, TypeScript- og C-#klienter samt Java- og Rust-klienter | P1 |
| Endringsabonnementer | Prosa i protokoll-/og strømmingsleksjoner | Ingen kjørbar valgfri strøm, kvittering, merking av varsler eller opprydding ved frakobling | `mcp-subscriptions` | 05 | Python, TypeScript, C# etter kildeverifisering | P2 |
| Tasks-utvidelse | Prosa i leksjoner om grunnleggende konsepter og migrering | Ingen kjørbar varig oppgave-/hent/oppdater/kanselleringslivssyklus | `mcp-tasks` med eksplisitt forhandling om utvidelsen og terminalfeil | 05 | Python, TypeScript, C# etter kildeverifisering; bekreftet manglende støtte for moderne klientutvidelse i Java 2.2 | P2 |
| MCP Apps | Kjørbar TypeScript-server/vert i 03.15 | Python-/og C-# paritet og vertsoversikt | Utvid eksisterende leksjon, ikke lag en ny TypeScript-kopi | 03.15 | Python, C# bare hvis SDK-API-ene for utvidelsen er verifisert | P2 |
| Cacheomfang og rutingsheadere | [03.17](../03-GettingStarted/17-stateless-core/README.md) Gateway- og wire-kontroller | Konsistens i headere/private hint med null TTL er dekket; isolering av cache-treff er fortsatt utsatt | Ingen cacheimplementasjon eller påstand om testet gjenbruk av cache | 03/05 | Python, TypeScript, C# | P2 |
| OpenTelemetry og stderr | Stderr-loggere og overvåkingsprosa | Ingen øvelse i videreføring av sporingskontekst; detaljhandelssystemet sender fortsatt ut avviklede protokollogger | `mcp-observability`, eksplisitt `_meta` kontekst pluss stderr-registrering | 05 | Python, TypeScript, C# etter kildeverifisering | P2 |
| Styrking av autorisasjon | TypeScript CIMD-eksempel og utgiversjekker | Paritet med flere språk; det kan ikke forutsettes at ekstern autentiseringstjeneste er testet | Utvid eksisterende autorisasjonsleksjon i stedet for å duplisere den | 02 | Python, C# etter verifisert støtte i autorisasjons-SDK | P2 |
| Full JSON Schema 2020-12 | Vanlige genererte skjemaer | Ingen målrettet demonstrasjon av `$defs`/`$ref`/sammensetning og utdata som ikke er objekter | `mcp-json-schema` med lokal referanseoppløsning og valideringsgrenser | 05 | Python, TypeScript, C# etter kildeverifisering | P2 |
| Før/etter migrering | Beskyttet leksjon om hva som er endret i 01 | Ingen kjørbar side-ved-side-diff for migreringen | Legg til kommentert diff i eksisterende leksjon etter at erstatningseksemplene er bekreftet | 01 | Python først; ikke gjeninnfør utdaterte anbefalinger | P3 |

## Verifiseringsplan og dokumentasjon

**Inventering fullført:** fullstendig skanning av sporede filer, SDK-manifester, engelsk emnekart,
sammenligning med den offisielle spesifikasjonen og kontroll av støtte i versjonsmerknader.
**Dokumentasjon av kjøring i lag 1:** registrert i
[Resultater fra lag 1](#layer-1-outcomes-migration-pr)Eksempler som lag 1 ikke
endret, ble ikke kjørt på nytt, og tidligere påstander om tester i kodearkivet er ikke fersk
dokumentasjon.

Innledende miljøkartlegging fant bare en Python-oppstarter fra Windows Store, ingen
Node-/npm-/Java-/Maven-/eller Rust-kommandoer i PATH, og en .NET-oppstarter uten installert
SDK, ifølge rapporten. Forsøket på Python-inventering startet ikke en Python-prosess og
ble avbrutt; den fullførte inventeringen brukte PowerShell/i stedet for .NET.
Prøv isolert klargjøring av verktøy etter konkrete feil som skyldes manglende verktøy, uten å
endre delte maskininnstillinger. Ikke skyld på et utilgjengelig kjøretidsmiljø i en
sandkasse, eller feilaktig merk eksemplet LEGACY.

For hver endret/nye eksempler skal registrere: eksakt SDK-/kjøretidsmiljø, bygg-/testkommando,
returkode, protokoll-/versjonsfeil, forespørselsmetadata, `resultType`, cache-hint,
eksponerte funksjoner og resultat fra Inspector 2.17.0. Behandle advarsler om avvikling som feil.
For rå HTTP må du validere obligatoriske headere og fravær av protokollsesjonstilstand.
Bruk bare mock-grenser for leverandører i tester; rapporter kontroller mot aktive leverandører separat.
Rydd opp i alle prosesser som startes under verifiseringen.

Kjør validering av lokale lenkemål og fragmenter på engelsk og oversettelsene,
og skill mellom eksisterende feil i oversettelser og regresjoner. Oversettelsesfiler
kan ikke repareres manuelt. Tilgjengelighet for eksterne lenker er en separat nettverks-
kontroll; en Markdown-sjekk som bare kontrollerer syntaks, er ikke en lenkekontrollør.
Ikke påstå at det ikke finnes ødelagte lenker så lenge en kategori ikke er kontrollert eller fortsatt feiler.

## Resultater fra lag 1 (migrerings-PR)

Dato: 2026-12-04. Gren `leestott-migrate-samples-mcp-2026-07-28`.

### Utførte endringer

| Sti | Endring | Begrunnelse |
| --- | --- | --- |
| `11-MCPServerHandsOnLabs/solution/server.py` | `sales_summary` logger `sales_summary row_count=<n>` via Python `logging` (stderr) i stedet for `ctx.session.send_log_message` | Logging-funksjonen i protokollen er avviklet per 2026-07-28; SDK-hjelperen ga `MCPDeprecationWarning` (4 advarsler i grunnkjøringen) |
| `11-MCPServerHandsOnLabs/solution/tests/stdio_server.py` | Kall `logging.basicConfig(level=logging.INFO)` i testserverens inngangspunkt | Gjør stderr-linjen synlig i wire-testen |
| `11-MCPServerHandsOnLabs/solution/tests/test_stdio.py` | `wire` fixture fanger opp stderr; `test_wire_mrtr_and_stderr_logging` bekrefter at ingen `notifications/message` selv med `io.modelcontextprotocol/logLevel: info`, bekrefter stderr-linjen og at forsøket på nytt ikke sender noe loggvarsel | Erstatter påstanden om at et protokolloggvarsel mottas |
| `11-MCPServerHandsOnLabs/{README.md,01-Architecture,05-MCP-Server,08-Testing,11-Monitoring}/README.md` | Leksjonsteksten sier nå at operatørlogger sendes til stderr og at protokolloggvarsler ikke sendes; `08-Testing` viser en `-W error` pytest-kommando | Hold de engelske leksjonene i samsvar med koden |
| `11-MCPServerHandsOnLabs/solution/VALIDATION.md` | Oppdaterte rader pluss en underseksjon kalt «2026-12-04 ny verifisering» | Registrer avviket og dokumentasjonen |
| `03-GettingStarted/05-stdio-server/solution/typescript/package.json` | `description` sier 2026-07-28 (var 2025-11-25) | Utdatert etikett; koden brukte allerede `serveStdio` med `legacy: "reject"` |
| `changelog.md` | Ny oppføring «4. desember 2026» | Konvensjon i kodearkivet for betydelige endringer |

### SDK-versjonsoppgraderinger

Ingen. Alle manifester samsvarer allerede med målversjonene i AGENTS.md (Python `mcp`
2.3.0, TypeScript 2.4.0 med Node-adapter 2.1.2, C# 2.4.0 på net10.0, Java SDK
2.2.0 med Spring AI 2.1.0, `rmcp` 3.12.1, Inspector 2.17.0). Støttegrensene i
SDK-tabellen ovenfor rapporteres separat, og ingenting ble nedgradert.

### Verifiserte inngangspunkter (statisk gjennomgang, ingen endring nødvendig)

| Område | Dokumentasjon | Resultat |
| --- | --- | --- |
| TypeScript-/JavaScript-klienter | `versionNegotiation` låst til 2026-07-28 | Moderne; ingen endring |
| TypeScript-/JavaScript-stdio-servere | `serveStdio(..., { legacy: "reject" })` | Moderne; ingen endring |
| TypeScript-/JavaScript-HTTP-servere | `createMcpHandler` transport per forespørsel | Moderne; ingen endring |
| C# | Hver klient angir `McpClientOptions { ProtocolVersion = "2026-07-28" }`; HTTP-servere bruker `WithHttpTransport(o => o.Stateless = true)` | Moderne; ingen endring |
| Java | Hver import er `io.modelcontextprotocol.modern.*`; Spring AI-servere velger `MODERN` | Moderne; ingen endring |
| Rust-stdio-servere (`01-first-server/solution/rust`, `samples/rust`) | De kaller `.serve(stdio())` men overstyrer `supported_protocol_versions()` til `[V_2026_07_28]` bare. I rmcp 3.12.1 `serve_server_with_ct_inner` svar `server/discover`, godtar den den første forespørselen med fullstendige innebygde `_meta`, og avviser `initialize` fordi `negotiate_protocol_version` finner ingen versjon med et håndtrykk. Forbeholdet i inventeringen om `serve()` gjelder klientsiden. | Moderne ifølge kildegjennomgang; **IKKE VERIFISERT ved kjøring** (ingen Rust-verktøykjede klargjort; ingen Rust-filer endret) |
| Python `docs_client.py` | Standard er `PROTOCOL_VERSION` med en ekte `send_discover`; `--legacy-server` er et eksplisitt valg for et eksternt endepunkt, skriver en melding til stderr og avvises for den medfølgende demoen | Bevisst kompatibilitetsalternativ; ingen endring |
| Python `ClientSession(*streams)` i `05-AdvancedTopics/samples/queue_transport.py` | Kjørt med `python -W error`: oppdagelsen viser 2026-07-28, `tools/list` og `tools/call` lykkes, avslutningskode 0 | Moderne; ingen endring |
| Foreldreløs `client_example_rust.rs`, lesson-14 Sampling folders | Ikke berørt | Hører til fjerningslaget |

### Valideringsgrunnlag

Vertsbaserte kjøretider ble klargjort i en isolert øktmappe; ingen delt
miljø ble endret. Python 3.13.17 (offisielle NuGet-pakken), Node 26.14.0
(SHA-256 kontrollert mot den offisielle `SHASUMS256.txt`) og npm 11.21.3.

| Kontroll | Kommando (fra den angitte katalogen) | Resultat |
| --- | --- | --- |
| Labs-grunnlinje før rettingen | `pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning` i `11-MCPServerHandsOnLabs/solution` | 39 bestått, 1 hoppet over, 4 `MCPDeprecationWarning` fra `server.py:99` |
| Filteret fanger den gamle koden | Samme kommando med den gamle `server.py` gjenopprettet | 4 feilet |
| Labs etter rettingen | Samme kommando | 39 bestått, 1 hoppet over, ingen advarsler (siste kjøring 2026-12-04 16:42 UTC) |
| Labs-installasjon og kompilering (`.github/samples.json`) | `pip check`; `python -m compileall -q .` | Ingen ødelagte krav; avslutningskode 0 |
| TypeScript stdio-bygg | `npm ci` deretter `npm run build` i `03-GettingStarted/05-stdio-server/solution/typescript` | Avslutningskode 0 |
| TypeScript stdio-tråd | Rå JSON-RPC over stdio | `server/discover` returnerer `resultType: "complete"` med `supportedVersions: ["2026-07-28"]`; `tools/list` og `tools/call` lykkes; `ping` og `initialize` returnerer -32601; stdout inneholder bare JSON-RPC |
| TypeScript stdio Inspector | Inspector 2.17.0 CLI, `--protocol-era modern`, `tools/list` og `tools/call` | Lykkes |
| Eksempel på køtransport | `python -W error queue_transport.py` i `05-AdvancedTopics/samples` | Avslutningskode 0 |
| Markdown-lint | `markdownlint-cli2` på de 7 endrede Markdown-filene, sammenlignet med grunnlinjen | 351 funn før og etter; ingen nye funn (alle eksisterte fra før, hovedsakelig MD013/MD022/MD032 i gamle `changelog.md` oppføringer) |
| Lokale lenker og fragmenter | Skript over de 7 endrede Markdown-filene | 80 lokale lenker kontrollert, 0 manglende, 0 ugyldige fragmenter |

### UVERIFISERTE elementer og hindringer

- **Labs-databasetester.** Én test hoppes over fordi `TEST_DATABASE_URL` ikke er angitt. Ingen aktiv PostgreSQL/pgvector var tilgjengelig.
- **Lokal `httpx2` versjonslås.** `requirements-test.txt` låser til 2.17.0; den eneste tilgjengelige indeksen (en utdatert Microsoft-pakkemellomtjener) stopper ved 2.16.2 og `files.pythonhosted.org` mislykkes med TLS-håndtrykket fra denne verten. Den lokale labs-testpakken ble kjørt med 2.16.2. Ingen flagg for omgåelse av TLS og ingen globale installasjoner ble brukt. **Oppdatering av oppstrøms CI rapportert av koordinatoren:** [lag 1 Linux-labs-jobb](https://github.com/microsoft/mcp-for-beginners/actions/runs/47380283122/job/145206990877) installerte nøyaktig `mcp==2.3.0` og `httpx2==2.17.0`; `python -m pytest -q` returnerte `39 passed, 1 skipped in 3.00s` på `2026-12-04T16:51:34.6614726Z`. Dette løser kjøring av labs uten nett med nøyaktig versjonslås i CI, ikke begrensningen med det lokale speilet.
- **Inspector for labs-serveren.** Ikke kjørt på nytt for denne endringen; den tidligere registrerte kjøringen finnes i `VALIDATION.md`. Stdio-trådtesten prøver den samme oppførselen.
- **Inspector-webmodus.** Inspector 2.17.0 bruker som standard den eldre protokollperioden, så ad hoc CLI-kjøringer mot servere som bare støtter moderne protokoll, avvises med mindre `--protocol-era modern` sendes med. De eksisterende `npm run inspector` skriptene og README-filene ble ikke endret; brukere velger den moderne perioden i brukergrensesnittet. Kun registrert som en observasjon.
- **TypeScript stdio-versjonslåsing.** `serveStdio` låser tilkoblingen til versjonen i den første forespørselen. En ugyldig `protocolVersion` som første forespørsel returnerer -32022, men en annen versjon etter en gyldig første forespørsel avvises ikke. Dette samsvarer med migreringsmerknaden for TypeScript SDK 2.4.0 og er ikke en feil i eksempelet.
- **Ikke kjørt i lag 1:** Java, C# og Rust-eksemplene (ingen JDK/Maven, .NET SDK eller Rust-verktøykjede klargjort, og ingen av disse kodene ble endret), samt eksempelpakkene som lag 1 ikke berørte. Ikke tolk dette som mangler i støtte eller som LEGACY-status.
- **Grunnlinje for lenker i repositoriet (rapportert av koordinatoren).** 8 375 sporede Markdown-filer og 36 470 kandidater for lokale mål ble undersøkt, med 56 falske positiver i innebygd kode filtrert bort. Manglende lokale mål: engelsk 0, genererte oversettelser 2 413 (for eksempel `translations/ar/01-CoreConcepts/README.md:71` til `./mcp-2026-07-28-release-candidate.md`, og `translations/ar/02-Security/README.md:492` til `./mcp-security-best-practices-2025.md`). Disse var der før dette arbeidet og kan ikke redigeres manuelt. Eksterne HTTP-lenker (54 630 forekomster) og 973 lenker med fragmenter ble ikke kontrollert, så det hevdes ikke at «ingen lenker er ødelagt» i hele repositoriet.

### Klassifiserte grep-unntak

Et grep-søk med bokstavelig null treff er med hensikt ikke produsert. Gjenstående treff utenfor
den beskyttede migreringsleksjonen er:

- Negative påstander om at `Mcp-Session-Id` mangler: `03-GettingStarted/tests/*`, `02-Security/samples/cimd-dcr-auth/test/server.test.ts`, `05-AdvancedTopics/tests/test_advanced.py`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/.../test_protocol.py`, `09-CaseStudy/docs-mcp/.../test_scenarios.py`, samt Java- og Rust-testene.
- `05-AdvancedTopics/tests/test_advanced.py:195`, som hevder at `ping` og `logging/setLevel` avvises.
- Historisk eller forklarende `2025-11-25` tekst i `01-CoreConcepts/mcp-2026-07-28.md`, `01-CoreConcepts/README.md`, `08-BestPractices/README.md`, `changelog.md`, `AUDIT_REPORT.md` og `05-AdvancedTopics/mcp-foundry-toolbox/README.md`.
- Lesson-14 `sampling_callback` og `03-GettingStarted/tests/python/test_sampling.py` fantes i lag 1; begge fjernes i lag 2.
- Alt `translations/` innhold, som genereres på nytt i stedet for å redigeres.

### Engelske filer som trenger ny generering av oversettelser

Bare Markdown oversettes. `translations/` ble ikke endret.

- `11-MCPServerHandsOnLabs/README.md`
- `11-MCPServerHandsOnLabs/01-Architecture/README.md`
- `11-MCPServerHandsOnLabs/05-MCP-Server/README.md`
- `11-MCPServerHandsOnLabs/08-Testing/README.md`
- `11-MCPServerHandsOnLabs/11-Monitoring/README.md`
- `11-MCPServerHandsOnLabs/solution/VALIDATION.md`
- `changelog.md`

Endringer som ikke er Markdown (`server.py`, `tests/stdio_server.py`, `tests/test_stdio.py`,
`package.json`) og denne arbeidsrapporten trenger ikke å genereres på nytt.

## Resultater fra lag 2 (fjernings-PR)

Dato: 2026-12-04. Gren `leestott-mcp-invalid-sample-removals`.
Grunnlag: `leestott-migrate-samples-mcp-2026-07-28` ved
`1b97fd49ed6dfffbc6413ac81d1bd95d509f9261`.

Den [fjerningsloggen](#removal-ledger) registrerer hver faktiske sletting og dens
erstatning. Ingen SDK-oppgradering, nytt læreplaneksempel eller manuell oversettelsesredigering.

### Valideringsgrunnlag for fjerningene

Lokalt kjøremiljø: isolert CPython 3.13.17; MCP 2.3.0, pytest 9.2.0,
PyJWT 2.15.1, python-dotenv 1.2.2, OpenAI **3.60.0**, og httpx2 **2.16.2**.
Leverandørversjonen er en diagnostisk erstatning, ikke repositoriets
OpenAI 3.61.0-versjonslås; se begrensningen nedenfor. Ingen manifestversjon ble nedgradert.
Node 26.14.0 kjører den mellomlagrede Inspector 2.17.0-startprogrammet direkte, med
`MCP_CATALOG_PATH` begrenset til øktartefakter i stedet for brukerens hjemmekatalog.
Alle kommandoene nedenfor kjøres fra repositoriets rotkatalog med mindre annet er angitt.

| Kontroll | Kommando eller dokumentasjon | Resultat |
| --- | --- | --- |
| Målrettet videreføring/autentiseringsregresjoner | `python -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning 03-GettingStarted/tests/python/test_mrtr.py 03-GettingStarted/tests/python/test_auth.py --tb=short` | 11 bestått på 4,20 s; ingen advarsler |
| Gjenværende Python-testpakke for Module 03 | Samme advarselsflagg med `03-GettingStarted/tests/python 03-GettingStarted/samples/python --tb=short` | 47 bestått på 39,72 s; ekte SDK stdio/HTTP, direkte leverandørgrense simulert, ingen advarsler |
| Testoppdagelse, avhengigheter, syntaks | `python -m pytest -q --collect-only 03-GettingStarted/tests/python 03-GettingStarted/samples/python`; `python -m pip check`; `python -m compileall -q 03-GettingStarted` | 47 samlet inn; ingen ødelagte krav; avslutningskode 0 |
| Valg av testpakke og register | `python -m unittest discover -s .github/scripts -p "test_*.py" -v`; `python .github/scripts/samples_ci.py --full --report <session-artifact>` | 51 bestått; 30 kjørbare testpakkekataloger valgt; ingen utfaset eksempelkatalog |
| Eksisterende gjeldende MRTR-erstatning | `python -W error 05-AdvancedTopics/samples/advanced_client.py` | Avslutningskode 0; `Protocol: 2026-07-28 complete`, sju verktøy, ressurs/promptresultater, `beginner brief about weather`, tre observasjoner |
| Inspector, testbegrenset testfixtur | `node $Inspector --cli --protocol-era modern --transport stdio --method tools/list $Python 03-GettingStarted/tests/python/mrtr_fixture.py`; gjenta med `--method tools/call --tool-name list_records` | Viser `record` og `list_records`; returnerer en tom liste, `isError: false`; avslutningskode 0 |
| Inspector, gjenværende MRTR-server | Samme `tools/list` kommando med `05-AdvancedTopics/samples/advanced_server.py` | Sju gjeldende verktøy; avslutningskode 0. Interaktiv elicitering ble testet av SDK-klient/testene, ikke dette CLI-kallet |
| Alle engelske lokale lenker og ankre | Skrivebeskyttet `md_link_audit.py --english` fra lag 1-økten, med JSON-rapport i denne økten | 177 engelske Markdown-filer, 1 696 lokale lenker, 0 manglende mål, 0 ugyldige fragmenter; 1 061 eksterne lenker ble ikke hentet |
| Lokale mål i hele repositoriet | Koordinatorens innebygde/referansebaserte PowerShell-revisjon, etter klargjøring av slettingene | 8 372 Markdown-filer, 36 370 kandidater for lokale mål, engelsk: 0 manglende; genererte oversettelser: 2 468 manglende |
| Beskyttede filer og slettinger | `git diff --cached --exit-code` for oversettelser, oversatte bilder, leksjonen «hva er endret» og begge erstatningsleksjonene for Module 05; eksistenskontroller av filsystemet for alle slettede baner | Beskyttet innhold uendret; slettede mål mangler |

Dekning opprettholdt: foreløpige `input_required` og fullførte resultater, oppdagelse,
hurtigtips, feil ved ustøttede versjoner, manglende eliciteringsfunksjonalitet,
manipulert/utløpt tilstand, endrede argumenter, gjenbruk med feil verktøy, autentisert
subjektbinding, godtatt/avslått/avbrutt inndata og identisk gjentakelse.
De rå autorisasjonsforsøkene bruker nå nye JSON-RPC-ID-er. Eksisterende negative
trådpåstander for fjernede headere/metoder er fortsatt intakte.

### Gjenstående begrensninger for fjerningene

- **Markdown-lint er ikke feilfri.** Standard `markdownlint-cli2` på de ti
  endrede Markdown-filene rapporterer 757 funn mot 747 i grunnlinjen for lag 1
  Bare MD013 (linjelengde på 80 kolonner) forekommer på tillagte linjer, hovedsakelig i
  de påkrevde oversiktstabellene/; ingen nye feil for regler som ikke gjelder lengde.
  Repositoriet ber om rimelige linjelengder, ikke en absolutt grense. Eksisterende
  formatering ble ikke skrevet om som del av dette fjerningslaget.
- **Nøyaktig lokalt avhengighetssett: UVERIFISERT.** Den konfigurerte pakkemellomtjeneren
  har bare OpenAI opptil 3.60.0, så installering av den uendrede
  `openai==3.61.0` avhengigheten mislykkes. Direkte PyPI mislykkes med TLS-håndtrykket mot
  `files.pythonhosted.org`. Testkjøringen med 47 tester bruker diagnostisk OpenAI 3.60.0;
  den fastslår ikke den eksakte leverandørversjonen. Ingen usikker TLS-overstyring,
  innstillingsendring på delt maskin eller endring av versjonslås i repositoriet ble brukt.
- **Genererte oversettelser må genereres på nytt.** De 2 468 manglende lokale
  målene består av grunnlinjen på 2 413 mål pluss **55 nye foreldede lenker**:
  `translations/<language>/03-GettingStarted/02-client/README.md` lenker fortsatt
  til `../../../../03-GettingStarted/02-client/client_example_rust.rs`.
  Den engelske klientkilden peker nå til den kjørbare løsningen. Generer
  alle 55 motstykkene på nytt, i stedet for å redigere dem manuelt eller beholde en falsk kodeomvei.
- **Lenkeomfang.** Regulæruttrykksrevisjonen av hele repositoriet henter ikke de 54 491
  kandidatene for eksterne lenker eller validerer de 981 kandidatene med fragmenter.
  Den separate engelske revisjonen validerer lokale Markdown-fragmenter, ikke alle
  oversatte ankre eller et fullstendig gjengitt nettsted. Kandidatantallene avviker fra
  den første revisjonen fordi falske positiver i innebygd kode filtreres bort tidligere.
  Dette betyr null ødelagte lokale referanser på engelsk, ikke null i hele repositoriet.
- **Uendrede eksempels kjøretider.** Rust, Java og C# ble ikke kjørt lokalt;
  tilsvarende SDK-er er ikke installert, og kildekoden deres ble ikke endret.
  Aktive leverandørkall og autorisasjon i skyen er fortsatt **UVERIFISERT** uten
  legitimasjon. Den nye fixturen er bare for testing, ikke en utrullbar ny leksjon.
- **Det hevdes bevisst ikke at det bokstavelige antallet grep er null.** Ord for fjernede funksjoner
  forekommer i negative tester, historiske oppføringer, forklaringer på avvikling,
  den beskyttede leksjonen om hva som er endret, uforanderlige oversettelser og Apps-
  verktøynavnet. Aktive implementasjoner av Sampling i leksjon 14 er slettet; navnene
  ble ikke tilslørt for å skape et nullresultat.

### Engelske kilder som skal regenereres for lag 2

Regenerer disse endrede engelske kildene på de genererte språkene som er oppført
nedenfor; ikke rediger oversatte filer manuelt:

- `README.md`
- `study_guide.md`
- `changelog.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/02-client/README.md`
- `03-GettingStarted/10-advanced/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/15-mcp-apps/README.md`
- `03-GettingStarted/tests/python/README.md`

Avstem eller fjern utdaterte genererte motstykker til disse slettede kildene
gjennom oversettelsesarbeidsflyten:

- `03-GettingStarted/14-sampling/code/python/README.md`
- `03-GettingStarted/14-sampling/solution/README.md`
- `03-GettingStarted/14-sampling/solution/python/README.md`

Denne arbeidsrapporten og ikke-Markdown-fixture-/konfigurasjons-/og testfilene trenger ikke
regenerering av oversettelser. Eksisterende genererte lenker kan forbli utdaterte
til arbeidsflyten kjøres; de framstilles ikke som rettet i denne PR-en.

### Forespørsel om opprydding i oversettelser: blokkert

En oppfølgingsforespørsel ba om sletting av utdaterte oversettelser. En kontroll av sporede stier
fant **165 genuint foreldreløse oversatte filer**: de tre slettede engelske
README-stiene har alle motstykker på de 55 genererte språkene.
De 55 oversatte rot-README-filene for leksjon 14 har fortsatt en engelsk kilde (nå
erstatningsmerknaden), det samme gjelder de 55 klientleksjonene som inneholder utdaterte Rust-
lenker. Disse 110 filene trenger regenerering, ikke sletting av hele filen.

Den dokumenterte Co-op Translator-arbeidsflyten finnes ikke på denne grenen:
`.github/workflows/` inneholder bare `samples-ci.yml`. Repositoriets aktive
liste over arbeidsflyter har heller ingen arbeidsflyt for opprydding i oversettelser. Derfor/kunne
automatisk opprydding ikke kjøres. Ingen manuelle endringer i genererte filer eller
omvei med sletteskript ble brukt. Vedlikeholderne av repositoriet må gjenopprette
den godkjente oversettelsesprosessen for å avstemme de 165 foreldreløse filene og
regenerere de berørte kildene; denne PR-en hevder ikke at det er gjort.

## Resultater for lag 3 (funksjons-PR)

Dato: 2026-12-04. Nye eksempler bruker repositoriets eksisterende målversjoner
i stedet for å nedgradere til versjoner som bare markerer første støtte. Ingen genererte oversettelser er redigert.

### Kjerneeksempel uten tilstand

Lagt til [03.17](../03-GettingStarted/17-stateless-core/README.md) med Python,
TypeScript- og C-# servere og SDK-klienter. To uavhengige HTTP-lyttere
deler et avgrenset lager i prosessen; en tredje lytter videresender forespørsler i round-robin-rekkefølge.
Dette viser håndtak på tvers av lyttere, ikke varig lagring i separate prosesser.
Alle lytterne lytter bare på loopback. Offentlige undervisningslegitimasjoner er ikke ekte
autentisering, og `clientInfo` oppgir aldri eieren.

| Implementasjon | Nye versjoner | Bygge-/og kjøreevidens | Inspector 2.17.0, moderne STDIO |
| --- | --- | --- | --- |
| Python | mcp 2.3.0; uvicorn 0.54.0; httpx2 2.17.0 | Fem tester bestått med Python 3.13.17 og `-W error`; lokalt var httpx2 2.16.2, så HTTP-validering med nøyaktig versjon er **IKKE VERIFISERT** | `tools/list` og `tools/call create_basket` bestått i samme diagnostiske miljø |
| TypeScript | modulær klient/server/core 2.4.0; node adapter 2.1.2; zod 4.6.7; TypeScript 6.0.3 | `npm run build`; fem tester bestått på Node 26.14.0 | `tools/list` og `tools/call create_basket` bestått |
| C# | ModelContextProtocol / AspNetCore 2.4.0; net10.0 | SDK 10.0.404-bygget: null advarsler/feil; fem tester bestått | `tools/list` og `tools/call create_basket` bestått |

Kommandoer finnes i README-filen for hvert språk. Den felles testdriveren med standardbibliotek
kjører faktiske SDK-implementasjoner og registrerer faktisk HTTP-
trafikk fra SDK-klienten. Den verifiserer oppdagelse, metadata på hver forespørsel, samsvarende ruting-
headere, `complete`, private/verktøylistehint med null TTL og stabil verktøyrekkefølge,
versjon som ikke støttes (`-32022`), manglende metadata (`-32602`), avvik mellom navngitte
headere (`-32020`), videreføring på tvers av replikaer, avvisning av feil eier, avvisning av
dokumentnøkler, idempotente tillegg og avvisning ved den lokale HTTP-grensen.
Nye STDIO-prosesser tester avvisning av versjoner ved oppstart uavhengig.

Gjennomgangen fant en TypeScript-feil i gatewayen som ble skjult av normaliseringen av headere i testregistreringen.
Direkte chunked-forespørsler gjenskapte HTTP 500 før
rettelsen. Gatewayen fjerner nå den innkommende `Transfer-Encoding` headeren
sammen med `Content-Length` før videresending av den bufrede kroppen med `fetch`.
Den delte testen på tvers av replikaer sender ekte chunked-forespørsler for opprettelse og videreføring
direkte gjennom alle tre gatewayene, uten registreringen.

Gjenoppretting av Python-versjoner med eksakte pinner mislyktes mot den konfigurerte proxyen fordi den stopper
ved httpx2 2.16.2. Et sikkert nytt forsøk mot PyPI fant 2.17.0, men TLS-håndtrykket
til files.pythonhosted.org mislyktes. Versjonspinnene ble ikke senket, og TLS-verifisering
ble ikke deaktivert. CI med eksakte versjoner bestod senere, som dokumentert nedenfor. C-loggene fra Inspector for# avslutning
omfatter kansellering av det automatiske abonnementet; kommandoene avsluttes med status null.
Dette er verken en advarsel om avvikling eller en leksjon om testede abonnementer.

### Eksempel med flere rundturer

Lagt til [03.18](../03-GettingStarted/18-multi-round-trip/README.md) på de samme tre
språkene med de samme versjonslåsene for SDK-/og kjøretid. Det skrivebeskyttede `preview_note` verktøyet
ber om et ikke-sensitivt stilvalg. Python-/og TypeScript-klientene viser eksplisitte nye forsøk;
C# bruker SDK-ens inndatahåndterer. Alle klientene venter på et valg.

| Implementasjon | Tilstandsbeskyttelse og håndtering av funksjoner | Bygge-/og kjøreevidens | Inspector 2.17.0 |
| --- | --- | --- | --- |
| Python | SDK `RequestStateSecurity`, tilfeldig nøkkel, kallers/forespørselsbinding, TTL på ti minutter; eksplisitt port for skjemafunksjoner | Fem tester bestått med `-W error`; lokal httpx2 2.16.2 betyr at validering med nøyaktig 2.17.0 er **IKKE VERIFISERT** | Oppdagelse med moderne STDIO og `tools/list` bestått |
| TypeScript | SDK-signert codec, tilfeldig nøkkel, kallers/metodebinding, kontrollert verktøy-/emne, TTL; SDK-en kontrollerer hver ny forespørsel om inndata | Bygget bestått; fem tester bestått | Oppdagelse med moderne STDIO og `tools/list` bestått |
| C# | Flyktig, tidsbegrenset databeskyttelse, kallers/metode-/og verktøy-/emnebinding; eksplisitt unntak for funksjoner | Bygg: null advarsler/feil; fem tester bestått | Oppdagelse med moderne STDIO og `tools/list` bestått |

Dekningen omfatter rå `input_required` og `complete` resultater, manglende/skjemafunksjon med bare URL,
kontroller av funksjoner ved ny forespørsel, godta/avslå/avbryt, ugyldig
stil, manglende svar, endret tilstand, utløp, annet kallers/emne og
trygg gjentakelse av den skrivebeskyttede forhåndsvisningen. Faktiske SDK-klienter testes over
STDIO og HTTP, inkludert avslag/avbrudd/og ukjent inndata. Registrert HTTP-
trafikk viser nye ID-er for nye forsøk, nøyaktig ekko av tilstand, uendrede argumenter,
`inputResponses`, skjemafunksjoner, metadata og rutingsheadere.
Inspector-kjøringene viser bare oppdagelse, **ikke** interaktiv fullføring.

Python og C# avviser manglende skjemafunksjon ved hvert verktøykall. TypeScript
kontrollerer en ny forespørsel om inndata; et fullstendig resultat etter et eksisterende svar trenger ikke
en ny kontroll av inndatafunksjonen. Ingen språk behandler integriteten til tilstanden som
håndheving av engangsbruk. TypeScript-tokener er signert, ikke kryptert. Alle nøkler
er lokale for prosessen; det hevdes ikke at produksjonsidentitet, varig nonce-lager, distribuert
nøkkeltjeneste eller ekstern leverandør er testet.

### Gjenstående mangler og valideringsgrenser

- P1-implementasjon og samsvar med hovedspråkene er på plass. Python med eksakte
  avhengigheter kan fortsatt ikke kjøres lokalt på grunn av miljøet, ikke på grunn av SDK-en;
  Linux CI med eksakte versjoner for begge nye Python-eksemplene bestod senere.
  Linux CI for lag 2 installerte separat mcp 2.3.0 og bestod 47 delte tester
  ([kjør 47383895934](https://github.com/microsoft/mcp-for-beginners/actions/runs/47383895934));
  dette er ikke evidens for disse nye eksemplene eller httpx2 2.17.0.
- P2-abonnementer, Tasks, OpenTelemetry-propagasjon, avanserte JSON Schema-
  øvelser, isolering av cache-treff og ekstra Apps-/samsvar mellom autentiseringsspråk
  utsettes. Eksisterende TypeScript Apps-/og CIMD-eksempler dupliseres ikke.
  Begrensningen i Java 2.2 for utvidelser i moderne klienter er fortsatt det separat
  fastslåtte gapet i versjonsmerknadene; det er ikke utledet nye påstander om SDK-er som ikke støttes.
- Begge eksempelfamiliene er registrert i den eksisterende mekanismen for eksempel-CI. Endringer i den delte
  driveren velger alle seks eksemplene; tester for hver leksjon velger de
  tre tilsvarende språkvariantene. Testpakken for velgeren består 53 tester.
- Alle åtte nye README-filer består markdownlint-cli2 0.24.2 med MD013 deaktivert
  fordi dette repositoriet ikke setter en streng linjegrense. Dokumentasjonen til avhengighetene
  `node_modules` er utelatt.
- Engelske lokale mål og overskriftsfragmenter kontrolleres separat fra
  eksterne URL-er og genererte oversettelser. Revisjonen av kildeendringene kontrollerte
  185 engelske filer og 1 748 lokale lenker: null manglende mål og null ugyldige
  fragmenter; 1 087 eksterne lenker ble ikke hentet. Ekstern HTTP-tilgjengelighet og
  reparasjon av genererte oversettelser er **IKKE VERIFISERT** her; blokeringen av opprydding i lag 2
  gjelder fortsatt. Det hevdes ikke at alle lenker i hele repositoriet er feilfrie.
- Den gjentatte mønsterkontrollen av sporede filer finner fortsatt historiske forklaringer,
  negative tester, eksisterende kompatibilitetsinnhold og genererte oversettelser.
  Nye servere implementerer ikke fjernede operasjoner; fraværsassertioner i den
  delte driveren er tilsiktet. Den historiske oversikten er ikke slettet for å
  frambringe et bokstavelig nullresultat.

### Sikkerhetsoppfølging

Gjennomgangen av åpne saker fant ingen vanlig åpen sak som rapporterer en sikkerhetsfeil.
Dependabot-varsler 1599/1601 identifiserer `python-dotenv==1.2.1` i Python-løsningene for
modellklient og avgrenset autentisering. En separat commit låser begge til 1.2.2,
den første rettede versjonen for
[GHSA-mf9w-mj56-hr94 / CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
De seks målrettede testene for modellklienten/og autentisering bestod med advarsler behandlet som feil.
Disse eksemplene laster dotenv-filer; bruk av de berørte omskrivings-API-ene fra sikkerhetsvarselet
ble ikke funnet, så det hevdes ikke at eksemplene kan utnyttes.

Aktive GitHub-kontroller rapporterer at 1599/1601 fortsatt er åpne til denne rettelsen når standard-
grenen og skannes på nytt. Varslene 1602/1603 er nå rettet etter at fjerningen i leksjon 14
ble slått sammen til main; 1310 er allerede rettet. Ingen varsler ble avvist manuelt.

Den siste npm-gjenopprettingen avdekket også to transitive `cross-spawn` sikkerhetsvarsler i
begge de nye TypeScript-låsefilene: kritisk
[GHSA-ghv9-86vm-4v8m](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
og alvorlig [GHSA-m6qr-m48x-3xhh](https://github.com/advisories/GHSA-m6qr-m48x-3xhh).
Begge gjelder den løste versjonen 7.0.6 og er rettet i 7.1.0. Eksempelklientene
starter faste kjørbare filer i stedet for å godta vilkårlige kommandoer;
avhengighetsfunnet innebærer ikke en påstand om et demonstrert angrep på eksemplene.

Det konfigurerte npm-speilet mangler 7.1.0, og TLS-forbindelsen direkte til npm-registeret mislyktes.
I tråd med den eksisterende konvensjonen fra leksjon 3.05 overstyrer begge nye manifestene nå
`cross-spawn` med det oppstrøms 7.1.0-utgivelsesarkivet på den uforanderlige commit-en
`515dc55a97592a3d96745b8ed47d084baff00f1f`. Den kommenterte utgivelsestaggen ble kontrollert
via GitHub; taggen er ikke GPG-verifisert. npm genererte låseoppføringene og
SHA-512-integritetsverdiene, og `npm ci` verifiserte arkivet. `npm ls cross-spawn`
rapporterer bare 7.1.0 i hvert eksempel. Begge byggene og alle ti TypeScript-testene
bestod på nytt. MCP SDK-versjonspinnene er uendret.

En påfølgende `npm audit --json` mislyktes med HTTP 429 hos den konfigurerte revisjons-
proxyen. Den dupliserte revisjonen av det andre eksempelet ble ikke forsøkt etter denne hastighetsbegrensningen.
Derfor er en ny full npm-revisjon **IKKE VERIFISERT**, og det hevdes ikke at det er null sårbarheter;
de to spesifikke varslingsområdene og den rettede oppstrømsversjonen ble
verifisert uavhengig med GitHub.

### CI-evidens etter at funksjons-PR-en ble åpnet

[Kjøring 47389520063](https://github.com/microsoft/mcp-for-beginners/actions/runs/47389520063)
ble fullført uten feil på revisjon `271314b463f09e460101b68ab10130c1373491f5`,
før den separate oppfølgingen for cross-spawn. Alle de seks nye eksempeljobbene bestod.
Den tilstandsløse Python-jobben `145239511138` installerte `httpx2==2.17.0` og bestod
fem tester på 5,978 s; MRTR-jobben `145239511018` installerte den samme eksakte versjonen og
bestod fem tester på 9,536 s. Dette løser kjøring med eksakt versjon for disse
uendrede Python-kildene uten å skjule begrensningen i det lokale speilet.
Den delte Python-jobben `145239515462` installerte dotenv 1.2.2 og bestod 47 tester.
De påfølgende TypeScript-endringene som bare gjaldt avhengigheter, ble bygget og testet på nytt
lokalt; denne tidligere CI-kjøringen er ikke evidens for de endelige låsefilene.

### Engelske kilder som skal regenereres for lag 3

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

Arbeidsrapporten og koden/konfigurasjonsfiler/testfiler krever ikke oversettelse.
Fjerningslaget er allerede flettet inn via PR 1353; funksjons-PR-en retter seg mot main
uten rebase eller å ta med slettingene på nytt.

## Oppdeling av PR-er og regenerering av oversettelser

1. `chore(samples): migrate to MCP spec 2026-07-28`: denne oversikten, gjenværende
   migreringer, avhengige tester/dokumentasjon og faktiske valideringsbevis.
2. `chore(content): remove samples invalid under MCP 2026-07-28`: fjerningene innenfor godkjent omfang
   og merknader om erstatninger, lenker og registreringer av testserier; oppgi begrunnelsene.
3. `feat(samples): add MCP 2026-07-28 samples`: P1-eksempler først, én commit per
   nytt eksempel, kjørbar språkparitet, deretter P2 bare der det støttes og er verifisert.

Hver PR må inneholde de relevante tabellene, faktiske versjonsendringer (inkludert
«ingen» hvis versjonsbindingene allerede samsvarer), kjøringsbevis, uløste mangler og
de nøyaktige engelske filene som krever regenerering av oversettelser.
Senere PR-er avhenger av det foregående laget; ikke slå sammen nytt innhold før
fjerningslaget er gjennomgått. Ikke slå sammen noen PR automatisk.

Den faktiske listen over engelske kildefiler for lag 1 finnes under
[Resultater for lag 1](#english-files-needing-translation-regeneration); listen for lag 2 finnes under
listen for [Resultater for lag 2](#english-sources-for-layer-2-regeneration).
Lag 3 må legge til sin egen `git diff --name-only` liste. De tilsvarende genererte
språkene er: ar, bg, bn, cs, da, de, el, en, es, et, fa, fi, fr, he, hi, hr,
hu, id, it, ja, km, kn, ko, lt, ml, mr, ms, my, ne, nl, no, pa, pcm, pl, pt-BR,
pt-PT, ro, ru, sk, sl, sr, sv, sw, ta, te, th, tl, tr, uk, ur, vi, zh-CN,
zh-HK, zh-MO, zh-TW.

Det kan også være nødvendig å regenerere engelske migreringer fra før dette øyeblikksbildet:
2 896 samsvarende oversettelser inneholder fortsatt protokollterminologi. Dette tallet er
et flagg i oversikten, ikke et bevis på at alle disse oversettelsene er feil.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->