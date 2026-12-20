# Esegui la stessa chiamata su due repliche reali

> Questa lezione si basa sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Questo modulo facoltativo amplia [lab 10, strategie di distribuzione](../README.md). Si avviano
due server MCP come processi separati del sistema operativo, si mette un proxy round-robin
davanti a essi e si assegna loro un archivio condiviso. Poi si manda intenzionalmente in errore uno dei server e si verifica
che il chiamante non se ne accorga.

Immagina un guardaroba con due addetti e un unico appendiabiti. Il numero del tuo biglietto è
sull'appendiabiti, non nella memoria di un addetto, quindi entrambi possono recuperare il tuo
cappotto. L'addetto verifica comunque che il biglietto sia tuo. Se un addetto
fa una pausa, l'altro continua a lavorare usando lo stesso appendiabiti.

Dedica 45–60 minuti alla parte locale. La parte relativa ad Azure è facoltativa.

## Cosa imparerai

- Perché un server 2026-07-28 non richiede affinità di sessione e cosa la sostituisce.
- Come un handle emesso dal server rimane associato al chiamante che lo ha creato, su
  ogni replica.
- Come riprovare in sicurezza quando una replica si arresta dopo aver eseguito il commit: un nuovo
  `id`JSON-RPC, la stessa chiave dell'operazione applicativa e nessun effetto collaterale duplicato.
- Come una `traceparent` traccia W3C `_meta` consente di unire gli span provenienti da repliche
  diverse.
- Come misurare la latenza a freddo e a caldo, le chiamate per replica e le operazioni dell'archivio, quindi trasformare i conteggi in una
  stima dei *costi*.
- Perché uno `subscriptions/listen` stream di lunga durata e i limiti temporali dei servizi serverless sono in
  conflitto.

## Prerequisiti

- Completa [le richieste senza stato e gli handle espliciti](../../../03-GettingStarted/17-stateless-core/README.md).
  In questo laboratorio le repliche in-process vengono trasferite in processi reali.
- Leggi [le sottoscrizioni e gli eventi di modifica](../../../03-GettingStarted/19-subscriptions/README.md)
  per la tabella di confronto più avanti in questo laboratorio.
- CPython 3.13.17 (la versione di riferimento del corso) e `mcp==2.3.0`. Le esecuzioni registrate
  qui sotto usavano CPython 3.13.14 su Windows.
- Per la parte locale non servono Docker, un account cloud, un'API di modelli o credenziali.

## Come si integra il fixture

```mermaid
flowchart LR
    alice["client.py<br/>alice and bob"] -->|"POST /mcp<br/>Bearer token"| lb["balancer.py<br/>round robin, no affinity"]
    lb --> a["server.py replica A<br/>OS process"]
    lb --> b["server.py replica B<br/>OS process"]
    a --> store[("baskets.sqlite3<br/>shared store")]
    b --> store
    fleet["fleet.py<br/>start, kill, restart"] -.-> a
    fleet -.-> b
```

| File | Ruolo |
| --- | --- |
| `server.py` | Una replica. HTTP Streamable senza stato `MCPServer` con risposte JSON. Gli strumenti `create_basket`, `add_item`, e `view_basket`. Associa un token bearer a un'entità principale, aggiunge `x-replica` e `x-replica-pid` intestazioni di risposta ed espone `/healthz`. |
| `balancer.py` | Un piccolo proxy inverso round-robin. Non vincola mai un chiamante a una replica. Se non riesce a connettersi, prova la replica successiva. Se una replica si arresta dopo l'invio della richiesta, restituisce `502` con `x-upstream-error: after-send`, perché non può sapere se lo strumento ha eseguito il commit. |
| `fleet.py` | Avvia entrambe le repliche e il bilanciatore su porte loopback effimere, attende `/healthz` con una scadenza e arresta o riavvia una replica. |
| `client.py` | Esegue lo scenario, registra quale replica ha gestito ogni richiesta, riprova in sicurezza e stampa le misurazioni. |
| `cost_estimate.py` | Trasforma i conteggi misurati in una stima dei costi con etichette esplicative. |
| `test_two_replicas.py` | Sette test che dimostrano gli invarianti. |
| `Dockerfile`, `../infra/` | Distribuzione facoltativa su Azure Container Apps. Non eseguita dagli autori del corso. |

