# Server stdio Python di basso livello

Questa lezione è in linea con [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esplora un server che gestisce richieste di strumenti MCP tramite input e output standard.
L'host avvia il server come sottoprocesso e scambia messaggi JSON-RPC
(richieste e risposte strutturate) tramite questi flussi.

## Cosa imparerai

Usare gestori di basso livello per elencare gli strumenti e convalidare le chiamate.

## Prerequisiti

Usa CPython **3.13.17** e **mcp==2.3.0**.

## Configurazione ed esecuzione

Da questa directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

Su macOS o Linux, attiva l'ambiente con `source .venv/bin/activate`.
Il server attende su stdin. Connetti un host MCP moderno usando l'eseguibile Python di questo ambiente e il percorso assoluto di
Python `server.py`.
Mantieni l'output diagnostico su stderr: stdout contiene solo JSON-RPC.
Il server registra su stderr i nomi e i numeri forniti. Usa valori di
esempio non sensibili e controlla i log prima di condividerli.

## Cosa imparerai

Il `Server` riceve `on_list_tools` e `on_call_tool` gestori,
non decoratori legacy. Espone `add`, `multiply`, `get_greeting`, e
`get_server_info`a differenza di `MCPServer`deve convalidare
gli argomenti; questo esempio convalida ogni chiamata rispetto allo schema JSON pubblicizzato.
Lo schema descrive i nomi e i tipi di argomenti previsti.
Gli argomenti non validi e gli strumenti sconosciuti generano risultati di errore espliciti.
Ad esempio, chiamando `add` con `{"a": 5, "b": 3}` restituisce testo `8`.

Esegui i [test Python condivisi](../../../tests/python/README.md) dalla
radice del repository. Individuano il sottoprocesso effettivo, chiamano ogni strumento e
controllano i metadati moderni dei risultati e gli errori relativi alle versioni non supportate.

Modello di riferimento: [guida ufficiale ai server di basso livello](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Prova il server

Dopo aver installato i requisiti condivisi per i test, esegui questo comando dalla
radice del repository nello stesso ambiente Python:

```sh
python -m pytest -q 03-GettingStarted/tests/python/test_protocol.py -k 05-stdio-server
```

I test selezionati dovrebbero essere superati. Avviano un proprio sottoprocesso del server, quindi
arresta il server nel primo terminale al termine.

## Risoluzione dei problemi

Se l'importazione non riesce, attiva l'ambiente contenente l'esempio e i requisiti
condivisi per i test. Se il rilevamento va in timeout su Windows, prova a impostare
`PYTHONUNBUFFERED=1` nel terminale dei test prima di eseguire di nuovo il comando.
In PowerShell, impostala con `$env:PYTHONUNBUFFERED = "1"`.

## Verifica la tua comprensione

Cosa deve fare questo gestore di basso livello con gli argomenti degli strumenti? Convalidarli rispetto
allo schema pubblicizzato prima di eseguire lo strumento.

## Riepilogo

Il server convalida gli input degli strumenti e scambia messaggi MCP tramite stdio.

## Prossimi passi

Continua con [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->