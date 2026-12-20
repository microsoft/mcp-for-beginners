# MCP сервер са stdio транспортом

Ова лекција је усмерена на [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Ниво:** Почетни. **Процењено трајање:** 45–90 минута, не рачунајући подешавање.
**Предуслов:** [Ваш први сервер](../01-first-server/README.md).

**Путовање:** [Претходно: VS Code](../04-vscode/README.md) |
[Следеће: Streamable HTTP](../06-http-streaming/README.md).

Користите **stdio** када клијент покреће локални серверски процес. Користите
**Streamable HTTP** за сервер који се засебно хостује, уз аутентификацију
и HTTP безбедносне контроле. Ниједан транспорт није увек безбеднији
нити бржи; изаберите га према граници свог окружења за примену.

stdio транспорт преноси MCP поруке преко стандардног
улаза и излаза дочерњег процеса. Застарели HTTP+SSE транспорт је укинут; то не значи да су
SSE одговори у оквиру актуелног Streamable HTTP укинути.

## Преглед

Ова лекција обрађује израду и коришћење MCP сервера који користе stdio транспорт.

## Циљеви учења

На крају ове лекције моћи ћете да:

- Направите MCP сервер који користи stdio транспорт.
- Отклањате грешке у MCP серверу помоћу Inspector-а.
- Користите MCP сервер преко Visual Studio Code-а.
- Изаберете stdio за локални процес којим управља клијент, а HTTP за хостовани сервер.


## stdio транспорт — како функционише

stdio транспорт је један од два стандардна транспорта у MCP спецификацији
`2026-07-28`. Ево како функционише:

- **Једноставна комуникација**: Сервер чита JSON-RPC поруке са стандардног улаза (`stdin`) и шаље поруке на стандардни излаз (`stdout`).
- **Заснован на процесу**: Клијент покреће MCP сервер као подређени процес.
- **Формат порука**: Поруке су појединачни JSON-RPC захтеви, обавештења или одговори, раздвојени знаковима за нови ред.
- **Евидентирање**: Сервер МОЖЕ да уписује UTF-8 ниске на стандардни излаз за грешке (`stderr`) ради евидентирања.

### Кључни захтеви:
- Поруке МОРАЈУ бити раздвојене знаковима за нови ред и НЕ СМЕЈУ садржати угнежђене знакове за нови ред
- Сервер НЕ СМЕ да уписује на `stdout` ништа што није важећа MCP порука
- Клијент НЕ СМЕ да уписује серверу на `stdin` ништа што није важећа MCP порука

### TypeScript

Овај [TypeScript пример](#typescript-stdio-server-example) користи савремени
улазни модул за сервирање уместо застареле везе за руковање почетним повезивањем.

### Python

Овај [Python практични пример](#step-1-create-a-basic-stdio-server) прави `MCPServer`
(назван `FastMCP` у SDK-у 1.x), региструје алате помоћу декоратора и покреће
stdio транспорт помоћу `server.run(transport="stdio")`.

### .NET

Овај исечак конфигурише транспорт; потпун пример у наставку такође
дефинише класу `Tools` .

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

За разлику од сервера који користе застарели HTTP+SSE транспорт, stdio сервери:

- Не захтевају подешавање веб-сервера нити HTTP крајње тачке
- Клијент их покреће као подређене процесе
- Комуницирају путем токова stdin/и stdout
- Једноставнији су за имплементацију и отклањање грешака

## Вежба: Прављење stdio сервера

Да бисмо направили сервер, треба да имамо на уму две ствари:

- Клијент покреће сервер као подређени процес и комуницира са њим преко stdin/и stdout, тако да веб-сервер и HTTP крајње тачке нису потребни.
- stdout је резервисан за JSON-RPC поруке, па се све евидентирање мора обављати путем stderr.

## Практични рад: Прављење једноставног MCP stdio сервера

У овом практичном раду направите локални stdio сервер са алатима које MCP клијент може да позива.

### Предуслови

- Python 3.10 или новија верзија
- Python SDK за MCP: `pip install "mcp[cli]>=2.3.0,<3"`
- Основно разумевање асинхроног програмирања

## Кључне разлике у односу на застарели SSE приступ

Овде се застарели приступ односи на стари HTTP+SSE транспорт, а не на
формат SSE одговора који користи Streamable HTTP.

**stdio транспорт (Актуелни стандард):**

- Једноставан модел подређеног процеса — клијент покреће сервер као подређени процес
- Комуникација преко stdin/и stdout помоћу JSON-RPC порука
- Није потребно подешавање HTTP сервера
- Нема мрежног слушача за локални серверски процес
- Једноставније отклањање грешака и развој

**HTTP+SSE транспорт** (укинут од верзије
[MCP 2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- Захтевао је HTTP сервер са SSE крајњим тачкама
- Сложеније подешавање помоћу инфраструктуре веб-сервера
- Додатна безбедносна разматрања за HTTP крајње тачке
- Сада га је за сценарије засноване на вебу заменио Streamable HTTP

### Прављење сервера са stdio транспортом

Да бисмо направили stdio сервер, треба да:

1. **Увеземо потребне библиотеке** - Потребне су нам компоненте MCP сервера и stdio транспорт
2. **Направимо инстанцу сервера** - Дефинишемо сервер и његове могућности
3. **Дефинишемо алате** - Додамо функционалност коју желимо да изложимо
4. **Подесимо транспорт** - Конфигуришемо stdio комуникацију
5. **Покренемо сервер** - Покренемо сервер и обрађујемо поруке

Направимо га корак по корак:

### 1. корак: Направите основни stdio сервер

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

### 2. корак: Додајте још алата

Додајте ове функције у `server.py` пре блока `if __name__ == "__main__"`
. У супротном ће се сервер покренути пре него што буду регистроване.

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

### 3. корак: Покретање сервера

Сачувајте код као `server.py` и покрените га из командне линије:

```bash
python server.py
```

Сервер ће се покренути и чекати улаз са stdin-а. Комуницира помоћу JSON-RPC порука преко stdio транспорта.

### 4. корак: Тестирање помоћу Inspector-а

Сервер можете да тестирате помоћу MCP Inspector-а:

1. Покрените Inspector: `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. Изаберите **савремено** протоколарно раздобље и повежите се са сервером
3. Тестирајте алате које сте направили

## Отклањање грешака у stdio серверу

### Коришћење MCP Inspector-а

MCP Inspector је користан алат за отклањање грешака у MCP серверима и њихово тестирање. Ево како да га користите са својим stdio сервером:

1. **Покрените Inspector**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Изаберите савремени режим протокола и повежите се**, а затим тестирајте сервер:
   - Прегледајте могућности сервера
   - Тестирајте алате са различитим параметрима
   - Пратите JSON-RPC поруке
   - Отклањајте проблеме са везом

Ако ваш npm регистар не нуди Inspector 2.18.0, погледајте
[алтернативни начин изградње изворног кода CLI алата](../13-mcp-inspector/README.md#installation).

### Коришћење VS Code-а

Inspector покреће засебан серверски процес. Засебно покретање за отклањање грешака у VS Code-у
покреће други процес, па његове тачке прекида неће пратити сервер Inspector-а.
Користите евиденцију на stderr-у или прикачите програм за отклањање грешака процесу који је покренуо
клијент.

### Уобичајени савети за отклањање грешака

- Користите `stderr` за евидентирање — никада не уписујте на `stdout` јер је резервисан за MCP поруке
- Проверите да ли су све JSON-RPC поруке раздвојене знаковима за нови ред
- Прво тестирајте једноставне алате, па тек онда додајте сложену функционалност
- Користите Inspector да бисте проверили формате порука

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## Повежите свој stdio сервер са Claude Desktop-ом

Када направите свој MCP stdio сервер, можете да га повежете са Claude Desktop-ом
као засебним домаћином, ако његов MCP клијент подржава верзију протокола сервера.
За VS Code са Copilot-ом пратите
[лекцију за VS Code](../04-vscode/README.md) уместо тога.

### Конфигурација

1. **Додајте унос MCP сервера** у `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows-у) или `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac-у). Направите датотеку ако не постоји и сачувајте постојеће уносе.
   Замените пример путањом до сервера наведеном апсолутном путањом:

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

   Подесите `command` на извршну датотеку Python-а у окружењу у ком сте
   инсталирали зависности сервера. У Windows путањама обрнуте косе црте треба да се наведу као escape знакови
   попут `\\` у JSON-у.

2. **Поново покрените Claude**: Затворите и поново отворите Claude да бисте учитали нову конфигурацију сервера.

3. **Тестирајте везу**: Започните разговор са Claude-ом и испробајте алате сервера:
   - „Можеш ли да ме поздравиш помоћу алата за поздрављање?“
   - „Израчунај збир бројева 15 и 27“
   - „Које су информације о серверу?“

### Пример TypeScript stdio сервера

Решење у репозиторијуму [TypeScript решење](solution/typescript/README.md) имплементира ова четири алата. Његова потпуна улазна тачка је:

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

### Пример .NET stdio сервера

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

## Резиме

У овој ажурираној лекцији научили сте како да:

- Направите локалне MCP сервере који користе актуелни **stdio транспорт**
- Разликујете застарели HTTP+SSE транспорт од stdio и Streamable HTTP транспорта
- Направите алате које могу да позивају MCP клијенти
- Отклањате грешке у серверу помоћу MCP Inspector-а
- Интегришете свој stdio сервер са VS Code-ом и Claude-ом

stdio избегава отварање HTTP слушача за локални подређени процес. То не
замењује ауторизацију, безбедно осмишљавање алата нити савремени HTTP транспорт за
удаљене примене.


## Вежба: Тестирање stdio сервера

Сада када сте направили stdio сервер, тестирајмо га да бисмо проверили да ли исправно ради.

### Предуслови

1. Инсталирајте Node.js и npm да бисте користили Inspector 2.18.0.
2. Сачувајте код сервера као `server.py`.

### Тестирање помоћу Inspector-а

1. **Покрените Inspector са својим сервером**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Отворите веб-интерфејс**, изаберите савремени режим протокола и повежите се.

3. **Тестирајте алате**: 
   - Испробајте алат `get_greeting` са различитим именима
   - Тестирајте алат `calculate_sum` са разним бројевима
   - Позовите алат `get_server_info` да бисте видели метаподатке сервера

4. **Пратите комуникацију**: Inspector приказује JSON-RPC поруке које се размењују између клијента и сервера.

### Шта би требало да видите

Када се сервер исправно покрене, требало би да видите:
- Могућности сервера наведене у Inspector-у
- Алати доступни за тестирање
- Успешну размену JSON-RPC порука
- Одговоре алата приказане у интерфејсу

### Уобичајени проблеми и решења

**Сервер се не покреће:**
- Проверите да ли су инсталиране све зависности: `pip install "mcp[cli]>=2.3.0,<3"`
- Проверите синтаксу и увлачење у Python коду
- Потражите поруке о грешкама у конзоли

**Алати се не појављују:**
- Проверите да ли су присутни `@server.tool()` декоратори
- Проверите да ли су функције алата дефинисане пре `main()`
- Проверите да ли је сервер правилно конфигурисан

**Проблеми са везом:**
- Проверите да ли сервер исправно користи stdio транспорт
- Проверите да ли неки други процеси ометају рад
- Проверите синтаксу команде за Inspector

## Задатак

Додајте локални алат на сервер и тестирајте га са неколико уноса. Ако
одлучите да позовете спољни API, избегавајте слање осетљивих података и третирајте његов
одговор као непоуздан.
## Решење

[Решење](./solution/README.md) Ево могућег решења са функционалним кодом.

## Кључне поруке

Кључне поруке из овог поглавља су следеће:

- stdio транспорт је препоручени механизам за локалне MCP сервере.
- stdio транспорт омогућава неометану комуникацију између MCP сервера и клијената помоћу токова стандардног улаза и излаза.
- Можете да користите и Inspector и Visual Studio Code за директно коришћење stdio сервера, што поједностављује отклањање грешака и интеграцију.

## Проверите своје разумевање

Где stdio сервер треба да уписује дијагностичке евиденције? Користите stderr; stdout преноси
MCP поруке клијенту.

## Примери 

- [Java калкулатор](../samples/java/calculator/README.md)
- [.NET калкулатор](../../../../03-GettingStarted/samples/csharp)
- [JavaScript калкулатор](../samples/javascript/README.md)
- [TypeScript калкулатор](../samples/typescript/README.md)
- [Python калкулатор](../../../../03-GettingStarted/samples/python) 

## Шта следи

Сада када сте научили како да направите MCP сервере са stdio транспортом, можете да истражите напредније теме:

- **Следеће**: [HTTP стримовање са MCP-ом (Streamable HTTP)](../06-http-streaming/README.md) - Сазнајте више о другом подржаном транспортном механизму за удаљене сервере
- **Напредно**: [Најбоље праксе за MCP безбедност](../../02-Security/README.md) - Уградите безбедност у своје MCP сервере
- **Продукционо окружење**: [Стратегије примене](../09-deployment/README.md) - Примените своје сервере у продукционо окружење

## Додатни ресурси

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - Актуелна спецификација
- [Документација за MCP SDK](https://github.com/modelcontextprotocol) - SDK референце за све програмске језике
- [Примери заједнице](../../06-CommunityContributions/README.md) - Још примера сервера из заједнице

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->