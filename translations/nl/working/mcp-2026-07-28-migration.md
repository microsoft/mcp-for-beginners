# MCP 2026-07-28-migratie-inventarisatie

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Inventarisatiedatum:** 2026-12-04.
**Basislijn:** `752147d06c4577ba597d187625e29159ffa7b783`.
**Status:** inventarisatie met migratie in laag 1, verwijdering in laag 2 en resultaten voor voorbeelden in laag 3;
geen certificaat dat de hele repository is voltooid.
Resultaten van laag 1 (migratie) zijn vastgelegd in
[Resultaten van laag 1](#layer-1-outcomes-migration-pr). Werkelijke verwijderingen zijn vastgelegd
in het [verwijderingsregister](#removal-ledger) en
[Resultaten van laag 2](#layer-2-outcomes-removal-pr). Nieuwe uitvoerbare voorbeelden en
resterende hiaten zijn vastgelegd in [Resultaten van laag 3](#layer-3-outcomes-feature-pr).

## Reikwijdte en methode

Voordat er bestanden in de repository werden bewerkt, zijn alle 13.887 bijgehouden paden geïnventariseerd.
Tekstbestanden, waaronder alle bijgehouden vertalingen, zijn doorzocht op de gevraagde
patronen voor versie, levenscyclus, Roots, Sampling, Logging, transport, Tasks en voortgang.
Afhankelijkheidsmanifesten zijn onafhankelijk van trefwoordtreffers geïnventariseerd.
De inventarisatie vond 77 manifesten, 160 Engelstalige les-/README- of modulevoorbeelden
in Markdown, 156 Engelstalige bestanden die overeenkomen met oude of nieuwe protocoltermen, en
2.896 overeenkomende vertaalde bestanden in 55 taalmappen.
Dit zijn aantallen bestanden, geen aantallen defecte voorbeelden.

De zoekopdrachten omvatten `2025-11-25`, `protocolVersion`, `MCP-Protocol-Version`,
`initialize`, `notifications/initialized`, `Mcp-Session-Id`, sessieopslag,
sticky routing, `roots/list`, `list_roots`, `listRoots`, roots-callbacks/voor wijzigings-
meldingen, `sampling/createMessage`, `create_message`, `createMessage`,
`sampling_callback`, `logging/setLevel`, `set_logging_level`,
`ctx.log/debug/info/warning/error`, `send_log_message`, `notifications/message`,
`ping`, `send_ping`, resourceabonnementen, `Last-Event-ID`, `tasks/result`,
`tasks/list`, `-32002`, en voortgang van client naar server.
De extensieset omvatte ook notebooks, scripts, manifesten en lockbestanden.

De meeste voorbeelden zijn al in eerdere wijzigingen overgezet. Een overeenkomend woord is geen
bewijs van verouderd wire-gedrag. Negatieve tests bevestigen bijvoorbeeld dat een verwijderde
header ontbreekt; de Apps-les heeft een gewone tool met de naam `ping`; en Java
gebruikt `initialize` voor een sleutelgenerator. Geen daarvan is een protocol-keep-alive.

## Gezaghebbende bronnen en verschillen met het verzoek

Lees dit voordat je voorbeelden classificeert:

- [Definitief wijzigingslogboek](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Register van verouderde functies](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Blog over releasekandidaten](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)
- [Afschaffingen in de Python-SDK](https://py.sdk.modelcontextprotocol.io/deprecated/)
- [Bestaande migratieles](../01-CoreConcepts/mcp-2026-07-28.md)
- [Definitieve versiebeheerregels](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Definitieve MRTR-regels](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Tasks-extensie](https://modelcontextprotocol.io/extensions/tasks)

| Gevraagde functiegroep | Geverifieerde status en gevolgen voor de implementatie |
| --- | --- |
| Handshake, protocolsessieheader, protocol-keep-alive | Verwijderd uit de moderne kern; behoud negatieve tests en bewuste compatibiliteitsdocumentatie, niet actief aanbevolen gebruik. |
| Roots-, Sampling- en Logging-mogelijkheden | Verouderd, niet verwijderd; de vroegst mogelijke verwijdering is een revisie op of na 2027-07-28. Introduceer deze functies niet in nieuwe voorbeelden. |
| Vervanging voor Sampling | Het normatieve register beveelt directe provider-API's aan. MRTR wijzigt de aflevering van de nog verouderde Sampling-payload; het maakt Sampling niet tot een actieve, niet-verouderde functie. Geef de voorkeur aan bestaande voorbeelden met directe providers. |
| Elicitation | Gebruik MRTR. De definitieve `inputRequests` waarden bevatten `method` en `params`; neem de verouderde `type`/`schema` vorm uit de RC-blog niet over. |
| Vervanging voor Roots | Gebruik expliciete toolargumenten, resource-URI's of serverconfiguratie. Een ingebed Roots-verzoek is compatibiliteitsondersteuning, niet het aanbevolen nieuwe ontwerp. |
| Verzoekmetadata | Protocolversie en clientmogelijkheden zijn vereist; clientidentiteit is SHOULD, niet MUST. Neem identiteit op in deze voorbeelden. Dit is geen authenticatie. |
| Ontdekking en HTTP-routering | Implementeer discovery; spiegel de methode en protocolversie in HTTP-headers. `Mcp-Name` geldt voor benoemde bewerkingen, niet zonder onderscheid voor elke RPC. |
| Resultaten en cacheaanwijzingen | Gewone resultaten uit de kern gebruiken `complete`; MRTR gebruikt `input_required`. Cachebare, voltooide discovery-/list-/en read-resultaten vereisen `ttlMs` en `cacheScope`; niet elk resultaat is cachebaar. |
| Tasks | De extensie introduceert `resultType: "task"`. Behoud dit in plaats van elk antwoord te dwingen tot `complete`get-,/update- en/cancel-bewerkingen; verwijderde list-/resultbewerkingen zijn geen vervanging. |
| Meldingen en streaming | Gebruik geactiveerde POST-responsabonnementen voor wijzigingen. Voortgang loopt van server naar client en is gekoppeld aan een verzoek. Geen zelfstandige GET of hervatting van/gebeurtenisherhaling. |
| Logboeken | Geef de voorkeur aan logging van de programmeertaal naar stderr en OpenTelemetry. Protocollogging per verzoek blijft verouderd compatibiliteitsgedrag, geen nieuw voorbeeld voor observability. |
| Autorisatie en schema's | Valideer een aanwezige issuer voordat je een code inwisselt; koppel credentials aan de issuer; geef de voorkeur aan CIMD/boven DCR-voorregistratie. Gebruik daadwerkelijke ondersteuning voor JSON Schema 2020-12, inclusief lokale verwijzingen en begrensde validatie. |
| Audit met letterlijk nul treffers | Onverenigbaar met behouden vertalingen, het vereiste historische migratierapport,/toelichtingen, negatieve tests en geldige ingebedde compatibiliteitspayloads. Rapporteer ruwe treffers en classificeer elke uitzondering; verwijder geen nuttige tests en herschrijf de geschiedenis niet om kunstmatig nul treffers te krijgen. |

De verklaring in het verouderingsregister dat er geen functies zijn verwijderd *onder
het levenscyclusbeleid* doet niets af aan de ingrijpende verwijderingen in het wijzigingslogboek.
De definitieve specificatie, niet de historische blog over releasekandidaten, is leidend.

## SDK-ondersteuning

De releasenotities zijn gecontroleerd; protocolondersteuning is niet afgeleid uit een hoofdversie.
De ondergrens voor ondersteuning en de geteste/vastgepinde doelversie van de repository zijn afzonderlijke zaken.
Behoud de huidige doelen die vereist zijn door [AGENTS.md](../AGENTS.md), in plaats van
reeds gemigreerde voorbeelden terug te zetten naar een eerste versie met ondersteuning.
Geen enkel voorbeeld is LEGACY alleen omdat een lokale compiler of pakketmirror ontbreekt.

| SDK | Eerste stabiele ondersteuning aangetoond met releasebewijs | Bestaand doel van de repository | Aandachtspunten |
| --- | --- | --- | --- |
| Python | [2.0.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.0.0) | 2.3.0 | Gebruik `MCPServer` en moderne `Client`; inspecteer het daadwerkelijke discovery-verkeer. |
| TypeScript/modulaire JavaScript-SDK | [2.0.0-core](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol%2Fcore%402.0.0) en overeenkomstige modulaire pakketten | 2.4.0; Node-adapter 2.1.2 | De oude monolithische/legacy-adapter is niet het doel. Pakketten hebben onafhankelijke adapterversies. |
| C# | [2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | 2.4.0, net10.0 | Controleer discovery/onderhandeling per verzoek, niet alleen pakketverwijzingen. |
| Java | [2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | 2.2.0 | Gebruik `io.modelcontextprotocol.modern`. De releasenotities vermelden expliciet dat moderne clientextensies nog niet worden ondersteund. |
| Spring AI | [2.1.0, geverifieerde ondersteunende release](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) | 2.1.0 | Expliciete `MODERN` is aanwezig in serverconfiguraties. De vroegste ondersteunende release is niet onafhankelijk vastgesteld. |
| Rust | [rmcp 3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | 3.12.1 | `serve()` selecteert op zichzelf nog de legacy-levenscyclus; gebruik de expliciete discovery-levenscyclus. |
| Inspector | [2.17.0, huidige stabiele versie](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0) | 2.17.0 | De release bevat beveiligingsoplossingen. Vervang deze niet door een oudere standaardversie van een mirror. |

## Voorraadoverzicht van voorbeelden en beslissingen

Paden met accolades verwijzen naar naastliggende mappen, niet naar extra niet-onderzochte projecten.
`ok` betekent dat er in de statische inventaris geen actief verboden gebruik is vastgesteld; uitvoering
blijft **UNVERIFIED** totdat die hieronder is vastgelegd. Een ondersteunende SDK-versie is geen
bewering dat elke optionele extensie is geïmplementeerd. Gedeelde testmanifesten erven
de SDK van het bijbehorende voorbeeld; voorbeelden die alleen een cloud-SDK gebruiken, zijn geen MCP-server-SDK's.

| bestand/map | les | taal/SDK | gebruikte functies | status (verwijderd/verouderd/ok) | ondersteunt de SDK 2026-07-28? (J/N + versie) | beslissing (MIGRATE / REMOVE / LEGACY / KEEP) |
| --- | --- | --- | --- | --- | --- | --- |
| `02-Security/samples/cimd-dcr-auth` | Beveiliging | modulaire TypeScript-SDK | Moderne HTTP, CIMD, issuer-controles, expliciete DCR-compatibiliteit | ok | J, 2.4.0 | KEEP |
| `03-GettingStarted/01-first-server/solution/{dotnet,java,python,rust,typescript}` | Eerste server | C#, Spring AI, Python, Rust, TypeScript | Discovery, tools, stdio/HTTP, metadata | ok | J, 2.4.0 / 2.1.0 met Java 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | KEEP |
| `03-GettingStarted/02-client/solution/{dotnet,java,python,rust,server,typescript}` | Client | C#, Java, Python, Rust, TypeScript | Moderne discovery en rekenmachine-aanroepen | ok | J, 2.4.0 / 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | KEEP |
| `03-GettingStarted/02-client/client_example_{csharp.cs,java.java,python.py,typescript.ts}` | Clientoverzichten | C#, Java, Python, TypeScript | Moderne clientvoorbeelden gedekt door suites | ok | J, de bijbehorende suite legt versies vast | KEEP |
| `03-GettingStarted/02-client/client_example_rust.rs` | Losstaand clientoverzicht | Rust | Verouderd `serve()` en niet-bestaand pad naar naastliggende rekenmachine | verwijderd | J, rmcp 3.12.1 ondersteunt de vervanging | REMOVE: voltooid in laag 2; duplicaat van uitvoerbare Rust-oplossing |
| `03-GettingStarted/03-llm-client/solution/{dotnet,java,python,rust,typescript}` | Modelclient | C#, Java, Python, Rust, TypeScript | Directe providerintegratie en toolafhandeling | ok | J, de bijbehorende manifesten gebruiken actuele doelen | KEEP |
| `03-GettingStarted/04-vscode/solution` | VS Code | Hostconfiguratie | Lokale rekenmachine starten | ok | J, verwijst naar moderne servers; hostondersteuning staat daar los van | KEEP |
| `03-GettingStarted/05-stdio-server/solution/{dotnet,python}` | Stdio | C#, Python | Modern lokaal transport | ok | J, 2.4.0 / 2.3.0 | KEEP |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Stdio | TypeScript | Huidige modulaire server, maar verouderde pakketbeschrijving | ok | J, 2.4.0 | MIGRATE: correct specificatielabel en controleer het uitvoerbare bestand. **Voltooid in laag 1:** `package.json` beschrijving vermeldt nu 2026-07-28; build, ruwe stdio-wire en Inspector 2.17.0 geverifieerd (zie resultaten) |
| `03-GettingStarted/06-http-streaming/solution/{dotnet,python}` | Streamable HTTP | C#, Python | Voortgang per verzoek en stateless-aanroepen | ok | J, 2.4.0 / 2.3.0 | KEEP |
| `03-GettingStarted/06-http-streaming/solution/java/{calculator-client,calculator-server}` | Streamable HTTP | Java/Spring AI | Moderne client, MODERN-server, voortgang | ok | J, 2.2.0 / Spring AI 2.1.0 | KEEP |
| `03-GettingStarted/06-http-streaming/solution/rust/{calculator-httpclient,calculator-httpserver}` | Streamable HTTP | Rust | Expliciete discovery, stateless HTTP | ok | J, 3.12.1 | KEEP |
| `03-GettingStarted/07-aitk/solution` | Toewijzing toolkit | Python-overzicht | Rekenmachinetool voor vierkantswortel | ok | J, verwijst naar Python 2.3.0-oplossing | KEEP |
| `03-GettingStarted/10-advanced/code/{python,typescript}` | Geavanceerde server | Python/TypeScript | Schema's en low-level toolhandlers | ok | J, 2.3.0 / 2.4.0 | KEEP |
| `03-GettingStarted/11-simple-auth/code/basic/{python,typescript}` | Lokale bearer-authenticatie | Python/TypeScript | Beveiligd modern eindpunt | ok | J, 2.3.0 / 2.4.0 | KEEP |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/{python,typescript}` | JWT-practicum | JWT-bibliotheken, geen MCP-SDK | Oefeningen voor tokenverificatie | ok | J via bijbehorende moderne auth-voorbeelden; geen zelfstandige MCP-afhankelijkheid | KEEP |
| `03-GettingStarted/11-simple-auth/solution/{python,typescript}` | Authenticatie met beperkte scope | Python/TypeScript | JWT-toegangstokens en moderne tools | ok | J, 2.3.0 / 2.4.0 | KEEP |
| `03-GettingStarted/14-sampling/code/python` | Modelverzoeken van de client | Python | MRTR waarin verouderde Sampling is ingebed, provider-callback, vergelijking met directe LLM-aanroepen | verouderd | J, 2.3.0; geen uitzondering wegens niet-ondersteunde SDK | REMOVE: voltooid in laag 2; vervangingen met directe providers en elicitation zijn gekoppeld |
| `03-GettingStarted/14-sampling/solution/python` | Toewijzing van productbeschrijving | Python | Dezelfde verouderde Sampling-payload via MRTR | verouderd | Y, 2.3.0 | VERWIJDEREN: afgehandeld in laag 2; nuttige leerpunten behouden in vervangende notitie |
| `03-GettingStarted/15-mcp-apps/{assignment/typescript/my-app,code/typescript/my-app,ext-apps/examples/basic-host}` | MCP Apps | TypeScript; ext-apps | UI-bronnen, afgeschermde host, app-toolaanroepen | ok | Y, core 2.4.0; ext-apps 2.0.4 | BEHOUDEN; onderscheid de applicatietoolnaam van de verwijderde core-RPC |
| `03-GettingStarted/15-mcp-apps/code/typescript` | Apps-launcher | npm-wrapper | Onderliggend project starten | ok | Y via onderliggend manifest | BEHOUDEN |
| `03-GettingStarted/16-foundry-toolbox/python` | Foundry Toolbox | Python/provider-SDK | Toolbox-detectie bij externe service | ok | Y, MCP 2.3.0; live service niet geverifieerd | BEHOUDEN |
| `03-GettingStarted/samples/{csharp,java/calculator,javascript,python,rust,typescript}` | Rekenmachines | Alle zes hoofdprogrammeertalen | Tools, detectie, moderne transporten | ok | Y, huidige versievergrendelingen van doelprojecten | BEHOUDEN |
| `03-GettingStarted/tests/{dotnet,javascript,python}` | Gedeelde controles | C#, Node, Python | Positief modern gedrag en negatieve beweringen over verwijderde methoden | ok | Y, versievergrendelingen van de betreffende voorbeelden | MIGREREN alleen tests die gekoppeld zijn aan gewijzigde/verwijderde voorbeelden; negatieve beweringen behouden |
| `04-PracticalImplementation/samples/csharp/{src/AppHost,src/Calculator,src/ServiceDefaults,tests}` | Praktische implementatie | C#/Aspire | Moderne HTTP- en service-instellingen | ok | Y, MCP 2.4.0; infrastructuurprojecten hebben geen MCP-afhankelijkheid | BEHOUDEN |
| `04-PracticalImplementation/samples/java/containerapp` | Inhoudsveiligheid | Java/LangChain4j | Moderne toolaanroepen en externe veiligheidsprovider | ok | Y, moderne client geconfigureerd; provider vereist inloggegevens | BEHOUDEN |
| `04-PracticalImplementation/samples/{javascript,typescript,python}` | Praktische servers | JavaScript, TypeScript, Python | Moderne tools/bronnen/prompts | ok | Y, 2.4.0 / 2.3.0 | BEHOUDEN |
| `04-PracticalImplementation/pagination` | Paginering | Python | Begrensde opsomming en cursors | ok | Y, gedeelde Python-suite 2.3.0 | BEHOUDEN |
| `05-AdvancedTopics/samples` en root requirements | Gedeelde geavanceerde suite | Python | Expliciete handles, MRTR-elicitation, voortgang, directe provider, wachtrijtransport | ok | Y, 2.3.0 | BEHOUDEN; breid taalondersteuning afzonderlijk uit |
| `05-AdvancedTopics/mcp-root-contexts` | Expliciete context | Gedeelde Python-suite | Expliciete argumenten/bronnen en geautoriseerde handles, geen Roots-capability | ok | Y, 2.3.0 | BEHOUDEN: is al een bruikbare vervanging |
| `05-AdvancedTopics/mcp-sampling` | Directe generatie via provider | Gedeelde Python-suite | Provider Responses API, geen Sampling van het protocol | ok | Y, 2.3.0 | BEHOUDEN: door het register aanbevolen vervanging |
| `05-AdvancedTopics/mcp-oauth2-demo` | OAuth | Java/Spring AI | MODERNE beveiligde server | ok | Y, 2.2.0 / 2.1.0 | BEHOUDEN |
| `05-AdvancedTopics/web-search-mcp` | Zoeken op internet | Gedeelde Python-suite | Zoektools en directe provider-aanroepen | ok | Y, 2.3.0 | BEHOUDEN |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Agentintegratie | Python/notebook | Lokale MCP-brug en cloudgrens | ok | Y, gedeelde versie 2.3.0; live service niet geverifieerd | BEHOUDEN |
| `05-AdvancedTopics/mcp-foundry-toolbox/{python,dotnet/Caller,dotnet/HostedAgent,dotnet/tests}` | Gehoste agent | Provider/agent-SDK's | Goedkeuring van externe toolbox en toolzoekfunctie | ok | Geen directe MCP-server-SDK; extern protocol niet geverifieerd | BEHOUDEN, met expliciet behoud van kanttekeningen over serviceversies |
| `06-CommunityContributions/samples/python` | CSV-bijdrage | Python | Moderne tools en begrensde CSV-invoer | ok | Y, 2.3.0 | BEHOUDEN |
| `07-LessonsfromEarlyAdoption/samples/python` | Scenario's voor vroege toepassing | Python | Moderne tools en tests met geïsoleerde providers | ok | Y, 2.3.0 | BEHOUDEN |
| `08-BestPractices/samples/python` | Best practices | Python | Toolvalidatie, begrensd gedrag, moderne metadata | ok | Y, 2.3.0 | BEHOUDEN |
| `08-BestPractices/reliability-sidecars/python` | Sidecar voor betrouwbaarheid | Python, geen MCP-afhankelijkheid | Retries en idempotentie op applicatieniveau | ok | Geen wire-SDK; bruikbaar naast moderne servers | BEHOUDEN |
| `09-CaseStudy/docs-mcp/solution/python` | Documentatie ophalen | Python | Moderne documentatietools en studieplannen | ok | Y, 2.3.0 | BEHOUDEN |
| `09-CaseStudy/docs-mcp/solution/scenario3` | Editordocumentatie | Hostconfiguratie | Externe server in VS Code | ok | Externe host/servergedrag niet geverifieerd | BEHOUDEN |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/{lab2/code,lab3/code/weather_mcp,lab4/code/github_mcp_server}` en root pyproject | Workflowlabs | Python | Browser/weer/GitHub-tools, detectie, expliciete goedkeuringen | ok | Y, 2.3.0 | BEHOUDEN |
| `11-MCPServerHandsOnLabs/solution` en requirements-test | Database/RAG-labs | Python | Moderne tools, MRTR, verouderde protocolaanroep voor logging | verouderd | Y, 2.3.0 | LOGMIGRATIE naar stderr en bijbehorende controles bijwerken/documentatie. **Afgehandeld in laag 1:** `sales_summary` logs naar stderr via `logging`; wire-test, vijf lab-README's en `VALIDATION.md` bijgewerkt (zie resultaten) |
| `00-Introduction`, `01-CoreConcepts`, `02-Security`, `03-GettingStarted`, `04-PracticalImplementation`, `05-AdvancedTopics`, `06-CommunityContributions`, `07-LessonsfromEarlyAdoption`, `08-BestPractices`, `09-CaseStudy`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit`, `11-MCPServerHandsOnLabs`, `12-tooling` Engelstalige lesproza | Curriculum | Documentatie en inline fragmenten | Huidige uitleg plus historische/verwijzingen naar veroudering | ok | Pas de tabel met SDK's van de betreffende eigenaar toe op fragmenten | MIGREREN van resterende aanbevelingen/alleen navigatie; behoud correcte waarschuwingen |
| `01-CoreConcepts/mcp-2026-07-28.md` | Wat is er veranderd | Historische vergelijking | Bewust gekozen voor-en/na-voorbeelden op wire-niveau | ok | Geen uitvoerbaar verouderd voorbeeld | BEHOUDEN; nooit verwijderen |
| `AUDIT_REPORT.md`, `REMEDIATION_REPORT.md`, `changelog.md` | Historisch bewijsmateriaal | Documentatie | Eerdere revisies en vastgelegde beperkingen | ok | Geen uitvoerbare voorbeelden | Geschiedenis BEHOUDEN; huidige uitkomsten toevoegen |
| `translations/**`, `translated_images/**` | Gegenereerd curriculum | Gegenereerde kopieën | Oudere protocolverwijzingen, inclusief reeds verwijderde Engelstalige lessen | verouderd/verwijderde verwijzingen | Leid geen SDK-ondersteuning af uit vertaalde proza | ONBEWERKT BEHOUDEN; opnieuw genereren vanuit de gewijzigde Engelse bronnen |

Er zijn in deze eerste inventarisatie geen bevestigde verouderde voorbeelden met niet-ondersteunde SDK's.
Voeg geen onjuiste verouderingsbanner toe aan een SDK die moderne mogelijkheden ondersteunt omdat de uitvoering
op deze machine mislukt. Ontbrekende ondersteuning voor functies hoort in de tabel met hiaten.

## Verwijderingsregister

Laag 2 verwijdert de volgende bestanden uit de basis van laag 1. De onderstaande paden zijn
historische gegevens, geen links naar bestanden die niet meer bestaan. De beschermde les
'Wat is er veranderd' en de gegenereerde vertalingen blijven ongewijzigd.

| Werkelijke verwijdering of behouden onderdeel | Reden | Wat ervoor in de plaats komt |
| --- | --- | --- |
| VERWIJDEREN `03-GettingStarted/02-client/client_example_rust.rs` | Verouderde levenscyclus; dupliceert de uitvoerbare, moderne Rust-client en heeft geen eigen manifest/testvermelding; verwijst naar een niet-bestaande zusterserver | [Moderne Rust-oplossing](../03-GettingStarted/02-client/solution/rust/README.md); de clientles behoudt die link en voegt een vervangende notitie toe |
| VERWIJDEREN `03-GettingStarted/14-sampling/code/python/{.env.example,README.md,client.py,provider.py,requirements.txt,server.py,server_direct_llm.py}` | MRTR-transport is modern, maar Sampling is nog steeds verouderd; de vergelijking met directe providers dupliceert bestaande uitleg over generatie | [Modelclients met directe providers](../03-GettingStarted/03-llm-client/README.md), [directe generatie](../05-AdvancedTopics/mcp-sampling/README.md), en [MRTR-elicitation](../05-AdvancedTopics/mcp-protocol-features/README.md) |
| VERWIJDEREN `03-GettingStarted/14-sampling/solution/README.md` en `solution/python/{.env.example,README.md,client.py,requirements.txt,server.py}` | De producttoewijzing herhaalt dezelfde verouderde capability en is afhankelijk van de verwijderde providerhelper | [Vervangende lesnotitie](../03-GettingStarted/14-sampling/README.md); geen dubbele toewijzing of kapotte toekomstige voorbeeldlink |
| VERWIJDER tutorialsecties en fragmenten uit `03-GettingStarted/14-sampling/README.md` | De oude tekst stelde ten onrechte dat Sampling actueel werd door MRTR | Korte vervangende notitie op de bestaande route, met links naar directe providers,/huidige elicitation en de normatieve verouderingschangelog/links |
| VERWIJDEREN `03-GettingStarted/tests/python/test_sampling.py`; vervang alleen de beveiligingscontroles die onafhankelijk zijn van capabilities | Voorbeeldeigen catalogus/providercontroles hebben geen bijbehorend voorbeeld meer; het verwijderen van niet-gerelateerde controles op voortzettingsbeveiliging zou de dekking verminderen | [Testfixture voor elicitation](../../../03-GettingStarted/tests/python/mrtr_fixture.py), [MRTR-regressies](../../../03-GettingStarted/tests/python/test_mrtr.py), en bestaande [tests voor directe providers](../../../03-GettingStarted/tests/python/test_llm.py); `test_auth.py` behouden de binding aan de geauthenticeerde subjectidentiteit |
| Zelfstandige Roots/Namen van Sampling-lesmappen in Module 05 | Geen kandidaten voor verwijdering: de inhoud leert al expliciete context/directe API's | Behoud de huidige vervangingen en verduidelijk de opmerkingen over veroudering |
| Applicatietool van Apps genaamd `ping` | Geen verwijderde core-RPC; gewone `tools/call` namen worden door de applicatie bepaald | Behoud de Apps-functionaliteit; verduidelijk of hernoem alleen indien nodig om verwarring te voorkomen |

In totaal 15 bestanden verwijderd: de Rust-vermelding, 13 code- en documentatiebestanden voor les 14/en
het Sampling-testbestand. De lesroute blijft een korte notitie.
Er zijn geen SDK-versies gewijzigd; het verwijderen van twee verouderde manifesten is geen versie-update.

Reparaties van inkomende navigatie dekken root `README.md`, `study_guide.md`,
`03-GettingStarted/README.md`, de client- en geavanceerde-serverlessen, Apps
navigatie, documentatie bij gedeelde Python-tests en de huidige `changelog.md`
vermelding. Verwijzingen naar het auditpad in historische changelogs/blijven behouden als geschiedenis, niet als actieve
links of instructies. `.github/samples.json` registreert geen van beide
verwijderde voorbeelden meer; controles voor documentatiefragmenten verwachten geen Python-codeblokken meer
in de vervangende notitie, en regressies in de CI-selectie wijzen afgevoerde hoofdlocaties af.

Integriteit van voortzetting, verloop, aanvraag-/binding aan aanroeper en identieke herhaling
blijven gedekt via echte SDK-elicitation. De testfixture is geen nieuw
hiatenvoorbeeld, productiegoedkeuringssysteem of vervanging voor laag 3.

## Curriculumkaart

Talen verwijzen naar uitvoerbare broncode of getoonde fragmenten, niet naar vertalingen.
Module 03 ondersteunt doorgaans Python, TypeScript, C#, Java en Rust; de JavaScript-
rekenmachine is ook een volwaardig voorbeeld. Module 05 bestaat grotendeels uit Python plus Java-
OAuth en Python-/C-# gehoste agents. Ontbrekende talen hieronder duiden niet op SDK-problemen.

| Module/les | Concepten | Talen of vorm |
| --- | --- | --- |
| 00 Inleiding; woordenlijst | Hosts, clients, servers, terminologie | Conceptueel |
| 01 Kernconcepten; wat is er veranderd | Tools/bronnen/prompts, metadata, detectie, historisch verschil | Python, JavaScript, C#, Java-fragmenten; migratiediagrammen |
| 02 Beveiliging; beveiligingsmaatregelen; best practices en pagina's met beknopt naslagmateriaal | Autorisatiegrenzen, promptinjectie, vertrouwen, scopes | Concepten, TypeScript-CIMD-voorbeeld |
| 02 Azure Content Safety en implementatiehandleiding | Veiligheidsgrens van provider | Concepten gekoppeld aan praktische voorbeelden |
| 03.01 Eerste server | Tools en transporten | Python, TypeScript, C#, Java, Rust |
| 03.02 Client | Detectie, tooloverzicht/aanroepen | Python, TypeScript, C#, Java, Rust |
| 03.03 LLM-client | Directe providerintegratie beheerd door de client | Python, TypeScript, C#, Java, Rust |
| 03.04 VS Code | Hostconfiguratie | JSON en links naar uitvoerbare servers |
| 03.05 Stdio | Transport via lokaal proces, discipline rond stderr | Python, TypeScript, C# |
| 03.06 HTTP-streaming | Stateless HTTP, aanvraaggebonden voortgang | Python, C#, Java, Rust |
| 03.07 Toolkit | Host/modelexperimenten | Python-toewijzing en hostrichtlijnen |
| 03.08 Testen | Wire-beweringen en providermocks | Gedeelde suites voor Python, Node, C#, Java, Rust |
| 03.09 Implementatie | Stateless implementatie en autorisatie | Conceptueel |
| 03.10 Geavanceerd | Low-level tools en validatie | Python, TypeScript |
| 03.11 Eenvoudige authenticatie | Bearer/JWT-toegangstokens, scopes | Python, TypeScript |
| 03.12 Hosts | Hostspecifieke configuratie | JSON en richtlijnen |
| 03.13 Inspector | Tooldetectie, uitvoering, foutopsporing | Inspector-opdrachten |
| 03.14 Vervangende Sampling-notitie | Verwijzingen naar directe providers en elicitation; verouderde tutorial verwijderd in laag 2 | Alleen naslag; geen uitvoerbare Sampling-demo |
| 03.15 Apps | UI-bron, tools, afgeschermde host | Alleen TypeScript |
| 03.16 Foundry Toolbox | Externe toolbox-tools | Python; cloud vereist |
| 03.17 Stateless core | Detectie, metadata, expliciete handles, round-robin-luisteraars, private cachehints | Python, TypeScript, C# |
| 03.18 Invoer met meerdere roundtrips | Elicitation, gebruikersbeslissingen, beschermde status, retry-ID's, grenzen voor herhalingen | Python, TypeScript, C# |
| 03 Rekenmachines | Toolimplementaties, fouten, moderne wire-controles | Python, TypeScript, JavaScript, C#, Java, Rust |
| 04 Praktische implementatie; paginering | Tools/bronnen/prompts, inhoudsveiligheid, implementatie, paginering | Python, TypeScript, JavaScript, C#, Java; paginering in Python |
| 05.01 Integratie | Providergrenzen | Gedeelde Python |
| 05.02 Multimodaal | Getypeerde afbeelding/audio/tekstinhoud | Gedeelde Python |
| 05.03 OAuth | OAuth-beveiligd modern MCP | Java/Spring AI |
| 05.04 Expliciete context | Toegestane argumenten, resource-URI's, verlopen handles | Gedeelde Python |
| 05.05 Routering | Applicatieroutering; richtlijnen voor headers | Gedeelde Python; geen uitvoerbare headergateway |
| 05.06 Directe generatie | Directe provider-API, budgetten, foutafhandeling | Gedeelde Python |
| 05.07 Schalen | Replica's en applicatiestatus | Conceptueel; geen uitvoerbaar round-roobinvoorbeeld |
| 05.08 Beveiliging | Autorisatie per bewerking | Python-koppelingen en richtlijnen |
| 05.09 Web zoeken | Tools op basis van providers | Python |
| 05.10 Realtime streaming | Beperkte voortgang/annulering | Gedeelde Python; geen uitvoerbaar abonnementsvoorbeeld |
| 05.11 Realtime zoeken | Contextbewuste query's | Gedeelde Python |
| 05.12 Entra | Identiteit en autorisatie | Richtlijnen; cloudgrens |
| 05.13 Foundry-agentintegratie | MCP-brug en providerisolatie | Python/notebook |
| 05.14 Contextengineering | Contextbudgetten en ophalen | Gedeelde Python |
| 05.15 Aangepast transport | In-proceswachtrij met echte MCP-berichten | Python |
| 05.16 Protocolfuncties | Detectie, MRTR-uitvraag, voortgang, cachehints | Gedeelde Python |
| 05.17 Adversariële agents | Gedeelde tools, tegengestelde redeneerrollen | Gedeelde Python |
| 05.18 Gehoste agent | Detectie van toolbox, goedkeuringen, tool zoeken | Python, C#; cloud vereist |
| 06 Community | Ontwerp voor bijdragen en afgebakende CSV-tools | Python |
| 07 Vroege invoering; Microsoft-servers | Scenarioafwegingen en host/servicegrenzen | Python-scenario's en conceptuele richtlijnen |
| 08 Aanbevolen werkwijzen; betrouwbaarheids-sidecars | Validatie, nieuwe pogingen, idempotentie, annulering | Python |
| 09 Index van casestudy's | Productiepatronen en kanttekeningen | Conceptueel |
| 09 Azure DevOps/YouTube | Externe automatisering en goedkeuring voor schrijven | Conceptueel/extern |
| 09 API Management | API-naar-toolgateway | Extern/cloudrichtlijnen |
| 09 Docs MCP, scenario's 1-3 | Ophalen, studieplannen, editorintegratie | Python en hostconfiguratie |
| 09 Publora | Publicatie op afstand en autorisatie | Richtlijnen voor externe services |
| 09 Reisagents | Agentorkestratie | Richtlijnen voor extern voorbeeld |
| 10 Lab 1 | Modellen en hosts | Toolkitaan-configuratie |
| 10 Lab 2 | Browsert tools en modelclient | Python |
| 10 Lab 3 | Weerserver en Inspector | Python |
| 10 Lab 4 | Geautoriseerde GitHub/VS Code-automatisering | Python |
| 11.00 Inleiding | Database-integratie | Gedeelde Python-retailoplossing |
| 11.01 Architectuur | Repository/providergrenzen | Gedeelde Python-retailoplossing |
| 11.02 Beveiliging | Winkelautorisatie en tenants | Gedeelde Python-retailoplossing |
| 11.03 Installatie | Afhankelijkheden en lokale services | Python, SQL, containers |
| 11.04 Database | Schema, rijbeveiliging, vectoren | SQL |
| 11.05 MCP-server | Moderne levenscyclus en MRTR | Python |
| 11.06 Tools | Afgebakende retailquery's | Python |
| 11.07 Semantisch zoeken | Grens voor embeddings en ophalen | Python, PostgreSQL/pgvector |
| 11.08 Testen | Protocol- en database-integratie | Python |
| 11.09 VS Code | Lokale hostconfiguratie | JSON |
| 11.10 Implementatie | Beveiligde externe grens | Richtlijnen; lokaal voorbeeld gebruikt stdio |
| 11.11 Monitoring | Applicatielogboeken en metrieken | Python; protocolregistratie moet worden gemigreerd |
| 11.12 Aanbevolen werkwijzen | Autorisatie, foutafhandeling, bewerkingen | Gedeelde Python-oplossing |
| 12 Tooling; 12.01 Copilot-app | Hostinstellingen en toolgoedkeuring | Configuratie en richtlijnen |

## Analyse van hiaten

P1 is de kernserver/correctheid van clients en vervanging van verwijderd lesmateriaal.
P2 omvat optionele uitbreidingen, operationele diepgang en extra taalpariteit.
P3 is aanvullend lesmateriaal. Voorgestelde paden zijn pas links zodra ze bestaan.
Een zoekopdracht in de volledige repository vond geen expliciet uitvoerbaar `subscriptions/listen`,
`tasks/get`, `tasks/update`, `traceparent`, of JSON Schema `2020-12` oefening.
Impliciete SDK-ondersteuning is niet hetzelfde als een les waarin die functie wordt toegepast.

| concept | momenteel behandeld? (waar) | hiaat | voorgesteld voorbeeld | doelmodule | talen | prioriteit (P1/P2/P3) |
| --- | --- | --- | --- | --- | --- | --- |
| Staatloze aanvragen en expliciete handles | [03.17](../03-GettingStarted/17-stateless-core/README.md), toegevoegd in laag 3 | Afgerond voor drie talen; gedistribueerde persistentie valt buiten de scope | Gedeelde applicatiestore, expliciete winkelmandhandle, twee listeners, geen affiniteit | 03 | Python, TypeScript, C# | P1 |
| Detectie en versie selecteren | [03.17](../03-GettingStarted/17-stateless-core/README.md), toegevoegd in laag 3 | Afgerond voor drie talen; exacte Python-versies vastgezet en geverifieerd in CI | Echte STDIO-detectie, fouten bij niet-ondersteunde openingsversies, HTTP-herstel, uitsluitend moderne SDK-clients | 03 | Python, TypeScript, C# | P1 |
| MRTR-uitvraag | [03.18](../03-GettingStarted/18-multi-round-trip/README.md), toegevoegd in laag 3 | Afgerond voor drie talen; exacte Python-versies vastgezet en geverifieerd in CI | Niet-gevoelige gebruikersinvoer, accepteren/weigeren/annuleren, beveiligde status, exacte echo en nieuwe ID's | 03 | Python, TypeScript, C# | P1 |
| Roots-vervanging | [03.17](../03-GettingStarted/17-stateless-core/README.md), toegevoegd in laag 3 | Afgerond voor drie talen | Toegestane documentsleutels als gewone argumenten; geen willekeurige paden of Roots-capability | 03 | Python, TypeScript, C# | P1 |
| Sampling-vervanging | Directe providerclients in 03.03; generatie in 05.06; [vervangingsnotitie](../03-GettingStarted/14-sampling/README.md) | Afgerond door hergebruik en nieuwe koppelingen voor gebruikersinvoer/context | Geen dubbel voorbeeld van Sampling-payload; MRTR maakt Sampling niet opnieuw niet-verouderd | 03 en 05 | Bestaande Python-, TypeScript- en C-clients#, Java- en Rust-clients | P1 |
| Wijzigingsabonnementen | Proza in protocol/streaminglessen | Geen uitvoerbare opt-instream, bevestiging, notificatielabels of opruiming bij verbreking | `mcp-subscriptions` | 05 | Python, TypeScript, C# na bronverificatie | P2 |
| Tasks-uitbreiding | Proza in kernconcepten- en migratieles | Geen uitvoerbare duurzame taaklevenscyclus/ophalen/bijwerken/annuleren | `mcp-tasks` met expliciete onderhandeling over de extensie en terminale fouten | 05 | Python, TypeScript, C# na bronverificatie; de extensiekloof in de moderne Java 2.2-client is bevestigd | P2 |
| MCP Apps | Uitvoerbare TypeScript-server/host in 03.15 | Python/C# pariteit en hostmatrix | Breid de bestaande les uit, maak geen tweede TypeScript-kopie | 03.15 | Python, C# alleen als de API's van de extensie-SDK zijn geverifieerd | P2 |
| Cachescope en routeringsheaders | [03.17](../03-GettingStarted/17-stateless-core/README.md) gateway- en wirecontroles | Consistentie van headers/private hints met TTL nul zijn behandeld; isolatie van cachehits is nog uitgesteld | Geen cache-implementatie of bewering dat hergebruik van de cache is getest | 03/05 | Python, TypeScript, C# | P2 |
| OpenTelemetry en stderr | stderr-loggers en monitoringproza | Geen oefening met tracecontextpropagatie; retail produceert nog verouderde protocollogboeken | `mcp-observability`, expliciete `_meta` context plus vastlegging van stderr | 05 | Python, TypeScript, C# na bronverificatie | P2 |
| Autorisatie verder beveiligen | TypeScript-CIMD-voorbeeld en issuertests | Pariteit met extra talen; er kan niet van worden uitgegaan dat de externe autorisatieservice is getest | Breid de bestaande autorisatieles uit in plaats van deze te dupliceren | 02 | Python, C# na verificatie van ondersteuning in de autorisatie-SDK | P2 |
| Volledige JSON Schema 2020-12 | Gewone gegenereerde schema's | Geen gerichte demonstratie van `$defs`/`$ref`/compositie en niet-objectuitvoer | `mcp-json-schema` met uitsluitend lokale referentieresolutie en validatielimieten | 05 | Python, TypeScript, C# na bronverificatie | P2 |
| Vóór/na migratie | Beveiligde les over wijzigingen in 01 | Geen uitvoerbaar migratieverschil naast elkaar | Voeg een geannoteerd verschil toe aan de bestaande les zodra de vervangende voorbeelden zijn bewezen | 01 | Eerst Python; oude aanbevelingen niet opnieuw introduceren | P3 |

## Verificatieplan en bewijs

**Inventarisatie voltooid:** volledige scan van bijgehouden bestanden, SDK-manifesten, Engelse onderwerpenkaart,
vergelijking met de officiële specificatie en controles van ondersteuning in release notes.
**Uitvoeringsbewijs van laag 1:** vastgelegd in
[Resultaten van laag 1](#layer-1-outcomes-migration-pr). Voorbeelden die laag 1 niet
heeft gewijzigd, zijn niet opnieuw uitgevoerd en eerdere claims over tests van de repository zijn geen actueel
bewijs.

De eerste omgevingscontrole vond alleen een Python-launcher uit de Windows Store, geen
Node/npm/Java/Maven/of Rust-opdrachten op PATH, en een .NET-launcher zonder geïnstalleerde
SDK, zo werd gemeld. De poging tot Python-inventarisatie startte geen Python-proces en
werd afgebroken; de voltooide inventarisatie gebruikte PowerShell/in plaats van .NET.
Probeer geïsoleerde tools te installeren na concrete fouten door ontbrekende tools, zonder
gedeelde machine-instellingen te wijzigen. Geef een niet-beschikbare runtime niet de schuld aan een
sandbox en bestempel het voorbeeld niet onterecht als LEGACY.

Leg voor elk gewijzigd/nieuw voorbeeld vast: exacte SDK/runtime, build-/testopdracht,
exitcode, protocol-/versiefouten, aanvraagmetadata, `resultType`, cachehints,
de functies die het beschikbaar stelt en het resultaat in Inspector 2.17.0. Laat verificatie mislukken bij waarschuwingen over veroudering.
Controleer bij raw HTTP de vereiste headers en de afwezigheid van protocolstatus voor sessies.
Mock providergrenzen alleen in tests; rapporteer controles met liveproviders afzonderlijk.
Ruim elk proces op dat voor verificatie is gestart.

Voer lokale validatie van linkdoelen en fragmenten uit voor Engels en vertalingen,
en maak onderscheid tussen reeds bestaande vertaalfouten en regressies. Vertaalbestanden
kunnen niet handmatig worden gerepareerd. Beschikbaarheid van externe links is een afzonderlijke netwerk-
controle; een Markdown-grep die alleen de syntaxis controleert, is geen linkchecker.
Beweer niet dat er geen kapotte links zijn zolang een categorie nog niet is gecontroleerd of fouten bevat.

## Resultaten van laag 1 (migratie-PR)

Datum: 2026-12-04. Branch `leestott-migrate-samples-mcp-2026-07-28`.

### Aangebrachte wijzigingen

| Pad | Wijziging | Reden |
| --- | --- | --- |
| `11-MCPServerHandsOnLabs/solution/server.py` | `sales_summary` logboeken `sales_summary row_count=<n>` via Python `logging` (stderr) in plaats van `ctx.session.send_log_message` | De protocolfunctie Logging is verouderd sinds 2026-07-28; de SDK-helper veroorzaakte `MCPDeprecationWarning` (4 waarschuwingen tijdens de nulmeting) |
| `11-MCPServerHandsOnLabs/solution/tests/stdio_server.py` | Aanroepen `logging.basicConfig(level=logging.INFO)` in het entrypoint van de testserver | Maak de stderr-regel waarneembaar in de wiretest |
| `11-MCPServerHandsOnLabs/solution/tests/test_stdio.py` | `wire` fixture legt stderr vast; `test_wire_mrtr_and_stderr_logging` bevestigt geen `notifications/message` zelfs met `io.modelcontextprotocol/logLevel: info`, bevestigt de stderr-regel en bevestigt dat de nieuwe poging geen logmelding verstuurt | Vervangt de bewering dat er een protocollogmelding binnenkomt |
| `11-MCPServerHandsOnLabs/{README.md,01-Architecture,05-MCP-Server,08-Testing,11-Monitoring}/README.md` | De lestekst zegt nu dat operatorlogboeken naar stderr gaan en dat er geen protocollogmeldingen worden verzonden; `08-Testing` toont een `-W error` pytest-opdracht | Houd de Engelse lessen in overeenstemming met de code |
| `11-MCPServerHandsOnLabs/solution/VALIDATION.md` | Bijgewerkte rijen plus een subsectie 'herverificatie op 2026-12-04' | Leg de afwijking en het bewijs vast |
| `03-GettingStarted/05-stdio-server/solution/typescript/package.json` | `description` zegt 2026-07-28 (was 2025-11-25) | Verouderd label; de code gebruikte al `serveStdio` met `legacy: "reject"` |
| `changelog.md` | Nieuwe vermelding '4 december 2026' | Conventie van de repository voor belangrijke wijzigingen |

### SDK-versieverhogingen

Geen. Elk manifest komt al overeen met de doelversies in AGENTS.md (Python `mcp`
2.3.0, TypeScript 2.4.0 met Node-adapter 2.1.2, C# 2.4.0 op net10.0, Java SDK
2.2.0 met Spring AI 2.1.0, `rmcp` 3.12.1, Inspector 2.17.0). De ondersteuningsminima in
de SDK-tabel hierboven worden afzonderlijk vermeld en niets is teruggezet naar een oudere versie.

### Gecontroleerde entrypoints (statische beoordeling, geen wijziging nodig)

| Gebied | Bewijs | Resultaat |
| --- | --- | --- |
| TypeScript/JavaScript-clients | `versionNegotiation` vastgezet op 2026-07-28 | Modern; geen wijziging |
| TypeScript/JavaScript-stdio-servers | `serveStdio(..., { legacy: "reject" })` | Modern; geen wijziging |
| TypeScript/JavaScript-HTTP-servers | `createMcpHandler` transport per aanvraag | Modern; geen wijziging |
| C# | Elke client stelt in `McpClientOptions { ProtocolVersion = "2026-07-28" }`; HTTP-servers gebruiken `WithHttpTransport(o => o.Stateless = true)` | Modern; geen wijziging |
| Java | Elke import is `io.modelcontextprotocol.modern.*`; Spring AI-servers selecteren `MODERN` | Modern; geen wijziging |
| Rust-stdio-servers (`01-first-server/solution/rust`, `samples/rust`) | Ze roepen aan `.serve(stdio())` maar overschrijven `supported_protocol_versions()` naar `[V_2026_07_28]` alleen. In rmcp 3.12.1 `serve_server_with_ct_inner` antwoorden `server/discover`, accepteert de eerste aanvraag met volledige inline `_meta`en weigert `initialize` omdat `negotiate_protocol_version` geen versie met een handshake vindt. De kanttekening bij de inventarisatie over `serve()` is van toepassing op de clientzijde. | Modern volgens broncodebeoordeling; **NIET GEVERIFIEERD door uitvoering** (er is geen Rust-toolchain geïnstalleerd; er is geen Rust-bestand gewijzigd) |
| Python `docs_client.py` | Standaard is `PROTOCOL_VERSION` met een echte `send_discover`; `--legacy-server` is opt-in voor een expliciet extern eindpunt, geeft een melding op stderr en wordt afgewezen voor de meegeleverde demo | Bewuste compatibiliteitsoptie; geen wijziging |
| Python `ClientSession(*streams)` in `05-AdvancedTopics/samples/queue_transport.py` | Uitgevoerd met `python -W error`: ontdekking toont 2026-07-28, `tools/list` en `tools/call` slagen, afsluitcode 0 | Modern; geen wijziging |
| Verweesd `client_example_rust.rs`, les-14 Sampling-mappen | Niet aangeraakt | Valt onder de verwijderingslaag |

### Validatiebewijs

Host-runtimes zijn ingericht in een geïsoleerde sessiemap; er is geen gedeelde
omgeving gewijzigd. Python 3.13.17 (officieel NuGet-pakket), Node 26.14.0
(SHA-256 geverifieerd aan de hand van het officiële `SHASUMS256.txt`) en npm 11.21.3.

| Controle | Opdracht (vanuit de opgegeven map) | Resultaat |
| --- | --- | --- |
| Labs-basislijn vóór de fix | `pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning` in `11-MCPServerHandsOnLabs/solution` | 39 geslaagd, 1 overgeslagen, 4 `MCPDeprecationWarning` van `server.py:99` |
| Filter vangt de oude code af | Dezelfde opdracht met de oude `server.py` teruggezet | 4 mislukt |
| Labs na de fix | Dezelfde opdracht | 39 geslaagd, 1 overgeslagen, geen waarschuwingen (laatste uitvoering 2026-12-04 16:42 UTC) |
| Labs installeren en compileren (`.github/samples.json`) | `pip check`; `python -m compileall -q .` | Geen defecte vereisten; afsluitcode 0 |
| TypeScript-stdio-build | `npm ci` daarna `npm run build` in `03-GettingStarted/05-stdio-server/solution/typescript` | Afsluitcode 0 |
| TypeScript-stdio-wire | Ruwe JSON-RPC via stdio | `server/discover` retourneert `resultType: "complete"` met `supportedVersions: ["2026-07-28"]`; `tools/list` en `tools/call` slagen; `ping` en `initialize` retourneren -32601; stdout bevat uitsluitend JSON-RPC |
| TypeScript-stdio-Inspector | Inspector 2.17.0 CLI, `--protocol-era modern`, `tools/list` en `tools/call` | Slaagt |
| Voorbeeld van wachtrijtransport | `python -W error queue_transport.py` in `05-AdvancedTopics/samples` | Afsluitcode 0 |
| Markdown-lint | `markdownlint-cli2` op de 7 gewijzigde Markdown-bestanden, vergeleken met de basis | 351 bevindingen voor en na; geen nieuwe bevindingen (allemaal al bestaand, voornamelijk MD013/MD022/MD032 in oude `changelog.md` vermeldingen) |
| Lokale links en ankers | Script over de 7 gewijzigde Markdown-bestanden | 80 lokale links gecontroleerd, 0 ontbrekend, 0 ongeldige fragmenten |

### NIET-GEVERIFIEERDE items en blokkades

- **Labs-databasetests.** Eén test is overgeslagen omdat `TEST_DATABASE_URL` niet is ingesteld. Er was geen live PostgreSQL/pgvector beschikbaar.
- **Lokale `httpx2` pin.** `requirements-test.txt` pint 2.17.0; de enige bereikbare index (een verouderde Microsoft-pakketproxy) komt niet verder dan 2.16.2 en `files.pythonhosted.org` mislukt bij de TLS-handshake vanaf deze host. De lokale labs-suite is uitgevoerd met 2.16.2. Er zijn geen TLS-bypassvlaggen en geen globale installaties gebruikt. **Upstream CI-update gemeld door de coördinator:** [Linux-labs-taak van laag 1](https://github.com/microsoft/mcp-for-beginners/actions/runs/47380283122/job/145206990877) heeft exact `mcp==2.3.0` geïnstalleerd en `httpx2==2.17.0`; `python -m pytest -q` geretourneerd `39 passed, 1 skipped in 3.00s` op `2026-12-04T16:51:34.6614726Z`. Dit lost de offline uitvoering van labs met exacte pins in CI op, niet de beperking van de lokale mirror.
- **Inspector voor de labs-server.** Niet opnieuw uitgevoerd voor deze wijziging; de eerder vastgelegde uitvoering staat in `VALIDATION.md`. De stdio-wiretest oefent hetzelfde gedrag uit.
- **Webmodus van Inspector.** Inspector 2.17.0 gebruikt standaard het tijdperk van het verouderde protocol, waardoor ad-hoc CLI-uitvoeringen tegen servers die alleen modern zijn worden afgewezen, tenzij `--protocol-era modern` wordt meegegeven. De bestaande `npm run inspector` scripts en README's zijn niet gewijzigd; gebruikers kiezen het moderne tijdperk in de UI. Alleen vastgelegd als observatie.
- **TypeScript-stdio-versiepinnen.** `serveStdio` pint de verbinding op de versie van het eerste verzoek. Een ongeldige `protocolVersion` als eerste verzoek retourneert -32022, maar een andere versie na een geldig eerste verzoek wordt niet afgewezen. Dit komt overeen met de migratienotitie van TypeScript SDK 2.4.0 en is geen defect in het voorbeeld.
- **Niet uitgevoerd in laag 1:** Java, C# en Rust-voorbeelden (geen JDK/Maven, .NET SDK of Rust-toolchain ingericht, en geen van die code is gewijzigd), plus de voorbeeldsuites die laag 1 niet heeft aangeraakt. Beschouw dit niet als lacunes in ondersteuning of als LEGACY-status.
- **Basislijn van repositorylinks (gemeld door de coördinator).** 8.375 bijgehouden Markdown-bestanden en 36.470 mogelijke lokale doelen zijn onderzocht, waarbij 56 fout-positieven in inlinecode zijn gefilterd. Ontbrekende lokale doelen: Engels 0, gegenereerde vertalingen 2.413 (bijvoorbeeld `translations/ar/01-CoreConcepts/README.md:71` naar `./mcp-2026-07-28-release-candidate.md`, en `translations/ar/02-Security/README.md:492` naar `./mcp-security-best-practices-2025.md`). Deze dateren van vóór dit werk en kunnen niet handmatig worden bewerkt. Externe HTTP-links (54.630 voorkomens) en 973 links met fragmenten zijn niet gecontroleerd, dus er wordt geen claim van "nul defecte links" voor de hele repository gedaan.

### Geclassificeerde grep-uitzonderingen

Er wordt bewust geen grep uitgevoerd die letterlijk nul matches oplevert. De resterende treffers buiten
de beschermde migratieles zijn:

- Negatieve beweringen dat `Mcp-Session-Id` afwezig is: `03-GettingStarted/tests/*`, `02-Security/samples/cimd-dcr-auth/test/server.test.ts`, `05-AdvancedTopics/tests/test_advanced.py`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/.../test_protocol.py`, `09-CaseStudy/docs-mcp/.../test_scenarios.py`, en de Java- en Rust-tests.
- `05-AdvancedTopics/tests/test_advanced.py:195`, die stelt dat `ping` en `logging/setLevel` worden afgewezen.
- Historische of toelichtende `2025-11-25` tekst in `01-CoreConcepts/mcp-2026-07-28.md`, `01-CoreConcepts/README.md`, `08-BestPractices/README.md`, `changelog.md`, `AUDIT_REPORT.md` en `05-AdvancedTopics/mcp-foundry-toolbox/README.md`.
- Les-14 `sampling_callback` en `03-GettingStarted/tests/python/test_sampling.py` waren aanwezig in laag 1; beide zijn verwijderd in laag 2.
- Alle `translations/` inhoud, die opnieuw wordt gegenereerd in plaats van bewerkt.

### Engelse bestanden waarvoor vertalingen opnieuw gegenereerd moeten worden

Alleen Markdown wordt vertaald. `translations/` is niet gewijzigd.

- `11-MCPServerHandsOnLabs/README.md`
- `11-MCPServerHandsOnLabs/01-Architecture/README.md`
- `11-MCPServerHandsOnLabs/05-MCP-Server/README.md`
- `11-MCPServerHandsOnLabs/08-Testing/README.md`
- `11-MCPServerHandsOnLabs/11-Monitoring/README.md`
- `11-MCPServerHandsOnLabs/solution/VALIDATION.md`
- `changelog.md`

Niet-Markdown-wijzigingen (`server.py`, `tests/stdio_server.py`, `tests/test_stdio.py`,
`package.json`) en dit werkrapport hoeven niet opnieuw gegenereerd te worden.

## Resultaten van laag 2 (verwijderings-PR)

Datum: 2026-12-04. Branch `leestott-mcp-invalid-sample-removals`.
Basis: `leestott-migrate-samples-mcp-2026-07-28` op
`1b97fd49ed6dfffbc6413ac81d1bd95d509f9261`.

Het [verwijderingsregister](#removal-ledger) legt elke daadwerkelijke verwijdering en de
vervanging ervan vast. Geen SDK-upgrade, nieuw curriculumvoorbeeld of handmatige vertaalbewerking.

### Validatiebewijs voor verwijderingen

Lokale runtime: geïsoleerde CPython 3.13.17; MCP 2.3.0, pytest 9.2.0,
PyJWT 2.15.1, python-dotenv 1.2.2, OpenAI **3.60.0**, en httpx2 **2.16.2**.
De providerversie is een diagnostische vervanging, niet de
OpenAI 3.61.0-pin van de repository; zie de beperking hieronder. Geen manifest is teruggezet naar een oudere versie.
Node 26.14.0 voert de gecachte Inspector 2.17.0-launcher rechtstreeks uit, met
`MCP_CATALOG_PATH` beperkt tot artefacten van de sessie in plaats van de thuismap van de gebruiker.
Alle onderstaande opdrachten worden uitgevoerd vanuit de hoofdmap van de repository, tenzij anders vermeld.

| Controle | Opdracht of bewijs | Resultaat |
| --- | --- | --- |
| Gerichte voortzetting/auth-regressies | `python -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning 03-GettingStarted/tests/python/test_mrtr.py 03-GettingStarted/tests/python/test_auth.py --tb=short` | 11 geslaagd in 4,20 s; geen waarschuwingen |
| Overlevende Python-suite van Module 03 | Dezelfde waarschuwingsvlaggen met `03-GettingStarted/tests/python 03-GettingStarted/samples/python --tb=short` | 47 geslaagd in 39,72 s; echte SDK-stdio/HTTP, grens met directe provider gemockt, geen waarschuwingen |
| Verzameling, afhankelijkheden, syntaxis | `python -m pytest -q --collect-only 03-GettingStarted/tests/python 03-GettingStarted/samples/python`; `python -m pip check`; `python -m compileall -q 03-GettingStarted` | 47 verzameld; geen defecte vereisten; afsluitcode 0 |
| Suiteselectie en register | `python -m unittest discover -s .github/scripts -p "test_*.py" -v`; `python .github/scripts/samples_ci.py --full --report <session-artifact>` | 51 geslaagd; 30 uitvoerbare suite-roots geselecteerd; geen verouderde voorbeeldroot |
| Bestaande actuele MRTR-vervanging | `python -W error 05-AdvancedTopics/samples/advanced_client.py` | Afsluitcode 0; `Protocol: 2026-07-28 complete`, zeven tools, resource/promptresultaten, `beginner brief about weather`, drie observaties |
| Inspector, testfixture | `node $Inspector --cli --protocol-era modern --transport stdio --method tools/list $Python 03-GettingStarted/tests/python/mrtr_fixture.py`; herhaal met `--method tools/call --tool-name list_records` | Vermeldt `record` en `list_records`; retourneert een lege lijst, `isError: false`; afsluitcode 0 |
| Inspector, overlevende MRTR-server | Dezelfde `tools/list` opdracht met `05-AdvancedTopics/samples/advanced_server.py` | Zeven actuele tools; afsluitcode 0. Interactieve elicitation is getest door de SDK-client/tests, niet door deze CLI-aanroep |
| Alle lokale Engelse links en ankers | Alleen-lezen `md_link_audit.py --english` vanuit de sessie van laag 1, met JSON-rapport in deze sessie | 177 Engelse Markdown-bestanden, 1.696 lokale links, 0 ontbrekende doelen, 0 ongeldige fragmenten; 1.061 externe links niet opgehaald |
| Lokale doelen in de volledige repository | Inline/PowerShell-audit van verwijzingen door de coördinator, na het klaarzetten van verwijderingen | 8.372 Markdown-bestanden, 36.370 kandidaten voor lokale bestemmingen, Engels: 0 ontbrekend; gegenereerde vertalingen: 2.468 ontbrekend |
| Beschermde bestanden en verwijderingen | `git diff --cached --exit-code` voor vertalingen, vertaalde afbeeldingen, de les over wat er is gewijzigd en beide vervangende lessen van Module 05; controles op het bestaan op het bestandssysteem voor alle verwijderde paden | Beschermde inhoud ongewijzigd; verwijderde doelen afwezig |

Dekking behouden: tussentijdse `input_required` en afgeronde resultaten, ontdekking,
cachesuggesties, fouten voor niet-ondersteunde versies, ontbrekende elicitation-mogelijkheid,
gemanipuleerde/verlopen status, gewijzigde argumenten, hergebruik met verkeerd gereedschap, geverifieerde
binding van het onderwerp, geaccepteerde/geweigerde/geannuleerde invoer en identieke herhaling.
De onbewerkte autorisatiepogingen gebruiken nu nieuwe JSON-RPC-ID's. Bestaande negatieve
wirebeweringen voor verwijderde headers/methoden blijven behouden.

### Resterende beperkingen voor verwijderingen

- **Markdown-lint is niet schoon.** Standaard `markdownlint-cli2` op de tien
  gewijzigde Markdown-bestanden meldt 757 bevindingen tegenover 747 in de
  basis van laag 1. Alleen MD013 (regellengte van 80 kolommen) komt voor op toegevoegde regels, voornamelijk in
  de vereiste inventarisatie-/bewijstabellen; geen nieuwe fouten met andere regels.
  De repository vraagt om redelijke regellengtes, niet om een harde limiet. Bestaande
  opmaak is niet herschreven als onderdeel van deze verwijderingslaag.
- **Exacte lokale afhankelijkhedenset: NIET GEVERIFIEERD.** De geconfigureerde pakketproxy
  heeft OpenAI alleen tot en met 3.60.0, waardoor de ongewijzigde
  `openai==3.61.0` vereiste niet kan worden geïnstalleerd. Rechtstreeks vanaf PyPI mislukt de TLS-handshake naar
  `files.pythonhosted.org`. Bij de uitvoering van de 47 tests is diagnostische OpenAI 3.60.0 gebruikt;
  daarmee is de exacte providerpin niet vastgesteld. Er is geen onveilige TLS-overschrijving,
  wijziging van een instelling op de gedeelde machine of wijziging van een repository-pin gebruikt.
- **Gegenereerde vertalingen moeten opnieuw worden gegenereerd.** De 2.468 ontbrekende lokale
  doelen bestaan uit de basislijn van 2.413 doelen plus **55 nieuwe verouderde links**:
  `translations/<language>/03-GettingStarted/02-client/README.md` verwijst nog steeds naar
  naar `../../../../03-GettingStarted/02-client/client_example_rust.rs`.
  De Engelse clientbron verwijst nu naar de uitvoerbare oplossing. Genereer
  alle 55 tegenhangers opnieuw in plaats van ze handmatig te bewerken of een onjuiste codeshim te behouden.
- **Linkbereik.** De regex-audit van de hele repository haalt de 54.491
  externe-linkkandidaten niet op en valideert de 981 kandidaten met fragmenten niet.
  De afzonderlijke Engelse audit valideert lokale Markdown-fragmenten, niet alle
  vertaalde ankers of een volledig gerenderde site. De aantallen kandidaten wijken af van
  de eerste audit omdat fout-positieven in inlinecode eerder worden gefilterd.
  Dit betekent nul defecte lokale verwijzingen in het Engels, niet nul in de hele repository.
- **Ongewijzigde runtimes van voorbeelden.** Rust, Java en C# zijn lokaal niet uitgevoerd;
  er is geen bijbehorende SDK geïnstalleerd en de broncode is niet gewijzigd.
  Live aanroepen van providers en cloudautorisatie blijven **NIET GEVERIFIEERD** zonder
  referenties. De nieuwe fixture is uitsluitend voor tests bedoeld, niet als implementeerbare nieuwe les.
- **Een letterlijke grep-resultaat van nul wordt bewust niet geclaimd.** Verwijderde featuretermen
  komen nog voor in negatieve tests, historische gegevens, uitleg over afschaffingen,
  de beschermde les over what's-changed, onveranderlijke vertalingen en de naam van de Apps
  tool. Actieve implementaties van lesson-14 Sampling zijn verwijderd; namen
  zijn niet verhuld om kunstmatig een nulresultaat te krijgen.

### Engelse bronnen voor het opnieuw genereren van laag 2

Genereer deze gewijzigde Engelse bronnen opnieuw in de hieronder vermelde
gegenereerde talen; bewerk vertaalde bestanden niet handmatig:

- `README.md`
- `study_guide.md`
- `changelog.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/02-client/README.md`
- `03-GettingStarted/10-advanced/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/15-mcp-apps/README.md`
- `03-GettingStarted/tests/python/README.md`

Stem verouderde gegenereerde tegenhangers van deze verwijderde bronnen af of verwijder ze
via de vertaalworkflow:

- `03-GettingStarted/14-sampling/code/python/README.md`
- `03-GettingStarted/14-sampling/solution/README.md`
- `03-GettingStarted/14-sampling/solution/python/README.md`

Dit werkrapport en de niet-Markdown-fixture/configuratie- en/testbestanden hoeven niet
opnieuw vertaald te worden. Bestaande gegenereerde links mogen verouderd blijven
totdat die workflow wordt uitgevoerd; in deze PR worden ze niet als hersteld voorgesteld.

### Verzoek om vertaalopschoning: geblokkeerd

In een vervolgverzoek werd gevraagd om verouderde vertalingen te verwijderen. Een controle van bijgehouden paden
vond **165 daadwerkelijk verweesde vertaalde bestanden**: de drie verwijderde Engelse
README-paden hebben elk tegenhangers in alle 55 gegenereerde talen.
De 55 vertaalde hoofdbestanden README van lesson-14 hebben nu een Engelse bron (met
de vervangende notitie), net als de 55 clientlessen met verouderde Rust
links. Deze 110 bestanden moeten opnieuw worden gegenereerd, niet volledig worden verwijderd.

De gedocumenteerde Co-op Translator-workflow is niet aanwezig op deze branch:
`.github/workflows/` bevat alleen `samples-ci.yml`. De actieve
workflows-lijst van de repository bevat ook geen vertaalopschoningsworkflow. Daarom kon/automatische opschoning niet worden uitgevoerd. Er zijn geen handmatige wijzigingen aan gegenereerde bestanden of
omwegen met verwijderingsscripts gebruikt. Beheerders van de repository moeten het goedgekeurde
vertaalproces herstellen om de 165 verweesde bestanden af te stemmen en
de betreffende bronnen opnieuw te genereren; deze PR beweert niet dat dit is gebeurd.
De bewering dat dit is gebeurd, wordt in deze PR niet gedaan.

## Resultaten van laag 3 (feature-PR)

Datum: 2026-12-04. Nieuwe voorbeelden gebruiken de bestaande doelversies van de repository in plaats
van terug te gaan naar versies die minimale ondersteuning bieden. Er zijn geen gegenereerde vertalingen bewerkt.

### Voorbeeld van een stateless kern

Toegevoegd [03.17](../03-GettingStarted/17-stateless-core/README.md) met Python-,
TypeScript- en C# servers en SDK-clients. Twee onafhankelijke HTTP-listeners
delen een begrensde opslag in het proces; een derde listener stuurt aanvragen beurtelings door.
Dit toont handles tussen listeners aan, geen duurzame opslag in afzonderlijke processen.
Alle listeners zijn uitsluitend aan loopback gebonden. Openbare inloggegevens voor demonstraties zijn geen echte
authenticatie en `clientInfo` levert nooit de eigenaar aan.

| Implementatie | Nieuwe vastgezette versies | Bouw-/en uitvoerbewijs | Inspector 2.17.0, moderne STDIO |
| --- | --- | --- | --- |
| Python | mcp 2.3.0; uvicorn 0.54.0; httpx2 2.17.0 | Vijf tests geslaagd op Python 3.13.17 met `-W error`; lokale httpx2 was 2.16.2, dus HTTP-validatie met de exacte vastgezette versie is **NIET GEVERIFIEERD** | `tools/list` en `tools/call create_basket` geslaagd in dezelfde diagnostische omgeving |
| TypeScript | modulaire client/server/core 2.4.0; node adapter 2.1.2; zod 4.6.7; TypeScript 6.0.3 | `npm run build`; vijf tests geslaagd op Node 26.14.0 | `tools/list` en `tools/call create_basket` geslaagd |
| C# | ModelContextProtocol / AspNetCore 2.4.0; net10.0 | SDK 10.0.404 gebouwd: nul waarschuwingen/fouten; vijf tests geslaagd | `tools/list` en `tools/call create_basket` geslaagd |

De opdrachten staan in de README van elke taal. De gemeenschappelijke testdriver uit de standaardbibliotheek
voert daadwerkelijke SDK-implementaties uit en registreert echt HTTP-verkeer van SDK-clients.
Deze controleert ontdekking, metagegevens bij elk verzoek, overeenkomende routeringsheaders,
headers, `complete`, privé/tool-lijst-hints met nul-TTL en stabiele toolvolgorde,
niet-ondersteunde versie (`-32022`), ontbrekende metagegevens (`-32602`), niet-overeenkomende benoemde header
mismatch (`-32020`), voortzetting tussen replica's, weigering voor verkeerde eigenaar, niet-toegestane
documentkeys, idempotente toevoegingen en afwijzing bij de lokale HTTP-grens.
Nieuwe STDIO-processen testen onafhankelijk de afwijzing van een openingsversie.

Bij de beoordeling werd een TypeScript-gatewaybug gevonden die verborgen bleef door de
headernormalisatie van de testrecorder. Rechtstreekse chunked-verzoeken reproduceerden HTTP 500 vóór
de oplossing. De gateway verwijdert nu de binnenkomende `Transfer-Encoding` header
samen met `Content-Length` voordat de gebufferde body wordt doorgestuurd met `fetch`.
De gedeelde test tussen replica's verstuurt echte chunked-aanmaak- en voortzettingsverzoeken
rechtstreeks via alle drie de gateways, zonder de recorder.

Het herstellen van de exacte Python-versie mislukte via de geconfigureerde proxy, omdat die stopt
bij httpx2 2.16.2. Een beveiligde nieuwe poging tegen PyPI vond versie 2.17.0, maar de TLS-
handshake met files.pythonhosted.org mislukte. De vastgezette versies zijn niet verlaagd en TLS-verificatie
is niet uitgeschakeld. Exacte-pinnning-CI is later geslaagd, zoals hieronder vermeld. De C-shutdownlogs van Inspector# bevatten
annulering van het automatische abonnement; de opdrachten eindigen met code nul.
Dit is geen waarschuwing voor afschaffing en evenmin een les over abonnementen die is getest.

### Voorbeeld met meerdere heen-en-terugverzoeken

Toegevoegd [03.18](../03-GettingStarted/18-multi-round-trip/README.md) in dezelfde drie
talen met dezelfde SDK-/en runtimeversies. De alleen-lezen `preview_note` tool
vraagt om een niet-gevoelige stijlkeuze. Python/en TypeScript tonen expliciete nieuwe pogingen;
C# gebruikt de invoerhandler van de SDK. Alle clients wachten op een keuze.

| Implementatie | Statusbeveiliging en afhandeling van mogelijkheden | Bouw-/en uitvoerbewijs | Inspector 2.17.0 |
| --- | --- | --- | --- |
| Python | SDK `RequestStateSecurity`, willekeurige sleutel, aanroeper/binding van verzoek, TTL van tien minuten; expliciete controle op formuliermogelijkheid | Vijf tests geslaagd met `-W error`; lokale httpx2 2.16.2 betekent dat validatie met exact 2.17.0 **NIET GEVERIFIEERD** | Moderne STDIO-ontdekking en `tools/list` geslaagd |
| TypeScript | door SDK ondertekende codec, willekeurige sleutel, aanroeper/binding van methode, gecontroleerd tool-/onderwerp, TTL; SDK controleert elk nieuw invoerverzoek | Build geslaagd; vijf tests geslaagd | Moderne STDIO-ontdekking en `tools/list` geslaagd |
| C# | Tijdelijk beperkte gegevensbescherming, aanroeper/methode-/tool-/onderwerpbinding; expliciete uitzondering voor mogelijkheid | Build: nul waarschuwingen/fouten; vijf tests geslaagd | Moderne STDIO-ontdekking en `tools/list` geslaagd |

De dekking omvat ruwe `input_required` en `complete` resultaten, ontbrekende/URL-only
controles van formuliermogelijkheden bij opnieuw vragen, accepteren/weigeren/annuleren, ongeldige
stijl, ontbrekend antwoord, gewijzigde status, verlopen status, andere aanroeper/onderwerp en
veilig opnieuw afspelen van de alleen-lezen preview. Echte SDK-clients worden getest via
STDIO en HTTP, inclusief weigeren/annuleren/en niet-herkende invoer. Geregistreerd HTTP-
verkeer bewijst nieuwe aanvraag-ID's, exacte statusdoorgifte, ongewijzigde argumenten,
`inputResponses`, formuliermogelijkheden, metagegevens en routeringsheaders.
De Inspector-runs tonen alleen ontdekking aan, **geen** interactieve voltooiing.

Python en C# wijzen ontbrekende formuliermogelijkheden bij elke toolaanroep af. TypeScript
controleert een nieuw invoerverzoek; een volledig resultaat na een bestaand antwoord
vereist geen nieuwe controle van invoermogelijkheden. Geen enkele taal beschouwt statusintegriteit als
afdwinging voor eenmalig gebruik. TypeScript-tokens zijn ondertekend, niet versleuteld. Alle sleutels
zijn proceslokaal; er wordt niet beweerd dat een productie-identiteit, duurzame nonce-opslag, gedistribueerde
sleuteldienst of externe provider is getest.

### Resterende hiaten en validatiegrenzen

- P1-implementatie en pariteit met de primaire taal zijn aanwezig. Uitvoering met exacte
  Python-afhankelijkheden blijft een lokale omgevingsblokkade, geen SDK-hiatus;
  exacte-pinnning-Linux-CI voor beide nieuwe Python-voorbeelden is later geslaagd.
  De Linux-CI van laag 2 installeerde afzonderlijk mcp 2.3.0 en slaagde voor 47 gedeelde tests
  ([uitgevoerd in 47383895934](https://github.com/microsoft/mcp-for-beginners/actions/runs/47383895934));
  wat geen bewijs is voor deze nieuwe voorbeelden of httpx2 2.17.0.
- P2-abonnementen, Tasks, OpenTelemetry-propagatie, geavanceerde JSON Schema-
  oefeningen, isolatie van cache-hits en aanvullende Apps-/pariteit van authenticatietalen
  zijn uitgesteld. Bestaande TypeScript Apps- en/CIMD-voorbeelden zijn niet gedupliceerd.
  De beperking van de moderne-clientuitbreiding in Java 2.2 blijft de afzonderlijk
  vastgestelde lacune in de release-opmerkingen; er zijn geen nieuwe beweringen over niet-ondersteunde SDK's afgeleid.
- Beide voorbeeldfamilies zijn geregistreerd in het bestaande voorbeeld-CI-mechanisme. Wijzigingen aan de gedeelde
  driver selecteren alle zes voorbeelden; lesspecifieke tests selecteren de
  bijbehorende drie taalvarianten. De selectorsuite slaagt voor 53 tests.
- Alle acht nieuwe README's slagen voor markdownlint-cli2 0.24.2 met MD013 uitgeschakeld
  omdat deze repository geen harde regellimiet hanteert. De documentatie van afhankelijkheden
  `node_modules` is uitgesloten.
- Engelse lokale doelen en kopfragmenten worden afzonderlijk gecontroleerd van
  externe URL's en gegenereerde vertalingen. De audit van de gefaseerde bronnen controleerde
  185 Engelse bestanden en 1.748 lokale links: geen ontbrekende doelen en geen ongeldige
  fragmenten; 1.087 externe links zijn niet opgehaald. Beschikbaarheid van externe HTTP-links en
  herstel van gegenereerde vertalingen zijn hier **NIET GEVERIFIEERD** ; de blokkade voor opschoning van laag 2
  geldt nog steeds. Er wordt geen repositorybrede claim gedaan dat er nul kapotte links zijn.
- De herhaalde audit van patronen in bijgehouden bestanden vindt nog steeds historische toelichtingen,
  negatieve tests, bestaande compatibiliteitsinhoud en gegenereerde vertalingen.
  Nieuwe servers implementeren geen verwijderde bewerkingen; afwezigheidsasserties in de
  gedeelde driver zijn bewust. De historische inventaris is niet uitgewist om
  een letterlijk nulresultaat te fabriceren.

### Beveiligingsopvolging

Bij de triage van open issues werd geen gewone open issue gevonden waarin een beveiligingsprobleem wordt gemeld.
Dependabot-waarschuwingen 1599/en 1601 betreffen `python-dotenv==1.2.1` in de Python-
modelclient- en oplossingen voor beperkte authenticatie. Een afzonderlijke commit zet beide vast op 1.2.2,
de eerste gepatchte release voor
[GHSA-mf9w-mj56-hr94 / CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
De zes gerichte tests voor de modelclient-/authenticatie zijn geslaagd met waarschuwingen als fouten.
Deze voorbeelden laden dotenv-bestanden; gebruik van de door het advies getroffen rewrite-API's
is niet gevonden, dus er wordt niet beweerd dat de voorbeelden exploiteerbaar zijn.

Actieve GitHub-controles melden dat 1599/en 1601 nog openstaan totdat deze oplossing de standaard-
branch bereikt en opnieuw wordt gescand. Waarschuwingen 1602/en 1603 zijn nu opgelost nadat de verwijdering van lesson-14
main bereikte; 1310 is al opgelost. Er zijn geen waarschuwingen handmatig afgedaan.

De laatste npm-restore bracht ook twee transitieve `cross-spawn` adviezen aan het licht in
beide nieuwe TypeScript-lockbestanden: kritisch
[GHSA-ghv9-86vm-4v8m](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
en hoog [GHSA-m6qr-m48x-3xhh](https://github.com/advisories/GHSA-m6qr-m48x-3xhh).
Beide zijn van toepassing op de opgeloste versie 7.0.6 en zijn gepatcht in 7.1.0. De voorbeeldclients
starten vaste uitvoerbare bestanden in plaats van willekeurige opdrachten te accepteren; de
bevinding over de afhankelijkheid is geen bewering van een aangetoonde exploit in het voorbeeld.

De geconfigureerde npm-mirror bevat 7.1.0 niet en TLS naar de rechtstreekse npm-registry mislukte.
Volgens de bestaande conventie van lesson-3.05 overschrijven beide nieuwe manifests nu
`cross-spawn` de afhankelijkheid met het upstream-releasearchief van 7.1.0 op de onveranderlijke commit
`515dc55a97592a3d96745b8ed47d084baff00f1f`. De geannoteerde releasetag is via
GitHub gecontroleerd; de tag is niet met GPG geverifieerd. npm heeft de lockvermeldingen en
SHA-512-integriteitswaarden gegenereerd en `npm ci` het archief geverifieerd. `npm ls cross-spawn`
geeft in elk voorbeeld alleen 7.1.0 weer. Beide builds en alle tien TypeScript-tests
zijn opnieuw geslaagd. De vastgezette MCP SDK-versies zijn ongewijzigd.

Een daaropvolgende `npm audit --json` mislukte met HTTP 429 bij de geconfigureerde audit-
proxy. De dubbele audit van het tweede voorbeeld is na die snelheidslimiet niet geprobeerd.
Een nieuwe volledige npm-audit is daarom **NIET GEVERIFIEERD**, ; dit is geen claim van nul kwetsbaarheden
de twee specifieke adviesbereiken en de gepatchte upstream-versie zijn
onafhankelijk via GitHub geverifieerd.

### CI-bewijs na het openen van de feature-PR

[Run 47389520063](https://github.com/microsoft/mcp-for-beginners/actions/runs/47389520063)
is succesvol voltooid op revisie `271314b463f09e460101b68ab10130c1373491f5`,
vóór de afzonderlijke cross-spawn-opvolging. Alle zes nieuwe voorbeeldtaken zijn geslaagd.
De stateless Python-taak `145239511138` heeft geïnstalleerd `httpx2==2.17.0` en is geslaagd met
vijf tests in 5.978s; de MRTR-taak `145239511018` heeft dezelfde exacte versie geïnstalleerd en
is geslaagd met vijf tests in 9.536s. Hiermee is uitvoering met de exacte vastgezette versie bevestigd voor die
ongewijzigde Python-bronnen, zonder de beperking van de lokale mirror te verhullen.
De gedeelde Python-taak `145239515462` heeft dotenv 1.2.2 geïnstalleerd en is geslaagd voor 47 tests.
De latere TypeScript-wijzigingen die uitsluitend afhankelijkheden betroffen, zijn lokaal opnieuw gebouwd en getest
deze eerdere CI-run geldt niet als bewijs voor hun definitieve lockbestanden.

### Engelse bronnen voor het opnieuw genereren van laag 3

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

Het werkrapport en de code/configuratie-/testbestanden hoeven niet te worden vertaald.
De verwijderingslaag is al samengevoegd via PR 1353; de feature-PR richt zich op main
zonder te rebasen of die verwijderingen opnieuw op te nemen.

## PR-scheiding en regeneratie van vertalingen

1. `chore(samples): migrate to MCP spec 2026-07-28`: deze inventaris, resterende
   migraties, afhankelijke tests/documentatie en daadwerkelijke validatiebewijzen.
2. `chore(content): remove samples invalid under MCP 2026-07-28`: verwijderingen binnen de goedgekeurde scope
   vervangingsnotities, links en registraties van testsuites; vermeld de redenen.
3. `feat(samples): add MCP 2026-07-28 samples`: eerst P1-voorbeelden, één commit per
   nieuw voorbeeld, uitvoerbare taalpariteit, en daarna alleen P2 waar dit wordt ondersteund en geverifieerd.

Elke PR moet de relevante tabellen, daadwerkelijke versieaanpassingen bevatten (waaronder
"geen" als de vastgezette versies al overeenkomen), uitvoeringsbewijzen, onopgeloste hiaten en de
exacte Engelse bestanden waarvoor vertalingen opnieuw moeten worden gegenereerd.
Latere PR's zijn afhankelijk van de voorgaande laag; voeg geen nieuwe inhoud toe voordat de
verwijderingslaag is beoordeeld. Voeg geen enkele PR automatisch samen.

De daadwerkelijke lijst met Engelse bronbestanden van laag 1 staat onder
[Resultaten van laag 1](#english-files-needing-translation-regeneration); de
lijst van laag 2 staat onder [Resultaten van laag 2](#english-sources-for-layer-2-regeneration).
Laag 3 moet een eigen `git diff --name-only` lijst toevoegen. De overeenkomstige gegenereerde
talen zijn: ar, bg, bn, cs, da, de, el, en, es, et, fa, fi, fr, he, hi, hr,
hu, id, it, ja, km, kn, ko, lt, ml, mr, ms, my, ne, nl, no, pa, pcm, pl, pt-BR,
pt-PT, ro, ru, sk, sl, sr, sv, sw, ta, te, th, tl, tr, uk, ur, vi, zh-CN,
zh-HK, zh-MO, zh-TW.

Mogelijk moeten ook Engelse migraties van vóór deze momentopname opnieuw worden gegenereerd:
2.896 overeenkomstige vertalingen bevatten nog steeds protocolterminologie. Dat aantal is
een inventarisvlag, geen bewijs dat al die vertalingen onjuist zijn.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->