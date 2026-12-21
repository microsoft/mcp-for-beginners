# Rust இடம்பெயர்வு வழிகாட்டி

> இந்தப் பாடம் இலக்காகக் கொண்டது [MCP விவரக்குறிப்பு 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

2025-11-25 திருத்தத்திலிருந்து Rust MCP peer-ஐ
அதிகாரப்பூர்வ SDK-ஐப் பயன்படுத்தி, 2026-07-28-க்கு மாற்ற இந்த வழிகாட்டியைப் பயன்படுத்தவும், `rmcp` 3.12.1. இதில் ஒரு client எவ்வாறு
திருத்தத்தைத் தேர்ந்தெடுக்கிறது, MRTR-ஐ அறிந்த response வகைகள், மற்றும் server நிலை
எங்கே இருக்கும் என்பவை இடம்பெறுகின்றன. இதில் extension பயிற்சிகள் இல்லை.

மூல இணைப்புகள் சுட்டுவது
[`rmcp-v3.12.1` tag-ஐ](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
பாதைகள் தொடர்புடையவை `crates/rmcp/src`.

## நுழைவுப் புள்ளியைத் தேர்ந்தெடுக்கவும்

- **Client.** `ServiceExt::serve` இன்னும் பழைய `initialize`
  கைபிடிப்பு பரிமாற்றத்தை (`service/client.rs`, வரி 746). 2026-07-28-இல் தொடர்புகொள்ள, இதை அழைக்கவும்
  `ClientServiceExt::serve_with_lifecycle` (வரி 768) உடன்
  `ClientLifecycleMode` (வரிகள் 749–762).
  [rmcp-v3.0.0 வெளியீட்டுக் குறிப்புகள்](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  இந்த வாழ்க்கைச்சுழற்சியில் சேர்வதற்கு client-கள் " `serve_with_lifecycle` மற்றும்
  `ClientLifecycleMode::Discover` அல்லது `Auto`".
- **Server.** நீங்கள் ஆதரிக்கும் பதிப்புகளை இங்கிருந்து வழங்கவும்
  `ServerHandler::supported_protocol_versions`. பட்டியலில் பதிப்பு எதுவும் இல்லையெனில்
  கைபிடிப்பு பரிமாற்றத்துடன், rmcp நிராகரிக்கும் `initialize` ஐ `-32022`
  (`service/server.rs`, `negotiate_protocol_version`, வரிகள் 478–505).
  HTTP வழியாக, பயன்படுத்தவும் `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (இதிலிருந்து மறுபெயரிடப்பட்டது `with_stateful_mode` இல்
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Discover மற்றும் Auto எவ்வாறு திருத்தத்தைத் தேர்ந்தெடுக்கின்றன

இரண்டு முறைகளும் முதலில் அனுப்புவது `server/discover` வழியாக `discover_startup`
(`service/client.rs`, வரிகள் 1070–1190):

- கோரிக்கையின் `_meta` ஒவ்வொரு பதிவையும் `preferred_versions` முறையே பெயரிடுகிறது.
  இல் உள்ள பதிப்பு `ClientConfig::with_protocol_version` இங்கே பயன்படுத்தப்படுவதில்லை.
- ஒரு `DiscoverResult`இல், server பட்டியலிடும் விருப்பமான பதிப்புகளில் முதலாவதை rmcp தேர்ந்தெடுக்கிறது
  server பட்டியலிடும் (`select_protocol_version`, வரி 326). எதுவும் பொருந்தாவிட்டால், அது
  திருப்பி அனுப்புகிறது `NoCompatibleProtocolVersion` (வரி 1126). காலியான
  `preferred_versions` திருப்பி அனுப்புகிறது `NoPreferredProtocolVersion` (வரி 1083).
- இல் `-32022`பிழையின் பட்டியலிலுள்ள அடுத்த விருப்பமான பதிப்பைக் கொண்டு rmcp மீண்டும் முயற்சிக்கிறது, அல்லது திருப்பி அனுப்புகிறது
  `data.supported` பட்டியலிடும், அல்லது திருப்பி அனுப்புகிறது `NoCompatibleProtocolVersion`
  (வரி 1169).
- ஒரு `DiscoverResult`அல்லாத வெற்றிப் பதில், எடுத்துக்காட்டாக `{}`, திருப்பி அனுப்புவது
  `ExpectedInitResult` (வரி 1143). எந்த முறையும் மாற்றுப் பதிப்புக்கு மாறுவதில்லை.
- வேறு எந்தத் தொடர்புடைய JSON-RPC பிழையும் peer பழையது என்பதைக் குறிக்கிறது (வரி 1187),
  இவற்றைத் தவிர `-32021` மற்றும் `-32020`, இவை நவீன நிராகரிப்புகள்
  (`is_modern_rejection_code`, வரி 973). போக்குவரத்துப் பிழைகள் திருப்பி அனுப்பப்படுகின்றன; அவை
  பழைய peer எனக் கருதப்படுவதில்லை.
- Streamable HTTP வழியாக, இதற்கான 4xx பதில் `server/discover` தொடர்புடைய JSON-RPC பிழையாக மாறுகிறது. rmcp, server-இன் சொந்தப் பிழையைப் பயன்படுத்துகிறது அல்லது
  காலியான அல்லது சாதாரண உரை உள்ளடக்கத்திற்கு உருவாக்குகிறது. 401 மற்றும் 403 போக்குவரத்துப் பிழைகளாகவே இருக்கும் `-32600`
  காலியான அல்லது சாதாரண உரை உள்ளடக்கத்திற்கு உருவாக்குகிறது. 401 மற்றும் 403 போக்குவரத்துப் பிழைகளாகவே இருக்கும்
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  வரிகள் 412–454).

அடுத்து என்ன நடக்கிறது என்பதில் மட்டுமே முறைகள் வேறுபடுகின்றன (`service/client.rs`,
வரிகள் 886–964):

- **`Initialize`** ஒருபோதும் அனுப்புவதில்லை `server/discover`. இது `initialize`
  கைபிடிப்பு பரிமாற்றத்தை `ClientConfig` பதிப்புடன் இயக்குகிறது.
- **`Discover { preferred_versions }`** பழைய peer-இன் பிழையைத் திருப்பி அனுப்புகிறது:
  "Discover முறை மாற்றுப் பதிப்புக்கு மாறாது" (வரி 902). இதில் உள்ளமைந்த காலக்கெடு இல்லை,
  எனவே பதிலளிக்காத peer-க்காகக் காத்திருக்கும்.
- **`Auto { preferred_versions, legacy_version }`** இயக்குகிறது `initialize` ஒரு
  பழைய பதிலுக்குப் பிறகு. அது தோல்வியடைந்தால், இதைத் திருப்பி அனுப்புகிறது `LegacyFallbackFailed` இரண்டு
  பிழைகளுடன் (வரிகள் 924–937). peer இதற்குள் பதிலளிக்காவிட்டாலும் இது மாற்றுப் பதிப்புக்கு மாறுகிறது
  10 விநாடிகள் (`DEFAULT_AUTO_DISCOVER_TIMEOUT`, வரி 764), பின்னர் தாமதமாக வரும்
  Discover பதிலைப் புறக்கணிக்கிறது (வரிகள் 939–951). மாற்று முயற்சி `initialize` பயன்படுத்துவது
  `legacy_version` அது `Some`என்றால்; இல்லையெனில் `ClientConfig` பதிப்பை
  (வரிகள் 926–928 மற்றும் 941–943).

இயல்புநிலை `ClientConfig` பதிப்பு `ProtocolVersion::LATEST`ஆகும்; அது
2026-07-28 (`model.rs`, வரிகள் 156–159 மற்றும் 176). அந்தத் திருத்தத்தில்
கைபிடிப்பு பரிமாற்றம் இல்லாததால், பதிப்பைக் குறிப்பாக அமைக்காத `Auto` மாற்று முயற்சி அனுப்புவது `initialize` உடன்
`"protocolVersion": "2026-07-28"`. இதைப் பயன்படுத்திக் குறிப்பாக அமைக்கவும்
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`, வரி 201). 10 விநாடிக் காலக்கெடுவை இதன் வழியாக மாற்ற முடியாது
`serve_with_lifecycle` (வரி 862).

### அளவிடப்பட்ட தேர்வு முடிவுகள்

பாடத்தில் நிலைப்படுத்தப்பட்ட peer-களுக்கு எதிராக ஒவ்வொரு முறையையும் இயக்கினோம்; இதில் `lifecycle`
உள்ள எடுத்துக்காட்டு
[Rust stateless core தீர்வு](../../17-stateless-core/solution/rust/README.md).
முதல் ஐந்து வரிகள் பயன்படுத்துவது `legacy_peer.py --discover-error <reply>`. HTTP
வரிகள் பயன்படுத்துவது `http_peer.py --discover-status <status>`. தேதி என்பது
அறிவித்த திருத்தம் `peer_info().protocol_version` மற்ற எதுவும் தொடக்க
பிழையாகும். `Auto` குறிப்பிட்ட பதிப்புடன் மற்றும் அது இல்லாமலும் ஒரே முடிவைத் தந்தது
`legacy_version`.

| Peer பதில் | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | 20 விநாடிகளுக்குப் பிறகும் முடிவு இல்லை | 10 விநாடிகளுக்குப் பிறகு 2025-11-25 |
| HTTP 400, காலியான உள்ளடக்கம் | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 401 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| HTTP 403 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| Rust 17 server | `-32022` | 2026-07-28 | 2026-07-28 |

இந்த அட்டவணையில் அல்ல, கம்பி வழிப் பரிமாற்றத்தில் பதிப்பைக் குறிப்பாக அமைப்பது முக்கியம். மாற்று முயற்சியில், பதிப்பைக் குறிப்பிடாத `Auto`
அனுப்புவது `initialize` உடன் `"protocolVersion": "2026-07-28"`, குறிப்பிட்ட பதிப்பு அமைப்பு `Auto`
2025-11-25-ஐ அனுப்புகிறது.

உங்கள் client-க்கு இதன் பொருள்:

- `Auto` எந்தப் பழையதைப் போன்ற பிழையிலும், இதில் அடங்கும் `-32602` மற்றும்
  `-32000`, மேலும் மெதுவான peer-இலும், கீழ்நிலைப் பதிப்புக்குச் செல்கிறது. தொடங்கிய பிறகு, இதைச் சரிபார்த்து
  `peer_info().protocol_version` கீழ்நிலைப் பதிப்புக்குச் சென்றதைப் பதிவு செய்யவும் அல்லது அதை மறுக்கவும்.
- `Auto` HTTP 401 அல்லது 403-இல் கீழ்நிலைப் பதிப்புக்குச் செல்லாது; எனவே அங்கீகார முன்நிலைச் சேவை அதைத் தள்ளி
  பழைய கைபிடிப்பு பரிமாற்றத்துக்குக் கொண்டு செல்ல முடியாது.
- `Discover` ஒருபோதும் கீழ்நிலைப் பதிப்புக்குச் செல்லாது; ஆனால் பதிலளிக்காத peer-க்கு காலக்கெடு விதிக்காது.
  சுற்றி அமைக்கவும் `serve_with_lifecycle` ஐ `tokio::time::timeout`.
- 2026-07-28-மட்டும் ஆதரிக்கும் server-ஐ client `Initialize` அடைய முடியாது.

## ஏற்கனவே உள்ள Rust HTTP client Discover-ஐப் பயன்படுத்துகிறது

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
பாடம் 06-இல் உள்ள `serve_with_lifecycle` ஐ அழைக்க
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
மூலம் `StreamableHttpClientTransport` (வரிகள் 20–27). இது தேர்ந்தெடுக்கப்பட்ட
திருத்தத்தை `peer_info()` (வரிகள் 32 மற்றும் 40-இலிருந்து)அச்சிடுகிறது. அதன்
`with_protocol_version(V_2026_07_28)` அழைப்பு (வரிகள் 14–18) Discover தேர்வைப் பாதிப்பதில்லை.
பதிப்புக்குச் செல்லும் மாற்று முயற்சி இல்லாததால், இது எல்லா பழைய peer-களிடமும் தோல்வியடைகிறது. எதிர்கொள்ளும்போது

இடம்
`http_peer.py`காலியான 400 பதிலுக்கு `-32600` என்றும், `AuthRequired` 401-க்கு
என்றும், 403-க்கு `InsufficientScope` என்றும் வெளியேறுகிறது. அதன் சோதனை,
கோரிக்கைகள் `server/discover`, `tools/list`என்பதையும், பின்னர் `tools/call`என்பதையும்
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`ஒவ்வொரு கோரிக்கைக்கும் `_meta`எதுவுமில்லை என்பதையும் சரிபார்க்கிறது
`Mcp-Session-Id`.

## MRTR-ஐ அறிந்த பதில் வகைகள்

- **Server.** `ServerHandler::call_tool` திருப்பி அனுப்புவது `CallToolResponse`அல்ல
  `CallToolResult` (`handler/server.rs`, வரி 639). `get_prompt` மற்றும்
  `read_resource` திருப்பி அனுப்புவது `GetPromptResponse` மற்றும் `ReadResourceResponse`
  (வரிகள் 511 மற்றும் 553). `CallToolResponse` ஆகும் `Complete`, `InputRequired`, அல்லது
  `Task` (`model/mrtr.rs`, வரிகள் 105–113), மற்றும் `CallToolResult` இதைப் பயன்படுத்தி மாற்றுகிறது
  `.into()` (வரி 115). rmcp இதை அனுப்புவது `input_required` 2026-07-28 peer-களுக்கு மட்டுமே
  (`handler/server.rs`, வரிகள் 86–113).
- **Client.** `RunningService::call_tool` பதிலளிப்பது `input_required` சுற்றுகள்
  உங்கள் `ClientHandler`வழியாக, அதிகபட்சம் `DEFAULT_MRTR_MAX_ROUNDS` (10)வரை, மேலும்
  இறுதிப் பதிலைத் திருப்பி அனுப்புகிறது `CallToolResult` (`service/client.rs`, வரி 2417;
  `model/mrtr.rs`, வரி 53). `Peer::call_tool` ஒரு சுற்றை மட்டுமே அனுப்புகிறது; மேலும்
  MRTR அல்லது task பதிலை எதிர்பாராததாகக் கருதுகிறது (வரி 1832). மூலப் பதிலைப் பார்க்க, பயன்படுத்தவும்
  `call_tool_once` (வரி 1583).

பாடம் 17-இன் server திருப்பி அனுப்புவது `Complete` முடிவுகளை மட்டுமே. இது
`InputRequired` அல்லது ஆகியவற்றைச் சோதிப்பதில்லை `Task`.

## ஒவ்வொரு கோரிக்கைச் செயலாக்கியின் வெளியே நிலையை வைத்திருங்கள்

rmcp-v3.0.0 வெளியீட்டுக் குறிப்புகள் இவ்வாறு கூறுகின்றன: "ஒவ்வொரு
கோரிக்கைக்கும் RMCP புதிய handler-ஐ உருவாக்குகிறது; எனவே நிலைத்திருக்க வேண்டிய நிலை handler-க்கு வெளியே இருக்க வேண்டும்."
`StreamableHttpServerConfig` ஆவணங்களும், 2026-07-28 கோரிக்கைகள் "எப்போதும்
stateless முறையில் கையாளப்படுகின்றன" என்கின்றன; பழைய session அமைப்பு எதுவாக இருந்தாலும்
(`transport/streamable_http_server/tower.rs`, வரிகள் 227–230).

பாடம் 17-இன் server தனது கூடைகளை ஒரு `Store` (இல் வைத்திருக்கிறது;
`Arc<Mutex<HashMap>>`) சேவை factory-யில் ஒவ்வொரு handler-க்குள்ளும் அதன் நகலை உருவாக்குகிறது
(`replica_app` இல்
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

ஒவ்வொரு handle-மும் அதை உருவாக்கிய அழைப்பாளருடன் பிணைக்கப்பட்டுள்ளது. எனவே, replica-களுக்கிடையே நகரும் client ஒன்று
தனது கூடையையும் வைத்திருக்கும்; மற்ற அழைப்பாளர்களால் அதைப் பயன்படுத்த முடியாது.

## அடுக்கு மற்றும் extensions

Rust, [SDK பட்டியலில் Tier 1 ஆக உள்ளது](https://modelcontextprotocol.io/docs/sdk).
அந்த [SDK அடுக்குகள் பக்கம்](https://modelcontextprotocol.io/community/sdk-tiers)
Tier 1 SDK-கள் "சோதனைக்குரிய அம்சங்களைத் தவிர அனைத்து அம்சங்களையும் செயல்படுத்துகின்றன" என்றும்,
"நெறிமுறை extensions (Tasks மற்றும் MCP Apps போன்றவை) எந்த
அடுக்குக்கும் கட்டாயமில்லை" என்றும் கூறுகிறது. rmcp 3.12.1-இல் இந்த extension-க்கான வகைகள் உள்ளன; ஆனால் இந்தப் பாடம் அவற்றைச் சோதிப்பதில்லை. இந்த வழிகாட்டியை வைத்து Rust extension `io.modelcontextprotocol/tasks`
ஆதரவு இருப்பதாகக் கூற வேண்டாம்.
ஆதரவு இருப்பதாகக் கூற வேண்டாம்.

## பழைய peer பயிற்சியை இயக்கவும்

இந்த [Rust பழைய peer பயிற்சி](../solution/rust/README.md) பாடத்தின்
பழைய peer மற்றும் நவீன peer சோதனைகளை நிலைப்படுத்தப்பட்ட Python peer-களுக்கு எதிராக இயக்குகிறது. இதிலிருந்து/பழைய peer மற்றும் நவீன peer சோதனைகளை நிலைப்படுத்தப்பட்ட Python peer-களுக்கு எதிராக இயக்குகிறது. இதிலிருந்து
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`இயக்கவும்
`cargo test --locked` ; நான்கு binaries-இல் 13 சோதனைகள் வெற்றிபெறும் என எதிர்பார்க்கவும்.

அளவிடப்பட்ட தேர்வு அட்டவணையைச் சோதனைகள் உறுதிப்படுத்துவதுடன், மேலும் இதையும் காட்டுகின்றன:

- **`Discover`** பழைய peer-இன் பிழையைத் திருப்பி அனுப்புகிறது; அனுப்புவது
  `server/discover`மட்டுமே, எனவே அமைதியாக கீழ்நிலைப் பதிப்புக்கு ஒருபோதும் மாறாது.
- **`Auto`** அனுப்புகிறது `initialize` மேலும் 2025-11-25-ஐ இதற்காகத் தேர்ந்தெடுக்கிறது `-32601`,
  `-32602`, `-32000`, வெற்று HTTP 400 பதிலும் 10 விநாடிகள் மௌனமும். மேலும் அது
  fallback-ஆகப் பயன்படுத்துகிறது `-32010` ஆய்விலிருந்து. கடுமையான நவீன இணைமுனையுடன் ஒப்பிடும்போது, அது
  முடிகிறது `LegacyFallbackFailed` இரு பிழைகளுடனும்.
- பிறகு `Auto` fallback-க்கு மாறியதும், `initialize` க்கு நேரக்கெடு இல்லை; ஆகவே தொடக்கத்தை
  `tokio::time::timeout` இரு முறைகளிலும்.
- rmcp சரிபார்க்காது `structuredContent` உடன் ஒப்பிட்டு `outputSchema` இல் உள்ள
  கிளையன்ட்டில், ஆகவே பயிற்சியின் `try_tool` செய்கிறது

## ஒத்திசைவு சரிபார்ப்பை இயக்கவும்

Rust 1.100.1 மற்றும் Python 3.13.17-ஐப் பயன்படுத்தி `mcp==2.3.0`. இதிலிருந்து
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

எதிர்பார்ப்பு:

- **Cargo:** `4 passed` (அலகுச் சோதனைகள்) மற்றும் `2 passed` (`tests/wire.rs`).
- **நெறிமுறைச் சோதனை:** `Ran 5 tests` மற்றும் `OK`.
- **பரிமாற்றப் பதிவுச் சோதனை:** `Ran 1 test` மற்றும் `OK`. இந்தச் சோதனை ஒன்பது படிகளையும் மீண்டும் இயக்குகிறது
  பகிரப்பட்ட wire பதிவின்.

தேர்வு அட்டவணையின் ஒரு வரியை மீண்டும் உருவாக்க, எடுத்துக்காட்டை இயக்கவும் `lifecycle` ஒரு
முறையில் (`initialize`, `discover`, `auto`, அல்லது `auto-pinned`) மற்றும் ஒரு இணைமுனையுடன்:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

எதிர்பார்ப்பு `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. இதனுடன்
`discover`, எதிர்பார்க்கவும் `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` மற்றும் வெளியேறும் குறியீடு 1. நேரங்கள் மாறுபடலாம்.

HTTP இணைமுனைக்கு, தொடங்கவும் `http_peer.py` ஒரு முனையத்தில். அது அச்சிடுவது
`Serving http://127.0.0.1:<port>/mcp`. இரண்டாவது முனையத்தில், அந்த URL-ஐ வழங்கவும்:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

பாடம் 06 கிளையண்டின் smoke test-ஐ இயக்க,
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

எதிர்பார்ப்பு `1 passed` இலிருந்து `tests/smoke.rs`.

இந்தச் சரிபார்ப்புகள் கண்டறிதல், ஒவ்வொரு கோரிக்கைக்குமான envelope மற்றும் பதிப்பு பிழைகள்,
நிலையான கருவி வரிசையுடனான cache குறிப்புகள், இரண்டு பிரதிகளிலும் அழைப்பாளருடன் பிணைக்கப்பட்ட handle,
மேலும் உறையவைக்கப்பட்ட இணைமுனைகளுக்கு எதிரான lifecycle தேர்வு ஆகியவற்றை உள்ளடக்குகின்றன. இவை உள்ளடக்காதவை
MRTR `input_required` சுற்றுகள், `subscriptions/listen`, வளங்கள் அல்லது எந்தவொரு
நீட்டிப்பையும்.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->