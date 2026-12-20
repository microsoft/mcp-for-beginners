# Esegui gli scenari illustrativi

Questa applicazione locale esercita il recupero di riferimenti per l'assistenza clienti,
il recupero di casi di formazione sanitaria e i calcoli finanziari tramite l'SDK
ufficiale MCP per Python. Tutti i dati di esempio sono inventati. Non chiama un modello,
invia un ticket, accede a una cartella clinica elettronica (EHR), prende una decisione finanziaria
o usa un servizio esterno.

Questa lezione è basata su [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Questo è l'esercizio locale per [Lezioni dalle prime adozioni](../../README.md).
Dedica 10–15 minuti a eseguirlo e ispezionarlo, esclusi l'installazione di Python e i
download delle dipendenze.

La lezione principale spiega stdio, JSON-RPC, schemi e altri termini MCP.
In Python, un decoratore registra una funzione con il server e un modello Pydantic
descrive e convalida dati strutturati.

## Obiettivi di apprendimento

- Esegui il client e identifica i risultati dei suoi tre strumenti sintetici.
- Spiega perché il prompt recuperato non impone di per sé una revisione umana.

## Requisiti

- Python 3.10 o versione successiva; la versione di riferimento dell'esempio è CPython `3.13.17`.
- `mcp==2.3.0`, bloccato in `requirements.txt`.
- `pytest==9.2.0` per i test, bloccato in `requirements-test.txt`.

Le versioni dell'SDK e del protocollo sono separate.

## Installazione ed esecuzione

Apri un terminale nella radice del repository, quindi passa alla directory dell'esempio:

```powershell
cd 07-LessonsfromEarlyAdoption\samples\python
```

In PowerShell su Windows:

```powershell
python -m venv .venv
$env:PYTHONUNBUFFERED = "1"
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe client.py
.\.venv\Scripts\python.exe -m pytest tests -q
```

Su macOS o Linux, passa a `07-LessonsfromEarlyAdoption/samples/python`,
usa `python3` per creare l'ambiente, esegui `export PYTHONUNBUFFERED=1`, e
sostituisci `.\.venv\Scripts\python.exe` con `./.venv/bin/python`.
Non sono richieste credenziali. Il client avvia e chiude un sottoprocesso stdio; non lascia
un servizio di rete in ascolto.

In caso di esecuzione riuscita, il client emette JSON contenente questi valori, tra
gli altri campi:

| Campo | Valore previsto |
| --- | --- |
| `protocol_version` | `"2026-07-28"` |
| `support.article_id` | `"KB-DEMO-001"` |
| `healthcare.case_id` | `"DEMO-001"` |
| `healthcare.synthetic` | `true` |
| `finance.expected_loss_usd` | `"12.00"` |
| `catalog.external_systems` | `[]` |

Il comando di test dovrebbe terminare con un numero diverso da zero di test superati e nessun
errore. Il client chiama i tre strumenti, legge la risorsa e recupera
il prompt di revisione in un'unica esecuzione; non invoca un modello.

Esegui `server.py` direttamente solo quando colleghi un client MCP stdio. Attende
JSON-RPC su stdin; non è un'applicazione terminale interattiva. Non stampare mai
messaggi diagnostici su stdout, perché quel flusso trasporta i messaggi del protocollo.

## Risoluzione dei problemi

- **Python non viene trovato:** Installa Python e riapri il terminale; usa
  `python --version` (oppure `python3 --version` su macOS/Linux) per verificarlo.
- **Impossibile installare una dipendenza:** Controlla l'accesso alla rete e la
  disponibilità dei pacchetti, quindi esegui di nuovo il comando di installazione nella directory dell'esempio. I file
  requirements fissano le dipendenze dirette, ma non tutti i pacchetti transitivi.
- **Impossibile trovare un modulo:** Esegui sia i comandi di installazione che quelli del client con il
  Python dell'ambiente virtuale, non l'interprete di sistema.
- **Il server sembra in attesa:** Interrompi un `server.py` avviato direttamente con
  Ctrl+C ed esegui `client.py` invece. Il server si aspetta messaggi di protocollo su
  stdin, non comandi digitati.
- **`server/discover` va in timeout:** Verifica che `PYTHONUNBUFFERED=1` sia impostato nel
  terminale e riprova il client. Non è noto se questo sia utile: l'SDK non
  passa quella variabile al sottoprocesso del server e si sono verificati timeout anche
  quando è impostata. Se il problema persiste, registra l'errore completo, la versione di Python
  e le versioni dei pacchetti installati. Le dipendenze transitive non bloccate possono variare
  tra un'installazione e l'altra.
- **Un test non riesce o l'output è diverso:** Controlla le versioni di Python e dell'SDK
  installato e leggi l'errore segnalato.

## Leggere l'implementazione

[server.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/server.py) registra strumenti, una risorsa e un prompt con
`MCPServer` decoratori. I modelli Pydantic generano schemi strutturati per l'output degli strumenti.
I tipi Python `Literal` limitano gli input di assistenza e sanitari a valori specifici
; gli schemi di stringhe decimali limitano gli input finanziari. Il server restituisce
errori espliciti degli strumenti per input non validi. Le annotazioni degli strumenti descrivono il comportamento
ma non concedono né impongono autorizzazioni.

[client.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/client.py) usa l'ambiente stesso `sys.executable` per il
sottoprocesso. Solo la modalità client bloccata fornisce il rilevamento sintetico in questo SDK,
quindi invia esplicitamente `server/discover`, convalida le versioni restituite
e adotta il risultato effettivo. Nessun rilevamento memorizzato nella cache viene accettato come prova.

[tests/test_scenarios.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) copre entrambi gli argomenti di assistenza,
il caso sanitario, tutte le primitive pubblicizzate, i limiti esatti di perdita e arrotondamento,
gli argomenti non validi, la risorsa mancante `-32602`, il client documentato
, i metadati grezzi dei risultati moderni e la versione non supportata `-32022`.

## Provenienza e limitazioni

La registrazione segue le fonti ufficiali in
`modelcontextprotocol/python-sdk@2118f14f8a19bc158d8a1cf90af58d85d187f849`:

- [Esempio di strumento e risorsa](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py).
- [Esempio di prompt](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/prompts/tutorial001.py).
- [Implementazione del client](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/client.py).
- [Implementazione del rilevamento e dell'adozione](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/session.py).

I dati di dominio e i calcoli sono esempi didattici originali, non copiati da
implementazioni per clienti o modelli clinici o/finanziari. È stato testato solo stdio locale.
HTTP, autenticazione, distribuzione, instradamento dei modelli, conformità, server esterni
e l'esecuzione su sistemi non Windows non sono stati testati. La compatibilità legacy dell'SDK
non è disabilitata né coperta da questi test.

## Riepilogo e passaggi successivi

Torna ai [tre scenari](../../README.md#three-illustrative-scenarios)
e confronta le relative descrizioni con l'output. L'esempio recupera dati sintetici
e un prompt di revisione; non impone l'approvazione né chiama un modello. Poi
prova la verifica delle conoscenze nella lezione principale.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->