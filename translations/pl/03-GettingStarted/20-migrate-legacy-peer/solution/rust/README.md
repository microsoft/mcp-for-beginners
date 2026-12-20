# Ćwiczenie ze starym peerem w Rust

> Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ten projekt Cargo uruchamia ćwiczenie lekcji ze starym peerem/i nowoczesnym peerem, używając
oficjalnego SDK Rust, `rmcp` 3.12.1. Testy uruchamiają zamrożone peery w Pythonie w wersji
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python), łączą się z nimi w każdym trybie cyklu życia rmcp i rejestrują
każdy komunikat JSON-RPC. Dowodzą, która wersja specyfikacji została użyta, kończą się niepowodzeniem przy cichym
obniżeniu wersji i odróżniają nieobsługiwaną funkcję od nieudanego wywołania.
Najpierw przeczytaj [lekcję](../../README.md) oraz
[kartę migracji Rust](../../cards/rust.md) .

## Wymagania wstępne

- Rust 1.100.1 (edycja 2024, `rust-version = "1.100"`). Crate przypina wersję
  `rmcp = "=3.12.1"`, a `Cargo.lock` jest zatwierdzony w repozytorium, dlatego zawsze przekazuj
  `--locked`.
- Python 3.13 jako `PATH` interpreter `python`. Peery używają wyłącznie biblioteki standardowej,
  więc nie trzeba niczego instalować. Aby użyć innego interpretera, ustaw zmienną `PYTHON`
  środowiskową na jego ścieżkę.

Testy HTTP używają transportu reqwest z rmcp bez TLS, więc kompilacja nie
wymaga kompilatora C. W przypadku łańcucha narzędzi Windows GNU zapoznaj się z
[uwagami dotyczącymi łańcucha narzędzi Windows GNU](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
z lekcji 17.

## Uruchamianie testów

W tym folderze:

```powershell
cargo test --locked
```

Oczekuj czterech wierszy wyników, po jednym dla każdego pliku binarnego testu:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` zajmuje około 13 sekund, ponieważ `Auto` czeka 10 sekund
na milczącego peera, zanim przejdzie do wersji zapasowej. Każde uruchomienie ma limit czasu,
więc wadliwy peer powoduje niepowodzenie testu zamiast jego zawieszenia.

## Zawartość projektu

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) zawiera funkcje pomocnicze. Odwzorowują one
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` opakowuje każdy transport klienta rmcp i zapisuje każdy komunikat do
    `Trace`, w takim samym `{"dir", "message"}` formacie jak ślady z Pythona.
  - `connect` wywołuje `serve_with_lifecycle` wewnątrz `tokio::time::timeout`.
  - `refuse_downgrade` kończy się niepowodzeniem, jeśli rmcp nie wybierze wersji 2026-07-28.
  - `prove_revision` oraz `require_modern` ustalają wyłącznie na podstawie śladu, która
    wersja specyfikacji została użyta.
  - `try_tool` oraz `try_resources` zwracają `ok`, `unsupported`, albo `failed`.
  - `check_output` sprawdza `structuredContent` zgodność ze schematem narzędzia
    `outputSchema`. Obejmuje `type`, `properties`, `required`i `items`,
    co wystarcza w przypadku narzędzia z tej lekcji. W środowisku produkcyjnym użyj pełnego walidatora JSON Schema
    .
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) opisuje, jak `Discover` i `Auto`
  wybierają wersję specyfikacji.
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) opisuje odpowiedzi Streamable HTTP.
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) opisuje nieobsługiwane i nieudane
  wyniki oraz schemat wyjściowy.

Peery to:

| Peer | Zachowanie |
| --- | --- |
| `auth_error_peer.py` z `WEATHER_TOKEN=let-me-in` | Ścisły serwer 2026-07-28. Odrzuca `initialize` z `-32022`. Bez tokenu `get_forecast` zwraca `-32010`. |
| `legacy_peer.py --discover-error <reply>` | Zamrożony serwer 2025-11-25 obsługujący tylko `tools` możliwość. `<reply>` określa sposób udzielania odpowiedzi `server/discover`. |
| `broken_peer.py --mode silent` | Odczytuje żądania i nigdy nie odpowiada. |
| `http_peer.py --discover-status <status>` | Zamrożony serwer Streamable HTTP 2025-11-25, który odpowiada `server/discover` z `<status>`. |

