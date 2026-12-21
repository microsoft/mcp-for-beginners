# Мигриране на ноемврийски peer в Python

> Този урок е насочен към [спецификацията на MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Проверете замразени стари и нови MCP peer-и и преминавайте към 2025-11-25 като резервен вариант само ако разрешите
това, и докажете по мрежовия обмен коя версия е била изпълнена. Прочетете
[обзора на урока](../../README.md) първо.

## Предварителни изисквания и настройка

Използвайте Python 3.13.17. В тази директория:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

В macOS/Linux активирайте с `source .venv/bin/activate` вместо това. Единствената
фиксирана версия е MCP SDK 2.3.0. Тестовете използват също `jsonschema`, от която SDK вече
зависи. За да ги изпълните с pytest, инсталирайте и `"pytest>=9.2.0,<10"` .

## Какво има в тази папка

| Файл | Роля |
| --- | --- |
| `modern_peer.py` | Мигрираният сървър. `MCPServer` от SDK 2.3.0 обслужва 2026-07-28 и все още приема ръкостискане с `initialize` . |
| `legacy_peer.py` | Замразен сървър за 2025-11-25. `--discover-error` определя как да отговори `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`, или `silent`. |
| `broken_peer.py` | Peer, който никога не отговаря (`--mode silent`) или изпраща невалиден JSON (`--mode garbage`). |
| `auth_error_peer.py` | Строг peer за 2026-07-28, който отказва извиквания с -32010, освен ако `WEATHER_TOKEN=let-me-in` е зададен. `--guard-discover` също отказва пробната заявка. |
| `http_peer.py` | Локален peer по Streamable HTTP, който отговаря на пробната заявка с 401, 403 или празен отговор 400. Само за тестове. |
| `frozen_wire.py` | Помощни средства за JSON-RPC от стандартната библиотека за замразените peer-и. Те не импортират SDK, така че надстройка не може да промени изпращаните от тях байтове. |
| `probe_client.py` | Клиентът: транспорт за записване, политика за резервен вариант и `prove_revision`. |
| `observe_learn.py` | Незадължително, изрично `--live` наблюдение на публичната Learn крайна точка: откриване или независимо изброяване на наследен каталог, никога извикване на инструмент. |
| `traces/*.jsonl` | Записани трейсове преди, след и при преминаване към резервен вариант. |
| `test_migration.py` | 25 теста без мрежа, включително тълкуване на датирани отдалечени доказателства. |

## Изпълнение

Изпробвайте всеки peer. Времето за изчакване на пробната заявка по подразбиране е 10 секунди, защото студен
`MCPServer` може да стартира за няколко секунди.

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

Очаквани резултати, по ред:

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

Втората и четвъртата команда приключват с код 1. Добавете `--trace my-run.jsonl` към
всяка команда, за да запазите нейния JSON Lines trace.

За да презапишете записаните трейсове, изпълнете `python -W error probe_client.py --record-traces`.
Резултатът е стабилен на ниво байтове, така че `git diff traces` остава празен, освен ако SDK или някой
peer не промени данните, изпращани по мрежата.

Незадължителното [отдалечено наблюдение](../../remote-observations/README.md) съпоставя
замразените peer-и с датирана публична крайна точка. За мрежовите команди е необходим
`--live`; нито един от тестовете по-долу не се свързва с тази услуга.

## Проверка

```powershell
python -W error -m unittest -v test_migration
```

Или, ако pytest е инсталиран, `python -m pytest -q`. Очаквайте
`Ran 25 tests` и `OK`. Наборът от
тестове отнема около 20–60 секунди, предимно за стартиране на peer процесите. Всеки peer
се изпълнява локално, така че не е необходима мрежа. Тестовете, които изчакват мълчалив peer, използват
време за изчакване от 0,5 секунди, зададено от теста, и не използват sleep.

| Тест | Какво доказва |
| --- | --- |
| `test_discover_success_runs_modern` | (а) Peer `DiscoverResult` избира 2026-07-28, а единствената заявка преди използването на инструмент е `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (б) Разпознат `-32022` с `data.supported` се повтаря веднъж с обща версия и никога не изпраща `initialize`. Тестът се изпълнява спрямо SDK peer-а и строгия peer. |
| `test_no_mutual_version_never_falls_back` | (б) Peer `-32022` без обща версия предизвиква `NoMutualVersionError`, а не преминаване към резервен вариант. |
| `test_other_modern_errors_never_fall_back` | `-32020` и `-32021` доказват, че peer-ът е модерен, така че никога не задействат преминаване към резервен вариант. |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (в) -32601, -32602, -32000 и резултат „не е открито“ водят до преминаване към резервен вариант, така че то не зависи от един-единствен код за грешка. |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (г) Ако не се получи отговор в зададеното време за изчакване, се преминава към резервен вариант, когато това е разрешено, а иначе се отказва. |
| `test_dead_peer_fails_within_the_bound` | Peer, който не отговаря нито на пробната заявка, нито на `initialize` се проваля в рамките на ограниченото време, а trace-ът остава недоказателен. |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | Тихо понижаване на версията е неуспешно: клиент, който изисква 2026-07-28, предизвиква `DowngradeRefusedError`, а `require_modern` не изпраща пробна заявка. Старият peer изпълнява `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` , след което SDK отхвърля отговора и защитата на trace-а го сигнализира. `tools/call`. |
| `test_permission_error_on_the_probe_never_falls_back` | Грешка за разрешения -32010 при пробната заявка никога не задейства `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | Отказаното извикване е грешка в модерната ера, а не причина за понижаване на версията. С токена същото извикване успява. |
| `test_http_401_and_403_never_trigger_downgrade` | HTTP 401 и 403 при пробната заявка предизвикват `PermissionDeniedError` дори когато наследеният режим е разрешен. |
| `test_http_empty_400_falls_back_only_when_allowed` | Празният HTTP 400 е доказателство за наследен режим, затова се преминава към него само когато е разрешено. |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | Обяснява защо политиката на лабораторията е по-строга: SDK 2.3.0 `mode="auto"` понижава версията при обикновен 401. |
| `test_structured_content_matches_the_output_schema` | `structuredContent` валидира спрямо обявения `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | Отрицателен случай. Съдържание, което нарушава схемата, се отхвърля и в двете ери. |
| `test_unsupported_feature_is_reported_not_failed` | Липсваща възможност или инструмент се съобщава като `unsupported` и не се изпраща нищо. |
| `test_committed_traces_prove_old_and_new` | Записаните трейсове доказват 2025-11-25 (преди), 2026-07-28 (след), както и умишлено преминаване към резервен вариант. |
| `test_fresh_captures_match_the_committed_traces` | Новозаснетият trace съвпада със записания, така че тиха промяна в обмена по мрежата проваля CI. |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` върху `float` параметър предизвиква `InvalidSignature` при регистриране на инструмента. |
| `test_observer_refuses_legacy_without_sending_initialize` | Неуспешното модерно наблюдение никога не започва тихомълком ръкостискане в наследен режим. |
| `test_explicit_legacy_observer_lists_without_calling_tools` | Отделното изрично включване на наследен режим записва договорената версия и изброява страница от каталога, без да изпълнява инструмент. |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | HTTP 401 и 403 остават грешки, а не успешни наблюдения за съвместимост. |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | Пропускането на `--live` води до неуспех преди всякаква мрежова връзка или изходен файл. |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | Датираните заснемания от Learn не могат да преминат проверката за доказателства от юлския обмен по мрежата. |

За да проверите компилацията на папката, изпълнете `python -m compileall -q .`.

Върнете се към [обзора на урока](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->