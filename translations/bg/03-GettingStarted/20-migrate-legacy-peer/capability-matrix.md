# Матрица на възможностите: какво доказва всеки език

Този урок е насочен към [спецификацията на MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Тази страница показва кои `2026-07-28` поведения на MCP доказва този курс на всеки
език и как. Всяка клетка е едно от следните:

- **Тествано**: тест в примерния CI упражнява поведението и се проваля по
  правилната причина. В клетката е посочен тестът.
- **Очаквано неподдържано**: фиксираният SDK не предлага функцията. Това е
  известно ограничение, а не неуспех.
- **Не е изградено**: в курса няма пример за тази двойка. В клетката е посочена
  причината.
- **НЕПРОВЕРЕНО**: има пример или фрагмент, но нито един тест в това хранилище
  не изпълнява поведението. В клетката е посочена причината.

Go е само референтна колона. В курса няма пътека за Go, затова нито една клетка за Go не е
оценена. Вижте бележките за [Go и Ruby](cards/reference-go-ruby.md).

Последна проверка на 2026-12-05 спрямо фиксираните версии в [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0, TypeScript 2.4.0 с Node адаптер 2.1.2, C# 2.4.1, Java
2.2.0 и Rust `rmcp` 3.12.1. Всички клетки „Тествано“ преминаха при локално изпълнение на примерния CI
на 2026-12-04 и 2026-12-05.

> [!IMPORTANT]
> Матрицата не обещава покритие на всяка клетка. Съвременният API на Java 2.2.0 не поддържа Tasks,
> две хоствани крайни точки на Foundry не удостоверяват версия на протокола, а
> курсът няма модул за Go. Повторно базирайте тази страница само спрямо обозначена като стабилна
> версия на MCP.

## Основен протокол

| Поведение | Python | TypeScript | C# | Java | Rust | Go (референтна) |
| --- | --- | --- | --- | --- | --- | --- |
| Общ деветстъпков обмен по протокола: откриване, `_meta`, `-32022`, `tools/list` като първа съвременна заявка, идентичността е незадължителна | Тествано: [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) спрямо `solution/python` | Тествано: `npm test` се изпълнява `test_transcript.py` спрямо `solution/typescript` | Тествано: `test_transcript.py` спрямо `solution/dotnet` | Тествано: `test_transcript.py` спрямо `solution/java` | Тествано: `test_transcript.py` спрямо `solution/rust` | Само за справка |
| Безсъстоянийни манипулатори, обвързани с повикващия между реплики (M1) | Тествано: [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | Тествано: същият скрипт през `npm test` | Тествано: същият скрипт спрямо `solution/dotnet` | Тествано: `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | Тествано: `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | Само за справка |
| Проверка на версията при всяка заявка по stdio (M2) | Тествано: `17 test_protocol.py` | Тествано, с обозначено заобиколно решение: SDK 2.4.0 `serveStdio` проверява само първата заявка. Вижте [картата за TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | Тествано: `17 test_protocol.py` | Тествано: `17 test_protocol.py` | Тествано: `17 test_protocol.py` | Само за справка |
| Клиентът на SDK фиксира версията (`ProtocolVersion`, допуска структуризиран изход с null стойност и анотирано съдържание) | Тествано: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | Тествано: [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | Тествано: [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | НЕПРОВЕРЕНО: картата за Java показва съвременния клиент, но има тестове само за сървъра и URL клиента | Тествано: `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | Само за справка |
| Резервен вариант за стар партньор, защита срещу тихо понижаване на версията, неподдържано срещу неуспешно (урок 3.20) | Тествано: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py), 25 теста, включително проверки на отдалечени доказателства с дати | Тествано: [`solution/typescript`](solution/typescript/README.md), 30 `node --test` случая, включително грешка за разрешения, която никога не води до понижаване на версията, и невалиден `structuredContent` | Тествано: [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`, 7 проверки; SDK преминава към резервен вариант при грешка на stdio `-32010` проверката, затова обвивката на лабораторното упражнение отказва това | Тествано: [`solution/java`](solution/java/README.md), 19 JUnit теста за съвременния API на SDK 2.2.0; няма автоматичен резервен вариант, затова понижаването на версията е изричен избор и строгият клиент се проваля с ясна грешка | Тествано: [`solution/rust`](solution/rust/README.md), 13 `cargo test` случая; `Discover` отказва `-32010`, `Auto` преминава към резервен вариант | Само за справка |
| Съответствие с upstream, `0.2.0-alpha.12` при `c37eec8` | Тествано: 32 задължителни сценария за SDK клиента и отрицателни контроли и за двете роли в [`conformance.yml`](../../../../.github/workflows/conformance.yml). Референтната фикстура преминава 37/37 задължителни сценария за сървър без базова линия; това не сертифицира каноничния сървър на кошницата, който запазва 29 проверки, обозначени като `not implemented in lesson scope`. [Една тестова подмяна на клиента изрично използва остарял вариант](../../.github/conformance/README.md#sdk-client-and-negative-client) | Не е изградено: по замисъл има един каноничен език | Не е изградено: по замисъл има един каноничен език | Не е изградено: по замисъл има един каноничен език | Не е изградено: по замисъл има един каноничен език | Само за справка |

## Модели на взаимодействие

| Поведение | Python | TypeScript | C# | Java | Rust | Go (референтна) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`, нов ID на заявка, непрозрачно обвързано състояние (M7) | Тествано: [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | Тествано: `npm test` се изпълнява `18 test_protocol.py` | Тествано: `18 test_protocol.py` спрямо `solution/dotnet` | Не е изградено: примерът за Java 3.18 е само клиент в URL режим | Не е изградено: няма пример за Rust 3.18; [картата за Rust](cards/rust.md) описва типовете отговори, съвместими с MRTR | Само за справка |
| Неизвестно `resultType` се отхвърля; липсата му означава, че е завършено само за по-ранни партньори (M8) | Тествано: [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Не е изградено | Не е изградено | Тествано: [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) презаписва едно `resultType` | Не е изградено | Само за справка |
| Извличане на данни в URL режим: точно местоназначение, съгласие, без предварително извличане, повторен опит за резултата (m11) | Тествано: [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Не е изградено | Не е изградено | Тествано (съответствие на клиентите): `UrlClientTest` и `parity_check.py` | Не е изградено | Само за справка |
| `subscriptions/listen`: потвърждение, филтриране, повторно слушане, без повторно възпроизвеждане; напредък по потока на извикването (M4, M9) | Тествано: [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Не е изградено: заданието изисква TS или Python | Не е изградено | Не е изградено | Не е изградено | Само за справка |
| Частен кеш между контексти на оторизация; `listChanged` невалидира се еднократно (m5) | Тествано: [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | Тествано: [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Не е изградено | Не е изградено | Не е изградено | Само за справка |

## Разширения

| Поведение | Python | TypeScript | C# | Java | Rust | Go (референтна) |
| --- | --- | --- | --- | --- | --- | --- |
| MCP Apps (Стабилна) с резервен вариант с текст | Не е изградено | Тествано: [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | Не е изградено | Не е изградено | Не е изградено | Само за справка |
| Tasks (Бета): по избор, анкета, `tasks/update`, отмяна, обвързване с повикващия, рестартиране (M6) | Тествано: [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | Не е изградено | Тествано: [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) с `ModelContextProtocol.Extensions.Tasks` | Очаквано неподдържано: съвременният API на Java SDK 2.2.0 не поддържа Tasks | Не е изградено | Само за справка |
| Договаряне на разширението със и без разширението (m1) | Тествано: `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | Не е изградено | Тествано: `SelfTest.cs` | Очаквано неподдържано: няма пример за разширение в Java | Не е изградено | Само за справка |
| Събития (Бета) по избор | Тествано: `test_events.py` | Не е изградено | Не е изградено | Не е изградено | Не е изградено | Само за справка |
| Оторизация, управлявана от предприятието, и идентификационни данни на клиента (Стабилна) | Тествано: [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Тествано: [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts), само основният договор | Не е изградено | Не е изградено | Не е изградено | Само за справка |

## Транспорт, шлюз и оторизация

| Поведение | Python | TypeScript | C# | Java | Rust | Go (референтна) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` съответстват на тялото; `400` с `-32020` (m4) | Тествано: [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | Тествано: [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Не е изградено | Не е изградено | Не е изградено | Само за справка |
| Проектираните заглавки никога не дават оторизация; отказ на обхват и повишаване на нивото на достъп | Тествано: `test_gateway.py` | Тествано: `gateway.test.ts` | Не е изградено | Не е изградено | Не е изградено | Само за справка |
| Контекст за проследяване на W3C през междинния възел (m2) | Тествано: `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Тествано: `gateway.test.ts` | Не е изградено | Не е изградено | Не е изградено | Само за справка |
| RFC 9207 `iss` проверка преди заявката за токен (m7) | Тествано: `test_gateway.py` тестове за повишаване на нивото на достъп; `test_enterprise_auth.py` | Тествано: [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | Не е изградено | Не е изградено | Не е изградено | Само за справка |
| CIMD първо, DCR като резервен вариант за съвместимост (D4, m8) | Тествано: `test_enterprise_auth.py` тестове за регистрация | Тествано: [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | Не е изградено | Не е изградено | Не е изградено | Само за справка |

## Отдалечени наблюдения

На **2026-12-05 в 01:47 UTC**, Python `mcp==2.3.0` наблюдава публичната крайна точка на Microsoft
Learn. Заснетите [данни с дата и стъпките за възпроизвеждане](remote-observations/README.md)
разграничават неуспешна проверка на съвременния протокол от изрично избрана остаряла връзка.

| Отдалечено поведение | Доказателства и състояние |
| --- | --- |
| Юли `server/discover` | Наблюдавано неподдържано: HTTP 200 съдържаше `-32601`. Строгият клиент отказа понижаване на версията; поддръжката през юли не беше установена. |
| Остаряла инициализация и изброяване на каталога | Наблюдавано: отделна връзка договори **2025-06-18** и изброи три публични инструмента. Не беше извикан нито един инструмент. |
| Оторизация, абонаменти, разширения и изпълнение на инструменти | НЕПРОВЕРЕНО: само метаданни; обявените възможности не бяха упражнени. |
| Хоствани крайни точки на Foundry Toolbox | НЕПРОВЕРЕНО: не са използвани крайна точка на проект или идентификационни данни. [3.16](../16-foundry-toolbox/README.md) и [Foundry toolbox 5.x](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) запазват своите уговорки; клиентите им използват локални фикстури в CI. |
| Inspector, VS Code и други интерактивни хостове | НЕПРОВЕРЕНО чрез това наблюдение: то използва клиент на Python SDK, а не тези хостове. |

Локалната проверка `RemoteObservationTests` проверява тези заснети данни, без да се свързва с
Microsoft Learn, включително отрицателно твърдение, което не доказва юлска
поддръжка. Хоствана крайна точка може да се променя независимо от своя SDK или от тези
моментни снимки; не превръщайте наблюдение в гаранция на протокола.

## Как да актуализирате тази страница

1. Добавяйте или променяйте клетка само при тест, който се изпълнява от CI за примера, или при посочено
   основание за НЕПРОВЕРЕНО.
2. Запишете датата и фиксираните версии на SDK, които сте проверили.
3. Ако SDK добави функция, която е била **Очаквано неподдържана**, променете клетката
   само след като тестът премине.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->