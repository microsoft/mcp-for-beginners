# Concetti fondamentali dell'architettura

Questa lezione è rivolta a [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Usa CPython **3.13.17**, **mcp 2.3.0**, e Inspector, facoltativo **2.18.0**.
Questa è una lezione di architettura per l' [app condivisa](../solution/README.md),
non un secondo server autonomo.
Leggi prima l'
[introduzione](../00-Introduction/README.md) ; l'esercitazione offline
richiede anche la [configurazione della soluzione](../solution/README.md#run-without-external-services).

## Obiettivi di apprendimento

- Analizzare i livelli del protocollo, del business, dei dati e dell'infrastruttura.
- Spiegare le responsabilità di ciascun componente.
- Progettare uno schema relazionale multi-tenant.
- Implementare il pooling e la gestione del ciclo di vita delle risorse.
- Applicare modelli di gestione degli errori e di logging.
- Valutare i compromessi architetturali.

## Seguire il grafo delle dipendenze

| File | Responsabilità | Leggilo per |
| --- | --- | --- |
| [server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) | `MCPServer`, strumenti, controlli del principal, MRTR | Confini delle richieste |
| [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) | Impostazioni, protocolli per repository ed embedder, adattatori reali | Ciclo di vita delle risorse e SQL |
| [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) | Tabelle retail, chiavi, RLS e indici | Integrità dei dati |
| [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py) | Client ufficiale, individuazione e chiamate esplicite | Flusso del protocollo lato host |
| [ingest.py](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) | Ingestione di embedding riservata agli operatori | Separazione tra autorizzazioni di lettura e scrittura |

`create_server(repository, embedder, principal)` compone l'SDK ufficiale con
dipendenze esterne iniettate. In produzione vengono creati adattatori reali in
`dependencies`; i test creano oggetti fittizi nel pacchetto di test. In produzione non esiste alcuna variabile d'ambiente che disabiliti la sicurezza o sostituisca il database con dati fittizi.
variabile d'ambiente che disabiliti la sicurezza o sostituisca il database con dati fittizi.

Durante il ciclo di vita in produzione, il pool e il client HTTP vengono aperti una volta e chiusi all'
arresto. Ogni operazione sul database acquisisce una propria connessione e transazione.
Non conservare una connessione acquisita, la selezione del negozio o un token bearer su un
oggetto globale di processo "utente corrente".

## Separare il ciclo di vita del trasporto dall'autorità

Le richieste MCP 2026-07-28 sono autonome. Riutilizzare una connessione HTTP o una pipe
stdio non autentica una nuova operazione. Il principal del processo locale è
stabilito dal suo operatore fidato, mentre ogni chiamata allo strumento fornisce il negozio e i
parametri della query.

Per operazioni remote multiutente, ricava un principal da un token convalidato a
**ogni richiesta HTTP**, quindi usa quel principal, limitato alla richiesta, nello stesso
confine del servizio. Non renderlo `ALLOWED_STORES` controllabile dal client né usare un'intestazione inoltrata
come identità senza un contratto protetto e autenticato con il gateway.

Per queste query circoscritte non serve un handle applicativo condiviso tra chiamate. Se
aggiungi la paginazione o un'attività di generazione di report, rendi l'handle esplicito, opaco, di breve durata,
revocabile e vincolato al chiamante autenticato, al tenant, all'operazione e agli
argomenti normalizzati. Ripeti l'autorizzazione a ogni consultazione. Un handle non è una credenziale
bearer né un'autorizzazione a cambiare negozio.

## Progettare il livello del database

Ogni tabella appartenente a un tenant include `store_id`. Le chiavi esterne composite impediscono che
una voce di riga in un negozio faccia riferimento al prodotto o alla vendita di un altro negozio.
Le query includono un predicato esplicito sul negozio **e** usano RLS come ulteriore livello di difesa.

`PostgresRepository.connection` apre `transaction(readonly=True)` ed esegue chiamate
`set_config('app.store_id', $1, true)`. Il passaggio finale `true` rende il contesto
locale alla transazione. Commit, rollback e annullamento devono tutti rilasciare la
connessione senza lasciare associato il negozio del chiamante successivo.

Il ruolo di runtime non è proprietario di tabelle, superuser o `BYPASSRLS` ruolo. Dispone solo dei privilegi
SELECT. Il pool limita a cinque il numero di connessioni simultanee e
impone un timeout di dieci secondi per i comandi/delle query. Sono limiti di esempio,
non indicazioni universali per il dimensionamento.

## Scegliere errori e telemetria utili

Gli errori previsti di input, autorizzazione e dipendenze diventano errori dello strumento,
non report vuoti presentati come riusciti. I dettagli del database/restano nella diagnostica per gli operatori
solo come tipi di errore ripuliti. I nomi degli strumenti e il tempo trascorso sono
etichette operative sicure; prompt grezzi, valori SQL, token e righe dei clienti
non lo sono.

Lo strumento di report scrive su stderr il conteggio delle righe ripulito tramite il modulo Python
`logging` module. Non invia notifiche di logging MCP: il logging del protocollo
(`logging/setLevel`, `notifications/message`) è deprecato in 2026-07-28, quindi
l'esempio non dipende dall'helper di logging deprecato dell'SDK. Una richiesta che
fornisce la chiave di `io.modelcontextprotocol/logLevel` metadati continua a non ricevere alcuna notifica di logging del
protocollo. I log per gli operatori restano su stderr, così stdout rimane JSON-RPC MCP.
JSON-RPC MCP.

## Esercitazione

Esegui [la suite offline](../solution/README.md#run-without-external-services).
Segui nel codice sorgente e nei test un report riuscito e un errore del database.
Poi disegna il tuo confine tra i livelli per un principal remoto autenticato con token,
senza modificare l'interfaccia del repository.

Confronta una progettazione RLS con schema condiviso con database separati per tenant. Discuti
il numero di connessioni, le migrazioni, il ripristino dei backup, gli errori degli operatori e il raggio
d'impatto. Spiega perché forzare le scansioni degli indici o aumentare il pool senza misurazioni
può peggiorare le prestazioni.

Verifica la risposta: un'impostazione del negozio locale alla transazione termina con la transazione,
mentre il pool può riutilizzare la connessione. Un database separato per tenant offre
un confine di isolamento diverso, ma comporta lavoro aggiuntivo di provisioning e migrazione.

## Cosa hai imparato

Condividi l'infrastruttura, non l'autorità implicita dell'utente.
[Precedente: introduzione](../00-Introduction/README.md) |
[Successivo: sicurezza e multi-tenancy](../02-Security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->