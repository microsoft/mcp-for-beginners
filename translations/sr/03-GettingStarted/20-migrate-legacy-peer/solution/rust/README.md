# Вежба са старијим вршњаком у Rust-у

> Ова лекција је усмерена на [MCP спецификацију 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Овај Cargo пројекат покреће лекцијску вежбу са старијим/и новијим вршњаком користећи
званични Rust SDK, `rmcp` 3.12.1. Тестови покрећу замрзнуте Python вршњаке у
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python), повезују се помоћу сваког rmcp режима животног циклуса и бележе
сваку JSON-RPC поруку. Они доказују која је ревизија покренута, падају при неприметном
враћању на старију верзију и другачије пријављују неподржану функцију од неуспеле.
Прво прочитајте [лекцију](../../README.md) и
[Rust картицу за миграцију](../../cards/rust.md) .

## Предуслови

- Rust 1.100.1 (издање 2024, `rust-version = "1.100"`). Крейт фиксира верзије зависности у
  `rmcp = "=3.12.1"`, а `Cargo.lock` је предат у репозиторијум, зато увек проследите
  `--locked`.
- Python 3.13 у `PATH` као `python`. Вршњаци користе само стандардну библиотеку,
  тако да нема ничега за инсталирање. Да бисте користили други интерпретер, подесите `PYTHON`
  променљиву окружења на његову путању.

HTTP тестови користе rmcp-ов reqwest транспорт без TLS-а, па за компајлирање није
потребан C компајлер. На Windows GNU ланцу алата пратите
[напомене за Windows GNU ланац алата](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
из лекције 17.

## Покретање тестова

Из ове фасцикле:

```powershell
cargo test --locked
```

Очекујте четири реда резултата, по један за сваки тестни бинарни фајл:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` траје око 13 секунди, јер `Auto` чека 10 секунди
на тихог вршњака пре него што пређе на резервни поступак. Свако покретање се извршава уз временско ограничење,
тако да ће неисправан вршњак проузроковати пад теста уместо да га заглави.

## Садржај пројекта

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) садржи помоћне функције. Оне опонашају
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` обмотава било који rmcp клијентски транспорт и уписује сваку поруку у
    `Trace`, у истом `{"dir", "message"}` формату као Python трагови.
  - `connect` позива `serve_with_lifecycle` унутар `tokio::time::timeout`.
  - `refuse_downgrade` не успева осим ако rmcp није изабрао 2026-07-28.
  - `prove_revision` и `require_modern` одређују само на основу трага која је
    ревизија покренута.
  - `try_tool` и `try_resources` враћају `ok`, `unsupported`, или `failed`.
  - `check_output` проверава `structuredContent` у односу на
    `outputSchema`. Обухвата `type`, `properties`, `required`, и `items`,
    што је довољно за алатку у овој лекцији. У продукцији користите потпун валидатор JSON Schema-е
    .
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) обухвата како `Discover` и `Auto`
  бирају ревизију.
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) обухвата одговоре преко Streamable HTTP-а.
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) обухвата неподржане и неуспеле
  исходе и шему излаза.

Вршњаци су:

| Вршњак | Понашање |
| --- | --- |
| `auth_error_peer.py` са `WEATHER_TOKEN=let-me-in` | Строги сервер 2026-07-28. Одбија `initialize` са `-32022`. Без токена, `get_forecast` враћа `-32010`. |
| `legacy_peer.py --discover-error <reply>` | Замрзнути сервер 2025-11-25 са само `tools` могућношћу. `<reply>` одређује како одговара `server/discover`. |
| `broken_peer.py --mode silent` | Чита захтеве и никада не одговара. |
| `http_peer.py --discover-status <status>` | Замрзнути Streamable HTTP сервер 2025-11-25 који одговара `server/discover` са `<status>`. |

## Шта доказује сваки тест

