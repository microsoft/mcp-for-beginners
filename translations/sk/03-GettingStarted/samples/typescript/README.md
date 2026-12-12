# Ukážka kalkulačky v TypeScripte

Táto lekcia je určená pre [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Čo sa naučíte

Spustiť a otestovať lokálnu kalkulačku, ktorá sprístupňuje aritmetické nástroje cez stdio.

## Predpoklady

Táto kalkulačka používa modulárne SDK 2.4.0 a moderné stdio pre každú požiadavku. Správy pri spustení
sa zapisujú do stderr; stdout je vyhradený pre správy MCP JSON-RPC. Použite
Node.js 26.14.0 LTS.

Táto voliteľná ukážka dopĺňa [váš prvý server](../../01-first-server/README.md).
Sprístupňuje aritmetické nástroje lokálnemu klientovi MCP bez služby AI alebo kľúča API.
Stdio znamená štandardný vstup a výstup; server prijíma požiadavky od
lokálneho klienta prostredníctvom týchto prúdov.

Tu je implementácia kalkulačky v [`src/index.ts`](../../../../../03-GettingStarted/samples/typescript/src/index.ts):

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

## Inštalácia

V adresári `03-GettingStarted/samples/typescript`, spustite:

```bash
npm install
```

## Spustenie

```bash
npm start
```

Server čaká na správy MCP na štandardnom vstupe; nejde o webový server.
Zastavíte ho stlačením Ctrl+C. Kompatibilný hostiteľ MCP ho musí spustiť ako podproces.

## Zostavenie a testovanie

Zostavte projekt bez spustenia dlhodobo bežiaceho servera:

```bash
npm run build
```

Spustite lokálny test stdio, ktorý zostaví ukážku, vypíše a zavolá každý
nástroj kalkulačky a overí delenie nulou:

```bash
npm test
```

Test overuje vyhľadanie nástrojov, štyri aritmetické operácie a chybu pri delení
nulou. Ak chýbajú závislosti, spustite v tomto adresári krok inštalácie;
ak zostavenie zlyhá, skontrolujte, či je vybratá verzia Node.js 26.14.0.

## Overte svoje porozumenie

Prečo sa `npm start` neotvorí webová stránka? Tento server čaká na správy MCP
cez stdio od klienta.

## Zhrnutie

Táto voliteľná kalkulačka sprístupňuje aritmetické nástroje lokálnemu klientovi stdio.

## Čo ďalej

Pokračujte lekciou [o vašom prvom klientovi](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->