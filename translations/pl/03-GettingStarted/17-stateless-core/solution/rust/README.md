# Bezstanowy rdzeń w Rust

> Ta lekcja jest zgodna z [specyfikacją MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Poznaj wykrywanie, metadane dla każdego wywołania, jawne uchwyty i uwierzytelnianie między
replikami za pomocą oficjalnego SDK Rust (`rmcp`). Przeczytaj
[lekcję i ostrzeżenie dotyczące tożsamości wyłącznie lokalnej](../../README.md) przed uruchomieniem trybu
HTTP. Ten port ma te same narzędzia, zachowanie protokołu i testy co wersje w Pythonie,
TypeScripcie i C# .

## Wymagania wstępne i konfiguracja

Użyj Rust 1.100.1 (edycji 2024, `rust-version = "1.100"`). Crate przypina
`rmcp = "=3.12.1"`; `Cargo.lock` jest zatwierdzony w repozytorium, więc zawsze przekazuj `--locked`. W
tym katalogu:

```powershell
cargo build --locked
```

Zbuduj projekt przed uruchomieniem klienta: uruchamia on sąsiedni plik `server` binarny z
tego samego `target` katalogu. Python 3.13.17 z `mcp==2.3.0` jest potrzebny tylko do
wspólnych testów protokołu w [Zweryfikuj](#verify).

## Uruchom

```powershell
cargo run --locked --quiet --bin client
```

Oczekiwany wynik:

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

W przypadku HTTP pozostaw ten serwer uruchomiony. Wypisuje
`{"url":"http://127.0.0.1:8017/mcp"}`; przekaż `--port 0` dla portu efemerycznego.

```powershell
cargo run --locked --quiet --bin server -- --http
```

W innym terminalu:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

Oczekuj tych samych wierszy, z wyjątkiem tego, że `Created on A; continued on B` (kolejność może być
odwrócona). Zatrzymaj serwer za pomocą Ctrl+C.

## Zweryfikuj

Uruchom te polecenia z tego folderu po `cargo build --locked`. W systemie macOS lub Linux
użyj `target/debug/server`.

```powershell
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern `
  --transport stdio --method tools/list target\debug\server
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern `
  --transport stdio --method tools/call --tool-name create_basket `
  target\debug\server
```

Oczekuj `4 passed` (testów jednostkowych) i `2 passed` (`tests/wire.rs`) z Cargo, pięciu
zaliczonych testów protokołu, jednego zaliczonego testu transkrypcji (dziewięciu kroków protokołu)i dwóch
wymienionych narzędzi. Wynik `tools/call` zawiera `basket_id` i
`"replica": "stdio"`.

Wskaż harnessy Pythona na zbudowany plik binarny, a nie na `cargo run`. Każdy harness
czeka 15 sekund na każdą odpowiedź, a zimna `cargo run` kompilacja wlicza się do
tego limitu czasu.

## Co rmcp robi tutaj, a czego nie

rmcp 3.12.1 zapewnia, bez dodatkowego kodu w tym przykładzie:

- `server/discover` oraz kontrole dla każdego żądania `_meta` . Nieobsługiwana wersja
  zwraca `-32022`; brakujące metadane zwracają `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`, pola wskazówek pamięci podręcznej i `Mcp-Method`/`Mcp-Name`
  weryfikację nagłówków (`-32020`).
- Cykl życia klienta, metadane dla każdego żądania, rundy MRTR w
  `RunningService::call_tool`oraz standardowe nagłówki HTTP.
- Pętla zwrotna `Host` i `Origin` kontrole; akceptowane są tylko `localhost` oraz `127.0.0.1` źródła
  korzystające z HTTP.

Ten przykład implementuje:

- **Kolejność narzędzi.** `ToolRouter::list_all()` sortuje narzędzia według nazwy
  (`handler/server/router/tool.rs`), dlatego `list_tools` jest zapisywane ręcznie, aby zachować
  `create_basket` przed `add_document`. Ustawia `ttlMs: 0` i
  `cacheScope: "private"`.
- **Celowa `1900-01-01` sonda.** W trybie STDIO klient nadpisuje
  `_meta` dla jednego żądania wartością `PeerRequestOptions::with_meta`. W trybie HTTP
  wysyła surowy POST: transport SDK dodaje `Mcp-Method` tylko dla
  2026-07-28 lub nowszego (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **Tożsamość, repliki i brama.** Oprogramowanie pośredniczące axum wymusza
  tokeny demonstracyjne i akceptuje tylko źródła Origin z pętli zwrotnej. rmcp kopiuje żądanie HTTP
  `Parts` do kontekstu żądania, dzięki czemu handler odczytuje wywołującego.
  Dwie repliki i brama round-robin są oparte na axum, a nie na rmcp.
- **Uchwyty.** Magazyn, losowe uchwyty 24-bajtowe, pięciominutowy czas wygaśnięcia i
  limit 100 koszyków znajdują się w `Store`, współdzielonym przez `Arc`.

Ten przykład nie udostępnia zasobów, więc nie sprawdza, czy `resources/read`
zwraca `-32602` dla brakującego zasobu. Nie testuje też wyników MRTR
`input_required` , `subscriptions/listen`ani rozszerzenia Tasks. rmcp
ma typy dla nich wszystkich, ale ta lekcja ich nie weryfikuje.

### Uwagi dotyczące łańcucha narzędzi Windows GNU

Weryfikowaliśmy przy użyciu `x86_64-pc-windows-gnu`, ponieważ łańcuch narzędzi MSVC wymaga
Visual Studio Build Tools. W przypadku łańcucha narzędzi GNU:

- Zależność `windows-link` wymaga `dlltool`, które wymaga asemblera
  (`as.exe`) niedostarczanego z łańcuchem narzędzi Rust GNU. Plik wykonywalny łańcucha narzędzi
  `dlltool` uruchamia się `as` z własnego folderu, a nie z `PATH`, więc skopiuj MinGW-w64
  binutils `as.exe` (oraz biblioteki DLL obok niego) do
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`. Ponowne uruchomienie
  podczas którego umieszczono `as.exe` tylko w `PATH` zakończyło się błędem `CreateProcess`.
- MinGW `dlltool` nie działa ze ścieżkami dłuższymi niż 260 znaków. Jeśli kompilacja
  zgłasza `Can't open def file`, ustaw krótką `CARGO_TARGET_DIR`, na przykład
  `C:\t`. Pliki binarne będą wtedy umieszczane tam zamiast w `target\debug`.

Te kroki dotyczą wyłącznie łańcucha narzędzi Windows GNU. Kompilacji dla systemów Linux, macOS ani MSVC
nie przeprowadzano w tym przykładzie.

## Różnice w migracji

Oto zmiany przy przejściu z serwera i klienta rmcp 2.x z okresu 2025-11-25 do tego
przykładu z 2026-07-28. rmcp 3.0.0 było pierwszym wydaniem obsługującym 2026-07-28.

- **Uruchomienie klienta.** W rmcp 2.x `client_config.serve(transport)` wywołuje
  `initialize`, a następnie `notifications/initialized`. Ten klient wywołuje
  `serve_with_lifecycle` z
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  Wysyła `server/discover` i wybiera pierwszą preferowaną wersję wymienioną przez
  serwer.
- **Uzgadnianie.** Sesja 2025-11-25 jest negocjowana raz. 2026-07-28 nie ma
  uzgadniania. Ten serwer wymienia tylko 2026-07-28, więc rmcp odrzuca starszy
  `initialize` z `-32022`.
- **Metadane żądania.** W 2025-11-25 sesja przenosi wersję i
  możliwości. Teraz każde żądanie zawiera `_meta` wraz z wersją protokołu,
  informacjami o kliencie i jego możliwościami. Serwer odrzuca nieobsługiwaną
  wersję (`-32022`) lub brakujące pola (`-32602`).
- **HTTP.** Serwery 2025-11-25 używają `Mcp-Session-Id`, strumienia GET i
  `with_stateful_mode`. Ten serwer nie wysyła nagłówka sesji. Używa
  `with_legacy_session_mode(false)` (, przemianowanego z `with_stateful_mode`) oraz
  `with_stateless_protocol_metadata_required(true)`.
- **Stan serwera.** Stan handlera był dotąd zachowywany przez czas trwania sesji. W HTTP rmcp
  tworzy teraz nowy handler dla każdego żądania, dlatego magazyn koszyków znajduje się poza
  nim.
- **Wyniki narzędzi.** `call_tool` dawniej zwracało `CallToolResult`. Teraz
  zwraca wynik uwzględniający MRTR `CallToolResponse`; `.into()` konwertuje
  `CallToolResult`.
- **Zasady wersjonowania.** Wersja była wcześniej niejawna. Teraz
  `supported_protocol_versions()` oraz `get_info().with_protocol_version(...)`
  wskazują 2026-07-28. Klient używa `Discover`, a nie `Auto`, więc starszy peer
  powoduje błąd, zamiast cichego obniżenia wersji.

Informacje o tym, jak `Discover` i `Auto` wybierają protokół, znajdziesz w
[karcie migracji Rust](../../../20-migrate-legacy-peer/cards/rust.md). Aby
samodzielnie porównać tryby, uruchom `lifecycle` przykład z peerem:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

Oczekuj `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`. Tryby
to `initialize`, `discover`, `auto`oraz `auto-pinned`. W przypadku peera HTTP
przekaż `http <url>` zamiast polecenia.

Źródła:

- [Informacje o wydaniu rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  oraz [przewodnik migracji RMCP 3.0](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [Wydanie rmcp-v3.12.1](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  i jego [dziennik zmian](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- Dziennik zmian specyfikacji [dziennik zmian](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [cykl życia](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  oraz [transport Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->