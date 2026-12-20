# Primo server MCP in Python

Questa lezione si basa sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Crea un server locale che offre strumenti aritmetici e una risorsa di saluto.
Il server usa l'input e l'output standard (stdio) per scambiare messaggi strutturati
JSON-RPC con un client.

## Cosa imparerai

Avviare un server stdio e connettere un client ai suoi strumenti e alla sua risorsa.

## Prerequisiti

Usa CPython **3.13.17** e l'SDK Python ufficiale **mcp==2.3.0**.

## Configurazione ed esecuzione

Da questa directory, crea e attiva un ambiente virtuale:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

Su macOS o Linux, attivalo con `source .venv/bin/activate` invece.
Il server attende messaggi JSON-RPC su stdin; è normale che il terminale resti inattivo.
Premi Ctrl+C per arrestarlo. Per provare il client di esempio, apri un secondo terminale,
attiva lo stesso ambiente virtuale ed esegui questo comando da questa directory:

```sh
python ../../../02-client/client_example_python.py
```

Il client avvia un server autonomo, lo individua e chiama `add` e `subtract`,
e legge `greeting://World`. Il suo output include i risultati `8` e `6` e il
saluto `Hello, World!`. Risolve il percorso del server indipendentemente dalla tua
directory corrente. Quando hai finito, arresta separatamente il primo server.

## Cosa imparerai

`MCPServer` ricava gli schemi degli strumenti dalle annotazioni di tipo e registra un
modello di risorsa dinamico. Uno schema descrive gli input previsti da uno strumento; un modello di risorsa
include una variabile, come `{name}` in `greeting://{name}`. Un'annotazione di tipo
come `a: int`, dichiara il tipo di valore Python previsto. L'SDK gestisce
l'individuazione, i metadati della richiesta (informazioni che accompagnano una richiesta)e gli errori.
Non è necessario alcun adattatore personalizzato per il flusso di protocollo né alcun handshake di inizializzazione.

Dalla radice del repository, segui le
[istruzioni condivise per i test Python](../../../tests/python/README.md).
che verificano il server stdio effettivo, entrambi gli strumenti, il modello di risorsa,
gli argomenti non validi, gli elenchi deterministici, i suggerimenti per la cache e le versioni non supportate.

Schema di riferimento: [primi passi con l'SDK ufficiale](https://py.sdk.modelcontextprotocol.io/get-started/first-steps/).

## Risoluzione dei problemi

Se il client non riesce a importare `mcp`, attiva l'ambiente in cui hai installato
le dipendenze. Se il server sembra inattivo, è normale finché un client non
invia una richiesta tramite stdio.

## Verifica la tua comprensione

Il client di esempio ha bisogno del server avviato nel primo terminale?
No. Avvia un proprio processo server.

## Riepilogo

Il server fornisce strumenti aritmetici e una risorsa di saluto tramite stdio.

## Prossimi passi

Continua con [il tuo primo client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->