Il bilanciatore è un processo separato, anziché un round-robin lato client. Un
ciclo lato client potrebbe scegliere le repliche autonomamente, ma in tal caso il client saprebbe
dell'esistenza delle repliche, proprio ciò che un vero bilanciatore del carico nasconde. Con un proxy,
il client vede un unico URL, come accadrebbe su Azure.

## Esecuzione

Dalla radice del repository:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

Su macOS o Linux, usa `python3` se `python` non è nel percorso di ricerca.

### Output previsto

Gli ID di processo, le porte, gli ID di traccia e i tempi variano a ogni esecuzione. L'ordine delle repliche
può iniziare con `B`. Questo è l'output di un'esecuzione registrata:

```text
Started replicas A (pid 26416) and B (pid 175632) sharing baskets.sqlite3; balancer at http://127.0.0.1:61606/mcp
alice create_basket                ok          [A#3:200] items=[]
alice add apple                    ok          [B#4:200] items=['apple']
bob view alice's basket            denied      [A#3:200] Error executing tool view_basket: Basket unavailable
bob view alice's basket            denied      [B#4:200] Error executing tool view_basket: Basket unavailable
Recycled A: killed pid 26416 (exit 1)
alice add bread while A is down    ok          [B#5:200] items=['apple', 'bread']
alice add milk while A is down     ok          [B#6:200] items=['apple', 'bread', 'milk']
Restarted A as pid 216096 on a new port
alice view after restart           ok          [A#7:200] items=['apple', 'bread', 'milk']
alice view after restart           ok          [B#8:200] items=['apple', 'bread', 'milk']
alice add cheese (crash, retry)    ok replayed [A#9:502 -> B#10:200] items=['apple', 'bread', 'milk', 'cheese']
Replica A exited with code 70 after committing; the retry was replayed by B
Trace ba68082fee58d280957fa593d06a6a0d in replica logs: [('A', '9', '9b1919ba2d5d9396', 'ok'), ('B', '10', 'bd3d586b22bc2e4e', 'replayed')]
Final items: ['apple', 'bread', 'milk', 'cheese']

Per replica process (local loopback measurement, not a cloud latency):
replica      pid requests startup ms  cold ms warm p50 ms  cold request
A          26416        4       5800     42.5        27.4  server/discover
B         175632       18       5232      5.8         6.9  tools/list
A         216096        1       3707      7.2           -  tools/call
A         211564       11       2864     93.0         6.5  tools/call
MCP requests per replica (both callers): {'A': 16, 'B': 18}
Store operations per replica: {'A': {'tool_calls': 15, 'read_tx': 13, 'write_tx': 2, 'statements': 40}, 'B': {'tool_calls': 16, 'read_tx': 12, 'write_tx': 4, 'statements': 52}}

COST ESTIMATE (x1 of the measured run; not a bill)
meter                                        quantity   unit price         cost
Container Apps vCPU-seconds                   9.15944      not set            -
Container Apps GiB-seconds                    18.3189      not set            -
Container Apps requests (millions)            3.5e-05      not set            -
Store transactions (SQL)                           31      not set            -
Log ingestion (GB)                          1.252e-05      not set            -
total: prices not supplied for Container Apps vCPU-seconds, ...
```

Ogni `[A#9:502 -> B#10:200]` traccia elenca la replica, la richiesta JSON-RPC `id`e
lo stato HTTP di ogni tentativo. Il codice di uscita di Windows per un processo terminato è
`1`. Il codice di uscita `70` proviene dall'hook di test che manda in errore una replica dopo che ha eseguito il
commit.

## Perché non serve l'affinità di sessione

