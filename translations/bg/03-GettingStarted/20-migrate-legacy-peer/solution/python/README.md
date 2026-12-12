# Мигриране на ноемврийски партньор в Python

> Този урок е насочен към [спецификацията MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Проучете замразени стари и нови MCP партньори, преминавайте към 2025-11-25 само ако разрешите
го, и докажете по мрежовия обмен коя версия е била използвана. Прочетете
[прегледа на урока](../../README.md) първо.

## Предварителни изисквания и настройка

Използвайте Python 3.13.17. В тази директория:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

В macOS/и Linux активирайте с `source .venv/bin/activate` вместо това. Единствената
фиксирана версия е MCP SDK 2.3.0. Тестовете използват и `jsonschema`, от която SDK вече
зависи. За да ги изпълните с pytest, инсталирайте `"pytest>=9.2.0,<10"` също.

## Какво има в тази папка

| Файл | Предназначение |
| --- | --- |
| `modern_peer.py` | Мигрираният сървър. `MCPServer` от SDK 2.3.0 обслужва 2026-07-28 и все още приема `initialize` ръкостискане. |
| `legacy_peer.py` | Замразен сървър за 2025-11-25. `--discover-error` избира как да отговори `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`, или `silent`. |
| `broken_peer.py` | Партньор, който никога не отговаря (`--mode silent`) или изпраща невалиден JSON (`--mode garbage`). |
| `auth_error_peer.py` | Строг партньор за 2026-07-28, който отказва извиквания с -32010, освен ако `WEATHER_TOKEN=let-me-in` не е зададено. `--guard-discover` също отказва пробата. |
| `http_peer.py` | Локален партньор Streamable HTTP, който отговаря на пробата с 401, 403 или празен 400. Само за тестове. |
| `frozen_wire.py` | Помощни функции за JSON-RPC от стандартната библиотека за замразените партньори. Те не импортират SDK, така че надстройка не може да промени байтовете им. |
| `probe_client.py` | Клиентът: транспорт за запис, политика за резервен вариант и `prove_revision`. |
| `observe_learn.py` | Незадължително, изрично `--live` наблюдение на публичната крайна точка Learn: откриване или независимо изброяване на стар каталог, никога извикване на инструмент. |
| `traces/*.jsonl` | Записани следи от състоянията преди, след и при резервен преход. |
| `test_migration.py` | 25 офлайн теста, включително интерпретация на датирани отдалечени доказателства. |

## Изпълнение

Опитайте всеки партньор. Таймаутът на пробата по подразбиране е 10 секунди, защото стартирането на
`MCPServer` може да отнеме няколко секунди.

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

Очакван изход, по ред:

```text
Negotiated: modern 2026-07-28 (server/discover returned a DiscoverResult)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: ok - 0 resources
Trace proves: modern 2026-07-28 (server/discover succeeded and every later request carried 2026-07-28)

DowngradeRefusedError: server/discover failed with -32601 (Method not found). The peer may be a 2025-11-25 server, but this client requires 2026-07-28 and won't fall back to initialize.
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (server/discover failed with -32601 (Method not found))
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)

PermissionDeniedError: server/discover was refused with -32010: Permission denied: set WEATHER_TOKEN
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (no reply to server/discover within 1s)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)
```

Втората и четвъртата команда завършват с код 1. Добавете `--trace my-run.jsonl` към
всяка команда, за да запазите следата ѝ във формат JSON Lines.

За да презапишете записаните следи, изпълнете `python -W error probe_client.py --record-traces`.
Изходът е стабилен на ниво байтове, така че `git diff traces` остава празно, освен ако SDK или някой
партньор не промени данните, които се предават по мрежата.

Незадължителното [отдалечено наблюдение](../../remote-observations/README.md) съпоставя
замразените партньори с датирана публична крайна точка. Мрежовите команди изискват
`--live`; нито един от тестовете по-долу не се свързва с тази услуга.

## Проверка

```powershell
python -W error -m unittest -v test_migration
```

Или, ако е инсталиран pytest, `python -m pytest -q`. Очаквайте
`Ran 25 tests` и `OK`. Комплектът
отнема около 20–60 секунди, най-вече за стартиране на процесите на партньорите. Всеки партньор
работи локално, така че не се нуждае от мрежа. Тестовете, които изчакват мълчалив партньор, използват
таймаут от 0,5 секунди, подаден от теста, и не използват sleep.

| Тест | Какво доказва |
| --- | --- |
| `test_discover_success_runs_modern` | (a) A `DiscoverResult` избира 2026-07-28, а единствената заявка преди използването на инструменти е `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) Разпознат `-32022` с `data.supported` прави една повторна заявка с взаимно поддържана версия и никога не изпраща `initialize`. Изпълнява се срещу SDK партньора и строгия партньор. |
| `test_no_mutual_version_never_falls_back` | (b) A `-32022` без обща версия предизвиква `NoMutualVersionError`, а не резервен преход. |
| `test_other_modern_errors_never_fall_back` | `-32020` и `-32021` доказват, че партньорът е модерен, така че никога не задействат резервен преход. |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) -32601, -32602, -32000 и резултат, различен от discover, водят до резервен преход, така че той не зависи от един-единствен код за грешка. |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) При липса на отговор в рамките на зададения таймаут се преминава към резервен вариант, когато това е разрешено, а в противен случай се отказва. |
| `test_dead_peer_fails_within_the_bound` | Партньор, който не отговаря нито на пробата, нито на `initialize` се проваля в рамките на зададеното ограничение, а следата остава недоказана. |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | Безшумното понижаване на версията се проваля: клиент, който изисква 2026-07-28, предизвиква `DowngradeRefusedError`, а `require_modern` предизвиква `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` изпраща проба. Старият партньор изпълнява `tools/call`, след което SDK отхвърля отговора, а защитната проверка на следата го засича. |
| `test_permission_error_on_the_probe_never_falls_back` | Грешка за разрешения -32010 при пробата никога не задейства `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | Отказаното извикване е провал в модерната епоха, а не причина за понижаване на версията. С токена същото извикване успява. |
| `test_http_401_and_403_never_trigger_downgrade` | HTTP 401 и 403 при пробата предизвикват `PermissionDeniedError` дори когато е разрешен старият вариант. |
| `test_http_empty_400_falls_back_only_when_allowed` | Празен HTTP 400 е доказателство за стария протокол, затова се преминава към резервен вариант само когато това е разрешено. |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | Обяснява защо политиката на лабораторията е по-строга: SDK 2.3.0 `mode="auto"` понижава версията при самостоятелен 401. |
| `test_structured_content_matches_the_output_schema` | `structuredContent` проверява спрямо обявеното `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | Отрицателен случай. Съдържание, което нарушава схемата, се отхвърля и в двете епохи. |
| `test_unsupported_feature_is_reported_not_failed` | Липсваща възможност или инструмент се съобщава като `unsupported` и не изпраща нищо. |
| `test_committed_traces_prove_old_and_new` | Записаните следи доказват 2025-11-25 (преди), 2026-07-28 (след), както и умишлено преминаване към резервен вариант. |
| `test_fresh_captures_match_the_committed_traces` | Ново заснемане съвпада със записаната следа, така че тиха промяна в мрежовия обмен проваля CI. |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` на `float` параметър предизвиква `InvalidSignature` когато регистрирате инструмента. |
| `test_observer_refuses_legacy_without_sending_initialize` | Неуспешно модерно наблюдение никога не започва тихомълком старо ръкостискане. |
| `test_explicit_legacy_observer_lists_without_calling_tools` | Отделно изрично включване на стария вариант записва договорената версия и изброява страница от каталога, без да изпълнява инструмент. |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | HTTP 401 и 403 остават грешки, а не успешни наблюдения за съвместимост. |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | Пропускането на `--live` води до отказ преди каквато и да е мрежова връзка или създаване на изходен файл. |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | Датираните заснемания от Learn не могат да преминат проверката на мрежови доказателства за юли. |

За да проверите, че папката се компилира, изпълнете `python -m compileall -q .`.

Върнете се към [прегледа на урока](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->