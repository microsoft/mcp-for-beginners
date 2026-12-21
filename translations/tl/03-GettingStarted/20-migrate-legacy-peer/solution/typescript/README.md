# Pagsasanay sa old-peer sa TypeScript

> Itinatakda ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ito ang bersyon sa TypeScript ng pagsasanay sa old-peer ng aralin/at modern-peer.
Ikinokonekta mo ang opisyal na TypeScript client sa parehong naka-freeze na peer na ginagamit ng
[solusyong Python](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) , saka pinatutunayan mula sa wire kung aling rebisyon ng protocol ang
tumakbo. Ipinapakita ng mga pagsubok kung saan bumabalik ang SDK 2.4.0 sa 2025-11-25, kung saan ito tumatanggi, at kung paano matiyak na mabibigo ang tahimik na pag-downgrade.
at kung paano matiyak na mabibigo ang tahimik na pag-downgrade.

Basahin muna ang [aralin](../../README.md) at ang
[card ng migrasyon sa TypeScript](../../cards/typescript.md) . Ipinapaliwanag ng mga ito ang
mga panuntunang sinusuri ng suite na ito.

## Mga kailangan

- Node.js 26.14.0.
- Python 3.10 o mas bago sa iyong `PATH` bilang `python`. Python standard library lang ang ginagamit ng mga peer, kaya wala kang kailangang i-install para sa mga ito. Kung ang pangalan ng iyong
  interpreter ay
  , itakda ang `python3`bago mo patakbuhin ang `PYTHON=python3` mga pagsubok.
  Ang client ay

naka-pin sa 2.4.0. Ang TypeScript ay `@modelcontextprotocol/client` naka-pin sa 6.0.3 at
sa 26.0.0. Ang `@types/node` override ay nagpi-pin sa `cross-spawn` upstream release commit na 7.1.1,
alinsunod sa kaparehong kumbensiyon ng repository na ginagamit ng `f408280b07671b1c24d22c7282259016da80403a`,
solusyon sa stateless core [. Sinusuri ng npm ang integridad ng archive sa lockfile.](../../../17-stateless-core/solution/typescript/README.md)
Sinusuri ng npm ang integridad ng archive sa lockfile.

## Patakbuhin ang mga pagsubok

Mula sa folder na ito:

```powershell
npm ci
npm run build
npm test
```

Asahan ang `tests 30`, `pass 30` at `fail 0` sa loob ng wala pang 15 segundo. Bawat pagsubok ay
nagsisimula ng sarili nitong peer process at itinitigil ito kapag natapos ang pagsubok.

## Paano gumagana ang suite

Walang kasamang MCP server ang mga pagsubok. Sinisimulan nila ang mga Python peer mula sa
`../python` gamit ang `python <peer>.py`:

| Peer | Ano ito |
| --- | --- |
| `auth_error_peer.py` | Isang mahigpit na stdio server na 2026-07-28. `get_forecast` nangangailangan ng `WEATHER_TOKEN=let-me-in`, kung hindi ay nagbabalik ito ng `-32010`. Sumasagot ito `initialize` gamit ang `-32022`. |
| `legacy_peer.py` | Isang naka-freeze na stdio server na 2025-11-25. `--discover-error` ang pinipili nito kung paano sasagot `server/discover`. |
| `broken_peer.py` | Isang patay na peer na tahimik o nagsusulat ng walang kabuluhang datos. |
| `http_peer.py` | Isang naka-freeze na Streamable HTTP server na 2025-11-25 na sumasagot `server/discover` ng 400, 401 o 403. |

Ang mga helper sa `src` ang gumagawa sa trabaho ng lab:

- `trace.ts` itinatala ang bawat JSON-RPC message, sa stdio (`recordTransport`) o
  HTTP (`recordingFetch`). `proveRevision()` tinutukoy mula lang sa trace
  kung aling rebisyon ang tumakbo. `requireModern()` nagbubunga ng error `SilentDowngradeError` maliban kung
  ipinapakita ng trace ang matagumpay na `server/discover` at dala ng bawat kasunod na request ang
  sa `2026-07-28` . Gamitin ito bilang pananggalang sa CI. `_meta`sinisimulan ang mga peer.
