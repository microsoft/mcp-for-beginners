# Приклад калькулятора на JavaScript

Цей урок орієнтований на [специфікацію MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Цей калькулятор використовує модульний SDK 2.4.0 і сучасний stdio для кожного запиту. Під час запуску
повідомлення надсилаються до stderr; stdout зарезервовано для повідомлень MCP JSON-RPC. Використовуйте
Node.js 26.14.0 LTS.

Цей необов’язковий приклад доповнює [ваш перший сервер](../../01-first-server/README.md).
Він надає арифметичні інструменти локальному клієнту MCP без служби ШІ чи ключа API.

## Чого ви навчитеся

Запустіть і протестуйте локальний калькулятор, який надає арифметичні інструменти через stdio.

## Передумови

Перегляньте наведений вище урок про перший сервер і використовуйте Node.js 26.14.0 LTS.
Stdio означає стандартне введення та виведення; сервер отримує запити від
локального клієнта через ці потоки.

Ось реалізація калькулятора в [`index.js`](../../../../../03-GettingStarted/samples/javascript/index.js):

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

## Встановлення

У `03-GettingStarted/samples/javascript`, виконайте:

```bash
npm install
```

## Запуск

```bash
npm start
```

Сервер очікує на повідомлення MCP зі стандартного вводу; це не вебсервер.
Натисніть Ctrl+C, щоб зупинити його. Сумісний хост MCP має запускати його як дочірній процес.

## Тестування

Запустіть локальний тест stdio, який запускає сервер, перелічує та викликає кожен
інструмент калькулятора й перевіряє ділення на нуль:

```bash
npm test
```

Тест перевіряє виявлення інструментів, чотири арифметичні операції та помилку
ділення на нуль. Якщо залежностей бракує, виконайте крок встановлення в цьому каталозі;
якщо сервер не запускається, перевірте, чи вибрано Node.js 26.14.0.

## Перевірте, чи все зрозуміло

Чому `npm start` не відкриває вебсторінку? Цей сервер очікує на повідомлення MCP
через stdio від клієнта.

## Підсумок

Калькулятор надає арифметичні інструменти локальному клієнту stdio.

## Що далі

Продовжте, створивши [першого клієнта](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->