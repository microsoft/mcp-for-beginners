# TypeScript-eksempel på en lommeregner

Denne lektion følger [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Det lærer du

Kør og test en lokal lommeregner, der stiller aritmetiske værktøjer til rådighed via stdio.

## Forudsætninger

Denne lommeregner bruger modulært SDK 2.4.0 og moderne stdio pr. anmodning. Opstarts-
meddelelser sendes til stderr; stdout er forbeholdt MCP JSON-RPC-meddelelser. Brug
Node.js 26.14.0 LTS.

Dette valgfrie eksempel følger med [din første server](../../01-first-server/README.md).
Den stiller aritmetiske værktøjer til rådighed for en lokal MCP-klient uden en AI-tjeneste eller API-nøgle.
Stdio betyder standard input og output; serveren modtager anmodninger fra en
lokal klient gennem disse strømme.

Her er implementeringen af lommeregneren i [`src/index.ts`](../../../../../03-GettingStarted/samples/typescript/src/index.ts):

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

## Installation

Fra `03-GettingStarted/samples/typescript`, kør:

```bash
npm install
```

## Kør

```bash
npm start
```

Serveren venter på MCP-meddelelser via standard input; den er ikke en webserver.
Tryk på Ctrl+C for at stoppe den. En kompatibel MCP-vært skal starte den som en underproces.

## Byg og test

Byg uden at starte en server, der kører længe:

```bash
npm run build
```

Kør den lokale smoke-test for stdio, som bygger eksemplet, viser og kalder hvert
værktøj i lommeregneren og kontrollerer division med nul:

```bash
npm test
```

Testen kontrollerer registrering, de fire aritmetiske operationer og en fejl ved division med nul.
Hvis afhængigheder mangler, skal du køre installationstrinnet i denne mappe;
hvis bygningen mislykkes, skal du kontrollere, at Node.js 26.14.0 er valgt.

## Kontrollér din forståelse

Hvorfor åbner `npm start` ikke en webside? Denne server venter på MCP-meddelelser
via stdio fra en klient.

## Opsummering

Denne valgfrie lommeregner stiller aritmetiske værktøjer til rådighed for en lokal stdio-klient.

## Hvad nu?

Fortsæt med [din første klient](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->