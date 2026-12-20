# Migrarea unui peer din noiembrie în Python

> Această lecție vizează [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Probează peer-urile MCP vechi și noi înghețate, revino la 2025-11-25 numai dacă permiți
acest lucru, apoi demonstrează din trafic ce revizie a fost folosită. Citește
[prezentarea lecției](../../README.md) mai întâi.

## Cerințe preliminare și configurare

Folosește Python 3.13.17. În acest director:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Pe macOS/și Linux, activează cu `source .venv/bin/activate` în schimb. Singura
versiune fixată este MCP SDK 2.3.0. Testele folosesc și `jsonschema`, de care SDK-ul deja
depinde. Pentru a le rula cu pytest, instalează `"pytest>=9.2.0,<10"` și acesta.

## Conținutul acestui director

| Fișier | Rol |
| --- | --- |
| `modern_peer.py` | Serverul migrat. `MCPServer` din SDK 2.3.0 servește 2026-07-28 și acceptă în continuare o `initialize` negociere. |
| `legacy_peer.py` | Un server 2025-11-25 înghețat. `--discover-error` determină cum răspunde `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`, sau `silent`. |
| `broken_peer.py` | Un peer care nu răspunde niciodată (`--mode silent`) sau nu scrie JSON valid (`--mode garbage`). |
| `auth_error_peer.py` | Un peer strict 2026-07-28 care refuză apelurile cu -32010 dacă `WEATHER_TOKEN=let-me-in` este configurat. `--guard-discover` refuză și sondarea. |
| `http_peer.py` | Un peer local Streamable HTTP care răspunde la sondare cu 401, 403 sau un răspuns 400 gol. Doar pentru teste. |
| `frozen_wire.py` | Ajutoare JSON-RPC din biblioteca standard pentru peer-urile înghețate. Nu importă SDK-ul, așa că o actualizare nu le poate schimba octeții. |
| `probe_client.py` | Clientul: un transport de înregistrare, politica de fallback și `prove_revision`. |
| `observe_learn.py` | opțională, explicită `--live` observare a endpointului public Learn: discovery sau o listare selectată independent din catalogul legacy, niciodată un apel de instrument. |
| `traces/*.jsonl` | Urme comise pentru înainte, după și fallback. |
| `test_migration.py` | 25 de teste offline, inclusiv interpretarea dovezilor la distanță datate. |

## Rulare

Încearcă fiecare peer. Timeoutul implicit al sondării este de 10 secunde, deoarece un
`MCPServer` poate avea nevoie de câteva secunde pentru a porni.

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

Ieșire așteptată, în ordine:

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

A doua și a patra comandă se încheie cu codul 1. Adaugă `--trace my-run.jsonl` la
orice comandă pentru a păstra urma JSON Lines.

Pentru a rescrie urmele comise, rulează `python -W error probe_client.py --record-traces`.
Ieșirea este stabilă la nivel de octeți, așadar `git diff traces` rămâne gol dacă SDK-ul sau un
peer nu schimbă ce circulă pe fir.

Opționala [observare la distanță](../../remote-observations/README.md) contrastează
peer-urile înghețate cu un endpoint public datat. Comenzile de rețea necesită
`--live`; niciunul dintre testele de mai jos nu contactează serviciul respectiv.

## Verificare

```powershell
python -W error -m unittest -v test_migration
```

Sau, cu pytest instalat, `python -m pytest -q`. Așteaptă-te la
`Ran 25 tests` și `OK`. Suita
durează circa 20–60 de secunde, în mare parte pentru pornirea proceselor peer. Fiecare peer
rulează local, deci nu are nevoie de rețea. Testele care așteaptă un peer tăcut folosesc un
timeout de 0,5 secunde furnizat de test, fără nicio pauză artificială.

| Test | Ce demonstrează |
| --- | --- |
| `test_discover_success_runs_modern` | (a) Un `DiscoverResult` selectează 2026-07-28, iar singura solicitare înainte de utilizarea instrumentului este `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) O eroare recunoscută `-32022` cu `data.supported` încearcă din nou o dată cu o versiune comună și nu trimite niciodată `initialize`. Rulează cu peer-ul SDK și peer-ul strict. |
| `test_no_mutual_version_never_falls_back` | (b) Un `-32022` fără versiune comună ridică `NoMutualVersionError`, nu face fallback. |
| `test_other_modern_errors_never_fall_back` | `-32020` și `-32021` dovedesc că peer-ul este modern, deci nu declanșează niciodată un fallback. |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) -32601, -32602, -32000 și un rezultat care nu este de discovery declanșează toate fallbackul, deci acesta nu depinde de un singur cod de eroare. |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) Lipsa unui răspuns în intervalul timeoutului injectat declanșează fallbackul când este permis și este refuzată în caz contrar. |
| `test_dead_peer_fails_within_the_bound` | Un peer care nu răspunde nici la sondare, nici la `initialize` eșuează în limita de timp, iar urma rămâne nedovedită. |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | O retrogradare silențioasă eșuează: un client care impune 2026-07-28 ridică `DowngradeRefusedError`, iar `require_modern` ridică `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` nu trimite nicio sondare. Peer-ul vechi rulează `tools/call`, SDK-ul respinge apoi răspunsul, iar verificarea urmei îl semnalează. |
| `test_permission_error_on_the_probe_never_falls_back` | O eroare de permisiune -32010 la sondare nu declanșează niciodată `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | Un apel refuzat este un eșec în era modernă, nu un motiv pentru downgrade. Cu tokenul, același apel reușește. |
| `test_http_401_and_403_never_trigger_downgrade` | HTTP 401 și 403 la sondare ridică `PermissionDeniedError` chiar și când legacy este permis. |
| `test_http_empty_400_falls_back_only_when_allowed` | Un HTTP 400 gol este o dovadă de legacy, deci face fallback doar când este permis. |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | Documentează de ce politica laboratorului este mai strictă: SDK 2.3.0 `mode="auto"` face downgrade la un 401 simplu. |
| `test_structured_content_matches_the_output_schema` | `structuredContent` validează în raport cu valoarea anunțată `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | Caz negativ. Conținutul care încalcă schema este respins în ambele ere. |
| `test_unsupported_feature_is_reported_not_failed` | O capabilitate sau un instrument lipsă este raportat ca `unsupported` și nu trimite nimic. |
| `test_committed_traces_prove_old_and_new` | Urmele comise demonstrează 2025-11-25 (înainte), 2026-07-28 (după), și un fallback intenționat. |
| `test_fresh_captures_match_the_committed_traces` | O captură nouă este identică cu urma comisă, așa că o schimbare silențioasă a traficului eșuează în CI. |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` pentru un `float` parametru ridică `InvalidSignature` când înregistrezi instrumentul. |
| `test_observer_refuses_legacy_without_sending_initialize` | O observație modernă eșuată nu pornește niciodată în mod silențios o negociere legacy. |
| `test_explicit_legacy_observer_lists_without_calling_tools` | Un opt-in legacy separat înregistrează revizia negociată și listează o pagină de catalog fără execuția instrumentului. |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | HTTP 401 și 403 rămân erori, nu observații de compatibilitate reușite. |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | Omiterea `--live` eșuează înaintea oricărei conexiuni de rețea sau a creării fișierului de ieșire. |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | Capturile Learn datate nu pot trece de pragul dovezilor wire din iulie. |

Pentru a verifica prin compilare directorul, rulează `python -m compileall -q .`.

Revino la [prezentarea lecției](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->