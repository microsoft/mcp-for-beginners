# Oud-peer-oefening in Rust

> Deze les richt zich op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dit Cargo-project voert de oud-peer-/modern-peer-oefening van de les uit met de
officiële Rust-SDK, `rmcp` 3.12.1. De tests starten de bevroren Python-peers in
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python), maken verbinding met elke rmcp-lifecyclemodus en leggen
elk JSON-RPC-bericht vast. Ze bewijzen welke revisie is uitgevoerd, laten de test mislukken bij een stille
downgrade en melden een niet-ondersteunde functie anders dan een mislukte functie.
Lees eerst de [les](../../README.md) en de
[Rust-migratiekaart](../../cards/rust.md) eerst.

## Vereisten

- Rust 1.100.1 (editie 2024, `rust-version = "1.100"`). De crate legt
  `rmcp = "=3.12.1"`, en `Cargo.lock` is vastgelegd, dus geef altijd door
  `--locked`.
- Python 3.13 op `PATH` als `python`. De peers gebruiken alleen de standaardbibliotheek,
  dus je hoeft niets te installeren. Stel de omgevingsvariabele in op het pad als je een andere interpreter wilt gebruiken: `PYTHON`
  de omgevingsvariabele op het pad ervan.

De HTTP-tests gebruiken rmcp's reqwest-transport zonder TLS, dus voor de build is geen
C-compiler nodig. Volg op de Windows GNU-toolchain de
[aantekeningen over de Windows GNU-toolchain](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
uit les 17.

## De tests uitvoeren

Vanuit deze map:

```powershell
cargo test --locked
```

Verwacht vier resultaatregels, één voor elk testbinary:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` duurt ongeveer 13 seconden, omdat `Auto` 10 seconden wacht
op een stille peer voordat het terugvalt. Elke start wordt onder een tijdslimiet uitgevoerd,
zodat een defecte peer een test laat mislukken in plaats van deze te laten hangen.

## Wat zit er in het project

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) bevat de helpers. Ze spiegelen
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` wikkelt elk rmcp-clienttransport in en schrijft elk bericht naar een
    `Trace`, in dezelfde `{"dir", "message"}` vorm als de Python-traces.
  - `connect` roept `serve_with_lifecycle` aan binnen `tokio::time::timeout`.
  - `refuse_downgrade` mislukt tenzij rmcp 2026-07-28 heeft geselecteerd.
  - `prove_revision` en `require_modern` bepalen alleen aan de hand van de trace welke
    revisie is uitgevoerd.
  - `try_tool` en `try_resources` retourneren `ok`, `unsupported`, of `failed`.
  - `check_output` controleert `structuredContent` aan de hand van de tool
    `outputSchema`. Het omvat `type`, `properties`, `required`, en `items`,
    wat genoeg is voor de tool in deze les. Gebruik in productie een volledige JSON Schema-validator.
    in productie.
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) behandelt hoe `Discover` en `Auto`
  een revisie selecteren.
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) behandelt Streamable HTTP-antwoorden.
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) behandelt niet-ondersteunde en mislukte
  uitkomsten en het uitvoerschema.

De peers zijn:

| Peer | Gedrag |
| --- | --- |
| `auth_error_peer.py` met `WEATHER_TOKEN=let-me-in` | Strikte server voor 2026-07-28. Deze weigert `initialize` met `-32022`. Zonder het token `get_forecast` retourneert `-32010`. |
| `legacy_peer.py --discover-error <reply>` | Bevroren server van 2025-11-25 met alleen de `tools` mogelijkheid. `<reply>` bepaalt hoe deze antwoordt `server/discover`. |
| `broken_peer.py --mode silent` | Leest verzoeken en antwoordt nooit. |
| `http_peer.py --discover-status <status>` | Bevroren Streamable HTTP-server van 2025-11-25 die antwoordt `server/discover` met `<status>`. |

## Wat elke test bewijst

