# Приклад калькулятора на TypeScript

Цей урок орієнтований на [специфікацію MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Чого ви навчитеся

Запускати й тестувати локальний калькулятор, який надає арифметичні інструменти через stdio.

## Передумови

У цьому калькуляторі використовується модульний SDK 2.4.0 і сучасний stdio для кожного запиту. Повідомлення
про запуск надсилаються до stderr; stdout призначено для повідомлень MCP JSON-RPC. Використовуйте
Node.js 26.14.0 LTS.

Цей необов’язковий приклад доповнює урок [про перший сервер](../../01-first-server/README.md).
Він надає арифметичні інструменти локальному клієнту MCP без служби ШІ чи ключа API.
Stdio — це стандартні потоки введення та виведення; сервер отримує запити від
локального клієнта через ці потоки.

Ось реалізація калькулятора у [`src/index.ts`](../../../../../03-GettingStarted/samples/typescript/src/index.ts):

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

## Встановлення

У `03-GettingStarted/samples/typescript`, виконайте:

```bash
npm install
```

## Запуск

```bash
npm start
```

Сервер очікує на повідомлення MCP зі стандартного потоку введення; це не вебсервер.
Натисніть Ctrl+C, щоб зупинити його. Сумісний хост MCP має запускати його як дочірній процес.

## Збирання та тестування

Зберіть проєкт, не запускаючи довготривалий сервер:

```bash
npm run build
```

Запустіть локальний тест stdio, який збирає приклад, перелічує та викликає кожен
інструмент калькулятора й перевіряє ділення на нуль:

```bash
npm test
```

Тест перевіряє виявлення інструментів, чотири арифметичні операції та помилку
ділення на нуль. Якщо бракує залежностей, виконайте крок установлення в цій директорії;
якщо збирання завершується помилкою, перевірте, чи вибрано Node.js 26.14.0.

## Перевірте своє розуміння

Чому `npm start` не відкриває вебсторінку? Цей сервер очікує на повідомлення MCP
від клієнта через stdio.

## Підсумок

Цей необов’язковий калькулятор надає арифметичні інструменти локальному клієнту stdio.

## Що далі

Продовжте уроком [про першого клієнта](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->