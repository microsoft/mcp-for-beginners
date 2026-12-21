# JavaScript-kalkulátorpélda

Ez a lecke a következőre készült: [MCP-specifikáció 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ez a kalkulátor a moduláris SDK 2.4.0-s verzióját és modern, kérésenkénti stdio-t használ. Az indítási
üzenetek az stderr-re kerülnek; az stdout az MCP JSON-RPC-üzenetek számára van fenntartva. Használd a
Node.js 26.14.0 LTS-t.

Ez az opcionális példa kiegészíti [az első szerveredről szóló leckét](../../01-first-server/README.md).
Aritmetikai eszközöket tesz elérhetővé egy helyi MCP-kliens számára, AI-szolgáltatás vagy API-kulcs nélkül.

## Mit fogsz megtanulni

Futtass és tesztelj egy helyi kalkulátort, amely stdio-n keresztül tesz elérhetővé aritmetikai eszközöket.

## Előfeltételek

Tekintsd át a fenti, első szerverről szóló leckét, és használd a Node.js 26.14.0 LTS-t.
A stdio a standard bemenetet és kimenetet jelenti; a szerver egy
helyi klienstől kap kéréseket ezeken az adatfolyamokon keresztül.

A kalkulátor megvalósítása itt található [`index.js`](../../../../../03-GettingStarted/samples/javascript/index.js):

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

## Telepítés

A következő parancsot a `03-GettingStarted/samples/javascript`könyvtárból futtasd:

```bash
npm install
```

## Futtatás

```bash
npm start
```

A szerver MCP-üzenetekre vár a standard bemeneten; nem webkiszolgáló.
A leállításához nyomd meg a Ctrl+C billentyűkombinációt. Egy kompatibilis MCP-gazdagépnek alfolyamatként kell elindítania.

## Tesztelés

Futtasd a helyi stdio-ellenőrző tesztet, amely elindítja a szervert, felsorolja és meghívja az összes
kalkulátortoolt, és ellenőrzi a nullával való osztást:

```bash
npm test
```

A teszt ellenőrzi az eszközök felderítését, a négy aritmetikai műveletet és a nullával való osztás
hibáját. Ha hiányoznak a függőségek, futtasd a telepítési lépést ebben a könyvtárban;
ha a szerver nem indul el, ellenőrizd, hogy a Node.js 26.14.0 van-e kiválasztva.

## Ellenőrizd a tudásod

Miért nem `npm start` nyit meg egy weboldalt? Ez a szerver MCP-üzenetekre vár
stdio-n keresztül egy klienstől.

## Összefoglalás

A kalkulátor aritmetikai eszközöket tesz elérhetővé egy helyi stdio-kliens számára.

## Mi következik

Folytasd ezzel: [az első klienseddel](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->