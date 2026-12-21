# Kontextteknik i MCP-ekosystemet

Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
De körbara kontextexemplen använder Python **3.13.17** och den officiella
`mcp` SDK:n **2.3.0**, som är låst i [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Steg 5 · Avancerad · Beräknad tid: 60–120 minuter**, exklusive konfiguration, nedladdningar
och molnprovisionering. Slutför [Modul 09](../../09-CaseStudy/README.md)
och lektionen om [explicit kontext](../mcp-root-contexts/README.md).
Tokenisering delar upp text i enheter som en modell bearbetar; token motsvarar inte alltid
ett ord var.

MCP sparar inte automatiskt en konversation eller initierar en protokollsession.
Skicka utvald kontext i verktygsargument eller resurs-URI:er, och använd auktoriserade
handtag som skapats av servern för applikationstillstånd mellan anrop. Lektionen om
[explicit kontext](../mcp-root-contexts/README.md) visar alternativ
till det föråldrade Roots. Driftloggar skickas till stderr eller
OpenTelemetry i stället för via den föråldrade protokollfunktionen Logging.

## Översikt

Kontextteknik är ett framväxande begrepp inom AI som undersöker hur information struktureras, levereras och hanteras genom interaktioner mellan klienter och AI-tjänster. I takt med att Model Context Protocol (MCP) -ekosystemet utvecklas blir det allt viktigare att förstå hur kontext hanteras effektivt. Den här modulen introducerar begreppet kontextteknik och undersöker dess potentiella tillämpningar i MCP-implementationer.

## Lärandemål

När du har slutfört modulen kan du:

- Förstå det framväxande begreppet kontextteknik och dess potentiella roll i MCP-applikationer
- Identifiera viktiga utmaningar inom kontexthantering som MCP-protokollets utformning hanterar
- Utforska tekniker för att förbättra modellens prestanda genom bättre kontexthantering
- Överväga metoder för att mäta och utvärdera kontextens effektivitet
- Tillämpa dessa framväxande begrepp för att förbättra AI-upplevelser med MCP-ramverket

## Introduktion till kontextteknik

Kontextteknik är ett framväxande område som fokuserar på medveten utformning och hantering av informationsflödet mellan användare, applikationer och AI-modeller. Till skillnad från etablerade områden som promptteknik håller kontextteknik fortfarande på att definieras av yrkesverksamma som arbetar med att lösa de unika utmaningarna med att ge AI-modeller rätt information vid rätt tidpunkt.

I takt med att stora språkmodeller (LLM:er) har utvecklats har kontextens betydelse blivit allt tydligare. Kontextens kvalitet, relevans och struktur påverkar direkt modellens resultat. Kontextteknik undersöker detta samband och försöker utveckla principer för effektiv kontexthantering.

> ”År 2025 är modellerna där ute extremt intelligenta. Men inte ens den smartaste människan kan utföra sitt arbete effektivt utan sammanhanget kring vad hon förväntas göra ... ’Kontextteknik’ är nästa nivå av promptteknik. Det handlar om att automatisera detta i ett dynamiskt system.” — Walden Yan, Cognition AI

Kontextteknik kan omfatta:

1. **Kontextval**: Att avgöra vilken information som är relevant för en viss uppgift
2. **Kontextstrukturering**: Att organisera information så att modellen förstår den så bra som möjligt
3. **Kontextleverans**: Att optimera hur och när information skickas till modeller
4. **Kontexthantering över tid**: Att hantera kontextens tillstånd och utveckling över tid
5. **Kontextutvärdering**: Att mäta och förbättra kontextens effektivitet

Dessa fokusområden är särskilt relevanta för MCP-ekosystemet, som erbjuder ett standardiserat sätt för applikationer att förmedla kontext till LLM:er.


## Perspektivet kontextresa

Ett sätt att visualisera kontextteknik är att följa den väg som informationen tar genom ett MCP-system:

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

### Viktiga steg i kontextresan:

1. **Användarinmatning**: Råinformation från användaren (text, bilder, dokument)
2. **Sammansättning av kontext**: Kombinera användarinmatning med systemkontext, konversationshistorik och annan hämtad information
3. **Modellbearbetning**: AI-modellen bearbetar den sammansatta kontexten
4. **Skapande av svar**: Modellen producerar utdata utifrån den tillhandahållna kontexten
5. **Tillståndshantering**: Systemet uppdaterar sitt interna tillstånd utifrån interaktionen

Det här perspektivet belyser kontextens dynamiska natur i AI-system och väcker viktiga frågor om hur information bäst hanteras i varje steg.

## Framväxande principer inom kontextteknik

I takt med att området kontextteknik tar form börjar några tidiga principer växa fram bland yrkesverksamma. Dessa principer kan hjälpa till att vägleda val vid MCP-implementationer:

### Princip 1: Dela relevant och auktoriserad kontext

Se till att de komponenter som är
auktoriserade att fatta beslutet har tillgång till samma beslutsunderlag. Dela inte hela historiker, autentiseringsuppgifter
eller privata dokument bara för att undvika fragmentering. Välj relevant underlag,
bevara dess ursprung och tillämpa varje mottagares behörigheter.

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

I MCP-applikationer skickar du uttryckliga informationspaket över
auktoriserade gränser. Konsekvens åsidosätter inte principen om minsta möjliga behörighet.

### Princip 2: Var medveten om att åtgärder innebär implicita beslut

Varje åtgärd som en modell vidtar innebär implicita beslut om hur kontexten ska tolkas. När flera komponenter agerar utifrån olika kontexter kan dessa implicita beslut stå i konflikt och leda till inkonsekventa resultat.

Den här principen har viktiga konsekvenser för MCP-applikationer:
- Föredra linjär bearbetning av komplexa uppgifter framför parallell exekvering med fragmenterad kontext
- Ge varje beslutspunkt den information som den har behörighet att läsa
- Bevara tidigare beslut och källidentifierare utan att vidarebefordra hemligheter

### Princip 3: Balansera kontextdjup mot fönstrets begränsningar

När konversationer och processer blir längre svämmar kontextfönstren till slut över. Effektiv kontextteknik undersöker metoder för att hantera denna avvägning mellan en heltäckande kontext och tekniska begränsningar.

Möjliga metoder som undersöks är bland annat:
- Kontextkomprimering som bevarar viktig information samtidigt som tokenanvändningen minskar
- Progressiv inläsning av kontext utifrån relevansen för aktuella behov
- Sammanfattning av tidigare interaktioner där viktiga beslut och fakta bevaras

## Kontextutmaningar och MCP-protokollets utformning

Model Context Protocol (MCP) utformades med hänsyn till kontexthanteringens unika utmaningar. När man förstår dessa utmaningar blir det lättare att förstå viktiga aspekter av MCP-protokollets utformning:


### Utmaning 1: Begränsningar i kontextfönstret
De flesta AI-modeller har fasta storlekar på kontextfönstret, vilket begränsar hur mycket information de kan bearbeta åt gången.

**MCP:s utformning:** 
- Protokollet stöder strukturerad, resursbaserad kontext som kan refereras till effektivt
- Resurser kan sidindelas och läsas in stegvis

### Utmaning 2: Att avgöra relevans
Det är svårt att avgöra vilken information som är mest relevant att ta med i kontexten.

**MCP:s utformning:**
- Flexibla verktyg gör det möjligt att hämta information dynamiskt efter behov
- Strukturerade prompter möjliggör konsekvent kontextorganisation

### Utmaning 3: Kontextens beständighet
Hantering av tillstånd mellan interaktioner kräver noggrann uppföljning av kontexten.

**MCP:s utformning:**
- Ingen implicit protokollsession eller konversationshistorik
- Uttryckligt applikationstillstånd skickas som argument eller auktoriserade handtag
- Ny auktorisering, utgångstid och återkallelse när ett lagrat handtag löses upp

### Utmaning 4: Multimodal kontext
Olika datatyper (text, bilder, strukturerade data) kräver olika hantering.

**MCP:s utformning:**
- Protokollets utformning stöder olika innehållstyper
- Standardiserad representation av multimodal information

### Utmaning 5: Säkerhet och integritet
Kontext innehåller ofta känslig information som måste skyddas.

**MCP:s utformning:**
- Tydliga gränser mellan klientens och serverns ansvar
- Möjlighet till lokal bearbetning för att minimera dataexponering

Att förstå dessa utmaningar och hur MCP hanterar dem ger en grund för att utforska mer avancerade tekniker inom kontextteknik.

## Framväxande metoder inom kontextteknik

I takt med att området kontextteknik utvecklas växer flera lovande metoder fram. De återspeglar dagens tankegångar snarare än etablerad bästa praxis och kommer sannolikt att utvecklas i takt med att vi får mer erfarenhet av MCP-implementationer.

### 1. Enkeltrådad linjär bearbetning

I motsats till arkitekturer med flera agenter som distribuerar kontext upptäcker vissa yrkesverksamma att enkeltrådad linjär bearbetning ger mer konsekventa resultat. Detta ligger i linje med principen att upprätthålla en enhetlig kontext.
Följande diagram visar hur en uppgift passerar genom tre sekventiella bearbetnings
steg innan ett resultat skapas.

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

Linjär bearbetning innebär att varje steg får ta del av föregående resultat. Om den
är tillförlitligare eller effektivare än parallell bearbetning beror på uppgiften;
jämför båda metoderna med samma utvärderingsuppsättning.

### 2. Kontextsegmentering och prioritering

Dela upp stora kontexter i hanterbara delar och prioritera det viktigaste.

Börja med den körbara [kontextservern](../../../../05-AdvancedTopics/samples/advanced_server.py) och
[klienten](../../../../05-AdvancedTopics/samples/advanced_client.py). Servern exponerar en tillåtelselistebaserad
katalog och en dokumentresursmall; klienten väljer ett dokument och
skickar ett uttryckligt handtag mellan verktygsanrop. Testfixturen implementerar inte segmentering, rangordning eller generering.

För en större korpus auktoriserar du dokumenten innan rangordning, delar upp dem i
avgränsade segment, rangordnar dem mot frågan och behåller källidentifierarna när
den valda kontexten sammanställs. Mät återkallning och tokenanvändning mot en
fast utvärderingsuppsättning. Det här är logik för informationshämtning i applikationen, inte en MCP-
funktion. Dela endast relevant och auktoriserad kontext, inte alla tillgängliga
dokument.

Från `05-AdvancedTopics`kör du exemplet:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Testfixturen använder offentliga lokala dokument; den frågar inte ett aktivt sökindex och utvärderar inte modellens utdata. För att bedöma dessa separat konfigurerar du leverantörerna och jämför resultaten med en utvärderingsdatamängd.
För att bedöma detta separat konfigurerar du leverantörerna och jämför resultaten med en utvärderingsdatamängd.
mot en utvärderingsdatamängd.

Kontrollera att utdata innehåller katalogposterna `security` och `weather`följt
av det valda väderdokumentet och en introduktionsbrief. Kontexthandtaget
refererar till tillstånd som lagras på servern; det är inte en autentiseringsuppgift eller en protokollsession.
Om klienten inte kan importera `mcp`aktiverar du miljön från
[modulens konfiguration](../README.md#run-and-validate) och kör den igen.

Prova den här kontrollen: om frågan gäller väder, vilken testfixtur ska du
välja, och ska du skicka hela katalogen som privat kontext? Välj
`weather` och skicka endast relevant och auktoriserad information. Katalogen är
syntetisk; att välja den bevisar inte att ett aktivt informationshämtningssystem håller hög kvalitet.

### 3. Progressiv inläsning av kontext

Läs in kontexten stegvis efter behov i stället för allt på en gång.
I följande diagram skickar en applikation en inledande begäran, servern
frågar modellen med minimal kontext och lägger vid behov till kontext innan
ett slutligt svar skickas tillbaka till användaren.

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

Progressiv inläsning av kontext börjar med minimal kontext och utökar den endast vid behov. Det kan minska tokenanvändningen avsevärt för enkla frågor, samtidigt som förmågan att hantera komplexa frågor bibehålls.

### 4. Kontextkomprimering och sammanfattning

Minska kontextens storlek samtidigt som viktig information bevaras.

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

Kontextkomprimering fokuserar på att:
- Ta bort överflödig information
- Sammanfatta långt innehåll
- Extrahera viktiga fakta och detaljer
- Bevara kritiska kontextelement
- Optimera tokeneffektiviteten

Den här metoden kan vara särskilt värdefull för att hålla långa konversationer inom kontextfönstrens gränser eller för att bearbeta stora dokument effektivt. Vissa yrkesverksamma använder specialiserade modeller specifikt för att komprimera kontext och sammanfatta konversationshistorik.


## Utforskande överväganden inom kontextteknik

När vi utforskar det framväxande området kontextteknik finns det flera överväganden att ha i åtanke vid arbete med MCP-implementationer. Det här är inte föreskrivande rekommendationer för bästa praxis, utan snarare områden att utforska som kan leda till förbättringar i just ditt användningsfall.

### Fundera över målen med kontexten

Innan du implementerar komplexa lösningar för kontexthantering bör du tydligt formulera vad du försöker uppnå:
- Vilken specifik information behöver modellen för att lyckas?
- Vilken information är nödvändig och vilken är kompletterande?
- Vilka prestandabegränsningar gäller (latens, tokenbegränsningar, kostnader)?

### Utforska lagerindelade kontextmetoder

Vissa yrkesverksamma har framgång med att ordna kontext i konceptuella lager:
- **Kärnlager**: Viktig information som modellen alltid behöver
- **Situationslager**: Kontext som är specifik för den aktuella interaktionen
- **Stödjande lager**: Ytterligare information som kan vara till hjälp
- **Reservlager**: Information som endast hämtas vid behov

### Undersök strategier för informationshämtning

Kontextens effektivitet beror ofta på hur du hämtar information:
En embedding är en numerisk representation som används för att jämföra semantisk likhet.

- Semantisk sökning och embeddings för att hitta konceptuellt relevant information
- Nyckelordsbaserad sökning efter specifika faktauppgifter
- Hybridmetoder som kombinerar flera metoder för informationshämtning
- Metadatafiltrering för att begränsa omfånget utifrån kategorier, datum eller källor

### Experimentera med kontextens sammanhang

Kontextens struktur och flöde kan påverka modellens förståelse:
- Gruppera relaterad information
- Använda konsekvent formatering och organisering
- Behålla en logisk eller kronologisk ordning när det är lämpligt
- Undvika motstridig information

### Väg avvägningarna med arkitekturer med flera agenter

Även om arkitekturer med flera agenter är populära i många AI-ramverk innebär de betydande utmaningar för kontexthantering:
- Kontextfragmentering kan leda till inkonsekventa beslut mellan agenter
- Parallell bearbetning kan skapa konflikter som är svåra att lösa
- Kommunikationskostnader mellan agenter kan uppväga prestandavinster
- Komplex tillståndshantering krävs för att upprätthålla sammanhang

I många fall kan en lösning med en enda agent och heltäckande kontexthantering ge tillförlitligare resultat än flera specialiserade agenter med fragmenterad kontext.

### Utveckla utvärderingsmetoder

För att kontinuerligt förbättra kontexttekniken bör du fundera över hur framgång ska mätas:
- A//B-testning av olika kontextstrukturer
- Övervaka tokenanvändning och svarstider
- Följ användarnöjdhet och andelen slutförda uppgifter
- Analysera när och varför kontextstrategier misslyckas

Dessa överväganden är aktiva utforskningsområden inom kontextteknik. I takt med att området mognar kommer sannolikt tydligare mönster och metoder att växa fram.

## Mäta kontextens effektivitet: ett ramverk under utveckling

I takt med att kontextteknik växer fram som begrepp börjar yrkesverksamma undersöka hur dess effektivitet skulle kunna mätas. Det finns ännu inget etablerat ramverk, men olika mått övervägs och skulle kunna vägleda framtida arbete.

### Möjliga mätdimensioner


#### 1. Överväganden kring indatan effektivitet

- **Förhållandet mellan kontext och svar**: Hur mycket kontext behövs i förhållande till svarsstorleken?
- **Tokennyttjande**: Hur stor andel av de kontexttoken som tillhandahålls verkar påverka svaret?
- **Kontextreducering**: Hur effektivt kan råinformation komprimeras?

#### 2. Prestandaöverväganden

- **Påverkan på svarstid**: Hur påverkar kontexthantering svarstiden?
- **Tokenekonomi**: Optimerar vi tokenanvändningen effektivt?
- **Precision vid hämtning**: Hur relevant är den hämtade informationen?
- **Resursutnyttjande**: Vilka beräkningsresurser krävs?

#### 3. Kvalitetsöverväganden

- **Svarens relevans**: Hur väl besvarar svaret frågan?
- **Faktamässig korrekthet**: Förbättrar kontexthantering den faktamässiga korrektheten?
- **Konsekvens**: Är svaren konsekventa för liknande frågor?
- **Hallucinationsfrekvens**: Minskar bättre kontext modellens hallucinationer?

#### 4. Överväganden kring användarupplevelsen

- **Frekvens av följdfrågor**: Hur ofta behöver användarna förtydliganden?
- **Slutförande av uppgifter**: Lyckas användarna uppnå sina mål?
- **Nöjdhetsindikatorer**: Hur bedömer användarna sin upplevelse?

### Utforskande metoder för mätning

När du experimenterar med kontextteknik i MCP-implementationer kan du överväga följande utforskande metoder:

1. **Jämförelser med baslinjen**: Fastställ en baslinje med enkla kontextmetoder innan du testar mer avancerade metoder

2. **Stegvisa ändringar**: Ändra en aspekt av kontexthanteringen i taget för att isolera dess effekter

3. **Användarcentrerad utvärdering**: Kombinera kvantitativa mätvärden med kvalitativ användarfeedback

4. **Analys av misslyckanden**: Undersök fall där kontextstrategier misslyckas för att förstå möjliga förbättringar

5. **Flerdimensionell bedömning**: Beakta avvägningar mellan effektivitet, kvalitet och användarupplevelse

Detta experimentella, mångfacetterade sätt att mäta ligger i linje med kontextteknikens framväxande natur.

## Avslutande tankar

Kontextteknik är ett framväxande utforskningsområde som kan visa sig vara centralt för effektiva MCP-applikationer. Genom att noggrant överväga hur information flödar genom systemet kan du potentiellt skapa AI-upplevelser som är effektivare, mer korrekta och mer värdefulla för användarna.

Teknikerna och metoderna som beskrivs i den här modulen representerar tidiga tankar inom området, inte etablerad praxis. Kontextteknik kan utvecklas till en mer väldefinierad disciplin i takt med att AI-förmågan utvecklas och vår förståelse fördjupas. För närvarande verkar experiment i kombination med noggranna mätningar vara den mest givande metoden.

## Möjliga framtida utvecklingsvägar

Området kontextteknik befinner sig fortfarande i ett tidigt skede, men flera lovande utvecklingsvägar håller på att ta form:

- Principer för kontextteknik kan få stor inverkan på modellprestanda, effektivitet, användarupplevelse och tillförlitlighet
- Entrådade metoder med omfattande kontexthantering kan överträffa arkitekturer med flera agenter för många användningsområden
- Specialiserade modeller för kontextkomprimering kan bli standardkomponenter i AI-pipelines
- Spänningen mellan fullständig kontext och tokenbegränsningar kommer sannolikt att driva innovation inom kontexthantering
- I takt med att modeller blir bättre på effektiv kommunikation som liknar mänsklig kommunikation kan verkligt samarbete mellan flera agenter bli mer genomförbart
- MCP-implementationer kan utvecklas mot att standardisera mönster för kontexthantering som växer fram ur aktuella experiment

Följande diagram visar en cykel: utforskning leder till framväxande
mönster, validering leder till etablerad praxis, tillämpning leder till nya utmaningar
och innovation leder tillbaka till utforskning.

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

## Resurser

### Officiella MCP-resurser
- [Model Context Protocol-webbplatsen](https://modelcontextprotocol.io/)
- [Specifikation för Model Context Protocol](https://github.com/modelcontextprotocol/modelcontextprotocol)
- [MCP-dokumentation](https://modelcontextprotocol.io/docs)
- [MCP C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [MCP TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)
- [MCP Inspector](https://github.com/modelcontextprotocol/inspector) - Visuellt testverktyg för MCP-servrar

### Artiklar om kontextteknik
- [Bygg inte system med flera agenter: principer för kontextteknik](https://cognition.ai/blog/dont-build-multi-agents) - Walden Yans insikter om principer för kontextteknik
- [En praktisk guide till att bygga agenter](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) - OpenAIs guide till effektiv agentdesign
- [Bygga effektiva agenter](https://www.anthropic.com/engineering/building-effective-agents) - Anthropics metod för agentutveckling

### Relaterad forskning
- [Dynamisk hämtning och förstärkning för stora språkmodeller](https://arxiv.org/abs/2310.01487) - Forskning om dynamiska metoder för informationshämtning
- [Förlorad i mitten: hur språkmodeller använder långa kontexter](https://arxiv.org/abs/2307.03172) - Viktig forskning om mönster för kontextbearbetning
- [Hierarkisk textvillkorad bildgenerering med CLIP-latenter](https://arxiv.org/abs/2204.06125) - DALL-E 2-artikel med insikter om kontextstrukturering
- [Utforska kontextens roll i arkitekturer för stora språkmodeller](https://aclanthology.org/2023.findings-emnlp.124/) - Ny forskning om kontexthantering
- [Samarbete mellan flera agenter: en översikt](https://arxiv.org/abs/2304.03442) - Forskning om system med flera agenter och deras utmaningar

### Ytterligare resurser
- [Hantera konversationshistorik och kontextfönster](https://learn.microsoft.com/azure/foundry/openai/how-to/chatgpt)
- [GraphRAG: Dynamiskt urval av grupper](https://www.microsoft.com/en-us/research/blog/graphrag-improving-global-search-via-dynamic-community-selection/)
- [Dokumentation för Semantic Kernel](https://github.com/microsoft/semantic-kernel)
- [Microsoft Foundry Toolkit för Visual Studio Code](https://github.com/microsoft/foundry-dev-tools)

## Vad händer härnäst 

**Föregående:** [Foundry-agentintegration](../mcp-foundry-agent-integration/README.md) ·
**Nästa:** [Anpassad MCP-transport](../mcp-transport/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->