# Упражнение със стар peer на Java

> Този урок е насочен към [спецификацията на MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Това е Java версията на упражнението на урока със стар peer//съвременен peer. Вие
свързвате официалния
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
към същите фиксирани peers, които [решението на Python](../python/README.md) използва,
след което доказвате от обмена по мрежата коя версия на протокола е била използвана. Разглеждат се само основните функции
В Java няма упражнения за разширения.

Java SDK 2.2.0 няма автоматичен резервен вариант. Неговият съвременен клиент
(`io.modelcontextprotocol.modern.client`) използва само 2026-07-28 и никога не
изпраща `initialize`. Неговият остарял клиент (`io.modelcontextprotocol.client`)
поддържа версиите от 2025 г. и винаги започва с `initialize`. Нито един от тях
не превключва към другия. Затова това решение прави понижаването на версията изричен,
незадължителен избор, а тестовете показват, че клиент, който изисква 2026-07-28,
се проваля ясно при стар peer, вместо тихомълком да работи с 2025-11-25.

Първо прочетете [урока](../../README.md) и
[картичката за миграция към Java](../../cards/java.md) . В тях са обяснени правилата, които този
набор от тестове проверява.

## Предварителни изисквания

- Temurin JDK 25 (проверено с 25.0.5.1+2) и Maven 3.9.x (проверено с
  3.9.11).
- Python 3.10 или по-нова версия във вашата система `PATH` като `python`. Peers използват само
  стандартната библиотека на Python, така че не е необходимо да инсталирате нищо за тях. Ако вашият
  интерпретатор има друго име, задайте променливата на средата `PYTHON` , например
  например `$env:PYTHON = "python3"`.

Проектът фиксира версията `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20 за логовете и JUnit 6.1.3.

## Стартиране на тестовете

От тази папка:

```powershell
mvn -B -ntp verify
```

Очаквайте `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` и
`BUILD SUCCESS` за около 20 секунди. Всеки тест стартира собствен peer процес
и го спира при приключване на теста. За да стартирате един клас, добавете
`-Dtest=SilentDowngradeTest`.

При изпълнението се извеждат и няколко реда от логовете на SDK нарочно. Това е очаквано:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: остарял peer отговори на проверката с `{}`.
- `Ignoring a malformed message from the server` и
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  неизправният peer, първо както е видян от съвременния, а след това от остарелия транспорт.
- `Tool call result validation failed`: остарелият клиент отхвърля
  `--bad-output`.
- `MCP server process failed with code 1`: Windows съобщава този код за изход
  когато остарелият клиент спира peer.

## Как работи наборът от тестове

Наборът от тестове не включва MCP сървър. Тестовете стартират Python peers
от `../python` с `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| Peer | Описание |
| --- | --- |
| `auth_error_peer.py` | Строг stdio сървър за 2026-07-28. `get_forecast` изисква `WEATHER_TOKEN=let-me-in`, иначе връща `-32010`. Отговаря `initialize` с `-32022`. С токена той е съвременният peer. |
| `legacy_peer.py` | Фиксиран stdio сървър за 2025-11-25. `--discover-error` избира начина на отговор `server/discover`: `-32601`, `-32602`, `-32000`, `{}`, или не отговаря. |
| `broken_peer.py` | Неактивен peer, който мълчи или изпраща безсмислени данни. |
| `http_peer.py` | Фиксиран Streamable HTTP сървър за 2025-11-25, който отговаря `server/discover` с код 400, 401 или 403. |
<!-- markdownlint-enable MD013 -->

Класовете в `src/main/java/com/microsoft/mcp/sample/migration` извършват работата в
лабораторията:

- `Negotiator` е политиката за връзка. Той проверява връзката със `server/discover`
  чрез съвременния клиент и определя епохата според отговора. Той преминава
  към остарелия клиент само когато `Options.allowLegacy()` е true.
  `Options.strict()` никога не преминава към резервен вариант.
- `RecordingTransport` и `RecordingLegacyTransport` обвиват собствените
  транспорти на SDK и записват всяко JSON-RPC съобщение в един `WireTrace`.
- `RevisionProof.prove()` определя само по следата коя версия е била използвана.
  `requireModern()` хвърля `SilentDowngrade` освен ако следата не показва успешно
  успешно `server/discover` и всяка следваща заявка не съдържа `2026-07-28`
  в `_meta`. Използвайте го като проверка в CI.
- `Exercise.tryTool()` и `tryResources()` връщат `Outcome`:
  `unsupported` когато peer не обявява дадена възможност или не изброява инструмент
  (не се изпраща нищо), `failed` когато е изпратена заявка и тя е неуспешна, или `ok`.
- `NegotiationException` има по един подклас за всеки възможен резултат от политиката:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`, и `SilentDowngrade`. Тестовете проверяват типа, а не само
  дали нещо се е провалило.

### Как се записва обменът по мрежата

И двата клиента на SDK приемат транспорт, който създавате и им предавате. Съвременният
`McpClientTransport` има един метод, `exchange()`, така че `RecordingTransport`
записва всяка заявка, преди да я предаде на реалния транспорт, и
записва всяко получено съобщение. `RecordingLegacyTransport` прави
същото за остарелия `sendMessage()` и `connect()` методите.

Всяко изпратено от клиента съобщение преминава през обвивката, така че списъкът с изпратените
методи е пълен. Когато тестът потвърди, че клиентът е изпратил точно
`server/discover`, `tools/list`, и `tools/call`, това доказва, че не е изпратен
`initialize` . Peer не е нужно да съдейства.

## Какво доказва всеки тест

Имената на тестовете са показани като `Class.method`. Всеки клас отразява съответния Python клас
в [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) чието име завършва на
`Tests` вместо на `Test`. Например `StdioCompatibilityTest` отразява
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| Тест | Какво доказва | Правило |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | Срещу съвременния peer строг клиент договаря `2026-07-28`. Клиентът изпраща точно `server/discover`, `tools/list`, `tools/call`, следователно няма `initialize`. `structuredContent` съвпада с `outputSchema`, а `requireModern()` преминава успешно. | Клиент, поддържащ и двете епохи, "**ТРЯБВА** да изпрати сонда със `server/discover` преди да изпрати каквато и да е друга заявка" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | Заявка `-32022` която изброява `2026-07-28` кара SDK да опита отново `server/discover` веднъж. Резултатът е съвременен, без преминаване към резервен вариант, дори когато е разрешен остарял режим. Използва се транспорт-заглушка. | "Клиентът **ТРЯБВА** да избере взаимно поддържана версия от `supported` списъка и да опита заявката отново" ([управление на версиите](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | Заявка `-32022` която изброява само `2099-01-01` хвърля `NoMutualVersion`, дори когато е разрешен остарял режим. Използва се заглушка. | Управление на версиите: "или да покаже грешка на потребителя, ако няма съвместима версия"; stdio: "Не **трябва** да преминава към `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` и `-32021` да хвърли `ModernPeer`. Използва се заглушка. | "разпозната съвременна JSON-RPC грешка ... идентифицира съвременен сървър" ([управление на версиите](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`, и `{}` всички преминават към `initialize` при `2025-11-25` когато е разрешен остарял режим. Следата е `server/discover`, `initialize`, `notifications/initialized`, `tools/list`, а `requireModern()` го отхвърля като `legacy`. | "Преминаването към резервен вариант **НЕ ТРЯБВА** да зависи от един конкретен код за грешка" (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | Липсата на отговор в рамките на изчакването от 1 секунда за проверката води до преминаване към резервен вариант, ако то е разрешено. Строгият клиент хвърля `DowngradeRefused` ("няма отговор на откриването на сървъра в рамките на 1 секунда"/"няма отговор на откриването на сървъра в рамките на 1 секунда") вместо това. | "не отговаря в рамките на разумен период: сървърът е остарял" (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | Peer, който мълчи или изпраща безсмислени данни, предизвиква `PeerUnavailable` в рамките на 7 секунди, дори след преминаване към резервен вариант. Следата остава `unproven`. | Добра практика: ограничете времето за всяко изчакване |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | Строг клиент срещу `legacy_peer` (`-32601` и `-32000`) хвърля `DowngradeRefused` със съобщението "откриването на сървъра/се провали с -32601 (Методът не е намерен). Peer може да е сървър за 2025-11-25, но този клиент изисква 2026-07-28 и няма да премине към резервен вариант за инициализация." Изпратено е само `server/discover` . | Съвременен клиент срещу остарял сървър: "При stdio клиентите **ТРЯБВА** да изпратят `server/discover` първо, за да се провалят по детерминистичен начин; след това клиентът показва на потребителя полезна грешка" ([управление на версиите](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | Обикновен съвременен клиент без сонда изпраща `tools/call` към `legacy_peer`. Peer го обработва според правилата от 2025 г., а SDK връща прогнозата без грешка. Само `requireModern()` отбелязва: "следата показва непотвърден резултат: на заявките е отговорено, но не е осъществено ръкостискане или успешно откриване". | "проверката все още е **ПРЕПОРЪЧИТЕЛНА**: някои остарели сървъри ... биха обработили метод, чиято епоха е неясна, (като `tools/call`) според семантиката на остарялата версия" (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | Остарелият клиент на SDK изпраща `initialize` и `notifications/initialized` и получава `2025-11-25`. Само изборът на този пакет ви дава версията от 2025 г. `requireModern()` все пак отхвърля следата като `legacy`. | Добра практика: направете понижаването на версията видим избор |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | Следа, в която и `server/discover` и `initialize` са успешни, доказва `conflict`, а `requireModern()` я отхвърля. | Добра практика: проверката на следата в лабораторията |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` при сондата (`--guard-discover`) хвърля `PermissionDenied`, дори когато е разрешен остарял режим. | Умишлено отклонение на лабораторията от буквалното изискване на спецификацията; вижте [Решете кога да преминете към резервен вариант](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | Без токена епохата остава съвременна, а `get_forecast` е `failed` с "JSON-RPC грешка -32010: Достъпът е отказан: задайте WEATHER_TOKEN". `requireModern()` все пак преминава успешно. | Добра практика: поправете идентификационните данни, не понижавайте версията |
| `PermissionTest.http401And403NeverTriggerDowngrade` | HTTP 401 и 403 при проверката предизвикват `PermissionDenied`, и е изпратен само `server/discover` . На SDK `McpHttpStatusException` остава `WWW-Authenticate` предизвикателството (`resource_metadata=` или `insufficient_scope`). | Добра практика: 401 и 403 са резултат от [упълномощаването](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), а не от управлението на версиите |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | Празен отговор 400 кара строг клиент да хвърли изключение `DowngradeRefused`. Когато е разрешен legacy режимът, legacy HTTP клиентът преминава към резервния вариант на същия URL адрес, а `get_forecast` работи без никакви идентификационни данни. Затова резервният вариант е незадължителен. | „При `400 Bad Request`, клиентът **ТРЯБВА** да провери тялото на отговора, преди да премине към резервния вариант“; „Ако тялото е празно или не съдържа разпозната модерна грешка JSON-RPC, преминете към резервния вариант за `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | Валидният `structuredContent` е `ok` валиден и в двете епохи. | „Сървърите **ТРЯБВА** да предоставят структурирани резултати, съответстващи на тази схема“ ([инструментите](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | При `--bad-output`, модерният клиент връща невалидното съдържание без проверка, затова `Exercise` го валидира и съобщава за `failed` („Невалидно структурирано съдържание: ...“). Legacy клиентът го отхвърля сам („Проверката на резултата от извикването на инструмента е неуспешна“). Невалидното съдържание е пренесено по мрежата, така че инструментът действително се изпълни. | „Клиентите **ТРЯБВА** да валидират структурираните резултати спрямо тази схема“ (инструментите) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | И в двете епохи, `resources` и `get_alerts` инструментът са `unsupported`. След свързването се изпраща само заявката `tools/list`; не се изпраща нито `resources/list` нито `tools/call` . Практически извод: неподдържаното и неуспешното изискват различни решения; вижте | Неподдържаното не е неуспешно [Проследяването в Java съвпада с това в Python за транскриптите в](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | е `../python/traces`: `before` при `legacy` преминава `2025-11-25`, `after` без `requireModern()` , а `initialize`е `fallback` след отговор на `legacy` сондираща заявка. `-32601` Практически извод: проверявайте всеки език спрямо един и същ транскрипт | Наблюдавано поведение на SDK |
<!-- markdownlint-enable MD013 -->

## Тези наблюдения са от тестови изпълнения на 2026-12-05 с Java SDK 2.2.0, JDK

25.0.5.1+2, Maven 3.9.11 и Python 3.13.14 под Windows.
Няма автоматично преминаване към резервен вариант

- **Модерният клиент никога не изпраща.** , а `initialize`не можете да промените списъка му с версии: методът на
  създателя `protocolVersions()` е package-private
  L165 (`McpClient.java` , а списъкът по подразбиране е)L91
  `[2026-07-28]` (. Legacy клиентът винаги изпраща). За да `initialize`поддържате и двете епохи, кодът ви избира клиента, както прави и
  . `Negotiator` Няма автоматична сонда
- **Модерният клиент извиква.** само когато вие извикате `server/discover` . Без това извикване заявка към стар партньор може да успее
  безшумно, както показва `discover()`.
  Липсващ `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` се счита за
- **В отговора от 2025 г. няма `resultType` , а модерният клиент го приема. В `complete`.** README на урок 18 за Java
  `resultType`е описана същата празнина.
  [Отговор](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  се декодира като
- **SDK попълва стойностите по подразбиране `{}` и записва предупреждение в журнала. `DiscoverResult`.** проверява суровия отговор за
  , така че `Negotiator` се счита за legacy.
  `supportedVersions`Модерният клиент не проверява `{}` валидира
- **с помощта на собствената проверка на SDK `outputSchema`.** `Exercise` Legacy клиентът проверява
  `structuredContent` когато включите `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **. След това хвърля изключение `outputSchema`** „Проверката на резултата от извикването на инструмента е неуспешна“
  `enableCallToolSchemaCaching(true)`. Когато
  `IllegalArgumentException` (кеширането е включено, той изпраща и)вътре в
  , затова `tools/list` резервното проследяване завършва с `initialize()`се повтаря веднъж
  с първата от версиите на клиента, която `tools/list`.
- **`-32022` списъкът на грешката** съдържа. В противен случай клиентът хвърля изключение
  пристигне като `supported` подклас на
  `McpException`. `-32021` HTTP грешките запазват подробностите си `McpMissingClientCapabilityException`,
  съдържа `McpException`.
- **, а.** `McpHttpStatusException` , така че можете да прочетете
  `statusCode()`, `headers()`предизвикателството и да започнете потока за удостоверяване. `body()`Модерният stdio транспорт отхвърля редове, които не са JSON-RPC
  `WWW-Authenticate` така че партньор с невалидни данни изглежда безшумен: сондата завършва с
- **Резервният вариант за stdio стартира партньора отново**, Двата клиента не споделят
  транспорт, затова legacy клиентът стартира нов процес. При HTTP той
  `McpTimeoutException`.
- **използва повторно URL адреса..** Очаквано неподдържано поведение
  Това са възможности, които Java SDK 2.2.0 не предлага. Тестовете ги смятат за
  очаквани, а не за неуспешни:

## Автоматичен режим за двете епохи

Еквивалентите на Python
и TypeScript

- **нямат аналог в Java;.** доказателствата са в `mode="auto"` Наблюдавано поведение на SDK
  `versionNegotiation: { mode: 'auto' }` . Следователно
  еквивалентът на Python [няма аналог в Java: няма автоматичен режим за понижаване на версията.](#observed-sdk-behavior)Избор на версия на протокола в модерния клиент
  Проверка на изходната схема в модерния клиент `test_sdk_auto_mode_downgrades_on_a_bare_401` го прави.
  Отхвърляне на липсващ
- **Декодираният резултат не показва.**
- **дали полето липсва, затова проверката при проследяване е единствената проверка..** `Exercise` Разширения, включително Tasks
- **Вижте `resultType`.** картичката
  Официалният SDK, а не LangChain4j
- **Този набор използва.** , официалния Java SDK на
  [списъка със SDK](../../cards/java.md#tier-and-extensions).

## . LangChain4j не е

официалният MCP SDK, а пример с LangChain4j не доказва съответствие към 2026-07-28. Spring AI 2.1.0 е изграден върху официалния SDK, но остава на `io.modelcontextprotocol.sdk:mcp`legacy протокола, освен ако не зададете
; вижте [картичката](https://modelcontextprotocol.io/docs/sdk)НЕПОТВЪРДЕНО
Примерната CI конфигурация
регистрира папката в
, а `protocol: MODERN`премина локално
[19 теста](../../cards/java.md#choose-the-library).

## Тя все още не е изпълнявана в GitHub Actions. За стартиране на партньорите Maven задачата се нуждае от Python на

- **изпълнителя..** macOS и Linux `.github/samples.json`Изпълнявано е само под Windows. Партньорите и времевите ограничения не
  `python .github/scripts/samples_ci.py --run` зависят от операционната система, но редовете в журнала може да се различават. (Spring AI).
  Наборът използва директно SDK.
  , и
- **от реален партньор.** Нито един замразен партньор не ги изпраща, затова тези тестове използват транспорт-заглушка.
  HTTP 5xx, 405, 3xx и времеви ограничения на HTTP
- **ги третира като прекъсване на услугата `protocol: MODERN`.** , но нито един замразен партньор не ги изпраща, затова няма тест, който
- **`-32022`, `-32020`да ги обхваща. `-32021` Невалидният ред в проследяването.** Модерният stdio транспорт го отхвърля
  преди да го
- **види, затова проследяването не може да го покаже..** `Negotiator` За него е необходим Python SDK. Този набор използва
  стандартната библиотека (`PeerUnavailable`)с токена като модерния партньор, така че
  не е необходимо да инсталирате нищо за Python.
- **Другите проверки на Python.** проверяват регистрацията на Python сървър, а
  записват отново транскриптите `RecordingTransport` с Python SDK. Този набор проверява само клиента и не включва нито едното.
- **`modern_peer.py`.** Няма автоматично преминаване към резервен вариант
  Модерният клиент никога не изпраща `auth_error_peer.py` , а
  не можете да промените списъка му с версии: методът на
- **създателя.** `RegistrationTests` е package-private
  `x-mcp-header` L165
  `test_fresh_captures_match_the_committed_traces` , а списъкът по подразбиране е
  L91

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->