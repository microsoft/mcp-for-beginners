# Primer kalkulatorja v TypeScriptu

Ta lekcija sledi [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Kaj se boste naučili

Zaženite in preizkusite lokalni kalkulator, ki prek stdio ponuja aritmetična orodja.

## Predpogoji

Ta kalkulator uporablja modularni SDK 2.4.0 in sodobni stdio za posamezne zahteve. Zagonska
sporočila se izpisujejo v stderr; stdout je rezerviran za sporočila MCP JSON-RPC. Uporabite
Node.js 26.14.0 LTS.

Ta neobvezni primer spremlja [vaš prvi strežnik](../../01-first-server/README.md).
Lokalnemu odjemalcu MCP ponuja aritmetična orodja brez storitve umetne inteligence ali ključa API.
Stdio pomeni standardni vhod in izhod; strežnik prejema zahteve od
lokalnega odjemalca prek teh tokov.

Tukaj je implementacija kalkulatorja v [`src/index.ts`](../../../../../03-GettingStarted/samples/typescript/src/index.ts):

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

## Namestitev

V `03-GettingStarted/samples/typescript`, zaženite:

```bash
npm install
```

## Zagon

```bash
npm start
```

Strežnik čaka na sporočila MCP na standardnem vhodu; ni spletni strežnik.
Pritisnite Ctrl+C, da ga zaustavite. Združljiv gostitelj MCP ga mora zagnati kot podproces.

## Izdelava in preizkus

Izdelajte projekt, ne da bi zagnali dolgotrajno delujoč strežnik:

```bash
npm run build
```

Zaženite lokalni preizkus stdio, ki izdela primer, prikaže in pokliče vsa
orodja kalkulatorja ter preveri deljenje z ničlo:

```bash
npm test
```

Preizkus preveri odkrivanje, štiri aritmetične operacije in napako pri deljenju z ničlo.
Če manjkajo odvisnosti, zaženite korak namestitve v tem imeniku;
če izdelava ne uspe, preverite, ali je izbrana različica Node.js 26.14.0.

## Preverite svoje razumevanje

Zakaj `npm start` ne odpre spletne strani? Ta strežnik čaka na sporočila MCP
prek stdio odjemalca.

## Povzetek

Ta neobvezni kalkulator ponuja aritmetična orodja lokalnemu odjemalcu stdio.

## Kaj sledi

Nadaljujte z [svojim prvim odjemalcem](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->