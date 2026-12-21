# Migruj listopadowego peera w Pythonie

> Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sprawdź zamrożone peery starej i nowej wersji MCP, korzystaj z wersji zapasowej 2025-11-25 tylko wtedy, gdy na to pozwolisz,
i udowodnij na podstawie komunikacji przewodowej, która wersja została użyta. Najpierw przeczytaj
[omówienie lekcji](../../README.md) .

## Wymagania wstępne i konfiguracja

Użyj Pythona 3.13.17. W tym katalogu:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

W systemie macOS/i Linuxie aktywuj środowisko za pomocą `source .venv/bin/activate` zamiast tego. Jedyną
przypiętą zależnością jest MCP SDK 2.3.0. Testy korzystają również z `jsonschema`, od której SDK już
zależy. Aby uruchamiać testy za pomocą pytest, zainstaluj także `"pytest>=9.2.0,<10"` .

## Zawartość tego folderu

| Plik | Rola |
| --- | --- |
| `modern_peer.py` | Zmigrowany serwer. `MCPServer` z SDK 2.3.0 obsługuje wersję 2026-07-28 i nadal akceptuje `initialize` uzgadnianie wersji. |
| `legacy_peer.py` | Zamrożony serwer 2025-11-25. `--discover-error` decyduje, jak odpowiada `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`, lub `silent`. |
| `broken_peer.py` | Peer, który nigdy nie odpowiada (`--mode silent`) ani nie wysyła danych innych niż JSON (`--mode garbage`). |
| `auth_error_peer.py` | Ścisły peer 2026-07-28, który odmawia obsługi wywołań z kodem -32010, chyba że ustawiono `WEATHER_TOKEN=let-me-in` . `--guard-discover` odmawia również odpowiedzi na sondę. |
| `http_peer.py` | Lokalny peer Streamable HTTP, który odpowiada na sondę kodem 401, 403 lub pustym kodem 400. Tylko do testów. |
| `frozen_wire.py` | Pomocnicze funkcje JSON-RPC ze standardowej biblioteki dla zamrożonych peerów. Nie importują SDK, więc aktualizacja nie może zmienić wysyłanych przez nie bajtów. |
| `probe_client.py` | Klient: transport rejestrujący komunikację, zasady użycia wersji zapasowej oraz `prove_revision`. |
| `observe_learn.py` | Opcjonalna, jawna `--live` obserwacja publicznego punktu końcowego Learn: wykrywanie albo niezależnie wybrany wykaz starszego katalogu, nigdy wywołanie narzędzia. |
| `traces/*.jsonl` | Zatwierdzone ślady komunikacji sprzed aktualizacji, po niej oraz użycia wersji zapasowej. |
| `test_migration.py` | 25 testów offline, w tym interpretacja datowanych zdalnych dowodów. |

## Uruchomienie

Wypróbuj każdy peer. Domyślny limit czasu sondy wynosi 10 sekund, ponieważ uruchomienie nieużywanego od pewnego czasu
`MCPServer` może potrwać kilka sekund.

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

Oczekiwane dane wyjściowe, w podanej kolejności:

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

Drugie i czwarte polecenie kończą się kodem 1. Dodaj `--trace my-run.jsonl` do
dowolnego polecenia, aby zachować ślad w formacie JSON Lines.

Aby ponownie wygenerować zatwierdzone ślady, uruchom `python -W error probe_client.py --record-traces`.
Dane wyjściowe są stabilne bajt po bajcie, więc `git diff traces` pozostaje pusty, chyba że zmieni się SDK lub
peer zmieni wysyłane dane.

Opcjonalna [obserwacja zdalna](../../remote-observations/README.md) zestawia
zamrożone peery z datowanym publicznym punktem końcowym. Polecenia sieciowe wymagają
`--live`; żaden z poniższych testów nie łączy się z tą usługą.

## Weryfikacja

```powershell
python -W error -m unittest -v test_migration
```

Lub, jeśli zainstalowano pytest, `python -m pytest -q`. Oczekuj
`Ran 25 tests` oraz `OK`.
Cały zestaw testów trwa około 20–60 sekund, głównie z powodu uruchamiania procesów peerów. Każdy peer
działa lokalnie, więc nie wymaga sieci. Testy oczekujące na milczącego peera korzystają z
limitu czasu 0,5 sekundy przekazanego przez test; nie ma żadnych uśpionych procesów.