## Co dowodzi każdy test

| Test | Co udowadnia | Reguła specyfikacji |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` wybiera wersję 2026-07-28. Wymiana danych `server/discover`, `tools/list`, `tools/call`, bez `initialize`. `get_forecast` zwraca `structuredContent` zgodne ze swoim `outputSchema`, a `require_modern` akceptuje ślad. | Klient obsługujący obie wersje "**POWINIEN** wysłać zapytanie za pomocą `server/discover` przed wysłaniem jakiegokolwiek innego żądania" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | Wobec `-32601`, `-32602`, i `-32000`, `Discover` zwraca błąd peera po wysłaniu wyłącznie `server/discover`. `Auto` wysyła `initialize` dla wersji 2025-11-25 i wybiera wersję 2025-11-25, a `refuse_downgrade` wykrywa ten błąd. Wynik `{}` zatrzymuje oba tryby z `ExpectedInitResult`. Wobec nowoczesnego peera `Auto` również wybiera wersję 2026-07-28. | „Mechanizm awaryjny **NIE MOŻE** być uzależniony od jednego konkretnego kodu błędu” ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). Nowoczesny klient działający wyłącznie z nowymi wersjami, użyty z serwerem starszej wersji, zawodzi: „W przypadku stdio klienci **POWINNI** najpierw wysłać `server/discover` żądanie, aby zapewnić deterministyczne niepowodzenie; następnie klient przedstawia użytkownikowi użyteczny komunikat o błędzie” ([wersjonowanie](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | Bez `legacy_version`mechanizm awaryjny `initialize` żąda wersji 2026-07-28, czyli `ClientConfig` wersji. Stary peer nadal odpowiada w wersji 2025-11-25. | Zachowanie SDK. Zobacz [kartę](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | Ochrona śladu odrzuca ślad 2025-11-25, nawet jeśli wywołanie narzędzia się powiodło. Nieudane wywołanie `Discover` pozostawia niepotwierdzony ślad, który również zostaje odrzucony przez mechanizm ochronny. | Ta sama reguła wersjonowania: przedstaw użyteczny komunikat o błędzie, nie kontynuuj po cichu. |
| `silent_peers_are_bounded` | `Auto` przechodzi do wersji zapasowej po 10 sekundach ciszy. `Discover` nigdy nie zwraca wyniku samodzielnie, więc limit czasu wywołującego (wynosi tu 3 sekundy) zatrzymuje je. Po przejściu do wersji zapasowej `Auto` czeka na `initialize` bez własnego limitu, więc martwego peera zatrzymuje wyłącznie limit czasu wywołującego (wynoszący tu 13 sekund). | Peer, który „nie odpowiada w rozsądnym czasie”, jest uznawany za stary ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | Odpowiedź 401 lub 403 w `server/discover` zatrzymuje oba tryby; `WWW-Authenticate` wyzwanie pochodzi z `auth_challenge()`. Żaden z nich nie wysyła `initialize`. | Odpowiedzi 401 i 403 wynikają z [autoryzacji](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), a nie z wersjonowania, więc nie świadczą o epoce (polityka lekcji). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp przekształca pustą odpowiedź 400 w `-32600`. `Discover` zwraca ją; `Auto` przechodzi do wersji 2025-11-25. | Klient obsługujący obie wersje "**MOŻE** wykryć, którą wersję specyfikacji obsługuje serwer, próbując najpierw nowoczesnego żądania. W przypadku `400 Bad Request`, klient **POWINIEN** sprawdzić treść odpowiedzi przed przejściem do wersji zapasowej” ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | Stary peer nie ma `resources` możliwości ani `get_alerts` narzędzia. Oba są `unsupported`, a wymiana danych nie zawiera `resources/list` i ma tylko jedno `tools/call`, dla `get_forecast`. | Obie strony **MUSZĄ** „Używać wyłącznie możliwości, które zostały pomyślnie uzgodnione” ([cykl życia 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | Bez tokenu `get_forecast` zwraca `-32010`. Wynik jest `failed`, klient pozostaje przy wersji 2026-07-28, a żadne żądanie nie wysyła `initialize`, w obu trybach. | O wersji specyfikacji decyduje wyłącznie zapytanie. Nieudane wywołanie oznacza, że nie udało się tego ustalić (polityka lekcji). |
| `a_guarded_discover_fails_both_modes` | Gdy peer odrzuca `server/discover` z `-32010`, `Discover` zwraca `-32010`. `Auto` uznaje go za starą wersję, wysyła `initialize`i zwraca `LegacyFallbackFailed` z `-32010` oraz odpowiedź ścisłego peera `-32022`. | Wszystko poza rozpoznanym błędem nowoczesnym „wskazuje na serwer starej wersji” ([wersjonowanie](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). Polityka tej lekcji nie przechodzi do wersji zapasowej po błędzie uprawnień; w Rust użyj `Discover` w tym celu. |
| `output_that_breaks_the_schema_is_a_failure` | Przy `--bad-output`rmcp `call_tool` zwraca nieprawidłowe `structuredContent` jako powodzenie. `try_tool` zgłasza `failed`, w obu wersjach. | „Serwery **MUSZĄ** dostarczać ustrukturyzowane wyniki zgodne z tym schematem. Klienci **POWINNI** weryfikować ustrukturyzowane wyniki pod kątem zgodności z tym schematem” ([narzędzi](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Dwa testy jednostkowe w `src/lib.rs` sprawdzają `check_output` oraz to, że
`prove_revision` odrzuca żądanie bez wersji 2026-07-28 `_meta` .

## Co robi rmcp, a czego nie robi

Te zachowania zaobserwowaliśmy w rmcp 3.12.1. Wiersze kodu źródłowego znajdziesz w
[karcie migracji Rust](../../cards/rust.md).

- `Discover` nigdy nie przechodzi do wersji zapasowej. Zwraca błąd peera i nie ma własnego
  limitu czasu.
- `Auto` przechodzi do wersji zapasowej przy każdym błędzie JSON-RPC zapytania, z wyjątkiem nowoczesnych
  błędów `-32022`, `-32021`, a także `-32020`. Testy pokazują to dla `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP), oraz `-32010`. Przechodzi też do wersji zapasowej po
  10 sekundach ciszy. Tego limitu czasu nie można skonfigurować.
