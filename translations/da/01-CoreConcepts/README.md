# MCP's grundbegreber: hosts, klienter og servere

**Forrige:** [Introduktion til MCP](../00-Introduction/README.md) ·
**Næste:** [Revisionen fra 2026-07-28](./mcp-2026-07-28.md)

Denne lektion tager udgangspunkt i [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![MCP's grundbegreber](../../../translated_images/da/02.8203e26c6fb5a797.webp)](https://youtu.be/earDzWGtE84)

Vælg billedet ovenfor for at se den valgfrie video til lektionen. Den kan vise en
ældre protokolrevision; brug denne lektion som grundlag for den aktuelle anmodningsmodel.

Model [Context Protocol (MCP)](https://github.com/modelcontextprotocol)
giver en standardiseret måde, hvorpå programmer kan oprette forbindelse til eksterne værktøjer og
data. En stor sprogmodel (LLM) kan foreslå brugen af et værktøj, men
programmet bestemmer, om anmodningen skal sendes, og hvad der skal deles.

**Forudsætning:** Læs [introduktionen](../00-Introduction/README.md). Intet
programmeringsmiljø, ingen konto eller tidligere erfaring med MCP er nødvendig for den
begrebsmæssige øvelse.

**Anslået tid:** 20–40 minutter, eksklusive opsætning og downloads. Læs
arkitekturen, serverprimitiverne, informationsflowet og de vigtigste pointer, og
gennemfør derefter øvelsen. Protokoldetaljer og sprogspecifik kode er
valgfrit referencemateriale; vend tilbage til dem efter den første serverlektion.

## Begreber, du bør kende

- **Protokol:** aftalte regler for udveksling af meddelelser.
- **Host:** det program, du bruger. Dets **klient** sender MCP-meddelelser til en
  **server**, et program, der stiller funktioner til rådighed.
- **Transport:** hvordan meddelelser sendes. Standard input/output (stdio) forbinder
  lokale processer; Streamable HTTP sender meddelelser via HTTP.
- **JSON-RPC:** et format til anmodninger og svar skrevet i JSON. Et
  **skema** beskriver dataenes struktur og begrænsninger, f.eks. for værktøjsinput.
- **Funktion:** en understøttet funktionalitet. **Opdagelse** lader en klient finde ud af, hvad en
  server understøtter; en **URI** er en identifikator for en ressource.
- **Anmodning med flere rundrejser (MRTR):** en anmodning, hvor serveren returnerer et
  resultat, der kræver input, hvorefter klienten kan prøve igen med det ønskede input.

## Vigtige læringsmål

Når du er færdig med denne lektion, kan du:

- Forstå MCP's klient-server-arkitektur.
- Identificere roller og ansvar for Hosts, Clients og Servers.
- Analysere de centrale funktioner, der gør MCP til et fleksibelt integrationslag.
- Forstå informationsflowet i MCP-økosystemet.
- Beskrive en sikker værktøjsanmodning og teste din forståelse med et eksempel.

## MCP-arkitektur: et nærmere kig

MCP-økosystemet bygger på en klient-server-model. Denne modulære struktur gør det muligt for AI-programmer effektivt at interagere med værktøjer, databaser, API'er og kontekstuelle ressourcer. Lad os gennemgå arkitekturens centrale komponenter.

Grundlæggende følger MCP en klient-server-arkitektur, hvor et host-program kan oprette forbindelse til flere servere:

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

- **MCP-hosts**: Programmer som VSCode, Claude Desktop, IDE'er eller AI-værktøjer, der vil have adgang til data via MCP
- **MCP-klienter**: Protokolkomponenter, der opretholder én logisk relation
  til en server; MCP `2026-07-28` anmodninger er ikke afhængige af én vedvarende
  forbindelse eller session
- **MCP-servere**: Lette programmer, der hver især stiller bestemte funktioner til rådighed via den standardiserede Model Context Protocol
- **Lokale datakilder**: Filer, databaser og tjenester på din computer, som MCP-servere kan få sikker adgang til
- **Eksterne tjenester**: Eksterne systemer på internettet, som MCP-servere kan oprette forbindelse til via API'er.

MCP-specifikationen er en standard under udvikling, der bruger datobaseret versionsnummerering i
(formatet ÅÅÅÅ-MM-DD). Den aktuelle stabile protokolversion er **2026-07-28**
(kontrolleret den 3. december 2026). Se
[protokolspecifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/).

> **Aktuel udgave:** MCP `2026-07-28` gør protokollen tilstandsløs på
> transportlaget ved at fjerne `initialize` håndtrykket og sessions-id'er på protokolniveau. Den formaliserer også en udvidelsesramme og udfaser
> Roots, Sampling og Logging til fordel for nyere mønstre. Se
> for
> [Hvad er ændret i MCP: Specifikationen 2026-07-28](./mcp-2026-07-28.md)
> en forklaring og vejledning til migrering. De valgfrie kodeeksempler nedenfor
> målretter `2026-07-28`; lektionen om udgivelsen angiver sammenligningen med den historiske version.

### 1. Hosts

I Model Context Protocol (MCP), **er Hosts** AI-programmer, der fungerer som den primære grænseflade, hvorigennem brugerne interagerer med protokollen. Hosts koordinerer flere MCP-servere via dedikerede klienter, med én logisk klientrelation pr. server. Eksempler på Hosts omfatter:

- **AI-programmer**: Claude Desktop, Visual Studio Code, Claude Code
- **Udviklingsmiljøer**: IDE'er og kodeeditorer med MCP-integration  
- **Brugerdefinerede programmer**: Formålsbyggede AI-agenter og værktøjer

**Hosts** er programmer, der koordinerer interaktioner med AI-modeller. De:

- **Orkestrerer AI-modeller**: Kører LLM'er eller interagerer med dem for at generere svar og koordinere AI-arbejdsforløb
- **Administrerer klientrelationer**: Opretter og administrerer én MCP-klient for hver MCP
  server, som hosten bruger
- **Styrer brugergrænsefladen**: Håndterer samtaleflow, brugerinteraktioner og præsentation af svar  
- **Håndhæver sikkerhed**: Styrer tilladelser, sikkerhedsbegrænsninger og godkendelse
- **Håndterer brugersamtykke**: Administrerer brugerens godkendelse af datadeling og værktøjskørsel

### 2. Klienter

**Klienter** er protokolkomponenter, som en host opretter til bestemte MCP
servere. Dette er en logisk en-til-en-relation, ikke et krav om en
vedvarende netværksforbindelse. I MCP `2026-07-28`er hver anmodning
selvstændig og kan håndteres af enhver serverinstans.

**Klienter** er forbindelseskomponenter i host-programmet. De:

- **Protokolkommunikation**: Sender JSON-RPC 2.0-anmodninger, f.eks. `tools/call`, `resources/read`og `prompts/get`; en brugers chatbesked er ikke i sig selv en MCP-anmodning
- **Opdagelse af funktioner**: Bruger `server/discover` til at finde ud af, hvilke
  protokolversioner, funktioner og udvidelser serveren understøtter
- **Værktøjskørsel**: Sender værktøjskald, som hosten har godkendt, og returnerer resultaterne til hosten
- **Opdateringer i realtid**: Tilvælger understøttede ændringsnotifikationer med `subscriptions/listen`
- **Behandling af svar**: Afkoder protokolresultater; hosten bestemmer, hvad der når frem til modellen og brugergrænsefladen

### 3. Servere

**Servere** er programmer, der leverer kontekst, værktøjer og funktioner til MCP-klienter. De kan køre lokalt (på samme maskine som hosten) eller eksternt (på eksterne platforme), og de har ansvaret for at håndtere klientanmodninger og levere strukturerede svar. Servere stiller bestemte funktioner til rådighed via den standardiserede Model Context Protocol.

**Servere** er tjenester, der leverer kontekst og funktioner. De:

- **Registrering af funktioner**: Registrerer og stiller tilgængelige primitiver til rådighed (ressourcer, prompts, værktøjer) for klienter
- **Behandling af anmodninger**: Modtager og udfører værktøjskald samt ressource- og promptanmodninger fra klienter
- **Levering af kontekst**: Leverer kontekstuelle oplysninger og data, der forbedrer modellens svar
- **Tilstandsstyring**: Vedligeholder programtilstand med eksplicitte handles, der sendes
  i anmodninger, når det er nødvendigt; MCP `2026-07-28` har ingen sessioner på protokolniveau
- **Notifikationer i realtid**: Sender kun ændringsnotifikationer til klienter, der har tilvalgt dem via `subscriptions/listen`; anmodningsrelateret fremdrift forbliver i svarstrømmen for den oprindelige anmodning

Alle kan udvikle servere for at udvide modellernes funktioner med specialiseret funktionalitet, og serverne understøtter både lokal og ekstern implementering.

### 4. Serverprimitiver

Servere i Model Context Protocol (MCP) stiller tre centrale **primitiver** til rådighed, som definerer de grundlæggende byggesten for avancerede interaktioner mellem klienter, hosts og sprogmodeller. Disse primitiver angiver, hvilke typer kontekstuelle oplysninger og handlinger der er tilgængelige via protokollen.

MCP-servere kan stille en vilkårlig kombination af følgende tre centrale primitiver til rådighed:

#### Ressourcer

**Ressourcer** er datakilder, der leverer kontekstuelle oplysninger til AI-programmer. De repræsenterer statisk eller dynamisk indhold, som kan forbedre modellens forståelse og beslutningstagning:

- **Kontekstuelle data**: Strukturerede oplysninger og kontekst til brug for AI-modeller
- **Vidensbaser**: Dokumentarkiver, artikler, manualer og forskningsartikler
- **Lokale datakilder**: Filer, databaser og oplysninger om det lokale system  
- **Eksterne data**: API-svar, webtjenester og data fra fjernsystemer
- **Dynamisk indhold**: Data i realtid, der opdateres på baggrund af eksterne forhold

Ressourcer identificeres med URI'er og understøtter opdagelse via `resources/list` og hentning via `resources/read` metoder:

```text
file:///documents/project-spec.md
database://production/users/schema
api://weather/current
```

Disse URI'er er illustrative identifikatorer, ikke anmodninger om adgang til de pågældende systemer.
Parameteriserede ressourcer annonceres via `resources/templates/list`.
Hosten vælger, hvilket ressourceindhold der skal medtages i modellens kontekst.

#### Prompts

**Prompts** er genbrugelige skabeloner, der hjælper med at strukturere interaktioner med sprogmodeller. De leverer standardiserede interaktionsmønstre og skabelonbaserede arbejdsgange:

- **Skabelonbaserede interaktioner**: Forhåndsstrukturerede beskeder og samtalestartere
- **Arbejdsgangsskabeloner**: Standardiserede sekvenser til almindelige opgaver og interaktioner
- **Eksempler med få eksempler**: Eksempelbaserede skabeloner til instruktion af modeller
- **Instruktioner valgt af hosten**: Skabeloner, som hosten kan medtage i modellens kontekst; de giver ikke serveren mulighed for at tilsidesætte hostens systeminstruktioner
- **Dynamiske skabeloner**: Parameteriserede prompts, der tilpasses bestemte kontekster

Prompts understøtter substitution af variabler og kan findes via `prompts/list` og hentes med `prompts/get`:

```markdown
Generate a {{task_type}} for {{product}} targeting {{audience}} with the following requirements: {{requirements}}
```

Dette er illustrativ skabelontekst, ikke en MCP-meddelelse på ledningen eller en påkrævet
interpolationssyntaks. Serveren implementerer argumentudskiftning; brugeren
vælger typisk en prompt via hosten.

#### Værktøjer

**Værktøjer** er funktioner, som kan køres, og som en model kan foreslå at bruge. Hosten anvender politik- og samtykketjek, hvorefter dens MCP-klient sender kaldet til serveren. Værktøjer udgør MCP-økosystemets "udsagnsord":

- **Funktioner, der kan køres**: Afgrænsede handlinger, som modeller kan kalde med bestemte parametre
- **Integration med eksterne systemer**: API-kald, databaseforespørgsler, filhandlinger og beregninger
- **Unik identitet**: Hvert værktøj har et særskilt navn, en beskrivelse og et parameterskema
- **Struktureret I/O**: Værktøjer modtager validerede parametre og returnerer strukturerede svar med typer
- **Handlingsfunktioner**: Gør det muligt for modeller at udføre handlinger i den virkelige verden og hente aktuelle data

Værktøjer defineres med JSON Schema til parametervalidering og findes via `tools/list` og udføres via `tools/call`. Værktøjer kan også indeholde **ikoner** som yderligere metadata, der giver en bedre præsentation i brugergrænsefladen.

**Værktøjsannoteringer**: Værktøjer understøtter adfærdsannoteringer (f.eks. `readOnlyHint`, `destructiveHint`) der beskriver den tilsigtede adfærd. Disse er upålidelige tip, ikke tilladelser eller bevis på sikkerhed.

Denne begrebsmæssige værktøjsdefinition er protokoldata, ikke et SDK-registreringskald:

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

Serveren validerer argumenter og anvender standardværdier for udeladte argumenter i sin
implementering; en JSON Schema- `default` annotering udfylder ikke værdier.
Når du tilpasser MCP-værktøjer til en modeludbyder, skal du bevare hele
`inputSchema`, inklusive `$defs`, referencer og kompositionsnøgleord. Du må ikke
rekonstruere det ud fra kun `properties` og `required`. Hvis udbyderen ikke
understøtter en skemafunktion, skal du oplyse om begrænsningen i stedet for lydløst at fjerne
begrænsninger. Bevar validering på serversiden, også når hosten validerer.
Se de endelige [regler for værktøjsskemaer](https://modelcontextprotocol.io/specification/2026-07-28/server/tools).

## Klientprimitiver

I Model Context Protocol (MCP), **kan klienter** stille primitiver til rådighed, som gør det muligt for servere at anmode om yderligere funktioner fra host-programmet. Disse klientprimitiver giver mulighed for mere avancerede og interaktive serverimplementeringer, der kan tilgå AI-modellers funktioner og brugerinteraktioner.

### Sampling

> **Udfaset i MCP `2026-07-28`:** Sampling er fortsat tilgængelig af hensyn til
> kompatibilitet, men nye implementeringer bør integrere direkte med et API fra en LLM-
> udbyder. Funktionen kan blive fjernet i den første specifikationsrevision, der
> udgives den 28. juli 2027 eller senere. Se
> [Hvad er ændret i MCP: Specifikationen 2026-07-28](./mcp-2026-07-28.md).

**Sampling** giver servere mulighed for at anmode om fuldførelser fra sprogmodeller i klientens AI-program. Dette primitiv giver servere adgang til LLM-funktioner uden at indbygge deres egne modelafhængigheder:

- **Modeluafhængig adgang**: Servere kan anmode om fuldførelser uden at inkludere LLM-SDK'er eller administrere modeladgang
- **AI knyttet til en anmodning**: En server kan anmode om en fuldførelse, mens den håndterer en understøttet klientanmodning, underlagt hostens politik
- **Rekursive LLM-interaktioner**: Understøtter komplekse scenarier, hvor servere har brug for AI-hjælp til behandling
- **Dynamisk indholdsgenerering**: Gør det muligt for servere at oprette kontekstuelle svar ved hjælp af hostens model
- **Understøttelse af værktøjskald**: Servere kan inkludere `tools` og `toolChoice` parametre, så klientens model kan kalde værktøjer under sampling

I denne revision indlejrer sampling af hensyn til kompatibilitet `sampling/createMessage` i
en `InputRequiredResult`; det er ikke et selvstændigt RPC-kald fra server til klient.

### Roots

> **Udfaset i MCP `2026-07-28`:** Roots er fortsat tilgængelige af hensyn til
> kompatibilitet, men nye implementeringer bør videregive mapper eller filer via
> værktøjsparametre, ressource-URI'er eller serverkonfiguration. Roots er berettiget
> til fjernelse i den første specifikationsrevision, der udgives den 28. juli
> 2027 eller senere. Se
> [Hvad er ændret i MCP: Specifikationen fra 2026-07-28](./mcp-2026-07-28.md).

**Roots** giver klienter en standardiseret måde at identificere filsystemets
placeringer, der er relevante for servere:

- **Filsystemhint**: Identificerer mapper og filer, der er relevante for anmodningen
- **Adskilt autorisation**: Giver ikke adgang eller håndhæver en sikkerhedsgrænse
- **Mulighed pr. anmodning**: Klienter annoncerer understøttelse af Roots i metadata for anmodningen
- **URI-baseret identifikation**: Roots bruger `file://` URI'er til at identificere tilgængelige mapper og filer

I MCP `2026-07-28`, anmoder en server om `roots/list` via en
`InputRequiredResult` under behandling af en understøttet klientanmodning. Klienten
returnerer roots, når den forsøger den oprindelige anmodning igen.

### Elicitering

**Elicitering** giver servere mulighed for at anmode om yderligere oplysninger eller bekræftelse fra brugere via klientgrænsefladen:

- **Anmodninger om brugerinput**: Servere kan anmode om yderligere oplysninger, når det er nødvendigt for udførelsen af et værktøj
- **Bekræftelsesdialoger**: Anmoder om brugerens godkendelse af følsomme handlinger eller handlinger med stor indvirkning
- **Interaktive arbejdsgange**: Giver servere mulighed for at oprette trinvise brugerinteraktioner
- **Dynamisk indsamling af parametre**: Indsamler manglende eller valgfrie parametre under udførelsen af et værktøj

Elicitering bruger metoden `elicitation/create` i en
`InputRequiredResult` til at indsamle brugerinput via klientens grænseflade.
Værten skal annoncere den relevante eliciteringsfunktion. Den kan afvise
eller annullere, og serveren må ikke gå ud fra, at der foretages et nyt forsøg. Elicitering via formularer
må ikke indsamle adgangskoder, tokens eller andre følsomme legitimationsoplysninger.

**Elicitering i URL-tilstand**: Servere kan anmode om en webinteraktion uden for systemet.
Værten viser destinationen, så brugeren kan gennemgå den; gennemførelse af interaktionen
er ikke i sig selv en tilladelse til at udføre en urelateret værktøjshandling. I denne
revision får klienten kendskab til resultatet ved at forsøge den oprindelige anmodning igen, ikke
via `notifications/elicitation/complete`.

### Logføring

> **Forældet i MCP `2026-07-28`:** Logføring er fortsat tilgængelig af hensyn til
> kompatibilitet, men nye implementeringer bør bruge `stderr` med stdio og
> OpenTelemetry til struktureret observerbarhed. Logføring er berettiget til fjernelse
> i den første specifikationsrevision, der udgives den 28. juli 2027 eller senere. Se
> [Hvad er ændret i MCP: Specifikationen fra 2026-07-28](./mcp-2026-07-28.md).

**Logføring** giver servere mulighed for at sende strukturerede logmeddelelser til klienter med henblik på fejlfinding, overvågning og driftsmæssigt overblik:

- **Fejlfindingsunderstøttelse**: Giver servere mulighed for at levere detaljerede udførelseslogge til fejlfinding
- **Driftsovervågning**: Sender statusopdateringer og ydeevnemålinger til klienter
- **Fejlrapportering**: Leverer detaljeret fejlkontekst og diagnostiske oplysninger
- **Revisionsspor**: Opretter omfattende logge over serverhandlinger og beslutninger

Kompatibilitetslogføring kræver `io.modelcontextprotocol/logLevel` i
den oprindelige anmodnings `_meta`; uden dette må serveren ikke udsende
`notifications/message`. `logging/setLevel` blev fjernet. Skriv aldrig diagnostiske
logge til en stdio-servers stdout, som er forbeholdt protokolmeddelelser.

## Informationsflow i MCP

Model Context Protocol (MCP) definerer et struktureret informationsflow mellem værter, klienter, servere og modeller. En forståelse af dette flow bidrager til at tydeliggøre, hvordan brugeranmodninger behandles, og hvordan eksterne værktøjer og data integreres i modellens svar.

- **Værten opretter en klient**
  Værten opretter en protokolklient til en server ved hjælp af stdio eller Streamable HTTP, de to standardtransportmekanismer. Brugerdefinerede transportmekanismer kræver en udtrykkelig aftale; WebSocket er ikke en standardtransportmekanisme i MCP.

- **Versions- og funktionsopdagelse**
  Klienten kan kalde `server/discover` for at finde ud af, hvilke versioner og funktioner serveren understøtter. Hver anmodning indeholder sin version og klientens funktioner i `_meta`; ingen initialiseringshåndtrykning opretter en session.

- **Brugeranmodning**  
  Brugeren interagerer med værten (f.eks. ved at indtaste en prompt eller kommando). Værten koordinerer modelsamtalen; MCP-klienten erstatter ikke værten og kalder ikke modellen på dens vegne.

- **Brug af ressource eller værktøj**  
  - Klienten kan anmode serveren om yderligere kontekst eller ressourcer (såsom filer, databaseposter eller artikler fra en vidensbase) for at udvide modellens forståelse.
  - Hvis modellen foreslår et værktøj (f.eks. til at hente data eller udføre en beregning), kontrollerer værten tilladelser og eventuel påkrævet godkendelse, før dens klient sender navnet og argumenterne til serveren.

- **Serverudførelse**  
  Serveren modtager ressource- eller værktøjsanmodningen, udfører de nødvendige handlinger (såsom at køre en funktion, forespørge en database eller hente en fil), og returnerer resultaterne til klienten i et struktureret format.

- **Generering af svar**  
  Klienten returnerer protokolresultatet til værten. Værten behandler serverindhold som ikke-betroede data og beslutter, hvad der skal medtages i modelinteraktionen.

- **Præsentation af resultat**  
  Værten præsenterer modellens svar og relevante værktøjs- eller ressourceresultater for brugeren. MCP standardiserer ikke API'et til modeludbyderen eller værtens brugergrænseflade.

Dette flow gør det muligt for MCP at understøtte avancerede, interaktive og kontekstbevidste AI-applikationer ved problemfrit at forbinde modeller med eksterne værktøjer og datakilder.

## Protokolarkitektur og lag

MCP består af to adskilte arkitekturlag, der arbejder sammen om at levere en komplet kommunikationsramme:

### Datalag

Det **datalag** implementerer den centrale MCP-protokol ved hjælp af **JSON-RPC 2.0** som grundlag. Dette lag definerer meddelelsesstrukturen, semantikken og interaktionsmønstrene:

#### Centrale komponenter

- **JSON-RPC 2.0-protokol**: Al kommunikation bruger et standardiseret JSON-RPC 2.0-meddelelsesformat til metodekald, svar og notifikationer
- **Versionering og opdagelse**: Angiver protokolversion og klientfunktioner pr. anmodning; `server/discover` eksponerer serverunderstøttelse
- **Serverprimitiver**: Gør det muligt for servere at levere kernefunktionalitet via værktøjer, ressourcer og prompts
- **Klientinput**: Bruger MRTR til brugerelicitering (anmodning om yderligere input); Sampling og Roots er fortsat forældede kompatibilitetsfunktioner
- **Notifikationer**: Adskiller tilmeldinger til ændringsabonnementer fra anmodningsrelateret fremdrift

#### Nøglefunktioner

- **Forhandling af protokolversion**: Bruger datobaseret versionering (YYYY-MM-DD) for at sikre kompatibilitet
- **Funktionsopdagelse**: Klienter kan finde serverfunktioner og angive deres egne i hver anmodning
- **Eksplicit applikationstilstand**: Tilstand adresseres via almindelige argumenter, såsom et serveroprettet kurvhåndtag, ikke via skjulte protokolsessioner; et håndtag erstatter aldrig autorisation

### Transportlag

Det **transportlaget** håndterer kommunikationskanaler, meddelelsesindramning og autentificering mellem MCP-deltagere:

#### Understøttede transportmekanismer

1. **STDIO-transport**:
   - Bruger linjeskiftadskilt JSON-RPC på standardinput/og -output til direkte kommunikation mellem processer
   - Velegnet til lokale processer på samme maskine uden en HTTP-lytter
   - Bruges almindeligvis til lokale MCP-serverimplementeringer

2. **Streamable HTTP-transport**:
   - Bruger HTTP POST til meddelelser fra klient til server  
   - Returnerer enten JSON eller forespørgselsspecifikke Server-Sent Events (SSE) svar, en strøm af hændelser over HTTP; HTTP-klienter skal understøtte begge dele
   - Muliggør kommunikation med fjernservere på tværs af netværk
   - Bruger MCP's OAuth-autoriseringsspecifikation til beskyttede fjernservere
   - Har ingen selvstændig GET-hændelsesstrøm; ændringer, man har tilmeldt sig, bruger en `subscriptions/listen` POST-svarstrøm

#### Transportabstraktion

Transportlaget abstraherer kommunikationsdetaljerne fra datalaget, så det samme JSON-RPC 2.0-meddelelsesformat kan bruges på tværs af alle transportmekanismer. Denne abstraktion gør det muligt for applikationer problemfrit at skifte mellem lokale og eksterne servere.

### Sikkerhedshensyn

MCP-implementeringer skal overholde flere kritiske sikkerhedsprincipper for at sikre trygge, pålidelige og sikre interaktioner på tværs af alle protokolhandlinger:

- **Brugersamtykke og -kontrol**: Brugere skal give udtrykkeligt samtykke, før der tilgås data eller udføres handlinger. De bør have tydelig kontrol over, hvilke data der deles, og hvilke handlinger der godkendes, understøttet af intuitive brugergrænseflader til gennemgang og godkendelse af aktiviteter.

- **Databeskyttelse**: Brugerdata bør kun eksponeres med udtrykkeligt samtykke og skal beskyttes med passende adgangskontroller. MCP-implementeringer skal beskytte mod uautoriseret dataoverførsel og sikre, at privatlivets fred bevares gennem alle interaktioner.

- **Værktøjssikkerhed**: Gør tilgængelige værktøjer og deres kald synlige, lad brugerne afvise dem, og bekræft følsomme handlinger eller handlinger med store konsekvenser. MCP kræver ikke en separat bekræftelsesdialog for hvert kald. Autorisation på serversiden er stadig påkrævet, selv hvis en vært har godkendt kaldet.

Dette er implementeringsansvar, ikke garantier, der alene følger af
brugen af MCP. For HTTP skal `Origin`valideres, lokale udviklingslyttere bindes til
loopback, og beskyttede anmodninger autentificeres. Se
[kravene til transportsikkerhed](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint).

## Kodeeksempler: nøglekomponenter

Disse komplette stdio-servere eksponerer et `add` værktøj. Aritmetik gør eksemplet
deterministisk: Der kræves ingen vejr-API, legitimationsoplysninger eller konto hos en modeludbyder.
Hvert SDK håndterer indramning, opdagelse, metadata pr. anmodning og resultatomslag.
Brug en klient konfigureret til MCP `2026-07-28`, ikke en klient, der kun understøtter `initialize`.
Dette er referenceimplementeringer, ikke forudsætninger for den konceptuelle
øvelse. Kør
[lektionen om den første server](../03-GettingStarted/01-first-server/README.md) i stedet for at få en vejledt opsætning;
den indeholder miljøet og testarbejdsgangen.

### .NET: attributter og afhængighedsinjektion

Opret et konsolprojekt med .NET SDK 10, og tilføj de fastlåste pakker:

```shell
dotnet new console -f net10.0 -n ConceptsServer
cd ConceptsServer
dotnet add package ModelContextProtocol --version 2.4.0
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

Erstat `Program.cs` med:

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

Byg med `dotnet build`. Konfigurer din MCP-klient til at starte `dotnet` med
den kompilerede `ConceptsServer.dll` sti som argument. Brug den kompilerede DLL
i stedet for `dotnet run` så byggeoutput ikke kan forstyrre stdout.
Attributter beskriver værktøjet; .NET's generiske vært registrerer det og styrer
lukning af serverprocessen. Denne .NET-hostingabstraktion er ikke AI-værten,
der blev beskrevet tidligere i lektionen.
Den eksplicitte protokolversion afviser ældre initialisering.

Kilder: [C# SDK v2.4.0-lynstart](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/samples/QuickstartWeatherServer/Program.cs)
og [protokolversionsindstilling](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/src/ModelContextProtocol.Core/Server/McpServerOptions.cs).

### Java: moderne serverfunktioner

Java-SDK'et opdeler den moderne protokol i
`io.modelcontextprotocol.modern`. En værktøjsfunktion indeholder både en listehandling
og et navneopslag; transporten betjener protokollen uden et initialiserings
håndtryk.

Opret en tom projektmappe med JDK 25 og Maven, og placer denne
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

Opret `src/main/java` mapperne i projektet, og gem derefter dette som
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

Byg klassen, og kopiér dens runtime-afhængigheder:

```shell
mvn -B -ntp compile dependency:copy-dependencies
```

Konfigurer klienten til at starte `java` med argumenterne `-cp`,
`target/classes;target/dependency/*`og `AddServer`, med projektets
mappe som arbejdsmappe. På Linux og macOS skal du bruge `:` i stedet for
`;` som klassestiseparator. Funktionen validerer argumenter, før
handleren køres. Hold processen i gang med `start().block()` indtil stdin lukkes.

Brug
[Java-løsningen med den første server](../03-GettingStarted/01-first-server/solution/java/README.md).
Kilder: [moderne stdio-serverfixture](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-test/src/test/java/io/modelcontextprotocol/modern/client/StdioTestServer.java)
og [valideret værktøjsfunktion](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-core/src/main/java/io/modelcontextprotocol/modern/server/feature/ToolsFeature.java).

### Python: typeannoteringer og dekoratorer

Brug Python 3.13.17 og den officielle `mcp` pakke, ikke den separate
tredjeparts `fastmcp` pakke:

```shell
python -m venv .venv
python -m pip --python .venv install "mcp==2.3.0"
```

Kør installationskommandoen med en nyere pip-version, der understøtter `--python`, eller
aktivér `.venv` og kør `python -m pip install "mcp==2.3.0"`.
Gem dette som `server.py`:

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

Konfigurer klienten til at starte den virtuelle omgivelses Python-fortolker
med den absolutte `server.py` sti. Typeannoteringer genererer argumentskemaet;
dekoratoren registrerer funktionen. Denne server understøtter moderne anmodninger;
SDK'et understøtter også ældre klienter, så konfigurer klienten eksplicit til
`2026-07-28` når du gennemgår denne lektion.

Kilde: [minimal server i Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/docs_src/index/tutorial001.py)
og [serverimplementering](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py).

### JavaScript: skemaer og en serverfabrik

Brug Node.js 26.14.0. Installer den modulære server
pakke og Zod i en tom mappe:

```shell
npm init -y
npm install --save-exact @modelcontextprotocol/server@2.4.0 zod@4.6.7
```

Gem dette som `server.mjs` (filtypen `.mjs` muliggør ES-moduler):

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

Konfigurer klienten til at starte `node` med den absolutte `server.mjs` sti.
`registerTool` knytter et valideret skema til dets implementering.
`serveStdio` vælger moderne serveradfærd; direkte tilslutning af en server til
`StdioServerTransport` er den ældre metode i dette SDK, selv hvis en version er
konfigureret. `legacy: "reject"` forhindrer utilsigtet tilbagefald.

Kilder: [registreringseksempler for TypeScript SDK v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.examples.ts)
og [moderne stdio-indgangspunkt](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/serveStdio.ts).

### Prøv den samme handling på tværs af sprog

Hvis du allerede har konfigureret en moderne klient, skal du sende `server/discover`, derefter `tools/list`, og kalde `add`
med `{"a": 2, "b": 3}`. Resultatet bør repræsentere `5`. SDK'erne kan indpakke et
primitivt resultat anderledes, så undersøg `content` og, hvis det findes,
`structuredContent` i stedet for at antage, at alle SDK'er returnerer identisk tekst.
Send også et ikke-numerisk argument, og bekræft, at det mislykkes i stedet for at give en
vellykket sum. Undersøg discoveryens understøttede versioner og de faktiske anmodnings
metadata: En kørende proces alene beviser ikke, hvilken protokol den betjener.

Alle fire inline-servere bruger stdio og afventer input fra klienten; hvis du kører en af dem i
en almindelig terminal, udskriver den ikke et chatsvar. Brug udelukkende stdout
til MCP-meddelelser, og brug stderr til diagnosticering. Hvis klienten ikke kan starte
serveren, skal du kontrollere den eksekverbare fil og den absolutte sti til scriptet eller DLL-filen, dens arbejds
mappe og den installerede SDK-version. Hvis discovery mislykkes, skal du kontrollere, at
klienten bruger `2026-07-28` i stedet for det ældre initialiseringshåndtryk.
Undersøg serverens stderr i stedet for at antage, at en kørende proces
svarer. Se
[klientlektionen](../03-GettingStarted/02-client/README.md).

## Sikkerhed og autorisation

MCP omfatter flere indbyggede begreber og mekanismer til håndtering af sikkerhed og autorisation i hele protokollen:

1. **Kontrol af værktøjstilladelser**:  
  Klienter kan angive, hvilke værktøjer en model må bruge til hver anmodning eller arbejdsgang.
  Dette reducerer utilsigtet eksponering for modellen, men er ikke adgangs
  kontrol på serversiden. Serveren skal selvstændigt autorisere den, der foretager anmodningen, ved hver anmodning.

2. **Autentifikation**:  
  Beskyttede fjernservere følger MCP's OAuth-specifikation for autorisation.
  Validér bearer-tokens til den tilsigtede ressource, og skeln mellem
  autentifikation (hvem der foretager anmodningen) og autorisation (hvad de må gøre).

3. **Validering**:  
  Hvert værktøj definerer forventede typer og begrænsninger, og serveren skal validere
  argumenterne før udførelse. Skemavalidering alene forhindrer ikke injektion:
  brug parametriserede databaseforespørgsler, sikre API'er til underprocesser og eksplicitte stigrænser
  i implementeringen.

4. **Begrænsning af anmodningsfrekvens**:  
  For at forhindre misbrug og sikre fair brug af serverressourcer kan MCP-servere
  implementere begrænsning af anmodningsfrekvens for værktøjskald og ressourceadgang. Begrænsninger kan
  anvendes pr. bruger, legitimationsoplysning, handling eller globalt.

Ved at kombinere disse mekanismer giver MCP et sikkert grundlag for at integrere sprogmodeller med eksterne værktøjer og datakilder, samtidig med at brugere og udviklere får detaljeret kontrol over adgang og brug.

## Protokolmeddelelser og kommunikationsforløb

MCP-kommunikation bruger strukturerede **JSON-RPC 2.0** meddelelser til at muliggøre klare og pålidelige interaktioner mellem værter, klienter og servere. Protokollen definerer specifikke meddelelsesmønstre for forskellige typer handlinger:

### Centrale meddelelsestyper

#### Anmodningsmetadata og discovery

- **Metadata pr. anmodning**: Hver `2026-07-28` anmodning er selvstændig.
  Protokolversion og klientfunktioner i `_meta` er påkrævet. Klientens
  identitet (`clientInfo`) er en SHOULD: eksemplerne i dette kursus sender den som en
  konvention og accepterer anmodninger uden den. Alle tre er selvangivne
  klientpåstande, ikke autentifikation; autorisér aldrig en anmodning på grundlag af
  dem. Trinnet `identity-is-optional` i
  [ledningstransskriptionen 3.17](../../../03-GettingStarted/17-stateless-core/wire-transcript.json)
  tester dette.
- **`server/discover` Anmodning**: Henter understøttede protokolversioner, serverens
  identitet, funktioner og udvidelser, når klienten har brug for dem.
- **Streamable HTTP-headere**: HTTP-anmodninger omfatter `MCP-Protocol-Version` og
  `Mcp-Method`; `tools/call`, `resources/read`, og `prompts/get` omfatter også
  `Mcp-Name`, som svarer til meddelelsens `name` eller ressource `uri`. Protokolheaderen
  skal stemme overens med meddelelsens versionsmetadata.

Det `initialize`/`notifications/initialized` håndtryk og protokolniveauets sessions-id'er hører
til tidligere protokolrevisioner og er ikke en del af MCP `2026-07-28`.

#### Discovery-meddelelser

- **`tools/list` Anmodning**: Finder tilgængelige værktøjer på serveren
- **`resources/list` Anmodning**: Viser tilgængelige ressourcer (datakilder)
- **`prompts/list` Anmodning**: Henter tilgængelige promptskabeloner

#### Udførelsesmeddelelser

- **`tools/call` Anmodning**: Udfører et bestemt værktøj med de angivne parametre
- **`resources/read` Anmodning**: Henter indhold fra en bestemt ressource
- **`prompts/get` Anmodning**: Henter en promptskabelon med valgfrie parametre

#### Anmodninger om input på klientsiden

- **`elicitation/create`**: Serveren anmoder om brugerinput via klientens
  grænseflade, mens en klientanmodning behandles.
- **`sampling/createMessage`**: Forældet serveranmodning om en LLM-fuldførelse.
- **`roots/list`**: Forældet serveranmodning om klientens filsystemrødder.

Under `2026-07-28`, bruger inputanmodninger fra server til klient mønsteret med flere rundrejser
`InputRequiredResult` i stedet for at være afhængige af en vedvarende session.

#### Notifikationsmeddelelser

Ændringsnotifikationer kræver en understøttet `subscriptions/listen` anmodning med
det tilsvarende tilvalgsfilter og en bekræftelse. De udsendes ikke
til alle tilsluttede klienter:

- **`notifications/tools/list_changed`**: Serveren underretter klienten om ændringer i værktøjer
- **`notifications/resources/list_changed`**: Serveren underretter klienten om ændringer i ressourcer  
- **`notifications/prompts/list_changed`**: Serveren underretter klienten om ændringer i prompts

Anmodningsafgrænset `notifications/progress` kræver et fremskridtstoken fra
klienten og forbliver knyttet til den oprindelige anmodning, ikke til
strømmen for ændringsabonnementer. Fuldførte cachebare resultater af discovery, lister og
ressourcelæsninger kræver `ttlMs` og `cacheScope`; brug den annoncerede
forældelse, og adskil private cacher efter autorisationskontekst, ikke blot efter
bruger. Cache ikke mellemliggende MRTR-resultater eller resultater af genforsøg med
`inputResponses` eller `requestState`. Se
[abonnementer](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
og [caching](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching).

### Meddelelsesstruktur

Alle MCP-meddelelser følger JSON-RPC 2.0-formatet med:

- **Anmodningsmeddelelser**: Omfatter `id` og `method`; moderne MCP-anmodninger kræver også `params._meta`, selvom JSON-RPC-grundformatet gør `params` valgfrit
- **Svarmeddelelser**: Omfatter `id` og enten `result` eller `error`  
- **Notifikationsmeddelelser**: Omfatter `method` og valgfrit `params` (intet `id` eller svar forventes)

Vellykkede resultatobjekter kræver også `resultType`: `"complete"` for et endeligt
resultat eller `"input_required"` for et mellemliggende MRTR-resultat. Betragt en manglende
`resultType` som `"complete"` kun fra en server med en tidligere protokol
revision; en server fra 2026-07-28 SKAL sende den. En klient SKAL betragte en
`resultType` ukendt værdi som ugyldig. Protokolfejl
bruger en JSON-RPC `error`; en værktøjsfejl under udførelse kan i stedet være et fuldført
værktøjsresultat med `isError: true`. Betragt ingen af delene som vellykket output.

Denne strukturerede kommunikation sikrer pålidelige, sporbare og udvidelige interaktioner, der understøtter avancerede scenarier som opdateringer i realtid, kædning af værktøjer og robust fejlhåndtering.

### Tasks-udvidelsen

I MCP `2026-07-28`er Tasks en officiel udvidelse snarere end en eksperimentel
kernefunktion. Den bruger en redesignet `tasks/get`, `tasks/update`, og
`tasks/cancel` livscyklus; `tasks/list` blev fjernet. Den eksperimentelle
`2025-11-25` Tasks-API er ikke bagudkompatibel med denne udvidelse. Se
[Hvad er ændret i MCP: Specifikationen af 2026-07-28](./mcp-2026-07-28.md).

**Tasks** giver vedvarende udførelsesindpakninger til udsat hentning af resultater og
statussporing:

- **Langvarige handlinger**: Spor beregningstunge opgaver, automatisering af arbejdsgange og batchbehandling
- **Udsatte resultater**: Kontrollér opgavestatus, og hent resultater, når handlingerne er fuldført
- **Statussporing**: Overvåg opgaveforløb gennem definerede livscyklustilstande
- **Handlinger i flere trin**: Understøt komplekse arbejdsgange, der strækker sig over flere interaktioner

Tasks indpakker standard-MCP-anmodninger for at muliggøre asynkron udførelse af handlinger, der ikke kan fuldføres med det samme.

## Vigtigste pointer

- **Arkitektur**: MCP bruger en klient-server-arkitektur, hvor værter administrerer flere klientforbindelser til servere
- **Deltagere**: Økosystemet omfatter værter (AI-applikationer), klienter (protokolforbindelser)og servere (funktionsudbydere)
- **Transportmekanismer**: Kommunikationen understøtter stdio (lokalt) og Streamable
  HTTP (eksternt); `2026-07-28` fjerner den selvstændige GET-hændelsesstrøm
- **Grundlæggende elementer**: Servere eksponerer værktøjer (eksekverbare funktioner), ressourcer (datakilder)og prompts (skabeloner)
- **Klientelementer**: Elicitation understøtter brugerinput, mens Sampling og
  Roots kun bevares som forældede kompatibilitetsfunktioner
- **Udvidelser**: Den officielle Tasks-udvidelse giver vedvarende udførelse
  indpakninger til langvarige handlinger
- **Protokolgrundlag**: Bygger på JSON-RPC 2.0 med datobaseret versionsstyring
  (aktuel: `2026-07-28`)
- **Realtidsfunktioner**: Understøtter tilvalgte ændringsabonnementer og anmodningsafgrænsede fremskridtsnotifikationer
- **Sikkerhed først**: Udtrykkeligt brugersamtykke, beskyttelse af databeskyttelse og sikker transport er grundlæggende krav

## Øvelse

Øv dig uden at installere noget:

1. En bruger beder en assistent om at lægge 2 og 3 sammen. Identificér værten, klienten, serveren,
   værktøjet, inputtet og resultatet i dette scenarie.
2. Nævn én handling, værten bør udføre før et betydningsfuldt værktøjskald.
3. Design et værktøj, der er nyttigt inden for dit fagområde. Skriv dets navn, inputparametre,
   forventede output og en situation, hvor en model måske vil foreslå det.

**Kontrollér dit arbejde:** Assistentapplikationen er værten, dens MCP-komponent
er klienten, og lommeregnerprogrammet er serveren. Dets `add` værktøj
modtager `2` og `3` og returnerer `5`. Værten bør vise handlingen og bede
om bekræftelse, når den er følsom eller betydningsfuld; serveren skal
stadig autorisere anmodningen. Svaret for dit eget værktøj vil variere.

---

## Hvad er det næste?

Fortsæt til [revisionen fra 2026-07-28](./mcp-2026-07-28.md) for at forstå
den aktuelle anmodningsmodel og genkende ældre eksempler. Byg derefter en
[første server](../03-GettingStarted/01-first-server/README.md).
[Sikkerhedslektionen](../02-Security/README.md) følger den indledende praktiske
rækkefølge.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->