# Потоковый HTTP с протоколом Model Context Protocol (MCP)

Этот урок посвящён [спецификации MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Уровень:** Начальный. **Примерная продолжительность:** 45–90 минут, не считая настройки.
**Предварительные знания:** [Транспорт stdio](../05-stdio-server/README.md) и
базовое знакомство с HTTP.

**Путь обучения:** [Предыдущий: транспорт stdio](../05-stdio-server/README.md) |
[Следующий: MCP Inspector](../13-mcp-inspector/README.md).

В этом уроке рассматривается потоковая передача данных с помощью Streamable HTTP. В локальных примерах используется
HTTP через loopback-интерфейс; для удалённого развёртывания требуются HTTPS, соответствующая авторизация
и сетевые средства защиты. Вы познакомитесь с транспортами, уведомлениями о ходе выполнения и
переходом со старого транспорта HTTP+SSE.

## Чему вы научитесь

- Выбирать между stdio и Streamable HTTP для развёртывания.
- Объяснять уведомления о ходе выполнения, привязанные к запросу.
- Запускать локальный пример с HTTP и определять меры защиты, необходимые для удалённого развёртывания.

> [!NOTE]
> Решения в репозитории рассчитаны на **спецификацию MCP `2026-07-28`**.
> Современные запросы Streamable HTTP являются самодостаточными
> POST-запросами с заголовками `MCP-Protocol-Version` и `Mcp-Method` а также
> `Mcp-Name` при необходимости. Перед использованием этих примеров в новой реализации ознакомьтесь с разделом
> [Что изменилось в MCP: спецификация от 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md)
> .

## Транспортные механизмы и потоковая передача данных в MCP

В этом разделе рассматриваются доступные в MCP транспортные механизмы и их роль в обеспечении потоковой передачи данных для обмена между клиентами и серверами в реальном времени.

### Что такое транспортный механизм?

Транспортный механизм определяет, как обмениваются данными клиент и сервер. MCP поддерживает несколько типов транспорта для разных сред и требований:

- **stdio**: Стандартный ввод/вывод; подходит для локальных инструментов и инструментов командной строки. Прост, но не подходит для веб-среды и облака.
- **HTTP+SSE**: Устаревший транспорт для удалённого взаимодействия, объявленный устаревшим в MCP `2025-03-26`
    и заменённый на Streamable HTTP. Не используйте его в новых реализациях.
- **Streamable HTTP**: Современный транспорт потоковой передачи данных на основе HTTP, поддерживающий уведомления и обеспечивающий лучшую масштабируемость. Рекомендуется для большинства рабочих и облачных сценариев.

### Сравнительная таблица

Посмотрите на сравнительную таблицу ниже, чтобы понять различия между этими транспортными механизмами:

| Транспорт | Статус | Уведомления | Типичное применение |
|---|---|---|---|
| stdio | Актуальный | Да | Локальные подпроцессы |
| HTTP+SSE | Устаревший | Да | Устаревшие удалённые реализации |
| Streamable HTTP | Актуальный | Да | Удалённые и облачные серверы |

> **Совет:** Выбор подходящего транспорта влияет на производительность, масштабируемость и удобство использования. **Streamable HTTP** рекомендуется для современных масштабируемых приложений, готовых к работе в облаке.

Стандартные транспорты — stdio и Streamable HTTP. HTTP+SSE встречается только в
старых примерах.

## Потоковая передача данных: принципы и причины использования

Для создания эффективных систем обмена данными в реальном времени важно понимать основные принципы потоковой передачи данных и причины её использования.

**Потоковая передача данных** — это метод сетевого программирования, позволяющий отправлять и получать данные небольшими управляемыми фрагментами или последовательностью событий, не дожидаясь готовности всего ответа. Это особенно полезно для:

- больших файлов или наборов данных;
- обновлений в реальном времени (например, чатов и индикаторов выполнения;).
- длительных вычислений, когда важно информировать пользователя о ходе работы.

Основные сведения о потоковой передаче данных:

- Данные поступают постепенно, а не целиком.
- Клиент может обрабатывать данные по мере их поступления.
- Снижается воспринимаемая задержка и улучшается взаимодействие с пользователем.

### Зачем использовать потоковую передачу данных?

Вот причины использовать потоковую передачу данных:

- Пользователи получают обратную связь сразу, а не только в конце.
- Она позволяет создавать приложения реального времени и отзывчивые интерфейсы.
- Сетевые и вычислительные ресурсы используются эффективнее.

### Пример: потоковая передача данных в современном MCP и обычном HTTP

В примере на Python используется современный MCP. Краткое сравнение с Java WebFlux
ниже показывает обычный HTTP, **а не реализацию MCP**: его конечная точка GET
не реализует обнаружение, инструменты или метаданные запроса. Полные современные
реализации MCP на Java описаны в [руководстве по серверу и клиенту](solution/java/README.md),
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

Перед возвратом единого полного результата инструмента сервер отправляет три уведомления о ходе выполнения. SDK управляет потоком ответа POST и связывает уведомления о ходе выполнения
с обработчиком обратного вызова для этого вызова. Зависимость от
или FastAPI не требуется. `requests` по ходу выполнения.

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

**Клиент (Java с WebClient из Spring WebFlux):**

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

**Примечания к реализации на Java:**

- Использует реактивный стек Spring Boot с `Flux` для потоковой передачи данных
- `ServerSentEvent` обеспечивает структурированную потоковую передачу событий с типами событий
- `WebClient` с помощью `bodyToFlux()` позволяет реактивно обрабатывать потоковые данные
- `delayElements()` имитирует время обработки между событиями
- События могут иметь типы (`info`, `result`) для удобства обработки на стороне клиента

### Сравнение: классическая потоковая передача данных и потоковая передача в MCP

Различия между классическим подходом к потоковой передаче данных и подходом MCP можно представить так:

| Характеристика                | Классическая потоковая передача HTTP         | Потоковая передача данных MCP (Уведомления)      |
|------------------------|-------------------------------|-------------------------------------|
| Основной ответ          | Фрагментированный                       | Единый, в конце                      |
| Обновления хода выполнения       | Отправляются фрагментами данных           | Отправляются как уведомления               |
| Требования к клиенту    | Необходимо обрабатывать поток           | Обработчик обратного вызова SDK для хода выполнения каждого запроса      |
| Применение               | Большие файлы, потоки токенов ИИ | Ход выполнения, привязанный к запросу             |

### Рекомендации

Выбирайте обычную конечную точку HTTP, например из примера `/calculate`
с Java, или MCP в зависимости от контракта клиента. Обычная конечная точка может подойти для простых потоков данных; уведомления MCP о ходе выполнения помогают сообщать о состоянии длительных вызовов инструментов, отдельно передавая окончательный результат.
простые потоки данных; уведомления MCP о ходе выполнения помогают сообщать о состоянии
длительных вызовов инструментов, не смешивая их с окончательным результатом.

## Потоковая передача данных в MCP

В MCP окончательный ответ инструмента остаётся полным результатом JSON-RPC.
Пока выполняется запрос, поток ответа может содержать
`notifications/progress` сообщения, связанные с токеном хода выполнения этого запроса.

### Как это работает

Основной результат по-прежнему отправляется одним ответом. Однако во время обработки можно отправлять отдельные уведомления, чтобы обновлять сведения для клиента в реальном времени. Клиент должен уметь обрабатывать и отображать эти уведомления.

### Упражнение: получение уведомлений о ходе выполнения, привязанных к запросу

Запустите [локальный сервер Python](./solution/python/README.md). Этот клиент
использует включённый в репозиторий `process_files` инструмент, а не предполагает, что внешняя
служба поддерживает актуальную спецификацию. Данные не покидают loopback-интерфейс.

Активируйте виртуальное окружение CPython 3.13.17 и установите SDK:

```sh
python -m pip install "mcp==2.3.0"
```

Сохраните это под именем `progress_client.py` и запустите `python progress_client.py`:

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

Ожидайте три последовательно возрастающих обновления хода выполнения, а затем полный результат обработки файла.
Скрипт проверяет `is_error` поскольку инструмент может завершиться с ошибкой, даже если HTTP-запрос выполнен успешно.
Уведомления о ходе выполнения относятся к ответу на этот POST-запрос; постоянный сеанс протокола,
отдельный поток GET или идентификатор сеанса не нужны.

## Что такое уведомление?

Мы сказали «уведомление». Что это означает в контексте MCP?

Уведомление — это сообщение JSON-RPC, у которого нет `id` и на которое не
получают ответа. MCP использует уведомления для передачи сведений о ходе выполнения, отмене и
других односторонних событиях.

В MCP `2026-07-28` нет рукопожатия при инициализации или
`notifications/initialized`. SDK независимо отправляет метаданные запроса
при каждой операции.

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

Клиент передаёт токен хода выполнения в метаданных инициирующего запроса.
Используйте обработчики обратного вызова SDK для хода выполнения, а не создавайте токены вручную.
Ход выполнения передаётся не по отдельному каналу: он относится к активному запросу.
Для диагностики используйте stderr при работе со stdio или структурированные средства наблюдаемости, например
OpenTelemetry, а не объявленную устаревшей функцию протокола Logging.

## Реализация уведомлений в MCP

Чтобы реализовать уведомления в MCP, нужно настроить обработку обновлений в реальном времени как на стороне сервера, так и на стороне клиента. Благодаря этому приложение сможет сразу информировать пользователей о ходе длительных операций.

### Сторона сервера: отправка уведомлений

Начнём со стороны сервера. В MCP можно определить инструменты, отправляющие уведомления во время обработки запросов. Сервер использует объект контекста (обычно `ctx`) чтобы отправлять сообщения клиенту.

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
устаревший обработчик обратного вызова для журналирования.

Для уведомлений о ходе выполнения потоковая передача ответа HTTP должна быть включена. Также при вызове инструмента передавайте
`progress_callback` . Сервер из репозитория запускается следующим образом:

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

В этом примере для .NET инструмент `ProcessFiles` помечен атрибутом `[McpServerTool]` и отправляет клиенту три уведомления о ходе выполнения, обрабатывая каждый файл. SDK автоматически добавляет параметр `IProgress<ProgressNotificationValue>` вызова (он не отображается в схеме входных данных инструмента), а каждый вызов `progress.Report(...)` отправляет клиенту сообщение `notifications/progress` .

Чтобы включить уведомления в сервере MCP на .NET, используйте транспорт Streamable HTTP из пакета `ModelContextProtocol.AspNetCore` :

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

В [клиенте из упражнения](#exercise-consume-request-scoped-progress),
`show_progress` обрабатывает ход выполнения вызова. Явное обнаружение по протоколу устанавливает возможности
сервера до вызова `call_tool`; SDK связывает обновления
с инициирующим запросом.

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
в `CallToolAsync`. SDK добавляет к запросу токен хода выполнения,
а подходящие сообщения `notifications/progress` направляет этому обработчику.
Планирование обратных вызовов может влиять на время появления вывода. Для других типов уведомлений
можно зарегистрировать обработчик с помощью `client.RegisterNotificationHandler(...)`.

Для Streamable HTTP оставьте потоковую передачу ответа включённой и передавайте в запросе обработчик обратного вызова для хода выполнения.
Уведомления также поддерживаются в stdio.

## Уведомления о ходе выполнения и сценарии

В этом разделе объясняется, что такое уведомления о ходе выполнения в MCP, почему они важны и как реализовать их с помощью Streamable HTTP. Также здесь есть практическое задание, которое поможет закрепить знания.

Уведомления о ходе выполнения — это сообщения, которые сервер отправляет клиенту в реальном времени во время длительных операций. Вместо того чтобы ждать завершения всего процесса, сервер регулярно сообщает клиенту о текущем состоянии. Это повышает прозрачность, улучшает взаимодействие с пользователем и упрощает отладку.

**Пример:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### Как реализовать уведомления о ходе выполнения

Вот как можно реализовать уведомления о ходе выполнения в MCP:

- **На сервере:** Используйте `ctx.report_progress(progress, total, message)` при обработке каждого элемента, прежде чем возвращать окончательный результат.
  для каждого обрабатываемого элемента
- **На клиенте:** Реализуйте обработчик сообщений, который получает и отображает уведомления по мере их поступления. Этот обработчик отличает уведомления от окончательного результата.

В [упражнении](#exercise-consume-request-scoped-progress) приведён полный пример клиента на Python и ссылка
на соответствующий сервер.

## Вопросы безопасности

Безопасность должна быть приоритетом при реализации любого сервера, особенно при использовании транспортов на основе HTTP, таких как Streamable HTTP в MCP.

При реализации серверов MCP с транспортами на основе HTTP вопросам безопасности нужно уделять особое внимание: необходимо учитывать множество векторов атак и средств защиты.

### Обзор

Безопасность критически важна, если серверы MCP доступны по HTTP. Streamable HTTP создаёт новые поверхности атаки и требует тщательной настройки.

Вот несколько важных соображений о безопасности:

- **Проверка Host и Origin**: Проверяйте HTTP-заголовок Host и заголовок `Origin`
  в соответствии с требованиями транспорта, чтобы защититься от подмены DNS.
  Проверки Origin не являются аутентификацией: клиенты, не работающие в браузере, могут не передавать этот заголовок.
- **Привязка к loopback-интерфейсу**: Для локальной разработки привязывайте сервер к loopback-адресу,
  например `127.0.0.1` а не к общедоступному интерфейсу.
- **Аутентификация**: Реализуйте аутентификацию (например, с помощью API-ключей или OAuth,) для рабочих развёртываний.
- **CORS**: Настройте межсайтовый обмен ресурсами (CORS) и ограничьте доступ соответствующими правилами.
- **HTTPS**: В рабочей среде используйте HTTPS для шифрования трафика.

### Рекомендации

При реализации безопасности сервера MCP с потоковой передачей данных также придерживайтесь следующих рекомендаций:

- Всегда проверяйте входящие запросы, не доверяйте им без проверки.
- Отслеживайте доступ и ошибки, не записывая учётные данные или конфиденциальные входные данные.
- Регулярно обновляйте зависимости, чтобы устранять уязвимости.

### Трудности

При обеспечении безопасности серверов MCP с потоковой передачей данных вы столкнётесь с рядом трудностей:

- Нужно найти баланс между безопасностью и простотой разработки.
- Нужно обеспечить совместимость с различными клиентскими средами.

## Переход с SSE на Streamable HTTP

Для приложений, использующих устаревший транспорт HTTP+SSE, выполните переход на Streamable
HTTP. Server-Sent Events (SSE) остаются форматом ответа в Streamable HTTP.

### Зачем обновляться?

Используйте современный Streamable HTTP для удалённых серверов MCP. SSE по-прежнему может передавать
данные о ходе выполнения в ответе POST; это не причина сохранять устаревший
отдельный транспорт HTTP+SSE или сеанс протокола.

### Шаги миграции

Вот как перейти с HTTP+SSE на Streamable HTTP:

- **Обновите сервер** до приложения HTTP без сохранения состояния, показанного в готовом решении.
- **Зафиксируйте версию клиента** на `2026-07-28` и явно обнаруживайте реальные возможности.
- **Добавьте функцию обратного вызова для отслеживания хода выполнения** к каждому длительному вызову инструмента.
- **Проверьте сетевой контракт**: метаданные запроса, заголовки маршрутизации, полные результаты,
  ошибки неподдерживаемой версии и проверки Host/Origin.

### Поддержка совместимости

Эти примеры отклоняют устаревшее согласование, а не выполняют незаметный переход на старую версию.
Выполняйте миграцию клиентов и серверов одновременно. Если требуется отдельная конечная точка
для обеспечения совместимости в рабочей среде, изолируйте её и задокументируйте её вывод из эксплуатации; она не входит
в эти примеры, соответствующие текущей спецификации.

### Задачи

При миграции обязательно решите следующие задачи:

- Обновление всех клиентов
- Обработка различий в доставке уведомлений

### Задание: создайте собственное потоковое приложение MCP

**Сценарий:**
Создайте сервер MCP и клиент, где сервер обрабатывает список элементов (например, файлов или документов) и отправляет уведомление для каждого обработанного элемента. Клиент должен отображать каждое уведомление по мере его поступления.

**Шаги:**

1. Реализуйте инструмент сервера, который обрабатывает список и отправляет уведомления для каждого элемента.
2. Реализуйте клиент с функцией обратного вызова для отслеживания хода выполнения каждого вызова, чтобы отображать обновления.
3. Проверьте реализацию, запустив сервер и клиент и наблюдая за уведомлениями.

[Решение](./solution/README.md)

## Итоги

Streamable HTTP отправляет автономные запросы и может возвращать уведомления
о ходе выполнения, пока выполняется запрос. Примеры с локальным циклическим подключением требуют
дополнительных мер безопасности перед развёртыванием для удалённого доступа.

## Проверьте свои знания

Где поступают уведомления о ходе выполнения, относящиеся к запросу? В потоке ответа
на запрос, который их породил, до его окончательного ответа.

## Дополнительные материалы и дальнейшие шаги

Чтобы продолжить изучение потоковой передачи в MCP и расширить свои знания, в этом разделе представлены дополнительные ресурсы и рекомендуемые дальнейшие шаги для создания более сложных приложений.

### Дополнительные материалы

- [Microsoft: чтение потоков HTTP-ответов в .NET](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: Server-Sent Events (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: CORS в ASP.NET Core](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: потоковая передача запросов](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### Что дальше?

- Попробуйте создать более сложные инструменты MCP, использующие потоковую передачу для аналитики в реальном времени, чатов или совместного редактирования.
- Изучите интеграцию потоковой передачи MCP с фронтенд-фреймворками (React, Vue и т. д.) для обновления интерфейса в реальном времени.
- Далее: [Отладка с помощью MCP Inspector](../13-mcp-inspector/README.md).
- Необязательно: [Использование Microsoft Foundry Toolkit](../07-aitk/README.md).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->