# Ispezionare i server del workshop

Questa lezione è destinata a [Specifiche MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector è un client opzionale per elencare e chiamare le
capacità. Usalo con [Laboratori 2–4](../README.md#learning-path) dopo aver
installato l'ambiente Python del modulo. È necessario Inspector **2.18.0**,
Node.js **26.14.0 LTS**, Git e l'accesso al repository sorgente e a npm.
Tieni Inspector separato dalle dipendenze di runtime dei server Python.
Questa procedura usa il sorgente ufficiale alla revisione immutabile
`20660ba5501e9a2637f46301782fdb4c595cad7e`, contrassegnata `2.18.0`.

Questa build dal sorgente evita di dipendere dalla disponibilità nel registry del corrispondente
pacchetto Inspector. Se una verifica delle dipendenze o l'installazione non riesce, risolvi
il problema prima di continuare, invece di sostituire Inspector con una versione precedente.

## Compilare la CLI ufficiale

Esegui dalla directory Module 10 in PowerShell. Se il checkout di Windows
si avvicina al limite massimo di lunghezza dei percorsi, usa invece un percorso di checkout breve:

```powershell
node --version
git clone --branch 2.18.0 --depth 1 `
    https://github.com/modelcontextprotocol/inspector.git .inspector
$revision = git -C .inspector rev-parse HEAD
if ($revision -ne "20660ba5501e9a2637f46301782fdb4c595cad7e") {
    throw "Unexpected Inspector source revision"
}
Push-Location .inspector
$crossSpawn = "https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$crossSpawn" `
    overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
if ($LASTEXITCODE -ne 0) { throw "Inspector overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector root install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector dependency review required" }
Push-Location .\clients\cli
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI install failed" }
npm run build
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI build failed" }
Pop-Location
Pop-Location
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
node $inspector --version
```

È previsto `2.18.0`. La revisione del sorgente rimane fissa. Gli override locali espliciti delle
dipendenze mantengono il pin immutabile del sorgente ufficiale cross-spawn
7.1.1 del workshop e il pin shell-quote e aggiornano minimatch. L'aggiornamento circoscritto
del lock registra l'integrità degli artefatti prima di `npm ci`; mantieni il
lockfile locale risultante. Le installazioni disattivano gli script del ciclo di vita; la build è
un passaggio esplicito sottoposto a revisione. Non eseguire `npm audit fix` né allentare i controlli di integrità
per far riuscire la configurazione. Un audit non riuscito o non disponibile richiede una revisione, non un'affermazione infondata di esito positivo.
Usa un registry npm approvato se quello ufficiale non è
raggiungibile.

## Eseguire tutti e tre i laboratori tramite stdio

Imposta `$python` su [l'ambiente di convalida del modulo](../README.md#install-and-test-the-complete-module).
Esegui da Module 10, non da questa `inspector` directory della documentazione:

```powershell
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
$browser = ".\lab2\code\browser_server.py"
$weather = ".\lab3\code\weather_mcp\src\__init__.py"
$github = ".\lab4\code\github_mcp_server\src\__init__.py"
node $inspector $python $browser stdio --method tools/list @modern
node $inspector $python $browser stdio --method tools/call `
    --tool-name inspect_lesson_page @modern
node $inspector $python $weather stdio --method tools/call `
    --tool-name get_weather --tool-arg location=Seattle @modern
node $inspector $python $weather stdio --method resources/list @modern
node $inspector $python $weather stdio --method resources/read `
    --uri weather://guide @modern
node $inspector $python $weather stdio --method prompts/list @modern
node $inspector $python $weather stdio --method prompts/get `
    --prompt-name weather_report --prompt-args location=Seattle @modern
node $inspector $python $github stdio --method tools/list @modern
```

L'era moderna usa `server/discover`, non `initialize`. Il risultato del browser dovrebbe
includere `MCP browser lesson`, e il risultato meteo dovrebbe identificare
il meteo sintetico per Seattle. Inspector normalizza i risultati della CLI e può omettere l'involucro del protocollo
`resultType: "complete"`; i test real-SDK verificano quel campo grezzo. L'esempio
Git/dell'editor
elenca intenzionalmente gli strumenti senza concedere effetti collaterali. I suoi
[test isolati](../lab4/code/github_mcp_server/README.md#debug-and-test)
verificano la clonazione effettiva di una fixture temporanea e registrano l'avvio dell'editor.

## Testare Streamable HTTP

Avvia un server alla volta usando il suo `http` comando documentato. In un altro
terminale, torna a Module 10 e imposta `$inspector` e `$modern` di nuovo, quindi
esegui:

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

Ripeti per i server del browser, meteo e dell'editor/Git. Arresta ogni listener
prima di riutilizzarne la porta. Esamina le intestazioni di routing e i metadati nei
[test HTTP real-SDK](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py); una risposta HTTP 200 da sola
non dimostra la conformità al protocollo.

## Interfaccia web opzionale e debug visivo

La build solo CLI descritta sopra non include l'interfaccia web né il launcher. Per compilare questi
componenti dalla stessa sorgente verificata, installa i loro sottoprogetti ed esegui gli script di
build upstream:

```powershell
Push-Location .inspector
Push-Location .\clients\web
npm pkg set "overrides.cross-spawn=$crossSpawn" overrides.minimatch=11.0.10 `
    overrides.glob=14.0.7 overrides.ws=8.23.0
if ($LASTEXITCODE -ne 0) { throw "Inspector web overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector web dependency review required" }
Pop-Location
npm --prefix .\clients\launcher ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher install failed" }
npm run build:web
if ($LASTEXITCODE -ne 0) { throw "Inspector web build failed" }
npm run build:launcher
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher build failed" }
node .\clients\launcher\build\index.js --web --protocol-era modern `
    --transport http --server-url http://127.0.0.1:3001/mcp
Pop-Location
```

Apri l'URL locale completo stampato da Inspector, incluso l'eventuale token. Mantieni privati il
token e il proxy, connettiti all'endpoint loopback,
elenca le capacità e richiama lo strumento fixture. Non disabilitare
l'autenticazione di Inspector né esporre pubblicamente il proxy.

Gli override web sono indipendenti dagli override root perché npm considera
quella directory un progetto separato. Se l'interfaccia utente opzionale non è disponibile,
usa i comandi CLI sopra. Arresta il launcher e il server al termine.

## Risoluzione dei problemi

- Se la revisione del sorgente è diversa, fermati e verifica il tag e la sorgente di rete.
- Se un'installazione o un audit non riesce, esamina la dipendenza o l'errore di
  registry segnalato; non aggirare i controlli.
- Se il client non riesce a connettersi tramite HTTP, verifica che il server sia in esecuzione all'
  URL indicato e che nessun altro processo stia occupando la porta.

Torna a [Laboratorio 2](../lab2/README.md), [Laboratorio 3](../lab3/README.md), oppure
[Laboratorio 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->