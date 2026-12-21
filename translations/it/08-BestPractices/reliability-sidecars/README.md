# Retry sicuri per gli strumenti MCP: un modello di sidecar per l'affidabilità

Una risposta mancante non significa che l'azione non sia stata eseguita. Uno strumento per i ticket di supporto
può creare un ticket `T-0001` e poi perdere la connessione prima che il client
veda il risultato. Se il client riprova alla cieca, potrebbe creare `T-0002`.

Questa lezione mostra come riconoscere questo esito incerto, mantenere un'identità stabile
per l'azione prevista e controllare il sistema dei ticket prima di riprovare.
L'esercizio Python incluso viene eseguito localmente con la libreria standard
e SQLite.

> Questa lezione fa riferimento alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Livello:** Intermedio. **Durata:** 60–120 minuti, esclusi configurazione e download.
Questo ramo facoltativo segue le [best practice per lo sviluppo MCP](../README.md);
e completa prima la consultazione dei documenti. È necessario saper leggere Python,
eseguire comandi e riconoscere strumenti MCP e oggetti JSON. Non serve un account cloud
né una chiave API per un modello.

## Obiettivi di apprendimento

Al termine di questa lezione, saprai:

- spiegare perché una risposta persa non dimostra che una scrittura non sia riuscita;
- distinguere una chiave operazione da un ID di richiesta, attività o ticket;
- usare i test forniti per confrontare un nuovo tentativo alla cieca con uno protetto;
- decidere quando riconciliare un risultato e quando fermarsi invece di riprovare;
- distinguere il recupero a livello di protocollo per attività, sottoscrizioni e avanzamento
  dal recupero del tuo sidecar.

## Perché un timeout significa «esito sconosciuto»

Supponiamo che il client chiami `create_support_ticket` con la chiave operazione
`op-login-ticket-0001`. Una chiave operazione è un identificatore stabile per una singola
azione prevista, riutilizzato se quell'azione deve essere ripetuta:

```mermaid
sequenceDiagram
    participant Client
    participant Tool as MCP tool
    participant Store as Operation store
    participant Tickets as Ticket system

    Client->>Tool: Create (op-login-ticket-0001)
    Tool->>Store: Claim key
    Store-->>Tool: Claimed
    Tool->>Tickets: Create ticket
    Tickets-->>Tool: Committed T-0001
    Tool--xClient: Reply lost
    Client->>Tool: Retry same key
    Tool->>Store: Read claim
    Tool->>Tickets: Find by key
    Tickets-->>Tool: Found T-0001
    Tool->>Store: Save verified result
    Tool-->>Client: Return T-0001
```

La connessione si interrompe dopo che il ticket è stato registrato, ma prima che arrivi il risultato.
Il client sa soltanto che manca la risposta. Non sa se manca anche il
ticket. Riutilizzando la chiave operazione, lo strumento può trovare e restituire il risultato
`T-0001` invece di crearne uno `T-0002`.

## A cosa serve un sidecar per l'affidabilità

Un sidecar per l'affidabilità è codice applicativo che conserva lo stato di recupero accanto a uno
strumento. Può essere una libreria, un middleware, un servizio basato su database o semplicemente
parte dell'implementazione dello strumento. Non deve necessariamente essere un processo separato
e non è una funzionalità del protocollo MCP.

Il sidecar svolge quattro compiti:

1. salvare l'azione prevista prima di chiamare il sistema esterno;
2. consentire a un solo worker di acquisire quell'azione;
3. memorizzare uno stato sufficiente per riprendersi dopo un arresto anomalo; e
4. controllare il sistema esterno quando l'esito è incerto.

In MCP `2026-07-28`, MCP non dispone di una sessione a livello di
protocollo, quindi la chiave operazione è un normale argomento dello strumento
supportato da uno stato applicativo persistente. Lo stesso modello funziona anche con versioni
precedenti di MCP.

## Quattro ID che risolvono problemi diversi

Questi identificatori sono correlati, ma non sono intercambiabili:

