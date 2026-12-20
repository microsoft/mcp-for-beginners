# Esempio di calcolatrice in TypeScript

Questa lezione è conforme alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Cosa imparerai

Eseguire e testare una calcolatrice locale che espone strumenti aritmetici tramite stdio.

## Prerequisiti

Questa calcolatrice usa la versione 2.4.0 dell’SDK modulare e stdio moderno per ogni richiesta. I messaggi di avvio
vengono inviati a stderr; stdout è riservato ai messaggi JSON-RPC di MCP. Usa
Node.js 26.14.0 LTS.

Questo esempio facoltativo accompagna [il tuo primo server](../../01-first-server/README.md).
Espone strumenti aritmetici a un client MCP locale, senza bisogno di un servizio AI o di una chiave API.
Stdio significa input e output standard; il server riceve le richieste da un
client locale attraverso questi flussi.

Ecco l’implementazione della calcolatrice in [`src/index.ts`](../../../../../03-GettingStarted/samples/typescript/src/index.ts):

```typescript
// src/index.ts - Sample MCP Calculator Server implementation in TypeScript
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

Da `03-GettingStarted/samples/typescript`, esegui:

```bash
npm install
```

## Esecuzione

```bash
npm start
```

Il server attende messaggi MCP sullo standard input; non è un server web.
Premi Ctrl+C per arrestarlo. Un host MCP compatibile deve avviarlo come sottoprocesso.

## Compilazione e test

Compila senza avviare un server a esecuzione prolungata:

```bash
npm run build
```

Esegui il test smoke locale tramite stdio: compila l’esempio, elenca e chiama ogni
strumento della calcolatrice e verifica la divisione per zero:

```bash
npm test
```

Il test verifica l’individuazione, le quattro operazioni aritmetiche e un errore di
divisione per zero. Se mancano delle dipendenze, esegui il passaggio di installazione in questa directory;
se la compilazione non riesce, verifica che sia selezionato Node.js 26.14.0.

## Verifica la tua comprensione

Perché `npm start` non apre una pagina web? Questo server attende messaggi MCP
tramite stdio da un client.

## Riepilogo

Questa calcolatrice facoltativa espone strumenti aritmetici a un client locale tramite stdio.

## Prossimi passi

Continua con [il tuo primo client](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->