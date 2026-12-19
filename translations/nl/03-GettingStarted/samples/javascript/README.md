# Voorbeeld van een JavaScript-calculator

Deze les is gericht op de [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Deze calculator gebruikt de modulaire SDK 2.4.0 en moderne stdio per verzoek. Opstart
berichten gaan naar stderr; stdout is gereserveerd voor MCP JSON-RPC-berichten. Gebruik
Node.js 26.14.0 LTS.

Dit optionele voorbeeld hoort bij [je eerste server](../../01-first-server/README.md).
De server biedt rekentools aan een lokale MCP-client, zonder AI-service of API-sleutel.

## Wat je leert

Een lokale calculator uitvoeren en testen die via stdio rekentools aanbiedt.

## Vereisten

Bekijk de bovenstaande les over de eerste server en gebruik Node.js 26.14.0 LTS.
Stdio staat voor standaardinvoer en -uitvoer; de server ontvangt verzoeken van een
lokale client via deze streams.

Hier is de implementatie van de calculator in [`index.js`](../../../../../03-GettingStarted/samples/javascript/index.js):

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

## Installeren

Voer vanuit `03-GettingStarted/samples/javascript`, het volgende uit:

```bash
npm install
```

## Uitvoeren

```bash
npm start
```

De server wacht op MCP-berichten via standaardinvoer; het is geen webserver.
Druk op Ctrl+C om de server te stoppen. Een compatibele MCP-host moet deze als subprocess starten.

## Testen

Voer de lokale stdio-smoketest uit. Deze start de server, somt alle rekentools op en roept ze aan,
en controleert op delen door nul:

```bash
npm test
```

De test controleert de ontdekking, de vier rekenkundige bewerkingen en een foutmelding bij delen door nul.
Als afhankelijkheden ontbreken, voer dan de installatiestap in deze map uit;
als de server niet start, controleer dan of Node.js 26.14.0 is geselecteerd.

## Controleer je begrip

Waarom opent `npm start` geen webpagina? Deze server wacht op MCP-berichten
via stdio van een client.

## Samenvatting

De calculator biedt rekentools aan een lokale stdio-client.

## Volgende stap

Ga verder met [je eerste client](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->