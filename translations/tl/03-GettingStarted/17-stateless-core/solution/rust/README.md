# Walang-estadong core sa Rust

> Nakatuon ang araling ito sa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Alamin ang discovery, metadata sa bawat tawag, mga tahasang handle, at cross-replica
authorization gamit ang opisyal na Rust SDK (`rmcp`). Basahin ang
[aralin at babala tungkol sa lokal na identity lamang](../../README.md) bago patakbuhin ang HTTP
mode. Pareho ang mga tool, wire behavior, at test ng port na ito sa mga bersiyong Python,
TypeScript, at C# na solusyon.

## Mga kinakailangan at pag-setup

Gamitin ang Rust 1.100.1 (edition 2024, `rust-version = "1.100"`). Naka-pin ang crate sa
`rmcp = "=3.12.1"`; `Cargo.lock` ay naka-commit, kaya palaging ipasa ang `--locked`. Sa
direktoryong ito:

```powershell
cargo build --locked
```

I-build ito bago patakbuhin ang client: sinisimulan nito ang katabing `server` binary mula sa
parehong `target` folder. Kailangan lamang ang Python 3.13.17 na may `mcp==2.3.0` para sa
pinagsasaluhang protocol test sa [I-verify](#verify).

## Patakbuhin ang

```powershell
cargo run --locked --quiet --bin client
```

Inaasahang output:

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

; ipasa ang
`{"url":"http://127.0.0.1:8017/mcp"}`para sa pansamantalang port. `--port 0` Sa isa pang terminal:

```powershell
cargo run --locked --quiet --bin server -- --http
```

Asahan ang kaparehong mga linya, maliban na maaaring

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

mabaligtad ang pagkakasunod-sunod `Created on A; continued on B` (ang pagkakasunod-sunod ay maaaring
mabaligtad). Ihinto ang server gamit ang Ctrl+C.

## I-verify

Patakbuhin ang mga ito mula sa folder na ito pagkatapos ng `cargo build --locked`. Sa macOS o Linux,
gamitin ang `target/debug/server`.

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

Asahan ang `4 passed` (unit) at `2 passed` (`tests/wire.rs`) mula sa Cargo, limang
protocol test na pumasa, isang transcript test na pumasa (hakbang sa wire), at dalawang
nakalistang tool. Naglalaman ang `tools/call` resulta ng `basket_id` at
`"replica": "stdio"`.

Ituro ang mga Python harness sa na-build na binary, hindi sa `cargo run`. Bawat harness ay
naghihintay nang 15 segundo sa bawat tugon, at kabilang sa `cargo run` panahong iyon ang cold compile
.

## Ano ang ginagawa at hindi ginagawa rito ng rmcp

Ibinibigay ng rmcp 3.12.1 ang sumusunod, nang walang karagdagang code sa halimbawang ito:

- `server/discover` at mga pagsusuri sa bawat request. `_meta` Nagbabalik ng
  ang hindi sinusuportahang bersiyon; ang nawawalang metadata ay nagbabalik ng `-32022`, mga field na cache-hint, at `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`pagpapatunay ng header `Mcp-Method`/`Mcp-Name`
  Siklo ng client, metadata sa bawat request, mga MRTR round sa (`-32020`).
- , at ang karaniwang mga HTTP header.
  `RunningService::call_tool`Loopback
- at mga pagsusuri; tinatanggap lamang ang `Host` at mga `Origin` origin na gumagamit ng HTTP. `localhost` Ipinapatupad ng halimbawang ito ang: `127.0.0.1` Pagkakasunod-sunod ng mga tool
  isinasaayos ang mga tool ayon sa pangalan

, kaya

- **isinusulat nang mano-mano upang mapanatili ang.** `ToolRouter::list_all()` bago ang
  (`handler/server/router/tool.rs`). Itinatakda nito ang `list_tools` at
  `create_basket` Ang sadyang `add_document`probe `ttlMs: 0` Sa STDIO, pinapalitan ng client ang
  `cacheScope: "private"`.
- **para sa isang request ng `1900-01-01` . Sa HTTP,.** nagpapadala ito ng raw POST: idinadagdag ng SDK transport ang
  `_meta` lamang para sa `PeerRequestOptions::with_meta`2026-07-28 o mas bago
  Identity, mga replica, at ang gateway `Mcp-Method` Ipinatutupad ng axum middleware ang mga
  teaching token at tumatanggap lamang ng mga loopback Origin. Kinokopya ng rmcp ang HTTP request (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **papunta sa konteksto ng request, na siyang paraan ng pagkuha ng handler sa tumatawag..** Axum ang gamit ng dalawang replica at ng round-robin gateway, hindi rmcp.
  Mga handle
  `Parts` Nasa
  ang store, mga random na handle na 24 byte, limang minutong expiry, at limitasyong 100 basket
- **, na pinagsasaluhan sa pamamagitan ng isang.** Hindi naglalantad ng mga resource ang halimbawang ito, kaya hindi nito sinusuri kung
  nagbabalik ng `Store`para sa nawawalang resource. Hindi rin nito sinusubukan ang mga MRTR `Arc`.

resulta, `resources/read`
, o ang Tasks extension. May `-32602` mga type ang rmcp para sa lahat ng ito, ngunit hindi bineberipika ng araling ito ang mga ito.
`input_required` Mga tala tungkol sa Windows GNU toolchain `subscriptions/listen`Napatunayan namin gamit ang
, dahil kailangan ng MSVC toolchain ang

### Visual Studio Build Tools. Gamit ang GNU toolchain:

Kailangan ng `x86_64-pc-windows-gnu`dependency ang
, na nangangailangan ng assembler

- na hindi kasama sa Rust GNU toolchain. Ang `windows-link` ay pinapatakbo `dlltool`mula sa sarili nitong folder, hindi mula sa
  (`as.exe`) , kaya kopyahin ang MinGW-w64
  `dlltool` binutils `as` at ang mga DLL sa tabi nito `PATH`papunta sa
  . Ang muling pagpapatakbo `as.exe` (na naglagay ng) lamang sa
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`ay nabigo gamit ang
  Nabibigo ang MinGW `as.exe` kapag mas mahaba sa 260 character ang mga path. Kung `PATH` iuulat ng build ang `CreateProcess`.
- , magtakda ng maikling `dlltool` , gaya ng
  . Doon na mananatili ang mga binary sa halip na sa `Can't open def file`Para lamang sa Windows GNU toolchain ang mga hakbang na ito. Hindi pinatakbo ang mga build sa Linux, macOS, at MSVC `CARGO_TARGET_DIR`para sa halimbawang ito.
  `C:\t`Mga pagbabago sa migration `target\debug`.

Ito ang mga pagbabagong ginawa mula sa rmcp 2.x server at client noong panahon ng 2025-11-25 patungo sa halimbawang ito ng
2026-07-28. Ang rmcp 3.0.0 ang unang release na sumuporta sa 2026-07-28.

## Pagsisimula ng client

Sa rmcp 2.x,
ang

- **ay nagpapatakbo ng.** , kasunod ang `client_config.serve(transport)` . Tinatawag ng client na ito ang
  `initialize`gamit ang `notifications/initialized`Ipinapadala nito ang
  `serve_with_lifecycle` at pinipili ang unang gustong bersiyon na nakalista ng
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  server. `server/discover` Handshake
  Isang beses pinag-uusapan ang 2025-11-25 session. Walang
- **handshake sa 2026-07-28. 2026-07-28 lamang ang inililista ng server na ito, kaya tinatanggihan ng rmcp ang legacy.** gamit ang
  Metadata ng request
  `initialize` Sa 2025-11-25, dala ng session ang bersiyon at `-32022`.
- **mga kakayahan. Ngayon, dala ng bawat request ang.** kasama ang bersiyon ng protocol,
  impormasyon ng client, at mga kakayahan ng client. Tinatanggihan ng server ang hindi sinusuportahang `_meta` bersiyon
  o nawawalang mga field
  HTTP (`-32022`) Gumagamit ang mga 2025-11-25 server ng (`-32602`).
- **, GET stream, at.** . Walang ipinapadalang session header ang server na ito. Ginagamit nito ang `Mcp-Session-Id`pinalitan ang pangalan mula sa
  `with_stateful_mode`at
  `with_legacy_session_mode(false)` (Estado ng server `with_stateful_mode`) Dating tumatagal ang estado ng handler para sa isang session. Sa HTTP,
  `with_stateless_protocol_metadata_required(true)`.
- **gumagawa na ngayon ang rmcp ng bagong handler para sa bawat request, kaya nasa labas nito ang basket store..** Mga resulta ng tool
  dating nagbabalik ng
  . Ngayon,
- **ibinabalik nito ang MRTR-aware.** `call_tool` na nagko-convert ng isang `CallToolResult`Patakaran sa bersiyon
  Dati, ipinahihiwatig lamang ang bersiyon. Ngayon, `CallToolResponse`; `.into()` at
  `CallToolResult`.
- **nagsasaad ng 2026-07-28. Ginagamit ng client ang.** , hindi ang
  `supported_protocol_versions()` , kaya error ang legacy peer, hindi tahimik na pagbaba ng bersiyon. `get_info().with_protocol_version(...)`
  Para malaman kung paano `Discover`at `Auto`pumipili ng protocol, tingnan ang
  Rust migration card

. Para `Discover` ikukumpara mo mismo ang mga mode, patakbuhin ang `Auto` halimbawa laban sa isang peer:
[Asahan ang](../../../20-migrate-legacy-peer/cards/rust.md). Ang
mga mode ay `lifecycle` , at

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

. Para sa HTTP `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`peer, ipasa ang
sa halip na isang command. `initialize`, `discover`, `auto`Mga source: `auto-pinned`mga tala sa release ng rmcp-v3.0.0
at ang `http <url>` gabay sa migration ng RMCP 3.0

release ng rmcp-v3.12.1

- [at ang](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  changelog nito [Ang](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [changelog ng specification](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  siklo ng buhay [at](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- Streamable HTTP transport‌ [Rust migration card](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [Mga resulta ng tool](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  protokol [transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->