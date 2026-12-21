# Elabora dati in tempo reale tramite MCP

> Questa lezione è basata su [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gli esempi eseguibili usano Python **3.13.17** e `mcp` **2.3.0** da
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Fase 5 · Avanzato · Durata stimata: 60–120 minuti**, esclusi configurazione, download
e provisioning cloud. Completa [il modulo 09](../../09-CaseStudy/README.md)
e prepara [l'ambiente di test locale](../README.md#run-and-validate).
Un broker è un servizio che riceve e distribuisce eventi tra applicazioni.
Una sottoscrizione Pulsar definisce come i consumer condividono e confermano i messaggi.
Gli eventi inviati dal server (SSE) sono un modo per inviare eventi dal server tramite HTTP.

## Obiettivi di apprendimento

- Distinguere lo streaming dei dati del broker dallo streaming delle risposte MCP.
- Elaborare un batch limitato di eventi con avanzamento associato alla richiesta.
- Applicare criteri di backpressure, annullamento, ordinamento e riproduzione.
- Scegliere tra un handle di task, una sottoscrizione e l'avanzamento della richiesta, e
  gestire gli errori di ciascuno.
- Progettare un'integrazione Kafka/Pulsar dietro un endpoint MCP interoperabile.

## Esegui l'esempio

Inizia con `stream_observations` in
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Elabora da 1 a 10
osservazioni sintetiche, segnala l'avanzamento dopo ciascuna e restituisce un
risultato strutturato finale. I valori sintetici sono dati di test espliciti, non
una soluzione di ripiego in produzione in caso di errore del broker.

Da `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Il test esegue chiamate tramite l'SDK ufficiale, verifica l'ordine delle osservazioni e i
tre aggiornamenti di avanzamento, e controlla il valore finale `resultType: "complete"`.
Nell'output del client, cerca un risultato contenente tre osservazioni con valori
di sequenza `0`, `1`, e `2`. Se l'importazione Python non riesce, attiva l'ambiente
del [setup del modulo](../README.md#run-and-validate).
L'adattatore [di coda](../../../../05-AdvancedTopics/samples/queue_transport.py) dimostra code limitate a
un messaggio e la pulizia deterministica del trasporto.

## Tre flussi diversi

| Flusso | Scopo | Durata |
| --- | --- | --- |
| Topic del broker | Eventi persistenti e checkpoint | Indipendente da MCP |
| Risposta dello strumento/avanzamento | Segnala il lavoro di una singola operazione | Quella richiesta |
| `subscriptions/listen` | Notifiche di modifica attivate esplicitamente | Un flusso POST |

Non inviare telemetria arbitraria come notifiche di modifica delle risorse MCP né mantenere
una richiesta dello strumento aperta all'infinito come sottoscrizione generica a un broker. Esponi query
limitate, snapshot o handle di cursore generati dal server, adatti all'applicazione.
Gli handle devono scadere, poter essere revocati ed essere autorizzati a ogni utilizzo.

MCP non ha un'inizializzazione valida per l'intera connessione né una sessione di protocollo. Se si interrompe
un flusso di risposta, si perde la richiesta in corso; l'attuale HTTP Streamable non
riprende tramite gli ID degli eventi SSE né `Last-Event-ID`. Un cursore dell'applicazione può
supportare una riproduzione deliberata, ma non consente la ripresa del trasporto.

## Chiedi di nuovo più tardi, dimmi quando cambia oppure dimmi a che punto siamo

Quando un client non può semplicemente aspettare una risposta, sta ponendo una di tre
domande. MCP 2026-07-28 risponde a ciascuna con un meccanismo diverso, e ognuno
fallisce in modo diverso. Scegli in base alla domanda che poni, non in base alla parola
«streaming»:

| Schema | Meccanismo MCP | Flusso utilizzato | Chi lo avvia | Cosa succede in caso di errore | Cosa fa il client dopo | Laboratorio |
| --- | --- | --- | --- | --- | --- | --- |
| **Chiedi di nuovo più tardi** | L'estensione Tasks, `io.modelcontextprotocol/tasks`. È un'estensione Beta a cui si aderisce esplicitamente, non parte del protocollo di base. Una chiamata restituisce un handle di task; poi si usano `tasks/get`, `tasks/update`, e `tasks/cancel`. | Nessun flusso mantenuto aperto. Ogni polling è una richiesta breve con una propria risposta. | Il client dichiara l'estensione. Il server decide, per ogni richiesta, se restituire un handle. | La richiesta di un altro chiamante `tasks/get` riceve `-32602`. Un `tasks/cancel` viene confermato mentre il task è ancora in corso `working`. | Conserva l'ID del task in un archivio persistente ed esegui il polling a `pollIntervalMs` finché il task non raggiunge uno stato terminale. | [Laboratorio sui task](../mcp-tasks/README.md#run-the-lab) |
| **Dimmi quando cambia il catalogo** | Nucleo `subscriptions/listen`, con filtri come `toolsListChanged` o `resourceSubscriptions`, una conferma e notifiche contrassegnate con l'ID della sottoscrizione. | Il flusso di risposta di lunga durata della richiesta di ascolto. | Il client, indicando i tipi di notifica che desidera. | Il flusso termina senza un `subscriptions/listen` risultato. Una modifica avvenuta mentre era interrotto non viene riprodotta. | Avvia di nuovo l'ascolto con un nuovo ID di richiesta, attendi la nuova conferma e poi rileggi ciò da cui dipendi. | [Laboratorio sulle sottoscrizioni](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Dimmi a che punto è questa richiesta** | Nucleo `notifications/progress`, abbinato a `progressToken` inviato dalla richiesta in `_meta`. | Il flusso di risposta di quella singola richiesta. | Il client, inviando un `progressToken`. Il server decide se segnalare l'avanzamento. | La risposta va persa dopo che l'avanzamento è arrivato a 2 su 2. Nulla riprende il flusso o recapita di nuovo la risposta. | Rileggi per conoscere l'esito oppure invia una nuova richiesta con un nuovo ID di richiesta. Per una scrittura, invia una chiave dell'operazione. | [Laboratorio sulle sottoscrizioni, flusso delle chiamate](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Puoi usarli insieme. Il laboratorio sulle sottoscrizioni mantiene aperto un flusso di ascolto
mentre chiama uno strumento che segnala l'avanzamento, e il client distingue i due
tramite `subscriptionId` e `progressToken`.

### Acquisisci e verifica le tracce

Ogni traccia di errore qui sotto proviene da un'esecuzione reale del codice server dei laboratori,
non da un esempio scritto a mano. [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) esegue
ogni scenario in un processo Python separato, registra ogni messaggio e simula
un errore. Da `05-AdvancedTopics/mcp-realtimestreaming/traces`, esegui:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` riesegue entrambi i laboratori e confronta una nuova acquisizione con i
dati di test salvati. Stampa `Checked 3 fixtures: a fresh capture of each lab matches.`
Esegui lo script senza `--check` per riscrivere i dati di test dopo una modifica al laboratorio.
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) legge solo i dati di test salvati, quindi
non richiede una rete. Termina con `Ran 19 tests` e `OK`, e ogni test è
denominato in base all'affermazione che verifica, ad esempio
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

Ogni estratto è condensato in una riga per messaggio:

- `->` indica un messaggio dal client al server, `<-` indica un messaggio dal server al client e `XX` è un messaggio del server
  eliminato dal relay di test.
- `#` Le righe mostrano ciò che l'app client ha visto o un passaggio eseguito dal laboratorio.
- Gli estratti omettono `jsonrpc`, la `_meta` (versione del protocollo per richiesta,
  le informazioni sul client e le funzionalità), gli hint della cache, i TTL, i timestamp dei task,
  `isError: false`, il contenuto `type`, e i campi di una risorsa `uri` e `mimeType` nei risultati di lettura. Omettono anche gli scambi
  e `server/discover` . Mantengono `tools/list`
  e l'ID della sottoscrizione. I dati di test `progressToken` contengono tutti i messaggi e
  verifica ogni riga degli estratti confrontandola con essi. `test_readme_excerpts_come_from_the_fixtures`
  ha tutti i messaggi

### Traccia di errore: chiedi di nuovo più tardi

Fonte: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
acquisita dal [laboratorio Python sui task](../mcp-tasks/solution/python/README.md)
tramite HTTP Streamable in memoria. Ogni coppia di `->` e `<-` corrisponde a un POST e alla relativa
risposta HTTP. Alice e Bob sono client separati, con i propri token bearer,
quindi ciascuno inizia dall'ID di richiesta 1 con `server/discover`. `<taskId>`
sostituisce l'ID casuale del task e il dato di test non registra mai l'header `Authorization`
.

```text
alice -> {"id":2,"method":"tools/call","params":{"name":"generate_report","arguments":{"topic":"quarterly incidents"}}}
alice <- {"id":2,"result":{"resultType":"task","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
bob   -> {"id":2,"method":"tasks/get","params":{"taskId":"<taskId>"}}
bob   <- {"id":2,"error":{"code":-32602,"message":"Failed to retrieve task: Task not found"}}
bob   #  HTTP 400
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
lab   #  advance the fake clock 1000 ms: the worker reaches its next step and sees the cancel
alice -> {"id":5,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":5,"result":{"resultType":"complete","taskId":"<taskId>","status":"cancelled","statusMessage":"Cancelled at the client's request."}}
```

**Cosa mostra:** un handle di task non è una credenziale e una conferma di annullamento
non indica che il lavoro sia terminato. Bob viene rifiutato e il task di Alice
rimane `working` finché un polling successivo non mostra `cancelled`.

In una risposta `tasks/get` , `resultType: "complete"` descrive la risposta stessa,
e `status` descrive il task. Queste regole provengono dalla
[specifica Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [Annullamento del task](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  «In caso di esito positivo, il server **DEVE** confermare la richiesta con un
  risultato vuoto». Lo stato osservabile del task "**PUÒ** rimanere `working` (o assumere un altro
  stato non terminale) dopo la conferma». «L'annullamento è
  **cooperativo**: La richiesta segnala l'intenzione e il server decide se
  e quando darvi seguito».
- [Considerazioni sulla sicurezza](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  «I server **DEVONO** eseguire controlli di autenticazione e autorizzazione per ogni richiesta
  relativa al task, per assicurarsi che il client abbia l'autorizzazione ad accedere al
  task».
- [Polling del task](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  «I client **DOVREBBERO** salvare gli ID dei task in un archivio persistente, così da poter riprendere il polling
  dopo un arresto anomalo o un riavvio».

Per un « `taskId`» non valido o inesistente, gli
[errori di protocollo](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
della specifica stabiliscono che «i server **DEVONO** restituire questo errore per `tasks/get`», ovvero `-32602`. La
specifica non definisce un errore per il task di un altro chiamante. Restituire lo stesso
`-32602` è la
[prassi](../mcp-tasks/README.md#practice-in-this-lab)del laboratorio, così un chiamante non può
scoprire se il task di qualcun altro esiste. La specifica consente inoltre al client di interrompere il polling dopo aver invocato
. Se l'esito è importante, continua a eseguire il polling: il lavoro può ancora terminare come `tasks/cancel`.
Traccia di errore: dimmi quando cambia il catalogo `completed`.

### Fonte:

subscriptions-catalog-changes.json
[acquisita dal](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
laboratorio sulle sottoscrizioni [tramite i flussi in memoria dell'SDK ufficiale, che trasportano gli stessi messaggi di](../../03-GettingStarted/19-subscriptions/README.md)
stdio.
, e `A`, `writer`sono tre connessioni client a un solo server e `B` a una sola bacheca. Gli ID di richiesta sono quelli dell'SDK e non è stato mascherato nulla.
Cosa mostra

```text
A      -> {"id":"listen-1","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
A      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 0, \"tasks\": []}"}],"resultType":"complete"}}
A      #  server-to-client stream closed before any subscriptions/listen result
A      #  app sees SubscriptionLost: subscription 'listen-1' ended without the server's graceful close; re-listen and refetch
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
writer <- {"id":1,"result":{"content":[{"text":"Added task 1: Missed during disconnect"}],"resultType":"complete"}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      -> {"id":2,"method":"tools/call","params":{"name":"drain_subscriptions","arguments":{}}}
B      <- {"id":2,"result":{"content":[{"text":"Asked every open subscription stream to close gracefully"}],"resultType":"complete"}}
B      <- {"id":"listen-2","result":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**il nuovo flusso di ascolto riceve un nuovo ID e una nuova:** conferma, ma non la modifica persa. Il client viene a conoscenza della modifica
solo rileggendo la bacheca, che è passata dalla
`Missed during disconnect` revisione 0 alla revisione 1.
Queste regole provengono dalla pagina

Subscriptions
[:](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
Conferma

- [«Il server](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  DEVE **inviare** come primo messaggio contenente l'ID della sottoscrizione in `notifications/subscriptions/acknowledged` in
  in base a `_meta` Chiusura regolare
  `io.modelcontextprotocol/subscriptionId`".
- [«un trasporto che si chiude senza il risultato di completamento indica una](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  disconnessione imprevista, che il client
  PUÒ **considerare un motivo per** riconnettersi». Su stdio, «il client
  DEVE **inviare nuovamente** per `subscriptions/listen` ristabilire le proprie sottoscrizioni: il server non conserva lo stato delle sottoscrizioni
  tra una riconnessione e l'altra».
  Nel nuovo flusso non viene recapitata di nuovo la modifica persa, quindi rileggere dopo

la nuova conferma è il modo in cui il client recupera le modifiche. Il laboratorio sottoscrive gli aggiornamenti di una sola
risorsa. I filtri
e `toolsListChanged`, `promptsListChanged`usano lo stesso flusso di ascolto, la stessa conferma e lo stesso
`resourcesListChanged` recupero, ma questa traccia non li mette alla prova.
Traccia di errore: dimmi a che punto è questa richiesta

### Fonte:

progress-request-status.json [acquisita dagli strumenti](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
e `import_tasks` del laboratorio sulle sottoscrizioni tramite `add_task` gli stessi flussi in memoria. La connessione
ha già il flusso di ascolto `C` aperto. Il relay elimina due risposte: il
`listen-1` risultato dopo `import_tasks` entrambe le notifiche di avanzamento e la risposta a una
richiesta con chiave. Il timeout di un secondo dell'SDK `add_task`segnala quindi
Cosa mostra `-32001`.

```text
C -> {"id":1,"method":"tools/call","params":{"name":"import_tasks","arguments":{"titles":["Plan","Build"]},"_meta":{"progressToken":1}}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":1,"total":2,"message":"Imported Plan"}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":2,"total":2,"message":"Imported Build"}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":1,"result":{"content":[{"text":"Imported 2 tasks"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":1,"reason":"timed out after 1s"}}
C -> {"id":2,"method":"resources/read","params":{"uri":"board://tasks"}}
C <- {"id":2,"result":{"contents":[{"text":"{\"revision\": 2, \"tasks\": [\"Plan\", \"Build\"]}"}],"resultType":"complete"}}
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**l'avanzamento è arrivato a 2 su 2, ma la risposta non è mai arrivata, quindi:** il risultato non è pervenuto
l'avanzamento comunicava al client che il lavoro era in corso, non come era terminato. Il client
scopre l'esito dell'import leggendo e riprova la scrittura come una nuova richiesta
(ID 4, non 3) con la stessa chiave dell'operazione, che il server non applica
due volte.

Queste regole derivano dalla specifica:

- [Changelog, modifica principale 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  «Le notifiche associate a una richiesta, come `notifications/progress` e
  `notifications/message` continuano a essere trasmesse sullo stream di risposta della
  richiesta a cui si riferiscono, non sullo stream `subscriptions/listen` ».
- [Changelog, modifica principale 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  «Se uno stream di risposta si interrompe, la richiesta in corso va persa; i client **DEVONO**
  inviarla nuovamente come nuova richiesta con un nuovo ID richiesta».
- [Avanzamento](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  «Le notifiche di avanzamento **DEVONO** interrompersi al completamento».
- [Annullamento](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  su stdio, «Il client **DEVE** inviare una `notifications/cancelled`
  notifica che fa riferimento all'ID richiesta». Su Streamable HTTP, «La chiusura dello stream di risposta
  SSE è il segnale di annullamento».

In questi stream in memoria, come su stdio, l'aggiornamento di ascolto e l'avanzamento
condividono un canale; `subscriptionId` e `progressToken` tienili separati. Su
Streamable HTTP, l'avanzamento viaggerebbe sullo stream di risposta SSE `tools/call` del POST.
È `-32001` il codice di timeout dell'SDK Python, non un errore della specifica:
il changelog lascia `-32000` a `-32019` discrezione dell'implementazione. L'argomento
`operation_key` è una prassi ingegneristica del laboratorio, non una funzionalità del protocollo
; vedi [sidecar di affidabilità](../../08-BestPractices/reliability-sidecars/README.md).

## Collegare Kafka o Pulsar dietro uno strumento

Mantieni il server MCP standard come interfaccia pubblica e usa internamente un
consumer del broker. Per Kafka, definisci l'autorizzazione per partizione degli argomenti,/la proprietà dei gruppi di consumer, il commit degli offset e la gestione dei duplicati. Per Pulsar,
definisci il tipo di sottoscrizione, gli ack, i nack e la
policy di ridistribuzione. Non usare un argomento o una sottoscrizione forniti dal modello per aggirare
una allowlist.
Limita le code interne e usa il backpressure invece di una memoria illimitata.

Propaga le scadenze e l'annullamento, e chiudi i consumer durante la pulizia
del ciclo di vita. Separa la conferma di ricezione dall'elaborazione riuscita.
Registra un checkpoint sicuro solo dopo che l'invariante applicativo è soddisfatto.
Né MCP né un broker rendono automaticamente un effetto collaterale esattamente una volta.
Per l'IoT, usa l'ora dell'evento e tollera le letture in ritardo. Per le decisioni finanziarie o operative,

non equiparare la bassa latenza alla correttezza; definisci policy per i dati obsoleti e
fuori sequenza. Per l'analisi, separa i carichi di lavoro di replay
e backfill da/quelli delle richieste interattive e proteggi le quote condivise.
Verificare limiti e prove

## Sostituisci il produttore sintetico di osservazioni con un broker sotto il tuo controllo, mantenendo

l'interfaccia dello strumento limitata. Verifica gli eventi duplicati e fuori sequenza, il guasto del consumer,
un cursore scaduto, l'annullamento e una coda interna piena. Misura
sia l'età degli eventi end-to-end sia la latenza delle richieste.
L'esempio locale verifica il confine MCP; non dimostra una connessione reale a

Kafka
o Pulsar, replay persistente, distribuzione cloud, throughput o una/piattaforma completa di elaborazione degli eventi. Verifica questi aspetti con broker predisposti.
Le tracce degli errori usano trasporti in memoria e un orologio fittizio. Non mostrano

una vera interruzione di rete, uno stream di risposta Streamable HTTP che si interrompe a metà
dell'avanzamento né il laboratorio C
Tasks.# Verifica e riepilogo

## Lo stream di avanzamento di una chiamata a uno strumento è una sottoscrizione persistente a un broker?

No. Appartiene a quella richiesta; il replay persistente e i checkpoint sono questioni separate
dell'applicazione e del broker. L'esempio locale elabora un batch sintetico limitato,
non eventi in tempo reale.
Un server ha confermato la ricezione del tuo

. Il lavoro è terminato? Non `tasks/cancel`necessariamente. L'annullamento è cooperativo, quindi continua a interrogare se l'esito
è importante. E se il tuo stream di ascolto si interrompe, ascolta di nuovo e rileggi: il nuovo
stream non riprodurrà ciò che ti sei perso.
Prossimi passi

## Precedente

**ricerca sul web:** [Successivo](../web-search-mcp/README.md) ·
**ricerca web in tempo reale:** [ricerca web in tempo reale](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->