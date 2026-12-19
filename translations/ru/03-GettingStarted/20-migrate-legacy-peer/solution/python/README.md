# Перенос узла November на Python

> Этот урок посвящён [спецификации MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Проверьте работу зафиксированных старого и нового узлов MCP и выполняйте откат к 2025-11-25 только если вы разрешили
это, а также подтвердите по данным на проводе, какая версия использовалась. Сначала прочитайте
[обзор урока](../../README.md) сначала.

## Предварительные требования и настройка

Используйте Python 3.13.17. В этом каталоге:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

В macOS/Linux активируйте окружение с помощью `source .venv/bin/activate` вместо этого. Единственная
зафиксированная версия — MCP SDK 2.3.0. В тестах также используется `jsonschema`, от которого SDK уже
зависит. Чтобы запускать тесты с pytest, установите также `"pytest>=9.2.0,<10"` его.

## Содержимое этой папки

| Файл | Назначение |
| --- | --- |
| `modern_peer.py` | Перенесённый сервер. `MCPServer` на базе SDK 2.3.0 обслуживает версию 2026-07-28 и по-прежнему принимает `initialize` рукопожатие. |
| `legacy_peer.py` | Зафиксированный сервер 2025-11-25. `--discover-error` выбирает, как отвечать `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`, или `silent`. |
| `broken_peer.py` | Узел, который не отвечает (`--mode silent`) или отправляет данные не в формате JSON (`--mode garbage`). |
| `auth_error_peer.py` | Строгий узел 2026-07-28, который отклоняет вызовы с кодом -32010, если не `WEATHER_TOKEN=let-me-in` установлен. `--guard-discover` также отклоняет пробный запрос. |
| `http_peer.py` | Локальный узел Streamable HTTP, который отвечает на пробный запрос кодом 401, 403 или пустым ответом 400. Только для тестов. |
| `frozen_wire.py` | Вспомогательные средства стандартной библиотеки для JSON-RPC для зафиксированных узлов. Они не импортируют SDK, поэтому обновление не может изменить отправляемые ими байты. |
| `probe_client.py` | Клиент: транспорт с записью, политика отката и `prove_revision`. |
| `observe_learn.py` | Необязательное, явное `--live` наблюдение за общедоступной конечной точкой Learn: обнаружение или просмотр независимо выбранного устаревшего каталога, но не вызов инструмента. |
| `traces/*.jsonl` | Зафиксированные трассы до, после и при откате. |
| `test_migration.py` | 25 автономных тестов, включая интерпретацию датированных удалённых данных. |

## Запуск

Проверьте каждый узел. Время ожидания пробного запроса по умолчанию — 10 секунд, поскольку холодный запуск
`MCPServer` может занять несколько секунд.

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

Ожидаемый вывод по порядку:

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

Вторая и четвёртая команды завершаются с кодом 1. Добавьте `--trace my-run.jsonl` к
любой команде, чтобы сохранить трассу в формате JSON Lines.

Чтобы перезаписать зафиксированные трассы, выполните `python -W error probe_client.py --record-traces`.
Вывод стабилен побайтно, поэтому `git diff traces` остаётся пустым, если только SDK или
узел не изменит передаваемые по проводу данные.

Необязательное [удалённое наблюдение](../../remote-observations/README.md) сопоставляет
зафиксированные узлы с датированной общедоступной конечной точкой. Для сетевых команд требуется
`--live`; ни один из приведённых ниже тестов не обращается к этой службе.

## Проверка

```powershell
python -W error -m unittest -v test_migration
```

Или, если установлен pytest, выполните `python -m pytest -q`. Ожидайте
`Ran 25 tests` и `OK`. Набор
тестов выполняется около 20–60 секунд, главным образом из-за запуска процессов узлов. Каждый узел
работает локально, поэтому подключение к сети не требуется. В тестах, ожидающих ответа от молчащего узла, используется
тайм-аут в 0,5 секунды, передаваемый тестом; никаких пауз нет.

| Тест | Что он доказывает |
| --- | --- |
| `test_discover_success_runs_modern` | (a) выбирает версию 2026-07-28, и единственный запрос до использования инструмента — это `DiscoverResult` — `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) Распознанная ошибка `-32022` с `data.supported` повторяет запрос один раз, используя общую версию, и никогда не отправляет `initialize`. Тест выполняется с узлом на базе SDK и со строгим узлом. |
| `test_no_mutual_version_never_falls_back` | (b) Запрос `-32022` без общей версии вызывает `NoMutualVersionError`, а не откат к прежней версии. |
| `test_other_modern_errors_never_fall_back` | `-32020` и `-32021` доказывают, что узел современный, поэтому они никогда не приводят к откату. |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) -32601, -32602, -32000 и результат «не обнаружено» приводят к откату, поэтому он не привязан к одному коду ошибки. |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) При отсутствии ответа в течение заданного тайм-аута выполняется откат, если он разрешён, и откат отклоняется в противном случае. |
| `test_dead_peer_fails_within_the_bound` | Узел, который не отвечает ни на пробный запрос, ни на `initialize` завершается с ошибкой в пределах заданного времени, а трасса остаётся неподтверждённой. |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | Незаметный переход на старую версию считается ошибкой: клиент, требующий 2026-07-28, вызывает `DowngradeRefusedError`, а `require_modern` вызывает ошибку `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` не отправляет пробный запрос. Старый узел выполняет `tools/call`, после чего SDK отклоняет ответ, а проверка трассы помечает это. |
| `test_permission_error_on_the_probe_never_falls_back` | Ошибка доступа -32010 при пробном запросе никогда не приводит к `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | Отказ в вызове — это ошибка в современной версии, а не повод для отката. С токеном тот же вызов завершается успешно. |
| `test_http_401_and_403_never_trigger_downgrade` | Ответы HTTP 401 и 403 на пробный запрос вызывают `PermissionDeniedError` даже если устаревший режим разрешён. |
| `test_http_empty_400_falls_back_only_when_allowed` | Пустой ответ HTTP 400 считается признаком устаревшей версии, поэтому откат выполняется, только если он разрешён. |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | Объясняет, почему политика этой лабораторной работы строже: SDK 2.3.0 `mode="auto"` выполняет откат при простом ответе 401. |
| `test_structured_content_matches_the_output_schema` | `structuredContent` проверяет соответствие объявленной `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | Негативный сценарий. Содержимое, не соответствующее схеме, отклоняется в обоих режимах. |
| `test_unsupported_feature_is_reported_not_failed` | Об отсутствии возможности или инструмента сообщается как о `unsupported` и ничего не отправляется. |
| `test_committed_traces_prove_old_and_new` | Зафиксированные трассы подтверждают версию 2025-11-25 (до), 2026-07-28 (после), а также преднамеренный откат. |
| `test_fresh_captures_match_the_committed_traces` | Новая запись совпадает с зафиксированной трассой, поэтому незаметное изменение данных на проводе приведёт к сбою CI. |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` для `float` параметра вызывает ошибку `InvalidSignature` при регистрации инструмента. |
| `test_observer_refuses_legacy_without_sending_initialize` | Неудачное наблюдение в современном режиме никогда незаметно не запускает рукопожатие с устаревшей версией. |
| `test_explicit_legacy_observer_lists_without_calling_tools` | Отдельное явное включение устаревшего режима записывает согласованную версию и выводит страницу каталога без выполнения инструмента. |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | Ответы HTTP 401 и 403 остаются ошибками, а не успешными проверками совместимости. |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | Отсутствие `--live` приводит к сбою до любого сетевого подключения или создания выходного файла. |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | Датированные записи Learn не проходят проверку соответствия свидетельств о передаче по проводу за июль. |

Чтобы проверить компиляцию файлов в папке, выполните `python -m compileall -q .`.

Вернитесь к [обзору урока](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->