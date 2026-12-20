# Prove di convalida

Questa lezione è rivolta alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Data di convalida: **2026-12-03 UTC**. Ambiente: Windows x64 isolato
**CPython 3.13.17** ambiente virtuale, **mcp 2.3.0**.

## Riprodurre i controlli

Da `11-MCPServerHandsOnLabs/solution`, eseguire:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m compileall -q server.py retail.py client.py ingest.py tests
```

L'ambiente virtuale è stato creato usando l'interprete selezionato CPython 3.13.17
Le dipendenze sono state installate correttamente con pip ordinario e
verifica dei certificati, dopo il fallimento dell'handshake TLS di uv durante il download dei pacchetti.
Non sono stati usati pacchetti globali né flag per aggirare TLS.

## Prove osservate

| Controllo | Risultato e limiti |
| --- | --- |
| Ripristino delle dipendenze | SUPERATO in un nuovo ambiente isolato usando i requisiti fissati |
| Suite pytest predefinita | SUPERATO: **39 superati, 1 ignorato**, con gli avvisi trattati come errori (`-W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning`); non restano avvisi di deprecazione dell'SDK |
| Coerenza delle dipendenze | SUPERATO: `python -m pip check` non segnala requisiti non soddisfatti |
| Compilazione Python | SUPERATO: il codice sorgente e i test di runtime vengono compilati |
| Lint Markdown | SUPERATO: markdownlint-cli2 0.24.2, 17 file Markdown, nessun problema; le righe di codice lunghe nelle tabelle/sono esentate dalla configurazione circoscritta del modulo |
| Esempi PowerShell | SUPERATO: tutti i blocchi PowerShell sono stati analizzati con il parser PowerShell nativo; il solo fatto che i comandi esterni vengano analizzati non significa che siano stati eseguiti |
| Instradamento degli strumenti dell'SDK ufficiale | SUPERATO per tutti e cinque gli strumenti, entrambe le modalità di ricerca, la convalida, gli archivi negati, i casi di annullamento ed errore delle dipendenze; la discovery esplicita sul wire convalida/l'adozione della risposta del server e verifica la versione selezionata |
| JSON-RPC su stdio | SUPERATO: discovery, tipi di risultato richiesti, errore di versione non supportata `-32022`, errore di risorsa mancante `-32602`, MRTR, registrazione dell'operatore su stderr e nessuna notifica di log del protocollo anche quando viene `logLevel` fornito |
| Limite del database | SUPERATO con pool iniettato: contesto tenant locale alla transazione, valori SQL associati/rollback e rilascio in caso di errori e annullamento |
| Limite del provider | SUPERATO con client HTTP reale e trasporto iniettato: distribuzione, ambito, corpo della richiesta, convalida dei vettori ed errori con dati sensibili oscurati |
| Esempi di documenti | Estratti di codice sorgente Python e sintassi di/configurazione SQL/i controlli di forma vengono eseguiti nella suite pytest predefinita; non si tratta di esecuzioni su servizi esterni |
| Inspector 2.17.0 | SUPERATO: modalità moderne `tools/list` e `tools/call` per tutti e cinque gli strumenti con l'app stdio reale/router con dipendenze esterne solo di test |

Inspector è stato compilato a partire dal codice sorgente ufficiale della versione 2.17.0 in
`2069a1a4d8c777360621f4c90c04017012bd5fae`, usando Node.js **26.14.0**.
Questa è **una prova di interoperabilità con una compilazione dal codice sorgente**, non un'affermazione che l'artefatto npm
pubblicato sia stato installato. L'invocazione della CLI ha usato l'interprete Python dell'app
e
`tests/stdio_server.py`, `--method tools/list`, `--protocol-era modern`, e
`--connect-timeout 15000`. Ogni strumento è stato poi invocato con `--method tools/call`,
il suo `--tool-name`, ed esplicito `--tool-args-json`.

L'SDK contrassegna come deprecato il suo helper di notifica dei log (SEP-2577). L'
applicazione non lo invoca più: lo strumento di report registra un conteggio di righe sanificato
tramite il modulo `logging` di Python su stderr. Prima di questa modifica, la suite
generava quattro `MCPDeprecationWarning` messaggi dalla chiamata all'helper; con
gli avvisi trattati come errori, ora viene superata senza problemi. Il test del protocollo stdio verifica
che non venga inviato alcun `notifications/message` anche quando una richiesta fornisce
`io.modelcontextprotocol/logLevel`, che la riga su stderr compaia e che non esista alcuna
modifica persistente del livello di log.

### Riconvalida della modifica alla registrazione dei log del 2026-12-04

La suite è stata rieseguita il 2026-12-04 UTC con CPython 3.13.17 e le dipendenze fissate
`mcp 2.3.0`. `httpx2` si è risolto nella versione **2.16.2** anziché nella versione fissata
**2.17.0**: l'indice dei pacchetti raggiungibile si è fermato alla versione 2.16.2 e l'host del file PyPI
non ha completato l'handshake TLS da quella macchina. `mcp 2.3.0` richiede solo
`httpx2>=2.10.0`, ma il pin esatto **2.17.0 NON È VERIFICATO** qui. Non sono stati usati
flag per aggirare TLS né installazioni globali. Inspector **non è stato** rieseguito per
questa modifica alla registrazione dei log; le prove di Inspector qui sopra la precedono.

## Regressione della discovery in modalità fissa

L'SDK 2.3.0 precarica una discovery sintetica per `Client(mode="2026-07-28")`;
`session.discover()` e può restituirla senza inviare una richiesta. L'esempio e i
test del protocollo ora invocano `send_discover("2026-07-28")`, convalidano la risposta grezza
come `DiscoverResult`, la adottano e verificano `session.protocol_version`.

La nuova regressione del punto di ingresso dell'esempio falliva con il client originale:
non rilevava alcuna richiesta di discovery. Con il client corretto, invece, il test passa tramite
l'instradamento reale dell'SDK. I controlli mirati del protocollo, di stdio e dei documenti hanno restituito
**24 superati** (in quel momento, con quattro avvisi dell'helper di log dell'SDK, poi rimossi):

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py tests\test_documents.py
```

La suite completa è stata rieseguita con il risultato riportato sopra. Le prove precedenti di Inspector
restano indipendenti; Inspector non è stato rieseguito per questa correzione del client Python.

## Non verificato esplicitamente

- **PostgreSQL live/pgvector/RLS:** nessun database di test configurato e popolato.
  `test_live_database.py` viene ignorato esplicitamente senza `TEST_DATABASE_URL`.
  Mock e parser SQL non sono considerati prove di RLS.
- **Foundry:** nessun endpoint live, distribuzione o credenziale Azure; acquisizione reale,
  autorizzazione del provider, qualità della similarità, latenza e comportamento delle quote non verificati.
- **VS Code:** nessuna interazione con l'applicazione desktop né test di interoperabilità con la versione esatta dell'host.
- **Container:** nessuna compilazione Docker/né esecuzione dell'immagine di base/né convalida della piattaforma.
- **Cloud:** nessuna distribuzione Azure né test del gateway del/server di autorizzazione HTTP,
  failover di PostgreSQL HA/né verifica della ricezione in Application Insights o misurazione dei costi cloud.
- **Carico/backup:** nessun benchmark su scala di produzione né test live di ripristino/da backup.

Si tratta di esercitazioni di accettazione esterne con prerequisiti chiari, non di motivi
per lasciare l'app MCP eseguibile su un protocollo più vecchio. La
[lezione/mappa delle fonti](../README.md) distingue l'implementazione dal lavoro guidato
dell'operatore.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->