# MCP-сервер із транспортом stdio

У цьому уроці розглядається [специфікація MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Рівень:** Початковий. **Орієнтовний час:** 45–90 хвилин без урахування налаштування.
**Попередні знання:** [Ваш перший сервер](../01-first-server/README.md).

**Навчальний шлях:** [Попередній: VS Code](../04-vscode/README.md) |
[Наступний: Streamable HTTP](../06-http-streaming/README.md).

Використовуйте **stdio** коли клієнт запускає локальний процес сервера. Використовуйте
**Streamable HTTP** для окремо розміщеного сервера з автентифікацією
та засобами захисту HTTP. Жоден транспорт не є універсально безпечнішим
чи швидшим за інший; обирайте відповідно до меж розгортання.

Транспорт stdio передає повідомлення MCP через стандартні потоки
введення та виведення дочірнього процесу. Застарілий транспорт HTTP+SSE є застарілим; це не
означає, що застарілим є формат відповідей SSE у сучасному Streamable HTTP.

## Огляд

У цьому уроці розглядається створення та використання серверів MCP із транспортом stdio.

## Цілі навчання

Після завершення цього уроку ви зможете:

- Створювати сервер MCP із транспортом stdio.
- Налагоджувати сервер MCP за допомогою Inspector.
- Використовувати сервер MCP у Visual Studio Code.
- Обирати stdio для локального процесу, яким керує клієнт, і HTTP для розміщеного сервера.


## Транспорт stdio: принцип роботи

Транспорт stdio — один із двох стандартних транспортів у специфікації MCP
`2026-07-28`. Ось як він працює:

- **Простий обмін даними**: Сервер зчитує повідомлення JSON-RPC зі стандартного вводу (`stdin`) і надсилає повідомлення до стандартного виводу (`stdout`).
- **На основі процесу**: Клієнт запускає сервер MCP як дочірній процес.
- **Формат повідомлень**: Повідомлення — це окремі запити, сповіщення або відповіді JSON-RPC, розділені символами нового рядка.
- **Журналювання**: Сервер МОЖЕ записувати рядки UTF-8 до стандартного потоку помилок (`stderr`) для журналювання.

### Основні вимоги:
- Повідомлення МАЮТЬ бути розділені символами нового рядка й НЕ МАЮТЬ містити вбудованих символів нового рядка
- Сервер НЕ МАЄ записувати нічого до `stdout` що не є дійсним повідомленням MCP
- Клієнт НЕ МАЄ записувати до сервера нічого в `stdin` що не є дійсним повідомленням MCP

### TypeScript

У прикладі [TypeScript](#typescript-stdio-server-example) використовується сучасний
спосіб обслуговування замість застарілого з’єднання для рукостискання.

### Python

У [практичній роботі з Python](#step-1-create-a-basic-stdio-server) створюється `MCPServer`
(під назвою `FastMCP` у SDK 1.x), інструменти реєструються за допомогою декораторів і запускається транспорт
stdio за допомогою `server.run(transport="stdio")`.

### .NET

У цьому фрагменті налаштовується транспорт; повний приклад нижче також
визначає клас `Tools` .

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;

var builder = Host.CreateApplicationBuilder(args);

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithTools<Tools>();

// The console logger writes to stdout by default; stdout carries the JSON-RPC
// messages, so send all log output to stderr instead
builder.Logging.AddConsole(options => options.LogToStandardErrorThreshold = LogLevel.Trace);

var app = builder.Build();
await app.RunAsync();
```

На відміну від серверів, що використовують застарілий транспорт HTTP+SSE, сервери stdio:

- Не потребують налаштування вебсервера чи кінцевих точок HTTP
- Запускаються клієнтом як дочірні процеси
- Обмінюються даними через потоки stdin/і stdout
- Простіші у створенні та налагодженні

## Практична робота: створення сервера stdio

Щоб створити наш сервер, потрібно пам’ятати про дві речі:

- Клієнт запускає сервер як дочірній процес і взаємодіє з ним через stdin/і stdout, тож вебсервер чи кінцеві точки HTTP не потрібні.
- stdout зарезервовано для повідомлень JSON-RPC, тому всі журнали потрібно надсилати до stderr.

## Практична робота: створення простого сервера MCP stdio

У цій практичній роботі створіть локальний сервер stdio з інструментами, які може викликати клієнт MCP.

### Попередні вимоги

- Python 3.10 або новішої версії
- Python SDK MCP: `pip install "mcp[cli]>=2.3.0,<3"`
- Базове розуміння асинхронного програмування

## Основні відмінності від застарілого підходу SSE

Тут під застарілим підходом мається на увазі застарілий транспорт HTTP+SSE, а не
формат відповіді SSE, який використовується в Streamable HTTP.

**Транспорт stdio (Сучасний стандарт):**

- Проста модель дочірнього процесу — клієнт запускає сервер як дочірній процес
- Обмін даними через stdin/і stdout за допомогою повідомлень JSON-RPC
- Не потрібно налаштовувати HTTP-сервер
- Локальний процес сервера не очікує на мережеві підключення
- Простіше налагоджувати та розробляти

**Транспорт HTTP+SSE** (застарів із версії
[MCP 2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- Потрібен HTTP-сервер із кінцевими точками SSE
- Складніше налаштування з інфраструктурою вебсервера
- Додаткові аспекти безпеки для кінцевих точок HTTP
- Для вебсценаріїв його замінено на Streamable HTTP

### Створення сервера з транспортом stdio

Щоб створити наш сервер stdio, потрібно:

1. **Імпортувати потрібні бібліотеки** — потрібні компоненти сервера MCP і транспорт stdio
2. **Створити екземпляр сервера** — визначити сервер і його можливості
3. **Визначити інструменти** — додати функціональність, яку потрібно надати
4. **Налаштувати транспорт** — налаштувати обмін даними через stdio
5. **Запустити сервер** — запустити сервер і обробляти повідомлення

Розгляньмо процес крок за кроком:

### Крок 1: створення базового сервера stdio

```python
import logging

from mcp.server import MCPServer

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create the server
server = MCPServer("example-stdio-server")

@server.tool()
def get_greeting(name: str) -> str:
    """Generate a personalized greeting"""
    return f"Hello, {name}! Welcome to MCP stdio server."

if __name__ == "__main__":
    # Run the server over the stdio transport
    server.run(transport="stdio")
```

### Крок 2: додавання інструментів

Додайте ці функції до `server.py` перед блоком `if __name__ == "__main__"`
. Інакше сервер запуститься до їх реєстрації.

```python
@server.tool()
def calculate_sum(a: int, b: int) -> int:
    """Calculate the sum of two numbers"""
    return a + b

@server.tool()
def calculate_product(a: int, b: int) -> int:
    """Calculate the product of two numbers"""
    return a * b

@server.tool()
def get_server_info() -> dict:
    """Get information about this MCP server"""
    return {
        "server_name": "example-stdio-server",
        "version": "1.0.0",
        "transport": "stdio",
        "capabilities": ["tools"]
    }
```

### Крок 3: запуск сервера

Збережіть код у файлі `server.py` і запустіть його з командного рядка:

```bash
python server.py
```

Сервер запуститься й чекатиме на введення зі stdin. Він обмінюється даними за допомогою повідомлень JSON-RPC через транспорт stdio.

### Крок 4: тестування за допомогою Inspector

Перевірити сервер можна за допомогою MCP Inspector:

1. Запустіть Inspector: `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. Виберіть **сучасну** епоху протоколу та під’єднайтеся до сервера
3. Перевірте створені інструменти

## Налагодження сервера stdio

### Використання MCP Inspector

MCP Inspector — корисний інструмент для налагодження й тестування серверів MCP. Ось як використовувати його із сервером stdio:

1. **Запустіть Inspector**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Виберіть режим сучасного протоколу та під’єднайтеся**, а потім перевірте сервер:
   - Перегляньте можливості сервера
   - Перевірте інструменти з різними параметрами
   - Стежте за повідомленнями JSON-RPC
   - Налагодьте проблеми з підключенням

Якщо у вашому реєстрі npm немає Inspector 2.18.0, дивіться
[альтернативний спосіб зібрати CLI з вихідного коду](../13-mcp-inspector/README.md#installation).

### Використання VS Code

Inspector запускає власний процес сервера. Окремий запуск налагодження VS Code
запускає інший процес, тому точки зупинки не стежитимуть за сервером Inspector.
Використовуйте журнали stderr або під’єднайте налагоджувач до процесу, запущеного
клієнтом.

### Поширені поради з налагодження

- Використовуйте `stderr` для журналювання — ніколи не записуйте до `stdout` , оскільки цей потік зарезервовано для повідомлень MCP
- Переконайтеся, що всі повідомлення JSON-RPC розділені символами нового рядка
- Спочатку перевірте прості інструменти, а вже потім додавайте складну функціональність
- Використовуйте Inspector, щоб перевірити формати повідомлень

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## Під’єднання сервера stdio до Claude Desktop

Створивши сервер MCP stdio, ви можете під’єднати його до Claude Desktop
як окремого хоста, якщо клієнт MCP підтримує версію протоколу сервера.
Щоб налаштувати Copilot у VS Code, дотримуйтеся вказівок з
[уроку про VS Code](../04-vscode/README.md) замість цього.

### Налаштування

1. **Додайте запис сервера MCP** до `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows) або `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac). Створіть файл, якщо його ще немає, і збережіть наявні записи.
   Замініть приклад шляху на абсолютний шлях до сервера:

   ```json
   {
     "mcpServers": {
       "example-stdio-server": {
         "command": "python",
         "args": ["path/to/your/server.py"]
       }
     }
   }
   ```

   Укажіть `command` виконуваний файл Python у середовищі, де ви
   встановили залежності сервера. У шляхах Windows екрануйте зворотні скісні риски
   як `\\` у JSON.

2. **Перезапустіть Claude**: Закрийте й знову відкрийте Claude, щоб завантажити нову конфігурацію сервера.

3. **Перевірте підключення**: Почніть розмову з Claude і спробуйте скористатися інструментами сервера:
   - «Привітай мене за допомогою інструмента привітання»
   - «Обчисли суму 15 і 27»
   - «Яка інформація про сервер?»

### Приклад сервера stdio на TypeScript

Збережене в репозиторії [рішення на TypeScript](solution/typescript/README.md) реалізує ці чотири інструменти. Ось повна точка входу:

```typescript
#!/usr/bin/env node
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "example-stdio-server", version: "1.0.0" });
  const numbers = z.object({
    a: z.number().describe("First number"),
    b: z.number().describe("Second number"),
  });
  server.registerTool("add", { description: "Add two numbers", inputSchema: numbers },
    async ({ a, b }) => ({ content: [{ type: "text", text: `${a} + ${b} = ${a + b}` }] }));
  server.registerTool("multiply", { description: "Multiply two numbers", inputSchema: numbers },
    async ({ a, b }) => ({ content: [{ type: "text", text: `${a} * ${b} = ${a * b}` }] }));
  server.registerTool("get_greeting", {
    description: "Generate a personalized greeting",
    inputSchema: z.object({ name: z.string() }),
  }, async ({ name }) => ({
    content: [{ type: "text", text: `Hello, ${name}! Welcome to the MCP stdio server.` }],
  }));
  server.registerTool("get_server_info", { description: "Get information about this server" }, async () => ({
    content: [{ type: "text", text: JSON.stringify({
      server_name: "example-stdio-server",
      version: "1.0.0",
      transport: "stdio",
      protocol: "2026-07-28",
    }) }],
  }));
  return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
console.error("MCP server serving modern stdio (2026-07-28)");
```

### Приклад сервера stdio на .NET

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);

builder.Logging.AddConsole(options => options.LogToStandardErrorThreshold = LogLevel.Trace);

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithTools<Tools>();

var app = builder.Build();
await app.RunAsync();

[McpServerToolType]
public class Tools
{
    [McpServerTool, Description("Get a personalized greeting")]
    public string GetGreeting(string name)
    {
        return $"Hello, {name}! Welcome to MCP stdio server.";
    }

    [McpServerTool, Description("Calculate the sum of two numbers")]
    public int CalculateSum(int a, int b)
    {
        return a + b;
    }
}
```

## Підсумок

У цьому оновленому уроці ви дізналися, як:

- Створювати локальні сервери MCP із сучасним транспортом **stdio**
- Розрізняти застарілий транспорт HTTP+SSE, stdio та Streamable HTTP
- Створювати інструменти, які можуть викликати клієнти MCP
- Налагоджувати сервер за допомогою MCP Inspector
- Інтегрувати сервер stdio з VS Code і Claude

Stdio дає змогу локальному дочірньому процесу не відкривати слухач HTTP. Це не
замінює авторизацію, безпечне проєктування інструментів чи сучасний транспорт HTTP для
віддалених розгортань.


## Практична робота: тестування сервера stdio

Тепер, коли ви створили сервер stdio, перевірмо, чи він працює належним чином.

### Попередні вимоги

1. Мають бути доступні Node.js і npm для Inspector 2.18.0.
2. Збережіть код сервера у файлі `server.py`.

### Тестування за допомогою Inspector

1. **Запустіть Inspector разом із сервером**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Відкрийте вебінтерфейс**, виберіть режим сучасного протоколу й під’єднайтеся.

3. **Перевірте інструменти**: 
   - Спробуйте інструмент `get_greeting` з різними іменами
   - Перевірте інструмент `calculate_sum` із різними числами
   - Викличте інструмент `get_server_info` щоб переглянути метадані сервера

4. **Стежте за обміном даними**: Inspector показує повідомлення JSON-RPC, якими обмінюються клієнт і сервер.

### Що має відображатися

Якщо сервер запустився правильно, ви побачите:
- Перелік можливостей сервера в Inspector
- Інструменти, доступні для тестування
- Успішний обмін повідомленнями JSON-RPC
- Відповіді інструментів в інтерфейсі

### Поширені проблеми та їх вирішення

**Сервер не запускається:**
- Переконайтеся, що встановлено всі залежності: `pip install "mcp[cli]>=2.3.0,<3"`
- Перевірте синтаксис Python і відступи
- Перегляньте повідомлення про помилки в консолі

**Інструменти не відображаються:**
- Переконайтеся, що є `@server.tool()` декоратори
- Перевірте, що функції інструментів визначено перед `main()`
- Переконайтеся, що сервер налаштовано належним чином

**Проблеми з підключенням:**
- Переконайтеся, що сервер правильно використовує транспорт stdio
- Перевірте, чи не заважають інші процеси
- Перевірте синтаксис команди Inspector

## Завдання

Додайте до сервера локальний інструмент і перевірте його з кількома вхідними даними. Якщо
вирішите викликати зовнішній API, не надсилайте конфіденційні дані й вважайте його
відповідь ненадійною.
## Розв’язання

[Розв’язання](./solution/README.md) Ось один із можливих варіантів розв’язання з робочим кодом.

## Основні висновки

Ось основні висновки з цього розділу:

- Транспорт stdio — рекомендований механізм для локальних серверів MCP.
- Транспорт stdio забезпечує безперешкодний обмін даними між серверами та клієнтами MCP через стандартні потоки вводу й виводу.
- Для безпосереднього використання серверів stdio можна застосовувати як Inspector, так і Visual Studio Code, що спрощує налагодження та інтеграцію.

## Перевірте засвоєне

Куди має записувати діагностичні журнали сервер stdio? Використовуйте stderr; stdout передає
повідомлення MCP клієнту.

## Приклади 

- [Калькулятор на Java](../samples/java/calculator/README.md)
- [Калькулятор на .NET](../../../../03-GettingStarted/samples/csharp)
- [Калькулятор на JavaScript](../samples/javascript/README.md)
- [Калькулятор на TypeScript](../samples/typescript/README.md)
- [Калькулятор на Python](../../../../03-GettingStarted/samples/python) 

## Що далі

Тепер, коли ви навчилися створювати сервери MCP із транспортом stdio, можете перейти до складніших тем:

- **Далі**: [Потокова передача HTTP із MCP (Streamable HTTP)](../06-http-streaming/README.md) — дізнайтеся про інший підтримуваний транспортний механізм для віддалених серверів
- **Поглиблений рівень**: [Рекомендації з безпеки MCP](../../02-Security/README.md) — впроваджуйте заходи безпеки на своїх серверах MCP
- **Для робочого середовища**: [Стратегії розгортання](../09-deployment/README.md) — розгортайте сервери для використання в робочому середовищі

## Додаткові ресурси

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [Специфікація MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) — актуальна специфікація
- [Документація MCP SDK](https://github.com/modelcontextprotocol) — довідники SDK для всіх мов
- [Приклади спільноти](../../06-CommunityContributions/README.md) — інші приклади серверів від спільноти

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->