# JavaScripti kalkulaatori näidis

See õppetund vastab [MCP spetsifikatsioonile 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

See kalkulaator kasutab modulaarset SDK-d 2.4.0 ja kaasaegset päringupõhist stdio-käsitlust. Käivitusteated
saadetakse stderrisse; stdout on reserveeritud MCP JSON-RPC-sõnumitele. Kasuta
Node.js 26.14.0 LTS-i.

See valikuline näide käib kaasas [esimese serveri õppetunniga](../../01-first-server/README.md).
See pakub kohalikule MCP-kliendile aritmeetilisi tööriistu ilma tehisintellekti teenuse või API-võtmeta.

## Mida õpid

Käivita ja testi kohalikku kalkulaatorit, mis pakub aritmeetilisi tööriistu stdio kaudu.

## Eeldused

Vaata üle ülaltoodud esimese serveri õppetund ja kasuta Node.js 26.14.0 LTS-i.
Stdio tähendab standardset sisendit ja väljundit; server saab päringuid
kohalikult kliendilt nende voogude kaudu.

Siin on kalkulaatori teostus failis [`index.js`](../../../../../03-GettingStarted/samples/javascript/index.js):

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

## Installimine

Käivita järgmine käsk kataloogis `03-GettingStarted/samples/javascript`:

```bash
npm install
```

## Käivitamine

```bash
npm start
```

Server ootab MCP-sõnumeid standardsisendist; see pole veebiserver.
Peatamiseks vajuta Ctrl+C. Ühilduv MCP-host peab käivitama selle alamprotsessina.

## Testimine

Käivita kohalik stdio suitsutest, mis käivitab serveri, loetleb ja kutsub välja kõik
kalkulaatori tööriistad ning kontrollib nulliga jagamist:

```bash
npm test
```

Test kontrollib tööriistade leidmist, nelja aritmeetilist tehet ja nulliga jagamise
viga. Kui sõltuvused puuduvad, käivita selles kataloogis installimise samm;
kui server ei käivitu, kontrolli, kas valitud on Node.js 26.14.0.

## Kontrolli, kas said aru

Miks `npm start` ei ava veebilehte? See server ootab MCP-sõnumeid
kliendilt stdio kaudu.

## Kokkuvõte

Kalkulaator pakub aritmeetilisi tööriistu kohalikule stdio-kliendile.

## Edasi

Jätka [esimese kliendiga](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->