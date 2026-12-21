# Servizio MCP di calcolatrice di base

Questa lezione è rivolta alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) con l'SDK ufficiale C# SDK 2.4.1.

Questo servizio offre operazioni di calcolo di base tramite il Model Context Protocol (MCP). È progettato come semplice esempio per chi è agli inizi e sta imparando a usare le implementazioni MCP.

Per ulteriori informazioni, consulta [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

## Cosa imparerai

Collegare un host a una calcolatrice locale ed esaminare il risultato di uno strumento.

## Prerequisiti e test automatizzati

Usa l' [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15). Dopo aver clonato l'intero repository, segui [le istruzioni per i test .NET](../../tests/dotnet/README.md) per compilare l'esempio ed eseguire i test unitari aritmetici e uno `2026-07-28` smoke test rigoroso su stdio.
Consulta la [lezione sul primo server](../../01-first-server/README.md).

L'SDK gestisce il rilevamento, i metadati per richiesta e gli envelope dei risultati. Lo smoke test chiama ogni strumento e verifica che la divisione per zero restituisca un errore dello strumento.

## Funzionalità

Questo servizio di calcolatrice offre le seguenti funzionalità:

1. **Operazioni aritmetiche di base**:
   - Addizione di due numeri
   - Sottrazione di un numero da un altro
   - Moltiplicazione di due numeri
   - Divisione di un numero per un altro (con controllo della divisione per zero)

## Configurazione

Per una nuova sessione di Copilot, segui la [lezione di VS Code](../../04-vscode/README.md)
per aggiungere un server di tipo **Command (stdio)** . Usa `dotnet run --project` seguito da
il percorso assoluto di `03-GettingStarted/samples/csharp/src/calculator.csproj`
nella tua copia locale. Racchiudi il percorso tra virgolette se contiene spazi.

La seguente configurazione gestita dall'editor è destinata al harness Local deprecato.
Il prompt di input non può essere inoltrato a Copilot. Consulta la
[documentazione di riferimento sulla configurazione](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
prima di riutilizzarla.

1. **Configurare un server MCP legacy**:
   - Apri l'area di lavoro in VS Code.
   - Crea un `.vscode/mcp.json` file nella cartella dell'area di lavoro per configurare i server MCP. Esempio di configurazione:

     ```jsonc
     {
       "inputs": [
         {
           "type": "promptString",
           "id": "repository-root",
           "description": "The absolute path to the repository root"
         }
       ],
       "servers": {
         "calculator-mcp-dotnet": {
           "type": "stdio",
           "command": "dotnet",
           "args": [
             "run",
             "--project",
             "${input:repository-root}/03-GettingStarted/samples/csharp/src/calculator.csproj"
           ]
         }
       }
     }
     ```

   - Ti verrà chiesto di inserire la radice del repository GitHub, che può essere ricavata dal comando, `git rev-parse --show-toplevel`.

## Usare il servizio

Il servizio espone i seguenti endpoint API tramite il protocollo MCP:

- `add(numberA, numberB)`: Somma due numeri
- `subtract(numberA, numberB)`: Sottrae il secondo numero dal primo
- `multiply(numberA, numberB)`: Moltiplica due numeri
- `divide(numberA, numberB)`: Divide il primo numero per il secondo (con controllo della divisione per zero)
- `is_prime(number)`: Verifica se un numero è primo

## Eseguire i test con Github Copilot Chat in VS Code

1. Prova a inviare una richiesta al servizio usando il protocollo MCP. Per esempio, puoi chiedere:
   - «Somma 5 e 3»
   - «Sottrai 10 da 4»
   - «Moltiplica 6 per 7»
   - «Dividi 8 per 2»
   - «37854 è un numero primo?»
2. Seleziona in Copilot gli strumenti del server di calcolatrice configurato. Esamina i
   dettagli della chiamata allo strumento e il risultato per verificare che lo strumento sia stato eseguito.


## Versione containerizzata

La soluzione precedente è ottima se hai installato .NET SDK e tutte le dipendenze necessarie. Tuttavia, se vuoi condividere la soluzione o eseguirla in un ambiente diverso, puoi usare la versione containerizzata.

1. Avvia Docker e assicurati che sia in esecuzione.
1. Da un terminale, spostati nella cartella `03-GettingStarted\samples\csharp\src` 
1. Per creare un'immagine Docker locale per il servizio di calcolatrice, esegui:
   ```bash
   docker build -t mcp-calculator .
   ``` 

La pubblicazione di un'immagine è facoltativa e richiede un registro e le autorizzazioni appropriate.
L'esempio locale non richiede alcun caricamento.

## Usare la versione Dockerizzata con la configurazione legacy

La seguente `servers` e `envFile` esempio è gestito dall'editor e non è una configurazione Copilot nativa. Per una nuova sessione di Copilot, aggiungi il comando
usando
`docker run --rm -i mcp-calculator` l'azione **MCP: Add Server** al suo posto.

1. Nel `.vscode/mcp.json` file, sostituisci la configurazione del server con la seguente:
   ```json
    {
      "servers": {
        "mcp-calculator": {
          "command": "docker",
          "args": [
            "run",
            "--rm",
            "-i",
            "mcp-calculator"
          ],
          "envFile": "",
          "env": {}
        }
      }
    }
   ```
   Il `--rm` flag rimuove il container dopo l'arresto e `-i` mantiene
   aperto lo standard input per i messaggi MCP. L'ultimo argomento è l'immagine locale.

## Testare la versione Dockerizzata

Nella configurazione legacy gestita dall'editor, avvia il server usando l'azione
**Start** . In una sessione di Copilot, usa invece il comando configurato.
Poi chiedi alla calcolatrice di eseguire un'operazione ed esamina il risultato dello strumento.

## Risoluzione dei problemi

Se il server non si avvia, controlla il percorso del progetto e la versione selezionata di .NET SDK.
Per l'opzione container, verifica che Docker sia in esecuzione e che l'immagine locale
sia stata creata correttamente.

## Verifica la tua comprensione

Perché il comando Docker usa `-i`? Mantiene aperto lo standard input per i messaggi MCP
messaggi.

## Riepilogo

La calcolatrice locale espone strumenti aritmetici e di verifica dei numeri primi tramite stdio.

## Prossimi passi

Continua con [il tuo primo client](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->