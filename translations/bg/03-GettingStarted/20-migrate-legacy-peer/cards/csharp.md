# C# карта за миграция

> Този урок е предназначен за [спецификацията MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Използвайте тази карта, за да мигрирате C# peer от редакцията 2025-11-25 към
2026-07-28 с официалния C# SDK 2.4.1. Тя обхваща корекцията
за версия 2.4.0 към 2.4.1, HTTP без състояние, клиенти с приоритетно откриване, остарели API и къде се намира
разширението Tasks.

## Изберете библиотеката

- **Официален SDK.** Използвайте C# SDK 2.4.1 с .NET SDK 10.0.404 (среда за изпълнение 10.0.15),
  като целева версия `net10.0`. C# е от ниво 1 в
  [списъка на SDK](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: хостване, инжектиране на зависимости и stdio.
  - `ModelContextProtocol.AspNetCore` 2.4.1: сървъри с HTTP потоци
    (`WithHttpTransport` и `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 се включва и чрез двата пакета.
- **Един пакет, и двете редакции.** За разлика от Java, няма отделен пакет „модерен“
  пакет. Редакцията се избира с `ProtocolVersion` на сървъра и с
  опциите на клиента.

## От 2.4.0 до 2.4.1

[Версия 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
беше пусната на 2026-12-04. Това е корекция на сериализацията, а не промяна на протокола. Изгледът за
[сравнение](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
не засяга кода за откриване или договаряне на клиента. Трите промени са:

- **Анотирано съдържание
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  Във версия 2.4.0 съдържанието с `annotations` и връзките към ресурси с `icons`
  не се сериализираха. Клиентът получаваше `-32603` „Възникна грешка.“ Версия 2.4.1
  поправя това.
- **Свойства с null стойност
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  Опциите на сериализатора по подразбиране вече записват `null` дефинираните от потребителя свойства,
  в `structuredContent` и в аргументите на инструментите, които клиентите изпращат. Типовете на протокола все така пропускат членове със стойност null. Сървър на Tasks вече винаги записва
  означава неограничено `ttlMs`
  (`null` ; клиент на Tasks от версия 2.4.0 не може да прочете). Първо надстройте клиентите на Tasks или задайте на хранилището крайна стойност за
  `"ttlMs": null`то.
  `DefaultTimeToLive`.
- **Медийни данни за Sampling
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  Данните за изображения и аудио при Sampling вече не се кодират два пъти в base64.

Нито една от тези промени не засяга извикванията, показани в примера на урока. Всеки пример на C# пример
изграден с `0 Warning(s)` и `0 Error(s)` премина набора си от тестове и с двете
версии. Проверките на договора в
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) доказват двете
поправки. Във версия 2.4.0 те се провалят по основателна причина:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## Сървър: HTTP без състояние е режимът по подразбиране

`HttpServerTransportOptions.SessionMode` по подразбиране е
`HttpServerSessionMode.Stateless` към 2026-07-28 (SEP-2567). `Stateless` е
удобно свойство върху `SessionMode`: `Stateless = true` избира
`HttpServerSessionMode.Stateless`. Примерите в урока задават това изрично, за да е видимо
намерението:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | заявки от 2026-07-28 | `initialize` клиенти |
| --- | --- | --- |
| `Stateless` (по подразбиране) | Обслужва се за всяка заявка. Няма `Mcp-Session-Id`; GET, DELETE и `/sse` са изключени. | Няма сесия; всяка заявка е самостоятелна. |
| `Stateful` | Отхвърля се с `-32022`, затова клиент с два пътя преминава към резервния вариант. | Получете сесия. |
| `StatefulForInitializeClients` | Обслужва се за всяка заявка на същата крайна точка. | Получете сесия. Използвайте това, за да мигрирате клиентите постепенно. |

Режимът без състояние не може да изпраща заявки от сървъра към клиента. Вместо това използвайте заявки с множество обмени
заявки (`input_required`) ; вижте
[урок 18](../../18-multi-round-trip/README.md). Опциите, които имат смисъл само
при сесии, като `IdleTimeout`, `MaxIdleSessionCount`и
`EventStreamStore`, са остарели в режим `MCP9006`.

`McpServerOptions.ProtocolVersion` определя какво приема сървърът:

- `null`: и петте редакции. `initialize` клиентите получават исканата от тях версия
  или `2025-11-25`. Клиентите за откриване получават `2026-07-28`.
- `"2026-07-28"`: сървърът отхвърля `initialize`.
- По-стара стойност: сървърът отхвърля метаданните за заявки на 2026-07-28.

## Клиент: първо откриване, после резервен вариант

`McpClientOptions.ProtocolVersion` управлява договарянето:

- **`null` (по подразбиране).** Клиентът предпочита 2026-07-28 и изпраща пробна заявка с
  `server/discover`. Ако пробната заявка върне грешка или изтече времето ѝ, клиентът преминава към
  `initialize` договарянето и се връща към версия, която сървърът предлага.
- **`"2026-07-28"`.** Това е едновременно исканата и минималната версия.
  Клиентът никога не преминава към резервна версия; вместо това генерира `McpException` . Всеки
  заявка съдържа `io.modelcontextprotocol/protocolVersion` в `_meta`.
- **По-стара версия, например `"2025-11-25"`.** Клиентът пропуска пробната заявка
  и използва `initialize`.

Пробната заявка изчаква `DiscoverProbeTimeout`, като по подразбиране времето е 5 секунди. Дъщерен процес stdio със студен старт, например
зареждащ DLL файл на натоварен агент за изграждане, може да не успее да отговори `dotnet` навреме. Тогава клиент с фиксирана версия генерира грешката „Сървърът не поддържа исканата
версия на протокола „2026-07-28““, а клиент без фиксирана версия тихо преминава към
. Увеличете времето за изчакване за партньори със студен старт:
`initialize`Това се случи при валидирането на 2.4.1. Когато няколко набора тестове се изпълняваха едновременно,

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

тестовете на SDK клиента stdio в уроци 17 и 18 се провалиха с тази грешка. При самостоятелно изпълнение
и двата набора преминаха успешно два пъти.
Остарелите API издават предупреждения при компилиране

## Roots, Sampling и Logging споделят диагностично

. Всяко съобщение гласи `MCP9005`„Функцията
е остаряла от версията на спецификацията *нататък* и може да бъде премахната в бъдеща версия. Вижте SEP-2577 за повече информация.“
Засегнатите членове са:
Roots:

- и `McpClientHandlers.RootsHandler` Sampling: `McpServer.RequestRootsAsync`.
- , и двете `McpClientHandlers.SamplingHandler`претоварвания, `McpServer.SampleAsync`
  , както и `McpServer.AsSamplingChatClient`Logging:
  `McpServerOptions.MaxSamplingOutputTokens`.
- Третирайте всяко предупреждение като задача за миграция. Преминете към `McpServer.AsClientLoggerProvider`.

заявки с множество обмени вместо да потискате предупреждението. Ако трябва
да запазите извикване за по-стари партньори, потиснете
само около това извикване. Други `MCP9005` остарели API, които да потърсите:
стар SSE `MCP9004` (само за сесии), `MCP9006` (опции за HTTP
и); използвайте `MCP9007` (`AuthorizationRedirectDelegate`. Вижте
`AuthorizationCallbackHandler`)списъка с диагностики
[Примерите на C](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
в това хранилище се изграждат без предупреждения, затова никой от тях# не
извиква тези API.

## Tasks е отделен пакет

Разширението Tasks се разпространява като
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
Зависимостите на пакета са точно `ModelContextProtocol [2.4.1]`, затова надстройте и двата
едновременно. Не е маркиран като експериментален.

- Сървър: `WithTasks(store)` обявява `io.modelcontextprotocol/tasks` и
  обслужва `tasks/get`, `tasks/update`, а `tasks/cancel`.
- Клиент: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`и
  `CallToolWithPollingAsync`.

Има две празнини, които трябва да попълните сами:

- `InMemoryMcpTaskStore` не свързва дадена задача с нейния извикващ.
- Обработчикът `tasks/cancel` потвърждава заявката дори когато хранилището
  я отхвърля. За да откаже отмяна, хранилището трябва да генерира изключение.

Примерът [на C# за Tasks](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
показва изричното включване, анкетирането, отмяната и хранилище, което свързва всяка задача с нейния извикващ.

## Стартирайте го

Използвайте .NET SDK 10.0.404 и Python 3.13.17. Тестовете на Python използват само стандартната
библиотека. Всеки блок започва от основната директория на хранилището.

Ядро без състояние
([урок 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

Множество обмени
([урок 18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Проверки за димно тестване на модул 03 и проверки на договора на SDK: изградете седемте проекта, посочени
в [ръководството за тестове на .NET](../../tests/dotnet/README.md), след което изпълнете:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

Очаквани резултати във версия 2.4.1:

- **Изгражда се:** `0 Warning(s)` и `0 Error(s)` за всеки проект.
- **Тест на протокола за урок 17:** `Ran 5 tests` и `OK`.
- **тест на транскрипта за урок 17:** `Ran 1 test` и `OK`. Тестът възпроизвежда всичките
  девет стъпки от общия транскрипт на обмена, от
  `first-request-without-discovery` до `missing-envelope`.
- **Тест на протокола за урок 18:** `Ran 5 tests` и `OK`.
- **Димни тестове:** три `PASS contract` реда (фиксирана версия на протокола, nullable
  структуриран изход и анотирано съдържание), след това
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** пет `PASS` проверки, след това
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

Тези проверки обхващат откриването, обвивката за всяка заявка и грешките за версии,
подсказките за кеширане, дескрипторите, свързани с извикващия, заявките с множество обмени и
разширението Tasks. Те не обхващат `subscriptions/listen` нито

## Изпълнете проверката със стар партньор

Самопроверката за миграция на [C# управлява](../solution/csharp/README.md) замразените
партньори на Python в [`solution/python`](../solution/python/README.md) с SDK версия
2.4.1. Тя записва обмена и доказва коя редакция е използвана. Необходима ви е версия на Python
3.10 или по-нова на вашата `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Очаквайте седем `PASS` проверки, след това
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

Изпълнението потвърждава описаното по-горе поведение на клиента и показва подробности, които тази
карта иначе не обхваща:

- **При всяка JSON-RPC грешка на пробната заявка се преминава към резервния вариант,** включително `-32601`,
  `-32602`, `-32000`, както и грешката за разрешение `-32010`. При stdio клиентът без фиксирана версия
  изпраща `initialize` след `-32010`. Обвивката на лабораторията
  `ConnectAsync` спира това `initialize` преди да стигне до обмена.
- **При HTTP 401 и 403 не се преминава към резервния вариант.** Те се показват като
  `HttpRequestException`, и се изпраща само `server/discover` . Празен отговор
  HTTP 400 води до преминаване към резервния вариант.
- **При изтичане на времето за пробната заявка се изпраща `notifications/cancelled`,** после `initialize`.
- **Клиентът с фиксирана версия все пак изпраща пробна заявка,** и после генерира грешка `McpException` преди
  `initialize`. След `-32010`, съобщението все още гласи, че сървърът „изглежда
  изисква заявка за инициализация“, затова проверете проследяването, за да откриете истинската причина.
- **Празен резултат от `{}` откриването води до грешка `JsonException`** вместо до преминаване към резервен
  вариант.
- **Клиентът не проверява `structuredContent` спрямо `outputSchema`.**
  Проверете го сами.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->