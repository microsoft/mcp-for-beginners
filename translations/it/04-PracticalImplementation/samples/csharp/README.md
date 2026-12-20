# C# calcolatrice tramite HTTP

Questa lezione è basata sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) con l'SDK ufficiale C# 2.4.1.

Usa l'SDK [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime 10.0.15) e un clone completo del repository. Un SDK è un insieme di strumenti e
librerie per creare software. Il test automatizzato condivide un helper con
il Modulo 03, quindi non basta copiare solo questa directory.

Questa è un'opzione nell'ambito della [lezione pratica di implementazione](../../README.md),
stimata in 60–120 minuti, esclusi configurazione e download. Per prima cosa completa la
[prima lezione sul server](../../../03-GettingStarted/01-first-server/README.md) e
impara a eseguire un progetto .NET.
Eseguirai la calcolatrice tramite HTTP, ne chiamerai gli strumenti e individuerai i
controlli aggiuntivi necessari per l'accesso remoto.

A differenza di un server avviato tramite input/e output (`stdio`), questo esempio
è in ascolto localmente tramite HTTP. Un trasporto di rete non rende di per sé un server
sicuro da esporre in remoto.

Il `src/Calculator` progetto riutilizza gli strumenti aritmetici dell'esempio precedente
e ne aggiunge `next_five_prime_numbers`. Usa `ModelContextProtocol.AspNetCore`
per gestire le richieste HTTP. L'helper per verificare i numeri primi è privato, anziché
esposto come strumento. Lo strumento per i numeri primi accetta valori iniziali fino a 1.000.000;
i valori maggiori restituiscono un errore dello strumento. Gli input negativi avviano la ricerca da 2.
Ogni richiesta controlla al massimo 1.000 candidati e supporta l'annullamento, quindi
gli input estremi non possono causare una ricerca senza limiti.

