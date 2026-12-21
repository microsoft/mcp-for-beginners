# Sottoscrizioni ed eventi di modifica

Questa lezione è basata sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Impara a ricevere notifiche delle modifiche invece di interrogarlo continuamente. Un client apre uno
`subscriptions/listen` stream, indica quali modifiche gli interessano e recupera nuovamente
i dati solo quando il server segnala una modifica. Imparerai anche cosa fare quando lo
stream termina, perché gli eventi persi non vengono mai riprodotti.

Pensa a una sottoscrizione come a una notifica di consegna. Non controlli continuamente
la porta di casa. Aspetti il messaggio e poi vai a prendere il pacco. Se il
telefono era spento, controlli la porta una volta quando si riaccende.

## Obiettivi di apprendimento

- Apri uno `subscriptions/listen` stream con un filtro di notifica.
- Verifica il filtro confermato e l'ID della sottoscrizione.
- Recupera nuovamente una risorsa quando arriva un `ResourceUpdated` evento e comprendi perché
  l'SDK rimuove prima la copia memorizzata nella cache.
- Distingui una chiusura regolare da uno stream interrotto.
- Riascolta e recupera nuovamente i dati dopo la fine di qualsiasi stream.
- Distingui lo stream di ascolto da una chiamata separata che segnala l'avanzamento,
  usando una traccia di rete registrata.
- Riprova una scrittura la cui risposta è andata persa senza applicarla due volte, usando una
  chiave operativa a livello di applicazione.

## Prerequisiti

Completa [la lezione sul client](../02-client/README.md) e le
[richieste senza stato](../17-stateless-core/README.md). Il
[laboratorio sulla cache](../../04-PracticalImplementation/caching/README.md) spiega
`ttlMs` e `cache_mode`, che vengono usati in questa lezione.

| Linguaggio | Runtime | SDK bloccato a una versione specifica | Istruzioni |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Soluzione Python](solution/python/README.md) |

Non sono necessarie risorse cloud né credenziali per i modelli. Il laboratorio usa solo il
trasporto stdio. Le versioni TypeScript e C# non sono implementate qui; la loro
assenza non è una prova di limitazioni dell'SDK.

