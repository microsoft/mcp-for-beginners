# Esecuzione di questo esempio

Questa lezione è compatibile con [la specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Questo client usa un modello linguistico di grandi dimensioni (LLM) di un provider: elenca gli
strumenti del server MCP, li passa al modello e chiama lo strumento scelto dal modello.

## Cosa imparerai

Passare le definizioni degli strumenti MCP a un modello ed eseguire lo strumento selezionato.

## Prerequisiti

Ti servono [Node.js](https://nodejs.org/) 26.14.0 LTS e un deployment di un modello in
Microsoft Foundry (Azure OpenAI). Usa una versione LTS supportata di Node.js.
Esegui i comandi seguenti da questa directory. Le richieste al provider potrebbero comportare dei costi.

## -1- Installa le dipendenze

```bash
npm ci
```

## -2- Configura Microsoft Foundry

Per una verifica offline, esegui `npm test`. Compila l'esempio, simula l'endpoint del modello
in localhost e verifica l'approvazione e il rifiuto in modalità non interattiva. Questo
non verifica un deployment attivo di Microsoft Foundry.

Esegui il deployment di un modello attivo, ad esempio `gpt-5.1` in Microsoft Foundry, quindi imposta:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

In PowerShell, imposta gli stessi valori con:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

Sostituisci i segnaposto con i tuoi valori. `AZURE_OPENAI_DEPLOYMENT` è
il nome del deployment, che può essere diverso dal nome del modello. Non eseguire il commit delle chiavi.
Il provider riceve il prompt e le descrizioni degli strumenti. Usa esempi non sensibili
e consulta le politiche del provider in materia di trattamento dei dati.

## -3- Compila l'esempio

```bash
npm run build
```

## -4- Esegui il client

```sh
npm run client
```

Il client avvia il server (`build/index.js`) tramite l'input standard e
l'output (stdio) e termina al termine dell'esecuzione. Dovresti vedere un risultato simile a:
Se il modello seleziona uno strumento, controllane il nome e gli argomenti e inserisci `y` per
approvarlo. Un rifiuto o un input non interattivo comporta il blocco dell'operazione. Il modello potrebbe
rispondere senza selezionare uno strumento.

```text
MCPClient started on stdin/stdout
Asking server for available tools
Querying LLM:  What is the sum of 2 and 3?
Making tool call
Approve tool call {"tool":"add","arguments":{"a":2,"b":3}}? [y/N] y
Tool result:  { content: [ { type: 'text', text: '5' } ] }
```

Questo esempio stampa il risultato dello strumento, ma non lo invia nuovamente al
modello per ottenere una risposta finale. I log includono gli argomenti e i risultati degli strumenti, quindi usa
input non sensibili e controlla i log prima di condividerli.

## Risoluzione dei problemi

Se il client segnala che `AZURE_OPENAI_ENDPOINT` e
`AZURE_OPENAI_API_KEY` sono obbligatori, impostali nel terminale in cui esegui
il client. Se il deployment non viene trovato, controlla l'endpoint e
`AZURE_OPENAI_DEPLOYMENT` che corrispondano al deployment Foundry.

## Verifica la tua comprensione

Il test offline dimostra che il deployment Foundry funziona? No. Simula l'endpoint del
modello e non verifica l'autorizzazione cloud.

## Riepilogo

Il modello seleziona uno strumento e il client MCP lo esegue.

## Prossimi passi

Continua con [l'uso di un server in VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->