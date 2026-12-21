# Exemplu de calculator TypeScript

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Ce veți învăța

Rulați și testați un calculator local care pune la dispoziție instrumente aritmetice prin stdio.

## Cerințe preliminare

Acest calculator folosește SDK-ul modular 2.4.0 și stdio modern per solicitare. Mesajele de pornire
sunt trimise către stderr; stdout este rezervat mesajelor MCP JSON-RPC. Folosiți
Node.js 26.14.0 LTS.

Acest exemplu opțional însoțește [primul server](../../01-first-server/README.md).
Pune la dispoziție instrumente aritmetice unui client MCP local, fără un serviciu AI sau o cheie API.
Stdio înseamnă intrare și ieșire standard; serverul primește solicitări de la un client
local prin aceste fluxuri.

Iată implementarea calculatorului în [`src/index.ts`](../../../../../03-GettingStarted/samples/typescript/src/index.ts):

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

## Instalare

Din `03-GettingStarted/samples/typescript`, executați:

```bash
npm install
```

## Rulare

```bash
npm start
```

Serverul așteaptă mesaje MCP la intrarea standard; nu este un server web.
Apăsați Ctrl+C pentru a-l opri. O gazdă MCP compatibilă trebuie să-l pornească drept subproces.

## Compilare și testare

Compilați fără a porni un server cu execuție de lungă durată:

```bash
npm run build
```

Rulați testul local de funcționare prin stdio, care compilează exemplul, enumeră și apelează fiecare
instrument al calculatorului și verifică împărțirea la zero:

```bash
npm test
```

Testul verifică descoperirea, cele patru operații aritmetice și o eroare de împărțire la zero.
Dacă lipsesc dependențe, rulați pasul de instalare din acest director;
dacă compilarea eșuează, verificați dacă este selectată versiunea Node.js 26.14.0.

## Verificați-vă înțelegerea

De ce nu `npm start` deschide o pagină web? Acest server așteaptă mesaje MCP
prin stdio, de la un client.

## Rezumat

Acest calculator opțional pune la dispoziție instrumente aritmetice unui client local prin stdio.

## Ce urmează

Continuați cu [primul client](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->