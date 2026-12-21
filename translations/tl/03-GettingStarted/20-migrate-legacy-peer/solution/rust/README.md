# Pagsasanay sa lumang peer sa Rust

> Tinutukoy ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pinapatakbo ng Cargo project na ito ang pagsasanay sa lumang peer ng aralin/at modernong peer gamit ang
opisyal na Rust SDK, `rmcp` 3.12.1. Sinisimulan ng mga test ang mga nakapirming Python peer sa
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python), kumokonekta gamit ang bawat rmcp lifecycle mode, at nagtatala ng
bawat mensaheng JSON-RPC. Pinatutunayan ng mga ito kung aling rebisyon ang tumakbo, bumibigo kapag tahimik na
nag-downgrade, at iniuulat ang hindi suportadong feature nang naiiba sa nabigong feature.
Basahin muna ang [aralin](../../README.md) at ang
[card ng migrasyon sa Rust](../../cards/rust.md) .

## Mga Kinakailangan

- Rust 1.100.1 (edition 2024, `rust-version = "1.100"`). Naka-pin ang crate sa
  `rmcp = "=3.12.1"`, at naka-commit ang `Cargo.lock` , kaya palaging ipasa ang
  `--locked`.
- Python 3.13 sa `PATH` bilang `python`. Mga standard library lang ang ginagamit ng mga peer,
  kaya walang kailangang i-install. Para gumamit ng ibang interpreter, itakda ang `PYTHON`
  environment variable sa path nito.

Ginagamit ng mga HTTP test ang reqwest transport ng rmcp nang walang TLS, kaya hindi
kailangan ng C compiler sa build. Sa Windows GNU toolchain, sundin ang
[mga tala tungkol sa Windows GNU toolchain](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
mula sa aralin 17.

## Patakbuhin ang mga test

Mula sa folder na ito:

```powershell
cargo test --locked
```

Asahan ang apat na linya ng resulta, tig-isa para sa bawat test binary:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` tumatagal nang humigit-kumulang 13 segundo, dahil `Auto` naghihintay nang 10 segundo
sa tahimik na peer bago ito mag-fallback. May takdang oras ang bawat startup,
kaya kapag sira ang peer, mabibigo ang test sa halip na hindi matapos.

## Nilalaman ng project

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) ang naglalaman ng mga helper. Ginagaya ng mga ito ang
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` binabalot ang anumang rmcp client transport at isinusulat ang bawat mensahe sa isang
    `Trace`, na kapareho ng `{"dir", "message"}` anyo ng mga Python trace.
  - `connect` tumatawag sa `serve_with_lifecycle` sa loob ng `tokio::time::timeout`.
  - `refuse_downgrade` mabibigo maliban kung pinili ng rmcp ang 2026-07-28.
  - `prove_revision` at `require_modern` tumutukoy mula lang sa trace kung aling
    rebisyon ang tumakbo.
  - `try_tool` at `try_resources` nagbabalik ng `ok`, `unsupported`, o `failed`.
  - `check_output` sinusuri `structuredContent` laban sa
    `outputSchema`ng tool. Sinasaklaw nito ang `type`, `properties`, `required`, at `items`,
    na sapat para sa tool ng araling ito. Gumamit ng ganap na JSON Schema validator
    sa production.
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) sinasaklaw kung paano `Discover` at `Auto`
  pumili ng rebisyon.
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) sinasaklaw ang mga tugon sa Streamable HTTP.
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) sinasaklaw ang mga hindi suportado at nabigong
  resulta at ang output schema.

Ang mga peer ay:

| Peer | Gawi |
| --- | --- |
| `auth_error_peer.py` gamit ang `WEATHER_TOKEN=let-me-in` | Mahigpit na server na 2026-07-28. Tinatanggihan nito ang `initialize` gamit ang `-32022`. Kung wala ang token, `get_forecast` nagbabalik ng `-32010`. |
| `legacy_peer.py --discover-error <reply>` | Nakapirming server na 2025-11-25 na may `tools` kakayahan lamang. `<reply>` tumutukoy kung paano ito sasagot `server/discover`. |
| `broken_peer.py --mode silent` | Nagbabasa ng mga request at hindi sumasagot kailanman. |
| `http_peer.py --discover-status <status>` | Nakapirming Streamable HTTP server na 2025-11-25 na sumasagot `server/discover` gamit ang `<status>`. |

