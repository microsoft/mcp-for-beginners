# „JavaScript“ skaičiuotuvo pavyzdys

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Šis skaičiuotuvas naudoja modulinį SDK 2.4.0 ir šiuolaikinį stdio kiekvienai užklausai. Paleisties
pranešimai siunčiami į stderr; stdout skirtas tik MCP JSON-RPC pranešimams. Naudokite
Node.js 26.14.0 LTS.

Šis pasirenkamas pavyzdys papildo [pirmojo serverio pamoką](../../01-first-server/README.md).
Jis pateikia aritmetinius įrankius vietiniam MCP klientui, nenaudojant AI paslaugos ar API rakto.

## Ko išmoksite

Paleisti ir išbandyti vietinį skaičiuotuvą, kuris per stdio pateikia aritmetinius įrankius.

## Būtinosios sąlygos

Peržiūrėkite pirmojo serverio pamoką aukščiau ir naudokite Node.js 26.14.0 LTS.
Stdio reiškia standartinę įvestį ir išvestį; serveris gauna užklausas iš
vietinio kliento per šiuos srautus.

Štai skaičiuotuvo realizacija faile [`index.js`](../../../../../03-GettingStarted/samples/javascript/index.js):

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

## Diegimas

Iš `03-GettingStarted/samples/javascript`, vykdykite:

```bash
npm install
```

## Paleidimas

```bash
npm start
```

Serveris laukia MCP pranešimų standartinėje įvestyje; tai nėra žiniatinklio serveris.
Paspauskite Ctrl+C, kad jį sustabdytumėte. Suderinama MCP prieglobos programa turi paleisti jį kaip antrinį procesą.

## Testavimas

Paleiskite vietinį stdio dūmų testą, kuris paleidžia serverį, išvardija ir iškviečia kiekvieną
skaičiuotuvo įrankį ir patikrina dalybą iš nulio:

```bash
npm test
```

Testas patikrina įrankių aptikimą, keturias aritmetines operacijas ir dalybos iš nulio
klaidą. Jei trūksta priklausomybių, šiame kataloge atlikite diegimo veiksmą;
jei serveris nepasileidžia, patikrinkite, ar pasirinkta Node.js 26.14.0.

## Pasitikrinkite, ar supratote

Kodėl `npm start` neatidaro tinklalapio? Šis serveris laukia MCP pranešimų
iš kliento per stdio.

## Santrauka

Skaičiuotuvas pateikia aritmetinius įrankius vietiniam stdio klientui.

## Kas toliau

Tęskite [su pirmuoju klientu](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->