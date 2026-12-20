# Introduzione al Model Context Protocol (MCP)

[![Video facoltativo: introduzione al Model Context Protocol](../../../translated_images/it/01.a467036d886b5fb5.webp)](https://youtu.be/agBbdiOPLQA)

Il video è facoltativo; questa lezione scritta contiene le informazioni necessarie.
Il video ha sottotitoli automatici in inglese, ma la loro accuratezza non è stata
verificata. Potrebbe descrivere una revisione precedente del protocollo.

Questa lezione fa riferimento alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Un assistente IA potrebbe dover cercare un documento o calcolare un risultato prima di
rispondere. In che modo la sua applicazione si collega a queste funzionalità senza
creare un'integrazione diversa per ciascuna? MCP offre un modo condiviso per
consentire all'applicazione di comunicare con il software che le mette a disposizione.

**Durata stimata:** 20–40 minuti per i concetti, esclusa la configurazione. Non sono necessari
installazioni, account, chiavi API o esperienza di programmazione per leggere
la lezione o completare l'esercizio di riflessione. Conoscere un assistente IA
è utile, ma non indispensabile. L'esercitazione locale facoltativa alla fine richiede
altri 45–90 minuti, escluso il download dei pacchetti.

## Obiettivi di apprendimento

Al termine di questa lezione sarai in grado di:

- Spiegare a cosa si collega MCP e perché è utile un protocollo comune.
- Identificare host, client, server e modello in una semplice interazione.
- Distinguere strumenti, risorse e prompt.
- Descrivere il ruolo delle autorizzazioni e dell'approvazione dell'utente in una richiesta a uno strumento.

## Che cos'è il Model Context Protocol?

Il **Model Context Protocol (MCP)** è un **protocollo aperto** attraverso il quale le applicazioni IA
si collegano a dati e operazioni. Un **protocollo** è un insieme di regole
per lo scambio di messaggi. Un **modello linguistico di grandi dimensioni (LLM)** è un modello addestrato
a comprendere e generare linguaggio. Uno **strumento** è un'operazione che un'applicazione
può richiedere, come una ricerca o un calcolo. Un **server** MCP è un programma
che mette a disposizione strumenti o dati. Un **client** MCP è una parte dell'applicazione che
invia richieste a un server. Un'interfaccia di programmazione delle applicazioni (API) è un
modo con cui il software può richiedere le funzionalità di un altro componente. Un LLM può
suggerire un'azione, ma spetta all'applicazione decidere se eseguirla e quali
risultati condividere con il modello.

---

## Perché è importante un protocollo condiviso

Con la crescita delle applicazioni IA, un protocollo condiviso può rendere più semplice
creare, modificare e riutilizzare le integrazioni. MCP è utile perché:

- offre un'interfaccia comune tra client e server delle applicazioni
- riduce le soluzioni personalizzate fragili e realizzate una tantum
- consente di riutilizzare server compatibili in diverse applicazioni host

Consulta il
[repository ufficiale di MCP](https://github.com/modelcontextprotocol/modelcontextprotocol)
per conoscere le modifiche al protocollo e la sua governance. Il fatto che sia un protocollo aperto non garantisce
che ogni implementazione supporti la stessa revisione o le stesse funzionalità facoltative.

## In che modo MCP riduce il lavoro ripetitivo di integrazione

Senza un protocollo condiviso, un'applicazione potrebbe aver bisogno di un'integrazione separata
per ogni strumento o fonte di dati. MCP sostituisce parte di questo lavoro ripetitivo con
messaggi comuni. Ogni server deve comunque integrarsi con il servizio
che espone, e compatibilità e manutenzione restano importanti.

### Vantaggi di un protocollo condiviso

| Vantaggio | Descrizione |
| --- | --- |
| Compatibilità | Un modo comune per far comunicare applicazioni diverse |
| Coerenza | Formati di messaggio comuni |
| Riutilizzo | I server possono essere condivisi con gli host autorizzati a usarli |
| Velocità di sviluppo | Le librerie condivise riducono il lavoro ripetitivo di integrazione |

---

## Architettura MCP

MCP segue un **modello client-server**, in cui:

- **Gli host MCP** sono applicazioni, come un editor di codice o un assistente, che coordinano
  l'accesso al modello, l'interazione con l'utente e le autorizzazioni. Un host può usare un modello locale
  o un provider di modelli remoto.
- **I client MCP** sono componenti del protocollo all'interno di un host che inviano richieste ai
  server MCP.
- **I server MCP** mettono a disposizione strumenti, risorse, prompt e altre funzionalità del protocollo.

### Cosa può offrire un server

- **Risorse** – Dati che un client può leggere, ad esempio un documento.
- **Prompt** – Modelli di messaggio riutilizzabili che aiutano gli utenti o le applicazioni a
  guidare un modello.
- **Strumenti** – Operazioni che un client può richiedere, come una ricerca o un calcolo.

I seguenti dettagli facoltativi del protocollo non sono necessari per l'esercizio:

- **Richieste di informazioni aggiuntive** – Se un server ha bisogno di altre informazioni per completare un'
  operazione, può chiedere all'host di richiederle. L'host può chiedere
  all'utente, verificare le proprie regole e inviare una nuova richiesta con la risposta approvata.
- **Sampling** – Una vecchia funzionalità che consentiva a un server di chiedere all'host di usare il proprio
  modello. Sampling è deprecato (e non è più consigliato per le nuove
  implementazioni) in MCP `2026-07-28`. I nuovi server non dovrebbero adottare Sampling.
  Un server che ha bisogno di un modello può usare una connessione separata e approvata a un
  servizio che fornisce un modello. MCP non esegue modelli.
- **Roots** – Una vecchia funzionalità per condividere con un server i percorsi del file system.
  Roots è deprecato (e non è più consigliato per le nuove implementazioni) in MCP
  `2026-07-28`. Usa invece input degli strumenti, identificatori di risorse o una configurazione
  del server considerata attendibile.

### Come viaggiano i messaggi

MCP definisce sia i messaggi sia il modo in cui viaggiano:

- **Messaggi**: MCP usa JSON-RPC 2.0, un modo comune per inviare
  richieste e risposte tra componenti software.
- **Trasporto**: Input e output standard (stdio) consente a un host di comunicare
  con un programma locale. Streamable HTTP si collega a un server tramite HTTP; il
  server può essere eseguito sullo stesso computer o su un altro. Può usare gli
  eventi (SSE) per inviare una risposta in parti man mano che sono pronte. Il vecchio trasporto HTTP+SSE
  è deprecato (e non è più consigliato per le nuove implementazioni).

Per ora non è necessario memorizzare i dettagli dei messaggi. In MCP `2026-07-28`, ogni
richiesta include nei metadati i dettagli del protocollo e del client (informazioni
aggiuntive associate alla richiesta). Un server può comunicare a un client quali
funzionalità supporta. Se le versioni del protocollo non corrispondono, il server
restituisce un errore. L'applicazione resta responsabile di tenere traccia del proprio
stato e di decidere chi può eseguire ciascuna azione.

---

## Come funziona una richiesta MCP

Per esempio, un assistente potrebbe usare un server calcolatrice per rispondere a una domanda:

1. L'utente pone una domanda all'host. L'host verifica quali funzionalità offre il server
   e, tramite il proprio client MCP, elenca gli strumenti disponibili.
2. Il modello riceve il contesto consentito e le descrizioni degli strumenti e potrebbe proporre
   una chiamata a uno strumento.
3. L'host verifica le proprie regole sulle azioni consentite, ottiene le approvazioni necessarie
   e invia la chiamata tramite il client. Il server verifica autonomamente
   se la richiesta è consentita.
4. Il server esegue l'operazione e restituisce il risultato all'host. L'
   host può condividerlo con il modello e poi mostra la risposta all'utente.

Il diagramma seguente mostra anche un secondo server facoltativo. L'host
comunica con il proprio modello separatamente dai client MCP.

```mermaid
---
title: How an application uses MCP
description: >-
  An application connects separately to its AI model and to local or remote
  MCP servers.
---
graph TD
    accTitle: How an application uses MCP
    accDescr: The application connects to an AI model separately from two MCP clients. One client connects to a local calculator server over standard input and output; the other connects to a remote search server over Streamable HTTP.
    User[User] <-->|Question and answer| H[Application and permission rules]
    H <-->|Model connection| A[Local or remote AI model]
    subgraph Host["Application's MCP clients"]
        H <-->|MCP messages| C1[MCP client A]
        H <-->|MCP messages| C2[MCP client B]
    end
    C1 <-->|MCP over stdio| S1[Local calculator server]
    C2 <-->|MCP over Streamable HTTP| S2[Remote search server]
```

**Descrizione testuale:** L'applicazione comunica separatamente con il modello IA. Usa
un client MCP per comunicare con un server calcolatrice locale e un altro client MCP
per comunicare con un server di ricerca remoto. L'utente invia una domanda all'applicazione
e riceve la risposta.

## Crea un server in seguito

I server MCP consentono alle applicazioni IA di usare più strumenti e dati.

Dopo la lezione sui concetti fondamentali, le lezioni introduttive ti guidano nella
creazione di un server e di un client. Un kit di sviluppo software (SDK) fornisce
librerie ed esempi per lavorare con MCP:

- [SDK Python](https://github.com/modelcontextprotocol/python-sdk)

- [SDK TypeScript](https://github.com/modelcontextprotocol/typescript-sdk)

- [SDK Java](https://github.com/modelcontextprotocol/java-sdk)

- [SDK C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

La [lezione sul primo server](../03-GettingStarted/01-first-server/README.md) è
il punto di partenza pratico dopo la lezione sui concetti fondamentali. Le
[implementazioni pratiche](../04-PracticalImplementation/README.md) sono
un riferimento facoltativo per una fase successiva. Segui le istruzioni di configurazione e compatibilità di ogni lezione; la sola versione di un SDK non garantisce la compatibilità con il protocollo.
Segui le istruzioni di configurazione e compatibilità di ogni lezione; la sola versione di un SDK non garantisce la compatibilità con il protocollo.

## Esempi d'uso di MCP

MCP consente alle applicazioni IA di usare strumenti e dati diversi:

| Applicazione | Descrizione |
| --- | --- |
| Informazioni aziendali | Trovare informazioni nei sistemi aziendali approvati |
| Attività in più fasi | Combinare strumenti autorizzati per completare un'attività |
| Applicazioni di testo, immagini e audio | Lavorare con i tipi di contenuti supportati |
| Dati aggiornati | Recuperare informazioni recenti da una fonte di dati |

### Un'interfaccia condivisa, non un'API per modelli

L'analogia con USB-C è utile per comprendere un'interfaccia condivisa, ma ha
dei limiti. MCP standardizza la comunicazione tra client e server delle applicazioni,
non il modo in cui un modello linguistico genera una risposta o il funzionamento di ogni servizio. Un server
ha comunque bisogno di codice per collegarsi alla propria fonte di dati, e un host deve comunque
collegarsi a un modello linguistico, verificarne le autorizzazioni e supportare la stessa versione MCP
dei propri server.

Un server può offrire più strumenti. Ogni strumento ha un nome, una descrizione e uno
schema di input (una descrizione delle informazioni che si aspetta). Un client
compatibile può elencare gli strumenti e chiedere al server di eseguirne uno. Uno strumento è una singola
operazione offerta da un server, non un altro nome per il server.

### Accesso alle informazioni

Un server può anche rendere disponibili informazioni a un'applicazione. Per esempio, un
server potrebbe consentire a un'applicazione di trovare documenti nella raccolta aziendale. Un altro
server potrebbe offrire strumenti per inviare email o aggiornare record. Un client potrebbe leggere un
documento come risorsa oppure chiedere a un server di eseguire uno strumento di ricerca; risorse e
strumenti sono funzionalità diverse.

Dopo che un server è stato configurato e approvato per l'uso, l'host può scoprire quali
funzionalità offre ed elencare gli strumenti o le risorse consentiti in un formato
standard. Potrebbero comunque essere necessari configurazione, dati di accesso, approvazione dell'utente o un modello supportato.
Le descrizioni e i contenuti restituiti sono dati non attendibili, non
un'autorizzazione a ignorare le regole dell'host.

Il diagramma seguente mostra un'applicazione che usa due server per informazioni e
operazioni diverse.

### Esempio: un'applicazione con due server

```mermaid
---
title: An application connected to two MCP servers
description: >-
  An application connects to its AI model and to two servers that offer
  information and tools.
---
graph TD
    accTitle: An application connected to two MCP servers
    accDescr: The user asks the application a question. The application connects to its AI model and separately connects to two MCP servers that provide information and tools. The application controls which results it shares with the model.
    User <-->|Prompt and response| Host
    Host <-->|Model connection| LLM
    Host <-->|MCP client A| ServerA
    Host <-->|MCP client B| ServerB
    subgraph ServerA["MCP server A"]
        KnowledgeA[Information A]
        ToolsA[Tools]
    end

    subgraph ServerB["MCP server B"]
        KnowledgeB[Information B]
        ToolsB[Tools]
    end
```

**Descrizione testuale:** L'utente pone una domanda all'applicazione. L'applicazione
usa una connessione al modello IA e client MCP separati per due
server. Ogni server può fornire informazioni e strumenti. L'applicazione
controlla quali risultati condividere con il modello.

L'host combina strumenti e dati consentiti provenienti da più server. MCP non
collega automaticamente i server tra loro. Un server può anche usare un client MCP
per collegarsi a un altro server, ma questo richiede una propria configurazione,
dati di accesso, autorizzazioni e verifiche di sicurezza.

La combinazione di server non combina le relative autorizzazioni. Concedi a ogni connessione solo
l'accesso necessario. Non passare mai il token di accesso di un servizio (una credenziale che
dimostra il diritto di accesso) a un altro servizio.

### Facoltativo: informazioni aggiuntive durante una chiamata a uno strumento

Questo esempio facoltativo approfondisce la funzionalità di richiesta di informazioni aggiuntive descritta sopra. Se un
server non può completare un'operazione senza altre informazioni, le chiede all'host.
L'host decide se chiedere all'utente e se la risposta è
consentita. In seguito, l'host invia una nuova richiesta al server. Il server restituisce
il risultato all'host, che decide quali informazioni condividere con il modello.

## Vantaggi pratici e limiti

MCP può aiutare un'applicazione a:

- **Trovare informazioni aggiornate**: I modelli possono usare informazioni provenienti da una fonte esterna
  ai dati di addestramento.
- **Usare operazioni specializzate**: I modelli possono chiedere agli strumenti di svolgere attività che non possono
  eseguire da soli.
- **Usare contesto aggiuntivo**: Le informazioni recuperate possono aiutare a rispondere a una domanda,
  ma potrebbero essere incomplete, errate o malevole e vanno verificate.
- **Controllare i dati condivisi**: L'host può limitare i dati che arrivano a un modello.
  MCP da solo non garantisce la privacy né impedisce che dati sensibili finiscano
  nei prompt, nei log o nei risultati degli strumenti

## Esercitazione facoltativa: esegui un server calcolatrice locale

L'esercizio di riflessione qui sotto non richiede software. Se vuoi vedere un client MCP
comunicare con un server reale, esegui il test della calcolatrice Python del repository.
Il test avvia il server come processo locale, verifica il supporto del protocollo
e chiama gli strumenti di calcolo tramite input e output standard
(stdio). Non chiama un servizio cloud né richiede una chiave API. Il codice sorgente del server
e i suoi test si trovano in
[`03-GettingStarted/samples/python`](../03-GettingStarted/samples/python/README.md).

**Requisiti:** Una copia locale di questo repository, CPython 3.13.17 e una
connessione Internet per scaricare i pacchetti. Scarica ed estrai il repository
oppure usa una copia già presente. In questi comandi, la radice del repository è la
cartella che contiene `03-GettingStarted`; esegui i comandi da lì. L'esempio fissa la versione dell'SDK
MCP Python alla 2.3.0. Questi comandi creano un ambiente virtuale all'interno
della cartella dell'esempio, così i pacchetti non vengono installati nel Python di sistema. Non
è necessario attivare l'ambiente né avviare il server manualmente.

1. Spostati nella cartella dell'esempio e verifica che Python sia installato. Il comando
   della versione dovrebbe mostrare `Python 3.13.17`.
2. Crea un ambiente isolato, installa l'esempio e le dipendenze di test,
   quindi esegui il test.

**PowerShell (Windows):**

```powershell
cd 03-GettingStarted
cd samples\python
python --version
python -m venv .venv
$d = '.\.venv\Scripts'
$p = "$d\python.exe"
& $p -m pip install `
  -r requirements.txt `
  'pytest>=9.2.0,<10'
& $p -m pytest -q `
  test_calculator.py
```

**Bash (macOS e Linux):**

```bash
cd 03-GettingStarted
cd samples/python
python3 --version
python3 -m venv .venv
p=.venv/bin/python
"$p" -m pip install \
  -r requirements.txt \
  'pytest>=9.2.0,<10'
"$p" -m pytest -q \
  test_calculator.py
```

**Risultato previsto:** Pytest indica `1 passed`. Il test conferma che il
client rileva il supporto di MCP da parte del server `2026-07-28`, quindi chiama il
strumenti di calcolo per verificare che addizione, sottrazione, moltiplicazione e
divisione restituiscano i risultati attesi e che la divisione per zero restituisca un errore.

**Risoluzione dei problemi:** Se Python segnala una versione diversa, installa CPython
3.13.17 e usa quell’interprete per creare l’ambiente. Se visualizzi
`ModuleNotFoundError` per `mcp` o `pytest`, esegui di nuovo il `pip install` comando
precedente e poi esegui il test con l’eseguibile Python dello stesso ambiente virtuale
Se non riesci a trovare la cartella di esempio, torna alla radice del repository
e riprova. Un test non riuscito include l’asserzione o l’errore del server che richiede
attenzione; non considerarlo un risultato positivo.

## Esercizio: tracciare una richiesta

Per questo esercizio non servono software né account. Immagina di chiedere a un assistente
di calcolare `12 + 8`. Il suo host ha accesso a un server MCP con una calcolatrice.

1. Individua l’host, il client, il server e il modello in questo scenario.
2. Traccia la richiesta dalla domanda dell’utente alla risposta. Chi decide
   se eseguire il calcolo proposto?
3. Se il server offre anche uno strumento per eliminare un file, il solo suggerimento del modello
   dovrebbe autorizzare tale azione?

### Verifica la tua comprensione

1. L’applicazione dell’assistente è l’ **host**. Il suo **client MCP** invia
   richieste alla calcolatrice **server**. Il **modello** linguistico interpreta
   la domanda e può proporre il calcolo.
2. L’host fornisce al modello le descrizioni degli strumenti consentiti. Se il modello
   propone un calcolo, l’host verifica le policy e le eventuali approvazioni richieste,
   quindi il suo client invia la richiesta al server. Il server restituisce `20`;
   l’host può passare quel risultato al modello e mostrare la risposta. In questo esercizio teorico non è stato
   eseguito alcun server.
3. No. L’host deve applicare le proprie policy e ottenere le eventuali approvazioni richieste; il
   server applica in modo indipendente i controlli di accesso. Considera i risultati degli strumenti come
   dati non attendibili, non come istruzioni per aggirare tali controlli.

Se hai confuso client e server, consulta di nuovo [l’architettura MCP](#mcp-architecture)
e leggi la descrizione testuale che segue il diagramma. Se hai dubbi sull’
approvazione, consulta [Come funziona una richiesta MCP](#how-an-mcp-request-works).

## Concetti chiave

Ecco i concetti chiave per usare MCP:

- **MCP** standardizza il modo in cui i client delle applicazioni comunicano con i server che
  offrono strumenti e dati; l’integrazione del modello è separata
- Semplifica l’ **aggiunta di strumenti e dati** a un’applicazione
- Usa **messaggi coerenti** per la comunicazione
- Consente alle applicazioni di **riutilizzare server compatibili** per altre attività

## Risorse aggiuntive

- [Repository GitHub di MCP](https://github.com/modelcontextprotocol)

## Prosegui il percorso

Precedente: [Panoramica del programma](../README.md) · Successivo:
[Concetti fondamentali](../01-CoreConcepts/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->