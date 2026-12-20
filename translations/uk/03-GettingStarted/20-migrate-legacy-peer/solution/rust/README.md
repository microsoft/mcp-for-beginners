# Вправа зі старим вузлом у Rust

> У цьому уроці використовується [специфікація MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Цей проєкт Cargo запускає вправу уроку зі старим вузлом/і сучасним вузлом за допомогою
офіційного SDK Rust, `rmcp` 3.12.1. Тести запускають зафіксовані вузли Python у
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python), підключаються в кожному режимі життєвого циклу rmcp і записують
кожне повідомлення JSON-RPC. Вони підтверджують, яка версія специфікації використовувалася, виявляють непомітне
повернення до старої версії та окремо повідомляють про непідттримувану функцію й невдалий виклик.
Спершу прочитайте [урок](../../README.md) і
[картку міграції на Rust](../../cards/rust.md) .

## Передумови

- Rust 1.100.1 (редакція 2024 року, `rust-version = "1.100"`). У crate зафіксовано версію
  `rmcp = "=3.12.1"`, і цей файл додано до системи керування версіями, тому завжди передавайте `Cargo.lock` , який додано до системи керування версіями, тож завжди передавайте
  `--locked`.
- Python 3.13 у `PATH` як `python`. Вузли використовують лише стандартну бібліотеку,
  тому нічого встановлювати не потрібно. Щоб використовувати інший інтерпретатор, задайте змінну середовища `PYTHON`
  зі шляхом до нього.

Для HTTP-тестів використовується транспорт reqwest у rmcp без TLS, тому для збирання не
потрібен компілятор C. Для інструментарію Windows GNU дотримуйтеся
[приміток щодо інструментарію Windows GNU](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
з уроку 17.

## Запуск тестів

У цій теці виконайте:

```powershell
cargo test --locked
```

Очікуйте чотири рядки результатів — по одному для кожного тестового бінарного файла:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` виконується приблизно 13 секунд, оскільки `Auto` чекає 10 секунд
на мовчазну відповідь вузла, перш ніж перейти до резервного режиму. Кожен запуск обмежено в часі,
тому несправний вузол призведе до помилки тесту, а не до зависання.

## Що містить проєкт

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) містить допоміжні засоби. Вони віддзеркалюють
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` обгортає будь-який транспорт клієнта rmcp і записує кожне повідомлення у
    `Trace`, у тому самому `{"dir", "message"}` форматі, що й трасування Python.
  - `connect` викликає `serve_with_lifecycle` у `tokio::time::timeout`.
  - `refuse_downgrade` завершується помилкою, якщо rmcp не вибрав 2026-07-28.
  - `prove_revision` і `require_modern` дають змогу визначити лише за трасуванням, яка
    версія специфікації використовувалася.
  - `try_tool` і `try_resources` повертають `ok`, `unsupported`, або `failed`.
  - `check_output` перевіряє `structuredContent` за схемою інструмента
    `outputSchema`. Вона охоплює `type`, `properties`, `required`, а цього достатньо для інструмента цього уроку. У виробничому середовищі використовуйте повноцінний валідатор JSON Schema `items`,
    для цього інструмента уроку. У виробничому середовищі використовуйте повноцінний валідатор JSON Schema
    .
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) розглядає, як `Discover` і `Auto`
  вибирають версію специфікації.
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) розглядає відповіді Streamable HTTP.
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) розглядає непідтримувані й невдалі
  результати та схему виводу.

Вузли:

| Вузол | Поведінка |
| --- | --- |
| `auth_error_peer.py` з `WEATHER_TOKEN=let-me-in` | Суворий сервер 2026-07-28. Він відхиляє `initialize` з `-32022`. Без токена `get_forecast` повертає `-32010`. |
| `legacy_peer.py --discover-error <reply>` | Зафіксований сервер 2025-11-25, який має лише `tools` можливість. `<reply>` визначає, як він відповідає `server/discover`. |
| `broken_peer.py --mode silent` | Читає запити й ніколи не відповідає. |
| `http_peer.py --discover-status <status>` | Зафіксований сервер Streamable HTTP 2025-11-25, який відповідає `server/discover` з `<status>`. |

## Що доводить кожен тест

