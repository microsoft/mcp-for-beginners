# Esegui questo esempio

Questa lezione è destinata a [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) con il C ufficiale# SDK 2.4.1.

Esegui un client .NET che collega un modello a un server calcolatrice locale.

## Cosa imparerai

Convertire gli strumenti MCP in definizioni di strumenti per il modello ed eseguire uno strumento selezionato.

## Prerequisiti

> [!NOTE]
> Distribuisci un modello attivo, ad esempio `gpt-5.1` in Microsoft Foundry e configura
> il relativo endpoint, la chiave API e il nome della distribuzione.
>
> ```bash
> # zsh/bash
> export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
> export AZURE_OPENAI_API_KEY="<api-key>"
> export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
> ```
>
> ```powershell
> # PowerShell
> $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
> $env:AZURE_OPENAI_API_KEY = "<api-key>"
> $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
> ```

Usa l'SDK [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15).
Usa una copia completa del repository ed esegui i comandi da questa directory. Le richieste al provider
potrebbero comportare dei costi. Il prompt aritmetico predefinito e le definizioni degli strumenti
vengono inviati al provider del modello; usa esempi non sensibili se li modifichi.
Gli argomenti delle chiamate agli strumenti vengono stampati: controlla l'output prima di condividerlo.

Il client MCP blocca la versione del protocollo `2026-07-28` in modo che l'individuazione e i metadati per richiesta non ripieghino silenziosamente su un handshake legacy. Il client OpenAI chiama direttamente il modello; questo esempio non usa il campionamento MCP avviato dal server.

## Compila il server

Il client avvia il server .NET compilato da `02-client/solution/server`, quindi compilalo prima:

```sh
cd ../../../02-client/solution/server
dotnet build
cd ../../../03-llm-client/solution/dotnet
```

## Installa le librerie

```sh
dotnet restore
```

In questo modo si installano il client .NET di OpenAI e l'SDK Model Context Protocol.

## Esegui

```sh
dotnet run
```

Con un modello che seleziona lo strumento `add` , controllane il nome e gli argomenti e
inserisci `y` per approvare. Un rifiuto o un input non interattivo causano un'interruzione sicura. L'output
può assomigliare a quello che segue; la scelta e la risposta del modello possono variare.

```text
Setting up stdio transport
Listing tools
Connected to server with tools: add
Tool description: Adds two numbers
Tool parameters: {"type":"object","properties":{"a":{"type":"integer"},"b":{"type":"integer"}},"required":["a","b"]}
Tool definition: OpenAI.Chat.ChatTool
MCP Tools def: 0: OpenAI.Chat.ChatTool
Approve tool call {"tool":"add","arguments":{"a":2,"b":4}}? [y/N] y
Sum 6
```

Il client elenca gli strumenti del server, fornisce le relative definizioni al modello
e stampa il risultato quando il modello seleziona uno strumento. Questo esempio non invia
il risultato dello strumento al modello per ottenere un'altra risposta.

## Test senza credenziali cloud

Da una copia completa del repository, segui [le istruzioni per i test .NET](../../../tests/dotnet/README.md). La suite avvia un endpoint locale di un modello simulato, controlla la definizione dello strumento generata e verifica che una chiamata a uno strumento non interattiva venga rifiutata. Non effettua chiamate al cloud e non richiede credenziali.

L'esecuzione in Microsoft Foundry richiede credenziali e una distribuzione attiva.
Il mock non verifica l'autorizzazione cloud né la disponibilità del modello.

## Risoluzione dei problemi

Se il client non riesce ad avviare il server, verifica che `dotnet build` sia stato completato
nella directory del server. In caso di errori del provider, controlla l'endpoint, il nome della distribuzione
e la chiave API nello stesso terminale; non condividere la chiave.

## Verifica la tua comprensione

Il mock offline verifica l'accesso alla tua distribuzione cloud? No. Verifica il
client e il server MCP senza effettuare richieste al cloud.

## Riepilogo

Il client fornisce al modello le definizioni degli strumenti MCP e chiama il server.

## Prossimi passi

Continua con [usando un server in VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->