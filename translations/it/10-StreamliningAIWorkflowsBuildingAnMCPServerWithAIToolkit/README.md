# Crea flussi di lavoro MCP con Microsoft Foundry Toolkit

Lezione precedente del percorso: [Modulo 07: Lezioni dalle prime adozioni](../07-LessonsfromEarlyAdoption/README.md).
Applica i concetti MCP a un agente per browser, a un server meteo e a un
flusso di lavoro dell’editor/con Git autorizzato.
Questa lezione è basata sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Si tratta di un’estensione **intermedia** del percorso per principianti. Completa prima le
lezioni precedenti su client, server e strumenti MCP. Ogni laboratorio richiede
**45–90 minuti**, esclusi l’installazione del software, i download e qualsiasi attività di
provisioning cloud. I laboratori si basano l’uno sull’altro; la pagina Inspector è un
riferimento facoltativo utilizzato nei Laboratori 2–4.

Un **agente** è un’applicazione che utilizza un modello e strumenti per svolgere un’
attività. L’ **host** esegue l’agente, un client MCP **client** lo connette a un
**server**, e il server espone funzionalità come gli strumenti. Uno strumento esegue
un’operazione; una risorsa fornisce dati; un prompt fornisce un modello di messaggio riutilizzabile. Un
deployment **è** l’istanza del modello del provider identificata con un nome.
Ad esempio, nel laboratorio sul browser l’agente Python è l’host, `mcp.Client` è il
client e l’adattatore del browser è il server.
**stdio** connette un client e un server locali tramite input e output standard.
Streamable HTTP utilizza invece richieste HTTP; `127.0.0.1` è l’indirizzo di loopback del
computer corrente, non un indirizzo di rete pubblico.

## Percorso di apprendimento

| Laboratorio | Cosa imparerai | Esempio eseguibile |
| --- | --- | --- |
| [1: Esplorare modelli e agenti](lab1/README.md) | Confrontare i deployment, progettare prompt e individuare il confine tra host/client/e server | Nessun server MCP in questo esercizio che utilizza solo l’interfaccia utente |
| [2: Connettere un agente per browser](lab2/README.md) | Individuare gli strumenti, automatizzare Chromium e convertire le chiamate agli strumenti per un provider di modelli | [Adattatore del browser e agente](lab2/code/README.md) |
| [3: Creare un server meteo](lab3/README.md) | Pubblicare strumenti tipizzati, risorse e prompt; eseguire il debug di stdio e HTTP | [Esempio meteo](lab3/code/weather_mcp/README.md) |
| [4: Automatizzare un flusso di lavoro di sviluppo](lab4/README.md) | Autorizzare la clonazione da GitHub e l’avvio dell’editor; eseguire test senza scritture esterne | [Esempio dell’editor/Git](lab4/code/github_mcp_server/README.md) |

