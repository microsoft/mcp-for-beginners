# Gabay sa paglipat ng Rust

> Tinutukoy ng araling ito ang [espesipikasyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gamitin ang gabay na ito para ilipat ang isang Rust MCP peer mula sa rebisyon ng 2025-11-25 tungo sa
2026-07-28 gamit ang opisyal na SDK, `rmcp` 3.12.1. Tinalakay rito kung paano
pumipili ng rebisyon ang isang client, ang mga uri ng tugon na may kamalayan sa MRTR, at kung saan
nananatili ang estado ng server. Wala itong mga pagsasanay sa extension.

Naka-link ang mga source sa
[`rmcp-v3.12.1` tag](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
Kaugnay ang mga path sa `crates/rmcp/src`.

## Piliin ang entry point

- **Client.** `ServiceExt::serve` ay gumagamit pa rin ng legacy na `initialize`
  handshake (`service/client.rs`, linya 746). Para makipag-usap gamit ang 2026-07-28, tawagin ang
  `ClientServiceExt::serve_with_lifecycle` (linya 768) gamit ang
  `ClientLifecycleMode` (mga linya 749–762). Sinasabi sa
  [mga tala sa release ng rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  na "nag-o-opt in ang mga client sa lifecycle na ito gamit ang `serve_with_lifecycle` at
  `ClientLifecycleMode::Discover` o `Auto`".
- **Server.** Ibalik ang mga bersyong sinusuportahan mo mula sa
  `ServerHandler::supported_protocol_versions`. Kung walang bersyon sa listahan
  sa isang handshake, tatanggihan ng rmcp ang `initialize` gamit ang `-32022`
  (`service/server.rs`, `negotiate_protocol_version`, mga linya 478–505). Sa
  HTTP, gamitin ang `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (na pinalitan ang pangalan mula sa `with_stateful_mode` sa
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Paano pumipili ng rebisyon ang Discover at Auto

Parehong mode ang unang nagpapadala ng `server/discover` sa pamamagitan ng `discover_startup`
(`service/client.rs`, mga linya 1070–1190):

- Ang `_meta` ng kahilingan ang tumutukoy sa bawat entry ng `preferred_versions` nang sunud-sunod.
  Hindi ginagamit dito ang bersyon sa `ClientConfig::with_protocol_version` .
- Sa isang `DiscoverResult`, pinipili ng rmcp ang unang gustong bersyon na nasa listahan ng
  server (`select_protocol_version`, linya 326). Kung walang tumugma,
  ibinabalik nito ang `NoCompatibleProtocolVersion` (linya 1126). Ibinabalik ng walang laman na
  `preferred_versions` ang `NoPreferredProtocolVersion` (linya 1083).
- Sa `-32022`, muling sumusubok ang rmcp gamit ang susunod na gustong bersyong nasa
  `data.supported` listahan, o ibinabalik ang `NoCompatibleProtocolVersion`
  (linya 1169).
- Ang matagumpay na tugon na hindi isang `DiscoverResult`, gaya ng `{}`, ay nagbabalik ng
  `ExpectedInitResult` (linya 1143). Hindi bumabalik sa fallback ang alinmang mode.
- Itinuturing ng anumang ibang magkakaugnay na JSON-RPC error na legacy ang peer (linya 1187),
  maliban sa `-32021` at `-32020`, na mga modernong pagtanggi
  (`is_modern_rejection_code`, linya 973). Ibinabalik ang mga error sa transport, hindi
  itinuturing na legacy.
- Sa Streamable HTTP, nagiging magkakaugnay na `server/discover` JSON-RPC error ang 4xx na tugon sa
  . Pinananatili ng rmcp ang mismong error ng server, o gumagawa ng `-32600`
  para sa walang laman o plain-text na body. Nananatiling mga error sa transport ang 401 at 403
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  mga linya 412–454).

Nagkakaiba lang ang mga mode sa susunod na gagawin (`service/client.rs`,
mga linya 886–964):

- **`Initialize`** hindi kailanman nagpapadala ng `server/discover`. Isinasagawa nito ang `initialize`
  handshake gamit ang `ClientConfig` bersyon.
- **`Discover { preferred_versions }`** Ibinabalik ang error ng legacy na peer ng
  "Hindi nagfa-fallback ang Discover mode" (linya 902). Wala itong built-in na timeout,
  kaya patuloy itong naghihintay kapag tahimik ang peer.
- **`Auto { preferred_versions, legacy_version }`** isinasagawa ang `initialize` pagkatapos ng
  legacy na tugon. Kung mabigo iyon, ibinabalik nito ang `LegacyFallbackFailed` kasama ang parehong
  error (mga linya 924–937). Nagfa-fallback din ito kung hindi sumagot ang peer sa loob ng
  10 segundo (`DEFAULT_AUTO_DISCOVER_TIMEOUT`, linya 764), at pagkatapos ay binabalewala ang
  nahuling tugon ng Discover (mga linya 939–951). Ginagamit ng fallback ang `initialize` gamit ang
  `legacy_version` kung ito ay `Some`, kung hindi, ang `ClientConfig` bersyon
  (mga linya 926–928 at 941–943).

Ang `ClientConfig` bersyon ay default sa `ProtocolVersion::LATEST`, na
2026-07-28 (`model.rs`, mga linya 156–159 at 176). Walang
handshake ang rebisyong iyon, kaya nagpapadala ang hindi naka-pin na `Auto` fallback ng `initialize` gamit ang
`"protocolVersion": "2026-07-28"`. I-pin ito gamit ang
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`, linya 201). Hindi mako-configure sa pamamagitan ng
`serve_with_lifecycle` (linya 862).

### Sinukat na pagpili

Sinubukan namin ang bawat mode gamit ang mga nakapirming peer ng aralin at ang `lifecycle`
halimbawa sa
[Rust stateless core solution](../../17-stateless-core/solution/rust/README.md).
Ginagamit ng unang limang hanay ang `legacy_peer.py --discover-error <reply>`. Ginagamit ng mga hanay ng HTTP ang
. Ang petsa ay ang rebisyong `http_peer.py --discover-status <status>`iniulat ng
; anupamang iba ay ang error sa pagsisimula. `peer_info().protocol_version` nagbigay ng parehong resulta, may naka-pin man o wala
na `Auto` Tugon ng peer
`legacy_version`.

| Walang resulta pagkalipas ng 20 s | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | 2025-11-25 pagkalipas ng 10 s | HTTP 400, walang laman ang body |
| HTTP 401 | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 403 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| Rust server 17 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| Mahalaga ang pag-pin sa wire, hindi sa talahanayang ito. Kapag nag-fallback, nagpapadala ang hindi naka-pin na | `-32022` | 2026-07-28 | 2026-07-28 |

ng `Auto`
gamit ang `initialize` , at nagpapadala ang naka-pin na `"protocolVersion": "2026-07-28"`ng 2025-11-25. `Auto`
Ano ang ibig sabihin nito para sa client mo:

nagda-downgrade sa anumang error na mukhang legacy, kabilang ang

- `Auto` at `-32602` , pati na rin kapag mabagal ang peer. Pagkatapos magsimula, tingnan ang
  `-32000`at i-log o tanggihan ang pag-downgrade.
  `peer_info().protocol_version` hindi nagda-downgrade kapag HTTP 401 o 403, kaya hindi ito mapipilit ng authentication front na
- `Auto` gamitin ang legacy na handshake.
  hindi kailanman nagda-downgrade, ngunit hindi ito nagti-timeout kapag tahimik ang peer.
- `Discover` I-wrap ang
  sa `serve_with_lifecycle` Hindi maaabot ng client na `tokio::time::timeout`.
- ang server na 2026-07-28 lang ang sinusuportahan. `Initialize` Ginagamit ng umiiral na Rust HTTP client ang Discover

## Tinatawag ng aralin 06 ang

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
gamit ang `serve_with_lifecycle` sa
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
mga linya 20–27 `StreamableHttpClientTransport` (. Ipinapakita nito ang napiling)rebisyon mula sa
mga linya 32 at 40 `peer_info()` (. Hindi nakaaapekto sa pagpili ng Discover ang)tawag sa
`with_protocol_version(V_2026_07_28)` mga linya 14–18 (.) Dahil wala itong fallback, bumibigo ito sa lahat ng legacy na peer. Sa
, lumalabas ito na may

para sa walang lamang 400,
`http_peer.py`para sa `-32600` 401, at `AuthRequired` para sa 403. Sinusuri ng smoke test nito na ang mga kahilingan sa
ay `InsufficientScope` , at pagkatapos ay
, na may `server/discover`, `tools/list`, bawat kahilingan ay `tools/call`, at walang
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`Mga uri ng tugon na may kamalayan sa MRTR `_meta`Server
`Mcp-Session-Id`.

## nagbabalik ng

- **, hindi ng.** `ServerHandler::call_tool` , linya 639 `CallToolResponse`at
  `CallToolResult` (`handler/server.rs`ang nagbabalik ng). `get_prompt` at
  `read_resource` sa `GetPromptResponse` mga linya 511 at 553 `ReadResourceResponse`
  (ay). `CallToolResponse` , o `Complete`, `InputRequired`, mga linya 105–113
  `Task` (`model/mrtr.rs`, at)nagko-convert gamit ang `CallToolResult` linya 115
  `.into()` (. Nagpapadala lang ang rmcp ng)sa mga peer na 2026-07-28 `input_required` , mga linya 86–113
  (`handler/server.rs`Client).
- **sumasagot sa.** `RunningService::call_tool` round sa pamamagitan ng iyong `input_required` , hanggang
  , at `ClientHandler`nagbabalik ng panghuling `DEFAULT_MRTR_MAX_ROUNDS` (10), linya 2417;
  , linya 53 `CallToolResult` (`service/client.rs`ay nagpapadala ng isang round at itinuturing na hindi inaasahan ang
  `model/mrtr.rs`tugon na MRTR o task). `Peer::call_tool` linya 1832
  . Para siyasatin ang hilaw na tugon, gamitin ang (linya 1583)Mga resulta lang ang ibinabalik ng server sa aralin 17. Hindi nito sinusubukan ang
  `call_tool_once` (o).

Panatilihin sa labas ng handler para sa bawat kahilingan ang estado `Complete` Sinasabi sa mga tala sa release ng rmcp-v3.0.0: "Gumagawa ang RMCP ng bagong handler para sa bawat
`InputRequired` kahilingan, kaya dapat nasa labas ng handler ang nagpapatuloy na estado." Idinadagdag ng `Task`.

## docs na ang mga kahilingan sa 2026-07-28 ay "palaging

hinahain nang walang estado" anuman ang legacy na setting ng session
, mga linya 227–230
`StreamableHttpServerConfig` Itinatago ng server sa aralin 17 ang mga basket nito sa isang
na
(`transport/streamable_http_server/tower.rs`at kino-clone ito papunta sa bawat handler sa factory ng serbisyo).

sa `Store` (Nakaugnay ang bawat handle sa tumawag na lumikha rito, kaya napapanatili ng client na lumilipat sa iba't ibang replica ang basket nito at hindi ito magagamit ng ibang tumatawag.
`Arc<Mutex<HashMap>>`) Tier at mga extension
(`replica_app` Tier 1 ang Rust sa
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

listahan ng SDK
Sinasabi sa pahina ng mga tier ng

## SDK na "ipinatutupad ng mga Tier 1 SDK ang bawat feature na hindi eksperimento" at hindi rin

kinakailangan para sa anumang [tier ang mga protocol extension](https://modelcontextprotocol.io/docs/sdk).
gaya ng Tasks at MCP Apps [. May mga uri para sa extension ang rmcp 3.12.1, ngunit hindi sinusubukan ng araling ito ang mga ito. Huwag ipahayag na sinusuportahan ng Rust ang extension batay sa gabay na ito.](https://modelcontextprotocol.io/community/sdk-tiers)
Patakbuhin ang pagsasanay sa lumang peer
Ang (pagsasanay sa lumang peer ng Rust) ay nagpapatakbo ng mga
pagsubok sa lumang peer `io.modelcontextprotocol/tasks`
at modernong peer ng aralin gamit ang mga nakapirming Python peer. Mula sa
, patakbuhin ang

## at asahang papasa ang 13 pagsubok sa apat na binary.

Kinukumpirma ng mga pagsubok ang talahanayan ng nasukat na pagpili at idinadagdag ang sumusunod: [Ibinabalik ng](../solution/rust/README.md) ang error ng legacy na peer matapos magpadala ng
lamang/, kaya hindi ito kailanman tahimik na nagda-downgrade.
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`MCP migration card
`cargo test --locked` Ang araling ito ay para sa

Pumili ng entry point

- **`Discover`** Rust
  `server/discover`Client
- **`Auto`** nagpapadala `initialize` at pinipili ang 2025-11-25 para sa `-32601`,
  `-32602`, `-32000`, isang walang-lamang HTTP 400, at 10 segundong katahimikan. Nagbibigay din ito
  bumabalik sa `-32010` mula sa probe. Sa harap ng isang mahigpit na modernong peer, iyon ay
  nagtatapos sa `LegacyFallbackFailed` na may dalawang error.
- Matapos `Auto` mag-fallback, `initialize` walang timeout, kaya balutin ang pagsisimula sa
  `tokio::time::timeout` sa parehong mode.
- Hindi bine-validate ng rmcp `structuredContent` laban sa `outputSchema` sa
  client, kaya ang sa exercise `try_tool` ay gumagawa nito.

## Patakbuhin ang pagsusuri ng pagkakatugma

Gamitin ang Rust 1.100.1 at Python 3.13.17 kasama ang `mcp==2.3.0`. Mula sa
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

Inaasahan:

- **Cargo:** `4 passed` (mga unit test) at `2 passed` (`tests/wire.rs`).
- **Pagsubok sa protocol:** `Ran 5 tests` at `OK`.
- **Pagsubok sa transcript:** `Ran 1 test` at `OK`. Muling isinasagawa ng test ang lahat ng siyam na hakbang
  ng pinagsasaluhang wire transcript.

Upang gayahin ang isang hanay sa talahanayan ng pagpili, patakbuhin ang `lifecycle` halimbawa gamit ang isang
mode (`initialize`, `discover`, `auto`, o `auto-pinned`) at isang peer:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

Inaasahan `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. Gamit ang
`discover`, asahan ang `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` at exit code na 1. Nag-iiba-iba ang mga tagal.

Para sa isang HTTP peer, simulan ang `http_peer.py` sa isang terminal. Ipinapakita nito ang
`Serving http://127.0.0.1:<port>/mcp`. Sa pangalawang terminal, ipasa ang URL na iyon:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

Upang patakbuhin ang smoke test ng client para sa lesson 06, mula sa
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

Inaasahan `1 passed` mula sa `tests/smoke.rs`.

Sinasaklaw ng mga pagsusuring ito ang discovery, ang envelope ng bawat request at mga error sa bersyon,
mga pahiwatig sa cache na may nakapirming pagkakasunod-sunod ng tool, isang handle na nakatali sa tumatawag sa dalawang
replica, at pagpili ng lifecycle batay sa mga naka-freeze na peer. Hindi saklaw ng mga ito ang
MRTR `input_required` round, `subscriptions/listen`, mga resource, o anumang
extension.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->