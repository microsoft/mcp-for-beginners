# Studiegids MCP voor beginners

Volg vijf fasen: van begrip van MCP tot het bouwen, beveiligen en toepassen van
je eigen integratie. Begin bij de [hoofddocumentatie](./README.md), gebruik de
onderstaande leerroutekaart om je studie te plannen en houd de
[woordenlijst](./00-Introduction/glossary.md) bij de hand voor onbekende termen.

Deze les richt zich op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
De specificatie en de gekoppelde startpunten van het curriculum zijn gecontroleerd op
3 december 2026. De beoogde revisie van een les garandeert niet dat elke
externe host of service deze ondersteunt; volg de compatibiliteitsnotities van die les.

## Kies je leerroute

- **Nieuw met MCP:** Begin met [Begrijpen](#stage-1-understand), en voltooi daarna
  [Bouwen](#stage-2-build), [Beveiligen](#stage-3-secure), en
  [Toepassen](#stage-4-apply) voordat je een onderwerp kiest om [verder te gaan](#stage-5-go-further) .
- **Optionele snelle route:** [00](./00-Introduction/README.md) ->
  [01](./01-CoreConcepts/README.md) ->
  [03.01](./03-GettingStarted/01-first-server/README.md) ->
  [03.02](./03-GettingStarted/02-client/README.md) ->
  [03.13](./03-GettingStarted/13-mcp-inspector/README.md) ->
  [02](./02-Security/README.md).
  **Geschatte duur: 180-345 minuten (ongeveer 3-6 uur), exclusief installatie.** Deze route
  slaat de lessen van Bouwen over; bekijk ze opnieuw via [Fase 2](#stage-2-build) voordat je
  vertrouwt op LLM-clients, hostintegraties of externe transports.
- **Al een lokale server gebouwd:** Controleer de mijlpalen van Begrijpen en Bouwen,
  en begin daarna bij Beveiligen. Kies één programmeertaal, niet alle implementaties.
- **Verkennen zonder cloudtoegang:** Volg Begrijpen en de lokale oefeningen voor
  server/en client bij Bouwen. Oefeningen met modelproviders, identiteitsproviders en
  implementaties hebben afzonderlijke vereisten; richt geen services in
  alleen om het curriculum te lezen.

## Voordat je begint

Voor Begrijpen heb je geen ervaring met MCP of een cloudaccount nodig. Voor Bouwen moet je
een bestand kunnen bewerken en een terminalopdracht kunnen uitvoeren in een ondersteunde taal.
Gebruik [Aan de slag](./03-GettingStarted/README.md) om de
runtime, pakketbeheerder en editor voor die taal voor te bereiden. De README van elk voorbeeld bevat de eigen
afhankelijkheden en opdrachten.

Een [host](./00-Introduction/glossary.md#host) beheert modeltoegang en machtigingen;
de [clients](./00-Introduction/glossary.md#client) communiceren met
[servers](./00-Introduction/glossary.md#server). Het model kan een
[tool](./00-Introduction/glossary.md#tool) aanroep voorstellen, maar is niet de MCP-client.
Begin met een lokale rekenmachine voordat je echte gegevens of tools met schrijfmogelijkheden koppelt.

**Niveaus beschrijven instapvaardigheden:** Beginner betekent geen eerdere ervaring met MCP;
gemiddeld betekent dat je een lokale tool kunt bouwen en inspecteren; gevorderd betekent dat je
deze ook kunt testen en de grenzen van de autorisatie kunt uitleggen.

**Alle tijden zijn planningsschattingen, geen gemeten voltooiingstijden.** Reken op
20-40 minuten voor het lezen van een concept of casestudy, 45-90 minuten voor een gewone
praktische les en 60-120 minuten voor een geavanceerde integratie. Uitzonderingen worden
hieronder vermeld. De tijden zijn exclusief installatie van runtimes, downloads, cloudinrichting
en probleemoplossing. Navigatie-indexen en oplossingen in alternatieve programmeertalen
zijn geen extra lessen met een geschatte tijdsduur.

## Leerroute in vijf fasen

| Fase | Doel | Je bent klaar om verder te gaan wanneer je... |
| --- | --- | --- |
| [1. Begrijpen](#stage-1-understand) | Het protocol en de grenzen ervan uitleggen | Host, client, server, tool, resource en prompt van elkaar onderscheiden. |
| [2. Bouwen](#stage-2-build) | Een lokale server en client uitvoeren en inspecteren | Een tool aanroepen, de argumenten en het resultaat inspecteren en het transport uitleggen. |
| [3. Beveiligen](#stage-3-secure) | Toegang beveiligen voordat je een integratie deelt | Authenticatie van autorisatie onderscheiden en een niet-geautoriseerde bewerking weigeren. |
| [4. Toepassen](#stage-4-apply) | De integratie testen en in een praktijksituatie gebruiken | Een geslaagde test demonstreren, een fout uitleggen en de implementatiecontroles onderbouwen. |
| [5. Verder gaan](#stage-5-go-further) | Een specialisatie kiezen of bijdragen | Een gekozen leerlijn voltooien en de aannames en beperkingen ervan documenteren. |

Elke les heeft hieronder één **hoofdfase** . De mapnummers blijven ongewijzigd:
de leerorde komt niet simpelweg overeen met de mapvolgorde. README-bestanden van ondersteunende voorbeelden en oplossingen
horen bij dezelfde fase als de bovenliggende les. Naslagmateriaal en de
woordenlijst kun je in elke fase opnieuw raadplegen.

## Fase 1: Begrijpen

**Instapniveau:** Geen ervaring met MCP. **Niveau:** Beginner.
Lees in deze volgorde; gebruik de woordenlijst als naslagwerk, niet als iets dat je uit je hoofd moet leren.

| Volgorde | Les | Geschatte duur |
| --- | --- | --- |
| 1 | [00 Inleiding](./00-Introduction/README.md) | 20-40 min |
| 2 | [01 Kernconcepten](./01-CoreConcepts/README.md) | 20-40 min |
| 3 | [De specificatie 2026-07-28](./01-CoreConcepts/mcp-2026-07-28.md) | 20-40 min |

**Controlepunt:** Beschrijf hoe een host een client gebruikt om een server aan te roepen en geef
elk een voorbeeld van een [resource](./00-Introduction/glossary.md#resource),
[prompt](./00-Introduction/glossary.md#prompt), en tool. Leg uit waarom een tool
beschrijving geen toestemming geeft om de tool uit te voeren. Ga verder met Bouwen.

## Fase 2: Bouwen

**Instapniveau:** Het controlepunt van Begrijpen en één geconfigureerde programmeeromgeving.
**Niveau:** Beginner. Begin met de
[omgevingsconfiguratie](./03-GettingStarted/README.md), en volg daarna de kernvolgorde.
De LLM-client vereist de providerconfiguratie die in die les wordt beschreven;
plaats geen inloggegevens in bronbestanden.

| Volgorde | Les | Geschatte duur |
| --- | --- | --- |
| 1 | [03.01 Je eerste server](./03-GettingStarted/01-first-server/README.md) | 45-90 min |
| 2 | [03.02 Client](./03-GettingStarted/02-client/README.md) | 45-90 min |
| 3 | [03.03 Client met een LLM](./03-GettingStarted/03-llm-client/README.md) | 45-90 min |
| 4 | [03.04 VS Code-integratie](./03-GettingStarted/04-vscode/README.md) | 45-90 min |
| 5 | [03.05 stdio-transport](./03-GettingStarted/05-stdio-server/README.md) | 45-90 min |
| 6 | [03.06 Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md) | 45-90 min |
| 7 | [03.13 MCP Inspector](./03-GettingStarted/13-mcp-inspector/README.md) | 30-45 min |
| Optioneel | [03.07 Microsoft Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) | 45-90 min |
| Optioneel | [03.12 MCP-hosts configureren](./03-GettingStarted/12-mcp-hosts/README.md) | 45-90 min |
| Optioneel – cloud vereist | [03.16 Wat is Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md) (Azure, betaalde resources) | 30-45 min |

Voor 03.02 zijn de [volledige clientvoorbeelden](./03-GettingStarted/02-client/complete_examples.md)
optioneel ondersteunend materiaal, geen extra getimede kernstap.

De optionele lessen zijn alternatieve oefening met host/hulpmiddelen, geen vereisten
voor elke latere les. Houd rekening met de vermelde vereisten voor editor en account.
Als je geen account bij een modelprovider hebt, voltooi dan eerst het werk met de lokale server/en client
en de transports, en keer later terug naar de LLM-oefening.

Gebruik voor Inspector de gepatchte release 2.18.0 en selecteer het moderne protocol.
Als die versie niet beschikbaar is in je register, verwijst de
[Inspector-handleiding](./03-GettingStarted/13-mcp-inspector/README.md) naar een alternatief voor de CLI dat is gebouwd vanuit de
broncode. Vervang deze niet door de getroffen release 2.17.0.

**Controlepunt:** Voer via je client een rekenmachineaanroep uit, inspecteer het resultaat
en leg het verschil uit tussen [stdio](./00-Introduction/glossary.md#stdio) en
[Streamable HTTP](./00-Introduction/glossary.md#streamable-http).
Oefen nu desgewenst met de lokale controles uit [03.08 Testen](./03-GettingStarted/08-testing/README.md)
; de hoofdfase daarvan is Toepassen. Houd voorbeelden zonder authenticatie lokaal
en ga daarna verder met Beveiligen voordat je gevoelige gegevens gebruikt of een server deelt.

## Fase 3: Beveiligen

**Instapniveau:** Controlepunt van Bouwen. **Niveau:** Gemiddeld voor praktische opdrachten;
het beveiligingsoverzicht is geschikt voor beginners. De ondersteunende leesstof heeft
hieronder een eigen niveau.
Lees het overzicht voordat je inloggegevens aan je toepassing toevoegt.

| Volgorde | Les | Geschatte duur |
| --- | --- | --- |
| 1 | [02 Beveiligingsoverzicht](./02-Security/README.md) | 20-40 min |
| 2 | [03.11 Eenvoudige authenticatie](./03-GettingStarted/11-simple-auth/README.md) | 60-120 min |
| 3 | [05 OAuth-autorisatie](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | 60-120 min |
| 4 | [05 Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md) | 60-120 min |

Voor de Entra-oefening is de tenant-/applicatieconfiguratie nodig die wordt beschreven in de
README. Lees het ontwerp zonder resources in te richten als je die toegang niet hebt.
Basisverificatie of een zelfstandige
[JWT](./00-Introduction/glossary.md#json-web-token-jwt) demonstratie is geen vervanging
voor de MCP HTTP-autorisatiestroom.

Gebruik deze ondersteunende teksten indien nodig; ze horen allemaal bij Beveiligen. Zakelijke
checklists zijn optioneel naslagmateriaal, geen vereiste voor een eerste lokale server.

| Leesmateriaal of oefening | Niveau | Geschatte duur |
| --- | --- | --- |
| [Aanbevolen beveiligingsmethoden](./02-Security/mcp-security-best-practices.md) | Gemiddeld tot gevorderd | 30 min |
| [Beveiligingsmaatregelen](./02-Security/mcp-security-controls.md) | Gevorderd | 40 min |
| [Beknopt naslagwerk met aanbevolen werkwijzen](./02-Security/mcp-best-practices.md) | Gemiddeld | 30 min |
| [Concepten van Azure Content Safety](./02-Security/azure-content-safety.md) | Beginner tot gemiddeld | 20 min |
| [Implementatie van Azure Content Safety](./02-Security/azure-content-safety-implementation.md) (ontwerpreferentie) | Gemiddeld | 20 min |
| [Vergelijking tussen CIMD en verouderde DCR](./02-Security/samples/cimd-dcr-auth/README.md) | Gevorderd | 60-120 min |

[CIMD](./00-Introduction/glossary.md#client-id-metadata-document-cimd) beschrijft
clientmetadata; [DCR](./00-Introduction/glossary.md#dynamic-client-registration-dcr)
is het verouderde alternatief voor registratie.

**Controlepunt:** Leg het verschil uit tussen [authenticatie](./00-Introduction/glossary.md#authentication)
en [autorisatie](./00-Introduction/glossary.md#authorization), bepaal
voor welke service een toegangstoken bedoeld is en toon in je lokale oefening aan dat een
niet-geautoriseerd verzoek wordt geweigerd. De lessen over OAuth en Entra staan
hier, hoewel ze zijn opgeslagen in module 05. Bekijk ze opnieuw vóór de
implementatieles en elke integratie onder Verder gaan die afhankelijk is van identiteit.

## Fase 4: Toepassen

**Instapniveau:** Controlepunt van Beveiligen. **Niveau:** Gemiddeld.
Keer terug naar module 03 voor testen en implementatie en pas die vaardigheden daarna toe in
module 04, bekijk betrouwbaarheid in 08 en kies een casestudy uit 09.
Voor implementatie zijn de platformspecifieke vereisten uit de les nodig en er kunnen
kosten aan verbonden zijn; een implementatieontwerp bewijst niet dat een omgeving klaar is.

| Volgorde | Les | Geschatte duur |
| --- | --- | --- |
| 1 | [03.08 Testen](./03-GettingStarted/08-testing/README.md) | 45-90 min |
| 2 | [03.09 Implementatie](./03-GettingStarted/09-deployment/README.md) | 60-120 min |
| 3 | [04 Praktische implementatie](./04-PracticalImplementation/README.md) | 60-120 min |
| 4 | [04 Paginering](./04-PracticalImplementation/pagination/README.md) | 45-90 min |
| Optionele oefening | [04 Caching](./04-PracticalImplementation/caching/README.md) | 30-45 min |
| 5 | [08 Aanbevolen werkwijzen](./08-BestPractices/README.md) | 20-40 min |
| Optionele oefening | [08 Sidecars voor betrouwbaarheid](./08-BestPractices/reliability-sidecars/README.md) | 60-120 min |
| Optionele oefening | [08 Toolontwerp](./08-BestPractices/tool-design/README.md) | 60-90 min |
| 6 | [09 Casestudy-overzicht](./09-CaseStudy/README.md) | 20-40 min |

Kies na de kernoefeningen een casestudy. Dit zijn alternatieven, geen
vereiste om elke genoemde service te implementeren:

| Casestudy | Geschatte duur |
| --- | --- |
| [Reisbureaus](./09-CaseStudy/travelagentsample.md) | 20-40 min |
| [Azure DevOps en YouTube](./09-CaseStudy/UpdateADOItemsFromYT.md) | 20-40 min |
| [Documentatie ophalen, studieplannen en editorintegratie](./09-CaseStudy/docs-mcp/README.md) | 45-90 min |
| [Azure API Management](./09-CaseStudy/apimsample.md) | 20-40 min |
| [GitHub MCP Registry](./09-CaseStudy/README.md#7-github-mcp-registry--accelerating-agentic-integration) | 20-40 min |
| [Sociaal publiceren](./09-CaseStudy/publora-social-publishing.md) | 20-40 min |

**Controlepunt:** Voer de controles uit voor het gekozen voorbeeld, licht één verwachte
fout toe en identificeer de vereisten voor externe services en machtigingen.
Ga vóór het delen terug naar Secure en herhaal Testing na wijzigingen in de configuratie
Ga verder met een tak van Go further; je hoeft niet elke tak te voltooien.

## Fase 5: Verder gaan

**Instapniveau:** Pas het controlepunt toe, plus de onderstaande vereisten voor de tak.
Kies onderwerpen die je doel ondersteunen in plaats van alle geavanceerde lessen
in de volgorde van de map te lezen. De [index met geavanceerde onderwerpen](./05-AdvancedTopics/README.md)
en de [voorbeeldenindex](./05-AdvancedTopics/samples/README.md) koppelen leesmateriaal aan
de bijbehorende implementaties. OAuth en Entra blijven onderdeel van Secure.

### Breid je implementatie uit

**Niveau:** Gevorderd. Gebruik je geteste lokale server als uitgangspunt.
Voor onderwerpen die door een provider worden ondersteund, zijn de in elke
les genoemde referenties en resources vereist; rechtstreekse generatie door een provider is niet de verouderde MCP Sampling-functie.
Kies voor de oefening met rechtstreekse generatie een ondersteunde implementatie die
compatibel is met de Responses API en instellingen voor reasoning effort. Controleer de
vereisten en kosten van de les; voor lokale tests is geen cloudaccount nodig.

| Les | Aanvullende vereiste of focus | Geschatte tijd |
| --- | --- | --- |
| [03.10 Geavanceerd servergebruik](./03-GettingStarted/10-advanced/README.md) | Tools, resources en prompts | 60-120 min |
| [03.14 Een gebruiker of model vragen (verplaatst)](./03-GettingStarted/14-sampling/README.md) | Behouden voor oude bladwijzers; verwijst naar 3.18 (een gebruiker vragen) en 5.6 of 3.3 (een model vragen) | 5 min |
| [03.15 MCP Apps](./03-GettingStarted/15-mcp-apps/README.md) | Compatibele host met ondersteuning voor Apps | 60-120 min |
| [03.16 Wat is Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md) (optioneel – cloud vereist) | Azure-abonnement en een Foundry-project met een toolbox (betaalde resources) | 30-45 min |
| [03.17 Staatloze aanvragen en expliciete handles](./03-GettingStarted/17-stateless-core/README.md) | Eerste server-/en clientlessen; Python, TypeScript of C# (Java- en Rust-ports behandelen alleen de kernuitwisseling); geen afhankelijkheid van de cloud | 45-60 min |
| [03.18 Gebruikersinvoer in meerdere rondes](./03-GettingStarted/18-multi-round-trip/README.md) | Staatloze aanvragen; Python, TypeScript of C#; niet-gevoelige lokale invoer; URL-modus in Python, met een Java-client die de URL-modus evenaart | 45-60 min |
| [03.19 Abonnementen en wijzigingsgebeurtenissen](./03-GettingStarted/19-subscriptions/README.md) | Staatloze aanvragen en het lab over caching; alleen Python; geen afhankelijkheid van de cloud | 30-45 min |
| [03.20 Migreer een peer van november en bewijs welk protocol is uitgevoerd](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Staatloze aanvragen; Python-lab, met migratiekaarten voor Python, TypeScript, C#, Java en Rust; geen afhankelijkheid van de cloud | 60-75 min |
| [05 Azure-integratie](./05-AdvancedTopics/mcp-integration/README.md) | Azure-configuratie voor livewerk | 60-120 min |
| [05 Multimodaliteit](./05-AdvancedTopics/mcp-multi-modality/README.md) | Ondersteuning van de model-/provider voor geselecteerde media | 60-120 min |
| [05 Bijlage over OAuth-implementatieontwerp](./05-AdvancedTopics/mcp-oauth2-demo/apimoauth.md) (optioneel) | [Lokale OAuth-les](./05-AdvancedTopics/mcp-oauth2-demo/README.md) en [casestudy's](./09-CaseStudy/README.md) | 60-120 min |
| [05 Expliciete context](./05-AdvancedTopics/mcp-root-contexts/README.md) | Resource-URI's en autorisatie | 60-120 min |
| [05 Routering](./05-AdvancedTopics/mcp-routing/README.md) | Aanvraagafhandeling en toolschema's | 60-120 min |
| [05 Rechtstreeks een model aanroepen](./05-AdvancedTopics/mcp-sampling/README.md) | Expliciete configuratie van de modelprovider, kostenlimieten en toestemming | 60-120 min |
| [05 Schalen](./05-AdvancedTopics/mcp-scaling/README.md) | Pas lessen over betrouwbaarheid en implementatie toe | 60-120 min |
| [05 Beveiliging versterken](./05-AdvancedTopics/mcp-security/README.md) | Doorloop eerst Secure opnieuw | 60-120 min |
| [05 Voorbeeld met webzoektool](./05-AdvancedTopics/web-search-mcp/README.md) | SerpAPI-referenties voor live zoeken | 60-120 min |
| [05 Realtime streamen](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Streamable HTTP en annulering | 60-120 min |
| [05 Realtime zoeken](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Zoekworkflow en resultaatverwerking | 60-120 min |
| [05 Foundry-agentintegratie](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Foundry-configuratie voor live-integratie | 60-120 min |
| [05 Context-engineering](./05-AdvancedTopics/mcp-contextengineering/README.md) | Expliciete context en toolresultaten | 60-120 min |
| [05 Aangepaste transports](./05-AdvancedTopics/mcp-transport/README.md) | Standaardtransports en JSON-RPC | 60-120 min |
| [05 Protocolfuncties](./05-AdvancedTopics/mcp-protocol-features/README.md) | Detectie, metagegevens en fouten | 60-120 min |
| [05 Vijandige redenering met meerdere agents](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Orkestratie van agents en begrensde toegang tot tools | 60-120 min |
| [05.18 Gehoste agent met Foundry Toolbox](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) (optioneel – cloud vereist) | Les 03.16; Azure-abonnement, een Foundry-project met een toolbox en een geïmplementeerd model (betaalde resources); alleen Python of .NET | 60-90 min |
| [05.19 Beta-extensies: Skills, Server Cards en Events](./05-AdvancedTopics/mcp-beta-extensions/README.md) (keuzevak) | Protocolfuncties; alleen Python; lokale fixture voor Events in poll-modus | 45-60 min |
| [05.20 Tasks-extensie: retourneer een taak, geen belofte](./05-AdvancedTopics/mcp-tasks/README.md) | Protocolfuncties; Python of C#; lokale taakopslag | 60-75 min |
| [05.21 Gatewaybeleid: autoriseer de aanvraag die een gateway daadwerkelijk doorstuurt](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Staatloze aanvragen en de basisbeginselen van OAuth; Python of TypeScript; lokale issuer; optioneel APIM-beleid wordt niet toegepast | 75-90 min |
| [05.22 Bedrijfsverificatie: wie heeft dit token uitgegeven en voor wie?](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Basisbeginselen van OAuth en de [beveiligingsles](./02-Security/README.md); Python of TypeScript; alleen lokale issuers, geen Entra- of Okta-tenant | 60-90 min |

### Leren van de community

**Niveau:** Gemiddeld. Neem een concrete vraag of een kleine wijziging mee om te bespreken.
Lees eerst 06 en daarna 07; gebruik de serverhandleiding als naslagwerk, niet als aanbeveling
voor elke vermelde integratie.

| Les | Geschatte tijd |
| --- | --- |
| [06 Bijdragen aan de community](./06-CommunityContributions/README.md) | 20-40 min |
| [06 Ontdekken is niet hetzelfde als vertrouwen](./06-CommunityContributions/discover-vs-trust/README.md) | 45-60 min |
| [07 Lessen uit vroege toepassing](./07-LessonsfromEarlyAdoption/README.md) | 20-40 min |
| [07 Microsoft MCP-serverhandleiding](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | 20-40 min |

### Bouw een volledige workflow

**Niveau:** Gemiddeld. Volg de
[vereisten van module 10](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
voor Python, Git, de editor en de geselecteerde browser-/modelexercities.
Voltooi deze labs in de aangegeven volgorde:

| Lab | Geschatte tijd |
| --- | --- |
| [10.1 Verken modellen en agents](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | 45-90 min |
| [10.2 Verbind een browseragent](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | 45-90 min |
| [10.3 Bouw een weerserver](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | 45-90 min |
| [10.4 Automatiseer een ontwikkelworkflow](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | 45-90 min |

### Databaseopvraging toevoegen

**Niveau:** Gevorderd. Gebruik het
[overzicht van het database- en RAG-lab](./11-MCPServerHandsOnLabs/README.md)
om offline-oefeningen of geconfigureerde PostgreSQL-/werkzaamheden in Azure te kiezen.
Leer [RAG](./00-Introduction/glossary.md#retrieval-augmented-generation-rag)
en [embeddings](./00-Introduction/glossary.md#embedding) als toepassingsconcepten,
niet als extra MCP-primitieven. Volg de labs in de aangegeven volgorde; samen vormen ze één applicatie.

| Lab | Geschatte tijd |
| --- | --- |
| [11.00 Inleiding](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | 45-90 min |
| [11.01 Architectuur](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | 45-90 min |
| [11.02 Beveiliging](./11-MCPServerHandsOnLabs/02-Security/README.md) | 45-90 min |
| [11.03 Configuratie](./11-MCPServerHandsOnLabs/03-Setup/README.md) | 45-90 min |
| [11.04 Database](./11-MCPServerHandsOnLabs/04-Database/README.md) | 45-90 min |
| [11.05 MCP-server](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | 45-90 min |
| [11.06 Tools](./11-MCPServerHandsOnLabs/06-Tools/README.md) | 45-90 min |
| [11.07 Semantisch zoeken](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | 45-90 min |
| [11.08 Testen](./11-MCPServerHandsOnLabs/08-Testing/README.md) | 45-90 min |
| [11.09 VS Code](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | 45-90 min |
| [11.10 Implementatie](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | 45-90 min |
| [11.10 Keuzevak: twee echte replica's](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | 45-60 min |
| [11.11 Monitoring](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | 45-90 min |
| [11.12 Best practices](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | 45-90 min |

### Verken een andere host

**Niveau:** Gemiddeld. Gebruik het
[overzicht van de tools](./12-tooling/README.md) en controleer welke protocolversie en welk machtigingsmodel de host ondersteunt
voordat je een server verbindt.

| Les | Geschatte tijd |
| --- | --- |
| [12.01 MCP in de GitHub Copilot-app](./12-tooling/01-copilot-app/README.md) | 45-90 min |

**Controlepunt:** Leg uit wat je geselecteerde tak toevoegt, voer de lokale oefening opnieuw uit
waar die beschikbaar is en maak onderscheid tussen lokale fixtures en het gedrag
van liveproviders. Ga terug naar Testing en Secure wanneer je transports,
referenties, gegevenstoegang of neveneffecten wijzigt.

## Blijf leren

Gebruik de [woordenlijst](./00-Introduction/glossary.md) voor definities,
[de officiële MCP-documentatie](https://modelcontextprotocol.io/) voor protocolrichtlijnen
en de [MCP GitHub-organisatie](https://github.com/modelcontextprotocol)
voor de ontwikkeling van SDK's en specificaties.

Volg deze stappen om een kleine verbetering bij te dragen:
[Bijdragen aan de community](./06-CommunityContributions/README.md).
Het curriculum bevat taalspecifieke voorbeelden, bronillustraties en
automatisch gegenereerde vertalingen; gebruik de Engelse les en de bijbehorende
README van het voorbeeld als uitgangspunt voor een wijziging in de broncode.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->