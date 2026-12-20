# Esempio di MCP per una calcolatrice Python

Questa lezione è conforme alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Usa CPython **3.13.17** e **mcp==2.3.0**.

Questo esempio facoltativo accompagna [il tuo primo server](../../01-first-server/README.md).
Espone quattro strumenti aritmetici tramite una connessione stdio locale; non
richiede un servizio IA né una chiave API.

## Cosa imparerai

Esegui una calcolatrice locale e individua come segnala una divisione non valida.

## Prerequisiti

Rivedi la lezione sul primo server qui sopra e usa CPython 3.13.17 con MCP
Python SDK.

## Configurazione ed esecuzione

Da questa directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python mcp_calculator_server.py
```

Su macOS o Linux, attiva con `source .venv/bin/activate`.
Il server attende JSON-RPC su stdin. Configura un host MCP moderno con
l'eseguibile Python di questo ambiente e il percorso assoluto dello script.
È normale che il processo attenda un client invece di mostrare una pagina web.
Premi Ctrl+C per arrestarlo.

## Cosa impari e verifichi

L'SDK genera schemi per `add`, `subtract`, `multiply`, e `divide`.
Ogni schema descrive gli input previsti dallo strumento. Stdio indica che client e
server comunicano tramite input e output standard.
La divisione per zero genera `isError: true`; non è una stringa che simula un esito positivo.
L'esempio usa il rilevamento e i metadati nativi dell'SDK, non wrapper di
stream personalizzati che inseriscono versioni o riscrivono le risposte di errore.

Dalla directory principale del repository:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
python -m pytest -q 03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

Consulta la [matrice di test condivisa](../../tests/python/README.md) per la copertura del protocollo
e le limitazioni. `test_calculator.py` funziona anche autonomamente con pytest.

## Risoluzione dei problemi

Se Python non riesce a importare `mcp`, attiva l'ambiente virtuale e installa
`requirements.txt` da questa directory di esempio. Se `pytest` non è presente, installa
i requisiti di test mostrati sopra. Un host dovrebbe avviare il server come sottoprocesso stdio
anziché connettersi a una porta HTTP.

Schema di riferimento: [strumenti ufficiali dell'SDK](https://py.sdk.modelcontextprotocol.io/servers/tools/).

## Verifica la tua comprensione

Cosa succede quando il divisore è zero? Lo strumento restituisce un risultato di errore.

## Riepilogo

Il server locale espone quattro strumenti aritmetici e rifiuta la divisione per zero.

## Prossimi passi

Prosegui con [il tuo primo client](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->