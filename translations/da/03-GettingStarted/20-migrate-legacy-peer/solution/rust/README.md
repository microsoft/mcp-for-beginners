# Øvelse med gammel peer i Rust

> Denne lektion er rettet mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dette Cargo-projekt kører lektionens øvelse med gammel peer/med moderne peer
det officielle Rust-SDK, `rmcp` 3.12.1. Testene starter de fastlåste Python-peers i
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python), opretter forbindelse med hver rmcp-livscyklustilstand og registrerer
hver JSON-RPC-meddelelse. De beviser, hvilken revision der blev kørt, fejler ved en lydløs
nedgradering og rapporterer en ikke-understøttet funktion anderledes end en fejl.
Læs [lektionen](../../README.md) og
[Rust-migrationskortet](../../cards/rust.md) først.

## Forudsætninger

- Rust 1.100.1 (edition 2024, `rust-version = "1.100"`). Cratet fastlåser
  `rmcp = "=3.12.1"`, og `Cargo.lock` er indchecket, så angiv altid
  `--locked`.
- Python 3.13 på `PATH` som `python`. Peers bruger kun standardbiblioteket,
  så der er ikke noget at installere. Hvis du vil bruge en anden fortolker, skal du angive `PYTHON`
  miljøvariablen til dens sti.

HTTP-testene bruger rmcp's reqwest-transport uden TLS, så bygningen ikke
har brug for en C-kompiler. Følg vejledningen til
[Windows GNU-værktøjskæden](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
fra lektion 17.

## Kør testene

Fra denne mappe:

```powershell
cargo test --locked
```

Forvent fire resultatlinjer, én for hver testbinær:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` tager omkring 13 sekunder, fordi `Auto` venter 10 sekunder
på en tavs peer, før den falder tilbage. Hver opstart har en tidsgrænse,
så en peer, der går i stykker, får en test til at fejle i stedet for at hænge.

## Hvad projektet indeholder

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) indeholder hjælpefunktionerne. De afspejler
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` omslutter enhver rmcp-klienttransport og skriver hver meddelelse til en
    `Trace`, i samme `{"dir", "message"}` format som Python-sporene.
  - `connect` kalder `serve_with_lifecycle` inde i `tokio::time::timeout`.
  - `refuse_downgrade` fejler, medmindre rmcp valgte 2026-07-28.
  - `prove_revision` og `require_modern` afgør alene ud fra sporet, hvilken
    revision der blev kørt.
  - `try_tool` og `try_resources` returnerer `ok`, `unsupported`, eller `failed`.
  - `check_output` kontrollerer `structuredContent` mod værktøjets
    `outputSchema`. Den dækker `type`, `properties`, `required`, og `items`,
    hvilket er nok til værktøjet i denne lektion. Brug en fuld JSON Schema-validator
    i produktion.
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) dækker, hvordan `Discover` og `Auto`
  vælger en revision.
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) dækker Streamable HTTP-svar.
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) dækker ikke-understøttede og mislykkede
  udfald samt outputskemaet.

Peers er:

| Peer | Adfærd |
| --- | --- |
| `auth_error_peer.py` med `WEATHER_TOKEN=let-me-in` | Streng 2026-07-28-server. Den afviser `initialize` med `-32022`. Uden tokenet `get_forecast` returnerer `-32010`. |
| `legacy_peer.py --discover-error <reply>` | Fastlåst 2025-11-25-server med kun `tools` funktionen. `<reply>` bestemmer, hvordan den svarer `server/discover`. |
| `broken_peer.py --mode silent` | Læser anmodninger og svarer aldrig. |
| `http_peer.py --discover-status <status>` | Fastlåst 2025-11-25 Streamable HTTP-server, der svarer `server/discover` med `<status>`. |

## Hvad hver test beviser

