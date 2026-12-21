# Mag-migrate ng November peer sa Python

> Tinutukoy ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Suriin ang mga nakapirming luma at bagong MCP peer, mag-fallback sa 2025-11-25 lamang kapag pinahihintulutan mo
ito, at patunayan mula sa wire kung aling rebisyon ang ginamit. Basahin muna ang
[buod ng aralin](../../README.md) .

## Mga paunang kailangan at setup

Gamitin ang Python 3.13.17. Sa direktoryong ito:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Sa macOS/Linux, buhayin gamit ang `source .venv/bin/activate` sa halip. Ang tanging naka-pin na dependency ay
MCP SDK 2.3.0. Ginagamit din ng mga test ang `jsonschema`, na kailangan na rin ng SDK bilang dependency.
Para patakbuhin ang mga ito gamit ang pytest, i-install din ang `"pytest>=9.2.0,<10"` .

## Mga laman ng folder na ito

| File | Gamit |
| --- | --- |
| `modern_peer.py` | Ang na-migrate na server. `MCPServer` mula sa SDK 2.3.0 ay naghahatid ng 2026-07-28 at tumatanggap pa rin ng `initialize` handshake. |
| `legacy_peer.py` | Isang nakapirming server na 2025-11-25. `--discover-error` pinipili kung paano ito sasagot `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`, o `silent`. |
| `broken_peer.py` | Isang peer na hindi sumasagot kailanman (`--mode silent`) o nagsusulat ng hindi JSON (`--mode garbage`). |
| `auth_error_peer.py` | Isang mahigpit na peer na 2026-07-28 na tumatanggi sa mga tawag gamit ang -32010 maliban kung nakatakda ang `WEATHER_TOKEN=let-me-in` ay nakatakda. `--guard-discover` tumatanggi rin sa probe. |
| `http_peer.py` | Isang lokal na Streamable HTTP peer na sumasagot sa probe ng 401, 403, o walang laman na 400. Para lang sa mga test. |
| `frozen_wire.py` | Mga JSON-RPC helper na gumagamit ng standard library para sa mga nakapirming peer. Hindi nila ini-import ang SDK, kaya hindi mababago ng pag-upgrade ang mga byte na ipinapadala nila. |
| `probe_client.py` | Ang client: isang recording transport, ang patakaran sa fallback, at `prove_revision`. |
| `observe_learn.py` | Opsyonal at hayagang `--live` pagmamasid sa pampublikong Learn endpoint: discovery o isang catalog listing ng legacy na pinili nang hiwalay, hindi kailanman tool call. |
| `traces/*.jsonl` | Mga naka-commit na trace bago, pagkatapos, at sa fallback. |
| `test_migration.py` | 25 offline na test, kabilang ang pagpapakahulugan sa napetsahang remote na ebidensiya. |

## Patakbuhin

Subukan ang bawat peer. Ang default na timeout ng probe ay 10 segundo, dahil maaaring abutin ng ilang segundo bago magsimula ang
`MCPServer` kapag bagong simula ito.

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

Inaasahang output, ayon sa pagkakasunod-sunod:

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

Lumalabas ang ikalawa at ikaapat na command na may code 1. Idagdag ang `--trace my-run.jsonl` sa
anumang command para mapanatili ang trace nito sa JSON Lines.

Para muling isulat ang mga naka-commit na trace, patakbuhin ang `python -W error probe_client.py --record-traces`.
Pare-pareho ang output sa antas ng byte, kaya `git diff traces` ay mananatiling walang laman maliban kung babaguhin ng SDK o ng isang
peer ang ipinapadala sa wire.

Inihahambing ng opsyonal na [remote na obserbasyon](../../remote-observations/README.md) ang mga nakapirming peer sa isang pampublikong endpoint na may petsa. Kailangan ng mga network command nito ang
; wala sa mga test sa ibaba ang kumokonekta sa serbisyong iyon.
`--live`; wala sa mga test sa ibaba ang kumokontak sa serbisyong iyon.

## Beripikahin

```powershell
python -W error -m unittest -v test_migration
```

O, kung naka-install ang pytest, patakbuhin ang `python -m pytest -q`. Asahan ang
`Ran 25 tests` at `OK`. Tumatagal nang mga 20–60 segundo ang
suite, karamihan ay sa pagsisimula ng mga proseso ng peer. Lahat ng peer ay
tumatakbo nang lokal kaya hindi kailangan ng network. Gumagamit ng
0.5 segundong timeout ang mga test na naghihintay sa peer na walang tugon; ipinapasa ito ng test, at walang paghihintay sa pamamagitan ng sleep.

