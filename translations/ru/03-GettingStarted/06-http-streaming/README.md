# Потоковый HTTP с протоколом Model Context Protocol (MCP)

Этот урок рассчитан на [спецификацию MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Уровень:** Начальный. **Оценка времени:** 45–90 минут, без учёта настройки.
**Предварительные знания:** [транспорт stdio](../05-stdio-server/README.md) и
базовое знакомство с HTTP.

**Маршрут:** [Предыдущий: транспорт stdio](../05-stdio-server/README.md) |
[Следующий: MCP Inspector](../13-mcp-inspector/README.md).

В этом уроке рассматривается потоковая передача данных с помощью Streamable HTTP. В локальных примерах используется
HTTP через loopback; для удалённого развёртывания необходимы HTTPS и соответствующая авторизация
и сетевые средства защиты. Вы изучите транспортные механизмы, уведомления о ходе выполнения и
переход со старого транспорта HTTP+SSE.

## Чему вы научитесь

- Выбирать между stdio и Streamable HTTP для развёртывания.
- Объяснять уведомления о ходе выполнения, привязанные к запросу.
- Запускать локальный пример HTTP и определять необходимые средства защиты для удалённого развёртывания.

> [!NOTE]
> Проверенные решения рассчитаны на **спецификацию MCP `2026-07-28`**.
> Современные запросы Streamable HTTP являются самодостаточными
> POST-запросы с заголовками `MCP-Protocol-Version` и `Mcp-Method` а также
> `Mcp-Name` при необходимости. См.
> [Что изменилось в MCP: спецификация от 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md)
> прежде чем использовать эти примеры в новой реализации.

## Транспортные механизмы и потоковая передача данных в MCP

В этом разделе рассматриваются различные транспортные механизмы, доступные в MCP, и их роль в обеспечении потоковой передачи данных для обмена в реальном времени между клиентами и серверами.

### Что такое транспортный механизм?

Транспортный механизм определяет способ обмена данными между клиентом и сервером. MCP поддерживает несколько типов транспорта для различных сред и требований:

- **stdio**: Стандартные потоки ввода/и вывода, подходят для локальных инструментов и инструментов командной строки. Просты, но не подходят для веб-среды и облака.
- **HTTP+SSE**: Устаревший удалённый транспорт, объявленный устаревшим в MCP `2025-03-26`
    и заменённый на Streamable HTTP. Не используйте его в новых реализациях.
- **Streamable HTTP**: Современный транспорт потоковой передачи на основе HTTP, поддерживающий уведомления и обеспечивающий лучшую масштабируемость. Рекомендуется для большинства производственных и облачных сценариев.

### Таблица сравнения

Ознакомьтесь с таблицей ниже, чтобы понять различия между этими транспортными механизмами:

| Транспорт | Статус | Уведомления | Типичное применение |
|---|---|---|---|
| stdio | Текущий | Да | Локальные подпроцессы |
| HTTP+SSE | Устарел | Да | Устаревшие удалённые реализации |
| Streamable HTTP | Текущий | Да | Удалённые и облачные серверы |

> **Совет:** Выбор подходящего транспорта влияет на производительность, масштабируемость и удобство использования. **Streamable HTTP** рекомендуется для современных, масштабируемых и готовых к работе в облаке приложений.

Стандартные транспорты — stdio и Streamable HTTP. HTTP+SSE встречается только в
старых примерах.

## Потоковая передача данных: понятия и мотивация

Чтобы эффективно реализовать системы обмена данными в реальном времени, важно понимать основные понятия и причины использования потоковой передачи данных.

**Потоковая передача данных** — это метод сетевого программирования, позволяющий отправлять и получать данные небольшими, удобными для обработки фрагментами или последовательностью событий, не дожидаясь готовности всего ответа. Это особенно полезно для:

- Больших файлов или наборов данных.
- Обновлений в реальном времени (например, чатов и индикаторов выполнения).
- Длительных вычислений, во время которых важно информировать пользователя о ходе выполнения.

Вот что нужно знать о потоковой передаче данных в общих чертах:

- Данные поступают постепенно, а не все сразу.
- Клиент может обрабатывать данные по мере их поступления.
- Это сокращает воспринимаемую задержку и улучшает пользовательский опыт.

### Зачем использовать потоковую передачу данных?

Вот причины использовать потоковую передачу данных:

- Пользователи получают обратную связь сразу, а не только в конце
- Она обеспечивает работу приложений реального времени и отзывчивых пользовательских интерфейсов
- Более эффективное использование сетевых и вычислительных ресурсов

### Пример: потоковая передача в современном MCP и обычном HTTP

В примере на Python используется современный MCP. Краткое сравнение с Java WebFlux
ниже посвящено обычному HTTP, **а не реализации MCP**: его конечная точка GET
не реализует обнаружение, инструменты и метаданные запроса. Для полноценных современных
реализаций MCP на Java используйте руководство по [серверу и клиенту](solution/java/README.md),
который сообщает о ходе выполнения `calculate` вызова инструмента.

#### Python

**Сервер (Python с официальным HTTP-приложением MCP):**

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

**Клиент (Python с официальным клиентом MCP):**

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

Сервер отправляет три уведомления о ходе выполнения, прежде чем вернуть единый полный
результат инструмента. SDK управляет потоком ответа POST и связывает уведомления о ходе выполнения
с обратным вызовом этого вызова. Зависимость от `requests` или FastAPI не требуется.

#### Java

**Сервер (Java с Spring Boot и Server-Sent Events):**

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

**Клиент (Java с Spring WebFlux WebClient):**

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

**Примечания по реализации на Java:**

- Используется реактивный стек Spring Boot с `Flux` для потоковой передачи
- `ServerSentEvent` обеспечивает структурированную потоковую передачу событий с типами событий
- `WebClient` с помощью `bodyToFlux()` обеспечивает реактивную потоковую обработку
- `delayElements()` имитирует время обработки между событиями
- События могут иметь типы (`info`, `result`) для более удобной обработки клиентом

### Сравнение: обычная потоковая передача и потоковая передача в MCP

Различия между обычной потоковой передачей данных и её работой в MCP можно представить следующим образом:

| Характеристика                | Обычная потоковая передача HTTP         | Потоковая передача в MCP (Уведомления)      |
|------------------------|-------------------------------|-------------------------------------|
| Основной ответ          | Фрагментированный                       | Единый, в конце                      |
| Обновления хода выполнения       | Передаются как фрагменты данных           | Передаются как уведомления               |
| Требования к клиенту    | Должен обрабатывать поток           | Обратный вызов хода выполнения SDK для каждого запроса      |
| Применение               | Большие файлы, потоки токенов ИИ | Ход выполнения, привязанный к запросу             |

### Рекомендации

Выбирайте обычную конечную точку HTTP, например `/calculate`
пример для Java, или MCP в зависимости от контракта клиента. Обычная конечная точка может подойти
для простых потоков данных; уведомления о ходе выполнения в MCP помогают сообщать о состоянии
длительных вызовов инструментов, не смешивая их с итоговым результатом.

## Потоковая передача данных в MCP

В MCP итоговый ответ инструмента остаётся полным результатом JSON-RPC.
Пока выполняется запрос, его поток ответа может передавать
`notifications/progress` сообщения, связанные с токеном хода выполнения этого запроса.

### Как это работает

Основной результат по-прежнему отправляется в виде единого ответа. Однако во время обработки отдельными сообщениями можно передавать уведомления, обновляя информацию на клиенте в реальном времени. Клиент должен уметь обрабатывать и отображать эти уведомления.

### Упражнение: обработка хода выполнения, привязанного к запросу

Запустите [локальный сервер Python](./solution/python/README.md). Этот клиент
использует включённый в репозиторий `process_files` инструмент, а не предполагает, что внешний
хостинг поддерживает текущую спецификацию. Данные не покидают loopback.

Активировав виртуальное окружение на CPython 3.13.17, установите SDK:

```sh
python -m pip install "mcp==2.3.0"
```

Сохраните это как `progress_client.py` и запустите `python progress_client.py`:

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

Ожидайте три последовательно увеличивающихся обновления хода выполнения, а затем полный результат работы с файлом.
Скрипт проверяет `is_error` поскольку вызов инструмента может завершиться с ошибкой, даже если HTTP-запрос выполнен успешно.
Ход выполнения относится к этому ответу POST; постоянный сеанс протокола,
отдельный поток GET или идентификатор сеанса не нужны.

## Что такое уведомление?

Мы сказали «уведомление». Что это значит в контексте MCP?

Уведомление — это сообщение JSON-RPC, у которого нет `id` и на которое не
приходит ответ. MCP использует уведомления для передачи сведений о ходе выполнения, отмене и
других односторонних событиях.

В MCP `2026-07-28` нет рукопожатия инициализации или
`notifications/initialized`. SDK отправляет метаданные запроса отдельно
для каждой операции.

Уведомление выглядит как JSON-сообщение следующего вида:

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

Клиент передаёт токен хода выполнения в метаданных исходного запроса.
Используйте обратные вызовы хода выполнения SDK, а не создавайте токены вручную.
Ход выполнения — не внеполосный канал: он относится к активному запросу.
Для диагностики используйте stderr с stdio или структурированную систему наблюдаемости, например
OpenTelemetry, а не устаревшую функцию журналирования протокола.

## Реализация уведомлений в MCP

Чтобы реализовать уведомления в MCP, необходимо настроить обработку обновлений в реальном времени как на стороне сервера, так и на стороне клиента. Это позволяет приложению сразу информировать пользователей о ходе длительных операций.

### Сторона сервера: отправка уведомлений

Начнём со стороны сервера. В MCP можно определить инструменты, отправляющие уведомления во время обработки запросов. Сервер использует объект контекста (обычно `ctx`) для отправки сообщений клиенту.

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

Инструмент `process_files` сообщает о ходе обработки файлов.
`ctx.report_progress(...)` отправляет `notifications/progress`; он не использует
устаревший обратный вызов журналирования.

Для передачи информации о ходе выполнения оставьте потоковую передачу HTTP-ответа включённой и укажите
`progress_callback` при вызове инструмента. Сервер из репозитория запускается так:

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

В этом примере для .NET инструмент `ProcessFiles` помечен атрибутом `[McpServerTool]` и отправляет клиенту три уведомления о ходе выполнения, обрабатывая каждый файл. SDK автоматически внедряет параметр `IProgress<ProgressNotificationValue>` параметр (он не отображается в схеме входных данных инструмента), и каждый `progress.Report(...)` вызов отправляет клиенту сообщение `notifications/progress` .

Чтобы включить уведомления на сервере MCP для .NET, убедитесь, что используется транспорт Streamable HTTP из пакета `ModelContextProtocol.AspNetCore` :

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

### Сторона клиента: получение уведомлений

Клиент должен реализовать обработчик сообщений, который обрабатывает и отображает уведомления по мере их поступления.

#### Python

В [клиенте упражнения](#exercise-consume-request-scoped-progress),
`show_progress` обрабатывает ход выполнения вызова. Явное обнаружение по протоколу устанавливает возможности
сервера до `call_tool`; SDK связывает обновления с
исходным запросом.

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

В этом примере для .NET клиент передаёт обработчик `IProgress<ProgressNotificationValue>`
в `CallToolAsync`. SDK добавляет к запросу токен хода выполнения
и перенаправляет соответствующие `notifications/progress` сообщения этому обработчику.
Планирование обратных вызовов может влиять на время вывода. Для других типов
уведомлений можно зарегистрировать обработчик с помощью `client.RegisterNotificationHandler(...)`.

Для Streamable HTTP оставьте потоковую передачу ответа включённой и укажите
обратный вызов хода выполнения в запросе. Stdio также поддерживает уведомления.

## Уведомления о ходе выполнения и сценарии

В этом разделе объясняется понятие уведомлений о ходе выполнения в MCP, их важность и способы реализации с помощью Streamable HTTP. Также вас ждёт практическое задание для закрепления материала.

Уведомления о ходе выполнения — это сообщения, которые сервер отправляет клиенту в реальном времени во время длительных операций. Вместо того чтобы ждать завершения всего процесса, сервер сообщает клиенту о текущем состоянии. Это повышает прозрачность и удобство использования, а также упрощает отладку.

**Пример:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### Как реализовать уведомления о ходе выполнения

Вот как можно реализовать уведомления о ходе выполнения в MCP:

- **На сервере:** Используйте `ctx.report_progress(progress, total, message)` при обработке каждого элемента, прежде чем вернуть итоговый результат.
  каждого элемента
- **На клиенте:** Реализуйте обработчик сообщений, который прослушивает уведомления и отображает их по мере поступления. Этот обработчик отличает уведомления от итогового результата.

Упражнение [содержит](#exercise-consume-request-scoped-progress) полный пример и ссылку на его сервер на Python.
клиент на Python

## Вопросы безопасности

Безопасность должна быть главным приоритетом при реализации любого сервера, особенно при использовании транспортов на основе HTTP, таких как Streamable HTTP в MCP.

При реализации серверов MCP с транспортами на основе HTTP безопасность становится первостепенной задачей, требующей внимательного отношения к различным векторам атак и механизмам защиты.

### Обзор

Безопасность критически важна при предоставлении доступа к серверам MCP через HTTP. Streamable HTTP создаёт новые поверхности атаки и требует тщательной настройки.

Вот несколько ключевых аспектов безопасности:

- **Проверка Host и Origin**: Проверяйте значение HTTP-заголовка Host и любой заголовок `Origin`
  в соответствии с требованиями транспорта, чтобы защититься от DNS rebinding.
  Проверка Origin не является аутентификацией; небраузерные клиенты могут не передавать этот заголовок.
- **Привязка к loopback**: Для локальной разработки привязывайте сервер к адресу loopback,
  например `127.0.0.1` а не к общедоступному интерфейсу.
- **Аутентификация**: Реализуйте аутентификацию (например, с помощью API-ключей или OAuth) для производственных развёртываний.
- **CORS**: Настройте совместное использование ресурсов между источниками (CORS) и политики для ограничения доступа.
- **HTTPS**: Используйте HTTPS в производственной среде для шифрования трафика.

### Рекомендации

Кроме того, при обеспечении безопасности потокового сервера MCP следуйте таким рекомендациям:

- Никогда не доверяйте входящим запросам без проверки.
- Контролируйте доступ и ошибки, не записывая учётные данные или конфиденциальные входные данные.
- Регулярно обновляйте зависимости, чтобы устранять уязвимости.

### Сложности

При обеспечении безопасности потоковых серверов MCP вы столкнётесь с рядом сложностей:

- Баланс между безопасностью и простотой разработки
- Обеспечение совместимости с различными клиентскими средами

## Переход с SSE на Streamable HTTP

Для приложений, использующих устаревший транспорт HTTP+SSE, выполните переход на Streamable
HTTP. Server-Sent Events (SSE) остаются форматом ответа в Streamable HTTP.

### Зачем переходить?

Используйте современный Streamable HTTP для удалённых MCP-серверов. SSE всё ещё может передавать
сведения о ходе выполнения в ответе на POST-запрос; это не повод сохранять устаревший
отдельный транспорт HTTP+SSE или сеанс протокола.

### Этапы миграции

Вот как перейти с HTTP+SSE на Streamable HTTP:

- **Обновите сервер** до приложения HTTP без сохранения состояния, показанного в готовом решении.
- **Зафиксируйте версию клиента** на `2026-07-28` и явно проверяйте реальные возможности.
- **Добавьте обработчик уведомлений о ходе выполнения** для каждого длительного вызова инструмента.
- **Проверьте контракт обмена по сети**: метаданные запроса, заголовки маршрутизации, полные результаты,
  ошибки неподдерживаемой версии и проверки заголовка Host/и Origin.

### Поддержание совместимости

Эти примеры отклоняют согласование устаревшей версии, а не выполняют незаметный переход на неё.
Выполняйте миграцию клиентов и серверов одновременно. Если требуется отдельная конечная точка для обеспечения совместимости в рабочей среде,
изолируйте её и задокументируйте сроки её вывода из эксплуатации; она не является частью
этих примеров, соответствующих текущей спецификации.

### Сложности

При миграции обязательно решите следующие задачи:

- Обновление всех клиентов
- Обработка различий в доставке уведомлений

### Задание: создайте собственное потоковое приложение MCP

**Сценарий:**
Создайте MCP-сервер и клиент, где сервер обрабатывает список элементов (например, файлов или документов) и отправляет уведомление для каждого обработанного элемента. Клиент должен отображать каждое уведомление по мере его поступления.

**Этапы:**

1. Реализуйте инструмент сервера, который обрабатывает список и отправляет уведомление для каждого элемента.
2. Реализуйте клиент с обработчиком уведомлений о ходе выполнения для каждого вызова, чтобы отображать обновления.
3. Проверьте реализацию, запустив сервер и клиент и наблюдая за уведомлениями.

[Решение](./solution/README.md)

## Итоги

Streamable HTTP отправляет автономные запросы и может возвращать уведомления о ходе выполнения,
пока выполняется запрос. Примеры с локальным циклом обратной связи требуют
дополнительных мер безопасности перед развёртыванием для удалённого доступа.

## Проверьте свои знания

Где поступают уведомления о ходе выполнения, привязанные к запросу? В потоке ответа
на запрос, который их вызвал, до отправки окончательного ответа.

## Дополнительные материалы и дальнейшие шаги

Чтобы продолжить изучение потоковой передачи в MCP и расширить свои знания, в этом разделе собраны дополнительные ресурсы и предложены следующие шаги для создания более продвинутых приложений.

### Дополнительные материалы

- [Microsoft: чтение потоков HTTP-ответов в .NET](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: Server-Sent Events (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: CORS в ASP.NET Core](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: потоковая передача запросов](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### Что дальше?

- Попробуйте создать более продвинутые инструменты MCP, использующие потоковую передачу для аналитики в реальном времени, чата или совместного редактирования.
- Изучите интеграцию потоковой передачи MCP с фронтенд-фреймворками (например, React и Vue) для обновления пользовательского интерфейса в реальном времени.
- Далее: [Отладка с помощью MCP Inspector](../13-mcp-inspector/README.md).
- Необязательно: [Используйте Microsoft Foundry Toolkit](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->