| Test | Hvad den beviser | Specifikationsregel |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` vælger 2026-07-28. Trafikken er `server/discover`, `tools/list`, `tools/call`, uden `initialize`. `get_forecast` returnerer `structuredContent` der matcher dens `outputSchema`, og `require_modern` accepterer sporet. | En klient, der understøtter begge versioner "**BØR** undersøge med `server/discover` før den sender en anden anmodning" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | Mod `-32601`, `-32602`, og `-32000`, `Discover` returnerer peerens fejl efter kun at have sendt `server/discover`. `Auto` sender `initialize` med 2025-11-25 og vælger 2025-11-25, og `refuse_downgrade` fanger det. Et `{}` resultat stopper begge tilstande med `ExpectedInitResult`. Mod den moderne peer `Auto` vælger også 2026-07-28. | "Tilbagefaldet **MÅ IKKE** være knyttet til én bestemt fejlkode" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). En klient, der kun understøtter den moderne version, fejler mod en gammel server: "På stdio **BØR** sende `server/discover` først for at fejle deterministisk; klienten viser derefter brugeren en brugbar fejl" ([versionsstyring](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | Uden `legacy_version`spørger tilbagefaldet efter `initialize` 2026-07-28, den `ClientConfig` version. Den gamle peer svarer stadig med 2025-11-25. | SDK-adfærd. Se [kortet](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | Sporets kontrol afviser et 2025-11-25-spor, selvom værktøjskaldet virkede. Et mislykket `Discover` efterlader et ubekræftet spor, som kontrollen også afviser. | Samme versionsstyringsregel: Vis en brugbar fejl, og kør ikke videre i stilhed. |
| `silent_peers_are_bounded` | `Auto` falder tilbage efter 10 sekunders tavshed. `Discover` returnerer aldrig af sig selv, så opkalderens tidsgrænse (3 sekunder her) stopper det. Efter at `Auto` falder tilbage, venter det på `initialize` uden egen tidsgrænse, så en død peer kun stoppes af opkalderens tidsgrænse (13 sekunder her). | En peer, der "ikke svarer inden for en rimelig tidsgrænse", er gammel ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | Et 401- eller 403-svar på `server/discover` stopper begge tilstande med `WWW-Authenticate` udfordringen fra `auth_challenge()`. Ingen af dem sender `initialize`. | 401 og 403 kommer fra [autorisation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), ikke versionsstyring, så de er ikke tegn på en version (lektionens politik). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp omdanner et tomt 400-svar til `-32600`. `Discover` returnerer det; `Auto` falder tilbage til 2025-11-25. | En klient, der understøtter begge versioner "**MÅ** finde ud af, hvilken version serveren bruger, ved først at forsøge en moderne anmodning. På `400 Bad Request`, bør klienten **BØR** undersøge svarteksten, før den falder tilbage" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | Den gamle peer har ikke funktionen `resources` og heller ikke værktøjet `get_alerts` . Begge er `unsupported`, og trafikken indeholder ikke `resources/list` og kun én `tools/call`, for `get_forecast`. | Begge parter **SKAL** "Kun bruge funktioner, der er blevet forhandlet med succes" ([2025-11-25-livscyklus](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | Uden tokenet `get_forecast` returnerer `-32010`. Udfaldet er `failed`, klienten bliver på 2026-07-28, og intet sender `initialize`, i nogen af tilstandene. | Kun undersøgelsen afgør versionen. Et mislykket kald er ikke grundlag for at fastslå versionen (lektionens politik). |
| `a_guarded_discover_fails_both_modes` | Når peer'en afviser `server/discover` med `-32010`, `Discover` returnerer `-32010`. `Auto` behandler det som en gammel peer, sender `initialize`, og returnerer `LegacyFallbackFailed` med `-32010` og den strenge peers `-32022`. | Alt andet end en genkendt moderne fejl "identificerer en gammel server" ([versionsstyring](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). Lektionens politik falder ikke tilbage ved en tilladelsesfejl; i Rust kan du bruge `Discover` til det. |
| `output_that_breaks_the_schema_is_a_failure` | Med `--bad-output`returnerer rmcp's `call_tool` det ugyldige `structuredContent` som en succes. `try_tool` rapporterer `failed`, i begge versioner. | "Servere **SKAL** levere strukturerede resultater, der overholder dette skema. Klienter **BØR** validere strukturerede resultater i forhold til dette skema" ([værktøjer](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

De to enhedstests i `src/lib.rs` kontrollerer `check_output` og at
`prove_revision` markerer en anmodning uden versionen 2026-07-28 `_meta` .

## Hvad rmcp gør og ikke gør

Vi observerede denne adfærd i rmcp 3.12.1. Kildelinjerne findes på
[Rust-migrationskortet](../../cards/rust.md).

- `Discover` falder aldrig tilbage. Den returnerer peerens fejl og har ingen
  egen tidsgrænse.
- `Auto` falder tilbage ved enhver JSON-RPC-fejl under undersøgelsen undtagen de moderne
  fejl `-32022`, `-32021`, og `-32020`. Testene viser dette for `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP), og `-32010`. Den falder også tilbage efter
  10 sekunders tavshed. Denne tidsgrænse kan ikke konfigureres.
- Når `Auto` falder tilbage, har `initialize` anmodningen ingen tidsgrænse. Omslut
  opstarten med `tokio::time::timeout` i begge tilstande.
- Et svar med succes, som ikke er en `DiscoverResult`, såsom `{}`, stopper begge tilstande
  med `ExpectedInitResult`. Tabellen for stdio i lektionen klassificerer det svar som
  gammel, så `Auto` falder ikke tilbage, selvom lektionen siger, at den må.
- Over HTTP forbliver et 401- eller 403-svar en transportfejl, så `Auto` nedgraderer
  ikke. `auth_challenge()` returnerer `WWW-Authenticate` værdien for begge,
  men `is_authorization_required()` gælder `true` kun for 401.
- rmcp kontrollerer ikke `structuredContent` i forhold til `outputSchema` på
  klienten. Validér det selv, sådan som `try_tool` gør.

## IKKE VERIFICERET

- **Andre platforme.** Vi kørte kun testene på Windows med
  `x86_64-pc-windows-gnu` værktøjskæden. Linux-, macOS- og MSVC-bygninger blev ikke
  kørt.
- **Formatering og lintkontroller.** `rustfmt` og `clippy` var ikke installeret i
  valideringsværktøjskæden, så `cargo fmt --check` og `cargo clippy` blev ikke
  kørt.
- **Ikke dækket.** Testene afprøver ikke en `-32022` gentagelse,
  `-32020` eller `-32021` på undersøgelsen, MRTR `input_required` runder eller
  Tasks-udvidelsen. Ingen fastlåst peer i denne lektion genererer disse svar.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->