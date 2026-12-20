# Task in Python

Questa lezione è pensata per [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Abilita l'estensione `io.modelcontextprotocol/tasks` , salva un handle dell'attività,
Leggi
[la panoramica della lezione](../../README.md) per prima cosa.

## Prerequisiti e configurazione

Usa Python 3.13.17. In questa directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Su macOS/Linux, attiva con `source .venv/bin/activate` invece.
L'unico vincolo di versione è MCP SDK 2.3.0. SQLite è incluso in Python.

## File

| File | Funzione |
| --- | --- |
| `server.py` | Il server dei report. `TasksExtension` serve il contratto wire di Tasks e archivia le attività in SQLite. |
| `client.py` | I modelli Tasks, `TaskClient`, `TasksClientExtension`, e una demo stdio che si riavvia durante un'attività. |
| `wire_trace.py` | Esegue il server su HTTP Streamable in memoria con due client demo e registra il protocollo wire. |
| `fixtures/wire-trace-2026-07-28.json` | La traccia wire archiviata. |
| `test_tasks.py` | 21 test, uno per ogni comportamento nella [lezione](../../README.md#verify-the-behavior). |

## Esecuzione

```powershell
python -W error client.py
```

Il client avvia `server.py` tre volte tramite stdio. Ogni processo server
condivide un file SQLite, così il terzo processo può riprendere un'attività creata dal secondo
processo. Il client stampa un report JSON. Confrontalo con l'
[output previsto](../../README.md#run-the-lab).

Il client elimina la propria directory di stato (`.task-state`) all'uscita. Per conservare
`tasks.db` e `handle.json` per poterli esaminare, esegui
`python -W error client.py --keep-state`.

## Verifica la traccia wire

```powershell
python -W error wire_trace.py --check
```

Aspettati una riga che inizi con `Checked 8 exchanges` e termini con
`every request sent 2026-07-28.` Il controllo conferma anche che ogni
`tasks/*` richiesta includeva il proprio ID attività nell' `Mcp-Name` intestazione.

La fixture registra il nome e la versione del client propri dell'SDK. Dopo aver aggiornato
l'SDK, rigenerala con `python -W error wire_trace.py` e controlla il
diff prima di eseguirne il commit.

## Verifica

```powershell
python -W error -m unittest -v test_tasks
```

Aspettati 21 test superati. La maggior parte viene eseguita su un server HTTP Streamable in memoria
con un orologio fittizio, quindi non ci sono attese né porte in ascolto. Il
test di riavvio chiude un server e un client, quindi avvia un nuovo server e client
sullo stesso file SQLite. Il test del client documentato esegue `client.py` come
sottoprocesso.

Puoi eseguire gli stessi test anche con pytest:

```powershell
python -m pytest -q -p no:cacheprovider
```

Aspettati `21 passed, 6 subtests passed`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->