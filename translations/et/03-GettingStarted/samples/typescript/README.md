# TypeScripti kalkulaatori näidis

See õppetund järgib [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Mida õpid

Käivita ja testi kohalikku kalkulaatorit, mis pakub stdio kaudu aritmeetikatehteid.

## Eeldused

See kalkulaator kasutab modulaarset SDK versiooni 2.4.0 ja tänapäevast päringupõhist stdio-ühendust. Käivituse
teated suunatakse stderr-i; stdout on reserveeritud MCP JSON-RPC sõnumitele. Kasuta
Node.js 26.14.0 LTS-i.

See valikuline näidis täiendab teemat [sinu esimene server](../../01-first-server/README.md).
See pakub aritmeetikatehteid kohalikule MCP-kliendile, ilma et oleks vaja tehisintellekti teenust või API-võtit.
Stdio tähendab standardset sisendit ja väljundit; server võtab päringuid vastu
kohalikult kliendilt nende voogude kaudu.

Siin on kalkulaatori teostus failis [`src/index.ts`](../../../../../03-GettingStarted/samples/typescript/src/index.ts):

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

## Paigaldamine

Kataloogis `03-GettingStarted/samples/typescript`, käivita:

```bash
npm install
```

## Käivitamine

```bash
npm start
```

Server ootab standardse sisendi kaudu MCP-sõnumeid; see pole veebiserver.
Peata see klahvikombinatsiooniga Ctrl+C. Ühilduv MCP-host peab käivitama selle alamprotsessina.

## Järk ja testimine

Järgu loomiseks ilma pikaajalist serverit käivitamata käivita:

```bash
npm run build
```

Käivita kohalik stdio suitsutest, mis loob näidise järgu, loetleb ja kutsub välja kõik
kalkulaatori tööriistad ning kontrollib nulliga jagamist:

```bash
npm test
```

Test kontrollib tööriistade leidmist, nelja aritmeetikatehet ja nulliga jagamise
viga. Kui sõltuvused puuduvad, käivita selles kataloogis paigaldustoiming;
kui järgu loomine ebaõnnestub, kontrolli, kas valitud on Node.js 26.14.0.

## Kontrolli arusaamist

Miks `npm start` veebilehte ei ava? See server ootab MCP-sõnumeid
stdio kaudu kliendilt.

## Kokkuvõte

See valikuline kalkulaator pakub aritmeetikatehteid kohalikule stdio-kliendile.

## Mis järgmiseks

Jätka teemaga [sinu esimene klient](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->