| Test | Co potwierdza |
| --- | --- |
| `test_discover_success_runs_modern` | (a) Żądanie `DiscoverResult` wybiera wersję 2026-07-28, a jedynym żądaniem przed użyciem narzędzia jest `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) Rozpoznany `-32022` z `data.supported` jest ponawiany raz przy wspólnej wersji; klient nigdy nie wysyła `initialize`. Test działa z peerem SDK i ścisłym peerem. |
| `test_no_mutual_version_never_falls_back` | (b) Żądanie `-32022` przy braku wspólnej wersji zgłasza wyjątek `NoMutualVersionError`, zamiast używać wersji zapasowej. |
| `test_other_modern_errors_never_fall_back` | `-32020` oraz `-32021` potwierdzają, że peer obsługuje nową wersję, więc nigdy nie uruchamiają procedury użycia wersji zapasowej. |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) -32601, -32602, -32000 oraz wynik oznaczający brak możliwości wykrycia powodują użycie wersji zapasowej, więc nie jest ono uzależnione od jednego kodu błędu. |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) Brak odpowiedzi w określonym limicie czasu powoduje użycie wersji zapasowej, jeśli jest dozwolone, a w przeciwnym razie zostaje odrzucony. |
| `test_dead_peer_fails_within_the_bound` | Peer, który nie odpowiada ani na sondę, ani na `initialize` kończy działanie w wyznaczonym limicie, a ślad pozostaje niepotwierdzony. |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | Ciche obniżenie wersji kończy się błędem: klient wymagający wersji 2026-07-28 zgłasza wyjątek `DowngradeRefusedError`, a `require_modern` zgłasza wyjątek `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` wysyła sondę. Stary peer uruchamia `tools/call`, następnie SDK odrzuca odpowiedź, a kontrola śladu wykrywa problem. |
| `test_permission_error_on_the_probe_never_falls_back` | Błąd uprawnień -32010 podczas sondy nigdy nie powoduje użycia `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | Odmowa obsługi wywołania oznacza błąd w nowej wersji, a nie powód do obniżenia wersji. To samo wywołanie powiedzie się po podaniu tokenu. |
| `test_http_401_and_403_never_trigger_downgrade` | Kody HTTP 401 i 403 podczas sondy powodują zgłoszenie `PermissionDeniedError` nawet gdy użycie starszej wersji jest dozwolone. |
| `test_http_empty_400_falls_back_only_when_allowed` | Pusty kod HTTP 400 stanowi dowód obsługi starszej wersji, więc powoduje użycie wersji zapasowej tylko wtedy, gdy jest to dozwolone. |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | Wyjaśnia, dlaczego zasady tego laboratorium są bardziej rygorystyczne: SDK 2.3.0 `mode="auto"` obniża wersję po samym kodzie 401. |
| `test_structured_content_matches_the_output_schema` | `structuredContent` weryfikuje zgodność z reklamowanym `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | Przypadek negatywny. Treść niezgodna ze schematem jest odrzucana w obu wersjach. |
| `test_unsupported_feature_is_reported_not_failed` | Brakujące uprawnienie lub narzędzie jest zgłaszane jako `unsupported` i nie powoduje wysłania żadnych danych. |
| `test_committed_traces_prove_old_and_new` | Zatwierdzone ślady potwierdzają wersję 2025-11-25 (przed), 2026-07-28 (po)oraz celowe użycie wersji zapasowej. |
| `test_fresh_captures_match_the_committed_traces` | Świeżo zarejestrowany ślad jest identyczny z zatwierdzonym, więc cicha zmiana komunikacji przewodowej powoduje niepowodzenie CI. |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` dla `float` parametru powoduje zgłoszenie wyjątku `InvalidSignature` podczas rejestrowania narzędzia. |
| `test_observer_refuses_legacy_without_sending_initialize` | Nieudana obserwacja nowej wersji nigdy nie powoduje po cichu rozpoczęcia uzgadniania starszej wersji. |
| `test_explicit_legacy_observer_lists_without_calling_tools` | Osobna jawna zgoda na użycie starszej wersji rejestruje uzgodnioną wersję i wyświetla stronę katalogu bez uruchamiania narzędzia. |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | Kody HTTP 401 i 403 nadal oznaczają błędy, a nie udane obserwacje zgodności. |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | Pominięcie `--live` powoduje błąd przed nawiązaniem połączenia sieciowego lub utworzeniem pliku wyjściowego. |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | Datowane zrzuty Learn nie spełniają wymogu dowodów komunikacji przewodowej z lipca. |

Aby sprawdzić składnię folderu, uruchom `python -m compileall -q .`.

Wróć do [omówienia lekcji](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->