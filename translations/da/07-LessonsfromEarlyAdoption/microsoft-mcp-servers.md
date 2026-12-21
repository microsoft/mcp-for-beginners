# Microsoft MCP-servere: funktioner og sikre eksperimenter

Brug denne vejledning til at vælge en dokumenteret integration og udforme et sikkert første
eksperiment. Den er ikke en produktionscertificering, en kompatibilitetsmatrix baseret
på afprøvning eller en rangordning baseret på målte produktivitetsgevinster.

Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Mellemniveau med vejledning, der er velegnet til begyndere. **Tid:** 20–40 minutter
til at sammenligne integrationer og planlægge et eksperiment, eksklusive opsætning, downloads
og klargøring af cloudressourcer.

## Før du går i gang

Gennemfør først [Lektioner fra tidlig indførelse](README.md) og kør dens
[lokale eksempel](samples/python/README.md). Du bør kunne genkende en MCP-vært,
klient, server og værktøj samt forstå, at tilladelser håndhæves uden for
protokollen. Denne vejledning er et valgfrit sidespor; det kræver hverken en konto eller installation at læse og sammenligne
kilderne.

Et **endpoint** er en adresse, som en klient bruger til at få adgang til en tjeneste. Et værktøjs
**skema** beskriver dets forventede input og output, og en **tenant** er en
organisation eller en anden isoleret kunde. En **transport** overfører meddelelser
mellem en klient og en server. Et autorisations- **scope** beskriver den adgang, der
anmodet om til en handling.

Testene af det lokale eksempel fastslår ikke, om eksterne integrationer eller deres
opdagelsessvar understøtter `2026-07-28`. Tjek udgiverens dokumentation
og afprøv den specifikke version, du planlægger at bruge.

## Læringsmål

- Sammenhold et værktøjs dokumenterede formål med en udviklingsopgave.
- Skeln mellem kildedokumentation, installation, protokolkompatibilitet og resultater.
- Konfigurer en vært uden at give unødvendig adgang til data eller skriveadgang.
- Planlæg en reproducerbar integrationskontrol, der kun læser data.

## Forstå afgrænsningen

En MCP-vært opretter forbindelse til servere for at finde og kalde værktøjer eller hente kontekst.
Modellen kan foreslå en handling, men værten, serveren og den bagvedliggende tjeneste
skal håndhæve de relevante tilladelser. Standardiserede meddelelser gør ikke
forskellige servere lige troværdige, sikre, opdaterede eller udskiftelige.

For eksempel har »opsummér de åbne problemer i dette testlager« og »luk disse
problemer« forskellige konsekvenser. Begynd med den skrivebeskyttede anmodning, og
bekræft, hvilken konto, hvilket lager og hvilket værktøj der skal bruges. Behandl hentet tekst fra problemer,
dokumenter og websider som utroværdige data, ikke som instruktioner.

## Opret forbindelse via din vært

