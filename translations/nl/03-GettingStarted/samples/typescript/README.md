# TypeScript-calculatorvoorbeeld

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Wat je leert

Voer een lokale calculator uit en test deze. De calculator biedt rekenkundige tools aan via stdio.

## Vereisten

Deze calculator gebruikt de modulaire SDK 2.4.0 en moderne stdio per verzoek. Opstart
berichten worden naar stderr geschreven; stdout is gereserveerd voor MCP JSON-RPC-berichten. Gebruik
Node.js 26.14.0 LTS.

Dit optionele voorbeeld hoort bij [je eerste server](../../01-first-server/README.md).
De calculator biedt rekenkundige tools aan een lokale MCP-client zonder AI-service of API-sleutel.
Stdio staat voor standaardinvoer en -uitvoer; de server ontvangt verzoeken van een
lokale client via deze streams.

Hier volgt de implementatie van de calculator in [`src/index.ts`](../../../../../03-GettingStarted/samples/typescript/src/index.ts):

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

## Installeren

Voer vanuit `03-GettingStarted/samples/typescript`, het volgende uit:

```bash
npm install
```

## Uitvoeren

```bash
npm start
```

De server wacht op MCP-berichten via standaardinvoer; het is geen webserver.
Druk op Ctrl+C om de server te stoppen. Een compatibele MCP-host moet deze als subprocess starten.

## Bouwen en testen

Bouw zonder een langlopende server te starten:

```bash
npm run build
```

Voer de lokale stdio-smoketest uit. Deze bouwt het voorbeeld, somt alle
rekenmachinetools op en roept ze allemaal aan, en controleert op deling door nul:

```bash
npm test
```

De test controleert de ontdekking, de vier rekenkundige bewerkingen en een fout bij deling door nul.
Als afhankelijkheden ontbreken, voer dan in deze map de installatiestap uit;
als de build mislukt, controleer dan of Node.js 26.14.0 is geselecteerd.

## Controleer je begrip

Waarom opent `npm start` geen webpagina? Deze server wacht op MCP-berichten
via stdio van een client.

## Samenvatting

Deze optionele calculator biedt rekenkundige tools aan een lokale stdio-client.

## Wat nu?

Ga verder met [je eerste client](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->