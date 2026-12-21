# Implementazione del server MCP

Questa lezione è rivolta a [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Usa CPython **3.13.17**, **mcp 2.3.0**, e l'Inspector opzionale **2.18.0**.
Il [codice sorgente condiviso](../../../../11-MCPServerHandsOnLabs/solution/server.py) utilizza l'SDK ufficiale con la sua classe
di alto livello `MCPServer` .
Dedica 45–90 minuti, esclusa la configurazione. Completa [lab 04](../04-Database/README.md)
e configura l'accesso con credenziali limitate al database per eseguire il client reale. I
test offline del protocollo richiedono solo la [configurazione locale](../solution/README.md#run-without-external-services).

## Obiettivi di apprendimento

- Crea un server MCP ben organizzato con l'SDK ufficiale aggiornato.
- Integra il pooling delle connessioni e una gestione esplicita degli errori.
- Crea strumenti per l'introspezione dello schema e l'esecuzione di query.
- Limita il contesto RLS a una singola operazione.
- Aggiungi controlli dello stato e osservabilità.
- Esegui i test in locale e connettiti a un host VS Code compatibile.

## Esamina i punti di composizione

La [factory del server](../../../../11-MCPServerHandsOnLabs/solution/server.py) accetta un `Repository`, un
`Embedder`e un `Principal`. Registra cinque strumenti in un ordine stabile.
Il codice di `main` produzione crea queste dipendenze durante il lifespan dell'SDK;
i test iniettano le dipendenze esterne, ma usano comunque il router reale dell'SDK.

Le due importazioni chiave, copiate dal codice sorgente testato, sono:

```python
from mcp import types
from mcp.server.mcpserver import Context, MCPServer
```

`Context` è limitato alla richiesta. Fornisce i metadati del protocollo correnti e le risposte di input MRTR
. Non è il posto in cui conservare la selezione di uno store dell'utente/per le chiamate future
, e i relativi helper per le notifiche dei log del protocollo sono deprecati in
2026-07-28; invia i log al modulo Python `logging` su stderr.

`dependencies` in [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) apre e chiude il pool asyncpg, le credenziali Entra e il client HTTP. All'avvio rifiuta i ruoli di superutente e
di runtime. Segui
`BYPASSRLS` il [lab 04](../04-Database/README.md) per assicurarti che
il ruolo non sia proprietario e disponga solo delle autorizzazioni previste.

## Esegui la discovery prima di chiamare gli strumenti

Esegui [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py), non una sequenza di inizializzazione legacy.
Utilizza `Client(..., mode="2026-07-28")` e invia esplicitamente
`client.session.send_discover("2026-07-28")` prima `client.call_tool`.
Convalida la risposta con `types.DiscoverResult.model_validate`, adotta
quel risultato e verifica che `client.session.protocol_version` sia `2026-07-28`.
Nell'SDK 2.3.0, la modalità fissa precarica dati di discovery sintetici: la chiamata a
`client.session.discover()` da sola può restituire la cache senza contattare il
server. L'invio esplicito della richiesta verifica il supporto effettivo del server.

L'SDK crea metadati riservati per ogni richiesta e serializza i campi Python
snake_case in
`resultType: "complete"`; le risposte MRTR contengono `resultType: "input_required"`.
Le versioni non supportate generano `-32022`, come rilevato dal test sul protocollo wire.

Non aggiungere opzioni di inizializzazione della connessione/o della sessione. Gli argomenti store e data
appartengono a ogni richiesta. Per questo esercizio locale, l'app usa intenzionalmente stdio;
per Streamable HTTP remoto serve un
[confine di autorizzazione](../02-Security/README.md#design-a-remote-http-authorization-boundary).

## Esegui l'applicazione

Completa la [configurazione](../solution/README.md) e predisponi prima un database.
Da `solution`, con valori di ambiente attendibili specificati:

```powershell
.\.venv\Scripts\python.exe client.py
```

Questo avvia il server come processo figlio, esegue la discovery e richiede il
report di Seattle per `[2026-01-01, 2027-01-01)`. Con i dati seed sintetici,
il report contiene Rain jacket, due unità e ricavi pari a `"160.00"`. Gli errori fanno sì che
il client si interrompa invece di stampare un risultato vuoto come se fosse "riuscito".

Per consentire a un altro host di avviare il processo, configuralo in modo che esegua `server.py`
con lo stesso ambiente virtuale. Non stampare manualmente banner o dati diagnostici su stdout: stdout è gestito dal trasporto stdio. I log usano stderr.
I log usano stderr.

## Esamina lo stato e gli errori

`health(store_id)` autorizza lo store e controlla il database usando lo stesso percorso con ambito di transazione degli strumenti per i dati. Non è un endpoint di amministrazione pubblico e non autenticato
.
amministrazione. `schema(store_id)` restituisce i metadati delle tabelle/e delle colonne
visibili al ruolo con privilegi limitati, non il contenuto dei record dei clienti.

Esegui i test offline del protocollo prima di connettere servizi esterni:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py
```

I test eseguono ogni strumento tramite il routing ufficiale dell'SDK e verificano separatamente il protocollo stdio grezzo.
Non certificano la disponibilità di un database reale.

## Esercitati

Traccia il `sales_summary` decoratore, lo schema, la convalida degli argomenti, il controllo del principal
la chiamata al repository e il risultato serializzato. Da `solution`, esegui il
test esistente per le richieste non valide:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py -k invalid_or_unauthorized
```

Esamina il caso relativo all'intervallo di date e verifica che il test assicuri l'assenza di chiamate alle dipendenze.
Confronta un errore dello strumento con un errore del protocollo per una revisione non supportata.

Verifica la tua comprensione: un intervallo di date non valido è un errore dello strumento; una versione del protocollo non supportata viene rifiutata al confine del protocollo con
Un intervallo di date non valido è un errore dello strumento; una versione del protocollo non supportata viene rifiutata al confine del protocollo con `-32022`.

## Cosa hai imparato

L'SDK fornisce i meccanismi del protocollo; il codice dell'applicazione fornisce operazioni limitate
e autorizzazione. [Precedente: progettazione del database](../04-Database/README.md) |
[Successivo: sviluppo degli strumenti](../06-Tools/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->