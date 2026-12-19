# Contextengineering in het MCP-ecosysteem

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
De uitvoerbare contextvoorbeelden gebruiken Python **3.13.17** en de officiële
`mcp` SDK **2.3.0**, vastgepind in [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Fase 5 · Gevorderd · Geschatte duur: 60–120 minuten**, exclusief installatie, downloads
en cloudinrichting. Voltooi [Module 09](../../09-CaseStudy/README.md)
en de les over [expliciete context](../mcp-root-contexts/README.md).
Tokenisatie splitst tekst op in eenheden die een model verwerkt; tokens komen niet altijd
één-op-één overeen met woorden.

MCP slaat een gesprek niet impliciet op en initialiseert geen protocolsessie.
Geef geselecteerde context mee in toolargumenten of resource-URI's, en gebruik geautoriseerde,
door de server aangemaakte handles voor toepassingsstatus tussen aanroepen. De
[les over expliciete context](../mcp-root-contexts/README.md) laat alternatieven zien
voor verouderde Roots. Operationele logs gaan naar stderr of
OpenTelemetry, niet naar de verouderde protocolmogelijkheid Logging.

## Overzicht

Contextengineering is een opkomend concept in de AI-wereld dat onderzoekt hoe informatie wordt gestructureerd, aangeleverd en beheerd tijdens interacties tussen clients en AI-diensten. Naarmate het Model Context Protocol (MCP) -ecosysteem zich ontwikkelt, wordt inzicht in effectief contextbeheer steeds belangrijker. Deze module introduceert contextengineering en verkent mogelijke toepassingen ervan in MCP-implementaties.

## Leerdoelen

Aan het einde van deze module kun je:

- het opkomende concept contextengineering en de mogelijke rol ervan in MCP-toepassingen begrijpen
- belangrijke uitdagingen in contextbeheer herkennen waarop het MCP-protocolontwerp inspeelt
- technieken verkennen om modelprestaties te verbeteren door context beter te beheren
- methoden overwegen om de effectiviteit van context te meten en te evalueren
- deze opkomende concepten toepassen om AI-ervaringen met het MCP-framework te verbeteren

## Inleiding tot contextengineering

Contextengineering is een opkomend concept dat zich richt op het doelbewust ontwerpen en beheren van de informatiestroom tussen gebruikers, applicaties en AI-modellen. In tegenstelling tot gevestigde vakgebieden zoals promptengineering wordt contextengineering nog vormgegeven door professionals die werken aan oplossingen voor de unieke uitdagingen van het aanbieden van de juiste informatie aan AI-modellen op het juiste moment.

Naarmate grote taalmodellen (LLM's) zich hebben ontwikkeld, is het belang van context steeds duidelijker geworden. De kwaliteit, relevantie en structuur van de context die we aanleveren, hebben rechtstreeks invloed op de uitvoer van modellen. Contextengineering onderzoekt deze relatie en probeert principes voor effectief contextbeheer te ontwikkelen.

> "In 2025 zijn de modellen die er zijn ontzettend intelligent. Maar zelfs de slimste mens kan zijn werk niet goed doen zonder de context van wat er van hem wordt gevraagd... 'Contextengineering' is het volgende niveau van promptengineering. Het gaat erom dit automatisch te doen in een dynamisch systeem." — Walden Yan, Cognition AI

Contextengineering kan onder meer het volgende omvatten:

1. **Contextselectie**: Bepalen welke informatie relevant is voor een bepaalde taak
2. **Contextstructurering**: Informatie ordenen om het begrip van het model te maximaliseren
3. **Contextaanlevering**: Optimaliseren hoe en wanneer informatie naar modellen wordt gestuurd
4. **Contextbeheer**: De status en ontwikkeling van context in de loop van de tijd beheren
5. **Contextbeoordeling**: De effectiviteit van context meten en verbeteren

Deze aandachtspunten zijn bijzonder relevant voor het MCP-ecosysteem, dat applicaties een gestandaardiseerde manier biedt om context aan LLM's aan te leveren.


## Het perspectief van de contextreis

Een manier om contextengineering te visualiseren, is door de reis te volgen die informatie door een MCP-systeem aflegt:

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

### Belangrijke fasen in de contextreis:

1. **Gebruikersinvoer**: Ruwe informatie van de gebruiker (tekst, afbeeldingen, documenten)
2. **Context samenstellen**: Gebruikersinvoer combineren met systeemcontext, gespreksgeschiedenis en andere opgehaalde informatie
3. **Modelverwerking**: Het AI-model verwerkt de samengestelde context
4. **Antwoord genereren**: Het model produceert uitvoer op basis van de aangeleverde context
5. **Statusbeheer**: Het systeem werkt zijn interne status bij op basis van de interactie

Dit perspectief benadrukt het dynamische karakter van context in AI-systemen en roept belangrijke vragen op over hoe informatie in elke fase het beste kan worden beheerd.

## Opkomende principes van contextengineering

Nu het vakgebied contextengineering vorm krijgt, beginnen zich onder professionals enkele eerste principes af te tekenen. Deze principes kunnen helpen bij het maken van keuzes voor MCP-implementaties:

### Principe 1: Deel relevante, geautoriseerde context

Zorg ervoor dat de informatie die nodig is voor een beslissing consistent beschikbaar is voor de onderdelen die
bevoegd zijn om die beslissing te nemen. Deel niet de volledige geschiedenis, inloggegevens
of privédocumenten alleen om versnippering te voorkomen. Selecteer relevante informatie,
behoud de herkomst ervan en handhaaf de toegangsrechten van elke ontvanger.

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

Geef in MCP-applicaties expliciete informatiebundels door over geautoriseerde
grenzen heen. Consistentie gaat niet boven het principe van minimale bevoegdheden.

### Principe 2: Erken dat acties impliciete beslissingen met zich meebrengen

Elke actie van een model omvat impliciete beslissingen over hoe de context moet worden geïnterpreteerd. Wanneer meerdere onderdelen met verschillende contexten werken, kunnen deze impliciete beslissingen botsen en tot inconsistente resultaten leiden.

Dit principe heeft belangrijke gevolgen voor MCP-applicaties:
- Geef bij complexe taken de voorkeur aan lineaire verwerking boven parallelle uitvoering met versnipperde context
- Geef elk beslispunt de relevante informatie waartoe het bevoegd is
- Behoud eerdere beslissingen en bronidentificaties zonder geheimen door te geven

### Principe 3: Breng de diepgang van context in evenwicht met vensterbeperkingen

Naarmate gesprekken en processen langer worden, raken contextvensters uiteindelijk vol. Effectieve contextengineering onderzoekt manieren om de spanning tussen volledige context en technische beperkingen te beheersen.

Mogelijke methoden die worden onderzocht, zijn onder meer:
- Context comprimeren met behoud van essentiële informatie en minder tokens
- Context stapsgewijs laden op basis van de relevantie voor de huidige behoeften
- Eerdere interacties samenvatten met behoud van belangrijke beslissingen en feiten

## Contextuitdagingen en het MCP-protocolontwerp

Het Model Context Protocol (MCP) is ontworpen met oog voor de unieke uitdagingen van contextbeheer. Inzicht in deze uitdagingen helpt belangrijke aspecten van het MCP-protocolontwerp te verklaren:


### Uitdaging 1: Beperkingen van contextvensters
De meeste AI-modellen hebben een vaste venstergrootte voor context, wat beperkt hoeveel informatie ze tegelijk kunnen verwerken.

**Oplossing in het MCP-ontwerp:** 
- Het protocol ondersteunt gestructureerde context op basis van resources, waar efficiënt naar kan worden verwezen
- Resources kunnen gepagineerd en stapsgewijs geladen worden

### Uitdaging 2: Relevantie bepalen
Het is moeilijk om te bepalen welke informatie het relevantst is om in de context op te nemen.

**Oplossing in het MCP-ontwerp:**
- Flexibele tools maken het mogelijk om informatie dynamisch op te halen wanneer dat nodig is
- Gestructureerde prompts zorgen voor een consistente ordening van context

### Uitdaging 3: Contextpersistentie
Het beheren van de status tussen interacties vereist een zorgvuldige registratie van context.

**Oplossing in het MCP-ontwerp:**
- Geen impliciete protocolsessie of gespreksgeschiedenis
- Expliciete toepassingsstatus die als argumenten of geautoriseerde handles wordt doorgegeven
- Opnieuw autoriseren, laten verlopen en intrekken bij het ophalen van een opgeslagen handle

### Uitdaging 4: Multimodale context
Verschillende soorten gegevens (tekst, afbeeldingen, gestructureerde gegevens) vereisen verschillende verwerkingsmethoden.

**Oplossing in het MCP-ontwerp:**
- Het protocolontwerp ondersteunt verschillende inhoudstypen
- Gestandaardiseerde weergave van multimodale informatie

### Uitdaging 5: Beveiliging en privacy
Context bevat vaak gevoelige informatie die moet worden beschermd.

**Oplossing in het MCP-ontwerp:**
- Duidelijke grenzen tussen de verantwoordelijkheden van client en server
- Mogelijkheden voor lokale verwerking om blootstelling van gegevens te beperken

Inzicht in deze uitdagingen en in hoe MCP erop inspeelt, vormt de basis voor het verkennen van geavanceerdere technieken voor contextengineering.

## Opkomende benaderingen voor contextengineering

Naarmate contextengineering zich ontwikkelt, dienen zich verschillende veelbelovende benaderingen aan. Dit zijn de huidige ideeën, geen gevestigde best practices; ze zullen waarschijnlijk verder veranderen naarmate we meer ervaring opdoen met MCP-implementaties.

### 1. Sequentiële verwerking met één thread

In tegenstelling tot architecturen met meerdere agents, die context verdelen, merken sommige professionals dat sequentiële verwerking met één thread consistentere resultaten oplevert. Dit sluit aan bij het principe van het behouden van een samenhangende context.
In het volgende diagram wordt een taak door drie opeenvolgende verwerkingsstappen
geleid voordat er een resultaat wordt geproduceerd.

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

Bij lineaire verwerking ontvangt elke stap de resultaten van de voorgaande stap. Of dit
betrouwbaarder of efficiënter is dan parallelle verwerking hangt af van de taak;
vergelijk beide benaderingen met dezelfde evaluatieset.

### 2. Context opdelen en prioriteren

Grote contexten opdelen in hanteerbare stukken en bepalen wat het belangrijkst is.

Begin met de uitvoerbare [contextserver](../../../../05-AdvancedTopics/samples/advanced_server.py) en
[client](../../../../05-AdvancedTopics/samples/advanced_client.py). De server biedt een toegestane
catalogus en documentsjabloon voor resources; de client selecteert een document en
geeft een expliciete handle door tussen toolaanroepen. De testopstelling implementeert geen opdeling, rangschikking of generatie.

Autoriseer bij een grotere verzameling eerst documenten, voordat je ze rangschikt; deel ze op in
begrensde stukken, rangschik ze op basis van de vraag en behoud bronidentificaties bij het
samenstellen van de geselecteerde context. Meet de volledigheid en het tokengebruik aan de hand van een
vaste evaluatieset. Dit is ophaallogica van de applicatie, geen MCP-
mogelijkheid. Deel alleen relevante, geautoriseerde context, niet elk beschikbaar
document.

Voer vanuit `05-AdvancedTopics`, het voorbeeld uit:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

De testopstelling gebruikt openbare lokale documenten; er wordt geen live ophaalindex
bevraagd en er wordt geen modeluitvoer geëvalueerd. Als je die afzonderlijk wilt beoordelen, configureer je de
providers en vergelijk je de resultaten met een evaluatiedataset.

Controleer de uitvoer op de catalogusitems `security` en `weather`, gevolgd
door het geselecteerde weerdocument en een briefing voor beginners. De context-handle
verwijst naar status die door de server wordt bijgehouden; het is geen inloggegeven of protocolsessie.
Als de client `mcp`niet kan importeren, activeer dan
[de module-installatie](../README.md#run-and-validate) en voer het opnieuw uit.

Probeer deze controle: als de vraag over het weer gaat, welke testopstelling moet je
dan selecteren, en moet je de volledige catalogus als privécontext versturen? Selecteer
`weather` en verstuur alleen relevante, geautoriseerde informatie. De catalogus is
synthetisch; de selectie ervan bewijst niet hoe goed een live ophaalsysteem werkt.

### 3. Context stapsgewijs laden

Context stapsgewijs laden wanneer dat nodig is, in plaats van alles tegelijk.
In het volgende diagram stuurt een applicatie een eerste verzoek; de server
stelt het model een vraag met minimale context en voegt, indien nodig, context toe voordat
het uiteindelijke antwoord aan de gebruiker wordt teruggegeven.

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

Bij stapsgewijs laden van context begin je met minimale context en breid je die alleen uit wanneer dat nodig is. Hierdoor kan het tokengebruik bij eenvoudige vragen aanzienlijk dalen, terwijl complexe vragen nog steeds kunnen worden beantwoord.

### 4. Context comprimeren en samenvatten

De omvang van de context verkleinen met behoud van essentiële informatie.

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

Bij contextcompressie ligt de nadruk op:
- Overbodige informatie verwijderen
- Lange inhoud samenvatten
- Belangrijke feiten en details extraheren
- Essentiële contextelementen behouden
- Het tokengebruik optimaliseren

Deze benadering kan bijzonder waardevol zijn om lange gesprekken binnen contextvensters te houden of grote documenten efficiënt te verwerken. Sommige professionals gebruiken gespecialiseerde modellen specifiek voor het comprimeren van context en het samenvatten van de gespreksgeschiedenis.


## Verkennende aandachtspunten voor contextengineering

Bij het verkennen van het opkomende vakgebied contextengineering zijn er verschillende aandachtspunten om in gedachten te houden bij het werken met MCP-implementaties. Dit zijn geen voorschrijvende best practices, maar gebieden voor verder onderzoek die in specifieke gebruikssituaties verbeteringen kunnen opleveren.

### Bepaal je contextdoelen

Voordat je complexe oplossingen voor contextbeheer implementeert, moet je duidelijk formuleren wat je wilt bereiken:
- Welke specifieke informatie heeft het model nodig om succesvol te zijn?
- Welke informatie is essentieel en welke is aanvullend?
- Wat zijn je prestatiebeperkingen (latentie, tokenlimieten, kosten)?

### Verken gelaagde contextbenaderingen

Sommige professionals boeken succes met context die in conceptuele lagen is ingedeeld:
- **Kernlaag**: Essentiële informatie die het model altijd nodig heeft
- **Situationele laag**: Context die specifiek is voor de huidige interactie
- **Ondersteunende laag**: Aanvullende informatie die nuttig kan zijn
- **Terugvalllaag**: Informatie die alleen wordt geraadpleegd wanneer dat nodig is

### Onderzoek ophaalstrategieën

De effectiviteit van je context hangt vaak af van de manier waarop je informatie ophaalt:
Een embedding is een numerieke weergave die wordt gebruikt om semantische gelijkenis te vergelijken.

- Semantisch zoeken en embeddings om conceptueel relevante informatie te vinden
- Zoeken op trefwoorden voor specifieke feitelijke details
- Hybride benaderingen die verschillende ophaalmethoden combineren
- Filteren op metadata om het bereik te beperken op basis van categorieën, datums of bronnen

### Experimenteer met contextcoherentie

De structuur en opbouw van je context kunnen het begrip van het model beïnvloeden:
- Gerelateerde informatie bij elkaar groeperen
- Een consistente opmaak en ordening gebruiken
- Waar passend een logische of chronologische volgorde aanhouden
- Tegenstrijdige informatie vermijden

### Weeg de voor- en nadelen van architecturen met meerdere agents af

Hoewel architecturen met meerdere agents populair zijn in veel AI-frameworks, brengen ze aanzienlijke uitdagingen voor contextbeheer met zich mee:
- Contextversnippering kan leiden tot inconsistente beslissingen tussen agents
- Parallelle verwerking kan conflicten veroorzaken die moeilijk op te lossen zijn
- De communicatieoverhead tussen agents kan de prestatiewinst tenietdoen
- Complex statusbeheer is nodig om de samenhang te behouden

In veel gevallen kan één agent met uitgebreid contextbeheer betrouwbaardere resultaten opleveren dan meerdere gespecialiseerde agents met versnipperde context.

### Ontwikkel evaluatiemethoden

Denk na over hoe je succes gaat meten om contextengineering in de loop van de tijd te verbeteren:
- A/B-testen van verschillende contextstructuren
- Tokengebruik en reactietijden monitoren
- Gebruikerstevredenheid en taakvoltooiingspercentages volgen
- Analyseren wanneer en waarom contextstrategieën mislukken

Deze aandachtspunten zijn actieve onderzoeksgebieden binnen contextengineering. Naarmate het vakgebied volwassener wordt, zullen waarschijnlijk duidelijkere patronen en werkwijzen ontstaan.

## De effectiviteit van context meten: een raamwerk in ontwikkeling

Nu contextengineering als concept opkomt, onderzoeken professionals hoe we de effectiviteit ervan kunnen meten. Er bestaat nog geen vastgesteld raamwerk, maar er worden verschillende meetwaarden overwogen die toekomstig werk kunnen sturen.

### Mogelijke meetdimensies


#### 1. Aandachtspunten voor invoerefficiëntie

- **Verhouding tussen context en antwoord**: Hoeveel context is er nodig in verhouding tot de omvang van het antwoord?
- **Tokenbenutting**: Welk percentage van de verstrekte contexttokens lijkt van invloed te zijn op het antwoord?
- **Contextreductie**: Hoe effectief kunnen we ruwe informatie comprimeren?

#### 2. Prestatieoverwegingen

- **Invloed op latentie**: Welke invloed heeft contextbeheer op de responstijd?
- **Tokenefficiëntie**: Optimaliseren we het tokengebruik effectief?
- **Precisie van informatieopvraging**: Hoe relevant is de opgehaalde informatie?
- **Brongebruik**: Welke rekenbronnen zijn vereist?

#### 3. Kwaliteitsoverwegingen

- **Relevantie van antwoorden**: In hoeverre beantwoordt het antwoord de vraag?
- **Feitelijke nauwkeurigheid**: Verbetert contextbeheer de feitelijke juistheid?
- **Consistentie**: Zijn antwoorden consistent bij vergelijkbare vragen?
- **Hallucinatiepercentage**: Vermindert betere context het aantal hallucinaties van het model?

#### 4. Overwegingen voor de gebruikerservaring

- **Aantal vervolgvragen**: Hoe vaak hebben gebruikers verduidelijking nodig?
- **Taakvoltooiing**: Slagen gebruikers erin hun doelen te bereiken?
- **Tevredenheidsindicatoren**: Hoe beoordelen gebruikers hun ervaring?

### Verkennende meetmethoden

Houd bij experimenten met context-engineering in MCP-implementaties rekening met de volgende verkennende methoden:

1. **Vergelijkingen met een nulmeting**: Stel een nulmeting vast met eenvoudige contextmethoden voordat je geavanceerdere methoden test

2. **Stapsgewijze wijzigingen**: Wijzig telkens één aspect van contextbeheer om de effecten ervan te isoleren

3. **Gebruikersgerichte evaluatie**: Combineer kwantitatieve meetgegevens met kwalitatieve feedback van gebruikers

4. **Analyse van mislukte gevallen**: Bestudeer gevallen waarin contextstrategieën tekortschieten om mogelijke verbeteringen te vinden

5. **Meerdimensionale beoordeling**: Houd rekening met de afwegingen tussen efficiëntie, kwaliteit en gebruikerservaring

Deze experimentele, veelzijdige meetaanpak sluit aan bij het opkomende karakter van context-engineering.

## Afsluitende gedachten

Context-engineering is een opkomend onderzoeksgebied dat mogelijk essentieel blijkt voor effectieve MCP-toepassingen. Door zorgvuldig na te denken over hoe informatie door je systeem stroomt, kun je mogelijk AI-ervaringen creëren die efficiënter en nauwkeuriger zijn en meer waarde bieden aan gebruikers.

De technieken en benaderingen in deze module zijn vroege ideeën op dit gebied, geen gevestigde werkwijzen. Context-engineering kan zich ontwikkelen tot een duidelijker afgebakende discipline naarmate AI-mogelijkheden zich ontwikkelen en ons inzicht toeneemt. Voorlopig lijkt experimenteren in combinatie met zorgvuldige metingen de meest productieve aanpak.

## Mogelijke toekomstige ontwikkelingen

Het vakgebied context-engineering staat nog in de kinderschoenen, maar er tekenen zich al enkele veelbelovende ontwikkelingen af:

- Principes van context-engineering kunnen grote invloed hebben op de prestaties, efficiëntie, gebruikerservaring en betrouwbaarheid van modellen
- Eenbenaderingsmethoden met uitgebreid contextbeheer kunnen voor veel gebruikssituaties beter presteren dan multi-agentarchitecturen
- Gespecialiseerde modellen voor contextcompressie kunnen standaardonderdelen van AI-pijplijnen worden
- De spanning tussen volledige context en tokenlimieten zal waarschijnlijk innovatie in de verwerking van context stimuleren
- Naarmate modellen beter worden in efficiënte, mensachtige communicatie, kan echte samenwerking tussen meerdere agents haalbaarder worden
- MCP-implementaties kunnen zich ontwikkelen en contextbeheerpatronen standaardiseren die voortkomen uit huidige experimenten

Het volgende diagram toont een cyclus: verkenning leidt tot opkomende
patronen, validatie leidt tot gevestigde werkwijzen, toepassing leidt tot nieuwe uitdagingen,
en innovatie leidt weer tot verkenning.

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

## Bronnen

### Officiële MCP-bronnen
- [Website van Model Context Protocol](https://modelcontextprotocol.io/)
- [Specificatie van Model Context Protocol](https://github.com/modelcontextprotocol/modelcontextprotocol)
- [MCP-documentatie](https://modelcontextprotocol.io/docs)
- [MCP C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [MCP TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)
- [MCP Inspector](https://github.com/modelcontextprotocol/inspector) - Visuele testtool voor MCP-servers

### Artikelen over context-engineering
- [Bouw geen multi-agents: principes van context-engineering](https://cognition.ai/blog/dont-build-multi-agents) - Inzichten van Walden Yan over principes van context-engineering
- [Een praktische gids voor het bouwen van agents](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) - De gids van OpenAI voor effectief agentontwerp
- [Effectieve agents bouwen](https://www.anthropic.com/engineering/building-effective-agents) - De aanpak van Anthropic voor agentontwikkeling

### Verwant onderzoek
- [Dynamische retrieval-augmentatie voor grote taalmodellen](https://arxiv.org/abs/2310.01487) - Onderzoek naar dynamische retrievalmethoden
- [Verdwaald in het midden: hoe taalmodellen lange contexten gebruiken](https://arxiv.org/abs/2307.03172) - Belangrijk onderzoek naar patronen in contextverwerking
- [Hiërarchische tekstgeconditioneerde beeldgeneratie met CLIP-latenten](https://arxiv.org/abs/2204.06125) - Het DALL-E 2-artikel met inzichten over contextstructurering
- [De rol van context in architecturen voor grote taalmodellen onderzoeken](https://aclanthology.org/2023.findings-emnlp.124/) - Recent onderzoek naar contextverwerking
- [Samenwerking tussen meerdere agents: een overzicht](https://arxiv.org/abs/2304.03442) - Onderzoek naar multi-agentsystemen en hun uitdagingen

### Aanvullende bronnen
- [Gespreksgeschiedenis en contextvensters beheren](https://learn.microsoft.com/azure/foundry/openai/how-to/chatgpt)
- [GraphRAG: dynamische selectie van gemeenschappen](https://www.microsoft.com/en-us/research/blog/graphrag-improving-global-search-via-dynamic-community-selection/)
- [Documentatie van Semantic Kernel](https://github.com/microsoft/semantic-kernel)
- [Microsoft Foundry Toolkit voor Visual Studio Code](https://github.com/microsoft/foundry-dev-tools)

## Wat nu? 

**Vorige:** [Integratie van Foundry-agent](../mcp-foundry-agent-integration/README.md) ·
**Volgende:** [Aangepast MCP-transport](../mcp-transport/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->