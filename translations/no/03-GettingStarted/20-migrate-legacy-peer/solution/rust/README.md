# Øvelse med gammel peer i Rust

> Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dette Cargo-prosjektet kjører leksjonens øvelse med gammel/moderne peer med
den offisielle Rust-SDK-en, `rmcp` 3.12.1. Testene starter de fryste Python-peerne i
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python), kobler til med hver rmcp-livssyklusmodus og registrerer
hver JSON-RPC-melding. De beviser hvilken revisjon som ble kjørt, feiler ved en stille
nedgradering og rapporterer en funksjon som ikke støttes annerledes enn en som feilet.
Les [leksjonen](../../README.md) og
[Rust-migreringskortet](../../cards/rust.md) først.

## Forutsetninger

- Rust 1.100.1 (utgave 2024, `rust-version = "1.100"`). Crate-en låser
  `rmcp = "=3.12.1"`, og `Cargo.lock` er innsendt, så oppgi alltid
  `--locked`.
- Python 3.13 på `PATH` som `python`. Peerene bruker bare standardbiblioteket,
  så ingenting må installeres. Hvis du vil bruke en annen tolk, angir du `PYTHON`
  miljøvariabelen til banen dens.

HTTP-testene bruker rmcp-transporten reqwest uten TLS, så byggingen
trenger ingen C-kompilator. Følg notatene for
[Windows GNU-verktøykjeden](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
fra leksjon 17.

## Kjør testene

Fra denne mappen:

```powershell
cargo test --locked
```

Forvent fire resultatlinjer, én for hver testbinærfil:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` tar omtrent 13 sekunder, fordi `Auto` venter i 10 sekunder
på en stille peer før den går tilbake. Hver oppstart kjøres med en tidsgrense,
så en peer som ikke fungerer, får en test til å feile i stedet for å henge.

## Innholdet i prosjektet

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) har hjelpefunksjonene. De speiler
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` pakker inn enhver rmcp-klienttransport og skriver hver melding til en
    `Trace`, i samme `{"dir", "message"}` format som Python-sporene.
  - `connect` kaller `serve_with_lifecycle` inni `tokio::time::timeout`.
  - `refuse_downgrade` feiler med mindre rmcp valgte 2026-07-28.
  - `prove_revision` og `require_modern` avgjør ut fra sporet alene hvilken
    revisjon som ble kjørt.
  - `try_tool` og `try_resources` returnerer `ok`, `unsupported`, eller `failed`.
  - `check_output` kontrollerer `structuredContent` mot verktøyets
    `outputSchema`. Den dekker `type`, `properties`, `required`, og `items`,
    som er nok for verktøyet i denne leksjonen. Bruk en fullstendig JSON Schema-validator
    i produksjon.
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) dekker hvordan `Discover` og `Auto`
  velger en revisjon.
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) dekker svar fra Streamable HTTP.
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) dekker utfall som ikke støttes og mislykkede
  utfall, samt utdata-skjemaet.

Peerene er:

| Peer | Atferd |
| --- | --- |
| `auth_error_peer.py` med `WEATHER_TOKEN=let-me-in` | Streng 2026-07-28-server. Den avviser `initialize` med `-32022`. Uten tokenet `get_forecast` returnerer `-32010`. |
| `legacy_peer.py --discover-error <reply>` | Fryst 2025-11-25-server med bare `tools` funksjonen. `<reply>` avgjør hvordan den svarer `server/discover`. |
| `broken_peer.py --mode silent` | Leser forespørsler og svarer aldri. |
| `http_peer.py --discover-status <status>` | Fryst 2025-11-25 Streamable HTTP-server som svarer `server/discover` med `<status>`. |

## Hva hver test beviser

