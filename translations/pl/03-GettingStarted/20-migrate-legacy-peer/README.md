# Przenieś listopadowego peera i sprawdź, który protokół został użyty

> Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aktualizacja SDK nie mówi, którego protokołu używa połączenie. Klient
zbudowany dla wersji 2026-07-28 może nadal komunikować się z serwerem używającym
wersji 2025-11-25 i nic się nie zepsuje. W tym laboratorium sprawdzisz stare i nowe peery, przejdziesz wstecz
do listopadowej wersji tylko wtedy, gdy na to zezwolisz, i zapiszesz ślad komunikacji,
który dowiedzie, która wersja została użyta.

Możesz myśleć o tym jak o rozmowie telefonicznej, którą zaczynasz od pytania: „Czy mówisz nowym
dialektem?”. Jeśli rozmówca odpowie w nim, kontynuujesz rozmowę. Jeśli powie: „Tak, ale tylko
w tych wersjach”, wybierasz jedną z nich i nadal używasz nowego dialektu. Jeśli rozmówca
jest zdezorientowany lub nie odpowiada, przechodzisz na stary dialekt, ale tylko wtedy, gdy
masz na to pozwolenie. A jeśli powie: „Nie wolno ci dzwonić pod ten numer”,
nie zmieniasz dialektu. Zdobywasz pozwolenie.

## Cele nauki

- Porównaj komunikację połączenia w wersjach 2025-11-25 i 2026-07-28.
- Wykonaj próbę za pomocą `server/discover` i obsłuż każdy wynik zdefiniowany w specyfikacji.
- Stwórz klienta wymagającego wersji 2026-07-28, który głośno zgłosi błąd zamiast przechodzić na starszą wersję.
- Nie uwzględniaj błędów uprawnień w logice przechodzenia na starszą wersję.
- Zgłaszaj nieobsługiwaną funkcję inaczej niż funkcję, której wykonanie się nie powiodło.
- Znajdź różnice migracyjne dla Pythona, TypeScriptu, C#, Javy i Rusta oraz
  sprawdź każdą z nich względem jednego wspólnego zapisu komunikacji.

## Wymagania wstępne

Ukończ [bezstanowe żądania i jawne uchwyty](../17-stateless-core/README.md)
najpierw. Ta lekcja wprowadza `server/discover`, używane dla każdego żądania `_meta`oraz wspólny
zapis komunikacji, który jest ponownie wykorzystywany w tym laboratorium.

