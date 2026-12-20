# C# картка міграції

> Цей урок присвячено [специфікації MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Скористайтеся цією карткою, щоб оновити# вузол MCP із версії 2025-11-25 до
2026-07-28 за допомогою офіційного# SDK 2.4.1 для .NET SDK 10.0.404. Тут описано виправлення
у версії 2.4.1 порівняно з 2.4.0, HTTP без збереження стану, клієнти з пошуком спершу, застарілі API та розташування розширення
Tasks.

## Вибір бібліотеки

- **Офіційний SDK.** Використовуйте C# SDK 2.4.1 із .NET SDK 10.0.404 (середовища виконання 10.0.15),
  для цільової платформи `net10.0`. C# належить до рівня 1 у
  [списку SDK](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: розміщення, впровадження залежностей і stdio.
  - `ModelContextProtocol.AspNetCore` 2.4.1: сервери Streamable HTTP
    (`WithHttpTransport` і `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 міститься в обох пакетах.
- **Один пакет — обидві версії.** На відміну від Java, окремого «сучасного»
  пакета немає. Версію вибирають за допомогою `ProtocolVersion` на сервері та
  параметрів клієнта.

## З 2.4.0 до 2.4.1

[Версія 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
вийшла 2026-12-04. Це виправлення серіалізації, а не зміна протоколу. Перегляд
[відмінностей](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
не зачіпає код пошуку чи узгодження версії клієнта. Три зміни:

- **Анотований вміст
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  У версії 2.4.0 вміст із `annotations` і посилання на ресурси з `icons`
  не вдавалося серіалізувати. Клієнт отримував `-32603` «Сталася помилка». Версія 2.4.1
  це виправляє.
- **Властивості зі значенням null
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  Тепер параметри серіалізатора за замовчуванням записують `null` властивості, визначені користувачем,
  у `structuredContent` та в аргументах інструментів, які надсилають клієнти. Протокольні
  типи й надалі не містять членів зі значенням null. Тепер сервер Tasks завжди записує `ttlMs`
  (`null` означає «без обмеження»), а клієнт Tasks версії 2.4.0 не може прочитати
  `"ttlMs": null`. Спершу оновіть клієнти Tasks або задайте сховищу скінченне значення
  `DefaultTimeToLive`.
- **Медіадані у вибірці
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  Дані зображень і аудіо у вибірці більше не кодуються base64 двічі.

Жодна з цих змін не впливає на виклики, які використовують приклади з уроку. Усі приклади C# у цьому уроці
зібрано за допомогою `0 Warning(s)` і `0 Error(s)` та успішно пройшли набір тестів на обох
версіях. Контрактні перевірки в
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) підтверджують ці два
виправлення. У версії 2.4.0 вони не проходять з очікуваної причини:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## Сервер: HTTP без збереження стану — за замовчуванням

`HttpServerTransportOptions.SessionMode` за замовчуванням використовує
`HttpServerSessionMode.Stateless` станом на 2026-07-28 (SEP-2567). `Stateless` — це
зручна властивість для `SessionMode`: `Stateless = true` вибирає
`HttpServerSessionMode.Stateless`. У прикладах уроку цей параметр задається явно, щоб
намір був очевидним:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | запити 2026-07-28 | `initialize` клієнтів |
| --- | --- | --- |
| `Stateless` (за замовчуванням) | Обробляється окремо для кожного запиту. Немає `Mcp-Session-Id`; GET, DELETE і `/sse` вимкнено. | Сеансу немає; кожен запит обробляється окремо. |
| `Stateful` | Відхиляється з `-32022`, тому клієнт із двома шляхами переходить на нижчу версію. | Отримайте сеанс. |
| `StatefulForInitializeClients` | Обробляється окремо для кожного запиту на тій самій кінцевій точці. | Отримайте сеанс. Це дає змогу поступово переносити клієнтів. |

Режим без збереження стану не може надсилати запити від сервера до клієнта. Натомість використовуйте запити
із кількома обмінами (`input_required`) ; див.
[урок 18](../../18-multi-round-trip/README.md). Параметри, які мають сенс лише
для сеансів, наприклад `IdleTimeout`, `MaxIdleSessionCount`, і
`EventStreamStore`, застаріли в режимі `MCP9006`.

`McpServerOptions.ProtocolVersion` визначає, що приймає сервер:

- `null`: усі п’ять версій. `initialize` клієнти отримують версію, яку запитали
  , або `2025-11-25`. Клієнти з пошуком отримують `2026-07-28`.
- `"2026-07-28"`: сервер відхиляє `initialize`.
- Старішу версію: сервер відхиляє метадані запиту 2026-07-28.

## Клієнт: спершу пошук, потім перехід на запасний варіант

`McpClientOptions.ProtocolVersion` керує узгодженням версії:

- **`null` (за замовчуванням).** Клієнт надає перевагу версії 2026-07-28 і виконує пробний запит за допомогою
  `server/discover`. Якщо пробний запит завершується помилкою або за тайм-аутом, клієнт переходить до
  `initialize` узгодження та знижує версію до тієї, яку пропонує сервер.
- **`"2026-07-28"`.** Це одночасно запитувана й мінімальна версія.
  Клієнт не переходить на запасний варіант; натомість він генерує `McpException` . Кожен
  запит містить `io.modelcontextprotocol/protocolVersion` у `_meta`.
- **Попередня версія, наприклад `"2025-11-25"`.** Клієнт пропускає пробний запит
  і використовує `initialize`.

Пробний запит очікує `DiscoverProbeTimeout`, за замовчуванням — 5 секунд. Дочірній процес stdio під час холодного запуску, наприклад
що `dotnet` завантажує DLL на завантаженому агенті збирання, може не встигнути за
ним. У такому разі клієнт із фіксованою версією генерує помилку «Сервер не підтримує запитувану
версію протоколу '2026-07-28'», а клієнт без фіксованої версії непомітно переходить на
`initialize`. Збільште тайм-аут для вузлів із холодним запуском:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

Це сталося під час перевірки версії 2.4.1. Коли одночасно виконувалися кілька наборів тестів,
тести клієнта SDK stdio в уроках 17 і 18 завершилися цією помилкою. Якщо запускати
їх окремо, обидва набори тестів пройшли двічі.

## Застарілі API попереджають під час компіляції

Roots, sampling і logging використовують спільний діагностичний `MCP9005`. Кожне повідомлення має вигляд
«Функція *застаріла* починаючи з версії специфікації 2026-07-28
і може бути видалена в майбутній версії. Докладніше див. SEP-2577.»
Це стосується таких членів:

- Roots: `McpClientHandlers.RootsHandler` і `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`, обидва `McpServer.SampleAsync`
  перевантаження, `McpServer.AsSamplingChatClient`, а також
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

Розглядайте кожне попередження як завдання з міграції. Перенесіть запити від сервера до клієнта на
запити з кількома обмінами, а не просто приховуйте попередження. Якщо потрібно
залишити виклик для старіших вузлів, вимкніть попередження `MCP9005` лише для цього виклику. Інші
застарілі API, які варто пошукати: `MCP9004` (застарілий SSE), `MCP9006` (лише для сеансів
параметри HTTP), а також `MCP9007` (`AuthorizationRedirectDelegate`; використовуйте
`AuthorizationCallbackHandler`). Див.
[перелік діагностичних повідомлень](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
Приклади C# у цьому репозиторії збираються без попереджень, отже жоден із них
не викликає ці API.

## Tasks — окремий пакет

Розширення Tasks постачається як
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
Його пакет залежить лише від `ModelContextProtocol [2.4.1]`, тому оновлюйте обидва
пакети одночасно. Воно не позначене як експериментальне.

- Сервер: `WithTasks(store)` оголошує підтримку `io.modelcontextprotocol/tasks` і
  обслуговує `tasks/get`, `tasks/update`, а також `tasks/cancel`.
- Клієнт: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`, а також
  `CallToolWithPollingAsync`.

Два недоліки, які потрібно усунути самостійно:

- `InMemoryMcpTaskStore` не прив’язує завдання до його викликувача.
- Обробник `tasks/cancel` підтверджує запит, навіть якщо сховище
  відхиляє його. Щоб відхилити скасування, сховище має згенерувати виняток.

Приклад [C# для Tasks](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
демонструє явне ввімкнення, опитування, скасування та сховище, яке прив’язує кожне завдання до його викликувача.

## Запуск

Використовуйте .NET SDK 10.0.404 і Python 3.13.17. Тести Python використовують лише
стандартну бібліотеку. Кожен блок запускайте з кореня репозиторію.

Ядро без збереження стану
([урок 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

Кілька обмінів
([урок 18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Тести Module 03 і перевірки контракту SDK: зберіть сім проєктів, перелічених
у [посібнику з тестування .NET](../../tests/dotnet/README.md), а потім виконайте:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

Очікувані результати для версії 2.4.1:

- **Збірка:** `0 Warning(s)` та `0 Error(s)` для кожного проєкту.
- **Перевірка протоколу уроку 17:** `Ran 5 tests` та `OK`.
- **перевірка транскрипту уроку 17:** `Ran 1 test` і `OK`. Тест відтворює всі
  дев’ять кроків спільного транскрипту обміну даними — від
  `first-request-without-discovery` до `missing-envelope`.
- **Перевірка протоколу уроку 18:** `Ran 5 tests` та `OK`.
- **Димові тести:** три `PASS contract` рядки (фіксація версії протоколу, структурований вивід із підтримкою null
  і анотований вміст), потім
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** п’ять `PASS` перевірок, потім
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

Ці перевірки охоплюють пошук, конверт запиту та помилки версій,
підказки кешування, прив’язані до викликувача дескриптори, запити з кількома обмінами та
розширення Tasks. Вони не охоплюють `subscriptions/listen` чи авторизацію.

## Вправа зі старим вузлом

Самоперевірка міграції [C# у](../solution/csharp/README.md) використовує зафіксовані версії
вузлів Python з [`solution/python`](../solution/python/README.md) із SDK
2.4.1. Вона записує дані обміну й підтверджує, яка версія використовувалася. Вам потрібен Python
версії 3.10 або новішої у вашому середовищі `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Очікуйте сім `PASS` перевірок, потім
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

Запуск підтверджує описану вище поведінку клієнта, а також показує деталі, які
інакше не охоплює ця картка:

- **Після будь-якої помилки JSON-RPC під час пробного запиту відбувається перехід на запасний варіант,** зокрема для `-32601`,
  `-32602`, `-32000`, а також у разі помилки дозволу `-32010`. Через stdio
  клієнт без фіксованої версії надсилає `initialize` після `-32010`. Обгортка лабораторного середовища
  `ConnectAsync` зупиняє це `initialize` до надсилання даних.
- **У разі HTTP 401 і 403 перехід на запасний варіант не відбувається.** Ці помилки передаються як
  `HttpRequestException`, і надсилається лише `server/discover` . Порожня відповідь HTTP 400 спричиняє перехід на запасний варіант.
  Порожня відповідь HTTP 400 спричиняє перехід на запасний варіант.
- **Після тайм-ауту пробного запиту надсилається `notifications/cancelled`,** а потім `initialize`.
- **Клієнт із фіксованою версією все одно виконує пробний запит,** і тоді генерує помилку `McpException` перед
  `initialize`. Після `-32010`, у повідомленні й далі сказано, що сервер «схоже, вимагає
  рукостискання ініціалізації», тому справжню причину шукайте в трасуванні.
- **Порожній `{}` результат пошуку призводить до помилки `JsonException`** замість переходу
  на запасний варіант.
- **Клієнт не перевіряє `structuredContent` на відповідність `outputSchema`.**
  Перевірте це самостійно.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->