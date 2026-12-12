# Tasks в C## (.NET)

Този урок е насочен към [спецификацията на MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Този вариант използва официалния
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
пакет вместо да изписва разширението на ръка. Първо прочетете
[общия преглед на урока](../../README.md) . Пълното практическо упражнение е [решението на Python](../python/README.md)
Това е по-малък пример. Той показва изричното включване, манипулатора на задачите,
периодичната проверка, отмяната и обвързването на всяка задача с извикващия, който я
е създал.

## Предварителни изисквания

| Инструмент или пакет | Версия |
| --- | --- |
| SDK за .NET | 10.0.404 (цел `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks е разширение и затова се разпространява в собствен пакет. Основният
`ModelContextProtocol` пакет не го включва.

## Файлове

| Файл | Какво прави |
| --- | --- |
| `TasksReport.csproj` | Проектът и фиксираните му версии на пакетите. |
| `ReportTools.cs` | Бавният `generate_report` инструмент. Той не знае за задачите. |
| `OwnedTaskStore.cs` | Обвивка `IMcpTaskStore` която обвързва всяка задача с извикващия, който я е създал. |
| `Program.cs` | Сървърът stdio. `AddReportServer` регистрира инструмента и извиква `WithTasks(store)`. |
| `SelfTest.cs` | Пет проверки за приемане спрямо реалния SDK, изпълнявани с `--self-test`. |

## Изпълнение на самопроверката

В тази директория:

```powershell
dotnet run -- --self-test
```

Изходният код е `0` само когато всички проверки преминат успешно. Очаквайте този изход. Идентификаторите на задачите
се различават при всяко изпълнение.

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

Първите четири проверки свързват двама извикващи — Alice и Bob — чрез потоци
в паметта. Всеки извикващ получава собствена инстанция на сървъра, но и двамата споделят едно хранилище
за задачи, подобно на двама влезли потребители на едно разгръщане. Последната проверка стартира тази
програма като сървър stdio в дъщерен процес.

Всеки клиент фиксира `McpClientOptions.ProtocolVersion` към `2026-07-28`, така че
сървър, който поддържа само по-стара редакция, проваля изпълнението. Той не преминава
към по-стара версия.

## Стартиране на сървъра

Без `--self-test`, програмата е MCP сървър stdio. Насочете към него MCP хост:
насочете го към него:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

Регистрационните съобщения се извеждат в stderr, защото stdout пренася съобщенията JSON-RPC.

## Как работи

Сървърът се включва еднократно:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` обявява разширението `io.modelcontextprotocol/tasks` и
обслужва `tasks/get`, `tasks/update`, както и `tasks/cancel`. По подразбиране всеки инструмент
може да се изпълнява като задача. Извикването се превръща в задача само когато заявката изрично го поиска:

- `CallToolAsync` не заявява изрично включване, така че резултатът се връща вградено заедно с
  `resultType: "complete"`.
- `CallToolAsTaskAsync` добавя разширението към заявката. Сървърът връща
  обект `CreateTaskResult` с `resultType: "task"`, идентификатор на задачата и интервал за проверка, след което изпълнява инструмента във фонов режим.
  след което изпълнява инструмента във фонов режим.
- `GetTaskAsync(taskId)` връща `working` докато задачата достигне състояние
  `completed`, `failed`, или `cancelled`. Изчаквайте `PollIntervalMs` между извикванията.
- `CancelTaskAsync(taskId)` само посочва, че искате задачата да бъде спряна. Продължавайте
  да проверявате, за да видите крайното състояние. Задача, чието изпълнение вече е приключило, запазва
  състоянието си.

## Обвързване на задачите с извикващия

`InMemoryMcpTaskStore` не проследява кой е създал дадена задача. Самостоятелно, всеки
клиент, който научи идентификатора на задача, може да я прочете или отмени. `OwnedTaskStore`
обвива споделеното хранилище по веднъж за всеки извикващ:

- `CreateTaskAsync` записва извикващия като собственик.
- `GetTaskAsync` връща `null` за задача на друг извикващ. След това SDK
  отговаря `-32602 Unknown task`, същата грешка като при липсващ идентификатор, така че
  никой не може да проучва идентификаторите на задачите на други извикващи.
- `SetCancelledAsync` и `ResolveInputRequestsAsync` предизвикват същата грешка
  за задача на друг извикващ.

Отказът на отмяна трябва да **предизвиква**. В SDK 2.4.1 обработчикът `tasks/cancel` на
игнорира `bool` която `SetCancelledAsync` връща. След това той отменя
изпълняваната работа, ако тя е в същата инстанция на сървъра, и винаги
потвърждава заявката. Проверката `different caller denied` се проваля, ако хранилището игнорира
извикващия или връща `false` вместо да предизвика грешка.

## Ограничения

- **Хранилище в паметта.** Задачите не се запазват при рестартиране. В
  [решението на Python](../python/README.md) е показано устойчиво хранилище SQLite, което
  продължава изпълнението на задача в нов процес.
- **Идентичността на извикващия е фиксиран низ.** При stdio има един локален потребител, затова
  сървърът използва `local:stdio`. При HTTP извлечете извикващия от
  удостоверения принципал. Това обвързване за HTTP е **НЕПРОВЕРЕНО**: този пример
  нито го реализира, нито го тества.
- **Надстройте двата пакета едновременно.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 зависи точно от `ModelContextProtocol` 2.4.1 (`[2.4.1]`), затова фиксирайте
  и двата пакета на една и съща версия. Прочетете
  [бележките към изданието](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  преди надстройването.
- **Първо надстройте клиентите.** От версия 2.4.1 резултатите от Tasks винаги включват
  `ttlMs`, а неограниченият срок на живот се изпраща като `"ttlMs": null`. Клиентите на Tasks
  от версия 2.4.0 не могат да прочетат това `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  Този сървър задава `DefaultTimeToLive` на 15 минути и затова изпраща число.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->