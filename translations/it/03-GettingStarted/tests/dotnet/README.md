# Eseguire localmente gli esempi .NET

Questa lezione è rivolta alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Utilizza l'SDK C ufficiale# 2.4.1.

## Cosa imparerai

Usa questo riferimento facoltativo di livello intermedio insieme a
[Test e debug](../../08-testing/README.md).
Fa parte della stima di 45–90 minuti di quella lezione, esclusa la configurazione.
Compilerai gli esempi, eseguirai un controllo locale su cinque server e distinguerai un
risultato di uno strumento da quello di un test con un modello live.

## Prerequisiti

Completa la lezione [Primo server .NET](../../01-first-server/solution/dotnet/README.md).
Per ripassare client, strumenti e trasporti, consulta
[Concetti fondamentali](../../../01-CoreConcepts/README.md).
Usa un clone completo del repository, PowerShell 7 e l'
[SDK .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime 10.0.15). Il solo runtime non può compilare gli esempi.

Se l'SDK non è presente in `PATH`imposta `DOTNET_HOST_PATH` su `dotnet`
all'eseguibile e `DOTNET_ROOT` alla relativa directory di installazione.

## Come funziona il controllo

Un *test rapido* verifica da un capo all'altro alcune operazioni essenziali. Questo avvia
gli assembly Debug compilati (DLL), rileva le funzionalità di ciascun server e
richiama i suoi strumenti. Un sostituto locale risponde alla richiesta del modello; non servono credenziali
cloud.

## Compilazione ed esecuzione

### Passaggio 1: compilare gli esempi

Dalla directory principale del repository, esegui questo blocco PowerShell:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$projects = @(
    "03-GettingStarted/01-first-server/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/02-client/solution/server/server.csproj",
    "03-GettingStarted/02-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/03-llm-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/05-stdio-server/solution/dotnet/server.csproj",
    "03-GettingStarted/06-http-streaming/solution/dotnet/server.csproj",
    "03-GettingStarted/samples/csharp/src/calculator.csproj"
)
foreach ($project in $projects) {
    & $dotnet build $project --configuration Debug
    if ($LASTEXITCODE -ne 0) { throw "Build failed: $project" }
}
```

### Passaggio 2: eseguire il test rapido

Nello stesso terminale, esegui:

```powershell
& $dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

Le ultime due righe di un'esecuzione riuscita sono:

```text
PASS clients: stdio Sum 4; unapproved model tool call rejected (no cloud request).
PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.
```

Se PowerShell non trova un SDK, esegui `& $dotnet --list-sdks` e cerca
`10.0.404`. Se manca una DLL, ripeti il passaggio 1 dalla directory principale del repository:
il programma di test cerca `bin/Debug/net10.0`, non una compilazione Release.

## Cosa verificano i test

Il client richiede `2026-07-28` senza ripiegare su una versione precedente.
Usa `server/discover` per scoprire cosa supporta ciascun server, `tools/list`
per elencarne gli strumenti e `tools/call` per richiamarli. I test verificano anche
i tipi di risultato, le informazioni sulla cache, l'ordinamento ripetibile e l'errore di versione
non supportata (`-32022`). Le richieste HTTP contengono le proprie informazioni di instradamento;
non richiedono un handshake di inizializzazione obsoleto né un'intestazione di sessione.

I test unitari dell'aritmetica verificano direttamente la calcolatrice, inclusi i numeri primi
e la divisione per zero. Il client di base deve stampare `Result: Sum 4`. Per il
client del modello, il sostituto richiede di richiamare `add`; senza approvazione interattiva,
il client rifiuta la richiesta prima di inviarla al server MCP.

Il programma di test compila anche il vero `02-client/client_example_csharp.cs`
in un progetto temporaneo e lo esegue con il server stdio effettivo.

Tre verifiche del contratto fissano comportamenti dell'SDK che potrebbero cambiare con un aggiornamento di versione.
Ognuna esegue un server e un client in-process e legge il JSON trasmesso sul cavo:

