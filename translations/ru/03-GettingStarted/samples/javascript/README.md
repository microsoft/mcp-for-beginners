# Пример калькулятора на JavaScript

Этот урок рассчитан на [спецификацию MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

В этом калькуляторе используется модульный SDK версии 2.4.0 и современный stdio для каждого запроса. Сообщения при запуске
выводятся в stderr; stdout зарезервирован для сообщений MCP JSON-RPC. Используйте
Node.js 26.14.0 LTS.

Этот необязательный пример дополняет урок [о вашем первом сервере](../../01-first-server/README.md).
Он предоставляет инструменты для арифметических операций локальному клиенту MCP без службы ИИ и ключа API.

## Чему вы научитесь

Запускать и тестировать локальный калькулятор, предоставляющий инструменты для арифметических операций через stdio.

## Предварительные требования

Изучите приведённый выше урок о первом сервере и используйте Node.js 26.14.0 LTS.
Stdio означает стандартный ввод и вывод; сервер получает запросы от
локального клиента через эти потоки.

Вот реализация калькулятора в [`index.js`](../../../../../03-GettingStarted/samples/javascript/index.js):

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

## Установка

В каталоге `03-GettingStarted/samples/javascript`, выполните:

```bash
npm install
```

## Запуск

```bash
npm start
```

Сервер ожидает сообщения MCP на стандартном вводе; это не веб-сервер.
Нажмите Ctrl+C, чтобы остановить его. Совместимый узел MCP должен запускать его как дочерний процесс.

## Тестирование

Запустите локальный тест stdio, который запускает сервер, перечисляет все инструменты калькулятора и вызывает каждый из них,
а также проверяет деление на ноль:

```bash
npm test
```

Тест проверяет обнаружение, четыре арифметические операции и ошибку деления на ноль.
Если зависимости отсутствуют, выполните установку в этом каталоге;
если сервер не запускается, убедитесь, что выбрана версия Node.js 26.14.0.

## Проверьте свои знания

Почему `npm start` не открывает веб-страницу? Этот сервер ожидает сообщения MCP
от клиента через stdio.

## Итоги

Калькулятор предоставляет инструменты для арифметических операций локальному клиенту через stdio.

## Что дальше

Продолжите с урока [о вашем первом клиенте](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->