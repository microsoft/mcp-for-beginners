# Test av äldre peer i Rust

> Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Det här Cargo-projektet kör lektionens test av äldre och/moderna peers med den
officiella Rust-SDK:n, `rmcp` 3.12.1. Testerna startar de frysta Python-peers som finns i
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python), ansluter med varje rmcp-livscykelläge och registrerar
varje JSON-RPC-meddelande. De bevisar vilken revision som kördes, misslyckas vid en tyst
nedgradering och rapporterar en funktion som inte stöds annorlunda än en misslyckad sådan.
Läs [lektionen](../../README.md) och
[migreringskortet för Rust](../../cards/rust.md) först.

## Förkunskaper

- Rust 1.100.1 (edition 2024, `rust-version = "1.100"`). Crate-paketet låser
  `rmcp = "=3.12.1"`, och `Cargo.lock` är incheckad, så ange alltid
  `--locked`.
- Python 3.13 på `PATH` som `python`. Peers använder bara standardbiblioteket,
  så det finns inget att installera. Om du vill använda en annan tolk anger du `PYTHON`
  miljövariabeln till dess sökväg.

HTTP-testerna använder rmcp:s reqwest-transport utan TLS, så bygget
behöver ingen C-kompilator. Följ anvisningarna för
[Windows GNU-verktygskedjan](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
från lektion 17.

## Kör testerna

Från den här mappen:

```powershell
cargo test --locked
```

Förvänta dig fyra resultatrader, en för varje testbinär:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` tar ungefär 13 sekunder, eftersom `Auto` väntar i 10 sekunder
på en tyst peer innan den faller tillbaka. Varje start körs med en tidsgräns,
så en peer som inte fungerar leder till att testet misslyckas i stället för att hänga.

## Projektets innehåll

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) innehåller hjälpfunktionerna. De speglar
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` omsluter valfri rmcp-klienttransport och skriver varje meddelande till en
    `Trace`, i samma `{"dir", "message"}` format som Python-spåren.
  - `connect` anropar `serve_with_lifecycle` inuti `tokio::time::timeout`.
  - `refuse_downgrade` misslyckas om inte rmcp valde 2026-07-28.
  - `prove_revision` och `require_modern` avgör enbart utifrån spåret vilken
    revision som kördes.
  - `try_tool` och `try_resources` returnerar `ok`, `unsupported`, eller `failed`.
  - `check_output` kontrollerar `structuredContent` mot verktygets
    `outputSchema`. Den täcker `type`, `properties`, `required`, och `items`,
    vilket räcker för verktyget i den här lektionen. Använd en fullständig JSON Schema-validator
    i produktion.
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) behandlar hur `Discover` och `Auto`
  väljer en revision.
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) behandlar svar från Streamable HTTP.
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) behandlar utfall som inte stöds och misslyckade
  utfall samt utdataschemat.

Peers är:

| Peer | Beteende |
| --- | --- |
| `auth_error_peer.py` med `WEATHER_TOKEN=let-me-in` | Strikt 2026-07-28-server. Den avvisar `initialize` med `-32022`. Utan token returnerar `get_forecast` returnerar `-32010`. |
| `legacy_peer.py --discover-error <reply>` | Fryst 2025-11-25-server med enbart `tools` funktionen. `<reply>` avgör hur den svarar `server/discover`. |
| `broken_peer.py --mode silent` | Läser begäranden och svarar aldrig. |
| `http_peer.py --discover-status <status>` | Fryst 2025-11-25 Streamable HTTP-server som svarar `server/discover` med `<status>`. |

## Vad varje test bevisar

