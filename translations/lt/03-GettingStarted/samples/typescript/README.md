# TypeScript skaičiuotuvo pavyzdys

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Ko išmoksite

Paleisti ir išbandyti vietinį skaičiuotuvą, kuris per stdio pateikia aritmetikos įrankius.

## Būtinosios sąlygos

Šis skaičiuotuvas naudoja modulinį SDK 2.4.0 ir šiuolaikinį stdio, skirtą kiekvienai užklausai. Paleidimo
pranešimai siunčiami į stderr; stdout paliktas MCP JSON-RPC pranešimams. Naudokite
Node.js 26.14.0 LTS.

Šis pasirenkamas pavyzdys papildo pamoką [Jūsų pirmasis serveris](../../01-first-server/README.md).
Jis pateikia aritmetikos įrankius vietiniam MCP klientui ir jam nereikia nei AI paslaugos, nei API rakto.
Stdio reiškia standartinę įvestį ir išvestį; serveris gauna užklausas iš
vietinio kliento per šiuos srautus.

Štai skaičiuotuvo realizacija, pateikta faile [`src/index.ts`](../../../../../03-GettingStarted/samples/typescript/src/index.ts):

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

## Įdiegimas

Iš `03-GettingStarted/samples/typescript`vykdykite:

```bash
npm install
```

## Paleidimas

```bash
npm start
```

Serveris laukia MCP pranešimų standartinėje įvestyje; tai nėra žiniatinklio serveris.
Paspauskite Ctrl+C, kad jį sustabdytumėte. Suderinamas MCP pagrindinis procesas turi jį paleisti kaip antrinį procesą.

## Kompiliavimas ir testavimas

Sukompiliuokite nepaleisdami ilgai veikiančio serverio:

```bash
npm run build
```

Paleiskite vietinį stdio dūmų testą: jis sukompiliuoja pavyzdį, išvardija ir iškviečia kiekvieną
skaičiuotuvo įrankį ir patikrina dalybą iš nulio:

```bash
npm test
```

Testas patikrina įrankių aptikimą, keturias aritmetines operacijas ir dalybos iš nulio
klaidą. Jei trūksta priklausomybių, šiame kataloge atlikite diegimo veiksmą;
jei kompiliavimas nepavyksta, patikrinkite, ar pasirinkta Node.js 26.14.0 versija.

## Pasitikrinkite, ką išmokote

Kodėl `npm start` neatidaro tinklalapio? Šis serveris laukia MCP pranešimų
iš kliento per stdio.

## Santrauka

Šis pasirenkamas skaičiuotuvas vietiniam stdio klientui pateikia aritmetikos įrankius.

## Kas toliau

Tęskite pamoką [Jūsų pirmasis klientas](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->