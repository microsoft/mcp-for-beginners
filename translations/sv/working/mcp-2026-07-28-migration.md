# MCP 2026-07-28 – migreringsinventering

Den här lektionen gäller [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Inventeringsdatum:** 2026-12-04.
**Baslinje:** `752147d06c4577ba597d187625e29159ffa7b783`.
**Status:** inventering med migrering i lager 1, borttagning i lager 2 och exempelutfall i lager 3;
inte ett intyg om att hela kodarkivet är färdigt.
Utfall i lager 1 (migrerings) utfall redovisas i
[Utfall i lager 1](#layer-1-outcomes-migration-pr). Faktiska borttagningar redovisas
i [borttagningsregistret](#removal-ledger) och
[Utfall i lager 2](#layer-2-outcomes-removal-pr). Nya körbara exempel och
återstående luckor redovisas i [Utfall i lager 3](#layer-3-outcomes-feature-pr).

## Omfattning och metod

Innan någon fil i kodarkivet redigerades inventerades alla 13 887 spårade sökvägar.
Textfiler, inklusive alla spårade översättningar, genomsöktes efter de begärda
mönstren för version, livscykel, Roots, Sampling, Logging, transport, Tasks och förlopp.
Beroendemanifest inventerades oberoende av träffar på nyckelord.
Inventeringen hittade 77 manifest, 160 engelska lektions-/exempel-README- eller modul-
Markdown-poster, 156 engelska filer som matchade gamla eller nya protokolltermer och
2 896 matchande översatta filer i 55 språkkataloger.
Detta är filantal, inte antal trasiga exempel.

Sökningarna omfattade `2025-11-25`, `protocolVersion`, `MCP-Protocol-Version`,
`initialize`, `notifications/initialized`, `Mcp-Session-Id`, sessionslager,
klibbig routning, `roots/list`, `list_roots`, `listRoots`, återanrop för roots/ändrings-
aviseringar, `sampling/createMessage`, `create_message`, `createMessage`,
`sampling_callback`, `logging/setLevel`, `set_logging_level`,
`ctx.log/debug/info/warning/error`, `send_log_message`, `notifications/message`,
`ping`, `send_ping`, resursprenumerationer, `Last-Event-ID`, `tasks/result`,
`tasks/list`, `-32002`och förlopp från klient till server.
Tilläggsuppsättningen omfattade även anteckningsböcker, skript, manifest och låsfiler.

De flesta exempel har redan porterats i tidigare ändringar. Ett matchande ord är inte
ett bevis på äldre beteende på trådnivå. Exempelvis kontrollerar negativa tester att en borttagen
header saknas; Apps-lektionen har ett vanligt verktyg med namnet `ping`; och Java
använder `initialize` för en nyckelgenerator. Inget av detta är ett protokollbaserat keep-alive.

## Auktoritativa källor och avvikelser från begäran

Läs innan du klassificerar exempel:

- [Slutlig ändringslogg](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Register över föråldrade funktioner](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Blogginlägg om releasekandidaten](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)
- [Föråldrade funktioner i Python SDK](https://py.sdk.modelcontextprotocol.io/deprecated/)
- [Befintlig migreringslektion](../01-CoreConcepts/mcp-2026-07-28.md)
- [Slutliga versionsregler](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Slutliga MRTR-regler](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Tasks-tillägget](https://modelcontextprotocol.io/extensions/tasks)

| Begärd funktionsgrupp | Verifierad status och implementeringskonsekvens |
| --- | --- |
| Handskakning, protokollsessionsheader, protokollbaserat keep-alive | Borttaget från den moderna kärnan; behåll negativa tester och avsiktlig kompatibilitetsdokumentation, inte aktivt rekommenderad användning. |
| Roots-, Sampling- och Logging-funktioner | Föråldrade, inte borttagna; tidigaste möjliga borttagning är en revision den 2027-07-28 eller senare. Introducera dem inte i nya exempel. |
| Ersättning för Sampling | Det normativa registret rekommenderar direkta provider-API:er. MRTR ändrar leveransen av den fortfarande föråldrade Sampling-payloaden; det gör inte Sampling till en aktiv, icke-föråldrad funktion. Föredra befintliga exempel med direkta providers. |
| Elicitation | Använd MRTR. Slutliga `inputRequests` värden innehåller `method` och `params`; kopiera inte den föråldrade `type`/`schema` formen från RC-bloggen. |
| Ersättning för Roots | Använd explicita verktygsargument, resurs-URI:er eller serverkonfiguration. En inbäddad Roots-begäran är kompatibilitetsstöd, inte den föredragna nya utformningen. |
| Begäransmetadata | Protokollversion och klientfunktioner krävs; klientidentitet är SHOULD, inte MUST. Skicka identitet i dessa exempel. Det är inte autentisering. |
| Upptäckt och HTTP-routning | Implementera upptäckt; spegla metod och protokollversion i HTTP-headers. `Mcp-Name` gäller namngivna operationer, inte urskillningslöst alla RPC-anrop. |
| Resultat och cacheledtrådar | Vanliga resultat i kärnan använder `complete`; MRTR använder `input_required`. Upptäcktsresultat som kan cachas när de är färdiga/list/read-resultat kräver `ttlMs` och `cacheScope`; alla resultat kan inte cachas. |
| Tasks | Tillägget introducerar `resultType: "task"`. Behåll det i stället för att tvinga varje svar till `complete`get/update/cancel; borttagna list-/resultatoperationer är inte ersättningar. |
| Aviseringar och strömning | Använd POST-svarsprenumerationer som uttryckligen aktiverats för ändringar. Förlopp går från server till klient och är begränsade till begäran. Ingen fristående GET eller återupptagning av händelseuppspelning/. |
| Loggar | Föredra språkets loggning till stderr och OpenTelemetry. Protokollloggning per begäran är fortfarande ett föråldrat kompatibilitetsbeteende, inte ett nytt exempel på observerbarhet. |
| Auktorisering och scheman | Validera en eventuell utfärdare innan kodinlösen; bind autentiseringsuppgifter till utfärdaren; föredra CIMD/förregistrering framför DCR. Använd faktiskt stöd för JSON Schema 2020-12, inklusive lokala referenser och begränsad validering. |
| Granskning av bokstavligt noll antal träffar | Oförenligt med behållna översättningar, den obligatoriska historiska migreringsrapportens/förklaringar, negativa tester och giltiga inbäddade kompatibilitetspayloads. Redovisa råa träffar och klassificera varje undantag; radera inte användbara tester eller skriv om historiken för att konstruera noll träffar. |

Det föråldrade registrets påstående om att inga funktioner har tagits bort *enligt
livscykelpolicyn* upphäver inte de inkompatibla borttagningarna i ändringsloggen.
Den slutliga specifikationen, inte den historiska bloggen om releasekandidaten, är styrande.

## SDK-stöd

Versionsinformation kontrollerades i stället för att protokollstöd härleddes från ett huvud-
versionsnummer. Stödets lägstanivå och kodarkivets testade/låsta målversion är separata.
Behåll de aktuella målversioner som krävs enligt [AGENTS.md](../AGENTS.md), i stället för att
nedgradera redan migrerade exempel till den första version som stöder dem.
Inget exempel är LEGACY enbart för att en lokal kompilator eller paketspegel saknas.

| SDK | Första stabila stödet enligt versionsinformation | Befintligt mål i kodarkivet | Anmärkningar |
| --- | --- | --- | --- |
| Python | [2.0.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.0.0) | 2.3.0 | Använd `MCPServer` och modern `Client`; granska den faktiska upptäcktstrafiken. |
| TypeScript/modulärt JavaScript SDK | [kärna 2.0.0](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol%2Fcore%402.0.0) och motsvarande modulära paket | 2.4.0; Node-adapter 2.1.2 | Den gamla monolitiska/äldre adaptern är inte målet. Paketen har oberoende adapterversioner. |
| C# | [2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | 2.4.0, net10.0 | Verifiera upptäckt/och förhandling per begäran, inte bara paketreferenser. |
| Java | [2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | 2.2.0 | Använd `io.modelcontextprotocol.modern`. Versionsinformationen anger uttryckligen att moderna klienttillägg ännu inte stöds. |
| Spring AI | [verifierad stödjande version 2.1.0](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) | 2.1.0 | Explicit `MODERN` finns i serverkonfigurationer. Den tidigaste stödjande versionen har inte fastställts oberoende. |
| Rust | [rmcp 3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | 3.12.1 | `serve()` väljer i sig fortfarande den äldre livscykeln; använd en explicit upptäcktslivscykel. |
| Inspector | [2.17.0, aktuell stabil version](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0) | 2.17.0 | Versionen innehåller säkerhetskorrigeringar. Ersätt den inte med en äldre standardversion från en spegel. |

## Exempelinventering och beslut

Sökvägar med klammerparenteser anger syskonmappar, inte ytterligare oinspekterade projekt.
`ok` betyder att ingen aktiv förbjuden användning identifierades i den statiska inventeringen; körning
förblir **OVERIFIERAD** tills den redovisas nedan. En stödjande SDK-version är inte ett
påstående om att alla valfria tillägg är implementerade. Delade testmanifest ärver
SDK-versionen från sitt ägande exempel; exempel som bara använder moln-SDK:er är inte MCP-server-SDK:er.

| fil/mapp | lektion | språk/SDK | använda funktioner | status (borttagen/föråldrad/ok) | stöder SDK:n 2026-07-28? (Ja/Nej + version) | beslut (MIGRERA / TA BORT / ÄLDRE / BEHÅLL) |
| --- | --- | --- | --- | --- | --- | --- |
| `02-Security/samples/cimd-dcr-auth` | Säkerhet | modulärt TypeScript SDK | Modern HTTP, CIMD, utfärdarkontroller, explicit DCR-kompatibilitet | ok | Ja, 2.4.0 | BEHÅLL |
| `03-GettingStarted/01-first-server/solution/{dotnet,java,python,rust,typescript}` | Första servern | C#, Spring AI, Python, Rust, TypeScript | Upptäckt, verktyg, stdio/HTTP, metadata | ok | Ja, 2.4.0 / 2.1.0 med Java 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | BEHÅLL |
| `03-GettingStarted/02-client/solution/{dotnet,java,python,rust,server,typescript}` | Klient | C#, Java, Python, Rust, TypeScript | Modernt upptäckt och kalkylatoranrop | ok | Ja, 2.4.0 / 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | BEHÅLL |
| `03-GettingStarted/02-client/client_example_{csharp.cs,java.java,python.py,typescript.ts}` | Klientlistningar | C#, Java, Python, TypeScript | Moderna klientexempel som täcks av testsviter | ok | Ja, låses av den ägande testsviten | BEHÅLL |
| `03-GettingStarted/02-client/client_example_rust.rs` | Övergiven klientlistning | Rust | Äldre `serve()` och sökväg till obefintlig syskonkalkylator | borttagen | Ja, rmcp 3.12.1 stöder ersättningen | TA BORT: klart i lager 2; dubblett av körbar Rust-lösning |
| `03-GettingStarted/03-llm-client/solution/{dotnet,java,python,rust,typescript}` | Modellklient | C#, Java, Python, Rust, TypeScript | Direkt providerintegration och verktygsdistribution | ok | Ja, ägande manifest använder aktuella målversioner | BEHÅLL |
| `03-GettingStarted/04-vscode/solution` | VS Code | Värdkonfiguration | Starta lokal kalkylator | ok | Ja, refererar till moderna servrar; värdstöd separat | BEHÅLL |
| `03-GettingStarted/05-stdio-server/solution/{dotnet,python}` | Stdio | C#, Python | Modern lokal transport | ok | Ja, 2.4.0 / 2.3.0 | BEHÅLL |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Stdio | TypeScript | Aktuell modulär server men föråldrad paketbeskrivning | ok | Ja, 2.4.0 | MIGRERA: korrigera specifikationsetiketten och verifiera den körbara filen. **Klart i lager 1:** `package.json` beskrivningen anger nu 2026-07-28; bygge, rå stdio-tråd och Inspector 2.17.0 verifierade (se utfall) |
| `03-GettingStarted/06-http-streaming/solution/{dotnet,python}` | Strömmande HTTP | C#, Python | Förloppsinformation per begäran och tillståndslösa anrop | ok | Ja, 2.4.0 / 2.3.0 | BEHÅLL |
| `03-GettingStarted/06-http-streaming/solution/java/{calculator-client,calculator-server}` | Strömmande HTTP | Java/Spring AI | Modern klient, MODERN server, förlopp | ok | Ja, 2.2.0 / Spring AI 2.1.0 | BEHÅLL |
| `03-GettingStarted/06-http-streaming/solution/rust/{calculator-httpclient,calculator-httpserver}` | Strömmande HTTP | Rust | Explicit upptäckt, tillståndslös HTTP | ok | Ja, 3.12.1 | BEHÅLL |
| `03-GettingStarted/07-aitk/solution` | Verktygsuppgift | Python-listning | Kvadratrotverktyg för kalkylator | ok | Ja, refererad Python 2.3.0-lösning | BEHÅLL |
| `03-GettingStarted/10-advanced/code/{python,typescript}` | Avancerad server | Python/TypeScript | Scheman och lågnivåhanterare för verktyg | ok | Ja, 2.3.0 / 2.4.0 | BEHÅLL |
| `03-GettingStarted/11-simple-auth/code/basic/{python,typescript}` | Lokal bearer-autentisering | Python/TypeScript | Skyddad modern slutpunkt | ok | Ja, 2.3.0 / 2.4.0 | BEHÅLL |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/{python,typescript}` | JWT-labb | JWT-bibliotek, inget MCP-SDK | Övningar i tokenverifiering | ok | Ja via medföljande moderna autentiseringsexempel; inget fristående MCP-beroende | BEHÅLL |
| `03-GettingStarted/11-simple-auth/solution/{python,typescript}` | Omfångsbegränsad autentisering | Python/TypeScript | JWT-åtkomsttoken och moderna verktyg | ok | Ja, 2.3.0 / 2.4.0 | BEHÅLL |
| `03-GettingStarted/14-sampling/code/python` | Modellbegäranden som ägs av klienten | Python | MRTR som bäddar in föråldrad Sampling, provideråteranrop, jämförelse med direkt LLM | föråldrad | Ja, 2.3.0; inte ett undantag på grund av SDK-brist | TA BORT: klart i lager 2; ersättningar med direkt provider och elicitation länkade |
| `03-GettingStarted/14-sampling/solution/python` | Tilldelning av produktbeskrivning | Python | Samma utfasade Sampling-nyttolast via MRTR | utfasad | Ja, 2.3.0 | TA BORT: hanteras i lager 2; användbara lärdomar behålls i ersättningsanteckningen |
| `03-GettingStarted/15-mcp-apps/{assignment/typescript/my-app,code/typescript/my-app,ext-apps/examples/basic-host}` | MCP-appar | TypeScript; ext-apps | UI-resurser, sandlådevärd, appverktygsanrop | ok | Ja, core 2.4.0; ext-apps 2.0.4 | BEHÅLL; skilj programverktygets namn från borttaget core-RPC |
| `03-GettingStarted/15-mcp-apps/code/typescript` | Appstartare | npm-omslag | Starta underordnat projekt | ok | Ja via underordnat manifest | BEHÅLL |
| `03-GettingStarted/16-foundry-toolbox/python` | Foundry Toolbox | Python/leverantörs-SDK | Upptäckt av Toolbox mot extern tjänst | ok | Ja, MCP 2.3.0; aktiv tjänst ej verifierad | BEHÅLL |
| `03-GettingStarted/samples/{csharp,java/calculator,javascript,python,rust,typescript}` | Kalkylatorer | Alla sex huvudspråk | Verktyg, upptäckt, moderna transporter | ok | Ja, aktuella målversioner | BEHÅLL |
| `03-GettingStarted/tests/{dotnet,javascript,python}` | Gemensamma kontroller | C#, Node, Python | Positivt modernt beteende och negativa kontroller av borttagna metoder | ok | Ja, versioner för respektive exempel | MIGRERA endast tester som är kopplade till ändrade/borttagna exempel; behåll negativa kontroller |
| `04-PracticalImplementation/samples/csharp/{src/AppHost,src/Calculator,src/ServiceDefaults,tests}` | Praktisk driftsättning | C#/Aspire | Modern HTTP och standardinställningar för tjänster | ok | Ja, MCP 2.4.0; infrastrukturprojekt saknar MCP-beroende | BEHÅLL |
| `04-PracticalImplementation/samples/java/containerapp` | Innehållssäkerhet | Java/LangChain4j | Moderna verktygsanrop och extern säkerhetsleverantör | ok | Ja, modern klient konfigurerad; leverantören kräver autentiseringsuppgifter | BEHÅLL |
| `04-PracticalImplementation/samples/{javascript,typescript,python}` | Praktiska servrar | JavaScript, TypeScript, Python | Moderna verktyg/resurser/promptar | ok | Ja, 2.4.0 / 2.3.0 | BEHÅLL |
| `04-PracticalImplementation/pagination` | Sidindelning | Python | Begränsad listning och markörer | ok | Ja, gemensam Python 2.3.0-testsvit | BEHÅLL |
| `05-AdvancedTopics/samples` och rotens krav | Gemensam avancerad testsvit | Python | Explicita handtag, MRTR-elicitering, förlopp, direktleverantör, kötransport | ok | Ja, 2.3.0 | BEHÅLL; utöka språkstödet separat |
| `05-AdvancedTopics/mcp-root-contexts` | Explicit kontext | Gemensam Python-testsvit | Explicita argument/resurser och auktoriserade handtag, inte Roots-funktion | ok | Ja, 2.3.0 | BEHÅLL: redan en användbar ersättning |
| `05-AdvancedTopics/mcp-sampling` | Direkt generering via leverantör | Gemensam Python-testsvit | Provider Responses API, inte protokoll-Sampling | ok | Ja, 2.3.0 | BEHÅLL: ersättning som rekommenderas av registret |
| `05-AdvancedTopics/mcp-oauth2-demo` | OAuth | Java/Spring AI | MODERN skyddad server | ok | Ja, 2.2.0 / 2.1.0 | BEHÅLL |
| `05-AdvancedTopics/web-search-mcp` | Webbsökning | Gemensam Python-testsvit | Sökverktyg och direkta anrop till leverantören | ok | Ja, 2.3.0 | BEHÅLL |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Agentintegration | Python/anteckningsbok | Lokal MCP-brygga och molngräns | ok | Ja, gemensam version 2.3.0; aktiv tjänst ej verifierad | BEHÅLL |
| `05-AdvancedTopics/mcp-foundry-toolbox/{python,dotnet/Caller,dotnet/HostedAgent,dotnet/tests}` | Värdbaserad agent | Leverantörs-/Agent-SDK:er | Godkännande av extern Toolbox och verktygssökning | ok | Inget direkt MCP-server-SDK; externt protokoll ej verifierat | BEHÅLL, behåll uttryckligen reservationer om tjänsteversioner |
| `06-CommunityContributions/samples/python` | CSV-bidrag | Python | Moderna verktyg och begränsad CSV-inmatning | ok | Ja, 2.3.0 | BEHÅLL |
| `07-LessonsfromEarlyAdoption/samples/python` | Scenarier för tidig användning | Python | Moderna verktyg och tester isolerade från leverantören | ok | Ja, 2.3.0 | BEHÅLL |
| `08-BestPractices/samples/python` | Bästa praxis | Python | Validering av verktyg, begränsat beteende, moderna metadata | ok | Ja, 2.3.0 | BEHÅLL |
| `08-BestPractices/reliability-sidecars/python` | Sidokomponent för tillförlitlighet | Python, inget MCP-beroende | Applikationsnivåns återförsök och idempotens | ok | Inget wire-SDK; kan användas tillsammans med moderna servrar | BEHÅLL |
| `09-CaseStudy/docs-mcp/solution/python` | Dokumentationshämtning | Python | Moderna dokumentationsverktyg och studieplaner | ok | Ja, 2.3.0 | BEHÅLL |
| `09-CaseStudy/docs-mcp/solution/scenario3` | Redigerardokumentation | Värdkonfiguration | Extern server i VS Code | ok | Extern värd/serverbeteende ej verifierat | BEHÅLL |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/{lab2/code,lab3/code/weather_mcp,lab4/code/github_mcp_server}` och rotens pyproject | Arbetsflödeslabb | Python | Webbläsare/väder/GitHub-verktyg, upptäckt, uttryckliga godkännanden | ok | Ja, 2.3.0 | BEHÅLL |
| `11-MCPServerHandsOnLabs/solution` och requirements-test | Databas/RAG-labb | Python | Moderna verktyg, MRTR, utfasat protokollanrop för loggning | utfasad | Ja, 2.3.0 | MIGRERA loggutskrift till stderr och uppdatera beroende kontroller/dokumentation. **Hanteras i lager 1:** `sales_summary` loggar till stderr via `logging`; wire-test, fem labb-README-filer och `VALIDATION.md` uppdaterade (se resultat) |
| `00-Introduction`, `01-CoreConcepts`, `02-Security`, `03-GettingStarted`, `04-PracticalImplementation`, `05-AdvancedTopics`, `06-CommunityContributions`, `07-LessonsfromEarlyAdoption`, `08-BestPractices`, `09-CaseStudy`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit`, `11-MCPServerHandsOnLabs`, `12-tooling` Löpande lektionsprosa på engelska | Läroplan | Dokumentation och kodsnuttar | Aktuella förklaringar och historiska/hänvisningar till utfasning | ok | Använd tabellen för respektive SDK på kodsnuttarna | MIGRERA återstående rekommendationer/endast navigering; behåll korrekta varningar |
| `01-CoreConcepts/mcp-2026-07-28.md` | Vad har ändrats | Historisk jämförelse | Avsiktliga före/och efter-exempel för wire-format | ok | Inte ett körbart äldre exempel | BEHÅLL; ta aldrig bort |
| `AUDIT_REPORT.md`, `REMEDIATION_REPORT.md`, `changelog.md` | Historiska belägg | Dokumentation | Tidigare versioner och dokumenterade begränsningar | ok | Inte körbara exempel | BEHÅLL historiken; lägg till aktuella resultat |
| `translations/**`, `translated_images/**` | Genererad läroplan | Genererade kopior | Äldre protokollhänvisningar, inklusive redan borttagna engelska lektioner | utfasad/borttagna hänvisningar | Dra inga slutsatser om SDK-stöd från översatt prosa | LÄMNA orörda; generera på nytt från berörda engelska källor |

Det finns inga bekräftade LEGACY-exempel med SDK-stöd som saknas i den här första inventeringen.
Lägg inte till en felaktig äldre banner för ett SDK med modernt stöd bara för att körningen misslyckas
på den här datorn. Saknat funktionsstöd hör hemma i tabellen över luckor.

## Förteckning över borttagningar

Lager 2 tar bort följande filer från basen i lager 1. Sökvägarna nedan är
historiska anteckningar, inte länkar till filer som inte längre finns. Den skyddade
lektionen ”Vad har ändrats” och de genererade översättningarna lämnas oförändrade.

| Faktiskt borttaget eller kvarvarande område | Orsak | Vad som ersätter det |
| --- | --- | --- |
| TA BORT `03-GettingStarted/02-client/client_example_rust.rs` | Äldre livscykel; duplicerar den körbara, moderna Rust-klienten och saknar ett fristående manifest/testpost; hänvisar till en syskonserver som inte finns | [Modern Rust-lösning](../03-GettingStarted/02-client/solution/rust/README.md); klientlektionen behåller den länken och lägger till en ersättningsanteckning |
| TA BORT `03-GettingStarted/14-sampling/code/python/{.env.example,README.md,client.py,provider.py,requirements.txt,server.py,server_direct_llm.py}` | MRTR-transporten är modern, men Sampling är fortfarande utfasat; jämförelsen med direktleverantör duplicerar befintlig undervisning om generering | [Modellklienter med direktleverantör](../03-GettingStarted/03-llm-client/README.md), [direkt generering](../05-AdvancedTopics/mcp-sampling/README.md), och [MRTR-elicitering](../05-AdvancedTopics/mcp-protocol-features/README.md) |
| TA BORT `03-GettingStarted/14-sampling/solution/README.md` och `solution/python/{.env.example,README.md,client.py,requirements.txt,server.py}` | Produkttilldelningen upprepar samma utfasade funktion och är beroende av den borttagna leverantörshjälparen | [Ersättningsanteckning för lektionen](../03-GettingStarted/14-sampling/README.md); ingen duplicerad tilldelning eller trasig framtida exempellänk |
| TA BORT handledningsavsnitt och kodsnuttar från `03-GettingStarted/14-sampling/README.md` | Den gamla texten framställde felaktigt MRTR som ett sätt att göra Sampling aktuellt | Kort ersättningsanteckning på den befintliga sökvägen, med direktleverantör/aktuell elicitering och normativa hänvisningar till utfasningsändringen/i ändringsloggen |
| TA BORT `03-GettingStarted/tests/python/test_sampling.py`; ersätt endast skyddskontroller som är oberoende av funktioner | Exempelspecifik katalog/leverantörskontroller har inte längre något tillhörande exempel; att ta bort orelaterat skydd för fortsättning skulle försämra täckningen | [Eliciteringsfixtur endast för testning](../../../03-GettingStarted/tests/python/mrtr_fixture.py), [MRTR-regressioner](../../../03-GettingStarted/tests/python/test_mrtr.py), och befintliga [tester av direktleverantör](../../../03-GettingStarted/tests/python/test_llm.py); `test_auth.py` behåller kopplingen till autentiserat subjekt |
| Fristående Roots/mappnamn för Sampling-lektionen i modul 05 | Inte aktuella för borttagning: innehållet lär redan ut explicit kontext/direkta API:er | Behåll aktuella ersättningar och förtydliga utfasningsanteckningarna |
| Appens applikationsverktyg heter `ping` | Inte ett borttaget core-RPC; vanliga `tools/call` namn definieras av applikationen | Behåll Apps-funktionaliteten; förtydliga eller byt endast namn vid behov för att undvika förväxling |

Totalt 15 filer togs bort: Rust-listningen, 13 kod- och/dokumentationsfiler för lektion 14
samt Sampling-testfilen. Lektionssökvägen finns kvar som en kort anteckning.
Inga SDK-versioner ändrades; borttagningen av två inaktuella manifest är ingen versionshöjning.

Reparationer av inkommande navigering omfattar roten `README.md`, `study_guide.md`,
`03-GettingStarted/README.md`, klient- och avancerade serverlektioner, Apps-
navigering, dokumentation av delade Python-tester och den aktuella `changelog.md`
posten. Historiska ändringsloggar/nämner sökvägar som historik, inte som aktiva
länkar eller instruktioner. `.github/samples.json` registrerar inte längre något av de borttagna exemplen
och kontroller av dokumentationssnuttar förväntar sig inte längre Python-kodblock
i ersättningsanteckningen, och CI-regressionstester för urval avvisar utgångna rötter.

Integritet vid fortsättning, utgångstid, begärandens/koppling till anropare och identisk uppspelning
täcks fortfarande via riktig SDK-elicitering. Testfixturen är inte ett
nytt exempel på en lucka, ett produktionssystem för godkännanden eller en ersättning för lager 3.

## Läroplansöversikt

Språk avser körbar källkod eller demonstrerade kodsnuttar, inte översättningar.
Modul 03 stöder vanligtvis Python, TypeScript, C#, Java och Rust; dess JavaScript-
kalkylator är också ett exempel i första klass. Modul 05 består mest av Python samt Java-
OAuth och Python-/C-# värdbaserade agenter. Språkutelämnanden nedan betyder inte att SDK-stöd saknas.

| Modul/lektion | Begrepp | Språk eller format |
| --- | --- | --- |
| 00 Introduktion; ordlista | Värdar, klienter, servrar, terminologi | Begreppsmässigt |
| 01 Grundbegrepp; vad har ändrats | Verktyg/resurser/promptar, metadata, upptäckt, historisk jämförelse | Python, JavaScript, C#, Java-kodsnuttar; migreringsdiagram |
| 02 Säkerhet; säkerhetskontroller; sidor om bästa praxis och snabbreferens | Auktoriseringsgränser, promptinjektion, tillit, behörighetsomfång | Begrepp, TypeScript-exempel med CIMD |
| 02 Azure Content Safety och implementeringsguide | Säkerhetsgräns för leverantör | Begrepp med länkar till praktiska exempel |
| 03.01 Första servern | Verktyg och transporter | Python, TypeScript, C#, Java, Rust |
| 03.02 Klient | Upptäckt, listning av verktyg/anrop | Python, TypeScript, C#, Java, Rust |
| 03.03 LLM-klient | Direktintegration med leverantör som hanteras av klienten | Python, TypeScript, C#, Java, Rust |
| 03.04 VS Code | Värdkonfiguration | JSON och länkar till körbara servrar |
| 03.05 Stdio | Transport via lokal process, disciplin för stderr | Python, TypeScript, C# |
| 03.06 HTTP-strömning | Tillståndslös HTTP, begärandespecifikt förlopp | Python, C#, Java, Rust |
| 03.07 Verktygslåda | Värd/modellexperiment | Python-tilldelning och vägledning för värd |
| 03.08 Testning | Wire-kontroller och leverantörsmockar | Gemensamma Python-, Node- och C-#samt Java- och Rust-testsviter |
| 03.09 Driftsättning | Tillståndslös driftsättning och auktorisering | Begreppsmässigt |
| 03.10 Avancerat | Verktyg på låg nivå och validering | Python, TypeScript |
| 03.11 Enkel autentisering | Bearer-/JWT-åtkomsttoken, behörighetsomfång | Python, TypeScript |
| 03.12 Värdar | Värdspecifik konfiguration | JSON och vägledning |
| 03.13 Inspector | Verktygsupptäckt, körning, felsökning | Inspector-kommandon |
| 03.14 Ersättningsanteckning för Sampling | Hänvisningar till direktleverantör och elicitering; utfasad handledning togs bort i lager 2 | Endast referens; ingen körbar Sampling-demonstration |
| 03.15 Apps | UI-resurs, verktyg, värd i sandlåda | Endast TypeScript |
| 03.16 Foundry Toolbox | Verktyg från extern Toolbox | Python; moln krävs |
| 03.17 Tillståndslös kärna | Upptäckt, metadata, explicita handtag, lyssnare med round-robin, privata cachetips | Python, TypeScript, C# |
| 03.18 Indata med flera turer | Elicitering, användarbeslut, skyddat tillstånd, återförsöks-ID:n, gränser för uppspelning | Python, TypeScript, C# |
| 03 Kalkylatorer | Verktygsimplementationer, fel, moderna wire-kontroller | Python, TypeScript, JavaScript, C#, Java, Rust |
| 04 Praktisk implementation; sidindelning | Verktyg/resurser/promptar, innehållssäkerhet, driftsättning, sidindelning | Python, TypeScript, JavaScript, C#, Java; sidindelning i Python |
| 05.01 Integration | Leverantörsgränser | Delad Python |
| 05.02 Multimodalt | Typat bild-/ljud-/textinnehåll | Delad Python |
| 05.03 OAuth | Modernt MCP skyddat med OAuth | Java/Spring AI |
| 05.04 Explicit kontext | Tillåtlistade argument, resurs-URI:er, tidsbegränsade handtag | Delad Python |
| 05.05 Routning | Applikationsroutning; vägledning för headers | Delad Python; ingen körbar header-gateway |
| 05.06 Direkt generering | Direktleverantörs-API, budgetar, felhantering | Delad Python |
| 05.07 Skalning | Repliker och applikationstillstånd | Konceptuellt; inget körbart round-robin-exempel |
| 05.08 Säkerhet | Auktorisering per åtgärd | Python-länkar och vägledning |
| 05.09 Webbsökning | Leverantörsbaserade verktyg | Python |
| 05.10 Realtidsströmning | Begränsade förloppsmeddelanden/avbrott | Delad Python; inget körbart prenumerationsexempel |
| 05.11 Realtidssökning | Kontextmedvetna frågor | Delad Python |
| 05.12 Entra | Identitet och auktorisering | Vägledning; molngräns |
| 05.13 Integration med Foundry-agent | MCP-brygga och isolering av leverantörer | Python/anteckningsbok |
| 05.14 Kontextutformning | Kontextbudgetar och hämtning | Delad Python |
| 05.15 Anpassad transport | Processintern kö som transporterar faktiska MCP-meddelanden | Python |
| 05.16 Protokollfunktioner | Upptäckt, MRTR-inmatning, förloppsmeddelanden, cachningstips | Delad Python |
| 05.17 Motstridiga agenter | Delade verktyg, motstående resonemangsroller | Delad Python |
| 05.18 Värdbaserad agent | Verktygslådsupptäckt, godkännanden, verktygssökning | Python, C#; moln krävs |
| 06 Gemenskapen | Bidragsutformning och begränsade CSV-verktyg | Python |
| 07 Tidig användning; Microsoft-servrar | Avvägningar för scenarier och värd-/och tjänstegränser | Python-scenarier och konceptuell vägledning |
| 08 Bästa praxis; tillförlitlighetssidoelement | Validering, återförsök, idempotens, avbrott | Python |
| 09 Fallstudieindex | Produktionsmönster och förbehåll | Konceptuellt |
| 09 Azure DevOps/YouTube | Extern automatisering och godkännande av skrivåtgärder | Konceptuellt/extern |
| 09 API Management | API-till-verktyg-gateway | Extern/molnvägledning |
| 09 Docs MCP, scenarier 1–3 | Hämtning, studieplaner, redigerarintegration | Python och värdkonfiguration |
| 09 Publora | Fjärrpublicering och auktorisering | Vägledning för extern tjänst |
| 09 Resereseagenter | Agentorkestrering | Vägledning för externt exempel |
| 10 Lab 1 | Modeller och värdar | Verktygslådekonfiguration |
| 10 Lab 2 | Webbläsarverktyg och modellklient | Python |
| 10 Lab 3 | Väderserver och Inspector | Python |
| 10 Lab 4 | Auktoriserat GitHub/VS Code-automatisering | Python |
| 11.00 Introduktion | Databasintegration | Delad Python-lösning för detaljhandel |
| 11.01 Arkitektur | Kodförråd/leverantörsgränser | Delad Python-lösning för detaljhandel |
| 11.02 Säkerhet | Butiksauktorisering och klientisolering | Delad Python-lösning för detaljhandel |
| 11.03 Konfiguration | Beroenden och lokala tjänster | Python, SQL, containrar |
| 11.04 Databas | Schema, radbaserad säkerhet, vektorer | SQL |
| 11.05 MCP-server | Modern livscykel och MRTR | Python |
| 11.06 Verktyg | Begränsade detaljhandelsfrågor | Python |
| 11.07 Semantisk sökning | Inbäddningsgräns och hämtning | Python, PostgreSQL/pgvector |
| 11.08 Testning | Protokoll- och databasintegration | Python |
| 11.09 VS Code | Lokal värdkonfiguration | JSON |
| 11.10 Driftsättning | Skyddad fjärrgräns | Vägledning; lokalt exempel använder stdio |
| 11.11 Övervakning | Applikationsloggar och mätvärden | Python; protokolloggning behöver migreras |
| 11.12 Bästa praxis | Auktorisering, felhantering, drift | Delad Python-lösning |
| 12 Verktyg; 12.01 Copilot-app | Värdkonfiguration och verktygsgodkännande | Konfiguration och vägledning |

## Analys av luckor

P1 är kärnserverns/klientkorrekthet och ersättning av borttaget undervisningsmaterial.
P2 är valfria tillägg, operativt djup och ytterligare språkparitet.
P3 är kompletterande pedagogik. Föreslagna sökvägar är inte länkar förrän de finns.
En sökning i hela kodförrådets källkod hittade inget uttryckligen körbart `subscriptions/listen`,
`tasks/get`, `tasks/update`, `traceparent`, eller JSON Schema- `2020-12` övning.
Implicit SDK-stöd är inte detsamma som en lektion där funktionen används.

| koncept | täcks för närvarande? (var) | lucka | föreslaget exempel | målmodul | språk | prioritet (P1/P2/P3) |
| --- | --- | --- | --- | --- | --- | --- |
| Tillståndslösa begäranden och uttryckliga handtag | [03.17](../03-GettingStarted/17-stateless-core/README.md), tillagt i lager 3 | Avklarat för tre språk; distribuerad beständig lagring ingår inte | Delat applikationslager, uttryckligt kundvagnshandtag, två lyssnare, ingen affinitet | 03 | Python, TypeScript, C# | P1 |
| Upptäckt och versionsval | [03.17](../03-GettingStarted/17-stateless-core/README.md), tillagt i lager 3 | Avklarat för tre språk; exakta Python-versioner verifierade i CI | Verklig STDIO-upptäckt, fel för öppningsversioner som inte stöds, HTTP-återhämtning, endast moderna SDK-klienter | 03 | Python, TypeScript, C# | P1 |
| MRTR-inmatning | [03.18](../03-GettingStarted/18-multi-round-trip/README.md), tillagt i lager 3 | Avklarat för tre språk; exakta Python-versioner verifierade i CI | Icke-känslig användarinmatning, godkänn/avböj/avbryt, skyddat tillstånd, exakt återgivning och nya ID:n | 03 | Python, TypeScript, C# | P1 |
| Ersättning av Roots | [03.17](../03-GettingStarted/17-stateless-core/README.md), tillagt i lager 3 | Avklarat för tre språk | Tillåtna dokumentnycklar som vanliga argument; inga godtyckliga sökvägar eller Roots-funktioner | 03 | Python, TypeScript, C# | P1 |
| Ersättning av Sampling | Direkta leverantörsklienter i 03.03; generering i 05.06; [ersättningsanteckning](../03-GettingStarted/14-sampling/README.md) | Avklarat genom återanvändning och nya länkar till/användarinmatningskontext mellan språk | Inget duplicerat Sampling-payloadexempel; MRTR upphäver inte utfasningen av Sampling | 03 och 05 | Befintliga Python-, TypeScript- och C-#samt Java- och Rust-klienter | P1 |
| Ändringsprenumerationer | Prosa i protokoll-/och strömningslektioner | Inget körbart valfritt strömflöde, ingen bekräftelse, taggning av aviseringar eller frånkopplingsrensning | `mcp-subscriptions` | 05 | Python, TypeScript, C# efter källverifiering | P2 |
| Tasks-tillägg | Lektionsprosa om kärnkoncept och migrering | Ingen körbar beständig uppgiftslivscykel för/hämtning/uppdatering/avbrott | `mcp-tasks` med uttrycklig tilläggsidentifiering och terminala fel | 05 | Python, TypeScript, C# efter källverifiering; lucka i den moderna klienten för Java 2.2-tillägget bekräftad | P2 |
| MCP Apps | Körbar TypeScript-server/värd i 03.15 | Python/C# paritet och värdmatris | Utöka befintlig lektion, inte ännu en TypeScript-kopia | 03.15 | Python, C# endast om SDK-API:erna för tillägget har verifierats | P2 |
| Cachens omfattning och routningsrubriker | [03.17](../03-GettingStarted/17-stateless-core/README.md) gateway- och trådkontroller | Rubrikernas enhetlighet/privata cachetips med noll TTL täcks; isolering av cacheträffar skjuts fortfarande upp | Ingen cacheimplementation eller något påstående om testad cacheåteranvändning | 03/05 | Python, TypeScript, C# | P2 |
| OpenTelemetry och stderr | stderr-loggare och övervakningsprosa | Ingen övning i spridning av spårningskontext; detaljhandelslösningen skickar fortfarande ut föråldrade protokolloggar | `mcp-observability`, uttrycklig `_meta` kontext plus infångning av stderr | 05 | Python, TypeScript, C# efter källverifiering | P2 |
| Skärpt auktorisering | TypeScript-exempel på CIMD och utfärdartester | Ytterligare språkparitet; det går inte att förutsätta att extern autentiseringstjänst har testats | Utöka befintlig autentiseringslektion i stället för att duplicera den | 02 | Python, C# efter verifierat stöd i autentiserings-SDK | P2 |
| Fullständigt JSON Schema 2020-12 | Vanliga genererade scheman | Ingen fokuserad demonstration av `$defs`/`$ref`/komposition och utdata som inte är objekt | `mcp-json-schema` med lokal enbart referenslösning och valideringsgränser | 05 | Python, TypeScript, C# efter källverifiering | P2 |
| Före/efter migrering | Skyddad lektion om vad som ändrats i 01 | Ingen körbar jämförelse av migreringen sida vid sida | Lägg till kommenterad jämförelse i befintlig lektion när ersättningsexemplen har bevisats fungera | 01 | Python först; återinför inte äldre rekommendationer | P3 |

## Verifieringsplan och belägg

**Inventeringen är slutförd:** fullständig genomsökning av spårade filer, SDK-manifest, engelsk ämneskarta,
jämförelse med den officiella specifikationen och kontroller av stöd i versionsanteckningar.
**Körningsbelägg för lager 1:** dokumenterade i
[Resultat från lager 1](#layer-1-outcomes-migration-pr). Exempel som inte ändrades i lager 1
kördes inte om, och tidigare påståenden om testning av kodförrådet utgör inte nya
belägg.

Den inledande miljöinventeringen hittade endast en Python-startare från Windows Store, inga
Node-/npm-/Java-/Maven-/eller Rust-kommandon i PATH, samt en .NET-startare utan installerad
SDK, enligt rapporten. Python-inventeringsförsöket startade ingen Python-process och
avbröts; den slutförda inventeringen använde PowerShell/i stället för .NET.
Försök med isolerad verktygsförsörjning efter konkreta fel på grund av saknade verktyg, utan att
ändra delade maskininställningar. Skyll inte på en otillgänglig körmiljö på en
sandbox och felmärk inte exemplet som LEGACY.

För varje ändrat/eller nytt exempel ska följande dokumenteras: exakt SDK-/körmiljö, bygg-/och testkommando,
avslutskod, protokoll-/versionsfel, begärandemetadata, `resultType`, cachetips,
dess exponerade funktioner och resultatet från Inspector 2.17.0. Misslyckas vid varningar om utfasning.
För rå HTTP ska obligatoriska rubriker och frånvaro av protokollsessionstillstånd valideras.
Mocka leverantörsgränser endast i tester; rapportera kontroller mot aktiva leverantörer separat.
Rensa upp alla processer som startats för verifiering.

Kör lokal validering av länkmål och fragment för engelska texter och översättningar,
och skilj tidigare fel i översättningar från regressioner. Översättningsfiler
kan inte repareras manuellt. Tillgänglighet för externa länkar är en separat nätverks-
kontroll; en Markdown-sökning som bara kontrollerar syntax är ingen länkkontroll.
Påstå inte att inga länkar är trasiga medan någon kategori fortfarande är okontrollerad eller innehåller fel.

## Resultat från lager 1 (migrerings-PR)

Datum: 2026-12-04. Gren `leestott-migrate-samples-mcp-2026-07-28`.

### Genomförda ändringar

| Sökväg | Ändring | Orsak |
| --- | --- | --- |
| `11-MCPServerHandsOnLabs/solution/server.py` | `sales_summary` loggar `sales_summary row_count=<n>` via Python `logging` (stderr) i stället för `ctx.session.send_log_message` | Protokollfunktionen Logging är föråldrad sedan 2026-07-28; SDK-hjälpfunktionen gav `MCPDeprecationWarning` (4 varningar vid baslinjekörningen) |
| `11-MCPServerHandsOnLabs/solution/tests/stdio_server.py` | Anrop `logging.basicConfig(level=logging.INFO)` i testserverns startpunkt | Gör stderr-raden synlig i trådenstestet |
| `11-MCPServerHandsOnLabs/solution/tests/test_stdio.py` | `wire` fixturen fångar stderr; `test_wire_mrtr_and_stderr_logging` kontrollerar att ingen `notifications/message` även med `io.modelcontextprotocol/logLevel: info`, kontrollerar stderr-raden och att återförsöket inte skickar någon loggavisering | Ersätter kontrollen att en protokolloggavisering tas emot |
| `11-MCPServerHandsOnLabs/{README.md,01-Architecture,05-MCP-Server,08-Testing,11-Monitoring}/README.md` | Lektionstexten säger nu att operatörsloggar går till stderr och att protokolloggaviseringar inte skickas; `08-Testing` visar ett `-W error` pytest-kommando | Håll de engelska lektionerna i linje med koden |
| `11-MCPServerHandsOnLabs/solution/VALIDATION.md` | Uppdaterade rader samt ett avsnitt om ”omvalidering 2026-12-04” | Dokumentera avvikelsen och beläggen |
| `03-GettingStarted/05-stdio-server/solution/typescript/package.json` | `description` anger 2026-07-28 (var 2025-11-25) | Inaktuell etikett; koden använde redan `serveStdio` med `legacy: "reject"` |
| `changelog.md` | Ny post för ”4 december 2026” | Konvention i kodförrådet för betydande ändringar |

### SDK-versionsuppgraderingar

Inga. Alla manifest motsvarar redan målversionerna i AGENTS.md (Python `mcp`
2.3.0, TypeScript 2.4.0 med Node-adapter 2.1.2, C# 2.4.0 på net10.0, Java SDK
2.2.0 med Spring AI 2.1.0, `rmcp` 3.12.1, Inspector 2.17.0). Stödgränserna i
SDK-tabellen ovan redovisas separat och ingen version har nedgraderats.

### Verifierade startpunkter (statisk granskning, ingen ändring behövs)

| Område | Belägg | Resultat |
| --- | --- | --- |
| TypeScript/JavaScript-klienter | `versionNegotiation` låsta till 2026-07-28 | Moderna; ingen ändring |
| TypeScript/JavaScript-stdio-servrar | `serveStdio(..., { legacy: "reject" })` | Moderna; ingen ändring |
| TypeScript/JavaScript-HTTP-servrar | `createMcpHandler` transport per begäran | Moderna; ingen ändring |
| C# | Varje klient anger `McpClientOptions { ProtocolVersion = "2026-07-28" }`; HTTP-servrar använder `WithHttpTransport(o => o.Stateless = true)` | Moderna; ingen ändring |
| Java | Varje import är `io.modelcontextprotocol.modern.*`; Spring AI-servrar väljer `MODERN` | Moderna; ingen ändring |
| Rust-stdio-servrar (`01-first-server/solution/rust`, `samples/rust`) | De anropar `.serve(stdio())` men åsidosätter `supported_protocol_versions()` till `[V_2026_07_28]` endast. I rmcp 3.12.1 `serve_server_with_ct_inner` svarar `server/discover`, accepterar den första begäran med fullständig inbäddad `_meta`och avvisar `initialize` eftersom `negotiate_protocol_version` hittar ingen version med en handskakning. Inventeringens förbehåll om `serve()` gäller klientsidan. | Modern utifrån källkodsläsning; **EJ VERIFIERAD genom körning** (ingen Rust-verktygskedja har installerats; ingen Rust-fil har ändrats) |
| Python `docs_client.py` | Standardvärdet är `PROTOCOL_VERSION` med en riktig `send_discover`; `--legacy-server` är opt-in för en uttrycklig extern slutpunkt, skriver ett meddelande till stderr och avvisas för den medföljande demon | Avsiktligt kompatibilitetsalternativ; ingen ändring |
| Python `ClientSession(*streams)` i `05-AdvancedTopics/samples/queue_transport.py` | Kördes med `python -W error`: identifieringen listar 2026-07-28, `tools/list` och `tools/call` lyckas, avslutningskod 0 | Modern; ingen ändring |
| Föräldralös `client_example_rust.rs`, lektion-14 Sampling-mappar | Inte berörd | Tillhör borttagningslagret |

### Valideringsunderlag

Värdmiljöernas körmiljöer provisionerades i en isolerad sessionsmapp; ingen delad
miljö ändrades. Python 3.13.17 (officiella NuGet-paket), Node 26.14.0
(SHA-256 verifierat mot det officiella `SHASUMS256.txt`) och npm 11.21.3.

| Kontroll | Kommando (från angiven katalog) | Resultat |
| --- | --- | --- |
| Labs-baslinje före korrigeringen | `pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning` i `11-MCPServerHandsOnLabs/solution` | 39 godkända, 1 överhoppat, 4 `MCPDeprecationWarning` från `server.py:99` |
| Filtret fångar den gamla koden | Samma kommando med den gamla `server.py` återställd | 4 misslyckades |
| Labs efter korrigeringen | Samma kommando | 39 godkända, 1 överhoppat, inga varningar (slutkörning 2026-12-04 16:42 UTC) |
| Labs-installation och kompilering (`.github/samples.json`) | `pip check`; `python -m compileall -q .` | Inga trasiga krav; avslutningskod 0 |
| TypeScript stdio-bygge | `npm ci` sedan `npm run build` i `03-GettingStarted/05-stdio-server/solution/typescript` | Avslutningskod 0 |
| TypeScript stdio-protokoll | Rå JSON-RPC över stdio | `server/discover` returnerar `resultType: "complete"` med `supportedVersions: ["2026-07-28"]`; `tools/list` och `tools/call` lyckas; `ping` och `initialize` returnerar -32601; stdout innehåller enbart JSON-RPC |
| TypeScript stdio Inspector | Inspector 2.17.0 CLI, `--protocol-era modern`, `tools/list` och `tools/call` | Lyckas |
| Exempel på kötransport | `python -W error queue_transport.py` i `05-AdvancedTopics/samples` | Avslutningskod 0 |
| Markdown-lintning | `markdownlint-cli2` på de 7 ändrade Markdown-filerna, jämfört med basversionen | 351 fynd före och efter; inga nya fynd (alla redan befintliga, huvudsakligen MD013/MD022/MD032 i gamla `changelog.md` poster) |
| Lokala länkar och fragment | Skript över de 7 ändrade Markdown-filerna | 80 lokala länkar kontrollerade, 0 saknade, 0 felaktiga fragment |

### OBEKRÄFTADE punkter och blockerare

- **Labs-databastester.** Ett test hoppas över eftersom `TEST_DATABASE_URL` inte är inställd. Ingen aktiv PostgreSQL/pgvector var tillgänglig.
- **Lokal `httpx2` låsning.** `requirements-test.txt` låser till 2.17.0; det enda indexet som gick att nå (en inaktuell Microsoft-paketproxy) har som högsta version 2.16.2 och `files.pythonhosted.org` misslyckas med TLS-handskakningen från den här värden. Den lokala Labs-testsviten kördes med 2.16.2. Inga flaggor för att kringgå TLS och inga globala installationer användes. **Uppströms CI-uppdatering rapporterad av samordnaren:** [lager 1 Linux Labs-jobb](https://github.com/microsoft/mcp-for-beginners/actions/runs/47380283122/job/145206990877) installerade exakt `mcp==2.3.0` och `httpx2==2.17.0`; `python -m pytest -q` returnerade `39 passed, 1 skipped in 3.00s` vid `2026-12-04T16:51:34.6614726Z`. Detta löser körning av Labs offline med exakt versionslås i CI, inte begränsningen hos den lokala spegeln.
- **Inspector för Labs-servern.** Kördes inte om för den här ändringen; den tidigare dokumenterade körningen finns i `VALIDATION.md`. Stdio-protokolltestet testar samma beteende.
- **Inspector-webbläge.** Inspector 2.17.0 använder som standard den äldre protokollversionen, så tillfälliga CLI-körningar mot servrar som bara stöder moderna versioner avvisas om inte `--protocol-era modern` anges. De befintliga `npm run inspector` skripten och README-filerna ändrades inte; användare väljer den moderna versionen i gränssnittet. Dokumenterat enbart som en observation.
- **Versionslåsning för TypeScript stdio.** `serveStdio` låser anslutningen till den första förfrågans version. En ogiltig `protocolVersion` som första förfrågan returnerar -32022, men en annan version efter en giltig första förfrågan avvisas inte. Detta stämmer med migreringsinformationen för TypeScript SDK 2.4.0 och är inget fel i exemplet.
- **Kördes inte i lager 1:** Java, C# och Rust-exempel (ingen JDK/Maven, .NET SDK eller Rust-verktygskedja provisionerades, och ingen av den koden ändrades), samt exempeltestsviterna som lager 1 inte berörde. Tolka inte detta som luckor i stödet eller som statusen LEGACY.
- **Baslinje för länkar i kodarkivet (rapporterad av samordnaren).** 8 375 spårade Markdown-filer och 36 470 kandidater för lokala mål granskades, och 56 falska positiva träffar i inline-kod filtrerades bort. Saknade lokala mål: engelska 0, genererade översättningar 2 413 (till exempel `translations/ar/01-CoreConcepts/README.md:71` till `./mcp-2026-07-28-release-candidate.md`, och `translations/ar/02-Security/README.md:492` till `./mcp-security-best-practices-2025.md`). Dessa föregår det här arbetet och kan inte redigeras manuellt. Externa HTTP-länkar (54 630 förekomster) och 973 länkar med fragment kontrollerades inte, så inget påstående om ”noll trasiga länkar” i hela kodarkivet görs.

### Klassificerade grep-undantag

En grep-körning som bokstavligen ger noll träffar görs avsiktligt inte. Återstående träffar utanför
den skyddade migreringslektionen är:

- Negativa påståenden om att `Mcp-Session-Id` saknas: `03-GettingStarted/tests/*`, `02-Security/samples/cimd-dcr-auth/test/server.test.ts`, `05-AdvancedTopics/tests/test_advanced.py`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/.../test_protocol.py`, `09-CaseStudy/docs-mcp/.../test_scenarios.py`, samt Java- och Rust-testerna.
- `05-AdvancedTopics/tests/test_advanced.py:195`, som hävdar att `ping` och `logging/setLevel` avvisas.
- Historisk eller förklarande `2025-11-25` text i `01-CoreConcepts/mcp-2026-07-28.md`, `01-CoreConcepts/README.md`, `08-BestPractices/README.md`, `changelog.md`, `AUDIT_REPORT.md` och `05-AdvancedTopics/mcp-foundry-toolbox/README.md`.
- Lektion-14 `sampling_callback` och `03-GettingStarted/tests/python/test_sampling.py` fanns i lager 1; båda tas bort i lager 2.
- Allt `translations/` innehåll, som genereras på nytt i stället för att redigeras.

### Engelska filer som behöver generera om översättningar

Endast Markdown översätts. `translations/` ändrades inte.

- `11-MCPServerHandsOnLabs/README.md`
- `11-MCPServerHandsOnLabs/01-Architecture/README.md`
- `11-MCPServerHandsOnLabs/05-MCP-Server/README.md`
- `11-MCPServerHandsOnLabs/08-Testing/README.md`
- `11-MCPServerHandsOnLabs/11-Monitoring/README.md`
- `11-MCPServerHandsOnLabs/solution/VALIDATION.md`
- `changelog.md`

Ändringar som inte gäller Markdown (`server.py`, `tests/stdio_server.py`, `tests/test_stdio.py`,
`package.json`) och den här arbetsrapporten behöver inte genereras om.

## Resultat för lager 2 (borttagnings-PR)

Datum: 2026-12-04. Gren `leestott-mcp-invalid-sample-removals`.
Bas: `leestott-migrate-samples-mcp-2026-07-28` vid
`1b97fd49ed6dfffbc6413ac81d1bd95d509f9261`.

Den [borttagningsförteckningen](#removal-ledger) dokumenterar varje faktisk borttagning och dess
ersättning. Ingen SDK-uppgradering, inget nytt läroplans­exempel och ingen manuell översättningsändring.

### Valideringsunderlag för borttagningar

Lokal körmiljö: isolerad CPython 3.13.17; MCP 2.3.0, pytest 9.2.0,
PyJWT 2.15.1, python-dotenv 1.2.2, OpenAI **3.60.0**, och httpx2 **2.16.2**.
Provider-versionen är en diagnostisk ersättning, inte kodarkivets
OpenAI 3.61.0-låsning; se begränsningen nedan. Inget manifest nedgraderades.
Node 26.14.0 kör den cachade Inspector 2.17.0-startaren direkt, med
`MCP_CATALOG_PATH` begränsad till sessionsartefakter i stället för användarens hemkatalog.
Alla kommandon nedan körs från kodarkivets rot om inget annat anges.

| Kontroll | Kommando eller underlag | Resultat |
| --- | --- | --- |
| Riktad fortsättning/autentiseringsregressioner | `python -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning 03-GettingStarted/tests/python/test_mrtr.py 03-GettingStarted/tests/python/test_auth.py --tb=short` | 11 godkända på 4,20 s; inga varningar |
| Kvarvarande Python-testsvit för modul 03 | Samma varningsflaggor med `03-GettingStarted/tests/python 03-GettingStarted/samples/python --tb=short` | 47 godkända på 39,72 s; verklig SDK stdio/HTTP, gränsen mot direkt provider simulerad, inga varningar |
| Insamling, beroenden, syntax | `python -m pytest -q --collect-only 03-GettingStarted/tests/python 03-GettingStarted/samples/python`; `python -m pip check`; `python -m compileall -q 03-GettingStarted` | 47 insamlade; inga trasiga krav; avslutningskod 0 |
| Val av testsvit och register | `python -m unittest discover -s .github/scripts -p "test_*.py" -v`; `python .github/scripts/samples_ci.py --full --report <session-artifact>` | 51 godkända; 30 körbara testsvitsrötter valda; ingen inaktuell exempelrot |
| Befintlig aktuell MRTR-ersättning | `python -W error 05-AdvancedTopics/samples/advanced_client.py` | Avslutningskod 0; `Protocol: 2026-07-28 complete`, sju verktyg, resurs/resultat från prompten, `beginner brief about weather`, tre observationer |
| Inspector, testfixtur | `node $Inspector --cli --protocol-era modern --transport stdio --method tools/list $Python 03-GettingStarted/tests/python/mrtr_fixture.py`; upprepa med `--method tools/call --tool-name list_records` | Visar `record` och `list_records`; returnerar en tom lista, `isError: false`; avslutningskod 0 |
| Inspector, kvarvarande MRTR-server | Samma `tools/list` kommando med `05-AdvancedTopics/samples/advanced_server.py` | Sju aktuella verktyg; avslutningskod 0. Interaktiv elicitering testades av SDK-klientens/tester, inte det här CLI-anropet |
| Alla engelska lokala länkar och ankare | Skrivskyddad `md_link_audit.py --english` från sessionen i lager 1, med JSON-rapport i den här sessionen | 177 engelska Markdown-filer, 1 696 lokala länkar, 0 saknade mål, 0 felaktiga fragment; 1 061 externa länkar hämtades inte |
| Lokala mål i hela kodarkivet | Samordnarens inline-/referensgranskning i PowerShell, efter att borttagningarna lagts till i staging | 8 372 Markdown-filer, 36 370 kandidater för lokala mål, engelska 0 saknade; genererade översättningar 2 468 saknade |
| Skyddade filer och borttagningar | `git diff --cached --exit-code` för översättningar, översatta bilder, lektionen what's-changed och båda ersättningslektionerna i modul 05; filsystemskontroller för alla borttagna sökvägar | Skyddat innehåll oförändrat; borttagna mål saknas |

Bevarad täckning: preliminära `input_required` och slutförda resultat, identifiering,
cachetips, fel för versioner som inte stöds, saknad eliciteringsfunktion,
manipulerat/utgånget tillstånd, ändrade argument, återanvändning med fel verktyg, autentiserad
ämnesbindning, accepterad/avböjd/avbruten indata och identisk upprepning.
De råa auktoriseringsförsöken använder nu nya JSON-RPC-ID:n. Befintliga negativa
protokollkontroller för borttagna headers/metoder är oförändrade.

### Kvarstående begränsningar för borttagningar

- **Markdown-lintningen är inte felfri.** Standardkörningen `markdownlint-cli2` på de tio
  ändrade Markdown-filerna rapporterar 757 fynd jämfört med 747 i basversionen för lager 1
  Endast MD013 (radlängd på 80 kolumner) förekommer på tillagda rader, främst i
  de obligatoriska inventerings-/tabellerna med underlag; inga nya fel från andra regler.
  Kodarkivet efterfrågar rimliga radlängder, inte en strikt gräns. Befintlig
  formatering skrevs inte om som en del av borttagningslagret.
- **Exakt lokal beroendeuppsättning: OBEKRÄFTAD.** Den konfigurerade paketproxyn
  har endast OpenAI upp till och med 3.60.0, så installation av den oförändrade
  `openai==3.61.0` beroendespecifikationen misslyckas. Direkt åtkomst till PyPI misslyckas med TLS-handskakningen till
  `files.pythonhosted.org`. Testkörningen med 47 tester använder diagnostiska OpenAI 3.60.0;
  den bekräftar inte den exakta provider-låsningen. Ingen osäker åsidosättning av TLS,
  ändring av inställningar för den delade datorn eller ändring av kodarkivets versionslåsning användes.
- **Genererade översättningar behöver genereras om.** De 2 468 saknade lokala
  målen består av baslinjen på 2 413 mål plus **55 nya inaktuella länkar**:
  `translations/<language>/03-GettingStarted/02-client/README.md` länkar fortfarande
  till `../../../../03-GettingStarted/02-client/client_example_rust.rs`.
  Den engelska klientkällan pekar nu på den körbara lösningen. Generera om
  alla 55 motsvarigheter i stället för att redigera dem manuellt eller behålla en felaktig kodshim.
- **Länkarnas omfattning.** Det reguljära uttryckets granskning av hela kodarkivet hämtar inte sina 54 491
  kandidater till externa länkar eller validerar sina 981 kandidater med fragment.
  Den separata engelska granskningen validerar lokala Markdown-fragment, inte alla
  översatta ankare eller en fullständigt renderad webbplats. Kandidatantalet skiljer sig från
  den första granskningen eftersom falska positiva träffar i inline-kod filtreras bort tidigare.
  Detta avser noll trasiga engelska lokala referenser, inte noll trasiga referenser i hela kodarkivet.
- **Oförändrade exempelmiljöer.** Rust, Java och C# kördes inte lokalt;
  motsvarande SDK är inte installerad och källkoden ändrades inte.
  Anrop till aktiva providers och behörighet för molntjänster är fortfarande **OBEKRÄFTADE** utan
  autentiseringsuppgifter. Den nya fixturen är endast för tester, inte en driftsättningsbar ny lektion.
- **Ett bokstavligt nollresultat från grep påstås avsiktligt inte.** Borttagna funktionsord
  finns kvar i negativa tester, historiska poster, förklaringar av avveckling,
  den skyddade what's-changed-lektionen, oföränderliga översättningar och Apps-
  verktygets namn. Aktiva Sampling-implementationer i lektion 14 har tagits bort; namn
  har inte dolts för att framställa ett nollresultat.

### Engelska källor för regenerering av lager 2

Regenerera dessa ändrade engelska källor på de genererade språken som anges
nedan; redigera inte översatta filer manuellt:

- `README.md`
- `study_guide.md`
- `changelog.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/02-client/README.md`
- `03-GettingStarted/10-advanced/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/15-mcp-apps/README.md`
- `03-GettingStarted/tests/python/README.md`

Stäm av eller ta bort inaktuella genererade motsvarigheter till dessa borttagna källor
via översättningsflödet:

- `03-GettingStarted/14-sampling/code/python/README.md`
- `03-GettingStarted/14-sampling/solution/README.md`
- `03-GettingStarted/14-sampling/solution/python/README.md`

Denna arbetsrapport och/konfigurationen för/icke-Markdown-fixturfiler behöver inte
regenereras genom översättning. Befintliga genererade länkar kan förbli inaktuella
tills det arbetsflödet körs; de framställs inte som åtgärdade i denna PR.

### Begäran om översättningsrensning: blockerad

En uppföljning begärde att inaktuella översättningar skulle tas bort. En kontroll av spårade sökvägar
visade **165 genuint föräldralösa översatta filer**: de tre borttagna engelska
README-sökvägarna ovan har alla motsvarigheter på samtliga 55 genererade språk.
De 55 översatta rot-README-filerna för lektion 14 har fortfarande en engelsk källa (nu
ersättningsanteckningen), liksom de 55 klientlektionerna som innehåller inaktuella Rust-
länkar. Dessa 110 filer behöver regenereras, inte tas bort i sin helhet.

Det dokumenterade arbetsflödet för Co-op Translator finns inte på den här grenen:
`.github/workflows/` innehåller bara `samples-ci.yml`. Repositoriets aktiva
lista över arbetsflöden innehåller inte heller något arbetsflöde för översättnings-/rensning. Därför kunde den automatiserade rensningen
inte köras. Inga manuella ändringar av genererade filer eller
alternativ med ett borttagningsskript användes. Repositoriets underhållare behöver återställa
den godkända översättningsprocessen för att stämma av de 165 föräldralösa filerna och
regenerera de berörda källorna; denna PR påstår inte att det har gjorts.

## Resultat för lager 3 (funktions-PR)

Datum: 2026-12-04. Nya exempel använder befintliga målversioner i repot i stället
för att nedgradera till minimiversioner med första stödet. Inga genererade översättningar redigeras.

### Tillståndslöst kärnexempel

Tillagt [03.17](../03-GettingStarted/17-stateless-core/README.md) med Python,
TypeScript- och C# servrar och SDK-klienter. Två oberoende HTTP-lyssnare
delar ett begränsat datalager i processen; en tredje lyssnare vidarebefordrar i round-robin-ordning.
Detta visar handles mellan lyssnare, inte beständig lagring mellan separata processer.
Alla lyssnare är begränsade till loopback. Offentliga autentiseringsuppgifter för undervisning är inte verklig
autentisering, och `clientInfo` tillhandahåller aldrig ägaren.

| Implementation | Nya versioner | Bygg- och/körningsbevis | Inspector 2.17.0, modern STDIO |
| --- | --- | --- | --- |
| Python | mcp 2.3.0; uvicorn 0.54.0; httpx2 2.17.0 | Fem tester godkändes på Python 3.13.17 med `-W error`; lokal httpx2 var 2.16.2, så HTTP-validering med exakt version är **INTE VERIFIERAD** | `tools/list` och `tools/call create_basket` godkändes i samma diagnostikmiljö |
| TypeScript | modulär klient/server/core 2.4.0; node adapter 2.1.2; zod 4.6.7; TypeScript 6.0.3 | `npm run build`; fem tester godkändes på Node 26.14.0 | `tools/list` och `tools/call create_basket` godkändes |
| C# | ModelContextProtocol / AspNetCore 2.4.0; net10.0 | SDK 10.0.404-bygge: noll varningar/fel; fem tester godkändes | `tools/list` och `tools/call create_basket` godkändes |

Kommandon finns i varje språks README. Den gemensamma testdrivrutinen i standardbiblioteket
kör faktiska SDK-implementationer och registrerar faktisk HTTP-trafik från SDK-klienter.
Den verifierar upptäckt, metadata för varje begäran, matchande routnings-
headers, `complete`, privata/verktygslisttips med noll TTL och stabil verktygsordning,
version som inte stöds (`-32022`), metadata som saknas (`-32602`), namngivet header-
felmatchning (`-32020`), fortsättning mellan repliker, nekad begäran från fel ägare, otillåtna
dokumentnycklar, idempotenta tillägg och avvisning vid lokal HTTP-gräns.
Nya STDIO-processer testar avvisning av öppningsversionen oberoende.

Granskningen identifierade ett TypeScript-gatewayfel som doldes av testregistrerarens
normalisering av headers. Direkta chunkade begäranden återskapade HTTP 500 före
åtgärden. Gatewayen tar nu bort den inkommande `Transfer-Encoding` headern
tillsammans med `Content-Length` innan den vidarebefordrar sin buffrade kropp med `fetch`.
Det gemensamma testet mellan repliker skickar verkliga chunkade skapande- och fortsättningsbegäranden
direkt genom alla tre gateways, utan registreraren.

Återställning av exakt Python-version misslyckades mot den konfigurerade proxyn eftersom den stannar
vid httpx2 2.16.2. Ett säkert nytt försök mot PyPI hittade 2.17.0 men TLS-handskakningen
med files.pythonhosted.org misslyckades. Versionerna sänktes inte och TLS-verifieringen
inaktiverades inte. CI med exakt version godkändes senare, vilket anges nedan. Inspectors C-# avstängningsloggar
innehåller avbrytning av dess automatiska prenumeration; kommandon avslutas med nollkod.
Detta är varken en varning om avveckling eller en lektion om prenumerationer som har testats.

### Exempel med flera turer

Tillagt [03.18](../03-GettingStarted/18-multi-round-trip/README.md) på samma tre
språk med samma SDK-/och runtime-versioner. Det skrivskyddade `preview_note` verktyget
begär ett icke-känsligt stilval. Python-/och TypeScript-klienterna visar explicita återförsök;
C# använder SDK:ns indatahanterare. Alla klienter väntar på ett beslut.

| Implementation | Tillståndsskydd och kapacitetshantering | Bygg- och/körningsbevis | Inspector 2.17.0 |
| --- | --- | --- | --- |
| Python | SDK `RequestStateSecurity`, slumpmässig nyckel, anroparens/begärandebindning, TTL på tio minuter; explicit grind för formulärkapacitet | Fem tester godkändes med `-W error`; lokal httpx2 2.16.2 innebär att validering med exakt 2.17.0 är **INTE VERIFIERAD** | Modern STDIO-upptäckt och `tools/list` godkändes |
| TypeScript | SDK-signerad codec, slumpmässig nyckel, anroparens/metodbindning, kontrollerat verktygs-/ämne, TTL; SDK:n kontrollerar varje ny indatabegäran | Bygget godkändes; fem tester godkändes | Modern STDIO-upptäckt och `tools/list` godkändes |
| C# | Tillfälligt tidsbegränsat dataskydd, anroparens/metod-/verktygs-/ämnesbindning; explicit undantag för kapacitet | Bygge: noll varningar/fel; fem tester godkändes | Modern STDIO-upptäckt och `tools/list` godkändes |

Täckningen omfattar råa `input_required` och `complete` resultat, saknad/formulärkapacitet som endast anges via URL,
kontroller av kapacitet vid ny begäran, acceptera/avböj/avbryt, ogiltig
stil, saknat svar, ändrat tillstånd, utgången giltighet, annan anropare/ämne och
säker återuppspelning av den skrivskyddade förhandsvisningen. Faktiska SDK-klienter testas över
STDIO och HTTP, inklusive avböj/avbryt/okänd indata. Registrerad HTTP-
trafik visar nya återförsöks-ID:n, exakt eko av tillståndet, oförändrade argument,
`inputResponses`, formulärkapaciteter, metadata och routningsheaders.
Inspector-körningarna visar endast upptäckt, **inte** interaktivt slutförande.

Python och C# avvisar saknad formulärkapacitet vid varje verktygsanrop. TypeScript
kontrollerar en ny indatabegäran; ett komplett resultat efter ett befintligt svar behöver inte
kontrolleras mot ytterligare indatakapacitet. Inget språk behandlar tillståndsintegritet som
engångsanvändning. TypeScript-token är signerade, inte krypterade. Alla nycklar
är lokala för processen; inga produktionsidentiteter, beständiga nonce-lager, distribuerade
nyckeltjänster eller externa leverantörer påstås ha testats.

### Återstående luckor och valideringsgränser

- P1-implementation och paritet med huvudspråken finns. Exekvering av exakta Python-
  beroenden blockeras fortfarande av den lokala miljön, inte av SDK:n;
  Linux CI med exakta versioner för båda nya Python-exemplen godkändes senare.
  Linux CI för lager 2 installerade separat mcp 2.3.0 och godkände 47 delade tester
  ([körning 47383895934](https://github.com/microsoft/mcp-for-beginners/actions/runs/47383895934));
  detta är inte bevis för de här nya exemplen eller httpx2 2.17.0.
- P2-prenumerationer, Tasks, OpenTelemetry-propagation, avancerade JSON Schema-
  övningar, isolering av cacheträffar och ytterligare paritet mellan Apps-/autentiseringsspråk skjuts upp
  Befintliga TypeScript-exempel för Apps/och CIMD dupliceras inte.
  Begränsningen för moderna klienttillägg i Java 2.2 kvarstår som den separat
  fastställda luckan i versionsanteckningen; inga nya påståenden om SDK:er som saknar stöd har härletts.
- Båda familjerna är registrerade i den befintliga mekanismen för exempel-CI. Ändringar i den gemensamma
  drivrutinen väljer alla sex exempel; lektionsspecifika tester väljer de
  motsvarande tre språkvarianterna. Väljarsviten godkänner 53 tester.
- Alla åtta nya README-filer godkänns av markdownlint-cli2 0.24.2 med MD013 inaktiverat
  eftersom det här repot inte har någon strikt radlängdsgräns. Dokumentation från beroenden
  `node_modules` är undantagen.
- Engelska lokala mål och rubrikfragment kontrolleras separat från
  externa URL:er och genererade översättningar. Granskningen av källorna i staging kontrollerade
  185 engelska filer och 1 748 lokala länkar: inga saknade mål och inga felaktiga
  fragment; 1 087 externa länkar hämtades inte. Tillgänglighet för externa HTTP-länkar och
  reparation av genererade översättningar förblir **INTE VERIFIERAD** här; blockeraren för rensning av lager 2
  gäller fortfarande. Inget påstående görs om att alla brutna länkar i hela repot har eliminerats.
- Den upprepade granskningen av mönster i spårade filer hittar fortfarande historiska förklaringar,
  negativa tester, befintligt kompatibilitetsinnehåll och genererade översättningar.
  Nya servrar implementerar inte borttagna operationer; frånvaropåståendena i den
  gemensamma drivrutinen är avsiktliga. Den historiska inventeringen raderas inte för att
  framställa ett bokstavligt nollträffresultat.

### Säkerhetsuppföljning

Genomgången av öppna ärenden hittade inget vanligt öppet ärende som rapporterade en säkerhetsbrist.
Dependabot-varningarna 1599/och 1601 identifierar `python-dotenv==1.2.1` i Python-
modellklient- och scoped-auth-lösningarna. En separat commit låser båda till 1.2.2,
den första korrigerade versionen för
[GHSA-mf9w-mj56-hr94 / CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
De sex fokuserade testerna för modellklient- och/autentisering godkändes med varningar behandlade som fel.
Exemplen läser in dotenv-filer; ingen användning av de berörda omskrivnings-API:erna från säkerhetsrådet
hittades, så det påstås inte att exemplen kan utnyttjas.

Aktiva GitHub-kontroller visar att 1599/och 1601 fortfarande är öppna tills den här korrigeringen når standardgrenen
och kontrolleras igen. Varningarna 1602/och 1603 är nu åtgärdade efter att borttagningen i lektion 14
nått main; 1310 är redan åtgärdad. Inga varningar avfärdades manuellt.

Den slutliga npm-återställningen visade också två transitiva `cross-spawn` säkerhetsråd i
båda nya TypeScript-låsfilera: kritisk
[GHSA-ghv9-86vm-4v8m](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
och hög [GHSA-m6qr-m48x-3xhh](https://github.com/advisories/GHSA-m6qr-m48x-3xhh).
Båda påverkar den lösta versionen 7.0.6 och har korrigerats i 7.1.0. Exempelklienterna
startar fastställda körbara filer i stället för att acceptera godtyckliga kommandon;
beroendefyndet innebär inte att något konkret utnyttjande av ett exempel har påvisats.

Den konfigurerade npm-spegeln saknar 7.1.0 och TLS mot det direkta npm-registret misslyckades.
I enlighet med den befintliga konventionen i lektion 3.05 åsidosätter båda nya manifesten nu
`cross-spawn` med uppströmsversionens 7.1.0-arkiv vid den oföränderliga commiten
`515dc55a97592a3d96745b8ed47d084baff00f1f`. Den annoterade versionstaggen kontrollerades
via GitHub; dess tagg är inte GPG-verifierad. npm genererade låsposterna och
SHA-512-integritetsvärdena, och `npm ci` verifierade arkivet. `npm ls cross-spawn`
rapporterar endast 7.1.0 i varje exempel. Båda byggena och alla tio TypeScript-tester
godkändes på nytt. MCP SDK-versionerna är oförändrade.

Ett efterföljande `npm audit --json` misslyckades med HTTP 429 vid den konfigurerade granskningsproxyn.
Den andra exempeluppsättningens dubblettgranskning gjordes inte efter den här hastighetsbegränsningen.
Därför är en ny fullständig npm audit **INTE VERIFIERAD**, och detta är inte ett påstående om noll sårbarheter
; de två specifika intervallen i säkerhetsråden och den korrigerade uppströmsversionen
verifierades oberoende via GitHub.

### CI-bevis efter att funktions-PR:n öppnats

[Körning 47389520063](https://github.com/microsoft/mcp-for-beginners/actions/runs/47389520063)
slutfördes framgångsrikt vid revision `271314b463f09e460101b68ab10130c1373491f5`,
före den separata uppföljningen av cross-spawn. Alla sex nya exempeljobb godkändes.
Python-jobbet för tillståndslösa exempel `145239511138` installerade `httpx2==2.17.0` och godkände
fem tester på 5,978 s; MRTR-jobbet `145239511018` installerade samma exakta version och
godkände fem tester på 9,536 s. Detta löser exekvering med exakt version för dessa
oförändrade Python-källor utan att dölja begränsningen i den lokala spegeln.
Det gemensamma Python-jobbet `145239515462` installerade dotenv 1.2.2 och godkände 47 tester.
De efterföljande TypeScript-ändringarna som endast rörde beroenden byggdes och testades
lokalt på nytt; den här tidigare CI-körningen är inte bevis för deras slutliga låsfiler.

### Engelska källor för regenerering av lager 3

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

Arbetsrapporten och kod/konfigurationen/testfilerna behöver inte översättas.
Borttagningslagret har redan slagits samman via PR 1353; funktions-PR:en riktas mot main
utan ombasering eller att dessa borttagningar inkluderas igen.

## Uppdelning av PR:er och återskapande av översättningar

1. `chore(samples): migrate to MCP spec 2026-07-28`: denna inventering, återstående
   migreringar, beroende tester/dokumentation och faktiska valideringsbevis.
2. `chore(content): remove samples invalid under MCP 2026-07-28`: borttagningar inom
   godkänd omfattning, ersättningsanteckningar, länkar och registreringar av testsviter; ange skälen.
3. `feat(samples): add MCP 2026-07-28 samples`: börja med P1-exempel, en incheckning per
   nytt exempel, körbar språkparitet och därefter P2 endast där det stöds och har verifierats.

Varje PR måste innehålla relevanta tabeller, faktiska versionsändringar (inklusive
”inga” om versionerna redan stämmer), körningsbevis, olösta brister och de
exakta engelska filer som behöver få sina översättningar återskapade.
Senare PR:er är beroende av det föregående lagret; slå inte samman nytt innehåll innan
borttagningslagret har granskats. Slå inte samman någon PR automatiskt.

Den faktiska listan över engelskspråkiga källor för lager 1 finns under
[Resultat för lager 1](#english-files-needing-translation-regeneration); lager 2:s
lista finns under [Resultat för lager 2](#english-sources-for-layer-2-regeneration).
Lager 3 måste lägga till sin egen `git diff --name-only` lista. De motsvarande genererade
språken är: ar, bg, bn, cs, da, de, el, en, es, et, fa, fi, fr, he, hi, hr,
hu, id, it, ja, km, kn, ko, lt, ml, mr, ms, my, ne, nl, no, pa, pcm, pl, pt-BR,
pt-PT, ro, ru, sk, sl, sr, sv, sw, ta, te, th, tl, tr, uk, ur, vi, zh-CN,
zh-HK, zh-MO, zh-TW.

Återskapande kan också behövas för engelska migreringar från tiden före denna ögonblicksbild:
2 896 motsvarande översättningar innehåller fortfarande protokollterminologi. Det antalet är
en inventeringsmarkering, inte ett bevis för att alla dessa översättningar är felaktiga.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->