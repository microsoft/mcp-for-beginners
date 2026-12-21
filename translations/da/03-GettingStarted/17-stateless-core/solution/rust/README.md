# Statsløs kerne i Rust

> Denne lektion følger [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lær discovery, metadata pr. kald, eksplicitte handles og cross-replica
autorisation med det officielle Rust-SDK (`rmcp`). Læs
[lektionen og advarslen om lokal identitet](../../README.md) før du kører HTTP
tilstand. Denne port har de samme værktøjer, wire-adfærd og tests som Python-,
TypeScript- og C# løsninger.

## Forudsætninger og opsætning

Brug Rust 1.100.1 (edition 2024, `rust-version = "1.100"`). Craten fastlåser
`rmcp = "=3.12.1"`; `Cargo.lock` er committet, så angiv altid `--locked`. I
denne mappe:

```powershell
cargo build --locked
```

Byg før du kører klienten: den starter den nærliggende `server` binærfil fra
samme `target` mappe. Python 3.13.17 med `mcp==2.3.0` er kun nødvendig for
de delte protokoltests i [Verificér](#verify).

## Kør

```powershell
cargo run --locked --quiet --bin client
```

Forventet output:

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

For HTTP skal denne server køre. Den udskriver
`{"url":"http://127.0.0.1:8017/mcp"}`; angiv `--port 0` for en dynamisk port.

```powershell
cargo run --locked --quiet --bin server -- --http
```

I en anden terminal:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

Forvent de samme linjer, bortset fra at `Created on A; continued on B` (rækkefølgen kan være
omvendt). Stop serveren med Ctrl+C.

## Verificér

Kør disse fra denne mappe efter `cargo build --locked`. På macOS eller Linux,
brug `target/debug/server`.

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

Forvent `4 passed` (enhedstests) og `2 passed` (`tests/wire.rs`) fra Cargo, fem
beståede protokoltests, én bestået transskripttest (ni wire-trin), og to
angivne værktøjer. Resultatet `tools/call` indeholder en `basket_id` og
`"replica": "stdio"`.

Peg Python-harnessene på den byggede binærfil, ikke `cargo run`. Hvert harness
venter 15 sekunder pr. svar, og en kold `cargo run` kompilering tæller med i
den ventetid.

## Hvad rmcp gør og ikke gør her

rmcp 3.12.1 leverer uden ekstra kode i dette eksempel:

- `server/discover` og kontrol pr. anmodning `_meta` tjek. En ikke-understøttet version
  returnerer `-32022`; manglende metadata returnerer `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`, cache-hint-felter og `Mcp-Method`/`Mcp-Name`
  header-validering (`-32020`).
- Klientens livscyklus, metadata pr. anmodning, MRTR-runder i
  `RunningService::call_tool`og standard-HTTP-headere.
- Loopback- `Host` og `Origin` tjek; kun `localhost` og `127.0.0.1` oprindelser
  med HTTP accepteres.

Dette eksempel implementerer:

- **Værktøjsrækkefølge.** `ToolRouter::list_all()` sorterer værktøjer efter navn
  (`handler/server/router/tool.rs`), så `list_tools` skrives manuelt for at holde
  `create_basket` før `add_document`. Den angiver `ttlMs: 0` og
  `cacheScope: "private"`.
- **Den bevidste `1900-01-01` probe.** Over STDIO tilsidesætter klienten
  `_meta` for én anmodning med `PeerRequestOptions::with_meta`. Over HTTP
  sender den en rå POST: SDK-transporten tilføjer `Mcp-Method` kun for
  2026-07-28 eller nyere (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **Identitet, replikaer og gatewayen.** Axum-middleware håndhæver
  undervisningstokens og accepterer kun loopback Origins. rmcp kopierer HTTP-anmodningen
  `Parts` ind i anmodningskonteksten, hvorfra handleren læser, hvem der kalder.
  De to replikaer og round-robin-gatewayen er axum, ikke rmcp.
- **Handles.** Lageret, 24-byte tilfældige handles, fem minutters udløb og
  grænsen på 100 kurve findes i `Store`, delt via en `Arc`.

Dette eksempel eksponerer ikke ressourcer, så det kontrollerer ikke, at `resources/read`
returnerer `-32602` for en manglende ressource. Det afprøver heller ikke MRTR-
`input_required` resultater, `subscriptions/listen`eller Tasks-udvidelsen. rmcp
har typer til dem alle, men denne lektion verificerer dem ikke.

### Bemærkninger om Windows GNU-værktøjskæden

Vi validerede med `x86_64-pc-windows-gnu`, fordi MSVC-værktøjskæden kræver
Visual Studio Build Tools. Med GNU-værktøjskæden:

- Afhængigheden `windows-link` kræver `dlltool`, hvilket kræver en assembler
  (`as.exe`) som Rust GNU-værktøjskæden ikke leverer. Værktøjskædens
  `dlltool` køres `as` fra sin egen mappe, ikke fra `PATH`, så kopiér MinGW-w64
  binutils `as.exe` (og DLL-filerne ved siden af) ind i
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`. En gentagelse
  der placerede `as.exe` kun på `PATH` mislykkedes med `CreateProcess`.
- MinGW `dlltool` fejler på stier, der er længere end 260 tegn. Hvis buildet
  rapporterer `Can't open def file`, skal du angive en kort `CARGO_TARGET_DIR`, f.eks.
  `C:\t`. Binærfilerne ligger så dér i stedet for `target\debug`.

Disse trin gælder kun for Windows GNU-værktøjskæden. Linux-, macOS- og MSVC-
builds blev ikke kørt for dette eksempel.

## Ændringer ved migrering

Dette er ændringerne fra en rmcp 2.x-server og -klient fra omkring 2025-11-25 til dette
eksempel fra 2026-07-28. rmcp 3.0.0 var den første version med understøttelse af 2026-07-28.

- **Klientstart.** I rmcp 2.x `client_config.serve(transport)` kører
  `initialize`, derefter `notifications/initialized`. Denne klient kalder
  `serve_with_lifecycle` med
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  Den sender `server/discover` og vælger den første foretrukne version, som
  serveren angiver.
- **Handshake.** En session fra 2025-11-25 forhandles én gang. 2026-07-28 har ingen
  handshake. Denne server angiver kun 2026-07-28, så rmcp afviser en ældre
  `initialize` med `-32022`.
- **Anmodningsmetadata.** I 2025-11-25 indeholder sessionen versionen og
  funktionerne. Nu indeholder hver anmodning `_meta` med protokolversionen,
  klientoplysninger og klientfunktioner. Serveren afviser en ikke-understøttet
  version (`-32022`) eller manglende felter (`-32602`).
- **HTTP.** 2025-11-25-servere bruger `Mcp-Session-Id`, en GET-strøm og
  `with_stateful_mode`. Denne server sender ingen sessionsheader. Den bruger
  `with_legacy_session_mode(false)` (omdøbt fra `with_stateful_mode`) og
  `with_stateless_protocol_metadata_required(true)`.
- **Servertilstand.** Handlerens tilstand varede tidligere en session. Over HTTP
  opretter rmcp nu en ny handler for hver anmodning, så kurvelageret ligger uden for
  den.
- **Værktøjsresultater.** `call_tool` plejede at returnere `CallToolResult`. Nu
  returnerer den MRTR-bevidste `CallToolResponse`; `.into()` konverterer en
  `CallToolResult`.
- **Versionspolitik.** Versionen var tidligere implicit. Nu
  `supported_protocol_versions()` og `get_info().with_protocol_version(...)`
  angiver 2026-07-28. Klienten bruger `Discover`, ikke `Auto`, så en ældre peer
  er en fejl, ikke en lydløs nedgradering.

Se, hvordan `Discover` og `Auto` vælger en protokol; se
[Rust-migrationskortet](../../../20-migrate-legacy-peer/cards/rust.md). Hvis du vil
sammenligne tilstandene selv, skal du køre `lifecycle` eksemplet mod en peer:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

Forvent `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`. Tilstandene
er `initialize`, `discover`, `auto`og `auto-pinned`. For en HTTP-
peer skal du angive `http <url>` i stedet for en kommando.

Kilder:

- [rmcp-v3.0.0-versionsnoter](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  og [RMCP 3.0-migrationsvejledningen](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [rmcp-v3.12.1-version](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  og dens [ændringslog](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- Specifikationens [ændringslog](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [livscyklus](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  og [Streamable HTTP-transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->