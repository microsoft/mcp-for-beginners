# Model Context Protocol (MCP) for nybegynnere

![MCP-for-beginners](../../translated_images/no/mcp-beginners.2ce2b317996369ff.webp) 

[![GitHub-bidragsytere](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![GitHub-problemstillinger](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![GitHub-pull-forespørsler](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![Vi ønsker pull-forespørsler](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![MCP-topplisten](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![GitHub-følgere](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![GitHub-avgreninger](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![GitHub-stjerner](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Dette åpen kildekode-pensumet introduserer grunnprinsippene i Model Context Protocol (MCP) gjennom praktiske eksempler på tvers av språk i .NET (C#), Java, TypeScript, JavaScript, Rust og Python. Det er laget for utviklere og fokuserer på praktiske teknikker for å bygge modulære, skalerbare og sikre AI-arbeidsflyter, fra din første forespørselsbaserte server til oppdagelse, autorisasjon, testing, distribusjon, ruting og skalering.

## Dette vil du lære

- Forklare MCP-verter, klienter, servere og funksjonene deres.
- Forklare hvordan MCPs tilstandsløse, forespørselsbaserte modell fungerer: Det er ingen økt som må settes opp, servere beskriver seg selv med `server/discover`, og hver forespørsel har sine egne metadata.
- Bygge og teste en MCP-server og koble til en klient.
- Bruke sikkerhetspraksis i MCP-applikasjoner.
- Bruke MCP i praktiske prosjekter og utforske avanserte mønstre.

## Kom raskt i gang

Du trenger grunnleggende programmeringskunnskaper, [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/)og [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/), som inkluderer npm.

1. Klon repositoriet og åpne det i VS Code:

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   Hvis du vil laste ned uten oversettelser, følger du instruksjonene for sparse-checkout i [Støtte for flere språk](#multi-language-support).
2. Installer og bygg [TypeScript-eksempelet på den første serveren](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. Kjør `npm run inspector` som beskrevet i eksempelet. Bruk den oppdaterte Inspector 2.18.0-utgaven, velg den moderne protokollen, koble til og kall `add` med `1` og `2`; resultatet skal være `3`. [Inspector-veiledningen](./03-GettingStarted/13-mcp-inspector/README.md) forklarer verktøyet og sikkerhetsrådgivningen for 2.17.0.

   Hvis Inspector-pakken ikke er tilgjengelig fra registeret ditt, følger du [instruksjonene for å bygge fra kildekoden](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md), og kjører deretter denne kommandoen fra eksempelkatalogen. Erstatt `<inspector-cli-path>` med banen til den bygde CLI-en:

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. Fortsett med [leksjonen om den første serveren](./03-GettingStarted/01-first-server/README.md) og [læringsløpet](#your-learning-journey). Hvis du vil bruke et annet språk, velger du et [kalkulatoreksempel](#basic-mcp-calculator-samples), for eksempel [Python-kalkulatoren](./03-GettingStarted/samples/python/README.md).

## MCP-versjon

Dette pensumet retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28). MCP bruker protokollversjoner basert på datoer. Se [versjonering av spesifikasjonen](https://modelcontextprotocol.io/specification/versioning) og [Hva er nytt i MCP](./01-CoreConcepts/mcp-2026-07-28.md) for detaljer.

Versjon `2026-07-28` fjerner `initialize` håndtrykket og `Mcp-Session-Id` protokolløkten. Du åpner ikke en økt før du kaller et verktøy: Hver forespørsel inneholder protokollversjonen og klientfunksjonene, og en klient kan først kalle `server/discover` for å finne ut hva en server støtter. Applikasjoner kan fortsatt beholde sin egen tilstand; MCP krever bare ikke at protokollen skal formidle den. Leksjoner som med hensikt beholder eldre atferd, er merket som eldre funksjonalitet.

## Gjeldende status

Per 4. desember 2026 retter leksjonene og førstepartseksemplene i modulene 00–12 seg mot MCP `2026-07-28`. Eksterne servere, verter og leverandører som omtales i leksjonene, kan støtte andre revisjoner.

- **Automatiserte kontroller:** Arbeidsflyten for [validering av eksempler](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([definisjonen](../../.github/workflows/samples-ci.yml)) bestod 60 jobber på `main` ved commit `7977ad14`; én betinget jobb ble hoppet over. Den omfatter Rust, Java, JavaScript og TypeScript, .NET og Python. Noen jobber er delte testpakker som dekker flere eksempler. Senere endringer valideres i sine egne pull-forespørsler.
- **Hva kontrollene ikke beviser:** De kjører bygginger og tester uten nett. De kjører ikke hvert kodeutdrag i leksjonene og tester ikke levende modell- eller skyleverandører, påloggingsflyter eller grafiske verktøy. Sjekk forutsetningene i hver leksjon for trinn som krever egne kontoer eller ressurser.
- **Detaljer og historikk:** Endringsloggen [viser endringer i pensum etter dato. Rapporten om](./changelog.md) utbedring [dokumenterer omfanget av verifiseringen og gjenstående mangler, mens](./REMEDIATION_REPORT.md) revisjonsrapporten [er det historiske utgangspunktet fra 2. desember.](./AUDIT_REPORT.md) er det historiske utgangspunktet fra 2. desember.
- **Oversettelser:** Bare de engelske filene oppdateres manuelt. Oversatte kopier genereres automatisk og kan være utdaterte sammenlignet med nyere endringer i den engelske versjonen.

## Læringsløpet ditt

Følg disse trinnene i rekkefølge, eller bruk pensumtabellen til å velge et emne.

1. **Forstå:** Begynn med [introduksjonen](./00-Introduction/README.md) og [kjernebegrepene](./01-CoreConcepts/README.md).
2. **Bygg:** Opprett en [første server](./03-GettingStarted/01-first-server/README.md), [klient](./03-GettingStarted/02-client/README.md)og [LLM-klient](./03-GettingStarted/03-llm-client/README.md). Utforsk deretter [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md)og [Inspector](./03-GettingStarted/13-mcp-inspector/README.md). Prøv eventuelt [Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) og andre [MCP-verter](./03-GettingStarted/12-mcp-hosts/README.md).
3. **Sikre:** Studer [sikkerhet](./02-Security/README.md), [enkel autentisering](./03-GettingStarted/11-simple-auth/README.md), [OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md)og [Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **Ta i bruk:** Utforsk [testing](./03-GettingStarted/08-testing/README.md), [distribusjon](./03-GettingStarted/09-deployment/README.md), [praktisk implementering](./04-PracticalImplementation/README.md), [anbefalte fremgangsmåter](./08-BestPractices/README.md)og [eksempler](./09-CaseStudy/README.md).
5. **Gå videre:** Velg blant de gjenværende [avanserte emnene](./05-AdvancedTopics/README.md), [bidrag fra fellesskapet](./06-CommunityContributions/README.md), [leksjoner om tidlig bruk](./07-LessonsfromEarlyAdoption/README.md), [verksted](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [databaseøvelser](./11-MCPServerHandsOnLabs/README.md)og [verktøy](./12-tooling/README.md). Utforsk eventuelt [avansert serverbruk](./03-GettingStarted/10-advanced/README.md), [MRTR-elicitering](./05-AdvancedTopics/mcp-protocol-features/README.md)og [MCP Apps](./03-GettingStarted/15-mcp-apps/README.md).

## Fullstendig pensum

Tidsangivelsene er omtrentlige planleggingsestimater, ikke målte varigheter, og inkluderer ikke oppsett, nedlastinger eller klargjøring av skytjenester. Indeksene er til navigasjon, ikke ekstra tidsberegnede leksjoner. **Nybegynnernivå** forutsetter ingen erfaring med MCP; **mellomnivå** forutsetter at du kan bygge et lokalt verktøy; **avansert nivå** forutsetter at du kan sikre og teste et slikt verktøy. Hver lenkede leksjon har egne forutsetninger.

| Modul | Emne | Beskrivelse | Lenke | Nivå | Anslått tid |
|--------|-------|-------------|------|-------|----------------|
| 00 | Introduksjon til MCP | Oversikt over Model Context Protocol og betydningen av protokollen i AI-pipeliner | [Les mer](./00-Introduction/README.md) | Nybegynner | 20–40 min |
| 0.1 | MCP-ordliste | Forklaringer i klart språk på verter, klienter, servere, oppdagelse, autorisasjon og andre sentrale begreper | [Ordliste](./00-Introduction/glossary.md) | Nybegynner | Referanse |
| 01 | Forklaring av kjernebegrepene | Grundig gjennomgang av sentrale MCP-begreper | [Les mer](./01-CoreConcepts/README.md) | Nybegynner | 20–40 min |
| 1.1 | Hva er nytt i MCP (2026-07-28) | Tilstandsløs protokoll, rammeverk for utvidelser og avvikling av funksjoner i gjeldende spesifikasjon | [Veiledning](./01-CoreConcepts/mcp-2026-07-28.md) | Nybegynner | 20–40 min |
| 02 | Sikkerhet i MCP | Sikkerhetstrusler og anbefalte fremgangsmåter; sjekklister for bedrifter er valgfrie | [Les mer](./02-Security/README.md) | Nybegynner | 20–40 min |
| 2.1 | CIMD- og DCR-autorisasjon | Sammenlign foretrukket CIMD-registrering med foreldet DCR-reservealternativ ved hjelp av en beskyttet MCP-server | [Eksempel](./02-Security/samples/cimd-dcr-auth/README.md) | Avansert | 60–120 min |
| 03 | Kom i gang med MCP | Oppsett av miljø, grunnleggende servere/klienter, integrasjon | [Les mer](./03-GettingStarted/README.md) | Nybegynner | Navigasjon |
| 3.1 | Første server | Opprett din første MCP-server | [Veiledning](./03-GettingStarted/01-first-server/README.md) | Nybegynner | 45–90 min |
| 3.2 | Første klient | Utvikle en grunnleggende MCP-klient | [Veiledning](./03-GettingStarted/02-client/README.md) | Nybegynner | 45–90 min |
| 3.3 | Klient med LLM | Integrer store språkmodeller | [Veiledning](./03-GettingStarted/03-llm-client/README.md) | Nybegynner | 45–90 min |
| 3.4 | VS Code-integrasjon | Bruk MCP-servere i VS Code | [Veiledning](./03-GettingStarted/04-vscode/README.md) | Nybegynner | 45–90 min |
| 3.5 | stdio-server | Opprett servere med stdio-transport | [Veiledning](./03-GettingStarted/05-stdio-server/README.md) | Nybegynner | 45–90 min |
| 3.6 | HTTP-strømming | Implementer HTTP-strømming i MCP | [Veiledning](./03-GettingStarted/06-http-streaming/README.md) | Nybegynner | 45–90 min |
| 3.7 | Microsoft Foundry Toolkit | Bruk Microsoft Foundry Toolkit med MCP | [Veiledning](./03-GettingStarted/07-aitk/README.md) | Nybegynner | 45–90 min |
| 3.8 | Testing | Test MCP-serverimplementeringen din | [Veiledning](./03-GettingStarted/08-testing/README.md) | Mellomnivå | 45–90 min |
| 3.9 | Distribusjon | Distribuer MCP-servere til produksjon | [Veiledning](./03-GettingStarted/09-deployment/README.md) | Mellomnivå | 60–120 min |
| 3.10 | Avansert serverbruk | Bruk avanserte servere for avanserte funksjoner og en forbedret arkitektur | [Veiledning](./03-GettingStarted/10-advanced/README.md) | Avansert | 60–120 min |
| 3.11 | Enkel autentisering | Et kapittel som viser deg autentisering fra grunnen av og RBAC | [Veiledning](./03-GettingStarted/11-simple-auth/README.md) | Mellomnivå | 60–120 min |
| 3.12 | MCP-verter | Konfigurer Claude Desktop, Cursor, Cline og andre MCP-verter | [Veiledning](./03-GettingStarted/12-mcp-hosts/README.md) | Nybegynner | 45–90 min |
| 3.13 | MCP Inspector | Feilsøk og test MCP-servere med Inspector-verktøyet | [Veiledning](./03-GettingStarted/13-mcp-inspector/README.md) | Nybegynner | 30–45 min |
| 3.14 | Spør en bruker eller en modell (flyttet) | Beholdt for gamle bokmerker: spør en bruker i 3.18, spør en modell i 5.6 eller 3.3 | [Hvor går du videre?](./03-GettingStarted/14-sampling/README.md) | Referanse | 5 min |
| 3.15 | MCP Apps | Bygg MCP Apps | [Veiledning](./03-GettingStarted/15-mcp-apps/README.md) | Avansert | 60–120 min |
| 3.16 | Hva er Foundry Toolbox? | **Valgfritt – krever skyressurser.** List opp verktøyene i en Microsoft Foundry-verktøykasse med MCP Inspector og Python; krever Azure (betalte ressurser) | [Veiledning](./03-GettingStarted/16-foundry-toolbox/README.md) | Mellomnivå | 30–45 min |
| 3.17 | Tilstandsløse forespørsler og eksplisitte håndtak | Oppdagelse, metadata, kurver knyttet til avsenderen og to replikaer bak rundløypebasert ruting; Python, TypeScript, C#, samt Java- og Rust-porter av kjerneutvekslingen | [Veiledning](./03-GettingStarted/17-stateless-core/README.md) | Middels | 45–60 min |
| 3.18 | Brukerinndata med flere rundreiser | Elicitering, eksplisitt samtykke, beskyttet fortsettelsestilstand og trygge nye forsøk; URL-modus spør i nettleseren uten å eksponere legitimasjon; Python, TypeScript, C#, samt en Java-klient med tilsvarende URL-modus | [Veiledning](./03-GettingStarted/18-multi-round-trip/README.md) | Middels | 45–60 min |
| 3.19 | Abonnementer og endringshendelser | Lytt etter endringer, bekreft mottak, filtrer, lytt på nytt etter en avbrutt strøm og fjern duplikater ved nye forsøk med en operasjonsnøkkel; Python | [Veiledning](./03-GettingStarted/19-subscriptions/README.md) | Middels | 30–45 min |
| 3.20 | Migrer en november-partner | Undersøk gamle og nye partnere, gå bare tilbake når det er tillatt og aldri ved en autorisasjonsfeil, og bevis hvilken revisjon som kjørte med et spor på ledningsnivå; Python-lab med migreringskort for Python, TypeScript, C#, Java og Rust | [Veiledning](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Avansert | 60–75 min |
| 04 | Praktisk implementering | SDK-er, feilsøking, testing, gjenbrukbare ledetekstmaler | [Les mer](./04-PracticalImplementation/README.md) | Middels | 60–120 min |
| 4.1 | Paginering | Håndter store resultatsett med markørbasert paginering | [Veiledning](./04-PracticalImplementation/pagination/README.md) | Middels | 45–90 min |
| 4.2 | Bufring | Bufre en katalog uten å dele data på tvers av leietakere: `ttlMs`, `cacheScope`, private cacher for hver autorisasjonskontekst og ugyldiggjøring ved endringer | [Veiledning](./04-PracticalImplementation/caching/README.md) | Middels | 30–45 min |
| 05 | Avanserte emner i MCP | Multimodal KI, skalering, bedriftsbruk | [Les mer](./05-AdvancedTopics/README.md) | Avansert | Navigasjon |
| 5.1 | Azure-integrasjon | MCP-integrasjon med Azure | [Veiledning](./05-AdvancedTopics/mcp-integration/README.md) | Avansert | 60–120 min |
| 5.2 | Multimodalitet | Arbeid med flere modaliteter | [Veiledning](./05-AdvancedTopics/mcp-multi-modality/README.md) | Avansert | 60–120 min |
| 5.3 | OAuth2-demo | Implementer OAuth2-autentisering | [Veiledning](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | Middels | 60–120 min |
| 5.4 | Eksplisitt kontekst | Bruk argumenter, URI-er for ressurser og håndtak utstedt av serveren; Roots er foreldet i MCP `2026-07-28` | [Veiledning](./05-AdvancedTopics/mcp-root-contexts/README.md) | Avansert | 60–120 min |
| 5.5 | Ruting | MCP-rutingsstrategier | [Veiledning](./05-AdvancedTopics/mcp-routing/README.md) | Avansert | 60–120 min |
| 5.6 | Kall en modell direkte | Generer direkte med en modelltilbyder, med kostnadsgrenser og separat samtykke; Sampling er foreldet i MCP `2026-07-28` | [Veiledning](./05-AdvancedTopics/mcp-sampling/README.md) | Avansert | 60–120 min |
| 5.7 | Skalering | Skaler MCP-implementeringer | [Veiledning](./05-AdvancedTopics/mcp-scaling/README.md) | Avansert | 60–120 min |
| 5.8 | Sikkerhet | Avanserte sikkerhetshensyn | [Veiledning](./05-AdvancedTopics/mcp-security/README.md) | Avansert | 60–120 min |
| 5.9 | Nettsøk | Implementer nettsøkfunksjonalitet | [Veiledning](./05-AdvancedTopics/web-search-mcp/README.md) | Avansert | 60–120 min |
| 5.10 | Sanntidsstrømming | Bygg sanntidsstrømmefunksjonalitet | [Veiledning](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Avansert | 60–120 min |
| 5.11 | Sanntidssøk | Implementer sanntidssøk | [Veiledning](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Avansert | 60–120 min |
| 5.12 | Entra ID-autentisering | Autentisering med Microsoft Entra ID | [Veiledning](./05-AdvancedTopics/mcp-security-entra/README.md) | Middels | 60–120 min |
| 5.13 | Foundry-integrasjon | Integrer med Microsoft Foundry | [Veiledning](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Avansert | 60–120 min |
| 5.14 | Konteksteknikk | Teknikker for effektiv konteksteknikk | [Veiledning](./05-AdvancedTopics/mcp-contextengineering/README.md) | Avansert | 60–120 min |
| 5.15 | Egendefinert MCP-transport | Implementeringer av egendefinert transport | [Veiledning](./05-AdvancedTopics/mcp-transport/README.md) | Avansert | 60–120 min |
| 5.16 | Protokollfunksjoner | Fremdriftsvarsler, kansellering, ressursmaler | [Veiledning](./05-AdvancedTopics/mcp-protocol-features/README.md) | Avansert | 60–120 min |
| 5.17 | Motstridende resonnering med flere agenter | To agenter argumenterer for hver sin side med delte MCP-verktøy, evaluert av en dommeragent | [Veiledning](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Avansert | 60–120 min |
| 5.18 | Agent på vert med Foundry Toolbox | **Valgfritt – skyen kreves.** Python- eller .NET-agent på vert som bruker en Foundry-verktøykasse, med en godkjenningskontroll på avsendersiden, versjonslåsing og verktøysøk; Azure kreves (betalte ressurser) | [Veiledning](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Avansert | 60–90 min |
| 5.19 | Betautvidelser | **Valgfag.** Sammenlign Skills, Server Cards og Events etter livssyklusfase; kjør en lokal Events-fixture i avspørringsmodus | [Veiledning](./05-AdvancedTopics/mcp-beta-extensions/README.md) | Avansert | 45–60 min |
| 5.20 | Tasks-utvidelse | Returner en oppgave, ikke et løfte: meld deg på, spør etter status, oppgi inndata, avbryt og fortsett etter en omstart (Beta-utvidelse); Python, C# | [Veiledning](./05-AdvancedTopics/mcp-tasks/README.md) | Avansert | 60–75 min |
| 5.21 | Gateway-policy | Autoriser forespørselen som en gateway faktisk videresender: kontroller ruting og `Mcp-Param-*` headere mot innholdet, autoriser ut fra tokenet, utvid omfang ved behov, viderefør W3C-sporingskontekst og prøv tapte skrivinger på nytt på en trygg måte; Python, TypeScript; valgfri APIM-policy | [Veiledning](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Avansert | 75–90 min |
| 5.22 | Bedriftsautentisering (valgfag) | Hvem utstedte dette tokenet, og til hvem? Sammenlign brukerdelegering, klientlegitimasjon (M2M) og ID-JAG-utvekslingen for Enterprise-Managed Authorization etter utsteder og målgruppe, kun med lokale utstedere; Python, TypeScript | [Veiledning](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Avansert | 60–90 min |
| 06 | Bidrag fra fellesskapet | Slik bidrar du til MCP-økosystemet | [Veiledning](./06-CommunityContributions/README.md) | Middels | 20–40 min |
| 6.1 | Oppdagelse er ikke det samme som tillit | Valider en registeroppføring, lås verktøydefinisjoner til bestemte versjoner og hold oppdagelse atskilt fra tillatelser | [Veiledning](./06-CommunityContributions/discover-vs-trust/README.md) | Middels | 45–60 min |
| 07 | Innsikt fra tidlig bruk | Historier om implementering i praksis | [Veiledning](./07-LessonsfromEarlyAdoption/README.md) | Middels | 20–40 min |
| 7.1 | Microsoft MCP-servere | Utforsk eksempler på Microsoft MCP-servere | [Veiledning](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | Middels | 20–40 min |
| 08 | Beste praksis for MCP | Ytelse, feiltoleranse, robusthet | [Veiledning](./08-BestPractices/README.md) | Middels | 20–40 min |
| 8.1 | Sidevognsprosesser for pålitelighet | Utforsk mønstre for pålitelighet | [Veiledning](./08-BestPractices/reliability-sidecars/README.md) | Middels | 60–120 min |
| 8.2 | Verktøydesign | Utform verktøy som en modell kan velge, og en klient kan stole på: strukturerte resultater, skjemagrenser, låste definisjoner | [Veiledning](./08-BestPractices/tool-design/README.md) | Middels | 60–90 min |
| 09 | MCP-eksempler | Praktiske implementeringseksempler | [Veiledning](./09-CaseStudy/README.md) | Middels | 20–40 min |
| 9.1 | Eksempel på dokumentasjonsserver med MCP | Utforsk et scenario med en dokumentasjonsserver | [Veiledning](./09-CaseStudy/docs-mcp/README.md) | Middels | 45–90 min |
| 10 | Praktisk workshop | Bygging av en MCP-server med Microsoft Foundry Toolkit | [Workshop](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | Middels | Navigasjon |
| 10.1 | Modeller og agenter | Utforsk modeller og agenter | [Lab 1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | Middels | 45–90 min |
| 10.2 | Nettleseragent | Koble til en nettleseragent | [Lab 2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | Middels | 45–90 min |
| 10.3 | Værserver | Bygg en værserver | [Lab 3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | Middels | 45–90 min |
| 10.4 | Utviklingsarbeidsflyt | Automatiser en Git- og redigeringsprogramarbeidsflyt | [Lab 4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | Middels | 45–90 min |
| 11 | Databaseintegrasjon for MCP-server | Omfattende læringsløp med 13 praktiske labber for PostgreSQL-integrasjon | [Labber](./11-MCPServerHandsOnLabs/README.md) | Avansert | Navigasjon |
| 11.1 | Introduksjon | Oversikt over MCP med databaseintegrasjon og et bruksområde for detaljhandelanalyse | [Lab 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | Avansert | 45–90 min hver |
| 11.2 | Kjernearkitektur | Forstå MCP-serverarkitektur, databaselag og sikkerhetsmønstre | [Lab 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | Avansert | 45–90 min hver |
| 11.3 | Sikkerhet og flerleietakerstøtte | Sikkerhet på radnivå, autentisering og datatilgang for flere leietakere | [Lab 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | Avansert | 45–90 min hver |
| 11.4 | Miljøoppsett | Oppsett av utviklingsmiljø, Docker og Azure-ressurser | [Lab 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | Avansert | 45–90 min hver |
| 11.5 | Databasedesign | PostgreSQL-oppsett, utforming av detaljhandelsskjema og eksempeldata | [Lab 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | Avansert | 45–90 min hver |
| 11.6 | Implementering av MCP-server | Bygging av en server med databaseintegrasjon | [Lab 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | Avansert | 45–90 min hver |
| 11.7 | Verktøyutvikling | Oppretting av verktøy for databasespørringer og introspeksjon av skjema | [Lab 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | Avansert | 45–90 min hver |
| 11.8 | Semantisk søk | Implementering av vektorembedding med Azure OpenAI og pgvector | [Lab 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | Avansert | 45–90 min hver |
| 11.9 | Testing og feilsøking | Teststrategier, feilsøkingsverktøy og valideringsmetoder | [Lab 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | Avansert | 45–90 min hver |
| 11.10 | VS Code-integrasjon | Konfigurering av MCP-integrasjon i VS Code og bruk av AI Chat | [Lab 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | Avansert | 45–90 min hver |
| 11.11 | Distribusjonsstrategier | Docker-distribusjon, Azure Container Apps og skaleringshensyn | [Lab 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | Avansert | 45–90 min hver |
| 11.11a | To faktiske replikaer | **Valgfag.** Kjør det samme kallet på to replikkprosesser med et delt lager, start én på nytt, prøv trygt på nytt og korreler spor; valgfri Azure-mal med budsjettgrense | [Veiledning](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | Avansert | 45–60 min |
| 11.12 | Overvåking | Application Insights, logging, ytelsesovervåking | [Lab 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | Avansert | 45–90 min hver |
| 11.13 | Beste praksis | Ytelsesoptimalisering, sikkerhetsherding og tips for produksjonsmiljø | [Lab 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | Avansert | 45–90 min hver |
| 12 | Verktøy | Koble MCP-servere til vertsprogrammer | [Veiledning](./12-tooling/README.md) | Middels | 20–40 min |
| 12.1 | Copilot-app | Bruk MCP-servere i Copilot-appen | [Veiledning](./12-tooling/01-copilot-app/README.md) | Middels | 45–90 min |

## Eksempelkodeprosjekter

Velg et kalkulatoreksempel for å komme i gang, og utforsk deretter de praktiske implementeringene.

### Grunnleggende MCP-kalkulatoreksempler

| Språk | Beskrivelse | Lenke |
|----------|-------------|------|
| C# | Eksempel på MCP-server | [Vis kode](./03-GettingStarted/samples/csharp/README.md) |
| Java | MCP-kalkulator | [Vis kode](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | MCP-demo | [Vis kode](./03-GettingStarted/samples/javascript/README.md) |
| Python | MCP-server | [Vis kode](./03-GettingStarted/samples/python/README.md) |
| TypeScript | MCP-eksempel | [Vis kode](./03-GettingStarted/samples/typescript/README.md) |
| Rust | MCP-eksempel | [Vis kode](./03-GettingStarted/samples/rust/README.md) |

### Avanserte MCP-implementeringer

| Språk | Beskrivelse | Lenke |
|----------|-------------|------|
| C# | Avansert eksempel | [Vis kode](./04-PracticalImplementation/samples/csharp/README.md) |
| Java med Spring | Eksempel på containerapp | [Vis kode](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | Avansert eksempel | [Vis kode](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | Kompleks implementering | [Vis kode](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | Containereksempel | [Vis kode](./04-PracticalImplementation/samples/typescript/README.md) |

## Viktig bakgrunnskunnskap

MCP er en protokoll: et felles sett med regler for utveksling av informasjon. En MCP- **vert** er et program som håndterer samhandling med en modell og oppretter en MCP- **klient** for hver MCP- **server** den kobler seg til. Hver klient kommuniserer med nøyaktig én server. Servere tilbyr funksjoner som verktøy, ressurser og ledetekster. Selve modellen er ikke MCP-klienten.

## Hjelp og ressurser

- Bruk [studieveiledningen](./study_guide.md) for en visuell oversikt og anbefalte læringsløp, [ordlisten](./00-Introduction/glossary.md) for ukjente begreper og [endringsloggen](./changelog.md) for oppdateringer av læreplanen.
- Bli med i [Microsoft Foundry Discord](https://discord.gg/nTYy5BXMWG) for å diskutere MCP, eller besøk [Microsoft Foundry-utviklerforumet](https://aka.ms/foundry/forum) for tilbakemeldinger om produkter og feil.
- Utforsk [MCP-dokumentasjonen](https://modelcontextprotocol.io/) og [MCP-fellesskapet](https://modelcontextprotocol.io/community/communication).

### Støtte for flere språk

#### Oversettelser vedlikeholdt med [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabisk](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarsk](../bg/README.md) | [Burmesisk (Myanmar)](../my/README.md) | [Kinesisk (Forenklet)](../zh-CN/README.md) | [Kinesisk (Tradisjonell, Hongkong)](../zh-HK/README.md) | [Kinesisk (Tradisjonell, Macao)](../zh-MO/README.md) | [Kinesisk (Tradisjonell, Taiwan)](../zh-TW/README.md) | [Kroatisk](../hr/README.md) | [Tsjekkisk](../cs/README.md) | [Dansk](../da/README.md) | [Nederlandsk](../nl/README.md) | [Estisk](../et/README.md) | [Finsk](../fi/README.md) | [Fransk](../fr/README.md) | [Tysk](../de/README.md) | [Gresk](../el/README.md) | [Hebraisk](../he/README.md) | [Hindi](../hi/README.md) | [Ungarsk](../hu/README.md) | [Indonesisk](../id/README.md) | [Italiensk](../it/README.md) | [Japansk](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Koreansk](../ko/README.md) | [Litauisk](../lt/README.md) | [Malayisk](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigeriansk pidgin](../pcm/README.md) | [Norsk](./README.md) | [Persisk (Farsi)](../fa/README.md) | [Polsk](../pl/README.md) | [Portugisisk (Brasil)](../pt-BR/README.md) | [Portugisisk (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Rumensk](../ro/README.md) | [Russisk](../ru/README.md) | [Serbisk (Kyrillisk)](../sr/README.md) | [Slovakisk](../sk/README.md) | [Slovensk](../sl/README.md) | [Spansk](../es/README.md) | [Swahili](../sw/README.md) | [Svensk](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Tyrkisk](../tr/README.md) | [Ukrainsk](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamesisk](../vi/README.md)

> **Foretrekker du å klone lokalt??**
>
> Dette repositoriet inneholder oversettelser til over 50 språk, noe som øker nedlastingsstørrelsen betydelig. Bruk sparse checkout for å klone uten oversettelsene:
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
> Da får du alt du trenger for å fullføre kurset, med en mye raskere nedlasting.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 Bidra til læringsfellesskapet

Denne læreplanen blir bedre med bidrag fra elever som deg! Enten du retter en skrivefeil, foreslår en tydeligere forklaring eller legger til et nytt eksempel, hjelper bidragene dine andre nybegynnere med å lykkes.

Takk til Microsoft Valued Professional [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) for å ha bidratt med kodeeksempler.

Bidragsprosessen er utformet for å være imøtekommende og støttende. De fleste bidrag krever en Contributor License Agreement (CLA), men de automatiserte verktøyene veileder deg smidig gjennom prosessen.

## 📜 Åpen kildekode-basert læring

Hele denne læreplanen er tilgjengelig under MIT- [LISENSEN](../../LICENSE), noe som betyr at du fritt kan bruke, endre og dele den. Dette støtter oppdraget vårt om å gjøre MCP-kunnskap tilgjengelig for utviklere overalt.
## 🤝 Retningslinjer for bidrag

Dette prosjektet ønsker bidrag og forslag velkommen. De fleste bidrag krever at du godtar en
Contributor License Agreement (CLA) der du erklærer at du har rett til, og faktisk gir oss
rettighetene til å bruke bidraget ditt. Du finner mer informasjon på <https://cla.opensource.microsoft.com>.

Når du sender inn en pull request, vil en CLA-bot automatisk avgjøre om du må sende inn
en CLA og merke PR-en på riktig måte (f.eks. med en statussjekk eller kommentar). Følg ganske enkelt instruksjonene
fra boten. Du trenger bare å gjøre dette én gang på tvers av alle repositorier som bruker CLA-en vår.

Dette prosjektet har innført [Microsofts retningslinjer for åpen kildekode](https://opensource.microsoft.com/codeofconduct/).
Hvis du vil ha mer informasjon, kan du se [ofte stilte spørsmål om retningslinjene for god oppførsel](https://opensource.microsoft.com/codeofconduct/faq/) eller
kontakte [opencode@microsoft.com](mailto:opencode@microsoft.com) hvis du har flere spørsmål eller kommentarer.

---

*Klar til å begynne MCP-reisen? Start med [Modul 00 – Introduksjon til MCP](./00-Introduction/README.md) og ta dine første steg inn i verdenen av utvikling med Model Context Protocol!*



## 🎒 Andre kurs
Teamet vårt lager også andre kurs! Ta en titt:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j for nybegynnere](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js for nybegynnere](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain for nybegynnere](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agenter
[![AZD for nybegynnere](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI for nybegynnere](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP for nybegynnere](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI-agenter for nybegynnere](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Generativ AI-serien
[![Generativ AI for nybegynnere](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generativ AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generativ AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generativ AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Grunnleggende læring
[![Maskinlæring for nybegynnere](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Datavitenskap for nybegynnere](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI for nybegynnere](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Cybersikkerhet for nybegynnere](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Webutvikling for nybegynnere](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT for nybegynnere](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![XR-utvikling for nybegynnere](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot-serien
[![Copilot for AI-parprogrammert utvikling](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot for C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot-eventyr](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->