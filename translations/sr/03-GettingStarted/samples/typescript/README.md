# Пример калкулатора у TypeScript-у

Ова лекција је за [спецификацију MCP-а 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Шта ћете научити

Покрените и тестирајте локални калкулатор који преко stdio-а нуди аритметичке алате.

## Предуслови

Овај калкулатор користи модуларни SDK 2.4.0 и савремени stdio за сваки захтев. Поруке при покретању
се шаљу на stderr; stdout је резервисан за MCP JSON-RPC поруке. Користите
Node.js 26.14.0 LTS.

Овај опциони пример прати [ваш први сервер](../../01-first-server/README.md).
Он нуди аритметичке алате локалном MCP клијенту, без AI услуге или API кључа.
Stdio означава стандардни улаз и излаз; сервер прима захтеве од
локалног клијента преко тих токова.

Ево имплементације калкулатора у [`src/index.ts`](../../../../../03-GettingStarted/samples/typescript/src/index.ts):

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

## Инсталација

Из директоријума `03-GettingStarted/samples/typescript`, покрените:

```bash
npm install
```

## Покретање

```bash
npm start
```

Сервер чека MCP поруке на стандардном улазу; није веб-сервер.
Притисните Ctrl+C да бисте га зауставили. Компатибилан MCP хост мора да га покрене као потпроцес.

## Изградња и тестирање

Изградите га без покретања дуготрајно активног сервера:

```bash
npm run build
```

Покрените локални тест брзе провере за stdio, који изграђује пример, излистава и позива сваки
алат калкулатора и проверава дељење нулом:

```bash
npm test
```

Тест проверава откривање, четири аритметичке операције и грешку при дељењу нулом.
Ако недостају зависности, покрените корак инсталације у овом директоријуму;
ако изградња не успе, проверите да ли је изабран Node.js 26.14.0.

## Проверите своје разумевање

Зашто `npm start` не отвара веб-страницу? Овај сервер чека MCP поруке
преко stdio-а од клијента.

## Резиме

Овај опциони калкулатор нуди аритметичке алате локалном stdio клијенту.

## Шта следи

Наставите са [својим првим клијентом](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->