| Test | Hva den beviser | Spesifikasjonsregel |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` velger 2026-07-28. På ledningen er det `server/discover`, `tools/list`, `tools/call`, uten `initialize`. `get_forecast` returnerer `structuredContent` som samsvarer med dens `outputSchema`, og `require_modern` godtar sporet. | En klient for begge epoker "**SHOULD** teste med `server/discover` før den sender andre forespørsler» ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | Mot `-32601`, `-32602`, og `-32000`, `Discover` returnerer peerens feil etter at den bare har sendt `server/discover`. `Auto` sender `initialize` ved 2025-11-25 og velger 2025-11-25, og `refuse_downgrade` fanger den opp. Et `{}` resultat stanser begge modusene med `ExpectedInitResult`. Mot den moderne peeren `Auto` velger også 2026-07-28. | «Reservevalget **MUST NOT** være knyttet til én bestemt feilkode» ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). En klient som bare støtter moderne versjon, feiler mot en eldre server: «På stdio **SHOULD** sende `server/discover` først for å feile deterministisk; klienten viser deretter brukeren en handlingsrettet feil» ([versjonering](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | Uten `legacy_version`spør reservevalget etter `initialize` 2026-07-28, `ClientConfig` versjonen. Den eldre peeren svarer fortsatt med 2025-11-25. | SDK-atferd. Se [kortet](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | Sporkontrollen avviser et 2025-11-25-spor selv om verktøykallet fungerte. Et mislykket `Discover` gir et spor som ikke er bevist, og dette avvises også av kontrollen. | Samme versjoneringsregel: vis en handlingsrettet feil, ikke kjør videre i det stille. |
| `silent_peers_are_bounded` | `Auto` går tilbake etter 10 sekunder uten svar. `Discover` returnerer aldri av seg selv, så den som kaller den, må sette en grense på (3 sekunder her) for å stanse den. Etter at `Auto` går tilbake, venter den på `initialize` uten egen grense, så en peer som ikke svarer, stanses bare av grensen satt av den som kaller den (13 sekunder her). | En peer som «ikke svarer innen rimelig tid», er eldre ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | En 401 eller 403 på `server/discover` stanser begge modusene, med `WWW-Authenticate` utfordringen fra `auth_challenge()`. Ingen av dem sender `initialize`. | 401 og 403 skyldes [autorisasjon](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), ikke versjonering, så de er ikke bevis på epoke (leksjonens retningslinjer). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp gjør en tom 400 om til `-32600`. `Discover` returnerer den; `Auto` går tilbake til 2025-11-25. | En klient for begge epoker "**MAY** finne ut hvilken epoke serveren implementerer ved først å prøve en moderne forespørsel. På `400 Bad Request`, **SHOULD** undersøke svarinnholdet før den går tilbake» ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | Den eldre peeren har ingen `resources` funksjon og ingen `get_alerts` verktøy. Begge er `unsupported`, og det finnes ingen `resources/list` på ledningen, kun én `tools/call`, for `get_forecast`. | Begge parter **MUST** «Bare bruke funksjoner som er forhandlet fram» ([livssyklus for 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | Uten tokenet `get_forecast` returnerer `-32010`. Utfallet er `failed`, klienten blir på 2026-07-28, og ingenting sender `initialize`, i noen av modusene. | Bare testen avgjør epoken. Et mislykket kall er en mislykket undersøkelse (leksjonens retningslinjer). |
| `a_guarded_discover_fails_both_modes` | Når peeren avviser `server/discover` med `-32010`, `Discover` returnerer `-32010`. `Auto` tolker det som eldre, sender `initialize`og returnerer `LegacyFallbackFailed` med `-32010` og den strenge peerens `-32022`. | Alt annet enn en gjenkjent moderne feil «identifiserer en eldre server» ([versjonering](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). Leksjonens retningslinjer faller ikke tilbake ved en tillatelsesfeil; i Rust bruker du `Discover` for dette. |
| `output_that_breaks_the_schema_is_a_failure` | Med `--bad-output`returnerer rmcp `call_tool` det ugyldige `structuredContent` som et vellykket resultat. `try_tool` rapporterer `failed`, i begge epokene. | «Servere **MUST** levere strukturerte resultater som samsvarer med dette skjemaet. Klienter **SHOULD** validere strukturerte resultater mot dette skjemaet» ([verktøy](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

De to enhetstestene i `src/lib.rs` kontrollerer `check_output` og at
`prove_revision` flagger en forespørsel uten versjonen 2026-07-28. `_meta` Hva rmcp gjør og ikke gjør

## Hva rmcp gjør og ikke gjør

Vi observerte denne atferden i rmcp 3.12.1. Kildelinjene finnes i
[Rust-migreringskortet](../../cards/rust.md).

- `Discover` går aldri tilbake. Den returnerer peerens feil, og har ingen
  egen tidsgrense.
- `Auto` går tilbake ved enhver JSON-RPC-feil i testen, unntatt de moderne
  feilene `-32022`, `-32021`, og `-32020`. Testene viser dette for `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP), og `-32010`. Den går også tilbake etter
  10 sekunder uten svar. Denne tidsgrensen kan ikke konfigureres.
- Etter at `Auto` går tilbake, har `initialize` forespørselen ingen tidsgrense. Pakk inn
  oppstarten i `tokio::time::timeout` i begge modusene.
- Et vellykket svar som ikke er en `DiscoverResult`, for eksempel `{}`, stanser begge modusene
  med `ExpectedInitResult`. Tabellen for stdio i leksjonen klassifiserer dette svaret som
  eldre, så `Auto` går ikke tilbake der leksjonen sier at den kan.
- Over HTTP forblir en 401 eller 403 en transportfeil, så `Auto` nedgraderer
  ikke. `auth_challenge()` returnerer `WWW-Authenticate` verdien for begge,
  men `is_authorization_required()` gjelder `true` bare for 401.
- rmcp kontrollerer ikke `structuredContent` mot `outputSchema` på
  klienten. Valider den selv, slik `try_tool` gjør.

## IKKE VERIFISERT

- **Andre plattformer.** Vi kjørte bare testene på Windows med
  `x86_64-pc-windows-gnu` verktøykjeden. Bygg for Linux, macOS og MSVC ble ikke
  kjørt.
- **Formatering og linting.** `rustfmt` og `clippy` var ikke installert i
  valideringsverktøykjeden, så `cargo fmt --check` og `cargo clippy` ble ikke
  kjørt.
- **Ikke dekket.** Testene utøver ikke en `-32022` ny prøve,
  `-32020` eller `-32021` for testen, MRTR `input_required` runder eller
  Tasks-utvidelsen. Ingen fryst peer i denne leksjonen produserer slike svar.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->