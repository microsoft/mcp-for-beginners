# Esempio di calcolatrice in JavaScript

Questa lezione è basata sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Questa calcolatrice usa l'SDK modulare 2.4.0 e il moderno stdio per richiesta. I messaggi di
avvio vengono inviati a stderr; stdout è riservato ai messaggi MCP JSON-RPC. Usa
Node.js 26.14.0 LTS.

Questo esempio facoltativo accompagna [la tua prima server](../../01-first-server/README.md).
Espone strumenti aritmetici a un client MCP locale, senza servizi di IA né chiavi API.

## Cosa imparerai

Eseguire e testare una calcolatrice locale che espone strumenti aritmetici tramite stdio.

## Prerequisiti

Consulta la lezione sulla creazione del primo server qui sopra e usa Node.js 26.14.0 LTS.
Stdio indica input e output standard; il server riceve richieste da un client
locale tramite questi flussi.

Ecco l'implementazione della calcolatrice in [`index.js`](../../../../../03-GettingStarted/samples/javascript/index.js):

```javascript
// index.js - Sample MCP Calculator Server implementation in JavaScript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer() {
const server = new McpServer({
  name: "Calculator MCP Server",
  version: "1.0.0"
});

// Define calculator tools for each operation
server.registerTool(
  "add",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

server.registerTool(
  "subtract",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a - b) }]
  })
);

server.registerTool(
  "multiply",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a * b) }]
  })
);

server.registerTool(
  "divide",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => {
    if (b === 0) {
      return {
        content: [{ type: "text", text: "Error: Cannot divide by zero" }],
        isError: true
      };
    }
    return {
      content: [{ type: "text", text: String(a / b) }]
    };
  }
);

return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
console.error("Calculator MCP Server started");
```

## Installazione

Dalla directory `03-GettingStarted/samples/javascript`, esegui:

```bash
npm install
```

## Esecuzione

```bash
npm start
```

Il server attende messaggi MCP sull'input standard; non è un server web.
Premi Ctrl+C per arrestarlo. Un host MCP compatibile deve avviarlo come sottoprocesso.

## Test

Esegui il test locale di verifica dello stdio, che avvia il server, elenca e chiama tutti gli
strumenti della calcolatrice e verifica la divisione per zero:

```bash
npm test
```

Il test verifica il rilevamento, le quattro operazioni aritmetiche e un errore di
divisione per zero. Se mancano dipendenze, esegui il passaggio di installazione in questa directory;
se il server non si avvia, verifica che sia selezionato Node.js 26.14.0.

## Verifica la comprensione

Perché `npm start` non apre una pagina web? Questo server attende messaggi MCP
tramite stdio da un client.

## Riepilogo

La calcolatrice espone strumenti aritmetici a un client stdio locale.

## Prossimi passi

Continua con [il tuo primo client](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->