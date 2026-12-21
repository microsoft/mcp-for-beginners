# TypeScript-exempel på kalkylator

Den här lektionen följer [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Det här får du lära dig

Kör och testa en lokal kalkylator som tillhandahåller aritmetikverktyg via stdio.

## Förkunskaper

Den här kalkylatorn använder modulärt SDK 2.4.0 och modern stdio per begäran. Startmeddelanden
skickas till stderr; stdout är reserverat för MCP JSON-RPC-meddelanden. Använd
Node.js 26.14.0 LTS.

Det här valfria exemplet kompletterar [din första server](../../01-first-server/README.md).
Den tillhandahåller aritmetikverktyg till en lokal MCP-klient utan en AI-tjänst eller API-nyckel.
Stdio står för standardinmatning och standardutmatning; servern tar emot begäranden från en
lokal klient via dessa strömmar.

Här är kalkylatorns implementation i [`src/index.ts`](../../../../../03-GettingStarted/samples/typescript/src/index.ts):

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

## Installera

Från `03-GettingStarted/samples/typescript`, kör:

```bash
npm install
```

## Kör

```bash
npm start
```

Servern väntar på MCP-meddelanden via standardinmatningen; den är inte en webbserver.
Tryck på Ctrl+C för att stoppa den. En kompatibel MCP-värd måste starta den som en underprocess.

## Bygg och testa

Bygg utan att starta en långvarigt körande server:

```bash
npm run build
```

Kör det lokala röktestet för stdio, som bygger exemplet, listar och anropar varje
kalkylatorverktyg och kontrollerar division med noll:

```bash
npm test
```

Testet kontrollerar upptäckt, de fyra aritmetikoperationerna och ett fel vid division med noll.
Om beroenden saknas kör du installationssteget i den här katalogen;
om bygget misslyckas kontrollerar du att Node.js 26.14.0 är valt.

## Kontrollera att du förstått

Varför öppnar inte `npm start` en webbsida? Den här servern väntar på MCP-meddelanden
via stdio från en klient.

## Sammanfattning

Den här valfria kalkylatorn tillhandahåller aritmetikverktyg till en lokal stdio-klient.

## Nästa steg

Fortsätt med [din första klient](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->