| Język | Środowisko uruchomieniowe | Przypięta wersja SDK | Instrukcje |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Rozwiązanie w Pythonie](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [Rozwiązanie w TypeScript](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [Rozwiązanie w# C](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Rozwiązanie w Rust](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Rozwiązanie w Javie](solution/java/README.md) |

Laboratorium działa offline. Każdy peer jest lokalnym procesem; nie są potrzebne żadne zasoby ani
dane uwierzytelniające w chmurze. Główna ścieżka wykorzystuje Pythona, a zamrożone peery Pythona
w [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) obsługują wszystkie języki. Rozwiązania w TypeScript,
C#, Rust i Java komunikują się z tymi samymi peerami, używając własnego SDK, i
zapisują własny ślad. Java SDK 2.2.0 nie obsługuje automatycznego przejścia na starszą wersję, więc rozwiązanie w Javie
wybiera przejście wstecz jawnie. Każdy język otrzymuje również
[kartę migracyjną](#language-deltas). Go jest tylko materiałem referencyjnym.

## Co się zmieniło między wersjami

Dziennik zmian [z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
usuwa `initialize` uzgadnianie i sesje (SEP-2575, SEP-2567). Te
wiersze przedstawiają zmiany widoczne w komunikacji:

| | 2025-11-25 (przed) | 2026-07-28 (po) |
| --- | --- | --- |
| Rozpoczęcie | `initialize`, a następnie `notifications/initialized` | Opcjonalna `server/discover` próba |
| Gdzie znajduje się wersja | W uzgadnianiu, raz na połączenie | W `_meta` przy każdym żądaniu |
| Tożsamość serwera | `serverInfo` w `initialize` wyniku | `io.modelcontextprotocol/serverInfo` w wyniku `_meta` |
| Stan | Sesja na połączenie (`Mcp-Session-Id` przez HTTP) | Brak; każde żądanie jest samodzielne ([cykl życia](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| Wyniki | Zwykłe obiekty wyników | Zawierają `resultType`na przykład `"complete"` (SEP-2322); wyniki list również zawierają `ttlMs` oraz `cacheScope` (SEP-2549) |
| Niezgodność wersji | Serwer wybiera wersję w odpowiedzi | `-32022` `UnsupportedProtocolVersionError` z `data.supported` ([wersjonowaniem](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

W Pythonie zmiana po stronie serwera jest niewielka. `MCPServer` zastępuje `FastMCP`, a
ten sam proces nadal przyjmuje uzgadnianie od starego klienta. Dlatego jeden serwer,
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py), wygenerował zarówno ślady sprzed zmiany,
jak i po niej, przedstawione poniżej:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

To przy zmianie klienta kryją się przejścia na starszą wersję. Ręcznie zbudowane warstwy nadal używają
wersji 2025-11-25 w SDK 2.3.0. `Client` domyślnie wykonuje próbę:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

Karta [Pythona](cards/python.md) zawiera pełny opis wersji sprzed i po zmianie, tabelę trybów oraz
zarejestrowane ślady.

## Analiza komunikacji: przed zmianą, po zmianie i przejście wstecz

To opatrzony komentarzami zapis komunikacji z laboratorium. Powstał na podstawie trzech zapisów
w [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces). Każdy `→` lub `←`
wiersz to pojedynczy komunikat JSON-RPC w zwartej postaci, z `…` oznaczeniem pól pominiętych w zapisie.
`→` oznacza kierunek od klienta do serwera, a `←` od serwera do klienta.

```text
# BEFORE: 2025-11-25 (before-2025-11-25.jsonl)
# [1] A handshake opens the connection. The version appears once, in params.
→ {"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"migration-lab","version":"1.0.0"}}}
# [2] The server fixes the version for the whole connection.
← {"jsonrpc":"2.0","id":1,"result":{"capabilities":{…},"protocolVersion":"2025-11-25","serverInfo":{"name":"modern-weather","version":"2.0.0"}}}
# [3] The client confirms. The connection is now the session.
→ {"jsonrpc":"2.0","method":"notifications/initialized"}
# [4] Later requests carry no version, so this line alone can't prove the era.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"}}}
# [5] No resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"}}}

# AFTER: 2026-07-28 (after-2026-07-28.jsonl), same server, Client(mode="auto")
# [6] No handshake. The probe carries its own _meta.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientInfo":{…},"io.modelcontextprotocol/clientCapabilities":{}}}}
# [7] A DiscoverResult: supportedVersions, cache hints, and serverInfo in _meta.
← {"jsonrpc":"2.0","id":1,"result":{"cacheScope":"private","capabilities":{…},"resultType":"complete","supportedVersions":["2026-07-28"],"ttlMs":0,"_meta":{"io.modelcontextprotocol/serverInfo":{…}}}}
# [8] Every request repeats the version, so every line is evidence.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [9] The same structuredContent, now with resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"resultType":"complete","structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"_meta":{…}}}

# FALLBACK: a frozen 2025-11-25 peer, legacy allowed (fallback-legacy-peer.jsonl)
# [10] The same probe goes out.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [11] The old server doesn't know the method.
← {"jsonrpc":"2.0","id":1,"error":{"code":-32601,"message":"Method not found"}}
# [12] The recorder writes why it fell back, then the handshake runs.
{"event":"fallback","reason":"server/discover failed with -32601 (Method not found)"}
→ {"jsonrpc":"2.0","id":2,"method":"initialize","params":{"protocolVersion":"2025-11-25",…}}
```

Pliki śladów zawierają również `event` wpisy takie jak `probe` oraz `negotiated`.
To notatki klienta, a nie komunikaty przesyłane przez sieć. `prove_revision()` ignoruje
je i określa wersję na podstawie samych komunikatów.

> [!TIP]
> Ten zapis jest przeznaczony do czytania. Zapis sprawdzany maszynowo znajduje się
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) w
> lekcji o bezstanowym rdzeniu. [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> odtwarza go względem serwera w dowolnym języku, jak pokazano w
> [Sprawdź każdy język względem jednego zapisu](#check-every-language-against-one-transcript).

## Zdecyduj, kiedy przejść na starszą wersję

Zasady [zgodności wstecznej dla stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
mówią, że klient obsługujący obie wersje **POWINIEN** wykonać próbę za pomocą `server/discover`
przed wysłaniem jakiegokolwiek innego żądania. Wynik decyduje o używanej wersji:

```mermaid
flowchart TD
    P["Send server/discover with _meta version 2026-07-28"] --> Q{"What came back?"}
    Q -->|DiscoverResult with a mutual version| M["Modern: use 2026-07-28"]
    Q -->|"-32022 with a supported list"| R{"Mutual modern version?"}
    R -->|Yes, first attempt| P
    R -->|No| N["Fail: no mutual version"]
    Q -->|"-32020 or -32021"| E["Fail: the modern peer refused"]
    Q -->|Permission error, HTTP 401 or 403| A["Fail: fix credentials, never downgrade"]
    Q -->|Any other error, a non-discover result, or stdio silence| L{"Legacy allowed?"}
    L -->|Yes| I["initialize at 2025-11-25"]
    L -->|No| D["Fail loudly: DowngradeRefusedError"]
    M --> T["Trace proves the revision"]
    I --> T
```

Przejście wstecz **NIE MOŻE** zależeć od jednego konkretnego kodu błędu, ponieważ starsze
serwery odpowiadają na nieznane żądanie`initialize` błędami określonymi przez implementację,
błędami (— zwykle `-32601` lub `-32602`) — albo nie odpowiadają wcale
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### Wyniki stdio

| Wynik próby | Rozstrzygnięcie według specyfikacji | To `negotiate()` | SDK 2.3.0 `mode="auto"` | Test |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | Nowoczesny. Wybierz wersję z `supportedVersions`. | Nowoczesny | Nowoczesny | `test_discover_success_runs_modern` |
| (b) `-32022` ze wspólną wersją | Nowoczesny. Użyj jednej z wymienionych wersji; nie przechodź na starszą. | Ponawia próbę raz z tą wersją | Ponawia próbę raz | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, brak wspólnej wersji | Nowoczesny. Nie przechodź na starszą wersję. | `NoMutualVersionError` | Zgłasza błąd, jeśli `supported` wymienia wyłącznie nowoczesne wersje; w przeciwnym razie przechodzi na starszą | `test_no_mutual_version_never_falls_back` |
| `-32020` lub `-32021` | Rozpoznane nowoczesne błędy wskazują na nowoczesny serwer | `ModernPeerError` | Przechodzi na starszą wersję | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, inny błąd lub wynik, który nie jest `DiscoverResult` | Starszy. Przejdź na starszą wersję. | Przechodzi na starszą wersję tylko wtedy, gdy jest to dozwolone | Przechodzi na starszą wersję | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) Brak odpowiedzi w wyznaczonym czasie | Starszy. Przejdź na starszą wersję. | Przechodzi na starszą wersję tylko wtedy, gdy jest to dozwolone; limit czasu można wstrzyknąć | Przechodzi na starszą wersję po 10 sekundach | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| Błąd uprawnień (`-32010`, kod określony przez implementację, używany w tym laboratorium) | Zgodnie z literalnym brzmieniem: „każdy inny błąd”, czyli starszy serwer | `PermissionDeniedError`; nigdy nie przechodzi na starszą wersję | Przechodzi na starszą wersję | `test_permission_error_on_the_probe_never_falls_back` |

Kolumna SDK pochodzi z `negotiate_auto` w
`mcp/client/_probe.py` (L52-114). SDK ponawia próbę w przypadku wspólnej `-32022` (L72-77)
i wysyła `initialize` w przypadku każdego innego błędu JSON-RPC (L80-81). Limit czasu próby
wynosi `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

Wiersz dotyczący uprawnień to jedyne celowe odstępstwo tego laboratorium od literalnego brzmienia
specyfikacji. Strona
[wersjonowania](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
stwierdza, że wszystko poza rozpoznanym nowoczesnym błędem „wskazuje na starszy
serwer”. Laboratorium traktuje błąd uprawnień jako brak dowodów w którąkolwiek stronę i
przerywa działanie. Klient zawsze może tak postąpić: klient obsługujący wyłącznie nowoczesną wersję i tak zgłasza tu błąd, a
żądanie `initialize` wysłane bez uprawnień nie rozwiązuje problemu
braku uprawnień.

### Wyniki dla Streamable HTTP

W przypadku HTTP klient obsługujący obie wersje **MOŻE** najpierw spróbować wysłać nowoczesne żądanie. W przypadku
`400 Bad Request`HTTP **POWINIEN** sprawdzić treść odpowiedzi: rozpoznany nowoczesny błąd
oznacza konieczność ponowienia próby lub poprawienia żądania, a pusta lub nierozpoznana treść oznacza
przejście na starszą wersję
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| Odpowiedź | To laboratorium | Test |
| --- | --- | --- |
| 400 z pustą treścią odpowiedzi | Możliwy starszy serwer. Przechodzi na starszą wersję tylko wtedy, gdy jest to dozwolone. | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 lub 403 | `PermissionDeniedError`, nawet gdy przejście na starszą wersję jest dozwolone | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx lub przekroczenie limitu czasu | `PeerUnavailableError`. Awaria nie świadczy o używanej wersji. | Obsługiwane przez kod zasad; brak zamrożonego peera |

Reguła HTTP dotyczy `400` treści odpowiedzi. A `401` lub `403` wynika z
[autoryzacji](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
, a nie z wersjonowania, więc laboratorium nigdy nie interpretuje tego jako oznaki używanej wersji. Zasady prób w SDK TypeScriptu
dają taki sam wynik. SDK 2.3.0 `mode="auto"` nie robi tego: przez HTTP
zwykła odpowiedź 401 staje się błędem JSON-RPC, a klient przechodzi na starszą wersję.
`test_sdk_auto_mode_downgrades_on_a_bare_401` rejestruje to zachowanie, abyś
mógł zobaczyć, dlaczego laboratorium dodaje do niego warstwę ochronną.

> [!IMPORTANT]
> Przejście na starszą wersję spowodowane brakiem tokenu ukrywa prawdziwy problem. Klient
> łączy się w wersji 2025-11-25, po czym później zgłasza błąd albo działa z mniejszą liczbą funkcji, a
> nikt nie sprawdza danych uwierzytelniających. Zgłaszaj błędy uprawnień, zanim rozważysz
> używaną wersję.

## Spraw, by ciche przejście na starszą wersję zgłaszało błąd

Macierz zgodności w specyfikacji stwierdza, że klient obsługujący tylko nowoczesną wersję w połączeniu ze starszym
serwerem zgłasza błąd, a klient **POWINIEN** najpierw wykonać próbę, aby błąd wystąpił w sposób
deterministyczny i „przedstawiał użytkownikowi możliwe do wykonania wskazówki”
([wersjonowania](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
Laboratorium wymusza to na dwa sposoby:

1. **Podczas nawiązywania połączenia.** `negotiate(allow_legacy=False)` zgłasza błąd
   `DowngradeRefusedError` gdy próba wskazuje na starszy serwer.
2. **Na podstawie śladu.** `require_modern(records)` zgłasza błąd `SilentDowngradeError`
   chyba że komunikacja pokazuje udane `server/discover` żądanie, a każde późniejsze
   żądanie zawierało `2026-07-28` w `_meta`. Użyj tego jako zabezpieczenia w CI.

`test_client_requiring_modern_fails_loudly_on_old_peer` obejmuje oba przypadki.
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` pokazuje
dlaczego drugie zabezpieczenie jest ważne: `Client(mode="2026-07-28")` nie wysyła próby, więc
stary peer obsługuje `tools/call` zanim SDK odrzuci odpowiedź. Ślad
pokazuje, że wywołanie zostało obsłużone, a `require_modern` oznacza je jako błąd.

## Nieobsługiwane nie znaczy nieudane

Gdy peer nie ogłasza obsługi danej możliwości albo nie wymienia narzędzia, laboratorium
raportuje `unsupported` i niczego nie wysyła. Wynik `failed` oznacza, że żądanie
zostało wysłane i coś poszło nie tak: błąd JSON-RPC, `isError`lub wynik, który
narusza `outputSchema`kontrakt narzędzia. Te dwa przypadki wymagają różnych poprawek. Nieobsługiwany
oznacza, że wybierasz inną ścieżkę. Niepowodzenie oznacza, że szukasz przyczyny.

Specyfikacja [narzędzi](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
mówi, że serwery **MUSZĄ** zwracać ustrukturyzowane wyniki zgodne ze schematem wyjściowym, a klienci
zaś **POWINNI** je weryfikować. SDK 2.3.0 przeprowadza walidację przy
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) i zgłasza „Invalid structured content returned by tool” (L1154). Laboratorium zgłasza to jako
w obu wersjach. `failed`— w obu wersjach.

| Przypadek | Wynik | Test |
| --- | --- | --- |
| `structuredContent` pasuje `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` narusza `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| Starszy partner bez możliwości resources | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## Różnice między językami

Każde SDK wciąż gdzieś domyślnie używa wersji 2025-11-25, więc sama aktualizacja może
pozostawić Cię przy starej wersji. Ta tabela pokazuje, co należy zmienić. Każda karta zawiera
szczegóły i wiersze źródłowe.

| Język | Przed (w stylu 2025-11-25) | Po (2026-07-28) | Pułapka przy obniżaniu wersji | Źródło | Karta |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` z `mode="auto"` lub `mode="2026-07-28"` | Przez HTTP `mode="auto"` obniża wersję przy zwykłym 401; przypięta wersja nie wysyła sondy | [Migracja do v2](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | Klient, serwer i core 2.4.0 oraz `@modelcontextprotocol/node` 2.1.2; `serveStdio()` lub `createMcpHandler()` z `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | Wartość domyślna `connect()` nadal oznacza uzgadnianie wersji z 2025 roku | [Obsługa 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | Stanowy HTTP; `ProtocolVersion` pozostawiono wcześniejszą wersję | `ProtocolVersion = "2026-07-28"` dla opcji serwera i klienta; `WithHttpTransport(o => o.Stateless = true)` | Klient bez przypiętej wersji przechodzi na starszą po 5-sekundowym `DiscoverProbeTimeout`, które może nie zadziałać przy zimnym starcie | [Wydanie v2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` i `.client`, w tym starszy bezstanowy serwer | `io.modelcontextprotocol.modern.server.McpServer` i `.modern.client.McpClient`; Spring AI `protocol=MODERN` | Starszy bezstanowy tryb nie obsługuje 2026-07-28; Spring AI pozostaje w starszym trybie bez tego ustawienia | [Wydanie v2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` z `ClientLifecycleMode::Discover` lub `Auto`; `with_legacy_session_mode(false)` | `serve()` nadal działa `initialize` | [Wydanie rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go i Ruby nie są omawiane w tym kursie. Informacje
[o Go i Ruby](cards/reference-go-ruby.md) dotyczą Go 1.9.0 i jego
`StreamableHTTPOptions.Stateless` oraz magistrali subskrypcji Ruby 1.13.0.

> [!NOTE]
> Wiersze z różnicami pochodzą z oznaczonych notatek do wydań i kodu źródłowego poszczególnych SDK. Poniższy
> wspólny ślad uruchomiono w każdym języku 2026-12-04. Na każdej karcie
> podano, które z pozostałych fragmentów kodu uruchomił jej autor.

### Sprawdź każdy język przy użyciu tego samego śladu

Bezstanowy serwer core każdego języka odtwarza ten sam dziewięcioetapowy przebieg
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) z
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py). Uruchom każdy wariant z
`03-GettingStarted/17-stateless-core/solution/<language>`:

| Język | Folder | Kompilacja | Test śladu | Uruchom tutaj |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | Tak: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` następnie `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | Tak, z obejściem dla stdio (szczegóły poniżej) |
| C# | `dotnet` | `dotnet restore` następnie `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | Tak: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | Tak: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | Tak: `Ran 1 test`, `OK` |

Polecenia używają ścieżek Windows. W systemie macOS lub Linux użyj ukośników.
Przykładowe przebiegi CI używają tego samego śladu dla wszystkich pięciu języków.

Ślad ujawnił jedno odstępstwo w SDK. SDK TypeScript 2.4.0 `serveStdio`
przestaje sprawdzać wersję protokołu po pierwszym żądaniu w nowym trybie, więc
nieobsługiwana wersja dotarła do serwera zamiast zwrócić `-32022`. Rozwiązanie dla
TypeScriptu dodaje oznaczone sprawdzenie przy każdym żądaniu. Wyjaśnia to
[karta TypeScriptu](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
.

Macierz [możliwości](capability-matrix.md) zawiera dla każdej funkcji i
języka test, który ją potwierdza, przypadki, które powinny być
nieobsługiwane, oraz przyczynę oznaczenia komórki jako UNVERIFIED.

Opcjonalna [obserwacja z określoną datą](remote-observations/README.md) pokazuje
dlaczego to rozróżnienie ma znaczenie: 5 grudnia Microsoft Learn odmówił nowego
odkrywania możliwości, podczas gdy osobno wybrane połączenie ze starszym trybem uzgodniło wersję 2025-06-18.
Zrzuty nie zmieniają lipcowego celu kursu. Zwykłe laboratorium działa offline.

## Poziomy i narzędzia odpowiadają na różne pytania

- **Poziomy SDK.** Na [liście SDK](https://modelcontextprotocol.io/docs/sdk),
  Rust i Ruby mają poziom 1, a Java poziom 2. Poziom nie gwarantuje
  obsługi rozszerzeń: strona [poziomów SDK](https://modelcontextprotocol.io/community/sdk-tiers)
  informuje, że rozszerzenia takie jak Tasks „nie są wymagane na żadnym poziomie”.
- **Trzy testy, trzy pytania.** Przywrócenie pakietów odpowiada na pytanie: „Czy przypięte
  wersje dają się rozwiązać?”. Pomyślny wynik [Inspectora 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  odpowiada na pytanie: „Czy ten serwer odpowiedział temu konkretnemu klientowi?”. Zaliczenie
  [testu zgodności](https://github.com/modelcontextprotocol/conformance)
  nadrzędnego odpowiada na pytanie: „Czy serwer zachowuje się tak, jak oczekuje tego dany scenariusz?”.
  Wersja Conformance v0.1.16 została opublikowana 2026-03-27, przed wersją
  2026-07-28, więc sprawdź, czy dany scenariusz obejmuje docelową wersję. Żaden
  z tych trzech testów nie informuje, której wersji użyło konkretne połączenie. Pokazuje to
  ślad.

## Uruchom laboratorium

W katalogu [`solution/python`](solution/python/README.md), zainstaluj przypięte SDK
i wypróbuj najpierw nowego, a potem starszego partnera:

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

Oczekiwany wynik:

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
```

Drugie polecenie kończy się kodem 1 — celowo. Rozwiązanie w
[Pythonie](solution/python/README.md) wymienia pozostałych partnerów: milczącego,
wysyłającego śmieci oraz odmawiającego dostępu z powodu błędu uprawnień.

## Weryfikacja

W katalogu `solution/python`, uruchom:

```powershell
python -W error -m unittest -v test_migration
```

Oczekuj `Ran 25 tests` i `OK`. Zestaw testów nie wymaga sieci, a testy
oczekujące na milczącego partnera kończą się po przekroczeniu limitu 0,5 sekundy zamiast usypiać proces. Sprawdza on
również, czy:

- Zapisane ślady przed zmianą, po zmianie i przy powrocie do starszej wersji potwierdzają wersje 2025-11-25,
  2026-07-28 i celowy powrót do starszej wersji, a nowy zrzut jest z nimi zgodny
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 odrzuca `x-mcp-header` adnotację `float` parametru
  podczas rejestrowania narzędzia (`test_x_mcp_header_is_validated_at_registration`).
  Specyfikacja [narzędzi](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  dopuszcza adnotację wyłącznie dla parametrów typu integer, string i boolean.

Plik README rozwiązania w [Pythonie](solution/python/README.md#verify) przyporządkowuje wszystkie 25
testów do tego, co potwierdzają.

## Pochodzenie źródeł

- Specyfikacja 2026-07-28:
  [zgodność wsteczna stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [zgodność wsteczna Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [wersjonowanie](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [cykl życia](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [narzędzia](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  oraz [dziennik zmian](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`, a także
  `src/mcp/server/mcpserver/tools/base.py`. Notatki do wydania
  [v2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  opisują walidację podczas rejestracji `x-mcp-header` walidację (#3620).
- Źródła dla TypeScriptu, C#, Javy, Rusta, Go i Ruby są wymienione na każdej
  [karcie](#language-deltas).
- Zamrożone implementacje partnerskie w `solution/python` używają wyłącznie biblioteki standardowej do tworzenia
  bajtów przesyłanych przez łącze, więc aktualizacja SDK nie może zmienić wysyłanych danych.

Wróć do [ścieżki nauki modułu](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->