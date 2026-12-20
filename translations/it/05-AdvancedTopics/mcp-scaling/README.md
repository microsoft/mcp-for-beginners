# Scalare un'applicazione MCP senza stato

Questa lezione si basa su [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gli esempi eseguibili usano Python **3.13.17**, `mcp` **2.3.0**, e le
[dipendenze bloccate del modulo](../../../../05-AdvancedTopics/requirements.txt).

**Fase 5 · Avanzato · Durata stimata: 60–120 minuti**, esclusi configurazione, download
e provisioning cloud. Completa [Modulo 09](../../09-CaseStudy/README.md)
e prepara [l'ambiente di test locale](../README.md#run-and-validate).
La scalabilità aumenta la capacità aggiungendo risorse o copie del servizio (repliche).
Ad esempio, la latenza p95 è il tempo di risposta entro il quale è stato completato il 95% delle
richieste misurate.
Il tempo di permanenza (TTL) è l'intervallo durante il quale è possibile riutilizzare un risultato memorizzato nella cache.
Un'operazione idempotente può essere ripetuta senza causare effetti aggiuntivi.
Gli eventi inviati dal server (SSE) trasportano eventi del server tramite HTTP. JSON-RPC è il
formato dei messaggi usato per richieste e risposte.

## Obiettivi di apprendimento

- Scalare le repliche senza dipendere dallo stato della connessione MCP.
- Limitare CPU, I/O, concorrenza e costi del provider.
- Usare suggerimenti per la cache senza oltrepassare i limiti di autorizzazione.
- Progettare la gestione degli errori e misurare la velocità effettiva e la latenza di coda.

## Parti dal protocollo effettivo

Usa [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py). Espone uno strumento aritmetico
usa Streamable HTTP e
si associa solo all'interfaccia di loopback con controlli Host e Origin.

Da `05-AdvancedTopics`:

```powershell
python samples\http_server.py
```

Il server è in ascolto su `http://127.0.0.1:8000` e rimane in esecuzione finché non
premi Ctrl+C. Un processo in esecuzione, da solo, non dimostra la scalabilità. Se la
porta è già in uso, arresta l'altro servizio locale o scegli una porta libera in
una copia dell'esempio prima di riprovare.

Si tratta di un **fixture locale**, con dati pubblici, non di una distribuzione autenticata.
Per i carichi di lavoro protetti, parti dall'esempio
[OAuth](../mcp-oauth2-demo/README.md) e dai
[requisiti di sicurezza](../mcp-security/README.md) prima di esporre un servizio.

## Scalabilità orizzontale e verticale

Ogni richiesta corrente include la versione del protocollo e le funzionalità del client;
non c'è un handshake di inizializzazione né `Mcp-Session-Id`. Le repliche senza stato
possono gestire richieste indipendenti. La discovery non crea sessioni
persistenti e gli elenchi dei cataloghi non variano in base alla connessione.

Mantieni lo stato dell'applicazione in un servizio condiviso autorizzato, referenziato da
handle espliciti generati dal server. Il
[fixture del contesto](../../../../05-AdvancedTopics/samples/advanced_server.py) memorizza deliberatamente i suoi handle
a breve durata in un unico processo: dimostra la proprietà e la scadenza,
**non** un archivio distribuito. Spostarlo dietro un bilanciatore del carico senza
sostituire tale archiviazione renderebbe gli handle indisponibili sulle altre repliche.

Per la scalabilità verticale, riutilizza le connessioni ai provider, rendi l'I/O consapevole dell'annullamento,
evita di bloccare il ciclo degli eventi e limita il lavoro per chiamata. Il server di ricerca
riutilizza un singolo client HTTP; `stream_observations` accetta solo da 1 a 10 record.
Usa un pool di worker con limiti per i carichi di lavoro intensivi per la CPU, invece di creare
attività senza limiti.

## Memorizzazione nella cache

La discovery, gli elenchi e le letture delle risorse includono `ttlMs` e `cacheScope`.
Rispetta un TTL pari a zero e la distinzione tra dati pubblici e privati nella cache.
Le chiavi della cache per i contenuti protetti devono includere il contesto di autorizzazione e i
parametri pertinenti; un URI condiviso da solo non basta.

Restituisci gli strumenti in un ordine stabile e invalida intenzionalmente i dati memorizzati nella cache.
Non memorizzare mai nella cache un timeout dell'upstream o un errore di autorizzazione come risultato
vuoto ma riuscito. Rispetta i requisiti di aggiornamento e licenza del provider.

## Affidabilità e osservabilità

Imposta scadenze end-to-end e timeout per ogni provider. Limita i tentativi, aggiungi jitter
quando opportuno e richiedi l'idempotenza a livello applicativo per gli effetti collaterali
ripetuti. Una risposta disconnessa non dimostra che un'operazione non sia stata eseguita.
Gli ID degli eventi SSE e la `Last-Event-ID` consegna ripetuta non fanno parte del trasporto
corrente; invia di nuovo una richiesta appropriata con un nuovo ID JSON-RPC.

Misura il tasso di richieste, il tasso di errori, la profondità della coda, l'uso delle risorse e la latenza p50/p95/p99
. Escludi i token e i dati privati degli strumenti dalla telemetria. Distingui
gli errori di ammissione, gli errori dei provider e gli errori di protocollo.

## Verifica e riscontri

```powershell
python -m pytest tests\test_advanced.py tests\test_search.py -q
```

Questi sono controlli funzionali, non un benchmark di capacità. Progetta un test di carico
con un carico di lavoro fisso, un limite di concorrenza, una latenza obiettivo e un budget di errore.
Eseguilo su due repliche protette e su un archivio del contesto condiviso. I controlli locali
non dimostrano il carico distribuito, la scalabilità automatica o il failover nel cloud: questi aspetti
richiedono una distribuzione predisposta e relative misurazioni.

## Verifica e riepilogo

Due repliche possono condividere in sicurezza gli handle del contesto di questo fixture così com'è? No.
Gli handle risiedono in un unico processo. Una distribuzione con più repliche richiede un
archivio condiviso autorizzato, controlli a ogni utilizzo e una capacità misurata, anziché
dare per scontato che i test funzionali dimostrino un obiettivo di throughput.

## Prossimamente

**Precedente:** [chiamare direttamente un modello](../mcp-sampling/README.md) ·
**Successivo:** [sicurezza](../mcp-security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->