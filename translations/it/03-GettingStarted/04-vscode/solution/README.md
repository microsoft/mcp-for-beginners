# Esempio di configurazione di VS Code

Questa lezione fa riferimento alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Configura un server locale per Copilot in VS Code, quindi confronta il formato di configurazione legacy
gestito dall'editor.

## Cosa imparerai

Aggiungere un server stdio e verificare il risultato di una chiamata a uno strumento.

## Prerequisiti

Usa VS Code con Copilot e il [first server TypeScript](../../01-first-server/solution/typescript/README.md)
creato in una copia completa del repository.

## Configurazione attuale di Copilot

Crea il [first server TypeScript](../../01-first-server/solution/typescript/README.md).
In una sessione Copilot, esegui **MCP: Add Server**, seleziona **Command (stdio)**,
e inserisci `node` seguito dal percorso assoluto del `build/index.js`.
Dagli il nome `hello-mcp` e scegli **Global** > **Copilot Global**. Chiedi a Copilot
di usare il suo `add` strumento e controlla il risultato. Consulta la [lezione](../README.md)
per la procedura completa.

## Esempio di configurazione legacy

La configurazione seguente è un esempio più datato, gestito dall'editor, per il deprecato
Local harness. Le voci idonee possono essere inoltrate a Copilot, ma il
prompt di input specifico di Local nell'esempio .NET non può esserlo. Consulta il
[riferimento di configurazione](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
prima di riutilizzarlo.

### mcp.json gestito dall'editor legacy

Ecco un file da usare come riferimento, [mcp.json](../../../../../03-GettingStarted/04-vscode/solution/mcp.json). Copialo in una `.vscode` cartella dell'area di lavoro che apri in VS Code.

Modifica la voce del server secondo necessità per puntare al tuo server, includendo il comando completo per eseguirlo. Usa un percorso assoluto oppure `${workspaceFolder}`un percorso relativo come `build/index.js` funziona solo se l'area di lavoro aperta è la cartella del server stesso.

Nel file di esempio citato sopra, la voce del server è simile a questa. Presuppone che tu abbia aperto questo repository come area di lavoro e avvia il server TypeScript da [01-first-server](../../../../../03-GettingStarted/01-first-server/solution/typescript), quindi compila prima quel server:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

<details>
<summary>node.js</summary>

```json
{
    "servers": {
        "hello-mcp": {
            "type": "stdio",
            "command": "node",
            "args": [
                "${workspaceFolder}/03-GettingStarted/01-first-server/solution/typescript/build/index.js"
            ]
        }
    }
}
```

</details>

<details>
<summary>.NET</summary>

Potrebbe essere necessario inserire la radice del repository GitHub, che può essere recuperata dal comando, `git rev-parse --show-toplevel`.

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
        "${input:repository-root}/03-GettingStarted/02-client/solution/server/server.csproj"
      ]
    }
  }
}
```

</details>

La voce node.js corrisponde all'esecuzione di `node <repository-root>/03-GettingStarted/01-first-server/solution/typescript/build/index.js`. Anche la voce .NET funziona con `${workspaceFolder}` al posto di `${input:repository-root}` quando hai aperto il repository come area di lavoro.

- Modifica questa voce del server in base alla posizione del file del server o a ciò che serve per avviarlo, a seconda del runtime scelto e della posizione del server.

## Usare le funzionalità del server legacy

- Fai clic sull' `play` icona, dopo aver aggiunto *mcp.json* alla *.vscode* cartella,

    Osserva come cambia l'icona degli strumenti, aumentando il numero di strumenti disponibili. L'icona degli strumenti si trova subito sopra il campo della chat in GitHub Copilot.

## Eseguire uno strumento nell'interfaccia legacy

- Scrivi nella finestra della chat un prompt che corrisponda alla descrizione dello strumento. Per esempio, per attivare lo strumento `add` scrivi qualcosa come "aggiungi 3 a 20".

    Dovresti vedere uno strumento sopra la casella di testo della chat che ti invita a selezionarlo per eseguirlo, come in questa immagine:

    ![Interfaccia della chat precedente che richiede l'approvazione per eseguire lo strumento di addizione.](../../../../../translated_images/it/vscode-agent.d5a0e0b897331060.webp)

    Selezionando lo strumento dovresti ottenere il risultato numerico "23", se il prompt era simile a quello menzionato in precedenza.

## Risoluzione dei problemi

Se Copilot non riesce ad avviare il server, controlla che il server sia stato compilato e che il
percorso assoluto configurato punti a `build/index.js`.

## Verifica la tua comprensione

A cosa si riferisce `${workspaceFolder}` nell'esempio gestito dall'editor? È la
cartella che hai aperto in VS Code, quindi il percorso del server deve essere relativo a quella
cartella. La configurazione nativa di Copilot usa un formato diverso.

## Riepilogo

La configurazione attuale di Copilot e quella legacy gestita dall'editor usano formati diversi
per registrare un server.

## Prossimi passi

Continua con il [trasporto stdio](../../05-stdio-server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->