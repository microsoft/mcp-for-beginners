# C# карточка миграции

> Этот урок посвящён [спецификации MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Используйте эту карточку, чтобы перевести узел C# MCP с редакции от 2025-11-25 на
2026-07-28 с помощью официального C# SDK 2.4.1. Здесь рассматриваются исправление в версии 2.4.1 по сравнению с 2.4.0
безсостоянийный HTTP, клиенты, сначала выполняющие обнаружение, устаревшие API и расположение расширения
Tasks.

## Выберите библиотеку

- **Официальный SDK.** Используйте C# SDK 2.4.1 с .NET SDK 10.0.404 (средой выполнения 10.0.15),
  для `net10.0`. C# относится к Tier 1 в
  [списке SDK](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: размещение, внедрение зависимостей и stdio.
  - `ModelContextProtocol.AspNetCore` 2.4.1: серверы Streamable HTTP
    (`WithHttpTransport` и `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 доступна в обоих пакетах.
- **Один пакет для обеих редакций.** В отличие от Java, отдельного «современного»
  пакета нет. Редакцию выбирают с помощью `ProtocolVersion` на сервере и
  параметров клиента.

## С версии 2.4.0 на 2.4.1

[Версия 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
вышла 2026-12-04. Это исправление сериализации, а не изменение протокола. В
[сравнительном представлении](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
не затронуты код обнаружения и согласования версий клиента. Вот три изменения:

- **Аннотированное содержимое
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  В версии 2.4.0 содержимое с `annotations` и ссылки на ресурсы с `icons`
  не сериализовались. Клиент получал `-32603` «Произошла ошибка». В версии 2.4.1
  это исправлено.
- **Свойства со значением null
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  Теперь параметры сериализатора по умолчанию записывают `null` свойства, определённые пользователем,
  в `structuredContent` и в аргументах инструментов, которые отправляют клиенты. Типы протокола
  по-прежнему не включают свойства со значением null. Теперь сервер Tasks всегда записывает `ttlMs`
  (`null` означает отсутствие ограничений), а клиент Tasks версии 2.4.0 не может прочитать
  `"ttlMs": null`. Сначала обновите клиенты Tasks или задайте хранилищу конечное
  `DefaultTimeToLive`.
- **Медиафайлы для Sampling
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  Данные изображений и аудио для Sampling больше не кодируются в base64 дважды.

Эти изменения не влияют на вызовы, выполняемые в примерах урока. Каждый пример на C# собранный с помощью
и `0 Warning(s)` и `0 Error(s)` прошёл набор тестов на обеих
версиях. Контрактные проверки в
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) подтверждают эти два
исправления. В версии 2.4.0 они завершаются ошибкой именно по ожидаемой причине:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## Сервер: безсостоянийный HTTP включён по умолчанию

`HttpServerTransportOptions.SessionMode` по умолчанию использует
`HttpServerSessionMode.Stateless` начиная с 2026-07-28 (SEP-2567). `Stateless` — это
вспомогательное свойство для `SessionMode`: `Stateless = true` задаёт
`HttpServerSessionMode.Stateless`. В примерах урока это значение указывается явно, чтобы
намерение было очевидным:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | запросы версии 2026-07-28 | `initialize` клиенты |
| --- | --- | --- |
| `Stateless` (по умолчанию) | Обрабатывается отдельно для каждого запроса. Без `Mcp-Session-Id`; GET, DELETE и `/sse` отключены. | Сеанса нет; каждый запрос обрабатывается отдельно. |
| `Stateful` | Отклоняется с ошибкой `-32022`, поэтому клиент с двумя вариантами подключения переключается на более старую версию. | Создаёт сеанс. |
| `StatefulForInitializeClients` | Обрабатывается отдельно для каждого запроса на той же конечной точке. | Создаёт сеанс. Используйте этот вариант для постепенного переноса клиентов. |

В безсостоянийном режиме сервер не может отправлять запросы клиенту. Вместо этого используйте многошаговые
запросы (`input_required`) ; см.
[урок 18](../../18-multi-round-trip/README.md). Параметры, которые имеют смысл только при наличии сеансов, например
такие как `IdleTimeout`, `MaxIdleSessionCount`и
`EventStreamStore`, устарели в режиме `MCP9006`.

`McpServerOptions.ProtocolVersion` определяет, что принимает сервер:

- `null`: все пять редакций. `initialize` клиенты получают запрошенную версию
  или `2025-11-25`. Клиенты, выполняющие обнаружение, получают `2026-07-28`.
- `"2026-07-28"`: сервер отклоняет `initialize`.
- Более раннее значение: сервер отклоняет метаданные запросов версии 2026-07-28.

## Клиент: сначала обнаружение, затем откат

`McpClientOptions.ProtocolVersion` управляет согласованием версий:

- **`null` (по умолчанию).** Клиент предпочитает версию 2026-07-28 и проверяет её поддержку с помощью
  `server/discover`. Если проверка завершается ошибкой или истекает время ожидания, клиент переходит к
  `initialize` согласованию и выбирает более старую версию, поддерживаемую сервером.
- **`"2026-07-28"`.** Это одновременно запрошенная и минимальная версия.
  Клиент не переходит на более старую версию; вместо этого он выдаёт `McpException` . Каждый
  запрос содержит `io.modelcontextprotocol/protocolVersion` в `_meta`.
- **Более ранняя версия, например `"2025-11-25"`.** Клиент пропускает проверку
  и использует `initialize`.

Время ожидания проверки составляет `DiscoverProbeTimeout`, по умолчанию 5 секунд. Дочерний процесс stdio с холодным запуском, например
может `dotnet` не успеть загрузить DLL на загруженном агенте сборки. Закреплённый за версией клиент в таком случае выдаёт ошибку
и сообщает: «Сервер не поддерживает запрошенную версию протокола
2026-07-28», а клиент без закреплённой версии незаметно переходит на
`initialize`. Для узлов с холодным запуском увеличьте время ожидания:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

Это произошло при проверке версии 2.4.1. При одновременном запуске нескольких наборов тестов
тесты клиента SDK stdio в уроках 17 и 18 завершились с этой ошибкой. Запущенные
отдельно оба набора тестов прошли дважды.

## Устаревшие API выдают предупреждения при компиляции

Для Roots, Sampling и Logging используется диагностическое `MCP9005`. Каждое сообщение выглядит так:
«Эта функция *функция* считается устаревшей, начиная со спецификации версии 2026-07-28,
и может быть удалена в будущем. Подробнее см. SEP-2577.»
Затронутые элементы:

- Roots: `McpClientHandlers.RootsHandler` и `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`, оба `McpServer.SampleAsync`
  перегруженных варианта, `McpServer.AsSamplingChatClient`и
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

Считайте каждое предупреждение задачей по миграции. Перенесите запросы от сервера к клиенту на
многошаговые запросы, а не подавляйте предупреждение. Если необходимо
сохранить вызов для старых узлов, подавляйте предупреждение `MCP9005` только для этого вызова. Также проверьте наличие других
устаревших API: `MCP9004` (устаревшие SSE), `MCP9006` (только для сеансов
параметры HTTP), а также `MCP9007` (`AuthorizationRedirectDelegate`; используйте
`AuthorizationCallbackHandler`). См.
[список диагностических сообщений](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
Примеры на C# в этом репозитории собираются без предупреждений, поэтому ни один из них
не вызывает эти API.

## Tasks находится в отдельном пакете

Расширение Tasks поставляется как
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
Его пакет зависит ровно от `ModelContextProtocol [2.4.1]`, поэтому обновляйте оба
одновременно. Оно не помечено как экспериментальное.

- Сервер: `WithTasks(store)` объявляет `io.modelcontextprotocol/tasks` и
  предоставляет `tasks/get`, `tasks/update` и `tasks/cancel`.
- Клиент: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync` и
  `CallToolWithPollingAsync`.

Два пробела, которые нужно устранить самостоятельно:

- `InMemoryMcpTaskStore` не связывает задачу с её вызывающей стороной.
- Обработчик `tasks/cancel` подтверждает запрос, даже если хранилище
  отклоняет его. Чтобы отказать в отмене, хранилище должно выбросить исключение.

В [примере Tasks на C#](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
показаны явное включение, опрос, отмена и хранилище, связывающее каждую задачу с её вызывающей стороной.

## Запуск

Используйте .NET SDK 10.0.404 и Python 3.13.17. Тесты Python используют только
стандартную библиотеку. Каждый блок запускайте из корня репозитория.

Ядро без состояния
([урок 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

Несколько циклов обмена
([урок 18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Дымовые тесты модуля 03 и проверки контракта SDK: соберите семь проектов, перечисленных
в [руководстве по тестированию .NET](../../tests/dotnet/README.md), затем выполните:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

Ожидаемые результаты для версии 2.4.1:

- **Сборка:** `0 Warning(s)` и `0 Error(s)` для каждого проекта.
- **Тест протокола урока 17:** `Ran 5 tests` и `OK`.
- **Тест журнала обмена урока 17:** `Ran 1 test` и `OK`. Тест воспроизводит все
  девять шагов общей записи обмена по сети, от
  `first-request-without-discovery` до `missing-envelope`.
- **Тест протокола урока 18:** `Ran 5 tests` и `OK`.
- **Дымовые тесты:** три строки `PASS contract` (фиксация версии протокола, nullable
  структурированный вывод и аннотированное содержимое), затем
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** пять проверок `PASS`, затем
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

Эти проверки охватывают обнаружение, оболочку каждого запроса и ошибки версий,
подсказки кэша, дескрипторы, привязанные к вызывающей стороне, запросы с несколькими циклами обмена и расширение Tasks.
Они не охватывают `subscriptions/listen` или авторизацию.

## Запуск проверки со старым узлом

[Самопроверка миграции на C#](../solution/csharp/README.md) запускает замороженные
узлы Python из [`solution/python`](../solution/python/README.md) с SDK
2.4.1. Она записывает сетевой обмен и подтверждает, какая ревизия выполнялась. Вам понадобится Python
3.10 или более поздней версии в вашем `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Ожидаются семь проверок `PASS`, затем
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

Запуск подтверждает описанное выше поведение клиента и показывает подробности, которые
в этой карточке иначе не рассматриваются:

- **При любой ошибке JSON-RPC на проверочном запросе происходит переход к запасному варианту,** включая `-32601`,
  `-32602`, `-32000` и ошибку разрешений `-32010`. При обмене через stdio
  клиент без зафиксированной версии отправляет `initialize` после `-32010`. Обёртка
  `ConnectAsync` в лабораторной работе останавливает этот `initialize`, прежде чем он попадёт в сеть.
- **При HTTP 401 и 403 перехода к запасному варианту не происходит.** Эти ответы отображаются как
  `HttpRequestException`, и отправляется только `server/discover`. Пустой
  HTTP 400 приводит к переходу к запасному варианту.
- **При тайм-ауте проверочного запроса отправляется `notifications/cancelled`,** затем `initialize`.
- **Клиент с зафиксированной версией всё равно выполняет проверочный запрос,** затем выбрасывает `McpException` до
  `initialize`. После `-32010` сообщение по-прежнему гласит, что сервер «по-видимому,
  требует рукопожатия initialize», поэтому смотрите трассировку, чтобы узнать настоящую причину.
- **Пустой результат обнаружения `{}` вызывает `JsonException`** вместо перехода
  к запасному варианту.
- **Клиент не проверяет `structuredContent` на соответствие `outputSchema`.**
  Выполните эту проверку самостоятельно.


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->