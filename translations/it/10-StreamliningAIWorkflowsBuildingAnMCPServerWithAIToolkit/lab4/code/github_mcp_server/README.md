# Server MCP per workflow GitHub

Scopri come autorizzare esplicitamente la clonazione Git e l'avvio degli editor.
Questa lezione è destinata a [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Usa CPython **3.13.17**, SDK MCP **2.3.0**, debugpy facoltativo **1.8.22**,
e Inspector facoltativo **2.18.0**. Questi strumenti didattici locali non sono un
servizio di produzione autenticato.

Questa è la guida pratica eseguibile complementare a [Laboratorio 4](../../README.md). Il server espone
due strumenti, ma l'operatore deve autorizzarne esplicitamente gli effetti collaterali.
Una allowlist è l'insieme degli URL dei repository che l'operatore consente.

## Installazione ed esecuzione

Da questa directory in PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-github"
$python = "$env:TEMP\mcp10-github\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

L'endpoint è `http://127.0.0.1:3001/mcp`. Per i client stdio, usa lo stesso
interprete con `src\__init__.py stdio`. Entrambi gli strumenti sono elencati immediatamente,
ma gli effetti collaterali vengono rifiutati finché l'operatore non configura le autorizzazioni.
Al termine, arresta il server HTTP con Ctrl+C.

Per uv, imposta `UV_PROJECT_ENVIRONMENT` su un percorso dedicato breve, ad esempio
`$env:TEMP\mcp10-github-uv`. Per la risoluzione transitoria inclusa nel repository, esegui
`uv sync --frozen --extra dev
--python 3.13.17`, quindi `uv run --frozen python src/__init__.py http`.
Consulta le [note di configurazione e sulle piattaforme del modulo](../../../README.md#install-and-test-the-complete-module).

## Autorizzare un workflow specifico

Arresta il listener prima di modificarne l'ambiente. Nel tuo terminale,
seleziona un'area di lavoro dedicata già esistente, diversa dalla copia locale del programma didattico.
Usa un repository GitHub HTTPS che sei autorizzato a leggere:

```powershell
$env:MCP_WORKSPACE = "C:\mcp-workshop"
$env:MCP_ALLOWED_REPOSITORIES = "https://github.com/YOUR-OWNER/YOUR-REPOSITORY"
# Optional, only after approving desktop launches:
$env:MCP_ALLOW_EDITOR = "1"
$env:MCP_VSCODE_EXE = "C:\PATH-TO-TRUSTED-VSCODE\Code.exe"
& $python .\src\__init__.py http
```

Crea `C:\mcp-workshop` prima tu stesso; il server non sceglierà un'area di lavoro
per te. Su macOS/e Linux, usa il percorso assoluto nativo dell'eseguibile di VS Code, non
un wrapper della shell. Insiders usa `MCP_VSCODE_INSIDERS_EXE` e l'argomento dello strumento
`use_insiders: true` .

| Strumento | Argomenti | Risultato strutturato in caso di successo |
| --- | --- | --- |
| `git_clone_repo` | `repo_url`, `target_folder` | Cartella e URL |
| `open_in_vscode` | `folder_path`, `use_insiders` | Cartella ed editor |

Per la clonazione, usa un URL esatto presente nella allowlist e una nuova cartella di destinazione relativa.
L'avvio dell'editor richiede una cartella relativa esistente e, facoltativamente, `use_insiders`.
È possibile separare più URL di repository approvati con virgole. Non sono accettati caratteri jolly,
credenziali negli URL, URL Git locali o host arbitrari.
I sottomoduli non vengono clonati ricorsivamente. I percorsi delle cartelle devono trovarsi rigorosamente
all'interno dell'area di lavoro. Non concedere agli utenti locali non attendibili l'accesso in scrittura a tale
area di lavoro: i controlli dei percorsi non proteggono dalle modifiche concorrenti al file system.

Verifica prima il rilevamento degli strumenti e il comportamento in caso di rifiuto usando le
[istruzioni condivise di Inspector](../../../inspector/README.md). Una clonazione effettiva
richiede l'approvazione dell'operatore e l'accesso alla rete. Un risultato dello strumento che conferma l'avvio dell'editor
non dimostra che l'interfaccia grafica sia stata visualizzata né che il progetto sia affidabile.
Esamina il codice clonato e usa Workspace Trust di VS Code prima di abilitare estensioni,
attività o script del progetto.

## Debug e test

Arresta il listener e avvialo con debugpy:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

In VS Code, seleziona l'ambiente e connettiti alla porta 5678 con Python Debugger.
Connetti separatamente il client MCP; non esiste un profilo di avvio automatico del Toolkit.

Per provare gli strumenti senza operazioni esterne su GitHub o sul desktop, usa l'
[ambiente di convalida nella radice del modulo](../../../README.md#install-and-test-the-complete-module).
Dalla directory del modulo:

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

I test usano un repository Git temporaneo, un processo dell'editor intercettato e l'invocazione
reale degli strumenti MCP. Non clonano da GitHub, non modificano la copia locale del programma didattico
e non avviano un editor vero e proprio.

## Limiti della distribuzione

HTTP si associa all'interfaccia loopback con un'intestazione Host esatta/e una allowlist Origin. Imposta `PORT` per modificarla
e aggiorna tutti gli URL dei client. Non esporre il listener non autenticato.
Per le applicazioni desktop, preferisci stdio. L'uso in produzione richiede i
[controlli di autorizzazione e isolamento](../../../README.md#connect-and-deploy-safely)
descritti nella panoramica del modulo.

## Risoluzione dei problemi

- Se la clonazione viene rifiutata, verifica che l'URL corrisponda esattamente a una voce in
  `MCP_ALLOWED_REPOSITORIES`e che `MCP_WORKSPACE` esista. Riavvia il
  server dopo aver modificato le variabili d'ambiente.
- Se la destinazione esiste già, scegli un'altra cartella relativa. Dopo un
  timeout, controlla eventuali dati parziali nella destinazione prima di riprovare.
- Se l'avvio dell'editor viene rifiutato, verifica la tua approvazione, `MCP_ALLOW_EDITOR`,
  il percorso dell'eseguibile nativo e la cartella esistente. Un tentativo di avvio
  non dimostra che si sia aperta una finestra dell'editor.
- Se la porta 3001 è occupata, arresta l'altro listener oppure imposta `PORT` e aggiorna l'
  URL del client.

Torna a [Laboratorio 4](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->