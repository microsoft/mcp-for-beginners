# Esempio di agente browser

Usa CPython **3.13.17**, SDK MCP **2.3.0**, Playwright **1.65.2**,
SDK OpenAI **3.59.0**, e debugpy facoltativo **1.8.22**.
Questa lezione è basata su [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Il server integra direttamente Playwright invece di avviare un server MCP esterno
senza versione bloccata.

Questo è il complemento eseguibile di [Laboratorio 2](../README.md). Avvia un server MCP
per una pagina inclusa e un client che chiama il suo unico strumento di sola lettura.
Installa Python 3.13.17 prima di eseguire i comandi seguenti.

## Installazione ed esecuzione

Da questa directory in PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

L'impostazione predefinita senza credenziali usa stdio. Individua esplicitamente il server,
stampa il protocollo `2026-07-28`, e restituisce un riepilogo della pagina con il titolo
`MCP browser lesson` e tre intestazioni. Chromium naviga
`https://lesson.invalid/`, ma Playwright soddisfa tale richiesta da
`lesson.html`; tutte le altre richieste di rete vengono interrotte.

Per uv, imposta `UV_PROJECT_ENVIRONMENT` sul percorso breve dedicato
`$env:TEMP\mcp10-browser-uv` prima della sincronizzazione. Esegui questi comandi:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

Consulta le
[note di configurazione e piattaforma del modulo](../../README.md#install-and-test-the-complete-module).

## Usa Streamable HTTP

In un terminale, torna alla directory di questo esempio e imposta `$python` su
l'interprete per l'ambiente che hai creato. Per pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

Per uv, imposta l'ambiente del progetto sullo stesso percorso usato per `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Avvia il server:

```powershell
& $python .\browser_server.py http
```

In un secondo terminale, torna alla directory di questo esempio e imposta `$python` su
l'interprete per l'ambiente che hai creato. Per pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

Per uv, imposta l'ambiente del progetto sullo stesso percorso usato per `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Quindi avvia il client con uno dei due ambienti:

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` modifica contemporaneamente il listener e l'elenco consentiti di Host e Origin/Aggiorna anche l'URL del
client. Il server si associa solo all'interfaccia di loopback; non esporre pubblicamente questo
server didattico senza autenticazione. Al termine, arrestalo con Ctrl+C.

## Inferenza facoltativa con Microsoft Foundry

Usa una distribuzione esistente che supporti gli strumenti. L'endpoint deve essere l'URL di base HTTPS della
risorsa, non un URL di progetto né un URL che termina già con `/openai/v1/`.
Imposta le credenziali nel terminale o in un gestore di segreti approvato, mai nel codice
sorgente. Per esempio:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

Questa opzione abilita l'inferenza a pagamento. Il client chiama l'API
[API v1 chat-completions](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
con il nome della distribuzione, chiamate asincrone, nessun tentativo automatico di inferenza,
e un ciclo limitato di chiamate agli strumenti. Non usa MCP Sampling né un endpoint dismesso di GitHub Models.
Segnala gli errori del provider invece di sostituire credenziali mancanti
o distribuzioni non disponibili con un modello hardcoded.

## Ispezione, debug e test

Usa le [istruzioni condivise di Inspector](../../inspector/README.md) con
`browser_server.py stdio` o l'endpoint HTTP. Chiama `inspect_lesson_page`
con `{}`. Se Chromium manca, lo strumento restituisce un errore: esegui il comando di installazione del browser
invece di presumere che un browser di sistema sia compatibile.

Per i breakpoint Python, seleziona questo ambiente virtuale in VS Code e
avvia lo script tramite Python Debugger oppure esegui:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

Collega il debugger alla porta 5678 e connetti il client separatamente.
Non è incluso alcun profilo di debug preconfigurato di Toolkit.

Per tutti i test, crea l'ambiente di convalida nella radice del [modulo](../../README.md#install-and-test-the-complete-module),
quindi esegui dalla directory del modulo:

```powershell
& $python -m pytest -q tests
```

Questo copre l'esecuzione reale del browser, il moderno stdio/individuazione HTTP e metadati wire
messaggi tipizzati degli strumenti del provider e chiamate non valide al provider. L'inferenza live con
Foundry e gli host visuali richiedono una convalida interattiva separata.

## Risoluzione dei problemi

- Se lo strumento browser segnala che manca Chromium, esegui
  `& $python -m playwright install chromium` nello stesso ambiente.
- Se la connessione HTTP non riesce, avvia prima il server, controlla l'URL e la porta
  e arresta eventuali altri server che usano quella porta.
- Se `server/discover` va in timeout, controlla la versione di Python selezionata e l'ambiente
  e cerca eventuali errori del server. Un timeout significa che l'individuazione non è stata
  completata; non considerarlo un'esecuzione riuscita né usare silenziosamente un
  protocollo precedente. Se stdio continua a non essere disponibile, prova i passaggi locali di
  [Streamable HTTP](#use-streamable-http) invece.
- Se `--model` segnala variabili di ambiente mancanti, imposta i tre
  `AZURE_OPENAI_...` valori descritti sopra. Controlla l'accesso alla distribuzione e i
  dettagli dell'errore del provider invece di inserire le credenziali nei file sorgente.

Torna a [Laboratorio 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->