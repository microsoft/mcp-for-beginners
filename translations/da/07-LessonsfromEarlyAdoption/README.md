# Erfaringer fra tidlig ibrugtagning

[![Video, der introducerer erfaringer fra de første MCP-brugere](../../../translated_images/da/08.980bb2babbaadd8a.webp)](https://youtu.be/jds7dSmNptE)

Brug den versionsbestemte kilde nedenfor, hvis videoen viser ældre SDK-syntaks.

MCP standardiserer adgangen til værktøjer, ressourcer og prompts. Det vælger ikke en
model, håndhæver ikke branchespecifik compliance og gør ikke i sig selv handlinger med værktøjer sikre.
Dette modul adskiller **illustrative læringsscenarier** fra **dokumenterede
eksterne projekter**, og omsætter derefter scenarierne til en kørbar lokal applikation.

Denne lektion retter sig mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Mellemniveau med vejledning, der også er velegnet til begyndere. **Tid:** 20–40 minutter
til kernedelen af lektionen og den lokale øvelse, eksklusive opsætning og downloads. De
valgfrie projekter tager længere tid.

## Før du begynder

Fortsæt fra [Modul 06: Fællesskab og bidrag](../06-CommunityContributions/README.md).
Gennemgå begreberne, og sørg for at vide, hvordan en vært, klient, server, værktøj, ressource og
prompt hænger sammen.
Hvis begreberne er ukendte, kan du genbesøge [Grundlæggende begreber](../01-CoreConcepts/README.md).
Den lokale øvelse kræver Python og en terminal; dens
[installationsvejledning](samples/python/README.md) angiver versionerne. Du behøver ingen cloud-
konto eller rigtige kundedata.

I denne lektion er en **testfixture** faste testdata, **modelrouting** betyder
at vælge, hvilken modeludbyder der håndterer en anmodning, og **autorisation** betyder
at kontrollere, om en identitet har tilladelse til at udføre en handling.
Et **SDK** er et softwareudviklingskit, et **skema** beskriver strukturen af
data, og en **transport** overfører meddelelser mellem en klient og en server.
**JSON-RPC** er det meddelelsesformat, MCP bruger til anmodninger, svar og
notifikationer; **metadata** er yderligere oplysninger, der er knyttet til en meddelelse.
En **cache** gemmer resultater midlertidigt til genbrug; en **tenant** er en
organisation eller en anden isoleret kunde.

Følg denne rækkefølge: Kør den lokale klient, læs de tre scenarier, afprøv din
forståelse, og vælg derefter, om du vil undersøge
[Microsofts servervejledning](microsoft-mcp-servers.md). Vejledningen er en valgfri
afstikker, før du fortsætter til [Modul 10: Byg MCP-arbejdsgange](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

## Læringsmål

Når du er færdig med dette modul, kan du:

- Analysere krav til integrationer for kundesupport, sundhedsvæsen og finans.
- Bygge og afprøve en MCP-applikation med værktøjer, ressourcer og prompts.
- Adskille protokollets funktioner fra værtens, udbyderens og autorisationspolitikkens ansvar.
- Evaluere en ekstern implementering ved hjælp af kilder og eksekverbare beviser.
- Udforme eksperimenter for routing, promptadministration og gennemgået generering.

## Kør læringsapplikationen

Begynd med [Python-eksemplet](samples/python/README.md). Det bruger det officielle
`mcp==2.3.0` SDK og udelukkende syntetiske data. Der kræves ingen konto, API-nøgle, modeldownload,
patientjournal, database eller betalt ressource.

Den [server](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) udstiller tre skrivebeskyttede værktøjer, en ressource
og en prompt. Den [klient](../../../07-LessonsfromEarlyAdoption/samples/python/client.py) starter serveren via
standardinput og -output (stdio), finder dens funktioner og kalder hver
funktion. Følg eksemplets README for at køre det én gang, og lad derefter JSON-outputtet
stå åbent, mens du læser scenarierne nedenfor. Hvis funktionsopdagelsen får timeout, kan du se
afsnittet om fejlfinding i eksemplet og bruge de angivne forventede værdier til at følge
begreberne, mens du undersøger fejlen.

Ét kørbart sprog gør det lettere at sammenligne domænelektionerne. For andre sprog kan du
undersøge de fungerende implementeringer i det versionsbestemte
[C# eksempel](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/csharp)
og [Java-eksempel](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/java/containerapp).
Dette er separate artefakter fra modul 04, ikke C-#/og Java-implementeringer af
scenarierne i modul 07.

### Hvad er ændret i protokollen

Den [ændringslog for 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
beskriver de ændringer, der er relevante for disse eksempler. SDK'et håndterer protokol-
meddelelser, så applikationskoden kan fokusere på værktøjer og data.

- Moderne anmodninger er selvstændige; de kræver ikke et
  `initialize`/`notifications/initialized` håndtryk eller en session på protokolniveau.
- `server/discover` annoncerer understøttede versioner og funktioner.
- Hver anmodning indeholder protokolversion og klientfunktioner i `_meta`.
  Resultater indeholder `resultType` for at identificere deres type. For resultater, der kan caches,
  `ttlMs` angiver friskhedstiden i millisekunder, og `cacheScope` angiver
  om et svar er beregnet til at være offentligt eller privat.
- Manglende ressourcer bruger JSON-RPC `-32602`; ikke-understøttede revisioner bruger `-32022`.
- Streamable HTTP-anmodninger kræver `Mcp-Method` og, hvor det er relevant, `Mcp-Name`.
  Dette eksempel bruger stdio og **tester ikke HTTP-headere eller fjernautorisation**.
- Nye applikationer bør ikke tage forældede Roots, Sampling eller Logging i brug.
  Behold modeludbyderkald i applikationen og stdio-diagnostik på stderr.

SDK'et håndterer konvolutterne. Python `Client(mode="2026-07-28")` alene er ikke
bevis på funktionsopdagelse: den tilstand indlæser et lokalt opdagelsesresultat. Eksemplet
sender udtrykkeligt en opdagelsesanmodning til underprocessen og bruger det validerede svar.
SDK'et kan også understøtte ældre klienter; dette er ikke et eksempel på afvisning af ældre versioner.

## Tre illustrative scenarier

Disse er **opdigtede træningsscenarier**, ikke beretninger om navngivne eller anonyme
kunder. Der ligger ingen målte omkostningsbesparelser, kliniske forbedringer,
hurtigere implementering eller compliance-certificering bag dem.

### Scenarie 1: Kundesupport i en virksomhed

**Problem:** Forskellige supportteams ønsker ensartede svar, mens de eksperimenterer
med forskellige modeludbydere. Fælles viden bør ikke afhænge af en models
træningsdata eller give modellen tilladelse til at opdatere kundekonti.

**Applikationsdesign:** Læg godkendte supportartikler bag et skrivebeskyttet værktøj,
gør deres revisioner synlige, og udstil en genanvendelig gennemgangsprompt. Værten
vælger modellen og viser det foreslåede svar til en kontrollant. Et separat
værktøj til at skrive sager kræver, hvis det tilføjes senere, sin egen autorisations- og bekræftelses-
politik; en prompt, der beder om godkendelse, er ikke en håndhævelsesmekanisme.

**Prøv det:** Find `support`i klientens output. Klienten kalder
`lookup_support_article` med `topic="billing"`.
Resultatet indeholder artiklen `KB-DEMO-001`, dens revision, faste retningslinjer og
`requires_human_review=true`. `account_access` emnet advarer mod at bede om
adgangskoder eller adgangstokener. Ukendte emner giver eksplicitte værktøjsfejl.

Den `review_support_response` prompt indeholder den valgte artikel og revision.
Hentning af en prompt kører ikke en model og sender ikke et kundesvar. Den
`training://scenarios` ressource beskriver det faste datasæt og datagrænsen.

**Lektion:** MCP standardiserer grænsefladen til godkendt kontekst. Modelrouting,
opbevaring af legitimationsoplysninger, cacheisolering, håndhævelse af gennemgang og tilladelser til
sagsstyringssystemet forbliver applikationens ansvar. Værktøjsannoteringer er tip,
ikke adgangskontroller.

**Designøvelse:** Foreslå en cache-nøgle, der indeholder tenant, artikelrevision,
autorisationskontekst og modelkonfiguration. Forklar, hvordan tilbagekaldelse af adgang
ugyldiggør cachelagrede svar. Undlad at cache kundetekst, blot fordi to
anmodninger ligner hinanden.

**Mål, før du hævder en forbedring:** Brug de samme syntetiske spørgsmål og
vurderingsrubrik for hver udbyder. Registrer svarenes korrekthed, kildehenvisninger,
latenstid, tokens og faktiske prisinput hver for sig. Eksemplet foretager ingen model-
kald og giver derfor ingen dokumentation for modelomkostninger eller svarkvalitet.

### Scenarie 2: Sundhedsfaglig reference og menneskelig gennemgang

**Problem:** Et klinisk team vil øve gennemgang af AI-genererede resuméer
uden at eksponere patientdata eller forveksle opslag af referencer med diagnosticering.

**Applikationsdesign:** Begynd med en fast, fiktiv case og tydelig oprindelsesangivelse.
En reel implementering ville kræve identitetsverificering, autorisation på journalniveau,
adgang efter princippet om mindst nødvendige oplysninger, regler for opbevaring og passende beskyttede
revisionshændelser. En sundhedsorganisation skal selvstændigt vurdere gældende juridiske,
kliniske og kontraktmæssige krav; en SDK-indstilling kan ikke certificere HIPAA-
compliance.

**Prøv det:** Find `healthcare` i klientens output. Klienten kalder
`get_training_case` med `case_id="DEMO-001"` og returnerer en
fiktiv arbejdsgang og tre gennemgangstrin: Bekræft testfixturen, sammenlign med
en godkendt kilde, og få en kvalificeret kliniker til at gennemgå fortolkningen.
Den accepterer ingen symptomer, sygehistorik, patientidentifikator eller vilkårlig forespørgsel.
Andre case-id'er og manglende påkrævede argumenter afvises.

**Lektion:** Fastlæg datagrænsen, før du tilføjer en elektronisk patientjournal
(EHR) connector. Dette eksempel henter en træningsreference; det
diagnosticerer ikke, anbefaler ikke behandling, integrerer ikke med en EHR og påviser ikke klinisk
effektivitet.

**Designøvelse:** Tegn autorisationsgrænsen mellem værten, MCP-
serveren og EHR-datalageret. Beslut, hvor den anmodende fagpersons
adgang skal kontrolleres ved **hver anmodning**. Beskriv nyttige revisionshændelser uden at placere
patienttekst i diagnostiske logfiler.

**Mål, før du hævder en forbedring:** Brug klinikergodkendte syntetiske
testfixtures til at evaluere kildetrofasthed og udeladt information. Eksemplet
fastslår ikke klinisk sikkerhed, effekt i den virkelige verden eller juridisk compliance: Der blev ikke udført
kliniske undersøgelser, reel implementering eller compliancevurdering.

### Scenarie 3: Beregning af finansiel risiko

**Problem:** Flere afdelinger har brug for en reproducerbar beregning med eksplicitte
input og en sporbar formel frem for tal genereret af en model uden gennemgang.

**Applikationsdesign:** Lad deterministiske beregninger blive i applikationskoden.
Udstil afgrænsede input og strukturerede output via MCP. Versionsstyr formlen
uafhængigt af protokollen, og bevar tilstrækkelig oprindelsesinformation til gennemgang.

**Prøv det:** Find `finance` i klientens output. Klienten kalder
`estimate_demo_expected_loss` med disse strengargumenter:

```json
{
  "exposure_usd": "1000.00",
  "default_probability": "0.02",
  "recovery_rate": "0.40"
}
```

Demonstrationsformlen er eksponering ganget med misligholdelsessandsynlighed,
ganget med én minus inddrivelsesraten. Det forventede tab er `"12.00"` USD.
Outputtet indeholder inputstrengene, `formula_version="demo-el-v1"`,
`synthetic=true`, og en begrænsning, der angiver, at dette ikke er en kalibreret risikomodel
eller finansiel rådgivning.

Beløb er decimaltalstrenge fra nul til `999999999.99`, med højst to
decimaler. Sandsynligheder og inddrivelsesrater går fra nul til én med
højst fire decimaler. Videnskabelig notation, ikke-endelige værdier og
værdier uden for intervallet afvises. `Decimal` aritmetik undgår afvigelser fra binære
flydende kommatal; det endelige beløb afrundes til cent med afrunding af halve opad.

**Lektion:** En reproducerbar formel fastslår ikke modellens kalibrering,
retfærdighed, myndighedsgodkendelse eller egnethed til långivning eller investering.
Det kræver uafhængig dokumentation og styring.

**Designøvelse:** Tilføj en anden formelversion med syntetiske testfixtures.
Kræv eksplicit valg af version og regressionstesttilfælde ved afrundingsgrænser.
Forklar, hvordan en revisor kan skelne mellem en ændret formel og ændrede input.

**Mål, før du hævder en forbedring:** Kontrollér kendte output, grænsetilfælde
og afvisningsadfærd. Testene verificerer aritmetik og transportadfærd,
ikke præcision af forudsigelser om risiko, afsløring af svindel eller regulatorisk compliance.

## Lær af dokumenterede eksterne projekter

Læs [Microsofts vejledning til MCP-servere](microsoft-mcp-servers.md) for kilder,
afgrænsninger for opsætning og kompatibilitetsstatus for hver server. Et offentligt repository
eller en tilgængelig webside beviser ikke `2026-07-28` kompatibilitet på protokolniveau.

### Browserautomatisering med Playwright MCP

Kilden til [Playwright MCP](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
beskriver browserværktøjer, der bruger strukturerede tilgængelighedssnapshots.
Et tilgængelighedssnapshot repræsenterer sidens tilgængelige elementer og
deres relationer som strukturerede data.
Brug udgiverens implementering i stedet for at rekonstruere den med et
opfundet `createServer` API.

Brug en isoleret browserprofil og en midlertidig lokal side til et læringseksperiment.
Bed først om navigation og inspektion, og sammenlign derefter eventuelle genererede
tests med eksplicitte påstande. Behandl sideindhold som upålidelige input.
Browseradgang kan eksponere legitimationsoplysninger og udføre skrivninger; MCP isolerer ikke
en browser i en sandkasse og gør ikke enhver interaktion reviderbar.

Før du baserer dig på Playwright MCP, skal du kontrollere de understøttede protokolrevisioner og
browseradfærden for den version, du bruger; mål produktivitetseffekter
separat.

### Azure MCP og hosting er forskellige anliggender

Den [Azure MCP README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
beskriver værktøjer til Azure-tjenester og separate muligheder for fjernhosting.
Azure MCP Server er ikke det samme som administreret hosting af vilkårlige MCP-
applikationer. Brug dokumenterede implementeringsskabeloner, hvis du vælger at implementere;
der findes ingen kørbar `mcp.microsoft.com/v1` brugerdefineret ressource i denne lektion.

Identificér én skrivebeskyttet handling og den mindst privilegerede
rolle, den kræver, før du tilslutter en konto. Aktivér ikke skrivehandlinger
blot for at udforske kataloget.

Kontrollér adgang til Azure-tjenester, implementering, identitetskonfiguration, cloud-
tilladelsesgrænser og protokolrevisioner for dit eget miljø.

### NLWeb og Foundry

Den [NLWeb README](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md)
beskriver samtalebaserede webstedsgrænseflader, der bruger struktureret webindhold og
en MCP-rettet `ask` funktion. Den præsenterer proof-of-concept-implementeringer,
ikke en generel garanti for enhver implementering.

Det [gamle eksperimentelle Foundry-repository](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
henviser nu brugerne til en forhåndsvisning af en ekstern Foundry MCP Server. Følg ikke de
gamle eksperimentelle instruktioner til lancering, som om de gjaldt den aktuelle tjeneste.

Kontrollér protokolunderstøttelse og produktionsparathed for en konkret implementering;
gå ikke ud fra, at nogen af projekterne har målte kunderesultater.

## Praktiske projekter

Dette er udvidelsesopgaver, ikke yderligere færdige eller testede eksempler.
Begynd lokalt med syntetiske testfixtures og simulerede udbydere.

### Projekt 1: Byg routing mellem flere udbydere

**Målsætning:** Behold én MCP-grænseflade, mens du sammenligner tre modeladaptere.

Implementér en routingspolitik på værtsiden med eksplicitte udbyder- og model-id'er.
Begynd med tre deterministiske lokale stubs, og test derefter utilgængelige udbydere,
timeouts og forskellige svarformater. Opbevar udbyderoplysninger uden for
prompter og kildekontrol. Tilføj først en cache med tenant-hensyn, når dens
ugyldiggørelsesregler er specificeret. Rapportér routingbeslutninger, latenstid og fejl uden at
logge følsomme forespørgselsindhold.

**Dokumentation for godkendelse:** Kør det samme testsæt gennem hver adapter; vis
hvilken udbyder der håndterede hver forespørgsel, test videreførsel af timeouts, og demonstrér
at en cachepost ikke kan deles på tværs af tenants eller autorisationsgrænser. Et dashboard
er kun nyttigt, hvis det afspejler disse målinger frem for opdigtede besparelser.

### Projekt 2: Administrér godkendte promptversioner

**Målsætning:** Versionér, gennemgå og hent prompter via en ensartet API.

Udvid supportsituationen med et promptlager med versionsstyring. Adskil kladde- og
godkendte versioner, håndhæv godkendelse i applikationskode, og autorisér læsninger
og ændringer uafhængigt af hinanden. Medtag promptversionen i evalueringsregistreringer.
For moderne MCP skal værktøjskataloget ikke afhænge af en forbindelses tidligere
forespørgsler; håndhæv adgang til beskyttede data på udførelsestidspunktet.

**Dokumentation for godkendelse:** Vis, at en ikke-autoriseret ændring mislykkes, at en ikke-godkendt
version ikke kan udleveres som godkendt, og at en evaluering kan genskabes
ud fra en angivet version. Brug kun et lokalt testlager.

### Projekt 3: Generér indhold med gennemgang

**Målsætning:** Byg et genereringsworkflow med gennemgang, feedback og proveniens.

Brug supportværktøjet og prompten til at forberede kontekst til en lokal modelstub.
Hold hentet indhold adskilt fra betroede instruktioner. Gem kilderevision,
modelkonfiguration og reviewerens beslutning sammen med hver kladde.
Gør publicering til en separat, eksplicit autoriseret handling; tilføj ikke reelle
handlinger, der skriver til e-mail, supportsager eller sociale medier, i denne øvelse.

**Dokumentation for godkendelse:** Demonstrér generering af kladder, afviste og godkendte
gennemgangsforløb samt et input med vildledende indlejrede instruktioner.
Mål overensstemmelsen med de faste artikler, ikke kun tekstens flydende formulering.

## Fremtidige retninger og forskning

Betragt dette som spørgsmål, der skal undersøges, ikke som implementerede protokolgarantier:

- Hvordan bør autorisation og cacheaktualitet fungere sammen på tværs af organisationer?
- Hvilke multimodale workflows har gavn af MCP-ressourcer frem for værktøjsinput?
- Hvordan kan en vært sammenligne ændringer i skemaer, tilladelser og versioner, før den aktiverer
  en opgraderet server?
- Hvilken dokumentation bør et register kræve ud over udgiverens beskrivelse?
- Hvordan bør en edge-implementering afveje ressourcebegrænsninger mod svartid?

Sammenlign forslag med den
[aktuelle specifikation](https://modelcontextprotocol.io/specification/2026-07-28/)
og [udvidelser](https://modelcontextprotocol.io/extensions/overview).
Beskriv ikke en foreslået overholdelsesudvidelse eller certificeringsproces som en
funktion, der allerede findes.

## Test din forståelse

1. Hvilket felt i klientens output viser, at sundhedsscenariet er
   syntetisk? Hvorfor dokumenterer resultatet ikke klinisk effektivitet?
2. Kontrollér, at `finance.expected_loss_usd` er `"12.00"`. Beregn
   1,000 × 0.02 × (1 − 0.40) og sammenlign det med resultatet.
3. Hvis en prompt anmoder om menneskelig godkendelse, hvad skal applikationen ellers gøre
   før et svar publiceres?

**Kontrollér:** Sundhedsobjektets `synthetic` felt er `true`; et fiktivt
testdatasæt er ikke et klinisk studie. Beregningen er 12 USD. Applikationen
skal selv håndhæve gennemgang og autorisation: prompttekst alene
forhindrer ikke en skrivehandling.

## Yderligere øvelser

1. Udskift applikationspolitikken i ét scenarie, mens dets MCP-grænseflade bevares.
   Find ud af, hvilke tests der bør ændres, og hvilke der bør forblive uændrede.
2. Skriv en teknisk specifikation for ét praktisk projekt, herunder datagrænser,
   fejladfærd og eksekverbare godkendelseskriterier.
3. Vælg en ekstern server fra den tilhørende guide. Notér dens præcise udgivelse,
   værtsversion, transport, discovery-svar og resultatet af ét skrivebeskyttet værktøj.
   Notér eventuelle trin, du ikke kan udføre, og forklar hvorfor.
4. Foreslå et eksperiment i en anden branche. Adskil illustrative mål fra
   målte resultater, og angiv, hvad der ville modbevise din hypotese.

## Yderligere ressourcer

- [Officielt Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/2118f14f8a19bc158d8a1cf90af58d85d187f849)
- [Livscyklus pr. 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Autorisation pr. 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Microsofts MCP-projektregister](https://github.com/microsoft/mcp)

## Opsummering og næste trin

Eksemplet bruger MCP til at eksponere syntetiske referencer og deterministisk
aritmetik. Applikationen ejer stadig tilladelser, gennemgang og eventuelle modelkald.
Kildebeskrivelser af eksterne servere dokumenterer ikke kompatibilitet
eller sikkerhed.

Udforsk eventuelt [Microsofts serverguide](microsoft-mcp-servers.md), eller
fortsæt den guidede rejse til [Modul 10: Byg MCP-workflows](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->