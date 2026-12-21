# TypeScript-eksempel på kalkulator

Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Dette lærer du

Kjør og test en lokal kalkulator som tilbyr aritmetiske verktøy via stdio.

## Forutsetninger

Denne kalkulatoren bruker modulær SDK 2.4.0 og moderne stdio per forespørsel. Oppstart
meldinger sendes til stderr; stdout er reservert for MCP JSON-RPC-meldinger. Bruk
Node.js 26.14.0 LTS.

Dette valgfrie eksempelet følger med [din første server](../../01-first-server/README.md).
Den tilbyr aritmetiske verktøy til en lokal MCP-klient uten en AI-tjeneste eller API-nøkkel.
Stdio betyr standard inn- og utdata; serveren mottar forespørsler fra en
lokal klient gjennom disse strømmene.

Her er implementasjonen av kalkulatoren i [`src/index.ts`](../../../../../03-GettingStarted/samples/typescript/src/index.ts):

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

## Installer

Fra `03-GettingStarted/samples/typescript`, kjør:

```bash
npm install
```

## Kjør

```bash
npm start
```

Serveren venter på MCP-meldinger via standard inn; den er ikke en webserver.
Trykk Ctrl+C for å stoppe den. En kompatibel MCP-vert må starte den som en underprosess.

## Bygg og test

Bygg uten å starte en server som kjører lenge:

```bash
npm run build
```

Kjør den lokale stdio-røyktesten. Den bygger eksempelet, viser og kaller hvert
kalkulatorverktøy og kontrollerer divisjon med null:

```bash
npm test
```

Testen kontrollerer oppdagelse, de fire aritmetiske operasjonene og en feil ved
divisjon med null. Hvis avhengigheter mangler, kjører du installasjonstrinnet i denne katalogen;
hvis byggingen mislykkes, kontrollerer du at Node.js 26.14.0 er valgt.

## Sjekk hva du har forstått

Hvorfor åpner ikke `npm start` en nettside? Denne serveren venter på MCP-meldinger
via stdio fra en klient.

## Oppsummering

Denne valgfrie kalkulatoren tilbyr aritmetiske verktøy til en lokal stdio-klient.

## Hva nå?

Fortsett med [din første klient](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->