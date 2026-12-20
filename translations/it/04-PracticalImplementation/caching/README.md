# Memorizzare in cache un catalogo senza condividere i dati di un tenant

Questa lezione è rivolta a [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Livello:** Intermedio. **Tempo stimato:** 45–60 minuti, esclusa la configurazione
e i download. Usa CPython `3.13.17` e l' `mcp` SDK `2.3.0`.

Prima di iniziare, completa la [lezione sulla paginazione](../pagination/README.md).
Usa la stessa idea di catalogo e gli stessi comandi.

Scopri come un server indica ai client per quanto tempo un risultato rimane aggiornato e chi può
riutilizzarlo. Poi osserva il client SDK fornire letture ripetute dalla cache. Il
eseguibile [server](../../../../04-PracticalImplementation/caching/server.py) e il [client](../../../../04-PracticalImplementation/caching/client.py) usano l'SDK ufficiale.
Una versione [in TypeScript](typescript/README.md) esegue gli stessi scenari con l'
SDK TypeScript.

## Obiettivi di apprendimento

- Imposta `ttlMs` e `cacheScope` su un risultato, oppure valorizzali usando un'indicazione predefinita a livello di server.
- Prevedi quali chiamate del client raggiungono il server e quali vengono servite dalla cache,
  e dimostralo contando le richieste.
- Scegli i valori di `cache_mode` per una singola chiamata: `use`, `refresh`, oppure `bypass`.
- Mantieni i risultati privati all'interno di un unico contesto di autorizzazione quando l'archivio della cache è
  condiviso.
- Invalida una voce ancora aggiornata quando arriva una notifica di modifica e non memorizzare mai in cache
  un tentativo (MRTR) con più round trip.
- Misura separatamente la stabilità del prefisso del prompt e il tasso di cache hit del catalogo.

## Perché usare la cache?

Spesso un client richiede più volte lo stesso elenco o la stessa risorsa: prima di ogni
turno del modello, dopo una riconnessione o quando un utente apre un pannello. Se la risposta
non è cambiata, ogni richiesta spreca tempo e capacità del server. La
[specifica di caching](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
(SEP-2549) consente al server di allegare due indicazioni a un risultato completo:

| Campo | Significato | Esempio in questa lezione |
| --- | --- | --- |
| `ttlMs` | Per quanti millisecondi il client può considerare aggiornato il risultato. `0` significa che il risultato è immediatamente non aggiornato. | Elenco del catalogo: `60000`. Stato in tempo reale: `0`. |
| `cacheScope` | `"public"` se il risultato non contiene dati specifici dell'utente, `"private"` se li contiene. | Elementi del catalogo: `public`. Profilo: `private`. |

I server **devono** includere queste indicazioni nei risultati completi di
`server/discover`, dei quattro metodi per gli elenchi e di `resources/read`. Un risultato
`input_required` proveniente da uno scambio
[con più round trip](../../03-GettingStarted/18-multi-round-trip/README.md)
non può essere memorizzato in cache.

### Il TTL non è un intervallo di polling

Considera `ttlMs` come una data di scadenza, non come una sveglia. Il client controlla
se i dati sono aggiornati quando ne ha bisogno e li recupera di nuovo solo se la copia non è aggiornata.
La specifica dice che i client **NON DOVREBBERO** considerare il TTL un intervallo di polling
che attiva recuperi automatici in background. Le implementazioni che scelgono di
eseguire il polling **DEVONO** applicare jitter e backoff.

Il test a freddo, a caldo e dopo la scadenza verifica proprio questo: quando una voce scade, il
numero di richieste non cambia finché il codice non legge di nuovo la voce.

## Esegui l'esempio completo

Da questa directory, usa Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

Il client avvia il server come sottoprocesso, legge alcune risorse più di
una volta e stampa i risultati. Ogni risposta del server contiene un numero che
aumenta a ogni lettura che raggiunge il server. Se il numero si ripete, significa che il
client ha servito la lettura dalla cache:

```json
{
  "supported_versions": ["2026-07-28"],
  "catalog": {"ttl_ms": 60000, "cache_scope": "public"},
  "item_reads": ["Item 001 (response 1)", "Item 001 (response 1)"],
  "live_reads": ["Live status (response 2)", "Live status (response 3)"],
  "profile_reads": [
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 5)",
    "Profile for the signed-in user (response 5)"
  ]
}
```

L'output effettivo è distribuito su più righe con rientri. Interpretalo così:

- La seconda lettura dell'elemento è un cache hit, quindi ripete la risposta 1.
- Lo stato in tempo reale ha un `ttlMs: 0`, quindi entrambe le letture raggiungono il server.
- La terza lettura del profilo usa `cache_mode="refresh"`. Recupera la risposta 5
  e la memorizza, quindi la quarta lettura riutilizza la risposta 5.

Se PowerShell blocca l'attivazione, esegui `.\.venv\Scripts\python.exe` al posto di
per ogni comando. `python` per ogni comando.

## Comprendere il server

[server.py](../../../../04-PracticalImplementation/caching/server.py) usa l'SDK di basso livello `Server` e imposta le indicazioni in due
modi:

- **Indicazione a livello di server.** `cache_hints={"resources/list": CacheHint(ttl_ms=60000, scope="public")}`
  valorizza entrambi i campi in ogni `resources/list` pagina. La specifica richiede che
  tutte le pagine di un elenco usino lo stesso `cacheScope`, e un'indicazione a livello di server
  garantisce questa coerenza.
- **Valori per singolo risultato.** Il gestore `resources/read` restituisce `ttl_ms` e
  `cache_scope` per ogni `ReadResourceResult`, perché ogni URI richiede valori
  diversi. Un campo impostato dal gestore ha sempre la precedenza su un'indicazione
  a livello di server.

| Risorsa | `ttlMs` | `cacheScope` | Motivo |
| --- | --- | --- | --- |
| `catalog://items/001`–`003` | `300000` | `public` | È uguale per tutti e cambia raramente. |
| `account://profile` | `30000` | `private` | Il contenuto dipende da chi lo richiede. |
| `status://live` | `0` | `private` | Cambia a ogni lettura. |
| `report://export` | `30000` | `private` | Prima richiede un formato tramite uno scambio con più round trip. Il client non lo memorizza mai in cache, a prescindere dalle indicazioni. |

`resources/list` restituisce queste sei risorse tre alla volta, quindi la seconda
pagina ha il cursore `catalog-v1:3`. Il testo del profilo e del report indica il
chiamante che `build_server(caller=...)` riceve. Questo argomento rappresenta
l'identità risolta dal middleware di autenticazione; per impostazione predefinita è "l'utente
connesso".

Scegli `public` solo quando il risultato non contiene nulla di specifico per il chiamante.
Un gateway o proxy condiviso può fornire un risultato pubblico a qualsiasi utente, anche se la
richiesta originale era autenticata.

## Comprendere il client

L'SDK `Client` memorizza i risultati in cache per impostazione predefinita. `Client(server, mode="2026-07-28")` usa un archivio
privato in memoria per quel client e rispetta le indicazioni del server. Mantieni
fisso il suo contesto di autorizzazione per tutta la durata del client, anche senza un
archivio condiviso. Passa `cache=None` per disattivare la cache.

Il client memorizza in cache solo:

- La **prima pagina** di `tools/list`, `prompts/list`, `resources/list`, e
  `resources/templates/list`. Le pagine successive con un cursore raggiungono sempre
  il server. Un cursore stringa vuota conta come cursore, non come prima
  pagina.
- `resources/read` risultati, indicizzati per URI.

Una chiamata che passa `meta` raggiunge sempre il server e poi sostituisce la voce
memorizzata in cache.

### Non memorizzare mai in cache un tentativo MRTR

Uno [scambio con più round trip](../../03-GettingStarted/18-multi-round-trip/README.md)
risponde a una richiesta con `resultType: "input_required"`, poi il client riprova
con `inputResponses` e `requestState`. La specifica dice che i risultati intermedi
con `resultType: "input_required"` non sono memorizzabili in cache e non includono indicazioni di
caching. Dice inoltre che i risultati prodotti riprovando una richiesta tramite
il meccanismo di richieste con più round trip, ovvero le richieste che contengono
`inputResponses` o `requestState`—**NON DEVONO** essere memorizzati in cache, poiché dipendono da
dati che non fanno parte della chiave della cache.

`report://export` mostra il motivo. Il risultato finale include `ttlMs: 30000` e
`cacheScope: "private"`, ma il testo dipende dal formato scelto dall'utente.
Se il client lo memorizzasse in cache usando solo l'URI, la lettura successiva riutilizzerebbe
la risposta precedente senza effettuare una nuova richiesta.

Il client dell'SDK Python applica la regola automaticamente. Non memorizza mai in cache un risultato
ottenuto tramite `input_required`, e una chiamata inizializzata con
`input_responses` o `request_state` raggiunge sempre il server senza
leggere o scrivere nella cache. Ogni round conta come una richiesta effettiva: due
letture di `report://export` raggiungono il server quattro volte.

### Scegli una modalità della cache

Ogni chiamata memorizzabile in cache accetta un valore `cache_mode`:

| `cache_mode` | Legge dalla cache? | Scrive nella cache? | Usalo quando |
| --- | --- | --- | --- |
| `"use"` (predefinita) | Sì | Sì | letture normali. |
| `"refresh"` | No | Sì | Sai che i dati sono cambiati, per esempio dopo una tua scrittura. |
| `"bypass"` | No | No | Ti serve una risposta aggiornata una tantum senza modificare la cache. |

### Quando le voci vengono espulse

Il TTL non è l'unico motivo per cui una voce diventa non aggiornata. Il client espelle anche:

- La prima pagina di un elenco quando un cursore di continuazione restituisce `-32602`
  (`Invalid Params`). La specifica dice che, se un cursore diventa
  non valido, il client **DOVREBBE** eliminare tutte le pagine memorizzate in cache e recuperarle di nuovo
  dall'inizio.
- Un elenco o una risorsa quando arriva un evento di modifica corrispondente su uno
  `subscriptions/listen` stream. La
  [lezione sulle sottoscrizioni](../../03-GettingStarted/19-subscriptions/README.md)
  illustra lo stream stesso.

### Invalida alla ricezione di una notifica di modifica

La specifica dice che, quando si riceve una notifica pertinente mentre una risposta
memorizzata in cache è ancora aggiornata, la notifica **invalida** la risposta memorizzata in cache, che va considerata immediatamente non aggiornata. In
, le notifiche di modifica arrivano su uno `2026-07-28`stream
, quindi le ricevi solo `subscriptions/listen` mentre è aperto un blocco
di `client.listen(...)` .

Nell'SDK Python, questa invalidazione è **automatica**. Non devi scrivere codice per
l'espulsione. Mentre uno stream di ascolto è aperto, il client espelle le voci corrispondenti
prima che il ciclo riceva l'evento:

| Evento | Voci espulse dall'SDK |
| --- | --- |
| Elenco degli strumenti modificato | La `tools/list` prima pagina memorizzata in cache. |
| Elenco dei prompt modificato | La `prompts/list` prima pagina memorizzata in cache. |
| Elenco delle risorse modificato | Le `resources/list` prime pagine memorizzate in cache di `resources/templates/list` . Una modifica all'elenco non espelle le `resources/read` voci. |
| Risorsa aggiornata | La `resources/read` sola voce memorizzata in cache per quell'URI. |

Di conseguenza, la prima lettura dopo l'evento raggiunge il server esattamente una volta e la
lettura successiva torna a essere servita dalla cache. Se vieni a conoscenza di una modifica in un altro modo,
per esempio tramite un webhook, passa `cache_mode="refresh"` alla lettura successiva.

`build_server(bus=...)` collega un gestore `subscriptions/listen` a un bus di eventi
in memoria, così i test possono pubblicare una modifica mentre una voce è
ancora aggiornata.

## Condividere un archivio della cache in sicurezza

Un gateway o un host multiutente che condivide un archivio deve separare i **contesti
di autorizzazione**, e non solo gli utenti. Lo stesso soggetto può avere ambiti,
tenant, credenziali o autorizzazioni effettive diversi. La specifica dice che le cache private
non **devono** essere condivise tra contesti di autorizzazione, inclusi quelli con
token di accesso diversi.

L'helper `AuthorizationContext` in [client.py](../../../../04-PracticalImplementation/caching/client.py) crea una partizione
a partire da emittente, soggetto, tenant, destinatario, ambiti effettivi, identità della credenziale
e revisione dei criteri di autorizzazione. Ordina gli ambiti prima di calcolare l'hash
dei campi, così l'ordine degli ambiti non modifica la partizione.

Questo esempio di configurazione eseguibile usa **fixture di test**, e non dati di autenticazione
reali. In un'applicazione, valorizza ogni campo usando middleware di autenticazione
e autorizzazione attendibile, dopo che ha convalidato la credenziale
e risolto le autorizzazioni effettive:

```python
from mcp.client.caching import CacheConfig, InMemoryResponseCacheStore
from client import AuthorizationContext

context = AuthorizationContext(
    issuer="https://issuer.example",
    subject="alice",
    tenant="team-a",
    audience="https://contoso.example/mcp",
    scopes=frozenset({"profile:read"}),
    credential_id="fixture-credential-1",
    policy_revision="fixture-policy-1",
)
store = InMemoryResponseCacheStore()
cache = CacheConfig(
    store=store,
    partition=context.cache_partition(),
    target_id="https://contoso.example/mcp",
)
```

- `partition` è obbligatorio con un archivio personalizzato. Non usare mai solo l'ID
  del principal, né fidarti di `clientInfo`, di un argomento dello strumento o di claim del token non convalidati per
  scegliere la partizione. Calcolare l'hash dei campi non convalida le credenziali né concede autorizzazioni.
- `credential_id` è un identificatore opaco assegnato da middleware attendibile a
  una singola credenziale convalidata. Modificalo quando ruoti il token, anche se il soggetto
  e gli ambiti non cambiano. Non inserire token bearer nelle chiavi della cache o nei log.
- `policy_revision` cambia quando cambia l'autorizzazione effettiva, per esempio in caso di
  revoca di un'autorizzazione senza un nuovo token. Questo esempio usa criteri basati sugli ambiti;
  includi eventuali altri ruoli o claim da cui dipendono i tuoi criteri, oppure
  disattiva il riutilizzo della cache se non puoi identificare in modo affidabile contesti equivalenti.
- Crea una nuova `Client` con la nuova partizione ogni volta che cambia **uno qualsiasi** di questi
  campi del contesto, inclusi gli ambiti ridotti per lo stesso soggetto.
  Non riutilizzare il vecchio client dopo una modifica dell'autorizzazione.
- `target_id` identifica il server. È obbligatorio con un archivio personalizzato quando
  il server non è un URL, ad esempio un sottoprocesso stdio.

Autentica e autorizza prima di cercare dati privati memorizzati nella cache. Un TTL
non prolunga la validità di una credenziale e `cacheScope` non sostituisce
i controlli di accesso per risorsa. Il testo del profilo e i valori di contesto di questo laboratorio sono
dati di test; il laboratorio non implementa un validatore di token né un servizio di autorizzazione.

> [!WARNING]
> `share_public=True` fornisce le voci che il server ha contrassegnato `"public"` a ogni
> partizione che abilita a sua volta questa opzione. Abilitala solo per i server di cui ti fidi e che
> contrassegnano correttamente i risultati. Un risultato privato contrassegnato in modo errato verrebbe divulgato
> tra utenti. Le voci private non vengono mai condivise, qualunque sia questa impostazione.

## Conta le richieste che raggiungono il server

Un test della cache che esamina solo lo stato del client può passare anche se il client continua a
chiamare il server o se fornisce i dati di un chiamante a un altro. Il server del laboratorio
registra ogni richiesta ricevuta dai suoi gestori, come `(method, cursor or
URI)` coppie in `Counters.requests`. La versione TypeScript mantiene lo stesso registro
in `RequestLog`. Ogni test verifica quel registro e usa un orologio di test
anziché attendere la scadenza di un TTL.

| Scenario | Richieste che raggiungono il server | Test Python | Test TypeScript |
| --- | --- | --- | --- |
| Lettura a cache fredda | 1 | `test_cold_warm_and_expired_reads_count_server_requests` | `cold, warm and expired reads count server requests` |
| Lettura a cache calda entro il TTL | 0 in più | Stesso test | Stesso test |
| Lettura dopo la scadenza | 1 in più alla lettura successiva. La scadenza da sola non invia nulla. | Stesso test | Stesso test |
| Cursori distinti | 1 per la prima pagina, poi 1 per ogni chiamata di continuazione, anche con un cursore ripetuto | `test_each_distinct_cursor_reaches_the_server` | `the first-page walk is cached and each explicit cursor reaches the server` |
| Cursore vuoto `""` | 1, inviata come cursore. Non viene fornita la prima pagina memorizzata nella cache. | Stesso test Python, e [test_pagination.py](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | `an empty cursor reaches the server and a refresh restarts from the first page` |
| Cambio di chiamante su un archivio condiviso | 1 per ogni contesto di autorizzazione per il profilo privato, quindi 2 per due chiamanti. Nessuno dei due vede mai la voce dell'altro. | `test_caller_switch_never_serves_another_contexts_private_entry` | `a caller switch never serves another context's private entry` |
| Elenco delle risorse modificato mentre l'elenco è ancora aggiornato | 1 in più, una sola volta. Le letture successive tornano a essere a cache calda e le voci lette restano memorizzate nella cache. | `test_list_changed_invalidates_a_fresh_entry_once` | `a list change invalidates a fresh list entry once` |
| Risorsa aggiornata | 1 in più solo per quell'URI | `test_resource_updated_invalidates_only_that_uri` | `a resource update invalidates only that URI` |
| Scambio MRTR o nuovo tentativo preimpostato | Ogni round, ogni volta: 2 per lettura completata, 1 per nuovo tentativo preimpostato | `test_mrtr_results_and_seeded_retries_are_never_cached` | `MRTR rounds and seeded retries are never cached` |

La [versione TypeScript](typescript/README.md) presenta alcune differenze che puoi
vedere nei conteggi. Il client scorre tutte le pagine quando il cursore è omesso
`listResources()` e memorizza nella cache l'elenco combinato, quindi una richiesta di elenco a cache fredda invia due
richieste qui. Non espelle le pagine memorizzate nella cache quando si verifica `-32602`, quindi il laboratorio le aggiorna
autonomamente. Anche `readResource()` memorizza nella cache un risultato ottenuto tramite
`input_required`, quindi il laboratorio TypeScript esegue i round MRTR al di fuori della cache.

### Misura separatamente la stabilità del prefisso del prompt

Un riscontro nella cache del catalogo evita una richiesta MCP. La cache dei prompt di un provider di modelli
consente di risparmiare altro: riutilizza il lavoro solo quando l'inizio del prompt è
identico byte per byte a quello precedente. Sono due valori diversi, quindi
misurali separatamente.

[client.py](../../../../04-PracticalImplementation/caching/client.py) genera il catalogo per un prompt del modello con
`catalog_prompt_prefix()`. Mantiene l'ordine del server ed esclude
tutto ciò che cambia a ogni recupero. Nell'arco di cinque turni del modello (a cache fredda, a cache calda, dopo la scadenza,
dopo una modifica dell'elenco e poi di nuovo a cache calda),
`test_prompt_prefix_stability_is_measured_separately_from_cache_hits`
registra entrambi i valori:

| Misura | Risultato in cinque turni | Motivo |
| --- | --- | --- |
| Percentuale di riscontri nella cache del catalogo | 2 su 5 letture della prima pagina | La scadenza e la modifica dell'elenco obbligano entrambe a recuperare di nuovo i dati. |
| Prefisso del prompt stabile | 1 prefisso distinto | Il contenuto del catalogo non è cambiato, quindi il nuovo recupero genera gli stessi byte. |
| Prefisso con timestamp di recupero | 5 prefissi distinti | Un singolo valore variabile impedisce il riutilizzo della cache del prompt, anche in caso di riscontro nella cache. |

Una bassa percentuale di riscontri nella cache del catalogo non deve necessariamente compromettere il riutilizzo della cache del prompt, e una
percentuale alta non lo garantisce. Esercitazione: genera il testo destinato al modello solo a partire dal contenuto
del catalogo, in un ordine stabile, e tieni timestamp e ID delle richieste fuori dal prefisso del prompt. La memorizzazione nella cache dei prompt
dipende dal provider del modello, non da MCP, e questo laboratorio non chiama un modello né misura la cache di un provider.
La memorizzazione nella cache dei prompt dipende dal provider del modello, non da MCP, e questo laboratorio non chiama un modello né misura la cache di un provider.

### Verifica che il test di isolamento possa fallire

Esercitazione: dopo aver scritto un test di isolamento, modifica il codice che protegge e
verifica che il test fallisca per il motivo previsto. In
[client.py](../../../../04-PracticalImplementation/caching/client.py), fai in modo che `cache_partition()` restituisca la stessa stringa per
ogni contesto, poi esegui:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_caching.py -k caller_switch
```

Ora Bob riceve il profilo di Alice memorizzato nella cache e il test fallisce. L'output
include:

```text
AssertionError: assert 'Profile for ... (response 1)' == 'Profile for bob (response 2)'
  - Profile for bob (response 2)
  + Profile for alice (response 1)
```

Annulla la modifica ed esegui di nuovo il test prima di continuare. Un test che continua a
passare con una partizione costante non dimostra che i chiamanti restino separati.

## Convalida il comportamento

I test di [memorizzazione nella cache](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) usano client SDK reali
connessi a questo server. Usano un orologio di test invece di attendere. Verificano
che:

- L'indicazione dell'elenco venga rispettata fino a quando non è trascorso esattamente `ttlMs` , poi i dati vengano recuperati di nuovo.
- Le pagine di continuazione raggiungono sempre il server e un cursore non più valido espelle la
  prima pagina memorizzata nella cache.
- `ttlMs: 0`, `refresh`e `bypass` si comportano come descritto nella tabella qui sopra.
- In un archivio condiviso, un secondo principal recupera di nuovo i risultati privati. Se
  `share_public` è abilitato su entrambi i client, i risultati pubblici vengono riutilizzati, ma
  quelli privati no.
- Lo stesso subject riutilizza una voce privata solo con lo stesso contesto di
  autorizzazione. Una riduzione degli ambiti, una credenziale ruotata, una revisione dei criteri modificata
  o un tenant diverso impongono ogni volta una nuova lettura, anche con `share_public=True`.
- Le letture a cache fredda, calda e scaduta, i cursori distinti, il cambio di chiamante, la modifica dell'elenco, l'aggiornamento di una risorsa e i round MRTR inviano esattamente le richieste indicate nella
  tabella del conteggio delle richieste
  [tabella del conteggio delle richieste](#count-the-requests-that-reach-the-server).
- La stabilità del prefisso del prompt viene misurata separatamente dalla percentuale di riscontri nella cache del catalogo:
  un solo prefisso in cinque turni, mentre solo due di essi hanno un riscontro nella cache.
- Il client documentato stampa l'output mostrato in precedenza.

I [test di paginazione](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) verificano che
un cursore vuoto e un cursore omesso vengano gestiti separatamente.

Da questa directory, esegui la suite Python:

```powershell
python -m pytest -q -p no:cacheprovider ..\samples\python\tests
```

Per eseguire gli stessi scenari in TypeScript, segui la
[versione TypeScript](typescript/README.md).

## Continua a imparare

**Verifica:** Un server restituisce `ttlMs: 300000` per `tools/list`. Il tuo
client dovrebbe chiamare `tools/list` ogni cinque minuti? No. Il TTL indica per quanto tempo
la copia del client resta aggiornata. Recupera di nuovo l'elenco quando ti serve e la
copia non è più aggiornata.

Poi scopri come gli eventi di modifica sostituiscono il polling nella lezione sulle
[sottoscrizioni](../../03-GettingStarted/19-subscriptions/README.md), oppure
torna all' [implementazione pratica](../README.md).

## Provenienza delle fonti

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/caching.py`,
  `src/mcp/client/client.py`, e `src/mcp/server/caching.py`.
- `@modelcontextprotocol/client@2.4.0` e `@modelcontextprotocol/server@2.4.0`
  per la [versione TypeScript](typescript/README.md).
- [Specifiche della memorizzazione nella cache](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  e il [changelog del 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [Specifiche della paginazione](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->