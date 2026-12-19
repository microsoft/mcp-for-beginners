# Sampuli ya kikokotoo cha JavaScript

Somo hili linazingatia [Vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kikokotoo hiki kinatumia SDK ya moduli 2.4.0 na stdio ya kisasa kwa kila ombi. Ujumbe wa
kuanzisha hupelekwa stderr; stdout imehifadhiwa kwa ajili ya ujumbe wa MCP JSON-RPC. Tumia
Node.js 26.14.0 LTS.

Sampuli hii ya hiari inaambatana na [seva yako ya kwanza](../../01-first-server/README.md).
Hutoa zana za hesabu kwa mteja wa ndani wa MCP bila huduma ya AI au ufunguo wa API.

## Utakayojifunza

Endesha na ujaribu kikokotoo cha ndani kinachotoa zana za hesabu kupitia stdio.

## Mahitaji ya awali

Pitia somo la seva ya kwanza hapo juu na utumie Node.js 26.14.0 LTS.
Stdio humaanisha ingizo na towe sanifu; seva hupokea maombi kutoka kwa
mteja wa ndani kupitia mitiririko hiyo.

Huu hapa utekelezaji wa kikokotoo katika [`index.js`](../../../../../03-GettingStarted/samples/javascript/index.js):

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

## Sakinisha

Kutoka `03-GettingStarted/samples/javascript`, endesha:

```bash
npm install
```

## Endesha

```bash
npm start
```

Seva husubiri ujumbe wa MCP kwenye ingizo sanifu; si seva ya wavuti.
Bonyeza Ctrl+C ili kuisimamisha. Mpangishi wa MCP unaooana lazima uizindue kama mchakato mdogo.

## Jaribu

Endesha jaribio la ndani la stdio, ambalo huanzisha seva, kuorodhesha na kuita kila
zana ya kikokotoo, na kukagua ugawaji kwa sifuri:

```bash
npm test
```

Jaribio hukagua ugunduzi, shughuli nne za hesabu, na hitilafu ya kugawanya kwa sifuri.
Ikiwa vitegemezi havipo, endesha hatua ya usakinishaji katika saraka hii;
ikiwa seva haitaanza, hakikisha Node.js 26.14.0 imechaguliwa.

## Hakiki uelewa wako

Kwa nini `npm start` haifungui ukurasa wa wavuti? Seva hii husubiri ujumbe wa MCP
kupitia stdio kutoka kwa mteja.

## Muhtasari

Kikokotoo hutoa zana za hesabu kwa mteja wa ndani wa stdio.

## Hatua inayofuata

Endelea na [mteja wako wa kwanza](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->