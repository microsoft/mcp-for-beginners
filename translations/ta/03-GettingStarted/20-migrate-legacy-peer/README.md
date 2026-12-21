# நவம்பர் மாத peer-ஐ மாற்றி, எந்த நெறிமுறை இயங்கியது என்பதை நிரூபிக்கவும்

> இந்தப் பாடம் இலக்காகக் கொள்வது [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

SDK-ஐ மேம்படுத்தினால், உங்கள் இணைப்பு எந்த நெறிமுறையைப் பயன்படுத்துகிறது என்பது தெரியாது. ஒரு
2026-07-28-க்காக உருவாக்கப்பட்ட client, பழைய
server-உடன் 2025-11-25-ஐப் பயன்படுத்திப் பேசக்கூடும்; ஆனாலும் எந்தப் பிழையும் ஏற்படாது. இந்தப் பயிற்சியில், பழைய மற்றும் புதிய peer-களைச் சோதித்து, அனுமதி அளித்திருந்தால் மட்டுமே நவம்பர் திருத்தத்துக்குத் திரும்பி,
எந்தத் திருத்தம் இயங்கியது என்பதை நிரூபிக்கும் wire trace-ஐப் பதிவு செய்கிறீர்கள்
அதை நிரூபிக்கிறது.

இதை ஒரு தொலைபேசி அழைப்பாகக் கருதுங்கள்: முதலில், “புதிய
வழக்கில் பேசுவீர்களா?” என்று கேட்கிறீர்கள். அவர்கள் அதில் பதிலளித்தால், தொடர்ந்து பேசுகிறீர்கள். “ஆம், ஆனால் இந்தப் பதிப்புகள் மட்டுமே,”
என்று சொன்னால், அவற்றில் ஒன்றைத் தேர்ந்தெடுத்து புதிய வழக்கிலேயே தொடர்கிறீர்கள். அவர்கள்
குழம்பினாலோ பதிலளிக்காவிட்டாலோ, பழைய வழக்குக்கு மாறுகிறீர்கள்; ஆனால் அதற்கு அனுமதி
இருந்தால் மட்டுமே. “இந்த எண்ணுக்கு அழைக்க உங்களுக்கு அனுமதி இல்லை” என்று
சொன்னால், வழக்கை மாற்றுவதில்லை. அனுமதி பெறச் செல்கிறீர்கள்.

## கற்றல் நோக்கங்கள்

- wire வழியாக 2025-11-25 இணைப்பையும் 2026-07-28 இணைப்பையும் ஒப்பிடுங்கள்.
- இதைக் கொண்டு சோதித்து `server/discover` விவரக்குறிப்பு வரையறுக்கும் ஒவ்வொரு முடிவையும் கையாளுங்கள்.
- 2026-07-28 தேவைப்படும் client-ஐ, பழைய பதிப்புக்குத் தானாக மாறாமல், தெளிவாகப் பிழை தெரிவிக்கச் செய்யுங்கள்.
- அனுமதி தொடர்பான பிழைகளை fallback தர்க்கத்திலிருந்து விலக்கி வையுங்கள்.
- ஆதரிக்கப்படாத அம்சத்தையும் தோல்வியடைந்த அம்சத்தையும் வெவ்வேறாக அறிக்கையிடுங்கள்.
- Python, TypeScript, C ஆகியவற்றுக்கான மாற்ற வேறுபாட்டைக் கண்டறிந்து#, Java, Rust ஆகியவற்றுக்கும்,
  ஒவ்வொன்றையும் பொதுவான wire transcript ஒன்றுடன் ஒப்பிட்டுச் சரிபாருங்கள்.

## முன்தேவைகள்

முதலில் [நிலையற்ற கோரிக்கைகள் மற்றும் வெளிப்படையான handles](../17-stateless-core/README.md)
முடிக்கவும். இது `server/discover`ஐ அறிமுகப்படுத்துகிறது; ஒவ்வொரு கோரிக்கைக்கும் `_meta`உட்பட, பகிரப்பட்ட
wire transcript-ஐ இந்தப் பயிற்சி மீண்டும் பயன்படுத்துகிறது.

| மொழி | இயக்கச் சூழல் | நிலைப்படுத்தப்பட்ட SDK | வழிமுறைகள் |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python தீர்வு](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [TypeScript தீர்வு](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [C# தீர்வு](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Rust தீர்வு](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Java தீர்வு](solution/java/README.md) |

இந்தப் பயிற்சி இணையமின்றி இயங்கும். ஒவ்வொரு peer-உம் உள்ளூர் செயல்முறையாகும்; cloud வளங்களோ
சான்றுகளோ தேவையில்லை. முதன்மைப் பாதை Python; நிலைப்படுத்தப்பட்ட Python peer-கள்
இல் உள்ளவை [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) எல்லா மொழிகளுக்கும் சேவை செய்கின்றன. TypeScript,
C#, Rust, Java தீர்வுகள் தங்களின் SDK-ஐப் பயன்படுத்தி அதே peer-களை இயக்கி, தங்களுக்கான trace-ஐப்
பதிவு செய்கின்றன. Java SDK 2.2.0-இல் தானியங்கி fallback இல்லை; எனவே Java
தீர்வு, பழைய பதிப்புக்குத் திரும்புவதை வெளிப்படையான தேர்வாகச் செய்கிறது. ஒவ்வொரு மொழிக்கும் ஒரு
[மாற்ற வழிகாட்டி](#language-deltas)உம் உள்ளது. Go என்பது குறிப்புக்கான தகவல் மட்டுமே.

## திருத்தங்களுக்கு இடையில் என்ன மாறியது

இந்த [2026-07-28 மாற்றப் பதிவில்](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
நீக்கப்பட்டுள்ளன `initialize` handshake மற்றும் sessions (SEP-2575, SEP-2567)ஆகியவை. இவை
wire வழியாகக் காணக்கூடிய மாற்றங்கள்:

| | 2025-11-25 (முன்பு) | 2026-07-28 (பிறகு) |
| --- | --- | --- |
| தொடக்கம் | `initialize`, பின்னர் `notifications/initialized` | விருப்பத் தேர்வான `server/discover` சோதனை |
| பதிப்பு எங்கு உள்ளது | handshake-இல், ஒவ்வொரு இணைப்புக்கும் ஒருமுறை | இல் `_meta` ஒவ்வொரு கோரிக்கையிலும் |
| சேவையக அடையாளம் | `serverInfo` இல் உள்ள `initialize` முடிவு | `io.modelcontextprotocol/serverInfo` முடிவில் `_meta` |
| நிலை | ஒவ்வொரு இணைப்புக்கும் ஒரு session (`Mcp-Session-Id` HTTP-இல்) | எதுவுமில்லை; ஒவ்வொரு கோரிக்கையும் தனித்துச் செயல்படும் ([வாழ்க்கைச் சுழற்சி](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| முடிவுகள் | எளிய முடிவு object-கள் | கொண்டிருக்கும் `resultType`, எடுத்துக்காட்டாக `"complete"` (SEP-2322); பட்டியல் முடிவுகளிலும் `ttlMs` மற்றும் `cacheScope` (SEP-2549) |
| பதிப்பு பொருந்தாமை | சேவையகம் தனது பதிலைப் பயன்படுத்திப் பதிப்பைத் தேர்ந்தெடுக்கிறது | `-32022` `UnsupportedProtocolVersionError` உடன் `data.supported` ([பதிப்பு கட்டுப்பாடு](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

Python-இல், சேவையக மாற்றம் சிறியது. `MCPServer` மாற்றுகிறது `FastMCP`, அதே
செயல்முறை பழைய client-இன் handshake-ஐயும் ஏற்றுக்கொள்கிறது. அதனால்தான் ஒரே சேவையகம்
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py)முன்னைய trace-களையும் உருவாக்கியது
கீழே உள்ள பிந்தைய trace-களையும் உருவாக்கியது:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

பதிப்பு இறக்கங்களில் உள்ள சிக்கல் client மாற்றத்தில்தான் மறைந்திருக்கிறது. கையால் உருவாக்கப்பட்ட அடுக்குகள் இன்னும்
SDK 2.3.0-இல் 2025-11-25-ஐப் பயன்படுத்திப் பேசுகின்றன. `Client` இயல்பாகச் சோதிக்கிறது:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

இந்த [Python வழிகாட்டியில்](cards/python.md) முன்னும் பின்னும் உள்ள விவரங்கள்,
முறை அட்டவணை மற்றும் பதிவு செய்யப்பட்ட trace-களுடன் முழுமையாக உள்ளன.

## wire-ஐப் படியுங்கள்: முன்பு, பிறகு, மற்றும் fallback

இது பயிற்சிக்கான குறிப்புகளுடன் கூடிய transcript. இது ஏற்கெனவே commit செய்யப்பட்ட மூன்று
trace-களிலிருந்து [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces)உருவாக்கப்பட்டது. ஒவ்வொரு `→` அல்லது `←`
வரியும் ஒரு JSON-RPC செய்தியாகும்; அது சுருக்கப்பட்டு, புலங்கள் நீக்கப்பட்ட இடங்களில் `…` குறிப்புடன் காட்டப்பட்டுள்ளது.
`→` என்பது client-இலிருந்து server-க்குச் செல்லும் செய்தி; `←` என்பது server-இலிருந்து client-க்குச் செல்லும் செய்தி.

```text
# BEFORE: 2025-11-25 (before-2025-11-25.jsonl)
# [1] A handshake opens the connection. The version appears once, in params.
→ {"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"migration-lab","version":"1.0.0"}}}
# [2] The server fixes the version for the whole connection.
← {"jsonrpc":"2.0","id":1,"result":{"capabilities":{…},"protocolVersion":"2025-11-25","serverInfo":{"name":"modern-weather","version":"2.0.0"}}}
# [3] The client confirms. The connection is now the session.
→ {"jsonrpc":"2.0","method":"notifications/initialized"}
# [4] Later requests carry no version, so this line alone can't prove the era.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"}}}
# [5] No resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"}}}

# AFTER: 2026-07-28 (after-2026-07-28.jsonl), same server, Client(mode="auto")
# [6] No handshake. The probe carries its own _meta.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientInfo":{…},"io.modelcontextprotocol/clientCapabilities":{}}}}
# [7] A DiscoverResult: supportedVersions, cache hints, and serverInfo in _meta.
← {"jsonrpc":"2.0","id":1,"result":{"cacheScope":"private","capabilities":{…},"resultType":"complete","supportedVersions":["2026-07-28"],"ttlMs":0,"_meta":{"io.modelcontextprotocol/serverInfo":{…}}}}
# [8] Every request repeats the version, so every line is evidence.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [9] The same structuredContent, now with resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"resultType":"complete","structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"_meta":{…}}}

# FALLBACK: a frozen 2025-11-25 peer, legacy allowed (fallback-legacy-peer.jsonl)
# [10] The same probe goes out.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [11] The old server doesn't know the method.
← {"jsonrpc":"2.0","id":1,"error":{"code":-32601,"message":"Method not found"}}
# [12] The recorder writes why it fell back, then the handshake runs.
{"event":"fallback","reason":"server/discover failed with -32601 (Method not found)"}
→ {"jsonrpc":"2.0","id":2,"method":"initialize","params":{"protocolVersion":"2025-11-25",…}}
```

trace கோப்புகளில் `event` போன்ற பதிவுகளும் உள்ளன `probe` மற்றும் `negotiated`.
அவை wire செய்திகள் அல்ல; client-இன் குறிப்புகள். `prove_revision()` அவற்றைப் புறக்கணித்து,
செய்திகளை மட்டுமே வைத்து காலகட்டத்தைத் தீர்மானிக்கிறது.

> [!TIP]
> இந்தப் பதிவேடு வாசிப்பதற்கானது. இயந்திரத்தால் சரிபார்க்கப்படுவது
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) இல்
> நிலையற்ற மையப் பாடத்தில் உள்ளது. [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> இதனை எந்த மொழியின் சேவையகத்துடனும் மீண்டும் இயக்குகிறது; இதை
> [ஒவ்வொரு மொழியையும் ஒரே பதிவேட்டுடன் சரிபார்க்கவும்](#check-every-language-against-one-transcript).

## எப்போது மாற்று முறைக்குச் செல்ல வேண்டும் என்பதைத் தீர்மானிக்கவும்

இந்த [stdio பின்னோக்கி இணக்கத்தன்மை விதிகள்](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
இரு காலகட்டங்களையும் ஆதரிக்கும் கிளையன்ட் ஒன்றை **கண்டிப்பாக** முதலில் சோதிக்க வேண்டும் `server/discover`
வேறு எந்தக் கோரிக்கைக்கும் முன். சோதனையின் முடிவு காலகட்டத்தைத் தீர்மானிக்கிறது:

```mermaid
flowchart TD
    P["Send server/discover with _meta version 2026-07-28"] --> Q{"What came back?"}
    Q -->|DiscoverResult with a mutual version| M["Modern: use 2026-07-28"]
    Q -->|"-32022 with a supported list"| R{"Mutual modern version?"}
    R -->|Yes, first attempt| P
    R -->|No| N["Fail: no mutual version"]
    Q -->|"-32020 or -32021"| E["Fail: the modern peer refused"]
    Q -->|Permission error, HTTP 401 or 403| A["Fail: fix credentials, never downgrade"]
    Q -->|Any other error, a non-discover result, or stdio silence| L{"Legacy allowed?"}
    L -->|Yes| I["initialize at 2025-11-25"]
    L -->|No| D["Fail loudly: DowngradeRefusedError"]
    M --> T["Trace proves the revision"]
    I --> T
```

மாற்று முறைக்குச் செல்வது **கண்டிப்பாகக் கூடாது** ஒரு குறிப்பிட்ட பிழைக் குறியீட்டின் அடிப்படையில் அமையக்கூடாது; ஏனெனில் மரபுவழி
சேவையகங்கள் அறியாத முந்தைய`initialize` கோரிக்கைக்குப் பதிலளிக்கும்போது, செயலாக்கத்தால் வரையறுக்கப்பட்ட
பிழைகள் (பொதுவாக `-32601` அல்லது `-32602`) எதுவும் இல்லாமலும்
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### stdio முடிவுகள்

| சோதனை முடிவு | விவரக்குறிப்பு தீர்ப்பு | இந்த ஆய்வகத்தின் `negotiate()` | SDK 2.3.0 `mode="auto"` | சோதனை |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | நவீனமானது. இதிலிருந்து ஒரு பதிப்பைத் தேர்ந்தெடுக்கவும் `supportedVersions`. | நவீனமானது | நவீனமானது | `test_discover_success_runs_modern` |
| (b) `-32022` பரஸ்பரமாக ஆதரிக்கப்படும் பதிப்புடன் | நவீனமானது. பட்டியலிடப்பட்ட பதிப்பைப் பயன்படுத்தவும்; மாற்று முறைக்குச் செல்ல வேண்டாம். | அந்தப் பதிப்பில் ஒரு முறை மீண்டும் முயற்சிக்கிறது | ஒரு முறை மீண்டும் முயற்சிக்கிறது | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, பரஸ்பரப் பதிப்பு இல்லாவிட்டால் | நவீனமானது. மாற்று முறைக்குச் செல்ல வேண்டாம். | `NoMutualVersionError` | இது பிழையை எழுப்புகிறது `supported` நவீன பதிப்புகளை மட்டுமே பட்டியலிட்டால்; இல்லையெனில் மாற்று முறைக்குச் செல்கிறது | `test_no_mutual_version_never_falls_back` |
| `-32020` அல்லது `-32021` | அறியப்பட்ட நவீனப் பிழைகள், சேவையகம் நவீனமானது என்பதை அடையாளம் காட்டுகின்றன | `ModernPeerError` | மாற்று முறைக்குச் செல்கிறது | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, வேறொரு பிழை, அல்லது `DiscoverResult` | மரபுவழியானது. மாற்று முறைக்குச் செல்லவும். | அனுமதிக்கப்பட்டால் மட்டுமே மாற்று முறைக்குச் செல்கிறது | மாற்று முறைக்குச் செல்கிறது | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) காலக்கெடுவுக்குள் பதில் இல்லை | மரபுவழியானது. மாற்று முறைக்குச் செல்லவும். | அனுமதிக்கப்பட்டால் மட்டுமே மாற்று முறைக்குச் செல்கிறது; காலக்கெடுவை மாற்றியமைக்கலாம் | 10 விநாடிகளுக்குப் பிறகு மாற்று முறைக்குச் செல்கிறது | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| அனுமதி பிழை (`-32010`, இந்த ஆய்வகம் பயன்படுத்தும் செயலாக்கத்தால் வரையறுக்கப்பட்ட குறியீடு) | எழுத்துப்படி பார்த்தால், வேறு எந்தப் பிழையும் மரபுவழியானதைக் குறிக்கும் | `PermissionDeniedError`; ஒருபோதும் மாற்று முறைக்குச் செல்வதில்லை | மாற்று முறைக்குச் செல்கிறது | `test_permission_error_on_the_probe_never_falls_back` |

SDK நெடுவரிசை பெறப்பட்டது `negotiate_auto` இலிருந்து
`mcp/client/_probe.py` (L52-114). SDK, பரஸ்பரப் பதிப்பில் மீண்டும் முயற்சிக்கிறது `-32022` (L72-77)
மேலும் அனுப்புகிறது `initialize` மற்ற எல்லா JSON-RPC பிழைகளுக்கும் (L80-81)அதன் சோதனை
காலக்கெடு `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

அனுமதி வரிசை, விவரக்குறிப்பின் எழுத்துப்படியான விதியிலிருந்து இந்த ஆய்வகம் வேண்டுமென்றே விலகும் ஒரே இடமாகும்
விவரக்குறிப்பு. அந்த
[பதிப்பாக்கப் பக்கம்](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
அறியப்பட்ட நவீனப் பிழையைத் தவிர வேறு எதுவும் மரபுவழிச் சேவையகத்தைக் குறிக்கிறது என்று கூறுகிறது
அனுமதிப் பிழையை எந்தத் திசையிலும் ஆதாரமாகக் கருதாமல்
நிறுத்துகிறது. கிளையன்ட் இதை எப்போதும் திறந்த நிலையில் விடலாம்: நவீனத்தை மட்டுமே ஆதரிக்கும் கிளையன்ட் இங்கேயும் தோல்வியடையும்
எப்படியும்; மேலும் `initialize` அனுமதியின்றி அனுப்பப்படுவது
அனுமதிச் சிக்கலைச் சரிசெய்யாது.

### Streamable HTTP முடிவுகள்

HTTP-இல், இரு காலகட்டங்களையும் ஆதரிக்கும் கிளையன்ட் **செய்யலாம்** முதலில் நவீனக் கோரிக்கையை முயற்சிக்க. இல்
`400 Bad Request`, அது **கண்டிப்பாக** உள்ளடக்கத்தை ஆய்வு செய்ய வேண்டும்: அறியப்பட்ட நவீனப் பிழை
மீண்டும் முயற்சிக்க அல்லது கோரிக்கையைச் சரிசெய்ய வேண்டும் என்பதைக் குறிக்கும்; காலியான அல்லது அறியப்படாத உள்ளடக்கம் என்றால்
மாற்று முறைக்குச் செல்ல வேண்டும்
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| பதில் | இந்த ஆய்வகம் | சோதனை |
| --- | --- | --- |
| காலியான உள்ளடக்கத்துடன் 400 | மரபுவழி வேட்பாளர். அனுமதிக்கப்பட்டால் மட்டுமே மாற்று முறைக்குச் செல்கிறது. | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 அல்லது 403 | `PermissionDeniedError`, மரபுவழி முறை அனுமதிக்கப்பட்டிருந்தாலும் | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx, அல்லது காலக்கெடு முடிதல் | `PeerUnavailableError`. சேவைத் தடங்கல் என்பது காலகட்டத்துக்கான ஆதாரம் அல்ல. | கொள்கைக் குறியீட்டில் கையாளப்படுகிறது; உறையவைக்கப்பட்ட இணை இல்லை |

HTTP விதி என்பது `400` உள்ளடக்கங்களைப் பற்றியது. ஒரு `401` அல்லது `403` இதிலிருந்து வருகிறது
[அங்கீகாரம்](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
பதிப்பாக்கத்திலிருந்து அல்ல; எனவே, இந்த ஆய்வகம் அதை ஒருபோதும் காலகட்டத்திற்கான ஆதாரமாகக் கருதாது. TypeScript SDK-இன்
சோதனைக் கொள்கையும் இதே முடிவை எடுக்கிறது. SDK 2.3.0-இன் `mode="auto"` அவ்வாறு செய்வதில்லை: HTTP-இல்,
வெறும் 401 ஒன்று JSON-RPC பிழையாக மாறி, கிளையன்ட் முந்தைய பதிப்புக்குத் தரமிறங்குகிறது.
`test_sdk_auto_mode_downgrades_on_a_bare_401` அந்த நடத்தையைப் பதிவு செய்கிறது; இதனால் ஆய்வகம் ஏன் அதைச் சுற்றி ஒரு பாதுகாப்பு அடுக்கைச் சேர்க்கிறது என்பதை நீங்கள்
காணலாம்.

> [!IMPORTANT]
> காணாமற்போன டோக்கனால் ஏற்படும் தரமிறக்கம் உண்மையான சிக்கலை மறைக்கிறது. கிளையன்ட்
> 2025-11-25 இல் இணைகிறது; பின்னர் தோல்வியடைகிறது அல்லது குறைவான அம்சங்களுடன் இயங்குகிறது; ஆனால் யாரும் நற்சான்றுகளைச் சரிபார்ப்பதில்லை. அனுமதிப் பிழைகளை, காலகட்டத்தைப் பரிசீலிப்பதற்கு முன்பே
> எழுப்புங்கள்
> காலகட்டத்தை.

## அமைதியான தரமிறக்கத்தைத் தோல்வியடையச் செய்யுங்கள்

நவீனத்தை மட்டுமே ஆதரிக்கும் கிளையன்ட், மரபுவழிச் சேவையகத்துடன் பயன்படுத்தப்பட்டால் தோல்வியடையும் என்று விவரக்குறிப்பின் இணக்கத்தன்மை அட்டவணை கூறுகிறது; மேலும் கிளையன்ட்
தோல்வியடைவதற்கு முன் சோதிக்க வேண்டும் **கண்டிப்பாக** முதலில் சோதிக்க வேண்டும்; இதனால் அது
திட்டவட்டமாகத் தோல்வியடைந்து, பயனருக்குப் பயனுள்ள அடுத்த நடவடிக்கையைச் சுட்டும் பிழையை வெளிப்படுத்தும்
([பதிப்பாக்கம்](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
ஆய்வகம் இதை இரண்டு முறை உறுதிப்படுத்துகிறது:

1. **இணைக்கும் நேரத்தில்.** `negotiate(allow_legacy=False)` எழுப்புகிறது
   `DowngradeRefusedError` சோதனை மரபுவழி என்று கூறும்போது.
2. **தடமறிதலில் இருந்து.** `require_modern(records)` எழுப்புகிறது `SilentDowngradeError`
   வயரில் வெற்றிகரமான `server/discover` ஒவ்வொரு அடுத்தடுத்த
   கோரிக்கையும் கொண்டிருந்தது `2026-07-28` இல் `_meta`. இதை CI பாதுகாப்புச் சரிபார்ப்பாகப் பயன்படுத்தவும்.

`test_client_requiring_modern_fails_loudly_on_old_peer` இரண்டையும் உள்ளடக்குகிறது.
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` காட்டுகிறது
இரண்டாவது பாதுகாப்புச் சரிபார்ப்பு ஏன் முக்கியம் என்பதை: `Client(mode="2026-07-28")` சோதனை எதையும் அனுப்புவதில்லை; ஆகவே
பழைய இணை `tools/call` SDK பதிலை நிராகரிப்பதற்கு முன் இயக்குகிறது. தடமறிதல்
அழைப்பு இயக்கப்பட்டதைக் காட்டுகிறது; மேலும் `require_modern` அதைக் குறிக்கிறது.

## ஆதரிக்கப்படாதது என்பது தோல்வியடைந்தது அல்ல

ஒரு peer ஒரு திறனை அறிவிக்கவில்லை என்றாலோ, அல்லது ஒரு கருவியைப் பட்டியலிடவில்லை என்றாலோ, ஆய்வகம்
தெரிவிக்கிறது `unsupported` மற்றும் எதையும் அனுப்பாது. ஒரு `failed` விளைவு என்றால், கோரிக்கை அனுப்பப்பட்டு ஏதோ தவறு ஏற்பட்டுள்ளது என்பதாகும்: JSON-RPC பிழை,
அல்லது ஒரு முடிவு `isError`கருவியின்
ஐ மீறுகிறது. இவற்றுக்குத் தனித்தனி தீர்வுகள் தேவை. ஆதரிக்கப்படாதது `outputSchema`என்பது வேறு வழியைத் தேர்ந்தெடுக்க வேண்டும் என்பதாகும். தோல்வியடைந்தது என்பது விசாரிக்க வேண்டும் என்பதாகும்.
ஆதரிக்கப்படவில்லை என்றால் வேறு வழியைத் தேர்ந்தெடுக்கவும். தோல்வியடைந்தால் விசாரிக்கவும்.

கருவிகள் [விவரக்குறிப்பு](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
சேவையகங்கள் **கண்டிப்பாக** வெளியீட்டு
மற்றும் கிளையண்டுகள் **வேண்டும்** அவற்றைச் சரிபார்க்க வேண்டும் எனக் கூறுகிறது. SDK 2.3.0-இல் சரிபார்ப்பு
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) நடைபெறுகிறது; மேலும், "Invalid structured content returned by tool" என்ற பிழையை எழுப்புகிறது (L1154).
இரு காலகட்டங்களிலும், ஆய்வக அறிக்கை இதை `failed`எனக் குறிப்பிடுகிறது.

| நிகழ்வு | விளைவு | சோதனை |
| --- | --- | --- |
| `structuredContent` பொருந்துகிறது `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` மீறுகிறது `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| resources திறனில்லாத மரபுவழி இணைநிலை | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## மொழிகளுக்கிடையிலான வேறுபாடுகள்

ஒவ்வொரு SDK-யும் எங்காவது 2025-11-25-ஐ இயல்புநிலையாக வைத்திருக்கிறது; ஆகவே மேம்படுத்துவது மட்டும்
உங்களைப் பழைய திருத்தத்தில் வைத்திருக்கக்கூடும். எதை மாற்ற வேண்டும் என்பதை இந்த அட்டவணை காட்டுகிறது. ஒவ்வொரு அட்டையிலும்
விவரங்களும் மூலக் குறியீட்டு வரிகளும் உள்ளன.

| மொழி | முன்பு (பாணி) | பிறகு (2026-07-28) | தரமிறக்கல் பொறி | மூலம் | அட்டை |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` உடன் `mode="auto"` அல்லது `mode="2026-07-28"` | HTTP வழியாக, `mode="auto"` வெறும் 401 வந்தால் தரமிறக்குகிறது; பதிப்பைத் தெளிவாகக் குறிப்பிட்டால் probe அனுப்பாது | [v2-க்கு இடம்பெயர்தல்](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | Client, server மற்றும் core 2.4.0, மேலும் `@modelcontextprotocol/node` 2.1.2; `serveStdio()` அல்லது `createMcpHandler()` உடன் `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | இயல்புநிலை `connect()` இன்னும் 2025 handshake-ஐப் பயன்படுத்துகிறது | [2026-07-28 ஆதரவு](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | நிலையுள்ள HTTP; `ProtocolVersion` முந்தைய திருத்தத்திலேயே விடப்பட்டது | `ProtocolVersion = "2026-07-28"` சேவையகம் மற்றும் கிளையண்ட் விருப்பங்களில்; `WithHttpTransport(o => o.Stateless = true)` | பதிப்பு குறிப்பிடப்படாத கிளையண்ட் 5-வினாடிக்குப் பிறகு பின்னோக்கிச் செல்கிறது `DiscoverProbeTimeout`; குளிர் தொடக்கத்தில் இது தவறவிடப்படலாம் | [v2.0.0 வெளியீடு](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` மற்றும் `.client`மரபுவழி நிலையற்ற சேவையகம் உட்பட | `io.modelcontextprotocol.modern.server.McpServer` மற்றும் `.modern.client.McpClient`; Spring AI `protocol=MODERN` | மரபுவழி நிலையற்றது 2026-07-28 அல்ல; அமைப்பைச் செய்யாவிட்டால் Spring AI மரபுவழியிலேயே இருக்கும் | [v2.2.0 வெளியீடு](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` உடன் `ClientLifecycleMode::Discover` அல்லது `Auto`; `with_legacy_session_mode(false)` | `serve()` இன்னும் இயங்குகிறது `initialize` | [rmcp-v3.0.0 வெளியீடு](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

இந்தப் பாடத்திட்டத்தில் Go மற்றும் Ruby பாதைகள் இல்லை. இந்த
[Go மற்றும் Ruby குறிப்பு ஆவணங்கள்](cards/reference-go-ruby.md) Go 1.9.0-இன்
`StreamableHTTPOptions.Stateless` மற்றும் Ruby 1.13.0-இன் subscription bus-ஐ விவரிக்கின்றன.

> [!NOTE]
> வேறுபாடுகள் ஒவ்வொரு SDK-யின் குறியிடப்பட்ட வெளியீட்டுக் குறிப்புகள் மற்றும் மூலக் குறியீட்டிலிருந்து எடுக்கப்பட்டவை. கீழே உள்ள
> பொதுவான உரையாடல் பதிவு, 2026-12-04 அன்று எல்லா மொழிகளிலும் இயக்கப்பட்டது. ஒவ்வொரு அட்டையும்
> அதன் ஆசிரியர் இயக்கிய பிற துணுக்குகளைக் குறிப்பிடுகிறது.

### ஒவ்வொரு மொழியையும் ஒரே உரையாடல் பதிவைக் கொண்டு சரிபார்க்கவும்

ஒவ்வொரு மொழியின் நிலையற்ற core சேவையகமும் அதே ஒன்பது-படி உரையாடலை மீண்டும் இயக்குகிறது
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) உடன்
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py). ஒவ்வொன்றையும் இயக்கவும்
`03-GettingStarted/17-stateless-core/solution/<language>`:

| மொழி | கோப்புறை | உருவாக்கம் | உரையாடல் பதிவு சோதனை | இங்கே இயக்கவும் |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | ஆம்: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` பிறகு `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | ஆம்; stdio-வுக்கான மாற்றுவழியுடன் (கீழே காண்க) |
| C# | `dotnet` | `dotnet restore` பிறகு `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | ஆம்: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | ஆம்: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | ஆம்: `Ran 1 test`, `OK` |

கட்டளைகள் Windows பாதைகளைப் பயன்படுத்துகின்றன. macOS அல்லது Linux-இல், சாய்வுக்கோடுகளைப் பயன்படுத்தவும்.
மாதிரி CI, ஐந்து மொழிகளுக்கும் அதே உரையாடல் பதிவை இயக்குகிறது.

உரையாடல் பதிவு ஒரு SDK விலகலைக் கண்டறிந்தது. TypeScript SDK 2.4.0-இன் `serveStdio`
முதல் நவீன கோரிக்கைக்குப் பிறகு நெறிமுறைப் பதிப்பைச் சரிபார்ப்பதை நிறுத்துகிறது; ஆகவே
ஆதரிக்கப்படாத பதிப்பு சேவையகத்தை அடைந்தது; அதற்குப் பதிலாக `-32022`திரும்பவில்லை. இதற்கான
TypeScript தீர்வு, ஒவ்வொரு கோரிக்கைக்கும் பெயரிடப்பட்ட சரிபார்ப்பைச் சேர்க்கிறது. இதை
[TypeScript அட்டை](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
விளக்குகிறது.

இந்த [திறன் அட்டவணை](capability-matrix.md) ஒவ்வொரு அம்சத்திற்கும்
மொழிக்கும், அதை நிரூபிக்கும் சோதனையையும், ஆதரிக்கப்படாது என எதிர்பார்க்கப்படும் நிகழ்வுகளையும், ஒரு கலம் ஏன் UNVERIFIED எனக் குறிக்கப்பட்டுள்ளது என்பதையும்
பட்டியலிடுகிறது.

விருப்பத் தேர்வான [தேதியிட்ட தொலைநிலைப் பார்வை](remote-observations/README.md) இதை
ஏன் வேறுபடுத்திப் பார்க்க வேண்டும் என்பதைக் காட்டுகிறது: டிசம்பர் 5 அன்று Microsoft Learn நவீன discovery-ஐ மறுத்தது; தனியாகத் தேர்ந்தெடுக்கப்பட்ட மரபுவழி இணைப்பு 2025-06-18-ஐப் பயன்படுத்தியது.
பதிவுசெய்யப்பட்ட தரவுகள் பாடத்திட்டத்தின் ஜூலை இலக்கை மாற்றுவதில்லை. வழக்கமான ஆய்வகம் இணையமின்றியே இயங்கும்.
நிலையான ஆய்வகம் இணையமின்றியே இருக்கும்.

## அடுக்குகளும் கருவிகளும் வெவ்வேறு கேள்விகளுக்குப் பதிலளிக்கின்றன

- **SDK அடுக்குகள்.** இதில் [SDK பட்டியல்](https://modelcontextprotocol.io/docs/sdk),
  Rust மற்றும் Ruby Tier 1-லும், Java Tier 2-லும் உள்ளன. ஒரு அடுக்கு, நீட்டிப்புகளுக்கான
  ஆதரவை உறுதி செய்யாது: [SDK அடுக்குகள் பக்கம்](https://modelcontextprotocol.io/community/sdk-tiers)
  Tasks போன்ற நீட்டிப்புகள் "எந்த அடுக்குக்கும் கட்டாயமில்லை" எனக் கூறுகிறது.
- **மூன்று சரிபார்ப்புகள், மூன்று கேள்விகள்.** ஒரு package restore, "நிலையான
  பதிப்புகள் தீர்வாகின்றனவா?" என்பதற்குப் பதிலளிக்கிறது. ஒரு [Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  வெற்றி, "இந்தச் சேவையகம் இந்தக் கிளையண்டுக்கு பதிலளித்ததா?" என்பதற்குப் பதிலளிக்கிறது. வெற்றிகரமான
  [மேல்நிலை ஒத்திசைவு](https://github.com/modelcontextprotocol/conformance)
  நிகழ்வு, "அந்த நிகழ்வு எதிர்பார்ப்பதுபோல் சேவையகம் நடந்துகொள்கிறதா?" என்பதற்குப் பதிலளிக்கிறது.
  Conformance v0.1.16, 2026-07-28 திருத்தத்துக்கு முன்பாக 2026-03-27 அன்று வெளியிடப்பட்டது; ஆகவே நீங்கள் இலக்காகக் கொண்ட திருத்தத்தை அந்த நிகழ்வு உள்ளடக்குகிறதா என்பதைச் சரிபார்க்கவும்.
  இந்த மூன்றில் எதுவும் குறிப்பிட்ட இணைப்பு எந்தத் திருத்தத்தைப் பயன்படுத்தியது எனக் கூறாது.
  அதை trace காட்டும்.
  trace அதைக் காட்டும்.

## ஆய்வகத்தை இயக்கவும்

இதிலிருந்து [`solution/python`](solution/python/README.md), நிலையான SDK-ஐ நிறுவி
நவீன இணைநிலையையும், பின்னர் மரபுவழி இணைநிலையையும் முயற்சிக்கவும்:

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

எதிர்பார்க்கப்படும் வெளியீடு:

```text
Negotiated: modern 2026-07-28 (server/discover returned a DiscoverResult)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: ok - 0 resources
Trace proves: modern 2026-07-28 (server/discover succeeded and every later request carried 2026-07-28)

DowngradeRefusedError: server/discover failed with -32601 (Method not found). The peer may be a 2025-11-25 server, but this client requires 2026-07-28 and won't fall back to initialize.
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (server/discover failed with -32601 (Method not found))
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)
```

இரண்டாவது கட்டளை, திட்டமிட்டபடி, குறியீடு 1-உடன் முடிவடையும். கீழே உள்ள
[Python தீர்வு](solution/python/README.md) மற்ற இணைநிலைகளையும் பட்டியலிடுகிறது: அமைதியாக இருப்பது ஒன்று, குப்பைத் தரவை அனுப்புவது ஒன்று, அனுமதிப் பிழையுடன் மறுப்பது ஒன்று.
அனுமதிப் பிழையுடன் மறுக்கும் ஒன்று.

## சரிபார்க்கவும்

இதிலிருந்து `solution/python`, இயக்கவும்:

```powershell
python -W error -m unittest -v test_migration
```

எதிர்பார்க்கவும் `Ran 25 tests` மற்றும் `OK`. சோதனைத் தொகுப்புக்கு இணையம் தேவையில்லை; அமைதியான இணைநிலைக்காகக் காத்திருக்கும் சோதனைகள் தூங்குவதற்குப் பதிலாக 0.5-வினாடி காலக்கெடுவில் வெற்றிபெறும். அது
மேலும் இவற்றையும் சரிபார்க்கிறது:
இதையும் சரிபார்க்கிறது:

- சேமிக்கப்பட்ட முன், பின், மற்றும் பின்னோக்கிச் செல்லும் trace-கள் 2025-11-25,
  2026-07-28, மற்றும் திட்டமிட்ட பின்னோக்கிச் செல்லுதலை நிரூபிக்கின்றன; புதிய capture அவற்றுடன் பொருந்துகிறது
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0, ஒரு `x-mcp-header` குறிப்புரையை `float` கருவியைப் பதிவு செய்யும்போது
  அளவுருவில் (`test_x_mcp_header_is_validated_at_registration`).
  நிராகரிக்கிறது [கருவிகள் விவரக்குறிப்பு](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  இந்தக் குறிப்புரையை முழு எண், சரம், மற்றும் பூலியன் அளவுருக்களில் மட்டுமே அனுமதிக்கிறது.

இந்த [Python தீர்வு README](solution/python/README.md#verify) அனைத்து 25
சோதனைகளும் எதை நிரூபிக்கின்றன எனக் குறிப்பிடுகிறது.

## மூலத் தகவல்

- விவரக்குறிப்பு 2026-07-28:
  [stdio பின்னோக்கி இணக்கத்தன்மை](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [Streamable HTTP பின்னோக்கி இணக்கத்தன்மை](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [பதிப்பாக்கம்](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [வாழ்க்கைச் சுழற்சி](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [கருவிகள்](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  மற்றும் [மாற்றப் பதிவு](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`, மேலும்
  `src/mcp/server/mcpserver/tools/base.py`.
  [v2.3.0 வெளியீட்டுக் குறிப்புகள்](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  பதிவு செய்யும் நேரத்திலான `x-mcp-header` சரிபார்ப்பை விவரிக்கின்றன (#3620).
- TypeScript, C#, Java, Rust, Go, மற்றும் Ruby மூலக் குறியீடுகள் ஒவ்வொரு
  [அட்டையிலும்](#language-deltas).
- உறையவைக்கப்பட்ட இணைநிலைகள் `solution/python` அவற்றின் wire bytes-க்காக நிலையான நூலகத்தை மட்டுமே பயன்படுத்துகின்றன; எனவே
  SDK மேம்படுத்தல் அவை அனுப்பும் தரவை மாற்ற முடியாது.

திரும்பிச் செல்லவும்: [தொகுதி கற்றல் பாதை.](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->