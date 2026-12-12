# Упражнение със стар партньор в Rust

> Този урок е насочен към [спецификацията MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Този Cargo проект изпълнява упражнението на урока със стар партньор/и съвременен партньор с
официалния Rust SDK, `rmcp` 3.12.1. Тестовете стартират замразените Python партньори в
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python), свързват се с всеки режим на жизнения цикъл на rmcp и записват
всяко JSON-RPC съобщение. Те доказват коя редакция е била изпълнена, откриват незабелязано
понижаване на версията и разграничават неподдържана функция от неуспешна.
Първо прочетете [урока](../../README.md) и
[картата за миграция към Rust](../../cards/rust.md) .

## Предварителни изисквания

- Rust 1.100.1 (издание 2024, `rust-version = "1.100"`). Пакетът фиксира
  `rmcp = "=3.12.1"`, а `Cargo.lock` е добавен в хранилището, затова винаги подавайте
  `--locked`.
- Python 3.13 в `PATH` като `python`. Партньорите използват само стандартната библиотека,
  така че няма нищо за инсталиране. За да използвате друг интерпретатор, задайте `PYTHON`
  променливата на средата към пътя му.

HTTP тестовете използват транспорта reqwest на rmcp без TLS, така че компилацията не
се нуждае от C компилатор. Във веригата от инструменти Windows GNU следвайте
[бележките за веригата от инструменти Windows GNU](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
от урок 17.

## Стартиране на тестовете

От тази папка:

```powershell
cargo test --locked
```

Очаквайте четири реда с резултати — по един за всеки тестов двоичен файл:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` отнема около 13 секунди, защото `Auto` изчаква 10 секунди
за мълчалив партньор, преди да премине към резервния вариант. Всяко стартиране има ограничение във времето,
така че неработещ партньор ще доведе до неуспешен тест, вместо да го блокира.

## Какво има в проекта

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) съдържа помощните функции. Те отразяват
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` обгръща всеки транспорт на клиент rmcp и записва всяко съобщение във
    `Trace`, в същия `{"dir", "message"}` формат като следите от Python.
  - `connect` извиква `serve_with_lifecycle` вътре в `tokio::time::timeout`.
  - `refuse_downgrade` се проваля, освен ако rmcp не е избрал 2026-07-28.
  - `prove_revision` и `require_modern` определят само по следата коя
    редакция е била изпълнена.
  - `try_tool` и `try_resources` връщат `ok`, `unsupported`, или `failed`.
  - `check_output` проверява `structuredContent` спрямо този на инструмента
    `outputSchema`. Той покрива `type`, `properties`, `required`, както и `items`,
    което е достатъчно за инструмента в този урок. В производствена среда използвайте пълен валидатор на JSON Schema
    .
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) покрива начина, по който `Discover` и `Auto`
  избират редакция.
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) покрива отговорите на Streamable HTTP.
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) покрива неподдържани и неуспешни
  резултати, както и схемата на изхода.

Партньорите са:

| Партньор | Поведение |
| --- | --- |
| `auth_error_peer.py` с `WEATHER_TOKEN=let-me-in` | Строг сървър от 2026-07-28. Той отказва `initialize` с `-32022`. Без токена `get_forecast` връща `-32010`. |
| `legacy_peer.py --discover-error <reply>` | Замразен сървър от 2025-11-25, който поддържа само възможността `tools` . `<reply>` определя как отговаря `server/discover`. |
| `broken_peer.py --mode silent` | Чете заявки и никога не отговаря. |
| `http_peer.py --discover-status <status>` | Замразен сървър Streamable HTTP от 2025-11-25, който отговаря `server/discover` с `<status>`. |

## Какво доказва всеки тест