- `peers.ts` ay isang walang-lamang `InPlaceStdioClientTransport` subclass ng
  . Pinapatakbo ng SDK 2.4.0 ang stdio probe sa `StdioClientTransport`panandaliang kapatid na process para lang sa base class, kaya pinananatili ng subclass
  ang probe sa process ng session, kung saan makikita ito sa trace.
  nag-uulat
- `outcomes.ts` kapag hindi inaanunsyo ng peer ang isang `unsupported` capability o inililista ang isang tool, nang hindi ipinadadala ang request. Nag-uulat ito
  kapag ipinadala ang request at nabigo.
  `failed` naglalaman ng tuntunin ng pahintulot ng lab, na inilalarawan sa
- `policy.ts` Gawi ng SDK na naobserbahan
  [Gawi ng SDK na naobserbahan](#observed-sdk-behavior).

## Ano ang pinatutunayan ng bawat pagsubok

Ipinapakita ang mga pangalan ng pagsubok bilang `suite > test`.

| Pagsubok | Ano ang pinatutunayan nito | Panuntunan |
| --- | --- | --- |
| isang peer na 2026-07-28 sa auto mode > natutuklasan ang 2026-07-28, hindi kailanman nagpapadala ng initialize, at nakakakuha ng schema-valid na structured content | `mode: 'auto'` nagbibigay ng `getProtocolEra() === 'modern'` at `2026-07-28`. Ang trace ay `server/discover`, `tools/list`, `tools/call`, dala ng bawat request ang `2026-07-28` sa `_meta`, at `requireModern()` nagiging matagumpay. | stdio: isang client na sumusuporta sa dalawang panahon "**SHOULD** magsagawa ng probe gamit ang `server/discover` bago magpadala ng anumang ibang request" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| isang peer na 2026-07-28 sa auto mode > nagsasagawa ng probe sa kapatid na process gamit ang base StdioClientTransport, kaya hindi mapatutunayan ng trace ng session ang panahon | Gamit ang base `StdioClientTransport`, nagsisimula ang trace ng session sa `tools/list`, kaya `proveRevision()` nagsasaad na `unproven` at `requireModern()` nagbubunga ng error, kahit na sinasabi ng `getProtocolEra()` Practice: patunayan ang panahon mula sa wire na naitala mo `modern`. | isang peer na 2025-11-25 sa auto mode |
| bumabagsak sa initialize kapag ibinalik ng server ang > method-not-found, invalid-params, implementation-defined o walang-lamang resulta sa discover/4 na pagsubok (at ang walang-lamang resulta ay parehong nagdudulot ng pagbabalik sa) | `-32601`, `-32602`, `-32000` sa `initialize` . Gumagana pa rin ang tawag, at `2025-11-25`nagbubunga ng error. `requireModern()` stdio: “Ang fallback | MUST NOT **nakabatay sa iisang partikular na error code”** isang peer na 2025-11-25 sa auto mode |
| nagpapakita ng initialize ngunit hindi ng probe kapag nagsasagawa ng probe ang base StdioClientTransport sa kapatid na process > Sa sibling probe, ipinapakita ng trace ng session ang | at `initialize` at walang `notifications/initialized` Practice, gaya ng nasa itaas `server/discover`. | nabibigo ang tahimik na pag-downgrade |
| tumatanggi ang pin mode sa peer na 2025-11-25 bago ang initialize > tumatanggi gamit ang | `{ pin: '2026-07-28' }` code `SdkError` . Ang `EraNegotiationFailed`lang ang naipadala. `server/discover` Pag-bersyon | [, modern client laban sa legacy server: “Sa stdio, SHOULD magpadala muna ang mga client ng](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)upang tiyak na mabigo” **nabibigo ang tahimik na pag-downgrade** hindi kailanman sinisimulan ng pin mode na may sibling probe ang sariling process ng session `server/discover` Kapag may sibling probe, nabibigo ang pin mode bago magpadala ng anuman ang process ng session. |
| Pag-bersyon, gaya ng nasa itaas > nabibigo ang tahimik na pag-downgrade | nakikipag-usap ang default mode gamit ang 2025-11-25 nang walang probe, at nahuhuli ito ng trace guard | Nagpapadala ang default mode ng |
| muna, kumokonekta sa > , at gumagana ang tawag. Ang | lang ang nakakapansin. (`'legacy'`) Pagsasanay: trace guard ng lab `initialize` nabibigo ang tahimik na pag-downgrade `2025-11-25`malakas na nabibigo ang default mode laban sa peer na 2026-07-28 lang ang sinusuportahan `requireModern()` Tinatanggihan ng mahigpit na peer ang | gamit ang |
| at > , kaya tumatanggi ang | . `initialize` Pag-bersyon `UnsupportedProtocolVersionError` (`-32022`) : nabibigo ang legacy client laban sa modern server, at implementation-defined ang error code. SHOULD pangalanan ng modern-only server ang mga bersyon ng protocol na sinusuportahan nito sa anumang error na ibinabalik nito sa isang `supported: ['2026-07-28']`request" `connect()` isang peer na hindi kailanman sumasagot sa probe | [binibilang bilang legacy sa stdio matapos ang 500 ms na timeout ng probe sa auto mode](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)Walang tugon sa loob ng "**kaya bumabalik sa** stdio: “hindi tumutugon sa loob ng makatwirang timeout: legacy ang server” `initialize` isang peer na hindi kailanman sumasagot sa probe |
| nabibigo sa pin mode sa halip na bumalik sa dating paraan > Tumatanggi ang gayunding katahimikan gamit ang | sa pin mode. `probe.timeoutMs` Pag-bersyon, gaya ng nasa itaas: tiyak na mabigo `initialize`. | isang peer na hindi kailanman sumasagot sa probe |
| nabibigo sa loob ng takdang panahon kapag patay ang peer > tahimik, walang-kabuluhan | Tumatanggi ang patay na peer gamit ang `EraNegotiationFailed` code | sa loob ng mga timeout ng probe at request. Nananatiling |
| Pagsasanay: limitahan ang bawat paghihintay > hindi kailanman pumipili ng panahon ang auth sa Streamable HTTP (tinatanggihan ng 401 sa probe ang connect) | at hindi kailanman nagpapadala ng initialize `SdkError` Tumatanggi ang 401 gamit ang `RequestTimeout` code `unproven`. | , status 401. Ang probe lang ang nag-iisang pagpapalitan sa HTTP. |
| Pagsasanay: nagmumula ang 401 at 403 sa > authorization() , hindi sa pag-bersyon | hindi kailanman pumipili ng panahon ang auth sa Streamable HTTP `SdkHttpError` lumalabas ang 403 na may `ClientHttpAuthentication`bilang InsufficientScopeError at hindi kailanman nagpapadala ng initialize | Tumatanggi ang 403 na may [gamit ang](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), na hindi isang |
| . Walang > Kapareho ng nasa itaas insufficient_scope hindi kailanman pumipili ng panahon ang auth sa Streamable HTTP | tinatanggihan ng payak na 403 sa probe ang ClientHttpForbidden `WWW-Authenticate: Bearer error="insufficient_scope"` Tumatanggi ang 403 na walang header na iyon gamit ang `InsufficientScopeError`code `SdkError`. Sumasagot ang pagsubok sa probe gamit ang lokal na `initialize`. | stub. |
| Kapareho ng nasa itaas > hindi katibayan ng panahon ang outage sa Streamable HTTP | tinatanggihan ng 500 sa probe ang EraNegotiationFailed `SdkHttpError` Tumatanggi ang 500 gamit ang `ClientHttpForbidden`code `fetch` , status 500. Gumagamit ng stub. | Pagsasanay: hindi katibayan ng panahon ang outage |
| hindi katibayan ng panahon ang outage sa Streamable HTTP > tinatanggihan ng kawalan ng sagot sa loob ng timeout ng probe ang RequestTimeout | Tinatanggihan ng nakabinbing probe gamit ang `SdkHttpError` code `EraNegotiationFailed`sa HTTP. Hindi ito bumabalik sa dating paraan. Gumagamit ng stub. | Kapareho ng nasa itaas |
| walang-lamang 400 sa probe > bumabalik sa 2025-11-25 sa auto mode | Bumabalik ang walang-lamang 400 sa `SdkError` , pagkatapos ay `RequestTimeout` at | gumagana. |
| Streamable HTTP: sa 400, SHOULD siyasatin ng client ang katawan ng tugon”; ang walang-lamang katawan ay nangangahulugang “bumalik sa > Streamable HTTP | walang-lamang 400 sa probe `initialize`nabibigo sa pin mode sa halip na bumalik sa dating paraan `tools/list` Tumatanggi ang gayunding 400 gamit ang `tools/call` sa pin mode. | Kapareho ng nasa itaas "**hindi nangangahulugan ng pagkabigo ang hindi sinusuportahan** nag-uulat ng nawawalang capability at nawawalang tool bilang hindi sinusuportahan nang hindi ipinadadala ang mga ito `initialize`" ([at](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| ay > . Hindi naipapadala ang | ni `EraNegotiationFailed` . | Pagsasanay: magkaiba ang kailangang ayusin sa hindi sinusuportahan at nabigo |
| ang error sa pahintulot ay pagkabigo, hindi pag-downgrade > ang tinanggihang tawag na tools ay nabigo, at nananatili ang session sa 2026-07-28 | `resources` sa `get_alerts` ay `unsupported`, nananatili ang panahon sa `resources/list` , at walang `tools/call` naipapadala. Kapag may token, | nagiging matagumpay ang tawag |
| Pagsasanay: ayusin ang mga kredensyal, huwag mag-downgrade > ang error sa pahintulot ay pagkabigo, hindi pag-downgrade/binabasa ng auto mode ng SDK 2.4.0 ang tinanggihang stdio probe bilang legacy at nagpapadala ng initialize | `-32010` Gamit ang `tools/call` , nakakatanggap ng `failed`ang probe, at `modern`nagpapadala pa rin. Itinatala ang gawi ng SDK. `initialize` stdio, ayon sa literal na teksto: “anumang ibang error ... legacy ang server” `ok`. | ang error sa pahintulot ay pagkabigo, hindi pag-downgrade |
| pinipigilan ng guard ng lab ang tinanggihang stdio probe bago ang initialize > tumatanggi | gamit ang `--guard-discover`bago `-32010`maipadala ang `'auto'` . `initialize` Pagsasanay: sadyang paglihis ng lab sa literal na teksto | ang error sa pahintulot ay pagkabigo, hindi pag-downgrade |
| pinipigilan din ng pin mode ang tinanggihang stdio probe bago ang initialize > Tumatanggi ang pin mode gamit ang | `refusePermissionFallback()` , at `connect()` lang ang naipadala. `PermissionDeniedError` Pag-bersyon, gaya ng nasa itaas: tiyak na mabigo `initialize` Pagsasanay: ayusin ang mga kredensyal, huwag mag-downgrade | ang error sa pahintulot ay pagkabigo, hindi pag-downgrade |
| binabasa ng auto mode ng SDK 2.4.0 ang tinanggihang stdio probe bilang legacy at nagpapadala ng initialize > Gamit ang | , nakakatanggap ng `EraNegotiationFailed`ang probe, at `server/discover` nagpapadala pa rin. Itinatala ang gawi ng SDK. | stdio, ayon sa literal na teksto: “anumang ibang error ... legacy ang server” |
| nilalamang may istrukturang lumalabag sa output schema > tinatanggihan ng client at iniuulat bilang nabigo (makabago, legacy) | Sa `--bad-output`, `callTool()` nagbubunga ng error `ProtocolError` `-32602` "Structured content does not match the tool's output schema", sa parehong era. Nasa wire ang maling content, kaya tumakbo talaga ang tool. | [Mga tool](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema): "Mga server **DAPAT** magbigay ng mga nakaayos na resulta na sumusunod sa schema na ito" at "Mga client **NARARAPAT** mag-validate ng mga nakaayos na resulta ayon sa schema na ito" |
| nilalamang may istrukturang lumalabag sa output schema > hindi sinusuri ng SDK 2.4.0 kapag() tumakbo ang callTool bago ang listTools() | Kung walang naunang `listTools()`, `callTool()` ibinabalik ang maling content nang walang error. Itinatala ang gawi ng SDK. | Katulad sa itaas |

## Naobserbahang gawi ng SDK

Nagmula ang mga ito sa mga test run noong 2026-12-05 gamit ang SDK 2.4.0, Node.js 26.14.0
at Python 3.13.14 sa Windows.

- **Tumatakbo ang stdio probe sa hiwalay na kasabay na proseso.** Ang batayang
  `StdioClientTransport` ay nagpapatakbo ng mga probe sa pangalawang prosesong panandalian lang ang buhay, kaya ang
  trace ng iyong session ay hindi kailanman nagpapakita ng `server/discover`. Gumamit ng subclass, gaya ng
  `InPlaceStdioClientTransport`, kung kailangan mo ang probe sa parehong trace.
- **Hindi pumipili ng era ang authentication sa HTTP.** Nagbubunga ang 401 ng
  `SdkHttpError(ClientHttpAuthentication)` at nagbubunga ang payak na 403 ng
  `SdkHttpError(ClientHttpForbidden)`Ang 403 na may
  `error="insufficient_scope"` ay nagbubunga ng `InsufficientScopeError` sa halip: ang
  path ng scope step-up ng transport ay nagbubunga nito kapag hindi ka nag-configure ng
  OAuth provider, at umaabot ang error sa `connect()` nang hindi nagbabago. Saluhin ang dalawa kung
  hinahawakan mo ang 403. Gumagamit ang Python SDK 2.3.0 ng fallback para sa payak na 401; hindi ito ginagawa ng TypeScript SDK
  2.4.0.
- **Pumipili nga ng era ang error sa pahintulot sa stdio probe.** `'auto'`
  itinuturing ang `-32010` na katulad ng iba pang hindi nakikilalang error at nagpapadala ng `initialize`.
  Sinusunod nito ang literal na tuntunin ng stdio, pero itinatago nito ang tunay na problema.
  Gumamit ng pin mode, o ng guard gaya ng `refusePermissionFallback()`.
- **Kailangan ng warm cache ang validation ng output.** `callTool()` sinusuri ang
  `structuredContent` ayon sa `outputSchema` na na-cache ng naunang
  `listTools()`, sa parehong era. Hindi ito nagva-validate kung wala ang tawag na iyon. Iyan ang
  dahilan kung bakit `tryTool()` inuuna nitong ilista ang mga tool.
- **Umaabot sa `initialize`.** Nangangahulugang legacy ang katahimikan sa stdio probe, kaya nagpapadala ang
  ng legacy, kaya `'auto'` nagpapadala ng `initialize` at pagkatapos ay nagti-time out nang may
  `RequestTimeout`. Ipasa ang `{ timeout }` sa `connect()` upang limitahan ang paghihintay na iyon.

## Hindi saklaw

**HINDI NA-VERIFY:**

- **Linux at macOS.** Sa Windows lang tumakbo ang test suite. Pinapatakbo ito ng sample CI sa
  Linux, at wala pang CI run na nagsagawa nito.
- **Ang `-32022` pagwawastong retry.** sinusuri ng Python suite kung ang isang client ay
  nagre-retry nang isang beses gamit ang magkaparehong bersyon pagkatapos ng `-32022`. Hindi ito ginagawa ng port na ito, dahil
  mangangailangan ito ng client na unang nag-aalok ng hindi kilalang bersyon. Maaaring payagan ito ng
  `supportedProtocolVersions` opsyon ng SDK, pero hindi iyon sinubukan.
- **`-32020` at `-32021` sa probe.** Walang peer na naka-freeze na nagpapadala sa mga ito, kaya hindi nasubukan ang
  pangangasiwa rito ng SDK.
- **Pampubliko `npm ci`.** Itinatala ng lockfile ang internal na npm proxy na ginagamit ng
  iba pang naka-commit na lockfile. `npm ci` mula sa pampublikong registry ay hindi
  pinatakbo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->