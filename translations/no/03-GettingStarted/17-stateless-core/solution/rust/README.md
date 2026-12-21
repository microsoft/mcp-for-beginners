# Tilstandsløs kjerne i Rust

> Denne leksjonen retter seg mot [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lær om oppdagelse, metadata per kall, eksplisitte håndtak og autorisasjon på tvers av
replikater med det offisielle Rust-SDK-et (`rmcp`). Les
[leksjonen og advarselen om identitet kun lokalt](../../README.md) før du kjører HTTP
modus. Denne porteringen har de samme verktøyene, wire-oppførselen og testene som Python,
TypeScript og C# løsningene.

## Forutsetninger og oppsett

Bruk Rust 1.100.1 (edition 2024, `rust-version = "1.100"`). Crate-en låser
`rmcp = "=3.12.1"`; `Cargo.lock` er innchecket, så oppgi alltid `--locked`. I
denne katalogen:

```powershell
cargo build --locked
```

Bygg før du kjører klienten: den starter søsken- `server` binærfilen fra
samme `target` mappe. Python 3.13.17 med `mcp==2.3.0` trengs bare for
de delte protokolltestene i [Verifisering](#verify).

## Kjør

```powershell
cargo run --locked --quiet --bin client
```

Forventet utdata:

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

For HTTP lar du denne serveren kjøre. Den skriver ut
`{"url":"http://127.0.0.1:8017/mcp"}`; oppgi `--port 0` for en flyktig port.

```powershell
cargo run --locked --quiet --bin server -- --http
```

I en annen terminal:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

Forvent de samme linjene, bortsett fra at `Created on A; continued on B` (rekkefølgen kan være
omvendt). Stopp serveren med Ctrl+C.

## Verifisering

Kjør disse fra denne mappen etter `cargo build --locked`. På macOS eller Linux
bruk `target/debug/server`.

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

Forvent `4 passed` (enhetstester) og `2 passed` (`tests/wire.rs`) fra Cargo, fem
beståtte protokolltester, én bestått transkripsjonstest (wire-trinn)og to
oppførte verktøy. Resultatet `tools/call` inneholder en `basket_id` og
`"replica": "stdio"`.

Pek Python-harnessene mot den bygde binærfilen, ikke `cargo run`. Hver harness
venter 15 sekunder per svar, og en kald `cargo run` kompilering regnes med i
den ventetiden.

## Hva rmcp gjør og ikke gjør her

rmcp 3.12.1 tilbyr følgende uten ekstra kode i dette eksempelet:

- `server/discover` og kontroller per forespørsel. En versjon som ikke støttes `_meta` returnerer
  ; manglende metadata returnerer `-32022`, cache-hint-felter og `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`validering av headere `Mcp-Method`/`Mcp-Name`
  Klientens livssyklus, metadata per forespørsel, MRTR-runder i (`-32020`).
- , og standard HTTP-headere.
  `RunningService::call_tool`Loopback-
- og `Host` kontroller; bare `Origin` og `localhost` opprinnelser `127.0.0.1` som bruker HTTP, godtas.
  Dette eksempelet implementerer:

Verktøyrekkefølge

- **sorterer verktøy etter navn.** `ToolRouter::list_all()` , så
  (`handler/server/router/tool.rs`)skrives for hånd for å beholde `list_tools` før
  `create_basket` . Den angir `add_document`og `ttlMs: 0` Den tilsiktede
  `cacheScope: "private"`.
- **probe `1900-01-01` Over STDIO overstyrer klienten.** for én forespørsel med
  `_meta` . Over HTTP `PeerRequestOptions::with_meta`sender den en rå POST: SDK-transporten legger bare til
  for `Mcp-Method` 2026-07-28 eller nyere
  Identitet, replikaer og gatewayen (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **axum-mellomvaren håndhever.** undervisningstokenene og godtar bare loopback-opprinnelser. rmcp kopierer HTTP-forespørselen
  inn i forespørselskonteksten, og det er slik behandleren leser hvem som kaller.
  `Parts` De to replikaene og round-robin-gatewayen er axum, ikke rmcp.
  Håndtak
- **Lageret, de tilfeldige håndtakene på 24 byte, utløp etter fem minutter og.** grensen på 100 kurver ligger i
  , delt gjennom en `Store`Dette eksempelet eksponerer ikke ressurser, så det kontrollerer ikke at `Arc`.

returnerer `resources/read`
for en manglende ressurs. Det tester heller ikke MRTR- `-32602` resultater,
`input_required` , eller Tasks-utvidelsen. rmcp `subscriptions/listen`har typer for alle disse, men denne leksjonen verifiserer dem ikke.
Merknader om Windows GNU-verktøykjeden

### Vi validerte med

, fordi MSVC-verktøykjeden krever `x86_64-pc-windows-gnu`Visual Studio Build Tools. Med GNU-verktøykjeden:
Avhengigheten

- trenger `windows-link` , som krever en assembler `dlltool`som Rust GNU-verktøykjeden ikke leverer. Verktøykjedens
  (`as.exe`) kjører
  `dlltool` fra sin egen mappe, ikke fra `as` , så kopier MinGW-w64 `PATH`binutils
  og DLL-filene ved siden av den `as.exe` (til) . En ny kjøring
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`som la
  bare på `as.exe` mislyktes med `PATH` MinGW `CreateProcess`.
- mislykkes for baner som er lengre enn 260 tegn. Hvis bygget `dlltool` rapporterer
  , angir du en kort `Can't open def file`, for eksempel `CARGO_TARGET_DIR`. Binærfilene havner da der i stedet for i
  `C:\t`Disse trinnene gjelder bare Windows GNU-verktøykjeden. Bygg for Linux, macOS og MSVC `target\debug`.

ble ikke kjørt for dette eksempelet.
Forskjeller ved migrering

## Dette er endringene fra en rmcp 2.x-server og -klient fra 2025-11-25-tiden til dette

eksempelet fra 2026-07-28. rmcp 3.0.0 var den første utgaven med støtte for 2026-07-28.
Oppstart av klienten

- **I rmcp 2.x.** kjører `client_config.serve(transport)` , deretter
  `initialize`. Denne klienten kaller `notifications/initialized`med
  `serve_with_lifecycle` Den sender
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  og velger den første foretrukne versjonen som `server/discover` serveren oppgir.
  Håndtrykk
- **En økt for 2025-11-25 forhandles én gang. 2026-07-28 har ikke noe.** håndtrykk. Denne serveren oppgir bare 2026-07-28, så rmcp avviser en eldre
  med
  `initialize` Forespørselsmetadata `-32022`.
- **I 2025-11-25 inneholder økten versjonen og.** funksjonene. Nå inneholder hver forespørsel
  med protokollversjonen, `_meta` klientinformasjon og klientfunksjoner. Serveren avviser en versjon den ikke støtter
  eller manglende felt
  HTTP (`-32022`) 2025-11-25-servere bruker (`-32602`).
- **, en GET-strøm og.** . Denne serveren sender ingen økthode. Den bruker `Mcp-Session-Id`omdøpt fra
  `with_stateful_mode`og
  `with_legacy_session_mode(false)` (Servertilstand `with_stateful_mode`) Behandlertilstanden var tidligere knyttet til en økt. Over HTTP
  `with_stateless_protocol_metadata_required(true)`.
- **oppretter rmcp nå en ny behandler for hver forespørsel, så kurvelageret ligger utenfor.** den.
  Verktøyresultater
  pleide å returnere
- **. Nå.** `call_tool` returnerer det MRTR-bevisste `CallToolResult`konverterer en
  Versjonspolicy `CallToolResponse`; `.into()` Versjonen var tidligere implisitt. Nå
  `CallToolResult`.
- **og.** oppgir 2026-07-28. Klienten bruker
  `supported_protocol_versions()` , ikke `get_info().with_protocol_version(...)`
  , så en eldre motpart `Discover`er en feil, ikke en stille nedgradering. `Auto`Se
  for å finne ut hvordan

og `Discover` velger en protokoll, i `Auto` Rust-migreringskortet
[. Hvis du vil](../../../20-migrate-legacy-peer/cards/rust.md)sammenligne modusene selv, kjører du
eksempelet mot en motpart: `lifecycle` Forvent

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

. De `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`modi som støttes er
, og `initialize`, `discover`, `auto`. For en HTTP- `auto-pinned`motpart oppgir du
i stedet for en kommando. `http <url>` Kilder:

rmcp-v3.0.0-utgivelsesmerknader

- [og](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  RMCP 3.0-migreringsveiledningen [rmcp-v3.12.1-utgivelsen](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [og dens](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  endringslogg [Spesifikasjonens](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- endringslogg [livssyklus](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [og](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  Streamable HTTP-transporten [.](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->