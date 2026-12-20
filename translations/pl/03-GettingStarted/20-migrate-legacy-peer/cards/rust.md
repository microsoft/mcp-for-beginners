# Karta migracji Rust

> Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Użyj tej karty, aby przenieść peera MCP w Rust z rewizji 2025-11-25 do
2026-07-28 za pomocą oficjalnego SDK, `rmcp` 3.12.1. Omówiono tu, jak klient
wybiera rewizję, typy odpowiedzi uwzględniające MRTR oraz miejsce przechowywania stanu serwera. Nie ma tu ćwiczeń dotyczących rozszerzeń.
Nie ma tu ćwiczeń dotyczących rozszerzeń.

Linki do źródeł wskazują na
[`rmcp-v3.12.1` tag](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
Ścieżki są względne względem `crates/rmcp/src`.

## Wybierz punkt wejścia

- **Klient.** `ServiceExt::serve` nadal używa starego `initialize`
  uzgadniania (`service/client.rs`wiersz 746). Aby używać wersji 2026-07-28, wywołaj
  `ClientServiceExt::serve_with_lifecycle` (wiersz 768) z
  `ClientLifecycleMode` (wierszy 749–762).
  [Informacje o wydaniu rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  mówią, że klienci „włączają ten cykl życia za pomocą `serve_with_lifecycle` i
  `ClientLifecycleMode::Discover` lub `Auto`".
- **Serwer.** Zwróć obsługiwane wersje z
  `ServerHandler::supported_protocol_versions`. Jeśli lista nie zawiera wersji
  podczas uzgadniania, rmcp odrzuca `initialize` za pomocą `-32022`
  (`service/server.rs`, `negotiate_protocol_version`wiersze 478–505). W przypadku
  HTTP użyj `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (przemianowanego z `with_stateful_mode` w
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Jak Discover i Auto wybierają rewizję

Oba tryby najpierw wysyłają `server/discover` za pośrednictwem `discover_startup`
(`service/client.rs`wiersze 1070–1190):

- Żądanie `_meta` wymienia kolejno każdy element z `preferred_versions` po kolei.
  Wersja w `ClientConfig::with_protocol_version` nie jest tu używana.
- W przypadku `DiscoverResult`, rmcp wybiera pierwszą preferowaną wersję, którą
  serwer podaje na liście (`select_protocol_version`wiersz 326). Jeśli żadna z nich nie pasuje,
  zwraca `NoCompatibleProtocolVersion` (wiersz 1126)Pusta odpowiedź
  `preferred_versions` zwraca `NoPreferredProtocolVersion` (wiersz 1083).
- W przypadku `-32022`, rmcp ponawia próbę z kolejną preferowaną wersją wymienioną w błędzie lub zwraca
  `data.supported` wymienia na liście lub zwraca `NoCompatibleProtocolVersion`
  (wiersz 1169).
- Pomyślna odpowiedź, która nie jest odpowiedzią na `DiscoverResult`, na przykład `{}`, powoduje zwrócenie
  `ExpectedInitResult` (wiersza 1143). Żaden z tych trybów nie przechodzi na inną wersję.
- Każdy inny skorelowany błąd JSON-RPC oznacza, że peer jest starszego typu (wiersz 1187),
  z wyjątkiem `-32021` oraz `-32020`, które oznaczają odrzucenie przez nowoczesnego peera
  (`is_modern_rejection_code`wiersz 973). Błędy transportu są zwracane, a nie
  traktowane jako oznaka starszego peera.
- W przypadku Streamable HTTP odpowiedź 4xx na `server/discover` staje się skorelowanym
  błędem JSON-RPC. rmcp zachowuje błąd zwrócony przez sam serwer albo tworzy `-32600`
  dla pustego lub zwykłego tekstowego ciała odpowiedzi. Odpowiedzi 401 i 403 pozostają błędami transportu
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  wiersze 412–454).

Tryby różnią się tylko tym, co dzieje się dalej (`service/client.rs`,
wiersze 886–964):

- **`Initialize`** nigdy nie wysyła `server/discover`. Wykonuje `initialize`
  uzgadnianie z `ClientConfig` wersją.
- **`Discover { preferred_versions }`** zwraca błąd starszego peera:
  „Tryb Discover nie przechodzi na inną wersję” (wiersz 902). Nie ma wbudowanego limitu czasu,
  więc czeka bez końca na peera, który nie odpowiada.
- **`Auto { preferred_versions, legacy_version }`** wykonuje `initialize` po otrzymaniu odpowiedzi od
  starszego peera. Jeśli to się nie powiedzie, zwraca `LegacyFallbackFailed` z obydwoma
  błędami (wiersze 924–937). Przechodzi też na inną wersję, jeśli peer nie odpowie w ciągu
  10 sekund (`DEFAULT_AUTO_DISCOVER_TIMEOUT`wiersz 764), a następnie ignoruje
  spóźnioną odpowiedź Discover (wiersze 939–951). Mechanizm awaryjny `initialize` używa
  `legacy_version` jeśli jest `Some`, w przeciwnym razie `ClientConfig` wersji
  (wiersze 926–928 i 941–943).

Wersja `ClientConfig` ma domyślnie wartość `ProtocolVersion::LATEST`, czyli
2026-07-28 (`model.rs`wiersze 156–159 i 176). Ta rewizja nie ma
uzgadniania, dlatego nieprzypięty `Auto` mechanizm awaryjny wysyła `initialize` z
`"protocolVersion": "2026-07-28"`Przypnij ją za pomocą
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`wiersz 201). Limitu czasu wynoszącego 10 sekund nie można skonfigurować za pomocą
`serve_with_lifecycle` (wiersz 862).

### Zmierzony wybór wersji

Przetestowaliśmy każdy tryb na zamrożonych peerach z lekcji, używając `lifecycle`
przykładu z
[bezstanowego rozwiązania podstawowego w Rust](../../17-stateless-core/solution/rust/README.md).
Pierwszych pięć wierszy dotyczy `legacy_peer.py --discover-error <reply>`Wiersze HTTP
dotyczą `http_peer.py --discover-status <status>`Data oznacza rewizję, którą
zgłoszono `peer_info().protocol_version` ; każda inna wartość to błąd uruchamiania
błąd. `Auto` zwracało taki sam wynik przy przypiętej i nieprzypiętej wersji
`legacy_version`.

| Odpowiedź peera | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | Brak wyniku po 20 s | 2025-11-25 po 10 s |
| HTTP 400, puste ciało | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 401 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| HTTP 403 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| Serwer Rust 17 | `-32022` | 2026-07-28 | 2026-07-28 |

Przypięcie ma znaczenie w komunikacji sieciowej, a nie w tej tabeli. Przy przejściu awaryjnym nieprzypięty `Auto`
wysyła `initialize` z `"protocolVersion": "2026-07-28"`, a przypięty `Auto`
wysyła 2025-11-25.

Co to oznacza dla Twojego klienta:

- `Auto` obniża wersję przy każdym błędzie wyglądającym na błąd starszego peera, w tym `-32602` oraz
  `-32000`, a także w przypadku wolnego peera. Po uruchomieniu sprawdź
  `peer_info().protocol_version` i rejestruj obniżenie wersji lub go odmawiaj.
- `Auto` nie obniża wersji przy HTTP 401 ani 403, więc pośrednik uwierzytelniający nie może zmusić go do
  użycia starego uzgadniania.
- `Discover` nigdy nie obniża wersji, ale nie ma limitu czasu w razie braku odpowiedzi peera.
  Opakuj `serve_with_lifecycle` w `tokio::time::timeout`.
- Klient `Initialize` nie może połączyć się z serwerem obsługującym wyłącznie wersję 2026-07-28.

## Istniejący klient HTTP w Rust używa trybu Discover

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
w lekcji 06 wywołuje `serve_with_lifecycle` za pomocą
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
przez `StreamableHttpClientTransport` (wiersze 20–27). Wypisuje wybraną
rewizję z `peer_info()` (wierszy 32 i 40). Jego
`with_protocol_version(V_2026_07_28)` wywołanie (wiersze 14–18) nie wpływa na wybór
trybu Discover.

Ponieważ nie ma trybu awaryjnego, nie działa z żadnym starszym peerem. W przypadku
`http_peer.py`kończy działanie z `-32600` dla pustej odpowiedzi 400, `AuthRequired` dla
401, a `InsufficientScope` dla 403. Test dymny sprawdza, czy żądania
są `server/discover`, `tools/list`, a następnie `tools/call`, z
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`, dla każdego żądania `_meta`i bez
`Mcp-Session-Id`.

## Typy odpowiedzi uwzględniające MRTR

- **Serwer.** `ServerHandler::call_tool` zwraca `CallToolResponse`, a nie
  `CallToolResult` (`handler/server.rs`wiersz 639). `get_prompt` i
  `read_resource` zwracają `GetPromptResponse` oraz `ReadResourceResponse`
  (wiersze 511 i 553). `CallToolResponse` to `Complete`, `InputRequired`, lub
  `Task` (`model/mrtr.rs`wiersze 105–113), i `CallToolResult` konwertuje za pomocą
  `.into()` (wiersz 115). rmcp wysyła `input_required` wyłącznie do peerów używających wersji 2026-07-28
  (`handler/server.rs`wiersze 86–113).
- **Klient.** `RunningService::call_tool` odpowiada `input_required` rund
  za pośrednictwem `ClientHandler`maksymalnie `DEFAULT_MRTR_MAX_ROUNDS` (10), a
  zwraca końcowy `CallToolResult` (`service/client.rs`wiersz 2417;
  `model/mrtr.rs`wiersz 53). `Peer::call_tool` wysyła jedną rundę i traktuje odpowiedź
  MRTR lub odpowiedź zadania jako nieoczekiwaną (wiersz 1832). Aby sprawdzić surową odpowiedź, użyj
  `call_tool_once` (wiersza 1583).

Serwer z lekcji 17 zwraca wyłącznie `Complete` wyniki. Nie obsługuje
`InputRequired` ani `Task`.

## Przechowuj stan poza procedurą obsługi pojedynczego żądania

Informacje o wydaniu rmcp-v3.0.0 mówią: „RMCP tworzy nową procedurę obsługi dla każdego
żądania, dlatego stan trwały musi być przechowywany poza procedurą obsługi”.
`StreamableHttpServerConfig` dokumentacja dodaje, że żądania w wersji 2026-07-28 „zawsze są
obsługiwane bezstanowo”, niezależnie od ustawienia sesji starszego typu
(`transport/streamable_http_server/tower.rs`wiersze 227–230).

Serwer z lekcji 17 przechowuje koszyki w `Store` (i
`Arc<Mutex<HashMap>>`) kopiuje go do każdej procedury obsługi w fabryce usług
(`replica_app` w
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

Każdy uchwyt jest powiązany z klientem, który go utworzył, więc klient, który przełącza się
między replikami, zachowuje swój koszyk, a inni klienci nie mogą z niego korzystać.

## Poziomy i rozszerzenia

Rust ma poziom Tier 1 na [liście SDK](https://modelcontextprotocol.io/docs/sdk).
Strona [poziomów SDK](https://modelcontextprotocol.io/community/sdk-tiers)
mówi, że SDK poziomu Tier 1 „implementują wszystkie funkcje nieeksperymentalne” oraz że
„rozszerzenia protokołu (takie jak Tasks i MCP Apps) nie są wymagane na żadnym
poziomie”. rmcp 3.12.1 zawiera typy dla rozszerzenia `io.modelcontextprotocol/tasks`
, ale ta lekcja ich nie testuje. Ta karta nie jest podstawą do deklarowania obsługi rozszerzeń w Rust.
obsługi rozszerzeń w Rust na podstawie tej karty.

## Wykonaj ćwiczenie ze starszym peerem

Ćwiczenie [ze starszym peerem w Rust](../solution/rust/README.md) uruchamia testy lekcji dla
starszych peerów/i nowoczesnych peerów na zamrożonych peerach Python. Uruchom
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`polecenie
`cargo test --locked` i oczekuj 13 zaliczonych testów w czterech plikach binarnych.

Testy potwierdzają zmierzone wyniki wyboru wersji i dodatkowo sprawdzają, że:

- **`Discover`** zwraca błąd starszego peera po wysłaniu wyłącznie
  `server/discover`, więc nigdy nie obniża wersji bez powiadomienia.
- **`Auto`** wysyła `initialize` i wybiera 2025-11-25 dla `-32601`,
  `-32602`, `-32000`, pustą odpowiedź HTTP 400 i 10 sekund ciszy. Ponadto
  korzysta awaryjnie z `-32010` z sondy. W przypadku rygorystycznego, nowoczesnego peera, to
  kończy się `LegacyFallbackFailed` oboma błędami.
- Po tym, jak `Auto` nastąpi fallback, `initialize` nie ma limitu czasu, więc opakuj uruchomienie w
  `tokio::time::timeout` w obu trybach.
- rmcp nie weryfikuje `structuredContent` względem `outputSchema` w
  kliencie, więc ćwiczenie `try_tool` weryfikuje.

## Uruchom kontrolę zgodności

Użyj Rust 1.100.1 i Python 3.13.17 z `mcp==2.3.0`. Z
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

Oczekiwany wynik:

- **Cargo:** `4 passed` (testy jednostkowe) i `2 passed` (`tests/wire.rs`).
- **Test protokołu:** `Ran 5 tests` i `OK`.
- **Test transkrypcji:** `Ran 1 test` i `OK`. Test odtwarza wszystkie dziewięć kroków
  wspólnego transkryptu komunikacji.

Aby odtworzyć wiersz tabeli wyboru, uruchom `lifecycle` przykład z
trybem (`initialize`, `discover`, `auto`, lub `auto-pinned`) i peerem:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

Oczekiwany wynik `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. Przy
`discover`, oczekuj `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` i kodu wyjścia 1. Czasy mogą się różnić.

W przypadku peera HTTP uruchom `http_peer.py` w jednym terminalu. Wypisze
`Serving http://127.0.0.1:<port>/mcp`. W drugim terminalu przekaż ten adres URL:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

Aby uruchomić test dymny klienta z lekcji 06, z
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

Oczekiwany wynik `1 passed` z `tests/smoke.rs`.

Testy te obejmują wykrywanie, obwiednię każdego żądania i błędy wersji,
wskazówki dotyczące pamięci podręcznej ze stałą kolejnością narzędzi, uchwyt powiązany z wywołującym w dwóch
replikach oraz wybór cyklu życia w przypadku zamrożonych peerów. Nie obejmują
MRTR `input_required` rund, `subscriptions/listen`, zasobów ani żadnego
rozszerzenia.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->