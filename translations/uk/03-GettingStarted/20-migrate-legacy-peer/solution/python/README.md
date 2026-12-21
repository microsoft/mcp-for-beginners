# Міграція листопадового вузла на Python

> Цей урок орієнтований на [специфікацію MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Перевірте заморожені старі й нові вузли MCP, переходьте на версію 2025-11-25 лише якщо дозволяєте
це, і доведіть за даними на дроті, яка версія виконувалася. Спершу прочитайте
[огляд уроку](../../README.md) спершу.

## Передумови та налаштування

Використовуйте Python 3.13.17. У цьому каталозі:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

У macOS/і Linux активуйте за допомогою `source .venv/bin/activate` натомість. Єдина
зафіксована залежність — MCP SDK 2.3.0. Тести також використовують `jsonschema`, яку SDK уже
має як залежність. Щоб запускати їх за допомогою pytest, установіть `"pytest>=9.2.0,<10"` також.

## Що міститься в цій папці

| Файл | Роль |
| --- | --- |
| `modern_peer.py` | Мігрований сервер. `MCPServer` на основі SDK 2.3.0 обслуговує версію 2026-07-28 і все ще приймає `initialize` рукостискання. |
| `legacy_peer.py` | Заморожений сервер версії 2025-11-25. `--discover-error` визначає спосіб відповіді `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`, або `silent`. |
| `broken_peer.py` | Вузол, який ніколи не відповідає (`--mode silent`) або записує не-JSON (`--mode garbage`). |
| `auth_error_peer.py` | Строгий вузол версії 2026-07-28, який відхиляє виклики з -32010, якщо `WEATHER_TOKEN=let-me-in` встановлено. `--guard-discover` також відхиляє probe. |
| `http_peer.py` | Локальний вузол Streamable HTTP, який відповідає на probe кодом 401, 403 або порожнім 400. Лише для тестів. |
| `frozen_wire.py` | Помічники JSON-RPC зі стандартної бібліотеки для заморожених вузлів. Вони не імпортують SDK, тому оновлення не може змінити передані ними байти. |
| `probe_client.py` | Клієнт: транспорт із записом, політика fallback і `prove_revision`. |
| `observe_learn.py` | Необов’язкове, явне `--live` спостереження за публічною кінцевою точкою Learn: виявлення або незалежно вибраний перелік застарілого каталогу, ніколи — виклик інструмента. |
| `traces/*.jsonl` | Зафіксовані трасування до, після й із fallback. |
| `test_migration.py` | 25 офлайнових тестів, зокрема інтерпретація датованих віддалених доказів. |

## Запуск

Спробуйте кожен вузол. Час очікування probe за замовчуванням — 10 секунд, оскільки після холодного запуску
`MCPServer` може знадобитися кілька секунд.

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

Очікуваний вивід по порядку:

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

Друга й четверта команди завершуються з кодом 1. Додайте `--trace my-run.jsonl` до
будь-якої команди, щоб зберегти її трасування JSON Lines.

Щоб переписати зафіксовані трасування, виконайте `python -W error probe_client.py --record-traces`.
Вивід стабільний на рівні байтів, тому `git diff traces` залишається порожнім, якщо SDK або
вузол не змінить дані, що передаються дротом.

Необов’язкове [віддалене спостереження](../../remote-observations/README.md) зіставляє
заморожені вузли з датованою публічною кінцевою точкою. Для мережевих команд потрібен
`--live`; жоден із наведених нижче тестів не звертається до цієї служби.

## Перевірка

```powershell
python -W error -m unittest -v test_migration
```

Або, якщо встановлено pytest, `python -m pytest -q`. Очікуйте
`Ran 25 tests` і `OK`. Набір тестів
триває приблизно 20–60 секунд, переважно через запуск процесів вузлів. Кожен вузол
запускається локально, тож мережа не потрібна. У тестах, які чекають на мовчазний вузол, використовується
тайм-аут 0,5 секунди, який передається тестом; жодних пауз через sleep немає.

| Тест | Що він доводить |
| --- | --- |
| `test_discover_success_runs_modern` | (a) Тест `DiscoverResult` вибирає версію 2026-07-28, і єдиний запит до використання інструмента — це `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) Розпізнаний `-32022` з `data.supported` повторюється один раз із взаємно підтримуваною версією й ніколи не надсилає `initialize`. Він виконується проти вузла SDK і строгого вузла. |
| `test_no_mutual_version_never_falls_back` | (b) Випадок `-32022` за відсутності спільної версії спричиняє `NoMutualVersionError`, а не fallback. |
| `test_other_modern_errors_never_fall_back` | `-32020` і `-32021` доводять, що вузол сучасний, тому ніколи не запускають fallback. |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) -32601, -32602, -32000 і результат «не виявлено» призводять до fallback, тож він не прив’язаний до одного коду помилки. |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) Якщо протягом заданого тайм-ауту немає відповіді, виконується fallback, коли його дозволено, а інакше — відмова. |
| `test_dead_peer_fails_within_the_bound` | Вузол, який не відповідає ні на probe, ні на `initialize` завершує роботу з помилкою в межах заданого часу, а трасування залишається недоведеним. |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | Непомітне пониження версії не проходить: клієнт, якому потрібна версія 2026-07-28, спричиняє `DowngradeRefusedError`, а `require_modern` спричиняє помилку `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` не надсилає probe. Старий вузол виконує `tools/call`, потім SDK відхиляє відповідь, а захист трасування позначає це. |
| `test_permission_error_on_the_probe_never_falls_back` | Помилка дозволу -32010 під час probe ніколи не запускає `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | Відхилений виклик — це помилка в сучасну епоху, а не причина переходити на стару версію. З токеном той самий виклик успішний. |
| `test_http_401_and_403_never_trigger_downgrade` | HTTP 401 і 403 під час probe спричиняють `PermissionDeniedError` навіть якщо застарілий режим дозволено. |
| `test_http_empty_400_falls_back_only_when_allowed` | Порожній HTTP 400 є свідченням застарілого режиму, тому fallback відбувається лише якщо його дозволено. |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | Пояснює, чому політика лабораторної роботи суворіша: SDK 2.3.0 `mode="auto"` переходить на стару версію через сам лише 401. |
| `test_structured_content_matches_the_output_schema` | `structuredContent` перевіряє відповідність заявленій `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | Негативний випадок. Вміст, що порушує схему, відхиляється в обох епохах. |
| `test_unsupported_feature_is_reported_not_failed` | Про відсутню можливість або інструмент повідомляється як `unsupported` і нічого не надсилається. |
| `test_committed_traces_prove_old_and_new` | Зафіксовані трасування доводять, що версія 2025-11-25 була (до), 2026-07-28 (після), а також підтверджують навмисний fallback. |
| `test_fresh_captures_match_the_committed_traces` | Новий запис збігається із зафіксованим трасуванням, тож непомітна зміна протоколу провалить CI. |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` для `float` параметра спричиняє помилку `InvalidSignature` під час реєстрації інструмента. |
| `test_observer_refuses_legacy_without_sending_initialize` | Невдале спостереження за сучасною версією ніколи непомітно не запускає застаріле рукостискання. |
| `test_explicit_legacy_observer_lists_without_calling_tools` | Окреме явне ввімкнення застарілого режиму записує узгоджену версію та показує сторінку каталогу без виконання інструментів. |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | HTTP 401 і 403 залишаються помилками, а не успішними спостереженнями сумісності. |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | Пропуск `--live` завершується помилкою до будь-якого мережевого з’єднання чи створення вихідного файлу. |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | Датовані знімки Learn не можуть пройти перевірку доказів для липневого протоколу. |

Щоб перевірити компіляцію папки, виконайте `python -m compileall -q .`.

Повернутися до [огляду уроку](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->