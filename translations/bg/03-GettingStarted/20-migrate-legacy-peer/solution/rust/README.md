# Упражнение със стар peer в Rust

> Този урок е насочен към [спецификацията на MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Този Cargo проект изпълнява упражнението на урока със стар peer/упражнението със съвременен peer чрез
официалния Rust SDK, `rmcp` 3.12.1. Тестовете стартират замразените Python peer-и в
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python), свързват се с всеки режим на жизнения цикъл на rmcp и записват
всяко JSON-RPC съобщение. Те доказват коя ревизия е била изпълнена, се провалят при тихо
връщане към по-стара версия и отчитат неподдържана функционалност по различен начин от неуспешна.
Първо прочетете [урока](../../README.md) и
[картата за миграция към Rust](../../cards/rust.md) .

## Предварителни изисквания

- Rust 1.100.1 (издание 2024, `rust-version = "1.100"`). Crate-ът фиксира
  `rmcp = "=3.12.1"`, а `Cargo.lock` е включен в хранилището, затова винаги подавайте
  `--locked`.
- Python 3.13 на `PATH` като `python`. Peer-ите използват само стандартната библиотека,
  така че няма нужда да инсталирате нищо. За да използвате друг интерпретатор, задайте `PYTHON`
  променливата на средата да сочи към неговия път.

HTTP тестовете използват транспорта reqwest на rmcp без TLS, така че компилацията не
изисква C компилатор. При Windows GNU toolchain следвайте
[бележките за Windows GNU toolchain](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
от урок 17.

## Изпълнение на тестовете

От тази папка:

```powershell
cargo test --locked
```

Очаквайте четири реда с резултати — по един за всеки тестов бинарен файл:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` отнема около 13 секунди, защото `Auto` изчаква 10 секунди
peer, който не отговаря, преди да премине към резервния вариант. Всяко стартиране е ограничено във времето,
така че дефектен peer проваля тест, вместо да го блокира.

## Съдържание на проекта

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) съдържа помощните функции. Те отразяват
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` обвива всеки клиентски транспорт на rmcp и записва всяко съобщение във
    `Trace`, в същия `{"dir", "message"}` формат като следите от Python.
  - `connect` извиква `serve_with_lifecycle` вътре в `tokio::time::timeout`.
  - `refuse_downgrade` се проваля, освен ако rmcp не е избрал 2026-07-28.
  - `prove_revision` и `require_modern` определят само по следата коя
    ревизия е била изпълнена.
  - `try_tool` и `try_resources` връщат `ok`, `unsupported`, или `failed`.
  - `check_output` проверява `structuredContent` спрямо това на инструмента
    `outputSchema`. Покрива `type`, `properties`, `required`, а `items`,
    което е достатъчно за инструмента в този урок. В продукционна среда използвайте пълен валидатор на JSON Schema
    .
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) обхваща как `Discover` и `Auto`
  избират ревизия.
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) обхваща отговорите чрез Streamable HTTP.
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) обхваща неподдържани и неуспешни
  резултати и схемата на изхода.

Peer-ите са:

| Peer | Поведение |
| --- | --- |
| `auth_error_peer.py` с `WEATHER_TOKEN=let-me-in` | Строг сървър за 2026-07-28. Той отказва `initialize` с `-32022`. Без токена `get_forecast` връща `-32010`. |
| `legacy_peer.py --discover-error <reply>` | Замразен сървър от 2025-11-25 само с възможността `tools` . `<reply>` определя как отговаря `server/discover`. |
| `broken_peer.py --mode silent` | Чете заявки и никога не отговаря. |
| `http_peer.py --discover-status <status>` | Замразен Streamable HTTP сървър от 2025-11-25, който отговаря `server/discover` с `<status>`. |

## Какво доказва всеки тест