I progetti [Aspire](https://aspire.dev/get-started/what-is-aspire/) orchestrano
il server locale e forniscono un dashboard. Aspire non è necessario
per eseguire direttamente la calcolatrice.

L'individuazione consente a un client di scoprire le funzionalità supportate dal server. L'SDK gestisce
l'individuazione e le richieste indipendenti: ogni richiesta contiene i dettagli del protocollo e
le intestazioni HTTP `Mcp-Method`/`Mcp-Name` richieste. Un'intestazione è un'informazione
associata a una richiesta HTTP. Il protocollo attuale non stabilisce una
sessione a livello di connessione.

## Creazione e test senza Azure

Dalla radice del repository:

```powershell
dotnet build 04-PracticalImplementation/samples/csharp/Calculator.sln --configuration Debug
if ($LASTEXITCODE -ne 0) { throw "Build failed" }
dotnet run --project 04-PracticalImplementation/samples/csharp/tests/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

I test verificano le operazioni aritmetiche e usano un client SDK ufficiale tramite HTTP su loopback,
che rimane sulla tua macchina. Individuano il server, elencano e chiamano ogni
strumento e verificano errori e intestazioni HTTP. Controllano anche i campi della cache, che
indicano se un client può riutilizzare un risultato. Il server non espone
risorse né prompt.

La suite avvia `Calculator` direttamente, poi avvia l'AppHost di Aspire e
ripete i controlli tramite l'indirizzo HTTP assegnato.

Se usi un SDK portabile, imposta `DOTNET_HOST_PATH` sul relativo eseguibile, `DOTNET_ROOT` sulla directory di installazione e aggiungi tale directory all'inizio del `PATH`del processo corrente. I processi figli di Aspire avviano `dotnet`; `DOTNET_ROOT` da solo non seleziona l'eseguibile dell'SDK. Non modificare le variabili a livello di `PATH`.

Riepilogo previsto:

```text
PASS Aspire-managed calculator: dynamic endpoint and complete MCP HTTP checks.
PASS Module 04: calculator units, standalone and Aspire HTTP MCP tools, protocol 2026-07-28.
```

Per eseguire solo la calcolatrice senza Aspire, usa questo comando da questa directory:

```shell
dotnet run --project src/Calculator --launch-profile http
```

L'indirizzo predefinito è `http://127.0.0.1:5058/mcp`. Il server accetta solo nomi e indirizzi Host locali
configurati. Un'intestazione `Origin` identifica lo
schema, l'host e la porta della pagina da cui è partita una richiesta del browser. Una richiesta
può omettere `Origin`; se la include, deve corrispondere allo schema e
all'indirizzo della richiesta. Questa è una demo locale senza autenticazione. Prima di distribuirla in remoto, aggiungi
l'autorizzazione e
una policy sulle origini appropriata. Imposta `AllowedHosts` sul nome host della distribuzione
anziché su `*`.

Tieni aperto il terminale durante i test e premi Ctrl+C per arrestare il server. Se
la porta è occupata, arresta l'altro processo o configura un'altra
porta loopback, quindi usa la stessa porta nel client. Se la compilazione segnala
un errore dell'SDK, controlla `dotnet --list-sdks` che sia installato l'SDK richiesto.

## Avvia il server localmente

1. In un terminale, spostati nella directory `04-PracticalImplementation/samples/csharp` .
1. Esegui il comando seguente per avviare il server:

   ```bash
   dotnet watch run --project ./src/AppHost --launch-profile http
   ```

   Il profilo `http` non richiede un certificato HTTPS. Per usare invece il profilo `https` predefinito, considera attendibile prima il certificato di sviluppo .NET con `dotnet dev-certs https --trust`.

1. Apri il dashboard di Aspire usando il link di accesso stampato nel terminale.
   Nell'elenco **Risorse** , prendi nota dell'URL dell'endpoint di `calc-mcp`. La porta
   può essere diversa da quella del server autonomo.

   ![Schermata del dashboard di Aspire che mostra la calcolatrice in esecuzione e il relativo endpoint.](../../../../../translated_images/it/dotnet-aspire-dashboard.0a7095710e9301e9.webp)

## Testa Streamable HTTP con MCP Inspector

Usa [Node.js 26.14.0](https://nodejs.org/) e la
[CLI di Inspector compilata dal codice sorgente](../../README.md#inspector-cli-setup). Con la
calcolatrice autonoma in esecuzione, apri un secondo terminale PowerShell, imposta
`INSPECTOR_CLI` come descritto nella configurazione e avvia:

```powershell
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/list --protocol-era modern --connect-timeout 15000 --format json
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/call --tool-name next_five_prime_numbers --tool-arg startNumber=10 --protocol-era modern --connect-timeout 15000 --format json
```

L'elenco contiene cinque strumenti; la chiamata per i numeri primi restituisce `[11,13,17,19,23]`.
Usa l'endpoint effettivo del dashboard e aggiungi `/mcp` se stai testando Aspire
invece. Se la connessione non riesce, verifica che il server sia in esecuzione e che la
porta corrisponda.

## Testa con GitHub Copilot Chat in VS Code

Con il server autonomo in esecuzione, seleziona l'ambiente Copilot in VS Code.
Esegui **Chat: Apri personalizzazioni**, seleziona **Server MCP**, quindi **Aggiungi server**.
Scegli un server HTTP e inserisci `http://127.0.0.1:5058/mcp`. Scegli la destinazione
radice dell'area di lavoro `.mcp.json` quando viene proposta, oppure **Globale** >
**Globale di Copilot** per la tua configurazione personale.

In alternativa, aggiungi questa voce all'oggetto `mcpServers` nel workspace-root
`.mcp.json` o alla configurazione utente di Copilot. Mantieni le voci esistenti;
consulta il [riferimento alla configurazione](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
per i percorsi dei file e la configurazione:

```json
{
  "mcpServers": {
    "calc-mcp": {
      "type": "http",
      "url": "http://127.0.0.1:5058/mcp",
      "tools": ["*"]
    }
  }
}
```

Il precedente `.vscode/mcp.json` utilizza il formato `servers` gestito dall'editor per
la compatibilità locale; le definizioni idonee possono essere inoltrate a Copilot, ma
l'ambiente Copilot non legge direttamente quel file.

Nella chat, chiedi "3 numeri primi dopo 6780" e approva la chiamata dello strumento se
richiesto. Controlla i valori restituiti: lo strumento restituisce cinque numeri primi, quindi
l'assistente deve selezionare i primi tre. Se lo strumento non è disponibile, verifica
che il server sia in esecuzione e controlla lo stato del server in **Server MCP**.
La sola aggiunta di una configurazione non conferma che una chiamata dello strumento funzioni.
Puoi anche chiedere sette numeri primi dopo 111 oppure come dividere equamente 24 caramelle
tra tre bambini, quindi controllare quali strumenti usa l'assistente.

## Valuta la distribuzione in Azure

I test locali non distribuiscono nulla in Azure e non eseguono chiamate cloud reali. La distribuzione
può comportare costi. Configura l'autorizzazione prima di rendere questa demo accessibile
pubblicamente e verifica separatamente il comportamento nel cloud.

Il file `azure.yaml` incluso descrive una distribuzione in Azure Container Apps, ma
l'esempio locale non fornisce autenticazione o autorizzazione remota.
Non pubblicarlo così com'è e non usare come tuo un URL di distribuzione di esempio. Segui
la [lista di controllo per la distribuzione remota](../../README.md#secure-a-remote-deployment),
, configura e verifica i controlli di accesso e pianifica la pulizia delle risorse prima del
provisioning.

## Quali sono i prossimi passi?

**Verifica:** Un indirizzo HTTP autorizza un chiamante a usare questi strumenti? No.
HTTP trasporta le richieste; un server accessibile da remoto deve anche
autenticare i chiamanti e autorizzare le loro operazioni.

Il server HTTP espone strumenti aritmetici localmente; HTTP da solo non li protegge
per gli utenti remoti. Torna all' [esercizio della lezione](../../README.md#exercise)
oppure continua con le [best practice](../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->