## Pinatutunayan ng bawat test

| Test | Pinatutunayan nito | Tuntunin ng spec |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` pinipili ang 2026-07-28. Ang wire ay `server/discover`, `tools/list`, `tools/call`, walang `initialize`. `get_forecast` nagbabalik ng `structuredContent` na tumutugma sa `outputSchema`, at `require_modern` tumatanggap sa trace. | Isang client na sumusuporta sa dalawang panahon "**DAPAT** mag-probe gamit ang `server/discover` bago magpadala ng anumang iba pang request" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | Laban sa `-32601`, `-32602`, at `-32000`, `Discover` ibinabalik ang error ng peer matapos ipadala ang `server/discover`. `Auto` nagpapadala ng `initialize` sa 2025-11-25 at pinipili ang 2025-11-25, at `refuse_downgrade` nahuhuli ito. Pinatitigil ng resultang `{}` ang parehong mode sa `ExpectedInitResult`. Laban sa modernong peer, `Auto` pinipili rin ang 2026-07-28. | "Ang fallback **AY HINDI DAPAT** nakabatay sa iisang partikular na error code" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). Mabibigo ang modern-only client laban sa legacy server: "Sa stdio, ang mga client **DAPAT** magpadala muna ng `server/discover` upang tiyak na mabigo; pagkatapos, nagpapakita ang client sa user ng error na nagbibigay ng magagamit na solusyon" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | Kung walang `legacy_version`, humihingi ang fallback ng `initialize` 2026-07-28, ang `ClientConfig` bersyon. Sumasagot pa rin ang legacy peer gamit ang 2025-11-25. | gawi ng SDK. Tingnan ang [card](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | Tinatanggihan ng trace guard ang trace na 2025-11-25 kahit gumana ang tool call. Nag-iiwan ang nabigong `Discover` ng trace na walang patunay, na tinatanggihan din ng guard. | Pareho ang tuntunin sa versioning: magpakita ng error na nagbibigay ng magagamit na solusyon; huwag magpatuloy nang tahimik. |
| `silent_peers_are_bounded` | `Auto` nagfa-fallback matapos ang 10 segundong katahimikan. `Discover` hindi ito kusang nagbabalik, kaya ang limitasyon ng tumatawag na (3 segundo rito) ang pumipigil dito. Pagkatapos mag-fallback ang `Auto` , naghihintay ito sa `initialize` nang walang sariling limitasyon, kaya ang limitasyon lang ng tumatawag (na 13 segundo rito). | Ang peer na "hindi tumutugon sa loob ng makatuwirang timeout" ay legacy ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | Ang 401 o 403 sa `server/discover` ay nagpapatigil sa parehong mode, gamit ang `WWW-Authenticate` challenge mula sa `auth_challenge()`. Walang ipinapadala ang alinman sa mga ito na `initialize`. | Nagmula ang 401 at 403 sa [awtorisasyon](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), hindi sa versioning, kaya hindi ebidensiya ang mga ito tungkol sa panahon (patakaran ng aralin). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | ginagawang `-32600`. `Discover` ng rmcp ang walang lamang 400; ibinabalik ito ng `Auto` at nagfa-fallback sa 2025-11-25. | Ang client na sumusuporta sa dalawang panahon "**MAAARING** tumukoy kung aling panahon ang ipinapatupad ng server sa pamamagitan ng pagsubok muna ng modernong request. Sa `400 Bad Request`, ang client **DAPAT** suriin ang body ng tugon bago mag-fallback" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | Walang `resources` kakayahan o `get_alerts` tool ang legacy peer. Pareho itong `unsupported`, at walang `resources/list` sa wire at iisa lang ang `tools/call`, para sa `get_forecast`. | Dapat ang magkabilang panig **LAMANG** "gumamit ng mga kakayahang matagumpay na napagkasunduan" ([lifecycle na 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | Kung wala ang token, `get_forecast` nagbabalik ng `-32010`. Ang resulta ay `failed`, nananatili ang client sa 2026-07-28, at walang nagpapadala ng `initialize`, sa parehong mode. | Probe lang ang nagtatakda ng panahon. Ang nabigong tawag ay hindi sapat na pagsisiyasat (patakaran ng aralin). |
| `a_guarded_discover_fails_both_modes` | Kapag tinanggihan ng peer ang `server/discover` gamit ang `-32010`, `Discover` ibinabalik ng `-32010`. `Auto` ito ay itinuturing na legacy, nagpapadala ng `initialize`, at nagbabalik ng `LegacyFallbackFailed` gamit ang `-32010` at ng mahigpit na peer na `-32022`. | Anumang hindi kinikilalang modernong error ay "tumutukoy sa isang legacy server" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). Hindi nagfa-fallback ang patakaran ng aralin kapag error sa pahintulot; sa Rust, gamitin ang `Discover` para rito. |
| `output_that_breaks_the_schema_is_a_failure` | Gamit ang `--bad-output`, ibinabalik ng `call_tool` rmcp ang maling `structuredContent` bilang matagumpay. `try_tool` nag-uulat ng `failed`, sa parehong panahon. | "Dapat ang mga server **AY** magbigay ng mga structured result na umaayon sa schema na ito. Dapat **DIN** suriin ng mga client kung umaayon sa schema na ito ang mga structured result" ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Sinusuri ng dalawang unit test sa `src/lib.rs` ang `check_output` at ang
`prove_revision` nagmamarka sa request na walang bersyong 2026-07-28 `_meta` .

## Mga ginagawa at hindi ginagawa ng rmcp

Naobserbahan namin ang mga gawi na ito sa rmcp 3.12.1. Nasa
[card ng migrasyon sa Rust](../../cards/rust.md).

- `Discover` hindi kailanman nagfa-fallback. Ibinabalik nito ang error ng peer, at wala itong sariling
  timeout.
- `Auto` nagfa-fallback sa probe kapag may anumang JSON-RPC error maliban sa mga modernong
  error `-32022`, `-32021`, at `-32020`. Ipinapakita ito ng mga test para sa `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP), at `-32010`. Nagfa-fallback din ito matapos ang
  10 segundong katahimikan. Hindi maaaring i-configure ang timeout na ito.
