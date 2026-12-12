# Мигриране на ноемврийски peer с C# SDK

> Този урок е насочен към [спецификацията MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Стартирайте същите фиксирани стари и нови peer-и на MCP като в
[решението на Python](../python/README.md) с официалния C# SDK,
`ModelContextProtocol` 2.4.1 и докажете по данните по мрежата коя версия е изпълнена. Прочетете
прегледа на [урока](../../README.md) и [картата на# C](../../cards/csharp.md)
най-напред.

Самопроверката отговаря на същите въпроси за C# като тестовете на Python
за Python:

- Достига ли клиентът до 2026-07-28 без `initialize` ръкостискане?
- Преминава ли към 2025-11-25 само когато го разрешите?
- Съобщава ли ясно за тихо понижаване на версията?
- Разграничава ли „неподдържано“ от „неуспешно“?

## Предварителни изисквания

- **..NET SDK 10.0.404.** Проектът е насочен към `net10.0`.
- **Python 3.10 или по-нова версия** във вашата `PATH` среда, като `python`. CI използва 3.13.17. Peer-ите използват само стандартната библиотека на Python, така че няма нищо за инсталиране
  с pip. За да използвате друг интерпретатор, задайте
  променливата на средата, `PYTHON` например
  стойност `$env:PYTHON = "py"`.

Единственият NuGet пакет е `ModelContextProtocol` 2.4.1. След това `dotnet restore`,
самопроверката не се нуждае от мрежа: всички peer-и се изпълняват на вашата машина, а HTTP
peer слуша на `127.0.0.1`.

## Какво има в тази папка

| Файл | Роля |
| --- | --- |
| `MigrationLab.csproj` | Конзолно приложение. Третира предупрежденията като грешки. |
| `Program.cs` | Входна точка. Изпълнява самопроверката. `--trace-dir <folder>` също записва по един JSON Lines trace за всеки сценарий. |
| `SelfTest.cs` | Седемте проверки. Показва `PASS` или `FAIL` за всяка от тях и излиза с код 1, ако някоя проверка е неуспешна. |
| `LabPolicy.cs` | Правилата на лабораторната работа върху SDK: `ProveRevision`, `RequireModern` пазителят на trace-а, `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`и малка програма за `outputSchema` проверка. |
| `Wire.cs` | Записващите компоненти и средствата за стартиране на peer-ите. |

Peer-ите не се копират. Самопроверката стартира фиксираните peer-и в
[`../python`](../python/README.md) с `python`, така че всеки език да обменя
същите байтове:

| Peer | Използва се като |
| --- | --- |
| `auth_error_peer.py` | Съвременният peer: строг сървър от 2026-07-28. С `WEATHER_TOKEN=let-me-in`, `get_forecast` работи. Без него извикването завършва неуспешно с `-32010`. `--guard-discover` отказва и пробата. |
| `legacy_peer.py` | Фиксиран сървър от 2025-11-25. `--discover-error` определя как отговаря `server/discover`. |
| `broken_peer.py` | Неактивен peer, който никога не отговаря (`--mode silent`) или записва не-JSON (`--mode garbage`). |
| `http_peer.py` | Фиксиран Streamable HTTP сървър от 2025-11-25, който отговаря `server/discover` с 400, 401 или 403. |

## Изпълнение

От корена на хранилището:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Очакван изход. Първият ред показва пълния път на вашата машина, а
времената може да варират:

```text
Peers: ...\03-GettingStarted\20-migrate-legacy-peer\solution\python (Python: python)
PASS 1 modern peer, no initialize: modern 2026-07-28; sent server/discover, tools/list, tools/call; structuredContent matches outputSchema
PASS 2 old peer falls back: method-not-found (-32601), invalid-params (-32602), implementation-defined (-32000) -> 2025-11-25, call works, trace guard flags it; empty-result fails loudly (JsonException, no initialize)
PASS 3 pinned client refuses downgrade: McpException before initialize; sent server/discover; proof unproven
PASS 4 silent and dead peers are bounded: silent discover -> cancelled, 2025-11-25 in 0.5s; pinned refuses in 0.5s (McpException); dead silent fails in 1.5s (TimeoutException, unproven); dead garbage fails in 1.5s (TimeoutException, unproven)
PASS 5 auth never selects an era: HTTP 401 -> HttpRequestException, no initialize; HTTP 403 -> HttpRequestException, no initialize; HTTP 400 -> 2025-11-25 (pinned refuses); stdio -32010 -> SDK sends initialize, peer answers -32022 (UnsupportedProtocolVersionException); lab wrapper stops it before initialize (PermissionDeniedException) but lets -32601 fall back; pinned SDK sends no initialize but reports a version mismatch, so the trace classifies -32010
PASS 6 unsupported is not failed: resources unsupported, get_alerts unsupported (no request sent); get_forecast without token failed (-32010), still 2026-07-28
PASS 7 output schema negative case: legacy_peer.py (2025-11-25): SDK accepted it, helper failed it; auth_error_peer.py (2026-07-28): SDK accepted it, helper failed it -> $.temperature_c: expected number; 'conditions' is missing
PASS Migration lab self-test: 7 checks in 9.6s, protocol 2026-07-28, ModelContextProtocol 2.4.1.
```

Изпълнението отнема около 10 секунди, като по-голямата част е за стартиране на процесите на Python. Всяко изчакване
има ограничение: пробата към неотговарящи peer-и изтича след 0,5 секунди, неактивните peer-и се отхвърлят
за до 6 секунди, а всеки сценарий има краен срок от 30 секунди.

За да запазите мрежовите trace-ове, подайте папка:

```powershell
dotnet run --no-build -- --trace-dir traces
```

Всеки файл съдържа по един JSON обект за всяко съобщение, с `seq`, `dir`
(`client->server` или `server->client`), HTTP състоянието за HTTP сценарии,
и JSON-RPC `message`. C# trace-овете не се добавят към хранилището, защото всяко изпълнение
проверява едни и същи факти. Изтрийте папката, когато приключите.

## Как се записва обменът по мрежата

SDK не записва обмена по мрежата вместо вас, затова лабораторната работа го записва под клиента:

- **stdio.** `RecordingClientTransport` обгръща `StdioClientTransport`. То
  записва всяко `JsonRpcMessage` съобщение, което клиентът изпраща, и всяко съобщение, което SDK
  получава.
- **HTTP.** `RecordingHandler`, `DelegatingHandler` на `HttpClient` , който
  `HttpClientTransport` използва, записва тялото на всяка заявка и
  състоянието и тялото на отговора.

`ProveRevision` след това определя периода само въз основа на тези съобщения. Успешният
`initialize` доказва използване на старата версия. Успешният `server/discover`, последван само от
заявки, съдържащи `io.modelcontextprotocol/protocolVersion` в `_meta`,
доказва използване на новата версия. Всичко останало е недоказано.

Съкратеният trace на новата версия. Не се изпраща `initialize` , а всяка заявка
съдържа версията:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

Trace-ът при преминаване към старата версия срещу `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## Какво доказва всяка проверка

Правилата в **получер** цитат са от спецификацията. Редовете, означени с *практика,* са решения на тази
лабораторна работа, а не изисквания на спецификацията.

| Проверка | Какво доказва | Правило |
| --- | --- | --- |
| 1. Съвременен peer, без `initialize` | При `ProtocolVersion` зададена стойност, `null`клиентът договаря 2026-07-28 с `auth_error_peer.py`. Обменът по мрежата е точно `server/discover`, `tools/list`, `tools/call`. Всяка заявка носи версията в `_meta`. `structuredContent` съвпада с `outputSchema`, а `RequireModern` успява. | Клиент, поддържащ и двата периода **ТРЯБВА** първо да пробва с `server/discover` преди всяка друга заявка ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. Старият peer задейства преминаване към старата версия | `-32601`, `-32602`, а `-32000` при пробата водят до `initialize`. `NegotiatedProtocolVersion` все още работи, `2025-11-25`, `get_forecast` съобщава за старата версия и `ProveRevision` хвърля `RequireModern` . Празен `SilentDowngradeException`резултат от discover води до изключение `{}` и не изпраща `JsonException` Задействането на преминаването `initialize`. | НЕ ТРЯБВА **да зависи от конкретен код на грешка** stdio ([3. Клиентът с фиксирана версия отказва понижаването](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| При | зададено, `ProtocolVersion = "2026-07-28"`клиентът хвърля `McpException` („не поддържа заявената версия на протокола '2026-07-28'“) след пробата и преди `initialize`. В обмена по мрежата има само `server/discover`, а доказателството е неубедително. | Клиент, поддържащ само новата версия, **ТРЯБВА** първо да пробва, така че да се провали предвидимо и „да покаже на потребителя полезна грешка с конкретни насоки“ ([управлението на версиите](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| 4. Времето за изчакване при неотговарящи и неактивни peer-и е ограничено | Peer, който игнорира пробата, получава `notifications/cancelled` след изтичането на 0,5-секундния `DiscoverProbeTimeout`, след което `initialize`, и приключва на 2025-11-25. При фиксирана версия същият peer завършва неуспешно с `McpException`. Неактивният peer — който мълчи или записва невалидни данни — завършва неуспешно с `TimeoutException` за до 6 секунди, а trace-ът му остава неубедителен. | Старите сървъри отговарят с „грешки, определени от реализацията, (обикновено `-32601` или `-32602`) или изобщо не отговарят“ ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). Ограничението от 6 секунди е *практика*. |
| 5. Удостоверяването никога не определя периода | При HTTP отговорите 401 и 403 на пробата водят до `HttpRequestException`, като се изпраща само `server/discover` . Празен отговор 400 задейства преминаване към 2025-11-25, а клиентът с фиксирана версия го отказва. При stdio SDK отговаря на `-32010` пробата, като изпраща `initialize`. `LabPolicy.ConnectAsync` блокира това `initialize` преди да стигне до обмена по мрежата и въпреки това позволява на `-32601` peer да премине към старата версия. | Клиент, поддържащ двата периода, **МОЖЕ** първо да изпрати заявка за новата версия, а при `400 Bad Request` това **ТРЯБВА** да провери тялото ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). Отговорите 401 и 403 се дължат на [упълномощаването](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), а не на версията. Отказът от преминаване към старата версия след `-32010` е *практика*: — умишлено отклонение на лабораторната работа от буквалния текст на спецификацията. |
| 6. Неподдържано не означава неуспешно | При стария peer, `resources` не се поддържа, защото `ServerCapabilities.Resources` е `null`, а `resources/list` не се изпраща. `get_alerts` не се поддържа, защото `tools/list` не го включва, а `tools/call` не се изпраща. Извикване `get_forecast` без токена завършва неуспешно с `-32010`, а клиентът остава на 2026-07-28 без `initialize`. | *Практика.* Неподдържано означава да изберете друг път. Неуспешно означава, че трябва да разследвате. |
| 7. Негативен случай за схемата на изхода | При `--bad-output`зададено и двата peer-а връщат `"temperature_c": "warm"` и няма `conditions`. `CallToolAsync` връща този резултат без грешка и в двата периода. `TryToolAsync` го проверява спрямо `outputSchema` и съобщава `failed`. | Сървърите **ТРЯБВА** да връщат структурирани резултати, съответстващи на схемата на изхода, а клиентите **ТРЯБВА** да ги валидират ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Всяка проверка се проваля по правилната причина. Когато проверката на разрешенията в
`RefusePermissionDowngrade` и проверката на схемата бяха изключени, проверки 5 и 7
се провалиха и изпълнението приключи с код 1:

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## Какво прави SDK 2.4.1

Тези поведения произтичат от изпълненията по-горе и от
[`McpClientImpl.cs` във v2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
Самопроверката потвърждава всяко от тях, така че промяна в SDK, която ги изменя, води до неуспешно
изпълнение.

- **Всяка грешка JSON-RPC при пробата задейства преминаване към старата версия,** с изключение на `-32020`, `-32021`,
  и `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  Това включва `-32010`. SDK не третира грешка с разрешенията като специален случай,
  поради което лабораторната работа обгръща `ConnectAsync`.
- **HTTP 400 и 404 задействат преминаване към старата версия. Други състояния не го правят**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  401 или 403 се показва като `HttpRequestException`, така че при HTTP SDK
  вече отказва да приеме грешка с разрешенията за сигнал за периода.
- **Изтичането на времето за пробата задейства преминаване към старата версия**
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  Клиентът също изпраща `notifications/cancelled` за пробата.
- **Клиент с фиксирана версия все пак изпраща проба,** и после хвърля `McpException` преди
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  Съобщението гласи, че сървърът „изглежда изисква ръкостискането initialize“,
  дори когато пробата е била отказана с `-32010`. Прегледайте trace-а, за да откриете
  истинската причина.
- **Празният резултат от discover не е сигнал за преминаване към старата версия.** `{}` хвърля
  `JsonException` защото липсват задължителни `DiscoverResult` членове. В таблицата stdio на
  урока „резултат, който не е `DiscoverResult`“ се третира като
  стара версия, а лабораторната работа на Python преминава към нея. Клиентът на C# вместо това се проваля с ясно съобщение.
- **Клиентът не валидира `structuredContent`.** `CallToolAsync`
  връща съдържание, което нарушава `outputSchema` без грешка. Валидирайте го
  сами, както `TryToolAsync` прави.
- **Четецът stdio пропуска редове, които не са JSON**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  Връстник, който изпраща безсмислици, изглежда същият като мълчалив, а записващият модул
  не може да види тези редове, защото се намира над парсера.

`SchemaCheck` в `LabPolicy.cs` покрива само ключовите думи, използвани в схемите на лабораторията:
`type`, `enum`, `required`, `properties`, `items`, и `false` схема. В
продукционна среда използвайте пълен валидатор за JSON Schema 2020-12.

## НЕПОТВЪРДЕНО

Тези случаи не се тестват, затова този README не твърди нищо за тях отвъд
това, което казва изходният код на SDK:

- **`-32022` при наличие на взаимно поддържана версия или при липса на такава.** Фиксираните
  възли поддържат само една съвременна версия, така че не могат да задействат пътя за повторен опит на SDK
  при повторен опит
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` и `-32021` при пробната заявка.** Нито един фиксиран възел не ги изпраща. Изходният код
  преповдига и двете изключения, без резервен вариант
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx, пренасочвания и изчаквания на HTTP.** `http_peer.py` само
  отговаря на 400, 401 и 403.
- **Linux и macOS.** Самотестът премина успешно само в Windows. CI го изпълнява на
  `ubuntu-24.04`, което все още не е наблюдавано за този проект.
- **Студени стартирания.** Отговарящите възли получават 10-секунден
  `DiscoverProbeTimeout`, както подсказва [C# карта](../../cards/csharp.md) предполага.
  Самотестът все още не е измерван на натоварен агент за компилации.
- **OAuth и `subscriptions/listen`.** Лабораторията не обхваща нито едно от двете.

Върнете се към [общия преглед на урока](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->