# Migrarea unui peer din noiembrie în Python

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Testează peer-urile MCP vechi și noi, înghețate, revino la 2025-11-25 numai dacă permiți
acest lucru și dovedește din comunicația de pe fir ce revizie a fost folosită. Citește
[prezentarea lecției](../../README.md) mai întâi.

## Cerințe preliminare și configurare

Folosește Python 3.13.17. În acest director:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Pe macOS/și Linux, activează cu `source .venv/bin/activate` în schimb. Singura
versiune fixată este MCP SDK 2.3.0. Testele folosesc și `jsonschema`, de care SDK-ul depinde deja.
depinde. Pentru a le rula cu pytest, instalează și `"pytest>=9.2.0,<10"` această dependență.

## Ce se află în acest dosar

| Fișier | Rol |
| --- | --- |
| `modern_peer.py` | Serverul migrat. `MCPServer` din SDK 2.3.0 oferă versiunea 2026-07-28 și acceptă în continuare o `initialize` negociere. |
| `legacy_peer.py` | Un server 2025-11-25 înghețat. `--discover-error` alege cum răspunde `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`, sau `silent`. |
| `broken_peer.py` | Un peer care nu răspunde niciodată (`--mode silent`) sau nu scrie JSON valid (`--mode garbage`). |
| `auth_error_peer.py` | Un peer strict 2026-07-28 care refuză apelurile cu -32010 dacă nu este setat `WEATHER_TOKEN=let-me-in` este setat. `--guard-discover` refuză și verificarea. |
| `http_peer.py` | Un peer HTTP Streamable local care răspunde verificării cu 401, 403 sau un răspuns 400 gol. Doar pentru teste. |
| `frozen_wire.py` | Ajutoare JSON-RPC din biblioteca standard pentru peer-urile înghețate. Nu importă SDK-ul, așa că o actualizare nu le poate schimba octeții. |
| `probe_client.py` | Clientul: un transport care înregistrează, politica de fallback și `prove_revision`. |
| `observe_learn.py` | Observarea opțională și explicită `--live` a endpointului public Learn: descoperire sau listarea unui catalog vechi selectat independent, niciodată un apel de tool. |
| `traces/*.jsonl` | Urme înainte, după și de fallback, incluse în depozit. |
| `test_migration.py` | 25 de teste offline, inclusiv interpretarea dovezilor remote datate. |

## Rulare

Încearcă fiecare peer. Valoarea implicită a timeoutului verificării este de 10 secunde, deoarece o pornire la rece a unui
`MCPServer` poate dura câteva secunde.

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

Rezultatul așteptat, în ordine:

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

Pentru a rescrie urmele incluse în depozit, rulează `python -W error probe_client.py --record-traces`.
Rezultatul este stabil la nivel de octet, așa că `git diff traces` rămâne gol dacă SDK-ul sau un
peer nu schimbă ceea ce transmite pe fir.

Opționala [observare remote](../../remote-observations/README.md) compară
peer-urile înghețate cu un endpoint public datat. Comenzile de rețea necesită
`--live`; niciunul dintre testele de mai jos nu contactează acel serviciu.

## Verificare

```powershell
python -W error -m unittest -v test_migration
```

Sau, dacă pytest este instalat, `python -m pytest -q`. Așteaptă-te la
`Ran 25 tests` și `OK`. Suita
durează aproximativ 20–60 de secunde, în principal pentru pornirea proceselor peer. Fiecare peer
rulează local, deci nu are nevoie de rețea. Testele care așteaptă un peer silențios folosesc un
timeout de 0,5 secunde, transmis de test, și nu există nicio pauză artificială.

| Test | Ce demonstrează |
| --- | --- |
| `test_discover_success_runs_modern` | (a) Un `DiscoverResult` selectează 2026-07-28, iar singura cerere înainte de folosirea unui tool este `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) Un `-32022` recunoscut, cu `data.supported` reîncearcă o dată folosind o versiune comună și nu trimite niciodată `initialize`. Rulează împotriva peer-ului SDK și a peer-ului strict. |
| `test_no_mutual_version_never_falls_back` | (b) Un `-32022` fără nicio versiune comună generează `NoMutualVersionError`, nu un fallback. |
| `test_other_modern_errors_never_fall_back` | `-32020` și `-32021` dovedesc că peer-ul este modern, deci nu declanșează niciodată un fallback. |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) -32601, -32602, -32000 și un rezultat care nu indică descoperirea duc toate la fallback, deci fallbackul nu depinde de un singur cod de eroare. |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) Lipsa unui răspuns până la expirarea timeoutului injectat declanșează fallbackul dacă este permis și este refuzată în caz contrar. |
| `test_dead_peer_fails_within_the_bound` | Un peer care nu răspunde nici la verificare, nici la `initialize` eșuează în limita de timp, iar urma rămâne nedovedită. |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | O retrogradare silențioasă eșuează: un client care impune 2026-07-28 generează `DowngradeRefusedError`, iar `require_modern` generează `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` nu trimite nicio verificare. Peer-ul vechi rulează `tools/call`, SDK-ul respinge apoi răspunsul, iar verificarea urmei semnalează problema. |
| `test_permission_error_on_the_probe_never_falls_back` | O eroare de permisiune -32010 la verificare nu declanșează niciodată `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | Un apel refuzat reprezintă un eșec în era modernă, nu un motiv de retrogradare. Cu tokenul, același apel reușește. |
| `test_http_401_and_403_never_trigger_downgrade` | Răspunsurile HTTP 401 și 403 la verificare generează `PermissionDeniedError` chiar și atunci când versiunea veche este permisă. |
| `test_http_empty_400_falls_back_only_when_allowed` | Un răspuns HTTP 400 gol este o dovadă de versiune veche, așa că declanșează fallbackul numai dacă este permis. |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | Documentează de ce politica laboratorului este mai strictă: SDK 2.3.0 `mode="auto"` face retrogradare la un răspuns 401 simplu. |
| `test_structured_content_matches_the_output_schema` | `structuredContent` validează în raport cu valoarea `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | Caz negativ. Conținutul care nu respectă schema este respins în ambele ere. |
| `test_unsupported_feature_is_reported_not_failed` | O capabilitate sau unealtă lipsă este raportată ca `unsupported` și nu trimite nimic. |
| `test_committed_traces_prove_old_and_new` | Urmele incluse în depozit demonstrează că 2025-11-25 a fost folosit (înainte), 2026-07-28 (și după), precum și un fallback intenționat. |
| `test_fresh_captures_match_the_committed_traces` | O captură nouă este identică cu urma inclusă în depozit, astfel că o schimbare silențioasă a comunicației de pe fir face CI să eșueze. |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` pe un `float` parametru generează `InvalidSignature` la înregistrarea tool-ului. |
| `test_observer_refuses_legacy_without_sending_initialize` | O observare modernă eșuată nu inițiază niciodată în mod silențios o negociere veche. |
| `test_explicit_legacy_observer_lists_without_calling_tools` | O opțiune separată pentru versiunea veche înregistrează revizia negociată și listează o pagină de catalog fără a executa un tool. |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | Răspunsurile HTTP 401 și 403 rămân erori, nu observații de compatibilitate reușite. |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | Lipsa lui `--live` eșuează înainte de orice conexiune la rețea sau fișier de ieșire. |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | Capturile Learn datate nu pot trece verificarea dovezilor de comunicație de pe fir din iulie. |

Pentru a verifica prin compilare acest dosar, rulează `python -m compileall -q .`.

Revino la [prezentarea lecției](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->