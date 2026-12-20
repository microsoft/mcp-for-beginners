# Ukážka kalkulačky v JavaScripte

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Táto kalkulačka používa modulárne SDK 2.4.0 a moderné stdio pre každú požiadavku. Spúšťacie
správy sa odosielajú na stderr; stdout je vyhradený pre správy MCP JSON-RPC. Použite
Node.js 26.14.0 LTS.

Tento voliteľný príklad dopĺňa lekciu o [vašom prvom serveri](../../01-first-server/README.md).
Sprístupňuje aritmetické nástroje miestnemu klientovi MCP bez služby umelej inteligencie či kľúča API.

## Čo sa naučíte

Spustíte a otestujete miestnu kalkulačku, ktorá prostredníctvom stdio sprístupňuje aritmetické nástroje.

## Predpoklady

Prečítajte si vyššie uvedenú lekciu o prvom serveri a použite Node.js 26.14.0 LTS.
Stdio označuje štandardný vstup a výstup; server prijíma požiadavky od
miestneho klienta prostredníctvom týchto prúdov.

Tu je implementácia kalkulačky v [`index.js`](../../../../../03-GettingStarted/samples/javascript/index.js):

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

## Inštalácia

V `03-GettingStarted/samples/javascript`, spustite:

```bash
npm install
```

## Spustenie

```bash
npm start
```

Server čaká na správy MCP na štandardnom vstupe; nejde o webový server.
Stlačením Ctrl+C ho zastavíte. Kompatibilný hostiteľ MCP ho musí spustiť ako podproces.

## Testovanie

Spustite miestny dymový test stdio, ktorý spustí server, vypíše všetky nástroje kalkulačky a zavolá ich
a skontroluje delenie nulou:

```bash
npm test
```

Test kontroluje vyhľadávanie nástrojov, štyri aritmetické operácie a chybu pri delení nulou.
Ak chýbajú závislosti, spustite v tomto adresári krok inštalácie;
ak sa server nespustí, skontrolujte, či je vybratá verzia Node.js 26.14.0.

## Overte si, čo ste sa naučili

Prečo sa `npm start` neotvorí webová stránka? Tento server čaká na správy MCP
prostredníctvom stdio od klienta.

## Zhrnutie

Kalkulačka sprístupňuje aritmetické nástroje miestnemu klientovi stdio.

## Čo ďalej

Pokračujte s [svojím prvým klientom](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->