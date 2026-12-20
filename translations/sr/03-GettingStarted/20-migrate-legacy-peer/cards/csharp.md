# C# водич за миграцију

> Ова лекција је намењена [спецификацији MCP-а 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Користите овај водич да пребаците C# MCP вршњака са ревизије 2025-11-25 на
2026-07-28 помоћу званичног C# SDK-а 2.4.1. Обухвата закрпу од 2.4.0 до 2.4.1
без промене протокола, HTTP без стања, клијенте који прво откривају могућности, застареле API-је и локацију
екстензије Tasks.

## Изаберите библиотеку

- **Званични SDK.** Користите C# SDK 2.4.1 у окружењу .NET SDK 10.0.404 (извршно окружење 10.0.15),
  који циља `net10.0`. C# је нивоа 1 на
  [списку SDK-ова](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: хостовање, убризгавање зависности и stdio.
  - `ModelContextProtocol.AspNetCore` 2.4.1: сервери Streamable HTTP
    (`WithHttpTransport` и `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 је укључен у оба пакета.
- **Један пакет, обе ревизије.** За разлику од Java-е, не постоји засебан „савремени“
  пакет. Ревизију бирате помоћу `ProtocolVersion` на серверу и
  опција клијента.

## Од 2.4.0 до 2.4.1

[Верзија 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
објављена је 2026-12-04. Ово је закрпа за серијализацију, а не промена протокола. Приказ
[поређења](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
не захвата код за откривање могућности нити преговарање клијента. Три измене:

- **Садржај са напоменама
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  У верзији 2.4.0, садржај са `annotations` и везама ка ресурсима са `icons`
  није могао да се серијализује. Клијент је добијао `-32603` „Дошло је до грешке.“ Верзија 2.4.1
  то исправља.
- **Својства са вредношћу null
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  Подразумеване опције серијализатора сада уписују `null` кориснички дефинисана својства,
  у `structuredContent` и у аргументима алата које клијенти шаљу. Типови
  протокола и даље изостављају чланове са вредношћу null. Сервер Tasks сада увек уписује `ttlMs`
  (`null` значи неограничено), а клијент Tasks верзије 2.4.0 не може да прочита
  `"ttlMs": null`. Прво надоградите клијенте Tasks или задајте складишту коначну вредност
  `DefaultTimeToLive`.
- **Медији у Sampling-у
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  Подаци слика и звука у Sampling-у више се не кодирају двапут у base64.

Ниједна од ових измена не утиче на позиве које користе примери у лекцији. Сваки пример за C# пример
направљен са `0 Warning(s)` и `0 Error(s)` прошао је свој скуп тестова на обе
верзије. Провере уговора у
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) доказују ове две
исправке. У верзији 2.4.0 падају са очекиваним разлогом:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## Сервер: HTTP без стања је подразумевани режим

`HttpServerTransportOptions.SessionMode` подразумевано користи
`HttpServerSessionMode.Stateless` од 2026-07-28 (SEP-2567). `Stateless` је
помоћно својство за `SessionMode`: `Stateless = true` бира
`HttpServerSessionMode.Stateless`. Примери у лекцији га постављају изричито, тако да је
намера јасна:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | захтеви верзије 2026-07-28 | `initialize` клијенти |
| --- | --- | --- |
| `Stateless` (подразумевано) | Опслужује се по захтеву. Нема `Mcp-Session-Id`; GET, DELETE и `/sse` су искључени. | Нема сесије; сваки захтев је самосталан. |
| `Stateful` | Одбија се са `-32022`, па клијент са две путање прелази на резервну опцију. | Добија сесију. |
| `StatefulForInitializeClients` | Опслужује се по захтеву на истој крајњој тачки. | Добија сесију. Користите ово за постепену миграцију клијената. |

Режим без стања не може да шаље захтеве од сервера ка клијенту. Уместо тога користите захтеве са више
размена (`input_required`) ; погледајте
[лекцију 18](../../18-multi-round-trip/README.md). Опције које имају смисла само
у сесијама, као што су `IdleTimeout`, `MaxIdleSessionCount`и
`EventStreamStore`, застареле су у режиму `MCP9006`.

`McpServerOptions.ProtocolVersion` одређује шта сервер прихвата:

- `null`: свих пет ревизија. `initialize` клијенти добијају верзију коју затраже
  или `2025-11-25`. Клијенти за откривање добијају `2026-07-28`.
- `"2026-07-28"`: сервер одбија `initialize`.
- Старија вредност: сервер одбија метаподатке по захтеву верзије 2026-07-28.

## Клијент: прво откривање, па резервна опција

`McpClientOptions.ProtocolVersion` управља преговарањем:

- **`null` (подразумевана верзија).** Клијент преферира верзију 2026-07-28 и проверава је помоћу
  `server/discover`. Ако провера врати грешку или истекне време, прелази на
  `initialize` руковање успостављањем везе и снижава верзију на ону коју сервер нуди.
- **`"2026-07-28"`.** Ово је и затражена и минимална верзија.
  Клијент никада не прелази на резервну опцију; уместо тога баца изузетак `McpException` . Сваки
  захтев садржи `io.modelcontextprotocol/protocolVersion` у `_meta`.
- **Старија верзија, као што је `"2025-11-25"`.** Клијент прескаче проверу
  и користи `initialize`.

Провера чека `DiscoverProbeTimeout`, подразумевано 5 секунди. Дете процеса stdio које се споро покреће, као што је
учитавање `dotnet` DLL-а на заузетом агенату за изградњу, може да прекорачи време чекања
на одговор. Тада клијент са фиксном верзијом баца изузетак „Сервер не подржава тражену
верзију протокола '2026-07-28'“, док клијент без фиксне верзије неприметно прелази на
`initialize`. Продужите временско ограничење за вршњаке који се споро покрећу:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

Ово се десило током провере верзије 2.4.1. Када је истовремено радило неколико скупова тестова,
тестови SDK клијента stdio у лекцијама 17 и 18 пали су са том грешком. Покренути
засебно, оба скупа су двапут прошла.

## Застарели API-ји упозоравају током компилације

Roots, Sampling и Logging деле дијагностичку `MCP9005`. Свака порука гласи
„Функција *функција* је застарела од верзије спецификације 2026-07-28
и може бити уклоњена у будућој верзији. Више информација потражите у SEP-2577.“
Погођени чланови:

- Roots: `McpClientHandlers.RootsHandler` и `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`, оба `McpServer.SampleAsync`
  преоптерећења, `McpServer.AsSamplingChatClient`и
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

Схватите свако упозорење као задатак за миграцију. Пребаците захтеве од сервера ка клијенту на
захтеве са више размена уместо да потискујете упозорење. Ако морате да
задржите позив за старије вршњаке, потисните `MCP9005` само око тог позива. Потражите и друге
застареле API-је: `MCP9004` (стари SSE), `MCP9006` (само за сесије
HTTP опције), и `MCP9007` (`AuthorizationRedirectDelegate`; користите
`AuthorizationCallbackHandler`). Погледајте
[списак дијагностика](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
Примери за C# у овом репозиторијуму се граде без упозорења, тако да ниједан од њих
не позива ове API-је.

## Tasks је засебан пакет

Екстензија Tasks испоручује се као
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
Његов пакет зависи тачно од `ModelContextProtocol [2.4.1]`, зато надоградите оба
заједно. Није означена као експериментална.

- Сервер: `WithTasks(store)` оглашава `io.modelcontextprotocol/tasks` и
  опслужује `tasks/get`, `tasks/update`, као и `tasks/cancel`.
- Клијент: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`, као и
  `CallToolWithPollingAsync`.

Два проблема која треба да решите сами:

- `InMemoryMcpTaskStore` не повезује задатак са позиваоцем.
- Обрађивач `tasks/cancel` потврђује захтев чак и када складиште
  одбије захтев. Да би одбио отказивање, складиште мора да баци изузетак.

Пример [за C# Tasks](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
приказује изричито укључивање, периодично проверавање, отказивање и складиште које повезује сваки задатак са позиваоцем.

## Покрените га

Користите .NET SDK 10.0.404 и Python 3.13.17. Python тестови користе само
стандардну библиотеку. Сваки блок покрените из корена репозиторијума.

Језгро без стања
([лекција 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

Више размена
([лекција 18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Тестови брзе провере модула 03 и провере уговора SDK-а: изградите седам пројеката наведених
у [водичу за тестирање .NET-а](../../tests/dotnet/README.md), а затим покрените:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

У верзији 2.4.1 очекујте следеће резултате:

- **Изградња:** `0 Warning(s)` и `0 Error(s)` за сваки пројекат.
- **Тест протокола за лекцију 17:** `Ran 5 tests` и `OK`.
- **тест транскрипта за лекцију 17:** `Ran 1 test` и `OK`. Тест поново извршава свих
  девет корака заједничког транскрипта на жици, од
  `first-request-without-discovery` до `missing-envelope`.
- **Тест протокола за лекцију 18:** `Ran 5 tests` и `OK`.
- **Тестови брзе провере:** три `PASS contract` линије (фиксирање верзије протокола, излаз са nullable вредношћу
  структурирани излаз и садржај са напоменама), затим
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** пет `PASS` провера, па
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

Ове провере обухватају откривање могућности, омотач по захтеву и грешке верзије,
наговештаје кеширања, руковаоце повезане са позиваоцем, захтеве са више размена и
екстензију Tasks. Не обухватају `subscriptions/listen` нити ауторизацију.

## Покрените проверу са старим вршњаком

Тест за самопроверу миграције [за C# за миграцију](../solution/csharp/README.md) користи замрзнуте
Python вршњаке у [`solution/python`](../solution/python/README.md) са SDK-ом
2.4.1. Он бележи размену на жици и доказује која је ревизија покренута. Потребан вам је Python
3.10 или новији у вашем `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Очекујте седам `PASS` провера, па
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

Покретање потврђује горе описано понашање клијента и приказује детаље које овај
водич иначе не обухвата:

- **Свака JSON-RPC грешка при провери доводи до преласка на резервну опцију,** укључујући `-32601`,
  `-32602`, `-32000`, као и грешку у вези са дозволама `-32010`. Преко stdio-а,
  клијент без фиксне верзије шаље `initialize` после `-32010`. Омотајући
  `ConnectAsync` прекида то `initialize` пре него што стигне до размене на жици.
- **HTTP 401 и 403 не доводе до преласка на резервну опцију.** Приказују се као
  `HttpRequestException`, а шаље се само `server/discover` . Празан одговор
  HTTP 400 доводи до преласка на резервну опцију.
- **Истек времена провере шаље `notifications/cancelled`,** па `initialize`.
- **Клијент са фиксном верзијом и даље врши проверу,** а затим баца изузетак `McpException` пре
  `initialize`. После `-32010`, порука и даље каже да сервер „изгледа
  захтева handshake за initialize“, зато погледајте траг да бисте сазнали стварни узрок.
- **Празан резултат `{}` откривања изазива изузетак `JsonException`** уместо преласка
  на резервну опцију.
- **Клијент не проверава `structuredContent` у односу на `outputSchema`.**
  Проверите то сами.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->