- Po `Auto` przejściu do wersji zapasowej `initialize` żądanie nie ma limitu czasu. Owiń
  uruchomienie w `tokio::time::timeout` w obu trybach.
- Powodzenie, które nie jest `DiscoverResult`, na przykład `{}`, zatrzymuje oba tryby
  z `ExpectedInitResult`. Tabela stdio w tej lekcji klasyfikuje taką odpowiedź jako
  starą wersję, więc `Auto` nie przechodzi do wersji zapasowej w sytuacji, w której według lekcji może to zrobić.
- W przypadku HTTP odpowiedź 401 lub 403 pozostaje błędem transportu, więc `Auto` nie
  obniża wersji. `auth_challenge()` zwraca wartość `WWW-Authenticate` dla obu przypadków,
  ale `is_authorization_required()` dotyczy `true` wyłącznie 401.
- rmcp nie sprawdza `structuredContent` zgodności z `outputSchema` po stronie
  klienta. Sprawdź ją samodzielnie, tak jak robi to `try_tool` .

## NIEZWERYFIKOWANE

- **Inne platformy.** Testy uruchomiliśmy wyłącznie w systemie Windows, używając łańcucha narzędzi
  `x86_64-pc-windows-gnu` . Kompilacji dla systemów Linux, macOS i MSVC nie
  uruchomiono.
- **Formatowanie i lintowanie.** `rustfmt` narzędzia `clippy` nie były zainstalowane w
  łańcuchu narzędzi do walidacji, więc `cargo fmt --check` formatowania ani lintowania `cargo clippy` nie
  uruchomiono.
- **Nieobjęte zakresem.** Testy nie obejmują `-32022` ponawiania prób,
  `-32020` ani `-32021` wielokrotnych rund MRTR `input_required` ani rozszerzenia
  Tasks. Żaden zamrożony peer w tej lekcji nie generuje takich odpowiedzi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->