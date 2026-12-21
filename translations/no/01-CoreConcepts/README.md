# MCP-kjernebegreper: verter, klienter og servere

**Forrige:** [Introduksjon til MCP](../00-Introduction/README.md) ·
**Neste:** [Revisjonen fra 2026-07-28](./mcp-2026-07-28.md)

Denne leksjonen gjelder [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![MCP-kjernebegreper](../../../translated_images/no/02.8203e26c6fb5a797.webp)](https://youtu.be/earDzWGtE84)

Velg bildet ovenfor for å se den valgfrie leksjonsvideoen. Den kan vise en
tidligere protokollrevisjon; bruk denne leksjonen for den gjeldende forespørselsmodellen.

Den [Model Context Protocol (MCP)](https://github.com/modelcontextprotocol)
gir en standardisert måte for applikasjoner å koble seg til eksterne verktøy og
data. En stor språkmodell (LLM) kan foreslå å bruke et verktøy, men
applikasjonen avgjør om forespørselen skal sendes, og hva som skal deles.

**Forutsetning:** Les [introduksjonen](../00-Introduction/README.md). Ingen
programmeringsmiljø, konto eller tidligere erfaring med MCP er nødvendig for den
konseptuelle øvelsen.

**Anslått tid:** 20–40 minutter, uten oppsett og nedlastinger. Les
arkitekturen, serverprimitivene, informasjonsflyten og hovedpunktene, og
gjennomfør deretter øvelsen. Protokolldetaljene og den språkspesifikke koden er
valgfritt referansemateriale; gå tilbake til dem etter den første serverleksjonen.

## Begreper du bør kjenne til

- **Protokoll:** avtalte regler for utveksling av meldinger.
- **Vert:** applikasjonen du bruker. Klienten **klient** sender MCP-meldinger til en
  **server**, et program som tilbyr funksjonalitet.
- **Transport:** hvordan meldinger overføres. Standard inn/ut (stdio) kobler sammen
  lokale prosesser; Streamable HTTP sender meldinger over HTTP.
- **JSON-RPC:** et format for forespørsler og svar skrevet i JSON. Et
  **skjema** beskriver strukturen og begrensningene for data, for eksempel verktøyinndata.
- **Funksjonalitet:** en funksjon som støttes. **Oppdagelse** lar en klient finne ut hva en
  server støtter; en **URI** er en identifikator for en ressurs.
- **Forespørsel med flere rundreiser (MRTR):** en forespørsel der serveren returnerer et
  resultat som krever inndata, og klienten kan prøve på nytt med de forespurte inndataene.

## Viktige læringsmål

Når du er ferdig med denne leksjonen, skal du kunne:

- Forstå MCP-klient–server-arkitekturen.
- Identifisere rollene og ansvarsområdene til verter, klienter og servere.
- Analysere kjernefunksjonene som gjør MCP til et fleksibelt integrasjonslag.
- Lære hvordan informasjon flyter i MCP-økosystemet.
- Beskrive en trygg verktøyforespørsel og teste forståelsen din med et eksempel.

## MCP-arkitektur: en nærmere titt

MCP-økosystemet er bygget på en klient–server-modell. Denne modulære strukturen gjør det mulig for AI-applikasjoner å samhandle effektivt med verktøy, databaser, API-er og kontekstuelle ressurser. La oss dele denne arkitekturen opp i kjernekomponentene.

I bunn og grunn følger MCP en klient–server-arkitektur der en vertsapplikasjon kan koble seg til flere servere:

```mermaid
flowchart LR
    Model["Language model (local or remote)"]
    subgraph "Host application"
        Host["Orchestration, policy, and consent"]
        C1["MCP client A"]
        C2["MCP client B"]
        C3["MCP client C"]
        Host <--> C1
        Host <--> C2
        Host <--> C3
    end
    Host <-->|"Model provider API"| Model
    C1 <-->|"MCP"| S1["Local MCP server A"]
    C2 <-->|"MCP"| S2["Local MCP server B"]
    C3 <-->|"MCP"| S3["Remote MCP server C"]
    S1 <--> D1[("Local data source A")]
    S2 <--> D2[("Local data source B")]
    S3 <-->|"Web API"| D3[("Remote service")]
```

- **MCP-verter**: Programmer som VSCode, Claude Desktop, IDE-er eller AI-verktøy som vil ha tilgang til data via MCP
- **MCP-klienter**: Protokollkomponenter som opprettholder én logisk relasjon
  til en server; MCP- `2026-07-28` forespørsler er ikke avhengige av én vedvarende
  tilkobling eller økt
- **MCP-servere**: Lette programmer som hver tilbyr bestemte funksjoner gjennom den standardiserte Model Context Protocol
- **Lokale datakilder**: Filene, databasene og tjenestene på datamaskinen din, som MCP-servere kan få sikker tilgang til
- **Eksterne tjenester**: Eksterne systemer som er tilgjengelige over internett, og som MCP-servere kan koble seg til via API-er.

MCP-spesifikasjonen er en standard under utvikling som bruker datobasert versjonering
(formatet ÅÅÅÅ-MM-DD). Den gjeldende stabile protokollversjonen er **2026-07-28**
(kontrollert 3. desember 2026). Se
[protokollspesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/).

> **Gjeldende utgave:** MCP `2026-07-28` gjør protokollen tilstandsløs på
> transportlaget ved å fjerne `initialize` håndtrykket og protokollnivåbaserte
> økt-ID-er. Den formaliserer også et rammeverk for utvidelser og avvikler
> Roots, Sampling og Logging til fordel for nyere mønstre. Se
> [Hva er nytt i MCP: spesifikasjonen 2026-07-28](./mcp-2026-07-28.md)
> for en forklaring og veiledning om migrering. De valgfrie kodeeksemplene nedenfor
> retter seg mot `2026-07-28`; leksjonen om utgaven beskriver den historiske sammenligningen.

### 1. Verter

I Model Context Protocol (MCP), **er verter** AI-applikasjoner som fungerer som det primære grensesnittet brukerne samhandler med når de bruker protokollen. Verter koordinerer flere MCP-servere gjennom dedikerte klienter, med én logisk klientrelasjon per server. Eksempler på verter omfatter:

- **AI-applikasjoner**: Claude Desktop, Visual Studio Code, Claude Code
- **Utviklingsmiljøer**: IDE-er og kodeeditorer med MCP-integrasjon  
- **Tilpassede applikasjoner**: spesialbygde AI-agenter og verktøy

**Verter** er applikasjoner som koordinerer samhandling med AI-modeller. De:

- **Orkestrerer AI-modeller**: kjører LLM-er eller samhandler med dem for å generere svar og koordinere AI-arbeidsflyter
- **Administrerer klientrelasjoner**: oppretter og administrerer én MCP-klient for hver MCP-
  server verten bruker
- **Styrer brukergrensesnittet**: håndterer samtaleflyten, brukerinteraksjoner og presentasjonen av svar  
- **Håndhever sikkerhet**: styrer tillatelser, sikkerhetsbegrensninger og autentisering
- **Håndterer brukersamtykke**: administrerer brukerens godkjenning av datadeling og verktøykjøring

### 2. Klienter

**Klienter** er protokollkomponenter som verten oppretter for bestemte MCP-
servere. Dette er en logisk én-til-én-relasjon, ikke et krav om en
vedvarende nettverkstilkobling. I MCP `2026-07-28`er hver forespørsel
selvstendig og kan behandles av hvilken som helst serverinstans.

**Klienter** er koblingskomponenter i vertsapplikasjonen. De:

- **Protokollkommunikasjon**: sender JSON-RPC 2.0-forespørsler, for eksempel `tools/call`, `resources/read`, og `prompts/get`; en chatmelding fra brukeren er ikke i seg selv en MCP-forespørsel
- **Oppdagelse av funksjonalitet**: bruker `server/discover` for å finne ut hvilke
  protokollversjoner, funksjoner og utvidelser serveren støtter
- **Verktøykjøring**: sender verktøykall som er godkjent av verten, og returnerer resultatene til verten
- **Sanntidsoppdateringer**: velger å motta støttede endringsvarsler med `subscriptions/listen`
- **Behandling av svar**: dekoder protokollresultater; verten avgjør hva som når modellen og brukergrensesnittet

### 3. Servere

**Servere** er programmer som gir MCP-klienter kontekst, verktøy og funksjonalitet. De kan kjøres lokalt (på samme maskin som verten) eller eksternt (på eksterne plattformer), og har ansvar for å håndtere klientforespørsler og gi strukturerte svar. Servere tilbyr spesifikk funksjonalitet gjennom den standardiserte Model Context Protocol.

**Servere** er tjenester som gir kontekst og funksjonalitet. De:

- **Registrering av funksjoner**: registrerer og tilbyr tilgjengelige primitiver (ressurser, ledetekster, verktøy) til klienter
- **Behandling av forespørsler**: mottar og utfører verktøykall, ressursforespørsler og ledetekstforespørsler fra klienter
- **Tilførsel av kontekst**: gir kontekstuell informasjon og data for å forbedre modellens svar
- **Tilstandsadministrasjon**: opprettholder applikasjonstilstand med eksplisitte håndtak som sendes
  i forespørsler ved behov; MCP `2026-07-28` har ingen økter på protokollnivå
- **Sanntidsvarsler**: sender endringsvarsler bare til klienter som har valgt å motta dem via `subscriptions/listen`; fremdrift knyttet til en forespørsel forblir i svarstrømmen til den opprinnelige forespørselen

Alle kan utvikle servere for å utvide modellens funksjonalitet med spesialiserte funksjoner, og de støtter både lokal og ekstern utrulling.

### 4. Serverprimitiver

Servere i Model Context Protocol (MCP) tilbyr tre kjerne- **primitiver** som definerer de grunnleggende byggeklossene for avansert samhandling mellom klienter, verter og språkmodeller. Disse primitivene angir hvilke typer kontekstuell informasjon og handlinger som er tilgjengelige via protokollen.

MCP-servere kan tilby en hvilken som helst kombinasjon av følgende tre kjerneprimitiver:

#### Ressurser

**Ressurser** er datakilder som gir AI-applikasjoner kontekstuell informasjon. De representerer statisk eller dynamisk innhold som kan forbedre modellens forståelse og beslutningstaking:

- **Kontekstuelle data**: Strukturert informasjon og kontekst som AI-modeller kan bruke
- **Kunnskapsbaser**: Dokumentarkiver, artikler, håndbøker og forskningsartikler
- **Lokale datakilder**: Filer, databaser og lokal systeminformasjon  
- **Eksterne data**: API-svar, nettjenester og data fra eksterne systemer
- **Dynamisk innhold**: Sanntidsdata som oppdateres basert på eksterne forhold

Ressurser identifiseres med URI-er og kan oppdages via `resources/list` og hentes via `resources/read` metoder:

```text
file:///documents/project-spec.md
database://production/users/schema
api://weather/current
```

Disse URI-ene er illustrerende identifikatorer, ikke forespørsler om tilgang til disse systemene.
Parametriserte ressurser annonseres via `resources/templates/list`.
Verten velger hvilket ressursinnhold som skal inkluderes i modellkonteksten.

#### Ledetekster

**Ledetekster** er gjenbrukbare maler som bidrar til å strukturere samhandling med språkmodeller. De tilbyr standardiserte samhandlingsmønstre og arbeidsflyter basert på maler:

- **Malbasert samhandling**: Forhåndsstrukturerte meldinger og samtalestartere
- **Arbeidsflytmaler**: Standardiserte sekvenser for vanlige oppgaver og samhandlinger
- **Eksempler med få skudd**: Maler basert på eksempler for å instruere modellen
- **Instruksjoner valgt av verten**: Maler som verten kan inkludere i modellkonteksten; de gir ikke serveren mulighet til å overstyre vertens systeminstruksjoner
- **Dynamiske maler**: Parametriserte ledetekster som tilpasses bestemte kontekster

Ledetekster støtter variabelsubstitusjon og kan oppdages via `prompts/list` og hentes med `prompts/get`:

```markdown
Generate a {{task_type}} for {{product}} targeting {{audience}} with the following requirements: {{requirements}}
```

Dette er illustrerende maltekst, ikke en MCP-melding på ledningen eller en påkrevd
syntaks for interpolering. Serveren implementerer argumentutskifting; brukeren
velger vanligvis en ledetekst via verten.

#### Verktøy

**Verktøy** er kjørbare funksjoner som en modell kan foreslå å bruke. Verten utfører policy- og samtykkekontroller, og MCP-klienten sender deretter kallet til serveren. Verktøyene representerer «verbene» i MCP-økosystemet:

- **Kjørbare funksjoner**: Avgrensede operasjoner som modeller kan kalle med bestemte parametere
- **Integrasjon med eksterne systemer**: API-kall, databasespørringer, filoperasjoner, beregninger
- **Unik identitet**: Hvert verktøy har et eget navn, en beskrivelse og et parameterskjema
- **Strukturerte inndata//utdata**: Verktøy godtar validerte parametere og returnerer strukturerte svar med angitte typer
- **Handlingsfunksjoner**: gjør det mulig for modeller å utføre handlinger i den virkelige verden og hente sanntidsdata

Verktøy defineres med JSON Schema for parameterverifisering og oppdages via `tools/list` og kjøres via `tools/call`. Verktøy kan også inneholde **ikoner** som ekstra metadata for bedre presentasjon i brukergrensesnittet.

**Verktøyannotasjoner**: Verktøy støtter atferdsannotasjoner (for eksempel `readOnlyHint`, `destructiveHint`) som beskriver tiltenkt atferd. Dette er ubetrodde hint, ikke tillatelser eller bevis på sikkerhet.

Denne konseptuelle verktøydefinisjonen er protokolldata, ikke et registreringskall fra et SDK:

```json
{
  "name": "search_products",
  "description": "Search the product catalog",
  "inputSchema": {
    "type": "object",
    "properties": {
      "query": { "type": "string", "minLength": 1 },
      "category": { "type": "string" },
      "max_results": { "type": "integer", "minimum": 1, "maximum": 100 }
    },
    "required": ["query"],
    "additionalProperties": false
  }
}
```

Serveren validerer argumenter og bruker standardverdier for utelatte argumenter i sin
implementering; en JSON Schema- `default` annotasjon fyller ikke inn verdier.
Når du tilpasser MCP-verktøy for en modelltilbyder, må du bevare hele
`inputSchema`, inkludert `$defs`, referanser og sammensettingsnøkkelord. Ikke
bygg det opp igjen bare fra `properties` og `required`. Hvis tilbyderen ikke
støtter en skjemafunksjon, må du opplyse om begrensningen i stedet for å fjerne
begrensninger i stillhet. Behold validering på serversiden selv om verten også validerer.
Se de endelige [reglene for verktøyskjemata](https://modelcontextprotocol.io/specification/2026-07-28/server/tools).

## Klientprimitiver

I Model Context Protocol (MCP), **kan klienter** tilby primitiver som lar servere be vertsapplikasjonen om flere funksjoner. Disse klientprimitivene gjør det mulig å utvikle rikere og mer interaktive serverimplementasjoner som kan bruke AI-modellfunksjoner og samhandle med brukere.

### Sampling

> **Avviklet i MCP `2026-07-28`:** Sampling er fortsatt tilgjengelig av hensyn til
> kompatibilitet, men nye implementasjoner bør integrere direkte med et API fra en LLM-
> tilbyder. Funksjonen kan fjernes i den første spesifikasjonsrevisjonen som
> gis ut 28. juli 2027 eller senere. Se
> [Hva er nytt i MCP: spesifikasjonen 2026-07-28](./mcp-2026-07-28.md).

**Sampling** lar servere be klientens AI-applikasjon om språkmodellfullføringer. Denne primitiven gjør det mulig for servere å bruke LLM-funksjoner uten å legge inn egne modellavhengigheter:

- **Modelluavhengig tilgang**: Servere kan be om fullføringer uten å inkludere LLM-SDK-er eller administrere modelltilgang
- **AI knyttet til forespørselen**: En server kan be om en fullføring mens den behandler en støttet klientforespørsel, med forbehold om vertens policy
- **Rekursive LLM-interaksjoner**: støtter avanserte scenarioer der servere trenger AI-hjelp til behandling
- **Dynamisk innholdsgenerering**: lar servere lage kontekstuelle svar ved hjelp av vertens modell
- **Støtte for verktøykall**: Servere kan inkludere `tools` og `toolChoice` parametere, slik at klientens modell kan kalle verktøy under sampling

I denne revisjonen inneholder sampling av hensyn til kompatibilitet `sampling/createMessage` i
en `InputRequiredResult`; det er ikke et uavhengig RPC-kall fra server til klient.

### Roots

> **Avviklet i MCP `2026-07-28`:** Roots er fortsatt tilgjengelig av hensyn til
> kompatibilitet, men nye implementasjoner bør sende kataloger eller filer via
> verktøyparametere, ressurs-URI-er eller serverkonfigurasjon. Røtter kan fjernes
> i den første spesifikasjonsrevisjonen som utgis på eller etter 28. juli
> 2027. Se
> [Hva er endret i MCP: spesifikasjonen 2026-07-28](./mcp-2026-07-28.md).

**Røtter** gir klienter en standardisert måte å identifisere filsystem
plasseringer som er relevante for servere:

- **Filsystemhint**: Identifiser kataloger og filer som er relevante for forespørselen
- **Separat autorisasjon**: Gir ikke tilgang eller håndhever en sikkerhetsgrense
- **Funksjonalitet per forespørsel**: Klienter annonserer støtte for røtter i metadataene for forespørselen
- **URI-basert identifikasjon**: Røtter bruker `file://` URI-er til å identifisere tilgjengelige kataloger og filer

I MCP `2026-07-28`ber en server om `roots/list` via en
`InputRequiredResult` mens en støttet klientforespørsel behandles. Klienten
returnerer røttene når den prøver den opprinnelige forespørselen på nytt.

### Forespørsler om tilleggsinformasjon

**Forespørsler om tilleggsinformasjon** gjør det mulig for servere å be om mer informasjon eller bekreftelse fra brukere via klientgrensesnittet:

- **Forespørsler om brukerinndata**: Servere kan be om mer informasjon ved behov for å utføre verktøy
- **Bekreftelsesdialoger**: Be om brukerens godkjenning for sensitive operasjoner eller operasjoner med stor innvirkning
- **Interaktive arbeidsflyter**: Gjør det mulig for servere å opprette trinnvise brukerinteraksjoner
- **Dynamisk innsamling av parametere**: Samle inn manglende eller valgfrie parametere under kjøring av verktøy

Forespørsler om tilleggsinformasjon bruker `elicitation/create` metoden i en
`InputRequiredResult` for å samle inn brukerinndata via klientens grensesnitt.
Verten må annonsere den relevante funksjonaliteten for forespørsler om tilleggsinformasjon. Den kan avslå
eller avbryte, og serveren må ikke gå ut fra at forespørselen prøves på nytt. Skjemabasert innhenting
må ikke samle inn passord, tokener eller andre sensitive legitimasjonsopplysninger.

**Innhenting via URL-modus**: Servere kan be om en nettinteraksjon utenfor systemet.
Verten viser målet slik at brukeren kan kontrollere det. Når brukeren fullfører interaksjonen,
gir ikke dette i seg selv autorisasjon til å utføre en urelatert verktøyhandling. I denne
revisjonen får klienten vite resultatet ved å prøve den opprinnelige forespørselen på nytt, ikke
via `notifications/elicitation/complete`.

### Logging

> **Utfaset i MCP `2026-07-28`:** Logging er fortsatt tilgjengelig av hensyn til
> kompatibilitet, men nye implementasjoner bør bruke `stderr` med stdio og
> OpenTelemetry for strukturert observerbarhet. Logging kan fjernes
> i den første spesifikasjonsrevisjonen som utgis på eller etter 28. juli 2027. Se
> [Hva er endret i MCP: spesifikasjonen 2026-07-28](./mcp-2026-07-28.md).

**Logging** lar servere sende strukturerte loggmeldinger til klienter for feilsøking, overvåking og operasjonell innsikt:

- **Feilsøkingsstøtte**: Gjør det mulig for servere å oppgi detaljerte kjøringslogger for feilsøking
- **Operasjonell overvåking**: Send statusoppdateringer og ytelsesmålinger til klienter
- **Feilrapportering**: Oppgi detaljert feilinformasjon og diagnostiske opplysninger
- **Revisjonsspor**: Opprett omfattende logger over serveroperasjoner og beslutninger

Kompatibilitetslogging krever `io.modelcontextprotocol/logLevel` i den
opprinnelige forespørselens `_meta`; uten den må serveren ikke sende ut
`notifications/message`. `logging/setLevel` ble fjernet. Skriv aldri diagnostiske
logger til stdout for en stdio-server, som er reservert for protokollmeldinger.

## Informasjonsflyt i MCP

Model Context Protocol (MCP) definerer en strukturert informasjonsflyt mellom verter, klienter, servere og modeller. Når du forstår denne flyten, blir det tydeligere hvordan brukerforespørsler behandles, og hvordan eksterne verktøy og data integreres i modellens svar.

- **Verten oppretter en klient**
  Verten oppretter en protokollklient for en server ved hjelp av stdio eller Streamable HTTP, de to standardtransportene. Egendefinerte transporter krever en uttrykkelig avtale; WebSocket er ikke en standard MCP-transport.

- **Versjons- og funksjonsoppdagelse**
  Klienten kan kalle `server/discover` for å finne ut hvilke versjoner og funksjoner serveren støtter. Hver forespørsel inneholder versjonen og klientens funksjoner i `_meta`; ingen initialiseringshåndtrykk oppretter en økt.

- **Brukerforespørsel**  
  Brukeren samhandler med verten (for eksempel ved å skrive inn en ledetekst eller kommando). Verten koordinerer modellens samtale; MCP-klienten erstatter ikke verten eller kaller modellen på dens vegne.

- **Bruk av ressurser eller verktøy**  
  - Klienten kan be serveren om mer kontekst eller ressurser (for eksempel filer, databaseoppføringer eller artikler i en kunnskapsbase) for å berike modellens forståelse.
  - Hvis modellen foreslår et verktøy (for eksempel for å hente data eller utføre en beregning), kontrollerer verten tillatelser og eventuell nødvendig godkjenning før klienten sender navnet og argumentene til serveren.

- **Serverkjøring**  
  Serveren mottar ressurs- eller verktøyforespørselen, utfører de nødvendige operasjonene (for eksempel ved å kjøre en funksjon, spørre en database eller hente en fil), og returnerer resultatene til klienten i et strukturert format.

- **Generering av svar**  
  Klienten returnerer protokollresultatet til verten. Verten behandler innhold fra serveren som upålitelige data og avgjør hva som skal inkluderes i samhandlingen med modellen.

- **Presentasjon av resultatet**  
  Verten viser modellens svar og relevante verktøy- eller ressursresultater til brukeren. MCP standardiserer ikke API-et til modelltilbyderen eller vertens brukergrensesnitt.

Denne flyten gjør det mulig for MCP å støtte avanserte, interaktive og kontekstbevisste KI-applikasjoner ved å koble modeller sømløst til eksterne verktøy og datakilder.

## Protokollarkitektur og lag

MCP består av to separate arkitekturlag som samarbeider om å tilby et komplett kommunikasjonsrammeverk:

### Datalaget

Det **datalaget** implementerer MCP-protokollens kjerne ved hjelp av **JSON-RPC 2.0** som fundament. Dette laget definerer meldingsstrukturen, semantikken og samhandlingsmønstrene:

#### Kjernekomponenter

- **JSON-RPC 2.0-protokoll**: All kommunikasjon bruker et standardisert JSON-RPC 2.0-meldingsformat for metodekall, svar og varsler
- **Versjonering og oppdagelse**: Angir protokollversjon og klientfunksjoner per forespørsel; `server/discover` viser serverstøtte
- **Serverprimitiver**: Gjør det mulig for servere å tilby kjernefunksjonalitet gjennom verktøy, ressurser og ledetekster
- **Klientinndata**: Bruker MRTR for brukerforespørsler om tilleggsinformasjon (forespørsler om mer informasjon); Sampling og Roots er fortsatt utfasede kompatibilitetsfunksjoner
- **Varsler**: Skiller abonnementer på endringer som brukeren har valgt å motta, fra fremdrift knyttet til forespørsler

#### Viktige funksjoner

- **Forhandling om protokollversjon**: Bruker datobasert versjonering (ÅÅÅÅ-MM-DD) for å sikre kompatibilitet
- **Funksjonsoppdagelse**: Klienter kan oppdage serverens funksjoner og angi sine egne i hver forespørsel
- **Eksplisitt applikasjonstilstand**: Tilstand adresseres gjennom vanlige argumenter, for eksempel et handlekurvhåndtak opprettet av serveren, ikke gjennom skjulte protokolløkter; et håndtak erstatter aldri autorisasjon

### Transportlaget

Det **transportlaget** håndterer kommunikasjonskanaler, meldingsramming og autentisering mellom MCP-deltakere:

#### Støttede transportmekanismer

1. **STDIO-transport**:
   - Bruker JSON-RPC med linjeskift som skilletegn på standard inndata/og standard utdata for direkte kommunikasjon mellom prosesser
   - Egnet for lokale prosesser på samme maskin uten en HTTP-lytter
   - Brukes ofte til lokale MCP-serverimplementeringer

2. **Streamable HTTP-transport**:
   - Bruker HTTP POST for meldinger fra klient til server  
   - Returnerer enten JSON eller en forespørselsspesifikk Server-Sent Events (SSE) respons, en strøm av hendelser over HTTP; HTTP-klienter må støtte begge deler
   - Muliggjør kommunikasjon med eksterne servere over nettverk
   - Bruker MCPs OAuth-autorisasjonsspesifikasjon for beskyttede eksterne servere
   - Har ingen frittstående GET-hendelsesstrøm; endringer som brukeren har valgt å motta, bruker en POST `subscriptions/listen` responstrøm

#### Transportabstraksjon

Transportlaget abstraherer kommunikasjonsdetaljene fra datalaget, slik at det samme JSON-RPC 2.0-meldingsformatet kan brukes på tvers av alle transportmekanismer. Denne abstraksjonen gjør det mulig for applikasjoner å bytte sømløst mellom lokale og eksterne servere.

### Sikkerhetshensyn

MCP-implementeringer må følge flere kritiske sikkerhetsprinsipper for å sikre trygge, pålitelige og sikre interaksjoner på tvers av alle protokolloperasjoner:

- **Brukersamtykke og kontroll**: Brukere må gi uttrykkelig samtykke før data åpnes eller operasjoner utføres. De bør ha tydelig kontroll over hvilke data som deles, og hvilke handlinger som er autorisert, støttet av intuitive brukergrensesnitt for gjennomgang og godkjenning av aktiviteter.

- **Datavern**: Brukerdata skal bare eksponeres med uttrykkelig samtykke og må beskyttes med egnede tilgangskontroller. MCP-implementeringer må beskytte mot uautorisert dataoverføring og sørge for at personvernet ivaretas gjennom alle interaksjoner.

- **Verktøysikkerhet**: Gjør tilgjengelige verktøy og bruken av dem synlige, la brukerne avslå dem, og bekreft sensitive handlinger eller handlinger med store konsekvenser. MCP krever ikke en separat bekreftelsesdialog for hvert kall. Autorisasjon på serversiden er fortsatt påkrevd selv om en vert har godkjent kallet.

Dette er implementeringsansvar, ikke garantier som følger av bare
å bruke MCP. For HTTP må du validere `Origin`, knytte lyttere for lokal utvikling til
loopback og autentisere beskyttede forespørsler. Se
[kravene til transportsikkerhet](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint).

## Kodeeksempler: nøkkelkomponenter

Disse komplette stdio-serverne eksponerer et `add` verktøy. Aritmetikken gjør eksemplet
deterministisk: ingen vær-API, legitimasjonsopplysninger eller konto hos en modelltilbyder er nødvendig.
Hvert SDK håndterer innramming, oppdagelse, metadata per forespørsel og resultatkonvolutter.
Bruk en klient som er konfigurert for MCP `2026-07-28`, ikke en klient som bare støtter `initialize`.
Dette er referanseimplementeringer, ikke forutsetninger for den konseptuelle
øvelsen. Følg den veiledede konfigureringen ved å kjøre
[den første serverleksjonen](../03-GettingStarted/01-first-server/README.md) i stedet;
den inneholder miljøet og arbeidsflyten for testing.

### .NET: attributter og avhengighetsinjeksjon

Med .NET SDK 10 oppretter du et konsollprosjekt og legger til de fastlåste pakkene:

```shell
dotnet new console -f net10.0 -n ConceptsServer
cd ConceptsServer
dotnet add package ModelContextProtocol --version 2.4.0
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

Erstatt `Program.cs` med:

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(options =>
    options.LogToStandardErrorThreshold = LogLevel.Trace);
builder.Services
    .AddMcpServer(options => options.ProtocolVersion = "2026-07-28")
    .WithStdioServerTransport()
    .WithTools<CalculatorTools>();

await builder.Build().RunAsync();

[McpServerToolType]
public sealed class CalculatorTools
{
    [McpServerTool(Name = "add"), Description("Add two numbers.")]
    public static double Add(double a, double b) => a + b;
}
```

Bygg med `dotnet build`. Konfigurer MCP-klienten til å starte `dotnet` med
den kompilerte `ConceptsServer.dll` banen som argument. Bruk den kompilerte DLL-filen
i stedet for `dotnet run` slik at byggutdata ikke kan forurense stdout.
Attributter beskriver verktøyet; .NETs generiske vert registrerer det og håndterer
avslutning av serverprosessen. Denne vertsabstraksjonen i .NET er ikke KI-verten
som ble beskrevet tidligere i leksjonen.
Den eksplisitte protokollversjonen avviser eldre initialisering.

Kilder: [hurtigstart for# C SDK v2.4.0](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/samples/QuickstartWeatherServer/Program.cs)
og [alternativ for protokollversjon](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/src/ModelContextProtocol.Core/Server/McpServerOptions.cs).

### Java: moderne serverfunksjoner

Java-SDK-et deler den moderne protokollen inn i
`io.modelcontextprotocol.modern`. En verktøyfunksjon tilbyr både en listeoperasjon
og et navneoppslag; transporten betjener protokollen uten et initialiserings
håndtrykk.

Med JDK 25 og Maven oppretter du en tom prosjektkatalog og legger denne
`pom.xml` i den:

```xml
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>example</groupId>
  <artifactId>concepts-server</artifactId>
  <version>1.0.0</version>
  <properties>
    <maven.compiler.release>25</maven.compiler.release>
    <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
  </properties>
  <build>
    <plugins>
      <plugin>
        <groupId>org.apache.maven.plugins</groupId>
        <artifactId>maven-compiler-plugin</artifactId>
        <version>3.14.1</version>
      </plugin>
    </plugins>
  </build>
  <dependencies>
    <dependency>
      <groupId>io.modelcontextprotocol.sdk</groupId>
      <artifactId>mcp</artifactId>
      <version>2.2.0</version>
    </dependency>
  </dependencies>
</project>
```

Opprett `src/main/java` katalogene i prosjektet, og lagre deretter dette som
`src/main/java/AddServer.java`:

```java
import io.modelcontextprotocol.json.McpJsonDefaults;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.Implementation;
import io.modelcontextprotocol.modern.McpSchema.TextContent;
import io.modelcontextprotocol.modern.McpSchema.Tool;
import io.modelcontextprotocol.modern.server.McpRequestContext;
import io.modelcontextprotocol.modern.server.McpServer;
import io.modelcontextprotocol.modern.server.McpSyncResponse;
import io.modelcontextprotocol.modern.server.feature.McpSyncTool;
import io.modelcontextprotocol.modern.server.feature.McpSyncToolRepository;
import io.modelcontextprotocol.modern.server.feature.ToolsFeature;
import io.modelcontextprotocol.modern.server.feature.ToolsPage;
import io.modelcontextprotocol.modern.server.transport.StdioMcpTransport;
import java.util.List;
import java.util.Map;

public class AddServer {
    public static void main(String[] args) {
        var definition = Tool.builder("add", Map.of(
                "type", "object",
                "properties", Map.of("a", Map.of("type", "number"),
                                     "b", Map.of("type", "number")),
                "required", List.of("a", "b"),
                "additionalProperties", false))
                .description("Add two numbers.").build();
        var add = McpSyncTool.of(definition, (context, request) -> {
            double a = ((Number) request.arguments().get("a")).doubleValue();
            double b = ((Number) request.arguments().get("b")).doubleValue();
            return McpSyncResponse.result(CallToolResult.builder()
                    .addContent(TextContent.builder(Double.toString(a + b)).build())
                    .build());
        });
        var tools = new McpSyncToolRepository() {
            public ToolsPage list(McpRequestContext context, String cursor) {
                return ToolsPage.of(List.of(definition));
            }
            public McpSyncTool find(McpRequestContext context, String name) {
                return "add".equals(name) ? add : null;
            }
        };
        var server = McpServer.builder()
                .serverInfo(Implementation.builder("Concepts", "1.0.0").build())
                .supportedVersions(List.of("2026-07-28"))
                .feature(ToolsFeature.ofSync(tools)).build();
        var transport = new StdioMcpTransport(server, McpJsonDefaults.getMapper());
        try {
            transport.start().block();
        } finally {
            transport.closeGracefully().block();
            server.closeGracefully();
        }
    }
}
```

Bygg klassen og kopier kjøretidsavhengighetene:

```shell
mvn -B -ntp compile dependency:copy-dependencies
```

Konfigurer klienten til å starte `java` med argumentene `-cp`,
`target/classes;target/dependency/*`og `AddServer`, med prosjektets
katalog som arbeidskatalog. På Linux og macOS bruker du `:` i stedet for
`;` som skilletegn i klassestien. Funksjonen validerer argumentene før
behandleren kjøres. Hold prosessen i gang med `start().block()` til stdin lukkes.

For et Java-prosjekt basert på et rammeverk og byggeinstruksjoner kan du bruke
[Java-løsningen for den første serveren](../03-GettingStarted/01-first-server/solution/java/README.md).
Kilder: [moderne stdio-servertestoppsett](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-test/src/test/java/io/modelcontextprotocol/modern/client/StdioTestServer.java)
og [validert verktøyfunksjon](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-core/src/main/java/io/modelcontextprotocol/modern/server/feature/ToolsFeature.java).

### Python: typehint og dekoratorer

Bruk Python 3.13.17 og den offisielle `mcp` pakken, ikke den separate
tredjeparts `fastmcp` pakken:

```shell
python -m venv .venv
python -m pip --python .venv install "mcp==2.3.0"
```

Kjør installasjonskommandoen med en nyere pip-versjon som støtter `--python`, eller
aktiver `.venv` og kjør `python -m pip install "mcp==2.3.0"`.
Lagre dette som `server.py`:

```python
from mcp.server import MCPServer

mcp = MCPServer("Concepts", version="1.0.0")


@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

Konfigurer klienten til å starte Python-tolken i det virtuelle miljøet
med den absolutte `server.py` banen. Typehint genererer argumentskjemaet;
dekoratoren registrerer funksjonen. Denne serveren støtter moderne forespørsler;
SDK-et støtter også eldre klienter, så konfigurer klienten uttrykkelig for
`2026-07-28` når du gjennomgår denne leksjonen.

Kilde: [minimal server for Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/docs_src/index/tutorial001.py)
og [serverimplementering](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py).

### JavaScript: skjemaer og en serverfabrikk

Bruk Node.js 26.14.0. Installer den modulære serveren i en tom katalog
pakken og Zod:

```shell
npm init -y
npm install --save-exact @modelcontextprotocol/server@2.4.0 zod@4.6.7
```

Lagre dette som `server.mjs` (filtypen `.mjs` aktiverer ES-moduler):

```javascript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer() {
  const server = new McpServer({ name: "Concepts", version: "1.0.0" });
  server.registerTool(
    "add",
    {
      description: "Add two numbers.",
      inputSchema: z.object({ a: z.number(), b: z.number() })
    },
    ({ a, b }) => ({
      content: [{ type: "text", text: String(a + b) }]
    })
  );
  return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
```

Konfigurer klienten til å starte `node` med den absolutte `server.mjs` banen.
`registerTool` knytter et validert skjema til implementeringen.
`serveStdio` velger moderne serveratferd; direkte tilkobling av en server til
`StdioServerTransport` er den eldre måten i dette SDK-et, selv om en versjon er
konfigurert. `legacy: "reject"` forhindrer utilsiktet tilbakefall.

Kilder: [TypeScript SDK v2.4.0-registreringseksempler](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.examples.ts)
og [moderne stdio-inngangspunkt](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/serveStdio.ts).

### Prøv samme operasjon på tvers av språk

Hvis du allerede har konfigurert en moderne klient, send `server/discover`, deretter `tools/list`, og kall `add`
med `{"a": 2, "b": 3}`. Resultatet skal representere `5`. SDK-ene kan pakke inn et
primitivt resultat på en annen måte, så undersøk `content` og, når den finnes,
`structuredContent` i stedet for å anta at alle SDK-er returnerer identisk tekst.
Send også et ikke-numerisk argument, og bekreft at det feiler i stedet for å produsere en
vellykket sum. Undersøk hvilke versjoner oppdagelsen støtter, og de faktiske forespørsels-
metadataene: En kjørende prosess alene beviser ikke hvilken protokoll den betjener.

Alle de fire innebygde serverne bruker stdio og venter på klientinndata. Å kjøre én av dem i
en vanlig terminal skriver ikke ut et chatsvar. Bruk stdout utelukkende
til MCP-meldinger, og bruk stderr til diagnostikk. Hvis klienten ikke kan starte
serveren, må du kontrollere den kjørbare filen og den absolutte banen til skriptet eller DLL-filen, arbeidskatalogen
og den installerte SDK-versjonen. Hvis oppdagelsen mislykkes, må du kontrollere at
klienten bruker `2026-07-28` i stedet for det eldre initialiseringshåndtrykket.
Undersøk serverens stderr i stedet for å anta at en kjørende prosess
svarer. Hvis du vil ha en veiledning for klienter, kan du se
[klientleksjonen](../03-GettingStarted/02-client/README.md).

## Sikkerhet og autorisasjon

MCP inneholder flere innebygde konsepter og mekanismer for å håndtere sikkerhet og autorisasjon gjennom hele protokollen:

1. **Kontroll av verktøytillatelser**:  
  Klienter kan angi hvilke verktøy en modell kan bruke for hver forespørsel eller arbeidsflyt.
  Dette begrenser utilsiktet eksponering for modellen, men er ikke tilgangskontroll
  på serversiden. Serveren må autorisere den som ringer, uavhengig av dette, for hver forespørsel.

2. **Autentisering**:  
  Beskyttede eksterne servere følger MCPs OAuth-autorisasjonsspesifikasjon.
  Valider bearer-token mot den tiltenkte ressursen, og skill mellom
  autentisering (hvem som ringer) og autorisasjon (hva de kan gjøre).

3. **Validering**:  
  Hvert verktøy definerer forventede typer og begrensninger, og serveren må validere
  argumentene før kjøring. Skjemavalidering alene forhindrer ikke injeksjon:
  bruk parameteriserte databaseforespørsler, trygge API-er for underprosesser og eksplisitte banebegrensninger
  i implementasjonen.

4. **Frekvensbegrensning**:  
  For å forhindre misbruk og sikre rettferdig bruk av serverressurser kan MCP-servere
  implementere frekvensbegrensning for verktøykall og ressurstilgang. Frekvensbegrensninger kan
  gjelde per bruker, legitimasjon, operasjon eller globalt.

Ved å kombinere disse mekanismene gir MCP et sikkert grunnlag for å integrere språkmodeller med eksterne verktøy og datakilder, samtidig som brukere og utviklere får finkornet kontroll over tilgang og bruk.

## Protokollmeldinger og kommunikasjonsflyt

MCP-kommunikasjon bruker strukturerte **JSON-RPC 2.0** meldinger for å legge til rette for tydelig og pålitelig samhandling mellom verter, klienter og servere. Protokollen definerer bestemte meldingsmønstre for ulike typer operasjoner:

### Kjernemeldingstyper

#### Forespørselsmetadata og oppdagelse

- **Metadata per forespørsel**: Hver `2026-07-28` forespørsel er selvstendig.
  Protokollversjon og klientfunksjoner i `_meta` er påkrevd. Klientens
  identitet (`clientInfo`) er en SHOULD: Eksemplene i dette kurset sender den som en
  konvensjon og godtar forespørsler uten den. Alle tre er selvoppgitte
  klientpåstander, ikke autentisering; aldri autoriser en forespørsel basert på
  dem. Trinnet `identity-is-optional` i
  [3.17-ledningstranskriptet](../../../03-GettingStarted/17-stateless-core/wire-transcript.json)
  tester dette.
- **`server/discover` Forespørsel**: Henter støttede protokollversjoner, serverens
  identitet, funksjoner og utvidelser når klienten trenger dem.
- **Streamable HTTP-headere**: HTTP-forespørsler inkluderer `MCP-Protocol-Version` og
  `Mcp-Method`; `tools/call`, `resources/read`, og `prompts/get` inkluderer også
  `Mcp-Name`, som samsvarer med forespørselens `name` eller ressursens `uri`. Protokollheaderen
  må samsvare med versjonsmetadataene i forespørselen.

Håndtrykket og økt-ID-er på protokollnivå `initialize`/`notifications/initialized` tilhører tidligere protokollrevisjoner og er ikke en del av MCP
Discovery-meldinger `2026-07-28`.

#### Oppdagelsesmeldinger

- **`tools/list` Forespørsel**: Oppdager tilgjengelige verktøy på serveren
- **`resources/list` Forespørsel**: Viser tilgjengelige ressurser (datakilder)
- **`prompts/list` Forespørsel**: Henter tilgjengelige promptmaler

#### Utføringsmeldinger

- **`tools/call` Forespørsel**: Kjører et bestemt verktøy med oppgitte parametere
- **`resources/read` Forespørsel**: Henter innhold fra en bestemt ressurs
- **`prompts/get` Forespørsel**: Henter en promptmal med valgfrie parametere

#### Inndataforespørsler på klientsiden

- **`elicitation/create`**: Serveren ber om inndata fra brukeren gjennom klienten
  grensesnitt mens en klientforespørsel behandles.
- **`sampling/createMessage`**: Foreldet serverforespørsel om fullføring fra en LLM.
- **`roots/list`**: Foreldet serverforespørsel om klientens filsystemrøtter.

Under `2026-07-28`, bruker inndataforespørsler fra server til klient mønsteret med flere rundreiser
`InputRequiredResult` i stedet for å være avhengige av en vedvarende økt.

#### Varslingsmeldinger

Endringsvarsler krever en støttet `subscriptions/listen` forespørsel med
det tilhørende eksplisitte abonnementsfilteret og en bekreftelse. De kringkastes ikke
til alle tilkoblede klienter:

- **`notifications/tools/list_changed`**: Serveren varsler klienten om verktøyendringer
- **`notifications/resources/list_changed`**: Serveren varsler klienten om ressursendringer  
- **`notifications/prompts/list_changed`**: Serveren varsler klienten om promptendringer

Forespørselsavgrenset `notifications/progress` krever et fremdriftstoken fra
klienten og er knyttet til den opprinnelige forespørselen, ikke til
endringsabonnementsstrømmen. Fullførte, hurtigbufferbare resultater fra oppdagelse, lister og
lesing av ressurser krever `ttlMs` og `cacheScope`; bruk den oppgitte
ferskheten, og isoler private hurtigbuffere etter autorisasjonskontekst, ikke bare etter
bruker. Ikke hurtigbufre midlertidige MRTR-resultater eller resultater fra nye forsøk med
`inputResponses` eller `requestState`. Se
[abonnementer](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
og [hurtigbufring](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching).

### Meldingsstruktur

Alle MCP-meldinger følger JSON-RPC 2.0-formatet med:

- **Forespørselsmeldinger**: Inkluderer `id` og `method`; moderne MCP-forespørsler krever også `params._meta`, selv om JSON-RPC-grunnspesifikasjonen gjør `params` valgfritt
- **Svarmeldinger**: Inkluderer `id` og enten `result` eller `error`  
- **Varslingsmeldinger**: Inkluderer `method` og valgfritt `params` (ingen `id` eller svar forventes)

Vellykkede resultatobjekter krever også `resultType`: `"complete"` for et endelig
resultat, eller `"input_required"` for et midlertidig MRTR-resultat. Behandle manglende
`resultType` som `"complete"` bare fra en server med en eldre protokollrevisjon; en server fra 2026-07-28 MÅ sende den. En klient MÅ anse en
verdi den ikke gjenkjenner, som ugyldig. Protokollfeil
`resultType` bruker en JSON-RPC
; en verktøykjøringsfeil kan i stedet være et fullført `error`verktøyresultat med
. Ikke behandle noen av dem som vellykket utdata. `isError: true`Denne strukturerte kommunikasjonen sikrer pålitelig, sporbar og utvidbar samhandling som støtter avanserte scenarioer som sanntidsoppdateringer, sammenkjedede verktøykall og robust feilhåndtering.

Tasks-utvidelsen

### I MCP

, er Tasks en offisiell utvidelse, ikke en eksperimentell `2026-07-28`kjernefunksjon. Den bruker en redesignet
, og `tasks/get`, `tasks/update`livssyklus;
`tasks/cancel` ble fjernet. Det eksperimentelle `tasks/list` Tasks-API-et er ikke bakoverkompatibelt med denne utvidelsen. Se
`2025-11-25` Hva er nytt i MCP: Spesifikasjonen fra 2026-07-28
[Tasks](./mcp-2026-07-28.md).

**gir varige utføringsomslag for utsatt henting av resultater og** statussporing:
Langvarige operasjoner

- **Spor ressurskrevende beregninger, automatisering av arbeidsflyter og satsvis behandling**: Utsatte resultater
- **Kontroller oppgavestatus og hent resultater når operasjonene er fullført**: Statussporing
- **Overvåk oppgavefremdrift gjennom definerte livssyklustilstander**: Operasjoner i flere trinn
- **Støtt komplekse arbeidsflyter som strekker seg over flere samhandlinger**: Tasks pakker inn standard MCP-forespørsler for å muliggjøre asynkrone utføringsmønstre for operasjoner som ikke kan fullføres umiddelbart.

Viktige punkter

## Arkitektur

- **MCP bruker en klient-server-arkitektur der verter håndterer flere klienttilkoblinger til servere**: Deltakere
- **Økosystemet omfatter verter**: KI-applikasjoner (, klienter)protokollkoblinger (og servere)funksjonstilbydere (Transportmekanismer)
- **Kommunikasjonen støtter stdio**: lokalt (og Streamable) HTTP
  eksternt (fjerner den frittstående GET-hendelsesstrømmen); `2026-07-28` Kjerneprimitiver
- **Servere eksponerer verktøy**: kjørbare funksjoner (, ressurser)datakilder (og prompter)maler (Klientprimitiver)
- **Elicitation støtter brukerinndata, mens Sampling og**: Roots beholdes bare som foreldede kompatibilitetsfunksjoner
  Utvidelser
- **Den offisielle Tasks-utvidelsen tilbyr varig utføring**: av omslag for langvarige operasjoner
  Protokollgrunnlag
- **Bygger på JSON-RPC 2.0 med datobasert versjonering**: gjeldende:
  (Sanntidsfunksjoner `2026-07-28`)
- **Støtter valgfrie endringsabonnementer og forespørselsavgrensede fremdriftsvarsler**: Sikkerhet først
- **Eksplisitt brukersamtykke, personvern og sikker transport er grunnleggende krav**: Øvelse

## Øv uten å installere noe:

En bruker ber en assistent om å legge sammen 2 og 3. Identifiser verten, klienten, serveren,

1. verktøyet, inndataene og resultatet i dette scenarioet.
   Nevn én handling verten bør utføre før et betydningsfullt verktøykall.
2. Utform et verktøy som er nyttig innenfor ditt fagområde. Skriv navnet, inndataparametrene,
3. forventet utdata og en situasjon der en modell kan foreslå det.
   Kontroller arbeidet ditt

**Assistentapplikasjonen er verten, MCP-komponenten dens:** er klienten, og kalkulatorprogrammet er serveren. Verktøyet dens
verktøy `add` mottar
og `2` og returnerer `3` . Verten bør vise handlingen og be om `5`bekreftelse når den er sensitiv eller har vesentlige konsekvenser; serveren må
likevel autorisere forespørselen. Svaret på ditt eget verktøy vil variere.
Hva nå

---

## Fortsett til

revisjonen fra 2026-07-28 [for å forstå](./mcp-2026-07-28.md) den gjeldende forespørselsmodellen og kjenne igjen eldre eksempler. Bygg deretter en
første server
[.](../03-GettingStarted/01-first-server/README.md)sikkerhetsleksjonen
[følger den innledende praktiske](../02-Security/README.md) rekken.
.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->