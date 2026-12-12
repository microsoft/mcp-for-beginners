# C# карта за миграция

> Този урок е насочен към [спецификацията MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Използвайте тази карта, за да прехвърлите C# MCP peer от редакцията 2025-11-25 към
2026-07-28 с официалния C# SDK 2.4.1. Тя обхваща корекцията от 2.4.0 до 2.4.1
без промяна на версията, HTTP без състояние, клиенти с приоритетно откриване, оттеглени API и къде се намира
разширението Tasks.

## Изберете библиотеката

- **Официален SDK.** Използвайте C# SDK 2.4.1 със .NET SDK 10.0.404 (среда за изпълнение 10.0.15),
  с целева рамка `net10.0`. C# е от ниво 1 в
  [списъка на SDK](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: хостване, инжектиране на зависимости и stdio.
  - `ModelContextProtocol.AspNetCore` 2.4.1: сървъри Streamable HTTP
    (`WithHttpTransport` и `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 се получава чрез двата пакета.
- **Един пакет, и двете редакции.** За разлика от Java, няма отделен „модерен“
  пакет. Избирате редакцията с `ProtocolVersion` на сървъра и
  опции на клиента.

## От 2.4.0 до 2.4.1

[Версия 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
излезе на 2026-12-04. Това е корекция на сериализацията, а не промяна на протокола. Изгледът за
[сравнение](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
не засяга кода на клиента за откриване или договаряне. Трите промени са:

- **Анотирано съдържание
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  В 2.4.0 съдържанието с `annotations` и връзките към ресурси с `icons`
  не се сериализираха успешно. Клиентът получаваше `-32603` „Възникна грешка.“ Версия 2.4.1
  отстранява проблема.
- **Свойства с null
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  Опциите на сериализатора по подразбиране вече записват `null` дефинираните от потребителя свойства,
  в `structuredContent` и в аргументите на инструментите, изпращани от клиентите. Типовете на протокола
  все още пропускат членове със стойност null. Сървър на Tasks вече винаги записва `ttlMs`
  (`null` означава неограничен брой), а клиент на Tasks 2.4.0 не може да прочете
  `"ttlMs": null`. Първо надстройте клиентите на Tasks или задайте на хранилището краен
  `DefaultTimeToLive`.
- **Медийни данни за sampling
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  Изображенията и аудиоданните за sampling вече не се кодират два пъти в base64.

Нито една от тези промени не засяга извикванията в примерите от урока. Всеки C# пример
създаден с `0 Warning(s)` и `0 Error(s)` премина набора си от тестове и с двете
версии. Проверките на договора в
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) доказват двете
корекции. При 2.4.0 те се провалят по очакваната причина:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## Сървър: HTTP без състояние е режимът по подразбиране

`HttpServerTransportOptions.SessionMode` по подразбиране е
`HttpServerSessionMode.Stateless` към 2026-07-28 (SEP-2567). `Stateless` е
удобно свойство върху `SessionMode`: `Stateless = true` избира
`HttpServerSessionMode.Stateless`. Примерите в урока задават стойността изрично, така че
намерението да е ясно:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | заявки от 2026-07-28 | `initialize` клиенти |
| --- | --- | --- |
| `Stateless` (по подразбиране) | Обслужват се по заявка. Няма `Mcp-Session-Id`; GET, DELETE и `/sse` са изключени. | Няма сесия; всяка заявка е самостоятелна. |
| `Stateful` | Отхвърля се с `-32022`, затова клиент с два пътя преминава към резервния вариант. | Получава се сесия. |
| `StatefulForInitializeClients` | Обслужват се по заявка на същата крайна точка. | Получава се сесия. Използвайте това, за да мигрирате клиентите постепенно. |

Режимът без състояние не може да изпраща заявки от сървър към клиент. Вместо това използвайте заявки с множество
обиколки (`input_required`) ; вижте
[урок 18](../../18-multi-round-trip/README.md). Опциите, които имат смисъл само
при наличие на сесии, като `IdleTimeout`, `MaxIdleSessionCount`и
`EventStreamStore`, са остарели при `MCP9006`.

`McpServerOptions.ProtocolVersion` определя какво приема сървърът:

- `null`: и петте редакции. `initialize` клиентите получават желаната от тях версия
  или `2025-11-25`. Клиентите с откриване получават `2026-07-28`.
- `"2026-07-28"`: сървърът отхвърля `initialize`.
- По-ранна стойност: сървърът отхвърля метаданните на заявка за 2026-07-28.

## Клиент: първо откриване, после резервен вариант

`McpClientOptions.ProtocolVersion` управлява договарянето:

- **`null` (по подразбиране).** Клиентът предпочита 2026-07-28 и изпраща пробна заявка с
  `server/discover`. Ако пробната заявка върне грешка или изтече времето за изчакване, той се връща към
  `initialize` договарянето и преминава към версия, която сървърът предлага.
- **`"2026-07-28"`.** Това е едновременно заявената и минималната версия.
  Клиентът никога не използва резервна версия; вместо това хвърля `McpException` . Всяка
  заявка съдържа `io.modelcontextprotocol/protocolVersion` в `_meta`.
- **Предишна версия, например `"2025-11-25"`.** Клиентът пропуска пробната заявка
  и използва `initialize`.

Пробната заявка изчаква `DiscoverProbeTimeout`, като стойността по подразбиране е 5 секунди. Дете на stdio със студен старт, например
зареждане на DLL на зает агент за компилация, може да надхвърли `dotnet` това време. След това фиксиран към версия клиент хвърля „Сървърът не поддържа заявената
версия на протокола '2026-07-28'“, а клиент без фиксирана версия тихомълком преминава към
. Увеличете времето за изчакване за партньори със студен старт:
`initialize`Това се случи при проверката на 2.4.1. Когато едновременно се изпълняваха няколко набора от тестове,

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

тестовете на клиента на SDK за stdio в уроци 17 и 18 се провалиха с тази грешка. Изпълнени
самостоятелно, и двата набора преминаха успешно два пъти.
Това се случи при проверката на 2.4.1. Когато едновременно се изпълняваха няколко набора от тестове,

## Оттеглените API издават предупреждения при компилиране

Roots, sampling и logging използват диагностичен `MCP9005`. Всяко съобщение гласи
„Функцията *на* е оттеглена от версията на спецификацията 2026-07-28
и може да бъде премахната в бъдеща версия. Вижте SEP-2577 за повече информация.“
Засегнатите членове са:

- Roots: `McpClientHandlers.RootsHandler` и `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`, и двете `McpServer.SampleAsync`
  претоварвания, `McpServer.AsSamplingChatClient`, и
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

Третирайте всяко предупреждение като задача за миграция. Преминете към
заявки с множество обиколки вместо да потискате предупреждението. Ако трябва
да запазите извикване за по-стари партньори, потиснете `MCP9005` само около това извикване. Други
остарели API, за които да следите: `MCP9004` (остарели SSE), `MCP9006` (само за сесии
HTTP опции), и `MCP9007` (`AuthorizationRedirectDelegate`; използвайте
`AuthorizationCallbackHandler`). Вижте
[списъка с диагностики](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
Примерите на C# в това хранилище се компилират без предупреждения, така че никой от тях не
извиква тези API.

## Tasks е отделен пакет

Разширението Tasks се предоставя като
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
Пакетът му зависи точно от `ModelContextProtocol [2.4.1]`, затова надстройте и двата
едновременно. Не е маркиран като експериментален.

- Сървър: `WithTasks(store)` обявява `io.modelcontextprotocol/tasks` и
  обслужва `tasks/get`, `tasks/update`, и `tasks/cancel`.
- Клиент: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`, и
  `CallToolWithPollingAsync`.

Два пропуска, които трябва да отстраните сами:

- `InMemoryMcpTaskStore` не обвързва задача с нейния извикващ клиент.
- Обработчикът `tasks/cancel` потвърждава заявката дори когато хранилището
  я отхвърли. За да откаже отмяна, хранилището трябва да хвърли изключение.

Примерът [на C# за Tasks](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
показва включване по избор, периодична проверка, отмяна и хранилище, което обвързва всяка задача с нейния извикващ клиент.

## Изпълнете го

Използвайте .NET SDK 10.0.404 и Python 3.13.17. Тестовете на Python използват само
стандартната библиотека. Всеки блок започва от корена на хранилището.

Ядро без състояние
([урок 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

Множество обиколки
([урок 18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Тестове за бърза проверка на модул 03 и проверки на договора на SDK: компилирайте седемте проекта, изброени
в [ръководството за тестване на .NET](../../tests/dotnet/README.md), след което изпълнете:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

Очаквани резултати при 2.4.1:

- **Компилира се:** `0 Warning(s)` и `0 Error(s)` за всеки проект.
- **Тестът на протокола от урок 17:** `Ran 5 tests` и `OK`.
- **тестът на транскрипта от урок 17:** `Ran 1 test` и `OK`. Тестът възпроизвежда всичките
  девет стъпки от споделения транскрипт на обмена, от
  `first-request-without-discovery` до `missing-envelope`.
- **Тестът на протокола от урок 18:** `Ran 5 tests` и `OK`.
- **Тестовете за бърза проверка:** три `PASS contract` реда (фиксиране на версията на протокола, структурирания изход с nullable стойност
  и анотираното съдържание), след което
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** пет `PASS` проверки, след което
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

Тези проверки обхващат откриването, обвивката на заявка и грешките във версиите,
подсказките за кеширане, манипулаторите, обвързани с извикващия клиент, заявките с множество обиколки и
разширението Tasks. Те не обхващат `subscriptions/listen` или оторизацията.

## Изпълнете проверката със стар партньор

Самопроверката за миграция на [C# задвижва](../solution/csharp/README.md) замразените
партньори на Python в [`solution/python`](../solution/python/README.md) със SDK
2.4.1. Тя записва обмена и доказва коя редакция е изпълнена. Нужен ви е Python
3.10 или по-нова версия на `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Очаквайте седем `PASS` проверки, след което
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

Изпълнението потвърждава описаното по-горе поведение на клиента и показва подробности, които иначе
не са обхванати от тази карта:

- **Всеки JSON-RPC error при пробната заявка води до преминаване към резервния вариант,** включително `-32601`,
  `-32602`, `-32000`, както и грешката за разрешения `-32010`. При stdio
  клиентът без фиксирана версия изпраща `initialize` след `-32010`. Обвивката на лабораторната среда
  `ConnectAsync` спира това `initialize` преди да достигне до обмена.
- **HTTP 401 и 403 не водят до преминаване към резервния вариант.** Те се показват като
  `HttpRequestException`, а се изпраща само `server/discover` . Празен
  HTTP 400 води до преминаване към резервния вариант.
- **При изтичане на времето за пробната заявка се изпраща `notifications/cancelled`,** след това `initialize`.
- **Клиент с фиксирана версия все пак изпраща пробна заявка,** и след това хвърля `McpException` преди
  `initialize`. След `-32010`, съобщението все още гласи, че сървърът „изглежда
  изисква заявката initialize“, така че прегледайте трасето, за да установите истинската причина.
- **Празен `{}` резултат от откриването води до изключение `JsonException`** вместо да премине към резервния вариант
  .
- **Клиентът не проверява `structuredContent` срещу `outputSchema`.**
  Проверете го сами.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->