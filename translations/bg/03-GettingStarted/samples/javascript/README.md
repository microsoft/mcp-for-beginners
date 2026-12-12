# Пример за калкулатор на JavaScript

Този урок е съобразен със спецификацията [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

При стартиране
съобщенията се изпращат в stderr; stdout е запазен за MCP JSON-RPC съобщения. Използвайте
Node.js 26.14.0 LTS.

Този незадължителен пример придружава [първия ви сървър](../../01-first-server/README.md).
Той предоставя аритметични инструменти на локален MCP клиент, без да е необходима AI услуга или API ключ.

## Какво ще научите

Стартирайте и тествайте локален калкулатор, който предоставя аритметични инструменти през stdio.

## Предварителни изисквания

Прегледайте урока за първия сървър по-горе и използвайте Node.js 26.14.0 LTS.
Stdio означава стандартен вход и изход; сървърът получава заявки от
локален клиент чрез тези потоци.

Ето реализацията на калкулатора във [`index.js`](../../../../../03-GettingStarted/samples/javascript/index.js):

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

Сървърът чака MCP съобщения на стандартния вход; той не е уеб сървър.
Натиснете Ctrl+C, за да го спрете. Съвместим MCP хост трябва да го стартира като подпроцес.

## Тестване

Изпълнете локалния тест на stdio, който стартира сървъра, извежда списък с всички
инструменти на калкулатора и ги извиква, както и проверява делението на нула:

```bash
npm test
```

Тестът проверява откриването, четирите аритметични операции и грешка при деление на нула.
Ако липсват зависимости, изпълнете стъпката за инсталиране в тази директория;
ако сървърът не стартира, проверете дали е избрана Node.js 26.14.0.

## Проверете разбирането си

Защо не `npm start` отваря уеб страница? Този сървър чака MCP съобщения
чрез stdio от клиент.

## Обобщение

Калкулаторът предоставя аритметични инструменти на локален stdio клиент.

## Какво следва

Продължете с [първия си клиент](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->