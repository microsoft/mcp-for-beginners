# Tillståndslös kärna i Rust

> Den här lektionen riktar sig mot [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lär dig upptäckt, metadata per anrop, explicita handtag och auktorisering mellan repliker
med det officiella Rust-SDK:t (`rmcp`). Läs
[lektionen och varningen om identiteter som endast gäller lokalt](../../README.md) innan du kör HTTP
läge. Den här portningen har samma verktyg, wire-beteende och tester som Python-,
TypeScript- och C-# lösningarna.

## Förkunskaper och konfiguration

Använd Rust 1.100.1 (utgåva 2024, `rust-version = "1.100"`). Craten låser
`rmcp = "=3.12.1"`; `Cargo.lock` är incheckad, så skicka alltid med `--locked`. I
den här katalogen:

```powershell
cargo build --locked
```

Bygg innan du kör klienten: den startar den intilliggande `server` binären från
samma `target` mapp. Python 3.13.17 med `mcp==2.3.0` behövs endast för
de delade protokolltesten i [Verifiera](#verify).

## Kör

```powershell
cargo run --locked --quiet --bin client
```

Förväntad utdata:

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

För HTTP, låt servern fortsätta köra. Den skriver ut
`{"url":"http://127.0.0.1:8017/mcp"}`; skicka med `--port 0` för en tillfällig port.

```powershell
cargo run --locked --quiet --bin server -- --http
```

I en annan terminal:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

Förvänta dig samma rader, förutom att `Created on A; continued on B` (ordningen kan vara
omvänd). Stoppa servern med Ctrl+C.

## Verifiera

Kör dessa från den här mappen efter `cargo build --locked`. På macOS eller Linux,
använd `target/debug/server`.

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

Förvänta dig `4 passed` (enhetstester) och `2 passed` (`tests/wire.rs`) från Cargo, fem
godkända protokolltester, ett godkänt transkripttest (nio wire-steg), och två
listade verktyg. Resultatet `tools/call` innehåller en `basket_id` och
`"replica": "stdio"`.

Rikta Python-harnessen mot den byggda binären, inte `cargo run`. Varje harnes
väntar 15 sekunder per svar, och en långsam `cargo run` kompilering räknas in i
den väntetiden.

## Vad rmcp gör och inte gör här

rmcp 3.12.1 tillhandahåller, utan extra kod i det här exemplet:

- `server/discover` och kontroller per begäran `_meta` kontroller. En version som inte stöds
  returnerar `-32022`; metadata som saknas returnerar `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`, cachehintfält och `Mcp-Method`/`Mcp-Name`
  validering av headers (`-32020`).
- Klientens livscykel, metadata per begäran, MRTR-omgångar i
  `RunningService::call_tool`och HTTP-standardheaders.
- Loopback `Host` och `Origin` kontroller; endast `localhost` och `127.0.0.1` ursprung
  som använder HTTP godtas.

Det här exemplet implementerar:

- **Verktygsordning.** `ToolRouter::list_all()` sorterar verktyg efter namn
  (`handler/server/router/tool.rs`), så `list_tools` skrivs för hand för att behålla
  `create_basket` före `add_document`. Den anger `ttlMs: 0` och
  `cacheScope: "private"`.
- **Den avsiktliga `1900-01-01` sonderingen.** Över STDIO åsidosätter klienten
  `_meta` för en begäran med `PeerRequestOptions::with_meta`. Över HTTP
  skickar den en rå POST: SDK-transporten lägger bara till `Mcp-Method` endast för
  2026-07-28 eller senare (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **Identitet, repliker och gatewayen.** Axum-middlewaret tillämpar
  undervisningstokenen och godtar endast loopback-Origins. rmcp kopierar HTTP-begäran
  `Parts` till begärandekontexten, vilket är så hanteraren läser anroparen.
  De två replikerna och round-robin-gatewayen är axum, inte rmcp.
- **Handtag.** Lagringen, slumpmässiga handtag på 24 byte, utgångstid efter fem minuter och
  gränsen på 100 korgar finns i `Store`, som delas via en `Arc`.

Det här exemplet exponerar inte resurser, så det kontrollerar inte att `resources/read`
returnerar `-32602` för en resurs som saknas. Det testar inte heller MRTR-
`input_required` resultat, `subscriptions/listen`eller Tasks-tillägget. rmcp
har typer för alla dessa, men den här lektionen verifierar dem inte.

### Anteckningar om Windows GNU-verktygskedjan

Vi validerade med `x86_64-pc-windows-gnu`, eftersom MSVC-verktygskedjan kräver
Visual Studio Build Tools. Med GNU-verktygskedjan:

- Beroendet `windows-link` behöver `dlltool`, vilket behöver en assembler
  (`as.exe`) som Rusts GNU-verktygskedja inte levererar. Verktygskedjans
  `dlltool` körs `as` från sin egen mapp, inte från `PATH`, så kopiera MinGW-w64
  binutils `as.exe` (och DLL-filerna intill den) till
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`. En omkörning
  som placerade `as.exe` enbart på `PATH` misslyckades med `CreateProcess`.
- MinGW `dlltool` misslyckas med sökvägar som är längre än 260 tecken. Om bygget
  rapporterar `Can't open def file`, ange en kort `CARGO_TARGET_DIR`, till exempel
  `C:\t`. Binärfilerna finns då där i stället för i `target\debug`.

Dessa steg gäller endast Windows GNU-verktygskedjan. Linux-, macOS- och MSVC-
byggen kördes inte för det här exemplet.

## Migreringsskillnader

Det här är ändringarna från en rmcp 2.x-server och -klient från runt 2025-11-25 till det här
exemplet från 2026-07-28. rmcp 3.0.0 var den första versionen med stöd för 2026-07-28.

- **Klientstart.** I rmcp 2.x, `client_config.serve(transport)` körs
  `initialize`, sedan `notifications/initialized`. Den här klienten anropar
  `serve_with_lifecycle` med
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  Den skickar `server/discover` och väljer den första föredragna versionen som
  servern anger.
- **Handskakning.** En 2025-11-25-session förhandlas en gång. 2026-07-28 har ingen
  handskakning. Den här servern anger endast 2026-07-28, så rmcp avvisar en äldre
  `initialize` med `-32022`.
- **Begärandemetadata.** I 2025-11-25 innehåller sessionen versionen och
  funktionerna. Nu innehåller varje begäran `_meta` med protokollversionen,
  klientinformation och klientfunktioner. Servern avvisar en version som inte stöds
  version (`-32022`) eller saknade fält (`-32602`).
- **HTTP.** 2025-11-25-servrar använder `Mcp-Session-Id`, en GET-ström och
  `with_stateful_mode`. Den här servern skickar ingen sessionsheader. Den använder
  `with_legacy_session_mode(false)` (, omdöpt från `with_stateful_mode`) och
  `with_stateless_protocol_metadata_required(true)`.
- **Serverstatus.** Hanterartillstånd brukade bestå under en session. Över HTTP
  skapar rmcp nu en ny hanterare per begäran, så korglagringen finns utanför
  den.
- **Verktygsresultat.** `call_tool` brukade returnera `CallToolResult`. Nu
  returnerar det MRTR-medvetna `CallToolResponse`; `.into()` konverterar en
  `CallToolResult`.
- **Versionspolicy.** Versionen var tidigare implicit. Nu
  `supported_protocol_versions()` och `get_info().with_protocol_version(...)`
  anger 2026-07-28. Klienten använder `Discover`, inte `Auto`, så en äldre motpart
  är ett fel, inte en tyst nedgradering.

Om hur `Discover` och `Auto` väljer ett protokoll, se
[Rust-migreringskortet](../../../20-migrate-legacy-peer/cards/rust.md). För att
själv jämföra lägena, kör `lifecycle` exemplet mot en motpart:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

Förvänta dig `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`. De
lägena är `initialize`, `discover`, `auto`, och `auto-pinned`. För en HTTP-
motpart, skicka med `http <url>` i stället för ett kommando.

Källor:

- [versionsanteckningar för rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  och [RMCP 3.0-migreringsguiden](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [rmcp-v3.12.1-versionen](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  och dess [ändringslogg](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- Specifikationens [ändringslogg](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [livscykel](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  och [Streamable HTTP-transporten](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->