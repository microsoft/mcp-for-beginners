# MCP сървър с транспорт stdio

Този урок е съобразен с [спецификацията на MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Ниво:** Начинаещо. **Оценка за планиране:** 45–90 минути, без времето за настройка.
**Предварителни знания:** [Първият ви сървър](../01-first-server/README.md).

**Пътеводител:** [Предишен: VS Code](../04-vscode/README.md) |
[Следващ: Streamable HTTP](../06-http-streaming/README.md).

Използвайте **stdio** когато клиент стартира локален сървърен процес. Използвайте
**Streamable HTTP** за сървър, хостван отделно, с удостоверяване
и контроли за сигурност на HTTP. Нито един от двата транспорта не е универсално по-сигурен
или по-бърз; изберете според границите на внедряването си.

Транспортът stdio пренася MCP съобщения чрез стандартните потоци за
вход и изход на дъщерния процес. Остарелият транспорт HTTP+SSE е отхвърлен; това не означава, че са отхвърлени SSE отговорите в текущия
Streamable HTTP.

## Общ преглед

В този урок ще научите как да създавате и използвате MCP сървъри с транспорт stdio.

## Цели на обучението

До края на този урок ще можете да:

- Създавате MCP сървър с транспорт stdio.
- Отстранявате грешки в MCP сървър с Inspector.
- Използвате MCP сървър чрез Visual Studio Code.
- Избирате stdio за локален процес, управляван от клиента, и HTTP за хостван сървър.


## Транспорт stdio — как работи

Транспортът stdio е един от двата стандартни транспорта в спецификацията на MCP
`2026-07-28`. Ето как работи:

- **Опростена комуникация**: Сървърът чете JSON-RPC съобщения от стандартния вход (`stdin`) и изпраща съобщения към стандартния изход (`stdout`).
- **Базиран на процеси**: Клиентът стартира MCP сървъра като подпроцес.
- **Формат на съобщенията**: Съобщенията са отделни JSON-RPC заявки, известия или отговори, разделени с нови редове.
- **Регистриране**: Сървърът МОЖЕ да записва UTF-8 низове в стандартната грешка (`stderr`) за целите на регистрирането.

### Основни изисквания:
- Съобщенията ТРЯБВА да бъдат разделени с нови редове и НЕ ТРЯБВА да съдържат вградени нови редове
- Сървърът НЕ ТРЯБВА да записва нищо в `stdout` което не е валидно MCP съобщение
- Клиентът НЕ ТРЯБВА да записва в `stdin` на сървъра нищо, което не е валидно MCP съобщение

### TypeScript

Този [пример на TypeScript](#typescript-stdio-server-example) използва съвременната
точка за обслужване вместо остаряла връзка за ръкостискане.

### Python

Тази [лабораторна работа по Python](#step-1-create-a-basic-stdio-server) създава `MCPServer`
(наречен `FastMCP` в SDK 1.x), регистрира инструменти с декоратори и стартира транспорта
stdio с `server.run(transport="stdio")`.

### .NET

Този фрагмент конфигурира транспорта; пълният пример по-долу също
дефинира класа `Tools` .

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

За разлика от сървърите, използващи остарелия транспорт HTTP+SSE, сървърите stdio:

- Не изискват настройване на уеб сървър или крайни HTTP точки
- Се стартират от клиента като подпроцеси
- Комуникират чрез потоците stdin/и stdout
- По-лесни са за внедряване и отстраняване на грешки

## Упражнение: Създаване на сървър stdio

За да създадем сървъра си, трябва да имаме предвид две неща:

- Клиентът стартира сървъра като подпроцес и комуникира с него чрез stdin/и stdout, така че не са необходими уеб сървър или крайни HTTP точки.
- stdout е запазен за JSON-RPC съобщения, затова цялото регистриране трябва да става в stderr.

## Лабораторна работа: Създаване на прост MCP сървър stdio

В тази лабораторна работа създайте локален сървър stdio с инструменти, които MCP клиент може да извиква.

### Предварителни изисквания

- Python 3.10 или по-нова версия
- Python SDK за MCP: `pip install "mcp[cli]>=2.3.0,<3"`
- Основно разбиране на асинхронното програмиране

## Основни разлики спрямо отхвърления подход SSE

Тук под отхвърлен подход се има предвид остарелият транспорт HTTP+SSE, а не
форматът на SSE отговорите, използван от Streamable HTTP.

**Транспорт stdio (Текущ стандарт):**

- Опростен модел с подпроцес — клиентът стартира сървъра като дъщерен процес
- Комуникация чрез stdin/и stdout с JSON-RPC съобщения
- Не е необходимо да настройвате HTTP сървър
- Няма мрежов слушател за локалния сървърен процес
- По-лесно отстраняване на грешки и разработка

**Транспорт HTTP+SSE** (отхвърлен от версията
[MCP 2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- Изискваше HTTP сървър с SSE крайни точки
- По-сложна настройка с уеб сървърна инфраструктура
- Допълнителни съображения за сигурността на HTTP крайните точки
- Вече е заменен от Streamable HTTP за уеб сценарии

### Създаване на сървър с транспорт stdio

За да създадем сървъра stdio, трябва да:

1. **Импортираме необходимите библиотеки** — Нужни са ни компонентите на MCP сървъра и транспортът stdio
2. **Създадем екземпляр на сървъра** — Дефинираме сървъра и възможностите му
3. **Дефинираме инструменти** — Добавяме функционалността, която искаме да предоставим
4. **Настроим транспорта** — Конфигурираме комуникацията чрез stdio
5. **Стартираме сървъра** — Стартираме сървъра и обработваме съобщенията

Нека го изградим стъпка по стъпка:

### Стъпка 1: Създаване на основен сървър stdio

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

### Стъпка 2: Добавяне на още инструменти

Добавете тези функции в `server.py` преди `if __name__ == "__main__"`
блока. В противен случай сървърът ще се стартира, преди те да бъдат регистрирани.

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

### Стъпка 3: Стартиране на сървъра

Запазете кода като `server.py` и го стартирайте от командния ред:

```bash
python server.py
```

Сървърът ще се стартира и ще чака входни данни от stdin. Той комуникира чрез JSON-RPC съобщения по транспорта stdio.

### Стъпка 4: Тестване с Inspector

Можете да тествате сървъра си с MCP Inspector:

1. Стартирайте Inspector: `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. Изберете **съвременната** ера на протокола и се свържете със сървъра
3. Тествайте създадените инструменти

## Отстраняване на грешки в сървъра stdio

### Използване на MCP Inspector

MCP Inspector е полезен инструмент за отстраняване на грешки и тестване на MCP сървъри. Ето как да го използвате със сървъра stdio:

1. **Стартирайте Inspector**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Изберете съвременния режим на протокола и се свържете**, след което тествайте сървъра си:
   - Прегледайте възможностите на сървъра
   - Тествайте инструменти с различни параметри
   - Наблюдавайте JSON-RPC съобщенията
   - Отстранявайте проблеми с връзката

Ако вашият npm регистър не предоставя Inspector 2.18.0, вижте
[алтернативата за компилиране от изходния код чрез CLI](../13-mcp-inspector/README.md#installation).

### Използване на VS Code

Inspector стартира собствен сървърен процес. Отделно стартиране за отстраняване на грешки в VS Code
започва друг процес, така че точките на прекъсване в него няма да засекат сървъра на Inspector.
Използвайте журналите stderr или прикачете дебъгер към процеса, стартиран от
клиента.

### Често срещани съвети за отстраняване на грешки

- Използвайте `stderr` за регистриране — никога не записвайте в `stdout` тъй като той е запазен за MCP съобщения
- Уверете се, че всички JSON-RPC съобщения са разделени с нов ред
- Първо тествайте с прости инструменти, преди да добавяте сложна функционалност
- Използвайте Inspector, за да проверите форматите на съобщенията

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## Свързване на сървъра stdio с Claude Desktop

След като създадете MCP сървъра stdio, можете да го свържете с Claude Desktop
като отделен хост, ако MCP клиентът му поддържа версията на протокола на сървъра.
За Copilot във VS Code следвайте
[урока за VS Code](../04-vscode/README.md) вместо това.

### Конфигурация

1. **Добавете запис за MCP сървър** към `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows) или `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac). Създайте файла, ако не съществува, и запазете съществуващите записи.
   Заменете примерния път с абсолютния път до сървъра си:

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

   Задайте `command` като изпълнимия файл на Python в средата, в която сте
   инсталирали зависимостите на сървъра. В пътищата на Windows екранирайте обратните наклонени черти
   като `\\` в JSON.

2. **Рестартирайте Claude**: Затворете и отворете отново Claude, за да заредите новата конфигурация на сървъра.

3. **Тествайте връзката**: Започнете разговор с Claude и опитайте да използвате инструментите на сървъра:
   - „Можеш ли да ме поздравиш с инструмента за поздрави?“
   - „Изчисли сбора на 15 и 27“
   - „Каква е информацията за сървъра?“

### Пример за сървър stdio на TypeScript

Провереното в хранилището [решение на TypeScript](solution/typescript/README.md) реализира тези четири инструмента. Ето пълната му входна точка:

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

### Пример за .NET сървър stdio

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

## Обобщение

В този обновен урок научихте как да:

- Създавате локални MCP сървъри с текущия транспорт **stdio**
- Различавате отхвърления транспорт HTTP+SSE от stdio и Streamable HTTP
- Създавате инструменти, които MCP клиентите могат да извикват
- Отстранявате грешки в сървъра с MCP Inspector
- Интегрирате сървъра stdio с VS Code и Claude

Stdio не изисква отваряне на HTTP слушател за локален дъщерен процес. Той не
заменя оторизацията, безопасното проектиране на инструменти или съвременния HTTP транспорт за
отдалечени внедрявания.


## Упражнение: Тестване на сървъра stdio

След като създадохте сървъра stdio, нека го тестваме, за да се уверим, че работи правилно.

### Предварителни изисквания

1. Уверете се, че разполагате с Node.js и npm за Inspector 2.18.0.
2. Запазете кода на сървъра като `server.py`.

### Тестване с Inspector

1. **Стартирайте Inspector със сървъра си**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Отворете уеб интерфейса**, изберете съвременния режим на протокола и се свържете.

3. **Тествайте инструментите**: 
   - Опитайте инструмента `get_greeting` с различни имена
   - Тествайте инструмента `calculate_sum` с различни числа
   - Извикайте инструмента `get_server_info` , за да видите метаданните на сървъра

4. **Наблюдавайте комуникацията**: Inspector показва JSON-RPC съобщенията, обменяни между клиента и сървъра.

### Какво трябва да видите

Когато сървърът ви се стартира правилно, трябва да видите:
- Възможностите на сървъра, изброени в Inspector
- Инструменти, достъпни за тестване
- Успешен обмен на JSON-RPC съобщения
- Отговори от инструментите, показани в интерфейса

### Често срещани проблеми и решения

**Сървърът не се стартира:**
- Проверете дали всички зависимости са инсталирани: `pip install "mcp[cli]>=2.3.0,<3"`
- Проверете синтаксиса и отстъпите в Python
- Потърсете съобщения за грешки в конзолата

**Инструментите не се показват:**
- Уверете се, че присъстват `@server.tool()` декораторите
- Проверете дали функциите на инструментите са дефинирани преди `main()`
- Уверете се, че сървърът е конфигуриран правилно

**Проблеми с връзката:**
- Уверете се, че сървърът използва правилно транспорт stdio
- Проверете дали други процеси не пречат
- Проверете синтаксиса на командата за Inspector

## Задание

Добавете локален инструмент към сървъра си и го тествайте с няколко входни стойности. Ако
решите да извикате външен API, не изпращайте чувствителни данни и третирайте отговора му
като недоверен.
## Решение

[Решение](./solution/README.md) Ето едно възможно решение с работещ код.

## Основни изводи

Основните изводи от тази глава са следните:

- Транспортът stdio е препоръчителният механизъм за локални MCP сървъри.
- Транспортът stdio осигурява безпроблемна комуникация между MCP сървъри и клиенти чрез стандартните потоци за вход и изход.
- Можете да използвате както Inspector, така и Visual Studio Code за директна работа със сървъри stdio, което улеснява отстраняването на грешки и интеграцията.

## Проверете знанията си

Къде трябва сървърът stdio да записва диагностичните журнали? Използвайте stderr; stdout пренася
MCP съобщенията към клиента.

## Примерни проекти 

- [Калкулатор на Java](../samples/java/calculator/README.md)
- [Калкулатор на .NET](../../../../03-GettingStarted/samples/csharp)
- [Калкулатор на JavaScript](../samples/javascript/README.md)
- [Калкулатор на TypeScript](../samples/typescript/README.md)
- [Калкулатор на Python](../../../../03-GettingStarted/samples/python) 

## Какво следва

След като научихте как да създавате MCP сървъри с транспорта stdio, можете да разгледате по-напреднали теми:

- **Следващо**: [HTTP стрийминг с MCP (Streamable HTTP)](../06-http-streaming/README.md) — Научете за другия поддържан транспортен механизъм за отдалечени сървъри
- **Разширено**: [Най-добри практики за сигурност на MCP](../../02-Security/README.md) — Прилагайте мерки за сигурност в MCP сървърите си
- **За продукционна среда**: [Стратегии за внедряване](../09-deployment/README.md) — Внедрявайте сървърите си за продукционна употреба

## Допълнителни ресурси

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [Спецификация на MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) — Актуална спецификация
- [Документация на MCP SDK](https://github.com/modelcontextprotocol) — Справочни материали за SDK за всички езици
- [Примери от общността](../../06-CommunityContributions/README.md) — Още примери за сървъри от общността

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->