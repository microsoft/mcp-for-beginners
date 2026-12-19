# TypeScript-számológép-példa

Ez a lecke a következőre épül: [MCP-specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Amit megtanulsz

Futtass és tesztelj egy helyi számológépet, amely stdio-n keresztül tesz elérhetővé aritmetikai eszközöket.

## Előfeltételek

Ez a számológép a moduláris SDK 2.4.0-t és a modern, kérésenkénti stdio-t használja. Az indítási
üzenetek a stderr-re kerülnek; az stdout az MCP JSON-RPC-üzenetek számára van fenntartva. Használd a
Node.js 26.14.0 LTS-verzióját.

Ez az opcionális példa az [első szerveredről szóló leckédet](../../01-first-server/README.md).
kíséri. Aritmetikai eszközöket tesz elérhetővé egy helyi MCP-kliens számára, mesterséges intelligencia-szolgáltatás és API-kulcs nélkül.
A stdio a szabványos bemenetet és kimenetet jelenti; a szerver egy
helyi klienstől kap kéréseket ezeken az adatfolyamokon keresztül.

Íme a számológép megvalósítása a következő fájlban: [`src/index.ts`](../../../../../03-GettingStarted/samples/typescript/src/index.ts):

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

## Telepítés

A `03-GettingStarted/samples/typescript`könyvtárból futtasd:

```bash
npm install
```

## Futtatás

```bash
npm start
```

A szerver a szabványos bemeneten várja az MCP-üzeneteket; nem webszerver.
A leállításához nyomd meg a Ctrl+C billentyűkombinációt. Egy kompatibilis MCP-gazdagépnek alfolyamatként kell elindítania.

## Fordítás és tesztelés

Fordítsd le anélkül, hogy elindítanád a hosszan futó szervert:

```bash
npm run build
```

Futtasd a helyi, stdio-alapú füsttesztet, amely lefordítja a példát, felsorolja és meghívja az összes
számológépeszközt, és ellenőrzi a nullával való osztást:

```bash
npm test
```

A teszt ellenőrzi az eszközök felderítését, a négy aritmetikai műveletet és a nullával való osztáskor jelentkező
hibát. Ha hiányoznak a függőségek, futtasd a telepítési lépést ebben a könyvtárban;
ha a fordítás sikertelen, ellenőrizd, hogy a Node.js 26.14.0 van-e kiválasztva.

## Ellenőrizd, mit tanultál

Miért nem `npm start` nyit meg egy weboldalt? Ez a szerver MCP-üzenetekre vár
stdio-n keresztül, egy klienstől.

## Összefoglalás

Ez az opcionális számológép aritmetikai eszközöket tesz elérhetővé egy helyi, stdio-t használó kliens számára.

## Mi következik?

Folytasd ezzel: [az első kliensed](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->