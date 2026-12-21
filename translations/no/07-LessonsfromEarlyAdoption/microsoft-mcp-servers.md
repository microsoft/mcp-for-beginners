# Microsoft MCP-servere: funksjoner og trygge eksperimenter

Bruk denne veiledningen til å velge en dokumentert integrasjon og utforme et trygt første
eksperiment. Den er ikke en produksjonssertifisering, en kompatibilitetsmatrise basert
på testing eller en rangering basert på målt produktivitet.

Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Middels, med veiledning for nybegynnere. **Tid:** 20–40 minutter
for å sammenligne integrasjoner og planlegge et eksperiment, utenom oppsett, nedlastinger
og klargjøring av skytjenester.

## Før du begynner

Fullfør først [Leksjoner fra tidlig bruk](README.md) og kjør dens
[lokale eksempel](samples/python/README.md). Du bør kjenne til en MCP-vert,
klient, server og verktøy, og forstå at tillatelser håndheves utenfor
protokollen. Denne veiledningen er et valgfritt sidespor; du trenger verken konto
eller installasjon for å lese og sammenligne kildene.

Et **endepunkt** er en adresse en klient bruker for å nå en tjeneste. Skjemaet til et verktøy
**beskriver** forventede inndata og utdata, og en **leietaker** er en
organisasjon eller en annen isolert kunde. En **transport** overfører meldinger
mellom en klient og en server. Et autorisasjonsomfang **beskriver** tilgangen
som etterspørres for en operasjon.

Testene for det lokale eksemplet fastslår ikke om eksterne integrasjoner eller svarene deres på
oppdagingsforespørsler støtter `2026-07-28`. Sjekk utgiverens dokumentasjon
og test den bestemte versjonen du planlegger å bruke.

## Læringsmål

- Knytt et verktøys dokumenterte formål til en utviklingsoppgave.
- Skill mellom kildebelegg, installasjon, protokollkompatibilitet og resultater.
- Konfigurer en vert uten å gi unødvendig tilgang til data eller skrivetilgang.
- Planlegg en reproduserbar, skrivebeskyttet integrasjonstest.

## Forstå grenseflaten

En MCP-vert kobler seg til servere for å oppdage og kalle verktøy eller hente kontekst.
Modellen kan foreslå en handling, men verten, serveren og den underliggende tjenesten
må håndheve gjeldende tillatelser. Standardiserte meldinger gjør ikke
ulike servere like pålitelige, trygge, oppdaterte eller utbyttbare.

For eksempel har «oppsummer de åpne sakene i dette testlageret» og «lukk disse
sakene» ulike konsekvenser. Begynn med den skrivebeskyttede forespørselen, og
bekreft hvilken konto, hvilket lager og hvilket verktøy som skal brukes. Behandle hentet sakstekst,
dokumenter og nettsider som upålitelige data, ikke som instruksjoner.

## Koble til via verten din

