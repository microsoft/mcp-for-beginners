# Упражнение на Java с остарял peer

> Този урок е насочен към [спецификацията на MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Това е Java версията на упражнението от урока с остарял peer и/модерен peer. Вие
свързвате официалния
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
към същите фиксирани peers, които използва [решението на Python](../python/README.md) ,
след което доказвате по обмена кои версии на протокола са използвани. Разглеждат се само основните функции
. За Java няма упражнения за разширения.

Java SDK 2.2.0 няма автоматично превключване. Модерният му клиент
(`io.modelcontextprotocol.modern.client`) говори само 2026-07-28 и никога не
изпраща `initialize`. Наследеният му клиент (`io.modelcontextprotocol.client`)
говори с ревизиите от 2025 г. и винаги започва с `initialize`. Нито един от двата
не превключва към другия. Затова в това решение понижаването на версията е изричен,
доброволен избор, а тестовете показват, че клиент, който изисква 2026-07-28,
се проваля с ясна грешка при остарял peer, вместо тихомълком да изпълни 2025-11-25.

Първо прочетете [урока](../../README.md) и
[картата за миграция на Java](../../cards/java.md) . Те обясняват правилата, които този
набор от тестове проверява.

## Предварителни изисквания

- Temurin JDK 25 (проверено с 25.0.5.1+2) и Maven 3.9.x (проверено с
  3.9.11).
- Python 3.10 или по-нова версия на `PATH` като `python`. Peers използват само
  стандартната библиотека на Python, затова не е нужно да инсталирате нищо за тях. Ако вашият
  интерпретатор се нарича по друг начин, задайте променливата на средата `PYTHON` , например
  например `$env:PYTHON = "python3"`.

Проектът фиксира `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20 за логовете и JUnit 6.1.3.

## Изпълнение на тестовете

От тази папка:

```powershell
mvn -B -ntp verify
```

Очаквайте `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` и
`BUILD SUCCESS` след около 20 секунди. Всеки тест стартира собствен процес на peer
и го спира, когато тестът приключи. За да изпълните един клас, добавете
`-Dtest=SilentDowngradeTest`.

Изпълнението умишлено извежда и няколко реда от логовете на SDK. Те са очаквани:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: остарял peer отговори на проверката с `{}`.
- `Ignoring a malformed message from the server` и
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  peer с невалидни данни, както е видяно първо от модерния, а след това от наследения транспорт.
- `Tool call result validation failed`: наследеният клиент отхвърля
  `--bad-output`.
- `MCP server process failed with code 1`: Windows отчита този код за изход
  когато наследеният клиент спира peer.

## Как работи наборът от тестове

Наборът не включва MCP сървър. Тестовете стартират Python peers
от `../python` с `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| Peer | Какво представлява |
| --- | --- |
| `auth_error_peer.py` | Строг stdio сървър за 2026-07-28. `get_forecast` изисква `WEATHER_TOKEN=let-me-in`, в противен случай връща `-32010`. Отговаря `initialize` с `-32022`. При наличие на токена това е модерният peer. |
| `legacy_peer.py` | Фиксиран stdio сървър за 2025-11-25. `--discover-error` избира как да отговори `server/discover`: `-32601`, `-32602`, `-32000`, `{}`, или да не отговори. |
| `broken_peer.py` | Неактивен peer, който мълчи или изпраща невалидни данни. |
| `http_peer.py` | Фиксиран Streamable HTTP сървър за 2025-11-25, който отговаря `server/discover` с 400, 401 или 403. |
<!-- markdownlint-enable MD013 -->

Класовете в `src/main/java/com/microsoft/mcp/sample/migration` извършват работата в
лабораторното упражнение:

- `Negotiator` е политиката за свързване. Той проверява чрез `server/discover`
  модерния клиент и определя епохата според отговора. Превключва
  към наследения клиент само когато `Options.allowLegacy()` е true.
  `Options.strict()` никога не превключва към наследения клиент.
- `RecordingTransport` и `RecordingLegacyTransport` обгръщат собствените транспорти на SDK и записват всяко JSON-RPC съобщение в един
  единствен запис. `WireTrace`.
- `RevisionProof.prove()` определя само по следата коя ревизия е била използвана.
  `requireModern()` извежда грешка `SilentDowngrade` освен ако следата не показва успешно
  изпълнение `server/discover` и всяка следваща заявка не съдържа `2026-07-28`
  в `_meta`. Използвайте го като проверка в CI.
- `Exercise.tryTool()` и `tryResources()` връщат `Outcome`:
  `unsupported` когато peer не обявява дадена възможност или не изброява инструмент
  (не се изпраща нищо), `failed` когато е изпратена заявка и тя е неуспешна, или `ok`.
- `NegotiationException` има по един подклас за всеки резултат от политиката:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`, и `SilentDowngrade`. Тестовете проверяват типа, а не само
  дали нещо се е провалило.

### Как се записва обменът

И двата SDK клиента приемат транспорт, който създавате и подавате. Модерният
`McpClientTransport` има един метод — `exchange()`, затова `RecordingTransport`
записва всяка заявка, преди да я предаде на реалния транспорт, и
записва всяко получено съобщение. `RecordingLegacyTransport` прави същото
за наследените `sendMessage()` и `connect()` методи.

Всяко съобщение, изпратено от клиент, минава през обвивката, затова списъкът с изпратени
методи е пълен. Когато тест проверява, че клиентът е изпратил точно
`server/discover`, `tools/list`, и `tools/call`, това доказва, че не е изпратен
`initialize` . Peer не е нужно да съдейства.

## Какво доказва всеки тест

Имената на тестовете са показани като `Class.method`. Всеки клас съответства на класа на Python
в [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) чието име завършва на
`Tests` вместо на `Test`. Например `StdioCompatibilityTest` съответства на
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| Тест | Какво доказва | Правило |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | При работа с модерния peer строг клиент договаря `2026-07-28`. Клиентът изпраща точно `server/discover`, `tools/list`, `tools/call`, така че няма `initialize`. `structuredContent` съвпада с `outputSchema`, а `requireModern()` минава. | Клиент, съвместим с двете епохи, "**ТРЯБВА** да изпрати проверка с `server/discover` преди да изпрати каквато и да е друга заявка“ ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | Заявка `-32022` в която е посочено `2026-07-28` заставя SDK да опита отново `server/discover` веднъж. Резултатът е модерна версия, без превключване, дори когато е разрешен наследен режим. Използва се транспорт-заместител. | „Клиентът **ТРЯБВА** да избере взаимно поддържана версия от `supported` списъка и да опита заявката отново“ ([управление на версиите](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | Заявка `-32022` в която е посочена само `2099-01-01` води до грешка `NoMutualVersion`, дори когато е разрешен наследен режим. Използва се заместител. | Управление на версиите: „или да покаже грешка на потребителя, ако няма съвместима версия“; stdio: „ **не** превключвайте към `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` и `-32021` изведете грешка `ModernPeer`. Използва се заместител. | „разпозната модерна JSON-RPC грешка ... идентифицира модерен сървър“ ([управление на версиите](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`, а `{}` всички превключват към `initialize` при `2025-11-25` разрешен наследен режим. Следата е `server/discover`, `initialize`, `notifications/initialized`, `tools/list`, а `requireModern()` отхвърля това като `legacy`. | „Превключването **НЕ ТРЯБВА** да зависи от един конкретен код за грешка“ (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | Липсата на отговор в рамките на 1-секундния срок за проверка води до превключване, когато то е разрешено. Строгият клиент извежда грешка `DowngradeRefused` („няма отговор на откриването на сървър/в рамките на 1 секунда“) вместо това. | „не отговаря в рамките на разумен срок: сървърът е наследен“ (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | При мълчалив peer или peer с невалидни данни се извежда грешка `PeerUnavailable` в рамките на 7 секунди, дори след превключване. Следата остава `unproven`. | Практика: задавайте ограничение за всяко изчакване |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | Строг клиент срещу `legacy_peer` (`-32601` и `-32000`) извежда грешка `DowngradeRefused` съобщение „откриването на сървър/се провали с -32601 (Методът не е намерен). Peer може да е сървър за 2025-11-25, но този клиент изисква 2026-07-28 и няма да превключи към initialize.“ Изпратено е само `server/discover` . | Модерен клиент срещу наследен сървър: „При stdio клиентите **ТРЯБВА** първо да изпратят `server/discover` за детерминистичен неуспех; след това клиентът показва на потребителя полезна грешка“ ([управление на версиите](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | Обикновен модерен клиент, без проверка, изпраща `tools/call` към `legacy_peer`. Peer го изпълнява според правилата от 2025 г., а SDK връща прогнозата без грешка. Само `requireModern()` забелязва: „следата показва непотвърдено: заявките са получили отговор, но нито ръкостискането, нито откриването са завършили успешно“. | „проверката все още е **ПРЕПОРЪЧИТЕЛНА**: някои наследени сървъри ... биха обработили метод, чиято епоха е нееднозначна, (например `tools/call`) според наследената семантика“ (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | Наследеният клиент на SDK изпраща `initialize` и `notifications/initialized` и получава `2025-11-25`. Версията от 2025 г. се използва само ако изберете този пакет. `requireModern()` все пак отхвърля следата като `legacy`. | Практика: направете понижаването на версията видим избор |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | Следа, в която и двете `server/discover` и `initialize` са изпълнени успешно, доказва `conflict`, а `requireModern()` я отхвърля. | Практика: проверката на следата в лабораторното упражнение |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` при проверката (`--guard-discover`) извежда грешка `PermissionDenied`, дори когато е разрешен наследен режим. | Умишленото отклонение на лабораторното упражнение от буквалния текст на спецификацията; вижте [Решете кога да превключите](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | Без токена епохата остава модерна и `get_forecast` е `failed` със съобщение „JSON-RPC грешка -32010: Разрешението е отказано: задайте WEATHER_TOKEN". `requireModern()` все пак минава. | Практика: поправете идентификационните данни, никога не понижавайте версията |
| `PermissionTest.http401And403NeverTriggerDowngrade` | При HTTP 401 и 403 по време на проверката се извежда грешка `PermissionDenied`, а изпратено е само `server/discover` . SDK `McpHttpStatusException` запазва `WWW-Authenticate` предизвикателството (`resource_metadata=` или `insufficient_scope`). | Практика: 401 и 403 се дължат на [оторизация](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), а не на управление на версиите |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | Празен 400 кара строг клиент да хвърли изключение `DowngradeRefused`. Когато е разрешен legacy режим, legacy HTTP клиентът преминава към резервния вариант на същия URL, а `get_forecast` работи изобщо без идентификационни данни. Затова резервният вариант е включен по избор. | „При `400 Bad Request`, клиентът **ТРЯБВА** да провери тялото на отговора, преди да премине към резервен вариант“; „Ако тялото е празно или не съдържа разпозната съвременна грешка JSON-RPC, преминете към резервен вариант за `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | Валиден `structuredContent` е `ok` и в двете епохи. | „Сървърите **ТРЯБВА** да предоставят структурирани резултати, съответстващи на тази схема“ ([инструментите](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | При `--bad-output`, съвременният клиент връща невалидното съдържание без проверка, така че `Exercise` го валидира и съобщава `failed` („Невалидно структурирано съдържание: ...“). Старият клиент сам го отхвърля („Проверката на резултата от извикването на инструмента е неуспешна“). Невалидното съдържание е в предаваните данни, така че инструментът действително е изпълнен. | „Клиентите **ТРЯБВА** да валидират структурирани резултати спрямо тази схема“ (инструментите) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | И в двете епохи, `resources` и `get_alerts` инструментът са `unsupported`След свързването единствената изпратена заявка е `tools/list`; нито `resources/list` нито `tools/call` се изпраща. | Практически извод: неподдържаното и неуспешното изискват различни решения; вижте [Неподдържаното не означава неуспешно](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | Трасето на Java trace guard съвпада с това на Python за транскриптите в `../python/traces`: `before` е `legacy` на `2025-11-25`, `after` минава `requireModern()` без `initialize`, а `fallback` е `legacy` след `-32601` отговор на probe. | Практически извод: проверявайте всеки език спрямо един и същ транскрипт |
<!-- markdownlint-enable MD013 -->

## Наблюдавано поведение на SDK

Това е от тестови изпълнения на 2026-12-05 с Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11 и Python 3.13.14 на Windows.

- **Няма автоматично преминаване към резервен вариант.** Съвременният клиент никога не изпраща `initialize`, а
  не можете да промените списъка му с версии: методът на `protocolVersions()` builder
  е package-private (`McpClient.java` L165), а списъкът по подразбиране е
  `[2026-07-28]` (L91). Старият клиент винаги изпраща `initialize`. За
  да поддържа и двете епохи, вашият код избира клиента, както `Negotiator` прави.
- **Няма автоматична проверка.** Съвременният клиент извиква `server/discover` само когато
  го извикате `discover()`. Без това извикване, заявка към стар peer може да успее
  безшумно, както `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` показва.
- **Липсващото `resultType` се брои за `complete`.** Отговорът от 2025 г. няма
  `resultType`, а съвременният клиент го приема. В
  [Java README за урок 18](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  е описан същият пропуск.
- **Отговор с `{}` се декодира като `DiscoverResult`.** SDK попълва стойности по подразбиране
  и записва предупреждение. `Negotiator` проверява суровия отговор за
  `supportedVersions`, така че `{}` се брои за стар.
- **Съвременният клиент не проверява `outputSchema`.** `Exercise` валидира
  `structuredContent` със собствената на SDK `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **Старият клиент проверява `outputSchema`** когато включите
  `enableCallToolSchemaCaching(true)`. След това хвърля
  `IllegalArgumentException` („Проверката на резултата от извикването на инструмента е неуспешна“). Когато
  кеширането е включено, той изпраща и `tools/list` вътре в `initialize()`, затова
  трасето на резервния вариант завършва с `tools/list`.
- **`-32022` се повтаря веднъж** с първата версия от клиентския списък, която
  списъкът на грешката `supported` съдържа. В противен случай клиентът хвърля
  `McpException`. `-32021` пристига като `McpMissingClientCapabilityException`,
  подклас на `McpException`.
- **HTTP грешките запазват подробностите си.** `McpHttpStatusException` има
  `statusCode()`, `headers()`, и `body()`, така че можете да прочетете
  `WWW-Authenticate` предизвикателството и да започнете потока за удостоверяване.
- **Съвременният stdio транспорт отхвърля редове, които не са JSON-RPC**, така че
  невалиден peer изглежда като мълчащ: проверката завършва с
  `McpTimeoutException`.
- **Резервният вариант за stdio рестартира peer.** Двата клиента не споделят
  транспорт, затова legacy клиентът стартира нов процес. При HTTP той
  използва повторно URL адреса.

## Очаквано неподдържано

Това са неща, които Java SDK 2.2.0 не предлага. Тестовете ги третират като
очаквани, а не като неуспешни:

- **Автоматичен режим за двете епохи.** Python-ският `mode="auto"` и TypeScript-ският
  `versionNegotiation: { mode: 'auto' }` нямат еквивалент в Java; доказателството
  е в [Наблюдавано поведение на SDK](#observed-sdk-behavior). Следователно
  Python-ският `test_sdk_auto_mode_downgrades_on_a_bare_401` няма Java
  аналог: няма автоматичен режим за преминаване към по-стара версия.
- **Избор на версия на протокола в съвременния клиент.**
- **Проверка на изходната схема в съвременния клиент.** `Exercise` го прави.
- **Отхвърляне на липсващо `resultType`.** Декодираният резултат не указва
  дали полето липсва, така че trace guard е единствената проверка.
- **Разширения, включително Tasks.** Вижте
  [картата](../../cards/java.md#tier-and-extensions).

## Официалният SDK, а не LangChain4j

Този набор използва `io.modelcontextprotocol.sdk:mcp`, официалния Java SDK от
списъка с [SDK-ове](https://modelcontextprotocol.io/docs/sdk). LangChain4j не е
официалният MCP SDK и пример с LangChain4j не доказва съответствие към 2026-07-28
Spring AI 2.1.0 е изграден върху официалния SDK, но остава на
legacy протокола, освен ако не зададете `protocol: MODERN`; вижте
[картата](../../cards/java.md#choose-the-library).

## НЕПРОВЕРЕНО

- **Примерният CI.** Папката е регистрирана в `.github/samples.json`, а
  `python .github/scripts/samples_ci.py --run` премина локално (19 теста).
  Още не е изпълнявано в GitHub Actions. На Maven job му трябва Python на
  runner-а, за да стартира peer-овете.
- **macOS и Linux.** Изпълнено е само на Windows. Peer-овете и времевите ограничения не
  зависят от операционната система, но редовете в журнала може да се различават.
- **Spring AI `protocol: MODERN`.** Наборът използва SDK директно.
- **`-32022`, `-32020`, а `-32021` от истински peer.** Нито един фиксиран peer не изпраща
  ги, така че тези тестове използват stub transport.
- **HTTP 5xx, 405, 3xx и времеви ограничения на HTTP.** `Negotiator` ги третира като
  прекъсване (`PeerUnavailable`), но нито един фиксиран peer не ги изпраща, така че няма тест, който
  да ги обхваща.
- **Невалидният ред в трасето.** Съвременният stdio транспорт го отхвърля
  преди `RecordingTransport` да го види, така че трасето не може да го покаже.
- **`modern_peer.py`.** Нужен му е Python SDK. Този набор използва
  стандартната библиотека `auth_error_peer.py` с токена като съвременния peer, така че
  не е нужно да инсталирате нищо за Python.
- **Другите проверки на Python.** `RegistrationTests` проверяват регистрацията на Python сървър
  `x-mcp-header` и
  `test_fresh_captures_match_the_committed_traces` презаписват транскриптите
  с Python SDK. Този набор е само за клиенти и не включва нито едното, нито другото.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->