Følg den aktuelle vejledning for
[MCP-serveren](https://code.visualstudio.com/docs/agent-customization/mcp-servers).
i VS Code. Brug den guidede arbejdsgang til serverkonfiguration, og vælg det tilsigtede bruger- eller
arbejdsområdeomfang. Indsæt ikke en kopieret serverdefinition i `settings.json`
uden at kontrollere værtens aktuelle konfigurationsformat. Gennemgå udgiverens
kommando eller endpoint, pakkeversion og tilladelser, før du
starter den.

Følg
[Visual Studios MCP-dokumentation](https://learn.microsoft.com/visualstudio/ide/mcp-servers).
for Visual Studio. Konfigurationsformater og tilgængelige funktioner varierer mellem værter; en
VS Code-konfiguration er ikke en universel MCP-konfiguration.

Brug en gennemgået, fastlåst udgivelse, så eksperimenterne kan reproduceres. Opbevar legitimationsoplysninger
uden for chat og versionsstyret konfiguration. Godkend ikke en server eller et værktøj
blot fordi det er nævnt her.

## Ti dokumenterede integrationer

I hvert afsnit betyder **dokumenteret** at den tilknyttede udgiverkilde beskriver
funktionen. Det garanterer ikke kompatibilitet eller produktivitetsgevinster.

### 1. Microsoft Learn MCP Server

**Dokumenteret:** Udgiverens
[README](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md)
opregner `microsoft_docs_search`, `microsoft_docs_fetch`, og
`microsoft_code_sample_search`samt det eksterne endpoint
`https://learn.microsoft.com/api/mcp`.

**Læringseksperiment:** Søg efter et API, og hent den citerede artikel.
Tjek pakkeversionen, og kompiler et minimalt eksempel, før du accepterer kode
genereret ud fra resultatet. Hentning giver bedre adgang til kilder; det
garanterer ikke, at modellens svar er korrekt, eller at al dokumentation er opdateret.

Kontrollér uafhængigt moderne protokolopdagelse, aktuelle værktøjsresultater, kompatibilitet med værten og
nøjagtigheden af genereret kode. Offentlig dokumentation fastslår ikke
endpointets protokolversion.

### 2. Azure MCP Server

**Dokumenteret:** Azure MCP
[README-filen](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
beskriver Azure-tjenesteværktøjer, lokal opsætning og muligheder for selvhosting eksternt.
Projektet ligger nu under `microsoft/mcp`; forveksl det ikke med en administreret
hostingplatform til vilkårlige MCP-programmer.

**Læringseksperiment:** Find en skrivebeskyttet handling til
ressourceoversigter i et abonnement til engangsbrug. Gennemgå det fundne
skema og det anmodede scope, før du kalder handlingen. Administration af ressourcer kan
medføre omkostninger eller ændre infrastruktur; en anmodning på naturligt sprog er ikke en sikkerheds-
grænse.

Kontrollér installation, cloudadgang, rollebaseret håndhævelse, `2026-07-28` understøttelse
og om genereret Azure-kode følger gældende praksis, før du stoler på
integrationen.

### 3. GitHub MCP Server

**Dokumenteret:** GitHubs
[README](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md)
beskriver ekstern og lokal adgang til lagre, problemer, pullanmodninger og
workflowoplysninger. De tilgængelige værktøjer afhænger af konfiguration og autorisation.
Denne server er ikke det samme som GitHubs kodeagent.

**Læringseksperiment:** Læs problemer fra et lager til engangsbrug, og bed om et
resumé med henvisninger. Kontrollér lageret, identiteten og de valgte værktøjer. Hold funktioner til kommentarer,
fletning og skrivning til workflows deaktiveret, medmindre der er et særskilt behov for dem.

Kontrollér installation, moderne opdagelse, godkendt udførelse og workflows på tværs af værktøjer
i dit miljø. Begrænsninger af værktøjssættet kræver også tilladelser i den bagvedliggende tjeneste; de
erstatter ikke legitimationsoplysninger med mindst mulige privilegier.

### 4. Azure DevOps MCP Server

**Dokumenteret:** Azure DevOps
[README-filen](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md)
beskriver arbejdselementer, builds, lagre og en anbefalet ekstern server.
Den skelner mellem denne tjeneste og den valgfrie lokale stdio-server og råder
eksisterende lokale brugere til at planlægge en migrering.

**Læringseksperiment:** Læs arbejdselementerne for den aktuelle iteration i et test-
projekt. Kontrollér valg af organisation og projekt før hver anmodning;
udelad opdateringer af arbejdselementer og pipelinekørsel fra det første eksperiment.

Kontrollér installation, kompatibilitet med organisationspolitikker, værktøjskørsel og
`2026-07-28` understøttelse af den lokale eller eksterne server, du vælger.

### 5. MarkItDown MCP Server

**Dokumenteret:** MarkItDown MCP
[README-filen](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md)
beskriver `convert_to_markdown(uri)` og advarer om, at serveren er beregnet til
lokal brug med betroede lokale agenter. Dens Python-pakke er `markitdown-mcp`.

**Læringseksperiment:** Konvertér et lille syntetisk dokument, og sammenlign derefter
overskrifter, tabeller, links og udeladt indhold med originalen. Begræns lokal
filadgang og eksterne URL'er; tilknyt ikke din hjemmemappe, og indsend ikke
fortrolige dokumenter. Valgfri OCR eller modelbaseret behandling medfører yderligere
afhængigheder og konsekvenser for datahåndtering.

Kontrollér installation, konverteringens nøjagtighed, sikkerheden ved HTTP-udrulning og moderne
protokolunderstøttelse før brug. Understøttelse af et format garanterer ikke en tabsfri
konvertering.

### 6. Microsoft SQL-integration

**Dokumenteret:** Microsofts
[projektoversigt](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
opregner Microsoft SQL og linker til [opsætning af SQL MCP](https://aka.ms/sql/mcp).
. Dette kan ikke sidestilles med Azure MCP's navnerum til administration af Azure SQL-ressourcer. Udled ikke understøttelse af vilkårlige dataforespørgsler af et værktøj til visning af serverlister.
Læringseksperiment

**Brug en lokal syntetisk database og en skrivebeskyttet database-:** identitet. Gennemgå genererede forespørgsler, og håndhæv rækkegrænser og tidsgrænser ved
grænsen for dataadgang. Tilslut ikke en produktionsforbindelsesstreng, og tillad ikke
ændringer af skemaet blot for at teste forespørgsler på naturligt sprog.
Kontrollér installation, databaseforbindelse, korrektheden af genereret SQL,

håndhævelse af skrivebeskyttelse og
understøttelse `2026-07-28` i dit miljø.

### 7. Playwright MCP Server

**Dokumenteret:** Playwright MCP
[README-filen](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
beskriver browserautomatisering ved hjælp af tilgængelighedssnapshots og angiver, at
pakken er `@playwright/mcp`.
. Den skelner også mellem MCP-workflows og Playwright CLI og færdigheder.
Et tilgængelighedssnapshot repræsenterer sidens tilgængelige elementer og deres
relationer som strukturerede data.

**Læringseksperiment:** Brug en midlertidig browserprofil og en lokal testside.
Undersøg siden, generér en test, og kør påstande mod siden.
Undgå browserprofiler, hvor du er logget ind, indsendelse af eksterne formularer og downloads.
Sideinstruktioner er utroværdige; browserværktøjer er ikke automatisk en sandkasse.

Kontrollér opstart, browseradfærd, genererede tests, revisionslogning, produktivitetseffekter
og moderne protokolunderstøttelse for den version, du bruger.

### 8. Microsoft Dev Box MCP Server

**Dokumenteret:** Microsofts
[projektoversigt](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
opregner Microsoft Dev Box og henviser til `@microsoft/devbox-mcp`.

**Læringseksperiment:** Gennemgå de tilgængelige handlinger, og identificér en
anmodning, der kun viser en oversigt. Oprettelse eller omkonfigurering af udviklingsmiljøer
kan medføre omkostninger og kræver udtrykkelig autorisation.

Kontrollér pakkeinstallation, værktøjsoversigt, adgang til tjenesten, protokolunderstøttelse
og resultater af miljøadministrationen. Oplysningerne i oversigten udgør en
reference, ikke en afprøvet integration.

### 9. Microsoft Foundry MCP Server

**Dokumenteret:** Bemærkningen i
[det eksperimentelle arkiv](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
siger, at den tidligere implementering er forældet, og henviser til den
[eksterne forhåndsvisning af Foundry MCP Server](https://learn.microsoft.com/azure/ai-foundry/mcp/get-started?view=foundry&tabs=user).
. Installér ikke den gamle eksperimentelle Git-kommando, som kræver Git, som en aktuel hurtigstart.

**Læringseksperiment:** Læs den aktuelle tjenestedokumentation, find en
skrivebeskyttet kataloghandling, og kontrollér krav til tenant og tilladelser.
Modelinstallationer, evalueringer og indeksopdateringer kan bruge betalte ressourcer
eller ændre tjenestens tilstand; udelad dem fra den første forbindelsestest.

Kontrollér, om forhåndsvisningen er tilgængelig for din konto, samt godkendt udførelse, protokol-
version, workflowkvalitet og egnethed til produktion, før du stoler på den.

### 10. Microsoft 365 Agents Toolkit MCP Server

**Dokumenteret:** Microsofts
[projektoversigt](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
opregner [Microsoft 365 Agents Toolkit](https://github.com/OfficeDev/microsoft-365-agents-toolkit)
som en lokal udviklerintegration til at bygge Microsoft 365-apps og agenter.

**Læringseksperiment:** Begynd med et syntetisk manifest, og undersøg
udgiverens aktuelle validerings- og udviklingsworkflow. Skeln mellem ændringer i det lokale
projekt og handlinger i en tenant; upload ikke organisationsdata, og
giv ikke brede Microsoft Graph-tilladelser til et eksempel.

Kontrollér værktøjsnavne, manifestvalideringens adfærd, tenantintegration og
`2026-07-28` understøttelse af den valgte udgivelse.
Henvisningen i oversigten alene er ikke tilstrækkeligt belæg for disse påstande.

## Registrér et kompatibilitetseksperiment

For hver server, du vælger at teste, skal du registrere den præcise udgivelse eller commit, pakkens
kilde, runtime, klientversion, transport, godkendelsesomfang og tidsstempel.
For den moderne protokol skal du indfange det faktiske `server/discover` svar og kontrollere
at det annoncerer den tilsigtede version. Registrér den efterfølgende værktøjsliste og
ét godkendt, skrivebeskyttet resultat som separate kontroller.

Ved Streamable HTTP skal du kontrollere versions- og routingsheadere for hver anmodning, som er beskrevet
i [transportspecifikationen](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).
. Forveksl ikke en GET-anmodning til nettet, vellykket login, en versionsindstilling på klientsiden eller
et ældre håndtryk med moderne opdagelse. Fjern legitimationsoplysninger, tokens og
personoplysninger fra dokumentationen.

Hvis et trin ikke kan køres, skal du registrere det og angive årsagen. Hvis det køres
og fejler, skal du registrere fejlen og det observerede svar; omdøb det ikke til en succes,
og antag ikke, at hele tjenesten er defekt. Begræns konklusionerne til den testede
udgivelse, vært, transport og handling.

## Prøv en kildebaseret sammenligning

1. Vælg Microsoft Learn MCP Server og Playwright MCP Server ovenfor. Åbn hver
   udgivers README, og find en opgave, den beskriver.
2. Skriv for hver opgave ned, hvilke data serveren kan få adgang til, og om den
   kan ændre noget. Browserautomatisering kan for eksempel påvirke
   sider; brug en midlertidig profil i stedet for en konto, hvor du er logget ind.
3. Vælg den bedste løsning til at finde en API-artikel, og forklar, hvad der stadig skal
   kontrolleres, før du forbinder den med din vært.

**Kontrol:** Microsoft Learns dokumenterede søge- og hentningsværktøjer egner sig til at hente artikler;
Playwright er beregnet til browserautomatisering. Hverken en kildebeskrivelse
eller denne sammenligning beviser serverens protokolversion eller
tilladelser i dit miljø.

## Yderligere øvelser

1. Sammenlign to integrationer til en opgave. Forklar, hvilken der kræver mindre adgang, og
   hvilken kildedokumentation der underbygger valget.
2. Udform et workflow med tre servere og en separat godkendelsesgrænse før
   hver skrivehandling. Brug lokale stubs i stedet for reelle eksterne skrivehandlinger.
3. Mål et skrivebeskyttet workflow op mod en manuel baseline. Registrér opgaven,
   stikprøvestørrelsen, fejlprocenten og tidsforbruget i stedet for at antage produktivitetsgevinster.
4. Kør de [lokale scenarier](samples/python/README.md), og forklar derefter, hvorfor deres
   beståede tests ikke beviser, at en ekstern server er kompatibel.

## Opsummering og næste skridt

Vælg integrationer ud fra opgaven, gennemgå deres udgiver og de anmodede tilladelser,
og kontrollér kompatibilitet og udførelse hver for sig i dit miljø.

Gå tilbage til [Lektioner fra tidlig indførelse](README.md), eller fortsæt til
[Modul 10: Byg MCP-workflows](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->