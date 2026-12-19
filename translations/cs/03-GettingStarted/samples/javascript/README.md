# Ukázková kalkulačka v JavaScriptu

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tato kalkulačka používá modulární SDK 2.4.0 a moderní stdio pro každý požadavek. Spouštěcí
zprávy se zapisují do stderr; stdout je vyhrazeno pro zprávy MCP JSON-RPC. Použijte
Node.js 26.14.0 LTS.

Tento volitelný ukázkový příklad doprovází [váš první server](../../01-first-server/README.md).
Zpřístupňuje aritmetické nástroje místnímu klientovi MCP bez služby AI nebo klíče API.

## Co se naučíte

Spustit a otestovat místní kalkulačku, která přes stdio zpřístupňuje aritmetické nástroje.

## Předpoklady

Projděte si výše uvedenou lekci o prvním serveru a použijte Node.js 26.14.0 LTS.
Stdio znamená standardní vstup a výstup; server přijímá požadavky od
místního klienta prostřednictvím těchto proudů.

Zde je implementace kalkulačky v [`index.js`](../../../../../03-GettingStarted/samples/javascript/index.js):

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

## Instalace

V adresáři `03-GettingStarted/samples/javascript`, spusťte:

```bash
npm install
```

## Spuštění

```bash
npm start
```

Server čeká na zprávy MCP na standardním vstupu; nejde o webový server.
Zastavíte ho stisknutím Ctrl+C. Kompatibilní hostitel MCP ho musí spustit jako podproces.

## Testování

Spusťte místní rychlý test stdio, který spustí server, vypíše všechny nástroje kalkulačky, zavolá je
a ověří dělení nulou:

```bash
npm test
```

Test ověřuje vyhledání nástrojů, čtyři aritmetické operace a chybu při dělení
nulou. Pokud chybí závislosti, spusťte v tomto adresáři instalační krok;
pokud se server nespustí, zkontrolujte, zda je vybrán Node.js 26.14.0.

## Ověřte si své znalosti

Proč se po spuštění `npm start` neotevře webová stránka? Tento server čeká na zprávy MCP
od klienta prostřednictvím stdio.

## Shrnutí

Kalkulačka zpřístupňuje aritmetické nástroje místnímu klientovi stdio.

## Co dál

Pokračujte lekcí [o vašem prvním klientovi](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->