- **Versione del protocollo.** Un client con `McpClientOptions.ProtocolVersion` impostata su
  `2026-07-28` invia quella versione in ogni richiesta, nel campo `_meta`. Con un server
  che supporta soltanto `2025-11-25`, fallisce invece di ripiegare su
  `initialize`.
- **Output strutturato nullable.** Un `null` campo che lo schema dell'output dello strumento
  rende obbligatorio viene scritto come `null`null `null` , mentre un risultato scalare
  viene accettato. Uno schema che non consente `null` lo rifiuta.
- **Contenuto annotato.** Il contenuto, `annotations` (il pubblico di destinazione e la priorità) e i collegamenti alle
  risorse `icons` vengono mantenuti nel round-trip. Un ruolo di pubblico sconosciuto viene rifiutato.

I controlli per i valori nullable e i contenuti annotati falliscono con l'SDK C# 2.4.0, che eliminava i campi
obbligatori `null` e restituiva `-32603` per i contenuti annotati. La versione
2.4.1 ha corretto entrambi i problemi.

Questi server dichiarano strumenti, non risorse o prompt. La suite non
verifica chiamate a servizi cloud live, Docker, distribuzione, editor interattivi né la pubblicazione
nativa ahead-of-time (ovvero la creazione di un eseguibile autonomo).
Non sono necessarie credenziali né servizi a pagamento.

## Controlli con Inspector CLI

Per esaminare personalmente un singolo risultato, usa Node.js 26.14.0 LTS e
[Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0).
Questo passaggio facoltativo è distinto dai test dell'SDK.

Passa `--protocol-era modern` per verificare il protocollo di questa lezione. Avvia una
DLL compilata invece di `dotnet run` in modo che l'output di compilazione non compaia
nella connessione. Se il tuo registro non contiene la versione fissata di Inspector,
usa la versione sorgente corrispondente, anziché una versione precedente.

Segui la [guida alla compilazione dai sorgenti di Inspector](../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)
fino alla verifica della versione. In quella sessione PowerShell, `$inspector` contiene
il percorso assoluto del file CLI compilato. Torna alla directory principale di questo repository,
quindi elenca gli strumenti del primo server e richiama `add`:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$assembly = "03-GettingStarted\01-first-server\solution\dotnet\bin\Debug\net10.0\dotnet.dll"
$cli = @($inspector, $dotnet, $assembly)
$options = @("--protocol-era", "modern", "--connect-timeout", "15000",
    "--format", "json")
node @cli --method tools/list @options
node @cli --method tools/call --tool-name add --tool-arg a=2 b=4 @options
```

L'elenco contiene `add`; la chiamata restituisce testo `Sum 6`. Per HTTP, avvia prima l'esempio
HTTP e sostituisci gli argomenti dell'eseguibile e della DLL con
`http://127.0.0.1:3001/mcp --transport http`. Usa il nome dello strumento `add_numbers`;
il testo del risultato è `6`. L'output JSON della CLI racchiude i dati dello strumento in `result`.
Questi comandi non verificano l'interfaccia interattiva di Inspector.

## Analisi delle dipendenze native

Per controllare i progetti e i pacchetti da cui dipendono, usa la stessa
sessione PowerShell del passaggio 1:

```powershell
foreach ($project in $projects) {
    & $dotnet list $project package --vulnerable --include-transitive
    if ($LASTEXITCODE -ne 0) { throw "NuGet scan failed: $project" }
}
```

Esamina l'output dello scanner oltre al codice di uscita. Un comando riuscito può
comunque segnalare pacchetti vulnerabili; una fonte di avvisi non disponibile non equivale a un'analisi
senza problemi.

## Verifica la tua comprensione

Perché la chiamata al modello simulato non esegue lo strumento? Il test viene eseguito senza
approvazione interattiva, quindi il client rifiuta la chiamata proposta.

## Riepilogo e passaggio successivo

I controlli locali collegano un client effettivo agli esempi senza chiamare un modello
live. Torna a [Test e debug](../../08-testing/README.md) per
scegliere un controllo per il tuo server.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->