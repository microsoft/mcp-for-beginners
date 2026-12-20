# Вежба са застарелим равноправним чвором у Java-и

> Ова лекција је намењена [спецификацији MCP-а 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ово је Java верзија вежбе из лекције са застарелим и/савременим равноправним чвором. Ви
повезујете званични
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
са истим замрзнутим равноправним чворовима које користи [Python решење](../python/README.md) ,
а затим на основу комуникације доказујете која је ревизија протокола коришћена. Обухваћене су само основне функције
Нема вежби са проширењима за Java-у.

Java SDK 2.2.0 нема аутоматско враћање на старију верзију. Његов савремени клијент
(`io.modelcontextprotocol.modern.client`) говори само ревизију 2026-07-28 и никада не
шаље `initialize`. Његов застарели клијент (`io.modelcontextprotocol.client`)
говори ревизије из 2025. и увек почиње са `initialize`. Ниједан од њих
не прелази на други. Зато ово решење чини прелазак на старију верзију изричитим избором
и тестови показују да клијент који захтева 2026-07-28
гласно пада на старом равноправном чвору, уместо да неприметно ради по правилима 2025-11-25.

Прво прочитајте [лекцију](../../README.md) и
[Java картицу за миграцију](../../cards/java.md) . Оне објашњавају правила која овај скуп
тестова проверава.

## Предуслови

- Temurin JDK 25 (проверено са верзијом 25.0.5.1+2) и Maven 3.9.x (проверено са верзијом
  3.9.11).
- Python 3.10 или новији на вашем рачунару `PATH` као `python`. Равноправни чворови користе само
  стандардну библиотеку Python-а, тако да за њих не морате ништа да инсталирате. Ако се ваш
  интерпретатор другачије зове, подесите променљиву `PYTHON` окружења, на пример
  овако `$env:PYTHON = "python3"`.

Пројекат фиксира верзију `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20 за евидентирање, као и JUnit 6.1.3.

## Покретање тестова

Из ове фасцикле:

```powershell
mvn -B -ntp verify
```

Очекујте излаз `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` и
`BUILD SUCCESS` за око 20 секунди. Сваки тест покреће сопствени процес равноправног чвора
и зауставља га када се тест заврши. Да бисте покренули једну класу, додајте
`-Dtest=SilentDowngradeTest`.

Покретање намерно исписује и неколико редова евиденције SDK-а. То је очекивано:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: застарели равноправни чвор је одговорио на пробу са `{}`.
- `Ignoring a malformed message from the server` и
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  неисправни равноправни чвор, како га виде прво савремени, а затим застарели транспорт.
- `Tool call result validation failed`: застарели клијент одбија
  `--bad-output`.
- `MCP server process failed with code 1`: Windows пријављује овај излазни код
  када застарели клијент заустави равноправни чвор.

## Како скуп тестова функционише

Скуп тестова не садржи MCP сервер. Тестови покрећу Python равноправне чворове
из `../python` помоћу `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| Равноправни чвор | Опис |
| --- | --- |
| `auth_error_peer.py` | Строги stdio сервер за 2026-07-28. `get_forecast` захтева `WEATHER_TOKEN=let-me-in`или враћа `-32010`. Одговара `initialize` са `-32022`. Са токеном, то је савремени равноправни чвор. |
| `legacy_peer.py` | Замрзнути stdio сервер за 2025-11-25. `--discover-error` бира начин на који одговара `server/discover`: `-32601`, `-32602`, `-32000`, `{}`или ћути. |
| `broken_peer.py` | Неактиван равноправни чвор који ћути или шаље неисправне податке. |
| `http_peer.py` | Замрзнути Streamable HTTP сервер за 2025-11-25 који одговара `server/discover` кодом 400, 401 или 403. |
<!-- markdownlint-enable MD013 -->

Класе у `src/main/java/com/microsoft/mcp/sample/migration` обављају посао
лабораторије:

- `Negotiator` је политика повезивања. Он испитује чвор помоћу `server/discover`
  преко савременог клијента и на основу одговора одређује еру. Прелази
  на застарели клијент само ако је `Options.allowLegacy()` тачно.
  `Options.strict()` никада не прелази на старију верзију.
- `RecordingTransport` и `RecordingLegacyTransport` обмотавају сопствене транспорте SDK-а и бележе сваку JSON-RPC поруку у једној
  и бележе сваку JSON-RPC поруку у једној `WireTrace`.
- `RevisionProof.prove()` одређује искључиво на основу трага која је ревизија коришћена.
  `requireModern()` избацује изузетак `SilentDowngrade` осим ако траг не показује
  успешно `server/discover` и да је сваки каснији захтев садржао `2026-07-28`
  у `_meta`. Користите га као проверу у CI-ју.
- `Exercise.tryTool()` и `tryResources()` враћају `Outcome`:
  `unsupported` када равноправни чвор не оглашава могућност или не наводи алат
  (ништа се не шаље), `failed` када је захтев послат и није успео, или `ok`.
- `NegotiationException` има поткласу за сваки исход политике:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`, и `SilentDowngrade`. Тестови проверавају тип, а не само
  да је нешто пало.

### Како се бележи комуникација

Оба SDK клијента прихватају транспорт који направите и проследите им. Савремени
`McpClientTransport` има један метод, `exchange()`па `RecordingTransport`
бележи сваки захтев пре него што га проследи стварном транспорту, а
бележи сваку поруку која стигне назад. `RecordingLegacyTransport` ради
исто за застарели клијент `sendMessage()` и његове `connect()` методе.

Свака порука коју клијент пошаље пролази кроз омотач, тако да је списак послатих
метода потпун. Када тест провери да је клијент послао тачно
`server/discover`, `tools/list`, и `tools/call`, то доказује да ниједан
`initialize` није послат. Равноправни чвор не мора да сарађује.

## Шта сваки тест доказује

Називи тестова су приказани као `Class.method`. Свака класа одговара истоименој Python класи
у [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) чијем се називу уместо тога завршава са
`Tests` уместо са `Test`. На пример, `StdioCompatibilityTest` одговара класи
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| Тест | Шта доказује | Правило |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | У односу на савремени равноправни чвор, строги клијент договара `2026-07-28`. Клијент шаље тачно `server/discover`, `tools/list`, `tools/call`, дакле ниједан `initialize`. `structuredContent` одговара `outputSchema`и `requireModern()` пролази. | Клијент за обе ере "**SHOULD** да испита чвор помоћу `server/discover` пре слања било ког другог захтева" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | Одговор `-32022` који наводи `2026-07-28` доводи до тога да SDK понови покушај `server/discover` једном. Резултат је савремени режим, без преласка на старију верзију, чак и када је то дозвољено. Користи се транспортни заглавак. | „Клијент **SHOULD** да изабере узајамно подржану верзију са `supported` списка и понови захтев“ ([верзионисање](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | Одговор `-32022` који наводи само `2099-01-01` изазива изузетак `NoMutualVersion`, чак и када је прелазак на старију верзију дозвољен. Користи се заглавак. | Верзионисање: „или пријави грешку кориснику ако не постоји компатибилна верзија“; stdio: „Не **SHOULD** прелазити на `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` и `-32021` избацује изузетак `ModernPeer`. Користи се заглавак. | „препозната савремена JSON-RPC грешка ... означава савремени сервер“ ([верзионисање](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`, и `{}` сви прелазе на `initialize` на `2025-11-25` када је прелазак на старију верзију дозвољен. Траг је `server/discover`, `initialize`, `notifications/initialized`, `tools/list`, а `requireModern()` одбија га као `legacy`. | „Прелазак на старију верзију **MUST NOT** зависити од једног одређеног кода грешке“ (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | Ако нема одговора у року од 1 секунде за испитивање, дозвољени прелазак на старију верзију се обавља. Строги клијент избацује изузетак `DowngradeRefused` („нема одговора на откривање сервера у року од 1 секунде“/уместо тога.) „не одговори у разумном року: сервер је застарео“ | „не одговара у разумном року: сервер је застарео“ (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | Тих или неисправан равноправни чвор изазива изузетак `PeerUnavailable` у року од 7 секунди, чак и након преласка на старију верзију. Траг остаје `unproven`. | Савет: ограничите трајање сваког чекања |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | Строги клијент у односу на `legacy_peer` (`-32601` и `-32000`) избацује изузетак `DowngradeRefused` са поруком „откривање сервера/није успело са -32601 (Метод није пронађен). Равноправни чвор може бити сервер за 2025-11-25, али овај клијент захтева 2026-07-28 и неће прећи на initialize.“ Послат је само `server/discover` . | Савремени клијент у односу на застарели сервер: „На stdio-у, клијенти **SHOULD** да пошаљу `server/discover` прво, како би грешка била детерминистичка; клијент затим приказује кориснику конкретну грешку коју може да отклони“ ([верзионисање](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | Једноставан савремени клијент, без пробе, шаље `tools/call` ка `legacy_peer`. Равноправни чвор га обрађује по правилима 2025, а SDK враћа прогнозу без грешке. Само `requireModern()` примећује: „траг показује да није доказано: захтеви су добили одговор, али руковање везом или откривање нису успешно обављени“.“ | „испитивање се и даље **ПРЕПОРУЧУЈЕ**: неки застарели сервери ... би обрађивали метод који није недвосмислено везан за еру (као што је `tools/call`) према семантици застареле ере“ (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | Застарели клијент SDK-а шаље `initialize` и `notifications/initialized` и добија `2025-11-25`. Резултат за 2025. добијате само ако изаберете тај пакет. `requireModern()` и даље одбија траг као `legacy`. | Савет: нека избор преласка на старију верзију буде видљив |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | Траг у којем су и `server/discover` и `initialize` успешни доказује `conflict`, а `requireModern()` га одбија. | Савет: заштитна провера трага у лабораторији |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` при проби (`--guard-discover`) изазива изузетак `PermissionDenied`, чак и када је прелазак на старију верзију дозвољен. | Намерно одступање лабораторије од дословног текста спецификације; погледајте [Одлучите када да пређете на старију верзију](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | Без токена, ера остаје савремена и `get_forecast` је `failed` са поруком „JSON-RPC грешка -32010: Приступ одбијен: подесите WEATHER_TOKEN". `requireModern()` и даље пролази. | Савет: исправите приступне податке, никада не прелазите на старију верзију |
| `PermissionTest.http401And403NeverTriggerDowngrade` | HTTP 401 и 403 при проби изазивају изузетак `PermissionDenied`, а послат је само `server/discover` . SDK-ов `McpHttpStatusException` задржава `WWW-Authenticate` изазов (`resource_metadata=` или `insufficient_scope`). | Савет: одговори 401 и 403 потичу од [ауторизације](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), а не од верзионисања |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | празан 400 одговор доводи до тога да строги клијент баци изузетак `DowngradeRefused`. Када је дозвољен legacy, legacy HTTP клијент користи резервни механизам на истом URL-у, а `get_forecast` ради и без икаквих акредитива. Зато је резервни механизам подразумевано искључен. | „На `400 Bad Request`, клијент **ТРЕБА** да прегледа тело одговора пре преласка на резервни механизам“; „Ако је тело празно или не садржи препознатљиву модерну JSON-RPC грешку, пређи на резервни механизам до `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | Важећи `structuredContent` је `ok` у обе ере. | „Сервери **МОРАЈУ** да обезбеде структуриране резултате који су у складу са овом шемом“ ([алати](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | Са `--bad-output`, модерни клијент враћа неисправан садржај без провере, па `Exercise` га валидира и пријављује `failed` („Неважећи структурирани садржај: ...“). Legacy клијент га сам одбацује („Валидација резултата позива алата није успела“). Неисправан садржај је на жици, дакле алат је покренут. | „Клијенти **ТРЕБА** да валидирају структуриране резултате према овој шеми“ (алати) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | У обе ере, `resources` и `get_alerts` алат су `unsupported`. Након повезивања, једини послати захтев је `tools/list`; ни `resources/list` ни `tools/call` се не шаље. | Практично: неподржано и неуспешно захтевају различите исправке; погледајте [Неподржано није исто што и неуспешно](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | Java guard за трагове слаже се са Python верзијом у погледу транскрипата у `../python/traces`: `before` је `legacy` на `2025-11-25`, `after` пролази `requireModern()` без `initialize`, а `fallback` је `legacy` после `-32601` одговора на пробу. | Практично: проверите сваки језик у односу на један транскрипт |
<!-- markdownlint-enable MD013 -->

## Уочено понашање SDK-а

Ово је добијено покретањем тестова 2026-12-05 са Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11 и Python 3.13.14 у оперативном систему Windows.

- **Нема аутоматског резервног преласка.** Модерни клијент никада не шаље `initialize`, и
  не можете да промените његову листу верзија: метода `protocolVersions()` градитеља
  је package-private (`McpClient.java` L165), а листа подразумевано садржи
  `[2026-07-28]` (L91). Legacy клијент увек шаље `initialize`. Да бисте
  подржали обе ере, ваш код бира клијента, као што `Negotiator` и ради.
- **Нема аутоматске пробе.** Модерни клијент позива `server/discover` само када
  ви позовете `discover()`. Без тога, позив старом равноправном учеснику може тихо да успе
  , као што показује `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` .
- **Одсуство `resultType` се рачуна као `complete`.** Одговор из 2025. нема
  `resultType`, а модерни клијент га прихвата. Исти јаз описује
  [лекција 18 у Java README-у](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  .
- **Одговор `{}` се декодира као `DiscoverResult`.** SDK попуњава подразумеване вредности
  и бележи упозорење. `Negotiator` проверава сирови одговор на
  `supportedVersions`, па се `{}` рачуна као legacy.
- **Модерни клијент не проверава `outputSchema`.** `Exercise` валидира
  `structuredContent` помоћу сопственог SDK-а `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **Legacy клијент проверава `outputSchema`** када укључите
  `enableCallToolSchemaCaching(true)`. Затим баца изузетак
  `IllegalArgumentException` („Валидација резултата позива алата није успела“). Када је
  кеширање укључено, шаље и `tools/list` унутар `initialize()`, због чега
  траг резервног преласка завршава са `tools/list`.
- **`-32022` се поново покушава једном** са првом верзијом клијента која
  садржи листу `supported` грешке. У супротном клијент баца изузетак
  `McpException`. `-32021` стигне као `McpMissingClientCapabilityException`,
  подкласа `McpException`.
- **HTTP грешке задржавају своје детаље.** `McpHttpStatusException` има
  `statusCode()`, `headers()`, и `body()`, тако да можете да прочитате
  `WWW-Authenticate` изазов и започнете ток аутентификације.
- **Модерни stdio транспорт одбацује редове који нису JSON-RPC**, па
  неисправна друга страна изгледа као да ћути: проба се завршава са
  `McpTimeoutException`.
- **Резервни прелаз stdio поново покреће другу страну.** Два клијента не деле
  транспорт, па legacy клијент покреће нови процес. Преко HTTP-а, он
  поново користи URL.

## Очекивано неподржано

То су могућности које Java SDK 2.2.0 не нуди. Тестови их сматрају
очекиваним, а не неуспесима:

- **Аутоматски режим за обе ере.** Python-ов `mode="auto"` и TypeScript-ов
  `versionNegotiation: { mode: 'auto' }` немају еквивалент у Java-и; докази су у
  датотеци [Уочено понашање SDK-а](#observed-sdk-behavior). Дакле,
  Python-ов `test_sdk_auto_mode_downgrades_on_a_bare_401` нема Java
  аналог: не постоји аутоматски режим за враћање на старију верзију.
- **Избор верзије протокола у модерном клијенту.**
- **Валидација излазне шеме у модерном клијенту.** `Exercise` то ради.
- **Одбацивање одсутног `resultType`.** Декодирани резултат не показује
  да ли је поље било одсутно, па је провера трага једина провера.
- **Проширења, укључујући Tasks.** Погледајте
  [картицу](../../cards/java.md#tier-and-extensions).

## Званични SDK, а не LangChain4j

Овај скуп тестова користи `io.modelcontextprotocol.sdk:mcp`, званични Java SDK верзије
на [листи SDK-ова](https://modelcontextprotocol.io/docs/sdk). LangChain4j није
званични MCP SDK, а пример LangChain4j не показује усаглашеност од 2026-07-28
. Spring AI 2.1.0 је изграђен на званичном SDK-у, али остаје на
legacy протоколу осим ако не поставите `protocol: MODERN`; погледајте
[картицу](../../cards/java.md#choose-the-library).

## НЕВЕРИФИКОВАНО

- **CI узорка.** Фасцикла је регистрована у `.github/samples.json`, а
  `python .github/scripts/samples_ci.py --run` локално је прошло (19 тестова).
  Још није покренуто у GitHub Actions. За Maven задатак је потребан Python на
  извршном окружењу да би се покренули процеси друге стране.
- **macOS и Linux.** Покренут је само Windows. Процеси друге стране и временска ограничења не
  зависе од ОС-а, али редови у евиденцији могу да се разликују.
- **Spring AI `protocol: MODERN`.** Скуп тестова користи SDK директно.
- **`-32022`, `-32020`, и `-32021` од стварне друге стране.** Ниједан замрзнути процес друге стране их не шаље
  па ови тестови користе транспортни stub.
- **HTTP 5xx, 405, 3xx и HTTP временска ограничења.** `Negotiator` третира их као
  прекид рада (`PeerUnavailable`), али их ниједна замрзнута друга страна не шаље, па их ниједан тест
  не покрива.
- **Неисправан ред у трагу.** Модерни stdio транспорт га одбацује
  пре него што га `RecordingTransport` види, па траг не може да га прикаже.
- **`modern_peer.py`.** Потребан је Python SDK. Овај скуп тестова користи
  стандардну библиотеку `auth_error_peer.py` са токеном као модерном другом страном, па
  не морате ништа да инсталирате за Python.
- **Остале Python провере.** `RegistrationTests` проверава регистрацију
  `x-mcp-header` Python сервера, и
  `test_fresh_captures_match_the_committed_traces` поново снима транскрипте
  помоћу Python SDK-а. Овај скуп тестова је само клијентски и нема ни једно ни друго.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->