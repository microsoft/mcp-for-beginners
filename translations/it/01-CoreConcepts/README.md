# Concetti fondamentali di MCP: host, client e server

**Precedente:** [Introduzione a MCP](../00-Introduction/README.md) ·
**Successivo:** [La revisione del 2026-07-28](./mcp-2026-07-28.md)

Questa lezione fa riferimento alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![Concetti fondamentali di MCP](../../../translated_images/it/02.8203e26c6fb5a797.webp)](https://youtu.be/earDzWGtE84)

Seleziona l’immagine qui sopra per guardare il video facoltativo della lezione. Potrebbe mostrare una
revisione precedente del protocollo; usa questa lezione per il modello di richiesta attuale.

Il [Model Context Protocol (MCP)](https://github.com/modelcontextprotocol)
fornisce un modo standard per consentire alle applicazioni di connettersi a strumenti e
dati esterni. Un modello linguistico di grandi dimensioni (LLM) può suggerire l’uso di uno strumento, ma è l’
applicazione a decidere se inviare la richiesta e quali dati condividere.

**Prerequisiti:** Leggi l’ [introduzione](../00-Introduction/README.md). Non è richiesto alcun
ambiente di programmazione, account o esperienza precedente con MCP per svolgere l’
esercizio concettuale.

**Tempo stimato:** 20–40 minuti, esclusi configurazione e download. Leggi l’
architettura, le primitive del server, il flusso di informazioni e i punti chiave, quindi
completa l’esercizio. I dettagli del protocollo e il codice specifico per linguaggio sono
materiale di riferimento facoltativo; riprendili dopo la prima lezione sui server.

## Termini da conoscere

- **Protocollo:** insieme concordato di regole per lo scambio di messaggi.
- **Host:** l’applicazione che usi. Il suo **client** invia messaggi MCP a un
  **server**, programma che fornisce funzionalità.
- **Trasporto:** modalità di trasmissione dei messaggi. Standard input/output (stdio) collega
  processi locali; Streamable HTTP invia messaggi tramite HTTP.
- **JSON-RPC:** formato per richieste e risposte scritte in JSON. Uno
  **schema** descrive la struttura e i vincoli dei dati, come gli input degli strumenti.
- **Funzionalità:** funzione supportata. **Individuazione** consente a un client di scoprire cosa supporta un
  server; un **URI** è un identificatore di una risorsa.
- **Richiesta con più round trip (MRTR):** richiesta per la quale il server restituisce un risultato che richiede
  input e il client può riprovare fornendo l’input richiesto.

## Obiettivi didattici

Al termine di questa lezione, sarai in grado di:

- Comprendere l’architettura client-server di MCP.
- Individuare i ruoli e le responsabilità di host, client e server.
- Analizzare le funzionalità fondamentali che rendono MCP un livello di integrazione flessibile.
- Apprendere il flusso delle informazioni nell’ecosistema MCP.
- Descrivere una richiesta sicura a uno strumento e verificare la comprensione con un esempio.

## Architettura MCP: approfondimento

L’ecosistema MCP si basa su un modello client-server. Questa struttura modulare consente alle applicazioni di IA di interagire in modo efficiente con strumenti, database, API e risorse contestuali. Esaminiamo i componenti fondamentali di questa architettura.

Nel suo nucleo, MCP segue un’architettura client-server in cui un’applicazione host può connettersi a più server:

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

- **Host MCP**: Programmi come VSCode, Claude Desktop, IDE o strumenti di IA che vogliono accedere ai dati tramite MCP
- **Client MCP**: Componenti del protocollo che mantengono una relazione logica
  con un server; le `2026-07-28` richieste MCP non dipendono da una
  connessione o sessione persistente
- **Server MCP**: Programmi leggeri che espongono ciascuno funzionalità specifiche tramite il Model Context Protocol standardizzato
- **Fonti di dati locali**: File, database e servizi del computer a cui i server MCP possono accedere in modo sicuro
- **Servizi remoti**: Sistemi esterni disponibili tramite Internet a cui i server MCP possono connettersi attraverso API.

La specifica MCP è uno standard in evoluzione che usa la numerazione delle versioni basata sulla data
(formato AAAA-MM-GG). La versione stabile attuale del protocollo è la **2026-07-28**
(verificata il 3 dicembre 2026). Consulta la
[specifica del protocollo 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/).

> **Versione attuale:** MCP `2026-07-28` rende il protocollo stateless al
> livello di trasporto rimuovendo l’ `initialize` handshake e gli ID di
> sessione a livello di protocollo. Formalizza inoltre un framework per le estensioni e depreca
> Roots, Sampling e Logging a favore di modelli più recenti. Consulta
> [Novità di MCP: la specifica 2026-07-28](./mcp-2026-07-28.md)
> per una spiegazione e indicazioni sulla migrazione. Gli esempi di codice facoltativi qui sotto
> fanno riferimento alla versione `2026-07-28`; la lezione sulla versione descrive il confronto storico.

### 1. Host

Nel Model Context Protocol (MCP), **gli host** sono applicazioni di IA che fungono da interfaccia principale tramite cui gli utenti interagiscono con il protocollo. Gli host coordinano più server MCP tramite client dedicati, con una relazione logica client-server per ciascun server. Esempi di host:

- **Applicazioni di IA**: Claude Desktop, Visual Studio Code, Claude Code
- **Ambienti di sviluppo**: IDE ed editor di codice con integrazione MCP  
- **Applicazioni personalizzate**: Agenti e strumenti di IA sviluppati per scopi specifici

**Gli host** sono applicazioni che coordinano le interazioni con i modelli di IA. Si occupano di:

- **Orchestrare i modelli di IA**: Eseguire o interagire con LLM per generare risposte e coordinare i flussi di lavoro dell’IA
- **Gestire le relazioni con i client**: Creare e gestire un client MCP per ciascun
  server usato dall’host
- **Controllare l’interfaccia utente**: Gestire il flusso della conversazione, le interazioni con l’utente e la presentazione delle risposte  
- **Applicare le misure di sicurezza**: Controllare autorizzazioni, vincoli di sicurezza e autenticazione
- **Gestire il consenso dell’utente**: Gestire l’approvazione dell’utente per la condivisione dei dati e l’esecuzione degli strumenti

### 2. Client

**I client** sono componenti del protocollo creati da un host per specifici
server. Si tratta di una relazione logica uno a uno, non di un requisito di
connessione di rete persistente. In MCP `2026-07-28`ogni richiesta è
autonoma e può essere gestita da qualsiasi istanza del server.

**I client** sono componenti di connessione all’interno dell’applicazione host. Si occupano di:

- **Comunicazione tramite protocollo**: Inviare richieste JSON-RPC 2.0, come `tools/call`, `resources/read`e `prompts/get`; il messaggio dell’utente in chat non è di per sé una richiesta MCP
- **Individuazione delle funzionalità**: Usare `server/discover` per scoprire le versioni del protocollo, le funzionalità e le estensioni
  supportate dal server
- **Esecuzione degli strumenti**: Inviare chiamate agli strumenti autorizzate dall’host e restituirne i risultati all’host
- **Aggiornamenti in tempo reale**: Attivare le notifiche di modifica supportate `subscriptions/listen`
- **Elaborazione delle risposte**: Decodificare i risultati del protocollo; è l’host a decidere cosa viene inviato al modello e all’interfaccia utente

### 3. Server

**I server** sono programmi che forniscono contesto, strumenti e funzionalità ai client MCP. Possono essere eseguiti localmente (sulla stessa macchina dell’host) o in remoto (su piattaforme esterne), e sono responsabili della gestione delle richieste dei client e della fornitura di risposte strutturate. I server espongono funzionalità specifiche tramite il Model Context Protocol standardizzato.

**I server** sono servizi che forniscono contesto e funzionalità. Si occupano di:

- **Registrazione delle funzionalità**: Registrare ed esporre le primitive disponibili (risorse, prompt e strumenti) ai client
- **Elaborazione delle richieste**: Ricevere ed eseguire chiamate agli strumenti, richieste di risorse e richieste di prompt provenienti dai client
- **Fornitura del contesto**: Fornire informazioni contestuali e dati per migliorare le risposte del modello
- **Gestione dello stato**: Mantenere lo stato dell’applicazione tramite riferimenti espliciti passati
  nelle richieste quando necessario; MCP `2026-07-28` non prevede sessioni a livello di protocollo
- **Notifiche in tempo reale**: Inviare notifiche di modifica solo ai client che hanno attivato questa opzione tramite `subscriptions/listen`; l’avanzamento relativo a una richiesta resta nel flusso di risposta della richiesta originaria

Chiunque può sviluppare server per ampliare le capacità dei modelli con funzionalità specializzate; sono supportate sia l’esecuzione locale sia quella remota.

### 4. Primitive del server

I server del Model Context Protocol (MCP) forniscono tre **primitive fondamentali** che costituiscono gli elementi essenziali per interazioni articolate tra client, host e modelli linguistici. Queste primitive specificano i tipi di informazioni contestuali e le azioni disponibili tramite il protocollo.

I server MCP possono esporre qualsiasi combinazione delle tre primitive fondamentali seguenti:

#### Risorse

**Le risorse** sono fonti di dati che forniscono informazioni contestuali alle applicazioni di IA. Rappresentano contenuti statici o dinamici che possono migliorare la comprensione e il processo decisionale del modello:

- **Dati contestuali**: Informazioni strutturate e contesto destinati all’elaborazione da parte dei modelli di IA
- **Basi di conoscenza**: Archivi di documenti, articoli, manuali e documenti di ricerca
- **Fonti di dati locali**: File, database e informazioni del sistema locale  
- **Dati esterni**: Risposte API, servizi web e dati di sistemi remoti
- **Contenuti dinamici**: Dati in tempo reale che si aggiornano in base a condizioni esterne

Le risorse sono identificate da URI e supportano l’individuazione tramite `resources/list` e il recupero tramite `resources/read` metodi:

```text
file:///documents/project-spec.md
database://production/users/schema
api://weather/current
```

Questi URI sono identificatori a scopo illustrativo, non richieste di accesso a tali sistemi.
Le risorse parametrizzate vengono annunciate tramite `resources/templates/list`.
L’host sceglie quali contenuti delle risorse includere nel contesto del modello.

#### Prompt

**I prompt** sono modelli riutilizzabili che aiutano a strutturare le interazioni con i modelli linguistici. Forniscono schemi d’interazione standardizzati e flussi di lavoro predefiniti:

- **Interazioni basate su modelli**: Messaggi prestrutturati e spunti per avviare una conversazione
- **Modelli di flusso di lavoro**: Sequenze standardizzate per attività e interazioni comuni
- **Esempi few-shot**: Modelli basati su esempi per fornire istruzioni al modello
- **Istruzioni selezionate dall’host**: Modelli che l’host può includere nel contesto del modello; non consentono al server di sovrascrivere le istruzioni di sistema dell’host
- **Modelli dinamici**: Prompt parametrizzati che si adattano a contesti specifici

I prompt supportano la sostituzione delle variabili e possono essere individuati tramite `prompts/list` e recuperati con `prompts/get`:

```markdown
Generate a {{task_type}} for {{product}} targeting {{audience}} with the following requirements: {{requirements}}
```

Questo è testo di modello a scopo illustrativo, non un messaggio MCP sul wire né una sintassi di
interpolazione obbligatoria. La sostituzione degli argomenti è implementata dal server; in genere è l’utente a
scegliere un prompt tramite l’host.

#### Strumenti

**Gli strumenti** sono funzioni eseguibili che un modello può proporre di usare. L’host applica le verifiche delle policy e del consenso, quindi il suo client MCP invia la chiamata al server. Gli strumenti rappresentano i «verbi» dell’ecosistema MCP:

- **Funzioni eseguibili**: Operazioni discrete che i modelli possono invocare con parametri specifici
- **Integrazione con sistemi esterni**: Chiamate API, query di database, operazioni sui file e calcoli
- **Identità univoca**: Ogni strumento ha un nome, una descrizione e uno schema dei parametri distinti
- **I/O strutturato/I/O strutturato**: Gli strumenti accettano parametri convalidati e restituiscono risposte strutturate e tipizzate
- **Capacità operative**: Consentono ai modelli di eseguire azioni nel mondo reale e recuperare dati aggiornati

Gli strumenti sono definiti con JSON Schema per convalidare i parametri e vengono individuati tramite `tools/list` ed eseguiti tramite `tools/call`. Gli strumenti possono anche includere **icone** come metadati aggiuntivi per una migliore presentazione nell’interfaccia utente.

**Annotazioni degli strumenti**: Gli strumenti supportano annotazioni comportamentali (ad es. `readOnlyHint`, `destructiveHint`) che descrivono il comportamento previsto. Sono indicazioni non attendibili, non autorizzazioni né prove di sicurezza.

Questa definizione concettuale di uno strumento è un dato del protocollo, non una chiamata di registrazione dell’SDK:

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

Il server convalida gli argomenti e applica nella propria
implementazione i valori predefiniti per gli argomenti omessi; un’annotazione JSON Schema `default` non inserisce valori.
Quando adatti gli strumenti MCP a un provider di modelli, conserva lo
`inputSchema`schema completo, inclusi `$defs`riferimenti e parole chiave di composizione. Non
ricostruirlo usando soltanto `properties` e `required`. Se il provider non
supporta una funzionalità dello schema, segnala questa limitazione anziché eliminare
silenziosamente i vincoli. Mantieni la convalida lato server anche quando l’host convalida a sua volta.
Consulta le regole finali per lo [schema degli strumenti](https://modelcontextprotocol.io/specification/2026-07-28/server/tools).

## Primitive del client

Nel Model Context Protocol (MCP), **i client** possono esporre primitive che consentono ai server di richiedere funzionalità aggiuntive all’applicazione host. Queste primitive lato client permettono di realizzare implementazioni server più ricche e interattive, in grado di accedere alle capacità dei modelli di IA e alle interazioni con l’utente.

### Sampling

> **Deprecato in MCP `2026-07-28`:** Sampling resta disponibile per garantire la
> compatibilità, ma le nuove implementazioni dovrebbero integrarsi direttamente con l’API del provider LLM. Potrebbe essere rimosso nella prima revisione della specifica
> pubblicata il 28 luglio 2027 o in data successiva. Consulta
> la pagina
> [Novità di MCP: la specifica 2026-07-28](./mcp-2026-07-28.md).

**Sampling** consente ai server di richiedere completamenti del modello linguistico all’applicazione di IA del client. Questa primitiva permette ai server di accedere alle capacità degli LLM senza incorporare dipendenze dai propri modelli:

- **Accesso indipendente dal modello**: I server possono richiedere completamenti senza includere SDK LLM né gestire l’accesso ai modelli
- **IA limitata alla richiesta**: Un server può richiedere un completamento mentre gestisce una richiesta client supportata, nel rispetto delle policy dell’host
- **Interazioni LLM ricorsive**: Supporta scenari complessi in cui i server necessitano dell’assistenza dell’IA per l’elaborazione
- **Generazione di contenuti dinamici**: Consente ai server di creare risposte contestuali usando il modello dell’host
- **Supporto per le chiamate agli strumenti**: I server possono includere `tools` e `toolChoice` parametri per consentire al modello del client di invocare strumenti durante il sampling

In questa revisione, il sampling per compatibilità incorpora `sampling/createMessage` in
un `InputRequiredResult`; non è una RPC indipendente dal server al client.

### Roots

> **Deprecato in MCP `2026-07-28`:** Roots resta disponibile per garantire la
> compatibilità, ma le nuove implementazioni dovrebbero passare directory o file tramite
> parametri degli strumenti, URI delle risorse o configurazione del server. Le Roots sono idonee
> alla rimozione nella prima revisione delle specifiche rilasciata il o dopo il
> 28 luglio 2027. Consulta
> [Novità di MCP: specifiche del 2026-07-28](./mcp-2026-07-28.md).

**Roots** offrono ai client un modo standardizzato per identificare le posizioni
del file system rilevanti per i server:

- **Indicazioni sul file system**: Identificano directory e file pertinenti alla richiesta
- **Autorizzazione separata**: Non concedono accesso né applicano limiti di sicurezza
- **Funzionalità per richiesta**: I client dichiarano il supporto alle Roots nei metadati della richiesta
- **Identificazione basata su URI**: Le Roots usano `file://` URI per identificare directory e file accessibili

In MCP `2026-07-28`, un server richiede `roots/list` tramite un
`InputRequiredResult` durante l'elaborazione di una richiesta supportata del client. Il client
restituisce le Roots quando ripete la richiesta originale.

### Elicitazione

**L'elicitazione** consente ai server di richiedere agli utenti informazioni aggiuntive o conferme tramite l'interfaccia del client:

- **Richieste di input dell'utente**: I server possono chiedere informazioni aggiuntive quando sono necessarie per eseguire uno strumento
- **Finestre di conferma**: Richiedono l'approvazione dell'utente per operazioni sensibili o rilevanti
- **Flussi di lavoro interattivi**: Consentono ai server di creare interazioni utente articolate in passaggi
- **Raccolta dinamica dei parametri**: Raccoglie i parametri mancanti o facoltativi durante l'esecuzione dello strumento

L'elicitazione usa il metodo `elicitation/create` all'interno di un
`InputRequiredResult` per raccogliere input dell'utente tramite l'interfaccia del client.
L'host deve dichiarare la funzionalità di elicitazione pertinente. Può rifiutare
o annullare e il server non deve presumere che la richiesta verrà ripetuta. L'elicitazione tramite moduli
non deve raccogliere password, token o altre credenziali sensibili.

**Elicitazione in modalità URL**: I server possono richiedere un'interazione web fuori banda.
L'host presenta la destinazione affinché l'utente la esamini; completare tale interazione
non costituisce di per sé un'autorizzazione a eseguire un'azione dello strumento non correlata. In questa
revisione il client apprende l'esito ripetendo la richiesta originale, non
tramite `notifications/elicitation/complete`.

### Logging

> **Deprecato in MCP `2026-07-28`:** Il logging resta disponibile per
> compatibilità, ma le nuove implementazioni dovrebbero usare `stderr` con stdio e
> OpenTelemetry per l'osservabilità strutturata. Il logging è idoneo alla rimozione
> nella prima revisione delle specifiche rilasciata il o dopo il 28 luglio 2027. Consulta
> [Novità di MCP: specifiche del 2026-07-28](./mcp-2026-07-28.md).

**Il logging** consente ai server di inviare ai client messaggi di log strutturati per debug, monitoraggio e visibilità operativa:

- **Supporto al debug**: Consente ai server di fornire log dettagliati dell'esecuzione per la risoluzione dei problemi
- **Monitoraggio operativo**: Invia ai client aggiornamenti di stato e metriche delle prestazioni
- **Segnalazione degli errori**: Fornisce contesto dettagliato sugli errori e informazioni diagnostiche
- **Registri di controllo**: Crea registri completi delle operazioni e delle decisioni del server

Il logging per compatibilità richiede `io.modelcontextprotocol/logLevel` nella
richiesta di origine `_meta`; in sua assenza, il server non deve emettere
`notifications/message`. `logging/setLevel` è stato rimosso. Non scrivere mai dati diagnostici
sullo stdout di un server stdio, riservato ai messaggi del protocollo.

## Flusso di informazioni in MCP

Il Model Context Protocol (MCP) definisce un flusso strutturato di informazioni tra host, client, server e modelli. Comprendere questo flusso aiuta a chiarire come vengono elaborate le richieste degli utenti e come gli strumenti e i dati esterni vengono integrati nelle risposte del modello.

- **L'host crea un client**
  L'host crea un client del protocollo per un server usando stdio o Streamable HTTP, i due trasporti standard. I trasporti personalizzati richiedono un accordo esplicito; WebSocket non è un trasporto MCP standard.

- **Individuazione della versione e delle funzionalità**
  Il client può chiamare `server/discover` per conoscere le versioni e le funzionalità supportate dal server. Ogni richiesta include la versione e le funzionalità del client in `_meta`; nessun handshake di inizializzazione stabilisce una sessione.

- **Richiesta dell'utente**  
  L'utente interagisce con l'host (ad esempio inserendo un prompt o un comando). L'host coordina la conversazione con il modello; il client MCP non sostituisce l'host né chiama il modello per suo conto.

- **Uso di risorse o strumenti**  
  - Il client può richiedere al server contesto o risorse aggiuntivi (come file, voci di database o articoli di una base di conoscenza) per arricchire la comprensione del modello.
  - Se il modello propone uno strumento (ad esempio per recuperare dati o eseguire un calcolo), l'host verifica le autorizzazioni e le eventuali approvazioni necessarie prima che il client invii al server il nome e gli argomenti.

- **Esecuzione sul server**  
  Il server riceve la richiesta di risorsa o strumento, esegue le operazioni necessarie (come eseguire una funzione, interrogare un database o recuperare un file), quindi restituisce i risultati al client in un formato strutturato.

- **Generazione della risposta**  
  Il client restituisce il risultato del protocollo all'host. L'host considera i contenuti del server dati non attendibili e decide cosa includere nell'interazione con il modello.

- **Presentazione del risultato**  
  L'host presenta all'utente la risposta del modello e i risultati pertinenti degli strumenti o delle risorse. MCP non standardizza l'API del fornitore del modello né l'interfaccia utente dell'host.

Questo flusso consente a MCP di supportare applicazioni di IA avanzate, interattive e sensibili al contesto, collegando senza interruzioni i modelli a strumenti e fonti di dati esterni.

## Architettura e livelli del protocollo

MCP è costituito da due livelli architetturali distinti che collaborano per fornire un framework di comunicazione completo:

### Livello dati

Il **livello dati** implementa il protocollo MCP fondamentale usando **JSON-RPC 2.0** come base. Questo livello definisce la struttura dei messaggi, la semantica e i modelli di interazione:

#### Componenti principali

- **Protocollo JSON-RPC 2.0**: Tutte le comunicazioni usano il formato standardizzato dei messaggi JSON-RPC 2.0 per chiamate di metodi, risposte e notifiche
- **Versionamento e individuazione**: Dichiara la versione del protocollo e le funzionalità del client per ogni richiesta; `server/discover` espone il supporto del server
- **Primitive del server**: Consente ai server di offrire funzionalità fondamentali tramite strumenti, risorse e prompt
- **Input del client**: Usa MRTR per l'elicitazione utente (per richiedere input aggiuntivi); Sampling e Roots restano funzionalità di compatibilità deprecate
- **Notifiche**: Separa le sottoscrizioni facoltative alle modifiche dall'avanzamento relativo alle richieste

#### Caratteristiche principali

- **Negoziazione della versione del protocollo**: Usa il versionamento basato sulla data (YYYY-MM-DD) per garantire la compatibilità
- **Individuazione delle funzionalità**: I client possono individuare le funzionalità del server e dichiarare le proprie in ogni richiesta
- **Stato applicativo esplicito**: Lo stato viene indirizzato tramite normali argomenti, ad esempio un handle del carrello generato dal server, non tramite sessioni di protocollo nascoste; un handle non sostituisce mai l'autorizzazione

### Livello di trasporto

Il **livello di trasporto** gestisce i canali di comunicazione, l'inquadramento dei messaggi e l'autenticazione tra i partecipanti MCP:

#### Meccanismi di trasporto supportati

1. **Trasporto STDIO**:
   - Usa messaggi JSON-RPC delimitati da nuove righe sull'input standard/e sull'output, per la comunicazione diretta tra processi
   - Adatto a processi locali sulla stessa macchina, senza listener HTTP
   - Comunemente usato per implementazioni locali di server MCP

2. **Trasporto Streamable HTTP**:
   - Usa HTTP POST per i messaggi dal client al server  
   - Restituisce JSON oppure un flusso di eventi Server-Sent Events (SSE) associato alla richiesta, ovvero un flusso di eventi su HTTP; i client HTTP devono supportare entrambi
   - Consente la comunicazione con server remoti attraverso le reti
   - Usa la specifica di autorizzazione OAuth di MCP per i server remoti protetti
   - Non dispone di un flusso di eventi GET autonomo; le modifiche a cui ci si è iscritti usano un flusso `subscriptions/listen` di risposta POST

#### Astrazione del trasporto

Il livello di trasporto astrae i dettagli della comunicazione dal livello dati, consentendo di usare lo stesso formato di messaggio JSON-RPC 2.0 con tutti i meccanismi di trasporto. Questa astrazione permette alle applicazioni di passare senza difficoltà da server locali a server remoti.

### Considerazioni sulla sicurezza

Le implementazioni MCP devono rispettare diversi principi di sicurezza fondamentali per garantire interazioni sicure, affidabili e protette in tutte le operazioni del protocollo:

- **Consenso e controllo dell'utente**: Gli utenti devono fornire il consenso esplicito prima che vengano acceduti dati o eseguite operazioni. Devono poter controllare chiaramente quali dati vengono condivisi e quali azioni sono autorizzate, con il supporto di interfacce intuitive per esaminare e approvare le attività.

- **Riservatezza dei dati**: I dati degli utenti devono essere esposti solo con il loro consenso esplicito e protetti da controlli di accesso adeguati. Le implementazioni MCP devono proteggere dalla trasmissione non autorizzata dei dati e garantire la riservatezza durante tutte le interazioni.

- **Sicurezza degli strumenti**: Rendi visibili gli strumenti disponibili e le relative invocazioni, consenti agli utenti di rifiutarle e chiedi conferma per le operazioni sensibili o rilevanti. MCP non impone una finestra di conferma separata per ogni chiamata. L'autorizzazione lato server resta necessaria anche se l'host ha approvato la chiamata.

Queste sono responsabilità di implementazione, non garanzie fornite dal semplice
utilizzo di MCP. Per HTTP, convalida `Origin`, associa i listener di sviluppo locali a
loopback e autentica le richieste protette. Consulta i
[requisiti di sicurezza del trasporto](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint).

## Esempi di codice: componenti chiave

Questi server stdio completi espongono uno `add` strumento. L'aritmetica rende l'esempio
deterministico: non servono API meteo, credenziali o un account presso un fornitore di modelli.
Ogni SDK gestisce l'inquadramento, l'individuazione, i metadati per richiesta e gli involucri dei risultati.
Usa un client configurato per MCP `2026-07-28`, non un client `initialize`solo.
Queste sono implementazioni di riferimento, non prerequisiti per l'esercizio
concettuale. Per una configurazione guidata, esegui la
[prima lezione sul server](../03-GettingStarted/01-first-server/README.md) invece;
fornisce l'ambiente e il flusso di lavoro per i test.

### .NET: attributi e inserimento delle dipendenze

Con .NET SDK 10, crea un progetto console e aggiungi i pacchetti bloccati alle versioni indicate:

```shell
dotnet new console -f net10.0 -n ConceptsServer
cd ConceptsServer
dotnet add package ModelContextProtocol --version 2.4.0
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

Sostituisci `Program.cs` con:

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

Compila con `dotnet build`. Configura il client MCP per avviare `dotnet` con
il percorso `ConceptsServer.dll` compilato come argomento. Usa la DLL compilata
anziché `dotnet run` per evitare che l'output della compilazione corrompa stdout.
Gli attributi descrivono lo strumento; l'host generico .NET lo registra e gestisce
l'arresto del processo server. Questa astrazione di hosting .NET non è l'host IA
descritto in precedenza nella lezione.
La versione esplicita del protocollo rifiuta l'inizializzazione legacy.

Fonti: [Guida introduttiva dell'SDK# C v2.4.0](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/samples/QuickstartWeatherServer/Program.cs)
e [opzione della versione del protocollo](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/src/ModelContextProtocol.Core/Server/McpServerOptions.cs).

### Java: funzionalità moderne del server

L'SDK Java separa il protocollo moderno in
`io.modelcontextprotocol.modern`. Una funzionalità strumento fornisce sia un'operazione di elenco
sia una ricerca per nome; il trasporto serve il protocollo senza un handshake
di inizializzazione.

Con JDK 25 e Maven, crea una directory di progetto vuota e inserisci questo
`pom.xml` al suo interno:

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

Crea le directory `src/main/java` nel progetto, poi salva questo contenuto come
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

Compila la classe e copia le dipendenze di runtime:

```shell
mvn -B -ntp compile dependency:copy-dependencies
```

Configura il client per avviare `java` con gli argomenti `-cp`,
`target/classes;target/dependency/*`e `AddServer`, usando la directory del progetto
come directory di lavoro. Su Linux e macOS, usa `:` anziché
`;` come separatore del classpath. La funzionalità convalida gli argomenti prima che venga eseguito il
gestore. Mantieni attivo il processo con `start().block()` finché stdin non viene chiuso.

Per un progetto Java basato su framework e le istruzioni di compilazione, usa la
[soluzione Java per il primo server](../03-GettingStarted/01-first-server/solution/java/README.md).
Fonti: [fixture del server stdio moderno](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-test/src/test/java/io/modelcontextprotocol/modern/client/StdioTestServer.java)
e [funzionalità strumento convalidata](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-core/src/main/java/io/modelcontextprotocol/modern/server/feature/ToolsFeature.java).

### Python: suggerimenti di tipo e decoratori

Usa Python 3.13.17 e il pacchetto ufficiale `mcp` , non il pacchetto separato
di terze parti `fastmcp` :

```shell
python -m venv .venv
python -m pip --python .venv install "mcp==2.3.0"
```

Esegui il comando di installazione con una versione recente di pip che supporti `--python`, oppure
attiva `.venv` ed esegui `python -m pip install "mcp==2.3.0"`.
Salva questo contenuto come `server.py`:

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

Configura il client per avviare l'interprete Python dell'ambiente virtuale
con il percorso assoluto `server.py` . I suggerimenti di tipo generano lo schema degli argomenti;
il decoratore registra la funzione. Questo server supporta le richieste moderne;
l'SDK supporta anche i client legacy, quindi configura esplicitamente il client per
`2026-07-28` quando provi questa lezione.

Fonte: [server minimo dell'SDK Python v2.3.0](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/docs_src/index/tutorial001.py)
e [implementazione del server](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py).

### JavaScript: schemi e factory del server

Usa Node.js 26.14.0. In una directory vuota, installa il pacchetto modulare
del server e Zod:

```shell
npm init -y
npm install --save-exact @modelcontextprotocol/server@2.4.0 zod@4.6.7
```

Salva questo contenuto come `server.mjs` (l'estensione `.mjs` abilita i moduli ES):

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

Configura il client per avviare `node` con il percorso assoluto `server.mjs` .
`registerTool` associa uno schema convalidato alla relativa implementazione.
`serveStdio` seleziona il comportamento moderno del server; collegare direttamente un server a
`StdioServerTransport` è il percorso legacy di questo SDK, anche se è configurata una versione
. `legacy: "reject"` impedisce il ripiego accidentale.

Fonti: [esempi di registrazione con TypeScript SDK v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.examples.ts)
e [moderno punto di ingresso stdio](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/serveStdio.ts).

### Prova la stessa operazione in più linguaggi

Se hai già configurato un client moderno, invia `server/discover`, poi `tools/list`, e chiama `add`
con `{"a": 2, "b": 3}`. Il risultato dovrebbe rappresentare `5`. Gli SDK potrebbero racchiudere un
risultato primitivo in modo diverso, quindi controlla `content` e, se presente,
`structuredContent` invece di presumere che tutti gli SDK restituiscano testo identico.
Invia anche un argomento non numerico e verifica che venga rifiutato, invece di produrre una somma
valida. Controlla le versioni supportate rilevate e i metadati effettivi della richiesta:
il solo fatto che un processo sia in esecuzione non dimostra quale protocollo utilizzi.

Tutti e quattro i server inline usano stdio e attendono l'input del client; eseguirne uno in
un normale terminale non stampa una risposta di chat. Riserva stdout esclusivamente
ai messaggi MCP e usa stderr per la diagnostica. Se il client non riesce ad avviare il
server, controlla l'eseguibile, il percorso assoluto dello script o della DLL, la directory
di lavoro e la versione dell'SDK installato. Se il rilevamento non riesce, controlla che il
client usi `2026-07-28` anziché il vecchio handshake di inizializzazione.
Controlla stderr del server invece di presumere che un processo in esecuzione stia
rispondendo. Per una guida al client, consulta la
[lezione sul client](../03-GettingStarted/02-client/README.md).

## Sicurezza e autorizzazione

MCP include diversi concetti e meccanismi integrati per gestire la sicurezza e l'autorizzazione nell'intero protocollo:

1. **Controllo delle autorizzazioni degli strumenti**:  
  I client possono specificare quali strumenti un modello può usare per ogni richiesta o flusso di lavoro.
  Ciò riduce l'esposizione accidentale del modello, ma non costituisce un controllo
  degli accessi lato server. Il server deve autorizzare autonomamente il chiamante a ogni richiesta.

2. **Autenticazione**:  
  I server remoti protetti seguono la specifica di autorizzazione OAuth di MCP.
  Convalida i token bearer per la risorsa prevista e distingui
  l'autenticazione (chi sta effettuando la chiamata) dall'autorizzazione (cosa può fare).

3. **Convalida**:  
  Ogni strumento definisce i tipi e i vincoli previsti, e il server deve convalidare
  gli argomenti prima dell'esecuzione. La sola convalida dello schema non impedisce le iniezioni:
  usa query di database parametrizzate, API sicure per i sottoprocessi e limiti espliciti ai percorsi
  nell'implementazione.

4. **Limitazione della frequenza**:  
  Per prevenire gli abusi e garantire un uso equo delle risorse del server, i server MCP possono
  applicare limiti di frequenza alle chiamate degli strumenti e all'accesso alle risorse. I limiti possono
  essere applicati per utente, credenziale, operazione o globalmente.

Combinando questi meccanismi, MCP offre una base sicura per integrare i modelli linguistici con strumenti e fonti di dati esterni, garantendo a utenti e sviluppatori un controllo granulare degli accessi e dell'utilizzo.

## Messaggi del protocollo e flusso di comunicazione

La comunicazione MCP utilizza messaggi strutturati **JSON-RPC 2.0** per consentire interazioni chiare e affidabili tra host, client e server. Il protocollo definisce schemi di messaggi specifici per i diversi tipi di operazioni:

### Tipi di messaggi fondamentali

#### Metadati delle richieste e rilevamento

- **Metadati per richiesta**: Ogni `2026-07-28` richiesta è autonoma.
  La versione del protocollo e le funzionalità del client in `_meta` sono obbligatorie. L'identità del
  client (`clientInfo`) è raccomandata, ma non obbligatoria: negli esempi del corso viene inviata per
  convenzione e le richieste che ne sono prive vengono accettate. Tutti e tre sono dichiarazioni
  del client, non autenticazione; non autorizzare mai una richiesta basandoti su
  di essi. Il `identity-is-optional` passaggio
  [nella trascrizione wire 3.17](../../../03-GettingStarted/17-stateless-core/wire-transcript.json)
  lo verifica.
- **`server/discover` Richiesta**: Recupera le versioni del protocollo supportate, l'identità del server,
  le funzionalità e le estensioni, quando servono al client.
- **Intestazioni HTTP Streamable**: Le richieste HTTP includono `MCP-Protocol-Version` e
  `Mcp-Method`; `tools/call`, `resources/read`, e includono anche `prompts/get` , in corrispondenza del
  `Mcp-Name`o della risorsa `name` . L'intestazione del protocollo `uri`deve corrispondere ai metadati della versione nel corpo.
  deve corrispondere ai metadati della versione nel corpo.

Gli ID di sessione `initialize`/`notifications/initialized` dell'handshake e a livello di protocollo appartengono
a revisioni precedenti del protocollo e non fanno parte di MCP `2026-07-28`.

#### Messaggi di rilevamento

- **`tools/list` Richiesta**: Rileva gli strumenti disponibili sul server
- **`resources/list` Richiesta**: Elenca le risorse disponibili (fonti di dati)
- **`prompts/list` Richiesta**: Recupera i modelli di prompt disponibili

#### Messaggi di esecuzione

- **`tools/call` Richiesta**: Esegue uno strumento specifico con i parametri forniti
- **`resources/read` Richiesta**: Recupera il contenuto di una risorsa specifica
- **`prompts/get` Richiesta**: Recupera un modello di prompt con parametri facoltativi

#### Richieste di input lato client

- **`elicitation/create`**: Il server richiede l'input dell'utente tramite l'interfaccia
  del client durante l'elaborazione di una richiesta del client.
- **`sampling/createMessage`**: Richiesta del server deprecata per il completamento di un LLM.
- **`roots/list`**: Richiesta del server deprecata per le directory radice del file system del client.

Con `2026-07-28`, le richieste di input dal server al client usano lo schema
`InputRequiredResult` a più round trip, invece di affidarsi a una sessione persistente.

#### Messaggi di notifica

Le notifiche di modifica richiedono una richiesta `subscriptions/listen` supportata con
il filtro di adesione corrispondente e una conferma. Non vengono trasmesse
a tutti i client connessi:

- **`notifications/tools/list_changed`**: Il server notifica al client le modifiche agli strumenti
- **`notifications/resources/list_changed`**: Il server notifica al client le modifiche alle risorse  
- **`notifications/prompts/list_changed`**: Il server notifica al client le modifiche ai prompt

L'avanzamento associato alla richiesta `notifications/progress` richiede un token di avanzamento dal
client e rimane associato alla richiesta di origine, non al flusso
di sottoscrizione alle modifiche. I risultati completati e memorizzabili nella cache di rilevamento, elenco e
lettura delle risorse richiedono `ttlMs` e `cacheScope`; usa la freschezza
indicata e isola le cache private in base al contesto di autorizzazione, non soltanto all'utente.
Non memorizzare nella cache risultati intermedi MRTR o risultati di nuovi tentativi che contengono
`inputResponses` o `requestState`. Vedi
[le sottoscrizioni](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
e [la memorizzazione nella cache](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching).

### Struttura dei messaggi

Tutti i messaggi MCP seguono il formato JSON-RPC 2.0 con:

- **Messaggi di richiesta**: Includono `id` e `method`; le richieste MCP moderne richiedono anche `params._meta`, anche se JSON-RPC di base lo rende `params` facoltativo
- **Messaggi di risposta**: Includono `id` e `result` oppure `error`  
- **Messaggi di notifica**: Includono `method` e facoltativamente `params` (nessun `id` valore o risposta previsto)

Anche gli oggetti risultato delle operazioni riuscite richiedono `resultType`: `"complete"` per un risultato
finale, oppure `"input_required"` per un risultato intermedio MRTR. Considera un
`resultType` mancante come `"complete"` solo se proviene da un server con una revisione precedente del protocollo
; un server del 2026-07-28 DEVE inviarlo. Un client DEVE considerare non valido un
`resultType` valore che non riconosce. Gli errori del protocollo
usano un errore JSON-RPC `error`; un errore di esecuzione dello strumento può invece essere un risultato dello strumento completato con
. Non considerare nessuno dei due un output riuscito. `isError: true`Non considerare nessuno dei due un output riuscito.

Questa comunicazione strutturata garantisce interazioni affidabili, tracciabili ed estensibili, supportando scenari avanzati come aggiornamenti in tempo reale, concatenamento di strumenti e gestione robusta degli errori.

### Estensione Tasks

In MCP `2026-07-28`, Tasks è un'estensione ufficiale, non una funzionalità sperimentale
fondamentale. Utilizza un `tasks/get`, `tasks/update`riprogettato e un ciclo di vita
`tasks/cancel` ; `tasks/list` è stato rimosso. L'API sperimentale
`2025-11-25` Tasks non è retrocompatibile con questa estensione. Vedi
[Cosa è cambiato in MCP: specifica del 2026-07-28](./mcp-2026-07-28.md).

**Tasks** forniscono involucri di esecuzione persistenti per il recupero differito dei risultati e il
monitoraggio dello stato:

- **Operazioni di lunga durata**: Monitoraggio di calcoli onerosi, automazione dei flussi di lavoro ed elaborazione batch
- **Risultati differiti**: Controllo dello stato delle attività e recupero dei risultati al termine delle operazioni
- **Monitoraggio dello stato**: Monitoraggio dell'avanzamento delle attività tramite stati del ciclo di vita definiti
- **Operazioni in più fasi**: Supporto per flussi di lavoro complessi che coinvolgono più interazioni

Tasks avvolge le richieste MCP standard per consentire schemi di esecuzione asincrona per le operazioni che non possono concludersi immediatamente.

## Punti chiave

- **Architettura**: MCP usa un'architettura client-server in cui gli host gestiscono più connessioni client ai server
- **Partecipanti**: L'ecosistema include host (applicazioni di IA), client (connettori di protocollo)e server (fornitori di funzionalità)
- **Meccanismi di trasporto**: La comunicazione supporta stdio (locale) e HTTP
  Streamable (remoto); `2026-07-28` rimuove il flusso di eventi GET autonomo
- **Primitivi fondamentali**: I server espongono strumenti (funzioni eseguibili), risorse (fonti di dati)e prompt (modelli)
- **Primitivi lato client**: L'elicitation consente l'input dell'utente, mentre Sampling e
  Roots sono mantenuti soltanto come funzionalità di compatibilità deprecate
- **Estensioni**: L'estensione ufficiale Tasks fornisce involucri di esecuzione persistenti
  per operazioni di lunga durata
- **Fondamenti del protocollo**: Basato su JSON-RPC 2.0 con versionamento basato sulla data
  (attuale: `2026-07-28`)
- **Funzionalità in tempo reale**: Supporta le sottoscrizioni facoltative alle modifiche e le notifiche di avanzamento associate alle richieste
- **Sicurezza al primo posto**: Il consenso esplicito dell'utente, la protezione della privacy dei dati e un trasporto sicuro sono requisiti fondamentali

## Esercizio

Fai pratica senza installare nulla:

1. Un utente chiede a un assistente di sommare 2 e 3. Individua l'host, il client, il server,
   lo strumento, l'input e il risultato in questo scenario.
2. Indica un'azione che l'host dovrebbe compiere prima di una chiamata a uno strumento con conseguenze rilevanti.
3. Progetta uno strumento utile nel tuo ambito. Scrivine il nome, i parametri di input,
   l'output previsto e una situazione in cui un modello potrebbe suggerirlo.

**Verifica il tuo lavoro:** L'applicazione dell'assistente è l'host, il suo componente MCP
è il client e il programma calcolatrice è il server. Il suo `add` strumento
riceve `2` e `3` e restituisce `5`. L'host dovrebbe mostrare l'azione e chiedere
conferma quando è sensibile o rilevante; il server deve comunque
autorizzare la richiesta. La risposta relativa al tuo strumento può variare.

---

## Cosa fare ora

Continua alla [revisione del 2026-07-28](./mcp-2026-07-28.md) per comprendere
il modello di richiesta attuale e riconoscere gli esempi precedenti. Poi crea un
[primo server](../03-GettingStarted/01-first-server/README.md). La
[lezione sulla sicurezza](../02-Security/README.md) segue la sequenza introduttiva di esercitazioni pratiche
.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->