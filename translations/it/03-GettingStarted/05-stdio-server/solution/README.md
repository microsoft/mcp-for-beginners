# Soluzioni per server MCP stdio

Questa lezione fa riferimento a [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dopo la [lezione su stdio](../README.md), scegli una soluzione. Ogni guida spiega
i prerequisiti del runtime e come eseguirlo. Stdio (input e output standard)
collega un client a un processo locale. Usa Streamable HTTP per un server ospitato separatamente;
HTTP+SSE legacy è deprecato.

Scegli un runtime:

- [TypeScript](./typescript/README.md)
- [Python](./python/README.md)
- [.NET](./dotnet/README.md)

Le soluzioni mostrano strumenti tramite stdio. Stdio evita un listener HTTP locale
ma non sostituisce l'implementazione sicura degli strumenti o l'autorizzazione. Segui le
istruzioni della guida per un client che supporti il protocollo di destinazione.

## Prossimi passi

Continua con [Streamable HTTP](../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->