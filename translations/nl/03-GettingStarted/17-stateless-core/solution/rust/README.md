# Staatloze kern in Rust

> Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Leer discovery, metadata per aanroep, expliciete handles en replica-overstijgende
autorisatie met de officiële Rust-SDK (`rmcp`). Lees de
[les en de waarschuwing over identiteiten die alleen lokaal geldig zijn](../../README.md) voordat je de HTTP
modus uitvoert. Deze port heeft dezelfde tools, hetzelfde wire-gedrag en dezelfde tests als de Python-,
TypeScript- en C# oplossingen.

## Vereisten en installatie

Gebruik Rust 1.100.1 (editie 2024, `rust-version = "1.100"`). De crate legt
`rmcp = "=3.12.1"`; `Cargo.lock` vastgelegd, dus geef altijd `--locked`door. In
deze map:

```powershell
cargo build --locked
```

Bouw voordat je de client uitvoert: deze start het sibling- `server` binaire bestand van
dezelfde `target` map. Python 3.13.17 met `mcp==2.3.0` is alleen nodig voor
de gedeelde protocoltests in [Verifiëren](#verify).

## Uitvoeren

```powershell
cargo run --locked --quiet --bin client
```

Verwachte uitvoer:

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

Laat deze server voor HTTP actief. Hij toont
`{"url":"http://127.0.0.1:8017/mcp"}`; geef `--port 0` op voor een tijdelijke poort.

```powershell
cargo run --locked --quiet --bin server -- --http
```

In een andere terminal:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

Verwacht dezelfde regels, behalve dat `Created on A; continued on B` (de volgorde kan worden
omgekeerd). Stop de server met Ctrl+C.

## Verifiëren

Voer deze opdrachten vanuit deze map uit nadat `cargo build --locked`. Gebruik op macOS of Linux
het commando `target/debug/server`.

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

Verwacht `4 passed` (unittests) en `2 passed` (`tests/wire.rs`) van Cargo, vijf
geslaagde protocoltests, één geslaagde transcriptietest (wire-stappen)en twee
vermelde tools. Het `tools/call` resultaat bevat een `basket_id` en
`"replica": "stdio"`.

Richt de Python-harnassen op het gebouwde binaire bestand, niet op `cargo run`. Elk harnas
wacht 15 seconden per antwoord, en een koude `cargo run` compilatie telt mee voor
die wachttijd.

## Wat rmcp hier wel en niet doet

rmcp 3.12.1 biedt, zonder extra code in dit voorbeeld:

- `server/discover` en per aanvraag `_meta` controles. Een niet-ondersteunde versie
  levert `-32022`op; ontbrekende metadata levert `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`, cachehintvelden en `Mcp-Method`/`Mcp-Name`
  headervalidatie (`-32020`).
- De clientlevenscyclus, metadata per aanvraag, MRTR-rondes in
  `RunningService::call_tool`en de standaard-HTTP-headers.
- Loopback `Host` en `Origin` controles; alleen `localhost` en `127.0.0.1` oorsprongen
  die HTTP gebruiken, worden geaccepteerd.

Dit voorbeeld implementeert:

- **Toolvolgorde.** `ToolRouter::list_all()` sorteert tools op naam
  (`handler/server/router/tool.rs`), dus `list_tools` is met de hand geschreven om
  `create_basket` vóór `add_document`te houden. Het stelt `ttlMs: 0` en
  `cacheScope: "private"`.
- **De bewuste `1900-01-01` probe.** Bij STDIO overschrijft de client
  `_meta` voor één aanvraag met `PeerRequestOptions::with_meta`. Bij HTTP
  stuurt hij een ruwe POST: het SDK-transport voegt `Mcp-Method` alleen toe voor
  2026-07-28 of nieuwer (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **Identiteit, replica's en de gateway.** De axum-middleware dwingt de
  didactische tokens af en accepteert alleen loopback-origins. rmcp kopieert het HTTP-verzoek
  `Parts` naar de verzoekcontext; zo leest de handler de aanroeper uit.
  De twee replica's en de round-robin-gateway zijn axum, niet rmcp.
- **Handles.** De store, willekeurige handles van 24 bytes, een vervaltijd van vijf minuten en de
  limiet van 100 mandjes bevinden zich in `Store`, gedeeld via een `Arc`.

Dit voorbeeld stelt geen resources beschikbaar, dus het controleert niet of `resources/read`
oplevert `-32602` voor een ontbrekende resource. Het oefent ook geen MRTR-
`input_required` resultaten, `subscriptions/listen`of de Tasks-extensie uit. rmcp
heeft types voor al deze zaken, maar deze les verifieert ze niet.

### Opmerkingen over de Windows GNU-toolchain

We hebben dit gevalideerd met `x86_64-pc-windows-gnu`, omdat de MSVC-toolchain
Visual Studio Build Tools vereist. Met de GNU-toolchain:

- De `windows-link` dependency vereist `dlltool`, waarvoor een assembler nodig is
  (`as.exe`) die niet bij de Rust GNU-toolchain wordt geleverd. De
  `dlltool` van de toolchain wordt uitgevoerd `as` vanuit de eigen map, niet vanuit `PATH`, dus kopieer MinGW-w64-
  binutils `as.exe` (en de DLL's ernaast) naar
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`. Een nieuwe poging
  waarbij `as.exe` alleen op `PATH` stond, mislukte met `CreateProcess`.
- MinGW `dlltool` mislukt bij paden die langer zijn dan 260 tekens. Als de build
  meldt `Can't open def file`, stel dan een korte `CARGO_TARGET_DIR`in, zoals
  `C:\t`. De binaire bestanden staan dan daar in plaats van in `target\debug`.

Deze stappen gelden alleen voor de Windows GNU-toolchain. Builds voor Linux, macOS en MSVC
zijn niet uitgevoerd voor dit voorbeeld.

## Migratieverschillen

Dit zijn de wijzigingen van een rmcp 2.x-server en -client uit de periode rond 2025-11-25 naar dit
voorbeeld voor 2026-07-28. rmcp 3.0.0 was de eerste release met ondersteuning voor 2026-07-28.

- **Clientstart.** In rmcp 2.x `client_config.serve(transport)` wordt
  `initialize`uitgevoerd, gevolgd door `notifications/initialized`. Deze client roept
  `serve_with_lifecycle` aan met
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  Hij verstuurt `server/discover` en kiest de eerste voorkeursversie die de
  server vermeldt.
- **Handshake.** Een sessie van 2025-11-25 wordt één keer onderhandeld. 2026-07-28 heeft geen
  handshake. Deze server vermeldt alleen 2026-07-28, dus rmcp wijst een legacy-
  `initialize` af met `-32022`.
- **Metadata van aanvragen.** In 2025-11-25 bevat de sessie de versie en
  mogelijkheden. Nu bevat elke aanvraag `_meta` met de protocolversie,
  clientinformatie en clientmogelijkheden. De server wijst een niet-ondersteunde
  versie (`-32022`) of ontbrekende velden af (`-32602`).
- **HTTP.** Servers voor 2025-11-25 gebruiken `Mcp-Session-Id`, een GET-stream en
  `with_stateful_mode`. Deze server verstuurt geen sessieheader. Hij gebruikt
  `with_legacy_session_mode(false)` (hernoemd van `with_stateful_mode`) en
  `with_stateless_protocol_metadata_required(true)`.
- **Serverstatus.** De status van de handler bleef vroeger bestaan gedurende een sessie. Bij HTTP
  maakt rmcp nu voor elke aanvraag een nieuwe handler, dus de mandjesstore bevindt zich buiten
  de handler.
- **Toolresultaten.** `call_tool` retourneerden vroeger `CallToolResult`. Nu
  retourneert het MRTR-bewuste `CallToolResponse`; `.into()` zet een
  `CallToolResult`.
- **Versiebeleid.** De versie was vroeger impliciet. Nu
  `supported_protocol_versions()` en `get_info().with_protocol_version(...)`
  geven 2026-07-28 aan. De client gebruikt `Discover`, niet `Auto`, dus een legacy-peer
  is een fout, geen stille downgrade.

Zie voor hoe `Discover` en `Auto` een protocol kiezen de
[Rust-migratiekaart](../../../20-migrate-legacy-peer/cards/rust.md). Om
de modi zelf te vergelijken, voer je het `lifecycle` voorbeeld uit tegen een peer:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

Verwacht `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`. De
modi zijn `initialize`, `discover`, `auto`, en `auto-pinned`. Geef voor een HTTP-
peer `http <url>` op in plaats van een opdracht.

Bronnen:

- [rmcp-v3.0.0-releaseopmerkingen](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  en de [RMCP 3.0-migratiehandleiding](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [rmcp-v3.12.1-release](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  en het [changelog](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- De specificatie [changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [levenscyclus](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  en [Streamable HTTP-transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->