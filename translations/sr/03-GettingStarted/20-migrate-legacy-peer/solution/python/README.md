# Миграција новембарског чвора у Python-у

> Ова лекција је усмерена на [MCP спецификацију 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Испитајте замрзнуте старе и нове MCP равноправне чворове, користите резервну верзију 2025-11-25 само ако то дозволите
и докажите на нивоу протокола која је ревизија покренута. Најпре прочитајте
[преглед лекције](../../README.md) .

## Предуслови и подешавање

Користите Python 3.13.17. У овом директоријуму:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

На macOS-у/Linux-у, активирајте помоћу `source .venv/bin/activate` уместо тога. Једина
фиксна верзија је MCP SDK 2.3.0. Тестови такође користе `jsonschema`, који SDK већ
захтева. Да бисте их покренули помоћу pytest-а, инсталирајте и `"pytest>=9.2.0,<10"` .

## Шта се налази у овој фасцикли

| Датотека | Улога |
| --- | --- |
| `modern_peer.py` | Мигрирани сервер. `MCPServer` из SDK-а 2.3.0 служи верзију 2026-07-28 и и даље прихвата `initialize` руковање везом. |
| `legacy_peer.py` | Замрзнути сервер верзије 2025-11-25. `--discover-error` одређује како одговара `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`, или `silent`. |
| `broken_peer.py` | равноправни чвор који никада не одговара (`--mode silent`) или шаље не-JSON садржај (`--mode garbage`). |
| `auth_error_peer.py` | Строги равноправни чвор верзије 2026-07-28 који одбија позиве са кодом -32010 ако `WEATHER_TOKEN=let-me-in` није постављен. `--guard-discover` такође одбија испитивање. |
| `http_peer.py` | Локални Streamable HTTP равноправни чвор који на испитивање одговара статусом 401, 403 или празним одговором 400. Само за тестове. |
| `frozen_wire.py` | Помоћне функције за JSON-RPC из стандардне библиотеке за замрзнуте равноправне чворове. Не увозе SDK, па надоградња не може да промени њихове бајтове. |
| `probe_client.py` | Клијент: транспорт који бележи захтеве, политика резервне верзије и `prove_revision`. |
| `observe_learn.py` | Опционо, изричито `--live` посматрање јавне Learn крајње тачке: откривање или независно изабран списак застарелог каталога, никада позив алатке. |
| `traces/*.jsonl` | Сачувани трагови пре, после и при преласку на резервну верзију. |
| `test_migration.py` | 25 тестова ван мреже, укључујући тумачење датираних удаљених доказа. |

## Покретање

Испробајте сваки равноправни чвор. Подразумевано време чекања на испитивање је 10 секунди, јер покретање хладног
`MCPServer` може да потраје неколико секунди.

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

Очекивани излаз, редом:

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

Друга и четврта команда завршавају се кодом 1. Додајте `--trace my-run.jsonl` у
било коју команду да бисте сачували њен JSON Lines траг.

Да бисте поново генерисали сачуване трагове, покрените `python -W error probe_client.py --record-traces`.
Излаз је стабилан на нивоу бајтова, па `git diff traces` остаје празно осим ако SDK или неки
равноправни чвор не промени оно што се шаље преко протокола.

Опционо [удаљено посматрање](../../remote-observations/README.md) упоређује
замрзнуте равноправне чворове са датираном јавном крајњом тачком. За његове мрежне команде је потребан
`--live`; ниједан од тестова у наставку не контактира ту услугу.

## Провера

```powershell
python -W error -m unittest -v test_migration
```

Или, ако је pytest инсталиран, `python -m pytest -q`. Очекујте
`Ran 25 tests` и `OK`. Цео
скуп тестова траје око 20–60 секунди, углавном због покретања процеса равноправних чворова. Сваки равноправни чвор
покреће се локално, па му није потребна мрежа. Тестови који чекају на нечујни равноправни чвор користе
временско ограничење од 0,5 секунди које тест прослеђује, без икаквог чекања помоћу sleep-а.

| Тест | Шта доказује |
| --- | --- |
| `test_discover_success_runs_modern` | (а) Операција `DiscoverResult` бира верзију 2026-07-28, а једини захтев пре коришћења алатке је `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (б) Препознати `-32022` са `data.supported` покушава поново једном користећи заједничку верзију и никада не шаље `initialize`. Тест се извршава над SDK равноправним чвором и строгим равноправним чвором. |
| `test_no_mutual_version_never_falls_back` | (б) Операција `-32022` без заједничке верзије изазива `NoMutualVersionError`, а не прелазак на резервну верзију. |
| `test_other_modern_errors_never_fall_back` | `-32020` и `-32021` доказују да је равноправни чвор модеран, па никада не покрећу прелазак на резервну верзију. |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (в) -32601, -32602, -32000 и резултат „не може да се открије“ доводе до преласка на резервну верзију, дакле тај прелазак не зависи од само једног кода грешке. |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (г) Ако нема одговора унутар уметнутог временског ограничења, прелази се на резервну верзију када је то дозвољено, а у супротном се одбија. |
| `test_dead_peer_fails_within_the_bound` | Равноправни чвор који не одговара ни на испитивање ни на `initialize` не успева унутар задатог ограничења, а траг остаје непотврђен. |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | Тихо враћање на старију верзију не пролази: клијент који захтева 2026-07-28 изазива `DowngradeRefusedError`, а `require_modern` изазива `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` не шаље испитивање. Стари равноправни чвор покреће се помоћу `tools/call`, SDK затим одбацује одговор, а провера трага то открива. |
| `test_permission_error_on_the_probe_never_falls_back` | Грешка дозволе -32010 при испитивању никада не покреће `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | Одбијени позив је грешка у модерној ери, а не разлог за враћање на старију верзију. Исти позив успева када се дода токен. |
| `test_http_401_and_403_never_trigger_downgrade` | HTTP 401 и 403 при испитивању изазивају `PermissionDeniedError` чак и када је коришћење старе верзије дозвољено. |
| `test_http_empty_400_falls_back_only_when_allowed` | Празан HTTP 400 је доказ да се ради о старој верзији, па се на њу прелази само ако је то дозвољено. |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | Објашњава зашто је политика ове лабораторијске вежбе строжа: SDK 2.3.0 `mode="auto"` враћа се на старију верзију на основу самог одговора 401. |
| `test_structured_content_matches_the_output_schema` | `structuredContent` проверава усклађеност са оглашеним `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | Негативан случај. Садржај који нарушава шему одбацује се у обе ере. |
| `test_unsupported_feature_is_reported_not_failed` | Недостајућа могућност или алатка пријављује се као `unsupported` и не шаље ништа. |
| `test_committed_traces_prove_old_and_new` | Сачувани трагови доказују верзију 2025-11-25 (пре), 2026-07-28 (после), као и намерни прелазак на резервну верзију. |
| `test_fresh_captures_match_the_committed_traces` | Ново снимање се поклапа са сачуваним трагом, па неприметна промена протокола обара CI. |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` за `float` параметар изазива `InvalidSignature` када региструјете алатку. |
| `test_observer_refuses_legacy_without_sending_initialize` | Неуспело модерно посматрање никада не покреће неприметно старо руковање везом. |
| `test_explicit_legacy_observer_lists_without_calling_tools` | Посебно изричито укључивање старе верзије бележи договорену ревизију и приказује страницу каталога без извршавања алатке. |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | HTTP 401 и 403 остају грешке, а не успешна запажања компатибилности. |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | Изостављање `--live` доводи до неуспеха пре било каквог мрежног повезивања или излазне датотеке. |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | Датирана Learn снимања не могу да прођу јулску проверу доказа на нивоу протокола. |

Да бисте проверили да ли се фасцикла компајлира, покрените `python -m compileall -q .`.

Вратите се на [преглед лекције](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->