| Тест | Шта доказује | Правило спецификације |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` бира 2026-07-28. Пренос је `server/discover`, `tools/list`, `tools/call`, без `initialize`. `get_forecast` враћа `structuredContent` који одговара његовом `outputSchema`, и `require_modern` прихвата траг. | Клијент који подржава обе ере "**ТРЕБАЛО БИ ДА** испита помоћу `server/discover` пре слања било ког другог захтева“ ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | У случају `-32601`, `-32602`, и `-32000`, `Discover` враћа грешку вршњака након слања само `server/discover`. `Auto` шаље `initialize` на 2025-11-25 и бира 2025-11-25, а `refuse_downgrade` је хвата. Исход `{}` зауставља оба режима са `ExpectedInitResult`. У случају савременог вршњака, `Auto` такође бира 2026-07-28. | „Повратак на старију верзију **НЕ СМЕ** да зависи од једног конкретног кода грешке“ ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). Клијент који подржава само савремену верзију не успева у раду са застарелим сервером: „На stdio-у, клијенти **ТРЕБАЛО БИ ДА** пошаљу `server/discover` прво, да би предвидиво дошло до неуспеха; затим клијент кориснику приказује употребљиву поруку о грешци“ ([верзионисања](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | Без `legacy_version`, резервни поступак `initialize` тражи 2026-07-28, `ClientConfig` верзију. Застарели вршњак и даље одговара са 2025-11-25. | Понашање SDK-а. Погледајте [картицу](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | Провера трага одбацује траг 2025-11-25 чак и ако је позив алатке успео. Неуспели `Discover` оставља траг који није доказан, а провера га такође одбацује. | Исто правило за верзионисање: приказати употребљиву грешку, а не наставити неприметно. |
| `silent_peers_are_bounded` | `Auto` прелази на резервни поступак након 10 секунди без одговора. `Discover` не враћа резултат самостално, па ограничење позиваоца (овде 3 секунде) га зауставља. Након што `Auto` пређе на резервни поступак, чека на `initialize` без сопственог ограничења, па мртвог вршњака зауставља само ограничење позиваоца (овде 13 секунди). | Вршњак који „не одговори у разумном року“ је застарео ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | одговор 401 или 403 на `server/discover` зауставља оба режима, са `WWW-Authenticate` изазовом од `auth_challenge()`. Ниједан не шаље `initialize`. | Одговори 401 и 403 потичу од [ауторизације](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), а не од верзионисања, па нису доказ о ери (политика лекције). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp претвара празан одговор 400 у `-32600`. `Discover` враћа га; `Auto` прелази на резервну верзију 2025-11-25. | Клијент који подржава обе ере "**МОЖЕ** да открије коју еру сервер примењује тако што прво покуша са савременим захтевом. На `400 Bad Request`, клијент **ТРЕБАЛО БИ ДА** прегледа тело одговора пре него што пређе на старију верзију“ ([Streamable HTTP-у](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | Застарели вршњак нема `resources` могућност нити `get_alerts` алатку. Обе су `unsupported`, а у преносу нема `resources/list` и постоји само један `tools/call`, за `get_forecast`. | Обе стране **МОРАЈУ** „да користе само могућности о којима су успешно преговарале“ ([животни циклус 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | Без токена, `get_forecast` враћа `-32010`. Исход је `failed`, клијент остаје на 2026-07-28 и ништа не шаље `initialize`, у оба режима. | Еру одређује само проба. Неуспели позив значи да провера није успела (политика лекције). |
| `a_guarded_discover_fails_both_modes` | Када вршњак одбије `server/discover` са `-32010`, `Discover` враћа `-32010`. `Auto` третира то као застарелу верзију, шаље `initialize`и враћа `LegacyFallbackFailed` са `-32010` и одговором строгог вршњака `-32022`. | Све осим препознате савремене грешке „означава застарели сервер“ ([верзионисања](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). Политика лекције не прелази на старију верзију због грешке са дозволама; у Rust-у за то користите `Discover` . |
| `output_that_breaks_the_schema_is_a_failure` | Уз `--bad-output`, rmcp-ов `call_tool` враћа неисправан `structuredContent` као успех. `try_tool` пријављује `failed`, у обе ере. | „Сервери **МОРАЈУ** да обезбеде структуриране резултате који су у складу са овом шемом. Клијенти **ТРЕБАЛО БИ ДА** проверавају структуриране резултате према овој шеми“ ([алатке](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Два јединична теста у `src/lib.rs` проверавају `check_output` и да
`prove_revision` означава захтев без верзије 2026-07-28 `_meta` .

## Шта rmcp ради, а шта не ради

Ова понашања смо уочили у rmcp 3.12.1. Изворне линије су наведене у
[Rust картици за миграцију](../../cards/rust.md).

- `Discover` никада не прелази на старију верзију. Враћа грешку вршњака и нема сопствено
  временско ограничење.
- `Auto` прелази на старију верзију код сваке JSON-RPC грешке током пробе, осим код савремених
  грешака `-32022`, `-32021`, и `-32020`. Тестови то показују за `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP), и `-32010`. Такође прелази на старију верзију након
  10 секунди без одговора. То временско ограничење не може да се подеси.
- Након што `Auto` пређе на старију верзију, `initialize` захтев нема временско ограничење. Обмотајте
  покретање у `tokio::time::timeout` у оба режима.
- Успешан одговор који није `DiscoverResult`, као што је `{}`, зауставља оба режима
  са `ExpectedInitResult`. Табела лекције за stdio тај одговор одређује као
  застарелу верзију, па `Auto` не прелази на старију верзију тамо где лекција каже да може.
- Преко HTTP-а, 401 или 403 остаје грешка транспорта, па `Auto` не врши
  прелазак на старију верзију. `auth_challenge()` враћа `WWW-Authenticate` вредност за оба,
  али `is_authorization_required()` важи `true` само за 401.
- rmcp не проверава `structuredContent` према `outputSchema` на
  клијенту. Проверите то сами, као што `try_tool` и ради.

## НЕПОТВРЂЕНО

- **Друге платформе.** Тестове смо покренули само на Windows-у са
  `x86_64-pc-windows-gnu` ланцем алата. Изградње за Linux, macOS и MSVC нису
  покренуте.
- **Форматирање и линтери.** `rustfmt` и `clippy` нису били инсталирани у
  ланцу алата за валидацију, па `cargo fmt --check` и `cargo clippy` нису
  покренути.
- **Није обухваћено.** Тестови не испитују `-32022` поновни покушај,
  `-32020` нити `-32021` на проби, MRTR `input_required` рунде или
  екстензију Tasks. Ниједан замрзнути вршњак у овој лекцији не производи те одговоре.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->