| Тест | Какво доказва | Правило на спецификацията |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` избира 2026-07-28. По мрежата се предава `server/discover`, `tools/list`, `tools/call`, без `initialize`. `get_forecast` връща `structuredContent` което съответства на неговата `outputSchema`, а `require_modern` приема следата. | Клиент, поддържащ две епохи "**ТРЯБВА** да направи сондиране с `server/discover` преди да изпрати каквато и да е друга заявка" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | Срещу `-32601`, `-32602`, а `-32000`, `Discover` връща грешката на партньора, след като изпрати само `server/discover`. `Auto` изпраща `initialize` при 2025-11-25 и избира 2025-11-25, а `refuse_downgrade` я улавя. Резултат `{}` спира и двата режима с `ExpectedInitResult`. Срещу съвременния партньор `Auto` също избира 2026-07-28. | „Резервният вариант **НЕ ТРЯБВА** да зависи от един конкретен код на грешка“ ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). Клиент, поддържащ само съвременната версия, се проваля срещу стар сървър: „При stdio клиентите **ТРЯБВА** първо да изпратят `server/discover` за предвидим отказ; след това клиентът показва на потребителя приложима грешка“ ([на версиите](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | Без `legacy_version`, резервният вариант `initialize` заявява 2026-07-28 — `ClientConfig` версия. Старият партньор все пак отговаря с 2025-11-25. | Поведение на SDK. Вижте [картата](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | Проверката на следата отхвърля следа от 2025-11-25, въпреки че извикването на инструмента е успешно. Неуспешно извикване `Discover` оставя следа, която не е доказана, и проверката също я отхвърля. | Същото правило за версиите: покажете приложима грешка, не продължавайте незабелязано. |
| `silent_peers_are_bounded` | `Auto` преминава към резервния вариант след 10 секунди мълчание. `Discover` никога не връща резултат самостоятелно, затова ограничението на извикващия (тук 3 секунди) го прекратява. След като `Auto` премине към резервния вариант, той изчаква `initialize` без собствено ограничение, така че неотговарящ партньор се прекратява само от ограничението на извикващия (тук 13 секунди). | Партньор, който „не отговаря в рамките на разумен период“, е стар ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | 401 или 403 при `server/discover` спира и двата режима, като показва `WWW-Authenticate` предизвикателството от `auth_challenge()`. Нито един от тях не изпраща `initialize`. | 401 и 403 са резултат от [упълномощаването](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), а не от версиите, затова не са доказателство за епохата (Политика на урока). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp преобразува празен 400 в `-32600`. `Discover` го връща; `Auto` преминава към резервния вариант 2025-11-25. | Клиент, поддържащ две епохи "**МОЖЕ** да установи коя епоха поддържа сървърът, като първо опита съвременна заявка. При `400 Bad Request`, клиентът **ТРЯБВА** да провери тялото на отговора, преди да премине към резервния вариант“ ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | Старият партньор няма възможност `resources` и няма инструмент `get_alerts` . И двете са `unsupported`, а в предаваните данни няма `resources/list` и има само един `tools/call`, за `get_forecast`. | И двете страни **ТРЯБВА** „да използват само възможности, за които е било успешно договорено“ ([жизнен цикъл от 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | Без токена `get_forecast` връща `-32010`. Резултатът е `failed`, клиентът остава на 2026-07-28 и нищо не изпраща `initialize`, и в двата режима. | Епохата се определя единствено чрез сондирането. Неуспешно извикване означава, че проверката не е извършена (Политика на урока). |
| `a_guarded_discover_fails_both_modes` | Когато партньорът откаже `server/discover` с `-32010`, `Discover` връща `-32010`. `Auto` третира това като стара версия, изпраща `initialize`и връща `LegacyFallbackFailed` с `-32010` и строгият партньор `-32022`. | Всичко, което не е разпозната съвременна грешка, „идентифицира сървър като стар“ ([на версиите](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). Политиката на урока не преминава към резервния вариант при грешка с разрешенията; в Rust използвайте `Discover` за това. |
| `output_that_breaks_the_schema_is_a_failure` | При `--bad-output`, функцията `call_tool` на rmcp връща невалидния `structuredContent` като успех. `try_tool` съобщава `failed`, и в двете епохи. | „Сървърите **ТРЯБВА** да предоставят структурирани резултати, съответстващи на тази схема. Клиентите **ТРЯБВА** да валидират структурираните резултати спрямо тази схема“ ([инструменти](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Двата модулни теста в `src/lib.rs` проверяват `check_output` и че
`prove_revision` отбелязва заявка без версията 2026-07-28 `_meta` .

## Какво прави rmcp и какво не прави

Наблюдавахме следното поведение в rmcp 3.12.1. Редовете от изходния код са посочени в
[картата за миграция към Rust](../../cards/rust.md).

- `Discover` никога не преминава към резервния вариант. Връща грешката на партньора и няма собствено
  ограничение за изчакване.
- `Auto` преминава към резервния вариант при всяка грешка JSON-RPC при сондирането, освен при съвременните
  грешки `-32022`, `-32021`, и `-32020`. Тестовете го показват при `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP), както и при `-32010`. Той също преминава към резервния вариант след
  10 секунди мълчание. Това ограничение за изчакване не може да се конфигурира.
- След като `Auto` премине към резервния вариант, заявката `initialize` няма ограничение за изчакване. Обвийте
  стартирането в `tokio::time::timeout` и в двата режима.
- Успешен отговор, който не е `DiscoverResult`, например `{}`, спира и двата режима
  с `ExpectedInitResult`. Таблицата за stdio в урока определя този отговор като стар, затова
  не преминава към резервния вариант там, където урокът казва, че може. `Auto` не преминава към резервния вариант там, където урокът казва, че може.
- При HTTP 401 или 403 остава транспортна грешка, затова `Auto` не
  понижава версията. `auth_challenge()` връща стойността `WWW-Authenticate` и за двете,
  но `is_authorization_required()` е `true` само за 401.
- rmcp не проверява `structuredContent` спрямо `outputSchema` на клиента. Валидирайте го сами, както прави
  . `try_tool` го прави.

## НЕПОТВЪРДЕНО

- **Други платформи.** Изпълнихме тестовете само в Windows с веригата от инструменти
  `x86_64-pc-windows-gnu` . Компилациите за Linux, macOS и MSVC не бяха
  изпълнени.
- **Форматиране и lint проверки.** `rustfmt` и `clippy` не бяха инсталирани във
  веригата от инструменти за проверка, затова `cargo fmt --check` и `cargo clippy` не бяха
  изпълнени.
- **Не е обхванато.** Тестовете не проверяват `-32022` повторен опит,
  `-32020` нито `-32021` кръговете MRTR при сондирането `input_required` или разширението
  Tasks. В този урок няма замразен партньор, който да генерира такива отговори.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->