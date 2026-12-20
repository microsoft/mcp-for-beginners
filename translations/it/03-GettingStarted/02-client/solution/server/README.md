# Server calcolatrice per il client .NET

Questa lezione è basata sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) con l'SDK ufficiale C# SDK 2.4.1.

Crea il server calcolatrice usato dal client .NET.

## Cosa imparerai

Avviare un server stdio e connetterlo al client complementare.

## Prerequisiti

Usa l' [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15) e un clone completo del repository.
Consulta la [prima lezione sul client](../../README.md).

## Compilazione ed esecuzione

Da questa directory:

```shell
dotnet build
dotnet run --no-build
```

Il server attende richieste tramite stdio e registra i log su stderr. L'SDK gestisce l'individuazione, i metadati del protocollo per ogni richiesta e gli involucri dei risultati. Il suo `add` strumento accetta argomenti interi `a` e `b`; `a=2, b=4` restituisce `Sum 6`.

Il [client di base](../dotnet/README.md) avvia automaticamente il server compilato. Non lasciare in esecuzione un processo server separato.

## Test

Dalla directory radice del repository, segui [le istruzioni per i test .NET](../../../tests/dotnet/README.md). La suite utilizza un client rigoroso `2026-07-28` per individuare il server, elencare e chiamare `add`, e verificare gli errori relativi alle versioni non supportate senza una fase di handshake di inizializzazione.

## Risoluzione dei problemi

Se il client non riesce ad avviare il server, esegui `dotnet build` in questa directory
e verifica che sia selezionato .NET 10 SDK.

## Verifica la tua comprensione

È necessario un processo server separato per il client .NET? No. Il client
avvia automaticamente il server compilato.

## Riepilogo

Il client complementare avvia questo server compilato come sottoprocesso.

## Prossimi passi

Esegui il [client .NET di base](../dotnet/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->