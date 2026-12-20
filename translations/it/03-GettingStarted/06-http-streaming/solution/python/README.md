# Trasmettere in streaming l’avanzamento MCP tramite HTTP

Questa lezione è basata sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esegui un server e un client HTTP locali che segnalano l’avanzamento durante una chiamata a uno strumento.

## Cosa imparerai

Ricevere notifiche di avanzamento associate alla richiesta tramite Streamable HTTP.
Queste notifiche appartengono alla richiesta dello strumento che le ha attivate.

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

Su macOS o Linux, attiva l’ambiente con `source .venv/bin/activate`.
In un secondo terminale, usando lo stesso ambiente, esegui `python client.py`.
L’endpoint è `http://127.0.0.1:8000/mcp`.
Aspettati segnalazioni di avanzamento crescenti `1.0/3.0`, `2.0/3.0`, `3.0/3.0`, seguite
dai nomi dei file elaborati e dal messaggio `hello`.

## Cosa impari

`process_files` simula il lavoro; non legge file dal disco.
`ctx.report_progress` invia notifiche come eventi inviati dal server (SSE) nella risposta
alla richiesta HTTP POST. Una normale route FastAPI `/stream` non è un’implementazione MCP
e non viene usato qui. Il vecchio `welcome.html` non è servito da questo esempio.
questo esempio.

Il server è senza stato: ogni richiesta contiene il proprio contesto di protocollo. Si
associa solo all’interfaccia di loopback (del computer locale) e convalida le intestazioni Host e Origin
per limitare gli indirizzi e le origini del browser che accetta.
Il client usa il rilevamento moderno e metadati per ogni richiesta. Non invia
`initialize`, non usa un’intestazione di sessione né apre uno stream GET autonomo.
Non abilitare `json_response=True` quando ti serve l’avanzamento trasmesso in streaming.
Questa lezione locale senza autenticazione non è destinata alla distribuzione su Internet; prima di esporre un endpoint ad altri utenti, consulta
la lezione sull’autorizzazione.

Esegui i [test Python condivisi](../../../tests/python/README.md) dalla
directory principale del repository. Verificano l’avanzamento HTTP effettivo, le intestazioni di routing, gli errori di versione
e i valori Host/e Origin rifiutati.

Esempi di codice sorgente: [avanzamento dell’SDK](https://py.sdk.modelcontextprotocol.io/handlers/progress/)
e [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).

## Risoluzione dei problemi

Se il client non riesce a connettersi, verifica che il server sia ancora in esecuzione nel
primo terminale e che la porta 8000 non sia già in uso. Se l’importazione non riesce,
attiva l’ambiente in cui hai installato i requisiti.

## Verifica la tua comprensione

legge `process_files` i file dal disco? No. Simula il lavoro e segnala l’avanzamento
per i nomi forniti.

## Riepilogo

Il client riceve aggiornamenti sull’avanzamento associati alla richiesta mentre il server HTTP locale è in esecuzione.

## Prossimi passi

Continua con [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->