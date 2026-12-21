# Adattare un trasporto senza modificare MCP

Questa lezione è rivolta a [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Usa Python **3.13.17** e l’ufficiale `mcp` SDK **2.3.0**, fissato in
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Livello 5 · Avanzato · Stima 60–120 minuti**, esclusi configurazione, download,
e provisioning cloud. Completa [Modulo 09](../../09-CaseStudy/README.md)
e prepara l’ [ambiente di test locale](../README.md#run-and-validate).
Un trasporto trasferisce i messaggi MCP tra un client e un server.
Un messaggio tossico fallisce ripetutamente durante l’elaborazione e richiede una politica di
gestione deliberata invece di un ciclo di tentativi infinito.
Un’operazione idempotente può essere ripetuta senza causare un effetto aggiuntivo.
Eventi inviati dal server (SSE) è un modo per consentire a un server di inviare eventi tramite HTTP.
JSON-RPC è il formato dei messaggi usato per richieste e risposte.
Una richiesta con più round trip (MRTR) consente a un server di richiedere input prima che il client
riprovi l’operazione con una risposta.

## Obiettivi di apprendimento

- Separare JSON-RPC/e la semantica MCP dal meccanismo di recapito di un trasporto.
- Implementare code limitate, correlazione delle risposte e pulizia delle cancellazioni.
- Conservare i metadati per ogni richiesta e il comportamento attuale di individuazione.
- Valutare le architetture Event Grid/e Event Hubs senza inventare interfacce SDK.
- Preferire i trasporti standard quando un client interoperabile deve connettersi.

## Eseguire l’esempio

Il [trasporto basato su code](../../../../05-AdvancedTopics/samples/queue_transport.py) dimostra
il confine dell’adattatore. Usa callback pubblici di basso livello `Server` callback,
flussi di memoria dell’SDK ufficiale e `ClientSession`.

A partire da `05-AdvancedTopics`:

```powershell
python samples\queue_transport.py
python -m pytest tests\test_advanced.py -q
```

L’esempio con le code elenca uno `echo` strumento e ne stampa `Bounded queue transport`.
I test mostrano il riepilogo dei successi/e degli errori. Se `mcp` non è possibile importarlo, attiva
l’ambiente dalla [configurazione del modulo](../README.md#run-and-validate).

Due code limitate, ciascuna con un solo messaggio, trasportano `SessionMessage` oggetti tra il
client e il server. L’SDK gestisce gli ID delle richieste, l’individuazione, i metadati della versione,
gli schemi e i contenitori delle risposte. L’adattatore avvia il server in un gruppo di task
e lo annulla, quindi/lo attende quando la connessione si chiude. La convalida del payload
limita l’input dell’eco a 1.000 caratteri.

Si tratta di un **trasporto didattico in-process,**, non di un formato wire per broker,
di una coda durevole o di un meccanismo di autorizzazione distribuito. Non dichiara di fornire connettività
a Event Grid, Event Hubs, Kafka o Pulsar. Un vero adattatore di rete
deve serializzare e convalidare i frame e autenticare i propri peer in modo indipendente.

## Mantenere il contratto attuale

Ogni richiesta è autonoma; l’individuazione non crea una sessione.
Usa `server/discover`, la versione per ogni richiesta e le capacità del client, e
`resultType` nei risultati. Gli elenchi stabili includono gli attuali suggerimenti della cache. Mantieni distinta l’identità del messaggio del
trasporto dall’ID della richiesta JSON-RPC.

Recapita le notifiche di avanzamento e diagnostica associate alla richiesta insieme all’operazione
da cui hanno origine. Restituisci i risultati MRTR `input_required` ed elabora il nuovo tentativo del
client invece di inviare chiamate RPC inverse non richieste. Convalida qualsiasi
stato di continuazione e non dedurre le autorizzazioni da una partizione della coda.

La consegna almeno una volta di un broker durevole non rende un’operazione con effetti collaterali
esattamente una volta. Definisci l’idempotenza a livello applicativo, l’eliminazione dei duplicati, la conservazione
limitata, le scadenze, l’annullamento e la gestione dei messaggi tossici. Una nuova consegna
dopo un esito incerto non deve eseguire silenziosamente due volte un’operazione a pagamento.

## Alternativa HTTP standard

L’ [esempio HTTP](../../../../05-AdvancedTopics/samples/http_server.py) usa il trasporto ufficiale Streamable HTTP
e i controlli Host e Origin/su loopback. Eseguilo dalla directory del modulo:

```powershell
python samples\http_server.py
```

Le richieste POST attuali includono `Mcp-Method` e `Mcp-Name` quando richiesto.
`MCP-Protocol-Version` I metadati del corpo devono corrispondere. Gli stream GET, gli ID degli eventi SSE,
la nuova consegna `Last-Event-ID` e le intestazioni di sessione del protocollo non fanno parte del trasporto attuale. Le notifiche di modifica di lunga durata usano uno stream POST
abilitato esplicitamente.
`subscriptions/listen` POST in streaming.

Il server aritmetico locale è intenzionalmente non autenticato e non contiene dati
protetti. Usa l’ [esempio OAuth](../mcp-oauth2-demo/README.md) prima di
progettare una distribuzione remota protetta.

## Esercizio di progettazione con Event Grid ed Event Hubs

Mantieni un endpoint MCP standard al confine e usa il broker dietro uno strumento,
a meno che client e server non implementino intenzionalmente lo stesso trasporto
personalizzato. In questo modo si preserva l’interoperabilità dei client e si isolano le semantiche di
recapito del broker dal comportamento del protocollo.

Per Event Grid, decidi come un webhook conferma la ricezione separatamente
dal completamento dello strumento, come vengono rilevati gli eventi duplicati e dove è possibile
recuperare una risposta. Per Event Hubs, definisci le chiavi di partizione, i checkpoint dei consumer,
l’ordinamento e la conservazione. In entrambe le architetture, usa credenziali gestite, privilegi minimi,
crittografia, telemetria sicura e autorizzazioni per ogni operazione.

Verifica la consegna fuori ordine, la consegna duplicata, i messaggi troppo grandi,
l’annullamento, le richieste scadute e le risposte perse. Misura la latenza e la profondità della coda
con un carico di lavoro limitato. I test dell’esempio con le code non dimostrano il comportamento effettivo di
consegna dei broker Azure, né la distribuzione o le prestazioni: per questi aspetti servono risorse predisposte
e test separati.

## Verifica e riepilogo

L’esempio con code in-process offre una consegna durevole? No. Le sue code limitate
dimostrano lo scambio di messaggi e la pulizia in un unico processo. Un adattatore distribuito
richiede comportamenti di autenticazione, consegna e riproduzione verificati in modo indipendente,
preservando al contempo il contratto di richieste e risposte MCP.

## Riferimenti

- [Requisiti del trasporto](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports)
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Prossimamente

**Precedente:** [progettazione del contesto](../mcp-contextengineering/README.md) ·
**Successivo:** [funzionalità del protocollo](../mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->