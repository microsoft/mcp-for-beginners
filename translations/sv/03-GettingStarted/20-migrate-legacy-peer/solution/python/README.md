# Migrera en november-peer i Python

> Den här lektionen riktar sig mot [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Testa frysta gamla och nya MCP-peers, använd återgång till 2025-11-25 endast när du tillåter
det, och bevisa från trafiken vilken revision som kördes. Läs
[lektionsöversikten](../../README.md) först.

## Förkunskaper och konfiguration

Använd Python 3.13.17. I den här katalogen:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

På macOS/Linux, aktivera med `source .venv/bin/activate` i stället. Den enda
låsningen är MCP SDK 2.3.0. Tester använder också `jsonschema`, som SDK:t redan
är beroende av. För att köra dem med pytest installerar du `"pytest>=9.2.0,<10"` också.

## Innehållet i den här mappen

| Fil | Roll |
| --- | --- |
| `modern_peer.py` | Den migrerade servern. `MCPServer` från SDK 2.3.0 tillhandahåller 2026-07-28 och accepterar fortfarande en `initialize` handskakning. |
| `legacy_peer.py` | En fryst server för 2025-11-25. `--discover-error` väljer hur den svarar `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`, eller `silent`. |
| `broken_peer.py` | En peer som aldrig svarar (`--mode silent`) eller skriver icke-JSON (`--mode garbage`). |
| `auth_error_peer.py` | En strikt peer för 2026-07-28 som avvisar anrop med -32010 om inte `WEATHER_TOKEN=let-me-in` är inställt. `--guard-discover` avvisar också proben. |
| `http_peer.py` | En lokal Streamable HTTP-peer som svarar på proben med 401, 403 eller en tom 400. Endast tester. |
| `frozen_wire.py` | JSON-RPC-hjälpare från standardbiblioteket för de frysta peers. De importerar inte SDK:t, så en uppgradering kan inte ändra deras byte. |
| `probe_client.py` | Klienten: en inspelande transport, återgångspolicyn och `prove_revision`. |
| `observe_learn.py` | Valfri, uttrycklig `--live` observation av den offentliga Learn-slutpunkten: upptäckt eller en oberoende vald äldre kataloglista, aldrig ett verktygsanrop. |
| `traces/*.jsonl` | Incheckade spårningar före, efter och vid återgång. |
| `test_migration.py` | 25 offline-tester, inklusive tolkningen av daterade fjärrevidens. |

## Kör

Testa varje peer. Standardtidsgränsen för proben är 10 sekunder, eftersom en kall
`MCPServer` kan ta några sekunder att starta.

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

Förväntad utdata, i ordning:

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

Det andra och fjärde kommandot avslutas med kod 1. Lägg till `--trace my-run.jsonl` till
valfritt kommando för att behålla dess JSON Lines-spårning.

Om du vill skriva om de incheckade spårningarna kör du `python -W error probe_client.py --record-traces`.
Utdata är byte-stabil, så `git diff traces` förblir tom om inte SDK:t eller en
peer ändrar det som skickas över nätet.

Den valfria [fjärrobservationen](../../remote-observations/README.md) jämför
de frysta peers med en daterad offentlig slutpunkt. Nätverkskommandona kräver
`--live`; ingen av testerna nedan kontaktar den tjänsten.

## Verifiera

```powershell
python -W error -m unittest -v test_migration
```

Eller, om pytest är installerat, `python -m pytest -q`. Räkna med
`Ran 25 tests` och `OK`. Testsviten
tar cirka 20–60 sekunder, mestadels för att starta peer-processer. Varje peer
körs lokalt, så ingen nätverksanslutning behövs. Tester som väntar på en tyst peer använder en
tidsgräns på 0,5 sekunder som skickas in av testet, och inget väntar genom sömn.

| Test | Vad den bevisar |
| --- | --- |
| `test_discover_success_runs_modern` | (a) A `DiscoverResult` väljer 2026-07-28, och den enda begäran före verktygsanvändning är `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) Ett igenkänt `-32022` med `data.supported` försöker igen en gång med en gemensam version och skickar aldrig `initialize`. Det körs mot SDK-peeren och den strikta peeren. |
| `test_no_mutual_version_never_falls_back` | (b) Ett `-32022` utan någon gemensam version utlöser `NoMutualVersionError`, inte en återgång. |
| `test_other_modern_errors_never_fall_back` | `-32020` och `-32021` bevisar att peeren är modern, så de utlöser aldrig en återgång. |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) -32601, -32602, -32000 och ett resultat som inte går att upptäcka leder alla till återgång, så återgången är inte knuten till en enda felkod. |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) Inget svar inom den injicerade tidsgränsen leder till återgång när det är tillåtet, och avvisas annars. |
| `test_dead_peer_fails_within_the_bound` | En peer som varken svarar på proben eller `initialize` misslyckas inom tidsgränsen, och spårningen förblir obekräftad. |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | En tyst nedgradering misslyckas: en klient som kräver 2026-07-28 utlöser `DowngradeRefusedError`, och `require_modern` utlöser `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` skickar ingen probe. Den gamla peeren körs `tools/call`, SDK:t avvisar sedan svaret och spårningsskyddet flaggar det. |
| `test_permission_error_on_the_probe_never_falls_back` | Ett behörighetsfel -32010 på proben utlöser aldrig `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | Ett avvisat anrop är ett fel i den moderna eran, inte ett skäl att nedgradera. Med token lyckas samma anrop. |
| `test_http_401_and_403_never_trigger_downgrade` | HTTP 401 och 403 på proben utlöser `PermissionDeniedError` även när äldre version tillåts. |
| `test_http_empty_400_falls_back_only_when_allowed` | En tom HTTP 400 är äldre evidens, så återgång sker endast när det tillåts. |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | Dokumenterar varför labbets policy är striktare: SDK 2.3.0 `mode="auto"` nedgraderar vid ett naket 401. |
| `test_structured_content_matches_the_output_schema` | `structuredContent` validerar mot det annonserade `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | Negativt testfall. Innehåll som bryter mot schemat avvisas i båda erorna. |
| `test_unsupported_feature_is_reported_not_failed` | En saknad funktion eller ett saknat verktyg rapporteras som `unsupported` och skickar ingenting. |
| `test_committed_traces_prove_old_and_new` | De incheckade spårningarna bevisar 2025-11-25 (före), 2026-07-28 (efter), och en avsiktlig återgång. |
| `test_fresh_captures_match_the_committed_traces` | En ny inspelning matchar den incheckade spårningen, så en tyst förändring av trafiken misslyckas i CI. |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` på en `float` parameter utlöser `InvalidSignature` när du registrerar verktyget. |
| `test_observer_refuses_legacy_without_sending_initialize` | En misslyckad modern observation startar aldrig tyst en äldre handskakning. |
| `test_explicit_legacy_observer_lists_without_calling_tools` | Ett separat äldre opt-in registrerar den förhandlade revisionen och listar en katalogsida utan verktygskörning. |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | HTTP 401 och 403 förblir fel, inte lyckade kompatibilitetsobservationer. |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | Att utelämna `--live` misslyckas innan någon nätverksanslutning eller utdatafil skapas. |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | De daterade Learn-inspelningarna kan inte klara evidensgrinden för julitrafiken. |

Om du vill kontrollera att mappen går att kompilera kör du `python -m compileall -q .`.

Återgå till [lektionsöversikten](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->