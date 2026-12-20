# Test e debug

Questa lezione è rivolta alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Usa CPython **3.13.17**, **mcp 2.3.0**, e Inspector facoltativo **2.18.0**.
La [directory dei test](../../../../11-MCPServerHandsOnLabs/solution/tests) è codice sorgente eseguibile, non pseudocodice.
Dedica 45–90 minuti, esclusa la configurazione. Completa
[lo sviluppo degli strumenti](../06-Tools/README.md) e la
[configurazione offline](../solution/README.md#run-without-external-services).
I controlli del database live e del provider richiedono i servizi facoltativi nei laboratori 04
e 07; puoi comunque completare il percorso offline senza di essi.

## Obiettivi di apprendimento

- Implementare suite di test unitari e di integrazione.
- Scegliere i limiti di test appropriati per gli strumenti/e il database.
- Eseguire il debug degli errori di protocollo, applicazione, database e provider.
- Convalidare le prestazioni con un carico realistico.
- Monitorare i risultati con telemetria utile.
- Automatizzare i controlli deterministici in CI.

## Eseguire la suite offline

Da `solution`, dopo aver installato `requirements-test.txt`:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

| File di test | Evidenza | Non dimostra |
| --- | --- | --- |
| `test_protocol.py` | Client ufficiale reale/instradamento del server, tutti gli strumenti, ordine deterministico dell'elenco, MRTR, convalida, archivi negati, errori di dipendenza | Esecuzione della policy del database |
| `test_stdio.py` | Trasporto subprocess JSON-RPC reale, individuazione, `resultType`, errore di versione, errore di risorsa mancante, MRTR, logging su stderr senza notifiche di log del protocollo | Autorizzazione HTTP o interoperabilità con l'host |
| `test_database.py` | Impostazioni locali alla transazione, associazione dei parametri, rollback/contratto di rilascio | Applicazione di RLS da parte di PostgreSQL |
| `test_embeddings.py` | Client HTTP reale con trasporto iniettato, comportamento runtime del deployment/del corpo/contratto dell'audience, errori del provider | Una richiesta live a Foundry |
| `test_documents.py` | Istruzioni target correnti, Python/Sintassi SQL, forme JSON, estratti del sorgente, link locali | Cloud/comportamento runtime della configurazione |
| `test_live_database.py` | RLS reale con ruolo limitato e riutilizzo del pool, se configurati | HA cloud o scala di produzione |

I test double implementano le interfacce del repository/e del provider. L'app
non contiene una modalità mock né un flag di bypass. L'harness wire esegue un
punto di composizione solo per i test con la stessa registrazione degli strumenti e l'SDK reale.

## Esaminare il comportamento con più round trip

Il test manuale MRTR esamina il risultato intermedio `InputRequiredResult`, conferma
il metodo/e la forma dello schema, quindi riprova con `ElicitResult`. Inoltre prova una risposta di archivio
non autorizzata e gli esiti di rifiuto e annullamento. Il test JSON-RPC/osserva lo stesso flusso su una pipe stdio reale.
Il client di test usa la modalità corrente e invia esplicitamente

convalida e adotta la risposta e verifica la versione del protocollo selezionata. `server/discover`,
Un test di regressione esegue il punto di ingresso del client di esempio tramite l'instradamento reale dell'SDK
e richiede una richiesta di individuazione nonostante la cache sintetica di individuazione della modalità fissa.
Non inizializza una sessione legacy né deduce il supporto del protocollo dalla sola
versione del pacchetto.
è un risultato intermedio, non un report completato con successo.
`input_required` è un risultato intermedio, non un report completato con successo.

## Verificare separatamente PostgreSQL reale

Predisponi e popola un database dedicato come descritto nel
[laboratorio 04](../04-Database/README.md). Imposta `TEST_DATABASE_URL` su un login runtime con privilegi limitati
quindi esegui:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
```

Il test non crea né elimina mai un database. Non considera credenziali da superutente o
`BYPASSRLS` credenziali come prove valide. Usa un pool con una sola connessione per
verificare il riutilizzo del contesto, controlla i totali noti di Seattle/e Redmond, verifica il
diniego senza contesto, forza il rollback e tenta una scrittura vietata.

Senza quel DSN, pytest salta il controllo live. Il resto della suite non
dimostra che PostgreSQL abbia applicato RLS. Usa un database usa e getta già popolato, non
credenziali di produzione.

## Eseguire il debug per confine

Inizia con `test_protocol.py` per il comportamento aziendale, quindi `test_stdio.py` con
la serializzazione e l'inquadramento dei messaggi. Per gli errori live, controlla la/connettività del database con il login limitato prima di avviare un host MCP. Verifica la configurazione del provider
in modo indipendente, usando strumenti approvati e log sanificati.
Verifica la configurazione del provider in modo indipendente, usando strumenti approvati e log sanificati.

Usa breakpoint in `operation`, nella transazione del repository e nell'adapter del provider.
Registra il nome dello strumento, l'esito e la durata, non i valori di input o i token di accesso.
Mantieni stderr visibile all'operatore; non aggiungere mai chiamate diagnostiche `print` al
stdout del server stdio.

Il server registra tramite il modulo Python `logging` su stderr. Il logging del protocollo MCP
è deprecato in 2026-07-28, quindi l'esempio non chiama l'helper di notifica dei log dell'SDK. Il test wire verifica che una richiesta che fornisce
la
chiave di metadati non riceva comunque alcuna `io.modelcontextprotocol/logLevel` notifica di log
`notifications/message`, che la riga di log dell'operatore appaia su stderr e
che stdout resti JSON-RPC puro. Non chiama il metodo persistente
di livello di log rimosso. Esegui la suite trattando gli avvisi come errori per dimostrare che l'app non usa
alcun helper SDK deprecato:

```powershell
.\.venv\Scripts\python.exe -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning
```

## Progettare test di carico significativi

La latenza è il tempo impiegato da una richiesta. La latenza p95 è il valore al di sotto
del quale ricade il 95% delle latenze di richiesta osservate. Un job di integrazione continua (CI)
esegue automaticamente controlli sulle modifiche.

Usa dati sintetici e identità di carico separate. Aumenta la concorrenza per fasi,
mantenendo fisso un corpus di query di/rilevanza. Misura la latenza p50/p95/p99, i timeout
la frequenza, l'attesa del pool, la CPU del database/I/O, la limitazione del provider e la correttezza tra archivi
. Includi annullamenti, errori 429 del provider/e 5xx, cache fredde e una query lenta
mentre un altro archivio è attivo.

Indica la dimensione del dataset, i limiti del pool, la configurazione degli indici, l'hardware/e il livello del servizio,
il mix di richieste e la durata osservata. Un rapido ciclo di strumenti simulato è un microbenchmark di instradamento,
non una misura della capacità produttiva o dell'isolamento dei tenant.

## Contratto CI

CI dovrebbe usare CPython 3.13.17, installare `solution/requirements-test.txt`, ed eseguire
`python -m pytest -q` da `solution`. Interrompi il job in caso di codice di uscita diverso da zero.
Non servono credenziali live per i controlli predefiniti. Limita le credenziali di integrazione
a un job protetto e facoltativo; non esporle a codice non attendibile.

Le build dei container, il deployment cloud e l'interazione con l'interfaccia utente sono controlli separati
e non presupposti derivanti da un test unitario superato.

## Metti alla prova

Introduci un archivio errato in una richiesta solo di test e una risposta malformata del provider
nel trasporto simulato. Verifica che ciascuna fallisca al confine previsto.
Poi rimuovi le modifiche e ripeti il test. Scrivi quali prove servirebbero
per verificare ciascuna dipendenza esterna in un ambiente reale.

Verifica la comprensione: il superamento di `test_database.py` dimostra il contratto della transazione simulata,
non l'effettiva applicazione di RLS. Il test del database live configurato
è necessario per verificare la policy stessa.

## Cosa hai imparato

I test stabiliscono proprietà solo ai confini che esercitano.
[Precedente: ricerca semantica](../07-Semantic-Search/README.md) |
[Successivo: integrazione con VS Code](../09-VS-Code/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->