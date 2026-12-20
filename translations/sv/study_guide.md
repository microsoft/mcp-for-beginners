# Studieguide för MCP för nybörjare

Följ fem steg för att förstå MCP och sedan bygga, säkra och använda
din egen integration. Börja med [huvud-README-filen](./README.md), använd lektions
kartan nedan för att planera studierna och ha
[ordlistan](./00-Introduction/glossary.md) nära till hands för okända termer.

Den här lektionen är inriktad på [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Specifikationen och de länkade ingångarna till kursplanen kontrollerades den
3 december 2026. En lektions målsatta version är ingen garanti för att alla
externa värdar eller tjänster stöder den; följ kompatibilitetsanteckningarna för lektionen.

## Välj din väg

- **Ny på MCP:** Börja med [Förstå](#stage-1-understand), fortsätt sedan med
  [Bygg](#stage-2-build), [Säkra](#stage-3-secure)och
  [Tillämpa](#stage-4-apply) innan du väljer ett ämne under [Fördjupning](#stage-5-go-further) .
- **Valfri snabbspårsväg:** [00](./00-Introduction/README.md) ->
  [01](./01-CoreConcepts/README.md) ->
  [03.01](./03-GettingStarted/01-first-server/README.md) ->
  [03.02](./03-GettingStarted/02-client/README.md) ->
  [03.13](./03-GettingStarted/13-mcp-inspector/README.md) ->
  [02](./02-Security/README.md).
  **Beräknad tid: 180–345 minuter (cirka 3–6 timmar), exklusive konfiguration.** Den här vägen
  hoppar över lektionerna i Bygg; gå tillbaka till dem från [Steg 2](#stage-2-build) innan du
  förlitar dig på LLM-klienter, värdintegreringar eller fjärrtransporter.
- **Har redan byggt en lokal server:** Kontrollera milstolparna i Förstå och Bygg,
  och börja sedan med Säkra. Välj ett språk, inte alla implementationer.
- **Utforskar utan molnåtkomst:** Följ Förstå och övningarna med lokal
  server/och klient i Bygg. Övningar med modellleverantörer, identitetsleverantörer och
  distribution har separata förkunskapskrav; etablera inte tjänster
  enbart för att läsa kursplanen.

## Innan du börjar

Förstå kräver ingen MCP-erfarenhet eller något molnkonto. För Bygg bör du kunna
redigera en fil och köra ett terminalkommando i ett språk som stöds.
Använd [Kom igång](./03-GettingStarted/README.md) för att förbereda språkets
körmiljö, pakethanterare och redigerare. Varje exempel-README innehåller sina egna
beroenden och kommandon.

En [värd](./00-Introduction/glossary.md#host) hanterar modellåtkomst och behörigheter;
dess [klienter](./00-Introduction/glossary.md#client) kommunicerar med
[servrar](./00-Introduction/glossary.md#server). Modellen kan föreslå ett
[verktygs](./00-Introduction/glossary.md#tool) anrop, men är inte MCP-klienten.
Börja med en lokal miniräknare innan du ansluter verkliga data eller verktyg som kan skriva.

**Nivåerna beskriver förkunskaper:** Nybörjare innebär ingen tidigare erfarenhet av MCP;
medelnivå innebär att du kan bygga och granska ett lokalt verktyg; avancerad nivå innebär att du
också kan testa det och förklara dess behörighetsgränser.

**Alla tider är planeringsuppskattningar, inte uppmätta genomförandetider.** Räkna med
20–40 minuter för läsning av ett koncept eller en fallstudie, 45–90 minuter för en vanlig
praktisk lektion och 60–120 minuter för en avancerad integration. Undantag
anges nedan. Tiderna omfattar inte installation av körmiljö, nedladdningar, etablering av molntjänster
eller felsökning. Navigationsindex och alternativa språklösningar
är inte extra tidsatta lektioner.

## Lärväg i fem steg

| Steg | Mål | Du är redo att gå vidare när du kan … |
| --- | --- | --- |
| [1. Förstå](#stage-1-understand) | Förklara protokollet och dess gränser | Skilja mellan värd, klient, server, verktyg, resurs och prompt. |
| [2. Bygg](#stage-2-build) | Köra och granska en lokal server och klient | Anropa ett verktyg, granska dess argument och resultat samt förklara transporten. |
| [3. Säkra](#stage-3-secure) | Skydda åtkomsten innan du delar en integration | Skilja autentisering från auktorisering och avvisa en otillåten åtgärd. |
| [4. Tillämpa](#stage-4-apply) | Testa och använda integrationen i ett verkligt scenario | Visa ett godkänt test, förklara ett fel och motivera driftsättningskontrollerna. |
| [5. Fördjupning](#stage-5-go-further) | Välja en specialisering eller bidra | Slutföra en vald inriktning och dokumentera dess antaganden och begränsningar. |

Varje lektion har en **huvudfas** nedan. Mappnumren är oförändrade:
inlärningsordningen följer inte bara katalogordningen. Stödjande exempel- och lösnings
README-filer hör till samma steg som den överordnade lektionen. Referenserna och
ordlistan kan användas i alla steg.

## Steg 1: Förstå

**Förkunskaper:** Ingen erfarenhet av MCP. **Nivå:** Nybörjare.
Läs i den här ordningen; använd ordlistan som referens i stället för att försöka memorera den.

| Ordning | Lektion | Beräknad tid |
| --- | --- | --- |
| 1 | [00 Introduktion](./00-Introduction/README.md) | 20–40 min |
| 2 | [01 Grundläggande begrepp](./01-CoreConcepts/README.md) | 20–40 min |
| 3 | [Specifikationen 2026-07-28](./01-CoreConcepts/mcp-2026-07-28.md) | 20–40 min |

**Avstämning:** Beskriv hur en värd använder en klient för att anropa en server och ge
ett exempel på vardera en [resurs](./00-Introduction/glossary.md#resource),
[prompt](./00-Introduction/glossary.md#prompt), och ett verktyg. Förklara varför en verktygs
beskrivning inte ger tillstånd att köra verktyget. Fortsätt till Bygg.

## Steg 2: Bygg

**Förkunskaper:** Avstämningen i Förstå och en konfigurerad programmeringsmiljö.
**Nivå:** Nybörjare. Börja med
[konfiguration av miljön](./03-GettingStarted/README.md), följ sedan grundordningen.
LLM-klienten kräver den leverantörskonfiguration som beskrivs i lektionen;
lägg inte in autentiseringsuppgifter i källfiler.

| Ordning | Lektion | Beräknad tid |
| --- | --- | --- |
| 1 | [03.01 Din första server](./03-GettingStarted/01-first-server/README.md) | 45–90 min |
| 2 | [03.02 Klient](./03-GettingStarted/02-client/README.md) | 45–90 min |
| 3 | [03.03 Klient med en LLM](./03-GettingStarted/03-llm-client/README.md) | 45–90 min |
| 4 | [03.04 VS Code-integrering](./03-GettingStarted/04-vscode/README.md) | 45–90 min |
| 5 | [03.05 stdio-transport](./03-GettingStarted/05-stdio-server/README.md) | 45–90 min |
| 6 | [03.06 Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md) | 45–90 min |
| 7 | [03.13 MCP Inspector](./03-GettingStarted/13-mcp-inspector/README.md) | 30–45 min |
| Valfritt | [03.07 Microsoft Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) | 45–90 min |
| Valfritt | [03.12 Konfigurera MCP-värdar](./03-GettingStarted/12-mcp-hosts/README.md) | 45–90 min |
| Valfritt – moln krävs | [03.16 Vad är Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md) (Azure, betalda resurser) | 30–45 min |

För 03.02 är de [kompletta klientexemplen](./03-GettingStarted/02-client/complete_examples.md)
valfritt stödmaterial, inte ytterligare ett tidsatt grundsteg.

De valfria lektionerna är övningar med alternativa värd/verktyg, inte förkunskapskrav
för alla senare lektioner. Följ kraven på redigerare och konto som anges för dem.
Om du inte har ett konto hos en modellleverantör kan du först göra övningarna med lokal server/och klient
samt transporten, och återkomma till LLM-övningen senare.

För Inspector använder du den korrigerade versionen 2.18.0 och väljer det moderna protokollet.
Om registret inte har den versionen länkar
[Inspector-guiden](./03-GettingStarted/13-mcp-inspector/README.md) till ett
CLI-alternativ som byggs från källkod. Ersätt den inte med den berörda versionen 2.17.0.

**Avstämning:** Gör ett miniräknaranrop via klienten, granska resultatet
och förklara [stdio](./00-Introduction/glossary.md#stdio) jämfört med
[Streamable HTTP](./00-Introduction/glossary.md#streamable-http).
Öva gärna de lokala kontrollerna i [03.08 Testning](./03-GettingStarted/08-testing/README.md)
nu; dess huvudfas är Tillämpa. Håll exempel utan autentisering lokala,
och fortsätt sedan till Säkra innan du använder känsliga data eller delar en server.

## Steg 3: Säkra

**Förkunskaper:** Avstämningen i Bygg. **Nivå:** Medelnivå för praktiskt arbete;
säkerhetsöversikten passar nybörjare. Stödjande läsning har
egna nivåer nedan.
Läs översikten innan du lägger till autentiseringsuppgifter i programmet.

| Ordning | Lektion | Beräknad tid |
| --- | --- | --- |
| 1 | [02 Säkerhetsöversikt](./02-Security/README.md) | 20–40 min |
| 2 | [03.11 Enkel autentisering](./03-GettingStarted/11-simple-auth/README.md) | 60–120 min |
| 3 | [05 OAuth-auktorisering](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | 60–120 min |
| 4 | [05 Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md) | 60–120 min |

Entra-övningen kräver/den klientorganisationskonfiguration som beskrivs i dess
README. Läs om utformningen utan att etablera något om du saknar åtkomst.
Grundläggande autentisering eller en fristående
[JWT](./00-Introduction/glossary.md#json-web-token-jwt) demonstration ersätter inte
MCP:s HTTP-auktoriseringsflöde.

Använd dessa kompletterande texter efter behov; alla hör till Säkra. Checklistorna för
företag är valfria referenser, inte förkunskapskrav för en första lokal server.

| Läsning eller övning | Nivå | Beräknad tid |
| --- | --- | --- |
| [Bästa praxis för säkerhet](./02-Security/mcp-security-best-practices.md) | Medelnivå till avancerad | 30 min |
| [Säkerhetskontroller](./02-Security/mcp-security-controls.md) | Avancerad | 40 min |
| [Snabbreferens för bästa praxis](./02-Security/mcp-best-practices.md) | Medelnivå | 30 min |
| [Begrepp inom Azure Content Safety](./02-Security/azure-content-safety.md) | Nybörjare till medelnivå | 20 min |
| [Implementation av Azure Content Safety](./02-Security/azure-content-safety-implementation.md) (designreferens) | Medelnivå | 20 min |
| [Jämförelse av CIMD och äldre DCR](./02-Security/samples/cimd-dcr-auth/README.md) | Avancerad | 60–120 min |

[CIMD](./00-Introduction/glossary.md#client-id-metadata-document-cimd) beskriver
klientmetadata; [DCR](./00-Introduction/glossary.md#dynamic-client-registration-dcr)
är det föråldrade registreringsalternativet.

**Avstämning:** Förklara [autentisering](./00-Introduction/glossary.md#authentication)
jämfört med [auktorisering](./00-Introduction/glossary.md#authorization), identifiera
vilken tjänst en åtkomsttoken är avsedd för och visa hur en
otillåten begäran avvisas i din lokala övning. OAuth- och Entra-lektionerna finns
här trots att de ligger i modul 05. Gå igenom dem igen före
driftsättningslektionen och eventuell Fördjupning-integration som är beroende av identitet.

## Steg 4: Tillämpa

**Förkunskaper:** Avstämningen i Säkra. **Nivå:** Medelnivå.
Gå tillbaka till modul 03 för testning och driftsättning, tillämpa sedan färdigheterna i
modul 04, gå igenom tillförlitlighet i 08 och välj en fallstudie från 09.
Driftsättning kräver plattformsspecifika förkunskaper som anges i lektionen och kan
medföra kostnader; en driftsättningsdesign är inget bevis på att en miljö är redo.

| Ordning | Lektion | Beräknad tid |
| --- | --- | --- |
| 1 | [03.08 Testning](./03-GettingStarted/08-testing/README.md) | 45–90 min |
| 2 | [03.09 Driftsättning](./03-GettingStarted/09-deployment/README.md) | 60–120 min |
| 3 | [04 Praktisk implementation](./04-PracticalImplementation/README.md) | 60–120 min |
| 4 | [04 Sidnumrering](./04-PracticalImplementation/pagination/README.md) | 45–90 min |
| Valfri övning | [04 Cachning](./04-PracticalImplementation/caching/README.md) | 30–45 min |
| 5 | [08 Bästa praxis](./08-BestPractices/README.md) | 20–40 min |
| Valfri övning | [08 Tillförlitlighetssidecars](./08-BestPractices/reliability-sidecars/README.md) | 60–120 min |
| Valfri övning | [08 Verktygsdesign](./08-BestPractices/tool-design/README.md) | 60–90 min |
| 6 | [09 Fallstudieöversikt](./09-CaseStudy/README.md) | 20–40 min |

Välj en fallstudie efter grundövningarna. De här alternativen innebär inte att du
måste driftsätta alla tjänster som nämns:

| Fallstudie | Beräknad tid |
| --- | --- |
| [Resebyråer](./09-CaseStudy/travelagentsample.md) | 20–40 min |
| [Azure DevOps och YouTube](./09-CaseStudy/UpdateADOItemsFromYT.md) | 20–40 min |
| [Dokumentationshämtning, studieplaner och redigerarintegrering](./09-CaseStudy/docs-mcp/README.md) | 45–90 min |
| [Azure API Management](./09-CaseStudy/apimsample.md) | 20–40 min |
| [GitHub MCP Registry](./09-CaseStudy/README.md#7-github-mcp-registry--accelerating-agentic-integration) | 20–40 min |
| [Social publicering](./09-CaseStudy/publora-social-publishing.md) | 20–40 min |

**Kontrollpunkt:** Kör kontrollerna för det valda exemplet, förklara ett förväntat
fel och identifiera dess krav på externa tjänster och behörigheter.
Innan du delar det går du tillbaka till Secure och upprepar Testing efter konfigurations
ändringar. Fortsätt till en Gå vidare-gren; du behöver inte slutföra alla grenar.

## Steg 5: Gå vidare

**Förkunskaper:** Tillämpa kontrollpunkten samt förkunskaperna för grenen nedan.
Välj ämnen som stöder ditt mål i stället för att läsa alla avancerade lektioner
i katalogordning. Indexet över [avancerade ämnen](./05-AdvancedTopics/README.md)
och [exempelindexet](./05-AdvancedTopics/samples/README.md) kopplar samman läsningen med
dess implementationer. OAuth och Entra ingår fortfarande i Secure.

### Utöka din implementation

**Nivå:** Avancerad. Använd din testade lokala server som utgångspunkt.
Ämnen som bygger på en provider kräver de autentiseringsuppgifter och resurser som anges i respektive
lektion. Direktgenerering med en provider är inte den föråldrade MCP Sampling-funktionen.
Välj för övningen med direktgenerering en distribution som stöds och är kompatibel
med Responses API och inställningarna för resoneringsintensitet. Kontrollera lektionens
förkunskaper och kostnader. Lokala tester kräver inget molnkonto.

| Lektion | Ytterligare förkunskaper eller fokus | Beräknad tid |
| --- | --- | --- |
| [03.10 Avancerad serveranvändning](./03-GettingStarted/10-advanced/README.md) | Verktyg, resurser och prompter | 60–120 min |
| [03.14 Fråga en användare eller en modell (flyttad)](./03-GettingStarted/14-sampling/README.md) | Behållen för gamla bokmärken; pekar på 3.18 (fråga en användare) och 5.6 eller 3.3 (fråga en modell) | 5 min |
| [03.15 MCP-appar](./03-GettingStarted/15-mcp-apps/README.md) | Kompatibel värd med stöd för appar | 60–120 min |
| [03.16 Vad är Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md) (valfri – moln krävs) | Azure-prenumeration och ett Foundry-projekt med en toolbox (betalda resurser) | 30–45 min |
| [03.17 Tillståndslösa förfrågningar och explicita handtag](./03-GettingStarted/17-stateless-core/README.md) | Första server-/och klientlektionerna; Python, TypeScript eller C# (Java- och Rust-porteringarna täcker endast grundutbytet); inget molnberoende | 45–60 min |
| [03.18 Användarinmatning över flera rundor](./03-GettingStarted/18-multi-round-trip/README.md) | Tillståndslösa förfrågningar; Python, TypeScript eller C#; icke-känslig lokal inmatning; URL-läge i Python, med en Java-klient med motsvarande URL-läge | 45–60 min |
| [03.19 Prenumerationer och ändringshändelser](./03-GettingStarted/19-subscriptions/README.md) | Tillståndslösa förfrågningar och cachelaborationen; endast Python; inget molnberoende | 30–45 min |
| [03.20 Migrera en November-peer och bevisa vilket protokoll som användes](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Tillståndslösa förfrågningar; Python-laboration, med migreringskort för Python, TypeScript, C#, Java och Rust; inget molnberoende | 60–75 min |
| [05 Azure-integrering](./05-AdvancedTopics/mcp-integration/README.md) | Azure-konfiguration för arbete i en aktiv miljö | 60–120 min |
| [05 Multimodalitet](./05-AdvancedTopics/mcp-multi-modality/README.md) | Stöd från/modellprovidern för valt medium | 60–120 min |
| [05 Bilaga om OAuth-distributionsdesign](./05-AdvancedTopics/mcp-oauth2-demo/apimoauth.md) (valfri) | [Lokal OAuth-lektion](./05-AdvancedTopics/mcp-oauth2-demo/README.md) och [fallstudier](./09-CaseStudy/README.md) | 60–120 min |
| [05 Explicit kontext](./05-AdvancedTopics/mcp-root-contexts/README.md) | Resurs-URI:er och auktorisering | 60–120 min |
| [05 Routning](./05-AdvancedTopics/mcp-routing/README.md) | Hantering av förfrågningar och verktygsscheman | 60–120 min |
| [05 Anropa en modell direkt](./05-AdvancedTopics/mcp-sampling/README.md) | Explicit konfiguration av modellprovider, kostnadsgränser och samtycke | 60–120 min |
| [05 Skalning](./05-AdvancedTopics/mcp-scaling/README.md) | Tillämpa lärdomar om tillförlitlighet och distribution | 60–120 min |
| [05 Säkerhetshärdning](./05-AdvancedTopics/mcp-security/README.md) | Gå igenom Secure först | 60–120 min |
| [05 Exempel med webbsökningsverktyg](./05-AdvancedTopics/web-search-mcp/README.md) | SerpAPI-autentiseringsuppgifter för direktsökning | 60–120 min |
| [05 Strömning i realtid](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Strömbar HTTP och avbrytning | 60–120 min |
| [05 Sökning i realtid](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Sökflöde och resultathantering | 60–120 min |
| [05 Foundry-agentintegrering](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Foundry-konfiguration för aktiv integrering | 60–120 min |
| [05 Kontextteknik](./05-AdvancedTopics/mcp-contextengineering/README.md) | Explicit kontext och verktygsresultat | 60–120 min |
| [05 Anpassade transporter](./05-AdvancedTopics/mcp-transport/README.md) | Standardtransporter och JSON-RPC | 60–120 min |
| [05 Protokollfunktioner](./05-AdvancedTopics/mcp-protocol-features/README.md) | Identifiering, metadata och fel | 60–120 min |
| [05 Adversariellt resonemang med flera agenter](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Agentorkestrering och begränsad verktygsåtkomst | 60–120 min |
| [05.18 Värdbaserad agent med Foundry Toolbox](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) (valfri – moln krävs) | Lektion 03.16; Azure-prenumeration, ett Foundry-projekt med en toolbox och en distribuerad modell (betalda resurser); endast Python eller .NET | 60–90 min |
| [05.19 Betatillägg: Skills, Server Cards och Events](./05-AdvancedTopics/mcp-beta-extensions/README.md) (valbar) | Protokollfunktioner; endast Python; lokal Events-fixtur i poll-läge | 45–60 min |
| [05.20 Tasks-tillägg: returnera en uppgift, inte ett löfte](./05-AdvancedTopics/mcp-tasks/README.md) | Protokollfunktioner; Python eller C#; lokal uppgiftslagring | 60–75 min |
| [05.21 Gateway-policy: auktorisera den förfrågan som en gateway faktiskt vidarebefordrar](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Tillståndslösa förfrågningar och OAuth-grunder; Python eller TypeScript; lokal utfärdare; valfri APIM-policy tillämpas inte | 75–90 min |
| [05.22 Företagsautentisering: vem utfärdade den här tokenen och till vem?](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | OAuth-grunderna och [säkerhetslektionen](./02-Security/README.md); Python eller TypeScript; endast lokala utfärdare, ingen Entra- eller Okta-klientorganisation | 60–90 min |

### Lär av communityn

**Nivå:** Medelnivå. Ta med en konkret fråga eller en liten ändring att diskutera.
Läs 06 och sedan 07. Använd serverguiden som referens, inte som ett godkännande
av alla integrationer som listas.

| Lektion | Beräknad tid |
| --- | --- |
| [06 Bidra till communityn](./06-CommunityContributions/README.md) | 20–40 min |
| [06 Upptäckt är inte detsamma som förtroende](./06-CommunityContributions/discover-vs-trust/README.md) | 45–60 min |
| [07 Lärdomar från tidig användning](./07-LessonsfromEarlyAdoption/README.md) | 20–40 min |
| [07 Microsofts MCP-serverguide](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | 20–40 min |

### Bygg ett komplett arbetsflöde

**Nivå:** Medelnivå. Följ
[förkunskaperna för modul 10](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
för Python, Git, redigeraren och de valda webbläsar-/modellövningarna.
Genomför dessa laborationer i ordning:

| Laboration | Beräknad tid |
| --- | --- |
| [10.1 Utforska modeller och agenter](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | 45–90 min |
| [10.2 Anslut en webbläsaragent](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | 45–90 min |
| [10.3 Bygg en väderserver](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | 45–90 min |
| [10.4 Automatisera ett utvecklingsarbetsflöde](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | 45–90 min |

### Lägg till databashämtning

**Nivå:** Avancerad. Använd
[översikten över databas- och RAG-laborationen](./11-MCPServerHandsOnLabs/README.md)
för att välja övningar offline eller konfigurerat PostgreSQL-/arbete i Azure.
Lär dig [RAG](./00-Introduction/glossary.md#retrieval-augmented-generation-rag)
och [inbäddningar](./00-Introduction/glossary.md#embedding) som applikationskoncept,
inte som extra MCP-primitiver. Följ laborationerna i ordning; tillsammans bygger de en applikation.

| Laboration | Beräknad tid |
| --- | --- |
| [11.00 Introduktion](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | 45–90 min |
| [11.01 Arkitektur](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | 45–90 min |
| [11.02 Säkerhet](./11-MCPServerHandsOnLabs/02-Security/README.md) | 45–90 min |
| [11.03 Konfiguration](./11-MCPServerHandsOnLabs/03-Setup/README.md) | 45–90 min |
| [11.04 Databas](./11-MCPServerHandsOnLabs/04-Database/README.md) | 45–90 min |
| [11.05 MCP-server](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | 45–90 min |
| [11.06 Verktyg](./11-MCPServerHandsOnLabs/06-Tools/README.md) | 45–90 min |
| [11.07 Semantisk sökning](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | 45–90 min |
| [11.08 Testning](./11-MCPServerHandsOnLabs/08-Testing/README.md) | 45–90 min |
| [11.09 VS Code](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | 45–90 min |
| [11.10 Distribution](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | 45–90 min |
| [11.10 Valbar: två verkliga repliker](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | 45–60 min |
| [11.11 Övervakning](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | 45–90 min |
| [11.12 Bästa praxis](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | 45–90 min |

### Utforska en annan värd

**Nivå:** Medelnivå. Använd
[översikten över verktyg](./12-tooling/README.md) och kontrollera värdens stöd för
protokollrevision och behörighetsmodell innan du ansluter en server.

| Lektion | Beräknad tid |
| --- | --- |
| [12.01 MCP i GitHub Copilot-appen](./12-tooling/01-copilot-app/README.md) | 45–90 min |

**Kontrollpunkt:** Förklara vad den valda grenen tillför, återskapa dess lokala
övning där det går och skilj lokala fixturer från beteendet hos
aktiva providrar. Gå tillbaka till Testing och Secure när du ändrar transporter,
autentiseringsuppgifter, dataåtkomst eller sidoeffekter.

## Fortsätt lära

Använd [ordlistan](./00-Introduction/glossary.md) för definitioner,
[den officiella MCP-dokumentationen](https://modelcontextprotocol.io/) för protokollvägledning
och [MCP:s GitHub-organisation](https://github.com/modelcontextprotocol)
för utveckling av SDK:er och specifikationen.

Om du vill bidra med en mindre förbättring följer du
[Bidra till communityn](./06-CommunityContributions/README.md).
Kursplanen innehåller språkspecifika exempel, källkodsbilder och
automatiskt genererade översättningar. Använd den engelska lektionen och dess exempel-
README som utgångspunkt för en ändring i källkoden.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->