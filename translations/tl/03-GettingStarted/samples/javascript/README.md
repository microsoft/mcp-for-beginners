# Halimbawa ng JavaScript calculator

Tinutukoy ng araling ito ang [espesipikasyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gumagamit ang calculator na ito ng modular SDK 2.4.0 at makabagong stdio para sa bawat kahilingan. Ang mga startup
mensahe ay ipinapadala sa stderr; nakalaan ang stdout para sa mga mensaheng MCP JSON-RPC. Gamitin ang
Node.js 26.14.0 LTS.

Kasama sa opsyonal na halimbawang ito ang [iyong unang server](../../01-first-server/README.md).
Nagbibigay ito ng mga arithmetic tool sa isang lokal na MCP client nang walang AI service o API key.

## Mga matututunan mo

Magpatakbo at sumubok ng lokal na calculator na nagbibigay ng mga arithmetic tool sa pamamagitan ng stdio.

## Mga kinakailangan

Balikan ang aralin tungkol sa unang server sa itaas at gamitin ang Node.js 26.14.0 LTS.
Ang ibig sabihin ng stdio ay standard input at output; tumatanggap ang server ng mga kahilingan mula sa isang
lokal na client sa pamamagitan ng mga stream na ito.

Narito ang implementasyon ng calculator sa [`index.js`](../../../../../03-GettingStarted/samples/javascript/index.js):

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

## I-install

Mula sa `03-GettingStarted/samples/javascript`, patakbuhin:

```bash
npm install
```

## Patakbuhin

```bash
npm start
```

Naghihintay ang server ng mga MCP message sa standard input; hindi ito web server.
Pindutin ang Ctrl+C para ihinto ito. Kailangang ilunsad ito ng isang katugmang MCP host bilang subprocess.

## Subukan

Patakbuhin ang lokal na smoke test sa stdio. Sinisimulan nito ang server, inililista at tinatawag ang bawat
tool ng calculator, at sinusuri ang paghahati sa sero:

```bash
npm test
```

Sinusuri ng test ang pagtuklas ng mga tool, ang apat na arithmetic operation, at ang error sa paghahati sa sero.
Kung nawawala ang mga dependency, patakbuhin ang hakbang sa pag-install sa direktoryong ito;
kung hindi magsimula ang server, tiyaking napili ang Node.js 26.14.0.

## Suriin ang iyong pagkaunawa

Bakit hindi `npm start` nagbubukas ng web page? Naghihintay ang server na ito ng mga MCP message
sa pamamagitan ng stdio mula sa isang client.

## Buod

Nagbibigay ang calculator ng mga arithmetic tool sa isang lokal na stdio client.

## Ano ang susunod

Magpatuloy sa [iyong unang client](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->