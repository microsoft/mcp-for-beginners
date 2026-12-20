# Вправа зі старим вузлом на Java

> Це заняття присвячене [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Це версія Java вправи заняття зі старим вузлом і/новим вузлом. Ви
під’єднуєте офіційний
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
до тих самих незмінних вузлів, які використовує [рішення на Python](../python/README.md) ,
а потім доводите за мережевим обміном, яка версія протоколу використовувалася. Тут розглянуто лише основні функції
Для Java немає вправ з розширеннями.

У Java SDK 2.2.0 немає автоматичного переходу на запасний варіант. Його сучасний клієнт
(`io.modelcontextprotocol.modern.client`) працює лише з версією 2026-07-28 і ніколи не
надсилає `initialize`. Його клієнт для застарілих версій (`io.modelcontextprotocol.client`)
працює з версіями 2025 року й завжди починає з `initialize`. Жоден із них не
перемикається на інший. Тож у цьому рішенні перехід на стару версію є явним
вибором, який потрібно ввімкнути, а тести показують, що клієнт, якому потрібна версія 2026-07-28,
голосно повідомляє про помилку зі старим вузлом, а не непомітно працює з версією 2025-11-25.

Спочатку прочитайте [заняття](../../README.md) та
[картку міграції Java](../../cards/java.md) . У них пояснено правила, які перевіряє цей
набір тестів.

## Необхідні умови

- Temurin JDK 25 (перевірено з версією 25.0.5.1+2) і Maven 3.9.x (перевірено з версією
  3.9.11).
- Python 3.10 або новішої версії у вашому середовищі `PATH` як `python`. Для вузлів потрібна лише стандартна бібліотека
  Python, тож нічого додатково встановлювати для них не потрібно. Якщо ваш
  інтерпретатор має іншу назву, задайте змінну `PYTHON` середовища, наприклад
  так `$env:PYTHON = "python3"`.

У проєкті зафіксовано версію `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20 для журналів і JUnit 6.1.3.

## Запуск тестів

У цій папці виконайте:

```powershell
mvn -B -ntp verify
```

Очікуйте `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` і
`BUILD SUCCESS` приблизно за 20 секунд. Кожен тест запускає власний процес вузла
і зупиняє його після завершення тесту. Щоб запустити один клас, додайте
`-Dtest=SilentDowngradeTest`.

Під час запуску також навмисно виводяться деякі рядки журналу SDK. Це очікувано:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: застарілий вузол відповів на пробний запит значенням `{}`.
- `Ignoring a malformed message from the server` і
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  несправний вузол, як його бачать спочатку сучасний, а потім застарілий транспорт.
- `Tool call result validation failed`: клієнт для застарілих версій відхилив
  `--bad-output`.
- `MCP server process failed with code 1`: у Windows для цього коду завершення
  коли клієнт для застарілих версій зупиняє вузол.

## Як працює набір тестів

У наборі немає MCP-сервера. Тести запускають вузли Python
з `../python` за допомогою `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| Вузол | Опис |
| --- | --- |
| `auth_error_peer.py` | Строгий stdio-сервер версії 2026-07-28. `get_forecast` потребує `WEATHER_TOKEN=let-me-in`, інакше повертає `-32010`. Він відповідає `initialize` значенням `-32022`. Якщо передати токен, це сучасний вузол. |
| `legacy_peer.py` | Незмінний stdio-сервер версії 2025-11-25. `--discover-error` визначає спосіб відповіді `server/discover`: `-32601`, `-32602`, `-32000`, `{}`, або не відповідає. |
| `broken_peer.py` | Несправний вузол, який мовчить або надсилає некоректні дані. |
| `http_peer.py` | Незмінний Streamable HTTP-сервер версії 2025-11-25, який відповідає `server/discover` кодом 400, 401 або 403. |
<!-- markdownlint-enable MD013 -->

Класи у `src/main/java/com/microsoft/mcp/sample/migration` виконують основну роботу
лабораторної роботи:

- `Negotiator` визначає політику з’єднання. Він надсилає пробний запит `server/discover`
  через сучасний клієнт і визначає епоху з відповіді. Він переходить
  до клієнта для застарілих версій лише тоді, коли `Options.allowLegacy()` має значення true.
  `Options.strict()` ніколи не переходить на запасний варіант.
- `RecordingTransport` і `RecordingLegacyTransport` обгортають власні транспорти SDK та
  записують кожне повідомлення JSON-RPC в один `WireTrace`.
- `RevisionProof.prove()` визначає за самим лише журналом, яка версія використовувалася.
  `requireModern()` викидає виняток `SilentDowngrade` якщо в журналі немає
  успішного `server/discover` і кожен наступний запит не містив `2026-07-28`
  у `_meta`. Використовуйте це як перевірку в CI.
- `Exercise.tryTool()` і `tryResources()` повертають `Outcome`:
  `unsupported` якщо вузол не оголошує можливість або не містить інструменту у списку
  (нічого не надсилається), `failed` якщо запит було надіслано, але він завершився помилкою, або `ok`.
- `NegotiationException` має по одному підкласу для кожного результату політики:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`, і `SilentDowngrade`. Тести перевіряють тип, а не лише
  те, що сталася помилка.

### Як записується мережевий обмін

Обидва клієнти SDK приймають транспорт, який ви створюєте та передаєте їм. Сучасний клієнт
`McpClientTransport` має один метод, `exchange()`, тож `RecordingTransport`
записує кожен запит перед передаванням його справжньому транспорту, а
записує кожне повідомлення у відповідь. `RecordingLegacyTransport` робить
те саме для застарілого клієнта `sendMessage()` та `connect()` методів.

Кожне повідомлення, надіслане клієнтом, проходить через обгортку, тому перелік надісланих
методів є повним. Коли тест перевіряє, що клієнт надіслав саме
`server/discover`, `tools/list`, а також `tools/call`, це доводить, що жоден
`initialize` не було надіслано. Вузлу не потрібно взаємодіяти належним чином.

## Що доводить кожен тест

Назви тестів наведено як `Class.method`. Кожен клас відповідає класу Python
у [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) назва якого закінчується на
`Tests` замість `Test`. Наприклад, `StdioCompatibilityTest` відповідає
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| Тест | Що він доводить | Правило |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | Для сучасного вузла строгий клієнт узгоджує версію `2026-07-28`. Клієнт надсилає лише `server/discover`, `tools/list`, `tools/call`, тож жоден `initialize`. `structuredContent` відповідає `outputSchema`, і `requireModern()` проходить. | Клієнт, сумісний з обома епохами, "**МАЄ** надіслати пробний запит із `server/discover` перед будь-яким іншим запитом" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | Клієнт `-32022` який містить у списку `2026-07-28` змушує SDK повторити запит `server/discover` один раз. Результат — сучасна версія без переходу на запасний варіант, навіть якщо дозволено застарілу версію. Використовується транспорт-заглушка. | "Клієнт **МАЄ** вибрати зі списку `supported` взаємно підтримувану версію та повторити запит" ([керування версіями](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | Клієнт `-32022` який містить у списку лише `2099-01-01` викидає виняток `NoMutualVersion`, навіть якщо дозволено застарілу версію. Використовується заглушка. | Керування версіями: "або повідомити користувачу про помилку, якщо немає сумісної версії"; stdio: "Не **переходьте** на `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` і `-32021` викидайте виняток `ModernPeer`. Використовується заглушка. | "розпізнана сучасна помилка JSON-RPC ... свідчить про сучасний сервер" ([керування версіями](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`, і `{}` усі переходять на `initialize` коли `2025-11-25` дозволено застарілу версію. Журнал `server/discover`, `initialize`, `notifications/initialized`, `tools/list`, а `requireModern()` відхиляє її як `legacy`. | "Перехід на запасний варіант **НЕ ПОВИНЕН** залежати від одного конкретного коду помилки" (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | Якщо протягом 1 секунди пробного запиту немає відповіді, за дозволеного переходу використовується застаріла версія. Строгий клієнт натомість викидає виняток `DowngradeRefused` ("немає відповіді на виявлення сервера/протягом 1 с") . | "не відповідає протягом розумного часу очікування: сервер застарілий" (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | Для мовчазного вузла або вузла, що надсилає некоректні дані, викидається виняток `PeerUnavailable` протягом 7 секунд, навіть після переходу на запасний варіант. Журнал залишається `unproven`. | Практика: обмежуйте час кожного очікування |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | Строгий клієнт для `legacy_peer` (`-32601` і `-32000`) викидає виняток `DowngradeRefused` з повідомленням "виявлення сервера/завершилося помилкою -32601 (Метод не знайдено). Вузол може бути сервером версії 2025-11-25, але цьому клієнту потрібна версія 2026-07-28, і він не переходить на запасний варіант для ініціалізації." Було надіслано лише `server/discover` . | Сучасний клієнт зі застарілим сервером: "У stdio-клієнтах **МАЮТЬ** спочатку надсилати `server/discover` , щоб помилка була детермінованою; потім клієнт показує користувачу зрозуміле повідомлення про помилку" ([керування версіями](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | Звичайний сучасний клієнт без пробного запиту надсилає `tools/call` до `legacy_peer`. Вузол обробляє його за правилами 2025 року, і SDK повертає прогноз без помилки. Лише `requireModern()` помічає: "журнал показує, що версію не підтверджено: на запити отримано відповіді, але рукостискання або виявлення не завершилося успішно". | "пробне надсилання все ще **РЕКОМЕНДУЄТЬСЯ**: деякі застарілі сервери ... обробляли б метод, неоднозначний щодо епохи, (наприклад `tools/call`) за семантикою застарілої версії" (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | Клієнт SDK для застарілих версій надсилає `initialize` і `notifications/initialized` та отримує `2025-11-25`. Версію 2025 можна отримати, лише вибравши цей пакет. `requireModern()` все одно відхиляє журнал як `legacy`. | Практика: зробіть перехід на стару версію явним вибором |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | Журнал, у якому обидва `server/discover` і `initialize` завершилися успішно, доводить `conflict`, а `requireModern()` відхиляє його. | Практика: перевірка журналу лабораторної роботи |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` під час пробного запиту (`--guard-discover`) викидає виняток `PermissionDenied`, навіть якщо дозволено застарілу версію. | Навмисне відхилення лабораторної роботи від буквального формулювання специфікації; див. [Визначення умов переходу на запасний варіант](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | Без токена епоха залишається сучасною, а `get_forecast` має статус `failed` з повідомленням "Помилка JSON-RPC -32010: Доступ заборонено: задайте WEATHER_TOKEN". `requireModern()` усе одно проходить. | Практика: виправляйте облікові дані, а не переходьте на стару версію |
| `PermissionTest.http401And403NeverTriggerDowngrade` | Пробний запит із HTTP 401 або 403 спричиняє виняток `PermissionDenied`, і було надіслано лише `server/discover` . SDK `McpHttpStatusException` зберігає `WWW-Authenticate` виклик автентифікації (`resource_metadata=` або `insufficient_scope`). | Практика: відповіді 401 і 403 означають проблему з [авторизацією](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), а не з версією |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | Порожня відповідь 400 змушує суворого клієнта викинути виняток `DowngradeRefused`. Якщо дозволено legacy, за тією самою URL-адресою legacy HTTP-клієнт переходить на резервний варіант, а `get_forecast` працює взагалі без облікових даних. Саме тому резервний перехід вимкнено за замовчуванням. | «У `400 Bad Request`, клієнт **МАЄ** перевірити тіло відповіді перед переходом на резервний варіант»; «Якщо тіло порожнє або не є розпізнаною сучасною помилкою JSON-RPC, перейти на резервний варіант до `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | Коректний `structuredContent` є `ok` в обох епохах. | «Сервери **ЗОБОВ’ЯЗАНІ** надавати структуровані результати, що відповідають цій схемі» ([інструментів](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | Для `--bad-output`, сучасний клієнт повертає некоректний вміст без перевірки, тому `Exercise` перевіряє його й повідомляє про `failed` («Некоректний структурований вміст: ...»). Legacy-клієнт відхиляє його сам («Помилка перевірки результату виклику інструмента»). Некоректний вміст є у переданих даних, отже інструмент справді виконався. | «Клієнти **МАЮТЬ** перевіряти структуровані результати на відповідність цій схемі» (інструментів) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | В обох епохах, `resources` і `get_alerts` інструмент `unsupported`Після підключення надсилається лише запит `tools/list`; не надсилається ні `resources/list` ні `tools/call` . | На практиці: непідтримувані можливості й помилки потребують різних виправлень; див. [Непідтримуване — не означає помилкове](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | Захист трас Java узгоджується з Python на транскриптах у `../python/traces`: `before` є `legacy` на `2025-11-25`, `after` проходить `requireModern()` без `initialize`, а `fallback` є `legacy` після `-32601` відповіді проби. | На практиці: перевірте кожну мову на одному транскрипті |
<!-- markdownlint-enable MD013 -->

## Спостережувана поведінка SDK

Ці результати отримано під час тестових запусків 2026-12-05 з Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11 і Python 3.13.14 у Windows.

- **Автоматичного переходу на резервний варіант немає.** Сучасний клієнт ніколи не надсилає `initialize`, і
  не можна змінити його список версій: метод `protocolVersions()` побудовника
  має рівень доступу package-private (`McpClient.java` L165), а за замовчуванням список має значення
  `[2026-07-28]` (L91). Legacy-клієнт завжди надсилає `initialize`. Щоб
  підтримувати обидві епохи, код вибирає клієнт, як `Negotiator` і робить.
- **Автоматичної проби немає.** Сучасний клієнт викликає `server/discover` лише коли
  ви викликаєте `discover()`. Без цього виклик старого вузла може завершитися
  непомітно, як `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` показує.
- **Відсутній `resultType` вважається `complete`.** У відповіді 2025 року немає
  `resultType`, і сучасний клієнт приймає її. У
  [README уроку 18 для Java](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  описано ту саму прогалину.
- **Відповідь із `{}` декодується як `DiscoverResult`.** SDK підставляє значення за замовчуванням
  і записує попередження в журнал. `Negotiator` перевіряє необроблену відповідь на наявність
  `supportedVersions`, тому `{}` вважається legacy.
- **Сучасний клієнт не перевіряє `outputSchema`.** `Exercise` перевіряє
  `structuredContent` за допомогою власного `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **Legacy-клієнт перевіряє `outputSchema`** коли ви вмикаєте
  `enableCallToolSchemaCaching(true)`. Потім він викидає виняток
  `IllegalArgumentException` («Помилка перевірки результату виклику інструмента»). Якщо
  кешування ввімкнено, він також надсилає `tools/list` всередині `initialize()`, саме тому
  трасування резервного переходу завершується `tools/list`.
- **`-32022` повторюється один раз** з першою версією клієнта, яка
  список `supported` помилки містить. Інакше клієнт викидає виняток
  `McpException`. `-32021` надходить як `McpMissingClientCapabilityException`,
  підклас `McpException`.
- **Помилки HTTP зберігають свої подробиці.** `McpHttpStatusException` має
  `statusCode()`, `headers()`, і `body()`, тож можна прочитати
  `WWW-Authenticate` виклик автентифікації й розпочати процес автентифікації.
- **Сучасний транспорт stdio відкидає рядки, які не є JSON-RPC**, тому
  некоректний вузол виглядає як вузол без відповіді: проба завершується
  `McpTimeoutException`.
- **Резервний перехід stdio перезапускає вузол.** Два клієнти не мають спільного
  транспорту, тому legacy-клієнт запускає новий процес. Через HTTP він
  повторно використовує URL-адресу.

## Очікувана непідтримувана функціональність

Це можливості, яких немає в Java SDK 2.2.0. Тести вважають їх
очікуваними, а не помилками:

- **Автоматичний режим для обох епох.** Python- `mode="auto"` та TypeScript-
  `versionNegotiation: { mode: 'auto' }` не мають відповідника в Java; доказ
  наведено в [Спостережувана поведінка SDK](#observed-sdk-behavior). Отже,
  у Python `test_sdk_auto_mode_downgrades_on_a_bare_401` не має аналога в Java
  : немає автоматичного режиму для переходу на старішу версію.
- **Вибір версії протоколу в сучасному клієнті.**
- **Перевірка схеми вихідних даних у сучасному клієнті.** `Exercise` це робить.
- **Відхилення відсутнього `resultType`.** Декодований результат не показує
  чи було поле відсутнє, тому захист трасування є єдиною перевіркою.
- **Розширення, зокрема Tasks.** Дивіться
  [картку](../../cards/java.md#tier-and-extensions).

## Офіційний SDK, а не LangChain4j

Цей набір використовує `io.modelcontextprotocol.sdk:mcp`, офіційний Java SDK для
перелік [SDK](https://modelcontextprotocol.io/docs/sdk). LangChain4j не є
офіційним MCP SDK, а приклад LangChain4j не засвідчує відповідність станом на 2026-07-28
Spring AI 2.1.0 побудовано на офіційному SDK, але він залишається на
застарілому протоколі, якщо не встановити `protocol: MODERN`; дивіться
[картку](../../cards/java.md#choose-the-library).

## НЕ ПЕРЕВІРЕНО

- **Приклад CI.** Папку зареєстровано в `.github/samples.json`, і
  `python .github/scripts/samples_ci.py --run` локально пройшло (19 тестів).
  Ще не запускалося в GitHub Actions. Для завдання Maven потрібен Python на
  виконавці, щоб запускати вузли.
- **macOS і Linux.** Запускали лише у Windows. Вузли та тайм-аути не
  залежать від ОС, але рядки журналу можуть відрізнятися.
- **Spring AI `protocol: MODERN`.** Набір тестів використовує SDK безпосередньо.
- **`-32022`, `-32020`, і `-32021` від реального вузла.** Жоден зафіксований вузол не надсилає
  їх, тому в цих тестах використовується транспорт-заглушка.
- **HTTP 5xx, 405, 3xx і тайм-аути HTTP.** `Negotiator` трактує їх як
  збій (`PeerUnavailable`), але жоден зафіксований вузол їх не надсилає, тому жоден тест
  їх не охоплює.
- **Некоректний рядок у трасуванні.** Сучасний транспорт stdio відкидає його
  до того, як `RecordingTransport` побачить його, тому трасування не може його показати.
- **`modern_peer.py`.** Для цього потрібен Python SDK. У цьому наборі використовується
  стандартна бібліотека `auth_error_peer.py` з токеном як сучасним вузлом, тому
  не потрібно нічого встановлювати для Python.
- **Інші перевірки Python.** `RegistrationTests` перевіряє реєстрацію
  `x-mcp-header` сервера Python, а
  `test_fresh_captures_match_the_committed_traces` повторно записує транскрипти
  за допомогою Python SDK. Цей набір призначений лише для клієнта й не містить ні того, ні іншого.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->