| Test | Vad det bevisar | Specifikationsregel |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` väljer 2026-07-28. Trafiken är `server/discover`, `tools/list`, `tools/call`, utan `initialize`. `get_forecast` returnerar `structuredContent` som matchar dess `outputSchema`, och `require_modern` accepterar spåret. | En klient för båda versionerna "**BÖR** sondera med `server/discover` innan någon annan begäran skickas" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | Mot `-32601`, `-32602`, och `-32000`, `Discover` returnerar peerens fel efter att bara ha skickat `server/discover`. `Auto` skickar `initialize` med 2025-11-25 och väljer 2025-11-25, och `refuse_downgrade` fångar upp det. Ett `{}` resultat stoppar båda lägena med `ExpectedInitResult`. Mot den moderna peeren `Auto` väljer också 2026-07-28. | "Återgången **FÅR INTE** vara knuten till en specifik felkod" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). En klient som bara stöder den moderna versionen misslyckas mot en äldre server: "På stdio **BÖR** skicka `server/discover` först, så att felet blir deterministiskt; klienten visar sedan användaren ett handlingsbart felmeddelande" ([versionshantering](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | Utan `legacy_version`frågar återgången efter `initialize` 2026-07-28, den `ClientConfig` versionen. Den äldre peeren svarar ändå med 2025-11-25. | SDK-beteende. Se [kortet](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | Spårskyddet avvisar ett 2025-11-25-spår även om verktygsanropet fungerade. Ett misslyckat `Discover` lämnar ett obestyrkt spår, som skyddet också avvisar. | Samma versionshanteringsregel: visa ett handlingsbart felmeddelande, kör inte vidare i tysthet. |
| `silent_peers_are_bounded` | `Auto` faller tillbaka efter 10 sekunders tystnad. `Discover` returnerar aldrig av sig själv, så anroparens gräns (3 sekunder här) stoppar det. Efter att `Auto` faller tillbaka väntar det på `initialize` utan någon egen gräns, så en peer som inte svarar stoppas endast av anroparens gräns (13 sekunder här). | En peer som "inte svarar inom en rimlig tidsgräns" är äldre ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | Ett 401- eller 403-svar på `server/discover` stoppar båda lägena, med `WWW-Authenticate` utmaningen från `auth_challenge()`. Inget av lägena skickar `initialize`. | 401 och 403 kommer från [auktorisering](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), inte versionshantering, så de är inte belägg för en viss era (lektionens policy). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp gör om ett tomt 400-svar till `-32600`. `Discover` returnerar det; `Auto` faller tillbaka till 2025-11-25. | En klient för båda versionerna "**FÅR** ta reda på vilken era servern stöder genom att först försöka med en modern begäran. På `400 Bad Request`, bör klienten **BÖR** granska svarskroppen innan den faller tillbaka" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | Den äldre peeren saknar `resources` funktionen och har inget `get_alerts` verktyg. Båda är `unsupported`, och trafiken saknar `resources/list` och innehåller bara ett `tools/call`, för `get_forecast`. | Båda parter **MÅSTE** "Endast använda funktioner som har förhandlats fram framgångsrikt" ([livscykel från 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | Utan token `get_forecast` returnerar `-32010`. Utfallet är `failed`, klienten stannar på 2026-07-28, och inget skickar `initialize`, i något av lägena. | Endast sonderingen avgör eran. Ett misslyckat anrop är ett misslyckat försök att undersöka (lektionens policy). |
| `a_guarded_discover_fails_both_modes` | När peeren avvisar `server/discover` med `-32010`, `Discover` returnerar `-32010`. `Auto` tolkar det som en äldre server, skickar `initialize`och returnerar `LegacyFallbackFailed` med `-32010` och den strikta peerens `-32022`. | Allt annat än ett igenkänt modernt fel "identifierar en äldre server" ([versionshantering](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). Lektionens policy faller inte tillbaka vid ett behörighetsfel; i Rust används `Discover` för det. |
| `output_that_breaks_the_schema_is_a_failure` | Med `--bad-output`returnerar rmcp:s `call_tool` det felaktiga `structuredContent` som en lyckad körning. `try_tool` rapporterar `failed`, i båda erorna. | "Servrar **MÅSTE** tillhandahålla strukturerade resultat som följer det här schemat. Klienter **BÖR** validera strukturerade resultat mot det här schemat" ([verktyg](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

De två enhetstesterna i `src/lib.rs` kontrollerar `check_output` och att
`prove_revision` markerar en begäran utan versionen 2026-07-28 `_meta` .

## Vad rmcp gör och inte gör

Vi observerade följande beteenden i rmcp 3.12.1. Källkodsraderna finns i
[migreringskortet för Rust](../../cards/rust.md).

- `Discover` faller aldrig tillbaka. Den returnerar peerens fel och har ingen
  egen tidsgräns.
- `Auto` faller tillbaka vid alla JSON-RPC-fel från sonderingen utom de moderna
  felen `-32022`, `-32021`, och `-32020`. Testerna visar detta för `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP), och `-32010`. Den faller också tillbaka efter
  10 sekunders tystnad. Den tidsgränsen kan inte konfigureras.
- Efter att `Auto` har fallit tillbaka saknar `initialize` begäran en tidsgräns. Omslut
  starten med `tokio::time::timeout` i båda lägena.
- Ett lyckat svar som inte är ett `DiscoverResult`, till exempel `{}`, stoppar båda lägena
  med `ExpectedInitResult`. Lektionens stdio-tabell klassar svaret som
  äldre, så `Auto` faller inte tillbaka där lektionen säger att den får göra det.
- Över HTTP förblir ett 401- eller 403-svar ett transportfel, så `Auto` nedgraderar
  inte. `auth_challenge()` returnerar `WWW-Authenticate` värdet för båda,
  men `is_authorization_required()` gäller `true` endast för 401.
- rmcp kontrollerar inte `structuredContent` mot `outputSchema` på
  klientsidan. Validera det själv, vilket `try_tool` gör.

## OBEKRÄFTAT

- **Andra plattformar.** Vi körde bara testerna på Windows med
  `x86_64-pc-windows-gnu` verktygskedjan. Byggen för Linux, macOS och MSVC
  kördes inte.
- **Formatering och lint-kontroller.** `rustfmt` och `clippy` var inte installerade i
  valideringsverktygskedjan, så `cargo fmt --check` och `cargo clippy` kördes
  inte.
- **Täcks inte.** Testerna omfattar inte en `-32022` nytt försök,
  `-32020` eller `-32021` på sonderingen, MRTR- `input_required` omgångar eller
  Tasks-tillägget. Ingen fryst peer i den här lektionen ger sådana svar.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->