## Come funziona una sottoscrizione

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    C->>S: subscriptions/listen (id: listen-1, resourceSubscriptions: [board://tasks])
    S-->>C: notifications/subscriptions/acknowledged (subscriptionId: listen-1)
    C->>S: tools/call add_task
    S-->>C: notifications/resources/updated (subscriptionId: listen-1)
    S-->>C: tools/call result
    C->>S: resources/read board://tasks
    S-->>C: fresh board
    Note over S: Server shuts down or drains
    S-->>C: subscriptions/listen result (resultType: complete)
```

Il client sceglie gli eventi che vuole ricevere tramite questi campi filtro. Sono tutti
facoltativi; se ne ometti uno, non riceverai l'evento corrispondente.

| Campo filtro | Evento ricevuto dal client |
| --- | --- |
| `toolsListChanged` | `notifications/tools/list_changed` |
| `promptsListChanged` | `notifications/prompts/list_changed` |
| `resourcesListChanged` | `notifications/resources/list_changed` |
| `resourceSubscriptions` | `notifications/resources/updated` per gli URI elencati |

La [specifica delle sottoscrizioni](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
stabilisce queste regole:

- Il server **non deve** inviare un tipo di notifica non richiesto dal client.
- Il server **deve** inviare `notifications/subscriptions/acknowledged` per primo.
  Il suo filtro è il sottoinsieme che il server accetta di rispettare. Il client **dovrebbe**
  confrontarlo con quello richiesto.
- Ogni messaggio sullo stream contiene
  `io.modelcontextprotocol/subscriptionId` in `_meta`. Il suo valore è l'ID JSON-RPC della
  richiesta. Su stdio, i client `subscriptions/listen` devono
  **usarlo** per associare le notifiche alla relativa sottoscrizione.
- Un client **può** mantenere più sottoscrizioni contemporaneamente.
- Un server che termina autonomamente una sottoscrizione **dovrebbe** rispondere alla
  `subscriptions/listen` richiesta originale con un `complete` risultato. Si tratta di una
  chiusura regolare.
- Su stdio, dopo una riconnessione, il client **deve** inviare di nuovo la
  `subscriptions/listen` richiesta. Il server non conserva lo stato delle sottoscrizioni.

## Esegui il laboratorio

Segui le istruzioni del [README della soluzione Python](solution/python/README.md). Il client
avvia il server come sottoprocesso, quindi:

1. Legge la scheda vuota.
2. Si mette in ascolto degli aggiornamenti di `board://tasks`.
3. Aggiunge un'attività, attende l'evento e legge di nuovo la scheda.
4. Chiama `import_tasks` con una callback di avanzamento mentre lo stream di ascolto resta
   aperto. L'avanzamento arriva con la chiamata; un evento di modifica arriva sullo
   stream di ascolto.
5. Chiama `drain_subscriptions`, che fa chiudere regolarmente al server ogni
   stream aperto, come potrebbe accadere durante una distribuzione.
6. Aggiunge un'altra attività mentre nessuno è in ascolto.
7. Si mette di nuovo in ascolto, poi legge due volte la scheda: una volta dalla cache e una volta
   usando `cache_mode="refresh"`.

Output previsto, con gli spazi superflui rimossi. Il valore di `revision` di una scheda corrisponde al numero di attività:
conteggio delle attività

```json
{
  "initial_board": {"revision": 0, "tasks": []},
  "first_listen": {
    "subscription_id": "listen-1",
    "honored": {"resourceSubscriptions": ["board://tasks"]}
  },
  "event": {"type": "ResourceUpdated", "uri": "board://tasks"},
  "board_after_event": {"revision": 1, "tasks": ["Draft the lesson"]},
  "import_progress": [[1.0, 2.0], [2.0, 2.0]],
  "import_event": {"type": "ResourceUpdated", "uri": "board://tasks"},
  "board_after_import": 3,
  "events_after_close": [],
  "first_stream_end": "graceful",
  "second_listen": {"subscription_id": "listen-2"},
  "cached_board_revision": 3,
  "refetched_board": {
    "revision": 4,
    "tasks": ["Draft the lesson", "Edit", "Publish", "Review the lesson"]
  }
}
```

| Output | Cosa mostra |
| --- | --- |
| `honored` | Il server ha accettato l'intero filtro. Confrontalo con la richiesta. |
| `board_after_event` | Il valore di `ttlMs` è 60 secondi, eppure la lettura ha restituito dati aggiornati. L'SDK ha rimosso dalla cache la scheda prima di consegnarti l'evento. |
| `import_progress` | `[done, total]` coppie provenienti da `notifications/progress`. Appartengono alla `import_tasks` chiamata, non alla sottoscrizione. |
| `import_event` | Il gruppo ha prodotto un evento di modifica sullo stream di ascolto. |
| `first_stream_end` | Il ciclo è terminato senza errori, quindi il server ha chiuso lo stream intenzionalmente. |
| `cached_board_revision` | La quarta attività è stata aggiunta mentre nessuno era in ascolto. Non è arrivato alcun evento, quindi la cache contiene ancora la revisione 3. |
| `refetched_board` | Il recupero dei dati dopo essersi rimessi in ascolto restituisce la modifica persa. |

## Distingui lo stream di ascolto dallo stream della chiamata

Una sottoscrizione e una chiamata che segnala l'avanzamento sono richieste separate, e ciascuna
ha i propri messaggi. Non confonderle:

| Vuoi sapere | Richiedi con | I messaggi contengono |
| --- | --- | --- |
| «Avvisami quando cambia la scheda» | `subscriptions/listen` | `_meta["io.modelcontextprotocol/subscriptionId"]`, uguale all'ID della richiesta di ascolto |
| «Dimmi a che punto è questa richiesta» | Qualsiasi richiesta con `_meta.progressToken` | `params.progressToken`, uguale al token inviato da quella richiesta |

Registra il traffico reale per vederlo. `--record` esegue il server dietro
[`wire_recorder.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py), un proxy stdio che
scrive un oggetto JSON per ogni messaggio:

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Questo estratto da un'esecuzione registrata mostra i due stream intercalati su un'unica
connessione stdio, condensati in una riga per messaggio:

```text
client  id=listen-1  subscriptions/listen                      resourceSubscriptions=[board://tasks]
server               notifications/subscriptions/acknowledged  subscriptionId=listen-1
client  id=3         tools/call add_task
server               notifications/resources/updated           subscriptionId=listen-1
server  id=3         result
client  id=6         tools/call import_tasks                   progressToken=6
server               notifications/progress (1 of 2)           progressToken=6
server               notifications/progress (2 of 2)           progressToken=6
server               notifications/resources/updated           subscriptionId=listen-1
server  id=6         result
```

Il verificatore rifiuta la traccia se una richiesta diversa da `server/discover` non contiene
la versione del protocollo `2026-07-28`, se la conferma non include un ID di sottoscrizione, se
un aggiornamento non è correlato alla richiesta di ascolto, se la chiamata che segnala l'avanzamento
riutilizza l'ID di ascolto, se l'avanzamento contiene un ID di sottoscrizione o se la
chiamata non restituisce mai un risultato. L'ultima riga di una traccia completa spesso è un errore per la
richiesta `listen-2` aperta: `-32000 Connection closed`il client ha chiuso
la connessione senza prima terminare l'ascolto.

Il registratore funziona con qualsiasi linguaggio. Inseriscilo davanti al comando del server
che avvia il client:

```powershell
python wire_recorder.py --out trace.jsonl -- <your server command>
```

## Riprova una scrittura persa senza duplicarla

I trasporti del 2026-07-28 non riprendono una risposta persa. Se una risposta non
arriva, il client può solo inviare di nuovo la richiesta, e un tentativo ripetuto è una **nuova
richiesta con un nuovo ID JSON-RPC**. Il protocollo non può dire al client se
il primo tentativo è già stato eseguito. Per una lettura è innocuo. Per una scrittura, invece, può
applicare la modifica due volte.

`add_task` accetta un `operation_key` opzionale, da 8 a 128 caratteri. Il
client crea una chiave per ogni modifica che intende apportare e invia la stessa chiave a
ogni nuovo tentativo di quella modifica. Il server registra l'esito di ogni chiave. Una
ripetizione restituisce `Already applied: <original message>` e non scrive né
pubblica di nuovo.

I test simulano una risposta persa: il relay di registrazione scarta la prima
`add_task` risposta, quindi il client va in timeout dopo un secondo con
`MCPError(-32001, "Request 'tools/call' timed out")`, e l'SDK invia
`notifications/cancelled`. La scrittura è già avvenuta. Il client riprova quindi:

| Nuovo tentativo | Scheda al termine | Aggiornamenti trasmessi | Risposta al nuovo tentativo |
| --- | --- | --- | --- |
| Con `operation_key` | `["Ship"]` | 1 | `Already applied: Added task 1: Ship` |
| Senza chiave | `["Ship", "Ship"]` | 2 | `Added task 2: Ship` |

> [!NOTE]
> L'SDK Python unisce gli eventi identici che non hai ancora letto, quindi lo
> stream di ascolto ha restituito un solo evento in **entrambe le** esecuzioni, anche se il server ne ha inviati due
> senza chiave. Considera un evento un'indicazione per recuperare nuovamente i dati, non un registro delle modifiche.
> Conta le modifiche nei dati o sul traffico di rete, mai dagli eventi restituiti.

Queste sono pratiche ingegneristiche, non regole del protocollo:

- Riprova in caso di timeout e connessioni interrotte usando la stessa chiave. Non
  riprovare automaticamente gli errori di autenticazione o autorizzazione. Un risultato dello strumento con
  `isError: true` significa che la chiamata è stata eseguita; non riprovarla alla cieca.
- L'annullamento è una richiesta, non una garanzia. Il server potrebbe completare la scrittura
  prima di ricevere `notifications/cancelled`.
- Questa scheda ha un solo utente, quindi le sue chiavi sono globali per la scheda. Un servizio reale associa le chiavi
  al chiamante e allo strumento, le fa scadere dopo un periodo di conservazione e
  memorizza ogni chiave nella stessa transazione della scrittura.

## Gestisci ogni possibile fine di uno stream

Gli eventi non vengono mai riprodotti, quindi ogni tipo di chiusura richiede la stessa procedura di recupero: mettiti
di nuovo in ascolto, poi recupera nuovamente tutti i dati da cui dipendi, ignorando eventuali copie nella cache. La
differenza sta solo nel modo in cui scopri che lo stream è terminato.

| Come termina | Cosa fa l'SDK Python | Cosa fai tu |
| --- | --- | --- |
| Chiusura regolare: il server invia un `complete` risultato | Il `async for` ciclo termina normalmente | Rimettiti in ascolto quando vuoi, poi recupera nuovamente i dati |
| Stream interrotto: la connessione si interrompe senza risultato | Il ciclo genera un'eccezione `SubscriptionLost` | Riconnettiti se necessario, rimettiti in ascolto e poi recupera nuovamente i dati |
| Il tuo codice esce dal `async with` blocco | L'SDK annulla la `subscriptions/listen` richiesta | Nessuna, a meno che tu non abbia ancora bisogno degli eventi |
| Oltre 1.024 eventi non letti | L'SDK termina lo stream come perso e genera `SubscriptionLost` | Leggi gli eventi tempestivamente; rimettiti in ascolto e recupera nuovamente i dati |

Non chiamare ripetutamente `listen()` su un client disconnesso. Il
[test di connessione interrotta](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) illustra
la procedura di recupero:

1. Rileva `SubscriptionLost` quando l'output del trasporto del server si chiude senza un
   risultato `subscriptions/listen` finale.
2. Esci dai vecchi contesti della sottoscrizione e del client per consentire la pulizia delle relative attività.
3. Apri un nuovo **trasporto e client**. Una cache delle risposte condivisa può ancora contenere una scheda
   apparentemente aggiornata ma in realtà obsoleta; riconnettersi non la rende attuale.
4. Invia di nuovo `subscriptions/listen` e verifica la nuova conferma e il filtro.
5. Leggi la scheda usando `cache_mode="refresh"` per riconciliare le modifiche perse.
6. Gestisci normalmente gli eventi successivi. L'SDK rimuove la voce corrispondente prima di
   consegnarti ogni evento, quindi queste letture non richiedono `refresh`.

Il test mantiene la scheda in memoria mentre sostituisce la connessione. Chiude
un trasporto a flusso di memoria dell'SDK per generare EOF, invece di iniettare
`SubscriptionLost` o usare lo strumento di chiusura regolare sul primo stream.
Poi apporta una modifica mentre non c'è connessione, dimostra che gli eventi persi non vengono
riprodotti e riceve un nuovo aggiornamento dopo il ripristino. È un test deterministico della
perdita del trasporto, non un test di guasto TCP o di riavvio del sottoprocesso.

Un ciclo di recupero per la produzione dovrebbe segnalare la disconnessione, applicare
un backoff limitato con jitter e rispettare l'annullamento. Non riprovare automaticamente gli errori di autenticazione
o autorizzazione. Convalida nuovamente il contesto di autorizzazione prima di riutilizzare
una cache condivisa; [il partizionamento della cache](../../04-PracticalImplementation/caching/README.md#share-a-cache-store-safely)
resta necessario anche dopo una riconnessione.

> [!TIP]
> Recupera nuovamente i dati *dopo* che il nuovo stream è stato confermato, non prima. Altrimenti una modifica effettuata
> tra il recupero dei dati e la conferma non verrebbe rilevata.

## Comprendi il server

[`server.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/server.py) utilizza l'API di basso livello `Server` così da poter
mantenere un riferimento al gestore dell'ascolto:

- `InMemorySubscriptionBus` trasporta gli eventi all'interno di un unico processo. `add_task`
  pubblica gli eventi `ResourceUpdated(uri="board://tasks")` su di essa dopo aver modificato la
  scheda.
- `ListenHandler(bus)` gestisce `subscriptions/listen`. Invia la
  conferma, filtra gli eventi per stream e contrassegna ogni frame con l'ID di
  sottoscrizione. `drain_subscriptions` chiama il suo `close()` metodo, che
  avvia una chiusura regolare di tutti gli stream senza attenderne il completamento.
- Il risultato della bacheca ha `ttlMs: 60000`. Gli eventi di aggiornamento recapitati rimuovono la copia del client
  prima della scadenza, ma gli eventi persi non possono farlo. Aggiorna dopo aver riascoltato.

`MCPServer` crea per te un bus e un gestore. Pubblica da uno strumento con
`await ctx.notify_resource_updated(uri)` oppure
`await ctx.notify_tools_changed()`. Passa `subscriptions=False` per disattivare
`subscriptions/listen` l'uso.

La bacheca e il bus sono in memoria: riavviare il sottoprocesso di esempio fa perdere le
attività. Usa l'archiviazione persistente dell'applicazione se devi recuperare lo stato dopo un
riavvio del server; riconnettersi da solo non rende persistenti i dati.

Un bus in memoria raggiunge solo i client connessi allo stesso processo. Se
esegui più repliche dietro un bilanciatore del carico, passa `MCPServer` oppure
`ListenHandler` un `SubscriptionBus` supportato da un servizio condiviso di pubblicazione-sottoscrizione
così che ogni replica riceva ogni evento.

## Verifica il comportamento

Da [`solution/python`](solution/python/README.md), esegui i 14 test in
`test_subscriptions.py`. Usano client SDK reali e verificano che:

- La conferma includa un ID di sottoscrizione e il filtro richiesto.
- Un evento di aggiornamento rimuova dalla cache la bacheca, così che la lettura successiva raggiunga il server.
- Senza una sottoscrizione, la bacheca memorizzata nella cache rimanga obsoleta fino alla scadenza del TTL
  o all'aggiornamento.
- Un evento raggiunga solo i flussi il cui filtro corrisponde all'evento.
- Una chiusura regolare termini il ciclo senza errori; un secondo ascolto riceva un nuovo
  ID e il nuovo recupero restituisca la modifica persa.
- Una chiusura EOF del trasporto generi `SubscriptionLost`. Un nuovo client e un nuovo trasporto
  si rimettono in ascolto con un nuovo ID, aggiornano la bacheca ancora memorizzata nella cache, non ricevono la riproduzione
  degli eventi persi e ricevono normalmente gli aggiornamenti successivi.
- L'avanzamento da `import_tasks` trasporta il token di avanzamento della chiamata e non un
  ID di sottoscrizione, mentre il relativo evento di modifica arriva sul flusso di ascolto.
- Un nuovo tentativo dopo una risposta persa usa un nuovo ID JSON-RPC. Con una chiave operazione, la
  bacheca contiene un'attività e il protocollo trasporta un aggiornamento. Senza una chiave, la
  bacheca contiene due attività e il protocollo trasporta due aggiornamenti.
- Il verificatore della traccia rifiuta un aggiornamento non correlato, un avanzamento che trasporta un
  ID di sottoscrizione e una richiesta che dichiara `2025-11-25`.
- `add_task` rifiuta un titolo vuoto e una chiave operazione più corta di otto
  caratteri; `import_tasks` rifiuta un batch vuoto.
- Il client documentato stampa l'output mostrato in precedenza e la traccia stdio registrata
  supera la verifica.

## Cosa sostituisce

`subscriptions/listen` sostituisce `resources/subscribe`,
`resources/unsubscribe`e il flusso di eventi GET HTTP autonomo. Su HTTP,
ogni richiesta di ascolto riceve il proprio flusso di risposta e il client lo annulla
chiudendolo. Su una connessione che ha negoziato una versione precedente del protocollo, l'SDK
Python genera `ListenNotSupportedError` e rimanda alla precedente
`subscribe_resource()` API. Consulta il
[changelog del 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
e [le novità del 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

## Provenienza delle fonti

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/subscriptions.py`,
  `src/mcp/client/subscriptions.py`, `src/mcp/client/client.py`e
  `src/mcp/server/mcpserver/context.py`.
- Il fixture di perdita del trasporto usa
  `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/memory.py`.
- [Specifiche delle sottoscrizioni](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions).

Torna al [percorso di apprendimento del modulo](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->