# Funzionalità del protocollo in un'applicazione MCP senza stato

Questa lezione è rivolta a [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Tutti gli esempi Python eseguibili usano **3.13.17** e l'ufficiale `mcp` SDK
**2.3.0**. Installa [requirements-test.txt](../../../../05-AdvancedTopics/requirements-test.txt) per
`pytest` **9.2.0** e l'insieme di dipendenze bloccate.

**Fase 5 · Avanzato · Durata stimata: 60–120 minuti**, esclusi configurazione, download,
e provisioning cloud. Completa [Modulo 09](../../09-CaseStudy/README.md),
poi prepara [l'ambiente di test locale](../README.md#run-and-validate).
Tempo di permanenza (TTL) indica per quanto tempo è possibile riutilizzare un risultato memorizzato nella cache.
JSON-RPC è il formato dei messaggi usato per richieste, risposte ed errori.
Eventi inviati dal server (SSE) trasportano eventi del server tramite HTTP.

## Obiettivi di apprendimento

- Individuare le funzionalità del server senza una procedura di handshake di inizializzazione.
- Provare strumenti, risorse, modelli di risorse e prompt.
- Segnalare l'avanzamento limitato alla richiesta e ripulire il lavoro annullato.
- Completare una richiesta con più round trip (MRTR).
- Distinguere gli errori di protocollo dai fallimenti durante l'esecuzione degli strumenti.
- Applicare gli attuali suggerimenti per la cache, le regole di logging e i limiti delle estensioni.

## Eseguire gli esempi reali

Da `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Il [server](../../../../05-AdvancedTopics/samples/advanced_server.py) e il
[client](../../../../05-AdvancedTopics/samples/advanced_client.py) sono il codice sorgente eseguibile di questa
lezione. Il client avvia un vero sottoprocesso stdio con `sys.executable`,
usa `Client(..., mode="2026-07-28")`, ed esegue l'individuazione, l'elenco degli strumenti,
la lettura delle risorse, il recupero dei prompt e uno strumento che richiede input. Non chiama
`initialize()` né annuncia Roots, Sampling o Logging.

Il client stampa `Protocol: 2026-07-28 complete`, un elenco di strumenti, la risorsa,
e i risultati degli strumenti brief e observation. Il comando di test riporta un riepilogo di
superamenti/e fallimenti. Se l' `mcp` importazione fallisce, attiva l'ambiente da
la [configurazione del modulo](../README.md#run-and-validate) e riesegui i comandi.

## Individuazione e metadati della richiesta

`server/discover` annuncia le versioni supportate, le funzionalità e i dati del server, inclusa l'
identità. Ogni richiesta include in modo indipendente la propria versione e le funzionalità del client
in `_meta`; è consigliabile identificare il client. L'SDK
imposta questi campi. L'individuazione non è una sessione autenticata né concede permessi. Non considerare i metadati di identità del client come prova dell'identità del chiamante.
Il client chiama esplicitamente

e convalida il risultato `client.session.send_discover("2026-07-28")`,
restituito `DiscoverResult`, e lo adotta. In SDK 2.3.0, forzare una
modalità moderna può precaricare dati sintetici per l'individuazione; la semplice chiamata a
`session.discover()` in seguito non dimostra che sia stata eseguita una verifica sul wire.
L'adozione del risultato effettivo aggiorna i metadati locali senza creare una
sessione di protocollo.

I normali risultati riusciti includono `resultType: "complete"`. L'individuazione,
gli elenchi, le letture delle risorse e gli elenchi dei modelli di risorse includono anche `ttlMs`
e `cacheScope`. Un TTL pari a zero significa che il dato non può essere riutilizzato come fresco. I dati privati memorizzati nella cache
devono restare limitati al chiamante autorizzato, anche se l'URI di una risorsa corrisponde.
Restituisci gli strumenti in un ordine deterministico, che non deve necessariamente essere alfabetico.

## MRTR

Lo `prepare_brief` strumento richiede di scegliere un pubblico senza usare dati sensibili:

1. Il client chiama lo strumento indicando un argomento.
2. Il server verifica la funzionalità di richiesta di input del client e restituisce una
   `InputRequiredResult` con una richiesta di `elicitation/create` e uno schema dell'oggetto.
3. Il client acquisisce il pubblico e richiama lo stesso strumento con
   `inputResponses`, usando un nuovo ID di richiesta JSON-RPC.
4. Il server legge `ctx.input_responses`, convalida la risposta e restituisce
   il brief completato.

L'API di alto livello `Client` gestisce i nuovi tentativi tramite la propria callback. Il test usa anche
usa `client.session.call_tool(..., allow_input_required=True)` per esaminare il
risultato intermedio e fornire esplicitamente la risposta. L'helper legacy di back-channel di SDK 2.3.0
`ctx.elicit()` non viene deliberatamente **utilizzato** dal server moderno. Non si svolge alcuna operazione con effetti collaterali prima che la risposta sia convalidata.
Un valore opaco

, se presente, deve essere restituito senza modifiche. Proteggi `requestState`lo stato del server che incide sull'accesso o sulla logica aziendale vincolandolo all'integrità, al principal,
ai parametri della richiesta e alla scadenza. Anche le azioni utilizzabili una sola volta richiedono protezione dai replay lato server.
Questo esempio di sola lettura relativo al pubblico non richiede uno stato di continuazione
e non considera la richiesta di input come autenticazione o approvazione di un'azione.
Avanzamento e annullamento

## elabora un lotto sintetico di dimensioni limitate. Ogni

`stream_observations` record completato genera
; il risultato viene restituito solo quando `ctx.report_progress(...)`il lotto è completo. Il client fornisce una callback di avanzamento per ricevere queste
notifiche associate alla richiesta.
Usa attese che supportano l'annullamento, lotti di dimensioni limitate, scadenze e

operazioni di pulizia. Non intercettare `finally`
né sopprimere l'annullamento. L'annullamento di una `BaseException` richiesta MCP non annulla una scrittura a valle. Prima di riprovare una
richiesta non riuscita, valuta se l'applicazione necessita di una chiave di idempotenza.
Le notifiche di modifica di lunga durata appartengono a

, uno stream della risposta POST a cui si aderisce esplicitamente, `subscriptions/listen`non a una GET autonoma né a un canale SSE valido per l'intera sessione.
L'avanzamento di una singola operazione resta sullo stream di risposta di quell'operazione.
Risorse, prompt ed errori

## Il server fornisce

, il modello `lesson://catalog`, e
`lesson://documents/{document}`. Il parametro del documento `review_evidence`è soggetto a una lista consentita e non viene interpretato come percorso del file system. Un prompt
genera un input suggerito per il modello; non è una policy di autorizzazione eseguibile.
Errore

| Gestione attuale | Versione non supportata |
| --- | --- |
| JSON-RPC | , con le versioni supportate `-32022`Disallineamento dell'header |
| di routing HTTP/JSON-RPC | Funzionalità obbligatoria mancante `-32020` |
| JSON-RPC | Risorsa mancante o parametri non validi `-32021` |
| JSON-RPC | Metodo sconosciuto `-32602` |
| JSON-RPC | Convalida dello strumento `-32601` |
| errore del provider/Risultato dello strumento con | Con Streamable HTTP, il codice di stato trasporta parte della risposta: `isError: true` |

Un metodo non supportato, come

- , che è stato rimosso, restituisce HTTP `ping`con `404` . È diverso da un semplice
  `-32601`proveniente da un endpoint che non supporta affatto `404` MCP.
  Una richiesta POST di notifica accettata restituisce
- senza corpo. Il core di luglio `202 Accepted` non definisce notifiche client che un client HTTP debba inviare; per annullare una
  richiesta HTTP, chiudi la risposta.
  Quando una chiamata emette aggiornamenti sull'avanzamento prima di terminare, il server invia una
- risposta. I server DOVREBBERO inviare
  `text/event-stream` affinché `X-Accel-Buffering: no` i proxy non la memorizzino nel buffer; inoltre, commenti SSE periodici la mantengono attiva. Una chiamata che
  non emette nulla restituisce semplice JSON.
  e

`test_http_request_contract_and_boundary` in
`test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json`
test [.py/test_advancedverificano ogni caso.](../../../../05-AdvancedTopics/tests/test_advanced.py) Per i fallimenti attesi degli strumenti, solleva l'eccezione

dell'SDK; non restituire una stringa apparentemente riuscita che inizi con "Error". Non esporre URL `ToolError` del provider contenenti chiavi, token o payload grezzi delle eccezioni.
Logging ed estensioni
Scrivi i log operativi su stderr per stdio, mai su stdout. Per la telemetria in produzione, preferisci

## OpenTelemetry. Il Logging di protocollo è deprecato; se lo

mantieni, imposta
su
ogni `io.modelcontextprotocol/logLevel` chiamata che lo richiede **e non inviare messaggi di protocollo per le chiamate che lo omettono.** e
sono stati rimossi. `logging/setLevel`
I Tasks di lunga durata sono stati spostati fuori dal core nell'estensione `ping` Tasks

. Negozia esplicitamente il supporto alle estensioni. Non copiare gli esempi sperimentali precedenti
[o](https://modelcontextprotocol.io/extensions/tasks).
in un'implementazione attuale. Questo esempio essenziale, con limiti definiti,
`tasks/result` non annuncia Tasks. `tasks/list` Esercitazione
Esamina nel test il risultato MRTR grezzo. Rifiuta la richiesta di input e verifica che non venga restituito alcun brief. Aggiungi un test di annullamento durante un'operazione del provider che controlli, includendo la pulizia delle sue risorse, invece di presumere che l'annullamento

## annulli un'azione esterna.

Verifica e riepilogo
Un risultato
autorizza un effetto collaterale? No. Richiede
ulteriori dati; l'autorizzazione e l'eventuale approvazione necessaria restano separate.

## L'individuazione descrive le funzionalità e ogni richiesta attuale include i propri

metadati, anziché basarsi su una sessione di protocollo. `input_required` Riferimenti
Cronologia delle revisioni
MRTR
Codice sorgente di Python SDK v2.3.0

## Prossimo capitolo

- [Precedente](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [trasporto personalizzato](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Successivo](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## ragionamento multi-agente avversario

**Precedente:** [trasporto personalizzato](../mcp-transport/README.md) ·
**Successivo:** [ragionamento multi-agente avversario](../mcp-adversarial-agents/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->