| Тест | Що він доводить | Правило специфікації |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` вибирає 2026-07-28. У протоколі передається `server/discover`, `tools/list`, `tools/call`, без `initialize`. `get_forecast` повертає `structuredContent` що відповідає його `outputSchema`, і `require_modern` приймає трасування. | Клієнт для двох поколінь "**СЛІД** перевірити доступність за допомогою `server/discover` перед надсиланням будь-якого іншого запиту» ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | Для `-32601`, `-32602`, і `-32000`, `Discover` повертає помилку вузла після надсилання лише `server/discover`. `Auto` надсилає `initialize` з версією 2025-11-25 і вибирає 2025-11-25, а `refuse_downgrade` перехоплює її. Результат `{}` зупиняє обидва режими з `ExpectedInitResult`. Для сучасного вузла `Auto` також вибирає 2026-07-28. | «Резервний режим **НЕ ПОВИНЕН** залежати від одного конкретного коду помилки» ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). Клієнт, що підтримує лише сучасну версію, не працює зі старим сервером: «У stdio клієнти **СЛІД** спершу надсилати `server/discover` для детермінованої помилки; потім клієнт показує користувачеві дієву помилку» ([керуванням версіями](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | Без `legacy_version`, резервний режим `initialize` запитує версію 2026-07-28, `ClientConfig` версію. Старий вузол усе одно відповідає версією 2025-11-25. | поведінка SDK. Див. [картку](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | Захист трасування відхиляє трасування 2025-11-25, навіть якщо виклик інструмента спрацював. Невдалий виклик `Discover` залишає трасування без підтвердження, і захист також його відхиляє. | Те саме правило керування версіями: показати дієву помилку, а не мовчки продовжувати. |
| `silent_peers_are_bounded` | `Auto` переходить до резервного режиму після 10 секунд без відповіді. `Discover` самостійно не повертає результат, тому обмеження часу виклику (тут — 3 секунди) зупиняє його. Після того як `Auto` переходить до резервного режиму, він чекає на `initialize` без власного обмеження часу, тому несправний вузол зупиняється лише за обмеженням часу виклику (тут — 13 секунд). | Вузол, який «не відповідає протягом розумного часу», є старим ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | Код 401 або 403 для `server/discover` зупиняє обидва режими, а `WWW-Authenticate` виклик автентифікації від `auth_challenge()`. Жоден із них не надсилає `initialize`. | Коди 401 і 403 надходять через [авторизацію](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), а не через керування версіями, тому вони не свідчать про покоління специфікації (політика уроку). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp перетворює порожню відповідь 400 на `-32600`. `Discover` повертає її; `Auto` переходить до резервного режиму з версією 2025-11-25. | Клієнт для двох поколінь "**МОЖЕ** визначити покоління сервера, спершу спробувавши сучасний запит. Для `400 Bad Request`, клієнту **СЛІД** перевірити тіло відповіді, перш ніж переходити до резервного режиму» ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | Старий вузол не має `resources` можливості й не має `get_alerts` інструмента. Обидва ці випадки `unsupported`відсутні, а в протоколі немає `resources/list` і лише одного `tools/call`, для `get_forecast`. | Обидві сторони **ПОВИННІ** «Використовувати лише ті можливості, щодо яких успішно домовилися» ([життєвий цикл 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | Без токена `get_forecast` повертає `-32010`. Результат `failed`, клієнт залишається на версії 2026-07-28, і нічого не надсилає `initialize`, в обох режимах. | Покоління специфікації визначає лише перевірка доступності. Невдалий виклик — це помилка, яку потрібно дослідити (політика уроку). |
| `a_guarded_discover_fails_both_modes` | Коли вузол відхиляє `server/discover` з `-32010`, `Discover` повертає `-32010`. `Auto` трактує це як стару версію, надсилає `initialize`і повертає `LegacyFallbackFailed` з `-32010` і помилкою суворого вузла `-32022`. | Будь-що, крім розпізнаної сучасної помилки, «вказує на старий сервер» ([керуванням версіями](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). Політика уроку не переходить до резервного режиму в разі помилки дозволу; у Rust використовуйте `Discover` для цього. |
| `output_that_breaks_the_schema_is_a_failure` | З `--bad-output`, rmcp `call_tool` повертає некоректне `structuredContent` як успішний результат. `try_tool` повідомляє про `failed`, для обох поколінь. | «Сервери **ПОВИННІ** надавати структуровані результати, що відповідають цій схемі. Клієнтам **СЛІД** перевіряти структуровані результати на відповідність цій схемі» ([інструментів](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Два модульні тести в `src/lib.rs` перевіряють `check_output` і те, що
`prove_revision` позначає запит без версії 2026-07-28 `_meta` .

## Що rmcp робить і чого не робить

Ми спостерігали таку поведінку в rmcp 3.12.1. Рядки вихідного коду наведено в
[картці міграції на Rust](../../cards/rust.md).

- `Discover` ніколи не переходить до резервного режиму. Він повертає помилку вузла й не має власного
  обмеження часу.
- `Auto` переходить до резервного режиму в разі будь-якої помилки JSON-RPC під час перевірки, крім сучасних
  помилок `-32022`, `-32021`, і `-32020`. Тести демонструють це для `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP), а також `-32010`. Також він переходить до резервного режиму після
  10 секунд без відповіді. Це обмеження часу неможливо налаштувати.
- Після того як `Auto` переходить до резервного режиму, `initialize` запит не має обмеження часу. Обгорніть
  запуск у `tokio::time::timeout` в обох режимах.
- Успішна відповідь, яка не є `DiscoverResult`, наприклад `{}`, зупиняє обидва режими
  з `ExpectedInitResult`. Таблиця stdio в уроці визначає цю відповідь як
  стару, тому `Auto` не переходить до резервного режиму в ситуаціях, коли, згідно з уроком, може це зробити.
- Для HTTP коди 401 і 403 залишаються помилками транспорту, тому `Auto` не
  повертається до старої версії. `auth_challenge()` повертає `WWW-Authenticate` значення для обох випадків,
  але `is_authorization_required()` лише для 401. `true` лише для 401.
- rmcp не перевіряє `structuredContent` на відповідність `outputSchema` на
  клієнті. Перевіряйте її самостійно, як це робить `try_tool` .

## НЕ ПЕРЕВІРЕНО

- **Інші платформи.** Ми запускали тести лише у Windows з інструментарієм
  `x86_64-pc-windows-gnu` . Збирання для Linux, macOS і MSVC не
  виконувалися.
- **Форматування та лінтери.** `rustfmt` і `clippy` не були встановлені в
  інструментарії для перевірки, тому `cargo fmt --check` і `cargo clippy` не
  запускалися.
- **Не охоплено.** Тести не перевіряють `-32022` повторну спробу,
  `-32020` або `-32021` раунди MRTR під час перевірки доступності `input_required` , а також розширення
  Tasks. Жоден зафіксований вузол у цьому уроці не формує таких відповідей.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->