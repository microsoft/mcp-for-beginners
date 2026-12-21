# Пример калькулятора на TypeScript

Этот урок соответствует [спецификации MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Чему вы научитесь

Запускать и тестировать локальный калькулятор, предоставляющий арифметические инструменты через stdio.

## Предварительные требования

В этом калькуляторе используются модульный SDK 2.4.0 и современный stdio для каждого запроса. Сообщения
при запуске выводятся в stderr; stdout зарезервирован для сообщений MCP JSON-RPC. Используйте
Node.js 26.14.0 LTS.

Этот необязательный пример дополняет урок [«Ваш первый сервер»](../../01-first-server/README.md).
Он предоставляет арифметические инструменты локальному клиенту MCP без службы ИИ и ключа API.
Stdio означает стандартный ввод и вывод; сервер получает запросы от
локального клиента через эти потоки.

Вот реализация калькулятора в [`src/index.ts`](../../../../../03-GettingStarted/samples/typescript/src/index.ts):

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

## Установка

Из `03-GettingStarted/samples/typescript`выполните команду:

```bash
npm install
```

## Запуск

```bash
npm start
```

Сервер ожидает сообщения MCP в стандартном вводе; это не веб-сервер.
Нажмите Ctrl+C, чтобы остановить его. Совместимый хост MCP должен запускать его как дочерний процесс.

## Сборка и тестирование

Выполните сборку, не запуская сервер с длительным временем работы:

```bash
npm run build
```

Запустите локальный smoke-тест через stdio: он соберёт пример, перечислит и вызовет каждый
инструмент калькулятора и проверит деление на ноль:

```bash
npm test
```

Тест проверяет обнаружение инструментов, четыре арифметические операции и ошибку
деления на ноль. Если зависимости отсутствуют, выполните шаг установки в этом каталоге;
если сборка завершится с ошибкой, убедитесь, что выбрана Node.js 26.14.0.

## Проверьте, насколько хорошо вы усвоили материал

Почему команда `npm start` не открывает веб-страницу? Этот сервер ожидает сообщения MCP
от клиента через stdio.

## Итоги

Этот необязательный калькулятор предоставляет арифметические инструменты локальному клиенту через stdio.

## Что дальше

Продолжите уроком [«Ваш первый клиент»](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->