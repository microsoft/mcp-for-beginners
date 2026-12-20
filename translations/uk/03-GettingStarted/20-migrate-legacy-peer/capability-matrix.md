# Матриця можливостей: що доводить кожна мова

У цьому уроці використовується [специфікація MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

На цій сторінці показано, які `2026-07-28` поведінкові аспекти цей курс підтверджує в кожній
мові та як саме. Кожна клітинка має одне з таких значень:

- **Перевірено**: тест у зразковому CI перевіряє цю поведінку та завершується помилкою з
  належної причини. У клітинці вказано назву тесту.
- **Очікувано не підтримується**: у закріпленій версії SDK цієї функції немає. Це
  відоме обмеження, а не помилка.
- **Не реалізовано**: у курсі немає прикладу для цієї пари. У клітинці вказано
  причину.
- **НЕ ПЕРЕВІРЕНО**: є приклад або фрагмент коду, але жоден тест у цьому репозиторії
  не виконує цю поведінку. У клітинці вказано причину.

Go наведено лише для довідки. У курсі немає навчального треку Go, тому жодну клітинку Go не
оцінено. Див. примітки щодо [Go та Ruby](cards/reference-go-ruby.md).

Востаннє перевірено 2026-12-05 за закріпленими версіями в [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0, TypeScript 2.4.0 з адаптером Node 2.1.2, C# 2.4.1, Java
2.2.0 та Rust `rmcp` 3.12.1. Усі клітинки зі статусом «Перевірено» успішно пройшли локальний запуск зразкового CI
2026-12-04 і 2026-12-05.

> [!IMPORTANT]
> Ця матриця не гарантує підтримку кожної функції. У сучасному API Java 2.2.0 немає підтримки Tasks
> два розміщені у хмарі кінцеві вузли Foundry не підтверджують версію протоколу, а
> у курсі немає модуля Go. Повторно перевіряйте цю сторінку лише для позначеної стабільної
> версії MCP.

## Основний протокол

| Поведінка | Python | TypeScript | C# | Java | Rust | Go (довідково) |
| --- | --- | --- | --- | --- | --- | --- |
| Спільний дев’ятиетапний запис обміну протоколом: виявлення, `_meta`, `-32022`, `tools/list` перший сучасний запит, ідентифікація необов’язкова | Перевірено: [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) для `solution/python` | Перевірено: `npm test` виконується `test_transcript.py` для `solution/typescript` | Перевірено: `test_transcript.py` для `solution/dotnet` | Перевірено: `test_transcript.py` для `solution/java` | Перевірено: `test_transcript.py` для `solution/rust` | Лише для довідки |
| Безстанні дескриптори прив’язано до викликувача на всіх репліках (M1) | Перевірено: [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | Перевірено: той самий сценарій через `npm test` | Перевірено: той самий сценарій для `solution/dotnet` | Перевірено: `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | Перевірено: `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | Лише для довідки |
| Перевірка версії для кожного запиту через stdio (M2) | Перевірено: `17 test_protocol.py` | Перевірено з позначеним обхідним рішенням: SDK 2.4.0 `serveStdio` перевіряє лише перший запит. Див. картку [TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | Перевірено: `17 test_protocol.py` | Перевірено: `17 test_protocol.py` | Перевірено: `17 test_protocol.py` | Лише для довідки |
| Клієнт SDK фіксує версію протоколу (`ProtocolVersion`, структурований результат, який може бути null, анотований вміст) | Перевірено: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | Перевірено: [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | Перевірено: [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | НЕ ПЕРЕВІРЕНО: у картці Java показано сучасний клієнт, але тести є лише для сервера й клієнта URL | Перевірено: `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | Лише для довідки |
| Перехід на старий вузол, захист від непомітного зниження версії, розрізнення непідтримуваного та невдалого (урок 3.20) | Перевірено: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py), 25 тестів, зокрема перевірки датованих віддалених свідчень | Перевірено: [`solution/typescript`](solution/typescript/README.md), 30 `node --test` випадки, зокрема помилка дозволу, що не спричиняє зниження версії, і помилковий `structuredContent` | Перевірено: [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`, 7 перевірок; SDK переходить на запасний варіант після помилки перевірки `-32010` stdio, тому лабораторна обгортка відхиляє його | Перевірено: [`solution/java`](solution/java/README.md), 19 тестів JUnit для сучасного API SDK 2.2.0; автоматичного переходу на запасний варіант немає, тому зниження версії вимагає явного дозволу, а суворий клієнт чітко повідомляє про помилку | Перевірено: [`solution/rust`](solution/rust/README.md), 13 `cargo test` випадки; `Discover` відхиляє `-32010`, `Auto` переходить на запасний варіант | Лише для довідки |
| Відповідність вимогам upstream, `0.2.0-alpha.12` у `c37eec8` | Перевірено: 32 обов’язкові сценарії клієнта SDK і негативні контрольні перевірки для обох ролей у [`conformance.yml`](../../../../.github/workflows/conformance.yml). Еталонний тестовий набір проходить 37/37 обов’язкових сценаріїв сервера без еталонної бази; це не засвідчує відповідність канонічного сервера кошика, для якого залишено 29 перевірок із позначкою `not implemented in lesson scope`. [Один тестовий макет клієнта явно належить до застарілої версії](../../.github/conformance/README.md#sdk-client-and-negative-client) | Не реалізовано: за задумом передбачено одну канонічну мову | Не реалізовано: за задумом передбачено одну канонічну мову | Не реалізовано: за задумом передбачено одну канонічну мову | Не реалізовано: за задумом передбачено одну канонічну мову | Лише для довідки |

## Шаблони взаємодії

| Поведінка | Python | TypeScript | C# | Java | Rust | Go (довідково) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`, новий ідентифікатор запиту, непрозорий прив’язаний стан (M7) | Перевірено: [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | Перевірено: `npm test` виконується `18 test_protocol.py` | Перевірено: `18 test_protocol.py` для `solution/dotnet` | Не реалізовано: приклад Java 3.18 — лише клієнт у режимі URL | Не реалізовано: прикладу Rust 3.18 немає; [у картці Rust](cards/rust.md) названо типи відповідей із підтримкою MRTR | Лише для довідки |
| Невідоме `resultType` відхиляється; відсутність означає завершення лише для старіших вузлів (M8) | Перевірено: [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Не реалізовано | Не реалізовано | Перевірено: [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) переписує один `resultType` | Не реалізовано | Лише для довідки |
| Отримання даних у режимі URL: точна адреса призначення, згода, без попереднього завантаження, повторна спроба для отримання результату (m11) | Перевірено: [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Не реалізовано | Не реалізовано | Перевірено (паритет клієнтів): `UrlClientTest` і `parity_check.py` | Не реалізовано | Лише для довідки |
| `subscriptions/listen`: підтвердження, фільтр, повторне прослуховування, без повторного відтворення; перебіг виконання в потоці виклику (M4, M9) | Перевірено: [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Не реалізовано: запит вимагає TS або Python | Не реалізовано | Не реалізовано | Не реалізовано | Лише для довідки |
| Приватний кеш у різних контекстах авторизації; `listChanged` одноразове анулювання (m5) | Перевірено: [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | Перевірено: [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Не реалізовано | Не реалізовано | Не реалізовано | Лише для довідки |

## Розширення

| Поведінка | Python | TypeScript | C# | Java | Rust | Go (довідково) |
| --- | --- | --- | --- | --- | --- | --- |
| Програми MCP (Стабільний) із текстовим запасним варіантом | Не реалізовано | Перевірено: [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | Не реалізовано | Не реалізовано | Не реалізовано | Лише для довідки |
| Tasks (Бета): явне ввімкнення, опитування, `tasks/update`, скасування, прив’язка до викликувача, перезапуск (M6) | Перевірено: [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | Не реалізовано | Перевірено: [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) за допомогою `ModelContextProtocol.Extensions.Tasks` | Очікувано не підтримується: у сучасному API Java SDK 2.2.0 немає Tasks | Не реалізовано | Лише для довідки |
| Узгодження розширень із розширенням і без нього (m1) | Перевірено: `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | Не реалізовано | Перевірено: `SelfTest.cs` | Очікувано не підтримується: жоден приклад розширення для Java не перевіряє | Не реалізовано | Лише для довідки |
| Події (Бета) необов’язковий | Перевірено: `test_events.py` | Не реалізовано | Не реалізовано | Не реалізовано | Не реалізовано | Лише для довідки |
| Авторизація під керуванням підприємства та облікові дані клієнта (Стабільний) | Перевірено: [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Перевірено: [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts), лише основний контракт | Не реалізовано | Не реалізовано | Не реалізовано | Лише для довідки |

## Транспорт, шлюз та авторизація

| Поведінка | Python | TypeScript | C# | Java | Rust | Go (довідково) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` збігаються з тілом; `400` з `-32020` (m4) | Перевірено: [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | Перевірено: [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Не реалізовано | Не реалізовано | Не реалізовано | Лише для довідки |
| Спроєктовані заголовки не надають авторизації; відмова в дозволі та підвищення рівня | Перевірено: `test_gateway.py` | Перевірено: `gateway.test.ts` | Не реалізовано | Не реалізовано | Не реалізовано | Лише для довідки |
| Контекст трасування W3C через проміжний вузол (m2) | Перевірено: `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Перевірено: `gateway.test.ts` | Не реалізовано | Не реалізовано | Не реалізовано | Лише для довідки |
| RFC 9207 `iss` перевірка перед запитом токена (m7) | Перевірено: `test_gateway.py` тести підвищення рівня; `test_enterprise_auth.py` | Перевірено: [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | Не реалізовано | Не реалізовано | Не реалізовано | Лише для довідки |
| Спочатку CIMD, DCR як запасний варіант для сумісності (D4, m8) | Перевірено: `test_enterprise_auth.py` тести реєстрації | Перевірено: [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | Не реалізовано | Не реалізовано | Не реалізовано | Лише для довідки |

## Віддалені спостереження

На **2026-12-05 о 01:47 UTC**, Python `mcp==2.3.0` спостерігав загальнодоступну кінцеву точку Microsoft
Learn. Датовані [знімки та відтворення](remote-observations/README.md)
дають змогу відрізнити невдалу сучасну перевірку від явно вибраного застарілого з’єднання.

| Віддалена поведінка | Свідчення та статус |
| --- | --- |
| Липень `server/discover` | Виявлено непідтримувану поведінку: HTTP 200 містив `-32601`. Суворий клієнт відхилив зниження версії; підтримку в липні не встановлено. |
| Застаріла ініціалізація та перегляд каталогу | Виявлено: окреме з’єднання узгодило **2025-06-18** і показало три загальнодоступні інструменти. Викликів інструментів не було. |
| Авторизація, підписки, розширення та виконання інструментів | НЕ ПЕРЕВІРЕНО: лише метадані; оголошені можливості не перевірялися. |
| Розміщені у хмарі кінцеві точки Foundry Toolbox | НЕ ПЕРЕВІРЕНО: кінцеву точку проєкту та облікові дані не використовували. [3.16](../16-foundry-toolbox/README.md) і [Foundry Toolbox 5.x](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) залишаються з наведеними застереженнями; у CI їхні клієнти використовують локальні тестові дані. |
| Inspector, VS Code та інші інтерактивні хости | НЕ ПЕРЕВІРЕНО цим спостереженням: використовується клієнт Python SDK, а не ці хости. |

Локальна команда `RemoteObservationTests` перевіряє ці знімки без підключення до
Microsoft Learn, включно з негативним твердженням, яке не доводить підтримку станом на липень
підтримку. Розміщена кінцева точка може змінюватися незалежно від її SDK чи цих
знімків; не перетворюйте спостереження на гарантію протоколу.

## Як оновлювати цю сторінку

1. Додавайте або змінюйте клітинку лише разом із тестом, який запускає CI зразка, або із зазначеною
   причиною UNVERIFIED.
2. Зафіксуйте дату та закріплені версії SDK, які ви перевірили.
3. Якщо SDK додає функцію, яка була **очікувано непідтримуваною**, змініть клітинку
   лише після успішного проходження тесту.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->