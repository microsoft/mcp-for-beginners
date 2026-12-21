# Model Context Protocol (MCP) för nybörjare

![MCP-för-nybörjare](../../translated_images/sv/mcp-beginners.2ce2b317996369ff.webp) 

[![GitHub-bidragsgivare](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![GitHub-ärenden](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![GitHub-pull-förfrågningar](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![Pull-förfrågningar välkomnas](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![MCP-topplista](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![GitHub-bevakare](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![GitHub-förgreningar](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![GitHub-stjärnor](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Den här läroplanen med öppen källkod introducerar grunderna i Model Context Protocol (MCP) genom praktiska exempel på flera språk i .NET (C#), Java, TypeScript, JavaScript, Rust och Python. Den är utformad för utvecklare och fokuserar på praktiska tekniker för att skapa modulära, skalbara och säkra AI-arbetsflöden, från din första begärandebaserade server till upptäckt, auktorisering, testning, distribution, routning och skalning.

## Det här får du lära dig

- Förklara MCP-värdar, klienter, servrar och deras funktioner.
- Förklara hur MCP:s tillståndslösa, begärandebaserade modell fungerar: ingen session behöver konfigureras, servrar beskriver sig själva med `server/discover`, och varje begäran innehåller sina egna metadata.
- Skapa och testa en MCP-server och anslut en klient.
- Tillämpa säkerhetsrutiner i MCP-applikationer.
- Använd MCP i praktiska projekt och utforska avancerade mönster.

## Kom igång snabbt

Du behöver grundläggande programmeringskunskaper, [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/)och [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/), som inkluderar npm.

1. Klona databasen och öppna den i VS Code:

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   Om du vill hämta utan översättningar använder du instruktionerna för sparse-checkout i [Stöd för flera språk](#multi-language-support).
2. Installera och bygg [TypeScript-exemplet på en första server](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. Kör `npm run inspector` enligt beskrivningen i exemplet. Använd den korrigerade Inspector-versionen 2.18.0, välj det moderna protokollet, anslut och anropa `add` med `1` och `2`; resultatet bör vara `3`. [Inspector-guiden](./03-GettingStarted/13-mcp-inspector/README.md) förklarar verktyget och säkerhetsmeddelandet för version 2.17.0.

   Om Inspector-paketet inte är tillgängligt i ditt register följer du [instruktionerna för att bygga från källkod](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)och kör sedan det här kommandot från exempelns katalog. Ersätt `<inspector-cli-path>` med sökvägen till den byggda CLI-filen:

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. Fortsätt med [lektionen om den första servern](./03-GettingStarted/01-first-server/README.md) och [lärresan](#your-learning-journey). Om du vill använda ett annat språk väljer du ett [kalkylatorexempel](#basic-mcp-calculator-samples), till exempel [Python-kalkylatorn](./03-GettingStarted/samples/python/README.md).

## MCP-version

Den här läroplanen riktar sig mot [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28). MCP använder protokollversioner baserade på datum. Se [versionshantering av specifikationen](https://modelcontextprotocol.io/specification/versioning) och [Vad har ändrats i MCP](./01-CoreConcepts/mcp-2026-07-28.md) för mer information.

Version `2026-07-28` tar bort `initialize` handskakningen och `Mcp-Session-Id` protokollsessionen. Du behöver inte öppna en session innan du anropar ett verktyg: varje begäran innehåller protokollversionen och klientens funktioner, och en klient kan först anropa `server/discover` för att ta reda på vad en server stöder. Applikationer kan fortfarande behålla sitt eget tillstånd; MCP kräver bara inte att protokollet förmedlar det. Lektioner som avsiktligt behåller äldre beteenden märker dem som föråldrade.

## Aktuell status

Från och med den 4 december 2026 riktar sig lektionerna och förstapartsexemplen i modulerna 00–12 mot MCP `2026-07-28`. Externa servrar, värdar och leverantörer som nämns i lektionerna kan ha stöd för andra revisioner.

- **Automatiserade kontroller:** Arbetsflödet för [validering av exempel](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([definitionen](../../.github/workflows/samples-ci.yml)) klarade 60 jobb på `main` vid incheckningen `7977ad14`; ett villkorligt jobb hoppades över. Det omfattar Rust, Java, JavaScript och TypeScript, .NET samt Python. Vissa jobb är gemensamma testsviter som täcker flera exempel. Senare ändringar valideras i sina egna pull-förfrågningar.
- **Vad kontrollerna inte bevisar:** De kör offlinebyggen och tester. De kör inte alla kodfragment i lektionerna och testar inte heller live-modell- eller molnleverantörer, inloggningsflöden eller grafiska verktyg. Läs förutsättningarna för varje lektion för steg som kräver egna konton eller resurser.
- **Detaljer och historik:** Ändringsloggen [visar ändringar i läroplanen efter datum. I](./changelog.md) åtgärdsrapporten [dokumenteras verifieringens omfattning och kvarstående brister, och](./REMEDIATION_REPORT.md) granskningsrapporten [utgör den historiska baslinjen från den 2 december.](./AUDIT_REPORT.md) Översättningar
- **Endast de engelska filerna uppdateras manuellt. Översatta kopior genereras och kan släpa efter de senaste ändringarna i de engelska filerna.:** Din lärresa

## Följ stegen i ordning eller använd läroplanstabellen för att välja ett ämne.

Förstå

1. **Börja med:** introduktionen [och](./00-Introduction/README.md) grundkoncepten [Bygg](./01-CoreConcepts/README.md).
2. **Skapa en:** första server [klient](./03-GettingStarted/01-first-server/README.md), [och en](./03-GettingStarted/02-client/README.md). Utforska sedan [LLM-klient](./03-GettingStarted/03-llm-client/README.md). Prova därefter [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md)samt [Inspector](./03-GettingStarted/13-mcp-inspector/README.md). Prova gärna [Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) och andra [MCP-värdar](./03-GettingStarted/12-mcp-hosts/README.md).
3. **Säkra:** Studera [säkerhet](./02-Security/README.md), [enkel autentisering](./03-GettingStarted/11-simple-auth/README.md), [OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md)samt [Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **Tillämpa:** Utforska [testning](./03-GettingStarted/08-testing/README.md), [distribution](./03-GettingStarted/09-deployment/README.md), [praktisk implementering](./04-PracticalImplementation/README.md), [bästa praxis](./08-BestPractices/README.md)samt [fallstudier](./09-CaseStudy/README.md).
5. **Gå vidare:** Välj bland de återstående [avancerade ämnena](./05-AdvancedTopics/README.md), [bidrag från communityn](./06-CommunityContributions/README.md), [lektioner om tidig användning](./07-LessonsfromEarlyAdoption/README.md), [workshoppen](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [databaslabbarna](./11-MCPServerHandsOnLabs/README.md)samt [verktygen](./12-tooling/README.md). Utforska gärna [avancerad användning av servrar](./03-GettingStarted/10-advanced/README.md), [MRTR-elicitering](./05-AdvancedTopics/mcp-protocol-features/README.md)samt [MCP-appar](./03-GettingStarted/15-mcp-apps/README.md).

## Fullständig läroplan

Tiderna är ungefärliga planeringsuppskattningar, inte uppmätta längder, och inkluderar inte konfigurering, nedladdningar eller molnprovisionering. Indexen är till för navigering och inte extra tidsatta lektioner. **Nybörjare** förutsätter ingen erfarenhet av MCP; **medelnivå** förutsätter att du kan bygga ett lokalt verktyg; **avancerad** förutsätter att du kan säkra och testa ett sådant. Varje länkad lektion anger sina egna förkunskaper.

| Modul | Ämne | Beskrivning | Länk | Nivå | Uppskattad tid |
|--------|-------|-------------|------|-------|----------------|
| 00 | Introduktion till MCP | Översikt över Model Context Protocol och dess betydelse i AI-pipelines | [Läs mer](./00-Introduction/README.md) | Nybörjare | 20–40 min |
| 0.1 | MCP-ordlista | Definitioner på enkelt språk av värdar, klienter, servrar, upptäckt, auktorisering och andra centrala begrepp | [Ordlista](./00-Introduction/glossary.md) | Nybörjare | Referens |
| 01 | Förklaring av grundkoncepten | Fördjupning i grundläggande MCP-koncept | [Läs mer](./01-CoreConcepts/README.md) | Nybörjare | 20–40 min |
| 1.1 | Vad har ändrats i MCP (2026-07-28) | Tillståndslöst protokoll, ramverket Extensions och funktionsutfasningar i den aktuella specifikationen | [Guide](./01-CoreConcepts/mcp-2026-07-28.md) | Nybörjare | 20–40 min |
| 02 | Säkerhet i MCP | Säkerhetshot och bästa praxis; checklistor för företag är valfria | [Läs mer](./02-Security/README.md) | Nybörjare | 20–40 min |
| 2.1 | CIMD- och DCR-auktorisering | Jämför rekommenderad CIMD-registrering med den föråldrade DCR-reservlösningen med en skyddad MCP-server | [Exempel](./02-Security/samples/cimd-dcr-auth/README.md) | Avancerad | 60–120 min |
| 03 | Kom igång med MCP | Konfigurering av miljön, grundläggande servrar/klienter och integrering | [Läs mer](./03-GettingStarted/README.md) | Nybörjare | Navigering |
| 3.1 | Första servern | Skapa din första MCP-server | [Guide](./03-GettingStarted/01-first-server/README.md) | Nybörjare | 45–90 min |
| 3.2 | Första klienten | Utveckla en grundläggande MCP-klient | [Guide](./03-GettingStarted/02-client/README.md) | Nybörjare | 45–90 min |
| 3.3 | Klient med LLM | Integrera stora språkmodeller | [Guide](./03-GettingStarted/03-llm-client/README.md) | Nybörjare | 45–90 min |
| 3.4 | VS Code-integrering | Använd MCP-servrar i VS Code | [Guide](./03-GettingStarted/04-vscode/README.md) | Nybörjare | 45–90 min |
| 3.5 | stdio-server | Skapa servrar med stdio-transport | [Guide](./03-GettingStarted/05-stdio-server/README.md) | Nybörjare | 45–90 min |
| 3.6 | HTTP-strömning | Implementera HTTP-strömning i MCP | [Guide](./03-GettingStarted/06-http-streaming/README.md) | Nybörjare | 45–90 min |
| 3.7 | Microsoft Foundry Toolkit | Använd Microsoft Foundry Toolkit med MCP | [Guide](./03-GettingStarted/07-aitk/README.md) | Nybörjare | 45–90 min |
| 3.8 | Testning | Testa din MCP-serverimplementering | [Guide](./03-GettingStarted/08-testing/README.md) | Medelnivå | 45–90 min |
| 3.9 | Distribution | Distribuera MCP-servrar till produktion | [Guide](./03-GettingStarted/09-deployment/README.md) | Medelnivå | 60–120 min |
| 3.10 | Avancerad användning av servrar | Använd avancerade servrar för avancerade funktioner och förbättrad arkitektur | [Guide](./03-GettingStarted/10-advanced/README.md) | Avancerad | 60–120 min |
| 3.11 | Enkel autentisering | Ett kapitel som visar autentisering från grunden och RBAC | [Guide](./03-GettingStarted/11-simple-auth/README.md) | Medelnivå | 60–120 min |
| 3.12 | MCP-värdar | Konfigurera Claude Desktop, Cursor, Cline och andra MCP-värdar | [Guide](./03-GettingStarted/12-mcp-hosts/README.md) | Nybörjare | 45–90 min |
| 3.13 | MCP Inspector | Felsök och testa MCP-servrar med verktyget Inspector | [Guide](./03-GettingStarted/13-mcp-inspector/README.md) | Nybörjare | 30–45 min |
| 3.14 | Fråga en användare eller en modell (flyttad) | Behållen för gamla bokmärken: fråga en användare i 3.18, fråga en modell i 5.6 eller 3.3 | [Vart går du nu?](./03-GettingStarted/14-sampling/README.md) | Referens | 5 min |
| 3.15 | MCP-appar | Skapa MCP-appar | [Guide](./03-GettingStarted/15-mcp-apps/README.md) | Avancerad | 60–120 min |
| 3.16 | Vad är Foundry Toolbox? | **Valfritt – moln krävs.** Visa verktygen i en Microsoft Foundry-verktygslåda med MCP Inspector och Python; Azure krävs (betalda resurser) | [Guide](./03-GettingStarted/16-foundry-toolbox/README.md) | Medelnivå | 30–45 min |
| 3.17 | Tillståndslösa förfrågningar och explicita handtag | Upptäckt, metadata, anroparbundna korgar och två repliker bakom round-robin-routing; Python, TypeScript, C#, samt portar av kärnutbytet för Java och Rust | [Guide](./03-GettingStarted/17-stateless-core/README.md) | Medel | 45–60 min |
| 3.18 | Användarinmatning över flera turer | Elicitering, uttryckligt samtycke, skyddat fortsättningstillstånd och säkra återförsök; URL-läget frågar i webbläsaren utan att exponera autentiseringsuppgifter; Python, TypeScript, C#, samt en Java-klient med URL-läge | [Guide](./03-GettingStarted/18-multi-round-trip/README.md) | Medel | 45–60 min |
| 3.19 | Prenumerationer och ändringshändelser | Lyssna efter ändringar, bekräfta, filtrera, lyssna igen efter ett avbrutet dataflöde och deduplicera återförsök med en operationsnyckel; Python | [Guide](./03-GettingStarted/19-subscriptions/README.md) | Medel | 30–45 min |
| 3.20 | Migrera en novembermotpart | Undersök gamla och nya motparter, fall tillbaka endast när det är tillåtet och aldrig vid ett auktoriseringsfel, och bevisa vilken revision som kördes med en nätverksspårning; Python-labb med migrationskort för Python, TypeScript, C#, Java och Rust | [Guide](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Avancerad | 60–75 min |
| 04 | Praktisk implementering | SDK:er, felsökning, testning och återanvändbara promptmallar | [Läs mer](./04-PracticalImplementation/README.md) | Medel | 60–120 min |
| 4.1 | Paginering | Hantera stora resultatmängder med markörbaserad paginering | [Guide](./04-PracticalImplementation/pagination/README.md) | Medel | 45–90 min |
| 4.2 | Cachning | Cacha en katalog utan att dela en hyresgästs data: `ttlMs`, `cacheScope`, privata cachar per auktoriseringskontext och ogiltigförklaring vid ändringar | [Guide](./04-PracticalImplementation/caching/README.md) | Medel | 30–45 min |
| 05 | Avancerade ämnen inom MCP | Multimodal AI, skalning och företagsanvändning | [Läs mer](./05-AdvancedTopics/README.md) | Avancerad | Navigering |
| 5.1 | Azure-integrering | MCP-integrering med Azure | [Guide](./05-AdvancedTopics/mcp-integration/README.md) | Avancerad | 60–120 min |
| 5.2 | Multimodalitet | Arbeta med flera modaliteter | [Guide](./05-AdvancedTopics/mcp-multi-modality/README.md) | Avancerad | 60–120 min |
| 5.3 | OAuth2-demonstration | Implementera OAuth2-autentisering | [Guide](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | Medel | 60–120 min |
| 5.4 | Explicit kontext | Använd argument, resurs-URI:er och serverutfärdade handtag; äldre Roots är föråldrat i MCP `2026-07-28` | [Guide](./05-AdvancedTopics/mcp-root-contexts/README.md) | Avancerad | 60–120 min |
| 5.5 | Routing | MCP-routingstrategier | [Guide](./05-AdvancedTopics/mcp-routing/README.md) | Avancerad | 60–120 min |
| 5.6 | Anropa en modell direkt | Generera direkt med en modellleverantör, med kostnadsgränser och separat samtycke; äldre Sampling är föråldrat i MCP `2026-07-28` | [Guide](./05-AdvancedTopics/mcp-sampling/README.md) | Avancerad | 60–120 min |
| 5.7 | Skalning | Skala MCP-implementationer | [Guide](./05-AdvancedTopics/mcp-scaling/README.md) | Avancerad | 60–120 min |
| 5.8 | Säkerhet | Avancerade säkerhetsöverväganden | [Guide](./05-AdvancedTopics/mcp-security/README.md) | Avancerad | 60–120 min |
| 5.9 | Webbsökning | Implementera webbsökningsfunktioner | [Guide](./05-AdvancedTopics/web-search-mcp/README.md) | Avancerad | 60–120 min |
| 5.10 | Strömning i realtid | Bygg funktioner för strömning i realtid | [Guide](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Avancerad | 60–120 min |
| 5.11 | Sökning i realtid | Implementera sökning i realtid | [Guide](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Avancerad | 60–120 min |
| 5.12 | Entra ID-autentisering | Autentisering med Microsoft Entra ID | [Guide](./05-AdvancedTopics/mcp-security-entra/README.md) | Medel | 60–120 min |
| 5.13 | Foundry-integrering | Integrera med Microsoft Foundry | [Guide](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Avancerad | 60–120 min |
| 5.14 | Kontextteknik | Tekniker för effektiv kontextteknik | [Guide](./05-AdvancedTopics/mcp-contextengineering/README.md) | Avancerad | 60–120 min |
| 5.15 | Anpassad MCP-transport | Implementeringar av anpassad transport | [Guide](./05-AdvancedTopics/mcp-transport/README.md) | Avancerad | 60–120 min |
| 5.16 | Protokollfunktioner | Förloppsaviseringar, avbrytning, resursmallar | [Guide](./05-AdvancedTopics/mcp-protocol-features/README.md) | Avancerad | 60–120 min |
| 5.17 | Adversariellt resonemang mellan flera agenter | Två agenter argumenterar för motsatta ståndpunkter med delade MCP-verktyg och utvärderas av en domaragent | [Guide](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Avancerad | 60–120 min |
| 5.18 | Värdbaserad agent med Foundry Toolbox | **Valfritt – moln krävs.** Värdbaserad agent i Python eller .NET som använder en Foundry-verktygslåda, med en godkännandekontroll på anropssidan, versionslåsning och verktygssökning; kräver Azure (betalda resurser) | [Guide](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Avancerad | 60–90 min |
| 5.19 | Betatillägg | **Valbar.** Jämför Skills, Server Cards och Events utifrån livscykelstadium; kör en lokal Events-fixtur i pollningsläge | [Guide](./05-AdvancedTopics/mcp-beta-extensions/README.md) | Avancerad | 45–60 min |
| 5.20 | Tasks-tillägg | Returnera en uppgift, inte ett löfte: välj att delta, polla, ange indata, avbryt och återuppta efter en omstart (Betatillägg); Python, C# | [Guide](./05-AdvancedTopics/mcp-tasks/README.md) | Avancerad | 60–75 min |
| 5.21 | Gateway-princip | Auktorisera den förfrågan som en gateway faktiskt vidarebefordrar: kontrollera routning och `Mcp-Param-*` rubriker mot brödtexten, auktorisera utifrån token, utöka behörighetsomfång, vidarebefordra W3C-spårningskontext och försök säkert igen efter förlorade skrivningar; Python, TypeScript; valfri APIM-princip | [Guide](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Avancerad | 75–90 min |
| 5.22 | Företagsautentisering (valbar) | Vem utfärdade den här token, och för vem? Jämför användardelegering, klientautentiseringsuppgifter (M2M) och utbytet Enterprise-Managed Authorization ID-JAG utifrån utfärdare och målgrupp, endast med lokala utfärdare; Python, TypeScript | [Guide](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Avancerad | 60–90 min |
| 06 | Bidrag från communityn | Så bidrar du till MCP-ekosystemet | [Guide](./06-CommunityContributions/README.md) | Medel | 20–40 min |
| 6.1 | Upptäckt är inte samma sak som tillit | Validera en registerpost, lås verktygsdefinitioner till specifika versioner och håll upptäckt åtskild från behörigheter | [Guide](./06-CommunityContributions/discover-vs-trust/README.md) | Medel | 45–60 min |
| 07 | Insikter från tidig användning | Verkliga implementeringsberättelser | [Guide](./07-LessonsfromEarlyAdoption/README.md) | Medel | 20–40 min |
| 7.1 | Microsoft MCP-servrar | Utforska exempel på Microsoft MCP-servrar | [Guide](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | Medel | 20–40 min |
| 08 | Bästa praxis för MCP | Prestanda, feltolerans och motståndskraft | [Guide](./08-BestPractices/README.md) | Medel | 20–40 min |
| 8.1 | Tillförlitlighets-sidecars | Utforska mönster för tillförlitlighet | [Guide](./08-BestPractices/reliability-sidecars/README.md) | Medel | 60–120 min |
| 8.2 | Verktygsdesign | Utforma verktyg som en modell kan välja och en klient kan lita på: strukturerade resultat, schemagränser och låsta definitioner | [Guide](./08-BestPractices/tool-design/README.md) | Medel | 60–90 min |
| 09 | Fallstudier av MCP | Praktiska implementeringsexempel | [Guide](./09-CaseStudy/README.md) | Medel | 20–40 min |
| 9.1 | Fallstudie om dokumentations-MCP | Utforska ett scenario med en dokumentationsserver | [Guide](./09-CaseStudy/docs-mcp/README.md) | Medel | 45–90 min |
| 10 | Praktisk workshop | Bygg en MCP-server med Microsoft Foundry Toolkit | [Workshop](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | Medel | Navigering |
| 10.1 | Modeller och agenter | Utforska modeller och agenter | [Labb 1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | Medel | 45–90 min |
| 10.2 | Webbläsaragent | Anslut en webbläsaragent | [Labb 2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | Medel | 45–90 min |
| 10.3 | Väderserver | Bygg en väderserver | [Labb 3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | Medel | 45–90 min |
| 10.4 | Utvecklingsflöde | Automatisera ett Git- och redigerarflöde | [Labb 4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | Medel | 45–90 min |
| 11 | MCP-serverintegrering med databas | Omfattande praktisk utbildningsväg med 13 labbar för PostgreSQL-integrering | [Labbar](./11-MCPServerHandsOnLabs/README.md) | Avancerad | Navigering |
| 11.1 | Introduktion | Översikt över MCP med databasintegrering och ett användningsfall inom detaljhandelsanalys | [Labb 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | Avancerad | 45–90 min vardera |
| 11.2 | Kärnarkitektur | Förstå MCP-serverarkitektur, databaslager och säkerhetsmönster | [Labb 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | Avancerad | 45–90 min vardera |
| 11.3 | Säkerhet och multitenancy | Row Level Security, autentisering och dataåtkomst för flera hyresgäster | [Labb 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | Avancerad | 45–90 min vardera |
| 11.4 | Miljökonfiguration | Konfigurera utvecklingsmiljö, Docker och Azure-resurser | [Labb 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | Avancerad | 45–90 min vardera |
| 11.5 | Databasdesign | PostgreSQL-konfiguration, utformning av detalhandelsschema och exempeldata | [Labb 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | Avancerad | 45–90 min vardera |
| 11.6 | Implementering av MCP-server | Bygg en server med databasintegrering | [Labb 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | Avancerad | 45–90 min vardera |
| 11.7 | Verktygsutveckling | Skapa verktyg för databasfrågor och introspektion av schema | [Labb 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | Avancerad | 45–90 min vardera |
| 11.8 | Semantisk sökning | Implementera vektorinbäddningar med Azure OpenAI och pgvector | [Labb 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | Avancerad | 45–90 min vardera |
| 11.9 | Testning och felsökning | Teststrategier, felsökningsverktyg och valideringsmetoder | [Labb 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | Avancerad | 45–90 min vardera |
| 11.10 | VS Code-integrering | Konfigurera VS Code MCP-integrering och användning av AI Chat | [Labb 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | Avancerad | 45–90 min vardera |
| 11.11 | Distributionsstrategier | Docker-distribution, Azure Container Apps och överväganden kring skalning | [Labb 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | Avancerad | 45–90 min vardera |
| 11.11a | Två verkliga repliker | **Valbar.** Kör samma anrop på två replikprocesser med ett gemensamt lager, starta om den ena, försök igen säkert och korrelera spårningar; valfri Azure-mall med kostnadsgräns | [Guide](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | Avancerad | 45–60 min |
| 11.12 | Övervakning | Application Insights, loggning och prestandaövervakning | [Labb 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | Avancerad | 45–90 min vardera |
| 11.13 | Bästa praxis | Prestandaoptimering, säkerhetshärdning och tips för produktion | [Labb 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | Avancerad | 45–90 min vardera |
| 12 | Verktyg | Anslut MCP-servrar till värdapplikationer | [Guide](./12-tooling/README.md) | Medel | 20–40 min |
| 12.1 | Copilot-appen | Använd MCP-servrar i Copilot-appen | [Guide](./12-tooling/01-copilot-app/README.md) | Medel | 45–90 min |

## Exempelkodprojekt

Välj ett kalkylatorexempel att börja med och utforska sedan de praktiska implementationerna.

### Grundläggande MCP-kalkylatorexempel

| Språk | Beskrivning | Länk |
|----------|-------------|------|
| C# | Exempel på MCP-server | [Visa kod](./03-GettingStarted/samples/csharp/README.md) |
| Java | MCP-kalkylator | [Visa kod](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | MCP-demo | [Visa kod](./03-GettingStarted/samples/javascript/README.md) |
| Python | MCP-server | [Visa kod](./03-GettingStarted/samples/python/README.md) |
| TypeScript | MCP-exempel | [Visa kod](./03-GettingStarted/samples/typescript/README.md) |
| Rust | MCP-exempel | [Visa kod](./03-GettingStarted/samples/rust/README.md) |

### Avancerade MCP-implementationer

| Språk | Beskrivning | Länk |
|----------|-------------|------|
| C# | Avancerat exempel | [Visa kod](./04-PracticalImplementation/samples/csharp/README.md) |
| Java med Spring | Exempel på containerapp | [Visa kod](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | Avancerat exempel | [Visa kod](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | Komplex implementation | [Visa kod](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | Containerexempel | [Visa kod](./04-PracticalImplementation/samples/typescript/README.md) |

## Viktiga bakgrundskunskaper

MCP är ett protokoll: en gemensam uppsättning regler för att utbyta information. En MCP- **värd** är ett program som hanterar interaktioner med en modell och skapar en MCP- **klient** för varje MCP- **server** som den ansluter till. Varje klient kommunicerar med exakt en server. Servrar exponerar funktioner som verktyg, resurser och promptar. Själva modellen är inte MCP-klienten.

## Hjälp och resurser

- Använd [studiehandledningen](./study_guide.md) för en visuell översikt och förslag på inlärningsvägar, [ordlistan](./00-Introduction/glossary.md) för okända termer och [ändringsloggen](./changelog.md) för uppdateringar av kursinnehållet.
- Gå med i [Microsoft Foundry Discord](https://discord.gg/nTYy5BXMWG) för att diskutera MCP, eller besök [Microsoft Foundry Developer Forum](https://aka.ms/foundry/forum) för produktfeedback och felrapporter.
- Utforska [MCP-dokumentationen](https://modelcontextprotocol.io/) och [MCP-communityn](https://modelcontextprotocol.io/community/communication).

### Stöd för flera språk

#### Översättningar som underhålls med [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabiska](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgariska](../bg/README.md) | [Burmesiska (Myanmar)](../my/README.md) | [Kinesiska (Förenklad)](../zh-CN/README.md) | [Kinesiska (Traditionell, Hongkong)](../zh-HK/README.md) | [Kinesiska (Traditionell, Macao)](../zh-MO/README.md) | [Kinesiska (Traditionell, Taiwan)](../zh-TW/README.md) | [Kroatiska](../hr/README.md) | [Tjeckiska](../cs/README.md) | [Danska](../da/README.md) | [Nederländska](../nl/README.md) | [Estniska](../et/README.md) | [Finska](../fi/README.md) | [Franska](../fr/README.md) | [Tyska](../de/README.md) | [Grekiska](../el/README.md) | [Hebreiska](../he/README.md) | [Hindi](../hi/README.md) | [Ungerska](../hu/README.md) | [Indonesiska](../id/README.md) | [Italienska](../it/README.md) | [Japanska](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Koreanska](../ko/README.md) | [Litauiska](../lt/README.md) | [Malajiska](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigeriansk pidgin](../pcm/README.md) | [Norska](../no/README.md) | [Persiska (Farsi)](../fa/README.md) | [Polska](../pl/README.md) | [Portugisiska (Brasilien)](../pt-BR/README.md) | [Portugisiska (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Rumänska](../ro/README.md) | [Ryska](../ru/README.md) | [Serbiska (Kyrilliska)](../sr/README.md) | [Slovakiska](../sk/README.md) | [Slovenska](../sl/README.md) | [Spanska](../es/README.md) | [Swahili](../sw/README.md) | [Svenska](./README.md) | [Tagalog (Filippinska)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thailändska](../th/README.md) | [Turkiska](../tr/README.md) | [Ukrainska](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamesiska](../vi/README.md)

> **Föredrar du att klona lokalt??**
>
> Det här arkivet innehåller översättningar till över 50 språk, vilket ökar nedladdningsstorleken avsevärt. Om du vill klona utan översättningar använder du sparse checkout:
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
> Då får du allt du behöver för att slutföra kursen, med en mycket snabbare nedladdning.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 Bidra till lärandegemenskapen

Den här kursplanen blir bättre tack vare bidrag från elever som du! Oavsett om du rättar ett stavfel, föreslår en tydligare förklaring eller lägger till ett nytt exempel hjälper dina bidrag andra nybörjare att lyckas.

Tack till Microsoft Valued Professional [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) för att ha bidragit med kodexempel.

Bidragsprocessen är utformad för att vara välkomnande och stödjande. De flesta bidrag kräver ett Contributor License Agreement (CLA), men de automatiserade verktygen vägleder dig smidigt genom processen.

## 📜 Lärande med öppen källkod

Hela den här kursplanen är tillgänglig under MIT- [LICENSEN](../../LICENSE), vilket innebär att du fritt kan använda, ändra och dela den. Detta stöder vårt uppdrag att göra MCP-kunskap tillgänglig för utvecklare överallt.
## 🤝 Riktlinjer för bidrag

Det här projektet välkomnar bidrag och förslag. De flesta bidrag kräver att du godkänner ett
Contributor License Agreement (CLA) där du intygar att du har rätt att ge oss, och faktiskt ger oss,
rättigheterna att använda ditt bidrag. Mer information finns på <https://cla.opensource.microsoft.com>.

När du skickar in en pull-förfrågan avgör en CLA-bot automatiskt om du behöver tillhandahålla
en CLA och märker upp pull-förfrågan på lämpligt sätt (till exempel med en statuskontroll eller kommentar). Följ bara instruktionerna
som boten ger. Du behöver bara göra detta en gång för alla arkiv som använder vår CLA.

Det här projektet har antagit [Microsofts uppförandekod för öppen källkod](https://opensource.microsoft.com/codeofconduct/).
Mer information finns i [vanliga frågor om uppförandekoden](https://opensource.microsoft.com/codeofconduct/faq/) eller
kontakta [opencode@microsoft.com](mailto:opencode@microsoft.com) om du har ytterligare frågor eller kommentarer.

---

*Redo att påbörja din MCP-resa? Börja med [Modul 00 – Introduktion till MCP](./00-Introduction/README.md) och ta dina första steg in i utvecklingen med Model Context Protocol!*



## 🎒 Andra kurser
Vårt team tar fram andra kurser! Ta en titt:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j för nybörjare](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js för nybörjare](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain för nybörjare](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agenter
[![AZD för nybörjare](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI för nybörjare](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP för nybörjare](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI-agenter för nybörjare](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Generativ AI-serien
[![Generativ AI för nybörjare](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generativ AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generativ AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generativ AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Grundläggande lärande
[![Maskininlärning för nybörjare](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Datavetenskap för nybörjare](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI för nybörjare](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Cybersäkerhet för nybörjare](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Webbutveckling för nybörjare](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![Sakernas internet för nybörjare](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![XR-utveckling för nybörjare](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot-serien
[![Copilot för AI-parprogrammering](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot för C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot-äventyr](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->