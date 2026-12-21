# Server e client pratici in Python

Questa lezione segue la [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Usa CPython `3.13.17`, l’ `mcp` SDK e `2.3.0`pytest `9.2.0`.
Questa è una delle opzioni nella [lezione pratica di implementazione](../../README.md):
prevedi 60–120 minuti per la lezione, esclusi installazione e download. Dovresti
saper eseguire Python e conoscere strumenti e risorse.
Eseguirai il client, seguirai una chiamata a uno strumento e distinguerai un prompt da una
risposta del modello.
Un SDK è una libreria per creare un’applicazione MCP. Un modello di risorsa
descrive una famiglia di indirizzi di risorse, come `greeting://{name}`.

[server.py](../../../../../04-PracticalImplementation/samples/python/server.py) espone queste funzionalità:

| Tipo | Nome o URI | Scopo |
| --- | --- | --- |
| Strumento | `completion` | Restituisce una risposta simulata da `demo-model` |
| Strumento | `add` | Somma due numeri interi |
| Risorsa | `models://` | Descrive il modello dimostrativo locale |
| Modello di risorsa | `greeting://{name}` | Restituisce un saluto personalizzato |
| Prompt | `review_code` | Crea un prompt per la revisione del codice |

Non viene contattato alcun provider di modelli. I parametri relativi a temperatura e token sono
valori illustrativi, non prove di generazione o utilizzo effettivi del modello.
I token sono frammenti di testo usati da un modello; normalmente la temperatura influisce
sulla varietà delle risposte del modello. Nessuna delle due impostazioni modifica questa simulazione.

## Installazione ed esecuzione

Da questa directory, usando l’interprete Python di destinazione:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-test.txt
$env:PYTHONUNBUFFERED = "1"
python client.py
```

[client.py](../../../../../04-PracticalImplementation/samples/python/client.py) avvia e chiude un proprio sottoprocesso server usando lo
stesso interprete Python. Non avviare un altro server in un terminale separato.
Stampa JSON contenente la versione rilevata, i nomi degli strumenti e la somma `12`,
del completamento simulato, la descrizione del modello, il saluto e il prompt di revisione.
Ad esempio, individua `"sum": "12"` e `"greeting": "Hello, MCP Explorer!"`.

Se l’attivazione è bloccata, esegui
`.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt`,
quindi `.\.venv\Scripts\python.exe client.py` senza attivare l’ambiente. Usa quello
stesso interprete per i test seguenti. Se un’importazione non riesce, verifica che
l’installazione sia riuscita per l’interprete usato dal client.

**Limitazione di Windows:** Durante i test, il rilevamento è andato in timeout con Python
`3.13.14` e `mcp` `2.3.0`. L’impostazione precedente impedisce il buffering del client, ma l’
SDK non inoltra `PYTHONUNBUFFERED` al sottoprocesso server. Per impedire il buffering di
quel processo, configura esplicitamente `env={"PYTHONUNBUFFERED": "1"}` in
`StdioServerParameters` oppure aggiungi `-u` prima dello script del server negli argomenti di Python
. Nessuna delle due modifiche è una soluzione verificata per i timeout della paginazione.

Per consentire a un altro client stdio di avviare il server, configura `python server.py`.
L’esecuzione diretta di quel comando attende messaggi MCP tramite lo standard
input/output (stdio). I log del server vengono inviati allo standard error (stderr), mai allo
standard output (stdout), che trasporta i messaggi del protocollo. In questo esempio non ci sono listener
remoti né OAuth. OAuth è un framework per concedere l’accesso ai
servizi.

## Comprendere il rilevamento del protocollo attuale

Il rilevamento consente al client di scoprire cosa supporta il server. Il client seleziona
`mode="2026-07-28"` in modo da non poter usare silenziosamente una versione precedente. Nell’SDK
, selezionare una versione precompila anche un risultato di rilevamento locale `2.3.0`. Chiamare
da solo può restituire quel risultato salvato `session.discover()` senza interrogare il server. Per controllare il server effettivo, il client invia
, convalida la risposta, verifica la versione offerta
`session.send_discover`e poi usa quella risposta.
Le richieste successive includono la versione del protocollo e i metadati del client,

informazioni che identificano il client. In questo flusso moderno non c’è uno scambio
di `initialize` /
`notifications/initialized` .

## Eseguire i test

```powershell
python -m pytest -q tests
```

I cinque controlli avviano server SDK reali, verificano tutte le funzionalità, rifiutano
modelli non supportati e argomenti non validi, eseguono entrambi i client documentati
e verificano i metadati grezzi dei risultati stdio e gli errori relativi alle versioni non supportate.
La suite include anche il server e il client di
[paginazione](../../pagination/README.md), comprese tutte le
pagine, i cursori obsoleti e non validi e le risorse mancanti.

## Esaminare il server

Segui la procedura di [configurazione della CLI Inspector](../../README.md#inspector-cli-setup):

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Mantieni attivo l’ambiente virtuale, così Inspector avvierà lo stesso interprete
e l’SDK installato.

## Verificare e proseguire

Individua `add` in [server.py](../../../../../04-PracticalImplementation/samples/python/server.py) e la relativa chiamata in [client.py](../../../../../04-PracticalImplementation/samples/python/client.py).
Perché `review_code` non è di per sé una revisione del codice? Restituisce un prompt; non
chiama un modello.

Il client rileva il server e usa i suoi strumenti, le sue risorse e il suo prompt.
La risposta di completamento è simulata, non generata da un modello. Torna
all’ [esercizio della lezione](../../README.md#exercise) oppure prova la
[paginazione](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->