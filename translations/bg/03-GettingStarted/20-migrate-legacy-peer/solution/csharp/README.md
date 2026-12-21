# Мигриране на peer от ноември с# SDK

> Този урок е за [спецификацията MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Стартирайте едни и същи фиксирани стари и нови MCP peers като
[решението на Python](../python/README.md) с официалния# SDK за C,
`ModelContextProtocol` 2.4.1, и докажете по мрежовия обмен коя версия е била използвана. Първо прочетете
прегледа на [урока](../../README.md) и [картата за# C](../../cards/csharp.md)
.

Самопроверката дава отговори на същите въпроси за C# на които тестовете за Python отговарят
за Python:

- Достига ли клиентът до 2026-07-28 без `initialize` договаряне?
- Преминава ли към 2025-11-25 само когато го разрешите?
- Проваля ли се ясно при тихо понижаване на версията?
- Разграничават ли се „неподдържано“ и „неуспешно“?

## Предварителни изисквания

- **.NET SDK 10.0.404.** Проектът е насочен към `net10.0`.
- **Python 3.10 или по-нова версия** на вашата `PATH` система `python`. CI използва версия 3.13.17. В
  peer-ите се използва само стандартната библиотека на Python, така че няма нищо за инсталиране
  чрез pip. За да използвате друг интерпретатор, задайте променливата на `PYTHON` средата,
  например `$env:PYTHON = "py"`.

Единственият NuGet пакет е `ModelContextProtocol` 2.4.1. След това `dotnet restore`,
самопроверката не се нуждае от мрежа: всеки peer работи на вашата машина, а HTTP
peer слуша на `127.0.0.1`.

## Какво има в тази папка

| Файл | Предназначение |
| --- | --- |
| `MigrationLab.csproj` | Конзолно приложение. Третира предупрежденията като грешки. |
| `Program.cs` | Входна точка. Стартира самопроверката. `--trace-dir <folder>` също записва по един JSON Lines trace за всеки сценарий. |
| `SelfTest.cs` | Седемте проверки. За всяка извежда `PASS` или `FAIL` и завършва с код 1, ако някоя проверка е неуспешна. |
| `LabPolicy.cs` | Правилата на лабораторията върху SDK: `ProveRevision`, защитата на `RequireModern` trace-а, `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`и малък `outputSchema` проверяващ модул. |
| `Wire.cs` | Записващите модули и стартиращите peer-и. |

Peer-ите не са копирани. Самопроверката стартира фиксираните peer-и в
[`../python`](../python/README.md) с `python`, така че всеки език обменя
едни и същи байтове:

| Peer | Използва се като |
| --- | --- |
| `auth_error_peer.py` | Съвременният peer: строг сървър за 2026-07-28. С `WEATHER_TOKEN=let-me-in`, `get_forecast` работи. Без него извикването завършва с грешка `-32010`. `--guard-discover` също отказва пробната заявка. |
| `legacy_peer.py` | Фиксиран сървър за 2025-11-25. `--discover-error` избира как да отговори `server/discover`. |
| `broken_peer.py` | Неактивен peer, който никога не отговаря (`--mode silent`) или изпраща невалиден JSON (`--mode garbage`). |
| `http_peer.py` | Фиксиран сървър Streamable HTTP за 2025-11-25, който отговаря `server/discover` с код 400, 401 или 403. |

## Стартиране

От корена на хранилището:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Очакван резултат. Първият ред показва пълния път на вашата машина, а
времената варират:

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
има ограничение: тихите peer-и получават таймаут от 0,5 секунди за пробната заявка, неактивните peer-и се провалят
до 6 секунди, а всеки сценарий има краен срок от 30 секунди.

За да запазите мрежовите trace-ове, подайте папка:

```powershell
dotnet run --no-build -- --trace-dir traces
```

Всеки файл съдържа по един JSON обект за съобщение, с `seq`, `dir`
(`client->server` или `server->client`), HTTP статусът за HTTP сценарии,
и JSON-RPC `message`. C# trace-овете не се добавят към хранилището, защото всяко изпълнение
проверява едни и същи факти. Изтрийте папката, когато приключите.

## Как се записва мрежовият обмен

SDK не записва мрежовия обмен вместо вас, затова лабораторията го записва под клиента:

- **stdio.** `RecordingClientTransport` обгръща `StdioClientTransport`. Той
  записва всеки `JsonRpcMessage` изпратен от клиента и всяко съобщение, което SDK
  получава обратно.
- **HTTP.** `RecordingHandler`, `DelegatingHandler` в `HttpClient` използва, записва тялото на всяка заявка и тялото на отговора
  `HttpClientTransport` както и статуса му.
  След това определя периода само въз основа на тези съобщения. Успешен

`ProveRevision` потвърждава използване на старата версия. Успешен
`initialize` , последван само от `server/discover`заявки, които носят
в `io.modelcontextprotocol/protocolVersion` потвърждава използване на новата версия. Всичко останало не е доказано. `_meta`,
Съкратен съвременен trace. Не се изпраща

, а всяка заявка `initialize` съдържа версията:
Trace за преминаване към резервна версия при

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

Проверката за резервен режим с `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## Какво доказва всяка проверка

Правилата в **удебелен шрифт** са цитати от спецификацията. Редовете, отбелязани като *практика,* са инженерни решения на тази
лаборатория, а не изисквания на спецификацията.

| Проверка | Какво доказва | Правило |
| --- | --- | --- |
| 1. Съвременен peer, без `initialize` | С оставено `ProtocolVersion` клиентът договаря 2026-07-28 с `null`. Мрежовият обмен е точно `auth_error_peer.py`. Всяка заявка съдържа версията в `server/discover`, `tools/list`, `tools/call`съвпада с `_meta`. `structuredContent` , а `outputSchema`е успешен. `RequireModern` Клиент, който поддържа и двата периода | ТРЯБВА **да изпрати пробна заявка с** преди всяка друга заявка `server/discover` stdio ([2. Старият peer задейства резервния режим](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| , а | `-32601`, `-32602`при пробната заявка водят до `-32000` все още работи, `initialize`. `NegotiatedProtocolVersion` обозначава старата версия и `2025-11-25`, `get_forecast` извежда `ProveRevision` . Празен резултат от `RequireModern` поражда изключение `SilentDowngradeException`и не изпраща `{}` Резервният режим `JsonException` НЕ ТРЯБВА `initialize`. | да зависи от един конкретен код на грешка **stdio** 3. Клиентът, фиксиран към новата версия, отказва понижаването ([Със зададено](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| клиентът извежда изключение | след пробната заявка и преди `ProtocolVersion = "2026-07-28"`. В мрежовия обмен има само `McpException` (, а доказателството е неубедително.) Клиент само за новата версия `initialize`ТРЯБВА `server/discover`първо да изпрати пробна заявка, за да се провали предвидимо и „да покаже на потребителя полезна грешка“ | версиониране **4. Тихите и неактивните peer-и имат ограничено време** Peer, който пренебрегва пробната заявка, получава ([след пробното изчакване от 0,5 секунди](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| , след това | , и преминава към 2025-11-25. При фиксирана версия същият peer се проваля с `notifications/cancelled` . Неактивен peer — без отговор или с невалидни данни — се проваля `DiscoverProbeTimeout`до 6 секунди, а trace-ът му остава недоказан. `initialize`Старите сървъри връщат „грешки, определени от реализацията, `McpException`обикновено `TimeoutException` или | или изобщо не отговарят“ (stdio `-32601` . Ограничението от 6 секунди е `-32602`) практика ([5. Удостоверяването никога не избира период](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))При HTTP отговори 401 и 403 на пробната заявка пораждат *, а се изпраща само*. |
| . Празен отговор 400 задейства преминаване към 2025-11-25, а клиентът с фиксирана версия го отказва. При stdio SDK отговаря на | пробна заявка, като изпраща `HttpRequestException`блокира заявката `server/discover` преди да стигне до мрежата и все пак позволява на `-32010` peer да премине към старата версия. `initialize`. `LabPolicy.ConnectAsync` Клиент с поддръжка на двата периода `initialize` МОЖЕ `-32601` първо да опита съвременна заявка и при | да **ПРОВЕРИ** тялото `400 Bad Request` Streamable HTTP **. Отговорите 401 и 403 са свързани с** упълномощаването ([, а не с версионирането. Отказът от преминаване към стара версия след](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility))е [практика](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)— умишлено отклонение на лабораторията от буквалния текст на спецификацията. `-32010` 6. Неподдържаното не е неуспешно *При стария peer,*: е неподдържано, защото |
| е | , а не се изпраща `resources` . `ServerCapabilities.Resources` е неподдържано, защото `null`не го съдържа, а не се изпраща `resources/list` . Извикване `get_alerts` без токена завършва с грешка `tools/list` , а клиентът остава на 2026-07-28 без `tools/call` Проверка на отрицателен случай за схемата на изхода `get_forecast` При зададено `-32010`и двата peer-а връщат `initialize`. | *и не изпращат.* връща този резултат без грешка и в двата периода. |
| го проверява спрямо | и отчита `--bad-output`Сървърите `"temperature_c": "warm"` ТРЯБВА `conditions`. `CallToolAsync` да връщат структурирани резултати, съответстващи на схемата на изхода, а клиентите `TryToolAsync` ТРЯБВА `outputSchema` да ги валидират `failed`. | tools **Всяка проверка се проваля по правилната причина. Когато проверката на разрешенията в** и проверката на схемата бяха изключени, проверки 5 и 7 **се провалиха, а изпълнението завърши с код 1:** Какво прави SDK 2.4.1 ([Тези поведения произтичат от горните изпълнения и от](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

във v2.4.1
`RefusePermissionDowngrade` Самопроверката проверява всяко от тях, така че промяна в SDK, която ги изменя, води до неуспешно
изпълнение.

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## Всяка грешка JSON-RPC при пробната заявка задейства преминаване към старата версия

освен
[`McpClientImpl.cs` и](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
L380-L392
Това включва

- **. SDK не третира грешка с разрешенията като специален случай,,** поради което лабораторията обгръща `-32020`, `-32021`,
  Грешки HTTP 400 и 404 задействат преминаване към стара версия. Другите статуси не го правят `-32022`
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  Отговор 401 или 403 се показва като `-32010`, така че при HTTP SDK
  вече отказва да тълкува грешка с разрешенията като признак за периода. `ConnectAsync`.
- **Таймаут на пробната заявка задейства преминаване към стара версия**
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  Клиентът изпраща и `HttpRequestException`за пробната заявка.
  Клиентът с фиксирана версия все пак изпраща пробна заявка
- **и след това извежда изключение**
  ([преди](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  L437-L449 `notifications/cancelled` В съобщението се казва, че сървърът „изглежда изисква ръкостискането initialize“,
- **дори когато пробната заявка е била отказана с,** . Прегледайте trace-а, за да откриете `McpException` действителната причина.
  `initialize`
  ([Празен резултат от discover не е сигнал за преминаване към стара версия](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  извежда изключение
  защото липсват задължителните `-32010`членове. Таблицата за stdio в
  урока третира „резултат, който не е
- **“ като.** `{}` стара версия, а лабораторията за Python преминава към нея. Клиентът за C
  `JsonException` вместо това се проваля ясно. `DiscoverResult` Резултат от discover, който не съдържа
  е неподдържан, защото `DiscoverResult`не го включва, а не се изпраща
  Приема се за неподдържано, защото# не го включва, а не се изпраща
- **Клиентът не валидира `structuredContent`.** `CallToolAsync`
  връща съдържание, което нарушава `outputSchema` без грешка. Валидирайте го
  сами, както `TryToolAsync` прави.
- **Четецът на stdio пропуска редове, които не са JSON**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  Насрещен участник, който изпраща безсмислици, изглежда по същия начин като мълчалив участник, а записващият модул
  не може да види тези редове, защото се намира над парсера.

`SchemaCheck` в `LabPolicy.cs` обхваща само ключовите думи, използвани в схемите на лабораторията:
`type`, `enum`, `required`, `properties`, `items`, и `false` схема.
В производствена среда използвайте пълен валидатор за JSON Schema 2020-12.

## НЕПРОВЕРЕНО

Тези случаи не се тестват, затова този README не прави твърдения за тях отвъд
казаното в изходния код на SDK:

- **`-32022` при наличие на обща версия или при липса на обща версия.** Фиксираните
  насрещни участници поддържат само една съвременна версия, така че не могат да задействат пътя за повторен опит на SDK
  за повторен опит
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` и `-32021` при пробата.** Нито един фиксиран насрещен участник не ги изпраща. Изходният
  код повторно извежда и двете без резервен вариант
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx, пренасочвания и изтичане на времето за изчакване на HTTP.** `http_peer.py` само
  отговаря с 400, 401 и 403.
- **Linux и macOS.** Самопроверката премина само на Windows. CI я изпълнява на
  `ubuntu-24.04`, но изпълнението на тези системи все още не е наблюдавано за този проект.
- **Студените стартирания.** Отговарящите насрещни участници получават 10-секунден
  `DiscoverProbeTimeout`, както [C# картата](../../cards/csharp.md) подсказва.
  Самопроверката не е измервана на натоварен агент за компилация.
- **OAuth и `subscriptions/listen`.** Лабораторията не обхваща нито едното.

Върнете се към [общия преглед на урока](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->