La specifica definisce MCP come un protocollo senza stato. In
[Statelessness](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
i server **NON DOVREBBERO** richiedere che un client riutilizzi la stessa connessione o lo stesso
processo; inoltre, lo stato che si estende su più richieste **DEVE** essere referenziato da un
identificatore esplicito che il client invia a ogni richiesta. Il trasporto
[HTTP Streamable](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
ha rimosso le sessioni a livello di protocollo, quindi non c'è alcun `Mcp-Session-Id` dato da usare per il routing.

Al codice restano due compiti:

1. **Mantenere lo stato fuori dal processo.** Entrambe le repliche aprono lo stesso file SQLite.
   Ogni chiamata a uno strumento apre una breve transazione autonoma e le scritture usano
   `BEGIN IMMEDIATE`, così i due processi non si intercalano mai durante una scrittura incompleta.
2. **Autorizzare ogni utilizzo di un handle.** `create_basket` restituisce un
   imprevedibile `basket_id`, e l'archivio registra l'entità principale proprietaria
   dell'handle. `view_basket` e `add_item` cercano il carrello *e* il proprietario. bob
   riceve la stessa `Basket unavailable` risposta per il carrello di un'altra persona che per un
   carrello inesistente, così l'errore non conferma che l'handle sia
   valido.

Poiché entrambi i compiti sono gestiti dal codice e dai dati, l'impostazione di Azure Container Apps per
[l'affinità di sessione](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
rimane al valore predefinito, `none`.

## Riavviare una replica mantenendo lo stato

`fleet.kill("A")` termina il processo della replica A. Il tentativo di connessione del bilanciatore
fallisce, quindi la richiesta viene inviata a B, che legge il carrello dall'archivio.
`fleet.restart("A")` avvia un nuovo processo con un nuovo ID di processo e una nuova
porta, e il bilanciatore riceve il nuovo indirizzo. A, appena riavviata, serve quindi un
carrello che non ha mai visto creare. Questa è la proprietà di scalabilità orizzontale: nessuna replica
possiede alcunché.

## Riprovare senza duplicare gli effetti collaterali

Il guasto pericoloso si verifica quando una replica esegue il commit e poi si arresta prima di
rispondere. L'hook di test fa esattamente questo per la chiamata `cheese` :

```mermaid
sequenceDiagram
    participant C as client.py
    participant L as balancer.py
    participant A as replica A
    participant B as replica B
    participant S as shared store
    C->>L: tools/call add_item (id 9, key K)
    L->>A: forward
    A->>S: insert item, remember key K
    A--xL: process exits before replying
    L-->>C: 502, x-upstream-error: after-send
    C->>L: tools/call add_item (id 10, same key K)
    L->>B: forward
    B->>S: key K already used for this request
    B-->>C: stored result, replayed: true
```

Due regole rendono sicuro il nuovo tentativo:

- **Un nuovo messaggio JSON-RPC `id` per ogni tentativo.** Il `id` associa semplicemente una risposta
  alla sua richiesta. La specifica impone che sia diverso da qualsiasi richiesta
  a cui il mittente stia ancora aspettando risposta e non dice nulla sul fatto che il lavoro
  sia già stato eseguito. L'SDK assegna un nuovo `id` a ogni tentativo, quindi non
  usare il `id` per rilevare i duplicati.
- **La stessa chiave dell'operazione per la stessa intenzione.** `add_item` e
  `create_basket` richiedere una `operation_key`. L'archivio salva ogni chiave, per
  entità principale, insieme a un'impronta degli argomenti e del risultato, nella stessa
  transazione della modifica. Una ripetizione con gli stessi argomenti restituisce il
  risultato salvato con `replayed: true`. Una ripetizione con *argomenti* diversi viene
  rifiutata con `Operation key already used for a different request`.

`client.py` riprova solo gli strumenti di sola lettura o le chiamate che includono una chiave dell'operazione.
Le chiavi e i carrelli scadono, così le dimensioni dell'archivio rimangono limitate.

## Correlare le tracce tra le repliche

La specifica riserva i campi `traceparent`, `tracestate`e `baggage` chiave
in [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
per W3C Trace Context. `client.py` invia un unico ID di traccia per l'intera `cheese`
operazione e un nuovo ID di span per ogni tentativo:

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

Il bilanciatore registra l'ID di traccia che ha inoltrato e ogni replica scrive una riga di log JSON
`tool_call` con `trace_id`, `parent_span_id`, `jsonrpc_id`e
`operation_key`. Nell'output previsto, la replica A ha registrato il
tentativo con commit e la replica B la ripetizione, entrambi con la traccia
`ba68082fee58d280957fa593d06a6a0d`. Cerca quell'ID per trovare entrambi gli span.
malformato `traceparent` viene ignorato e la replica avvia una nuova traccia.

Questo laboratorio scrive righe di log invece di esportare span OpenTelemetry, così
puoi leggerle senza un collector. I nomi dei campi corrispondono a quelli che
invierebbe un exporter.

## Misurare latenza, chiamate e operazioni dell'archivio

La tabella della latenza ha una riga per ogni *processo*, di replica, quindi una replica riavviata
ha una nuova riga:

- **Avvio, ms**: dall'avvio del processo fino al raggiungimento dello stato `/healthz`.
- **Latenza a freddo, ms**: della prima richiesta MCP gestita da quel processo.
- **p50 a caldo, ms**: la mediana delle restanti richieste.
- **Richieste** e **operazioni dell'archivio**: conteggiate dal client, da ciascuna
  route della replica `/stats` e dalle righe di log. I test verificano che i
  tre conteggi coincidano.

Sono misurazioni loopback eseguite su un'unica macchina. Mostrano dove si impiega il tempo,
ad esempio nell'avvio dell'interprete, ma non rappresentano la latenza cloud. I test verificano
gli invarianti, non le soglie temporali: entrambe le repliche hanno gestito richieste e lo stato è sopravvissuto.

## Stimare i costi in base alle misurazioni

`cost_estimate.py` è una **stima**, contrassegnata come pratica ingegneristica. Non
è una fattura, un listino prezzi o un requisito del protocollo:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

Il corso non include i prezzi, perché cambiano e dipendono dall'area geografica e dalla
valuta. Copia `prices.example.json` in `prices.json`, inserisci i prezzi unitari
dalle pagine dei prezzi Azure collegate ed esegui:

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

La stima usa dimensioni di vCPU e memoria corrispondenti a `infra/main.bicep`. Non
sottrae la quota gratuita mensile, perché questa è condivisa da tutte le
app nella sottoscrizione. La scalabilità lineare sovrastima le risorse di calcolo per un'app molto usata e
le sottostima quando `minReplicas` mantiene attive repliche inattive; quindi confronta la stima
con dati reali se esegui la distribuzione.

## Stream di lunga durata e limiti di hosting

Le brevi chiamate agli strumenti sono compatibili con quasi tutti gli host. Uno `subscriptions/listen` stream è
diverso: è un'unica richiesta la cui risposta rimane aperta.

| Domanda | `subscriptions/listen` (protocollo) | Azure Container Apps | Azure Functions, trigger HTTP |
| --- | --- | --- | --- |
| Quanto può durare una singola richiesta? | Nessun limite massimo definito dal protocollo. Lo stream rimane aperto finché il client non lo annulla, il server non lo termina o il trasporto non si chiude. | L'ingress [ha un timeout della richiesta di 240 secondi](https://learn.microsoft.com/azure/container-apps/ingress-overview). L'ingress Premium, che viene eseguito su un profilo di carico di lavoro dedicato a pagamento, aggiunge un [timeout delle richieste inattive compreso tra 4 e 30 minuti](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (predefiniti: 4). | Una funzione con trigger HTTP deve rispondere entro [230 secondi](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) con qualsiasi piano. Dopodiché il chiamante riceve `502` mentre la funzione continua a essere eseguita. |
| Limite di esecuzione separato | Nessuno. | Nessuno per richiesta oltre al limite dell'ingress. Le repliche continuano a essere eseguite finché non vengono ridimensionate a zero. | Timeout della funzione: 5 minuti per impostazione predefinita e 10 al massimo nel piano a consumo. 30 minuti per impostazione predefinita nei piani Flex Consumption, Premium e Dedicated. |
| Cosa succede quando lo stream termina inaspettatamente? | Il [trasporto si chiude senza un risultato di completamento](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation). Il client può riconnettersi, deve inviare di nuovo `subscriptions/listen` e dovrebbe recuperare lo stato corrente, perché le notifiche perse non vengono riprodotte. | Le stesse regole del protocollo. Anche la riduzione delle istanze o una nuova revisione può terminare gli stream aperti. | Le stesse regole del protocollo, ma il problema si presenta molto più spesso. |
| Idoneità per questo laboratorio | Non utilizzato. Gli strumenti del laboratorio eseguono chiamate brevi. | Adatto alle chiamate brevi. Gli stream lunghi richiedono un client che si riconnetta e recuperi di nuovo i dati. | Adatto alle chiamate brevi. Uno stream di ascolto di lunga durata non rientra nel limite HTTP. |

I limiti di hosting sono caratteristiche della piattaforma. Scegliere se accettare riconnessioni frequenti è una
pratica ingegneristica, non un requisito del protocollo. Non è stato verificato se il limite di 240 secondi di
Container Apps interrompa uno stream che continua a inviare eventi
in questo caso. Verificalo nella tua distribuzione prima di farci affidamento.

## Facoltativo: distribuzione economica su Azure Container Apps

> [!IMPORTANT]
> **DISTRIBUZIONE NON VERIFICATA.** Gli autori del corso hanno compilato e verificato con lint
> `infra/main.bicep` con Bicep CLI 0.49.2, ma non hanno creato l'immagine né
> eseguirne la distribuzione. I passaggi creano risorse a pagamento: un registro
> contenitori Basic, un account di archiviazione, un'area di lavoro Log Analytics e
> un'app contenitore. Un budget invia avvisi ma non interrompe la spesa, e i dati
> sui costi possono avere un ritardo di 8–24 ore. Elimina tutto quando hai finito.

`infra/main.bicep` mantiene la distribuzione di dimensioni contenute:

- `minReplicas: 0` per impostazione predefinita, quindi l'app [riduce il numero di repliche a zero](https://learn.microsoft.com/azure/container-apps/scale-app)
  e non comporta costi di utilizzo quando è inattiva.
- `maxReplicas: 2`, il massimo consentito dal modello.
- Affinità di sessione `none`, modalità a revisione singola e 0,25 vCPU con 0,5 GiB per
  replica.
- Un limite giornaliero di inserimento per Log Analytics e una conservazione di 30 giorni.
- Un budget mensile con avvisi al 50% e al 90% del costo effettivo e al 100% del
  costo previsto.
- L'immagine viene scaricata con un'identità gestita e i token bearer casuali vengono passati come
  segreto. Il server rifiuta di avviarsi su un'interfaccia diversa da quella di loopback con i token
  pubblici di test.

> [!WARNING]
> Il modello monta il file SQLite da una condivisione Azure Files. Questo mantiene
> l'esercizio semplice, ma SQLite su un file system di rete è
> sicuro solo con una bassa concorrenza, secondo
> [le indicazioni di SQLite](https://www.sqlite.org/useovernet.html). Per il traffico
> reale, implementa lo stesso contratto di archiviazione in un database gestito.

Esegui la distribuzione con PowerShell 7 e l'interfaccia della riga di comando di Azure. `az acr build` crea l'immagine in
Azure, quindi non serve Docker:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

Lo script stampa l'URL MCP e imposta `TWO_REPLICAS_TOKEN` e
`TWO_REPLICAS_BOB_TOKEN` nella sessione PowerShell senza stamparli.

Per misurare due repliche già avviate, aumenta il numero minimo solo durante la misurazione:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

Per misurare un avvio a freddo, attendi che l'app abbia ridotto il numero di repliche a zero. La riduzione
avviene dopo un intervallo di attesa, quindi verifica con
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
Quindi esegui nuovamente il client. La prima richiesta include l'avvio della replica.

I nomi delle repliche provengono dalla variabile d'ambiente `CONTAINER_APP_REPLICA_NAME` .
Le operazioni di archiviazione e la correlazione delle tracce provengono dai
[log della console in Log Analytics](https://learn.microsoft.com/azure/container-apps/log-monitoring):

```kusto
ContainerAppConsoleLogs_CL
| where ContainerAppName_s == "two-replicas"
| extend e = parse_json(Log_s)
| where tostring(e.event) == "tool_call"
| summarize calls = count(), read_tx = sum(toint(e.store_read_tx)),
    write_tx = sum(toint(e.store_write_tx)) by replica = tostring(e.replica)
```

```kusto
ContainerAppConsoleLogs_CL
| extend e = parse_json(Log_s)
| where tostring(e.trace_id) == "<trace-id>"
| project TimeGenerated, replica = tostring(e.replica), jsonrpc_id = tostring(e.jsonrpc_id),
    parent_span_id = tostring(e.parent_span_id), outcome = tostring(e.outcome)
```

Misura il costo effettivo nel portale di Azure: apri **Gestione costi** > **Analisi
dei costi**, imposta l'ambito sul tuo gruppo di risorse, raggruppa per **Misuratore**, e usa
la granularità giornaliera. Confronta il risultato con l'output di `cost_estimate.py` e modifica
le tue ipotesi. Attendi un giorno per l'arrivo dei dati.

Elimina tutto:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

Il secondo comando stampa `false` al termine dell'eliminazione.

## Verifica

Esegui i test da `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

Risultato previsto: `7 passed`. Ogni test avvia la propria coppia di repliche, quindi la
suite richiede uno o due minuti. Aggiungi `-s` per visualizzare la tabella delle latenze.

| Criterio | Test |
| --- | --- |
| Le chiamate si alternano tra due processi e un handle di una replica funziona sull'altra senza un'intestazione di sessione | `test_calls_alternate_and_handle_works_on_both_replicas` |
| A un altro principal viene negato l'accesso su entrambe le repliche e una richiesta senza token riceve `401` | `test_other_principal_is_denied_on_either_replica` |
| Termina la replica che ha creato un handle, continua a lavorare sull'altra, riavvia quella terminata e leggi lo stesso stato su entrambe; a bob viene ancora negato l'accesso | `test_recycling_a_replica_preserves_authorized_state` |
| Dopo un arresto anomalo successivo al commit, si riprova con un nuovo `id` JSON-RPC e la stessa chiave dell'operazione, senza duplicare l'elemento; il riutilizzo della chiave con argomenti diversi viene rifiutato | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| Un unico ID di traccia collega il bilanciatore ed entrambe le repliche; un `traceparent` non valido avvia una nuova traccia | `test_traceparent_correlates_spans_across_replicas` |
| Latenza a freddo e a caldo, richieste per replica e operazioni di archiviazione vengono misurate, conteggiate in tre modi e usate per una stima con etichette | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| Una replica associata a un'interfaccia diversa da loopback rifiuta i token pubblici di test | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

Verifica le tue conoscenze:

- Perché il bilanciatore può effettuare il failover in caso di errore di connessione, ma non dopo aver
  inviato la richiesta?
- Cosa andrebbe storto se il nuovo tentativo riutilizzasse la chiave dell'operazione ma cambiasse
  l'elemento?
- Quali numeri nella tabella cambierebbero su Azure e quali
  resterebbero invariati?

## Provenienza delle fonti

Specifica (2026-07-28):

- [Assenza di stato](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  e [`_meta` contesto di traccia](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [Trasporto HTTP con streaming](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Sottoscrizioni e annullamento](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

SDK Python `mcp==2.3.0`
([versione](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`e `streamable_http_app()` con
  `stateless_http=True` e `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` trasporta il `_meta`del client, inclusi
  `traceparent`: `src/mcp/server/mcpserver/context.py` e
  `src/mcp/server/context.py`.
- Un nuovo `id` JSON-RPC per ogni richiesta: `src/mcp/shared/jsonrpc_dispatcher.py`.
- Un `502` dal bilanciatore viene restituito come `MCPError` con codice `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure, su Microsoft Learn:

- [Panoramica dell'ingresso](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [affinità di sessione](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  e [impostazioni di ingresso dell'ambiente](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [Regole di scalabilità e limiti delle repliche](https://learn.microsoft.com/azure/container-apps/scale-app),
  [probe di integrità](https://learn.microsoft.com/azure/container-apps/health-probes),
  e [montaggi di archiviazione Azure Files](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [Fatturazione e quota gratuita](https://learn.microsoft.com/azure/container-apps/billing)
  e [variabili d'ambiente predefinite](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Timeout di Azure Functions](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  e [limiti del trigger HTTP](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [Creare budget](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  e [limite giornaliero di Log Analytics](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- Prezzi: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/)e
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

Gli autori del corso hanno compilato ed eseguito il linting di `infra/main.bicep` (Bicep CLI 0.49.2,
nessun avviso) e hanno analizzato `infra/deploy.ps1` senza errori. Non sono stati verificati: la
distribuzione del modello, la creazione dell'immagine, l'esecuzione dello script di distribuzione,
il blocco di SQLite su Azure Files, l'eliminazione del budget, le query KQL, il costo effettivo
e il modo in cui Container Apps o Functions gestiscono un lungo stream `subscriptions/listen`
.

## Passaggi successivi

Torna al [laboratorio 10, strategie di distribuzione](../README.md), oppure leggi
[scalare un'applicazione MCP senza stato](../../../05-AdvancedTopics/mcp-scaling/README.md)
per conoscere i modelli per la produzione.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->