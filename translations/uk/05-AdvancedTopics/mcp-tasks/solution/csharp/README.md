# Завдання в C# (.NET)

У цьому уроці використовується [специфікація MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

У цьому варіанті використовується офіційний
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
пакет замість того, щоб створювати розширення вручну. Спершу прочитайте
[огляд уроку](../../README.md) . Рішення для [Python](../python/README.md)
містить повну лабораторну роботу. Тут наведено менший приклад. У ньому показано явне ввімкнення,
дескриптор завдання, опитування стану, скасування та прив’язування кожного завдання до викликувача, який
його створив.

## Попередні вимоги

| Засіб або пакет | Версія |
| --- | --- |
| Пакет SDK .NET | 10.0.404 (цільова `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks — це розширення, тому воно постачається в окремому пакеті. Основний
`ModelContextProtocol` пакет його не містить.

## Файли

| Файл | Призначення |
| --- | --- |
| `TasksReport.csproj` | Проєкт і фіксація версій його пакетів. |
| `ReportTools.cs` | Повільний `generate_report` інструмент. Він не знає про завдання. |
| `OwnedTaskStore.cs` | Обгортка `IMcpTaskStore` яка прив’язує кожне завдання до викликувача, який його створив. |
| `Program.cs` | Сервер stdio. `AddReportServer` реєструє інструмент і викликає `WithTasks(store)`. |
| `SelfTest.cs` | П’ять перевірок приймання для справжнього SDK; запускаються за допомогою `--self-test`. |

## Запустіть самоперевірку

У цьому каталозі:

```powershell
dotnet run -- --self-test
```

Код завершення дорівнює `0` лише якщо всі перевірки пройшли успішно. Очікуйте такий вивід. Ідентифікатори завдань
відрізняються під час кожного запуску.

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

Перші чотири перевірки з’єднують двох викликувачів, Алісу й Боба, через потоки
в пам’яті. Кожен викликувач отримує власний екземпляр сервера, але обидва використовують одне сховище
завдань — як два користувачі, що ввійшли в один екземпляр розгортання. Остання перевірка запускає цю
програму як сервер stdio в дочірньому процесі.

Кожен клієнт фіксує `McpClientOptions.ProtocolVersion` на `2026-07-28`, тому
сервер, який підтримує лише старішу редакцію, не пройде запуск. Перехід
на старішу версію не виконується.

## Запустіть сервер

Без `--self-test`програма є сервером MCP через stdio. Під’єднайте до нього хост MCP:
Спрямуйте його сюди:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

Журнали записуються в stderr, оскільки stdout передає повідомлення JSON-RPC.

## Принцип роботи

Сервер один раз вмикає підтримку:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` оголошує `io.modelcontextprotocol/tasks` розширення та
обслуговує `tasks/get`, `tasks/update`і `tasks/cancel`. За замовчуванням кожен інструмент
може виконуватися як завдання. Виклик стає завданням, лише якщо запит містить відповідний параметр:

- `CallToolAsync` не містить цього параметра, тож результат повертається одразу у відповіді разом із
  `resultType: "complete"`.
- `CallToolAsTaskAsync` додає розширення до запиту. Сервер повертає
  об’єкт `CreateTaskResult` із `resultType: "task"`, ідентифікатором завдання та інтервалом опитування стану, а потім запускає інструмент у фоновому режимі.
  після чого інструмент виконується у фоновому режимі.
- `GetTaskAsync(taskId)` повертає `working` доки завдання не досягне стану
  `completed`, `failed`або `cancelled`. Зачекайте `PollIntervalMs` між викликами.
- `CancelTaskAsync(taskId)` лише вказує, що ви хочете зупинити завдання. Продовжуйте
  опитувати стан, щоб побачити остаточний статус. Завдання, яке вже завершилося, зберігає свій
  статус.

## Прив’язування завдань до викликувача

`InMemoryMcpTaskStore` не відстежує, хто створив завдання. Саме по собі будь-який
клієнт, який дізнається ідентифікатор завдання, може прочитати його або скасувати. `OwnedTaskStore`
обгортає спільне сховище окремо для кожного викликувача:

- `CreateTaskAsync` записує викликувача як власника.
- `GetTaskAsync` повертає `null` для завдання іншого викликувача. Тоді SDK
  повертає `-32602 Unknown task`, таку саму помилку, як і для відсутнього ідентифікатора, тож
  ніхто не може перевіряти, чи існують ідентифікатори завдань інших викликувачів.
- `SetCancelledAsync` і `ResolveInputRequestsAsync` викидають ту саму помилку
  для завдання іншого викликувача.

Відмова в скасуванні має **викидати**. У SDK 2.4.1 обробник `tasks/cancel` скасування
ігнорує `bool` повернення `SetCancelledAsync` якого. Потім він скасовує
роботу, що ще виконується, якщо вона запущена в тому самому екземплярі сервера, і завжди
підтверджує запит. Перевірка `different caller denied` завершується помилкою, якщо сховище ігнорує
викликувача або повертає `false` замість того, щоб викинути помилку.

## Обмеження

- **Сховище в пам’яті.** Завдання не зберігаються після перезапуску. Рішення для
  [Python](../python/README.md) показує стійке сховище SQLite, яке
  відновлює завдання в новому процесі.
- **Ідентифікатор викликувача — фіксований рядок.** У stdio є один локальний користувач, тому
  сервер використовує `local:stdio`. У разі роботи через HTTP визначайте викликувача за
  автентифікованим суб’єктом. Це прив’язування для HTTP **НЕ ПЕРЕВІРЕНО**: у цьому прикладі
  не реалізовано й не протестовано.
- **Оновлюйте обидва пакети разом.** `ModelContextProtocol.Extensions.Tasks`
  Версія 2.4.1 залежить саме від `ModelContextProtocol` 2.4.1 (`[2.4.1]`), тому зафіксуйте версію
  для обох пакетів однаковою. Перш ніж оновлюватися, прочитайте
  [примітки до випуску](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  .
- **Спочатку оновіть клієнти.** Починаючи з версії 2.4.1, результати Tasks завжди містять
  `ttlMs`, а необмежений термін дії передається як `"ttlMs": null`. Клієнти Tasks
  на версії 2.4.0 не можуть прочитати це `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  Цей сервер задає `DefaultTimeToLive` на 15 хвилин, тому надсилає числове значення.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->