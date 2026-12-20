# Primjer kalkulatora u TypeScriptu

Ova je lekcija usklađena sa [specifikacijom MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Što ćete naučiti

Pokrenite i testirajte lokalni kalkulator koji putem stdio izlaže aritmetičke alate.

## Preduvjeti

Ovaj kalkulator koristi modularni SDK 2.4.0 i suvremeni stdio po zahtjevu. Poruke pri pokretanju
šalju se na stderr; stdout je rezerviran za MCP JSON-RPC poruke. Koristite
Node.js 26.14.0 LTS.

Ovaj neobavezni primjer prati [vaš prvi poslužitelj](../../01-first-server/README.md).
Izlaže aritmetičke alate lokalnom MCP klijentu bez AI usluge ili API ključa.
Stdio znači standardni ulaz i izlaz; poslužitelj prima zahtjeve od
lokalnog klijenta putem tih tokova.

Evo implementacije kalkulatora u [`src/index.ts`](../../../../../03-GettingStarted/samples/typescript/src/index.ts):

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

## Instalacija

Iz `03-GettingStarted/samples/typescript`, pokrenite:

```bash
npm install
```

## Pokretanje

```bash
npm start
```

Poslužitelj čeka MCP poruke na standardnom ulazu; nije web-poslužitelj.
Pritisnite Ctrl+C da biste ga zaustavili. Kompatibilno MCP okruženje mora ga pokrenuti kao podproces.

## Izgradnja i testiranje

Izgradite bez pokretanja dugotrajnog poslužitelja:

```bash
npm run build
```

Pokrenite lokalni stdio test dima, koji izgrađuje primjer, navodi i poziva svaki
alat kalkulatora te provjerava dijeljenje s nulom:

```bash
npm test
```

Test provjerava otkrivanje, četiri aritmetičke operacije i pogrešku dijeljenja s nulom.
Ako nedostaju ovisnosti, pokrenite korak instalacije u ovom direktoriju;
ako izgradnja ne uspije, provjerite je li odabran Node.js 26.14.0.

## Provjerite svoje razumijevanje

Zašto `npm start` ne otvara web-stranicu? Ovaj poslužitelj čeka MCP poruke
putem stdio od klijenta.

## Sažetak

Ovaj neobavezni kalkulator izlaže aritmetičke alate lokalnom stdio klijentu.

## Što slijedi

Nastavite sa [svojim prvim klijentom](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->