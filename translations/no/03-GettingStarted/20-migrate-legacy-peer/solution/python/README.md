# Migrer en november-peer i Python

> Denne leksjonen tar for seg [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Undersøk fastlåste gamle og nye MCP-peers, gå tilbake til 2025-11-25 bare når du tillater
det, og bevis fra trafikken hvilken revisjon som ble brukt. Les
[leksjonsoversikten](../../README.md) først.

## Forutsetninger og oppsett

Bruk Python 3.13.17. I denne katalogen:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

På macOS/Linux aktiverer du med `source .venv/bin/activate` i stedet. Den eneste
låste avhengigheten er MCP SDK 2.3.0. Testene bruker også `jsonschema`, som SDK-et allerede
er avhengig av. For å kjøre dem med pytest må du også installere `"pytest>=9.2.0,<10"` det.

## Innholdet i denne mappen

| Fil | Rolle |
| --- | --- |
| `modern_peer.py` | Den migrerte serveren. `MCPServer` fra SDK 2.3.0 betjener 2026-07-28 og godtar fortsatt en `initialize` håndtrykk. |
| `legacy_peer.py` | En fastlåst server for 2025-11-25. `--discover-error` bestemmer hvordan den svarer `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`, eller `silent`. |
| `broken_peer.py` | En peer som aldri svarer (`--mode silent`) eller skriver ugyldig JSON (`--mode garbage`). |
| `auth_error_peer.py` | En streng peer for 2026-07-28 som avviser kall med -32010 med mindre `WEATHER_TOKEN=let-me-in` er angitt. `--guard-discover` avviser også proben. |
| `http_peer.py` | En lokal Streamable HTTP-peer som svarer på proben med 401, 403 eller en tom 400. Bare for tester. |
| `frozen_wire.py` | JSON-RPC-hjelpere fra standardbiblioteket for de fastlåste peer-ene. De importerer ikke SDK-et, så en oppgradering kan ikke endre bytene deres. |
| `probe_client.py` | Klienten: en transport som registrerer trafikk, reservepolicyen og `prove_revision`. |
| `observe_learn.py` | Valgfri, eksplisitt `--live` observasjon av det offentlige Learn-endepunktet: oppdagelse eller en uavhengig valgt eldre katalogoppføring, aldri et verktøykall. |
| `traces/*.jsonl` | Spor fra før, etter og reserveovergang. |
| `test_migration.py` | 25 frakoblede tester, inkludert tolkning av datert ekstern dokumentasjon. |

## Kjør

Prøv hver peer. Standard tidsavbrudd for proben er 10 sekunder, fordi en nystartet
`MCPServer` kan bruke noen sekunder på å starte.

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

Forventet utskrift, i rekkefølge:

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

Den andre og fjerde kommandoen avsluttes med kode 1. Legg til `--trace my-run.jsonl` i
en hvilken som helst kommando for å beholde JSON Lines-sporet.

Kjør `python -W error probe_client.py --record-traces`.
Utskriften er stabil på bytenivå, så `git diff traces` forblir tom med mindre SDK-et eller en
peer endrer det som sendes over nettet.

Den valgfrie [eksterne observasjonen](../../remote-observations/README.md) sammenligner
de fastlåste peer-ene med et datert offentlig endepunkt. Nettverkskommandoene krever
`--live`; ingen av testene nedenfor kontakter denne tjenesten.

## Bekreft

```powershell
python -W error -m unittest -v test_migration
```

Eller, hvis pytest er installert, `python -m pytest -q`. Forvent
`Ran 25 tests` og `OK`.
Testpakken tar omtrent 20–60 sekunder, hovedsakelig på grunn av oppstart av peer-prosesser. Hver peer
kjører lokalt, så den trenger ikke nettverk. Tester som venter på en taus peer, bruker et
tidsavbrudd på 0,5 sekunder som sendes inn av testen; ingenting bruker sleep.

| Test | Hva den beviser |
| --- | --- |
| `test_discover_success_runs_modern` | (a) En `DiscoverResult` velger 2026-07-28, og den eneste forespørselen før verktøybruk er `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) En gjenkjent `-32022` med `data.supported` gjentas én gang med en gjensidig støttet versjon og sender aldri `initialize`. Den kjøres mot SDK-peer-en og den strenge peer-en. |
| `test_no_mutual_version_never_falls_back` | (b) En `-32022` uten noen gjensidig støttet versjon utløser `NoMutualVersionError`, ikke reserveovergang. |
| `test_other_modern_errors_never_fall_back` | `-32020` og `-32021` beviser at peer-en er moderne, så de utløser aldri en reserveovergang. |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) -32601, -32602, -32000 og et resultat som ikke kan oppdages, fører alle til reserveovergang, så den er ikke knyttet til én enkelt feilkode. |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) Manglende svar innenfor det angitte tidsavbruddet fører til reserveovergang når det er tillatt, og avvises ellers. |
| `test_dead_peer_fails_within_the_bound` | En peer som verken svarer på proben eller `initialize` mislykkes innenfor tidsgrensen, og sporet forblir uverifisert. |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | En stille nedgradering mislykkes: en klient som krever 2026-07-28, utløser `DowngradeRefusedError`, og `require_modern` utløser `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` sender ingen probe. Den gamle peer-en kjører `tools/call`, SDK-et avviser deretter svaret, og sporkontrollen fanger opp dette. |
| `test_permission_error_on_the_probe_never_falls_back` | En -32010-tillatelsesfeil på proben utløser aldri `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | Et avvist kall er en feil i den moderne epoken, ikke en grunn til å gå tilbake. Med tokenet lykkes det samme kallet. |
| `test_http_401_and_403_never_trigger_downgrade` | HTTP 401 og 403 på proben utløser `PermissionDeniedError` selv når eldre versjoner er tillatt. |
| `test_http_empty_400_falls_back_only_when_allowed` | En tom HTTP 400 er et tegn på en eldre versjon, så den fører bare til reserveovergang når det er tillatt. |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | Dokumenterer hvorfor laboratoriets policy er strengere: SDK 2.3.0 `mode="auto"` går tilbake til en eldre versjon ved en enkel 401. |
| `test_structured_content_matches_the_output_schema` | `structuredContent` validerer mot den annonserte `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | Negativt tilfelle. Innhold som bryter skjemaet, avvises i begge epoker. |
| `test_unsupported_feature_is_reported_not_failed` | En manglende funksjon eller et manglende verktøy rapporteres som `unsupported` og sender ingenting. |
| `test_committed_traces_prove_old_and_new` | De lagrede sporene beviser 2025-11-25 (før), 2026-07-28 (etter), og en tilsiktet reserveovergang. |
| `test_fresh_captures_match_the_committed_traces` | Et nytt opptak samsvarer med det lagrede sporet, så en stille endring i trafikken fører til at CI feiler. |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` på en `float` parameter utløser `InvalidSignature` når du registrerer verktøyet. |
| `test_observer_refuses_legacy_without_sending_initialize` | En mislykket moderne observasjon starter aldri stille et eldre håndtrykk. |
| `test_explicit_legacy_observer_lists_without_calling_tools` | Et separat valg for eldre versjoner registrerer den forhandlede revisjonen og viser en katalogside uten å kjøre verktøy. |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | HTTP 401 og 403 forblir feil, ikke vellykkede kompatibilitetsobservasjoner. |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | Hvis du utelater `--live` feiler det før noen nettverkstilkobling eller utdatafil opprettes. |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | De daterte Learn-opptakene kan ikke bestå beviskravet for juli-trafikken. |

Kjør følgende for å kontrollere at mappen kan kompileres: `python -m compileall -q .`.

Gå tilbake til [leksjonsoversikten](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->