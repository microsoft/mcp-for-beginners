# Потоковий HTTP із Model Context Protocol (MCP)

Цей урок присвячено [специфікації MCP від 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Рівень:** Початковий. **Орієнтовний час:** 45–90 хвилин, без урахування налаштування.
**Необхідні знання:** [Транспорт stdio](../05-stdio-server/README.md) і
базове знайомство з HTTP.

**Послідовність:** [Попередній: транспорт stdio](../05-stdio-server/README.md) |
[Наступний: MCP Inspector](../13-mcp-inspector/README.md).

У цьому уроці розглядається потокова передача даних за допомогою Streamable HTTP. У локальних прикладах використовується
HTTP через loopback; для віддаленого розгортання потрібні HTTPS і належна авторизація
та мережеві засоби контролю. Ви ознайомитеся з транспортами, сповіщеннями про перебіг виконання та
переходом зі старішого транспорту HTTP+SSE.

## Чого ви навчитеся

- Обирати між stdio та Streamable HTTP для розгортання.
- Пояснювати сповіщення про перебіг виконання, прив’язані до запиту.
- Запускати локальний HTTP-приклад і визначати засоби контролю, потрібні для віддаленого розгортання.

> [!NOTE]
> Перевірені рішення розраховані на **специфікацію MCP `2026-07-28`**.
> Сучасні запити Streamable HTTP є самодостатніми
> POST-запити з `MCP-Protocol-Version` і `Mcp-Method` заголовками, а також
> `Mcp-Name` за потреби. Дивіться
> [Що змінилося в MCP: специфікація від 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md)
> перш ніж використовувати ці приклади в новій реалізації.

## Транспортні механізми та потокова передача даних у MCP

У цьому розділі розглядаються різні транспортні механізми, доступні в MCP, та їхня роль у забезпеченні потокової передачі даних для обміну інформацією між клієнтами й серверами в реальному часі.

### Що таке транспортний механізм?

Транспортний механізм визначає спосіб обміну даними між клієнтом і сервером. MCP підтримує кілька типів транспортів для різних середовищ і вимог:

- **stdio**: Стандартний ввід/і вивід, підходить для локальних інструментів і інструментів командного рядка. Простий, але не підходить для вебу чи хмарних середовищ.
- **HTTP+SSE**: Застарілий віддалений транспорт, позначений як застарілий у MCP `2025-03-26`
    і замінений на Streamable HTTP. Не використовуйте його в нових реалізаціях.
- **Streamable HTTP**: Сучасний транспорт потокової передачі на основі HTTP, який підтримує сповіщення та краще масштабується. Рекомендований для більшості виробничих і хмарних сценаріїв.

### Порівняльна таблиця

Перегляньте наведену нижче порівняльну таблицю, щоб зрозуміти відмінності між цими транспортними механізмами:

| Транспорт | Статус | Сповіщення | Типове використання |
|---|---|---|---|
| stdio | Поточний | Так | Локальні підпроцеси |
| HTTP+SSE | Застарілий | Так | Застарілі віддалені реалізації |
| Streamable HTTP | Поточний | Так | Віддалені та хмарні сервери |

> **Порада:** Вибір транспорту впливає на продуктивність, масштабованість і взаємодію з користувачем. **Streamable HTTP** рекомендований для сучасних, масштабованих і готових до хмари застосунків.

Стандартні транспорти — це stdio і Streamable HTTP. HTTP+SSE трапляється лише
у старіших прикладах.

## Потокова передача: поняття та призначення

Розуміння основних понять і причин використання потокової передачі даних необхідне для реалізації ефективних систем обміну інформацією в реальному часі.

**Потокова передача** — це метод мережевого програмування, який дає змогу надсилати й отримувати дані невеликими зручними для обробки частинами або послідовністю подій, замість очікування готовності всієї відповіді. Це особливо корисно для:

- великих файлів або наборів даних.
- Оновлень у реальному часі (наприклад, чату, індикаторів виконання).
- Тривалих обчислень, під час яких потрібно інформувати користувача про перебіг роботи.

Ось що потрібно знати про потокову передачу на високому рівні:

- Дані надходять поступово, а не всі одразу.
- Клієнт може обробляти дані в міру їх надходження.
- Зменшується суб’єктивне очікування та покращується взаємодія з користувачем.

### Навіщо використовувати потокову передачу?

Причини використання потокової передачі такі:

- Користувачі отримують відгук одразу, а не лише наприкінці
- Забезпечує роботу застосунків у реальному часі та чутливих інтерфейсів
- Ефективніше використання мережевих і обчислювальних ресурсів

### Приклад: потокова передача MCP і звичайного HTTP

У прикладі Python використовується актуальний MCP. Коротке порівняння Java WebFlux
нижче стосується звичайного HTTP, **а не реалізації MCP**: його кінцева точка GET
не реалізує виявлення, інструменти чи метадані запиту. Щоб отримати повноцінні актуальні
реалізації MCP для Java, скористайтеся [посібником із сервера та клієнта](solution/java/README.md),
який повідомляє про перебіг виконання під час `calculate` виклику інструмента.

#### Python

**Сервер (Python із використанням офіційного HTTP-застосунку MCP):**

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

**Клієнт (Python із використанням офіційного клієнта MCP):**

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

Сервер надсилає три сповіщення про перебіг виконання, перш ніж повернути один повний
результат інструмента. SDK керує потоком відповіді POST і пов’язує сповіщення про перебіг
із зворотним викликом. Залежність від `requests` чи FastAPI не потрібна.

#### Java

**Сервер (Java із використанням Spring Boot і Server-Sent Events):**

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

**Клієнт (Java із використанням Spring WebFlux WebClient):**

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

**Примітки щодо реалізації Java:**

- Використовує реактивний стек Spring Boot із `Flux` для потокової передачі
- `ServerSentEvent` забезпечує структуровану потокову передачу подій із типами подій
- `WebClient` за допомогою `bodyToFlux()` дає змогу реактивно споживати потік
- `delayElements()` імітує час обробки між подіями
- Подіям можна призначати типи (`info`, `result`) для кращої обробки на клієнті

### Порівняння: класична потокова передача та потокова передача MCP

Відмінності між класичним способом потокової передачі та її роботою в MCP можна показати так:

| Функція                | Класичний HTTP-потік         | Потокова передача MCP (Сповіщення)      |
|------------------------|-------------------------------|-------------------------------------|
| Основна відповідь          | Фрагментована                       | Єдина, наприкінці                      |
| Оновлення перебігу виконання       | Надсилаються як фрагменти даних           | Надсилаються як сповіщення               |
| Вимоги до клієнта    | Має обробляти потік           | Зворотний виклик перебігу виконання SDK для кожного запиту      |
| Випадок використання               | Великі файли, потоки токенів ШІ | Перебіг виконання в межах запиту             |

### Рекомендації

Обирайте між звичайною кінцевою точкою HTTP, як-от у порівняльному прикладі Java, `/calculate`
та MCP відповідно до контракту клієнта. Звичайна кінцева точка може підійти для
простих потоків даних; сповіщення MCP про перебіг виконання допомагають повідомляти про стан
тривалих викликів інструментів, залишаючи остаточний результат окремим.

## Потокова передача в MCP

У MCP остаточна відповідь інструмента залишається повним результатом JSON-RPC.
Поки виконується запит, його потік відповіді може містити
`notifications/progress` повідомлення, пов’язані з токеном перебігу виконання цього запиту.

### Як це працює

Основний результат і далі надсилається як одна відповідь. Однак під час обробки можна надсилати окремі повідомлення зі сповіщеннями, щоб оновлювати клієнт у реальному часі. Клієнт має вміти обробляти й відображати ці сповіщення.

### Вправа: отримання сповіщень про перебіг виконання запиту

Запустіть [локальний сервер Python](./solution/python/README.md). Цей клієнт
використовує наявний у репозиторії `process_files` інструмент, а не припускає, що зовнішній
розміщений сервіс підтримує актуальну специфікацію. Дані не залишають loopback.

Увімкнувши віртуальне середовище з CPython 3.13.17, установіть SDK:

```sh
python -m pip install "mcp==2.3.0"
```

Збережіть це як `progress_client.py` і запустіть `python progress_client.py`:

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

Очікуйте три послідовні оновлення перебігу виконання, а потім повний результат роботи з файлом.
Скрипт перевіряє `is_error` оскільки інструмент може завершитися помилкою, навіть якщо HTTP працює.
Перебіг виконання належить до цієї відповіді POST; постійний сеанс протоколу,
окремий потік GET чи ідентифікатор сеансу не потрібні.

## Що таке сповіщення?

Ми згадали «сповіщення» — що це означає в контексті MCP?

Сповіщення — це повідомлення JSON-RPC, яке не має `id` і не
отримує відповіді. MCP використовує сповіщення для перебігу виконання, скасування та
інших односторонніх подій.

MCP `2026-07-28` не має рукостискання ініціалізації чи
`notifications/initialized`. SDK надсилає метадані запиту окремо
для кожної операції.

Сповіщення у форматі JSON виглядає так:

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

Клієнт передає токен перебігу виконання в метаданих запиту, що ініціює операцію.
Використовуйте зворотні виклики перебігу виконання SDK замість створення токенів вручну.
Перебіг виконання — це не позасмуговий канал: він належить до активного запиту.
Для діагностики використовуйте stderr зі stdio або структуровані засоби спостережуваності, як-от
OpenTelemetry, а не застарілу функцію протоколу Logging.

## Реалізація сповіщень у MCP

Щоб реалізувати сповіщення в MCP, потрібно налаштувати обробку оновлень у реальному часі як на сервері, так і на клієнті. Це дає змогу застосунку надавати користувачам негайний відгук під час тривалих операцій.

### Серверна частина: надсилання сповіщень

Почнімо із серверної частини. У MCP визначають інструменти, які можуть надсилати сповіщення під час обробки запитів. Сервер використовує об’єкт контексту (зазвичай `ctx`) для надсилання повідомлень клієнту.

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

Інструмент `process_files` повідомляє про перебіг виконання під час обробки файлів.
`ctx.report_progress(...)` надсилає `notifications/progress`; він не використовує
застарілий зворотний виклик журналювання.

Для сповіщень залиште потокову передачу HTTP-відповіді ввімкненою та передайте
`progress_callback` під час виклику інструмента. Сервер із репозиторію запускається так:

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

У цьому прикладі .NET інструмент `ProcessFiles` позначено атрибутом `[McpServerTool]` і він надсилає клієнту три сповіщення про перебіг виконання під час обробки кожного файла. SDK автоматично передає параметр `IProgress<ProgressNotificationValue>` автоматично (він не з’являється в схемі вхідних даних інструмента), а кожен виклик `progress.Report(...)` надсилає клієнту повідомлення `notifications/progress` .

Щоб увімкнути сповіщення на сервері MCP для .NET, переконайтеся, що використовуєте транспорт Streamable HTTP із пакета `ModelContextProtocol.AspNetCore` :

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

### Клієнтська частина: отримання сповіщень

Клієнт має реалізувати обробник повідомлень, щоб обробляти й відображати сповіщення в міру їх надходження.

#### Python

У [клієнті вправи](#exercise-consume-request-scoped-progress),
`show_progress` обробляє перебіг виконання виклику. Явне виявлення через протокол встановлює можливості
сервера перед `call_tool`; SDK пов’язує оновлення з
запитом, що ініціює операцію.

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

У цьому прикладі .NET клієнт передає `IProgress<ProgressNotificationValue>`
обробник до `CallToolAsync`. SDK додає токен перебігу виконання до запиту
і спрямовує відповідні `notifications/progress` повідомлення цьому обробнику.
Планування зворотних викликів може впливати на час появи виводу. Для інших типів сповіщень
можна зареєструвати обробник за допомогою `client.RegisterNotificationHandler(...)`.

Для Streamable HTTP залиште потокову передачу відповіді ввімкненою та надайте
зворотний виклик перебігу виконання для запиту. Stdio також підтримує сповіщення.

## Сповіщення про перебіг виконання та сценарії

У цьому розділі пояснюється поняття сповіщень про перебіг виконання в MCP, їхня важливість і способи реалізації за допомогою Streamable HTTP. Також ви знайдете практичне завдання, щоб закріпити знання.

Сповіщення про перебіг виконання — це повідомлення в реальному часі, які сервер надсилає клієнту під час тривалих операцій. Замість очікування завершення всього процесу сервер повідомляє клієнту про поточний стан. Це підвищує прозорість і зручність для користувачів та спрощує налагодження.

**Приклад:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### Як реалізувати сповіщення про перебіг виконання

Ось як можна реалізувати сповіщення про перебіг виконання в MCP:

- **На сервері:** Використовуйте `ctx.report_progress(progress, total, message)` коли
  обробляється кожен елемент, перш ніж повернути остаточний результат.
- **На клієнті:** Реалізуйте обробник повідомлень, який відстежує сповіщення й відображає їх у міру надходження. Цей обробник розрізняє сповіщення та остаточний результат.

Вправа [містить](#exercise-consume-request-scoped-progress) повноцінний клієнт Python і посилання на його сервер.
та посилання на його сервер.

## Питання безпеки

Безпека має бути найвищим пріоритетом під час реалізації будь-якого сервера, особливо при використанні транспортів на основі HTTP, як-от Streamable HTTP у MCP.

Під час реалізації серверів MCP із транспортами на основі HTTP безпека стає надзвичайно важливим питанням, що вимагає уважного врахування різних векторів атак і механізмів захисту.

### Огляд

Безпека критично важлива, коли сервери MCP доступні через HTTP. Streamable HTTP створює нові поверхні атаки й потребує ретельного налаштування.

Ось кілька ключових міркувань щодо безпеки:

- **Перевірка Host і Origin**: Перевіряйте HTTP-хост і будь-який `Origin`
  заголовок, як того вимагає транспорт, щоб захиститися від атак повторного прив’язування DNS.
  Перевірки Origin — це не автентифікація; небраузерні клієнти можуть не передавати цей заголовок.
- **Прив’язування до loopback**: Для локальної розробки прив’язуйтеся до loopback-адреси
  наприклад, `127.0.0.1` а не до загальнодоступного інтерфейсу.
- **Автентифікація**: Налаштуйте автентифікацію (наприклад, ключі API чи OAuth) для виробничих розгортань.
- **CORS**: Налаштуйте спільне використання ресурсів між джерелами (CORS) політики, щоб обмежити доступ.
- **HTTPS**: У виробничому середовищі використовуйте HTTPS для шифрування трафіку.

### Рекомендації

Крім того, під час налаштування безпеки потокового сервера MCP дотримуйтеся таких рекомендацій:

- Ніколи не довіряйте вхідним запитам без перевірки.
- Відстежуйте доступ і помилки, не записуючи облікові дані чи конфіденційні вхідні дані.
- Регулярно оновлюйте залежності, щоб усувати вразливості системи безпеки.

### Складнощі

Під час реалізації безпеки потокових серверів MCP ви зіткнетеся з такими складнощами:

- Збалансувати безпеку та простоту розробки
- Забезпечити сумісність із різними клієнтськими середовищами

## Перехід із SSE на Streamable HTTP

Для застосунків, що використовують застарілий транспорт HTTP+SSE, перейдіть на Streamable
HTTP. Події, надіслані сервером ((SSE)) залишаються форматом відповіді в Streamable HTTP.

### Навіщо оновлюватися?

Використовуйте сучасний Streamable HTTP для віддалених серверів MCP. SSE і далі може передавати
сповіщення про перебіг виконання у відповіді на POST; це не причина зберігати застарілий
окремий транспорт HTTP+SSE або сеанс протоколу.

### Кроки міграції

Ось як перейти з HTTP+SSE на Streamable HTTP:

- **Оновіть сервер** до stateless HTTP-застосунку, наведеного в перевіреному рішенні.
- **Закріпіть клієнт** на `2026-07-28` і явно виявляйте фактичні можливості.
- **Додайте зворотний виклик для сповіщень про перебіг виконання** до кожного тривалого виклику інструмента.
- **Перевірте контракт обміну даними**: метадані запиту, заголовки маршрутизації, повні результати,
  помилки непідтримуваної версії та перевірки заголовка Host/і Origin.

### Підтримка сумісності

Ці приклади відхиляють узгодження застарілої версії замість непомітного переходу на неї.
Оновлюйте клієнти й сервери одночасно. Якщо потрібна окрема кінцева точка сумісності
для робочого середовища, ізолюйте її та задокументуйте термін її виведення з експлуатації; вона не є частиною
цих прикладів, що відповідають поточній специфікації.

### Завдання

Під час міграції обов’язково розв’яжіть такі завдання:

- Переконайтеся, що всі клієнти оновлено
- Опрацюйте відмінності в доставці сповіщень

### Завдання: створіть власний потоковий застосунок MCP

**Сценарій:**
Створіть сервер MCP і клієнт, у якому сервер обробляє список елементів (наприклад, файлів або документів) і надсилає сповіщення про кожен оброблений елемент. Клієнт має відображати кожне сповіщення одразу після його надходження.

**Кроки:**

1. Створіть інструмент сервера, який обробляє список і надсилає сповіщення про кожен елемент.
2. Створіть клієнт зі зворотним викликом для сповіщень про перебіг виконання окремо для кожного виклику, щоб відображати оновлення.
3. Перевірте реалізацію, запустивши сервер і клієнт та спостерігаючи за сповіщеннями.

[Рішення](./solution/README.md)

## Підсумок

Streamable HTTP надсилає самодостатні запити й може повертати сповіщення
про перебіг виконання під час обробки запиту. Для прикладів із локальним loopback
перед розгортанням для віддаленого доступу потрібні додаткові засоби безпеки.

## Перевірте свої знання

Куди надходять сповіщення про перебіг виконання, пов’язані із запитом? У потік відповіді
на запит, під час обробки якого їх було створено, перед остаточною відповіддю.

## Додаткові матеріали та подальші кроки

Щоб продовжити знайомство з потоковою передачею MCP і поглибити знання, у цьому розділі наведено додаткові ресурси та запропоновано подальші кроки для створення складніших застосунків.

### Додаткові матеріали

- [Microsoft: читання потоків HTTP-відповідей у .NET](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: події, надіслані сервером (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: CORS в ASP.NET Core](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: потокові запити](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### Що далі?

- Спробуйте створити складніші інструменти MCP, які використовують потокову передачу для аналітики в реальному часі, чату або спільного редагування.
- Дослідіть інтеграцію потокової передачі MCP з фронтенд-фреймворками (React, Vue тощо) для оновлення інтерфейсу в реальному часі.
- Далі: [Налагодження за допомогою MCP Inspector](../13-mcp-inspector/README.md).
- Додатково: [Використайте Microsoft Foundry Toolkit](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->