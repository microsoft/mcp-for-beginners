# Client MCP in Python

Questa lezione si basa sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esegui un client che avvia e comunica con un server MCP locale.

## Cosa imparerai

Individuare le funzionalità del server, leggere una risorsa e chiamare uno strumento.

## Prerequisiti

Usa CPython **3.13.17** e **mcp==2.3.0**.

## Configurazione ed esecuzione

Da questa directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

Su macOS o Linux, attiva l'ambiente con `source .venv/bin/activate`.
Il client avvia `server.py` tramite stdio con `sys.executable`, individua
il server, elenca gli strumenti e le risorse, legge `greeting://World`e chiama
`add(1, 7)`. Il risultato dello strumento è `{"result": 8}`.
Stdio indica che i processi si scambiano messaggi tramite input e output standard;
`sys.executable` identifica l'interprete Python che esegue il client.

## Cosa impari

`Client(..., mode="2026-07-28")` impedisce il fallback automatico a un vecchio
handshake (uno scambio iniziale di negoziazione del protocollo). La modalità pinned memorizza nella cache un
risultato di individuazione sintetico: un valore generato
localmente anziché ricevuto dal server. Di conseguenza,
`session.discover()` può restituire un risultato senza contattare il server. Il client
usa esplicitamente `send_discover("2026-07-28")`, convalida `DiscoverResult`, e
adotta il risultato restituito per le richieste successive.
Gli oggetti risultato tipizzati espongono `.tools`, `.resources`, e `.resource_templates`;
non sono semplici elenchi.

Dalla radice del repository, esegui i
[test Python condivisi](../../../tests/python/README.md).
Eseguono anche il client da una directory di lavoro diversa.

Per un esercizio facoltativo di ricerca locale nel codice, consulta
[ricerca nel codice tramite stdio](./code-lookup/README.md). Esplora la differenza
tra la selezione di una cartella, i permessi dei processi e l'esposizione dei dati del modello.

Schema di riferimento: [trasporti client dell'SDK ufficiale](https://py.sdk.modelcontextprotocol.io/client/transports/).

## Risoluzione dei problemi

Se il client non riesce a importare `mcp`, attiva l'ambiente in cui hai installato
le dipendenze. Se l'individuazione non riesce, controlla l'output degli errori e verifica che i file del
client e del server siano presenti in questa directory della soluzione.

## Verifica la tua comprensione

Perché questo client invia una richiesta esplicita di individuazione? La modalità pinned da sola può
restituire un risultato sintetico memorizzato nella cache invece di contattare il server.

## Riepilogo

Il client avvia un server, ne individua le funzionalità e chiama uno strumento.

## Prossimi passi

Prosegui con la lezione sul [client LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->