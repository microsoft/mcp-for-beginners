# Model Context Protocol (MCP) for begyndere

![MCP for begyndere](../../translated_images/da/mcp-beginners.2ce2b317996369ff.webp) 

[![GitHub-bidragydere](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![GitHub-issues](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![GitHub-pullanmodninger](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![Bidrag til PR'er er velkomne](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![MCP Toplist](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![GitHub-følgere](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![GitHub-forks](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![GitHub-stjerner](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Dette open source-pensum introducerer det grundlæggende i Model Context Protocol (MCP) gennem eksempler fra den virkelige verden på tværs af sprog i .NET (C#), Java, TypeScript, JavaScript, Rust og Python. Det er udviklet til udviklere og fokuserer på praktiske teknikker til at bygge modulære, skalerbare og sikre AI-arbejdsgange – fra din første requestbaserede server til discovery, autorisation, test, udrulning, routing og skalering.

## Det lærer du

- Forklare MCP-værter, -klienter, -servere og deres funktioner.
- Forklare, hvordan MCP's tilstandsløse, requestbaserede model fungerer: Der er ingen session, der skal oprettes, servere beskriver sig selv med `server/discover`, og hver request indeholder sine egne metadata.
- Bygge og teste en MCP-server og tilslutte en klient.
- Anvende sikkerhedspraksis i MCP-applikationer.
- Bruge MCP i praktiske projekter og udforske avancerede mønstre.

## Kom hurtigt i gang

Du skal have grundlæggende programmeringskendskab, [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/), og [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/), som inkluderer npm.

1. Klon repository'et, og åbn det i VS Code:

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   Hvis du vil hente det uden oversættelser, skal du følge instruktionerne om sparse-checkout i [Flersproget understøttelse](#multi-language-support).
2. Installer og byg [TypeScript-eksemplet på en første server](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. Kør `npm run inspector` som beskrevet i eksemplet. Brug den rettede udgave af Inspector 2.18.0, vælg den moderne protokol, opret forbindelse, og kald `add` med `1` og `2`; resultatet bør være `3`. [Inspector-guiden](./03-GettingStarted/13-mcp-inspector/README.md) forklarer værktøjet og sikkerhedsmeddelelsen for 2.17.0.

   Hvis Inspector-pakken ikke er tilgængelig fra dit registreringssted, skal du følge [instruktionerne til at bygge fra kildekoden](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md), og derefter køre denne kommando fra eksempelmappen og erstatte `<inspector-cli-path>` med stien til den byggede CLI:

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. Fortsæt med [lektionen om den første server](./03-GettingStarted/01-first-server/README.md) og [læringsforløbet](#your-learning-journey). Hvis du vil bruge et andet sprog, skal du vælge et [regnearkseksempel](#basic-mcp-calculator-samples), f.eks. [Python-regnearket](./03-GettingStarted/samples/python/README.md).

## MCP-version

Dette pensum er baseret på [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28). MCP bruger protokolversioner baseret på datoer; se [versionsstyring af specifikationen](https://modelcontextprotocol.io/specification/versioning) og [Hvad er ændret i MCP](./01-CoreConcepts/mcp-2026-07-28.md) for at få flere oplysninger.

Version `2026-07-28` fjerner `initialize` håndtrykket og `Mcp-Session-Id` protokolsessionen. Du behøver ikke åbne en session, før du kalder et værktøj: Hver request indeholder protokolversionen og klientens funktioner, og en klient kan først kalde `server/discover` for at finde ud af, hvad en server understøtter. Applikationer kan stadig bevare deres egen tilstand; MCP kræver blot ikke, at protokollen bærer den. Lektioner, der bevidst bevarer ældre adfærd, er markeret som ældre.

## Aktuel status

Pr. 4. december 2026 er lektionerne og førstepartseksemplerne i modul 00-12 målrettet MCP `2026-07-28`. Eksterne servere, værter og udbydere, som omtales i lektionerne, kan understøtte andre revisioner.

- **Automatiserede kontroller:** Definitionen af [arbejdsgangen til validering af eksempler](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([bestået](../../.github/workflows/samples-ci.yml)) 60 jobs på `main` ved commit `7977ad14`; ét betinget job blev sprunget over. Den omfatter Rust, Java, JavaScript og TypeScript, .NET og Python. Nogle jobs er fælles testsuiter, der dækker flere eksempler. Senere ændringer valideres i deres egne pullanmodninger.
- **Hvad kontrollerne ikke beviser:** De kører offlinebygninger og tests. De kører ikke alle kodestykker i lektionerne, og de afprøver ikke live-model- eller cloududbydere, logonforløb eller grafiske værktøjer. Se forudsætningerne for hver lektion for trin, der kræver dine egne konti eller ressourcer.
- **Detaljer og historik:** Ændringsloggen [viser ændringer i pensummet efter dato. Rapporten om](./changelog.md) afhjælpning [dokumenterer verifikationsomfang og resterende mangler, og](./REMEDIATION_REPORT.md) revisionsrapporten [er den historiske basislinje fra 2. december.](./AUDIT_REPORT.md) Oversættelser
- **Kun de engelske filer opdateres manuelt. Oversatte kopier genereres og kan være forsinket i forhold til de seneste ændringer på engelsk.:** Dit læringsforløb

## Følg disse trin i rækkefølge, eller brug pensumoversigten til at vælge et emne.

Forstå

1. **Begynd med:** introduktionen [og](./00-Introduction/README.md) de grundlæggende begreber [Byg](./01-CoreConcepts/README.md).
2. **Opret en:** første server [klient](./03-GettingStarted/01-first-server/README.md), [, og](./03-GettingStarted/02-client/README.md)LLM-klient [. Udforsk derefter](./03-GettingStarted/03-llm-client/README.md)VS Code [stdio](./03-GettingStarted/04-vscode/README.md), [Streamable HTTP](./03-GettingStarted/05-stdio-server/README.md), [, og](./03-GettingStarted/06-http-streaming/README.md)Inspector [. Prøv eventuelt](./03-GettingStarted/13-mcp-inspector/README.md)Foundry Toolkit [og andre](./03-GettingStarted/07-aitk/README.md) MCP-værter [Sikr](./03-GettingStarted/12-mcp-hosts/README.md).
3. **Undersøg:** sikkerhed [enkel autentificering](./02-Security/README.md), [OAuth](./03-GettingStarted/11-simple-auth/README.md), [, og](./05-AdvancedTopics/mcp-oauth2-demo/README.md)Microsoft Entra ID [Anvend](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **Udforsk:** test [udrulning](./03-GettingStarted/08-testing/README.md), [praktisk implementering](./03-GettingStarted/09-deployment/README.md), [bedste praksis](./04-PracticalImplementation/README.md), [, og](./08-BestPractices/README.md)caseundersøgelser [Gå videre](./09-CaseStudy/README.md).
5. **Vælg blandt de øvrige:** avancerede emner [fællesskabsbidrag](./05-AdvancedTopics/README.md), [lektioner om tidlig indførelse](./06-CommunityContributions/README.md), [workshop](./07-LessonsfromEarlyAdoption/README.md), [databaseøvelser](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [, og](./11-MCPServerHandsOnLabs/README.md)værktøjer [. Udforsk eventuelt](./12-tooling/README.md)avanceret brug af servere [MRTR-elicitering](./03-GettingStarted/10-advanced/README.md), [, og](./05-AdvancedTopics/mcp-protocol-features/README.md)MCP Apps [Komplet pensum](./03-GettingStarted/15-mcp-apps/README.md).

## Tidsangivelserne er omtrentlige planlægningsestimater, ikke målte varigheder, og omfatter ikke opsætning, downloads eller klargøring af cloudressourcer. Indeksene er til navigation og er ikke ekstra tidsbestemte lektioner.

Nybegynder **forudsætter ingen erfaring med MCP;** øvet **forudsætter, at du kan bygge et lokalt værktøj;** avanceret **forudsætter, at du kan sikre og teste et sådant. Hver linket lektion angiver sine egne forudsætninger.** Modul

| Emne | Beskrivelse | Link | Niveau | Anslået tid | Introduktion til MCP |
|--------|-------|-------------|------|-------|----------------|
| 00 | Oversigt over Model Context Protocol og dets betydning for AI-pipelines | Læs mere | [Nybegynder](./00-Introduction/README.md) | 20–40 min. | MCP-ordliste |
| 0.1 | Forklaringer i almindeligt sprog af værter, klienter, servere, discovery, autorisation og andre grundlæggende begreber | Ordliste | [Nybegynder](./00-Introduction/glossary.md) | Reference | Forklaring af grundbegreber |
| 01 | Dybere udforskning af grundlæggende MCP-begreber | Læs mere | [Nybegynder](./01-CoreConcepts/README.md) | 20–40 min. | Hvad er ændret i MCP |
| 1.1 | Tilstandsløs protokol, Extensions-framework og udfasning af funktioner i den aktuelle specifikation (2026-07-28) | Vejledning | [Nybegynder](./01-CoreConcepts/mcp-2026-07-28.md) | 20–40 min. | Sikkerhed i MCP |
| 02 | Sikkerhedstrusler og bedste praksis; tjeklister til virksomheder er valgfrie | Læs mere | [Nybegynder](./02-Security/README.md) | 20–40 min. | CIMD- og DCR-autorisation |
| 2.1 | Sammenlign foretrukken CIMD-registrering med forældet DCR-reservefunktion ved hjælp af en beskyttet MCP-server | Eksempel | [Avanceret](./02-Security/samples/cimd-dcr-auth/README.md) | 60–120 min. | Kom godt i gang med MCP |
| 03 | Opsætning af miljø, grundlæggende servere | klienter, integration/Læs mere | [Nybegynder](./03-GettingStarted/README.md) | Navigation | Første server |
| 3.1 | Opret din første MCP-server | Vejledning | [Nybegynder](./03-GettingStarted/01-first-server/README.md) | 45–90 min. | Første klient |
| 3.2 | Udvikl en grundlæggende MCP-klient | Vejledning | [Nybegynder](./03-GettingStarted/02-client/README.md) | 45–90 min. | Klient med LLM |
| 3.3 | Integrer store sprogmodeller | Vejledning | [Nybegynder](./03-GettingStarted/03-llm-client/README.md) | 45–90 min. | VS Code-integration |
| 3.4 | Brug MCP-servere i VS Code | Vejledning | [Nybegynder](./03-GettingStarted/04-vscode/README.md) | 45–90 min. | stdio-server |
| 3.5 | Opret servere med stdio-transport | Vejledning | [Nybegynder](./03-GettingStarted/05-stdio-server/README.md) | 45–90 min. | HTTP-streaming |
| 3.6 | Implementer HTTP-streaming i MCP | Vejledning | [Nybegynder](./03-GettingStarted/06-http-streaming/README.md) | 45–90 min. | Microsoft Foundry Toolkit |
| 3.7 | Brug Microsoft Foundry Toolkit med MCP | Vejledning | [Nybegynder](./03-GettingStarted/07-aitk/README.md) | 45–90 min. | Test |
| 3.8 | Test din MCP-serverimplementering | Vejledning | [Øvet](./03-GettingStarted/08-testing/README.md) | 45–90 min. | Udrulning |
| 3.9 | Udrul MCP-servere til produktion | Vejledning | [Øvet](./03-GettingStarted/09-deployment/README.md) | 60–120 min. | Avanceret brug af servere |
| 3.10 | Brug avancerede servere til avancerede funktioner og en forbedret arkitektur | Vejledning | [Avanceret](./03-GettingStarted/10-advanced/README.md) | 60–120 min. | Enkel autentificering |
| 3.11 | Et kapitel, der viser dig autentificering fra begyndelsen og RBAC | Vejledning | [Øvet](./03-GettingStarted/11-simple-auth/README.md) | 60–120 min. | MCP-værter |
| 3.12 | Konfigurer Claude Desktop, Cursor, Cline og andre MCP-værter | Vejledning | [Nybegynder](./03-GettingStarted/12-mcp-hosts/README.md) | 45–90 min. | MCP Inspector |
| 3.13 | Fejlfind og test MCP-servere med værktøjet Inspector | Vejledning | [Nybegynder](./03-GettingStarted/13-mcp-inspector/README.md) | 30–45 min. | Spørg en bruger eller en model |
| 3.14 | flyttet (Beholdt til gamle bogmærker: spørg en bruger i 3.18, spørg en model i 5.6 eller 3.3) | Hvor skal du gå hen nu | [Reference](./03-GettingStarted/14-sampling/README.md) | 5 min. | MCP Apps |
| 3.15 | Byg MCP Apps | Vejledning | [Avanceret](./03-GettingStarted/15-mcp-apps/README.md) | 60–120 min. | Hvad er Foundry Toolbox? |
| 3.16 | Valgfrit – kræver cloud | **Vis værktøjerne i en Microsoft Foundry-værktøjskasse med MCP Inspector og Python; kræver Azure.** betalte ressourcer (Vejledning) | [Øvet](./03-GettingStarted/16-foundry-toolbox/README.md) | 30–45 min. | 30–45 min. |
| 3.17 | Tilstandsløse anmodninger og eksplicitte handles | Opdagelse, metadata, brugertilbundne kurve og to replikaer bag round-robin-routing; Python, TypeScript, C#, samt Java- og Rust-porte af kerneudvekslingen | [Vejledning](./03-GettingStarted/17-stateless-core/README.md) | Mellemniveau | 45–60 min. |
| 3.18 | Brugerinput over flere rundrejser | Elicitering, eksplicit samtykke, beskyttet fortsættelsestilstand og sikre gentagelser; URL-tilstand spørger i browseren uden at afsløre legitimationsoplysninger; Python, TypeScript, C#, samt en Java-klient med tilsvarende URL-tilstand | [Vejledning](./03-GettingStarted/18-multi-round-trip/README.md) | Mellemniveau | 45–60 min. |
| 3.19 | Abonnementer og ændringshændelser | Lyt efter ændringer, kvitter, filtrer, lyt igen efter en afbrudt strøm, og fjern dubletter ved gentagelser med en operationsnøgle; Python | [Vejledning](./03-GettingStarted/19-subscriptions/README.md) | Mellemniveau | 30–45 min. |
| 3.20 | Migrér en peer fra november | Undersøg gamle og nye peers, fal degradér kun når det er tilladt og aldrig ved en autorisationsfejl, og dokumentér med en wire-trace, hvilken revision der blev kørt; Python-lab med migrationskort til Python, TypeScript, C#, Java og Rust | [Vejledning](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Avanceret | 60–75 min. |
| 04 | Praktisk implementering | SDK'er, fejlfinding, test, genbrugelige promptskabeloner | [Læs mere](./04-PracticalImplementation/README.md) | Mellemniveau | 60–120 min. |
| 4.1 | Sideinddeling | Håndtér store resultatsæt med markørbaseret sideinddeling | [Vejledning](./04-PracticalImplementation/pagination/README.md) | Mellemniveau | 45–90 min. |
| 4.2 | Caching | Cache et katalog uden at dele en lejers data: `ttlMs`, `cacheScope`, private caches for hver autorisationskontekst og ugyldiggørelse ved ændringer | [Vejledning](./04-PracticalImplementation/caching/README.md) | Mellemniveau | 30–45 min. |
| 05 | Avancerede emner i MCP | Multimodal AI, skalering, brug i virksomheder | [Læs mere](./05-AdvancedTopics/README.md) | Avanceret | Navigation |
| 5.1 | Azure-integration | MCP-integration med Azure | [Vejledning](./05-AdvancedTopics/mcp-integration/README.md) | Avanceret | 60–120 min. |
| 5.2 | Multimodalitet | Arbejde med flere modaliteter | [Vejledning](./05-AdvancedTopics/mcp-multi-modality/README.md) | Avanceret | 60–120 min. |
| 5.3 | OAuth2-demo | Implementér OAuth2-godkendelse | [Vejledning](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | Mellemniveau | 60–120 min. |
| 5.4 | Eksplicit kontekst | Brug argumenter, ressource-URI'er og handles udstedt af serveren; ældre Roots er forældet i MCP `2026-07-28` | [Vejledning](./05-AdvancedTopics/mcp-root-contexts/README.md) | Avanceret | 60–120 min. |
| 5.5 | Routing | MCP-routingstrategier | [Vejledning](./05-AdvancedTopics/mcp-routing/README.md) | Avanceret | 60–120 min. |
| 5.6 | Kald en model direkte | Generér direkte med en modeludbyder med omkostningsgrænser og særskilt samtykke; ældre Sampling er forældet i MCP `2026-07-28` | [Vejledning](./05-AdvancedTopics/mcp-sampling/README.md) | Avanceret | 60–120 min. |
| 5.7 | Skalering | Skalér MCP-implementeringer | [Vejledning](./05-AdvancedTopics/mcp-scaling/README.md) | Avanceret | 60–120 min. |
| 5.8 | Sikkerhed | Avancerede sikkerhedsovervejelser | [Vejledning](./05-AdvancedTopics/mcp-security/README.md) | Avanceret | 60–120 min. |
| 5.9 | Websøgning | Implementér websøgningsfunktioner | [Vejledning](./05-AdvancedTopics/web-search-mcp/README.md) | Avanceret | 60–120 min. |
| 5.10 | Streaming i realtid | Byg streamingfunktionalitet i realtid | [Vejledning](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Avanceret | 60–120 min. |
| 5.11 | Søgning i realtid | Implementér søgning i realtid | [Vejledning](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Avanceret | 60–120 min. |
| 5.12 | Entra ID-godkendelse | Godkendelse med Microsoft Entra ID | [Vejledning](./05-AdvancedTopics/mcp-security-entra/README.md) | Mellemniveau | 60–120 min. |
| 5.13 | Foundry-integration | Integrér med Microsoft Foundry | [Vejledning](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Avanceret | 60–120 min. |
| 5.14 | Kontekstteknik | Teknikker til effektiv kontekstteknik | [Vejledning](./05-AdvancedTopics/mcp-contextengineering/README.md) | Avanceret | 60–120 min. |
| 5.15 | MCP-transport med brugerdefineret transport | Implementeringer af brugerdefineret transport | [Vejledning](./05-AdvancedTopics/mcp-transport/README.md) | Avanceret | 60–120 min. |
| 5.16 | Protokolfunktioner | Statusmeddelelser, annullering, ressourceskabeloner | [Vejledning](./05-AdvancedTopics/mcp-protocol-features/README.md) | Avanceret | 60–120 min. |
| 5.17 | Modstridende ræsonnement med flere agenter | To agenter argumenterer for modsatte synspunkter ved hjælp af delte MCP-værktøjer og evalueres af en dommeragent | [Vejledning](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Avanceret | 60–120 min. |
| 5.18 | Hostet agent med Foundry Toolbox | **Valgfrit – kræver cloud.** Python- eller .NET-hostet agent, der bruger en Foundry-værktøjskasse med et godkendelsestjek på klientsiden, versionsfastlåsning og værktøjssøgning; kræver Azure (betalte ressourcer) | [Vejledning](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Avanceret | 60–90 min. |
| 5.19 | Betaudvidelser | **Valgfag.** Sammenlign Skills, Server Cards og Events efter livscyklusfase; kør en lokal Events-fixture i pollingtilstand | [Vejledning](./05-AdvancedTopics/mcp-beta-extensions/README.md) | Avanceret | 45–60 min. |
| 5.20 | Tasks-udvidelse | Returnér en opgave, ikke et løfte: tilmeld dig, afvent, angiv input, annullér, og genoptag efter en genstart (Betaudvidelse); Python, C# | [Vejledning](./05-AdvancedTopics/mcp-tasks/README.md) | Avanceret | 60–75 min. |
| 5.21 | Gateway-politik | Autoriser den anmodning, som en gateway faktisk videresender: kontrollér routing og `Mcp-Param-*` headere i forhold til brødteksten, autorisér ud fra tokenet, kræv højere scopes, viderefør W3C-sporingskontekst, og gentag mistede skrivninger sikkert; Python, TypeScript; valgfri APIM-politik | [Vejledning](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Avanceret | 75–90 min. |
| 5.22 | Virksomhedsgodkendelse (valgfag) | Hvem har udstedt dette token, og til hvem? Sammenlign brugerdelegering og klientlegitimationsoplysninger (M2M) samt Enterprise-Managed Authorization ID-JAG-udvekslingen efter udsteder og målgruppe, kun med lokale udstedere; Python, TypeScript | [Vejledning](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Avanceret | 60–90 min. |
| 06 | Bidrag fra fællesskabet | Sådan bidrager du til MCP-økosystemet | [Vejledning](./06-CommunityContributions/README.md) | Mellemniveau | 20–40 min. |
| 6.1 | Opdagelse er ikke det samme som tillid | Validér en registreringspost, fastlås værktøjsdefinitioner, og hold opdagelse adskilt fra tilladelser | [Vejledning](./06-CommunityContributions/discover-vs-trust/README.md) | Mellemniveau | 45–60 min. |
| 07 | Indblik fra tidlig anvendelse | Historier om implementering i praksis | [Vejledning](./07-LessonsfromEarlyAdoption/README.md) | Mellemniveau | 20–40 min. |
| 7.1 | Microsoft MCP-servere | Udforsk eksempler på Microsoft MCP-servere | [Vejledning](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | Mellemniveau | 20–40 min. |
| 08 | Bedste praksis for MCP | Ydeevne, fejltolerance, robusthed | [Vejledning](./08-BestPractices/README.md) | Mellemniveau | 20–40 min. |
| 8.1 | Sidecar-processer til pålidelighed | Udforsk mønstre for pålidelighed | [Vejledning](./08-BestPractices/reliability-sidecars/README.md) | Mellemniveau | 60–120 min. |
| 8.2 | Værktøjsdesign | Design værktøjer, som en model kan vælge, og en klient kan have tillid til: strukturerede resultater, skemagrænser, fastlåste definitioner | [Vejledning](./08-BestPractices/tool-design/README.md) | Mellemniveau | 60–90 min. |
| 09 | MCP-casestudier | Praktiske implementeringseksempler | [Vejledning](./09-CaseStudy/README.md) | Mellemniveau | 20–40 min. |
| 9.1 | Casestudie om MCP-dokumentation | Udforsk et scenarie med en dokumentationsserver | [Vejledning](./09-CaseStudy/docs-mcp/README.md) | Mellemniveau | 45–90 min. |
| 10 | Praktisk workshop | Byg en MCP-server med Microsoft Foundry Toolkit | [Workshop](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | Mellemniveau | Navigation |
| 10.1 | Modeller og agenter | Udforsk modeller og agenter | [Lab 1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | Mellemniveau | 45–90 min. |
| 10.2 | Browseragent | Tilslut en browseragent | [Lab 2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | Mellemniveau | 45–90 min. |
| 10.3 | Vejrserver | Byg en vejrserver | [Lab 3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | Mellemniveau | 45–90 min. |
| 10.4 | Udviklingsarbejdsgang | Automatisér en Git- og editorarbejdsgang | [Lab 4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | Mellemniveau | 45–90 min. |
| 11 | MCP-serverintegration med database | Omfattende læringsforløb med 13 praktiske laboratorier om PostgreSQL-integration | [Laboratorier](./11-MCPServerHandsOnLabs/README.md) | Avanceret | Navigation |
| 11.1 | Introduktion | Oversigt over MCP med databaseintegration og et anvendelsestilfælde inden for detailanalyse | [Lab 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | Avanceret | 45–90 min. hver |
| 11.2 | Kernearkitektur | Forståelse af MCP-serverarkitektur, databaselag og sikkerhedsmønstre | [Lab 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | Avanceret | 45–90 min. hver |
| 11.3 | Sikkerhed og multitenancy | Rækkesikkerhed, godkendelse og dataadgang for flere lejere | [Lab 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | Avanceret | 45–90 min. hver |
| 11.4 | Opsætning af miljø | Opsætning af udviklingsmiljø, Docker og Azure-ressourcer | [Lab 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | Avanceret | 45–90 min. hver |
| 11.5 | Databasedesign | Opsætning af PostgreSQL, design af detailhandelskema og eksempeldata | [Lab 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | Avanceret | 45–90 min. hver |
| 11.6 | Implementering af MCP-server | Byg en server med databaseintegration | [Lab 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | Avanceret | 45–90 min. hver |
| 11.7 | Værktøjsudvikling | Opret værktøjer til databaseforespørgsler og introspektion af skemaer | [Lab 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | Avanceret | 45–90 min. hver |
| 11.8 | Semantisk søgning | Implementering af vektorembeddings med Azure OpenAI og pgvector | [Lab 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | Avanceret | 45–90 min. hver |
| 11.9 | Test og fejlfinding | Teststrategier, fejlfindingsværktøjer og valideringsmetoder | [Lab 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | Avanceret | 45–90 min. hver |
| 11.10 | VS Code-integration | Konfiguration af VS Code MCP-integration og brug af AI Chat | [Lab 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | Avanceret | 45–90 min. hver |
| 11.11 | Implementeringsstrategier | Docker-implementering, Azure Container Apps og overvejelser om skalering | [Lab 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | Avanceret | 45–90 min. hver |
| 11.11a | To ægte replikaer | **Valgfag.** Kør det samme kald på to replika-processer med et delt lager, genstart den ene, gentag sikkert, og korrelér spor; valgfri Azure-skabelon med budgetgrænse | [Vejledning](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | Avanceret | 45–60 min. |
| 11.12 | Overvågning | Application Insights, logning, overvågning af ydeevne | [Lab 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | Avanceret | 45–90 min. hver |
| 11.13 | Bedste praksis | Optimering af ydeevne, skærpelse af sikkerheden og tips til produktion | [Lab 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | Avanceret | 45–90 min. hver |
| 12 | Værktøjer | Tilslut MCP-servere til værtsprogrammer | [Vejledning](./12-tooling/README.md) | Mellemniveau | 20–40 min. |
| 12.1 | Copilot-app | Brug MCP-servere i Copilot-appen | [Vejledning](./12-tooling/01-copilot-app/README.md) | Mellemniveau | 45–90 min. |

## Eksempelprojekter med kode

Vælg en lommeregner som eksempel at starte med, og udforsk derefter de praktiske implementeringer.

### Grundlæggende MCP-lommeregner-eksempler

| Sprog | Beskrivelse | Link |
|----------|-------------|------|
| C# | Eksempel på MCP-server | [Se koden](./03-GettingStarted/samples/csharp/README.md) |
| Java | MCP-lommeregner | [Se koden](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | MCP-demo | [Vis kode](./03-GettingStarted/samples/javascript/README.md) |
| Python | MCP-server | [Vis kode](./03-GettingStarted/samples/python/README.md) |
| TypeScript | MCP-eksempel | [Vis kode](./03-GettingStarted/samples/typescript/README.md) |
| Rust | MCP-eksempel | [Vis kode](./03-GettingStarted/samples/rust/README.md) |

### Avancerede MCP-implementeringer

| Sprog | Beskrivelse | Link |
|----------|-------------|------|
| C# | Avanceret eksempel | [Vis kode](./04-PracticalImplementation/samples/csharp/README.md) |
| Java med Spring | Eksempel på containerapp | [Vis kode](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | Avanceret eksempel | [Vis kode](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | Kompleks implementering | [Vis kode](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | Containereksempel | [Vis kode](./04-PracticalImplementation/samples/typescript/README.md) |

## Vigtig baggrundsviden

MCP er en protokol: et fælles sæt regler for udveksling af information. En MCP **vært** er et program, der administrerer interaktioner med en model og opretter en MCP **klient** for hver MCP **server** den opretter forbindelse til. Hver klient kommunikerer med præcis én server. Servere stiller funktioner som værktøjer, ressourcer og prompts til rådighed. Selve modellen er ikke MCP-klienten.

## Hjælp og ressourcer

- Brug [studievejledningen](./study_guide.md) for at få et visuelt overblik og forslag til læringsforløb, [ordlisten](./00-Introduction/glossary.md) for at slå ukendte begreber op og [ændringsloggen](./changelog.md) for opdateringer af pensum.
- Deltag i [Microsoft Foundry Discord](https://discord.gg/nTYy5BXMWG) for at diskutere MCP, eller besøg [Microsoft Foundry-udviklerforum](https://aka.ms/foundry/forum) for at give produktfeedback og rapportere fejl.
- Udforsk [MCP-dokumentationen](https://modelcontextprotocol.io/) og [MCP-fællesskabet](https://modelcontextprotocol.io/community/communication).

### Understøttelse af flere sprog

#### Oversættelser vedligeholdes med [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabisk](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarsk](../bg/README.md) | [Burmesisk (Myanmar)](../my/README.md) | [Kinesisk (Forenklet)](../zh-CN/README.md) | [Kinesisk (Traditionelt, Hongkong)](../zh-HK/README.md) | [Kinesisk (Traditionelt, Macao)](../zh-MO/README.md) | [Kinesisk (Traditionelt, Taiwan)](../zh-TW/README.md) | [Kroatisk](../hr/README.md) | [Tjekkisk](../cs/README.md) | [Dansk](./README.md) | [Hollandsk](../nl/README.md) | [Estisk](../et/README.md) | [Finsk](../fi/README.md) | [Fransk](../fr/README.md) | [Tysk](../de/README.md) | [Græsk](../el/README.md) | [Hebraisk](../he/README.md) | [Hindi](../hi/README.md) | [Ungarsk](../hu/README.md) | [Indonesisk](../id/README.md) | [Italiensk](../it/README.md) | [Japansk](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Koreansk](../ko/README.md) | [Litauisk](../lt/README.md) | [Malajisk](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepalesisk](../ne/README.md) | [Nigeriansk pidgin](../pcm/README.md) | [Norsk](../no/README.md) | [Persisk (Farsi)](../fa/README.md) | [Polsk](../pl/README.md) | [Portugisisk (Brasilien)](../pt-BR/README.md) | [Portugisisk (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Rumænsk](../ro/README.md) | [Russisk](../ru/README.md) | [Serbisk (Kyrillisk)](../sr/README.md) | [Slovakisk](../sk/README.md) | [Slovensk](../sl/README.md) | [Spansk](../es/README.md) | [Swahili](../sw/README.md) | [Svensk](../sv/README.md) | [Tagalog (Filippinsk)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Tyrkisk](../tr/README.md) | [Ukrainsk](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamesisk](../vi/README.md)

> **Foretrækker du at klone lokalt??**
>
> Dette lager indeholder oversættelser til mere end 50 sprog, hvilket øger downloadstørrelsen betydeligt. Hvis du vil klone uden oversættelser, skal du bruge sparse checkout:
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
> Så får du alt, hvad du behøver for at gennemføre kurset, med en meget hurtigere download.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 Bidrag til læringsfællesskabet

Dette pensum bliver bedre med bidrag fra elever som dig! Uanset om du retter en slåfejl, foreslår en tydeligere forklaring eller tilføjer et nyt eksempel, hjælper dine bidrag andre begyndere med at få succes.

Tak til Microsoft Valued Professional [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) for at bidrage med kodeeksempler.

Bidragsprocessen er tilrettelagt, så den er imødekommende og støttende. De fleste bidrag kræver en Contributor License Agreement (CLA), men de automatiserede værktøjer guider dig nemt gennem processen.

## 📜 Open source-læring

Hele dette pensum er tilgængeligt under MIT [LICENSEN](../../LICENSE), hvilket betyder, at du frit kan bruge, ændre og dele det. Det understøtter vores mission om at gøre viden om MCP tilgængelig for udviklere overalt.
## 🤝 Retningslinjer for bidrag

Dette projekt byder bidrag og forslag velkommen. De fleste bidrag kræver, at du accepterer en
Contributor License Agreement (CLA) og erklærer, at du har ret til og faktisk giver os
rettighederne til at bruge dit bidrag. Du kan finde flere oplysninger på <https://cla.opensource.microsoft.com>.

Når du indsender en pull request, afgør en CLA-bot automatisk, om du skal indsende
en CLA, og markerer PR'en i overensstemmelse hermed (f.eks. statustjek, kommentar). Følg blot vejledningen
fra botten. Du skal kun gøre dette én gang på tværs af alle lagre, der bruger vores CLA.

Dette projekt har tilsluttet sig [Microsofts adfærdskodeks for open source](https://opensource.microsoft.com/codeofconduct/).
Du kan få flere oplysninger i [ofte stillede spørgsmål om adfærdskodeksen](https://opensource.microsoft.com/codeofconduct/faq/) eller
kontakte [opencode@microsoft.com](mailto:opencode@microsoft.com) med eventuelle yderligere spørgsmål eller kommentarer.

---

*Klar til at begynde din MCP-rejse? Start med [Modul 00 – Introduktion til MCP](./00-Introduction/README.md) og tag dine første skridt ind i verdenen af udvikling med Model Context Protocol!*



## 🎒 Andre kurser
Vores team udarbejder andre kurser! Se her:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j for begyndere](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js for begyndere](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain for begyndere](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agenter
[![AZD for begyndere](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI for begyndere](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP for begyndere](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI-agenter for begyndere](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Generativ AI-serie
[![Generativ AI for begyndere](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generativ AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generativ AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generativ AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Grundlæggende læring
[![Maskinlæring for begyndere](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Datavidenskab for begyndere](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI for begyndere](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Cybersikkerhed for begyndere](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Webudvikling for begyndere](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT for begyndere](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![XR-udvikling for begyndere](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot-serien
[![Copilot til AI-parprogrammering](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot til C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot-eventyr](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->