| Test | Ano ang pinatutunayan nito |
| --- | --- |
| `test_discover_success_runs_modern` | (a) Isang `DiscoverResult` ang pumipili sa 2026-07-28, at ang tanging kahilingan bago gumamit ng tool ay `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) Ang kinikilalang `-32022` na may `data.supported` ay muling sumusubok nang isang beses gamit ang magkaparehong bersiyon at hindi kailanman nagpapadala ng `initialize`. Tumatakbo ito laban sa SDK peer at sa mahigpit na peer. |
| `test_no_mutual_version_never_falls_back` | (b) Ang `-32022` na walang magkaparehong bersiyon ay nagdudulot ng `NoMutualVersionError`, hindi ng fallback. |
| `test_other_modern_errors_never_fall_back` | `-32020` at `-32021` ay nagpapatunay na makabago ang peer, kaya hindi kailanman nagti-trigger ng fallback. |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) -32601, -32602, -32000, at resultang hindi discovery ay pawang nagti-trigger ng fallback, kaya hindi nakatali ang fallback sa iisang error code. |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) Ang kawalan ng tugon sa loob ng ibinigay na timeout ay nagti-trigger ng fallback kapag pinahihintulutan ito, at tinatanggihan naman kung hindi. |
| `test_dead_peer_fails_within_the_bound` | Ang peer na hindi sumasagot sa probe o sa `initialize` ay nabibigo sa loob ng itinakdang limitasyon, at nananatiling hindi napatunayan ang trace. |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | Nabibigo ang tahimik na pag-downgrade: nagdudulot ng error ang client na nangangailangan ng 2026-07-28 `DowngradeRefusedError`, at ang `require_modern` ay nagdudulot ng error `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` ay hindi nagpapadala ng probe. Tumatakbo ang lumang peer gamit ang `tools/call`, pagkatapos ay tinatanggihan ng SDK ang tugon at tinutukoy ito ng trace guard. |
| `test_permission_error_on_the_probe_never_falls_back` | Ang error sa pahintulot na -32010 sa probe ay hindi kailanman nagti-trigger ng `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | Ang tinanggihang tawag ay kabiguan sa makabagong panahon, hindi dahilan para mag-downgrade. Nagiging matagumpay ang parehong tawag kapag may token. |
| `test_http_401_and_403_never_trigger_downgrade` | Ang HTTP 401 at 403 sa probe ay nagdudulot ng `PermissionDeniedError` kahit pinahihintulutan ang legacy. |
| `test_http_empty_400_falls_back_only_when_allowed` | Ebidensiya ng legacy ang walang lamang HTTP 400, kaya magfa-fallback lamang ito kapag pinahihintulutan. |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | Ipinapaliwanag kung bakit mas mahigpit ang patakaran ng lab: nagda-downgrade ang SDK 2.3.0 `mode="auto"` kapag simpleng 401 lang ang natanggap. |
| `test_structured_content_matches_the_output_schema` | `structuredContent` nagbe-beripika laban sa ipinahayag na `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | Negatibong kaso. Tinatanggihan sa parehong panahon ang content na lumalabag sa schema. |
| `test_unsupported_feature_is_reported_not_failed` | Iniuulat bilang `unsupported` ang nawawalang capability o tool at walang ipinapadala. |
| `test_committed_traces_prove_old_and_new` | Pinatutunayan ng mga naka-commit na trace ang 2025-11-25 (bago), 2026-07-28 (pagkatapos), at ang sinadyang fallback. |
| `test_fresh_captures_match_the_committed_traces` | Kapag tumutugma ang bagong kuha sa naka-commit na trace, mabibigo ang CI kung may tahimik na pagbabago sa wire. |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` sa isang `float` parameter ay nagdudulot ng error `InvalidSignature` kapag nirerehistro mo ang tool. |
| `test_observer_refuses_legacy_without_sending_initialize` | Hindi kailanman tahimik na nagsisimula ng legacy handshake ang nabigong modernong obserbasyon. |
| `test_explicit_legacy_observer_lists_without_calling_tools` | Itinatala ng hiwalay na pag-opt in sa legacy ang napagkasunduang rebisyon at inililista ang isang pahina ng catalog nang hindi nagpapatakbo ng tool. |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | Nananatiling mga error ang HTTP 401 at 403, hindi matagumpay na mga obserbasyon ng compatibility. |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | Ang hindi pagsasama ng `--live` ay nagdudulot ng pagkabigo bago magkaroon ng anumang koneksyon sa network o output file. |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | Hindi makapapasa sa pagsusuri ng wire evidence para sa Hulyo ang mga napetsahang Learn capture. |

Para tiyaking nako-compile ang folder, patakbuhin ang `python -m compileall -q .`.

Bumalik sa [buod ng aralin](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->