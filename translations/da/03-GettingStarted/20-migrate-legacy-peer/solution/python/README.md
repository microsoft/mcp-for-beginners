# Migrér en november-peer i Python

> Denne lektion er målrettet [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Afprøv fastfrosne gamle og nye MCP-peers, og gå kun tilbage til 2025-11-25, hvis du tillader
det, og dokumentér ud fra trafikken, hvilken revision der blev brugt. Læs
[lektionens oversigt](../../README.md) først.

## Forudsætninger og opsætning

Brug Python 3.13.17. I denne mappe:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

På macOS/Linux skal du aktivere med `source .venv/bin/activate` i stedet. Den eneste
fastlåsning er MCP SDK 2.3.0. Testene bruger også `jsonschema`, som SDK'et allerede
afhænger af. Hvis du vil køre dem med pytest, skal du også installere `"pytest>=9.2.0,<10"` også.

## Indholdet af denne mappe

| Fil | Rolle |
| --- | --- |
| `modern_peer.py` | Den migrerede server. `MCPServer` fra SDK 2.3.0 betjener 2026-07-28 og accepterer stadig et `initialize` handshake. |
| `legacy_peer.py` | En fastfrosset 2025-11-25-server. `--discover-error` vælger, hvordan den svarer `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`, eller `silent`. |
| `broken_peer.py` | En peer, der aldrig svarer (`--mode silent`) eller skriver ikke-JSON (`--mode garbage`). |
| `auth_error_peer.py` | En streng 2026-07-28-peer, der afviser kald med -32010, medmindre `WEATHER_TOKEN=let-me-in` er angivet. `--guard-discover` afviser også proben. |
| `http_peer.py` | En lokal Streamable HTTP-peer, der besvarer proben med 401, 403 eller en tom 400. Kun til test. |
| `frozen_wire.py` | Standardbiblioteksbaserede JSON-RPC-hjælpere til de fastfrosne peers. De importerer ikke SDK'et, så en opgradering kan ikke ændre deres bytes. |
| `probe_client.py` | Klienten: en registrerende transport, fallback-politikken og `prove_revision`. |
| `observe_learn.py` | Valgfri, eksplicit `--live` observation af det offentlige Learn-slutpunkt: discovery eller en uafhængigt valgt ældre katalogvisning, aldrig et værktøjskald. |
| `traces/*.jsonl` | Gemte før-, efter- og fallback-spor. |
| `test_migration.py` | 25 offline-tests, inklusive fortolkningen af dateret fjern-evidens. |

## Kør

Prøv hver peer. Standardtimeouten for proben er 10 sekunder, fordi en kold
`MCPServer` kan tage et par sekunder at starte.

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

Forventet output i rækkefølge:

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

Den anden og fjerde kommando afsluttes med kode 1. Tilføj `--trace my-run.jsonl` til
enhver kommando for at beholde dens JSON Lines-spor.

Hvis du vil omskrive de gemte spor, skal du køre `python -W error probe_client.py --record-traces`.
Outputtet er byte-stabilt, så `git diff traces` forbliver tom, medmindre SDK'et eller en
peer ændrer, hvad der sendes over ledningen.

Den valgfrie [fjernobservation](../../remote-observations/README.md) sammenligner
de fastfrosne peers med et dateret offentligt slutpunkt. Netværkskommandoerne kræver
`--live`; ingen af testene nedenfor kontakter denne tjeneste.

## Verificér

```powershell
python -W error -m unittest -v test_migration
```

Eller, hvis pytest er installeret, `python -m pytest -q`. Forvent
`Ran 25 tests` og `OK`. Testpakken
tager cirka 20–60 sekunder, hovedsageligt på grund af opstart af peer-processer. Hver peer
kører lokalt, så den kræver ikke netværk. Tests, der venter på en tavs peer, bruger en
timeout på 0,5 sekunder, som testen selv angiver, og der bruges ingen sleep.

| Test | Hvad den beviser |
| --- | --- |
| `test_discover_success_runs_modern` | (a) A `DiscoverResult` vælger 2026-07-28, og den eneste anmodning før brug af værktøjet er `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) En genkendt `-32022` med `data.supported` prøver igen én gang med en fælles version og sender aldrig `initialize`. Den køres mod SDK-peer'en og den strenge peer. |
| `test_no_mutual_version_never_falls_back` | (b) En `-32022` uden en fælles version udløser `NoMutualVersionError`, ikke et fallback. |
| `test_other_modern_errors_never_fall_back` | `-32020` og `-32021` beviser, at peer'en er moderne, så de aldrig udløser et fallback. |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) -32601, -32602, -32000 og et resultat, der ikke er discovery, udløser alle fallback, så fallback ikke er knyttet til én fejlkode. |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) Intet svar inden for den indsprøjtede timeout udløser fallback, når det er tilladt, og afvises ellers. |
| `test_dead_peer_fails_within_the_bound` | En peer, der hverken svarer på proben eller `initialize` fejler inden for grænsen, og sporet forbliver ubevist. |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | En lydløs nedgradering fejler: en klient, der kræver 2026-07-28, udløser `DowngradeRefusedError`, og `require_modern` udløser `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` sender ingen probe. Den gamle peer kører `tools/call`, SDK'et afviser derefter svaret, og sporkontrollen markerer det. |
| `test_permission_error_on_the_probe_never_falls_back` | En -32010-tilladelsesfejl på proben udløser aldrig `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | Et afvist kald er en fejl i den moderne æra, ikke en grund til at nedgradere. Med tokenet lykkes det samme kald. |
| `test_http_401_and_403_never_trigger_downgrade` | HTTP 401 og 403 på proben udløser `PermissionDeniedError` selv når legacy er tilladt. |
| `test_http_empty_400_falls_back_only_when_allowed` | En tom HTTP 400 er legacy-evidens, så den udløser kun fallback, når det er tilladt. |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | Dokumenterer, hvorfor laboratoriets politik er strengere: SDK 2.3.0 `mode="auto"` nedgraderer ved en ubetinget 401. |
| `test_structured_content_matches_the_output_schema` | `structuredContent` validerer mod den annoncerede `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | Negativt tilfælde. Indhold, der bryder skemaet, afvises i begge perioder. |
| `test_unsupported_feature_is_reported_not_failed` | En manglende funktion eller et manglende værktøj rapporteres som `unsupported` og sender intet. |
| `test_committed_traces_prove_old_and_new` | De gemte spor beviser 2025-11-25 (før), 2026-07-28 (efter), og et tilsigtet fallback. |
| `test_fresh_captures_match_the_committed_traces` | En ny optagelse er identisk med det gemte spor, så en lydløs ændring af trafikken får CI til at fejle. |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` på en `float` parameter udløser `InvalidSignature` når du registrerer værktøjet. |
| `test_observer_refuses_legacy_without_sending_initialize` | En mislykket moderne observation starter aldrig lydløst et legacy-handshake. |
| `test_explicit_legacy_observer_lists_without_calling_tools` | En separat legacy-tilmelding registrerer den forhandlede revision og viser en katalogside uden værktøjsudførelse. |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | HTTP 401 og 403 forbliver fejl, ikke vellykkede kompatibilitetsobservationer. |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | Hvis `--live` udelades, fejler det før nogen netværksforbindelse eller outputfil. |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | De daterede Learn-optagelser kan ikke bestå gate'en for wire-evidence fra juli. |

Hvis du vil kontrollere, at mappen kan kompileres, skal du køre `python -m compileall -q .`.

Tilbage til [lektionens oversigt](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->