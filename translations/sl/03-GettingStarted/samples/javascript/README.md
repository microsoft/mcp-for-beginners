# Primer kalkulatorja v JavaScriptu

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ta kalkulator uporablja modularni SDK 2.4.0 in sodobni stdio za vsako zahtevo. Ob zagonu
se sporočila pošiljajo v stderr; stdout je rezerviran za sporočila MCP JSON-RPC. Uporabite
Node.js 26.14.0 LTS.

Ta neobvezni primer dopolnjuje lekcijo [vaš prvi strežnik](../../01-first-server/README.md).
Lokalnemu odjemalcu MCP omogoča uporabo aritmetičnih orodij brez storitve AI ali ključa API.

## Kaj se boste naučili

Zagnati in preizkusiti lokalni kalkulator, ki prek stdio ponuja aritmetična orodja.

## Predpogoji

Oglejte si zgornjo lekcijo o prvem strežniku in uporabite Node.js 26.14.0 LTS.
Stdio pomeni standardni vhod in izhod; strežnik prejema zahteve od
lokalnega odjemalca prek teh tokov.

Tukaj je izvedba kalkulatorja v [`index.js`](../../../../../03-GettingStarted/samples/javascript/index.js):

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

## Namestitev

V imeniku `03-GettingStarted/samples/javascript`, zaženite:

```bash
npm install
```

## Zagon

```bash
npm start
```

Strežnik čaka na sporočila MCP na standardnem vhodu; ne gre za spletni strežnik.
Pritisnite Ctrl+C, da ga ustavite. Združljiv gostitelj MCP ga mora zagnati kot podproces.

## Preizkus

Zaženite lokalni osnovni preizkus prek stdio, ki zažene strežnik, prikaže in pokliče vsa
kalkulatorska orodja ter preveri deljenje z nič:

```bash
npm test
```

Preizkus preveri odkrivanje, štiri aritmetične operacije in napako pri deljenju z nič.
Če manjkajo odvisnosti, v tem imeniku izvedite korak namestitve;
če se strežnik ne zažene, preverite, ali je izbrana različica Node.js 26.14.0.

## Preverite svoje razumevanje

Zakaj `npm start` ne odpre spletne strani? Ta strežnik čaka na sporočila MCP
prek stdio odjemalca.

## Povzetek

Kalkulator lokalnemu odjemalcu stdio ponuja aritmetična orodja.

## Kaj sledi

Nadaljujte z lekcijo [vaš prvi odjemalec](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->