# నవంబర్ పీర్‌ను మైగ్రేట్ చేసి, ఏ ప్రోటోకాల్ నడిచిందో నిరూపించండి

> ఈ పాఠం లక్ష్యంగా పెట్టుకున్నది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

SDKను అప్‌గ్రేడ్ చేయడం వల్ల మీ కనెక్షన్ ఏ ప్రోటోకాల్‌ను ఉపయోగిస్తుందో తెలియదు. ఒక
2026-07-28 కోసం నిర్మించిన క్లయింట్, పాత
సర్వర్‌తో 2025-11-25లోనే మాట్లాడవచ్చు; అయినా ఎలాంటి వైఫల్యం ఉండకపోవచ్చు. ఈ ప్రయోగశాలలో, మీరు పాత, కొత్త పీర్‌లను పరీక్షించి, అనుమతించినప్పుడే
నవంబర్ సంచికకు తిరిగి వెళ్లి, ఏ సంచిక నడిచిందో నిరూపించే వైర్ ట్రేస్‌ను
నమోదు చేస్తారు.

దీన్ని, “మీరు కొత్త మాండలికం మాట్లాడగలరా?” అని అడగడంతో మొదలయ్యే ఫోన్ కాల్‌లా భావించండి.
వారు కొత్త మాండలికంలో సమాధానమిస్తే, మీరు కొనసాగించండి. “అవును, కానీ ఈ
సంస్కరణలు మాత్రమే” అని చెబితే, వాటిలో ఒకదాన్ని ఎంచుకుని కొత్త మాండలికాన్నే కొనసాగించండి. వారు
గందరగోళపడినా లేదా సమాధానమివ్వకపోయినా, అనుమతి ఉన్నప్పుడే పాత మాండలికానికి
మారండి. “ఈ నంబర్‌కు కాల్ చేయడానికి మీకు అనుమతి లేదు” అని వారు చెబితే, మీరు
మాండలికాన్ని మార్చకూడదు. వెళ్లి అనుమతి పొందండి.

## నేర్చుకోవాల్సిన లక్ష్యాలు

- వైర్‌లో 2025-11-25 కనెక్షన్‌ను 2026-07-28 కనెక్షన్‌తో పోల్చండి.
- దీనితో పరీక్షించి `server/discover` స్పెసిఫికేషన్ నిర్వచించిన ప్రతి ఫలితాన్నీ నిర్వహించండి.
- 2026-07-28 అవసరమైన క్లయింట్‌ను, పాత సంస్కరణకు మారకుండా, స్పష్టంగా విఫలమయ్యేలా చేయండి.
- అనుమతి లోపాలను మీ fallback లాజిక్‌కు దూరంగా ఉంచండి.
- మద్దతు లేని ఫీచర్‌ను, విఫలమైన ఫీచర్‌ నుంచి వేరుగా నివేదించండి.
- Python, TypeScript, C కోసం మైగ్రేషన్‌లోని మార్పులను కనుగొని#, Java, Rust‌లతో సహా,
  ప్రతి దాన్నీ ఒకే వైర్ ట్రాన్స్‌క్రిప్ట్‌తో సరిపోల్చండి.

## ముందస్తు అవసరాలు

ముందుగా [స్టేట్‌లెస్ అభ్యర్థనలు మరియు స్పష్టమైన హ్యాండిళ్లు](../17-stateless-core/README.md)
పూర్తి చేయండి. ఇది పరిచయం చేస్తుంది `server/discover`, ప్రతి అభ్యర్థనకు సంబంధించిన `_meta`, అలాగే పంచుకున్న
వైర్ ట్రాన్స్‌క్రిప్ట్‌ను; ఈ ప్రయోగశాల దాన్నే తిరిగి ఉపయోగిస్తుంది.

