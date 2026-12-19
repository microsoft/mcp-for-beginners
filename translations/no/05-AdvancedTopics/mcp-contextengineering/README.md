# Kontekstarbeid i MCP-økosystemet

Denne leksjonen tar for seg [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
De kjørbare konteksteksemplene bruker Python **3.13.17** og den offisielle
`mcp` SDK-en **2.3.0**, fastsatt i [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Trinn 5 · Avansert · Beregnet tidsbruk: 60–120 minutter**, utenom oppsett, nedlastinger
og klargjøring av skytjenester. Fullfør [modul 09](../../09-CaseStudy/README.md)
og [leksjonen om eksplisitt kontekst](../mcp-root-contexts/README.md).
Tokenisering deler tekst inn i enheter som en modell behandler; token samsvarer ikke alltid
én til én med ord.

MCP lagrer ikke samtaler implisitt eller initialiserer en protokolløkt.
Send utvalgt kontekst i verktøyargumenter eller ressurs-URI-er, og bruk autoriserte
håndtak utstedt av serveren for programtilstand mellom kall. Se
[leksjonen om eksplisitt kontekst](../mcp-root-contexts/README.md) for alternativer
til utdaterte Roots. Driftslogger sendes til stderr eller
OpenTelemetry i stedet for en utdatert protokollfunksjon for logging.

## Oversikt

Kontekstarbeid er et fremvoksende konsept innen kunstig intelligens som utforsker hvordan informasjon struktureres, leveres og vedlikeholdes gjennom samhandling mellom klienter og AI-tjenester. Etter hvert som Model Context Protocol (MCP) -økosystemet utvikler seg, blir det stadig viktigere å forstå hvordan kontekst kan håndteres effektivt. Denne modulen introduserer konseptet kontekstarbeid og utforsker mulige bruksområder i MCP-implementasjoner.

## Læringsmål

Når du er ferdig med denne modulen, skal du kunne:

- Forstå det fremvoksende konseptet kontekstarbeid og dets mulige rolle i MCP-applikasjoner
- Identifisere sentrale utfordringer innen konteksthåndtering som MCP-protokollens utforming tar høyde for
- Utforske teknikker for å forbedre modellens ytelse gjennom bedre konteksthåndtering
- Vurdere metoder for å måle og evaluere hvor effektiv konteksten er
- Bruke disse fremvoksende konseptene til å forbedre AI-opplevelser gjennom MCP-rammeverket

## Introduksjon til kontekstarbeid

Kontekstarbeid er et fremvoksende konsept som handler om bevisst utforming og håndtering av informasjonsflyten mellom brukere, applikasjoner og AI-modeller. I motsetning til etablerte fagområder som promptutforming er kontekstarbeid fortsatt under utvikling, mens fagfolk arbeider med å løse de unike utfordringene ved å gi AI-modeller riktig informasjon til riktig tid.

Etter hvert som store språkmodeller (LLM-er) har utviklet seg, har betydningen av kontekst blitt stadig tydeligere. Kvaliteten, relevansen og strukturen til konteksten vi gir, påvirker modellens resultater direkte. Kontekstarbeid utforsker dette forholdet og søker å utvikle prinsipper for effektiv konteksthåndtering.

> «I 2025 er modellene der ute ekstremt intelligente. Men selv det smarteste mennesket vil ikke kunne gjøre jobben sin effektivt uten konteksten for det de blir bedt om å gjøre ... «Kontekstarbeid» er neste nivå av promptutforming. Det handler om å gjøre dette automatisk i et dynamisk system.» — Walden Yan, Cognition AI

Kontekstarbeid kan omfatte:

1. **Kontekstutvelgelse**: Å avgjøre hvilken informasjon som er relevant for en gitt oppgave
2. **Kontekststrukturering**: Å organisere informasjon for å gjøre den så lettfattelig som mulig for modellen
3. **Kontekstformidling**: Å optimalisere hvordan og når informasjon sendes til modeller
4. **Kontekstvedlikehold**: Å håndtere konteksttilstand og utvikling over tid
5. **Kontekstevaluering**: Å måle og forbedre hvor effektiv konteksten er

Disse fokusområdene er særlig relevante for MCP-økosystemet, som gir applikasjoner en standardisert måte å formidle kontekst til LLM-er på.


## Kontekstreisen

Én måte å visualisere kontekstarbeid på er å følge reisen informasjonen tar gjennom et MCP-system:

```mermaid
graph LR
    A[User Input] --> B[Context Assembly]
    B --> C[Model Processing]
    C --> D[Response Generation]
    D --> E[State Management]
    E -->|Next Interaction| A
    
    style A fill:#A8D5BA,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#7FB3D5,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F5CBA7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#C39BD3,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style E fill:#F9E79F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

### Viktige trinn i konkstreisen:

1. **Brukerinput**: Ubehandlet informasjon fra brukeren (tekst, bilder, dokumenter)
2. **Sammenstilling av kontekst**: Kombinering av brukerinput med systemkontekst, samtalehistorikk og annen innhentet informasjon
3. **Modellbehandling**: AI-modellen behandler den sammenstilte konteksten
4. **Generering av svar**: Modellen produserer resultater basert på den oppgitte konteksten
5. **Tilstandshåndtering**: Systemet oppdaterer sin interne tilstand basert på samhandlingen

Dette perspektivet fremhever kontekstens dynamiske natur i AI-systemer og reiser viktige spørsmål om hvordan informasjon best kan håndteres på hvert trinn.

## Fremvoksende prinsipper for kontekstarbeid

Etter hvert som fagfeltet kontekstarbeid tar form, begynner noen tidlige prinsipper å vokse frem blant fagfolk. Disse prinsippene kan være til hjelp når man skal ta valg om MCP-implementeringer:

### Prinsipp 1: Del relevant, autorisert kontekst

Sørg for at komponentene har tilgang til det samme beslutningsgrunnlaget
når de er autorisert til å ta den aktuelle beslutningen. Ikke del hele historikken, legitimasjon
eller private dokumenter bare for å unngå oppdeling. Velg relevant dokumentasjon,
bevar opphavsinformasjonen, og håndhev hver mottakers tillatelser.

```mermaid
graph TD
    subgraph "Fragmented Context Approach"
    A1[Agent 1] --- C1[Context 1]
    A2[Agent 2] --- C2[Context 2]
    A3[Agent 3] --- C3[Context 3]
    end
    
    subgraph "Unified Context Approach"
    B1[Agent] --- D1[Authorized shared evidence]
    end
    
    style A1 fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style A2 fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style A3 fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B1 fill:#A9DFBF,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C1 fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C2 fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C3 fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D1 fill:#D7BDE2,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

I MCP-applikasjoner bør du sende eksplisitte dokumentasjonsbunter mellom autoriserte
grenser. Konsistens går ikke foran prinsippet om minste privilegium.

### Prinsipp 2: Vær klar over at handlinger innebærer implisitte beslutninger

Hver handling en modell utfører, innebærer implisitte beslutninger om hvordan konteksten skal tolkes. Når flere komponenter handler ut fra ulik kontekst, kan disse implisitte beslutningene komme i konflikt og føre til inkonsistente resultater.

Dette prinsippet har viktige følger for MCP-applikasjoner:
- Foretrekk sekvensiell behandling av komplekse oppgaver fremfor parallell kjøring med oppstykket kontekst
- Gi hvert beslutningspunkt den relevante informasjonen det er autorisert til å lese
- Bevar tidligere beslutninger og kildeidentifikatorer uten å videresende hemmeligheter

### Prinsipp 3: Balanser kontekstdybde mot begrensninger i kontekstvinduet

Etter hvert som samtaler og prosesser blir lengre, blir kontekstvinduene til slutt fulle. Effektivt kontekstarbeid utforsker metoder for å håndtere spenningen mellom omfattende kontekst og tekniske begrensninger.

Mulige metoder som utforskes, omfatter:
- Kontekstkomprimering som bevarer viktig informasjon samtidig som tokenbruken reduseres
- Gradvis innlasting av kontekst basert på relevans for gjeldende behov
- Oppsummering av tidligere samhandlinger samtidig som viktige beslutninger og fakta bevares

## Kontekstudfordringer og utformingen av MCP-protokollen

Model Context Protocol (MCP) ble utformet med forståelse for de unike utfordringene ved konteksthåndtering. Når vi forstår disse utfordringene, blir det lettere å se hvorfor MCP-protokollen er utformet som den er:


### Utfordring 1: Begrensninger i kontekstvinduet
De fleste AI-modeller har kontekstvinduer med fast størrelse, noe som begrenser hvor mye informasjon de kan behandle om gangen.

**MCPs utforming:** 
- Protokollen støtter strukturert, ressursbasert kontekst som kan refereres til på en effektiv måte
- Ressurser kan pagineres og lastes inn gradvis

### Utfordring 2: Avgjøre relevans
Det er vanskelig å avgjøre hvilken informasjon som er mest relevant å ta med i konteksten.

**MCPs utforming:**
- Fleksible verktøy gjør det mulig å hente informasjon dynamisk etter behov
- Strukturerte ledetekster muliggjør konsekvent organisering av konteksten

### Utfordring 3: Vedvarende kontekst
Håndtering av tilstand mellom samhandlinger krever nøye sporing av konteksten.

**MCPs utforming:**
- Ingen implisitt protokolløkt eller samtalehistorikk
- Eksplisitt programtilstand sendes som argumenter eller autoriserte håndtak
- Ny autorisering, utløp og tilbakekalling når et lagret håndtak løses opp

### Utfordring 4: Multimodal kontekst
Ulike datatyper (tekst, bilder, strukturerte data) krever ulik håndtering.

**MCPs utforming:**
- Protokollutformingen støtter ulike innholdstyper
- Standardisert representasjon av multimodal informasjon

### Utfordring 5: Sikkerhet og personvern
Kontekst inneholder ofte sensitiv informasjon som må beskyttes.

**MCPs utforming:**
- Tydelige grenser mellom klientens og serverens ansvar
- Muligheter for lokal behandling som minimerer dataeksponering

Når vi forstår disse utfordringene og hvordan MCP håndterer dem, får vi et grunnlag for å utforske mer avanserte teknikker innen kontekstarbeid.

## Fremvoksende tilnærminger til kontekstarbeid

Etter hvert som fagfeltet kontekstarbeid utvikler seg, vokser flere lovende tilnærminger frem. De gjenspeiler dagens tenkning, ikke etablerte anbefalte fremgangsmåter, og vil sannsynligvis utvikle seg etter hvert som vi får mer erfaring med MCP-implementeringer.

### 1. Sekvensiell behandling med én tråd

I motsetning til arkitekturer med flere agenter, der konteksten fordeles, opplever noen fagfolk at sekvensiell behandling med én tråd gir mer konsistente resultater. Dette samsvarer med prinsippet om å opprettholde enhetlig kontekst.
Diagrammet nedenfor viser en oppgave som går gjennom tre sekvensielle behandlingstrinn
før et resultat produseres.

```mermaid
graph TD
    A[Task Start] --> B[Process Step 1]
    B --> C[Process Step 2]
    C --> D[Process Step 3]
    D --> E[Result]
    
    style A fill:#A9CCE3,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#A3E4D7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F9E79F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#F5CBA7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style E fill:#D2B4DE,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

Sekvensiell behandling lar hvert trinn motta resultatene fra det foregående. Om den
er mer pålitelig eller effektiv enn parallell behandling, avhenger av oppgaven;
sammenlign begge tilnærmingene med det samme evalueringssettet.

### 2. Oppdeling og prioritering av kontekst

Å dele opp store kontekster i håndterbare biter og prioritere det viktigste.

Start med den kjørbare [kontekstserveren](../../../../05-AdvancedTopics/samples/advanced_server.py) og
[klienten](../../../../05-AdvancedTopics/samples/advanced_client.py). Serveren eksponerer en tillatt
katalog og en dokumentressursmal; klienten velger et dokument og
sender et eksplisitt håndtak mellom verktøykall. Testoppsettet implementerer ikke oppdeling, rangering eller generering.

For et større tekstkorpus bør du autorisere dokumenter før rangering, dele dem opp i
avgrensede deler, rangere dem mot spørringen og beholde kildeidentifikatorer når
den valgte konteksten settes sammen. Mål gjenfinningsgrad og tokenbruk mot et
fast evalueringssett. Dette er logikk for gjenfinning i applikasjonen, ikke en
MCP-funksjon. Del bare relevant, autorisert kontekst, ikke alle tilgjengelige
dokumenter.

Fra `05-AdvancedTopics`, kjør eksemplet:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Testoppsettet bruker offentlige, lokale dokumenter; det spør ikke en aktiv gjenfinnings
indeks eller evaluerer modellens resultat. For å vurdere disse hver for seg må du konfigurere
tilbyderne og sammenligne resultatene med et evalueringsdatasett.

Kontroller resultatet for katalogoppføringene `security` og `weather`, etterfulgt
av det valgte værdokumentet og en innføring for nybegynnere. Konteksthåndtaket
viser til tilstand som lagres på serveren; det er ikke en legitimasjon eller en protokolløkt.
Hvis klienten ikke kan importere `mcp`, aktiver miljøet fra
[moduloppsettet](../README.md#run-and-validate) og kjør på nytt.

Prøv denne kontrollen: Hvis spørsmålet gjelder været, hvilket testdokument bør du
velge, og bør du sende hele katalogen som privat kontekst? Velg
`weather` og send bare relevant, autorisert informasjon. Katalogen er
syntetisk; valg av den beviser ikke kvaliteten på et aktivt gjenfinningssystem.

### 3. Gradvis innlasting av kontekst

Å laste inn kontekst gradvis etter behov i stedet for alt på én gang.
I diagrammet nedenfor sender en applikasjon en innledende forespørsel, serveren
spør modellen med minimal kontekst og legger om nødvendig til mer kontekst før
et endelig svar sendes tilbake til brukeren.

```mermaid
sequenceDiagram
    participant User
    participant App
    participant MCP Server
    participant AI Model

    User->>App: Ask Question
    App->>MCP Server: Initial Request
    MCP Server->>AI Model: Minimal Context
    AI Model->>MCP Server: Initial Response
    
    alt Needs More Context
        MCP Server->>MCP Server: Identify Missing Context
        MCP Server->>MCP Server: Load Additional Context
        MCP Server->>AI Model: Enhanced Context
        AI Model->>MCP Server: Final Response
    end
    
    MCP Server->>App: Response
    App->>User: Answer
```

Gradvis innlasting av kontekst starter med minimal kontekst og utvider den bare når det er nødvendig. Dette kan redusere tokenbruken betydelig for enkle spørringer, samtidig som systemet fortsatt kan håndtere komplekse spørsmål.

### 4. Komprimering og oppsummering av kontekst

Å redusere kontekststørrelsen samtidig som viktig informasjon bevares.

```mermaid
graph TD
    A[Full Context] --> B[Compression Model]
    B --> C[Compressed Context]
    C --> D[Main Processing Model]
    D --> E[Response]
    
    style A fill:#A9CCE3,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#A3E4D7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F5CBA7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#D2B4DE,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style E fill:#F9E79F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

Kontekstkomprimering fokuserer på:
- Å fjerne overflødig informasjon
- Å oppsummere langt innhold
- Å trekke ut nøkkelfakta og detaljer
- Å bevare kritiske kontekstelementer
- Å optimalisere tokenbruken

Denne tilnærmingen kan være særlig nyttig for å holde lange samtaler innenfor kontekstvinduene eller for å behandle store dokumenter effektivt. Noen fagfolk bruker spesialiserte modeller nettopp til kontekstkomprimering og oppsummering av samtalehistorikk.


## Utforskende betraktninger om kontekstarbeid

Når vi utforsker det fremvoksende fagfeltet kontekstarbeid, er det verdt å ha flere ting i mente når vi arbeider med MCP-implementeringer. Dette er ikke forskrifter for beste praksis, men snarere områder som utforskes, og som kan gi forbedringer i ditt spesifikke bruksområde.

### Vurder målene dine for konteksten

Før du implementerer avanserte løsninger for konteksthåndtering, bør du tydelig formulere hva du prøver å oppnå:
- Hvilken konkret informasjon trenger modellen for å lykkes?
- Hvilken informasjon er helt nødvendig, og hvilken er tilleggsinformasjon?
- Hvilke ytelsesbegrensninger har du (forsinkelse, tokenbegrensninger, kostnader)?

### Utforsk lagdelte kontekstilnærminger

Noen fagfolk opplever gode resultater med kontekst organisert i konseptuelle lag:
- **Kjernelag**: Viktig informasjon modellen alltid trenger
- **Situasjonslag**: Kontekst som er spesifikk for den gjeldende samhandlingen
- **Støttelag**: Tilleggsinformasjon som kan være nyttig
- **Reservelag**: Informasjon som bare hentes ved behov

### Undersøk strategier for informasjonsgjenfinning

Hvor effektiv konteksten er, avhenger ofte av hvordan du henter informasjon:
En embedding er en numerisk representasjon som brukes til å sammenligne semantisk likhet.

- Semantisk søk og embedding-er for å finne begrepsmessig relevant informasjon
- Nøkkelordbasert søk etter bestemte faktadetaljer
- Hybride tilnærminger som kombinerer flere gjenfinningsmetoder
- Filtrering på metadata for å avgrense omfanget etter kategorier, datoer eller kilder

### Eksperimenter med sammenheng i konteksten

Strukturen og flyten i konteksten kan påvirke hvor godt modellen forstår den:
- Samle relatert informasjon
- Bruke konsekvent formatering og organisering
- Opprettholde en logisk eller kronologisk rekkefølge der det passer
- Unngå motstridende informasjon

### Vurder avveiningene ved arkitekturer med flere agenter

Selv om arkitekturer med flere agenter er populære i mange AI-rammeverk, medfører de betydelige utfordringer for konteksthåndtering:
- Oppstykket kontekst kan føre til inkonsistente beslutninger på tvers av agenter
- Parallell behandling kan føre til konflikter som er vanskelige å forene
- Kommunikasjon mellom agenter kan oppveie ytelsesgevinsten
- Det kreves kompleks tilstandshåndtering for å opprettholde sammenheng

I mange tilfeller kan én enkelt agent med omfattende konteksthåndtering gi mer pålitelige resultater enn flere spesialiserte agenter med oppstykket kontekst.

### Utvikle evalueringsmetoder

For å forbedre kontekstarbeidet over tid bør du vurdere hvordan du vil måle suksess:
- A/B-testing av ulike kontekststrukturer
- Overvåking av tokenbruk og svartider
- Sporing av brukertilfredshet og andelen fullførte oppgaver
- Analyse av når og hvorfor kontekststrategier mislykkes

Disse betraktningene er aktive utforskningsområder innen kontekstarbeid. Etter hvert som fagfeltet modnes, vil det sannsynligvis vokse frem tydeligere mønstre og praksiser.

## Måling av konteksteffektivitet: Et rammeverk i utvikling

Etter hvert som kontekstarbeid vokser frem som et konsept, begynner fagfolk å utforske hvordan effektiviteten kan måles. Det finnes ennå ikke noe etablert rammeverk, men flere ulike måleparametere vurderes, og de kan bidra til å styre det videre arbeidet.

### Mulige måledimensjoner


#### 1. Vurderinger av inputeffektivitet

- **Forhold mellom kontekst og svar**: Hvor mye kontekst trengs i forhold til svarets lengde?
- **Tokenutnyttelse**: Hvor stor prosentandel av kontekstens oppgitte tokener ser ut til å påvirke svaret?
- **Kontekstkomprimering**: Hvor effektivt kan råinformasjon komprimeres?

#### 2. Ytelseshensyn

- **Påvirkning på forsinkelse**: Hvordan påvirker kontekstbehandling svartiden?
- **Tokenøkonomi**: Optimaliserer vi tokenbruken effektivt?
- **Presisjon i informasjonsinnhenting**: Hvor relevant er den innhentede informasjonen?
- **Ressursutnyttelse**: Hvilke beregningsressurser kreves?

#### 3. Kvalitetshensyn

- **Svarrelevans**: Hvor godt svarer responsen på spørsmålet?
- **Faktisk nøyaktighet**: Forbedrer kontekstbehandling den faktiske korrektheten?
- **Konsistens**: Er svarene konsistente på tvers av lignende spørsmål?
- **Hallusinasjonsrate**: Reduserer bedre kontekst modellhallusinasjoner?

#### 4. Hensyn til brukeropplevelse

- **Hyppighet av oppfølgingsspørsmål**: Hvor ofte trenger brukerne avklaringer?
- **Oppgavefullføring**: Oppnår brukerne målene sine?
- **Tilfredshetsindikatorer**: Hvordan vurderer brukerne opplevelsen sin?

### Utforskende målemetoder

Når du eksperimenterer med konteksteknikk i MCP-implementeringer, bør du vurdere disse utforskende metodene:

1. **Sammenlign med en grunnlinje**: Etabler en grunnlinje med enkle kontekstmetoder før du tester mer avanserte metoder

2. **Trinnvise endringer**: Endre ett aspekt ved kontekstbehandlingen om gangen for å isolere effektene

3. **Brukersentrert evaluering**: Kombiner kvantitative målinger med kvalitative tilbakemeldinger fra brukerne

4. **Feilanalyse**: Undersøk tilfeller der kontekststrategier svikter, for å forstå mulige forbedringer

5. **Vurdering fra flere perspektiver**: Vurder avveininger mellom effektivitet, kvalitet og brukeropplevelse

Denne eksperimentelle tilnærmingen, med vurdering fra flere perspektiver, passer med at konteksteknikk fortsatt er et nytt felt.

## Avsluttende tanker

Konteksteknikk er et fremvoksende utforskningsområde som kan vise seg å bli sentralt for effektive MCP-applikasjoner. Ved å tenke nøye gjennom hvordan informasjon flyter gjennom systemet, kan du potensielt skape KI-opplevelser som er mer effektive, nøyaktige og verdifulle for brukerne.

Teknikkene og tilnærmingene som beskrives i denne modulen, representerer tidlige tanker på området, ikke etablerte metoder. Konteksteknikk kan utvikle seg til en mer definert disiplin etter hvert som KI-funksjonene utvikler seg og forståelsen vår blir dypere. Foreløpig ser eksperimentering kombinert med nøye måling ut til å være den mest produktive tilnærmingen.

## Mulige framtidige retninger

Fagfeltet konteksteknikk er fortsatt i en tidlig fase, men flere lovende retninger er i ferd med å ta form:

- Prinsipper for konteksteknikk kan få betydelig innvirkning på modellytelse, effektivitet, brukeropplevelse og pålitelighet
- Enkelttrådede tilnærminger med helhetlig kontekstbehandling kan prestere bedre enn multiagentarkitekturer i mange bruksområder
- Spesialiserte modeller for kontekstkomprimering kan bli standardkomponenter i KI-pipelines
- Spenningen mellom en fullstendig kontekst og tokenbegrensninger vil sannsynligvis drive innovasjon innen kontekstbehandling
- Etter hvert som modeller blir flinkere til å kommunisere effektivt på en menneskelignende måte, kan reelt samarbeid mellom flere agenter bli mer gjennomførbart
- MCP-implementeringer kan utvikle seg mot standardisering av mønstre for kontekstbehandling som vokser fram gjennom dagens eksperimentering

Diagrammet nedenfor illustrerer en syklus: utforskning fører til nye
mønstre, validering fører til etablerte metoder, anvendelse fører til nye utfordringer,
og innovasjon fører tilbake til utforskning.

```mermaid
graph TD
    A[Early Explorations] -->|Experimentation| B[Emerging Patterns]
    B -->|Validation| C[Established Practices]
    C -->|Application| D[New Challenges]
    D -->|Innovation| A
    
    style A fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#A9DFBF,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F4D03F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

## Ressurser

### Offisielle MCP-ressurser
- [Nettstedet for Model Context Protocol](https://modelcontextprotocol.io/)
- [Spesifikasjonen for Model Context Protocol](https://github.com/modelcontextprotocol/modelcontextprotocol)
- [MCP-dokumentasjon](https://modelcontextprotocol.io/docs)
- [MCP C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [MCP TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)
- [MCP Inspector](https://github.com/modelcontextprotocol/inspector) - Visuelt testverktøy for MCP-servere

### Artikler om konteksteknikk
- [Ikke bygg multiagentløsninger: prinsipper for konteksteknikk](https://cognition.ai/blog/dont-build-multi-agents) - Walden Yans innsikt om prinsipper for konteksteknikk
- [En praktisk guide til å bygge agenter](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) - OpenAIs guide til effektiv agentutforming
- [Å bygge effektive agenter](https://www.anthropic.com/engineering/building-effective-agents) - Anthropics tilnærming til agentutvikling

### Relatert forskning
- [Dynamisk utvidelse med informasjonsinnhenting for store språkmodeller](https://arxiv.org/abs/2310.01487) - Forskning på dynamiske metoder for informasjonsinnhenting
- [Fortapt i midten: Hvordan språkmodeller bruker lange kontekster](https://arxiv.org/abs/2307.03172) - Viktig forskning på mønstre i kontekstbehandling
- [Hierarkisk tekstbetinget bildegenerering med CLIP-latenter](https://arxiv.org/abs/2204.06125) - DALL-E 2-artikkelen med innsikt i strukturering av kontekst
- [Utforsking av kontekstens rolle i arkitekturer for store språkmodeller](https://aclanthology.org/2023.findings-emnlp.124/) - Nyere forskning på kontekstbehandling
- [Samarbeid mellom flere agenter: en oversikt](https://arxiv.org/abs/2304.03442) - Forskning på multiagentsystemer og utfordringene deres

### Flere ressurser
- [Administrer samtalehistorikk og kontekstvinduer](https://learn.microsoft.com/azure/foundry/openai/how-to/chatgpt)
- [GraphRAG: dynamisk valg av fellesskap](https://www.microsoft.com/en-us/research/blog/graphrag-improving-global-search-via-dynamic-community-selection/)
- [Dokumentasjon for Semantic Kernel](https://github.com/microsoft/semantic-kernel)
- [Microsoft Foundry Toolkit for Visual Studio Code](https://github.com/microsoft/foundry-dev-tools)

## Hva er det neste? 

**Forrige:** [Foundry-agentintegrasjon](../mcp-foundry-agent-integration/README.md) ·
**Neste:** [Egendefinert MCP-transport](../mcp-transport/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->