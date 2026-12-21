# Primjer kalkulatora u JavaScriptu

Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ovaj kalkulator koristi modularni SDK 2.4.0 i suvremeni stdio za svaki zahtjev. Poruke pri pokretanju
šalju se na stderr; stdout je rezerviran za MCP poruke JSON-RPC-a. Upotrijebite
Node.js 26.14.0 LTS.

Ovaj neobavezni primjer prati lekciju [o vašem prvom poslužitelju](../../01-first-server/README.md).
Izlaže aritmetičke alate lokalnom MCP klijentu bez AI usluge ili API ključa.

## Što ćete naučiti

Pokrenuti i testirati lokalni kalkulator koji preko stdio sučelja izlaže aritmetičke alate.

## Preduvjeti

Pregledajte gornju lekciju o prvom poslužitelju i upotrijebite Node.js 26.14.0 LTS.
Stdio znači standardni ulaz i izlaz; poslužitelj prima zahtjeve od
lokalnog klijenta putem tih tokova.

Ovdje je implementacija kalkulatora u [`index.js`](../../../../../03-GettingStarted/samples/javascript/index.js):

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

## Instalacija

U `03-GettingStarted/samples/javascript`, pokrenite:

```bash
npm install
```

## Pokretanje

```bash
npm start
```

Poslužitelj čeka MCP poruke na standardnom ulazu; nije web-poslužitelj.
Pritisnite Ctrl+C da biste ga zaustavili. Kompatibilan MCP host mora ga pokrenuti kao podproces.

## Testiranje

Pokrenite lokalni test rada preko stdio sučelja, koji pokreće poslužitelj, navodi i poziva svaki
alat kalkulatora te provjerava dijeljenje s nulom:

```bash
npm test
```

Test provjerava otkrivanje alata, četiri aritmetičke operacije i pogrešku pri dijeljenju s nulom.
Ako nedostaju ovisnosti, u ovom direktoriju pokrenite korak instalacije;
ako se poslužitelj ne pokreće, provjerite je li odabran Node.js 26.14.0.

## Provjerite svoje razumijevanje

Zašto `npm start` ne otvara web-stranicu? Ovaj poslužitelj čeka MCP poruke
koje klijent šalje putem stdio sučelja.

## Sažetak

Kalkulator izlaže aritmetičke alate lokalnom klijentu preko stdio sučelja.

## Što slijedi

Nastavite s lekcijom [o vašem prvom klijentu](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->