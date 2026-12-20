# Server meteo MCP

Impara a usare strumenti, risorse e prompt tipizzati.
Questa lezione è destinata alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Usa CPython **3.13.17**, SDK MCP **2.3.0**, debugpy facoltativo **1.8.22**,
e Inspector facoltativo **2.18.0**. I dati meteo sono fixture deterministici,
non previsioni in tempo reale; non serve un account meteo esterno.

Questo è il companion eseguibile del [Laboratorio 3](../../README.md). Uno strumento esegue
la ricerca meteo, una risorsa descrive la fixture e un prompt fornisce una
richiesta riutilizzabile per un modello.

## Installa ed esegui

Da questa directory in PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-weather"
$python = "$env:TEMP\mcp10-weather\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Mantieni il server in esecuzione. Il suo endpoint è `http://127.0.0.1:3001/mcp`.
Per usare stdio invece, esegui `& $python .\src\__init__.py stdio` tramite un
client MCP; stdout è riservato ai messaggi del protocollo. Al termine, arresta il server HTTP con
Ctrl+C al termine.

Per uv, imposta `UV_PROJECT_ENVIRONMENT` su un percorso breve e dedicato, ad esempio
`$env:TEMP\mcp10-weather-uv`. Per usare la risoluzione transitiva inclusa nel repository, esegui
`uv sync --frozen --extra dev
--python 3.13.17`, poi `uv run --frozen python src/__init__.py http`.
Consulta le [note di configurazione e sulle piattaforme del modulo](../../../README.md#install-and-test-the-complete-module).

## Prova tutte le funzionalità

Segui la [configurazione condivisa di Inspector](../../../inspector/README.md) anziché
installare il vecchio bundle di dipendenze di Inspector 2.0. È facoltativo e non fa
parte delle dipendenze di runtime del server.

| Operazione | Input | Risultato previsto |
| --- | --- | --- |
| `server/discover` | Nessun argomento | Include `2026-07-28` e l'identità del server |
| `tools/list` | Nessun argomento | `get_weather` con schemi di input e output |
| `tools/call` | `get_weather`, Seattle | `temperature_c: 21`, `condition: Sunny`, e una fonte di dati sintetici |
| `resources/read` | `weather://guide` | Descrive i dati della fixture |
| `prompts/get` | `weather_report`, Seattle | Avvertenza sui dati sintetici |

Elenca le risorse e i prompt prima di leggerli. Le località vuote restituiscono un
risultato dello strumento con `isError: true`; le risorse mancanti generano un errore JSON-RPC
`-32602`. L'SDK fornisce le funzionalità obbligatorie `resultType`, i metadati di identità e
suggerimenti di cache senza serializzazione personalizzata del protocollo.

Per Agent Builder, aggiungi manualmente l'endpoint locale Streamable HTTP e
seleziona una distribuzione disponibile a tua scelta. Non è fornita alcuna `.aitk` configurazione
né connessione automatica. Un agente ospitato nel cloud non può accedere al server loopback.

## Debug e test

Arresta il listener esistente, seleziona questo ambiente in VS Code e avvia:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

Collega Python Debugger a `127.0.0.1:5678`, imposta un breakpoint in `get_weather`,
e connetti Inspector separatamente. Non esiste un profilo di avvio composto preconfigurato. Per la convalida automatizzata, installa
l'
[ambiente di test della directory radice del modulo](../../../README.md#install-and-test-the-complete-module),
quindi esegui dalla directory del modulo:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

I test verificano lo strumento meteo, la risorsa e il prompt tramite l'SDK reale.
Il debug visivo e le connessioni ad Agent Builder richiedono una verifica interattiva.

## Configura HTTP in modo sicuro

Imposta `PORT` prima dell'avvio per selezionare un'altra porta e aggiorna l'URL del client.
Il server accetta solo l'Host loopback corrispondente/e l'Origin. Non dispone di
autenticazione: non pubblicarlo tramite un tunnel né associarlo a un'interfaccia pubblica.
Per l'autorizzazione, TLS, l'isolamento e le autorizzazioni per utente in produzione, consulta
il [limite di distribuzione](../../../README.md#connect-and-deploy-safely).

## Risoluzione dei problemi

- Se il listener non si avvia perché la porta 3001 è occupata, arresta l'altro
  server oppure imposta `PORT` e aggiorna l'URL del client.
- Se Inspector non riesce a connettersi, verifica che il server sia in esecuzione e che tu abbia
  selezionato HTTP per l'URL loopback o stdio per il comando Python.
- Se uno strumento segnala una località non valida, fornisci una stringa non vuota di massimo
  120 caratteri. Una risorsa mancante è un errore di protocollo, non un dato meteo.

Torna al [Laboratorio 3](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->