Il [video del workshop](https://youtu.be/r34Csn3rkeQ) e gli screenshot
risalgono a prima di questa migrazione. Utilizza il codice e i comandi inclusi nel repository, anziché
ricreare i vecchi file modello di Toolkit.

## Versioni e prerequisiti

La configurazione di riferimento riproducibile utilizza CPython **3.13.17**, MCP Python SDK **2.3.0**,
OpenAI Python SDK **3.65.0**, Playwright **1.65.2**, debugpy **1.8.22**,
pytest **9.2.0**, e Inspector, facoltativo, **2.18.0** con Node.js **26.14.0 LTS**.
Le versioni bloccate del provider di modelli e della libreria del browser sono versioni disponibili e testate,
non necessariamente le più recenti pubblicate.

Installa prima Python e Git. Per gli esercizi visivi, installa VS Code,
le estensioni Python e Python Debugger e
[Microsoft Foundry Toolkit](https://github.com/microsoft/foundry-dev-tools).
GitHub Copilot è facoltativo. Per i flussi
predefiniti del browser e/del meteo, e per i test automatizzati, non servono risorse o credenziali Azure.

**Microsoft Foundry** è il nome attuale del prodotto. Le etichette dell’interfaccia di Toolkit e
la disponibilità dei provider dipendono dalla versione dell’estensione e dall’account. Il nome di un
deployment di un modello appartiene alla tua risorsa; non sostituirlo con il nome di un modello mostrato in
un vecchio screenshot. L’agente facoltativo utilizza
[l’API v1 di Azure OpenAI in Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
all’indirizzo `/openai/v1/`, non l’endpoint GitHub Models dismesso né un’API di anteprima non più attuale.

## Installare e testare il modulo completo

Esegui questi comandi PowerShell da questa directory. Un percorso breve per l’ambiente virtuale
evita il limite massimo di percorso legacy di Windows nella `pywin32` dipendenza.
Usa un nuovo ambiente anziché riutilizzare l’interprete di un altro progetto.

```powershell
python --version
python -m venv "$env:TEMP\mcp10-env"
$python = "$env:TEMP\mcp10-env\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python -m pytest -q tests
& $python .\lab2\code\agent.py
```

Aspettati un numero di test maggiore di zero e nessun errore. L’esecuzione predefinita dell’agente avvia
Chromium, apre una pagina inclusa nel pacchetto e stampa `resultType: "complete"` con
`structuredContent.title` uguale a `MCP browser lesson`. Non chiama un modello.
Su macOS/e Linux, usa `python3`, un percorso breve come `/tmp/mcp10-env`e questo
ambiente `bin/python`; i prerequisiti di sistema di Playwright per Linux potrebbero richiedere
`python -m playwright install --with-deps chromium`.

I file di lock inclusi registrano le versioni esatte e gli hash delle dipendenze. In alternativa a pip,
installa uv **0.13.10** ed esegui:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python -m pytest -q tests
```

Queste lezioni eseguono il codice sorgente e non sono distribuzioni Python installate. Se un
host dei pacchetti non è disponibile, usa un mirror approvato o risolvi il problema TLS;
non disabilitare la verifica dei certificati. Consulta
[la configurazione di Inspector](inspector/README.md) per il percorso facoltativo di compilazione dal codice sorgente.

### Modificare le dipendenze

Mantieni `pyproject.toml`, `uv.lock`e `requirements.lock` sincronizzati. Dopo una modifica intenzionale alle dipendenze, usa la versione documentata di uv per rigenerare
entrambi i file di lock da questa directory:
Aggiorna la baseline delle versioni qui sopra quando necessario. Il flusso di convalida di Sample

```powershell
uv lock
uv export --frozen --extra dev --no-emit-project -o requirements.lock
```

verifica che il manifest corrisponda a
e che i requisiti con hash corrispondano a un’esportazione bloccata. Quindi testa entrambi i percorsi di installazione documentati `uv.lock` in ambienti puliti separati, inclusi i test del client
server HTTP locale
e il flusso predefinito dell’agente per browser, che utilizza una pagina locale. Questi controlli non/verificano
l’accesso facoltativo a modelli live, l’accesso ad Azure o le scritture esterne su GitHub.
Comprendere la connessione

## In questi esempi, l’individuazione consente a un client di conoscere l’identità del server,

le versioni supportate e le funzionalità. Il client utilizza
seguito da
`Client(..., mode="2026-07-28")` e convalida la risposta tipizzata,
`client.session.send_discover("2026-07-28")`quindi la adotta. In questo modo si evita la cache di individuazione sintetica popolata dalla modalità con versione esplicita. Si verifica la versione pubblicizzata e non si ricorre mai a
come ripiego. SDK 2.3.0 gestisce i metadati per richiesta relativi alla versione, alle funzionalità del client
e all’identità, le intestazioni HTTP, l’identità del server,
gli indizi della cache e `initialize`. Ogni richiesta HTTP è autonoma; gli
esempi non utilizzano `Mcp-Method`/`Mcp-Name` né SSE riprendibile né uno stato di connessione implicito.
I test esercitano i percorsi dell’SDK per strumenti, risorse e prompt. Utilizzano `resultType`dati meteo sintetici, un repository Git locale temporaneo, un’invocazione dell’editor acquisita
e risposte simulate del provider. Non creano repository GitHub, non aprono un editor, non eseguono deployment su Azure né comportano costi per i modelli. `Mcp-Session-Id`Connettersi ed eseguire deployment in modo sicuro

Per gli strumenti desktop, preferisci stdio. HTTP si associa solo a
; sono attive le allowlist Host
e Origin. Un agente ospitato nel cloud non può raggiungere il tuo indirizzo
locale di loopback. I server HTTP dei laboratori non hanno autenticazione e non sono servizi di produzione. Non esporli tramite tunnel pubblici né modificare l’indirizzo di binding

## come soluzione rapida.

In produzione, implementa TLS, l’autorizzazione MCP con token vincolati al pubblico, `127.0.0.1`autorizzazioni per strumento e utente, un’allowlist esplicita delle origini, quote, timeout/e worker isolati. Non inoltrare le credenziali del provider ai server MCP e non
considerare il testo delle pagine del server
un’autorizzazione a eseguire modifiche. Consulta le
best practice di sicurezza MCP
prima del deployment. `0.0.0.0` Risoluzione dei problemi

Se
non è la versione 3.13.17, installa quella versione e ricrea l’ambiente
prima di installare il file di lock.
Se Chromium non è installato, esegui di nuovo il/comando
[con lo stesso interprete](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
utilizzato per eseguire l’agente.

## Se la porta 3001 è già in uso, arresta l’altro server prima di avviare quello

- successivo oppure imposta `python --version` e aggiorna l’URL del client.
  Se
- scade il timeout, controlla la versione di Python, l’ambiente e gli `playwright install chromium` errori del server. L’esecuzione non è riuscita finché l’individuazione non è completata.
  Un test che utilizza un fixture non dimostra che funzionino un provider live, una clonazione da GitHub `$python` o un host desktop. Segui separatamente i passaggi facoltativi live di ciascun laboratorio.
- Passaggi successivi
  Inizia da `PORT` Laboratorio 1
- . Dopo il Laboratorio 4, continua con `server/discover` Modulo 11: Laboratori pratici sui server MCP
  Se
- non è la versione 3.13.17, installa quella versione e ricrea l’ambiente
  prima di installare il file di lock.

## Risoluzione dei problemi

Se [Laboratorio 1](lab1/README.md). Dopo il Laboratorio 4, continua con
[Modulo 11: Laboratori pratici sui server MCP](../11-MCPServerHandsOnLabs/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->