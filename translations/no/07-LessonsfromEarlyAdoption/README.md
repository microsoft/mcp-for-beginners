# Lærdommer fra tidlig bruk

[![Video som presenterer lærdommer fra tidlige MCP-brukere](../../../translated_images/no/08.980bb2babbaadd8a.webp)](https://youtu.be/jds7dSmNptE)

Bruk den versjonerte kilden nedenfor når videoen viser eldre SDK-syntaks.

MCP standardiserer tilgang til verktøy, ressurser og ledetekster. Det velger ikke en
modell, håndhever ikke bransjekrav og gjør ikke i seg selv handlingene til et verktøy trygge.
Denne modulen skiller mellom **illustrerende læringsscenarioer** og **dokumenterte
eksterne prosjekter**, og gjør deretter scenarioene om til en kjørbar lokal applikasjon.

Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Middels, med veiledning tilpasset nybegynnere. **Tid:** 20–40 minutter
for hoveddelen og den lokale øvelsen, uten oppsett og nedlastinger. De
valgfrie prosjektene tar lengre tid.

## Før du begynner

Fortsett fra [Modul 06: Fellesskap og bidrag](../06-CommunityContributions/README.md).
Gå gjennom konseptene, og lær hvordan en vert, klient, server, et verktøy, en ressurs og en
ledetekst henger sammen.
Hvis dette er ukjent for deg, kan du gå tilbake til [Grunnleggende konsepter](../01-CoreConcepts/README.md).
Den lokale øvelsen krever Python og en terminal. I
[oppsettinstruksjonene](samples/python/README.md) står versjonene oppført. Du trenger ingen sky-
konto eller ekte kundedata.

I denne leksjonen er et **testdatasett** faste testdata, **modellruting** betyr
å velge hvilken modelltilbyder som håndterer en forespørsel, og **autorisasjon** betyr
å kontrollere om en identitet har tillatelse til å utføre en handling.
Et **SDK** er et programvareutviklingssett, et **skjema** beskriver formen på
data, og en **transport** formidler meldinger mellom en klient og en server.
**JSON-RPC** er meldingsformatet MCP bruker for forespørsler, svar og
varsler; **metadata** er tilleggsinformasjon som er knyttet til en melding.
En **buffer** lagrer resultater midlertidig for gjenbruk; en **leietaker** er en
organisasjon eller en annen isolert kunde.

Følg denne ruten: Kjør den lokale klienten, les de tre scenarioene, test forståelsen din, og velg deretter om du vil utforske
den
[Microsofts serverveiledning](microsoft-mcp-servers.md). Veiledningen er en valgfri
avstikker før du fortsetter til [Modul 10: Bygg MCP-arbeidsflyter](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

## Læringsmål

Når du er ferdig med denne modulen, kan du:

- Analysere krav til kundestøtte, helsetjenester og finansiell integrasjon.
- Bygge og prøve ut en MCP-applikasjon med verktøy, ressurser og ledetekster.
- Skille protokollfunksjoner fra retningslinjer for vert, tilbyder og autorisasjon.
- Evaluere en ekstern implementering ved hjelp av kilder og kjørbare bevis.
- Utforme eksperimenter for ruting, ledeteksthåndtering og gjennomgått generering.

## Kjør læringsapplikasjonen

Begynn med [Python-eksempelet](samples/python/README.md). Det bruker den offisielle
`mcp==2.3.0` SDK-en og bare syntetiske data. Du trenger ingen konto, API-nøkkel, modellnedlasting,
pasientjournal, database eller betalt ressurs.

Serveren [server](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) eksponerer tre skrivebeskyttede verktøy, en ressurs,
og en ledetekst. Klienten [klient](../../../07-LessonsfromEarlyAdoption/samples/python/client.py) starter serveren via
standard inn og ut (stdio), oppdager funksjonene og kaller hver enkelt
funksjon. Følg README-filen til eksempelet for å kjøre det én gang, og ha deretter JSON-utdataene
åpne mens du leser scenarioene nedenfor. Hvis oppdagelsen får tidsavbrudd, kan du se i
feilsøkingsdelen i eksempelet og bruke de oppførte forventede verdiene for å følge
konseptene mens du undersøker feilen.

Ett kjørbart språk gjør det enklere å sammenligne domenelærdommene. For andre språk kan du
studere de fungerende implementeringene i de versjonerte
[C-# eksemplene](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/csharp)
og [Java-eksempelet](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/java/containerapp).
Dette er separate leveranser fra modul 04, ikke C-#/Java-implementeringer av
scenarioene i modul 07.

### Hva som er endret i protokollen

Endringsloggen for [2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
beskriver endringene som er viktige for disse eksemplene. SDK-en håndterer protokoll
meldinger slik at applikasjonskoden kan konsentrere seg om verktøyene og dataene.

- Moderne forespørsler er selvstendige; de krever ikke en
  `initialize`/`notifications/initialized` håndtrykk eller protokolløkt.
- `server/discover` annonserer støttede versjoner og funksjoner.
- Hver forespørsel inneholder protokollversjon og klientfunksjoner i `_meta`.
  Resultater inneholder `resultType` for å identifisere typen. For resultater som kan bufres,
  `ttlMs` angir ferskhetstiden i millisekunder og `cacheScope` angir
  om et svar er ment å være offentlig eller privat.
- Manglende ressurser gir JSON-RPC-feilen `-32602`; revisjoner som ikke støttes, gir `-32022`.
- Streamable HTTP-forespørsler krever `Mcp-Method` og, der det er aktuelt, `Mcp-Name`.
  Dette eksempelet bruker stdio og **tester ikke HTTP-hoder eller ekstern autorisasjon**.
- Nye applikasjoner bør ikke ta i bruk Roots, Sampling eller Logging, som er avviklet.
  Hold modelltilbyderkall i applikasjonen og stdio-diagnostikk på stderr.

SDK-en håndterer konvoluttene. Python `Client(mode="2026-07-28")` alene er ikke
bevis på oppdagelse: Den modusen fyller inn et lokalt oppdagelsesresultat. Eksempelet
sender uttrykkelig oppdagelsesforespørselen til underprosessen og bruker det validerte svaret.
SDK-en kan også støtte eldre klienter; dette er ikke et eksempel på avvisning av eldre versjoner.

## Tre illustrerende scenarioer

Dette er **oppdiktede opplæringsscenarioer**, ikke rapporter om navngitte eller anonyme
kunder. De bygger ikke på målte kostnadsreduksjoner, kliniske forbedringer,
raskere utrulling eller samsvarssertifisering.

### Scenario 1: Kundestøtte for bedrifter

**Problem:** Ulike kundestøtteteam ønsker konsekvente svar samtidig som de eksperimenterer
med ulike modelltilbydere. Felles kunnskapsgrunnlag bør ikke avhenge av modellens
treningsdata eller gi modellen tillatelse til å oppdatere kundekontoer.

**Applikasjonsutforming:** Legg godkjente kundestøtteartikler bak et skrivebeskyttet verktøy,
gjør revisjonene synlige, og eksponer en gjenbrukbar gjennomgangsledetekst. Verten
velger modellen og presenterer det foreslåtte svaret for en kontrollør. Et separat
verktøy for å skrive saker, hvis det legges til senere, trenger sin egen autorisasjon og bekreftelses-
policy; en ledetekst som ber om godkjenning, er ikke en håndhevingsmekanisme.

**Prøv det:** Finn følgende i klientutdataene: `support`. Klienten kaller
`lookup_support_article` med `topic="billing"`.
Resultatet inneholder artikkel `KB-DEMO-001`, revisjonen, faste retningslinjer og
`requires_human_review=true`. `account_access` Emnet advarer mot å be om
passord eller tilgangstokener. Ukjente emner gir tydelige verktøyfeil.

Ledeteksten `review_support_response` inneholder den valgte artikkelen og revisjonen.
Henting av en ledetekst kjører ikke en modell og sender ikke et kundesvar. Ressursen
`training://scenarios` beskriver det faste datasettet og datagrensen.

**Lærdom:** MCP standardiserer grensesnittet for godkjent kontekst. Modellruting,
lagring av legitimasjon, isolering av buffer, håndheving av gjennomgang og tilgang til
saksbehandlingssystemet er fortsatt applikasjonens ansvar. Merknader for verktøy er hint,
ikke tilgangskontroller.

**Designøvelse:** Foreslå en buffernøkkel som inneholder leietaker, artikkelrevisjon,
autorisasjonskontekst og modellkonfigurasjon. Forklar hvordan tilbakekalling av tilgang
ugyldiggjør bufrede svar. Ikke bufre kundetekst bare fordi to
forespørsler ser like ut.

**Mål før du hevder at noe er forbedret:** Bruk de samme syntetiske spørsmålene og
vurderingskriteriene for hver tilbyder. Registrer korrekthet i svarene, kildehenvisninger,
forsinkelse, tokenbruk og faktiske prisdata separat. Eksempelet gjør ingen modell-
kall, så det gir ingen dokumentasjon på modellkostnader eller svarkvalitet.

### Scenario 2: Helsefaglige referanser og menneskelig kontroll

**Problem:** Et klinisk team ønsker å øve på å gjennomgå KI-genererte sammendrag
uten å eksponere pasientdata eller forveksle henting av referanser med diagnostisering.

**Applikasjonsutforming:** Begynn med et fast, fiktivt tilfelle og tydelig kildeopprinnelse.
En reell utrulling ville kreve identitetsverifisering, autorisasjon på journalnivå,
tilgang begrenset til det som er nødvendig, regler for oppbevaring og tilstrekkelig beskyttede
revisjonshendelser. En helseorganisasjon må selvstendig vurdere gjeldende juridiske,
kliniske og kontraktsmessige krav; en SDK-innstilling kan ikke sertifisere HIPAA-
samsvar.

**Prøv det:** Finn `healthcare` i klientutdataene. Klienten kaller
`get_training_case` med `case_id="DEMO-001"` og returnerer en
fiktiv arbeidsflyt og tre kontrolltrinn: bekreft testdatasettet, sammenlign med
en godkjent kilde, og innhent kvalifisert klinisk vurdering av tolkningen.
Den godtar ingen symptomer, sykehistorikk, pasientidentifikator eller vilkårlig forespørsel.
Andre saks-ID-er og manglende obligatoriske argumenter gir feil.

**Lærdom:** Definer datagrensen før du legger til en kobling til en elektronisk pasientjournal
(EHR) . Dette eksempelet henter en opplæringsreferanse; det
diagnostiserer ikke, anbefaler ikke behandling, integreres ikke med en EHR og viser ikke klinisk
effektivitet.

**Designøvelse:** Tegn autorisasjonsgrensen mellom verten, MCP-
serveren og EHR-datalageret. Bestem hvor tilgangen til helsepersonellet som sender forespørselen, skal verifiseres ved
hver eneste **forespørsel**. Beskriv nyttige revisjonshendelser uten å plassere
pasienttekst i diagnostikklogger.

**Mål før du hevder at noe er forbedret:** Bruk syntetiske datasett som er godkjent av klinikere,
og vurder kildefidelitet og utelatt informasjon. Eksempelet dokumenterer ikke
klinisk sikkerhet, effekt i den virkelige verden eller juridisk samsvar: Det ble ikke
gjennomført noen klinisk studie, reell utrulling eller samsvarsvurdering.

### Scenario 3: Beregninger av finansiell risiko

**Problem:** Flere avdelinger trenger en reproduserbar beregning med tydelige
inndata og en sporbar formel, heller enn tall generert av en modell uten gjennomgang.

**Applikasjonsutforming:** Utfør deterministiske beregninger i applikasjonskoden.
Eksponer avgrensede inndata og strukturerte utdata gjennom MCP. Versjoner formelen
uavhengig av protokollen, og ta vare på nok informasjon om opphav til at resultatet kan gjennomgås.

**Prøv det:** Finn `finance` i klientutdataene. Klienten kaller
`estimate_demo_expected_loss` med disse strengargumentene:

```json
{
  "exposure_usd": "1000.00",
  "default_probability": "0.02",
  "recovery_rate": "0.40"
}
```

Demonstrasjonsformelen er eksponering multiplisert med misligholdssannsynlighet,
multiplisert med én minus gjenvinningsgraden. Det forventede tapet er `"12.00"` USD.
Utdataene inkluderer inndatastrengene, `formula_version="demo-el-v1"`,
`synthetic=true`, og en begrensning som sier at dette ikke er en kalibrert risikomodell
eller finansiell rådgivning.

Beløp er desimaltallstrenger fra null til `999999999.99`, med maksimalt to
desimaler. Sannsynligheter og gjenvinningsgrader er fra null til én, med
maksimalt fire desimaler. Vitenskapelig notasjon, ikke-endelige verdier og
verdier utenfor gyldig område avvises. `Decimal` aritmetikk unngår avrivning på grunn av binær
flyttallsavrunding; sluttbeløpet avrundes med halv opp til nærmeste cent.

**Lærdom:** En reproduserbar formel dokumenterer ikke kalibrering av modellen,
rettferdighet, myndighetsgodkjenning eller egnethet for utlån eller investering.
Dette krever uavhengig dokumentasjon og styring.

**Designøvelse:** Legg til en ny formelversjon med syntetiske testdata.
Krev uttrykkelig valg av versjon og regresjonstester for avrundingsgrenser.
Forklar hvordan en revisor kan skille en endret formel fra endrede inndata.

**Mål før du hevder at noe er forbedret:** Kontroller kjente resultater, grensetilfeller
og avvisningsatferd. Testene verifiserer aritmetikk og transportatferd,
ikke nøyaktighet i prediksjoner om risiko, svindeloppdagelse eller forskriftsmessig samsvar.

## Lær av dokumenterte eksterne prosjekter

Les [veiledningen for Microsoft MCP-servere](microsoft-mcp-servers.md) for å finne kilder,
grenser for oppsett og kompatibilitetsstatus for hver server. Et offentlig repositorium
eller en tilgjengelig nettside dokumenterer ikke `2026-07-28` kompatibilitet på protokollnivå.

### Nettleserautomatisering med Playwright MCP

Kilden til [Playwright MCP](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
beskriver nettleserverktøy som bruker strukturerte tilgjengelighetsøyeblikksbilder.
Et tilgjengelighetsøyeblikksbilde representerer sidens tilgjengelige elementer og
forbindelsene mellom dem som strukturerte data.
Bruk utgiverens implementering i stedet for å rekonstruere den med et
oppdiktet `createServer` API.

Bruk en isolert nettleserprofil og en lokal side som kan forkastes til et læringseksperiment.
Be først om navigering og inspeksjon, og sammenlign deretter genererte
tester med uttrykkelige påstander. Behandle sideinnhold som upålitelig inndata.
Nettlesertilgang kan eksponere legitimasjon og utføre skriveoperasjoner; MCP i seg selv
isolere ikke en nettleser i en sandkasse og gjør ikke alle handlinger reviderbare.

Før du stoler på Playwright MCP, bør du kontrollere hvilke protokollrevisjoner og
nettleseratferd versjonen du bruker støtter. Mål produktivitetseffekter
separat.

### Azure MCP og drift er to ulike ting

README-filen for [Azure MCP](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
beskriver verktøy for Azure-tjenester og separate alternativer for ekstern vertstjeneste.
Azure MCP Server er ikke det samme som driftet vertstjeneste for vilkårlige MCP-
applikasjoner. Bruk dokumenterte utrullingsmaler hvis du velger å rulle ut;
det finnes ingen kjørbar `mcp.microsoft.com/v1` egendefinert ressurs i denne leksjonen.

Identifiser én skrivebeskyttet operasjon og rollen med færrest mulige privilegier
som kreves, før du kobler til en konto. Ikke aktiver skriveoperasjoner
bare for å utforske katalogen.

Kontroller tilgang til Azure-tjenester, utrulling, identitetskonfigurasjon, grenser for
skytilatelser og protokollrevisjoner for ditt eget miljø.

### NLWeb og Foundry

README-filen for [NLWeb](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md)
beskriver samtalebaserte nettgrensesnitt som bruker strukturert nettinnhold og en
MCP-eksponert `ask` funksjon. Den presenterer implementeringer som demonstrasjoner av konsepter,
ikke en generell garanti for enhver utrulling.

Det [gamle eksperimentelle Foundry-repositoriet](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
viser nå brukerne videre til en forhåndsversjon av en ekstern Foundry MCP Server. Ikke følg de
gamle eksperimentelle lanseringsinstruksjonene som om de beskrev den nåværende tjenesten.

Kontroller protokollstøtte og produksjonsberedskap for en bestemt utrulling;
ikke anta at noen av prosjektene har målte kundeutfall.

## Praktiske prosjekter

Dette er utvidelsesoppgaver, ikke flere ferdige eller testede eksempler.
Begynn lokalt med syntetiske testdata og simulerte tilbydere.

### Prosjekt 1: Bygg ruting mellom flere tilbydere

**Mål:** Behold ett MCP-grensesnitt mens du sammenligner tre modelladaptere.

Implementer en rutingspolicy på vertssiden med eksplisitte leverandør- og modell-ID-er.
Begynn med tre deterministiske lokale stubber, og test deretter utilgjengelige leverandører,
tidsavbrudd og ulike svarformater. Oppbevar leverandørlegitimasjon utenfor
forespørsler og kildekontroll. Legg til en hurtigbuffer som tar hensyn til leietakere først etter at du har spesifisert reglene for
ugyldiggjøring. Rapporter rutingsbeslutninger, ventetid og feil uten å
logge sensitive forespørselskropper.

**Akseptansekriterier:** Kjør det samme settet med testdata gjennom hver adapter, og vis
hvilken leverandør som håndterte hver forespørsel. Test videreføring av tidsavbrudd, og demonstrer
at en hurtigbufferoppføring ikke kan deles mellom leietakere eller på tvers av autorisasjonsgrenser. Et dashbord
er bare nyttig hvis det gjenspeiler disse målingene, ikke oppdiktede besparelser.

### Prosjekt 2: Administrer godkjente promptversjoner

**Mål:** Versjoner, gjennomgå og hent prompter via et konsistent API.

Utvid støttescenarioet med et versjonsstyrt promptlager. Skill mellom utkast og
godkjente versjoner, håndhev godkjenning i applikasjonskoden, og autoriser lesing
og endringer uavhengig av hverandre. Ta med promptversjonen i evalueringsoppføringene.
For moderne MCP må du ikke gjøre verktøykatalogen avhengig av tidligere
forespørsler i en tilkobling. Håndhev tilgang til beskyttede data under kjøring.

**Akseptansekriterier:** Vis at en uautorisert endring mislykkes, at en ikke-godkjent
versjon ikke kan leveres som godkjent, og at en evaluering kan gjenskapes
mot en angitt versjon. Bruk bare et lokalt testlager.

### Prosjekt 3: Generer innhold med gjennomgang

**Mål:** Bygg en arbeidsflyt for generering med gjennomgang, tilbakemeldinger og proveniens.

Bruk støtteverktøyet og prompten til å klargjøre kontekst for en lokal modellstubbe.
Hold hentet innhold atskilt fra pålitelige instruksjoner. Lagre kilderevisjon,
modellkonfigurasjon og vurderingen fra gjennomgangen sammen med hvert utkast.
Gjør publisering til en separat, uttrykkelig autorisert operasjon. Ikke legg til reelle
skrivinger til e-post, saker eller sosiale medier i denne øvelsen.

**Akseptansekriterier:** Demonstrer generering av utkast, avviste og godkjente
gjennomgangsforløp og et inndataeksempel som inneholder villedende, innebygde instruksjoner.
Mål faktamessig samsvar med de fastsatte artiklene, ikke bare hvor flytende teksten er.

## Fremtidige retninger og forskning

Behandle dette som spørsmål som bør undersøkes, ikke som implementerte protokollgarantier:

- Hvordan bør autorisasjon og aktualitet for hurtigbufferen samvirke på tvers av organisasjoner?
- Hvilke arbeidsflyter for flere modaliteter har nytte av MCP-ressurser i stedet for verktøyinndata?
- Hvordan kan en vert sammenligne endringer i skjemaer, tillatelser og versjoner før den aktiverer
  en oppgradert server?
- Hvilke bevis bør et register kreve utover utgiverens beskrivelse?
- Hvordan bør en kantdistribusjon veie ressursbegrensninger opp mot svartid?

Sammenlign forslag med
[gjeldende spesifikasjon](https://modelcontextprotocol.io/specification/2026-07-28/)
og [utvidelser](https://modelcontextprotocol.io/extensions/overview).
Ikke beskriv en foreslått utvidelse for samsvar eller sertifiseringsprosess som en
funksjon som allerede finnes.

## Test forståelsen din

1. Hvilket felt i klientutdataene viser at helsetilfellet er
   syntetisk? Hvorfor dokumenterer ikke dette klinisk effekt?
2. Bekreft at `finance.expected_loss_usd` er `"12.00"`. Beregn
   1,000 × 0.02 × (1 − 0.40) og sammenlign det med resultatet.
3. Hvis en prompt ber om godkjenning fra et menneske, hva mer må applikasjonen gjøre
   før den publiserer et svar?

**Kontroller:** Feltet i helseobjektets `synthetic` er `true`. En fiktiv
testforekomst er ikke en klinisk studie. Beregningen er 12 USD. Applikasjonen
må selv håndheve gjennomgang og autorisasjon: prompttekst alene
hindrer ikke en skriving.

## Flere øvelser

1. Bytt ut applikasjonspolicyen i ett scenario, men behold MCP-grensesnittet.
   Finn ut hvilke tester som bør endres, og hvilke som bør forbli uendret.
2. Skriv en teknisk spesifikasjon for ett praktisk prosjekt, inkludert datagrenser,
   feilatferd og kjørbare akseptansekriterier.
3. Velg en ekstern server fra den tilhørende veiledningen. Noter den nøyaktige utgivelsen,
   vertsversjonen, transporten, oppdagelsessvaret og resultatet fra ett skrivebeskyttet verktøy.
   Noter alle trinn du ikke kan kjøre, og forklar hvorfor.
4. Foreslå et eksperiment i en annen bransje. Skill illustrerende mål fra
   målte resultater, og angi hva som ville motbevise hypotesen din.

## Flere ressurser

- [Offisiell Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/2118f14f8a19bc158d8a1cf90af58d85d187f849)
- [Livssyklus 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Autorisasjon 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Microsofts MCP-prosjektkatalog](https://github.com/microsoft/mcp)

## Oppsummering og neste trinn

Eksemplet bruker MCP til å eksponere syntetiske referanser og deterministisk
aritmetikk. Applikasjonen har fortsatt ansvar for tillatelser, gjennomgang og alle modell-
kall. Kildebeskrivelser av eksterne servere dokumenterer ikke kompatibilitet
eller sikkerhet.

Utforsk eventuelt [Microsofts serverveiledning](microsoft-mcp-servers.md), eller
fortsett den veiledede reisen til [Modul 10: Bygg MCP-arbeidsflyter](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->