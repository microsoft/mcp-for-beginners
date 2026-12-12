# Streamable HTTP с Model Context Protocol (MCP)

Този урок е базиран на [спецификацията на MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Ниво:** Начинаещи. **Планирана продължителност:** 45–90 минути, без времето за настройка.
**Предварителни знания:** [Транспортът stdio](../05-stdio-server/README.md) и
основни познания за HTTP.

**Поредица:** [Предишно: транспортът stdio](../05-stdio-server/README.md) |
[Следващо: MCP Inspector](../13-mcp-inspector/README.md).

В този урок ще се запознаете с поточно предаване чрез Streamable HTTP. Локалните примери използват
HTTP през loopback адрес; за отдалечено внедряване са необходими HTTPS и подходящо упълномощаване
и мрежови контроли. Ще разгледате транспортите, известията за напредъка и
миграцията от по-стария транспорт HTTP+SSE.

## Какво ще научите

- Да избирате между stdio и Streamable HTTP за дадено внедряване.
- Да обяснявате известията за напредък, обвързани с конкретна заявка.
- Да стартирате локален HTTP пример и да определяте необходимите контроли за отдалечено внедряване.

> [!NOTE]
> Решенията в хранилището са базирани на **спецификацията на MCP `2026-07-28`**.
> Текущите заявки на Streamable HTTP са самостоятелни
> POST заявки с `MCP-Protocol-Version` и `Mcp-Method` заглавки, както и
> `Mcp-Name` когато е необходимо. Вижте
> [Какво се промени в MCP: спецификацията от 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md)
> преди да използвате тези примери в нова реализация.

## Транспортни механизми и поточно предаване в MCP

В този раздел ще разгледаме различните транспортни механизми, налични в MCP, и ролята им за осигуряване на поточно предаване при комуникация в реално време между клиенти и сървъри.

### Какво представлява транспортният механизъм?

Транспортният механизъм определя начина, по който се обменят данни между клиента и сървъра. MCP поддържа няколко вида транспорт, подходящи за различни среди и изисквания:

- **stdio**: стандартен вход/и изход, подходящи за локални инструменти и инструменти от командния ред. Прост, но неподходящ за уеб или облачни среди.
- **HTTP+SSE**: Наследеният отдалечен транспорт, остарял в MCP `2025-03-26`
    и заменен със Streamable HTTP. Не го използвайте в нови реализации.
- **Streamable HTTP**: Съвременен транспорт за поточно предаване, базиран на HTTP, който поддържа известия и предлага по-добра мащабируемост. Препоръчва се за повечето производствени и облачни сценарии.

### Таблица за сравнение

Разгледайте таблицата за сравнение по-долу, за да разберете разликите между тези транспортни механизми:

| Транспорт | Състояние | Известия | Типична употреба |
|---|---|---|---|
| stdio | Текущ | Да | Локални подпроцеси |
| HTTP+SSE | Остарял | Да | Наследени отдалечени реализации |
| Streamable HTTP | Текущ | Да | Отдалечени и облачни сървъри |

> **Съвет:** Изборът на подходящ транспорт влияе върху производителността, мащабируемостта и потребителското изживяване. **Streamable HTTP** се препоръчва за съвременни, мащабируеми и готови за облака приложения.

Стандартните транспортни механизми са stdio и Streamable HTTP. HTTP+SSE се среща само в
по-стари примери.

## Поточно предаване: понятия и мотивация

Разбирането на основните понятия и мотиви зад поточното предаване е от съществено значение за реализирането на ефективни системи за комуникация в реално време.

**Поточното предаване** е техника в мрежовото програмиране, която позволява данните да се изпращат и получават на малки, управляеми части или като поредица от събития, вместо да се чака готовността на целия отговор. Това е особено полезно за:

- Големи файлове или набори от данни.
- Актуализации в реално време (напр. чат, индикатори за напредък).
- Продължителни изчисления, при които искате да информирате потребителя за хода им.

Ето какво е важно да знаете за поточното предаване като цяло:

- Данните се доставят постепенно, а не наведнъж.
- Клиентът може да обработва данните при получаването им.
- Намалява възприеманото закъснение и подобрява потребителското изживяване.

### Защо да използвате поточно предаване?

Причините да използвате поточно предаване са следните:

- Потребителите получават обратна връзка веднага, а не чак накрая
- Позволява приложения в реално време и адаптивни потребителски интерфейси
- По-ефективно използване на мрежовите и изчислителните ресурси

### Пример: текущо поточно предаване в MCP и общо HTTP поточно предаване

Примерът на Python използва актуалния MCP. Краткото сравнение с Java WebFlux
по-долу е за общо HTTP поточно предаване, **а не за реализация на MCP**: неговата крайна точка GET
не реализира откриване, инструменти или метаданни на заявките. За цялостни актуални
реализации на MCP за Java използвайте [ръководството за сървър и клиент](solution/java/README.md),
което отчита напредъка по време на `calculate` извикване на инструмент.

#### Python

**Сървър (Python с официалното HTTP приложение на MCP):**

```python
"""Stateless MCP Streamable HTTP with request-scoped progress."""

import asyncio

from mcp.server import MCPServer
from mcp.server.mcpserver import Context
from mcp.server.transport_security import TransportSecuritySettings

mcp = MCPServer("File processing")
security = TransportSecuritySettings(
    enable_dns_rebinding_protection=True,
    allowed_hosts=["127.0.0.1:*", "localhost:*"],
    allowed_origins=["http://127.0.0.1:*", "http://localhost:*"],
)


@mcp.tool()
async def process_files(message: str, ctx: Context) -> dict[str, object]:
    """Simulate processing three files and stream increasing progress."""
    files = [f"file_{index}.txt" for index in range(1, 4)]
    for completed, name in enumerate(files, 1):
        await asyncio.sleep(0.05)
        await ctx.report_progress(completed, total=len(files), message=f"Processed {name}")
    return {"files": files, "message": message}


app = mcp.streamable_http_app(
    stateless_http=True, transport_security=security, host="127.0.0.1",
)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)
```

**Клиент (Python с официалния клиент на MCP):**

```python
"""Consume MCP progress on the POST response, without a legacy GET stream."""

import asyncio

from mcp import Client
from mcp.types import DiscoverResult


async def show_progress(progress: float, total: float | None, message: str | None) -> None:
    print(f"{progress}/{total}: {message}")


async def main() -> None:
    async with Client("http://127.0.0.1:8000/mcp", mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        result = await client.call_tool(
            "process_files", {"message": "hello"}, progress_callback=show_progress,
        )
        if result.is_error:
            raise RuntimeError(str(result.content))
        print(result.structured_content)


if __name__ == "__main__":
    asyncio.run(main())
```

Сървърът изпраща три известия за напредъка, преди да върне един цялостен
резултат от инструмента. SDK управлява потока на отговора POST и свързва известията за напредъка
с обратното извикване на заявката. Не са необходими `requests` или зависимост от FastAPI.

#### Java

**Сървър (Java с Spring Boot и Server-Sent Events):**

```java
@RestController
public class CalculatorController {

    @GetMapping(value = "/calculate", produces = MediaType.TEXT_EVENT_STREAM_VALUE)
    public Flux<ServerSentEvent<String>> calculate(@RequestParam double a,
                                                   @RequestParam double b,
                                                   @RequestParam String op) {
        
        double result;
        switch (op) {
            case "add": result = a + b; break;
            case "sub": result = a - b; break;
            case "mul": result = a * b; break;
            case "div": result = b != 0 ? a / b : Double.NaN; break;
            default: result = Double.NaN;
        }

        return Flux.<ServerSentEvent<String>>just(
                    ServerSentEvent.<String>builder()
                        .event("info")
                        .data("Calculating: " + a + " " + op + " " + b)
                        .build(),
                    ServerSentEvent.<String>builder()
                        .event("result")
                        .data(String.valueOf(result))
                        .build()
                )
                .delayElements(Duration.ofSeconds(1));
    }
}
```

**Клиент (Java с WebClient от Spring WebFlux):**

```java
@SpringBootApplication
public class CalculatorClientApplication implements CommandLineRunner {

    private final WebClient client = WebClient.builder()
            .baseUrl("http://localhost:8080")
            .build();

    @Override
    public void run(String... args) {
        client.get()
                .uri(uriBuilder -> uriBuilder
                        .path("/calculate")
                        .queryParam("a", 7)
                        .queryParam("b", 5)
                        .queryParam("op", "mul")
                        .build())
                .accept(MediaType.TEXT_EVENT_STREAM)
                .retrieve()
                .bodyToFlux(String.class)
                .doOnNext(System.out::println)
                .blockLast();
    }
}
```

**Бележки за реализацията на Java:**

- Използва реактивния стек на Spring Boot с `Flux` за поточно предаване
- `ServerSentEvent` осигурява структурирано поточно предаване на събития с типове събития
- `WebClient` с `bodyToFlux()` позволява реактивна обработка на потока
- `delayElements()` симулира времето за обработка между събитията
- Събитията могат да имат типове (`info`, `result`) за по-добра обработка от клиента

### Сравнение: класическо поточно предаване и поточно предаване в MCP

Разликите между класическия начин на поточно предаване и начина, по който то работи в MCP, могат да се представят така:

| Функция                | Класическо HTTP поточно предаване         | Поточно предаване в MCP (Известия)      |
|------------------------|-------------------------------|-------------------------------------|
| Основен отговор          | На части                       | Един, в края                      |
| Актуализации на напредъка       | Изпращат се като части от данните           | Изпращат се като известия               |
| Изисквания към клиента    | Трябва да обработва потока           | Обратно извикване за напредъка в SDK за всяка заявка      |
| Случай на употреба               | Големи файлове, потоци от токени на ИИ | Напредък за конкретна заявка             |

### Препоръки

Избирайте между обща HTTP крайна точка, като Java `/calculate`
примера за сравнение, и MCP според договора с клиента. Общата крайна точка може да е подходяща за
прости потоци от данни; известията за напредъка в MCP помагат да се отчита състоянието на
продължителни извиквания на инструменти, като крайният резултат остава отделен.

## Поточно предаване в MCP

В MCP крайният отговор на инструмента остава цялостен резултат JSON-RPC.
Докато заявката се изпълнява, потокът на отговора може да съдържа
`notifications/progress` съобщения, свързани с токена за напредък на тази заявка.

### Как работи

Основният резултат продължава да се изпраща като един отговор. По време на обработката обаче могат да се изпращат отделни съобщения с известия, които актуализират клиента в реално време. Клиентът трябва да може да обработва и показва тези известия.

### Упражнение: получаване на напредъка за конкретна заявка

Стартирайте [локалния сървър на Python](./solution/python/README.md). Този клиент
използва инструмента от хранилището `process_files` вместо да предполага, че външна
хоствана услуга поддържа актуалната спецификация. Данните не напускат loopback адреса.

При активирана виртуална среда и CPython 3.13.17 инсталирайте SDK:

```sh
python -m pip install "mcp==2.3.0"
```

Запишете това като `progress_client.py` и го стартирайте `python progress_client.py`:

```python
"""Consume MCP progress on the POST response, without a legacy GET stream."""

import asyncio

from mcp import Client
from mcp.types import DiscoverResult


async def show_progress(progress: float, total: float | None, message: str | None) -> None:
    print(f"{progress}/{total}: {message}")


async def main() -> None:
    async with Client("http://127.0.0.1:8000/mcp", mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        result = await client.call_tool(
            "process_files", {"message": "hello"}, progress_callback=show_progress,
        )
        if result.is_error:
            raise RuntimeError(str(result.content))
        print(result.structured_content)


if __name__ == "__main__":
    asyncio.run(main())
```

Очаквайте три нарастващи актуализации на напредъка, последвани от цялостния резултат за файла.
Скриптът проверява `is_error` защото инструментът може да се провали дори когато HTTP заявката е успешна.
Напредъкът принадлежи на този отговор POST; не са необходими постоянна протоколна сесия,
самостоятелен поток GET или идентификатор на сесия.

## Какво е известие?

Казахме „известие“. Какво означава това в контекста на MCP?

Известието е съобщение JSON-RPC, което няма `id` и на което
не се изпраща отговор. MCP използва известия за напредък, отмяна и
други еднопосочни събития.

MCP `2026-07-28` няма ръкостискане при инициализация или
`notifications/initialized`. SDK изпраща метаданните на заявката независимо
при всяка операция.

Ето как изглежда едно известие като JSON съобщение:

```json
{
  "jsonrpc": "2.0",
  "method": "notifications/progress",
  "params": {
    "progressToken": "request-42",
    "progress": 1,
    "total": 3,
    "message": "Processed file 1"
  }
}
```

Клиентът задава токена за напредък в метаданните на иницииращата заявка.
Използвайте обратните извиквания за напредък на SDK, вместо да създавате токени ръчно.
Напредъкът не е извънлентов канал: той принадлежи на активната заявка.
За диагностика използвайте stderr при stdio или структурирана наблюдаемост, например
OpenTelemetry, а не остарялата функция за протоколно регистриране.

## Реализиране на известия в MCP

За да реализирате известия в MCP, трябва да настроите както сървърната, така и клиентската страна за обработка на актуализации в реално време. Така приложението ви може да предоставя незабавна обратна връзка на потребителите при продължителни операции.

### Сървърна страна: изпращане на известия

Нека започнем със сървърната страна. В MCP дефинирате инструменти, които могат да изпращат известия при обработката на заявки. Сървърът използва обекта на контекста (обикновено `ctx`) за изпращане на съобщения до клиента.

#### Python

```python
from mcp.server.mcpserver import Context

@mcp.tool()
async def process_files(message: str, ctx: Context) -> dict[str, object]:
    """Simulate processing three files and stream increasing progress."""
    files = [f"file_{index}.txt" for index in range(1, 4)]
    for completed, name in enumerate(files, 1):
        await asyncio.sleep(0.05)
        await ctx.report_progress(completed, total=len(files), message=f"Processed {name}")
    return {"files": files, "message": message}
```

Инструментът `process_files` отчита напредъка по време на обработката на файловете.
`ctx.report_progress(...)` изпраща `notifications/progress`; той не използва
остарялото обратно извикване за регистриране.

Оставете поточното предаване на HTTP отговорите включено за напредъка и подайте
`progress_callback` при извикване на инструмента. Сървърът от хранилището се стартира така:

```python
# app was built with stateless_http=True and Host/Origin checks.
import uvicorn
uvicorn.run(app, host="127.0.0.1", port=8000)
```

#### .NET

```csharp
using System.ComponentModel;
using ModelContextProtocol;
using ModelContextProtocol.Server;

[McpServerToolType]
public sealed class FileTools
{
    [McpServerTool, Description("A tool that sends progress notifications")]
    public static async Task<string> ProcessFiles(
        string message,
        IProgress<ProgressNotificationValue> progress,
        CancellationToken cancellationToken)
    {
        for (int i = 1; i <= 3; i++)
        {
            progress.Report(new ProgressNotificationValue
            {
                Progress = i,
                Total = 3,
                Message = $"Processing file {i}/3..."
            });
            await Task.Delay(500, cancellationToken);
        }

        return $"Done: {message}";
    }
}
```

В този пример на .NET инструментът `ProcessFiles` е маркиран с атрибута `[McpServerTool]` и изпраща на клиента три известия за напредъка, докато обработва всеки файл. SDK автоматично подава параметъра `IProgress<ProgressNotificationValue>` параметърът автоматично (той не се появява в схемата на входните данни на инструмента), а всяко извикване `progress.Report(...)` изпраща `notifications/progress` съобщение до клиента.

За да разрешите известията в MCP сървъра си на .NET, уверете се, че използвате транспорта Streamable HTTP от пакета `ModelContextProtocol.AspNetCore` :

```csharp
var builder = WebApplication.CreateBuilder(args);
builder.Configuration["AllowedHosts"] = "localhost;127.0.0.1;[::1]";
builder.WebHost.UseUrls("http://127.0.0.1:5000");

builder.Services
    .AddMcpServer()
    .WithHttpTransport(options => options.Stateless = true)
    .WithTools<FileTools>();

var app = builder.Build();
app.Use(async (context, next) =>
{
    var origin = context.Request.Headers.Origin;
    if (origin.Count > 0 &&
        (origin.Count != 1 || !string.Equals(origin[0],
            $"{context.Request.Scheme}://{context.Request.Host}", StringComparison.OrdinalIgnoreCase)))
    {
        context.Response.StatusCode = StatusCodes.Status403Forbidden;
        return;
    }
    await next(context);
});
app.MapMcp("/mcp");
app.Run();
```

### Клиентска страна: получаване на известия

Клиентът трябва да реализира обработчик на съобщения, който обработва и показва известията при получаването им.

#### Python

В [клиентското упражнение](#exercise-consume-request-scoped-progress),
`show_progress` обработва напредъка на извикването. Изричното откриване по протокола регистрира възможностите
на сървъра преди `call_tool`; SDK свързва актуализациите с
иницииращата заявка.

#### .NET

```csharp
using ModelContextProtocol;
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;

var transport = new HttpClientTransport(new()
{
    Endpoint = new Uri("http://127.0.0.1:5000/mcp")
});

await using var client = await McpClient.CreateAsync(transport,
    new McpClientOptions { ProtocolVersion = "2026-07-28" });

// Handle progress notifications as they arrive
var progress = new Progress<ProgressNotificationValue>(p =>
    Console.WriteLine($"NOTIFICATION: {p.Progress}/{p.Total} {p.Message}"));

var result = await client.CallToolAsync(
    "process_files",
    new Dictionary<string, object?> { ["message"] = "hello" },
    progress);

Console.WriteLine(result.Content.OfType<TextContentBlock>().First().Text);
```

В този пример на .NET клиентът подава `IProgress<ProgressNotificationValue>`
обработчик на `CallToolAsync`. SDK добавя токен за напредък към заявката
и насочва съответстващите съобщения `notifications/progress` към този обработчик.
Планирането на обратното извикване може да повлияе на момента, в който се показва изходът. За други типове известия
можете да регистрирате обработчик с `client.RegisterNotificationHandler(...)`.

За Streamable HTTP оставете поточното предаване на отговорите включено и подайте обратно извикване за напредъка
в заявката. stdio също поддържа известия.

## Известия за напредъка и сценарии

В този раздел се обяснява концепцията за известията за напредък в MCP, значението им и начинът за реализирането им чрез Streamable HTTP. Ще намерите и практическо задание, което ще затвърди знанията ви.

Известията за напредъка са съобщения в реално време, изпращани от сървъра до клиента по време на продължителни операции. Вместо да чака приключването на целия процес, сървърът непрекъснато уведомява клиента за текущото състояние. Това повишава прозрачността и подобрява потребителското изживяване, а също улеснява отстраняването на грешки.

**Пример:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### Как да реализирате известия за напредъка

Ето как можете да реализирате известия за напредъка в MCP:

- **На сървъра:** Използвайте `ctx.report_progress(progress, total, message)` при
  обработката на всеки елемент, преди да върнете крайния резултат.
- **На клиента:** Реализирайте обработчик на съобщения, който слуша за известията и ги показва при получаването им. Този обработчик различава известията от крайния резултат.

Упражнението [включва](#exercise-consume-request-scoped-progress) цялостен клиент на Python и връзка към неговия сървър.
Клиент на Python и връзка към неговия сървър.

## Съображения за сигурността

Сигурността трябва да бъде основен приоритет при реализирането на всеки сървър, особено при използването на HTTP базирани транспортни механизми като Streamable HTTP в MCP.

При реализирането на MCP сървъри с HTTP базирани транспортни механизми сигурността е от първостепенно значение и изисква внимателно разглеждане на различните вектори на атака и защитни механизми.

### Общ преглед

Сигурността е от критично значение при предоставянето на достъп до MCP сървъри през HTTP. Streamable HTTP създава нови повърхности за атака и изисква внимателно конфигуриране.

Ето някои ключови съображения за сигурността:

- **Проверка на Host и Origin**: Проверявайте HTTP host и всяка `Origin`
  заглавка, както изисква транспортът, за да помогнете за защитата срещу DNS rebinding.
  Проверките на Origin не са удостоверяване; клиенти извън браузъра могат да пропуснат тази заглавка.
- **Обвързване към loopback адрес**: За локална разработка обвържете се с loopback адрес
  например `127.0.0.1` а не с публичен интерфейс.
- **Удостоверяване**: Реализирайте удостоверяване (напр. API ключове, OAuth) за производствени внедрявания.
- **CORS**: Конфигурирайте споделянето на ресурси между различни източници (CORS) с правила за ограничаване на достъпа.
- **HTTPS**: Използвайте HTTPS в производствена среда, за да шифровате трафика.

### Най-добри практики

Освен това, ето някои най-добри практики, които да следвате при защитата на MCP сървъра си за поточно предаване:

- Никога не се доверявайте на входящи заявки, без да ги проверите.
- Наблюдавайте достъпа и грешките, без да регистрирате идентификационни данни или чувствителни входни данни.
- Редовно актуализирайте зависимостите, за да прилагате корекции за уязвимости в сигурността.

### Предизвикателства

При осигуряването на сигурността на MCP сървъри за поточно предаване ще се сблъскате с някои предизвикателства:

- Намиране на баланс между сигурността и лекотата на разработка
- Осигуряване на съвместимост с различни клиентски среди

## Мигриране от SSE към Streamable HTTP

За приложенията, използващи наследения транспорт HTTP+SSE, мигрирайте към Streamable
HTTP. Събитията, изпращани от сървъра (SSE) остават формат за отговор в рамките на Streamable HTTP.

### Защо да надстроите?

Използвайте съвременния Streamable HTTP за отдалечени MCP сървъри. SSE все още може да кодира
напредъка в POST отговор; това не е причина да запазвате остарелия
самостоятелен транспорт HTTP+SSE или протоколна сесия.

### Стъпки за миграция

Ето как да мигрирате от HTTP+SSE към Streamable HTTP:

- **Актуализирайте сървъра** до приложението HTTP без състояние, показано в решението, включено в хранилището.
- **Фиксирайте версията на клиента** към `2026-07-28` и изрично откривайте реалните възможности.
- **Прикачете callback за напредъка** към всяко дълго изпълняващо се извикване на инструмент.
- **Проверете wire-протокола**: метаданните на заявката, заглавките за маршрутизиране, пълните резултати,
  грешките за неподдържана версия и проверките на Host/и Origin.

### Поддържане на съвместимост

Тези примери отхвърлят наследеното договаряне, вместо безшумно да преминат към по-стара версия.
Мигрирайте клиентите и сървърите заедно. Ако е необходима отделна крайна точка за
съвместимост в продукционна среда, изолирайте я и документирайте оттеглянето ѝ; тя не е част
от тези примери, съответстващи на текущата спецификация.

### Предизвикателства

Уверете се, че сте взели предвид следните предизвикателства по време на миграцията:

- Уверяване, че всички клиенти са актуализирани
- Обработка на разликите в доставянето на известия

### Задание: Създайте свое собствено приложение за поточно предаване на MCP

**Сценарий:**
Създайте MCP сървър и клиент, при които сървърът обработва списък с елементи (например файлове или документи) и изпраща известие за всеки обработен елемент. Клиентът трябва да показва всяко известие при получаването му.

**Стъпки:**

1. Реализирайте инструмент на сървъра, който обработва списък и изпраща известия за всеки елемент.
2. Реализирайте клиент с callback за напредъка за всяко извикване, за да показва актуализациите.
3. Проверете реализацията си, като стартирате и сървъра, и клиента, и наблюдавате известията.

[Решение](./solution/README.md)

## Обобщение

Streamable HTTP изпраща самостоятелни заявки и може да връща известия за напредъка
докато заявката се изпълнява. Примерите с локален loopback изискват
допълнителни мерки за сигурност, преди да бъдат внедрени отдалечено.

## Проверете разбирането си

Къде пристигат известията за напредъка, обхванати от заявката? В потока на отговора
за заявката, която ги е породила, преди окончателния ѝ отговор.

## Допълнителни материали и следващи стъпки

За да продължите с поточното предаване в MCP и да разширите знанията си, този раздел предлага допълнителни ресурси и препоръчани следващи стъпки за създаване на по-усъвършенствани приложения.

### Допълнителни материали

- [Microsoft: Прочитане на потоци от HTTP отговори в .NET](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: Събития, изпращани от сървъра (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: CORS в ASP.NET Core](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: Поточни заявки](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### Какво следва?

- Опитайте да създадете по-усъвършенствани MCP инструменти, които използват поточно предаване за анализи в реално време, чат или съвместно редактиране.
- Проучете интегрирането на поточното предаване в MCP с frontend рамки (React, Vue и др.) за актуализации на потребителския интерфейс в реално време.
- Следващо: [Отстраняване на грешки с MCP Inspector](../13-mcp-inspector/README.md).
- По избор: [Използвайте Microsoft Foundry Toolkit](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->