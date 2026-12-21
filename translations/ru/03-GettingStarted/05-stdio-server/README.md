# MCP-сервер с транспортом stdio

Этот урок посвящён [спецификации MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Уровень:** Начальный. **Оценка времени:** 45–90 минут без учёта настройки.
**Предварительные знания:** [Ваш первый сервер](../01-first-server/README.md).

**Маршрут:** [Предыдущий урок: VS Code](../04-vscode/README.md) |
[Следующий урок: Streamable HTTP](../06-http-streaming/README.md).

Используйте **stdio** для локального процесса сервера, запускаемого клиентом. Используйте
**Streamable HTTP** для отдельно размещённого сервера с аутентификацией
и средствами защиты HTTP. Ни один из транспортов не является безусловно более безопасным
или быстрым: выбирайте в соответствии с границами развёртывания.

Транспорт stdio передаёт сообщения MCP через стандартные потоки
ввода и вывода дочернего процесса. Устаревший транспорт HTTP+SSE объявлен устаревшим; это не означает, что устарели ответы SSE в рамках современного транспорта
Streamable HTTP.

## Обзор

В этом уроке рассматривается создание и использование MCP-серверов с транспортом stdio.

## Цели обучения

К концу этого урока вы сможете:

- Создавать MCP-сервер с использованием транспорта stdio.
- Отлаживать MCP-сервер с помощью Inspector.
- Использовать MCP-сервер в Visual Studio Code.
- Выбирать stdio для локального процесса, управляемого клиентом, и HTTP — для размещённого сервера.


## Транспорт stdio: как это работает

Транспорт stdio — один из двух стандартных транспортов, определённых в спецификации MCP
`2026-07-28`. Вот как он работает:

- **Простое взаимодействие**: Сервер считывает сообщения JSON-RPC из стандартного потока ввода (`stdin`) и отправляет сообщения в стандартный поток вывода (`stdout`).
- **На основе процессов**: Клиент запускает MCP-сервер как дочерний процесс.
- **Формат сообщений**: Сообщения представляют собой отдельные запросы, уведомления или ответы JSON-RPC, разделённые символами новой строки.
- **Ведение журнала**: Сервер МОЖЕТ записывать строки UTF-8 в стандартный поток ошибок (`stderr`) для ведения журнала.

### Основные требования:
- Сообщения ДОЛЖНЫ разделяться символами новой строки и НЕ ДОЛЖНЫ содержать встроенные символы новой строки
- Сервер НЕ ДОЛЖЕН записывать в `stdout` ничего, кроме допустимого сообщения MCP
- Клиент НЕ ДОЛЖЕН записывать в поток `stdin` сервера ничего, кроме допустимого сообщения MCP

### TypeScript

В [примере на TypeScript](#typescript-stdio-server-example) используется современная
точка входа сервера вместо устаревшего подключения с рукопожатием.

### Python

В [практической работе на Python](#step-1-create-a-basic-stdio-server) создаётся `MCPServer`
(с именем `FastMCP` в SDK 1.x), инструменты регистрируются с помощью декораторов и запускается транспорт
stdio с помощью `server.run(transport="stdio")`.

### .NET

Этот фрагмент настраивает транспорт; в полном примере ниже также
определяется класс `Tools` .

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

В отличие от серверов, использующих устаревший транспорт HTTP+SSE, серверы stdio:

- Не требуют настройки веб-сервера или конечных точек HTTP
- Запускаются клиентом как дочерние процессы
- Взаимодействуют через потоки stdin/и stdout
- Проще в реализации и отладке

## Упражнение: создание сервера stdio

Чтобы создать сервер, нужно учитывать два момента:

- Клиент запускает сервер как дочерний процесс и взаимодействует с ним через потоки stdin/и stdout, поэтому веб-сервер и конечные точки HTTP не нужны.
- Поток stdout предназначен только для сообщений JSON-RPC, поэтому все журналы нужно записывать в stderr.

## Практическая работа: создание простого MCP-сервера stdio

В этой практической работе создайте локальный сервер stdio с инструментами, которые может вызывать клиент MCP.

### Предварительные требования

- Python 3.10 или более поздней версии
- SDK MCP для Python: `pip install "mcp[cli]>=2.3.0,<3"`
- Базовое понимание асинхронного программирования

## Основные отличия от устаревшего подхода SSE

Здесь под устаревшим подходом подразумевается старый транспорт HTTP+SSE, а не
формат ответов SSE, используемый транспортом Streamable HTTP.

**Транспорт stdio (Действующий стандарт):**

- Простая модель дочернего процесса: клиент запускает сервер как дочерний процесс
- Обмен данными через stdin/и stdout с использованием сообщений JSON-RPC
- Настройка HTTP-сервера не требуется
- Для локального процесса сервера не нужен сетевой прослушиватель
- Упрощённые отладка и разработка

**Транспорт HTTP+SSE** (объявлен устаревшим начиная с версии
[MCP 2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- Требовался HTTP-сервер с конечными точками SSE
- Более сложная настройка с инфраструктурой веб-сервера
- Дополнительные аспекты безопасности конечных точек HTTP
- Теперь для веб-сценариев его заменил Streamable HTTP

### Создание сервера с транспортом stdio

Чтобы создать сервер stdio, нужно:

1. **Импортировать необходимые библиотеки** — понадобятся компоненты MCP-сервера и транспорт stdio
2. **Создать экземпляр сервера** — определить сервер и его возможности
3. **Определить инструменты** — добавить функциональность, которую мы хотим предоставить
4. **Настроить транспорт** — настроить обмен данными через stdio
5. **Запустить сервер** — запустить сервер и обрабатывать сообщения

Давайте разберём процесс по шагам:

### Шаг 1. Создание простого сервера stdio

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

### Шаг 2. Добавление инструментов

Добавьте эти функции в `server.py` перед блоком `if __name__ == "__main__"`
. Иначе сервер запустится до их регистрации.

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

### Шаг 3. Запуск сервера

Сохраните код в файле `server.py` и запустите его из командной строки:

```bash
python server.py
```

Сервер запустится и будет ожидать ввода через stdin. Обмен данными осуществляется с помощью сообщений JSON-RPC через транспорт stdio.

### Шаг 4. Тестирование с помощью Inspector

Проверить сервер можно с помощью MCP Inspector:

1. Запустите Inspector: `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. Выберите **современную** версию протокола и подключитесь к серверу
3. Проверьте созданные инструменты

## Отладка сервера stdio

### Использование MCP Inspector

MCP Inspector — полезный инструмент для отладки и тестирования MCP-серверов. Вот как использовать его с сервером stdio:

1. **Запустите Inspector**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Выберите современный режим протокола и подключитесь**, затем проверьте сервер:
   - Просмотрите возможности сервера
   - Проверьте инструменты с разными параметрами
   - Отслеживайте сообщения JSON-RPC
   - Устраните проблемы с подключением

Если в вашем реестре npm нет Inspector 2.18.0, см.
[альтернативный вариант сборки из исходного кода CLI](../13-mcp-inspector/README.md#installation).

### Использование VS Code

Inspector запускает собственный процесс сервера. Отдельный запуск отладки VS Code
запускает другой процесс, поэтому точки останова не будут срабатывать в сервере
Inspector. Используйте журналы stderr или подключите отладчик к процессу, запущенному
клиентом.

### Полезные советы по отладке

- Используйте `stderr` для ведения журнала — никогда не записывайте данные в `stdout` , поскольку этот поток предназначен для сообщений MCP
- Убедитесь, что все сообщения JSON-RPC разделены символами новой строки
- Сначала протестируйте простые инструменты, прежде чем добавлять сложную функциональность
- Используйте Inspector для проверки форматов сообщений

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## Подключение сервера stdio к Claude Desktop

Создав MCP-сервер stdio, вы можете подключить его к Claude Desktop
как отдельному хосту, если его клиент MCP поддерживает версию протокола сервера.
Чтобы подключиться к VS Code с Copilot, следуйте инструкциям из
[урока по VS Code](../04-vscode/README.md) вместо этого.

### Настройка

1. **Добавьте запись MCP-сервера** в файл `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows) или `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac). Если файла нет, создайте его; имеющиеся записи сохраняйте.
   Замените пример пути абсолютным путём к серверу:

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

   Укажите `command` в качестве исполняемого файла Python в среде, где вы
   установили зависимости сервера. В путях Windows экранируйте обратные косые черты
   как `\\` в JSON.

2. **Перезапустите Claude**: Закройте и снова откройте Claude, чтобы загрузить новую конфигурацию сервера.

3. **Проверьте подключение**: Начните разговор с Claude и попробуйте воспользоваться инструментами сервера:
   - «Поздоровайся со мной с помощью инструмента greeting»
   - «Вычисли сумму 15 и 27»
   - «Какова информация о сервере?»

### Пример сервера stdio на TypeScript

Добавленное в репозиторий [решение на TypeScript](solution/typescript/README.md) реализует эти четыре инструмента. Полная точка входа выглядит так:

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

### Пример сервера stdio на .NET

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

## Итоги

В этом обновлённом уроке вы узнали, как:

- Создавать локальные MCP-серверы с использованием актуального транспорта **stdio**
- Отличать устаревший транспорт HTTP+SSE от stdio и Streamable HTTP
- Создавать инструменты, вызываемые клиентами MCP
- Отлаживать сервер с помощью MCP Inspector
- Интегрировать сервер stdio с VS Code и Claude

Stdio позволяет не открывать прослушиватель HTTP для локального дочернего процесса. Он не
заменяет авторизацию, безопасное проектирование инструментов или современный транспорт HTTP для
удалённых развёртываний.


## Упражнение: тестирование сервера stdio

Теперь, когда сервер stdio создан, давайте проверим, правильно ли он работает.

### Предварительные требования

1. Установите Node.js и npm для Inspector 2.18.0.
2. Сохраните код сервера в файле `server.py`.

### Тестирование с помощью Inspector

1. **Запустите Inspector вместе с сервером**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Откройте веб-интерфейс**, , выберите современный режим протокола и подключитесь.

3. **Проверьте инструменты**: 
   - Попробуйте инструмент `get_greeting` с разными именами
   - Проверьте инструмент `calculate_sum` с различными числами
   - Вызовите инструмент `get_server_info` , чтобы просмотреть метаданные сервера

4. **Отслеживайте обмен данными**: Inspector показывает сообщения JSON-RPC, которыми обмениваются клиент и сервер.

### Что вы должны увидеть

После правильного запуска сервера должны отображаться:
- Возможности сервера, перечисленные в Inspector
- Инструменты, доступные для тестирования
- Успешный обмен сообщениями JSON-RPC
- Ответы инструментов, отображаемые в интерфейсе

### Типичные проблемы и их решения

**Сервер не запускается:**
- Проверьте, что установлены все зависимости: `pip install "mcp[cli]>=2.3.0,<3"`
- Проверьте синтаксис и отступы в Python
- Поищите сообщения об ошибках в консоли

**Инструменты не отображаются:**
- Убедитесь, что присутствуют `@server.tool()` декораторы
- Проверьте, что функции инструментов определены до `main()`
- Убедитесь, что сервер настроен правильно

**Проблемы с подключением:**
- Убедитесь, что сервер правильно использует транспорт stdio
- Проверьте, не мешают ли другие процессы
- Проверьте синтаксис команды Inspector

## Задание

Добавьте локальный инструмент на сервер и проверьте его с несколькими входными данными. Если вы
решите вызвать внешний API, не отправляйте конфиденциальные данные и считайте его
ответ недоверенным.
## Решение

[Решение](./solution/README.md) Вот один из возможных вариантов решения с работающим кодом.

## Основные выводы

Основные выводы из этой главы:

- Транспорт stdio рекомендуется для локальных MCP-серверов.
- Транспорт stdio обеспечивает беспрепятственный обмен данными между MCP-серверами и клиентами через стандартные потоки ввода и вывода.
- Для непосредственного использования серверов stdio можно применять и Inspector, и Visual Studio Code, что упрощает отладку и интеграцию.

## Проверьте свои знания

Куда сервер stdio должен записывать диагностические журналы? Используйте stderr; в stdout передаются
сообщения MCP клиенту.

## Примеры 

- [Калькулятор на Java](../samples/java/calculator/README.md)
- [Калькулятор на .NET](../../../../03-GettingStarted/samples/csharp)
- [Калькулятор на JavaScript](../samples/javascript/README.md)
- [Калькулятор на TypeScript](../samples/typescript/README.md)
- [Калькулятор на Python](../../../../03-GettingStarted/samples/python) 

## Что дальше

Теперь, когда вы научились создавать MCP-серверы с транспортом stdio, можно перейти к более сложным темам:

- **Далее**: [Потоковая передача HTTP с MCP (Streamable HTTP)](../06-http-streaming/README.md) — изучите другой поддерживаемый транспорт для удалённых серверов
- **Продвинутый уровень**: [Рекомендации по безопасности MCP](../../02-Security/README.md) — обеспечьте безопасность своих MCP-серверов
- **Для production**: [Стратегии развёртывания](../09-deployment/README.md) — разверните серверы для использования в production

## Дополнительные ресурсы

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [Спецификация MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) — актуальная спецификация
- [Документация SDK MCP](https://github.com/modelcontextprotocol) — справочные материалы по SDK для всех языков
- [Примеры сообщества](../../06-CommunityContributions/README.md) — другие примеры серверов от сообщества

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->