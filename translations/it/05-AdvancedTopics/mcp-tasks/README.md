# Estensione Tasks: restituisci un task, non una promise

Questa lezione è basata su [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Alcune chiamate agli strumenti richiedono più tempo di quanto un client dovrebbe attendere. Con l'estensione Tasks,
un server può rispondere a una `tools/call` con un handle di task invece di
un risultato. Il client salva quell'handle, si disconnette e lo richiede di nuovo più tardi.
Può richiederlo anche dopo il riavvio.

Immagina un task come il biglietto del guardaroba. Consegni il cappotto e ricevi un
biglietto invece di aspettare allo sportello. Puoi andartene, tornare con solo
il biglietto e chiedere se il cappotto è pronto. Il biglietto, però, non dimostra che
il cappotto sia tuo, quindi l'addetto verifica comunque la tua identità.

> [!IMPORTANT]
> Tasks è un'estensione ufficiale di MCP, **non**, fa parte del protocollo di base. La
> [panoramica delle estensioni](https://modelcontextprotocol.io/extensions/overview)
> la indica come **Beta**, nel percorso verso Core (verificato il 2026-12-04; la pagina
> non indica una data per il passaggio). I client e i server la usano solo dopo
> averla negoziata. Python SDK 2.3.0 non include un'implementazione di Tasks.
> Gli unici tipi di task disponibili sono quelli sperimentali precedenti del 2025-11-25. Questo laboratorio
> implementa direttamente il contratto wire dell'estensione, usando gli hook
> delle estensioni dell'SDK: `Extension` e `MethodBinding` sul server, e `ClientExtension`
> e `ResultClaim` sul client.

## Obiettivi di apprendimento

- Attivare esplicitamente `io.modelcontextprotocol/tasks` per ogni richiesta e dimostrare che un
  server non usa mai Tasks per un client che non l'ha attivato.
- Gestire entrambe le forme di risultato di uno strumento: un `CallToolResult` e
  un `CreateTaskResult` con `resultType: "task"`.
- Salvare un handle di task, riavviare il client e il server e interrogare lo stesso
  handle fino al completamento con `tasks/get`.
- Rispettare l'intervallo di polling suggerito dal server `pollIntervalMs`, ripiegando su un backoff
  con jitter quando il server non ne suggerisce uno.
- Rispondere a una richiesta di input durante l'esecuzione del task con `tasks/update`.
- Leggere i risultati e gli errori terminali e trattare `tasks/cancel` come una richiesta
  anziché come una garanzia.
- Negare l'accesso a un handle di task a un chiamante diverso.
- Applicare le regole generali di negoziazione delle estensioni definite da SEP-2133 a qualsiasi
  estensione, non solo a Tasks.

## Prerequisiti

Completare [le richieste senza stato](../../03-GettingStarted/17-stateless-core/README.md),
[le richieste con più round trip](../../03-GettingStarted/18-multi-round-trip/README.md),
e [le funzionalità avanzate del protocollo](../mcp-protocol-features/README.md). La
lezione sulle richieste con più round trip spiega `inputRequests` e `inputResponses`, che
Tasks riutilizza.

| Linguaggio | Runtime | SDK fissato | Istruzioni |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Soluzione Python](solution/python/README.md) |

Non sono necessarie risorse cloud né credenziali per i modelli. La demo usa il
trasporto stdio. I test eseguono anche il server su Streamable HTTP, in
memoria, con due chiamanti demo. Prevedi circa 60-75 minuti.

## Quando usare un task

Diverse funzionalità MCP riguardano richieste che richiedono tempo. Rispondono a domande diverse.
domande.

| Meccanismo | La domanda a cui risponde | Durata |
| --- | --- | --- |
| Notifiche di avanzamento | «Come procede questa richiesta?» | Solo finché il flusso di risposta della richiesta è aperto. Vedi [le funzionalità avanzate del protocollo](../mcp-protocol-features/README.md#progress-and-cancellation). |
| Sottoscrizioni | «Avvisami quando cambia il catalogo.» | Solo finché un `subscriptions/listen` flusso è aperto. Vedi [le sottoscrizioni](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | «Lo richiederò più tardi.» | Il server conserva lo stato del task, che quindi sopravvive a una disconnessione, fino alla scadenza del TTL. |
| Chiave di idempotenza o chiave dell'operazione | «L'hai già fatto?» | Finché l'applicazione la conserva. È una scelta progettuale dell'applicazione, non una funzionalità MCP. |

Una chiave di idempotenza impedisce che una chiamata ripetuta ripeta un effetto collaterale. Un ID di processo
che uno strumento restituisce come testo è solo contenuto in un normale risultato. In entrambi i
casi, un client MCP generico non può interrogare l'esito e il server non
restituisce `resultType: "task"`. Con Tasks, il protocollo stesso definisce l'handle, il metodo di polling, lo scambio di input e gli stati terminali, così
qualsiasi client che supporta l'estensione può seguire il task.
qualsiasi client che supporta l'estensione può seguire il task.

## Negoziare un'estensione

Le estensioni seguono le stesse regole, indipendentemente da quale si usi. La
[pagina sul versionamento](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
afferma:

- Gli identificatori delle estensioni **DEVONO** seguire le regole di denominazione delle `_meta` chiavi, con un prefisso
  obbligatorio. Un identificatore come `tasks` da solo non è valido.
- Se una parte supporta un'estensione e l'altra no, la parte che la supporta
  DEVE **o** tornare al comportamento del protocollo di base oppure rifiutare la
  richiesta con un errore appropriato.
- Le estensioni **DOVREBBERO** documentare il comportamento di fallback previsto.

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) specifica inoltre che
il prefisso del fornitore **DOVREBBE** essere un nome di dominio invertito, ad esempio
`io.modelcontextprotocol` o `com.example`. Le estensioni ufficiali usano il prefisso
`io.modelcontextprotocol` .

In 2026-07-28 non c'è un handshake, quindi la negoziazione avviene a ogni richiesta.
Un client dichiara l'estensione nella richiesta, in `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

Il server annuncia lo stesso identificatore in `capabilities.extensions` nel
suo `server/discover` risultato. Il valore `{}` significa «supportato, senza impostazioni».

Questo laboratorio documenta il comportamento di fallback nel modo seguente:

| Il client non dichiara Tasks e chiama... | Il server... | Motivo |
| --- | --- | --- |
| `generate_report` | Esegue il report in modo sincrono e restituisce un normale risultato completo. | Tornare al comportamento di base funziona, quindi il server si adatta con eleganza. |
| `generate_report` con `require_approval: true` | Restituisce l'errore `-32021` con `data.requiredCapabilities.extensions`. | L'approvazione durante l'esecuzione richiede un task, quindi il server deve rifiutare la richiesta. |
| `tasks/get`, `tasks/update`, oppure `tasks/cancel` | Restituisce l'errore `-32021`. | La specifica Tasks lo richiede per i client che non hanno dichiarato l'estensione. |

Anche l'SDK applica la regola del prefisso. Definire una sottoclasse `Extension` di
con un identificatore senza prefisso genera un `TypeError` non appena Python legge la
classe.

## Come funziona un task

```mermaid
sequenceDiagram
    autonumber
    participant C1 as Client, first run
    participant S as Server
    participant DB as SQLite task store
    participant C2 as Client, after restart

    C1->>S: tools/call generate_report, _meta declares io.modelcontextprotocol/tasks
    S->>DB: Insert the task and its owner, then commit
    S-->>C1: resultType task, taskId, status working, pollIntervalMs 250
    C1->>C1: Save handle.json and exit
    C2->>S: tasks/get with taskId, Mcp-Name header set to taskId
    S->>DB: Load the task for this caller only
    S-->>C2: status input_required, inputRequests approval-1
    C2->>S: tasks/update with inputResponses approval-1
    S-->>C2: Empty acknowledgment
    C2->>S: tasks/get with taskId
    S-->>C2: status completed, result holds the CallToolResult
```

Un task si trova sempre in uno di cinque stati.

| Stato | Terminale | Cosa `tasks/get` include |
| --- | --- | --- |
| `working` | No | `pollIntervalMs` quando il server ne suggerisce uno |
| `input_required` | No | `inputRequests`, contenente ogni richiesta in sospeso |
| `completed` | Sì | `result`, il risultato della richiesta originale, anche quando ha `isError: true` |
| `failed` | Sì | `error`, l'errore JSON-RPC che ha terminato il task |
| `cancelled` | Sì | Nessun elemento aggiuntivo |

## Eseguire il laboratorio

Configura la [soluzione Python](solution/python/README.md), quindi esegui questo comando da
`solution/python`:

```powershell
python -W error client.py
```

Il client avvia tre processi server separati tramite stdio. Tutti e tre usano
lo stesso file SQLite. Vedrai un output simile al seguente:

```text
1. Call without opting in to Tasks
2. Call with Tasks, save the handle, and disconnect
3. New client and new server process resume from the saved handle
  input requested (approval-1): Publish the report on 'quarterly incidents'? -> approve
{
  "protocolVersion": "2026-07-28",
  "withoutExtension": {
    "resultType": "complete",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  },
  "approvalWithoutExtension": {
    "code": -32021,
    "message": "Client did not declare required extension 'io.modelcontextprotocol/tasks'"
  },
  "handle": {
    "resultType": "task",
    "status": "working"
  },
  "resumed": {
    "status": "completed",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  }
}
```

| Output | Cosa mostra |
| --- | --- |
| `protocolVersion` | Il client e il server hanno usato 2026-07-28. |
| `withoutExtension` | Senza attivare l'estensione, lo stesso strumento ha restituito un normale risultato. Non è stato creato alcun task. |
| `approvalWithoutExtension` | Una chiamata che non può terminare senza un task è stata rifiutata con `-32021`. |
| `handle` | Dopo aver attivato l'estensione, il server ha restituito un handle di task. Il client l'ha salvato e si è disconnesso. |
| `input requested` | Un nuovo client, che comunicava con un nuovo processo server, ha interrogato l'handle salvato e ha scoperto che il task richiedeva un'approvazione. |
| `resumed` | Dopo l'approvazione, il task è stato completato con lo stesso testo del report. |

### Leggere la traccia wire

È salvata una esecuzione su Streamable HTTP in
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
Mostra otto scambi: `server/discover`, la `tools/call` che restituisce un
task, quattro `tasks/get` poll, una `tasks/update`, e infine la `tasks/get`.
Ogni richiesta contiene `io.modelcontextprotocol/protocolVersion: 2026-07-28`
in `_meta`. Gli ID dei task sono sostituiti con `<taskId>`. Ecco il polling che rileva
il task in attesa di input:

```json
{
  "request": {
    "headers": {
      "mcp-protocol-version": "2026-07-28",
      "mcp-method": "tasks/get",
      "mcp-name": "<taskId>"
    },
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "method": "tasks/get",
      "params": {
        "taskId": "<taskId>",
        "_meta": {
          "io.modelcontextprotocol/protocolVersion": "2026-07-28",
          "io.modelcontextprotocol/clientInfo": { "name": "mcp", "version": "0.1.0" },
          "io.modelcontextprotocol/clientCapabilities": {
            "extensions": { "io.modelcontextprotocol/tasks": {} }
          }
        }
      }
    }
  },
  "response": {
    "status": 200,
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "result": {
        "resultType": "complete",
        "taskId": "<taskId>",
        "status": "input_required",
        "statusMessage": "Waiting for approval to publish.",
        "pollIntervalMs": 1000,
        "inputRequests": {
          "approval-1": {
            "method": "elicitation/create",
            "params": { "mode": "form", "message": "Publish the report on 'quarterly incidents'?" }
          }
        }
      }
    }
  }
}
```

Questo estratto omette alcuni campi, come `createdAt`, `ttlMs`, il
dell'elicitation `requestedSchema`e il `_meta`del server. Nota che il
`tasks/get` risultato usa `resultType: "complete"`. Solo il `CreateTaskResult`
di `tools/call` usa `"task"`.

Per verificare la traccia salvata, esegui `python -W error wire_trace.py --check`
da `solution/python`.

## Conoscere le regole

Queste regole provengono dalla
[specifica Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
salvo diversa indicazione nella tabella. Le parole chiave corrispondono esattamente a quelle della specifica.

| Regola | Parola chiave | Dove si vede nel laboratorio | Fonte |
| --- | --- | --- | --- |
| Un server restituisce `CreateTaskResult` a un client che non ha incluso l'estensione in quella richiesta | **NON DEVE** | `intercept_tool_call` controlla prima le estensioni dichiarate nella richiesta. | [Negoziazione delle funzionalità][spec-negotiation] |
| Un server restituisce `CreateTaskResult` a propria discrezione, per ogni richiesta | **PUÒ** | `word_count` risponde sempre immediatamente. `generate_report` restituisce un task. | [Negoziazione delle funzionalità][spec-negotiation] |
| Un client che dichiara l'estensione è pronto a gestire sia `CallToolResult` sia `CreateTaskResult` | **DEVE** | `TasksClientExtension` dichiara `resultType: "task"`. | [Negoziazione delle funzionalità][spec-negotiation] |
| Un server che non può servire un client che non dichiara l'estensione senza un task restituisce `-32021` e nomina l'estensione | **DEVE** | `require_approval` senza attivazione esplicita | [Negoziazione delle funzionalità][spec-negotiation] |
| `resultType` è `"task"` su `CreateTaskResult` e mai su qualsiasi altro risultato | **DEVE**, **NON DEVE** | Gli handle usano `"task"`. `tasks/*` i risultati usano `"complete"`. | [Risultati polimorfici][spec-polymorphic] |
| Un server restituisce `CreateTaskResult` solo dopo che il task è stato creato in modo duraturo | **NON DEVE** | La transazione di inserimento SQLite viene confermata prima che l'handle sia restituito. | [Creazione del task][spec-creation] |
| I client rispettano `pollIntervalMs`, che può cambiare durante un task | **DOVREBBERO**, **PUÒ** | `TaskClient.wait` usa l'intervallo più recente: 250 ms mentre è in esecuzione, 1000 ms in attesa di input. | [Polling dei task][spec-polling] |
| I client salvano gli ID dei task, in modo da poter riprendere il polling dopo un riavvio | **DOVREBBERO** | `save_handle` e `load_handle` | [Polling dei task][spec-polling] |
| Per `input_required`, `inputRequests` contiene tutte le richieste in sospeso | **DEVE** | `tasks/get` restituisce `approval-1` finché non viene soddisfatta. | [Polling dei task][spec-polling] |
| I client trattano ogni voce `inputRequests` come la richiesta autonoma equivalente | **DEVE** | La politica di risposta predefinita, `decline_all`, rifiuta tutto ciò che una persona non ha esaminato. | [Richieste di aggiornamento dei task][spec-update] |
| Ogni `inputRequests` chiave è univoca per l'intera durata del task | **DEVE** | `approval-1` viene emessa una sola volta. Il client risponde una volta a ogni chiave. | [Richieste di aggiornamento dei task][spec-update] |
| Un server riconosce `tasks/update` con un risultato vuoto e ignora le chiavi che non sono in sospeso | **DEVE**, **DOVREBBE** | Le chiavi sconosciute e ripetute vengono riconosciute, ma non hanno effetto. | [Richieste di aggiornamento delle attività][spec-update] |
| L'annullamento usa `tasks/cancel`, mai `notifications/cancelled` | **NON DEVE** | `TaskClient.cancel` | [Annullamento delle attività][spec-cancel] |
| Dopo una conferma di annullamento, lo stato può restare `working` e può terminare in uno stato diverso da `cancelled` | **PUÒ** | Un'attività in corso si arresta al passaggio successivo. Un'attività completata resta `completed`. | [Annullamento delle attività][spec-cancel] |
| `failed` non viene mai usato per un risultato dello strumento con `isError: true`. Un'attività non riuscita include `error`, e dovrebbe includere `statusMessage` | **NON DEVE**, **DEVE**, **DOVREBBE** | Un'approvazione rifiutata è `completed` con `isError`. Un errore del renderer è `failed` con `-32603`. | [Errori di esecuzione delle attività][spec-exec-errors] |
| Con Streamable HTTP, il client imposta `Mcp-Name` su `params.taskId` per `tasks/get`, `tasks/update`, e `tasks/cancel` | **DEVE** | I modelli di richiesta impostano `name_param = "taskId"`, quindi l'SDK compila l'intestazione. | [Intestazioni di instradamento][spec-routing] |
| Un `taskId` non valido o sconosciuto restituisce `-32602` | **DEVE** per `tasks/get`, **DOVREBBE** per aggiornamento e annullamento | Tutti e tre i metodi restituiscono `-32602` "Failed to retrieve task: Task not found". | [Errori di protocollo][spec-protocol-errors] |
| Un client che non dichiara l'estensione e invia `tasks/get`, `tasks/update`, oppure `tasks/cancel` riceve `-32021` | **DEVE** | `_load` chiama l'SDK `require_client_extension`. | [Errori di protocollo][spec-protocol-errors] |
| Gli ID delle attività hanno entropia sufficiente perché terze parti non possano indovinarli | **DEVE** | `secrets.token_urlsafe(32)` | [Considerazioni sulla sicurezza][spec-security] |
| Un server autentica e autorizza ogni richiesta relativa a un'attività | **DEVE** | Ogni attività viene memorizzata con il relativo proprietario e caricata solo per quel proprietario. | [Considerazioni sulla sicurezza][spec-security] |
| Dopo il TTL, un server può contrassegnare un'attività come `failed` ed eliminarla | **PUÒ** | Il laboratorio elimina un'attività scaduta e restituisce `-32602` "Task has expired". | [Polling delle attività][spec-polling] |
| Su HTTP, un server rifiuta un'intestazione `Mcp-Name` che non corrisponde al corpo con HTTP 400 e `-32020` | **DEVE** (core) | `check_routing_header` | [Convalida del server Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### Esercitazione pratica

Queste scelte non sono requisiti della specifica. Sono pratiche ingegneristiche che
rendono il laboratorio più sicuro o più facile da seguire.

- **Stesso errore per l'attività di un altro chiamante.** La specifica richiede un controllo di
  autorizzazione per ogni richiesta relativa a un'attività, ma non definisce un errore per un
  chiamante non autorizzato. Il laboratorio restituisce lo stesso errore `-32602` "Task not found" previsto
  per un'attività inesistente, così un chiamante non può sapere se l'attività di un altro
  esiste.
- **Attesa con jitter.** Quando il server suggerisce un intervallo, il client
  attende per quel periodo più fino al 10% di jitter casuale, distribuendo così i
  client. In assenza di un suggerimento, aumenta l'attesa da 1 secondo fino a un massimo di 30
  secondi.
- **`Mcp-Name` convalida per `tasks/*`.** La tabella delle intestazioni core elenca
  `Mcp-Name` solo per `tools/call`, `resources/read`, e `prompts/get`, e
  l'SDK controlla solo quei metodi. Poiché la specifica Tasks prevede che i client
  inviino `Mcp-Name` per l'instradamento, il laboratorio applica la regola di convalida del server core
  anche a `tasks/*` , così il router e il server non sono mai in disaccordo su
  quale attività riguardi una richiesta.
- **Un worker pigro.** Il report simulato avanza di un passaggio ogni volta che viene
  caricata l'attività, in base all'orologio. Questo rende deterministici i test.
  Un server reale esegue il lavoro in background o tramite una coda.
- **Archiviazione SQLite.** SQLite è sufficiente per dimostrare che un'attività sopravvive a un
  riavvio. Una distribuzione con più istanze del server necessita di un'archiviazione condivisa
  oppure dell'instradamento, tramite `Mcp-Name` verso l'istanza che contiene l'attività.
- **Un principal locale su stdio.** Stdio non prevede autenticazione, quindi ogni attività
  stdio appartiene all'utente locale. Su HTTP, le attività appartengono al
  chiamante autenticato.
- **Token demo fissi.** I test HTTP accettano `alice-token` e
  `bob-token`. Un server reale convalida i token emessi da un server
  di autorizzazione.

> [!WARNING]
> Un ID attività non dimostra che il chiamante sia autorizzato a vedere l'attività. La specifica
> consente a un server di trattare gli ID attività come token bearer per il proprio stato archiviato, ma
> richiede comunque un controllo di autenticazione e autorizzazione per ogni richiesta
> relativa a un'attività. Associa ogni attività al chiamante che l'ha creata.

## Comprendere il server

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) definisce una classe di estensione.
`intercept_tool_call` viene eseguito prima della normale gestione degli strumenti dell'SDK, così può
scegliere la forma del risultato:

```python
if not client_declared_tasks(ctx):
    if arguments.require_approval:
        # Mid-flight approval needs a task, so reject with -32021.
        require_client_extension(ctx, TASKS_EXTENSION)
    # Graceful degradation: run synchronously and return a core result.
    return await call_next(ctx)
record = self._create(principal_of(ctx), arguments)
return {"resultType": "task", **self._task_view(record)}
```

`methods()` registra `tasks/get`, `tasks/update`, e `tasks/cancel` come
`MethodBinding` oggetti che l'SDK rende disponibili solo con la versione del protocollo
2026-07-28. Ogni metodo delle attività carica l'attività nello stesso modo, in quest'ordine:

1. Verificare che `Mcp-Name` corrisponda a `params.taskId` su HTTP.
2. Verificare che questa richiesta dichiari l'estensione.
3. Caricare l'attività solo per il chiamante che ne è proprietario.
4. Eliminare l'attività e restituire un errore se il suo TTL è scaduto.
5. Far avanzare il lavoro simulato fino all'ora corrente.

`tasks/cancel` registra solo l'intenzione. Un'attività in corso si arresta al confine del
passaggio successivo. Un'attività in attesa di input non ha lavoro in corso, quindi viene
annullata immediatamente. Un'attività già terminata mantiene il proprio stato terminale.

Il laboratorio non implementa `tasks/result` o `tasks/list`. Appartengono alla
precedente API sperimentale delle attività e non fanno parte dell'estensione.

## Comprendere il client

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) offre due modi per usare un'attività.

- **Trasparente.** `TasksClientExtension` dichiara l'estensione e richiede
  i risultati con `resultType: "task"`. `Client.call_tool` poi esegue il polling dell'attività
  per te e restituisce il `CallToolResult`risultato finale, così il tuo codice appare identico
  a una chiamata che non ha usato un'attività.
- **Esplicito.** `session.call_tool(..., allow_claimed=True)` restituisce l'oggetto
  handle grezzo. Salvalo e in seguito passalo a `TaskClient.wait`, che esegue il polling, risponde
  una volta a ogni richiesta di input e restituisce lo stato terminale.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` converte un'attività terminale in ciò che `tools/call` avrebbe
restituito. Solleva `MCPError` per `failed` e `TaskCancelledError` per
`cancelled`.

> [!NOTE]
> La demo approva automaticamente la richiesta di input, così può essere eseguita senza
> di te. In un host reale, mostra la richiesta di elicitation a una persona, proprio come faresti con una richiesta
> diretta `elicitation/create` . Un'attività non è un canale con un livello di fiducia superiore.

## Verificare il comportamento

Da [`solution/python`](solution/python/README.md), esegui i 21 test in
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

La maggior parte dei test verifica anche un caso negativo, così falliscono per il motivo giusto se
il comportamento si interrompe.

| Test | Cosa dimostra |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | Senza consenso esplicito, la chiamata restituisce un risultato completo e l'archivio delle attività resta vuoto. La stessa chiamata con consenso esplicito crea un'attività. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`, e `tasks/cancel` da un client che non dichiara l'estensione restituiscono `-32021` e indicano l'estensione. L'annullamento rifiutato non ha effetto. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | Una chiamata che non può essere eseguita senza un'attività viene rifiutata e non viene creata alcuna attività. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` pubblicizza l'estensione alla versione 2026-07-28. Un identificatore senza prefisso viene rifiutato. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | Un client che ha dato il consenso esplicito riceve un risultato immediato da `word_count` e un'attività da `generate_report`. Gli argomenti non validi restituiscono un errore dello strumento, non un'attività. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` restituisce il risultato finale di un'attività. |
| `test_task_survives_client_and_server_restart` | Un nuovo server e un nuovo client sullo stesso file SQLite riprendono l'handle salvato fino al completamento. L'handle salvato non contiene alcun proprietario. Un archivio vuoto restituisce "Task not found". |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | Con il jitter disattivato e un orologio simulato, il client attende esattamente gli intervalli suggeriti (250 ms, poi 1000 ms mentre è in attesa di input). Ogni `tasks/*` richiesta include il suo ID attività in `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Pratica: il jitter aggiunge solo tempo e resta sotto il 10%. In assenza di un suggerimento, l'attesa raddoppia fino a 30 secondi. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | Un'intestazione `Mcp-Name` errata o assente restituisce HTTP 400 e `-32020`. Quella corretta restituisce l'attività. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` risponde `approval-1`, e l'attività riprende e termina. Le chiavi sconosciute e ripetute vengono ignorate. |
| `test_declined_input_completes_with_tool_error_not_failed` | Un'approvazione rifiutata termina con `completed` con `isError: true`, non con `failed`. |
| `test_completed_task_carries_the_tool_result` | Un'attività completata contiene il risultato dello strumento. Un'attività in corso non ha ancora un risultato. |
| `test_failed_task_carries_the_json_rpc_error` | Un'attività non riuscita contiene `-32603` e un messaggio di stato. `final_result` lo solleva. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | Dopo la conferma di annullamento, l'attività è ancora `working`. Viene `cancelled` solo dopo il passaggio successivo. |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | L'annullamento di un'attività terminata la lascia `completed`. Un'attività in attesa di input viene annullata immediatamente. |
| `test_different_principal_is_denied_the_handle` | Un chiamante diverso, in possesso dell'ID attività corretto, riceve "Task not found" da tutti e tre i metodi delle attività. L'attività del proprietario viene comunque completata. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | Gli ID attività sconosciuti o scaduti restituiscono `-32602`, e un'attività scaduta viene eliminata. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | La traccia registrata ha inviato 2026-07-28 in ogni richiesta. Una versione declassata o un `Mcp-Name` mancante viene rilevato. |
| `test_fresh_capture_matches_the_committed_trace` | Una nuova acquisizione corrisponde alla traccia registrata. |
| `test_documented_client_resumes_in_new_processes` | `client.py` viene eseguito in veri sottoprocessi, stampa il report mostrato in precedenza e rimuove la directory di stato. |

## Risoluzione dei problemi

| Sintomo | Causa e soluzione |
| --- | --- |
| `-32021` "Client did not declare required extension" | La richiesta non ha dichiarato `io.modelcontextprotocol/tasks`. Passa `extensions=[TasksClientExtension()]` a `Client`. La dichiarazione è per richiesta, quindi ogni richiesta relativa a un'attività deve includerla. |
| `-32602` "Failed to retrieve task: Task not found" | L'ID è errato, l'attività appartiene a un altro chiamante oppure il server è stato avviato con un file `--db` diverso. |
| `-32602` "Failed to retrieve task: Task has expired" | È trascorso il TTL di 15 minuti dell'attività. Avvia una nuova attività. |
| HTTP 400 con `-32020` | `Mcp-Name` non corrisponde a `params.taskId`. Invia i modelli di richiesta delle attività da `client.py`, che imposta l'intestazione per te. |
| `UnexpectedClaimedResult` | Hai chiamato `session.call_tool` su un risultato di un'attività senza `allow_claimed=True`. Usa `Client.call_tool`, oppure passa `allow_claimed=True` e gestisci l'handle autonomamente. |
| `test_fresh_capture_matches_the_committed_trace` non riesce dopo un aggiornamento dell'SDK | La traccia registra il nome e la versione del client dell'SDK. Rigenerala con `python -W error wire_trace.py` e controlla le differenze. |

## Cosa sostituisce

La specifica del 2025-11-25 includeva una
[utility Tasks](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
sperimentale nel protocollo principale. Usava un `task` parametro nella richiesta, un metodo bloccante
`tasks/result` metodo `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) ha spostato
Tasks in questa estensione e ne ha modificato il design:

- Il server decide, per ogni richiesta, se restituire un task. Il client dichiara soltanto
  di poterlo gestire.
- `tasks/get` restituisce il risultato finale direttamente, quindi non c'è `tasks/result`.
- Non c'è `tasks/list`, perciò un chiamante non può scoprire i
  task di un altro chiamante.
- L'input durante l'esecuzione usa `inputRequests` e `tasks/update`, le stesse strutture
  delle richieste con più round-trip.

L'estensione non è compatibile a livello di protocollo wire con la versione sperimentale. Non
copiare i vecchi `tasks/result` o `tasks/list` esempi in un'implementazione attuale. Il server di questo lab risponde a entrambi i metodi con
Metodo `-32601` non
trovato.

Questo lab è il seguito pratico del paragrafo Tasks in
[funzionalità avanzate del protocollo](../mcp-protocol-features/README.md#logging-and-extensions),
che evita deliberatamente di pubblicizzare Tasks. Per le altre estensioni Beta, consulta
[estensioni Beta](../mcp-beta-extensions/README.md).

## Limitazioni

Queste parti non sono state verificate. Considerale **NON VERIFICATE**.

- Altri linguaggi. Qui è documentata solo la soluzione Python.
- OAuth, TLS e listener di rete reali. I test HTTP usano un trasporto
  ASGI in memoria e token demo statici.
- `notifications/tasks` tramite `subscriptions/listen`. Un server **PUÒ** inviare
  lo stato del task in questo modo, ma questo lab effettua solo il polling.
- Limitazione della frequenza lato server per i client che effettuano il polling più rapidamente di
  `pollIntervalMs`.
- Instradamento tramite `Mcp-Name` tra diverse istanze del server.
- Le `-32601` risposte per `tasks/result` e `tasks/list` sono state verificate
  con una richiesta manuale, non tramite un test.

## Provenienza delle fonti

- [Panoramica dell'estensione Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
  e [panoramica delle estensioni](https://modelcontextprotocol.io/extensions/overview),
  che indica lo stadio Beta. Gli stadi sono definiti da
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Specifica e schema Tasks, fissati al `modelcontextprotocol/ext-tasks`
  commit `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  e
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: estensione Tasks](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  e [SEP-2133: estensioni](https://modelcontextprotocol.io/seps/2133-extensions).
- Pagine del Core del 2026-07-28:
  [negoziazione delle estensioni](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [codici di errore](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  e [convalida del server Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (pacchetto wheel installato): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` gestione),
  `mcp/server/request_state.py` (`authenticated_principal`), e
  `mcp_types/_types.py` (i tipi di task esclusivi del 2025-11-25).

Torna al [percorso di apprendimento del modulo](../README.md#lessons-and-sample-projects).

[spec-negotiation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#capability-negotiation
[spec-polymorphic]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#polymorphic-results
[spec-creation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-creation
[spec-polling]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling
[spec-update]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-update-requests
[spec-cancel]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation
[spec-exec-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-execution-errors
[spec-routing]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#streamable-http-routing-headers
[spec-protocol-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors
[spec-security]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->