- Pagkatapos `Auto` mag-fallback, walang timeout ang `initialize` request. Balutin ang
  startup sa `tokio::time::timeout` sa parehong mode.
- Ang tagumpay na hindi `DiscoverResult`ay, gaya ng `{}`, nagpapatigil sa parehong mode
  gamit ang `ExpectedInitResult`. Itinuturing na legacy ng talaan ng stdio ng aralin ang tugong iyon, kaya
  hindi nagfa-fallback ang `Auto` sa mga sitwasyong sinasabi ng aralin na maaari itong mag-fallback.
- Sa HTTP, nananatiling transport error ang 401 o 403, kaya `Auto` hindi
  nagda-downgrade. `auth_challenge()` nagbabalik ng `WWW-Authenticate` halaga para sa pareho,
  ngunit `is_authorization_required()` ay `true` para lang sa 401.
- Hindi sinusuri ng rmcp ang `structuredContent` laban sa `outputSchema` sa client; ikaw mismo ang mag-validate nito, gaya ng ginagawa ng
  . `try_tool` ganoon din.

## HINDI BERIPIKADO

- **Iba pang platform.** Sa Windows lang namin pinatakbo ang mga test gamit ang
  `x86_64-pc-windows-gnu` toolchain. Hindi
  sinubukan ang mga build para sa Linux, macOS, at MSVC.
- **Pag-format at lint.** `rustfmt` Hindi naka-install ang `clippy` at
  sa toolchain ng validation, kaya hindi `cargo fmt --check` rin `cargo clippy` ang mga ito
  pinatakbo.
- **Hindi saklaw.** Hindi sinusubukan ng mga test ang `-32022` retry,
  `-32020` o `-32021` sa probe, mga round ng MRTR `input_required` , o ang
  extension na Tasks. Walang frozen peer sa araling ito na gumagawa ng mga tugong iyon.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->