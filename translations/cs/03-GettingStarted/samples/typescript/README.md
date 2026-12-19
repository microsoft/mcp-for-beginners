# Ukázka kalkulačky v TypeScriptu

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Co se naučíte

Spustit a otestovat místní kalkulačku, která přes stdio zpřístupňuje aritmetické nástroje.

## Předpoklady

Tato kalkulačka používá modulární SDK 2.4.0 a moderní stdio pro každý požadavek. Při spuštění
se zprávy zapisují na stderr; stdout je vyhrazen pro zprávy MCP JSON-RPC. Použijte
Node.js 26.14.0 LTS.

Tato volitelná ukázka doprovází [váš první server](../../01-first-server/README.md).
Zpřístupňuje aritmetické nástroje místnímu klientovi MCP bez služby AI nebo klíče API.
Stdio znamená standardní vstup a výstup; server přijímá požadavky od
místního klienta prostřednictvím těchto proudů.

Zde je implementace kalkulačky v [`src/index.ts`](../../../../../03-GettingStarted/samples/typescript/src/index.ts):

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

## Instalace

V adresáři `03-GettingStarted/samples/typescript`spusťte:

```bash
npm install
```

## Spuštění

```bash
npm start
```

Server čeká na zprávy MCP ze standardního vstupu; nejde o webový server.
Zastavíte ho stisknutím Ctrl+C. Kompatibilní hostitel MCP ho musí spustit jako podproces.

## Sestavení a testování

Sestavte projekt, aniž byste spustili dlouho běžící server:

```bash
npm run build
```

Spusťte místní test stdio, který sestaví ukázku, vypíše a zavolá všechny
nástroje kalkulačky a ověří dělení nulou:

```bash
npm test
```

Test ověřuje zjištění dostupných nástrojů, čtyři aritmetické operace a chybu
při dělení nulou. Pokud chybí závislosti, spusťte v tomto adresáři instalační krok;
pokud sestavení selže, zkontrolujte, zda je vybrána verze Node.js 26.14.0.

## Ověřte si porozumění

Proč `npm start` neotevře webovou stránku? Tento server čeká na zprávy MCP
přes stdio od klienta.

## Shrnutí

Tato volitelná kalkulačka zpřístupňuje aritmetické nástroje místnímu klientovi přes stdio.

## Co dál

Pokračujte lekcí [o svém prvním klientovi](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->