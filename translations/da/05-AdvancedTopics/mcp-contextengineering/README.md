# Kontekstengineering i MCP-økosystemet

Denne lektion er målrettet [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
De eksekverbare konteksteksempler bruger Python **3.13.17** og det officielle
`mcp` SDK **2.3.0**, fastlåst i [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Trin 5 · Avanceret · Anslået 60–120 minutter**, uden opsætning, downloads
og klargøring af cloudmiljø. Gennemfør [Modul 09](../../09-CaseStudy/README.md)
og [lektionen om eksplicit kontekst](../mcp-root-contexts/README.md).
Tokenisering opdeler tekst i enheder, som en model behandler; tokens svarer ikke altid
til enkelte ord.

MCP gemmer ikke automatisk en samtale og initialiserer ikke en protokolsession.
Send udvalgt kontekst i værktøjsargumenter eller ressource-URI'er, og brug autoriserede,
serverudstedte referencer til applikationstilstand på tværs af kald. Lektionen om
[eksplicit kontekst](../mcp-root-contexts/README.md) viser alternativer
til forældede Roots. Driftslogfiler sendes til stderr eller
OpenTelemetry i stedet for en forældet protokolfunktion til logning.

## Oversigt

Kontekstengineering er et nyt begreb inden for AI, der undersøger, hvordan information struktureres, leveres og vedligeholdes under samspillet mellem klienter og AI-tjenester. Efterhånden som Model Context Protocol (MCP) økosystemet udvikler sig, bliver det stadig vigtigere at forstå, hvordan kontekst håndteres effektivt. Dette modul introducerer begrebet kontekstengineering og undersøger dets mulige anvendelser i MCP-implementeringer.

## Læringsmål

Når du har gennemført dette modul, kan du:

- Forstå det nye begreb kontekstengineering og dets mulige rolle i MCP-applikationer
- Identificere centrale udfordringer inden for konteksthåndtering, som MCP-protokollens design adresserer
- Udforske teknikker til at forbedre modellens ydeevne gennem bedre håndtering af kontekst
- Overveje metoder til at måle og evaluere kontekstens effektivitet
- Anvende disse nye begreber til at forbedre AI-oplevelser gennem MCP-rammeværket

## Introduktion til kontekstengineering

Kontekstengineering er et nyt begreb, der fokuserer på bevidst design og håndtering af informationsstrømmen mellem brugere, applikationer og AI-modeller. I modsætning til etablerede områder som prompt engineering er kontekstengineering stadig ved at blive defineret af praktikere, der arbejder på at løse de særlige udfordringer ved at give AI-modeller de rette oplysninger på det rette tidspunkt.

Efterhånden som store sprogmodeller (LLM'er) har udviklet sig, er kontekstens betydning blevet stadig tydeligere. Kvaliteten, relevansen og strukturen af den kontekst, vi giver, påvirker direkte modellens output. Kontekstengineering undersøger dette forhold og søger at udvikle principper for effektiv konteksthåndtering.

> "I 2025 er modellerne derude ekstremt intelligente. Men selv det klogeste menneske kan ikke udføre sit arbejde effektivt uden konteksten for det, de bliver bedt om at gøre ... 'Kontekstengineering' er det næste niveau inden for prompt engineering. Det handler om at gøre dette automatisk i et dynamisk system." — Walden Yan, Cognition AI

Kontekstengineering kan omfatte:

1. **Valg af kontekst**: Afgørelse af, hvilke oplysninger der er relevante for en given opgave
2. **Strukturering af kontekst**: Organisering af oplysninger, så modellen lettere kan forstå dem
3. **Levering af kontekst**: Optimering af, hvordan og hvornår oplysninger sendes til modeller
4. **Vedligeholdelse af kontekst**: Håndtering af tilstand og kontekstens udvikling over tid
5. **Evaluering af kontekst**: Måling og forbedring af kontekstens effektivitet

Disse fokusområder er særligt relevante for MCP-økosystemet, som tilbyder en standardiseret måde, hvorpå applikationer kan give kontekst til LLM'er.


## Perspektivet med kontekstrejsen

En måde at visualisere kontekstengineering på er at følge den rejse, informationen tager gennem et MCP-system:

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

### Centrale faser i kontekstrejsen:

1. **Brugerinput**: Rå oplysninger fra brugeren (tekst, billeder, dokumenter)
2. **Sammensætning af kontekst**: Kombination af brugerinput med systemkontekst, samtalehistorik og andre hentede oplysninger
3. **Modelbehandling**: AI-modellen behandler den sammensatte kontekst
4. **Generering af svar**: Modellen producerer output baseret på den angivne kontekst
5. **Tilstandshåndtering**: Systemet opdaterer sin interne tilstand baseret på interaktionen

Dette perspektiv fremhæver kontekstens dynamiske karakter i AI-systemer og rejser vigtige spørgsmål om, hvordan information bedst håndteres i hver fase.

## Nye principper inden for kontekstengineering

Efterhånden som kontekstengineering tager form som fagområde, begynder nogle tidlige principper at tegne sig blandt praktikere. Disse principper kan være nyttige, når man skal træffe valg ved implementering af MCP:

### Princip 1: Del relevant, autoriseret kontekst

Sørg for, at de oplysninger, der er nødvendige for en beslutning, er ensartede på tværs af de komponenter,
der er autoriseret til at træffe den beslutning. Del ikke hele historikker, legitimationsoplysninger
eller private dokumenter blot for at undgå fragmentering. Udvælg relevante oplysninger,
bevar deres oprindelse, og håndhæv hver modtagers tilladelser.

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

I MCP-applikationer skal du videregive eksplicitte informationspakker på tværs af autoriserede
grænser. Ensartethed tilsidesætter ikke princippet om mindst mulige privilegier.

### Princip 2: Vær opmærksom på, at handlinger indebærer implicitte beslutninger

Hver handling, en model foretager, indebærer implicitte beslutninger om, hvordan konteksten skal fortolkes. Når flere komponenter handler ud fra forskellige kontekster, kan disse implicitte beslutninger være i konflikt og føre til inkonsistente resultater.

Dette princip har vigtige konsekvenser for MCP-applikationer:
- Foretræk lineær behandling af komplekse opgaver frem for parallel udførelse med fragmenteret kontekst
- Giv hvert beslutningspunkt de relevante oplysninger, som det har tilladelse til at læse
- Bevar tidligere beslutninger og kildeidentifikatorer uden at videregive hemmeligheder

### Princip 3: Afvej kontekstdybde mod begrænsninger i kontekstvinduet

Efterhånden som samtaler og processer bliver længere, bliver kontekstvinduerne til sidst overfyldte. Effektiv kontekstengineering undersøger metoder til at håndtere spændingen mellem omfattende kontekst og tekniske begrænsninger.

Mulige tilgange, der undersøges, omfatter:
- Komprimering af kontekst, der bevarer væsentlige oplysninger og samtidig reducerer tokenforbruget
- Gradvis indlæsning af kontekst baseret på relevans for de aktuelle behov
- Opsummering af tidligere interaktioner, samtidig med at centrale beslutninger og fakta bevares

## Kontekstudfordringer og MCP-protokollens design

Model Context Protocol (MCP) blev designet med forståelse for de særlige udfordringer ved konteksthåndtering. Når man forstår disse udfordringer, bliver centrale aspekter af MCP-protokollens design tydeligere:


### Udfordring 1: Begrænsninger i kontekstvinduet
De fleste AI-modeller har en fast størrelse på kontekstvinduet, hvilket begrænser, hvor mange oplysninger de kan behandle på én gang.

**MCP's designmæssige svar:** 
- Protokollen understøtter struktureret, ressourcebaseret kontekst, som kan refereres effektivt
- Ressourcer kan pagineres og indlæses gradvist

### Udfordring 2: Afgørelse af relevans
Det er vanskeligt at afgøre, hvilke oplysninger der er mest relevante at medtage i konteksten.

**MCP's designmæssige svar:**
- Fleksible værktøjer muliggør dynamisk hentning af oplysninger efter behov
- Strukturerede prompts muliggør ensartet organisering af kontekst

### Udfordring 3: Vedvarende kontekst
Håndtering af tilstand på tværs af interaktioner kræver omhyggelig sporing af kontekst.

**MCP's designmæssige svar:**
- Ingen implicit protokolsession eller samtalehistorik
- Eksplicit applikationstilstand, der sendes som argumenter eller autoriserede referencer
- Ny autorisation, udløb og tilbagekaldelse ved opslag af en gemt reference

### Udfordring 4: Multimodal kontekst
Forskellige datatyper (tekst, billeder, strukturerede data) kræver forskellig håndtering.

**MCP's designmæssige svar:**
- Protokollens design understøtter forskellige indholdstyper
- Standardiseret repræsentation af multimodale oplysninger

### Udfordring 5: Sikkerhed og privatliv
Kontekst indeholder ofte følsomme oplysninger, der skal beskyttes.

**MCP's designmæssige svar:**
- Tydelige grænser mellem klientens og serverens ansvar
- Muligheder for lokal behandling, der minimerer dataeksponering

Forståelse af disse udfordringer, og hvordan MCP håndterer dem, danner grundlag for at udforske mere avancerede teknikker inden for kontekstengineering.

## Nye tilgange til kontekstengineering

Efterhånden som kontekstengineering udvikler sig, tegner flere lovende tilgange sig. De afspejler den aktuelle tænkning snarere end etableret bedste praksis og vil sandsynligvis ændre sig, efterhånden som vi får mere erfaring med MCP-implementeringer.

### 1. Enkelttrådet, lineær behandling

I modsætning til multiagentarkitekturer, der fordeler konteksten, oplever nogle praktikere, at enkelttrådet, lineær behandling giver mere ensartede resultater. Det stemmer overens med princippet om at bevare en samlet kontekst.
Følgende diagram viser en opgave, der gennemgår tre sekventielle behandlingstrin,
før der fremkommer et resultat.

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

Lineær behandling giver hvert trin adgang til resultaterne fra det foregående trin. Om den
er mere pålidelig eller effektiv end parallel behandling afhænger af opgaven;
sammenlign begge tilgange med det samme evalueringssæt.

### 2. Opdeling og prioritering af kontekst

Opdeling af store kontekster i håndterbare dele og prioritering af det vigtigste.

Start med den kørbare [kontekstserver](../../../../05-AdvancedTopics/samples/advanced_server.py) og
[klienten](../../../../05-AdvancedTopics/samples/advanced_client.py). Serveren stiller et tilladelseslistet
katalog og en dokumentskabelon for ressourcer til rådighed; klienten vælger et dokument og
sender en eksplicit reference mellem værktøjskald. Testdataene implementerer ikke opdeling, rangering eller generering.

I et større korpus skal du autorisere dokumenter, før du rangerer dem, opdele dem i
afgrænsede tekststykker, rangere dem i forhold til forespørgslen og bevare kildeidentifikatorer, når
den udvalgte kontekst sammensættes. Mål genkaldelse og tokenforbrug i forhold til et
fast evalueringssæt. Dette er applikationens hentelogik, ikke en MCP-funktion.
Del kun relevant, autoriseret kontekst, ikke alle tilgængelige
dokumenter.

Fra `05-AdvancedTopics`skal du køre eksemplet:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Testdataene bruger offentligt tilgængelige lokale dokumenter; de forespørger ikke et aktivt søgeindeks
og evaluerer ikke modeloutput. Hvis du vil vurdere disse forhold særskilt, skal du konfigurere
udbyderne og sammenligne resultaterne med et evalueringsdatasæt.

Kontrollér outputtet for katalogposterne `security` og `weather`, efterfulgt
af det valgte vejrdokument og en introduktionsbrief. Konstreferencen
henviser til tilstand, der opbevares på serveren; den er ikke en legitimationsoplysning eller en protokolsession.
Hvis klienten ikke kan importere `mcp`, skal du aktivere miljøet fra
[modulopsætningen](../README.md#run-and-validate) og køre det igen.

Prøv denne kontrol: Hvis spørgsmålet handler om vejret, hvilket testdokument skal du
vælge, og skal du sende hele kataloget som privat kontekst? Vælg
`weather` og send kun relevante, autoriserede oplysninger. Kataloget er
syntetisk; at vælge det beviser ikke kvaliteten af et aktivt søgesystem.

### 3. Gradvis indlæsning af kontekst

Indlæsning af kontekst gradvist efter behov i stedet for det hele på én gang.
I det følgende diagram sender en applikation en indledende forespørgsel, serveren
forespørger modellen med minimal kontekst og tilføjer om nødvendigt kontekst, før
et endeligt svar sendes tilbage til brugeren.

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

Gradvis indlæsning af kontekst begynder med minimal kontekst og udvider den kun, når det er nødvendigt. Det kan reducere tokenforbruget betydeligt ved enkle forespørgsler, samtidig med at komplekse spørgsmål stadig kan håndteres.

### 4. Komprimering og opsummering af kontekst

Reduktion af kontekststørrelsen, samtidig med at væsentlige oplysninger bevares.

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

Komprimering af kontekst fokuserer på:
- Fjernelse af overflødige oplysninger
- Opsummering af langt indhold
- Udtræk af centrale fakta og detaljer
- Bevarelse af kritiske kontekstelementer
- Optimering af tokenforbruget

Denne tilgang kan være særligt værdifuld, når lange samtaler skal holdes inden for kontekstvinduer, eller når store dokumenter skal behandles effektivt. Nogle praktikere bruger specialiserede modeller specifikt til komprimering af kontekst og opsummering af samtalehistorik.


## Overvejelser ved udforskning af kontekstengineering

Når vi udforsker det nye felt kontekstengineering, er der flere overvejelser, som det er værd at have i tankerne, når man arbejder med MCP-implementeringer. Dette er ikke foreskrivende bedste praksis, men snarere områder, der kan udforskes for at finde forbedringer til netop dit anvendelsestilfælde.

### Overvej dine mål for konteksten

Før du implementerer komplekse løsninger til konteksthåndtering, skal du tydeligt formulere, hvad du forsøger at opnå:
- Hvilke specifikke oplysninger har modellen brug for for at lykkes?
- Hvilke oplysninger er nødvendige, og hvilke er supplerende?
- Hvilke begrænsninger har du for ydeevnen (forsinkelse, tokenbegrænsninger, omkostninger)?

### Udforsk lagdelte tilgange til kontekst

Nogle praktikere har haft succes med at organisere kontekst i konceptuelle lag:
- **Kerne lag**: Væsentlige oplysninger, som modellen altid har brug for
- **Situationslag**: Kontekst, der er specifik for den aktuelle interaktion
- **Understøttende lag**: Yderligere oplysninger, der kan være nyttige
- **Fallbacklag**: Oplysninger, der kun hentes efter behov

### Undersøg strategier for informationssøgning

Kontekstens effektivitet afhænger ofte af, hvordan du henter oplysninger:
En embedding er en numerisk repræsentation, der bruges til at sammenligne semantisk lighed.

- Semantisk søgning og embeddings til at finde begrebsmæssigt relevante oplysninger
- Nøgleordsbaseret søgning efter specifikke faktuelle detaljer
- Hybride tilgange, der kombinerer flere søgemetoder
- Filtrering af metadata for at indsnævre omfanget efter kategorier, datoer eller kilder

### Eksperimentér med sammenhæng i konteksten

Kontekstens struktur og forløb kan påvirke modellens forståelse:
- Gruppér relaterede oplysninger
- Brug ensartet formatering og organisering
- Bevar en logisk eller kronologisk rækkefølge, hvor det er relevant
- Undgå modstridende oplysninger

### Afvej kompromiserne ved multiagentarkitekturer

Selvom multiagentarkitekturer er populære i mange AI-rammeværk, medfører de betydelige udfordringer for konteksthåndtering:
- Fragmentering af kontekst kan føre til inkonsistente beslutninger mellem agenter
- Parallel behandling kan skabe konflikter, der er vanskelige at afstemme
- Kommunikationsomkostninger mellem agenter kan opveje forbedringer af ydeevnen
- Kompleks tilstandshåndtering er nødvendig for at bevare sammenhængen

I mange tilfælde kan en tilgang med én agent og omfattende konteksthåndtering give mere pålidelige resultater end flere specialiserede agenter med fragmenteret kontekst.

### Udvikl evalueringsmetoder

Hvis du vil forbedre kontekstengineering over tid, bør du overveje, hvordan du vil måle succes:
- A/B-test/af forskellige kontekststrukturer
- Overvågning af tokenforbrug og svartider
- Sporing af brugertilfredshed og fuldførelsesrater for opgaver
- Analyse af, hvornår og hvorfor strategier for kontekst fejler

Disse overvejelser er aktive udforskningsområder inden for kontekstengineering. Efterhånden som feltet modnes, vil der sandsynligvis opstå mere definitive mønstre og praksisser.

## Måling af kontekstens effektivitet: en ramme under udvikling

Efterhånden som kontekstengineering vinder frem som begreb, begynder praktikere at undersøge, hvordan effektiviteten kan måles. Der findes endnu ingen etableret ramme, men forskellige målinger overvejes, som kan være med til at vejlede det fremtidige arbejde.

### Mulige måledimensioner


#### 1. Overvejelser om inputeffektivitet

- **Forholdet mellem kontekst og svar**: Hvor meget kontekst er nødvendig i forhold til svarstørrelsen?
- **Tokenforbrug**: Hvor stor en andel af de angivne konteksttokens ser ud til at påvirke svaret?
- **Kontekstkomprimering**: Hvor effektivt kan rå information komprimeres?

#### 2. Ydelseshensyn

- **Påvirkning af svartid**: Hvordan påvirker konteksthåndtering svartiden?
- **Tokenøkonomi**: Optimerer vi tokenforbruget effektivt?
- **Præcision i informationssøgning**: Hvor relevant er den hentede information?
- **Ressourceforbrug**: Hvilke beregningsressourcer kræves der?

#### 3. Kvalitetshensyn

- **Relevans af svar**: Hvor godt besvarer svaret forespørgslen?
- **Faktuel nøjagtighed**: Forbedrer konteksthåndtering den faktuelle korrekthed?
- **Konsistens**: Er svarene konsistente på tværs af lignende forespørgsler?
- **Hallucinationsrate**: Reducerer bedre kontekst modellens hallucinationer?

#### 4. Hensyn til brugeroplevelsen

- **Opfølgningsrate**: Hvor ofte har brugerne brug for en præcisering?
- **Opgaveløsning**: Nås brugernes mål med succes?
- **Tilfredshedsindikatorer**: Hvordan vurderer brugerne deres oplevelse?

### Eksperimenterende målemetoder

Når du eksperimenterer med kontekstteknik i MCP-implementeringer, kan du overveje følgende eksperimenterende metoder:

1. **Sammenligninger med udgangspunktet**: Fastlæg et udgangspunkt med enkle kontekstmetoder, før du afprøver mere avancerede metoder

2. **Trinvise ændringer**: Ændr ét aspekt af konteksthåndteringen ad gangen for at isolere dets virkninger

3. **Brugercentreret evaluering**: Kombinér kvantitative målinger med kvalitativ feedback fra brugerne

4. **Analyse af fejl**: Undersøg tilfælde, hvor kontekststrategierne slår fejl, for at finde mulige forbedringer

5. **Flerdimensionel vurdering**: Overvej afvejninger mellem effektivitet, kvalitet og brugeroplevelse

Denne eksperimenterende og alsidige tilgang til måling stemmer overens med kontekstteknikkens nye og fremvoksende karakter.

## Afsluttende tanker

Kontekstteknik er et nyt udforskningsområde, som kan vise sig at være centralt for effektive MCP-applikationer. Ved nøje at overveje, hvordan information flyder gennem dit system, kan du potentielt skabe AI-oplevelser, der er mere effektive, præcise og værdifulde for brugerne.

Teknikkerne og metoderne, der beskrives i dette modul, er tidlige tanker på området, ikke etableret praksis. Kontekstteknik kan udvikle sig til en mere veldefineret disciplin, efterhånden som AI-funktionerne udvikles, og vores forståelse bliver dybere. Indtil videre synes eksperimenter kombineret med omhyggelig måling at være den mest produktive tilgang.

## Mulige fremtidige retninger

Feltet kontekstteknik er stadig på et tidligt stadie, men flere lovende retninger er ved at tegne sig:

- Principper for kontekstteknik kan få betydelig indflydelse på modellens ydeevne, effektivitet, brugeroplevelse og pålidelighed
- Enkelttrådede tilgange med omfattende konteksthåndtering kan overgå multiagentarkitekturer i mange anvendelsestilfælde
- Specialiserede modeller til kontekstkomprimering kan blive standardkomponenter i AI-pipelines
- Spændingen mellem fuldstændig kontekst og tokenbegrænsninger vil sandsynligvis drive innovation inden for konteksthåndtering
- Efterhånden som modeller bliver bedre til effektiv kommunikation, der minder om menneskelig kommunikation, kan reelt samarbejde mellem flere agenter blive mere realistisk
- MCP-implementeringer kan udvikle sig, så de standardiserer mønstre for konteksthåndtering, der opstår gennem de aktuelle eksperimenter

Følgende diagram illustrerer en cyklus: udforskning fører til nye
mønstre, validering fører til etableret praksis, anvendelse fører til nye udfordringer,
og innovation fører tilbage til udforskning.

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

## Ressourcer

### Officielle MCP-ressourcer
- [Model Context Protocol-websted](https://modelcontextprotocol.io/)
- [Model Context Protocol-specifikation](https://github.com/modelcontextprotocol/modelcontextprotocol)
- [MCP-dokumentation](https://modelcontextprotocol.io/docs)
- [MCP C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [MCP TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)
- [MCP Inspector](https://github.com/modelcontextprotocol/inspector) - Visuelt testværktøj til MCP-servere

### Artikler om kontekstteknik
- [Byg ikke multiagenter: Principper for kontekstteknik](https://cognition.ai/blog/dont-build-multi-agents) - Walden Yans indsigter i principperne for kontekstteknik
- [En praktisk guide til at bygge agenter](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) - OpenAIs guide til effektivt agentdesign
- [Byg effektive agenter](https://www.anthropic.com/engineering/building-effective-agents) - Anthropics tilgang til udvikling af agenter

### Relateret forskning
- [Dynamisk hentningsforstærkning til store sprogmodeller](https://arxiv.org/abs/2310.01487) - Forskning i dynamiske metoder til informationssøgning
- [Fortabt i midten: Sådan bruger sprogmodeller lange kontekster](https://arxiv.org/abs/2307.03172) - Vigtig forskning i mønstre for kontekstbehandling
- [Hierarkisk tekstbetinget billedgenerering med CLIP-latenter](https://arxiv.org/abs/2204.06125) - DALL-E 2-artiklen med indsigter i kontekststrukturering
- [Undersøgelse af kontekstens rolle i arkitekturer til store sprogmodeller](https://aclanthology.org/2023.findings-emnlp.124/) - Nyere forskning i konteksthåndtering
- [Samarbejde mellem flere agenter: En oversigt](https://arxiv.org/abs/2304.03442) - Forskning i multiagentsystemer og deres udfordringer

### Yderligere ressourcer
- [Administrer samtalehistorik og kontekstvinduer](https://learn.microsoft.com/azure/foundry/openai/how-to/chatgpt)
- [GraphRAG: Dynamisk udvælgelse af fællesskaber](https://www.microsoft.com/en-us/research/blog/graphrag-improving-global-search-via-dynamic-community-selection/)
- [Dokumentation til Semantic Kernel](https://github.com/microsoft/semantic-kernel)
- [Microsoft Foundry Toolkit til Visual Studio Code](https://github.com/microsoft/foundry-dev-tools)

## Hvad er det næste? 

**Forrige:** [Foundry-agentintegration](../mcp-foundry-agent-integration/README.md) ·
**Næste:** [MCP-transport med brugerdefineret implementering](../mcp-transport/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->