| Test | Wat de test bewijst | Spec-regel |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` selecteert 2026-07-28. Op de wire staat `server/discover`, `tools/list`, `tools/call`, zonder `initialize`. `get_forecast` retourneert `structuredContent` die overeenkomt met zijn `outputSchema`, en `require_modern` accepteert de trace. | Een client voor beide tijdperken "**SHOULD** testen met `server/discover` voordat een ander verzoek wordt verzonden" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | Tegen `-32601`, `-32602`, en `-32000`, `Discover` retourneert de fout van de peer nadat alleen `server/discover`. `Auto` verstuurt `initialize` voor 2025-11-25 en selecteert 2025-11-25, en `refuse_downgrade` vangt dit op. Een `{}` resultaat stopt beide modi met `ExpectedInitResult`. Tegen de moderne peer `Auto` selecteert ook 2026-07-28. | "De fallback **MAG NIET** afhankelijk zijn van één specifieke foutcode" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). Een client die alleen moderne versies ondersteunt, faalt bij een legacyserver: "Op stdio moeten clients **SHOULD** eerst `server/discover` verzenden om voorspelbaar te mislukken; de client geeft vervolgens een bruikbare fout aan de gebruiker weer" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | Zonder `legacy_version`valt de fallback `initialize` terug op 2026-07-28, de `ClientConfig` versie. De legacy-peer antwoordt nog steeds met 2025-11-25. | SDK-gedrag. Zie [de kaart](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | De tracebewaker weigert een trace van 2025-11-25, ook al werkte de toolaanroep. Een mislukte `Discover` laat een onbewezen trace achter, die de bewaker ook afwijst. | Dezelfde versioningregel: geef een bruikbare fout weer, voer niets stilzwijgend uit. |
| `silent_peers_are_bounded` | `Auto` valt terug na 10 seconden stilte. `Discover` keert nooit vanzelf terug, dus de limiet van de aanroeper (hier 3 seconden) stopt deze. Nadat `Auto` terugvalt, wacht het op `initialize` zonder eigen limiet, dus een niet-reagerende peer wordt alleen gestopt door de limiet van de aanroeper (hier 13 seconden). | Een peer die "niet binnen een redelijke time-out reageert" is legacy ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | Een 401- of 403-antwoord op `server/discover` stopt beide modi, met de `WWW-Authenticate` challenge van `auth_challenge()`. Geen van beide verstuurt `initialize`. | 401 en 403 komen van [autorisatie](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), niet van versioning, dus ze zijn geen bewijs van een tijdperk (het lesbeleid). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp zet een lege 400 om in `-32600`. `Discover` retourneert deze; `Auto` valt terug op 2025-11-25. | Een client voor beide tijdperken "**MAG** detecteren welk tijdperk de server implementeert door eerst een modern verzoek te proberen. Op `400 Bad Request`moet de client **SHOULD** de responsbody inspecteren voordat deze terugvalt" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | De legacy-peer heeft geen `resources` mogelijkheid en geen `get_alerts` tool. Beide zijn `unsupported`, en op de wire staat geen `resources/list` en slechts één `tools/call`, voor `get_forecast`. | Beide partijen **MOETEN** "Alleen mogelijkheden gebruiken waarover succesvol is onderhandeld" ([lifecycle van 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | Zonder het token `get_forecast` retourneert `-32010`. De uitkomst is `failed`, de client blijft op 2026-07-28 en er wordt niets verzonden `initialize`, in beide modi. | Alleen de probe bepaalt het tijdperk. Een mislukte aanroep is geen reden om dit te onderzoeken (het lesbeleid). |
| `a_guarded_discover_fails_both_modes` | Wanneer de peer weigert `server/discover` met `-32010`, `Discover` retourneert `-32010`. `Auto` behandelt dit als legacy, verstuurt `initialize`en retourneert `LegacyFallbackFailed` met `-32010` en de strikte peer `-32022`. | Alles behalve een herkende moderne fout "identificeert een legacyserver" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). Het lesbeleid valt niet terug bij een machtigingsfout; gebruik in Rust `Discover` daarvoor. |
| `output_that_breaks_the_schema_is_a_failure` | Met `--bad-output`retourneert rmcp `call_tool` de onjuiste `structuredContent` als een succes. `try_tool` rapporteert `failed`, in beide tijdperken. | "Servers **MOETEN** gestructureerde resultaten leveren die aan dit schema voldoen. Clients **BEHOREN** gestructureerde resultaten aan dit schema te toetsen" ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

De twee unittests in `src/lib.rs` controleren `check_output` en of
`prove_revision` een verzoek zonder de versie 2026-07-28 markeert. `_meta` versie.

## Wat rmcp wel en niet doet

We hebben dit gedrag waargenomen in rmcp 3.12.1. De bronregels staan in de
[Rust-migratiekaart](../../cards/rust.md).

- `Discover` valt nooit terug. Het retourneert de fout van de peer en heeft geen
  eigen time-out.
- `Auto` valt bij elke JSON-RPC-fout terug op de probe, behalve bij de moderne
  fouten `-32022`, `-32021`, en `-32020`. De tests tonen dit aan voor `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP), en `-32010`. Het valt ook terug na
  10 seconden stilte. Deze time-out is niet configureerbaar.
- Nadat `Auto` terugvalt, heeft het `initialize` verzoek geen time-out. Wikkel
  het opstarten in `tokio::time::timeout` in beide modi.
- Een succes dat geen `DiscoverResult`is, zoals `{}`, stopt beide modi
  met `ExpectedInitResult`. De stdio-tabel van de les classificeert dat antwoord als
  legacy, dus `Auto` valt niet terug waar dat volgens de les wel mag.
- Bij HTTP blijft een 401- of 403-antwoord een transportfout, dus `Auto` gaat niet
  terug naar een oudere versie. `auth_challenge()` retourneert de `WWW-Authenticate` waarde voor beide,
  maar `is_authorization_required()` is `true` alleen voor 401.
- rmcp controleert `structuredContent` niet aan de hand van `outputSchema` aan de
  clientzijde. Valideer deze zelf, zoals `try_tool` doet.

## NIET GEVERIFIEERD

- **Andere platforms.** We hebben de tests alleen op Windows uitgevoerd met de
  `x86_64-pc-windows-gnu` toolchain. Builds voor Linux, macOS en MSVC zijn niet
  uitgevoerd.
- **Opmaak en lintcontroles.** `rustfmt` en `clippy` waren niet geïnstalleerd in de
  validatietoolchain, dus `cargo fmt --check` en `cargo clippy` werden niet
  uitgevoerd.
- **Niet behandeld.** De tests voeren geen `-32022` retry
  `-32020` of `-32021` uit op de probe, MRTR `input_required` ronden of de
  Tasks-extensie uit. Geen enkele bevroren peer in deze les produceert die antwoorden.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->