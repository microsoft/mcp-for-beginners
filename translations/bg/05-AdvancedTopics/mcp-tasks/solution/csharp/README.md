# Задачи в C# (.NET)

Този урок е предназначен за [спецификацията на MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Този вариант използва официалния пакет
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
вместо да написва разширението на ръка. Първо прочетете
[общия преглед на урока](../../README.md) най-напред. Решението на [Python](../python/README.md)
е пълната лабораторна работа. Това е по-малък пример. Той показва изричното активиране, обработчика на задачата
и периодичното проверяване, отмяната и обвързването на всяка задача с клиента, който я
е създал.

## Предварителни изисквания

| Инструмент или пакет | Версия |
| --- | --- |
| .NET SDK | 10.0.404 (цел `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks е разширение, затова се разпространява в отделен пакет. Основният
`ModelContextProtocol` пакет не го включва.

## Файлове

| Файл | Предназначение |
| --- | --- |
| `TasksReport.csproj` | Проектът и фиксираните му версии на пакетите. |
| `ReportTools.cs` | Бавният `generate_report` инструмент. Той не знае за задачите. |
| `OwnedTaskStore.cs` | Обвивка, `IMcpTaskStore` която обвързва всяка задача с клиента, който я е създал. |
| `Program.cs` | Сървърът за stdio `AddReportServer` регистрира инструмента и извиква `WithTasks(store)`. |
| `SelfTest.cs` | Пет проверки за приемане спрямо реалния SDK, изпълнявани с `--self-test`. |

## Изпълнение на самотеста

В тази директория:

```powershell
dotnet run -- --self-test
```

Кодът за изход е `0` само ако всички проверки преминат успешно. Очаквайте този изход. Идентификаторите на задачите
са различни при всяко изпълнение.

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

Първите четири проверки свързват двама клиенти, Алис и Боб, чрез потоци в паметта.
Всеки клиент получава собствена инстанция на сървъра, но и двамата споделят едно хранилище за задачи,
както двама влезли в системата потребители на едно разполагане. Последната проверка стартира тази
програма като stdio сървър в дъщерен процес.

Всеки клиент фиксира `McpClientOptions.ProtocolVersion` към `2026-07-28`, така че
сървър, който поддържа само по-стара редакция, проваля изпълнението. Той не преминава
към по-стара версия.

## Стартиране на сървъра

Без `--self-test`, програмата е MCP stdio сървър. Насочете MCP хост
към него:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

Регистрационните съобщения се записват в stderr, защото stdout пренася съобщенията JSON-RPC.

## Как работи

Сървърът активира разширението еднократно:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` обявява разширението `io.modelcontextprotocol/tasks` и
предоставя `tasks/get`, `tasks/update`и `tasks/cancel`. По подразбиране всеки инструмент
може да се изпълнява като задача. Едно извикване се превръща в задача само когато заявката изрично го посочи:

- `CallToolAsync` не го посочва, затова резултатът се връща вградeн в отговора с
  `resultType: "complete"`.
- `CallToolAsTaskAsync` добавя разширението към заявката. Сървърът връща
  обект `CreateTaskResult` с `resultType: "task"`, идентификатор на задача и интервал за проверяване, след което
  изпълнява инструмента във фонов режим.
- `GetTaskAsync(taskId)` връща `working` докато задачата достигне състояние
  `completed`, `failed`или `cancelled`. Изчаквайте `PollIntervalMs` между извикванията.
- `CancelTaskAsync(taskId)` само посочва, че искате задачата да бъде спряна. Продължете
  да проверявате за окончателния статус. Задачата, която вече е завършила, запазва своя
  статус.

## Обвързване на задачите с клиента

`InMemoryMcpTaskStore` не проследява кой е създал дадена задача. Само по себе си, всеки
клиент, който научи идентификатора на задача, може да я прочете или отмени. `OwnedTaskStore`
обвива споделеното хранилище по веднъж за всеки клиент:

- `CreateTaskAsync` записва клиента като собственик.
- `GetTaskAsync` връща `null` за задача на друг клиент. След това SDK
  отговаря с `-32602 Unknown task`, същата грешка като при липсващ идентификатор, така че
  никой не може да проверява идентификаторите на задачи на други клиенти.
- `SetCancelledAsync` и `ResolveInputRequestsAsync` изхвърлят същата грешка
  за задача на друг клиент.

Отказът за отмяна трябва да **изхвърля**. В SDK 2.4.1 обработчикът `tasks/cancel` на
игнорира `bool` грешката, която `SetCancelledAsync` връща. След това той отменя
изпълняваната работа, ако тя е на същата инстанция на сървъра, и винаги
потвърждава заявката. Проверката `different caller denied` се проваля, ако хранилището пренебрегне
клиента или върне `false` вместо да изхвърли грешка.

## Ограничения

- **Хранилище в паметта.** Задачите не се запазват при рестартиране. Решението на
  [Python](../python/README.md) показва устойчиво хранилище SQLite, което
  продължава задача от нов процес.
- **Идентичността на клиента е фиксиран низ.** stdio има един локален потребител, затова
  сървърът използва `local:stdio`. При HTTP определяйте клиента въз основа на
  удостоверения принципал. Това HTTP обвързване е **НЕПОТВЪРДЕНО**: в този пример
  не се реализира и не се тества.
- **Обновявайте двата пакета заедно.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 зависи точно от `ModelContextProtocol` 2.4.1 (`[2.4.1]`), затова фиксирайте
  и двата към една и съща версия. Прочетете
  [бележките към версията](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  преди да ги обновите.
- **Първо обновете клиентите.** От версия 2.4.1 резултатите от Tasks винаги включват
  `ttlMs`, а неограниченият срок се подава като `"ttlMs": null`. Клиентите на Tasks
  от версия 2.4.0 не могат да прочетат тази стойност. `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  Този сървър задава `DefaultTimeToLive` на 15 минути, затова изпраща число.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->