| Identificatore | Che cosa identifica | Sopravvive a un nuovo tentativo? |
| --- | --- | --- |
| ID JSON-RPC | Una richiesta e la relativa risposta | No; usa un nuovo ID di richiesta |
| ID attività MCP | Un'attività di lunga durata | Sì; conservalo per le interrogazioni |
| Chiave operazione | Una singola azione prevista | Sì; riutilizzala per quell'azione |
| ID ticket | Il risultato memorizzato | Sì; restituiscilo dopo la verifica |

Le notifiche di avanzamento e il contesto di tracciamento aiutano a osservare una richiesta.
La cancellazione chiede di interrompere il lavoro. Nessuno di questi elementi impedisce la creazione di un ticket duplicato.

## Implementare la protezione

Crea la chiave operazione prima della prima chiamata allo strumento e salvala insieme al
flusso di lavoro. Ogni tentativo di creare lo stesso ticket previsto usa la stessa chiave:

```json
{
  "operation_key": "op-login-ticket-0001",
  "title": "Cannot sign in"
}
```

Un ticket previsto diverso richiede una nuova chiave. In produzione, genera un valore opaco
e non indovinabile invece di inserire nella chiave i dati del cliente.

Ecco una definizione proposta di strumento MCP per un adattatore basato sull'helper.
L'esercizio seguente chiama normali metodi Python: non registra questa
definizione, non convalida questi schemi e non espone un endpoint MCP wire.

```json
{
  "name": "create_support_ticket",
  "title": "Create support ticket",
  "description": "Creates or recovers one support ticket for an operation key.",
  "inputSchema": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "properties": {
      "operation_key": {
        "type": "string",
        "minLength": 16,
        "maxLength": 128,
        "description": "Stable key reused for the same intended action."
      },
      "title": {
        "type": "string",
        "minLength": 1,
        "maxLength": 200
      }
    },
    "required": ["operation_key", "title"],
    "additionalProperties": false
  },
  "outputSchema": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "properties": {
      "ticket_id": {
        "type": "string"
      },
      "operation_key": {
        "type": "string"
      },
      "status": {
        "type": "string",
        "const": "verified"
      }
    },
    "required": ["ticket_id", "operation_key", "status"],
    "additionalProperties": false
  }
}
```

L'identità del chiamante autenticato proviene dal contesto del server, non dall'input dello strumento
fornito dal modello. Definisci l'ambito di ogni operazione memorizzata in base a:

- quel chiamante, tenant o account di servizio;
- il nome e la versione dello strumento; e
- un hash degli input normalizzati che definiscono l'azione esterna.

L'hash dell'input risponde a una semplice domanda: «Questo nuovo tentativo richiede lo stesso
ticket?» Se la chiave appartiene già a un titolo diverso, rifiuta la chiamata.
Restituire un risultato precedente per un input modificato nasconderebbe un errore di contratto.

Salva la richiesta con un'unica operazione atomica sul database. «Atomica» significa che due worker
non possono osservare entrambi un record vuoto e diventare entrambi proprietari. Un lock locale al
processo non basta se un'altra istanza del server può ricevere il nuovo tentativo.

Il flusso di lavoro crea la chiave mentre l'azione è `planned`. L'esempio poi
salva questi stati:

- `claimed`: un worker ha riservato l'operazione;
- `completed`: il sistema dei ticket ha restituito un risultato; e
- `verified`: una lettura dal sistema dei ticket conferma il risultato.

Un arresto anomalo può lasciare lo stato memorizzato su `claimed` anche dopo che il ticket è stato
creato. Considera incerta ogni richiesta non terminale finché non ci sono prove esterne
che chiariscano l'esito. Non presumere che `claimed` significhi «non è successo nulla».

## Recupera prima di riprovare

Quando una chiamata allo strumento non riesce, stabilisci che cosa sai prima di inviare un'altra
scrittura esterna:

```mermaid
flowchart TD
    A[Tool call failed] --> B{Before the external call?}
    B -- Yes --> C[Fix the cause; retry only when appropriate]
    B -- No or unsure --> D[Check the ticket system]
    D --> E{What was found?}
    E -- One match --> F[Verify and return it]
    E -- Proven absent --> G{Is another attempt safe?}
    G -- Yes --> H[Retry with the same key]
    G -- No --> I[Stop for review]
    E -- Unknown/conflict --> I
```

Un errore di convalida prima della chiamata all'API dei ticket è un fallimento certo.
Non ripetere lo stesso input non valido: correggilo prima. Se la correzione modifica
il ticket previsto, crea una nuova chiave per la nuova azione.

Se la richiesta potrebbe aver raggiunto il sistema dei ticket, riconciliala prima.
Riconciliare significa confrontare la richiesta salvata con il record autorevole del ticket.
Restituisci il ticket esistente se trovi esattamente un record corrispondente.
Riprova solo quando è certo che il ticket non esista e il contratto del sistema a valle
rende sicuro un altro tentativo.

«Non trovato» non è sempre una prova conclusiva. Un provider con una ricerca a consistenza
eventuale potrebbe richiedere un'attesa limitata e un altro controllo. Se non è possibile
cercare nel sistema, i risultati sono contraddittori o non è possibile deduplicare in sicurezza
un altro tentativo, fermati e segnala `outcome unknown`. Fermarsi in questo caso è talvolta detto
«fail closed»: il flusso di lavoro rifiuta di fare supposizioni.

## Prove, attività e cancellazione

Una risposta dello strumento indica ciò che lo strumento ha riportato. Un checkpoint salvato indica ciò che il
flusso di lavoro ha registrato. La prova più solida proviene dal sistema che gestisce il
risultato: in questo esempio, una lettura dal sistema dei ticket che trova esattamente un
ticket corrispondente.

Adegua le prove al rischio. L'ID di un messaggio del provider può bastare per una
notifica a basso rischio. Pagamenti, distribuzioni e azioni distruttive potrebbero
richiedere prove sullo stato del provider, sul registro contabile o una revisione manuale.

L'estensione MCP Tasks integra questo modello per le operazioni di lunga durata. Un ID attività
consente al client di riprendere le interrogazioni dopo una disconnessione, ma non identifica
né deduplica il ticket stesso. Quando si usa Tasks, le identità sono collegate
in questo modo:

```text
operation key -> Task ID -> ticket ID -> verification evidence
```

La cancellazione è cooperativa, non annulla l'azione. Il ticket potrebbe comunque essere creato
dopo la conferma della cancellazione, quindi un esito incerto richiede ancora una
riconciliazione.

## Recuperare da ogni modalità di attesa

Un sidecar risponde a una domanda: la mia scrittura è stata eseguita? MCP 2026-07-28 offre al
client altri tre modi di attendere il lavoro, ciascuno con modalità di errore diverse. Nessuno
risponde a quella domanda al posto tuo:

| Modello | Meccanismo MCP | Flusso utilizzato | Chi lo avvia | Che cosa succede in caso di errore | Che cosa fa il client dopo | Laboratorio |
| --- | --- | --- | --- | --- | --- | --- |
| **Chiedi di nuovo più tardi** | L'estensione Tasks, `io.modelcontextprotocol/tasks`: un'estensione Beta a cui si aderisce, non parte del protocollo di base. Una chiamata restituisce un ID attività da interrogare con `tasks/get`. | Nessun flusso mantenuto aperto. Ogni interrogazione è una richiesta a sé. | Il client dichiara l'estensione. Il server decide, per ogni richiesta, se restituire un'attività. | Una richiesta `tasks/cancel` viene confermata mentre l'attività è ancora in `working`. | Conserva l'ID attività insieme alla chiave operazione. Dopo una cancellazione, riconcilia prima di scrivere di nuovo. | [Laboratorio Tasks](../../05-AdvancedTopics/mcp-tasks/README.md#run-the-lab) |
| **Avvisami quando cambia il catalogo** | Di base `subscriptions/listen`. | Il flusso di risposta di lunga durata della richiesta di ascolto. | Il client, indicando i tipi di notifica che desidera. | Il flusso termina senza un risultato. Le modifiche avvenute durante l'interruzione non vengono riprodotte. | Avvia di nuovo l'ascolto con un nuovo ID di richiesta, poi rileggi il record da cui dipendi. | [Laboratorio sulle sottoscrizioni](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Dimmi come procede questa richiesta** | Di base `notifications/progress` per la richiesta `progressToken`. | Il flusso di risposta di quella richiesta. | Il client, inviando un `progressToken`. Il server decide se inviare aggiornamenti. | La risposta viene persa dopo l'esecuzione della scrittura. | Invia una nuova richiesta con un nuovo ID di richiesta e la **stessa** chiave operazione. | [Laboratorio sulle sottoscrizioni](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Tieni distinti i due livelli:

- **I meccanismi del protocollo** determinano quale richiesta, flusso o handle usare dopo.
  Una risposta persa non può essere ripresa: «Un flusso di risposta interrotto perde la
  richiesta in corso; i client **DEVONO** inviarla di nuovo come nuova richiesta con un nuovo
  ID» ([registro delle modifiche](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes)).
  Per continuare a ricevere modifiche dopo l'interruzione di un flusso di ascolto, ne apri uno nuovo,
  mentre un ID attività ti consente di riprendere le interrogazioni.
- **Il recupero locale del sidecar** è una pratica ingegneristica: la chiave operazione, la richiesta
  atomica, la riconciliazione con il sistema di riferimento e l'arresto quando
  l'esito è sconosciuto. Solo questo livello impedisce che un nuovo tentativo crei un
  `T-0002`. Viene eseguito nel tuo codice, qualunque cosa faccia il protocollo.

Le tracce qui sotto provengono da esecuzioni reali dei laboratori su trasporti in memoria, quindi
non mostrano una vera interruzione di rete. La
[lezione sullo streaming in tempo reale](../../05-AdvancedTopics/mcp-realtimestreaming/README.md#ask-again-later-tell-me-when-it-changes-or-tell-me-how-its-going)
mostra ciascuna traccia per intero, con i comandi per acquisirle e verificarle.
Ogni estratto mostra una riga per messaggio, con `->` per client-server, `<-`
per server-client, `XX` per una risposta scartata dal relay di test e `#` per ciò che
ha visto l'app client. Gli estratti omettono `jsonrpc`, i metadati delle richieste e
alcuni campi dei risultati; la lezione elenca tutte le omissioni.

### Una conferma di cancellazione non annulla l'azione

Da [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
dove `<taskId>` nasconde un ID casuale:

```text
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
```

**Che cosa mostra:** il server ha confermato la cancellazione e l'interrogazione successiva ha comunque
mostrato `working`. La
[specifica Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation)
dice che lo stato "**PUÒ** rimanere `working` (o restare in un altro stato non terminale)
dopo la conferma e **PUÒ** infine raggiungere uno stato terminale diverso da
`cancelled` se il lavoro è terminato prima che la cancellazione potesse avere effetto». Se
quel lavoro fosse una scrittura di un ticket, dovresti comunque riconciliarla.

### Una modifica persa non viene riprodotta

Da [subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
dopo che la connessione `A`del flusso di ascolto `listen-1` si è interrotta:

```text
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**Che cosa mostra:** il nuovo flusso ha un nuovo ID e una nuova conferma, ma
la scrittura avvenuta mentre non c'era alcun flusso aperto si ottiene solo tramite la lettura.
Considera una notifica come un'indicazione a leggere il sistema di riferimento, non come un
registro delle modifiche.

### Una risposta persa richiede la stessa chiave operazione

Da [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
dove il relay di test scarta la risposta a una richiesta con chiave `add_task`:

```text
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**Che cosa mostra:** questa è la `T-0001` sequenza in messaggi MCP reali. La scrittura
è stata eseguita prima che la risposta andasse persa. Il nuovo tentativo è una nuova richiesta (con ID 4) e la stessa
chiave operazione, quindi il server restituisce l'esito originale invece di aggiungere una
seconda attività. `-32001` è il codice di timeout dello SDK Python, non un errore della specifica.

## Esegui l'esercizio con iniezione dei guasti

L'esempio usa due file SQLite: uno rappresenta l'archivio delle operazioni e l'altro
rappresenta il sistema esterno dei ticket. Non c'è una transazione che coinvolga
entrambi i file. Il guasto viene simulato dopo il commit del ticket, ma prima che il
sidecar registri il completamento.

Il metodo Python diretto accetta `caller_id` come sostituto del contesto del server
. Non aggiungere `caller_id` allo schema dell'input MCP controllato dal modello
.

Prevedi il risultato prima di eseguire i test:

| Percorso | Risultato dopo il nuovo tentativo | Numero di ticket |
| --- | --- | --- |
| Nuovo tentativo alla cieca | Crea `T-0002` dopo aver perso la risposta per `T-0001` | 2 |
| Nuovo tentativo protetto | Trova e restituisce `T-0001` | 1 |

Installa Python 3.13 con il suo modulo standard `sqlite3` modulo. Dalla radice del repository
esegui:

```bash
cd 08-BestPractices/reliability-sidecars/python
python -m unittest discover -p "test_*.py" -v
```

Su Windows, gli stessi comandi funzionano in PowerShell; se necessario, sostituisci
`python` con `py -3.13`. Il comando termina con `Ran 6 tests` e `OK`.
Crea file SQLite temporanei e li rimuove al termine dei test.

Se Python non viene trovato, installa Python 3.13 e riapri il terminale. Se il
comando segnala `No module named 'sqlite3'`, usa un'installazione di Python che
includa SQLite. Se non vengono trovati test, verifica che la directory corrente sia
`08-BestPractices/reliability-sidecars/python` e riesegui il comando.

I sei test mostrano che:

1. un nuovo tentativo alla cieca crea un duplicato;
2. la perdita della risposta seguita da un riavvio recupera un ticket da un'acquisizione persistente;
3. un nuovo tentativo verificato riutilizza il risultato salvato;
4. un input modificato o prove esterne in conflitto vengono rifiutati;
5. un'acquisizione esistente senza prove esterne si arresta in sicurezza; e
6. le acquisizioni concorrenti ammettono un solo titolare senza regredire un risultato verificato.

Apri l'esempio:

- [Implementazione Python](../../../../08-BestPractices/reliability-sidecars/python/reliability_sidecar.py)
- [Test deterministici](../../../../08-BestPractices/reliability-sidecars/python/test_reliability_sidecar.py)

Traccia `test_guarded_retry_reconciles_after_response_loss` nel file di test:
individua dove la prima chiamata perde la risposta, dove il sidecar riavviato
riutilizza la chiave e le asserzioni relative al numero di ticket e allo stato finale. Confrontalo
con `test_naive_retry_repeats_a_committed_effect`. Poi spiega perché una nuova
chiave per la stessa azione vanificherebbe la protezione.

Verifica la tua spiegazione: la prima chiamata lascia una `claimed` registrazione
persistente dopo la creazione del ticket. Il sidecar riavviato trova il ticket tramite la
stessa chiave, restituisce `T-0001`e registra `verified`; il numero di ticket rimane
uno. Una nuova chiave identifica un'operazione diversa e non può recuperare quell'acquisizione.

Ora traccia `test_existing_claim_without_evidence_does_not_repeat_effect` e
`test_same_key_with_different_input_is_rejected`. Per ciascuno, annota lo
stato memorizzato o l'input modificato, l'eccezione generata e se viene creato un secondo
ticket. Confronta i tuoi appunti con le asserzioni: un'acquisizione incerta
genera `OperationInProgress`, un input modificato genera `OperationKeyConflict`,
e nessuno dei due casi giustifica la creazione di un altro ticket. Anche il test dei conflitti
verifica che prove esterne non corrispondenti generino `ReconciliationConflict`.

Infine, abbozza come la tua operazione di scrittura potrebbe cercare la
registrazione della destinazione tramite una chiave operativa. Se la destinazione non può stabilire se ha
confermato l'azione, descrivi come segnalerai l'esito incerto a un
operatore invece di tirare a indovinare.

L'esempio omette intenzionalmente le lease per le acquisizioni obsolete. Una politica di subentro in produzione
richiede una lease con durata limitata, un trasferimento atomico della titolarità e un'ulteriore verifica esterna
prima dell'esecuzione.

## Implementazione facoltativa della community

Agent Enhancer Utilities è un'implementazione community di questo
modello a livello applicativo. Il suo pianificatore seleziona un approccio di ripristino, mentre il suo
checkpoint registra gli stati di acquisizione e di risultato incerto. Lo strumento di dominio o il server MCP
esegue comunque e verifica l'azione reale. Questo servizio non fa
parte della specifica MCP e non è necessario per questa lezione.

| Concetto della lezione | Componente di Agent Enhancer | Limite importante |
| --- | --- | --- |
| Piano di ripristino | `workflow-guard-planner` | Non chiama lo strumento di dominio |
| Acquisizione e ripristino | `workflow-checkpoint` | `external_proof` rimane `false` |
| Riproduzione esatta del sidecar | `lab.invoke_tool` | Usa una chiave di idempotenza separata |
| Verifica l'azione reale | Ricerca sulla destinazione/lettura di verifica | È di competenza dell'MCP di dominio |

Per ripetere esattamente una chiamata del sidecar, `lab.invoke_tool` accetta una chiave esterna
`idempotency_key`. Tale chiave identifica l'invocazione del sidecar; non è la chiave
aziendale `operation_key` usata per il ticket.

Il contratto pubblico contrassegnato e un esempio opzionale in rete sono disponibili
qui:

- [Contratto del Reliability Sidecar v1](https://github.com/artiehinz/Agent-Enhancer-Utilities/blob/v1.6.0/docs/RELIABILITY_SIDECAR_CONTRACT_V1.md)
- [Esempio di pianificatore e dominio simulato](https://github.com/artiehinz/Agent-Enhancer-Utilities/tree/v1.6.0/examples/reliability-sidecar)

Questi link illustrano il modello applicativo. Non affermano che il
servizio ospitato sia conforme a MCP `2026-07-28`e lo stato del checkpoint non costituisce mai
una prova esterna del ticket.

## Checklist per la produzione

- [ ] Crea e salva la chiave operativa prima del primo tentativo esterno.
- [ ] Associa la chiave al chiamante, alla versione dello strumento e all'hash dell'input normalizzato.
- [ ] Rifiuta input modificati con una chiave già esistente.
- [ ] Ammetti un solo titolare tramite un'operazione atomica sull'archivio condiviso.
- [ ] Inoltra la chiave al provider a valle quando supporta l'idempotenza.
- [ ] Riconcilia gli esiti incerti prima di un'altra scrittura.
- [ ] Conserva i risultati verificati e le prove per l'intera finestra dei nuovi tentativi.
- [ ] Interrompi l'operazione per una revisione quando non è possibile stabilire in sicurezza l'esito esterno.

## Riepilogo e passaggi successivi

Un timeout lascia sconosciuto l'esito di una scrittura. Mantieni stabile la chiave operativa,
verifica la registrazione della destinazione e fermati se le prove mancano o sono
in conflitto. L'esempio locale dimostra il ripristino a livello applicativo, non un endpoint MCP
né un'implementazione completa per la produzione.

Precedente: [Buone pratiche per lo sviluppo MCP](../README.md).
Successivo: [Casi di studio](../../09-CaseStudy/README.md).

## Riferimenti

- [Specifica MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28)
- [MCP `2026-07-28` indicazioni sugli strumenti](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [Estensione MCP Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
- [MCP `2026-07-28` sottoscrizioni](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
- [MCP `2026-07-28` annullamento](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation)
- [MCP `2026-07-28` registro delle modifiche](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Specifica JSON-RPC 2.0](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->