| Тест | Какво доказва | Правило на спецификацията |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` избира 2026-07-28. По мрежата се предава `server/discover`, `tools/list`, `tools/call`, без `initialize`. `get_forecast` връща `structuredContent` което съответства на неговото `outputSchema`, а `require_modern` приема следата. | Клиент, съвместим с двете епохи "**ТРЯБВА** да провери с `server/discover` преди да изпрати каквато и да е друга заявка“ ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | Срещу `-32601`, `-32602`, а `-32000`, `Discover` връща грешката на peer-а, след като изпрати само `server/discover`. `Auto` изпраща `initialize` при 2025-11-25 и избира 2025-11-25, а `refuse_downgrade` я улавя. Резултат `{}` прекратява и двата режима с `ExpectedInitResult`. Срещу съвременния peer `Auto` също избира 2026-07-28. | „Резервният вариант **НЕ ТРЯБВА** да зависи от конкретен код за грешка“ ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). Клиент, поддържащ само съвременната версия, се проваля при стар сървър: „При stdio клиентите **ТРЯБВА** първо да изпратят `server/discover` за да се провалят детерминистично; след това клиентът показва на потребителя практична грешка“ ([версиониране](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | Без `legacy_version`, резервният вариант `initialize` заявява 2026-07-28 — `ClientConfig` версията. Старият peer все пак отговаря с 2025-11-25. | поведение на SDK. Вижте [картата](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | Проверката на следата отхвърля следа от 2025-11-25, дори ако извикването на инструмента е било успешно. Неуспешно `Discover` оставя недоказана следа, която проверката също отхвърля. | Същото правило за версиониране: покажете практична грешка, не продължавайте незабелязано. |
| `silent_peers_are_bounded` | `Auto` преминава към резервния вариант след 10 секунди без отговор. `Discover` никога не се връща самостоятелно, затова ограничението на извикващия (тук е 3 секунди) го прекратява. След като `Auto` премине към резервния вариант, изчаква `initialize` без собствено ограничение, така че неотговарящ peer се прекратява само от ограничението на извикващия (тук е 13 секунди). | Peer, който „не отговаря в рамките на разумно време“, е стар ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | Отговор 401 или 403 при `server/discover` прекратява и двата режима с грешката `WWW-Authenticate` от `auth_challenge()`. Нито един от тях не изпраща `initialize`. | 401 и 403 са резултат от [упълномощаване](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), а не от версиониране, затова не са доказателство за епохата (правило на урока). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp преобразува празен отговор 400 в `-32600`. `Discover` го връща; `Auto` преминава към резервния вариант 2025-11-25. | Клиент, съвместим с двете епохи "**МОЖЕ** да определи коя епоха използва сървърът, като първо опита съвременна заявка. При `400 Bad Request`, клиентът **ТРЯБВА** да провери тялото на отговора, преди да премине към резервния вариант“ ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | Старият peer няма `resources` възможност и няма `get_alerts` инструмент. И двете са `unsupported`, а по мрежата не се предава `resources/list` и има само едно `tools/call`, за `get_forecast`. | И двете страни **ТРЯБВА** „Да използват само възможности, договорени успешно“ ([жизнен цикъл от 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | Без токена `get_forecast` връща `-32010`. Резултатът е `failed`, клиентът остава на 2026-07-28 и нищо не изпраща `initialize`, и в двата режима. | Епохата се определя само от проверката. Неуспешното извикване означава, че проверката не е приключила (правило на урока). |
| `a_guarded_discover_fails_both_modes` | Когато peer-ът откаже `server/discover` с `-32010`, `Discover` връща `-32010`. `Auto` го приема за стар, изпраща `initialize`и връща `LegacyFallbackFailed` с `-32010` и строгият peer-ов `-32022`. | Всичко освен разпозната съвременна грешка „идентифицира стар сървър“ ([версиониране](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). Правилото на урока не преминава към резервния вариант при грешка с разрешенията; в Rust използвайте `Discover` за тази цел. |
| `output_that_breaks_the_schema_is_a_failure` | При `--bad-output`, функцията на rmcp `call_tool` връща невалидното `structuredContent` като успех. `try_tool` отчита `failed`, и в двете епохи. | „Сървърите **ТРЯБВА** да предоставят структурирани резултати, съответстващи на тази схема. Клиентите **ТРЯБВА** да валидират структурираните резултати спрямо тази схема“ ([инструменти](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Двата модулни теста в `src/lib.rs` проверяват `check_output` и че
`prove_revision` маркира заявка без версията 2026-07-28 `_meta` .

## Какво прави и какво не прави rmcp

Наблюдавахме следното поведение в rmcp 3.12.1. Редовете в изходния код са посочени в
[картата за миграция към Rust](../../cards/rust.md).

- `Discover` никога не преминава към резервния вариант. Връща грешката на peer-а и няма собствено
  ограничение във времето.
- `Auto` преминава към резервния вариант при всяка JSON-RPC грешка на проверката, освен при съвременните
  грешки `-32022`, `-32021`, и `-32020`. Тестовете го показват при `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP), както и при `-32010`. Освен това преминава към резервния вариант след
  10 секунди без отговор. Този интервал не може да се конфигурира.
- След като `Auto` премине към резервния вариант, заявката `initialize` няма ограничение във времето. Обвийте
  стартирането в `tokio::time::timeout` и в двата режима.
- Успешен отговор, който не е `DiscoverResult`, например `{}`, прекратява и двата режима
  с `ExpectedInitResult`. Таблицата за stdio в урока определя този отговор като стар, така че
  не преминава към резервния вариант там, където урокът казва, че може. `Auto` При HTTP отговор 401 или 403 остава транспортна грешка, така че
- не `Auto` понижава версията.
  връща `auth_challenge()` стойност и за двата случая, `WWW-Authenticate` но
  е `is_authorization_required()` само за 401. `true` rmcp не проверява
- спрямо `structuredContent` при `outputSchema` клиента. Валидирайте го сами, както прави
  . `try_tool` НЕПОТВЪРДЕНО

## Други платформи

- **Изпълнихме тестовете само в Windows с.** toolchain. Компилациите за Linux, macOS и MSVC не бяха
  `x86_64-pc-windows-gnu` изпълнени.
  Форматиране и lint проверки
- **и.** `rustfmt` не бяха инсталирани в `clippy` средата за проверка, затова
  и `cargo fmt --check` не бяха `cargo clippy` изпълнени.
  Не е обхванато
- **Тестовете не проверяват.** повторен опит, `-32022` нито
  `-32020` при проверката, MRTR `-32021` кръгове или разширението `input_required` Tasks. В този урок няма замразен peer, който да генерира такива отговори.
  .

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->