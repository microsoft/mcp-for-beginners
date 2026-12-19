# Model Context Protocol (MCP) voor beginners

![MCP voor beginners](../../translated_images/nl/mcp-beginners.2ce2b317996369ff.webp) 

[![GitHub-bijdragers](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![GitHub-problemen](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![GitHub-pullrequests](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![Pullrequests welkom](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![MCP-toplijst](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![GitHub-volgers](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![GitHub-forks](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![GitHub-sterren](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Deze opensource-leerroute introduceert de basisprincipes van het Model Context Protocol (MCP) aan de hand van praktijkvoorbeelden in verschillende talen: .NET (C#), Java, TypeScript, JavaScript, Rust en Python. De leerroute is ontworpen voor ontwikkelaars en richt zich op praktische technieken voor het bouwen van modulaire, schaalbare en veilige AI-workflows, van je eerste server op basis van verzoeken tot ontdekking, autorisatie, testen, implementatie, routering en schaling.

## Wat je leert

- Leg uit wat MCP-hosts, -clients en -servers zijn en welke mogelijkheden ze bieden.
- Leg uit hoe het staatloze, op verzoeken gebaseerde model van MCP werkt: er hoeft geen sessie te worden ingesteld, servers beschrijven zichzelf met `server/discover`, en elk verzoek bevat eigen metagegevens.
- Bouw en test een MCP-server en verbind een client.
- Pas beveiligingspraktijken toe op MCP-applicaties.
- Gebruik MCP in praktische projecten en verken geavanceerde patronen.

## Snel aan de slag

Je hebt basiskennis van programmeren nodig, [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/), en [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/), inclusief npm.

1. Kloon de repository en open deze in VS Code:

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   Gebruik de instructies voor sparse-checkout in [Meertalige ondersteuning](#multi-language-support).
2. Installeer en bouw het [TypeScript-voorbeeld voor de eerste server](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. Voer `npm run inspector` uit zoals beschreven in het voorbeeld. Gebruik de gepatchte Inspector-release 2.18.0, selecteer het moderne protocol, maak verbinding en roep `add` aan met `1` en `2`; het resultaat moet zijn `3`. De [Inspector-handleiding](./03-GettingStarted/13-mcp-inspector/README.md) geeft uitleg over de tool en het beveiligingsadvies voor versie 2.17.0.

   Als het Inspector-pakket niet beschikbaar is in je pakketregister, volg dan de [instructies voor bouwen vanuit de broncode](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md), en voer vervolgens deze opdracht uit vanuit de voorbeeldmap, waarbij je `<inspector-cli-path>` vervangt door het pad naar de gebouwde CLI:

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. Ga verder met de [les over de eerste server](./03-GettingStarted/01-first-server/README.md) en het [leertraject](#your-learning-journey). Als je een andere taal wilt gebruiken, kies dan een [calculatorvoorbeeld](#basic-mcp-calculator-samples), zoals de [Python-calculator](./03-GettingStarted/samples/python/README.md).

## MCP-versie

Deze leerroute is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28). MCP gebruikt protocolversies op basis van datums; zie [versiebeheer van specificaties](https://modelcontextprotocol.io/specification/versioning) en [Wat is er veranderd in MCP](./01-CoreConcepts/mcp-2026-07-28.md) voor meer informatie.

Versie `2026-07-28` verwijdert de `initialize` handshake en de `Mcp-Session-Id` protocolsessie. Je opent geen sessie voordat je een tool aanroept: elk verzoek bevat de protocolversie en de clientmogelijkheden, en een client kan eerst `server/discover` aanroepen om te ontdekken wat een server ondersteunt. Applicaties kunnen hun eigen status nog steeds bewaren; MCP vereist alleen niet dat het protocol die status overdraagt. Lessen waarin bewust ouder gedrag wordt behouden, zijn gemarkeerd als verouderd.

## Huidige status

Op 4 december 2026 zijn de lessen en voorbeelden van de eerste partij in modules 00-12 gericht op MCP `2026-07-28`. Externe servers, hosts en providers die in de lessen worden genoemd, ondersteunen mogelijk andere revisies.

- **Geautomatiseerde controles:** De [workflow voor voorbeeldvalidatie](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([definitie](../../.github/workflows/samples-ci.yml)) is geslaagd voor 60 taken op `main` bij commit `7977ad14`; één voorwaardelijke taak is overgeslagen. De workflow omvat Rust, Java, JavaScript en TypeScript, .NET en Python. Sommige taken zijn gedeelde testsuites die meerdere voorbeelden controleren. Latere wijzigingen worden gevalideerd in hun eigen pullrequests.
- **Wat de controles niet bewijzen:** Ze voeren offline builds en tests uit. Ze voeren niet elk codefragment uit de lessen uit en testen geen live model- of cloudproviders, aanmeldingsprocessen of grafische tools. Bekijk de vereisten van elke les voor stappen waarvoor je eigen accounts of resources nodig hebt.
- **Details en geschiedenis:** Het [wijzigingslogboek](./changelog.md) vermeldt wijzigingen in de leerroute per datum. Het [herstelrapport](./REMEDIATION_REPORT.md) legt de verificatieomvang en resterende hiaten vast, en het [auditrapport](./AUDIT_REPORT.md) is de historische uitgangssituatie van 2 december.
- **Vertalingen:** Alleen de Engelse bestanden worden handmatig bijgewerkt. Vertaalde kopieën worden gegenereerd en kunnen achterlopen op recente wijzigingen in het Engels.

## Je leertraject

Doorloop deze fasen op volgorde of gebruik de curriculumtabel om een onderwerp te kiezen.

1. **Begrijpen:** Begin met de [inleiding](./00-Introduction/README.md) en [kernconcepten](./01-CoreConcepts/README.md).
2. **Bouwen:** Maak een [eerste server](./03-GettingStarted/01-first-server/README.md), [client](./03-GettingStarted/02-client/README.md), en [LLM-client](./03-GettingStarted/03-llm-client/README.md). Verken daarna [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md), en de [Inspector](./03-GettingStarted/13-mcp-inspector/README.md). Probeer eventueel de [Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) en andere [MCP-hosts](./03-GettingStarted/12-mcp-hosts/README.md).
3. **Beveiligen:** Bestudeer [beveiliging](./02-Security/README.md), [eenvoudige authenticatie](./03-GettingStarted/11-simple-auth/README.md), [OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md), en [Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **Toepassen:** Verken [testen](./03-GettingStarted/08-testing/README.md), [implementatie](./03-GettingStarted/09-deployment/README.md), [praktische implementatie](./04-PracticalImplementation/README.md), [best practices](./08-BestPractices/README.md), en [praktijkvoorbeelden](./09-CaseStudy/README.md).
5. **Verder verdiepen:** Kies uit de overige [geavanceerde onderwerpen](./05-AdvancedTopics/README.md), [bijdragen van de community](./06-CommunityContributions/README.md), [lessen over vroege toepassing](./07-LessonsfromEarlyAdoption/README.md), [workshop](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [databasepractica](./11-MCPServerHandsOnLabs/README.md), en [tools](./12-tooling/README.md). Verken eventueel [geavanceerd servergebruik](./03-GettingStarted/10-advanced/README.md), [MRTR-uitlokking](./05-AdvancedTopics/mcp-protocol-features/README.md), en [MCP Apps](./03-GettingStarted/15-mcp-apps/README.md).

## Volledig curriculum

De tijden zijn bij benadering bedoeld voor de planning, niet gemeten, en zijn exclusief installatie, downloads en cloudinrichting. Indexen zijn bedoeld voor navigatie en zijn geen extra lessen met tijdsduur. **Beginner** veronderstelt geen ervaring met MCP; **gemiddeld** veronderstelt dat je een lokale tool kunt bouwen; **gevorderd** veronderstelt dat je er een kunt beveiligen en testen. Elke gekoppelde les vermeldt de eigen vereisten.

| Module | Onderwerp | Beschrijving | Link | Niveau | Geschatte tijd |
|--------|-------|-------------|------|-------|----------------|
| 00 | Inleiding tot MCP | Overzicht van het Model Context Protocol en het belang ervan voor AI-pipelines | [Lees meer](./00-Introduction/README.md) | Beginner | 20–40 min |
| 0.1 | MCP-woordenlijst | Definities in begrijpelijke taal van hosts, clients, servers, ontdekking, autorisatie en andere kernbegrippen | [Woordenlijst](./00-Introduction/glossary.md) | Beginner | Naslagwerk |
| 01 | Kernconcepten uitgelegd | Verdieping in de belangrijkste MCP-concepten | [Lees meer](./01-CoreConcepts/README.md) | Beginner | 20–40 min |
| 1.1 | Wat is er veranderd in MCP (2026-07-28) | Staatloos protocol, framework voor extensies en verouderde functies in de huidige specificatie | [Handleiding](./01-CoreConcepts/mcp-2026-07-28.md) | Beginner | 20–40 min |
| 02 | Beveiliging in MCP | Beveiligingsbedreigingen en best practices; checklists voor ondernemingen zijn optioneel | [Lees meer](./02-Security/README.md) | Beginner | 20–40 min |
| 2.1 | CIMD- en DCR-autorisatie | Vergelijk de voorkeursmethode voor CIMD-registratie met de verouderde DCR-terugvalmethode met een beveiligde MCP-server | [Voorbeeld](./02-Security/samples/cimd-dcr-auth/README.md) | Gevorderd | 60–120 min |
| 03 | Aan de slag met MCP | Omgeving instellen, eenvoudige servers/clients, integratie | [Lees meer](./03-GettingStarted/README.md) | Beginner | Navigatie |
| 3.1 | Eerste server | Maak je eerste MCP-server | [Handleiding](./03-GettingStarted/01-first-server/README.md) | Beginner | 45–90 min |
| 3.2 | Eerste client | Ontwikkel een eenvoudige MCP-client | [Handleiding](./03-GettingStarted/02-client/README.md) | Beginner | 45–90 min |
| 3.3 | Client met LLM | Integreer grote taalmodellen | [Handleiding](./03-GettingStarted/03-llm-client/README.md) | Beginner | 45–90 min |
| 3.4 | VS Code-integratie | Gebruik MCP-servers in VS Code | [Handleiding](./03-GettingStarted/04-vscode/README.md) | Beginner | 45–90 min |
| 3.5 | stdio-server | Maak servers met het stdio-transport | [Handleiding](./03-GettingStarted/05-stdio-server/README.md) | Beginner | 45–90 min |
| 3.6 | HTTP-streaming | Implementeer HTTP-streaming in MCP | [Handleiding](./03-GettingStarted/06-http-streaming/README.md) | Beginner | 45–90 min |
| 3.7 | Microsoft Foundry Toolkit | Gebruik Microsoft Foundry Toolkit met MCP | [Handleiding](./03-GettingStarted/07-aitk/README.md) | Beginner | 45–90 min |
| 3.8 | Testen | Test je MCP-serverimplementatie | [Handleiding](./03-GettingStarted/08-testing/README.md) | Gemiddeld | 45–90 min |
| 3.9 | Implementatie | Implementeer MCP-servers in productie | [Handleiding](./03-GettingStarted/09-deployment/README.md) | Gemiddeld | 60–120 min |
| 3.10 | Geavanceerd servergebruik | Gebruik geavanceerde servers voor geavanceerde functies en een verbeterde architectuur | [Handleiding](./03-GettingStarted/10-advanced/README.md) | Gevorderd | 60–120 min |
| 3.11 | Eenvoudige authenticatie | Een hoofdstuk waarin authenticatie vanaf het begin en RBAC worden uitgelegd | [Handleiding](./03-GettingStarted/11-simple-auth/README.md) | Gemiddeld | 60–120 min |
| 3.12 | MCP-hosts | Configureer Claude Desktop, Cursor, Cline en andere MCP-hosts | [Handleiding](./03-GettingStarted/12-mcp-hosts/README.md) | Beginner | 45–90 min |
| 3.13 | MCP Inspector | Foutopsporing en testen van MCP-servers met de Inspector-tool | [Handleiding](./03-GettingStarted/13-mcp-inspector/README.md) | Beginner | 30–45 min |
| 3.14 | Een gebruiker of een model vragen (verplaatst) | Behouden voor oude bladwijzers: een gebruiker vragen in 3.18, een model vragen in 5.6 of 3.3 | [Waar ga je nu heen?](./03-GettingStarted/14-sampling/README.md) | Naslagwerk | 5 min |
| 3.15 | MCP Apps | Bouw MCP Apps | [Handleiding](./03-GettingStarted/15-mcp-apps/README.md) | Gevorderd | 60–120 min |
| 3.16 | Wat is Foundry Toolbox? | **Optioneel – cloud vereist.** Vermeld de tools in een Microsoft Foundry-toolbox met MCP Inspector en Python; Azure vereist (betaalde resources) | [Handleiding](./03-GettingStarted/16-foundry-toolbox/README.md) | Gemiddeld | 30–45 min |
| 3.17 | Staatloze verzoeken en expliciete handles | Detectie, metagegevens, aan de aanroeper gekoppelde baskets en twee replica's achter round-robinroutering; Python, TypeScript, C#, plus Java- en Rust-poorten van de kerna uitwisseling | [Handleiding](./03-GettingStarted/17-stateless-core/README.md) | Gemiddeld | 45–60 min |
| 3.18 | Gebruikersinvoer over meerdere rondes | Elicitatie, expliciete toestemming, beschermde voortzettingsstatus en veilige retries; URL-modus vraagt de gebruiker iets in de browser zonder inloggegevens bloot te geven; Python, TypeScript, C#, plus een Java-client met URL-moduspariteit | [Handleiding](./03-GettingStarted/18-multi-round-trip/README.md) | Gemiddeld | 45–60 min |
| 3.19 | Abonnementen en wijzigingsgebeurtenissen | Luister naar wijzigingen, bevestig ze, filter, luister opnieuw na een verbroken stream en voorkom dubbele retries met een bewerkingssleutel; Python | [Handleiding](./03-GettingStarted/19-subscriptions/README.md) | Gemiddeld | 30–45 min |
| 3.20 | Migreer een peer uit november | Test oude en nieuwe peers, val alleen terug wanneer dat is toegestaan en nooit bij een autorisatiefout, en bewijs met een wire trace welke revisie is uitgevoerd; Python-practicum met migratiekaarten voor Python, TypeScript, C#, Java en Rust | [Handleiding](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Geavanceerd | 60–75 min |
| 04 | Praktische implementatie | SDK's, foutopsporing, testen, herbruikbare promptsjablonen | [Meer lezen](./04-PracticalImplementation/README.md) | Gemiddeld | 60–120 min |
| 4.1 | Paginering | Verwerk grote resultatensets met cursorgebaseerde paginering | [Handleiding](./04-PracticalImplementation/pagination/README.md) | Gemiddeld | 45–90 min |
| 4.2 | Caching | Cache een catalogus zonder gegevens van tenants te delen: `ttlMs`, `cacheScope`, privé-caches per autorisatiecontext en ongeldigmaking bij wijzigingen | [Handleiding](./04-PracticalImplementation/caching/README.md) | Gemiddeld | 30–45 min |
| 05 | Geavanceerde onderwerpen in MCP | Multimodale AI, schalen, zakelijk gebruik | [Meer lezen](./05-AdvancedTopics/README.md) | Geavanceerd | Navigatie |
| 5.1 | Azure-integratie | MCP-integratie met Azure | [Handleiding](./05-AdvancedTopics/mcp-integration/README.md) | Geavanceerd | 60–120 min |
| 5.2 | Multimodaliteit | Werken met meerdere modaliteiten | [Handleiding](./05-AdvancedTopics/mcp-multi-modality/README.md) | Geavanceerd | 60–120 min |
| 5.3 | OAuth2-demo | OAuth2-verificatie implementeren | [Handleiding](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | Gemiddeld | 60–120 min |
| 5.4 | Expliciete context | Gebruik argumenten, resource-URI's en door de server gegenereerde handles; verouderde Roots zijn afgeschaft in MCP `2026-07-28` | [Handleiding](./05-AdvancedTopics/mcp-root-contexts/README.md) | Geavanceerd | 60–120 min |
| 5.5 | Routering | MCP-routeringsstrategieën | [Handleiding](./05-AdvancedTopics/mcp-routing/README.md) | Geavanceerd | 60–120 min |
| 5.6 | Roep een model rechtstreeks aan | Genereer rechtstreeks met een modelprovider, met kostenlimieten en afzonderlijke toestemming; verouderde Sampling is afgeschaft in MCP `2026-07-28` | [Handleiding](./05-AdvancedTopics/mcp-sampling/README.md) | Geavanceerd | 60–120 min |
| 5.7 | Schalen | Schaal MCP-implementaties | [Handleiding](./05-AdvancedTopics/mcp-scaling/README.md) | Geavanceerd | 60–120 min |
| 5.8 | Beveiliging | Geavanceerde beveiligingsoverwegingen | [Handleiding](./05-AdvancedTopics/mcp-security/README.md) | Geavanceerd | 60–120 min |
| 5.9 | Zoeken op het web | Webzoekmogelijkheden implementeren | [Handleiding](./05-AdvancedTopics/web-search-mcp/README.md) | Geavanceerd | 60–120 min |
| 5.10 | Realtime streaming | Realtime streamingfunctionaliteit bouwen | [Handleiding](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Geavanceerd | 60–120 min |
| 5.11 | Realtime zoeken | Realtime zoeken implementeren | [Handleiding](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Geavanceerd | 60–120 min |
| 5.12 | Entra ID-verificatie | Verificatie met Microsoft Entra ID | [Handleiding](./05-AdvancedTopics/mcp-security-entra/README.md) | Gemiddeld | 60–120 min |
| 5.13 | Foundry-integratie | Integreren met Microsoft Foundry | [Handleiding](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Geavanceerd | 60–120 min |
| 5.14 | Context-engineering | Technieken voor effectieve context-engineering | [Handleiding](./05-AdvancedTopics/mcp-contextengineering/README.md) | Geavanceerd | 60–120 min |
| 5.15 | Aangepast MCP-transport | Implementaties van aangepast transport | [Handleiding](./05-AdvancedTopics/mcp-transport/README.md) | Geavanceerd | 60–120 min |
| 5.16 | Protocolfuncties | Voortgangsmeldingen, annulering, resourcesjablonen | [Handleiding](./05-AdvancedTopics/mcp-protocol-features/README.md) | Geavanceerd | 60–120 min |
| 5.17 | Tegensprekende multi-agentredenering | Twee agents bepleiten tegenovergestelde standpunten met gedeelde MCP-tools; een beoordelende agent evalueert ze | [Handleiding](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Geavanceerd | 60–120 min |
| 5.18 | Gehoste agent met Foundry Toolbox | **Optioneel – cloud vereist.** Gehoste agent in Python of .NET die een Foundry-toolbox gebruikt, met een goedkeuringscontrole aan de kant van de aanroeper, versiepinning en toolzoekfunctie; Azure vereist (betaalde resources) | [Handleiding](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Geavanceerd | 60–90 min |
| 5.19 | Bèta-uitbreidingen | **Keuzevak.** Vergelijk Skills, Server Cards en Events per levenscyclusfase; voer lokaal een Events-fixture in poll-modus uit | [Handleiding](./05-AdvancedTopics/mcp-beta-extensions/README.md) | Geavanceerd | 45–60 min |
| 5.20 | Tasks-uitbreiding | Geef een taak terug, geen belofte: meld je aan, poll, lever invoer aan, annuleer en hervat na een herstart (Bèta-uitbreiding); Python, C# | [Handleiding](./05-AdvancedTopics/mcp-tasks/README.md) | Geavanceerd | 60–75 min |
| 5.21 | Gatewaybeleid | Autoriseer het verzoek dat een gateway daadwerkelijk doorstuurt: controleer routering en `Mcp-Param-*` headers aan de hand van de body, autoriseer op basis van het token, verhoog het vereiste scope-niveau, geef W3C-tracecontext door en probeer verloren schrijfbewerkingen veilig opnieuw; Python, TypeScript; optioneel APIM-beleid | [Handleiding](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Geavanceerd | 75–90 min |
| 5.22 | Enterprise-verificatie (keuzevak) | Wie heeft dit token uitgegeven en voor wie? Vergelijk gebruikersdelegatie en clientreferenties (M2M) en de Enterprise-Managed Authorization ID-JAG-uitwisseling op uitgever en audience, uitsluitend met lokale uitgevers; Python, TypeScript | [Handleiding](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Geavanceerd | 60–90 min |
| 06 | Bijdragen vanuit de community | Zo draag je bij aan het MCP-ecosysteem | [Handleiding](./06-CommunityContributions/README.md) | Gemiddeld | 20–40 min |
| 6.1 | Detecteren is niet hetzelfde als vertrouwen | Valideer een registervermelding, pin tooldefinities vast en houd detectie gescheiden van machtigingen | [Handleiding](./06-CommunityContributions/discover-vs-trust/README.md) | Gemiddeld | 45–60 min |
| 07 | Inzichten uit vroege adoptie | Verhalen over implementaties in de praktijk | [Handleiding](./07-LessonsfromEarlyAdoption/README.md) | Gemiddeld | 20–40 min |
| 7.1 | Microsoft MCP-servers | Bekijk voorbeelden van Microsoft MCP-servers | [Handleiding](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | Gemiddeld | 20–40 min |
| 08 | Aanbevolen werkwijzen voor MCP | Prestaties, fouttolerantie, veerkracht | [Handleiding](./08-BestPractices/README.md) | Gemiddeld | 20–40 min |
| 8.1 | Betrouwbaarheids-sidecars | Bekijk betrouwbaarheids patronen | [Handleiding](./08-BestPractices/reliability-sidecars/README.md) | Gemiddeld | 60–120 min |
| 8.2 | Toolontwerp | Ontwerp tools die een model kan kiezen en een client kan vertrouwen: gestructureerde resultaten, schemabeperkingen, vastgepinde definities | [Handleiding](./08-BestPractices/tool-design/README.md) | Gemiddeld | 60–90 min |
| 09 | MCP-casestudy's | Praktijkvoorbeelden van implementaties | [Handleiding](./09-CaseStudy/README.md) | Gemiddeld | 20–40 min |
| 9.1 | Casestudy over Documentation MCP | Bekijk een scenario met een documentatieserver | [Handleiding](./09-CaseStudy/docs-mcp/README.md) | Gemiddeld | 45–90 min |
| 10 | Praktische workshop | Een MCP-server bouwen met Microsoft Foundry Toolkit | [Workshop](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | Gemiddeld | Navigatie |
| 10.1 | Modellen en agents | Ontdek modellen en agents | [Practicum 1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | Gemiddeld | 45–90 min |
| 10.2 | Browseragent | Verbind een browseragent | [Practicum 2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | Gemiddeld | 45–90 min |
| 10.3 | Weerserver | Bouw een weerserver | [Practicum 3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | Gemiddeld | 45–90 min |
| 10.4 | Ontwikkelworkflow | Automatiseer een Git- en editorworkflow | [Practicum 4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | Gemiddeld | 45–90 min |
| 11 | Database-integratie voor MCP-servers | Uitgebreid leertraject met 13 practica voor PostgreSQL-integratie | [Practica](./11-MCPServerHandsOnLabs/README.md) | Geavanceerd | Navigatie |
| 11.1 | Inleiding | Overzicht van MCP met database-integratie en een toepassing voor retailanalyse | [Practicum 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | Geavanceerd | 45–90 min per stuk |
| 11.2 | Kernarchitectuur | Inzicht in de architectuur van MCP-servers, databaselagen en beveiligingspatronen | [Practicum 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | Geavanceerd | 45–90 min per stuk |
| 11.3 | Beveiliging en multi-tenancy | Row Level Security, verificatie en toegang tot gegevens van meerdere tenants | [Practicum 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | Geavanceerd | 45–90 min per stuk |
| 11.4 | Omgeving instellen | De ontwikkelomgeving, Docker en Azure-resources instellen | [Practicum 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | Geavanceerd | 45–90 min per stuk |
| 11.5 | Databaseontwerp | PostgreSQL instellen, een retailschema ontwerpen en voorbeeldgegevens toevoegen | [Practicum 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | Geavanceerd | 45–90 min per stuk |
| 11.6 | Implementatie van MCP-server | Een server bouwen met database-integratie | [Practicum 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | Geavanceerd | 45–90 min per stuk |
| 11.7 | Toolontwikkeling | Tools voor databasequery's en schema-introspectie maken | [Practicum 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | Geavanceerd | 45–90 min per stuk |
| 11.8 | Semantisch zoeken | Vectorinsluitingen implementeren met Azure OpenAI en pgvector | [Practicum 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | Geavanceerd | 45–90 min per stuk |
| 11.9 | Testen en foutopsporing | Teststrategieën, tools voor foutopsporing en validatiemethoden | [Practicum 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | Geavanceerd | 45–90 min per stuk |
| 11.10 | VS Code-integratie | VS Code MCP-integratie en het gebruik van AI Chat configureren | [Practicum 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | Geavanceerd | 45–90 min per stuk |
| 11.11 | Implementatiestrategieën | Implementatie met Docker, Azure Container Apps en aandachtspunten voor schalen | [Practicum 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | Geavanceerd | 45–90 min per stuk |
| 11.11a | Twee echte replica's | **Keuzevak.** Voer dezelfde aanroep uit op twee replicaprocessen met een gedeelde opslag, herstart er één, probeer het veilig opnieuw en koppel traces aan elkaar; optioneel Azure-sjabloon met budgetlimiet | [Handleiding](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | Geavanceerd | 45–60 min |
| 11.12 | Bewaking | Application Insights, logboekregistratie, prestatiebewaking | [Practicum 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | Geavanceerd | 45–90 min per stuk |
| 11.13 | Aanbevolen werkwijzen | Prestatieoptimalisatie, beveiliging versterken en productietips | [Practicum 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | Geavanceerd | 45–90 min per stuk |
| 12 | Hulpmiddelen | Verbind MCP-servers met hosttoepassingen | [Handleiding](./12-tooling/README.md) | Gemiddeld | 20–40 min |
| 12.1 | Copilot-app | Gebruik MCP-servers in de Copilot-app | [Handleiding](./12-tooling/01-copilot-app/README.md) | Gemiddeld | 45–90 min |

## Voorbeeldcodeprojecten

Kies een rekenmachinevoorbeeld om mee te beginnen en verken daarna de praktische implementaties.

### Eenvoudige MCP-rekenmachinevoorbeelden

| Taal | Beschrijving | Link |
|----------|-------------|------|
| C# | Voorbeeld van een MCP-server | [Code bekijken](./03-GettingStarted/samples/csharp/README.md) |
| Java | MCP-rekenmachine | [Code bekijken](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | MCP-demo | [Code bekijken](./03-GettingStarted/samples/javascript/README.md) |
| Python | MCP-server | [Code bekijken](./03-GettingStarted/samples/python/README.md) |
| TypeScript | MCP-voorbeeld | [Code bekijken](./03-GettingStarted/samples/typescript/README.md) |
| Rust | MCP-voorbeeld | [Code bekijken](./03-GettingStarted/samples/rust/README.md) |

### Geavanceerde MCP-implementaties

| Taal | Beschrijving | Link |
|----------|-------------|------|
| C# | Geavanceerd voorbeeld | [Code bekijken](./04-PracticalImplementation/samples/csharp/README.md) |
| Java met Spring | Voorbeeld van een container-app | [Code bekijken](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | Geavanceerd voorbeeld | [Code bekijken](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | Complexe implementatie | [Code bekijken](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | Container­voorbeeld | [Code bekijken](./04-PracticalImplementation/samples/typescript/README.md) |

## Essentiële achtergrond

MCP is een protocol: een gedeelde set regels voor het uitwisselen van informatie. Een MCP **host** is een applicatie die interacties met een model beheert en voor elke MCP **client** maakt voor elke MCP **server** waarmee het verbinding maakt. Elke client communiceert met precies één server. Servers bieden mogelijkheden zoals tools, resources en prompts. Het model zelf is niet de MCP-client.

## Hulp en bronnen

- Gebruik de [studiegids](./study_guide.md) voor een visuele kaart en aanbevolen leertrajecten, de [woordenlijst](./00-Introduction/glossary.md) voor onbekende termen en het [changelog](./changelog.md) voor updates van het lesprogramma.
- Word lid van de [Microsoft Foundry Discord](https://discord.gg/nTYy5BXMWG) om MCP te bespreken, of bezoek het [Microsoft Foundry Developer Forum](https://aka.ms/foundry/forum) voor productfeedback en meldingen van fouten.
- Bekijk de [MCP-documentatie](https://modelcontextprotocol.io/) en de [MCP-community](https://modelcontextprotocol.io/community/communication).

### Meertalige ondersteuning

#### Vertalingen onderhouden met [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabisch](../ar/README.md) | [Bengaals](../bn/README.md) | [Bulgaars](../bg/README.md) | [Birmees (Myanmar)](../my/README.md) | [Chinees (Vereenvoudigd)](../zh-CN/README.md) | [Chinees (Traditioneel, Hongkong)](../zh-HK/README.md) | [Chinees (Traditioneel, Macau)](../zh-MO/README.md) | [Chinees (Traditioneel, Taiwan)](../zh-TW/README.md) | [Kroatisch](../hr/README.md) | [Tsjechisch](../cs/README.md) | [Deens](../da/README.md) | [Nederlands](./README.md) | [Ests](../et/README.md) | [Fins](../fi/README.md) | [Frans](../fr/README.md) | [Duits](../de/README.md) | [Grieks](../el/README.md) | [Hebreeuws](../he/README.md) | [Hindi](../hi/README.md) | [Hongaars](../hu/README.md) | [Indonesisch](../id/README.md) | [Italiaans](../it/README.md) | [Japans](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Koreaans](../ko/README.md) | [Litouws](../lt/README.md) | [Maleis](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepalees](../ne/README.md) | [Nigeriaans Pidgin](../pcm/README.md) | [Noors](../no/README.md) | [Perzisch (Farsi)](../fa/README.md) | [Pools](../pl/README.md) | [Portugees (Brazilië)](../pt-BR/README.md) | [Portugees (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Roemeens](../ro/README.md) | [Russisch](../ru/README.md) | [Servisch (Cyrillisch)](../sr/README.md) | [Slowaaks](../sk/README.md) | [Sloveens](../sl/README.md) | [Spaans](../es/README.md) | [Swahili](../sw/README.md) | [Zweeds](../sv/README.md) | [Tagalog (Filipijns)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thais](../th/README.md) | [Turks](../tr/README.md) | [Oekraïens](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamees](../vi/README.md)

> **Liever lokaal klonen?**
>
> Deze repository bevat vertalingen in meer dan 50 talen, waardoor de download aanzienlijk groter wordt. Gebruik sparse checkout om de repository zonder vertalingen te klonen:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Zo krijg je alles wat je nodig hebt om de cursus te voltooien, met een veel snellere download.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 Bijdragen aan de leergemeenschap

Dit lesprogramma wordt beter dankzij bijdragen van cursisten zoals jij! Of je nu een typefout corrigeert, een duidelijkere uitleg voorstelt of een nieuw voorbeeld toevoegt: met jouw bijdragen help je andere beginners om succesvol te zijn.

Met dank aan Microsoft Valued Professional [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) voor het bijdragen van codevoorbeelden.

Het proces voor bijdragen is ontworpen om gastvrij en ondersteunend te zijn. Voor de meeste bijdragen is een Contributor License Agreement vereist (CLA), maar de geautomatiseerde tools begeleiden je soepel door het proces.

## 📜 Open source leren

Dit volledige lesprogramma is beschikbaar onder de MIT- [LICENTIE](../../LICENSE), wat betekent dat je het vrij mag gebruiken, aanpassen en delen. Dit ondersteunt onze missie om MCP-kennis toegankelijk te maken voor ontwikkelaars overal ter wereld.
## 🤝 Richtlijnen voor bijdragen

Dit project staat open voor bijdragen en suggesties. Voor de meeste bijdragen moet je akkoord gaan met een
Contributor License Agreement (CLA) waarin je verklaart dat je het recht hebt om ons
de rechten te verlenen om je bijdrage te gebruiken. Ga voor meer informatie naar <https://cla.opensource.microsoft.com>.

Wanneer je een pull request indient, bepaalt een CLA-bot automatisch of je
een CLA moet indienen en voorziet de PR van de juiste aanduiding (bijvoorbeeld een statuscontrole of opmerking). Volg eenvoudig de instructies
van de bot. Dit hoef je maar één keer te doen voor alle repositories die onze CLA gebruiken.

Dit project heeft de [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/).
overgenomen. Zie voor meer informatie de [Veelgestelde vragen over de Code of Conduct](https://opensource.microsoft.com/codeofconduct/faq/) of
neem contact op met [opencode@microsoft.com](mailto:opencode@microsoft.com) als je nog vragen of opmerkingen hebt.

---

*Klaar om aan je MCP-avontuur te beginnen? Start met [Module 00 - Inleiding tot MCP](./00-Introduction/README.md) en zet je eerste stappen in de wereld van de ontwikkeling met het Model Context Protocol!*



## 🎒 Andere cursussen
Ons team maakt ook andere cursussen! Bekijk:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j voor beginners](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js voor beginners](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain voor beginners](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agents
[![AZD voor beginners](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI voor beginners](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP voor beginners](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI-agents voor beginners](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Generatieve AI-serie
[![Generatieve AI voor beginners](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generatieve AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generatieve AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generatieve AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Kernonderwerpen
[![Machine learning voor beginners](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Datawetenschap voor beginners](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI voor beginners](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Cyberbeveiliging voor beginners](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Webontwikkeling voor beginners](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT voor beginners](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![XR-ontwikkeling voor beginners](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot-serie
[![Copilot voor AI-ondersteund programmeren](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot voor C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot-avontuur](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->