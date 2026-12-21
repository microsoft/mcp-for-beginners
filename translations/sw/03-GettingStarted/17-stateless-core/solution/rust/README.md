# Kiini kisicho na hali katika Rust

> Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Jifunze ugunduzi, metadata kwa kila mwito, vishikio vilivyo wazi, na uidhinishaji
kwa kutumia SDK rasmi ya Rust (`rmcp`). Soma
[somo na onyo kuhusu utambulisho unaotumika ndani ya mashine pekee](../../README.md) kabla ya kuendesha HTTP
mode. Toleo hili lina zana, tabia ya mawasiliano, na majaribio sawa na za Python,
TypeScript, na C# solutions.

## Mahitaji ya awali na usanidi

Tumia Rust 1.100.1 (edition 2024, `rust-version = "1.100"`). Crate imebana matoleo ya utegemezi
`rmcp = "=3.12.1"`; `Cargo.lock` imehifadhiwa kwenye hazina, kwa hivyo pitisha kila mara `--locked`. Katika
saraka hii:

```powershell
cargo build --locked
```

Jenga kabla ya kuendesha mteja: huanzisha programu pacha ya `server` binary kutoka
folda `target` sawa. Python 3.13.17 yenye `mcp==2.3.0` inahitajika tu kwa
majaribio ya itifaki yanayotumiwa pamoja katika [Thibitisha](#verify).

## Endesha

```powershell
cargo run --locked --quiet --bin client
```

Matokeo yanayotarajiwa:

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

Kwa HTTP, acha seva hii ikiendelea. Huchapisha
`{"url":"http://127.0.0.1:8017/mcp"}`; pitisha `--port 0` kwa port ya muda.

```powershell
cargo run --locked --quiet --bin server -- --http
```

Katika terminal nyingine:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

Tarajia mistari ileile, isipokuwa `Created on A; continued on B` (mpangilio unaweza
kubadilishwa). Simamisha seva kwa Ctrl+C.

## Thibitisha

Endesha hizi kutoka kwenye folda hii baada ya `cargo build --locked`. Kwenye macOS au Linux,
tumia `target/debug/server`.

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

Tarajia `4 passed` (unit) na `2 passed` (`tests/wire.rs`) kutoka Cargo, majaribio matano ya itifaki yaliyofaulu, jaribio moja la transcript lililofaulu
majaribio tisa ya mawasiliano yaliyofaulu (, na)zana mbili
zilizoorodheshwa. Matokeo ya `tools/call` yana `basket_id` na
`"replica": "stdio"`.

Elekeza harness za Python kwenye binary iliyojengwa, si kwenye `cargo run`. Kila harness
husubiri sekunde 15 kwa kila jibu, na ujenzi wa `cargo run` baridi huhesabiwa ndani ya
muda huo wa kusubiri.

## rmcp hufanya na haifanyi nini hapa

rmcp 3.12.1 hutoa yafuatayo bila msimbo wa ziada katika mfano huu:

- `server/discover` na ukaguzi wa kila ombi `_meta` . Toleo lisilotumika
  hurejesha `-32022`; metadata isiyopo hurejesha `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`, sehemu za kidokezo cha akiba, na `Mcp-Method`/`Mcp-Name`
  uthibitishaji wa kichwa (`-32020`).
- Mzunguko wa maisha wa mteja, metadata kwa kila ombi, awamu za MRTR katika
  `RunningService::call_tool`, na vichwa vya kawaida vya HTTP.
- Loopback `Host` na ukaguzi wa `Origin` ; ni `localhost` na `127.0.0.1` origins
  zinazotumia HTTP pekee ndizo zinazokubaliwa.

Mfano huu hutekeleza:

- **Mpangilio wa zana.** `ToolRouter::list_all()` hupanga zana kwa majina
  (`handler/server/router/tool.rs`), kwa hivyo `list_tools` huandikwa kwa mkono ili kuweka
  `create_basket` kabla ya `add_document`. Huweka `ttlMs: 0` na
  `cacheScope: "private"`.
- **Jaribio la makusudi la `1900-01-01` probe.** Kupitia STDIO, mteja hubatilisha
  `_meta` kwa ombi moja na kuweka `PeerRequestOptions::with_meta`. Kupitia HTTP,
  hutuma POST ghafi: usafirishaji wa SDK huongeza `Mcp-Method` tu kwa
  2026-07-28 au matoleo mapya zaidi (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **Utambulisho, nakala za seva, na lango.** Middleware ya axum hutekeleza
  tokeni za mafunzo na hukubali Origins za loopback pekee. rmcp hunakili ombi la HTTP
  `Parts` kwenye muktadha wa ombi, ambapo kidhibiti husoma mpigaji.
  Nakala mbili za seva na lango la round-robin hutumia axum, si rmcp.
- **Vishikio.** Hifadhi, vishikio nasibu vya baiti 24, muda wa kuisha wa dakika tano, na
  kikomo cha vikapu 100 vimo katika `Store`, hushirikishwa kupitia `Arc`.

Mfano huu haufichui rasilimali, kwa hivyo hauhakiki kwamba `resources/read`
hurejesha `-32602` kwa rasilimali isiyopatikana. Pia haujaribu
`input_required` matokeo ya MRTR, `subscriptions/listen`, au kiendelezi cha Tasks. rmcp
ina aina za vitu hivi vyote, lakini somo hili halivihakiki.

### Maelezo ya toolchain ya Windows GNU

Tulithibitisha kwa kutumia `x86_64-pc-windows-gnu`, kwa sababu toolchain ya MSVC inahitaji
Visual Studio Build Tools. Kwa toolchain ya GNU:

- Utegemezi wa `windows-link` unahitaji `dlltool`, ambao nao unahitaji assembler
  (`as.exe`) ambayo toolchain ya Rust GNU haisambazi. Toolchain hiyo
  `dlltool` huendesha `as` kutoka kwenye folda yake yenyewe, si kutoka `PATH`, kwa hivyo nakili
  binutils `as.exe` (za MinGW-w64 na DLL zake pembeni yake) kwenye
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`. Jaribio la kuendesha tena
  lililoweka `as.exe` tu kwenye `PATH` lilifeli kwa kosa `CreateProcess`.
- MinGW `dlltool` hufeli kwenye njia ndefu kuliko herufi 260. Ikiwa ujenzi
  utaripoti `Can't open def file`, weka `CARGO_TARGET_DIR`fupi, kama vile
  `C:\t`. Kisha binary zitawekwa humo badala ya `target\debug`.

Hatua hizi zinatumika kwa toolchain ya Windows GNU pekee. Ujenzi wa Linux, macOS na MSVC
haukufanywa kwa mfano huu.

## Tofauti za uhamishaji

Haya ndiyo mabadiliko kutoka kwa seva na mteja wa rmcp 2.x wa kipindi cha takriban 2025-11-25 hadi kwenye mfano huu wa
2026-07-28. rmcp 3.0.0 lilikuwa toleo la kwanza lenye usaidizi wa 2026-07-28.

- **Kuanzisha mteja.** Katika rmcp 2.x, `client_config.serve(transport)` huendesha
  `initialize`, kisha `notifications/initialized`. Mteja huyu huita
  `serve_with_lifecycle` kwa kutumia
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  Hutuma `server/discover` na kuchagua toleo la kwanza linalopendelewa ambalo
  seva imeorodhesha.
- **Makubaliano ya mwanzo.** Kipindi cha 2025-11-25 hujadiliwa mara moja. 2026-07-28 haina
  makubaliano ya mwanzo. Seva hii huorodhesha 2026-07-28 pekee, kwa hivyo rmcp hukataa
  `initialize` ya zamani kwa `-32022`.
- **Metadata ya ombi.** Katika 2025-11-25, kipindi hubeba toleo na
  uwezo. Sasa kila ombi hubeba `_meta` pamoja na toleo la itifaki,
  maelezo ya mteja, na uwezo wa mteja. Seva hukataa
  toleo lisilotumika (`-32022`) au sehemu zinazokosekana (`-32602`).
- **HTTP.** Seva za 2025-11-25 hutumia `Mcp-Session-Id`, mkondo wa GET, na
  `with_stateful_mode`. Seva hii haitumi kichwa cha kipindi. Hutumia
  `with_legacy_session_mode(false)` (kilichopewa jina jipya kutoka `with_stateful_mode`) na
  `with_stateless_protocol_metadata_required(true)`.
- **Hali ya seva.** Hali ya kidhibiti ilikuwa inadumu kwa kipindi kimoja. Kwa HTTP, rmcp
  sasa huunda kidhibiti kipya kwa kila ombi, kwa hivyo hifadhi ya vikapu huishi nje ya
  kidhibiti hicho.
- **Matokeo ya zana.** `call_tool` yalikuwa yakirejesha `CallToolResult`. Sasa
  hurejesha matokeo yanayotambua MRTR `CallToolResponse`; `.into()` hubadilisha
  `CallToolResult`.
- **Sera ya toleo.** Toleo lilikuwa halitajwi wazi. Sasa
  `supported_protocol_versions()` na `get_info().with_protocol_version(...)`
  hubainisha 2026-07-28. Mteja hutumia `Discover`, si `Auto`, kwa hivyo kifaa cha zamani
  husababisha hitilafu, si kushushwa kwa toleo kimyakimya.

Kuhusu jinsi `Discover` na `Auto` huchagua itifaki, tazama
[kadi ya uhamishaji ya Rust](../../../20-migrate-legacy-peer/cards/rust.md). Ili
ulinganishe hali hizo mwenyewe, endesha `lifecycle` mfano dhidi ya kifaa rika:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

Tarajia `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`.
Hali ni `initialize`, `discover`, `auto`, na `auto-pinned`. Kwa kifaa rika cha HTTP,
pitisha `http <url>` badala ya amri.

Vyanzo:

- [maelezo ya toleo la rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  na [mwongozo wa uhamishaji wa RMCP 3.0](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [toleo la rmcp-v3.12.1](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  na [rekodi yake ya mabadiliko](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- Rekodi ya mabadiliko ya [specification](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [mzunguko wa maisha](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  na [usafirishaji wa Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->