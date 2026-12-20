# Задаци у C# (.NET)

Ова лекција користи [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ова варијанта користи званични
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
пакет уместо ручног писања проширења. Прво прочитајте
[преглед лекције](../../README.md) најпре. Комплетно решење за [Python](../python/README.md)
је цео практични задатак. Ово је мањи пример. Приказује изричито укључивање, руковање задацима, проверу статуса, отказивање и како да повежете сваки задатак са позиваоцем који
га је
направио.

## Предуслови

| Алат или пакет | Верзија |
| --- | --- |
| .NET SDK | 10.0.404 (циљна платформа `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks је проширење, па се испоручује у засебном пакету. Основни
`ModelContextProtocol` пакет га не садржи.

## Датотеке

| Датотека | Њена намена |
| --- | --- |
| `TasksReport.csproj` | Пројекат и верзије његових пакета. |
| `ReportTools.cs` | Спори `generate_report` алат. Не зна ништа о задацима. |
| `OwnedTaskStore.cs` | Обавијајући `IMcpTaskStore` омотач који повезује сваки задатак са позиваоцем који га је направио. |
| `Program.cs` | stdio сервер. `AddReportServer` региструје алат и позива `WithTasks(store)`. |
| `SelfTest.cs` | Пет провера прихватања у односу на прави SDK, покренутих помоћу `--self-test`. |

## Покрените самопроверу

У овом директоријуму:

```powershell
dotnet run -- --self-test
```

Излазни код је `0` само ако све провере прођу. Очекујте овај излаз. ID-ови задатака
разликују се при сваком покретању.

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

Прве четири провере повезују два позиваоца, Алис и Боба, преко токова
у меморији. Сваки позивалац добија сопствену инстанцу сервера, али деле једно складиште
задатака, као два пријављена корисника једне инсталације. Последња провера покреће овај
програм као stdio сервер у подређеном процесу.

Сваки клијент захтева верзију `McpClientOptions.ProtocolVersion` за `2026-07-28`, па ће
сервер који подржава само старију ревизију пасти на овој провери. Неће се вратити
на старију верзију.

## Покрените сервер

Без `--self-test`, програм је MCP сервер преко stdio-а. Усмерите MCP хост
ка њему:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

Евиденција се шаље на stderr, јер stdout преноси JSON-RPC поруке.

## Како функционише

Сервер једном укључује подршку:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` оглашава проширење `io.modelcontextprotocol/tasks` и
опслужује `tasks/get`, `tasks/update`, као и `tasks/cancel`. Подразумевано, сваки алат
може да се покрене као задатак. Позив постаје задатак само када захтев то изричито затражи:

- `CallToolAsync` не тражи изричито укључивање, па се резултат враћа непосредно са
  `resultType: "complete"`.
- `CallToolAsTaskAsync` додаје проширење захтеву. Сервер враћа
  одговор са `CreateTaskResult` и `resultType: "task"`, ID-ом задатка и интервалом провере, а затим покреће алат у позадини.
  Затим покреће алат у позадини.
- `GetTaskAsync(taskId)` враћа `working` док задатак не достигне стање
  `completed`, `failed`, или `cancelled`. Сачекајте `PollIntervalMs` између позива.
- `CancelTaskAsync(taskId)` само означава да желите да се задатак заустави. Наставите
  да проверавате статус како бисте видели коначно стање. Задатак који је већ завршен задржава своје
  стање.

## Повежите задатке са позиваоцем

`InMemoryMcpTaskStore` не прати ко је направио задатак. Самостално, сваки
клијент који сазна ID задатка може да га прочита или откаже. `OwnedTaskStore`
једном обавија дељено складиште за сваког позиваоца:

- `CreateTaskAsync` бележи позиваоца као власника.
- `GetTaskAsync` враћа `null` за задатак другог позиваоца. SDK затим
  враћа `-32602 Unknown task`, исту грешку као за ID који не постоји, тако да
  нико не може да испитује ID-ове задатака других позивалаца.
- `SetCancelledAsync` и `ResolveInputRequestsAsync` бацају исту грешку
  за задатак другог позиваоца.

Одбијање отказивања мора да **баци изузетак**. У верзији SDK-а 2.4.1, руковалац `tasks/cancel` захтева
игнорише `bool` који `SetCancelledAsync` враћа. Затим отказује
посао који је у току ако се извршава на истој инстанци сервера и увек
потврђује пријем. Провера `different caller denied` не успева ако складиште игнорише
позиваоца или врати `false` уместо да баци изузетак.

## Ограничења

- **Складиште у меморији.** Задаци се не чувају после поновног покретања. Решење за
  [Python](../python/README.md) приказује трајно SQLite складиште које
  наставља задатак у новом процесу.
- **Идентитет позиваоца је фиксни низ.** stdio има једног локалног корисника, па
  сервер користи `local:stdio`. Преко HTTP-а, изведите позиваоца из
  аутентификованог принципала. Ово повезивање преко HTTP-а је **НЕПРОВЕРЕНО**: овај пример
  ни имплементира нити тестира.
- **Надоградите оба пакета истовремено.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 зависи тачно од `ModelContextProtocol` 2.4.1 (`[2.4.1]`), зато фиксирајте верзију
  оба пакета на исту. Прочитајте
  [напомене о издању](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  пре надоградње.
- **Прво надоградите клијенте.** Почев од верзије 2.4.1, резултати Tasks увек садрже
  `ttlMs`, а неограничен рок трајања се шаље као `"ttlMs": null`. Клијенти Tasks-а
  у верзији 2.4.0 не могу да прочитају тај формат `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  Овај сервер поставља `DefaultTimeToLive` на 15 минута, па шаље број.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->