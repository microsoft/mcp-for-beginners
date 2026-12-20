# Exempel på JavaScript-kalkylator

Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Den här kalkylatorn använder modular SDK 2.4.0 och modern stdio per begäran. Startmeddelanden
skickas till stderr; stdout är reserverad för MCP JSON-RPC-meddelanden. Använd
Node.js 26.14.0 LTS.

Det här valfria exemplet kompletterar [din första server](../../01-first-server/README.md).
Den tillhandahåller aritmetiska verktyg för en lokal MCP-klient utan någon AI-tjänst eller API-nyckel.

## Det här får du lära dig

Kör och testa en lokal kalkylator som tillhandahåller aritmetiska verktyg via stdio.

## Förkunskaper

Gå igenom lektionen om den första servern ovan och använd Node.js 26.14.0 LTS.
Stdio står för standardinmatning och standardutmatning; servern tar emot begäranden från en
lokal klient via dessa strömmar.

Här är kalkylatorns implementation i [`index.js`](../../../../../03-GettingStarted/samples/javascript/index.js):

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

## Installera

Från `03-GettingStarted/samples/javascript`, kör du:

```bash
npm install
```

## Kör

```bash
npm start
```

Servern väntar på MCP-meddelanden via standardinmatningen; det är inte en webbserver.
Tryck på Ctrl+C för att stoppa den. En kompatibel MCP-värd måste starta den som en underprocess.

## Testa

Kör det lokala stdio-röktestet, som startar servern, listar och anropar alla
kalkylatorns verktyg och kontrollerar division med noll:

```bash
npm test
```

Testet kontrollerar identifiering, de fyra aritmetiska operationerna och ett fel vid division med noll.
Om beroenden saknas kör du installationssteget i den här katalogen;
om servern inte startar kontrollerar du att Node.js 26.14.0 är valt.

## Kontrollera dina kunskaper

Varför öppnar inte `npm start` en webbsida? Den här servern väntar på MCP-meddelanden
via stdio från en klient.

## Sammanfattning

Kalkylatorn tillhandahåller aritmetiska verktyg för en lokal stdio-klient.

## Nästa steg

Fortsätt med [din första klient](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->