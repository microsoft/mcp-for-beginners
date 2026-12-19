# Карточка# по миграции

> Этот урок рассчитан на [спецификацию MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Используйте эту карточку, чтобы перевести C# узел MCP с редакции 2025-11-25 на
2026-07-28 с официальным# SDK 2.4.1. Здесь описаны патч с 2.4.0 до 2.4.1,
HTTP без сохранения состояния, клиенты с приоритетом обнаружения, устаревшие API и расположение
расширения Tasks.

## Выбор библиотеки

- **Официальный SDK.** Используйте C# SDK 2.4.1 с .NET SDK 10.0.404 (среда выполнения 10.0.15),
  с целью `net10.0`. C# относится к уровню Tier 1 в
  [списке SDK](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: размещение, внедрение зависимостей и stdio.
  - `ModelContextProtocol.AspNetCore` 2.4.1: серверы Streamable HTTP
    (`WithHttpTransport` и `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 входит в состав обоих пакетов.
- **Один пакет, обе редакции.** В отличие от Java, отдельного «современного»
  пакета нет. Редакцию выбирают с помощью `ProtocolVersion` на сервере и
  параметров клиента.

## С 2.4.0 до 2.4.1

[Версия 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
вышла 2026-12-04. Это патч сериализации, а не изменение протокола. В
[представлении сравнения](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
не затрагивается код обнаружения и согласования клиента. Вот три изменения:

- **Аннотированное содержимое
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  В версии 2.4.0 содержимое с `annotations` и ссылки на ресурсы с `icons`
  не сериализовались. Клиент получал `-32603` «Произошла ошибка». В версии 2.4.1
  это исправлено.
- **Свойства со значением null
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  Теперь параметры сериализатора по умолчанию записывают `null` свойства, определённые пользователем,
  в `structuredContent` и в аргументах инструментов, отправляемых клиентами. В типах
  протокола по-прежнему опускаются элементы со значением null. Сервер Tasks теперь всегда записывает `ttlMs`
  (`null` означает отсутствие ограничений), а клиент Tasks версии 2.4.0 не может прочитать
  `"ttlMs": null`. Сначала обновите клиенты Tasks или задайте хранилищу конечное значение
  `DefaultTimeToLive`.
- **Медиафайлы для Sampling
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  Изображения и аудиоданные для Sampling больше не кодируются в base64 дважды.

Ни одно из этих изменений не влияет на вызовы в примерах урока. Каждый пример C# с
собран с использованием `0 Warning(s)` и `0 Error(s)` и успешно прошёл тесты на обеих
версиях. Контрактные проверки в
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) подтверждают эти два
исправления. На версии 2.4.0 они завершаются ошибкой по ожидаемой причине:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## Сервер: HTTP без сохранения состояния используется по умолчанию

`HttpServerTransportOptions.SessionMode` по умолчанию использует
`HttpServerSessionMode.Stateless` начиная с 2026-07-28 (SEP-2567). `Stateless` — это
удобное свойство для `SessionMode`: `Stateless = true` выбирает
`HttpServerSessionMode.Stateless`. В примерах урока этот параметр задаётся явно, чтобы
намерение было очевидным:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | запросы 2026-07-28 | `initialize` клиенты |
| --- | --- | --- |
| `Stateless` (по умолчанию) | Обслуживается для каждого запроса. Без `Mcp-Session-Id`; GET, DELETE и `/sse` отключены. | Без сеанса; каждый запрос обрабатывается отдельно. |
| `Stateful` | Отклоняется с `-32022`, поэтому клиент с двумя путями переключается на запасной вариант. | Получает сеанс. |
| `StatefulForInitializeClients` | Обслуживается для каждого запроса на той же конечной точке. | Получает сеанс. Используйте это для постепенного переноса клиентов. |

Режим без сохранения состояния не позволяет отправлять запросы от сервера клиенту. Вместо этого используйте запросы
с несколькими циклами обмена (`input_required`) ; см.
[урок 18](../../18-multi-round-trip/README.md). Параметры, которые имеют смысл только
при наличии сеансов, например `IdleTimeout`, `MaxIdleSessionCount`и
`EventStreamStore`, устарели в режиме, где `MCP9006`.

`McpServerOptions.ProtocolVersion` определяет, что принимает сервер:

- `null`: все пять редакций. `initialize` клиенты получают запрошенную ими версию
  либо `2025-11-25`. Клиенты обнаружения получают `2026-07-28`.
- `"2026-07-28"`: сервер отклоняет `initialize`.
- Более раннее значение: сервер отклоняет метаданные запросов версии 2026-07-28.

## Клиент: сначала обнаружение, затем запасной вариант

`McpClientOptions.ProtocolVersion` управляет согласованием:

- **`null` (по умолчанию).** Клиент предпочитает 2026-07-28 и выполняет пробный запрос с
  `server/discover`. Если пробный запрос завершается ошибкой или истекает время ожидания, он переключается на
  `initialize` согласование и выбирает более старую версию, поддерживаемую сервером.
- **`"2026-07-28"`.** Это одновременно запрошенная и минимальная версия.
  Клиент не переключается на запасную версию; вместо этого он выдаёт `McpException` . Каждый
  запрос содержит `io.modelcontextprotocol/protocolVersion` в `_meta`.
- **Более ранняя версия, например `"2025-11-25"`.** Клиент пропускает пробный запрос
  и использует `initialize`.

Пробный запрос ожидает `DiscoverProbeTimeout`, по умолчанию 5 секунд. Дочерний процесс
stdio, например `dotnet` загружающий DLL на загруженном агенте сборки, может не успеть
за это время. В таком случае клиент с закреплённой версией выдаёт ошибку «Сервер не поддерживает запрошенную
версию протокола '2026-07-28'», а клиент без закреплённой версии незаметно переключается на
`initialize`. Увеличьте время ожидания для узлов с медленным запуском:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

Это произошло при проверке версии 2.4.1. При одновременном запуске нескольких наборов
тесты клиента SDK для stdio в уроках 17 и 18 завершились этой ошибкой. При запуске
по отдельности оба набора дважды прошли успешно.

## Устаревшие API выдают предупреждения при компиляции

Для Roots, Sampling и Logging используется диагностическое `MCP9005`. В каждом сообщении говорится:
«Функция *устарела* начиная с версии спецификации 2026-07-28
и может быть удалена в будущей версии. Дополнительные сведения см. в SEP-2577.»
Затронутые элементы:

- Roots: `McpClientHandlers.RootsHandler` и `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`, оба `McpServer.SampleAsync`
  перегруженных варианта, `McpServer.AsSamplingChatClient`, а также
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

Считайте каждое предупреждение задачей по миграции. Замените запросы от сервера клиенту
запросами с несколькими циклами обмена, а не подавляйте предупреждение. Если необходимо
оставить вызов для более старых узлов, подавляйте `MCP9005` только для этого вызова. Также обратите внимание на другие
устаревшие API: `MCP9004` (устаревший SSE), `MCP9006` (только для сеансов
параметры HTTP), а также `MCP9007` (`AuthorizationRedirectDelegate`; используйте
`AuthorizationCallbackHandler`). См.
[список диагностических сообщений](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
Примеры C# в этом репозитории собираются без предупреждений, поэтому ни один из них
не вызывает эти API.

## Tasks — отдельный пакет

Расширение Tasks поставляется как
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
Его пакет зависит исключительно от `ModelContextProtocol [2.4.1]`, поэтому обновляйте оба
пакета одновременно. Расширение не помечено как экспериментальное.

- Сервер: `WithTasks(store)` объявляет поддержку `io.modelcontextprotocol/tasks` и
  обслуживает `tasks/get`, `tasks/update`, а также `tasks/cancel`.
- Клиент: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`и
  `CallToolWithPollingAsync`.

Два пробела, которые нужно устранить самостоятельно:

- `InMemoryMcpTaskStore` не связывает задачу с вызвавшим её клиентом.
- Обработчик `tasks/cancel` подтверждает запрос, даже если хранилище
  отказывает в его принятии. Чтобы отклонить отмену, хранилище должно выдать исключение.

В [примере C# для Tasks](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
показаны явное включение, опрос, отмена и хранилище, связывающее каждую задачу с вызвавшим её клиентом.

## Запуск

Используйте .NET SDK 10.0.404 и Python 3.13.17. Тесты Python используют только
стандартную библиотеку. Каждый блок запускается из корня репозитория.

Ядро без сохранения состояния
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

Дымовые тесты модуля 03 и контрактные проверки SDK: соберите семь проектов, перечисленных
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

- **Собираются:** `0 Warning(s)` и `0 Error(s)` для каждого проекта.
- **Проверка протокола урока 17:** `Ran 5 tests` и `OK`.
- **проверка расшифровки обмена урока 17:** `Ran 1 test` и `OK`. Тест воспроизводит все
  девять шагов общей трассировки обмена по протоколу — от
  `first-request-without-discovery` до `missing-envelope`.
- **Проверка протокола урока 18:** `Ran 5 tests` и `OK`.
- **Дымовые тесты:** три `PASS contract` строки (закреплённая версия протокола, структурированный вывод с nullable-значением
  и аннотированное содержимое), затем
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** пять `PASS` проверок, затем
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

Эти проверки охватывают обнаружение, конверт запросов и ошибки версий,
подсказки кэша, привязку дескрипторов к вызывающему клиенту, запросы с несколькими циклами обмена и
расширение Tasks. Они не охватывают `subscriptions/listen` или авторизацию.

## Проверка взаимодействия со старым узлом

В [самопроверке миграции C# проверяются](../solution/csharp/README.md) зафиксированные узлы Python в
с SDK [`solution/python`](../solution/python/README.md) 2.4.1. Она записывает обмен по протоколу и показывает, какая редакция использовалась. Для неё требуется Python
версии 3.10 или новее в вашей
среде. `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Ожидаются семь `PASS` проверок, затем
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

Запуск подтверждает описанное выше поведение клиента и показывает подробности, которые иначе
не рассматриваются в этой карточке:

- **При любой ошибке JSON-RPC во время пробного запроса выполняется переход на запасной вариант,,** включая `-32601`,
  `-32602`, `-32000`, и ошибку доступа `-32010`. При работе через stdio
  клиент без закреплённой версии отправляет `initialize` после `-32010`. Обёртка лабораторной среды останавливает этот
  `ConnectAsync` запрос до того, `initialize` как он попадёт в сеть.
- **При HTTP 401 и 403 перехода на запасной вариант нет.** Они возвращаются как
  `HttpRequestException`, и отправляется только `server/discover` . Пустой
  HTTP 400 приводит к переходу на запасной вариант.
- **При истечении времени ожидания пробного запроса отправляется `notifications/cancelled`,** затем `initialize`.
- **Клиент с закреплённой версией всё равно выполняет пробный запрос,,** а затем выдаёт ошибку `McpException` до
  `initialize`. После `-32010`в сообщении по-прежнему говорится, что сервер «похоже, требует рукопожатие initialize»,
  поэтому изучите трассировку, чтобы выяснить настоящую причину.
- **Пустой результат `{}` обнаружения приводит к ошибке `JsonException`** вместо перехода
  на запасную версию.
- **Клиент не проверяет `structuredContent` результат обнаружения `outputSchema`.**
  Проверьте его самостоятельно.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->