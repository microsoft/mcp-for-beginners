# JavaScript-eksempel på en lommeregner

Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Denne lommeregner bruger modulært SDK 2.4.0 og moderne stdio for hver anmodning. Opstarts
meddelelser sendes til stderr; stdout er reserveret til MCP JSON-RPC-meddelelser. Brug
Node.js 26.14.0 LTS.

Dette valgfrie eksempel følger med [din første server](../../01-first-server/README.md).
Den stiller regneværktøjer til rådighed for en lokal MCP-klient uden en AI-tjeneste eller API-nøgle.

## Det lærer du

Kør og test en lokal lommeregner, der stiller regneværktøjer til rådighed via stdio.

## Forudsætninger

Gennemgå lektionen om den første server ovenfor, og brug Node.js 26.14.0 LTS.
Stdio står for standard input og output; serveren modtager anmodninger fra en
lokal klient via disse strømme.

Her er lommeregnerens implementering i [`index.js`](../../../../../03-GettingStarted/samples/javascript/index.js):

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

## Installation

Fra `03-GettingStarted/samples/javascript`køres:

```bash
npm install
```

## Kør

```bash
npm start
```

Serveren venter på MCP-meddelelser via standard input; det er ikke en webserver.
Tryk på Ctrl+C for at stoppe den. En kompatibel MCP-vært skal starte den som en underproces.

## Test

Kør den lokale stdio-røktest, som starter serveren, viser alle lommeregnerens værktøjer og kalder dem
samt kontrollerer division med nul:

```bash
npm test
```

Testen kontrollerer registrering, de fire regneoperationer og en fejl ved division med nul.
Hvis afhængigheder mangler, skal du køre installationstrinnet i denne mappe;
hvis serveren ikke starter, skal du kontrollere, at Node.js 26.14.0 er valgt.

## Kontrollér din forståelse

Hvorfor åbner `npm start` ikke en webside? Denne server venter på MCP-meddelelser
via stdio fra en klient.

## Opsummering

Lommeregneren stiller regneværktøjer til rådighed for en lokal stdio-klient.

## Næste trin

Fortsæt med [din første klient](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->