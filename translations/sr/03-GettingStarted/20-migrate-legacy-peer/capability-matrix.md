# Матрица могућности: шта доказује сваки језик

Ова лекција се односи на [MCP спецификацију 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ова страница показује која `2026-07-28` понашања овај курс потврђује у сваком
језику и на који начин. Свака ћелија представља једно од следећег:

- **Тестирано**: тест у примерку CI проверава понашање и пада из
  одговарајућег разлога. Ћелија наводи тест.
- **Очекује се да није подржано**: закачена верзија SDK-а не нуди ову функцију. То је
  познато ограничење, а не грешка.
- **Није направљено**: курс нема пример за овај пар. Ћелија наводи
  разлог.
- **НЕПРОВЕРЕНО**: постоји примерак или исечак кода, али ниједан тест у овом репозиторијуму
  не извршава ово понашање. Ћелија наводи разлог.

Go је само референтна колона. Курс нема Go смер, па се ниједна Go ћелија не
оцењује. Погледајте [напомене о Go и Ruby референцама](cards/reference-go-ruby.md).

Последња провера обављена је 2026-12-05 у односу на верзије закачене у [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0, TypeScript 2.4.0 са Node адаптером 2.1.2, C# 2.4.1, Java
2.2.0 и Rust `rmcp` 3.12.1. Све ћелије означене са „Тестирано“ прошле су локално покретање
примерка CI-ја 2026-12-04 и 2026-12-05.

> [!IMPORTANT]
> Ова матрица не гарантује сваку ћелију. Савремени API верзије Java 2.2.0 не подржава Tasks
> а две хостоване Foundry крајње тачке не потврђују ревизију протокола, док
> курс нема Go модул. Поново поставите ову страницу као основну само у односу на означену стабилну
> MCP ревизију.

## Основни протокол

| Понашање | Python | TypeScript | C# | Java | Rust | Go (референца) |
| --- | --- | --- | --- | --- | --- | --- |
| Заједнички деветостепени транскрипт протокола: откривање, `_meta`, `-32022`, `tools/list` као први савремени захтев, идентитет није обавезан | Тестирано: [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) у односу на `solution/python` | Тестирано: `npm test` покреће се `test_transcript.py` у односу на `solution/typescript` | Тестирано: `test_transcript.py` у односу на `solution/dotnet` | Тестирано: `test_transcript.py` у односу на `solution/java` | Тестирано: `test_transcript.py` у односу на `solution/rust` | Само референца |
| Безстатусне ручице везане за позиваоца кроз реплике (M1) | Тестирано: [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | Тестирано: иста скрипта кроз `npm test` | Тестирано: иста скрипта у односу на `solution/dotnet` | Тестирано: `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | Тестирано: `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | Само референца |
| Провера верзије за сваки захтев преко stdio-а (M2) | Тестирано: `17 test_protocol.py` | Тестирано, уз означено заобилазно решење: SDK 2.4.0 `serveStdio` проверава само први захтев. Погледајте [TypeScript картицу](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | Тестирано: `17 test_protocol.py` | Тестирано: `17 test_protocol.py` | Тестирано: `17 test_protocol.py` | Само референца |
| SDK клијент фиксира ревизију (`ProtocolVersion`, структурирани излаз који може бити null, садржај са напоменама) | Тестирано: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | Тестирано: [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | Тестирано: [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | НЕПРОВЕРЕНО: Java картица приказује савременог клијента, али тестове имају само сервер и URL клијент | Тестирано: `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | Само референца |
| Резервна опција за старије партнере, заштита од нечујног снижавања верзије, неподржано наспрам неуспелог (лекција 3.20) | Тестирано: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py), 25 тестова, укључујући провере удаљених доказа са датумом | Тестирано: [`solution/typescript`](solution/typescript/README.md), 30 `node --test` случајеви, укључујући грешку дозвола која никада не доводи до снижавања верзије и неисправан `structuredContent` | Тестирано: [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`, 7 провера; SDK прелази на резервни режим при грешци сонде за stdio `-32010` па га лабораторијска обавијачка скрипта одбија | Тестирано: [`solution/java`](solution/java/README.md), 19 JUnit тестова за савремени API SDK-а 2.2.0; нема аутоматског резервног режима, па је снижавање верзије изричито дозвољено, а строги клијент гласно пријављује грешку | Тестирано: [`solution/rust`](solution/rust/README.md), 13 `cargo test` случајеви; `Discover` одбија `-32010`, `Auto` прелази на резервни режим | Само референца |
| Усаглашеност са upstream-ом, `0.2.0-alpha.12` на `c37eec8` | Тестирано: 32 обавезна сценарија SDK клијента и негативне контроле за обе улоге у [`conformance.yml`](../../../../.github/workflows/conformance.yml). Референтни фикстур пролази 37/37 обавезних серверских сценарија без основне верзије; ово не потврђује канонски basket сервер, који и даље има 29 провера означених са `not implemented in lesson scope`. [Један мок клијентског тестног оквира је изричито застарео](../../.github/conformance/README.md#sdk-client-and-negative-client) | Није направљено: по дизајну постоји један канонски језик | Није направљено: по дизајну постоји један канонски језик | Није направљено: по дизајну постоји један канонски језик | Није направљено: по дизајну постоји један канонски језик | Само референца |

## Обрасци интеракције

| Понашање | Python | TypeScript | C# | Java | Rust | Go (референца) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`, нови ID захтева, непрозирно везано стање (M7) | Тестирано: [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | Тестирано: `npm test` покреће се `18 test_protocol.py` | Тестирано: `18 test_protocol.py` у односу на `solution/dotnet` | Није направљено: Java 3.18 примерак је само клијент у URL режиму | Није направљено: нема Rust 3.18 примерка; [Rust картица](cards/rust.md) наводи типове одговора који подржавају MRTR | Само референца |
| Непознато `resultType` одбија се; одсуство значи да је завршено само за старије партнере (M8) | Тестирано: [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Није направљено | Није направљено | Тестирано: [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) преписује један `resultType` | Није направљено | Само референца |
| Елицитација у URL режиму: тачно одредиште, сагласност, без унапред преузетих података, поновни покушај за исход (m11) | Тестирано: [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Није направљено | Није направљено | Тестирано (паритет клијената): `UrlClientTest` и `parity_check.py` | Није направљено | Само референца |
| `subscriptions/listen`: потврда, филтер, поновно слушање, без репродукције; напредак у току позива (M4, M9) | Тестирано: [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Није направљено: захтев тражи TS или Python | Није направљено | Није направљено | Није направљено | Само референца |
| Приватна кеш меморија кроз контексте ауторизације; `listChanged` поништава се једном (m5) | Тестирано: [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | Тестирано: [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Није направљено | Није направљено | Није направљено | Само референца |

## Проширења

| Понашање | Python | TypeScript | C# | Java | Rust | Go (референца) |
| --- | --- | --- | --- | --- | --- | --- |
| MCP Apps (Стабилно) са текстуалном резервном опцијом | Није направљено | Тестирано: [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | Није направљено | Није направљено | Није направљено | Само референца |
| Tasks (Бета): укључивање по избору, испитивање статуса, `tasks/update`, отказивање, везивање за позиваоца, поновно покретање (M6) | Тестирано: [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | Није направљено | Тестирано: [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) са `ModelContextProtocol.Extensions.Tasks` | Очекује се да није подржано: савремени API Java SDK-а 2.2.0 нема подршку за Tasks | Није направљено | Само референца |
| Преговарање о проширењу са проширењем и без њега (m1) | Тестирано: `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | Није направљено | Тестирано: `SelfTest.cs` | Очекује се да није подржано: ниједан Java додатак не проверава | Није направљено | Само референца |
| Догађаји (Бета) изборно | Тестирано: `test_events.py` | Није направљено | Није направљено | Није направљено | Није направљено | Само референца |
| Ауторизација којом управља предузеће и акредитиви клијента (Стабилно) | Тестирано: [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Тестирано: [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts), само основни уговор | Није направљено | Није направљено | Није направљено | Само референца |

## Транспорт, мрежни пролаз и ауторизација

| Понашање | Python | TypeScript | C# | Java | Rust | Go (референца) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` подударају се са телом; `400` са `-32020` (m4) | Тестирано: [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | Тестирано: [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Није направљено | Није направљено | Није направљено | Само референца |
| Пројектована заглавља никада не одобравају приступ; одбијање опсега и повећање нивоа ауторизације | Тестирано: `test_gateway.py` | Тестирано: `gateway.test.ts` | Није направљено | Није направљено | Није направљено | Само референца |
| Контекст трагања W3C кроз скок (m2) | Тестирано: `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Тестирано: `gateway.test.ts` | Није направљено | Није направљено | Није направљено | Само референца |
| RFC 9207 `iss` провера пре захтева за токен (m7) | Тестирано: `test_gateway.py` тестови повећања нивоа ауторизације; `test_enterprise_auth.py` | Тестирано: [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | Није направљено | Није направљено | Није направљено | Само референца |
| CIMD прво, DCR као резервна опција ради компатибилности (D4, m8) | Тестирано: `test_enterprise_auth.py` тестови регистрације | Тестирано: [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | Није направљено | Није направљено | Није направљено | Само референца |

## Удаљена запажања

Дана **2026-12-05 у 01:47 UTC**, Python `mcp==2.3.0` забележио је јавно Microsoft
Learn крајњу тачку. Датирани [снимци и поступак репродукције](remote-observations/README.md)
раздвајају неуспелу савремену пробу од изричито изабране застареле везе.

| Удаљено понашање | Докази и статус |
| --- | --- |
| Јулски `server/discover` | Забележено као неподржано: HTTP 200 је садржао `-32601`. Строги клијент је одбио снижавање верзије; подршка у јулу није утврђена. |
| Застарела иницијализација и попис каталога | Забележено: засебна веза је договорила верзију **2025-06-18** и навела три јавна алата. Ниједан алат није позван. |
| Ауторизација, претплате, проширења и извршавање алата | НЕПРОВЕРЕНО: само метаподаци; оглашене могућности нису испробане. |
| Хостоване крајње тачке Foundry Toolbox-а | НЕПРОВЕРЕНО: нису коришћене крајња тачка пројекта ни акредитиви. [3.16](../16-foundry-toolbox/README.md) и [Foundry toolbox 5.x](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) задржавају своја ограничења; њихови клијенти у CI-ју користе локалне фикстуре. |
| Inspector, VS Code и други интерактивни хостови | НЕПРОВЕРЕНО овим запажањем: користи клијент Python SDK-а, а не те хостове. |

Локална провера `RemoteObservationTests` проверава ове снимке без повезивања
Microsoft Learn, укључујући негативну тврдњу која не доказује ни јулску
подршку. Хостована крајња тачка може да се промени независно од свог SDK-а или ових
снимака; не претварајте запажање у гаранцију протокола.

## Како да ажурирате ову страницу

1. Додајте или промените ћелију само уз тест који покреће CI за пример или уз наведен
   разлог НЕПОТВРЂЕНО.
2. Забележите датум и верзије SDK-ова које сте проверили.
3. Ако SDK дода функцију која је **Очекивано није подржано**, промените ћелију
   тек након што тест прође.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->