# Ingegneria del contesto nell’ecosistema MCP

Questa lezione fa riferimento alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gli esempi eseguibili sul contesto usano Python **3.13.17** e l’SDK ufficiale
`mcp` SDK **2.3.0**, fissato in [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Fase 5 · Avanzato · Durata stimata: 60–120 minuti**, esclusi configurazione, download
e provisioning cloud. Completa [il Modulo 09](../../09-CaseStudy/README.md)
e la [lezione sul contesto esplicito](../mcp-root-contexts/README.md).
La tokenizzazione suddivide il testo in unità elaborate da un modello; i token non sempre
corrispondono uno a uno alle parole.

MCP non memorizza implicitamente una conversazione né inizializza una sessione di protocollo.
Passa il contesto selezionato negli argomenti degli strumenti o negli URI delle risorse e usa handle autorizzati,
generati dal server, per lo stato applicativo tra chiamate. La
[lezione sul contesto esplicito](../mcp-root-contexts/README.md) mostra alternative
a Roots, ormai deprecato. I log operativi vanno inviati a stderr o
a OpenTelemetry, non alla funzionalità Logging del protocollo, ormai deprecata.

## Panoramica

L’ingegneria del contesto è un concetto emergente nel campo dell’IA che studia come le informazioni vengono strutturate, fornite e gestite durante le interazioni tra client e servizi di IA. Con l’evolversi dell’ecosistema (MCP) diventa sempre più importante capire come gestire efficacemente il contesto. Questo modulo introduce il concetto di ingegneria del contesto ed esplora le sue potenziali applicazioni nelle implementazioni MCP.

## Obiettivi di apprendimento

Al termine di questo modulo, sarai in grado di:

- Comprendere il concetto emergente di ingegneria del contesto e il suo potenziale ruolo nelle applicazioni MCP
- Individuare le principali sfide nella gestione del contesto affrontate dalla progettazione del protocollo MCP
- Esplorare tecniche per migliorare le prestazioni dei modelli mediante una gestione più efficace del contesto
- Valutare approcci per misurare e valutare l’efficacia del contesto
- Applicare questi concetti emergenti per migliorare le esperienze di IA tramite il framework MCP

## Introduzione all’ingegneria del contesto

L’ingegneria del contesto è un concetto emergente che si concentra sulla progettazione e gestione intenzionale del flusso di informazioni tra utenti, applicazioni e modelli di IA. A differenza di ambiti consolidati come l’ingegneria dei prompt, l’ingegneria del contesto è ancora in fase di definizione da parte dei professionisti, impegnati ad affrontare le sfide specifiche che comporta fornire ai modelli di IA le informazioni giuste al momento giusto.

Con l’evoluzione dei modelli linguistici di grandi dimensioni (LLM) l’importanza del contesto è diventata sempre più evidente. La qualità, la pertinenza e la struttura del contesto fornito influiscono direttamente sui risultati del modello. L’ingegneria del contesto studia questa relazione e mira a sviluppare principi per una gestione efficace del contesto.

> «Nel 2025, i modelli disponibili sono estremamente intelligenti. Ma neppure l’essere umano più intelligente riuscirebbe a svolgere bene il proprio lavoro senza il contesto di ciò che gli viene chiesto di fare... L’“ingegneria del contesto” è il livello successivo dell’ingegneria dei prompt. Consiste nel farlo automaticamente in un sistema dinamico.» — Walden Yan, Cognition AI

L’ingegneria del contesto può comprendere:

1. **Selezione del contesto**: Determinare quali informazioni sono pertinenti per una determinata attività
2. **Strutturazione del contesto**: Organizzare le informazioni per massimizzare la comprensione del modello
3. **Distribuzione del contesto**: Ottimizzare come e quando inviare le informazioni ai modelli
4. **Manutenzione del contesto**: Gestire lo stato e l’evoluzione del contesto nel tempo
5. **Valutazione del contesto**: Misurare e migliorare l’efficacia del contesto

Questi ambiti sono particolarmente rilevanti per l’ecosistema MCP, che offre alle applicazioni un metodo standardizzato per fornire contesto agli LLM.


## La prospettiva del percorso del contesto

Un modo per visualizzare l’ingegneria del contesto è ripercorrere il tragitto delle informazioni all’interno di un sistema MCP:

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

### Fasi principali del percorso del contesto:

1. **Input dell’utente**: Informazioni grezze fornite dall’utente (testo, immagini, documenti)
2. **Assemblaggio del contesto**: Combinazione dell’input dell’utente con il contesto di sistema, la cronologia della conversazione e altre informazioni recuperate
3. **Elaborazione del modello**: Il modello di IA elabora il contesto assemblato
4. **Generazione della risposta**: Il modello produce risultati sulla base del contesto fornito
5. **Gestione dello stato**: Il sistema aggiorna il proprio stato interno sulla base dell’interazione

Questa prospettiva mette in evidenza la natura dinamica del contesto nei sistemi di IA e solleva interrogativi importanti su come gestire al meglio le informazioni in ciascuna fase.

## Principi emergenti nell’ingegneria del contesto

Mentre il campo dell’ingegneria del contesto prende forma, i professionisti iniziano a delineare alcuni principi. Questi possono contribuire a orientare le scelte di implementazione MCP:

### Principio 1: condividere un contesto pertinente e autorizzato

Mantieni coerenti le evidenze necessarie per una decisione tra i componenti
autorizzati a prenderla. Non condividere intere cronologie, credenziali
o documenti privati solo per evitare frammentazioni. Seleziona le evidenze pertinenti,
conservane la provenienza e applica le autorizzazioni di ciascun destinatario.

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

Nelle applicazioni MCP, passa pacchetti di evidenze espliciti tra
confini autorizzati. La coerenza non prevale sul principio del privilegio minimo.

### Principio 2: riconoscere che le azioni comportano decisioni implicite

Ogni azione intrapresa da un modello racchiude decisioni implicite su come interpretare il contesto. Quando più componenti operano su contesti diversi, queste decisioni implicite possono entrare in conflitto e produrre risultati incoerenti.

Questo principio ha importanti implicazioni per le applicazioni MCP:
- Per le attività complesse, preferisci un’elaborazione lineare all’esecuzione parallela con contesto frammentato
- Fornisci a ogni punto decisionale le informazioni pertinenti che è autorizzato a leggere
- Conserva le decisioni precedenti e gli identificatori delle fonti senza inoltrare segreti

### Principio 3: bilanciare la profondità del contesto con i limiti della finestra

Quando le conversazioni e i processi si allungano, le finestre di contesto finiscono per traboccare. L’ingegneria efficace del contesto esplora metodi per gestire la tensione tra un contesto completo e i limiti tecnici.

Tra i possibili approcci in fase di esplorazione figurano:
- Compressione del contesto che preservi le informazioni essenziali riducendo al contempo l’uso di token
- Caricamento progressivo del contesto in base alla pertinenza per le esigenze correnti
- Riepilogo delle interazioni precedenti preservando le decisioni e i fatti principali

## Sfide del contesto e progettazione del protocollo MCP

Il Model Context Protocol (MCP) è stato progettato tenendo conto delle sfide specifiche della gestione del contesto. Comprenderle aiuta a spiegare gli aspetti chiave della progettazione del protocollo MCP:


### Sfida 1: limiti della finestra di contesto
La maggior parte dei modelli di IA ha finestre di contesto di dimensioni fisse, che limitano la quantità di informazioni elaborabili in una volta.

**Risposta progettuale di MCP:** 
- Il protocollo supporta un contesto strutturato basato su risorse, a cui si può fare riferimento in modo efficiente
- Le risorse possono essere paginate e caricate progressivamente

### Sfida 2: determinazione della pertinenza
È difficile determinare quali informazioni siano più pertinenti da includere nel contesto.

**Risposta progettuale di MCP:**
- Gli strumenti flessibili consentono di recuperare dinamicamente le informazioni in base alle necessità
- I prompt strutturati consentono di organizzare il contesto in modo coerente

### Sfida 3: persistenza del contesto
La gestione dello stato tra le interazioni richiede un tracciamento accurato del contesto.

**Risposta progettuale di MCP:**
- Nessuna sessione di protocollo o cronologia della conversazione implicita
- Stato applicativo esplicito passato come argomenti o handle autorizzati
- Nuova autorizzazione, scadenza e revoca quando si risolve un handle memorizzato

### Sfida 4: contesto multimodale
Tipi diversi di dati (testo, immagini, dati strutturati) richiedono modalità di gestione diverse.

**Risposta progettuale di MCP:**
- La progettazione del protocollo supporta diversi tipi di contenuto
- Rappresentazione standardizzata delle informazioni multimodali

### Sfida 5: sicurezza e privacy
Il contesto contiene spesso informazioni sensibili da proteggere.

**Risposta progettuale di MCP:**
- Confini chiari tra le responsabilità del client e del server
- Opzioni di elaborazione locale per ridurre al minimo l’esposizione dei dati

Comprendere queste sfide e il modo in cui MCP le affronta fornisce le basi per esplorare tecniche più avanzate di ingegneria del contesto.

## Approcci emergenti all’ingegneria del contesto

Con lo sviluppo dell’ingegneria del contesto, stanno emergendo diversi approcci promettenti. Rappresentano il pensiero attuale, non buone pratiche consolidate, e probabilmente evolveranno man mano che acquisiremo più esperienza con le implementazioni MCP.

### 1. Elaborazione lineare a thread singolo

A differenza delle architetture multi-agente che distribuiscono il contesto, alcuni professionisti stanno riscontrando risultati più coerenti con l’elaborazione lineare a thread singolo. Ciò è in linea con il principio di mantenere un contesto unificato.
Il diagramma seguente mostra un’attività che attraversa tre fasi di elaborazione
sequenziali prima di produrre un risultato.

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

L’elaborazione lineare consente a ogni fase di ricevere i risultati della fase precedente. Che sia
più affidabile o efficiente dell’elaborazione parallela dipende dall’attività;
confronta i due approcci usando lo stesso insieme di valutazione.

### 2. Suddivisione e assegnazione delle priorità al contesto

Suddividere i contesti ampi in parti gestibili e dare la priorità alle informazioni più importanti.

Inizia dal [server di contesto](../../../../05-AdvancedTopics/samples/advanced_server.py) eseguibile
[e dal](../../../../05-AdvancedTopics/samples/advanced_client.py)client
. Il server espone un catalogo consentito e un modello di risorsa per i documenti; il client seleziona un documento e
passa un handle esplicito tra le chiamate agli strumenti. I dati di esempio non implementano la suddivisione in blocchi, il ranking o la generazione.

Per un corpus più ampio, autorizza i documenti prima del ranking, suddividili in
blocchi di dimensioni limitate, assegnagli un ranking in base alla query e conserva gli identificatori delle fonti quando
assembli il contesto selezionato. Misura il richiamo e l’uso di token usando un
insieme di valutazione fisso. Questa è logica applicativa di recupero, non una
funzionalità MCP. Condividi solo il contesto pertinente e autorizzato, non tutti i
documenti disponibili.

Da `05-AdvancedTopics`, esegui l’esempio:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

I dati di esempio usano documenti pubblici locali; non interrogano un indice di recupero
attivo né valutano i risultati del modello. Per valutarli separatamente, configura i
provider e confronta i risultati con un set di dati di valutazione.

Controlla che nell’output compaiano le voci del catalogo `security` e `weather`, seguite
dal documento meteorologico selezionato e da un breve testo per principianti. L’handle del contesto
fa riferimento allo stato conservato dal server; non è una credenziale né una sessione di protocollo.
Se il client non riesce a importare `mcp`, attiva l’ambiente dalla
[configurazione del modulo](../README.md#run-and-validate) e rieseguilo.

Prova questa verifica: se la domanda riguarda il meteo, quale dato di esempio dovresti
selezionare e dovresti inviare l’intero catalogo come contesto privato? Seleziona
`weather` e invia solo informazioni pertinenti e autorizzate. Il catalogo è
sintetico; selezionarlo non dimostra la qualità di un sistema di recupero attivo.

### 3. Caricamento progressivo del contesto

Caricare il contesto progressivamente secondo necessità, anziché tutto in una volta.
Nel diagramma seguente, un’applicazione invia una richiesta iniziale, il server
interroga il modello usando un contesto minimo e, se necessario, aggiunge contesto prima di
restituire una risposta finale all’utente.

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

Il caricamento progressivo del contesto parte da un contesto minimo e lo amplia solo quando necessario. Ciò può ridurre sensibilmente l’uso di token per le query semplici, mantenendo la capacità di gestire domande complesse.

### 4. Compressione e riepilogo del contesto

Ridurre le dimensioni del contesto preservando le informazioni essenziali.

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

La compressione del contesto si concentra su:
- Rimozione delle informazioni ridondanti
- Riepilogo dei contenuti prolissi
- Estrazione di fatti e dettagli importanti
- Conservazione degli elementi essenziali del contesto
- Ottimizzazione dell’efficienza nell’uso dei token

Questo approccio può essere particolarmente utile per mantenere conversazioni lunghe entro i limiti delle finestre di contesto o per elaborare con efficienza documenti di grandi dimensioni. Alcuni professionisti usano modelli specializzati proprio per comprimere il contesto e riassumere la cronologia delle conversazioni.


## Considerazioni esplorative sull’ingegneria del contesto

Mentre esploriamo il campo emergente dell’ingegneria del contesto, è utile tenere presenti alcune considerazioni quando si lavora con implementazioni MCP. Non si tratta di buone pratiche prescrittive, ma di ambiti di esplorazione che possono portare a miglioramenti nel tuo caso d’uso specifico.

### Considera i tuoi obiettivi per il contesto

Prima di implementare soluzioni complesse per la gestione del contesto, definisci chiaramente cosa vuoi ottenere:
- Di quali informazioni specifiche ha bisogno il modello per riuscire?
- Quali informazioni sono essenziali e quali supplementari?
- Quali sono i tuoi vincoli di prestazioni (latenza, limiti di token, costi)?

### Esplora approcci a livelli per il contesto

Alcuni professionisti stanno ottenendo buoni risultati organizzando il contesto in livelli concettuali:
- **Livello fondamentale**: Informazioni essenziali di cui il modello ha sempre bisogno
- **Livello situazionale**: Contesto specifico dell’interazione corrente
- **Livello di supporto**: Informazioni aggiuntive che possono essere utili
- **Livello di riserva**: Informazioni a cui si accede solo quando necessario

### Esamina le strategie di recupero

L’efficacia del contesto dipende spesso dal modo in cui recuperi le informazioni:
Un embedding è una rappresentazione numerica usata per confrontare la somiglianza semantica.

- Ricerca semantica ed embedding per trovare informazioni concettualmente pertinenti
- Ricerca basata su parole chiave per dettagli fattuali specifici
- Approcci ibridi che combinano più metodi di recupero
- Filtraggio dei metadati per restringere l’ambito in base a categorie, date o fonti

### Sperimenta la coerenza del contesto

La struttura e il flusso del contesto possono influire sulla comprensione del modello:
- Raggruppare le informazioni correlate
- Usare formattazione e organizzazione coerenti
- Mantenere, quando opportuno, un ordine logico o cronologico
- Evitare informazioni contraddittorie

### Valuta i compromessi delle architetture multi-agente

Sebbene le architetture multi-agente siano diffuse in molti framework di IA, comportano notevoli difficoltà nella gestione del contesto:
- La frammentazione del contesto può portare a decisioni incoerenti tra gli agenti
- L’elaborazione parallela può introdurre conflitti difficili da conciliare
- Il costo di comunicazione tra gli agenti può annullare i vantaggi prestazionali
- È necessaria una gestione complessa dello stato per mantenere la coerenza

In molti casi, un approccio con un singolo agente e una gestione completa del contesto può produrre risultati più affidabili rispetto a più agenti specializzati con contesti frammentati.

### Sviluppa metodi di valutazione

Per migliorare nel tempo l’ingegneria del contesto, considera come misurare il successo:
- Test/A/B per confrontare diverse strutture del contesto
- Monitoraggio dell’uso dei token e dei tempi di risposta
- Monitoraggio della soddisfazione degli utenti e dei tassi di completamento delle attività
- Analisi di quando e perché le strategie di contesto falliscono

Queste considerazioni rappresentano aree di ricerca attive nel campo dell’ingegneria del contesto. Con la maturazione del settore, probabilmente emergeranno schemi e pratiche più definiti.

## Misurare l’efficacia del contesto: un framework in evoluzione

Con l’emergere dell’ingegneria del contesto come concetto, i professionisti iniziano a esplorare come misurarne l’efficacia. Non esiste ancora un framework consolidato, ma si stanno valutando varie metriche che potrebbero orientare il lavoro futuro.

### Possibili dimensioni di misurazione


#### 1. Considerazioni sull’efficienza dell’input

- **Rapporto contesto-risposta**: Quanto contesto serve rispetto alle dimensioni della risposta?
- **Utilizzo dei token**: Quale percentuale dei token di contesto forniti sembra influire sulla risposta?
- **Riduzione del contesto**: Con quale efficacia possiamo comprimere le informazioni grezze?

#### 2. Considerazioni sulle prestazioni

- **Impatto sulla latenza**: In che modo la gestione del contesto influisce sul tempo di risposta?
- **Ottimizzazione dei token**: Stiamo ottimizzando efficacemente l'utilizzo dei token?
- **Precisione del recupero**: Quanto sono pertinenti le informazioni recuperate?
- **Utilizzo delle risorse**: Quali risorse di calcolo sono necessarie?

#### 3. Considerazioni sulla qualità

- **Pertinenza della risposta**: In che misura la risposta soddisfa la richiesta?
- **Accuratezza fattuale**: La gestione del contesto migliora la correttezza fattuale?
- **Coerenza**: Le risposte sono coerenti tra richieste simili?
- **Tasso di allucinazioni**: Un contesto migliore riduce le allucinazioni del modello?

#### 4. Considerazioni sull'esperienza utente

- **Tasso di richieste di chiarimento**: Con quale frequenza gli utenti hanno bisogno di chiarimenti?
- **Completamento delle attività**: Gli utenti riescono a raggiungere i propri obiettivi?
- **Indicatori di soddisfazione**: Come valutano gli utenti la propria esperienza?

### Approcci esplorativi alla misurazione

Quando sperimenti l'ingegneria del contesto nelle implementazioni MCP, prendi in considerazione questi approcci esplorativi:

1. **Confronti con una baseline**: Definisci una baseline con approcci semplici al contesto prima di testare metodi più sofisticati

2. **Modifiche incrementali**: Modifica un aspetto della gestione del contesto alla volta per isolarne gli effetti

3. **Valutazione incentrata sull'utente**: Combina metriche quantitative e feedback qualitativo degli utenti

4. **Analisi degli errori**: Esamina i casi in cui le strategie di contesto falliscono per individuare possibili miglioramenti

5. **Valutazione multidimensionale**: Considera i compromessi tra efficienza, qualità ed esperienza utente

Questo approccio sperimentale e sfaccettato alla misurazione è in linea con la natura emergente dell'ingegneria del contesto.

## Considerazioni finali

L'ingegneria del contesto è un ambito di esplorazione emergente che potrebbe rivelarsi fondamentale per applicazioni MCP efficaci. Valutando attentamente il flusso delle informazioni nel sistema, è possibile creare esperienze di IA più efficienti, accurate e utili per gli utenti.

Le tecniche e gli approcci presentati in questo modulo rappresentano riflessioni iniziali sull'argomento, non pratiche consolidate. L'ingegneria del contesto potrebbe evolversi in una disciplina più definita con il progresso delle capacità dell'IA e l'approfondirsi delle nostre conoscenze. Per ora, la sperimentazione accompagnata da misurazioni accurate sembra essere l'approccio più produttivo.

## Possibili sviluppi futuri

Il campo dell'ingegneria del contesto è ancora agli inizi, ma stanno emergendo diverse direzioni promettenti:

- I principi dell'ingegneria del contesto potrebbero influire significativamente sulle prestazioni dei modelli, sull'efficienza, sull'esperienza utente e sull'affidabilità
- Per molti casi d'uso, gli approcci a thread singolo con una gestione completa del contesto potrebbero superare le architetture multi-agente
- I modelli specializzati per la compressione del contesto potrebbero diventare componenti standard delle pipeline di IA
- La tensione tra completezza del contesto e limiti dei token probabilmente stimolerà l'innovazione nella gestione del contesto
- Man mano che i modelli diventeranno più capaci di comunicare in modo efficiente e simile agli esseri umani, la vera collaborazione multi-agente potrebbe diventare più praticabile
- Le implementazioni MCP potrebbero evolversi per standardizzare i modelli di gestione del contesto che emergeranno dalla sperimentazione attuale

Il diagramma seguente illustra un ciclo: l'esplorazione porta a modelli
emergenti, la convalida a pratiche consolidate, l'applicazione a nuove sfide
e l'innovazione di nuovo all'esplorazione.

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

## Risorse

### Risorse ufficiali MCP
- [Sito web del Model Context Protocol](https://modelcontextprotocol.io/)
- [Specifica del Model Context Protocol](https://github.com/modelcontextprotocol/modelcontextprotocol)
- [Documentazione MCP](https://modelcontextprotocol.io/docs)
- [MCP C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [SDK MCP per Python](https://github.com/modelcontextprotocol/python-sdk)
- [SDK MCP per TypeScript](https://github.com/modelcontextprotocol/typescript-sdk)
- [MCP Inspector](https://github.com/modelcontextprotocol/inspector) - Strumento di test visivo per server MCP

### Articoli sull'ingegneria del contesto
- [Non creare sistemi multi-agente: principi di ingegneria del contesto](https://cognition.ai/blog/dont-build-multi-agents) - Le riflessioni di Walden Yan sui principi dell'ingegneria del contesto
- [Guida pratica alla creazione di agenti](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) - La guida di OpenAI alla progettazione efficace degli agenti
- [Creare agenti efficaci](https://www.anthropic.com/engineering/building-effective-agents) - L'approccio di Anthropic allo sviluppo degli agenti

### Ricerche correlate
- [Aumento dinamico del recupero per i modelli linguistici di grandi dimensioni](https://arxiv.org/abs/2310.01487) - Ricerca sugli approcci di recupero dinamico
- [Persi nel mezzo: come i modelli linguistici utilizzano contesti lunghi](https://arxiv.org/abs/2307.03172) - Ricerche importanti sui modelli di elaborazione del contesto
- [Generazione gerarchica di immagini condizionata dal testo con latenti CLIP](https://arxiv.org/abs/2204.06125) - Articolo su DALL-E 2 con approfondimenti sulla strutturazione del contesto
- [Esplorare il ruolo del contesto nelle architetture dei modelli linguistici di grandi dimensioni](https://aclanthology.org/2023.findings-emnlp.124/) - Ricerche recenti sulla gestione del contesto
- [Collaborazione multi-agente: una rassegna](https://arxiv.org/abs/2304.03442) - Ricerca sui sistemi multi-agente e sulle loro sfide

### Risorse aggiuntive
- [Gestire la cronologia delle conversazioni e le finestre di contesto](https://learn.microsoft.com/azure/foundry/openai/how-to/chatgpt)
- [GraphRAG: selezione dinamica delle comunità](https://www.microsoft.com/en-us/research/blog/graphrag-improving-global-search-via-dynamic-community-selection/)
- [Documentazione di Semantic Kernel](https://github.com/microsoft/semantic-kernel)
- [Toolkit Microsoft Foundry per Visual Studio Code](https://github.com/microsoft/foundry-dev-tools)

## Quali sono i prossimi passi 

**Precedente:** [Integrazione degli agenti Foundry](../mcp-foundry-agent-integration/README.md) ·
**Successivo:** [Trasporto personalizzato MCP](../mcp-transport/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->