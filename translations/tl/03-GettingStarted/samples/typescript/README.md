# Halimbawa ng calculator sa TypeScript

Tumutugma ang araling ito sa [espesipikasyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Ang matututuhan mo

Patakbuhin at subukan ang isang lokal na calculator na nagbibigay ng mga arithmetic tool sa pamamagitan ng stdio.

## Mga paunang kailangan

Gumagamit ang calculator na ito ng modular SDK 2.4.0 at modernong stdio para sa bawat kahilingan. Ang mga mensahe sa pagsisimula
ay ipinapadala sa stderr; nakalaan ang stdout para sa mga mensahe ng MCP JSON-RPC. Gamitin ang
Node.js 26.14.0 LTS.

Kasama ang opsyonal na halimbawang ito sa [iyong unang server](../../01-first-server/README.md).
Nagbibigay ito ng mga arithmetic tool sa isang lokal na MCP client nang hindi nangangailangan ng AI service o API key.
Ang ibig sabihin ng stdio ay standard input at output; tumatanggap ang server ng mga kahilingan mula sa isang
lokal na client sa pamamagitan ng mga stream na iyon.

Narito ang implementasyon ng calculator sa [`src/index.ts`](../../../../../03-GettingStarted/samples/typescript/src/index.ts):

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

## Mag-install

Mula sa `03-GettingStarted/samples/typescript`, patakbuhin:

```bash
npm install
```

## Patakbuhin

```bash
npm start
```

Naghihintay ang server ng mga MCP message sa standard input; hindi ito web server.
Pindutin ang Ctrl+C para ihinto ito. Kailangang ilunsad ito ng isang katugmang MCP host bilang subprocess.

## Buuin at subukan

Buuin ito nang hindi nagpapatakbo ng server nang matagal:

```bash
npm run build
```

Patakbuhin ang lokal na stdio smoke test, na bumubuo sa sample, naglilista at tumatawag sa bawat
tool ng calculator, at sumusuri sa paghahati sa sero:

```bash
npm test
```

Sinusuri ng test ang pagtuklas, ang apat na arithmetic operation, at isang error sa paghahati sa sero.
Kung nawawala ang mga dependency, patakbuhin ang hakbang sa pag-install sa direktoryong ito;
kung mabigo ang build, tiyaking napili ang Node.js 26.14.0.

## Suriin ang iyong pagkaunawa

Bakit hindi `npm start` nagbubukas ng web page? Naghihintay ang server na ito ng mga MCP message
sa pamamagitan ng stdio mula sa isang client.

## Buod

Nagbibigay ang opsyonal na calculator na ito ng mga arithmetic tool sa isang lokal na stdio client.

## Ano ang susunod

Magpatuloy sa [iyong unang client](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->