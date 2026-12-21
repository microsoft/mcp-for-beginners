# Studieveiledning for MCP for nybegynnere

Følg fem trinn fra å forstå MCP til å bygge, sikre og ta i bruk
din egen integrasjon. Begynn med [hoved-README-filen](./README.md), bruk leksjons-
oversikten nedenfor til å planlegge studiene, og ha
[ordlisten](./00-Introduction/glossary.md) i nærheten for ukjente begreper.

Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Spesifikasjonen og inngangspunktene til den lenkede læreplanen ble kontrollert
3. desember 2026. Revisjonen en leksjon tar utgangspunkt i, er ingen garanti for at alle
eksterne verter eller tjenester støtter den. Følg kompatibilitetsmerknadene for den aktuelle leksjonen.

## Velg læringsløp

- **Ny til MCP:** Begynn med [Forstå](#stage-1-understand), og fullfør deretter
  [Bygg](#stage-2-build), [Sikre](#stage-3-secure)og
  [Ta i bruk](#stage-4-apply) før du velger et emne innen [Gå videre](#stage-5-go-further) .
- **Valgfritt hurtigløp:** [00](./00-Introduction/README.md) ->
  [01](./01-CoreConcepts/README.md) ->
  [03.01](./03-GettingStarted/01-first-server/README.md) ->
  [03.02](./03-GettingStarted/02-client/README.md) ->
  [03.13](./03-GettingStarted/13-mcp-inspector/README.md) ->
  [02](./02-Security/README.md).
  **Anslått 180–345 minutter (omtrent 3–6 timer), oppsett ikke medregnet.** Dette løpet
  hopper over leksjonene i Bygg. Gå tilbake til dem fra [Trinn 2](#stage-2-build) før du
  stoler på LLM-klienter, vertsintegrasjoner eller eksterne transporter.
- **Har allerede bygget en lokal server:** Gå gjennom milepælene i Forstå og Bygg,
  og begynn deretter med Sikre. Velg ett språk, ikke alle implementasjonene.
- **Utforsker uten tilgang til nettskyen:** Følg Forstå og øvelsene med lokal
  server/og klient i Bygg. Øvelsene for modelltilbyder, identitetstilbyder og
  utrulling har egne forutsetninger. Ikke klargjør tjenester
  bare for å lese læreplanen.

## Før du begynner

Forstå krever ingen MCP-erfaring eller nettskykonto. For Bygg bør du være komfortabel med å
redigere en fil og kjøre en terminalkommando i ett støttet språk.
Bruk [Kom i gang](./03-GettingStarted/README.md) for å klargjøre språkets
kjøretidsmiljø, pakkebehandler og redigeringsprogram. Hver eksempel-README inneholder sine egne
avhengigheter og kommandoer.

En [vert](./00-Introduction/glossary.md#host) håndterer modelltilgang og tillatelser. Dens
klienter [kommuniserer med](./00-Introduction/glossary.md#client) servere
[. Modellen kan foreslå et](./00-Introduction/glossary.md#server)verktøykall
[, men er ikke MCP-klienten.](./00-Introduction/glossary.md#tool) Begynn med en lokal kalkulator før du kobler til ekte data eller verktøy som kan skrive data.
Begynn med en lokal kalkulator før du kobler til ekte data eller verktøy som kan skrive data.

**Nivåene beskriver ferdighetene som kreves ved oppstart:** Nybegynner betyr ingen tidligere erfaring med MCP;
middels nivå betyr at du kan bygge og undersøke et lokalt verktøy; avansert betyr at du
også kan teste det og forklare grensene for autorisasjonen.

**Alle tidsangivelser er planleggingsanslag, ikke målte gjennomføringstider.** Beregn
20–40 minutter for lesing om et konsept eller en case, 45–90 minutter for en vanlig
praktisk leksjon og 60–120 minutter for en avansert integrasjon. Unntak er
angitt nedenfor. Tid til installasjon av kjøretidsmiljø, nedlastinger, klargjøring av nettskyressurser
og feilsøking er ikke medregnet. Navigasjonsindekser og alternative løsninger for programmeringsspråk
er ikke ekstra leksjoner med tidsanslag.

## Læringsløp i fem trinn

| Trinn | Mål | Klar til å gå videre når du kan … |
| --- | --- | --- |
| [1. Forstå](#stage-1-understand) | Forklare protokollen og grensene for den | Skille mellom vert, klient, server, verktøy, ressurs og prompt. |
| [2. Bygg](#stage-2-build) | Kjøre og undersøke en lokal server og klient | Kalle et verktøy, undersøke argumentene og resultatet og forklare transporten. |
| [3. Sikre](#stage-3-secure) | Beskytte tilgangen før du deler en integrasjon | Skille mellom autentisering og autorisasjon og avvise en uautorisert operasjon. |
| [4. Ta i bruk](#stage-4-apply) | Teste og bruke integrasjonen i et reelt scenario | Demonstrere en bestått test, forklare en feil og begrunne kontrollene for utrulling. |
| [5. Gå videre](#stage-5-go-further) | Velge en spesialisering eller bidra | Fullføre en valgt gren og dokumentere forutsetningene og begrensningene. |

Hver leksjon har ett **hovedtrinn** nedenfor. Mappenumrene forblir stabile:
læringsrekkefølgen følger ikke bare mapperekkefølgen. Støttende eksempel- og løsnings-
README-filer hører til samme trinn som den tilhørende leksjonen. Referanser og
ordlisten kan brukes på nytt i alle trinn.

## Trinn 1: Forstå

**Forkunnskaper:** Ingen erfaring med MCP. **Nivå:** Nybegynner.
Les i denne rekkefølgen. Bruk ordlisten som oppslagsverk, ikke som noe du må pugge.

| Rekkefølge | Leksjon | Anslått tid |
| --- | --- | --- |
| 1 | [00 Introduction](./00-Introduction/README.md) | 20–40 min |
| 2 | [01 Core concepts](./01-CoreConcepts/README.md) | 20–40 min |
| 3 | [Spesifikasjonen 2026-07-28](./01-CoreConcepts/mcp-2026-07-28.md) | 20–40 min |

**Kontrollpunkt:** Beskriv hvordan en vert bruker en klient til å kalle en server, og gi
ett eksempel på hver av en [ressurs](./00-Introduction/glossary.md#resource),
[prompt](./00-Introduction/glossary.md#prompt), og et verktøy. Forklar hvorfor en verktøy-
beskrivelse ikke gir tillatelse til å kjøre verktøyet. Fortsett til Bygg.

## Trinn 2: Bygg

**Forkunnskaper:** Kontrollpunktet i Forstå og ett konfigurert programmeringsmiljø.
**Nivå:** Nybegynner. Begynn med
[oppsett av miljøet](./03-GettingStarted/README.md), og følg deretter hovedrekkefølgen.
LLM-klienten krever leverandørkonfigurasjonen som beskrives i den leksjonen.
Ikke legg legitimasjon i kildefiler.

| Rekkefølge | Leksjon | Anslått tid |
| --- | --- | --- |
| 1 | [03.01 Din første server](./03-GettingStarted/01-first-server/README.md) | 45–90 min |
| 2 | [03.02 Klient](./03-GettingStarted/02-client/README.md) | 45–90 min |
| 3 | [03.03 Klient med en LLM](./03-GettingStarted/03-llm-client/README.md) | 45–90 min |
| 4 | [03.04 VS Code-integrasjon](./03-GettingStarted/04-vscode/README.md) | 45–90 min |
| 5 | [03.05 stdio-transport](./03-GettingStarted/05-stdio-server/README.md) | 45–90 min |
| 6 | [03.06 Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md) | 45–90 min |
| 7 | [03.13 MCP Inspector](./03-GettingStarted/13-mcp-inspector/README.md) | 30–45 min |
| Valgfritt | [03.07 Microsoft Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) | 45–90 min |
| Valgfritt | [03.12 Konfigurer MCP-verter](./03-GettingStarted/12-mcp-hosts/README.md) | 45–90 min |
| Valgfritt – krever nettsky | [03.16 Hva er Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md) (Azure, betalte ressurser) | 30–45 min |

For 03.02 er [fullstendige klienteksempler](./03-GettingStarted/02-client/complete_examples.md)
valgfritt støttemateriale, ikke enda et tidsberegnet hovedtrinn.

De valgfrie leksjonene er alternativ øving i/vertsverktøy, ikke forutsetninger
for alle senere leksjoner. Følg kravene til redigeringsprogram og konto som er oppført.
Hvis du ikke har en konto hos en modelltilbyder, fullfør arbeidet med lokal/server
og transport først, og gå tilbake til LLM-øvelsen senere.

For Inspector bruker du den korrigerte versjonen 2.18.0 og velger den moderne protokollen.
Hvis registeret ditt ikke har denne versjonen,
[Inspector-veiledningen](./03-GettingStarted/13-mcp-inspector/README.md) lenker til et
CLI-alternativ som bygges fra kildekoden. Ikke bruk den berørte versjonen 2.17.0 i stedet.

**Kontrollpunkt:** Kjør et kalkulatorkall gjennom klienten, undersøk resultatet,
og forklar [stdio](./00-Introduction/glossary.md#stdio) kontra
[Streamable HTTP](./00-Introduction/glossary.md#streamable-http).
Øv på de lokale kontrollene fra [03.08 Testing](./03-GettingStarted/08-testing/README.md)
nå hvis det er nyttig. Hovedtrinnet er Ta i bruk. Hold eksempler uten autentisering lokale,
og fortsett deretter til Sikre før du bruker sensitive data eller deler en server.

## Trinn 3: Sikre

**Forkunnskaper:** Kontrollpunktet i Bygg. **Nivå:** Middels nivå for praktisk arbeid;
sikkerhetsoversikten passer også for nybegynnere. Støttelesestoffet har
egne nivåer nedenfor.
Les oversikten før du legger til legitimasjon i programmet.

| Rekkefølge | Leksjon | Anslått tid |
| --- | --- | --- |
| 1 | [02 Sikkerhetsoversikt](./02-Security/README.md) | 20–40 min |
| 2 | [03.11 Enkel autentisering](./03-GettingStarted/11-simple-auth/README.md) | 60–120 min |
| 3 | [05 OAuth-autorisasjon](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | 60–120 min |
| 4 | [05 Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md) | 60–120 min |

Entra-øvelsen krever tenantens/programkonfigurasjon som beskrives i dens
README. Les om utformingen uten å klargjøre ressurser hvis du ikke har slik tilgang.
Grunnleggende autentisering eller en frittstående
[JWT](./00-Introduction/glossary.md#json-web-token-jwt) demonstrasjon er ikke en erstatning
for MCPs HTTP-autorisasjonsflyt.

Bruk disse støttelesetekstene etter behov. Alle hører til Sikre. Sjekklister for
bedrifter er valgfrie referanser, ikke forutsetninger for en første lokal server.

| Lesestoff eller øvelse | Nivå | Anslått tid |
| --- | --- | --- |
| [Beste praksis for sikkerhet](./02-Security/mcp-security-best-practices.md) | Middels til avansert | 30 min |
| [Sikkerhetskontroller](./02-Security/mcp-security-controls.md) | Avansert | 40 min |
| [Hurtigreferanse for beste praksis](./02-Security/mcp-best-practices.md) | Middels | 30 min |
| [Konsepter for Azure Content Safety](./02-Security/azure-content-safety.md) | Nybegynner til middels | 20 min |
| [Implementering av Azure Content Safety](./02-Security/azure-content-safety-implementation.md) (referanse for utforming) | Middels | 20 min |
| [Sammenligning av CIMD og eldre DCR](./02-Security/samples/cimd-dcr-auth/README.md) | Avansert | 60–120 min |

[CIMD](./00-Introduction/glossary.md#client-id-metadata-document-cimd) beskriver
klientmetadata; [DCR](./00-Introduction/glossary.md#dynamic-client-registration-dcr)
er det utdaterte registreringsalternativet.

**Kontrollpunkt:** Forklar [autentisering](./00-Introduction/glossary.md#authentication)
kontra [autorisasjon](./00-Introduction/glossary.md#authorization), identifiser
hvilken tjeneste et tilgangstoken er ment for, og demonstrer avvisning av en
uautorisert forespørsel i den lokale øvelsen. OAuth- og Entra-leksjonene hører
hjemme her selv om de ligger i modul 05. Gå gjennom dem på nytt før
utrullingsleksjonen og enhver integrasjon under Gå videre som er avhengig av identitet.

## Trinn 4: Ta i bruk

**Forkunnskaper:** Kontrollpunktet i Sikre. **Nivå:** Middels.
Gå tilbake til modul 03 for testing og utrulling, og bruk deretter ferdighetene i
modul 04, se på pålitelighet i modul 08, og velg en case fra modul 09.
Utrulling krever de plattformspesifikke forutsetningene som er oppgitt i leksjonen, og kan
medføre kostnader. En utrullingsutforming er ikke bevis på at et miljø er klart.

| Rekkefølge | Leksjon | Anslått tid |
| --- | --- | --- |
| 1 | [03.08 Testing](./03-GettingStarted/08-testing/README.md) | 45–90 min |
| 2 | [03.09 Utrulling](./03-GettingStarted/09-deployment/README.md) | 60–120 min |
| 3 | [04 Praktisk implementering](./04-PracticalImplementation/README.md) | 60–120 min |
| 4 | [04 Paginering](./04-PracticalImplementation/pagination/README.md) | 45–90 min |
| Valgfri øving | [04 Bufring](./04-PracticalImplementation/caching/README.md) | 30–45 min |
| 5 | [08 Beste praksis](./08-BestPractices/README.md) | 20–40 min |
| Valgfri øving | [08 Sidevogner for pålitelighet](./08-BestPractices/reliability-sidecars/README.md) | 60–120 min |
| Valgfri øving | [08 Verktøyutforming](./08-BestPractices/tool-design/README.md) | 60–90 min |
| 6 | [09 Caseoversikt](./09-CaseStudy/README.md) | 20–40 min |

Velg en case etter hovedøvelsene. Disse er alternativer, ikke et
krav om å rulle ut alle tjenestene det vises til:

| Case | Anslått tid |
| --- | --- |
| [Reisebyråer](./09-CaseStudy/travelagentsample.md) | 20–40 min |
| [Azure DevOps og YouTube](./09-CaseStudy/UpdateADOItemsFromYT.md) | 20–40 min |
| [Dokumentasjonssøk, studieplaner og integrasjon med redigeringsprogram](./09-CaseStudy/docs-mcp/README.md) | 45–90 min |
| [Azure API Management](./09-CaseStudy/apimsample.md) | 20–40 min |
| [GitHub MCP Registry](./09-CaseStudy/README.md#7-github-mcp-registry--accelerating-agentic-integration) | 20–40 min |
| [Publisering i sosiale medier](./09-CaseStudy/publora-social-publishing.md) | 20–40 min |

**Kontrollpunkt:** Kjør kontrollene for eksempelet du har valgt, forklar én forventet
feil, og identifiser kravene til eksterne tjenester og tillatelser.
Før du deler det, går du tilbake til Secure og gjentar Testing etter konfigurasjons
endringer. Fortsett til en Gå videre-gren; du trenger ikke fullføre alle grenene.

## Trinn 5: Gå videre

**Inngangsnivå:** Bruk kontrollpunktet samt forutsetningene for grenen nedenfor.
Velg emner som støtter målet ditt, i stedet for å lese alle de avanserte leksjonene
i katalogrekkefølge. [Indeksen over avanserte emner](./05-AdvancedTopics/README.md)
og [indeksen over eksempler](./05-AdvancedTopics/samples/README.md) knytter lesestoffet til
implementeringene. OAuth og Entra hører fortsatt til under Secure.

### Utvid implementeringen din

**Nivå:** Avansert. Ta utgangspunkt i den lokale serveren du har testet.
Emner som krever en leverandør, trenger legitimasjonen og ressursene som er angitt i hver
leksjon; direkte generering hos leverandøren er ikke den utdaterte MCP Sampling-funksjonen.
Velg en støttet distribusjon som er kompatibel med
Responses API og innstillinger for resonnementinnsats, til øvelsen med direkte generering. Sjekk leksjonens
forutsetninger og kostnader; lokale tester krever ikke en skykonto.

| Leksjon | Ytterligere forutsetning eller fokus | Anslått tid |
| --- | --- | --- |
| [03.10 Avansert serverbruk](./03-GettingStarted/10-advanced/README.md) | Verktøy, ressurser og ledetekster | 60–120 min |
| [03.14 Spør en bruker eller en modell (flyttet)](./03-GettingStarted/14-sampling/README.md) | Beholdt for gamle bokmerker; peker til 3.18 (spør en bruker) og 5.6 eller 3.3 (spør en modell) | 5 min |
| [03.15 MCP Apps](./03-GettingStarted/15-mcp-apps/README.md) | Kompatibel vert med støtte for Apps | 60–120 min |
| [03.16 Hva er Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md) (valgfritt – krever sky) | Azure-abonnement og et Foundry-prosjekt med en toolbox (betalte ressurser) | 30–45 min |
| [03.17 Tilstandsløse forespørsler og eksplisitte håndtak](./03-GettingStarted/17-stateless-core/README.md) | Første server/klientleksjoner; Python, TypeScript eller C# (Java- og Rust-porter dekker bare kjerneutvekslingen); ingen avhengighet av sky | 45–60 min |
| [03.18 Brukerinput over flere rundturer](./03-GettingStarted/18-multi-round-trip/README.md) | Tilstandsløse forespørsler; Python, TypeScript eller C#; ikke-sensitiv lokal input; URL-modus i Python, med en Java-klient med tilsvarende URL-modus | 45–60 min |
| [03.19 Abonnementer og endringshendelser](./03-GettingStarted/19-subscriptions/README.md) | Tilstandsløse forespørsler og hurtigbufferlab; bare Python; ingen avhengighet av sky | 30–45 min |
| [03.20 Migrer en november-peer og dokumenter hvilken protokoll som ble kjørt](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Tilstandsløse forespørsler; Python-lab, med migreringskort for Python, TypeScript, C#, Java og Rust; ingen avhengighet av sky | 60–75 min |
| [05 Azure-integrasjon](./05-AdvancedTopics/mcp-integration/README.md) | Azure-konfigurasjon for arbeid med live-tjenester | 60–120 min |
| [05 Multimodalitet](./05-AdvancedTopics/mcp-multi-modality/README.md) | Modell/leverandørstøtte for valgte medier | 60–120 min |
| [05 Vedlegg om utforming av OAuth-distribusjon](./05-AdvancedTopics/mcp-oauth2-demo/apimoauth.md) (valgfritt) | [Lokal OAuth-leksjon](./05-AdvancedTopics/mcp-oauth2-demo/README.md) og [kasusstudier](./09-CaseStudy/README.md) | 60–120 min |
| [05 Eksplisitt kontekst](./05-AdvancedTopics/mcp-root-contexts/README.md) | Ressurs-URI-er og autorisering | 60–120 min |
| [05 Ruting](./05-AdvancedTopics/mcp-routing/README.md) | Håndtering av forespørsler og verktøyskjemaer | 60–120 min |
| [05 Kall en modell direkte](./05-AdvancedTopics/mcp-sampling/README.md) | Eksplisitt konfigurasjon av modellleverandør, kostnadsgrenser og samtykke | 60–120 min |
| [05 Skalering](./05-AdvancedTopics/mcp-scaling/README.md) | Bruk lærdommene om pålitelighet og distribusjon | 60–120 min |
| [05 Sikkerhetsherding](./05-AdvancedTopics/mcp-security/README.md) | Gå først gjennom Secure på nytt | 60–120 min |
| [05 Eksempel på nettsøkeverktøy](./05-AdvancedTopics/web-search-mcp/README.md) | SerpAPI-legitimasjon for live-søk | 60–120 min |
| [05 Direktestrømming i sanntid](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Streamable HTTP og avbryting | 60–120 min |
| [05 Søk i sanntid](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Søkeprosess og håndtering av resultater | 60–120 min |
| [05 Foundry-agentintegrasjon](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Foundry-konfigurasjon for live-integrasjon | 60–120 min |
| [05 Kontekstutforming](./05-AdvancedTopics/mcp-contextengineering/README.md) | Eksplisitt kontekst og verktøyresultater | 60–120 min |
| [05 Egendefinerte transportmekanismer](./05-AdvancedTopics/mcp-transport/README.md) | Standardtransportmekanismer og JSON-RPC | 60–120 min |
| [05 Protokollfunksjoner](./05-AdvancedTopics/mcp-protocol-features/README.md) | Oppdagelse, metadata og feil | 60–120 min |
| [05 Adversarial resonnering med flere agenter](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Agentorkestrering og begrenset verktøytilgang | 60–120 min |
| [05.18 Driftet agent med Foundry Toolbox](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) (valgfritt – krever sky) | Leksjon 03.16; Azure-abonnement, et Foundry-prosjekt med en toolbox og en distribuert modell (betalte ressurser); bare Python eller .NET | 60–90 min |
| [05.19 Betautvidelser: Skills, Server Cards og Events](./05-AdvancedTopics/mcp-beta-extensions/README.md) (valgemne) | Protokollfunksjoner; bare Python; lokal Events-testressurs i poll-modus | 45–60 min |
| [05.20 Tasks-utvidelsen: returner en oppgave, ikke et løfte](./05-AdvancedTopics/mcp-tasks/README.md) | Protokollfunksjoner; Python eller C#; lokalt oppgavelager | 60–75 min |
| [05.21 Gateway-policy: autoriser forespørselen som gatewayen faktisk videresender](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Tilstandsløse forespørsler og grunnleggende OAuth; Python eller TypeScript; lokal utsteder; valgfri APIM-policy brukes ikke | 75–90 min |
| [05.22 Virksomhetsautentisering: hvem utstedte dette tokenet, og til hvem?](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Grunnleggende OAuth og [sikkerhetsleksjonen](./02-Security/README.md); Python eller TypeScript; bare lokale utstedere, ingen Entra- eller Okta-leier | 60–90 min |

### Lær av fellesskapet

**Nivå:** Middels. Ta med et konkret spørsmål eller en liten endring å diskutere.
Les 06 og deretter 07; bruk serverveiledningen som referanse, ikke som en anbefaling
av alle integrasjonene som er oppført.

| Leksjon | Anslått tid |
| --- | --- |
| [06 Bidrag fra fellesskapet](./06-CommunityContributions/README.md) | 20–40 min |
| [06 Oppdagelse er ikke det samme som tillit](./06-CommunityContributions/discover-vs-trust/README.md) | 45–60 min |
| [07 Lærdommer fra tidlig bruk](./07-LessonsfromEarlyAdoption/README.md) | 20–40 min |
| [07 Microsofts MCP-serverveiledning](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | 20–40 min |

### Bygg en komplett arbeidsflyt

**Nivå:** Middels. Følg
[forutsetningene for modul 10](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
for Python, Git, redigeringsprogrammet og de valgte nettleser/modelløvelsene.
Fullfør disse labene i rekkefølge:

| Lab | Anslått tid |
| --- | --- |
| [10.1 Utforsk modeller og agenter](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | 45–90 min |
| [10.2 Koble til en nettleseragent](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | 45–90 min |
| [10.3 Bygg en værserver](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | 45–90 min |
| [10.4 Automatiser en utviklingsarbeidsflyt](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | 45–90 min |

### Legg til databasehenting

**Nivå:** Avansert. Bruk
[oversikten over database- og RAG-laben](./11-MCPServerHandsOnLabs/README.md)
til å velge frakoblede øvelser eller konfigurert PostgreSQL/Azure-arbeid.
Lær om [RAG](./00-Introduction/glossary.md#retrieval-augmented-generation-rag)
og [innebygginger](./00-Introduction/glossary.md#embedding) som applikasjonskonsepter,
ikke som ekstra MCP-primitiver. Følg labene i rekkefølge; de bygger én applikasjon.

| Lab | Anslått tid |
| --- | --- |
| [11.00 Introduksjon](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | 45–90 min |
| [11.01 Arkitektur](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | 45–90 min |
| [11.02 Sikkerhet](./11-MCPServerHandsOnLabs/02-Security/README.md) | 45–90 min |
| [11.03 Oppsett](./11-MCPServerHandsOnLabs/03-Setup/README.md) | 45–90 min |
| [11.04 Database](./11-MCPServerHandsOnLabs/04-Database/README.md) | 45–90 min |
| [11.05 MCP-server](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | 45–90 min |
| [11.06 Verktøy](./11-MCPServerHandsOnLabs/06-Tools/README.md) | 45–90 min |
| [11.07 Semantisk søk](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | 45–90 min |
| [11.08 Testing](./11-MCPServerHandsOnLabs/08-Testing/README.md) | 45–90 min |
| [11.09 VS Code](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | 45–90 min |
| [11.10 Distribusjon](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | 45–90 min |
| [11.10 Valgfritt: to reelle replikaer](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | 45–60 min |
| [11.11 Overvåking](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | 45–90 min |
| [11.12 Beste praksis](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | 45–90 min |

### Utforsk en annen vert

**Nivå:** Middels. Bruk
[verktøyoversikten](./12-tooling/README.md) og kontroller vertens støttede
protokollversjon og tillatelsesmodell før du kobler til en server.

| Leksjon | Anslått tid |
| --- | --- |
| [12.01 MCP i GitHub Copilot-appen](./12-tooling/01-copilot-app/README.md) | 45–90 min |

**Kontrollpunkt:** Forklar hva den valgte grenen tilfører, gjenskap den lokale
øvelsen der den er tilgjengelig, og skill lokale testressurser fra live-leverandørens
atferd. Gå tilbake til Testing og Secure når du endrer transportmekanismer,
legitimasjon, datatilgang eller sideeffekter.

## Fortsett å lære

Bruk [ordlisten](./00-Introduction/glossary.md) for definisjoner,
[den offisielle MCP-dokumentasjonen](https://modelcontextprotocol.io/) for protokoll
veiledning, og [MCP-organisasjonen på GitHub](https://github.com/modelcontextprotocol)
for utvikling av SDK-er og spesifikasjonen.

Hvis du vil bidra med en liten forbedring, følger du
[Bidrag fra fellesskapet](./06-CommunityContributions/README.md).
Læreplanen inneholder språkspesifikke eksempler, kildeillustrasjoner og
automatisk genererte oversettelser; bruk den engelske leksjonen og dens eksempel
README som utgangspunkt for en endring i kildekoden.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->