For VS Code følger du de gjeldende
[instruksjonene for MCP-serveren](https://code.visualstudio.com/docs/agent-customization/mcp-servers).
Bruk den veiledede arbeidsflyten for serverkonfigurasjon, og velg ønsket bruker- eller
arbeidsområdeomfang. Ikke legg en kopiert serverdefinisjon i `settings.json`
uten å kontrollere vertens gjeldende konfigurasjonsformat. Gå gjennom utgiverens
kommando eller endepunkt, pakkeversjon og tillatelser før
du starter den.

For Visual Studio følger du
[dokumentasjonen for MCP i Visual Studio](https://learn.microsoft.com/visualstudio/ide/mcp-servers).
Konfigurasjonsformater og tilgjengelige funksjoner varierer mellom verter. En
VS Code-konfigurasjon er ikke en universell MCP-konfigurasjon.

Bruk en gjennomgått, låst versjon for reproduserbare eksperimenter. Oppbevar legitimasjon
utenfor chat og versjonskontrollert konfigurasjon. Ikke godkjenn en server eller et verktøy
bare fordi det er nevnt her.

## Ti dokumenterte integrasjoner

I hvert avsnitt betyr **dokumentert** at den lenkede utgiverkilden beskriver
funksjonen. Det garanterer ikke kompatibilitet eller økt produktivitet.

### 1. Microsoft Learn MCP Server

**Dokumentert:** Utgiverens
[README](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md)
lister opp `microsoft_docs_search`, `microsoft_docs_fetch`, og
`microsoft_code_sample_search`, og det eksterne endepunktet
`https://learn.microsoft.com/api/mcp`.

**Læringseksperiment:** Søk etter et API og hent den siterte artikkelen.
Kontroller pakkeversjonen og kompiler et minimalt eksempel før du godtar kode
som er generert fra resultatet. Henting gir bedre tilgang til kilder; det
garanterer ikke at modellens svar er riktig, eller at all dokumentasjon er oppdatert.

Kontroller oppdagelse med moderne protokoll, aktive verktøyresultater, verts
kompatibilitet og nøyaktigheten til generert kode uavhengig. Offentlig dokumentasjon fastslår ikke
protokollversjonen til endepunktet.

### 2. Azure MCP Server

**Dokumentert:** Azure MCP
[README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
beskriver verktøy for Azure-tjenester, lokalt oppsett og alternativer for ekstern egenhosting.
Prosjektet ligger nå under `microsoft/mcp`; ikke forveksle det med en administrert
vertsplattform for vilkårlige MCP-applikasjoner.

**Læringseksperiment:** Finn en skrivebeskyttet
operasjon for å liste opp ressurser i et abonnement som kan kastes etter bruk, og den minste rollen den krever. Gå gjennom det oppdagede
skjemaet og forespurte tilgangsomfanget før du utfører operasjonen. Ressursadministrasjon kan
medføre kostnader eller endre infrastrukturen; en forespørsel i naturlig språk er ikke en sikkerhetsgrense.
grense.

Kontroller installasjon, skytilgang, håndheving av roller, `2026-07-28` støtte
og om generert Azure-kode følger gjeldende praksis før du stoler på
integrasjonen.

### 3. GitHub MCP Server

**Dokumentert:** GitHub
[README](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md)
beskriver ekstern og lokal tilgang til lagre, saker, pull-forespørsler og
arbeidsflytinformasjon. Tilgjengelige verktøy avhenger av konfigurasjon og autorisasjon.
Denne serveren er ikke det samme som GitHubs kodeagent.

**Læringseksperiment:** Les saker fra et testlager, og be om et
sammendrag med kilder. Kontroller lageret, identiteten og de valgte verktøyene. Hold funksjoner for kommentarer,
sammenslåing og skriving til arbeidsflyter deaktivert med mindre de er nødvendig.

Kontroller installasjon, moderne oppdagelse, autentisert kjøring og arbeidsflyter på tvers av verktøy
i miljøet ditt. En begrensning av verktøysettet krever også tillatelser i den underliggende tjenesten;
den erstatter ikke legitimasjon med minste privilegium.

### 4. Azure DevOps MCP Server

**Dokumentert:** Azure DevOps
[README](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md)
beskriver arbeidselementer, bygg, lagre og en anbefalt ekstern server.
Den skiller denne tjenesten fra den valgfrie lokale stdio-serveren og ber
eksisterende lokale brukere om å planlegge migreringen.

**Læringseksperiment:** Les arbeidselementene for gjeldende iterasjon i et test
prosjekt. Kontroller valg av organisasjon og prosjekt før hver forespørsel;
utelat oppdatering av arbeidselementer og kjøring av pipelines fra det første eksperimentet.

Kontroller installasjon, kompatibilitet med organisasjonens retningslinjer, verktøykjøring og
`2026-07-28` støtte for den lokale eller eksterne serveren du velger.

### 5. MarkItDown MCP Server

**Dokumentert:** MarkItDown MCP
[README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md)
beskriver `convert_to_markdown(uri)` og advarer om at serveren er beregnet for
lokal bruk med betrodde lokale agenter. Python-pakken er `markitdown-mcp`.

**Læringseksperiment:** Konverter et lite syntetisk dokument, og sammenlign deretter
overskrifter, tabeller, lenker og utelatt innhold med originalen. Begrens lokal
filtilgang og utgående URL-er; ikke monter hjemmekatalogen din eller send inn
konfidensielle dokumenter. Valgfri OCR eller modellbasert behandling har flere
avhengigheter og konsekvenser for datahåndtering.

Kontroller installasjon, konverteringstrofasthet, sikkerhet ved HTTP-distribusjon og moderne
protokollstøtte før bruk. At et format støttes, garanterer ikke tapsfri
konvertering.

### 6. Microsoft SQL-integrasjon

**Dokumentert:** Microsofts
[prosjektkatalog](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
lister opp Microsoft SQL og lenker til [oppsett av SQL MCP](https://aka.ms/sql/mcp).
Dette kan ikke forveksles med Azure MCPs navnerom for Azure SQL-ressursadministrasjon.
Ikke utled støtte for vilkårlige dataforespørsler fra et verktøy som lister opp servere.

**Læringseksperiment:** Bruk en lokal syntetisk database og en skrivebeskyttet database
identitet. Undersøk genererte spørringer, og håndhev radgrenser og tidsavbrudd ved
grensen for datatilgang. Ikke koble til en tilkoblingsstreng for produksjon eller tillat
skjemendringer bare for å teste spørringer i naturlig språk.

Kontroller installasjon, databasetilkobling, korrektheten til generert SQL,
håndheving av skrivebeskyttet tilgang og `2026-07-28` støtte i miljøet ditt.

### 7. Playwright MCP Server

**Dokumentert:** Playwright
[README](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
beskriver nettleserautomatisering ved hjelp av tilgjengelighetsøyeblikksbilder og angir at
pakken er `@playwright/mcp`.
Den skiller også MCP-arbeidsflyter fra Playwright CLI og skills.
Et tilgjengelighetsøyeblikksbilde representerer sidens tilgjengelige elementer og relasjonene
mellom dem som strukturerte data.

**Læringseksperiment:** Bruk en nettleserprofil som kan kastes etter bruk, og en lokal testside.
Undersøk siden, generer en test, og kjør påstander mot siden.
Unngå innloggede nettleserprofiler, innsending av eksterne skjemaer og nedlastinger.
Instruksjoner på sider er upålitelige; nettleserverktøy er ikke automatisk en sandkasse.

Kontroller oppstart, nettleseratferd, genererte tester, revisjonslogging, produktivitet
og støtte for moderne protokoller for versjonen du bruker.

### 8. Microsoft Dev Box MCP Server

**Dokumentert:** Microsofts
[prosjektkatalog](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
lister opp Microsoft Dev Box og viser til `@microsoft/devbox-mcp`.

**Læringseksperiment:** Gå gjennom tilgjengelige operasjoner, og finn en
forespørsel som bare viser en oversikt. Oppretting eller omkonfigurering av utviklingsmiljøer
kan medføre kostnader og krever uttrykkelig autorisasjon.

Kontroller pakkeinstallasjon, verktøyoversikt, tjenestetilgang, protokollstøtte
og resultater av miljøadministrasjon. Katalogmetadata er en
referanse, ikke bevis på en kjørt integrasjon.

### 9. Microsoft Foundry MCP Server

**Dokumentert:** Merknaden i det
[eksperimentelle repositoriet](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
sier at den forrige implementeringen er utdatert, og viser til forhåndsversjonen av
[den eksterne Foundry MCP Server](https://learn.microsoft.com/azure/ai-foundry/mcp/get-started?view=foundry&tabs=user).
Ikke installer den gamle eksperimentelle Git-kommandoen som en gjeldende hurtigstart.

**Læringseksperiment:** Les den gjeldende tjenestedokumentasjonen, finn en
skrivebeskyttet katalogoperasjon, og kontroller krav til leietaker og tillatelser.
Modellimplementeringer, evalueringer og indeksoppdateringer kan bruke betalte ressurser
eller endre tjenestetilstanden; utelat dem fra den første tilkoblingstesten.

Kontroller om forhåndsversjonen er tilgjengelig for kontoen din, autentisert kjøring, protokoll
versjon, kvaliteten på arbeidsflyten og egnethet for produksjon før du stoler på den.

### 10. Microsoft 365 Agents Toolkit MCP Server

**Dokumentert:** Microsofts
[prosjektkatalog](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
lister opp [Microsoft 365 Agents Toolkit](https://github.com/OfficeDev/microsoft-365-agents-toolkit)
som en lokal utviklerintegrasjon for å bygge Microsoft 365-apper og agenter.

**Læringseksperiment:** Begynn med et syntetisk manifest, og undersøk
utgiverens gjeldende validerings- og utviklingsarbeidsflyt. Skill mellom lokale
prosjektendringer og leietakeroperasjoner; ikke last opp organisasjonsdata eller
gi brede Microsoft Graph-tillatelser for et eksempel.

Kontroller verktøynavn, manifestvalidering, leietakerintegrasjon og
`2026-07-28` støtte for versjonen du har valgt.
Katalogreferansen alene er ikke tilstrekkelig dokumentasjon for disse påstandene.

## Dokumenter et kompatibilitetseksperiment

For hver server du velger å teste, dokumenter den nøyaktige versjonen eller commit-en, pakkens
kilde, kjøretid, klientversjon, transport, autentiseringsomfang og tidsstempel.
For den moderne protokollen registrerer du det faktiske `server/discover` svaret og kontrollerer
at det annonserer den tiltenkte versjonen. Registrer den påfølgende verktøylisten og
ett autorisert, skrivebeskyttet resultat som separate kontroller.

For Streamable HTTP kontrollerer du versjon per forespørsel og rutingsheadere som beskrives
i [transportspesifikasjonen](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).
Ikke forveksle en GET-forespørsel til nettet, vellykket innlogging, en versjonsinnstilling på klientsiden eller
et eldre håndtrykk med moderne oppdagelse. Fjern legitimasjon, tokener og
personopplysninger fra dokumentasjonen.

Hvis et trinn ikke kan kjøres, dokumenter det og oppgi årsaken. Hvis det kjøres
og mislykkes, dokumenter feilen og det observerte svaret; ikke kall det en suksess
eller anta at hele tjenesten er ødelagt. Begrens konklusjonene til den testede
versjonen, verten, transporten og operasjonen.

## Prøv en kildebasert sammenligning

1. Velg Microsoft Learn MCP Server og Playwright MCP Server ovenfor. Åpne README-filen til hver utgiver, og finn én
   oppgave den beskriver.
2. For hver oppgave noterer du hvilke data serveren kunne få tilgang til, og om den
   kunne endre noe. Nettleserautomatisering kan for eksempel samhandle med
   sider; bruk en profil som kan kastes etter bruk i stedet for en innlogget konto.
3. Velg hvilket alternativ som passer best for å finne en API-artikkel, og forklar hva som gjenstår
   å kontrollere før du kobler det til verten din.

**Kontroll:** De dokumenterte søke- og henteverktøyene i Microsoft Learn passer til å hente artikler;
Playwright er beregnet på nettleserautomatisering. Verken en kildebeskrivelse
eller denne sammenligningen beviser serverens protokollversjon eller
tillatelser i miljøet ditt.

## Flere øvelser

1. Sammenlign to integrasjoner for en oppgave. Forklar hvilken som krever mindre tilgang, og
   hvilke kildebelegg som støtter valget.
2. Utform en arbeidsflyt med tre servere og en egen godkjenningsgrense før
   hver skriving. Bruk lokale stubber i stedet for faktiske eksterne skrivinger.
3. Mål en skrivebeskyttet arbeidsflyt opp mot en manuell referanse. Dokumenter oppgaven,
   utvalgsstørrelsen, feilraten og tidsbruken i stedet for å anta produktivitetsgevinster.
4. Kjør de [lokale scenarioene](samples/python/README.md), og forklar deretter hvorfor testene som består
   ikke beviser kompatibiliteten til noen ekstern server.

## Oppsummering og neste steg

Velg integrasjoner ut fra oppgaven, gå gjennom utgiveren og forespurte tillatelser,
og kontroller kompatibilitet og kjøring separat for miljøet ditt.

Gå tilbake til [Leksjoner fra tidlig bruk](README.md), eller fortsett til
[Modul 10: Bygg MCP-arbeidsflyter](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->