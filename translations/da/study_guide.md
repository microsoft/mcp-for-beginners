# Studievejledning til MCP for begyndere

Følg fem faser fra forståelse af MCP til udvikling, sikring og anvendelse af
din egen integration. Start med [hoved-README-filen](./README.md), brug lektions
oversigten nedenfor til at planlægge dit studie, og hav
[ordlisten](./00-Introduction/glossary.md) i nærheden til ukendte begreber.

Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Specifikationen og de linkede indgange til læseplanen blev kontrolleret den
3. december 2026. En lektions målrevision er ingen garanti for, at alle
eksterne værter eller tjenester understøtter den; følg lektionens kompatibilitetsnoter.

## Vælg din vej

- **Ny inden for MCP:** Start med [Forstå](#stage-1-understand), og gennemfør derefter
  [Byg](#stage-2-build), [Sikr](#stage-3-secure), og
  [Anvend](#stage-4-apply) før du vælger et emne under [Gå videre](#stage-5-go-further) .
- **Valgfrit hurtigt forløb:** [00](./00-Introduction/README.md) ->
  [01](./01-CoreConcepts/README.md) ->
  [03.01](./03-GettingStarted/01-first-server/README.md) ->
  [03.02](./03-GettingStarted/02-client/README.md) ->
  [03.13](./03-GettingStarted/13-mcp-inspector/README.md) ->
  [02](./02-Security/README.md).
  **Anslået 180-345 minutter (ca. 3-6 timer), eksklusive opsætning.** Denne rute
  springer Byg-lektionerne over; vend tilbage til dem fra [Fase 2](#stage-2-build) før du
  stoler på LLM-klienter, værtsintegrationer eller fjerne transportmekanismer.
- **Har allerede bygget en lokal server:** Kontrollér milepælene Forstå og Byg,
  og start derefter med Sikr. Vælg ét sprog, ikke alle implementeringer.
- **Udforsker uden adgang til skyen:** Følg Forstå og øvelserne med lokal
  server/og klient i Byg. Øvelser med modeludbydere, identitetsudbydere og
  udrulning har separate forudsætninger; klargør ikke tjenester
  blot for at læse læseplanen.

## Før du begynder

Forstå kræver ingen MCP-erfaring eller cloudkonto. Til Byg skal du være fortrolig med at
redigere en fil og køre en terminalkommando på ét understøttet sprog.
Brug [Kom godt i gang](./03-GettingStarted/README.md) til at forberede det pågældende sprogs
runtime, pakkehåndtering og editor. Hver eksempel-README indeholder sine egne
afhængigheder og kommandoer.

En [vært](./00-Introduction/glossary.md#host) administrerer modeladgang og tilladelser;
dens [klienter](./00-Introduction/glossary.md#client) kommunikerer med
[servere](./00-Introduction/glossary.md#server). Modellen kan foreslå et
[værktøjs](./00-Introduction/glossary.md#tool) kald, men er ikke MCP-klienten.
Start med en lokal lommeregner, før du forbinder rigtige data eller værktøjer, der kan skrive.

**Niveauerne beskriver forudsætninger:** Begynder betyder ingen tidligere erfaring med MCP;
mellemniveau betyder, at du kan bygge og undersøge et lokalt værktøj; avanceret betyder, at du
også kan teste det og forklare dets autorisationsgrænser.

**Alle tider er planlægningsestimater, ikke målte gennemførelsestider.** Afsæt
20-40 minutter til læsning om et begreb eller et casestudie, 45-90 minutter til en almindelig
praktisk lektion og 60-120 minutter til en avanceret integration. Undtagelser
vises nedenfor. Tiderne omfatter ikke installation af runtime, downloads, klargøring af cloudressourcer
og fejlfinding. Navigationsindekser og alternative sprogløsninger
er ikke ekstra lektioner, der skal afsættes tid til.

## Læringsforløb i fem faser

| Fase | Mål | Klar til at gå videre, når du kan... |
| --- | --- | --- |
| [1. Forstå](#stage-1-understand) | Forklare protokollen og dens grænser | Skelne mellem vært, klient, server, værktøj, ressource og prompt. |
| [2. Byg](#stage-2-build) | Køre og undersøge en lokal server og klient | Kalder et værktøj, undersøge dets argumenter og resultat og forklare transporten. |
| [3. Sikr](#stage-3-secure) | Beskytte adgangen, før du deler en integration | Skelne mellem autentificering og autorisation og afvise en uautoriseret handling. |
| [4. Anvend](#stage-4-apply) | Teste og bruge integrationen i et virkeligt scenarie | Demonstrere en bestået test, forklare en fejl og begrunde kontrollerne for udrulning. |
| [5. Gå videre](#stage-5-go-further) | Vælge en specialisering eller bidrage | Gennemføre en valgt gren og dokumentere dens antagelser og begrænsninger. |

Hver lektion har én **hovedfase** nedenfor. Mappenumrene forbliver uændrede:
læringsrækkefølgen svarer ikke blot til rækkefølgen i mapperne. Understøttende eksempler og løsnings-
README-filer hører til samme fase som den overordnede lektion. Referencerne og
ordlisten kan genbesøges i alle faser.

## Fase 1: Forstå

**Forudsætninger:** Ingen erfaring med MCP. **Niveau:** Begynder.
Læs i denne rækkefølge; brug ordlisten som opslagsværk, ikke som noget, der skal læres udenad.

| Rækkefølge | Lektion | Anslået tid |
| --- | --- | --- |
| 1 | [00 Introduktion](./00-Introduction/README.md) | 20-40 min. |
| 2 | [01 Grundbegreber](./01-CoreConcepts/README.md) | 20-40 min. |
| 3 | [Specifikationen 2026-07-28](./01-CoreConcepts/mcp-2026-07-28.md) | 20-40 min. |

**Kontrolpunkt:** Beskriv, hvordan en vært bruger en klient til at kalde en server, og giv
ét eksempel på hver af en [ressource](./00-Introduction/glossary.md#resource),
[prompt](./00-Introduction/glossary.md#prompt), og et værktøj. Forklar, hvorfor en
værktøjsbeskrivelse ikke giver tilladelse til at udføre det. Fortsæt til Byg.

## Fase 2: Byg

**Forudsætninger:** Kontrolpunktet Forstå og ét konfigureret programmeringsmiljø.
**Niveau:** Begynder. Start med
[miljøopsætningen](./03-GettingStarted/README.md), og følg derefter kernerækkefølgen.
LLM-klienten kræver den udbyderkonfiguration, der er beskrevet i den lektion;
placér ikke legitimationsoplysninger i kildefiler.

| Rækkefølge | Lektion | Anslået tid |
| --- | --- | --- |
| 1 | [03.01 Din første server](./03-GettingStarted/01-first-server/README.md) | 45-90 min. |
| 2 | [03.02 Klient](./03-GettingStarted/02-client/README.md) | 45-90 min. |
| 3 | [03.03 Klient med en LLM](./03-GettingStarted/03-llm-client/README.md) | 45-90 min. |
| 4 | [03.04 VS Code-integration](./03-GettingStarted/04-vscode/README.md) | 45-90 min. |
| 5 | [03.05 stdio-transport](./03-GettingStarted/05-stdio-server/README.md) | 45-90 min. |
| 6 | [03.06 Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md) | 45-90 min. |
| 7 | [03.13 MCP Inspector](./03-GettingStarted/13-mcp-inspector/README.md) | 30-45 min. |
| Valgfrit | [03.07 Microsoft Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) | 45-90 min. |
| Valgfrit | [03.12 Konfigurer MCP-værter](./03-GettingStarted/12-mcp-hosts/README.md) | 45-90 min. |
| Valgfrit – cloud kræves | [03.16 Hvad er Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md) (Azure, betalte ressourcer) | 30-45 min. |

Til 03.02 er [de komplette klienteeksempler](./03-GettingStarted/02-client/complete_examples.md)
valgfrit understøttende materiale, ikke endnu et tidsberegnet trin i kerneforløbet.

De valgfrie lektioner er alternativ øvelse i/værktøjer til værter, ikke forudsætninger
for alle senere lektioner. Se kravene til editor og konto, der er angivet for dem.
Hvis du ikke har en konto hos en modeludbyder, skal du først gennemføre arbejdet med den lokale server/og klient
samt transporten og vende tilbage til LLM-øvelsen senere.

Til Inspector skal du bruge den rettede version 2.18.0 og vælge den moderne protokol.
Hvis dit pakkeregister ikke har den version,
[linker Inspector-vejledningen](./03-GettingStarted/13-mcp-inspector/README.md) til et
CLI-alternativ, der bygges fra kildekoden. Brug ikke den berørte version 2.17.0 i stedet.

**Kontrolpunkt:** Foretag et lommeregnerkald gennem din klient, undersøg resultatet,
og forklar [stdio](./00-Introduction/glossary.md#stdio) i forhold til
[Streamable HTTP](./00-Introduction/glossary.md#streamable-http).
Øv de lokale kontroller fra [03.08 Test](./03-GettingStarted/08-testing/README.md)
nu, hvis det er nyttigt; dens hovedfase er Anvend. Hold eksempler uden autentificering lokale,
og fortsæt derefter til Sikr, før du bruger følsomme data eller deler en server.

## Fase 3: Sikr

**Forudsætninger:** Kontrolpunktet Byg. **Niveau:** Mellemniveau for praktisk arbejde;
sikkerhedsoversigten er egnet for begyndere. De understøttende læsninger har
deres egne niveauer nedenfor.
Læs oversigten, før du føjer legitimationsoplysninger til din applikation.

| Rækkefølge | Lektion | Anslået tid |
| --- | --- | --- |
| 1 | [02 Sikkerhedsoversigt](./02-Security/README.md) | 20-40 min. |
| 2 | [03.11 Enkel autentificering](./03-GettingStarted/11-simple-auth/README.md) | 60-120 min. |
| 3 | [05 OAuth-autorisation](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | 60-120 min. |
| 4 | [05 Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md) | 60-120 min. |

Entra-øvelsen kræver konfigurationen af/tenantapplikationen, som er beskrevet i dens
README. Læs designet uden at klargøre noget, hvis du ikke har den adgang.
Grundlæggende autentificering eller en selvstændig
[JWT](./00-Introduction/glossary.md#json-web-token-jwt) demonstration er ikke en erstatning
for MCP's HTTP-autorisationflow.

Brug disse understøttende læsninger efter behov; de hører alle til Sikr. Tjeklister for
virksomheder er valgfrie referencer, ikke forudsætninger for en første lokal server.

| Læsning eller øvelse | Niveau | Anslået tid |
| --- | --- | --- |
| [Bedste praksis for sikkerhed](./02-Security/mcp-security-best-practices.md) | Mellemniveau til avanceret | 30 min. |
| [Sikkerhedskontroller](./02-Security/mcp-security-controls.md) | Avanceret | 40 min. |
| [Hurtigreference til bedste praksis](./02-Security/mcp-best-practices.md) | Mellemniveau | 30 min. |
| [Begreber i Azure Content Safety](./02-Security/azure-content-safety.md) | Begynder til mellemniveau | 20 min. |
| [Implementering af Azure Content Safety](./02-Security/azure-content-safety-implementation.md) (designreference) | Mellemniveau | 20 min. |
| [Sammenligning af CIMD og ældre DCR](./02-Security/samples/cimd-dcr-auth/README.md) | Avanceret | 60-120 min. |

[CIMD](./00-Introduction/glossary.md#client-id-metadata-document-cimd) beskriver
klientmetadata; [DCR](./00-Introduction/glossary.md#dynamic-client-registration-dcr)
er det forældede registreringsalternativ.

**Kontrolpunkt:** Forklar [autentificering](./00-Introduction/glossary.md#authentication)
i forhold til [autorisation](./00-Introduction/glossary.md#authorization), identificér
hvilken tjeneste et adgangstoken er beregnet til, og demonstrér afvisning af en
uautoriseret anmodning i din lokale øvelse. OAuth- og Entra-lektionerne hører
hjemme her, selvom de er gemt i modul 05. Gennemgå dem igen før
udrulningslektionen og alle integrationer under Gå videre, der afhænger af identitet.

## Fase 4: Anvend

**Forudsætninger:** Kontrolpunktet Sikr. **Niveau:** Mellemniveau.
Vend tilbage til modul 03 for test og udrulning, og anvend derefter færdighederne i
modul 04, gennemgå pålidelighed i 08, og vælg et casestudie fra 09.
Udrulning kræver de platformspecifikke forudsætninger, der er angivet i lektionen, og kan
medføre omkostninger; et udrulningsdesign beviser ikke, at et miljø er klar.

| Rækkefølge | Lektion | Anslået tid |
| --- | --- | --- |
| 1 | [03.08 Test](./03-GettingStarted/08-testing/README.md) | 45-90 min. |
| 2 | [03.09 Udrulning](./03-GettingStarted/09-deployment/README.md) | 60-120 min. |
| 3 | [04 Praktisk implementering](./04-PracticalImplementation/README.md) | 60-120 min. |
| 4 | [04 Sideinddeling](./04-PracticalImplementation/pagination/README.md) | 45-90 min. |
| Valgfri øvelse | [04 Caching](./04-PracticalImplementation/caching/README.md) | 30-45 min. |
| 5 | [08 Bedste praksis](./08-BestPractices/README.md) | 20-40 min. |
| Valgfri øvelse | [08 Pålidelighedssidevogne](./08-BestPractices/reliability-sidecars/README.md) | 60-120 min. |
| Valgfri øvelse | [08 Værktøjsdesign](./08-BestPractices/tool-design/README.md) | 60-90 min. |
| 6 | [09 Oversigt over casestudier](./09-CaseStudy/README.md) | 20-40 min. |

Vælg et casestudie efter kerneøvelserne. Disse er alternativer, ikke et
krav om at udrulle alle de omtalte tjenester:

| Casestudie | Anslået tid |
| --- | --- |
| [Rejsebureauer](./09-CaseStudy/travelagentsample.md) | 20-40 min. |
| [Azure DevOps og YouTube](./09-CaseStudy/UpdateADOItemsFromYT.md) | 20-40 min. |
| [Dokumentationssøgning, studieplaner og editorintegration](./09-CaseStudy/docs-mcp/README.md) | 45-90 min. |
| [Azure API Management](./09-CaseStudy/apimsample.md) | 20-40 min |
| [GitHub MCP Registry](./09-CaseStudy/README.md#7-github-mcp-registry--accelerating-agentic-integration) | 20-40 min |
| [Social publicering](./09-CaseStudy/publora-social-publishing.md) | 20-40 min |

**Kontrolpunkt:** Kør kontrollerne for det valgte eksempel, forklar én forventet
fejl, og identificer kravene til eksterne tjenester og tilladelser.
Før du deler det, skal du gå tilbage til Sikkerhed og gentage Test efter ændringer
i konfigurationen. Fortsæt til en gren under Gå videre; du behøver ikke gennemføre alle grenene.

## Trin 5: Gå videre

**Adgangskrav:** Anvend kontrolpunktet samt forudsætningerne for grenen nedenfor.
Vælg emner, der understøtter dit mål, i stedet for at læse alle de avancerede lektioner
i rækkefølge efter mappe. Indekset over [avancerede emner](./05-AdvancedTopics/README.md)
og [eksempler](./05-AdvancedTopics/samples/README.md) forbinder læsestof med
deres implementeringer. OAuth og Entra hører fortsat til under Sikkerhed.

### Udvid din implementering

**Niveau:** Avanceret. Brug din testede lokale server som udgangspunkt.
Emner, der kræver en udbyder, forudsætter legitimationsoplysninger og ressourcer, som er angivet i den enkelte
lektion; direkte generering hos udbyderen er ikke den udfasede MCP Sampling-funktion.
Til øvelsen med direkte generering skal du vælge en understøttet implementering, der er kompatibel
med Responses API og indstillinger for ræsonneringsindsats. Kontrollér lektionens
forudsætninger og omkostninger; lokale test kræver ikke en cloudkonto.

| Lektion | Yderligere forudsætning eller fokus | Anslået tid |
| --- | --- | --- |
| [03.10 Avanceret serverbrug](./03-GettingStarted/10-advanced/README.md) | Værktøjer, ressourcer og prompts | 60-120 min |
| [03.14 Spørg en bruger eller en model (flyttet)](./03-GettingStarted/14-sampling/README.md) | Beholdt af hensyn til gamle bogmærker; linker til 3.18 (spørg en bruger) og 5.6 eller 3.3 (spørg en model) | 5 min |
| [03.15 MCP Apps](./03-GettingStarted/15-mcp-apps/README.md) | Kompatibel vært med understøttelse af Apps | 60-120 min |
| [03.16 Hvad er Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md) (valgfrit – kræver cloud) | Azure-abonnement og et Foundry-projekt med en værktøjskasse (betalte ressourcer) | 30-45 min |
| [03.17 Tilstandsløse anmodninger og eksplicitte handles](./03-GettingStarted/17-stateless-core/README.md) | Første server/klientlektioner; Python, TypeScript eller C# (Java- og Rust-porte dækker kun den grundlæggende udveksling); ingen cloudafhængighed | 45-60 min |
| [03.18 Brugerinput over flere rundrejser](./03-GettingStarted/18-multi-round-trip/README.md) | Tilstandsløse anmodninger; Python, TypeScript eller C#; ikke-følsomt lokalt input; URL-tilstand i Python med en Java-klient, der matcher URL-tilstanden | 45-60 min |
| [03.19 Abonnementer og ændringshændelser](./03-GettingStarted/19-subscriptions/README.md) | Tilstandsløse anmodninger og cachelaboratoriet; kun Python; ingen cloudafhængighed | 30-45 min |
| [03.20 Migrér en November-peer, og bevis, hvilken protokol der blev kørt](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Tilstandsløse anmodninger; Python-laboratorium med migreringskort til Python, TypeScript, C#, Java og Rust; ingen cloudafhængighed | 60-75 min |
| [05 Azure-integration](./05-AdvancedTopics/mcp-integration/README.md) | Azure-konfiguration til aktiv brug | 60-120 min |
| [05 Multimodalitet](./05-AdvancedTopics/mcp-multi-modality/README.md) | Model/udbyderunderstøttelse af valgte medier | 60-120 min |
| [05 Tillæg om OAuth-implementeringsdesign](./05-AdvancedTopics/mcp-oauth2-demo/apimoauth.md) (valgfrit) | [Lokal OAuth-lektion](./05-AdvancedTopics/mcp-oauth2-demo/README.md) og [casestudier](./09-CaseStudy/README.md) | 60-120 min |
| [05 Eksplicit kontekst](./05-AdvancedTopics/mcp-root-contexts/README.md) | Ressource-URI'er og autorisation | 60-120 min |
| [05 Routing](./05-AdvancedTopics/mcp-routing/README.md) | Anmodningshåndtering og værktøjsskemaer | 60-120 min |
| [05 Kald en model direkte](./05-AdvancedTopics/mcp-sampling/README.md) | Eksplicit konfiguration af modeludbyder, omkostningsgrænser og samtykke | 60-120 min |
| [05 Skalering](./05-AdvancedTopics/mcp-scaling/README.md) | Anvend lektionerne om pålidelighed og implementering | 60-120 min |
| [05 Sikkerhedshærdning](./05-AdvancedTopics/mcp-security/README.md) | Gennemgå først Sikkerhed | 60-120 min |
| [05 Eksempel på websøgeværktøj](./05-AdvancedTopics/web-search-mcp/README.md) | SerpAPI-legitimationsoplysninger til aktiv søgning | 60-120 min |
| [05 Streaming i realtid](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Streamable HTTP og annullering | 60-120 min |
| [05 Søgning i realtid](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Søgearbejdsgang og håndtering af resultater | 60-120 min |
| [05 Foundry-agentintegration](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Foundry-konfiguration til aktiv integration | 60-120 min |
| [05 Kontekstudvikling](./05-AdvancedTopics/mcp-contextengineering/README.md) | Eksplicit kontekst og værktøjsresultater | 60-120 min |
| [05 Brugerdefinerede transporter](./05-AdvancedTopics/mcp-transport/README.md) | Standardtransportere og JSON-RPC | 60-120 min |
| [05 Protokolfunktioner](./05-AdvancedTopics/mcp-protocol-features/README.md) | Opdagelse, metadata og fejl | 60-120 min |
| [05 Adversarial ræsonnering med flere agenter](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Agentorkestrering og begrænset værktøjsadgang | 60-120 min |
| [05.18 Hostet agent med Foundry Toolbox](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) (valgfrit – kræver cloud) | Lektion 03.16; Azure-abonnement, Foundry-projekt med en værktøjskasse og en implementeret model (betalte ressourcer); kun Python eller .NET | 60-90 min |
| [05.19 Betaversion af udvidelser: Skills, Server Cards og Events](./05-AdvancedTopics/mcp-beta-extensions/README.md) (valgfrit emne) | Protokolfunktioner; kun Python; lokal Events-fixture i poll-tilstand | 45-60 min |
| [05.20 Tasks-udvidelse: returnér en opgave, ikke et løfte](./05-AdvancedTopics/mcp-tasks/README.md) | Protokolfunktioner; Python eller C#; lokalt opgavelager | 60-75 min |
| [05.21 Gateway-politik: autorisér den anmodning, som en gateway faktisk videresender](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Tilstandsløse anmodninger og grundlæggende OAuth; Python eller TypeScript; lokal udsteder; valgfri APIM-politik anvendes ikke | 75-90 min |
| [05.22 Virksomhedsgodkendelse: hvem udstedte dette token, og til hvem?](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Grundlæggende OAuth og [sikkerhedslektionen](./02-Security/README.md); Python eller TypeScript; kun lokale udstedere, ingen Entra- eller Okta-tenant | 60-90 min |

### Lær af fællesskabet

**Niveau:** Mellemniveau. Medbring et konkret spørgsmål eller en lille ændring, I kan drøfte.
Læs 06 og derefter 07; brug servervejledningen som reference, ikke som en anbefaling
af alle de angivne integrationer.

| Lektion | Anslået tid |
| --- | --- |
| [06 Bidrag til fællesskabet](./06-CommunityContributions/README.md) | 20-40 min |
| [06 Opdagelse er ikke det samme som tillid](./06-CommunityContributions/discover-vs-trust/README.md) | 45-60 min |
| [07 Erfaringer fra tidlig anvendelse](./07-LessonsfromEarlyAdoption/README.md) | 20-40 min |
| [07 Microsofts MCP-servervejledning](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | 20-40 min |

### Byg en komplet arbejdsgang

**Niveau:** Mellemniveau. Følg
[forudsætningerne for modul 10](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
for Python, Git, editoren og de valgte browser/modeløvelser.
Gennemfør disse laboratorieøvelser i rækkefølge:

| Laboratorieøvelse | Anslået tid |
| --- | --- |
| [10.1 Udforsk modeller og agenter](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | 45-90 min |
| [10.2 Forbind en browseragent](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | 45-90 min |
| [10.3 Byg en vejrserver](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | 45-90 min |
| [10.4 Automatisér en udviklingsarbejdsgang](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | 45-90 min |

### Tilføj databasesøgning

**Niveau:** Avanceret. Brug
[oversigten over database- og RAG-laboratoriet](./11-MCPServerHandsOnLabs/README.md)
til at vælge offlineøvelser eller konfigureret PostgreSQL/Azure-arbejde.
Lær [RAG](./00-Introduction/glossary.md#retrieval-augmented-generation-rag)
og [embeddings](./00-Introduction/glossary.md#embedding) som applikationsbegreber,
ikke som ekstra MCP-primitiver. Følg laboratorieøvelserne i rækkefølge; de bygger én applikation.

| Laboratorieøvelse | Anslået tid |
| --- | --- |
| [11.00 Introduktion](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | 45-90 min |
| [11.01 Arkitektur](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | 45-90 min |
| [11.02 Sikkerhed](./11-MCPServerHandsOnLabs/02-Security/README.md) | 45-90 min |
| [11.03 Opsætning](./11-MCPServerHandsOnLabs/03-Setup/README.md) | 45-90 min |
| [11.04 Database](./11-MCPServerHandsOnLabs/04-Database/README.md) | 45-90 min |
| [11.05 MCP-server](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | 45-90 min |
| [11.06 Værktøjer](./11-MCPServerHandsOnLabs/06-Tools/README.md) | 45-90 min |
| [11.07 Semantisk søgning](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | 45-90 min |
| [11.08 Test](./11-MCPServerHandsOnLabs/08-Testing/README.md) | 45-90 min |
| [11.09 VS Code](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | 45-90 min |
| [11.10 Implementering](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | 45-90 min |
| [11.10 Valgfrit: to reelle replikaer](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | 45-60 min |
| [11.11 Overvågning](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | 45-90 min |
| [11.12 Bedste praksis](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | 45-90 min |

### Udforsk en anden vært

**Niveau:** Mellemniveau. Brug
[oversigten over værktøjer](./12-tooling/README.md) og kontrollér værtens understøttede
protokolrevision og tilladelsesmodel, før du forbinder en server.

| Lektion | Anslået tid |
| --- | --- |
| [12.01 MCP i GitHub Copilot-appen](./12-tooling/01-copilot-app/README.md) | 45-90 min |

**Kontrolpunkt:** Forklar, hvad din valgte gren tilføjer, genskab dens lokale
øvelse, hvor det er muligt, og skeln mellem lokale fixtures og den aktive udbyders
adfærd. Gå tilbage til Test og Sikkerhed, når du ændrer transportere,
legitimationsoplysninger, dataadgang eller bivirkninger.

## Fortsæt med at lære

Brug [ordlisten](./00-Introduction/glossary.md) til definitioner,
[den officielle MCP-dokumentation](https://modelcontextprotocol.io/) til protokolvejledning
og [MCP's GitHub-organisation](https://github.com/modelcontextprotocol)
til udvikling af SDK'er og specifikationen.

Følg
[Bidrag til fællesskabet](./06-CommunityContributions/README.md).
for at bidrage med en lille forbedring. Læreplanen indeholder sprogspecifikke eksempler, kildeillustrationer og
automatisk genererede oversættelser; brug den engelske lektion og dens eksempel-
README som udgangspunkt for en ændring af kilden.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->