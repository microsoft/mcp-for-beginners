# Client .NET per calcolatrice

Questa lezione è destinata alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) con l'ufficiale C# SDK 2.4.1.

Esegui un client che avvia un server locale .NET per calcolatrice.

## Cosa imparerai

Individuare il server e chiamare il suo strumento di addizione tramite stdio.

## Prerequisiti

Usa l' [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) ((runtime 10.0.15)).
Usa un clone completo del repository ed esegui i comandi da questa directory.
Consulta la [prima lezione sul client](../../README.md).

Il client blocca `McpClientOptions.ProtocolVersion` alla versione `2026-07-28`, impedendo il ripiego su un handshake legacy. L'SDK individua il server e invia metadati di versione e funzionalità con ogni richiesta.

## -1- Compila il server

Il client avvia il server compilato dal progetto fratello
[server](../server/README.md) ; quindi compilalo prima:

```bash
cd ../server
dotnet build
cd ../dotnet
```

## -2- Installa le dipendenze

```bash
dotnet restore
```

## -3- Esegui l'esempio

```bash
dotnet run
```

Il client elenca lo strumento `add` e riporta `Result: Sum 4`. I messaggi del log del server possono comparire anche su stderr.
I messaggi del log del server possono comparire anche su stderr.

## Test automatizzato

Da un clone completo del repository, segui [le istruzioni per i test .NET](../../../tests/dotnet/README.md). La suite esegue questo client e verifica `Result: Sum 4` oltre alle risposte del server al protocollo.

## Risoluzione dei problemi

Se il client non riesce ad avviare il server, compila il progetto fratello `server` come
indicato sopra e verifica la versione dell'SDK. Poi esegui il client da questa directory.

## Verifica la comprensione

Perché compilare prima il server? Questo client avvia l'assembly compilato del server.

## Riepilogo

Il client avvia il server, individua il suo strumento e lo chiama.

## Prossimi passi

Continua con la [lezione sul client LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->