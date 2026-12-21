# Пример за калкулатор на JavaScript

Този урок е съобразен със [спецификацията на MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Този калкулатор използва модулния SDK 2.4.0 и съвременен stdio за всяка заявка. Съобщенията при стартиране
се изпращат към stderr; stdout е запазен за MCP JSON-RPC съобщения. Използвайте
Node.js 26.14.0 LTS.

Този незадължителен пример придружава [първия ви сървър](../../01-first-server/README.md).
Той предоставя аритметични инструменти на локален MCP клиент без AI услуга или API ключ.

## Какво ще научите

Да стартирате и тествате локален калкулатор, който предоставя аритметични инструменти през stdio.

## Предварителни изисквания

Прегледайте урока за първия сървър по-горе и използвайте Node.js 26.14.0 LTS.
Stdio означава стандартен вход и изход; сървърът получава заявки от
локален клиент чрез тези потоци.

Ето реализацията на калкулатора в [`index.js`](../../../../../03-GettingStarted/samples/javascript/index.js):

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

## Инсталиране

От `03-GettingStarted/samples/javascript`, изпълнете:

```bash
npm install
```

## Стартиране

```bash
npm start
```

Сървърът изчаква MCP съобщения на стандартния вход; това не е уеб сървър.
Натиснете Ctrl+C, за да го спрете. Съвместим MCP хост трябва да го стартира като подпроцес.

## Тестване

Изпълнете локалния smoke тест през stdio, който стартира сървъра, извежда списък с всеки инструмент на калкулатора и го извиква,
и проверява делението на нула:

```bash
npm test
```

Тестът проверява откриването, четирите аритметични операции и грешка при деление на нула.
Ако липсват зависимости, изпълнете стъпката за инсталиране в тази директория;
ако сървърът не стартира, проверете дали е избран Node.js 26.14.0.

## Проверка на знанията

Защо `npm start` не отваря уеб страница? Този сървър чака MCP съобщения
от клиент през stdio.

## Обобщение

Калкулаторът предоставя аритметични инструменти на локален клиент през stdio.

## Какво следва

Продължете с [първия си клиент](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->