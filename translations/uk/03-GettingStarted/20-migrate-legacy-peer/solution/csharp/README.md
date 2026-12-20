# Перенесіть листопадового вузла за допомогою# SDK

> Цей урок присвячено [специфікації MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Запустіть ті самі незмінні старий і новий вузли MCP, що й у
[рішенні для Python](../python/README.md) з офіційним# SDK для C,
`ModelContextProtocol` версії 2.4.1, і зафіксуйте на рівні мережевого обміну, яка версія працювала. Спершу прочитайте
огляд [уроку](../../README.md) та [картку# C](../../cards/csharp.md)
уроку.

Самоперевірка відповідає на ті самі запитання для C,# на які відповідають тести Python
для Python:

- Чи може клієнт використовувати 2026-07-28 без `initialize` узгодження версії?
- Чи переходить він на 2025-11-25 лише за вашого дозволу?
- Чи завершується непомітне зниження версії явною помилкою?
- Чи розрізняються «не підтримується» та «помилка»?

## Необхідні компоненти

- **..NET SDK 10.0.404.** Проєкт націлений на `net10.0`.
- **Python 3.10 або новішу версію** у вашій `PATH` як `python`. У CI використовується версія 3.13.17. Для вузлів
  потрібна лише стандартна бібліотека Python, тож нічого не треба встановлювати
  через pip. Щоб скористатися іншим інтерпретатором, задайте змінну середовища `PYTHON` ,
  наприклад `$env:PYTHON = "py"`.

Єдина NuGet-пакетна залежність — `ModelContextProtocol` версія 2.4.1. Після цього `dotnet restore`,
самоперевірка не потребує мережі: усі вузли запускаються на вашому комп’ютері, а HTTP-вузол
прослуховує порт `127.0.0.1`.

## Що міститься в цій папці

| Файл | Призначення |
| --- | --- |
| `MigrationLab.csproj` | Консольний застосунок. Попередження вважаються помилками. |
| `Program.cs` | Точка входу. Запускає самоперевірку. `--trace-dir <folder>` також записує трасування у форматі JSON Lines для кожного сценарію. |
| `SelfTest.cs` | Сім перевірок. Для кожної виводить `PASS` або `FAIL` і завершується з кодом 1, якщо будь-яка перевірка не пройшла. |
| `LabPolicy.cs` | Правила лабораторної роботи поверх SDK: `ProveRevision`, захист трасування, `RequireModern` та `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`невелика `outputSchema` перевірка. |
| `Wire.cs` | Засоби запису та запуску вузлів. |

Копії вузлів не зберігаються. Самоперевірка запускає незмінні вузли в
[`../python`](../python/README.md) за допомогою `python`, тож кожна мова спілкується з
тими самими байтами:

| Вузол | Використання |
| --- | --- |
| `auth_error_peer.py` | Сучасний вузол: суворий сервер 2026-07-28. За наявності `WEATHER_TOKEN=let-me-in`, `get_forecast` працює. Без нього виклик завершується помилкою `-32010`. `--guard-discover` також відхиляє пробний запит. |
| `legacy_peer.py` | Незмінний сервер 2025-11-25. `--discover-error` визначає, як він відповідає `server/discover`. |
| `broken_peer.py` | Неробочий вузол, який не відповідає (`--mode silent`) або надсилає не JSON (`--mode garbage`). |
| `http_peer.py` | Незмінний сервер Streamable HTTP 2025-11-25, який відповідає `server/discover` кодом 400, 401 або 403. |

## Запуск

З кореневої папки репозиторію:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Очікуваний вивід. У першому рядку показано повний шлях на вашому комп’ютері, а
часові значення можуть відрізнятися:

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

Запуск триває близько 10 секунд, переважно через запуск процесів Python. Усі очікування
мають обмеження: для вузлів без відповіді тайм-аут пробного запиту становить 0,5 секунди, неробочі вузли завершуються
за 6 секунд, а для кожного сценарію встановлено 30-секундний ліміт.

Щоб зберегти трасування обміну, передайте папку:

```powershell
dotnet run --no-build -- --trace-dir traces
```

Кожен файл містить по одному об’єкту JSON на повідомлення, із `seq`, `dir`
(`client->server` або `server->client`), HTTP-статусом для сценаріїв HTTP,
і JSON-RPC `message`. Трасування C# не додаються до репозиторію, оскільки кожен запуск
перевіряє ті самі факти. Після завершення видаліть папку.

## Як записується обмін

SDK не записує мережевий обмін за вас, тож лабораторна робота фіксує його на рівні нижче клієнта:

- **Для stdio.** `RecordingClientTransport` використовується обгортка навколо `StdioClientTransport`. Вона
  записує кожне `JsonRpcMessage` , яке надсилає клієнт, і кожне повідомлення, яке SDK
  отримує у відповідь.
- **Для HTTP.** `RecordingHandler`використовується `DelegatingHandler` на `HttpClient` , що
  `HttpClientTransport` використовується, записує тіло кожного запиту й тіло та
  статус відповіді.

`ProveRevision` Потім версія визначається лише за цими повідомленнями. Успішний
`initialize` доводить використання застарілої версії. Успішний `server/discover`, після якого надсилаються лише
запити, що містять `io.modelcontextprotocol/protocolVersion` у `_meta`,
доводить використання сучасної версії. Усе інше не є доказом.

Скорочене трасування сучасної версії. Не надсилається `initialize` , а кожен запит
містить версію:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

Трасування переходу на старішу версію для `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## Що доводить кожна перевірка

Правила, наведені **жирним шрифтом,** цитують специфікацію. Позначені як *практика* рядки відображають інженерний підхід
цієї лабораторної роботи, а не вимоги специфікації.

| Перевірка | Що вона доводить | Правило |
| --- | --- | --- |
| 1. Сучасний вузол, без `initialize` | Коли `ProtocolVersion` залишено `null`, клієнт узгоджує 2026-07-28 за допомогою `auth_error_peer.py`. Мережевий обмін містить рівно `server/discover`, `tools/list`, `tools/call`. Кожен запит містить версію в `_meta`. `structuredContent` відповідає `outputSchema`, а `RequireModern` успішно виконується. | Клієнт, що підтримує обидві версії **МАЄ** надсилати пробний запит із `server/discover` перед будь-яким іншим запитом ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. Перехід на старішу версію для старого вузла | `-32601`, `-32602`, і `-32000` у відповіді на пробний запит призводять до того, що `initialize`. `NegotiatedProtocolVersion` і далі працює, `2025-11-25`, `get_forecast` повідомляє про стару версію, а `ProveRevision` викидає `RequireModern` . Порожній результат `SilentDowngradeException`виявлення призводить до помилки `{}` і не надсилає `JsonException` запитів. `initialize`. | Перехід на старішу версію **НЕ МАЄ** залежати від одного конкретного коду помилки ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 3. Зафіксований клієнт відхиляє перехід на старішу версію | Коли `ProtocolVersion = "2026-07-28"`використовується, клієнт викидає помилку `McpException` («не підтримує запитану версію протоколу '2026-07-28'») після пробного запиту й до `initialize`. В обміні є лише `server/discover`, тож це не є доказом. | Клієнт, що підтримує лише сучасну версію, **МАЄ** спершу надсилати пробний запит, щоб передбачувано завершитися помилкою та «надати користувачеві корисне повідомлення про помилку» ([версій](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| 4. Час очікування для вузлів без відповіді та неробочих вузлів обмежений | Вузол, що ігнорує пробний запит, отримує `notifications/cancelled` після 0,5-секундного `DiscoverProbeTimeout`, потім `initialize`, а завершує роботу на 2025-11-25. За фіксованої версії той самий вузол завершується помилкою `McpException`. Неробочий вузол — без відповіді або з невалідними даними — завершується помилкою `TimeoutException` за 6 секунд, і його трасування не є доказом. | Старі сервери відповідають «помилками, визначеними реалізацією, (зазвичай `-32601` або `-32602`) або не відповідають узагалі» ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). Обмеження в 6 секунд — це *практичний підхід*. |
| 5. Автентифікація не визначає версію | Через HTTP відповіді 401 і 403 на пробний запит призводять до помилки `HttpRequestException`, і надсилається лише `server/discover` . Порожня відповідь 400 спричиняє перехід на 2025-11-25, а клієнт із фіксованою версією відхиляє її. Через stdio SDK відповідає на пробний `-32010` запит надсиланням `initialize`. `LabPolicy.ConnectAsync` блокує це `initialize` до надсилання в мережу, але все одно дозволяє `-32601` вузлу перейти на старішу версію. | Клієнт, що підтримує обидві версії, **МОЖЕ** спершу спробувати сучасний запит, а у разі `400 Bad Request` цього **МАЄ** перевірити тіло відповіді ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). Відповіді 401 і 403 означають [проблему з авторизацією](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), а не з версією. Відмова від переходу на старішу версію після `-32010` — це *практичний підхід*: і свідоме відхилення лабораторної роботи від буквального тексту специфікації. |
| 6. «Не підтримується» — не те саме, що «помилка» | Для старого вузла `resources` не підтримується, оскільки `ServerCapabilities.Resources` це `null`, і жоден запит `resources/list` не надсилається. `get_alerts` не підтримується, оскільки `tools/list` не містить його, і жоден запит `tools/call` не надсилається. Виклик `get_forecast` без токена завершується помилкою `-32010`, а клієнт залишається на 2026-07-28 і не надсилає `initialize`. | *Практичний підхід.* «Не підтримується» означає, що слід обрати інший шлях. «Помилка» означає, що потрібно з’ясувати причину. |
| 7. Негативний сценарій для схеми результату | За наявності `--bad-output`обидва вузли повертають `"temperature_c": "warm"` і жоден `conditions`. `CallToolAsync` повертає цей результат без помилки в обох версіях. `TryToolAsync` перевіряє його на відповідність `outputSchema` і повідомляє про `failed`. | Сервери **МАЮТЬ** повертати структуровані результати, що відповідають схемі результату, а клієнти **МАЮТЬ** перевіряти їх ([інструментів](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Кожна перевірка завершується помилкою з правильної причини. Коли перевірку дозволів у
`RefusePermissionDowngrade` і перевірку схеми вимкнули, перевірки 5 і 7
завершилися помилкою, а запуск повернув код 1:

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## Поведінка SDK 2.4.1

Ця поведінка випливає з наведених вище запусків і з
[`McpClientImpl.cs` у версії v2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
Самоперевірка перевіряє кожен випадок, тож зміна SDK, що змінить цю поведінку, призведе до помилки під час
запуску.

- **Будь-яка помилка JSON-RPC під час пробного запиту спричиняє перехід на старішу версію,** за винятком `-32020`, `-32021`,
  і `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  Це також стосується `-32010`. SDK не вважає помилку дозволів особливою,
  тому лабораторна робота додає обгортку навколо `ConnectAsync`.
- **Відповіді HTTP 400 і 404 спричиняють перехід на старішу версію. Інші статуси — ні**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  Відповідь 401 або 403 спричиняє помилку `HttpRequestException`, тому через HTTP SDK
  і так відмовляється сприймати помилку дозволів як ознаку версії.
- **Час очікування пробного запиту спричиняє перехід на старішу версію**
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  Клієнт також надсилає `notifications/cancelled` для пробного запиту.
- **Клієнт із фіксованою версією все одно надсилає пробний запит,,** а потім викидає помилку `McpException` до
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  У повідомленні зазначено, що сервер «схоже, вимагає рукостискання initialize»,
  навіть якщо пробний запит було відхилено з помилкою `-32010`. Перегляньте трасування, щоб знайти
  справжню причину.
- **Порожній результат виявлення не є сигналом для переходу на старішу версію.** `{}` викидає помилку
  `JsonException` через відсутність обов’язкових `DiscoverResult` членів. У таблиці stdio
  уроку результат, що не є `DiscoverResult`», вважається
  застарілою версією, і лабораторна робота для Python переходить на неї. Клієнт C# натомість завершується з явною помилкою.
- **Клієнт не перевіряє `structuredContent`.** `CallToolAsync`
  повертає вміст, що порушує `outputSchema` без помилки. Перевірте його
  самостійно, як `TryToolAsync` це робить.
- **Зчитувач stdio відкидає рядки, які не є JSON**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  Вузол, який надсилає сміття, виглядає так само, як мовчазний, а записувач
  не бачить цих рядків, оскільки працює над рівнем аналізатора.

`SchemaCheck` у `LabPolicy.cs` охоплює лише ключові слова, які використовують схеми лабораторного середовища:
`type`, `enum`, `required`, `properties`, `items`, і `false` схему. У
виробничому середовищі використовуйте повноцінний валідатор JSON Schema 2020-12.

## НЕПЕРЕВІРЕНЕ

Ці випадки не перевіряються, тому цей README не стверджує про них нічого, крім
того, що зазначено у вихідному коді SDK:

- **`-32022` зі спільною версією або без спільної версії.** Зафіксовані
  вузли підтримують лише одну сучасну версію, тому не можуть запустити
  шлях повторної спроби
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` та `-32021` під час перевірки.** Жоден зафіксований вузол їх не надсилає. Вихідний
  код повторно генерує обидва винятки без резервного варіанта
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx, перенаправлення та тайм-аути HTTP.** `http_peer.py` лише
  відповідає кодами 400, 401 і 403.
- **Linux і macOS.** Самоперевірка пройшла лише у Windows. CI запускає її на
  `ubuntu-24.04`, чого для цього проєкту ще не спостерігали.
- **Холодні запуски.** Вузлам, що відповідають, надається 10-секундний
  `DiscoverProbeTimeout`, як і [C# картка](../../cards/csharp.md) рекомендує.
  Самоперевірку ще не вимірювали на завантаженому агенті збірки.
- **OAuth і `subscriptions/listen`.** Лабораторне середовище не охоплює жоден із цих випадків.

Повернутися до [огляду уроку](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->