| భాష | రన్‌టైమ్ | పిన్ చేసిన SDK | సూచనలు |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python పరిష్కారం](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [TypeScript పరిష్కారం](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [C# పరిష్కారం](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Rust పరిష్కారం](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Java పరిష్కారం](solution/java/README.md) |

ఈ ప్రయోగశాల ఆఫ్‌లైన్‌లో నడుస్తుంది. ప్రతి పీర్ స్థానిక ప్రాసెస్; క్లౌడ్ వనరులు లేదా
ఆధారాలు అవసరం లేదు. ప్రధాన మార్గం Python; నిల్వ చేసిన Python పీర్‌లు
లోని [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) అన్ని భాషలకు సేవలు అందిస్తాయి. TypeScript,
C#, Rust, Java పరిష్కారాలు తమతమ SDKలతో అదే పీర్‌లను నడిపి, తమ ట్రేస్‌లను
నమోదు చేస్తాయి. Java SDK 2.2.0లో ఆటోమేటిక్ fallback లేదు; అందువల్ల Java
పరిష్కారం downgrade‌ను స్పష్టమైన ఎంపికగా చేస్తుంది. ప్రతి భాషకు ఒక
[మైగ్రేషన్ కార్డ్](#language-deltas)కూడా ఉంటుంది. Go కేవలం సూచన గమనిక మాత్రమే.

## సంస్కరణల మధ్య ఏమి మారింది

ది [2026-07-28 మార్పుల జాబితా](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
తొలగిస్తుంది `initialize` handshake మరియు sessions‌ను (SEP-2575, SEP-2567). ఈ
వరుసల్లో వైర్‌పై కనిపించే మార్పులు ఉన్నాయి:

| | 2025-11-25 (ముందు) | 2026-07-28 (తర్వాత) |
| --- | --- | --- |
| ప్రారంభం | `initialize`, ఆపై `notifications/initialized` | ఐచ్ఛిక `server/discover` పరీక్ష |
| సంస్కరణ ఎక్కడ ఉంటుంది | handshake‌లో, ప్రతి కనెక్షన్‌కు ఒకసారి | లో `_meta` ప్రతి అభ్యర్థనపై |
| సర్వర్ గుర్తింపు | `serverInfo` లోని `initialize` ఫలితం | `io.modelcontextprotocol/serverInfo` ఫలితంలో `_meta` |
| స్థితి | ప్రతి కనెక్షన్‌కు ఒక సెషన్ (`Mcp-Session-Id` HTTPపై) | ఏదీ లేదు; ప్రతి అభ్యర్థన విడిగా ఉంటుంది ([లైఫ్‌సైకిల్](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| ఫలితాలు | సాధారణ ఫలిత ఆబ్జెక్టులు | కలిగి ఉంటాయి `resultType`, ఉదాహరణకు `"complete"` (SEP-2322); జాబితా ఫలితాల్లో కూడా ఉంటాయి `ttlMs` మరియు `cacheScope` (SEP-2549) |
| సంస్కరణ సరిపోలకపోవడం | సర్వర్ తన ప్రత్యుత్తరంలో ఒక సంస్కరణను ఎంచుకుంటుంది | `-32022` `UnsupportedProtocolVersionError` తో `data.supported` ([సంస్కరణ నిర్వహణ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

Pythonలో సర్వర్ మార్పు చిన్నదే. `MCPServer` దాని స్థానంలో ఉంటుంది `FastMCP`, అదే
ప్రాసెస్ పాత క్లయింట్‌ యొక్క handshake‌నూ ఇంకా అంగీకరిస్తుంది. అందుకే ఒకే సర్వర్,
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py)కు ముందు మరియు తర్వాతి ట్రేస్‌లను
క్రింద రూపొందించింది:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

క్లయింట్ మార్పులోనే downgrade‌లు దాగి ఉంటాయి. స్వయంగా నిర్మించిన లేయర్లు ఇప్పటికీ
SDK 2.3.0లో 2025-11-25 ప్రోటోకాల్‌నే ఉపయోగిస్తాయి. `Client` డిఫాల్ట్‌గా పరీక్షిస్తుంది:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

ఈ [Python కార్డ్](cards/python.md) ముందు, తర్వాత రెండింటినీ పూర్తిగా చూపుతుంది; అందులో
మోడ్ పట్టిక, నమోదు చేసిన ట్రేస్‌లు ఉన్నాయి.

## వైర్‌ను చదవండి: ముందు, తర్వాత, fallback

ఇది వ్యాఖ్యలతో కూడిన ప్రయోగశాల ట్రాన్స్‌క్రిప్ట్. ఇది కమిట్ చేసిన మూడు
ట్రేస్‌ల నుంచి [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces)తయారైంది. ప్రతి `→` లేదా `←`
వరుస ఒక JSON-RPC సందేశం; సంక్షిప్తీకరించబడింది, మరియు `…` తొలగించిన ఫీల్డ్‌లు ఎక్కడున్నాయో సూచిస్తుంది.
`→` క్లయింట్ నుంచి సర్వర్‌కు వెళ్తుంది; `←` సర్వర్ నుంచి క్లయింట్‌కు వెళ్తుంది.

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

ట్రేస్ ఫైళ్లలో `event` వంటి రికార్డులూ ఉంటాయి `probe` మరియు `negotiated`.
అవి వైర్ సందేశాలు కావు; క్లయింట్ గమనికలు. `prove_revision()` వాటిని పట్టించుకోకుండా
సందేశాలను మాత్రమే చూసి కాలాన్ని నిర్ణయిస్తుంది.

> [!TIP]
> ఈ ట్రాన్స్‌క్రిప్ట్ చదవడానికి ఉద్దేశించినది. యంత్రంతో ధృవీకరించినది
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) లో
> స్టేట్‌లెస్ కోర్ పాఠంలో ఉంది. [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> ఏ భాష సర్వర్‌పైనైనా దీన్ని మళ్లీ నడుపుతుంది; ఇది ఇక్కడ చూపిన విధానం
> [ప్రతి భాషనూ ఒకే ట్రాన్స్‌క్రిప్ట్‌తో తనిఖీ చేయండి](#check-every-language-against-one-transcript).

## ఎప్పుడు fallback చేయాలో నిర్ణయించండి

ది [stdio వెనుకబడిన సంస్కరణల అనుకూలత నియమాలు](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
రెండు కాలాలకూ మద్దతిచ్చే క్లయింట్ **చేయాలి** దీనితో పరీక్షించాలి `server/discover`
ఇతర అభ్యర్థన ఏదీ పంపకముందే. ఫలితమే ఏ కాలాన్ని ఉపయోగించాలో నిర్ణయిస్తుంది:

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

Fallback **చేయకూడదు** ఒక నిర్దిష్ట ఎర్రర్ కోడ్‌పై ఆధారపడాలి; ఎందుకంటే పాత
సర్వర్లు తెలియని pre-`initialize` అభ్యర్థనకు “అమలు నిర్వచించిన
ఎర్రర్‌లతో” (సాధారణంగా `-32601` లేదా `-32602`) “అస్సలు స్పందించకపోవడం” ద్వారా సమాధానమిస్తాయి
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### stdio ఫలితాలు

| పరీక్ష ఫలితం | స్పెసిఫికేషన్ నిర్ణయం | ఈ ప్రయోగశాలలోని `negotiate()` | SDK 2.3.0 `mode="auto"` | పరీక్ష |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | ఆధునికది. ఒక సంస్కరణను ఎంచుకోండి `supportedVersions`. | ఆధునికం | ఆధునికం | `test_discover_success_runs_modern` |
| (b) `-32022` పరస్పరంగా మద్దతున్న సంస్కరణతో | ఆధునికది. జాబితాలో ఉన్న సంస్కరణను ఉపయోగించండి; fallback చేయవద్దు. | ఆ సంస్కరణలో ఒకసారి మళ్లీ ప్రయత్నిస్తుంది | ఒకసారి మళ్లీ ప్రయత్నిస్తుంది | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, పరస్పర సంస్కరణ లేదు | ఆధునికది. Fallback చేయవద్దు. | `NoMutualVersionError` | ఎగరేస్తుంది, ఒకవేళ `supported` ఆధునిక సంస్కరణలనే జాబితా చేస్తే; లేకపోతే fallback చేస్తుంది | `test_no_mutual_version_never_falls_back` |
| `-32020` లేదా `-32021` | గుర్తించిన ఆధునిక ఎర్రర్లు, సర్వర్ ఆధునికమైనదని తెలియజేస్తాయి | `ModernPeerError` | Fallback చేస్తుంది | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, మరో ఎర్రర్, లేదా `DiscoverResult` | పాతది. Fallback చేయండి. | అనుమతిస్తేనే fallback చేస్తుంది | Fallback చేస్తుంది | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) టైమ్‌అవుట్ వ్యవధిలో ప్రత్యుత్తరం రాదు | పాతది. Fallback చేయండి. | అనుమతిస్తేనే fallback చేస్తుంది; టైమ్‌అవుట్‌ను మార్చి పరీక్షించవచ్చు | 10 సెకన్ల తర్వాత fallback చేస్తుంది | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| అనుమతి ఎర్రర్ (`-32010`, ఈ ప్రయోగశాల ఉపయోగించే అమలు నిర్వచించిన కోడ్) | అక్షరార్థంగా, “మిగిలిన ఏ ఎర్రర్ అయినా”; కాబట్టి పాతది | `PermissionDeniedError`; ఎప్పుడూ fallback చేయదు | Fallback చేస్తుంది | `test_permission_error_on_the_probe_never_falls_back` |

SDK కాలమ్ తీసుకున్నది `negotiate_auto` లోని
`mcp/client/_probe.py` (L52-114). SDK పరస్పరంగా మద్దతున్న `-32022` (L72-77)
సంస్కరణలో మళ్లీ ప్రయత్నించి, `initialize` మిగతా ప్రతి JSON-RPC ఎర్రర్‌కూ పంపుతుంది (L80-81). దాని పరీక్ష
టైమ్‌అవుట్ `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

అనుమతి వరుస అనేది స్పెసిఫికేషన్ అక్షరార్థం నుంచి ఈ ప్రయోగశాల ఉద్దేశపూర్వకంగా చేసిన ఒక్క మార్పు.
ది
[సంస్కరణ నిర్వహణ పేజీ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
గుర్తించిన ఆధునిక ఎర్రర్ కాకుండా మిగిలినదేదైనా “పాత
సర్వర్‌ను గుర్తిస్తుంది” అని చెబుతుంది. ప్రయోగశాల మాత్రం అనుమతి ఎర్రర్‌ను ఏ వైపుకూ
ఆధారంగా పరిగణించకుండా ఆగిపోతుంది. క్లయింట్ ఎప్పుడైనా ఇలా చేయవచ్చు: ఆధునిక సంస్కరణ మాత్రమే అవసరమయ్యే క్లయింట్ ఇక్కడ
ఏమైనప్పటికీ విఫలమవుతుంది; అనుమతి లేకుండా పంపిన `initialize` దీని
అనుమతి సమస్యను పరిష్కరించదు.

### Streamable HTTP ఫలితాలు

HTTPపై, రెండు కాలాలకూ మద్దతిచ్చే క్లయింట్ **చేయవచ్చు** ముందుగా ఆధునిక అభ్యర్థనను ప్రయత్నించవచ్చు. అయితే
`400 Bad Request`పై **చేయాలి** బాడీని పరిశీలించాలి: గుర్తிக்கப்பட்ட আধునిక ఎర్రర్
అంటే అభ్యర్థనను మళ్లీ ప్రయత్నించాలి లేదా సరిచేయాలి; ఖాళీ లేదా గుర్తించని బాడీ అంటే
fallback చేయాలి
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| ప్రత్యుత్తరం | ఈ ప్రయోగశாலை | పరీక్ష |
| --- | --- | --- |
| 400; ఖాళీ బాడీతో | పాతదై ఉండవచ్చు. అనుమతిస్తేనే fallback చేస్తుంది. | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 లేదా 403 | `PermissionDeniedError`, పాత సంస్కరణకు అనుమతి ఉన్నప్పటికీ | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx, లేదా టైమ్‌అవుట్ | `PeerUnavailableError`. సేవ నిలిచిపోవడం అనేది కాలానికి ఆధారం కాదు. | పాలసీ కోడ్‌లో కవర్ చేయబడింది; నిల్వ చేసిన పీర్ లేదు |

HTTP నియమం `400` బాడీల గురించే. ఒక `401` లేదా `403` వస్తుంది
[ఆథరైజేషన్‌ నుంచి](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
సంస్కరణ నిర్వహణ నుంచి కాదు; అందువల్ల ప్రయోగశాల దాన్ని కాలానికి సంకేతంగా ఎప్పుడూ పరిగణించదు. TypeScript SDK యొక్క
పరీక్ష విధానం కూడా ఇదే నిర్ణయం తీసుకుంటుంది. SDK 2.3.0 యొక్క `mode="auto"` అలా చేయదు: HTTPపై,
సాధారణ 401 JSON-RPC ఎర్రర్‌గా మారి, క్లయింట్ పాత సంస్కరణకు దిగజారుతుంది.
`test_sdk_auto_mode_downgrades_on_a_bare_401` ఆ ప్రవర్తనను నమోదు చేస్తుంది, తద్వారా
ప్రయోగశాల దాని చుట్టూ ఎందుకు రక్షణ పొర వేస్తుందో మీరు చూడవచ్చు.

> [!IMPORTANT]
> టోకెన్ లేకపోవడం వల్ల జరిగే downgrade అసలు సమస్యను దాచేస్తుంది. క్లయింట్
> 2025-11-25లో కనెక్ట్ అయి, తర్వాత విఫలమవుతుంది లేదా తక్కువ ఫీచర్లతో పనిచేస్తుంది; అయినా
> ఎవరూ ఆధారాలను పరిశీలించరు. కాలాన్ని పరిగణించే ముందు అనుమతి ఎర్రర్లను
> లేవనెత్తండి.

## నిశ్శబ్దంగా జరిగే downgrade‌ను విఫలమయ్యేలా చేయండి

స్పెసిఫికేషన్ అనుకూలత పట్టిక ప్రకారం, ఆధునిక సంస్కరణ మాత్రమే ఉపయోగించే క్లయింట్ పాత
సర్వర్‌తో విఫలమవుతుంది; అలాగే క్లయింట్ **చేయాలి** ముందే పరీక్షించి, అది
నిర్దిష్టంగా విఫలమయ్యేలా, “వినియోగదారునికి చర్య తీసుకోదగిన ఎర్రర్‌ను చూపించేలా”
([సంస్కరణ నిర్వహణ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
ఈ ప్రయోగశాల దీన్ని రెండు విధాలుగా అమలు చేస్తుంది:

1. **కనెక్ట్ అయ్యే సమయంలో.** `negotiate(allow_legacy=False)` లేవనెత్తుతుంది
   `DowngradeRefusedError` పరీక్ష ఫలితం పాతదని చెబితే.
2. **ట్రేస్ నుంచి.** `require_modern(records)` లేవనెత్తుతుంది `SilentDowngradeError`
   వైర్‌లో విజయవంతమైన `server/discover` మరియు ఆ తర్వాతి ప్రతి
   అభ్యర్థనలోనూ `2026-07-28` ఉన్నట్లు కనిపించకపోతే `_meta`లో. దీన్ని CI గార్డ్‌గా ఉపయోగించండి.

`test_client_requiring_modern_fails_loudly_on_old_peer` రెండింటినీ కవర్ చేస్తుంది.
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` చూపిస్తుంది
రెండో గార్డ్ ఎందుకు ముఖ్యమో: `Client(mode="2026-07-28")` పరీక్ష పంపదు; అందువల్ల
పాత పీర్, SDK ప్రత్యుత్తరాన్ని తిరస్కరించేలోపే `tools/call` అమలు చేస్తుంది. ట్రేస్
కాల్ అమలైందని చూపుతుంది; `require_modern` దాన్ని గుర్తిస్తుంది.

## మద్దతు లేనిది అంటే విఫలమైందని కాదు

పీర్ ఏదైనా సామర్థ్యాన్ని ప్రకటించకపోయినా, లేదా సాధనాన్ని జాబితా చేయకపోయినా, ప్రయోగశాల
నివేదికలు `unsupported` మరియు ఏమీ పంపదు. ఒక `failed` ఫలితం అంటే అభ్యర్థన
పంపబడింది, కానీ ఏదో విఫలమైంది: JSON-RPC లోపం, `isError`, లేదా అలాంటి ఫలితం
సాధనం యొక్క `outputSchema`. ఈ రెండింటికి వేర్వేరు పరిష్కారాలు అవసరం. మద్దతు లేనిది
అంటే మరో మార్గాన్ని ఎంచుకోవాలి. విఫలమైతే కారణాన్ని పరిశోధించాలి.

ఈ [సాధనాల స్పెసిఫికేషన్](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
సర్వర్లు **తప్పనిసరిగా** అవుట్‌పుట్‌కు అనుగుణంగా ఉండే నిర్మాణాత్మక ఫలితాలను
తిరిగి ఇవ్వాలని చెబుతుంది; క్లయింట్లు వాటిని **తప్పక** ధృవీకరించాలని సూచిస్తుంది. SDK 2.3.0 వాటిని ఈ పంక్తిలో ధృవీకరిస్తుంది
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) మరియు "సాధనం చెల్లని నిర్మాణాత్మక కంటెంట్‌ను తిరిగి ఇచ్చింది" అనే లోపాన్ని చూపిస్తుంది (L1154).
ప్రయోగశాల దీన్ని ఇలా నివేదిస్తుంది `failed`, రెండు కాలాల్లోనూ.

| కేసు | ఫలితం | పరీక్ష |
| --- | --- | --- |
| `structuredContent` సరిపోతుంది `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` విఫలమవుతుంది `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| resources సామర్థ్యం లేని లెగసీ పీర్ | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## భాషల మధ్య తేడాలు

ప్రతి SDKలోనూ ఎక్కడో ఒకచోట 2025-11-25 డిఫాల్ట్‌గా ఉంటుంది, కాబట్టి అప్‌గ్రేడ్ చేసినంత మాత్రాన
మీరు పాత రివిజన్‌లోనే ఉండిపోవచ్చు. ఏది మార్చాలో ఈ పట్టిక చూపిస్తుంది. ప్రతి కార్డులో
వివరాలు, సోర్స్ పంక్తులు ఉన్నాయి.

| భాష | ముందు (2025-11-25 శైలి) | తర్వాత (2026-07-28) | డౌన్‌గ్రేడ్ ఉచ్చు | మూలం | కార్డు |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` తో `mode="auto"` లేదా `mode="2026-07-28"` | HTTP ద్వారా, `mode="auto"` సాదా 401 వచ్చినప్పుడు డౌన్‌గ్రేడ్ అవుతుంది; పిన్ చేస్తే ప్రోబ్ పంపదు | [v2కి మారడం](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | క్లయింట్, సర్వర్, కోర్ 2.4.0తో పాటు `@modelcontextprotocol/node` 2.1.2; `serveStdio()` లేదా `createMcpHandler()` తో `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | డిఫాల్ట్ `connect()` ఇప్పటికీ 2025 హ్యాండ్‌షేక్‌నే ఉపయోగిస్తుంది | [2026-07-28కి మద్దతు](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | స్టేట్‌ఫుల్ HTTP; `ProtocolVersion` మునుపటి రివిజన్‌లోనే ఉంది | `ProtocolVersion = "2026-07-28"` సర్వర్, క్లయింట్ ఎంపికల్లో; `WithHttpTransport(o => o.Stateless = true)` | పిన్ చేయని క్లయింట్ 5 సెకన్ల తర్వాత ఫాల్‌బ్యాక్ అవుతుంది `DiscoverProbeTimeout`, చల్లని ప్రారంభంలో ఇది తప్పిపోవచ్చు | [v2.0.0 విడుదల](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` మరియు `.client`, లెగసీ స్టేట్‌లెస్ సర్వర్‌తో సహా | `io.modelcontextprotocol.modern.server.McpServer` మరియు `.modern.client.McpClient`; Spring AI `protocol=MODERN` | లెగసీ స్టేట్‌లెస్ విధానం 2026-07-28 కాదు; సెట్టింగ్ లేకుండా Spring AI లెగసీగానే ఉంటుంది | [v2.2.0 విడుదల](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` తో `ClientLifecycleMode::Discover` లేదా `Auto`; `with_legacy_session_mode(false)` | `serve()` ఇప్పటికీ నడుస్తుంది `initialize` | [rmcp-v3.0.0 విడుదల](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

ఈ కోర్సులో Go, Ruby ట్రాక్‌లు లేవు. ఈ
[Go, Ruby సూచన గమనికలు](cards/reference-go-ruby.md) Go 1.9.0 యొక్క
`StreamableHTTPOptions.Stateless` మరియు Ruby 1.13.0 యొక్క subscription bus గురించి వివరిస్తాయి.

> [!NOTE]
> తేడాలకు సంబంధించిన వరుసలు ప్రతి SDK యొక్క ట్యాగ్ చేసిన విడుదల గమనికలు, సోర్స్ నుంచి తీసుకున్నవి. దిగువన ఉన్న
> ఉమ్మడి ట్రాన్స్‌క్రిప్ట్‌ను 2026-12-04న ప్రతి భాషలో అమలు చేశాం. ప్రతి కార్డు
> దాని రచయిత పరీక్షించిన ఇతర స్నిపెట్‌లను తెలియజేస్తుంది.

### ప్రతి భాషను ఒకే ట్రాన్స్‌క్రిప్ట్‌తో తనిఖీ చేయండి

ప్రతి భాషలోని స్టేట్‌లెస్ కోర్ సర్వర్ అదే తొమ్మిది దశల
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) తో
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)ట్రాన్స్‌క్రిప్ట్‌ను మళ్లీ అమలు చేస్తుంది. ప్రతి దాన్ని ఈ విధంగా అమలు చేయండి
`03-GettingStarted/17-stateless-core/solution/<language>`:

| భాష | ఫోల్డర్ | బిల్డ్ | ట్రాన్స్‌క్రిప్ట్ పరీక్ష | ఇక్కడ అమలు చేయండి |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | అవును: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` తర్వాత `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | అవును, stdio ప్రత్యామ్నాయ మార్గంతో (కింద చూడండి) |
| C# | `dotnet` | `dotnet restore` తర్వాత `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | అవును: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | అవును: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | అవును: `Ran 1 test`, `OK` |

కమాండ్‌లలో Windows మార్గాలు ఉపయోగించబడ్డాయి. macOS లేదా Linuxలో ఫార్వర్డ్ స్లాష్‌లు ఉపయోగించండి.
నమూనా CI, ఐదు భాషలన్నింటికీ అదే ట్రాన్స్‌క్రిప్ట్‌ను అమలు చేస్తుంది.

ట్రాన్స్‌క్రిప్ట్‌లో ఒక SDK వ్యత్యాసం కనిపించింది. TypeScript SDK 2.4.0 యొక్క `serveStdio`
మొదటి ఆధునిక అభ్యర్థన తర్వాత ప్రోటోకాల్ వెర్షన్‌ను తనిఖీ చేయడం ఆపేస్తుంది. దాంతో
మద్దతు లేని వెర్షన్, తిరిగి ఇవ్వాల్సిన `-32022`దానికి బదులుగా సర్వర్‌కు చేరింది. ఈ
TypeScript పరిష్కారం ప్రతి అభ్యర్థనకు లేబుల్‌తో కూడిన తనిఖీని జోడిస్తుంది. ఈ
[TypeScript కార్డు](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
దీనిని వివరిస్తుంది.

ఈ [సామర్థ్యాల పట్టిక](capability-matrix.md) ప్రతి లక్షణానికి,
భాషకు ఏ పరీక్ష దాన్ని నిరూపిస్తుందో, మద్దతు ఉండదని ఆశించే సందర్భాలేవో, ఒక గడికి UNVERIFIED అని ఎందుకు చూపిస్తున్నారో
తెలియజేస్తుంది.

ఐచ్ఛికమైన [తేదీతో కూడిన రిమోట్ పరిశీలన](remote-observations/README.md) చూపిస్తుంది
ఈ తేడా ఎందుకు ముఖ్యమో: డిసెంబర్ 5న, Microsoft Learn ఆధునిక
డిస్కవరీని నిరాకరించింది; విడిగా ఎంచుకున్న లెగసీ కనెక్షన్ 2025-06-18తో ఒప్పందం కుదుర్చుకుంది.
ఈ క్యాప్చర్‌లు కోర్సు లక్ష్యమైన జూలై తేదీని మార్చవు. సాధారణ ప్రయోగశాల ఆఫ్‌లైన్‌లోనే ఉంటుంది.

## టియర్‌లు, సాధనాలు వేర్వేరు ప్రశ్నలకు సమాధానమిస్తాయి

- **SDK టియర్‌లు.** ఈ [SDK జాబితాలో](https://modelcontextprotocol.io/docs/sdk),
  Rust, Ruby టియర్ 1లో, Java టియర్ 2లో ఉన్నాయి. టియర్ అంటే ఎక్స్‌టెన్షన్‌లకు మద్దతు ఉంటుందని హామీ కాదు:
  SDK టియర్‌ల పేజీ [పేజీ](https://modelcontextprotocol.io/community/sdk-tiers)
  Tasks వంటి ఎక్స్‌టెన్షన్‌లు "ఏ టియర్‌కూ తప్పనిసరి కావు" అని చెబుతుంది.
- **మూడు తనిఖీలు, మూడు ప్రశ్నలు.** ప్యాకేజీ రీస్టోర్, "పిన్ చేసిన
  వెర్షన్‌లు పరిష్కరించబడ్డాయా?" అనే ప్రశ్నకు సమాధానమిస్తుంది. ఒక [Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  విజయం, "ఈ సర్వర్ ఈ ఒక్క క్లయింట్‌కు సమాధానం ఇచ్చిందా?" అనే ప్రశ్నకు సమాధానమిస్తుంది. ఉత్తీర్ణమైన
  [అప్‌స్ట్రీమ్ అనుగుణ్యత](https://github.com/modelcontextprotocol/conformance)
  సన్నివేశం, "ఆ సన్నివేశం ఆశించినట్లుగా సర్వర్ ప్రవర్తిస్తుందా?" అనే ప్రశ్నకు సమాధానమిస్తుంది.
  Conformance v0.1.16, 2026-07-28 రివిజన్‌కు ముందు, 2026-03-27న ప్రచురించబడింది.
  కాబట్టి మీరు లక్ష్యంగా పెట్టుకున్న రివిజన్‌ను ఆ సన్నివేశం కవర్ చేస్తుందో లేదో తనిఖీ చేయండి. ఈ మూడింటిలో ఏదీ
  ఒక నిర్దిష్ట కనెక్షన్ ఏ రివిజన్‌ను ఉపయోగించిందో చెప్పదు. దాన్ని ట్రేస్
  చెబుతుంది.

## ప్రయోగశాలను అమలు చేయండి

నుండి [`solution/python`](solution/python/README.md)పిన్ చేసిన SDKను ఇన్‌స్టాల్ చేసి
ఆధునిక పీర్‌ను, తర్వాత లెగసీ పీర్‌ను ప్రయత్నించండి:

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

ఆశించిన అవుట్‌పుట్:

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

రెండో కమాండ్ ఉద్దేశపూర్వకంగా కోడ్ 1తో నిష్క్రమిస్తుంది. ఈ
[Python పరిష్కారం](solution/python/README.md) ఇతర పీర్‌లను జాబితా చేస్తుంది: నిశ్శబ్దంగా ఉండేది, చెత్త డేటా ఇచ్చేది, అనుమతి లోపంతో తిరస్కరించేది.
ఇతర పీర్‌లను జాబితా చేస్తుంది.

## ధృవీకరించండి

నుండి `solution/python`అమలు చేయండి:

```powershell
python -W error -m unittest -v test_migration
```

ఆశించండి `Ran 25 tests` మరియు `OK`. సూట్‌కు నెట్‌వర్క్ అవసరం లేదు; పరీక్షలు
నిశ్శబ్ద పీర్ కోసం వేచి ఉండాల్సి వస్తే, నిద్రపోయే బదులు 0.5-సెకన్ల టైమ్‌అవుట్‌తో విజయవంతమవుతాయి. ఇది
ఇవీ తనిఖీ చేస్తుంది:

- కమిట్ చేసిన ముందు, తర్వాత, ఫాల్‌బ్యాక్ ట్రేస్‌లు 2025-11-25,
  2026-07-28, ఉద్దేశపూర్వక ఫాల్‌బ్యాక్‌ను నిరూపిస్తాయి; కొత్త క్యాప్చర్ వాటితో సరిపోతుంది
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0, ఒక `x-mcp-header` పరామితిపై ఉన్న `float` అనోటేషన్‌ను
  మీరు సాధనాన్ని నమోదు చేసినప్పుడు (`test_x_mcp_header_is_validated_at_registration`).
  తిరస్కరిస్తుంది [సాధనాల స్పెసిఫికేషన్](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  పూర్ణాంక, స్ట్రింగ్, బూలియన్ పరామితులపై మాత్రమే ఆ అనోటేషన్‌ను అనుమతిస్తుంది.

ఈ [Python పరిష్కార README](solution/python/README.md#verify) మొత్తం 25
పరీక్షలు ఏది నిరూపిస్తాయో వివరిస్తుంది.

## మూలాల వివరాలు

- స్పెసిఫికేషన్ 2026-07-28:
  [stdio వెనుకటి సంస్కరణలతో అనుకూలత](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [Streamable HTTP వెనుకటి సంస్కరణలతో అనుకూలత](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [వెర్షనింగ్](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [లైఫ్‌సైకిల్](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [సాధనాలు](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  మరియు [మార్పుల చరిత్ర](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`, మరియు
  `src/mcp/server/mcpserver/tools/base.py`.
  [v2.3.0 విడుదల గమనికలు](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  నమోదు సమయంలో జరిగే `x-mcp-header` ధృవీకరణను (#3620).
- వివరిస్తాయి#, Java, Rust, Go, Ruby సోర్స్‌లు ప్రతి
  [కార్డులో](#language-deltas).
- లోని స్తంభింపజేసిన పీర్‌లు `solution/python` వైర్ బైట్‌ల కోసం ప్రామాణిక లైబ్రరీని మాత్రమే
  ఉపయోగిస్తాయి, కాబట్టి SDK అప్‌గ్రేడ్ వల్ల అవి పంపే డేటా మారదు.

తిరిగి వెళ్లండి: [మాడ్యూల్ అభ్యాస మార్గం](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->