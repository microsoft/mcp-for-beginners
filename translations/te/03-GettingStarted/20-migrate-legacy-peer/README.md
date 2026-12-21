# నవంబర్ పీర్‌ను మైగ్రేట్ చేసి, ఏ ప్రోటోకాల్ నడిచిందో నిరూపించండి

> ఈ పాఠం లక్ష్యంగా చేసుకునేది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

SDKని అప్‌గ్రేడ్ చేయడం వల్ల మీ కనెక్షన్ ఏ ప్రోటోకాల్‌ను ఉపయోగిస్తుందో తెలియదు. ఒక
2026-07-28 కోసం రూపొందించిన క్లయింట్, పాత సర్వర్‌తో ఇంకా 2025-11-25లోనే
మాట్లాడవచ్చు, అయినా ఏదీ విఫలం కాకపోవచ్చు. ఈ ల్యాబ్‌లో మీరు పాత, కొత్త పీర్‌లను పరీక్షించి, అనుమతించినప్పుడే
నవంబర్ సంచికకు వెనక్కి మారి, ఏ సంచిక నడిచిందో నిరూపించే వైర్ ట్రేస్‌ను
నమోదు చేస్తారు.

దీన్ని ఇలా ఊహించండి: ఫోన్ కాల్ ప్రారంభంలో, “మీకు కొత్త మాండలికం వచ్చా?” అని అడుగుతారు. వారు
అదే మాండలికంలో సమాధానమిస్తే, కొనసాగిస్తారు. “వచ్చును, కానీ ఈ సంచికలే మాత్రమే,” అని చెబితే, వాటిలో
ఒకదాన్ని ఎంచుకుని కొత్త మాండలికాన్నే కొనసాగిస్తారు. వారు అయోమయంలో ఉన్నా లేదా సమాధానం ఇవ్వకపోయినా, మీరు
పాత మాండలికానికి మారతారు, కానీ మీకు అనుమతి ఉన్నప్పుడే. “ఈ నంబర్‌కు కాల్ చేయడానికి మీకు
అనుమతి లేదు,” అని వారు చెబితే, మాండలికాన్ని మార్చరు. వెళ్లి అనుమతి
తెచ్చుకుంటారు.

## అభ్యాస లక్ష్యాలు

- వైర్‌పై 2025-11-25 కనెక్షన్‌ను 2026-07-28 కనెక్షన్‌తో పోల్చండి.
- దీనితో పరీక్షించండి `server/discover` మరియు స్పెసిఫికేషన్ నిర్వచించిన ప్రతి ఫలితాన్నీ నిర్వహించండి.
- 2026-07-28 తప్పనిసరిగా అవసరమయ్యే క్లయింట్‌ను, వెనక్కి మారకుండా స్పష్టంగా విఫలమయ్యేలా చేయండి.
- అనుమతి లోపాలను మీ ఫాల్‌బ్యాక్ లాజిక్‌కు దూరంగా ఉంచండి.
- మద్దతు లేని ఫీచర్‌ను విఫలమైన ఫీచర్‌కి భిన్నంగా నివేదించండి.
- Python, TypeScript, C#, Java, మరియు Rust కోసం మైగ్రేషన్‌లోని మార్పులను కనుగొని,
  ప్రతి దాన్నీ ఒకే వైర్ ట్రాన్స్‌క్రిప్ట్‌తో సరిపోల్చండి.

## ముందస్తు అవసరాలు

ముందుగా పూర్తి చేయండి [స్టేట్‌లెస్ అభ్యర్థనలు మరియు స్పష్టమైన హ్యాండిళ్లు](../17-stateless-core/README.md)
దీనిలో పరిచయం అవుతుంది `server/discover`, ప్రతి అభ్యర్థనకు `_meta`, అలాగే ఈ ల్యాబ్ మళ్లీ ఉపయోగించే షేర్డ్
వైర్ ట్రాన్స్‌క్రిప్ట్.

| భాష | రన్‌టైమ్ | పిన్ చేసిన SDK | సూచనలు |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python పరిష్కారం](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [TypeScript పరిష్కారం](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [C# పరిష్కారం](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Rust పరిష్కారం](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Java పరిష్కారం](solution/java/README.md) |

ఈ ల్యాబ్ ఆఫ్‌లైన్‌లో ఉంటుంది. ప్రతి పీర్ స్థానిక ప్రాసెస్, క్లౌడ్ వనరులు లేదా
ఆధారాలు అవసరం లేదు. ప్రధాన ట్రాక్ Python; స్థిరీకరించిన Python పీర్‌లు
లోని [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) అన్ని భాషలకు సేవలందిస్తాయి. TypeScript,
C#, Rust, మరియు Java పరిష్కారాలు తమ తమ SDKతో అదే పీర్‌లను నడిపి, వాటి స్వంత ట్రేస్‌ను
నమోదు చేస్తాయి. Java SDK 2.2.0లో ఆటోమేటిక్ ఫాల్‌బ్యాక్ లేదు, కాబట్టి Java
పరిష్కారం డౌన్‌గ్రేడ్‌ను స్పష్టమైన ఎంపికగా చేస్తుంది. ప్రతి భాషకు ఒక
[మైగ్రేషన్ కార్డ్](#language-deltas)కూడా ఉంటుంది. Go కేవలం సూచన నోట్ మాత్రమే.

## సంచికల మధ్య మార్పులు

ది [2026-07-28 చేంజ్‌లాగ్](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
తొలగిస్తుంది `initialize` హ్యాండ్‌షేక్‌లు మరియు సెషన్‌లను (SEP-2575, SEP-2567). ఈ
వరుసల్లో వైర్‌పై కనిపించే మార్పులు ఉన్నాయి:

| | 2025-11-25 (ముందు) | 2026-07-28 (తర్వాత) |
| --- | --- | --- |
| ప్రారంభం | `initialize`, ఆపై `notifications/initialized` | ఐచ్ఛిక `server/discover` పరీక్ష |
| సంచిక ఎక్కడ ఉంటుంది | హ్యాండ్‌షేక్‌లో, ఒక్కో కనెక్షన్‌కు ఒకసారి | లో `_meta` ప్రతి అభ్యర్థనపై |
| సర్వర్ గుర్తింపు | `serverInfo` లోని `initialize` ఫలితం | `io.modelcontextprotocol/serverInfo` ఫలితంలో `_meta` |
| స్థితి | ఒక్కో కనెక్షన్‌కు ఒక సెషన్ (`Mcp-Session-Id` HTTPపై) | ఏదీ లేదు; ప్రతి అభ్యర్థన విడిగా ఉంటుంది ([లైఫ్‌సైకిల్](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| ఫలితాలు | సాధారణ ఫలిత ఆబ్జెక్టులు | ఇవి ఉంటాయి `resultType`, ఉదాహరణకు `"complete"` (SEP-2322); జాబితా ఫలితాల్లో ఇవి కూడా ఉంటాయి `ttlMs` మరియు `cacheScope` (SEP-2549) |
| సంచిక సరిపోలకపోవడం | సర్వర్ తన ప్రత్యుత్తరంలో ఒక సంచికను ఎంచుకుంటుంది | `-32022` `UnsupportedProtocolVersionError` తో `data.supported` ([సంచికీకరణ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

Pythonలో, సర్వర్ మార్పు చిన్నదే. `MCPServer` భర్తీ చేస్తుంది `FastMCP`, అదే
ప్రాసెస్ ఇప్పటికీ పాత క్లయింట్ హ్యాండ్‌షేక్‌ను అంగీకరిస్తుంది. అందుకే ఒకే సర్వర్‌కి సంబంధించిన ముందు
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py), ముందు
మరియు తర్వాతి ట్రేస్‌లు కింద ఉన్నాయి:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

డౌన్‌గ్రేడ్‌లు దాగి ఉండే చోటు క్లయింట్ మార్పు. చేతితో నిర్మించిన లేయర్‌లు ఇప్పటికీ
SDK 2.3.0లో 2025-11-25నే ఉపయోగిస్తాయి. `Client` డిఫాల్ట్‌గా పరీక్షిస్తుంది:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

ది [Python కార్డ్](cards/python.md) ముందు, తర్వాతి రెండింటినీ,
మోడ్ పట్టికతో పాటు క్యాప్చర్ చేసిన ట్రేస్‌లనూ కలిగి ఉంది.

## వైర్‌ను చదవండి: ముందు, తర్వాత, ఫాల్‌బ్యాక్

ఇది ల్యాబ్‌లో వ్యాఖ్యానాలతో కూడిన ట్రాన్స్‌క్రిప్ట్. ఇది కమిట్ చేసిన మూడు
ట్రేస్‌ల నుంచి రూపొందింది [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces). ప్రతి `→` లేదా `←`
వరుస ఒక JSON-RPC సందేశం; కుదించి, `…` ఫీల్డ్‌లు తీసివేసిన చోట్లను సూచిస్తుంది.
`→` క్లయింట్ నుంచి సర్వర్‌కు వెళ్లేది `←` సర్వర్ నుంచి క్లయింట్‌కు వెళ్లేది.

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

ట్రేస్ ఫైళ్లలో ఇవి కూడా ఉంటాయి `event` వంటి రికార్డులు `probe` మరియు `negotiated`.
అవి క్లయింట్ నోట్స్, వైర్ సందేశాలు కావు. `prove_revision()` వాటిని పట్టించుకోదు
మరియు సందేశాల ఆధారంగానే ఏ కాలానికి చెందినదో నిర్ణయిస్తుంది.

> [!TIP]
> ఈ ట్రాన్స్‌క్రిప్ట్ చదవడానికి. యంత్రంతో తనిఖీ చేసేది
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) లో ఉంది
> స్టేట్‌లెస్ కోర్ పాఠం. [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> ఏ భాష సర్వర్‌తోనైనా దీన్ని మళ్లీ నడుపుతుంది; దీనిని
> [ఒకే ట్రాన్స్‌క్రిప్ట్‌తో ప్రతి భాషనూ తనిఖీ చేయండి](#check-every-language-against-one-transcript).

## ఎప్పుడు ఫాల్‌బ్యాక్ చేయాలో నిర్ణయించండి

ది [stdio వెనుకకు-అనుకూలత నియమాలు](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
రెండు కాలాలకు మద్దతిచ్చే క్లయింట్ **చేయాలి** దీనితో పరీక్షించాలి `server/discover`
ఇతర అభ్యర్థన చేయడానికి ముందు. ఫలితమే కాలాన్ని నిర్ణయిస్తుంది:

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

ఫాల్‌బ్యాక్ **చేయకూడదు** ఒక నిర్దిష్ట ఎర్రర్ కోడ్ ఆధారంగా ఉండకూడదు; ఎందుకంటే పాత
సర్వర్‌లు తెలియని ప్రీ-`initialize` అభ్యర్థనకు "అమలు ఆధారితంగా నిర్వచించిన
లోపాలు (సాధారణంగా `-32601` లేదా `-32602`) లేదా అసలు సమాధానమే ఇవ్వకపోవడం" ద్వారా స్పందిస్తాయి
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### ఫలితాలు

| పరీక్ష ఫలితం | స్పెసిఫికేషన్ తీర్పు | ఈ ల్యాబ్‌లోని `negotiate()` | SDK 2.3.0 `mode="auto"` | పరీక్ష |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | ఆధునికం. సంచికను ఎంచుకోండి `supportedVersions`. | ఆధునికం | ఆధునికం | `test_discover_success_runs_modern` |
| (b) `-32022` పరస్పర మద్దతున్న సంచికతో | ఆధునికం. జాబితాలో ఉన్న సంచికను ఉపయోగించండి; వెనక్కి మారకండి. | ఆ సంచికలో మరోసారి ప్రయత్నిస్తుంది | మరోసారి ప్రయత్నిస్తుంది | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, పరస్పర మద్దతున్న సంచిక లేదు | ఆధునికం. వెనక్కి మారకండి. | `NoMutualVersionError` | ఉంటే ఎర్రర్ చూపిస్తుంది `supported` ఆధునిక సంచికలనే జాబితా చేస్తుంది; లేకపోతే వెనక్కి మారుతుంది | `test_no_mutual_version_never_falls_back` |
| `-32020` లేదా `-32021` | గుర్తించిన ఆధునిక లోపాలు ఆధునిక సర్వర్‌ను గుర్తిస్తాయి | `ModernPeerError` | వెనక్కి మారుతుంది | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, మరో ఎర్రర్, లేదా `DiscoverResult` | పాతది. వెనక్కి మారండి. | అనుమతించినప్పుడే వెనక్కి మారుతుంది | వెనక్కి మారుతుంది | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) టైమ్‌అవుట్‌లోపు సమాధానం లేదు | పాతది. వెనక్కి మారండి. | అనుమతించినప్పుడే వెనక్కి మారుతుంది; టైమ్‌అవుట్‌ను ఇంజెక్ట్ చేయవచ్చు | 10 సెకన్ల తర్వాత వెనక్కి మారుతుంది | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| అనుమతి లోపం (`-32010`, ఈ ల్యాబ్ ఉపయోగించే అమలు-ఆధారిత కోడ్) | అక్షరార్థంగా, “ఇతర ఏదైనా లోపం”, కాబట్టి పాతది | `PermissionDeniedError`; ఎప్పుడూ వెనక్కి మారదు | వెనక్కి మారుతుంది | `test_permission_error_on_the_probe_never_falls_back` |

SDK కాలమ్ తీసుకున్నది `negotiate_auto` లోని
`mcp/client/_probe.py` (L52-114). SDK పరస్పర మద్దతున్నప్పుడు మళ్లీ ప్రయత్నిస్తుంది `-32022` (L72-77)
మరియు మిగతా ప్రతి JSON-RPC లోపానికి పంపుతుంది `initialize` మరియు (L80-81). దాని ప్రోబ్
టైమ్‌అవుట్ `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

అనుమతి వరుస అనేది స్పెసిఫికేషన్ అక్షరార్థం నుంచి ఈ ల్యాబ్ ఉద్దేశపూర్వకంగా చేసిన ఒక్క మార్పు.
ది
[సంచికీకరణ పేజీ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
గుర్తించిన ఆధునిక లోపం కాకుండా మరేదైనా ఉంటే, అది “పాత
సర్వర్‌ను గుర్తిస్తుంది” అని చెబుతుంది. అనుమతి లోపాన్ని ఏ వైపుకూ ఆధారం కానిదిగా ల్యాబ్ పరిగణించి,
ఆగిపోతుంది. క్లయింట్ ఎప్పుడూ ఇలా చేయవచ్చు: ఆధునిక సంచికలకే పరిమితమైన క్లయింట్ ఇక్కడ
ఏమైనా విఫలమవుతుంది; అనుమతి లేకుండా పంపిన `initialize` తో
అనుమతి సమస్య పరిష్కారం కాదు.

### Streamable HTTP ఫలితాలు

HTTPపై, రెండు కాలాలకూ మద్దతిచ్చే క్లయింట్ **చేయవచ్చు** ముందుగా ఆధునిక అభ్యర్థనను ప్రయత్నించవచ్చు. దీనిపై
`400 Bad Request`, అది **చేయాలి** బాడీని పరిశీలించాలి: గుర్తించిన ఆధునిక లోపం
మళ్లీ ప్రయత్నించాలా లేదా అభ్యర్థనను సరిదిద్దాలా అని సూచిస్తుంది; ఖాళీగా ఉన్నా లేదా గుర్తించలేని బాడీ అయితే
వెనక్కి మారాలి
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| ప్రతిస్పందన | ఈ ల్యాబ్ | పరీక్ష |
| --- | --- | --- |
| ఖాళీ బాడీతో 400 | పాతదై ఉండవచ్చు. అనుమతించినప్పుడే వెనక్కి మారుతుంది. | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 లేదా 403 | `PermissionDeniedError`, పాతదానికి అనుమతి ఉన్నా కూడా | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx, లేదా టైమ్‌అవుట్ | `PeerUnavailableError`. సేవ అంతరాయం కాలానికి ఆధారం కాదు. | పాలసీ కోడ్‌లో కవర్ చేయబడింది; స్థిరీకరించిన పీర్ లేదు |

HTTP నియమం `400` బాడీలకు సంబంధించినది. ఒక `401` లేదా `403` వచ్చేది
[అధికారీకరణ నుంచి](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
సంచికీకరణ నుంచి కాదు; అందుకే ల్యాబ్ దాన్ని కాలానికి సూచనగా ఎప్పుడూ పరిగణించదు. TypeScript SDK యొక్క
ప్రోబ్ పాలసీ కూడా ఇదే నిర్ణయం తీసుకుంటుంది. SDK 2.3.0 యొక్క `mode="auto"` అలా చేయదు: HTTPపై,
సాధారణ 401 JSON-RPC లోపంగా మారి, క్లయింట్ డౌన్‌గ్రేడ్ అవుతుంది.
`test_sdk_auto_mode_downgrades_on_a_bare_401` ఆ ప్రవర్తనను నమోదు చేస్తుంది; అందుకే ల్యాబ్ దాని చుట్టూ రక్షణ ఎందుకు పెడుతుందో
మీరు చూడవచ్చు.

> [!IMPORTANT]
> టోకెన్ లేకపోవడం వల్ల జరిగే డౌన్‌గ్రేడ్ అసలు సమస్యను దాచిపెడుతుంది. క్లయింట్
> 2025-11-25లో కనెక్ట్ అయి, తర్వాత విఫలమవుతుంది లేదా తక్కువ ఫీచర్లతో పనిచేస్తుంది; అయినా
> ఎవరూ ఆధారాలను పరిశీలించరు. కాలాన్ని పరిగణించే ముందు అనుమతి లోపాలను
> వెలికి తీయండి.

## నిశ్శబ్ద డౌన్‌గ్రేడ్ విఫలమయ్యేలా చేయండి

ఆధునిక-మాత్రమే క్లయింట్ పాత సర్వర్‌తో పనిచేయదని స్పెసిఫికేషన్ అనుకూలత మ్యాట్రిక్స్ చెబుతుంది; క్లయింట్
ముందుగా పరీక్షించాలని **చేయాలి** అందువల్ల అది
నిర్దిష్టంగా విఫలమై, “వినియోగదారునికి చర్య తీసుకోదగిన లోపాన్ని చూపిస్తుంది”
([సంచికీకరణ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
అనేలా ల్యాబ్ రెండుసార్లు నిర్ధారిస్తుంది:

1. **కనెక్ట్ చేసే సమయంలో.** `negotiate(allow_legacy=False)` ఎగరేస్తుంది
   `DowngradeRefusedError` ప్రోబ్ పాత సర్వర్ అని సూచించినప్పుడు.
2. **ట్రేస్ నుంచి.** `require_modern(records)` ఎగరేస్తుంది `SilentDowngradeError`
   వైర్‌లో విజయవంతమైన `server/discover` మరియు ఆ తర్వాతి ప్రతి
   అభ్యర్థనలోనూ `2026-07-28` ఉందని `_meta`నిర్ధారించకపోతే. దీన్ని CI గార్డ్‌గా ఉపయోగించండి.

`test_client_requiring_modern_fails_loudly_on_old_peer` రెండింటినీ కవర్ చేస్తుంది.
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` చూపిస్తుంది
రెండో గార్డ్ ఎందుకు ముఖ్యమో: `Client(mode="2026-07-28")` ప్రోబ్ పంపదు, అందువల్ల
పాత పీర్‌ను నడిపించిన తర్వాత SDK ప్రత్యుత్తరాన్ని తిరస్కరిస్తుంది. ట్రేస్ `tools/call` కాల్ నడిచిందని చూపిస్తుంది, మరియు
దాన్ని గుర్తిస్తుంది. `require_modern` గుర్తు చేస్తుంది.

## మద్దతు లేకపోవడం అంటే విఫలమవడం కాదు

పీర్ ఒక సామర్థ్యాన్ని ప్రకటించకపోయినా లేదా టూల్‌ను జాబితా చేయకపోయినా, ల్యాబ్
నివేదిస్తుంది `unsupported` మరియు ఏదీ పంపదు. ఒక `failed` ఫలితం అంటే అభ్యర్థన
పంపబడింది, కానీ ఏదో తప్పు జరిగింది: JSON-RPC లోపం, `isError`లేదా
సాధనం యొక్క `outputSchema`నియమాలను ఉల్లంఘించే ఫలితం. ఈ రెండింటికీ వేర్వేరు పరిష్కారాలు అవసరం. మద్దతు లేనిది
వేరే మార్గాన్ని ఎంచుకోవాలని సూచిస్తుంది. విఫలమైతే దర్యాప్తు చేయాలి.

ది [సాధనాల స్పెసిఫికేషన్](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
సర్వర్లు **తప్పనిసరిగా** అవుట్‌పుట్ స్కీమాకు అనుగుణంగా ఉండే నిర్మిత ఫలితాలను తిరిగి ఇవ్వాలని చెబుతుంది; క్లయింట్లు
మరియు క్లయింట్లు **చేయడం మంచిది** వాటిని ధృవీకరించాలి. SDK 2.3.0 లో ధృవీకరణ
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) వద్ద జరుగుతుంది; అలాగే "సాధనం తిరిగి ఇచ్చిన నిర్మిత కంటెంట్ చెల్లదు" అనే లోపాన్ని చూపుతుంది (L1154).
ల్యాబ్ దానిని ఇలా నివేదిస్తుంది `failed`, రెండు కాలాల్లోనూ.

| కేసు | ఫలితం | పరీక్ష |
| --- | --- | --- |
| `structuredContent` సరిపోతుంది `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` ఉల్లంఘిస్తుంది `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| resources సామర్థ్యం లేని పాత సహచర వ్యవస్థ | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## భాషల మధ్య తేడాలు

ప్రతి SDKలోనూ ఎక్కడో ఒకచోట 2025-11-25 డిఫాల్ట్‌గా ఉంటుంది; కాబట్టి అప్‌గ్రేడ్ చేయడం మాత్రమే
మిమ్మల్ని పాత రివిజన్‌లోనే ఉంచవచ్చు. ఏమి మార్చాలో ఈ పట్టిక చూపిస్తుంది. ప్రతి కార్డులో
వివరాలు, సోర్స్ లైన్లు ఉన్నాయి.

| భాష | మునుపు (2025-11-25 శైలి) | తర్వాత (2026-07-28) | డౌన్‌గ్రేడ్ ఉచ్చు | మూలం | కార్డు |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` తో `mode="auto"` లేదా `mode="2026-07-28"` | HTTP ద్వారా, `mode="auto"` కేవలం 401 వచ్చినప్పుడు డౌన్‌గ్రేడ్ అవుతుంది; పిన్ చేస్తే ప్రోబ్ పంపదు | [v2కి మారడం](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | క్లయింట్, సర్వర్, కోర్ 2.4.0తో పాటు `@modelcontextprotocol/node` 2.1.2; `serveStdio()` లేదా `createMcpHandler()` తో `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | డిఫాల్ట్ `connect()` ఇప్పటికీ 2025 హ్యాండ్‌షేక్‌నే ఉపయోగిస్తుంది | [2026-07-28 మద్దతు](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | స్టేట్‌ఫుల్ HTTP; `ProtocolVersion` మునుపటి రివిజన్‌లోనే ఉంచబడింది | `ProtocolVersion = "2026-07-28"` సర్వర్, క్లయింట్ ఎంపికల్లో; `WithHttpTransport(o => o.Stateless = true)` | పిన్ చేయని క్లయింట్ 5-సెకన్ల తర్వాత వెనక్కి తగ్గుతుంది `DiscoverProbeTimeout`, చల్లని ప్రారంభంలో ఆ సమయం మిస్సవవచ్చు | [v2.0.0 విడుదల](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` మరియు `.client`, పాత స్టేట్‌లెస్ సర్వర్‌తో సహా | `io.modelcontextprotocol.modern.server.McpServer` మరియు `.modern.client.McpClient`; Spring AI `protocol=MODERN` | పాత స్టేట్‌లెస్ విధానం 2026-07-28 కాదు; సెట్టింగ్ లేకుండా Spring AI పాత విధానంలోనే ఉంటుంది | [v2.2.0 విడుదల](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` తో `ClientLifecycleMode::Discover` లేదా `Auto`; `with_legacy_session_mode(false)` | `serve()` ఇప్పటికీ నడుస్తుంది `initialize` | [rmcp-v3.0.0 విడుదల](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

ఈ కోర్సులో Go, Ruby భాషలు భాగం కావు. ఈ
[Go, Ruby సూచన గమనికలు](cards/reference-go-ruby.md) Go 1.9.0 యొక్క
`StreamableHTTPOptions.Stateless` మరియు Ruby 1.13.0 యొక్క సబ్‌స్క్రిప్షన్ బస్‌ను వివరిస్తాయి.

> [!NOTE]
> తేడాల వరుసలు ప్రతి SDK యొక్క ట్యాగ్ చేసిన విడుదల గమనికలు, సోర్స్ నుంచి తీసుకున్నవి. దిగువన ఉన్న
> ఉమ్మడి ట్రాన్స్‌క్రిప్ట్‌ను 2026-12-04న ప్రతి భాషలో అమలు చేశాం. ప్రతి కార్డులో
> దాని రచయిత అమలు చేసిన ఇతర స్నిప్పెట్ల వివరాలు ఉన్నాయి.

### ఒకే ట్రాన్స్‌క్రిప్ట్‌తో ప్రతి భాషను తనిఖీ చేయండి

ప్రతి భాషలోని స్టేట్‌లెస్ కోర్ సర్వర్ అదే తొమ్మిది దశల
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) తో
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)ట్రాన్స్‌క్రిప్ట్‌ను మళ్లీ అమలు చేస్తుంది. ఒక్కో దాన్ని
`03-GettingStarted/17-stateless-core/solution/<language>`:

| భాష | ఫోల్డర్ | బిల్డ్ | ట్రాన్స్‌క్రిప్ట్ పరీక్ష | ఇక్కడ అమలు చేయండి |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | అవును: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` తర్వాత `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | అవును, stdio ప్రత్యామ్నాయంతో (కింద చూడండి) |
| C# | `dotnet` | `dotnet restore` తర్వాత `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | అవును: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | అవును: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | అవును: `Ran 1 test`, `OK` |

ఆదేశాల్లో Windows పాత్‌లు ఉన్నాయి. macOS లేదా Linuxలో ఫార్వర్డ్ స్లాష్‌లను ఉపయోగించండి.
నమూనా CIలో ఐదు భాషలన్నింటికీ అదే ట్రాన్స్‌క్రిప్ట్‌ను అమలు చేస్తారు.

ట్రాన్స్‌క్రిప్ట్‌లో ఒక SDK వ్యత్యాసం కనిపించింది. TypeScript SDK 2.4.0 యొక్క `serveStdio`
మొదటి ఆధునిక అభ్యర్థన తర్వాత ప్రోటోకాల్ వెర్షన్‌ను తనిఖీ చేయడం ఆపేస్తుంది; అందువల్ల
మద్దతు లేని వెర్షన్ సర్వర్‌కు చేరింది, బదులుగా `-32022`తిరిగి ఇవ్వబడలేదు. ఈ
TypeScript పరిష్కారం ప్రతి అభ్యర్థనకు లేబుల్ చేసిన తనిఖీని జోడిస్తుంది. ఈ
[TypeScript కార్డు](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
దీన్ని వివరిస్తుంది.

ఈ [సామర్థ్యాల పట్టిక](capability-matrix.md) ప్రతి ఫీచర్,
భాషకు ఏ పరీక్ష దాన్ని నిరూపిస్తుందో, ఏ సందర్భాలు మద్దతు లేనివిగా భావించబడతాయో, అలాగే ఒక సెల్ UNVERIFIEDగా ఎందుకు ఉందో
తెలియజేస్తుంది.

ఐచ్ఛికమైన [తేదీతో కూడిన రిమోట్ పరిశీలన](remote-observations/README.md) చూపించేది
ఈ తేడా ఎందుకు ముఖ్యమో: డిసెంబర్ 5న Microsoft Learn ఆధునిక
డిస్కవరీని తిరస్కరించింది; విడిగా ఎంచుకున్న పాత కనెక్షన్ 2025-06-18తో ఒప్పందం చేసుకుంది.
ఆ క్యాప్చర్‌లు కోర్సు యొక్క జూలై లక్ష్యాన్ని మార్చవు. సాధారణ ల్యాబ్ ఆఫ్‌లైన్‌లోనే ఉంటుంది.

## స్థాయులు, సాధనాలు వేర్వేరు ప్రశ్నలకు సమాధానమిస్తాయి

- **SDK స్థాయులు.** లోని [SDK జాబితాలో](https://modelcontextprotocol.io/docs/sdk),
  Rust, Ruby Tier 1లో; Java Tier 2లో ఉన్నాయి. ఒక స్థాయి
  ఎక్స్‌టెన్షన్‌లకు మద్దతు ఉందని హామీ ఇవ్వదు: [SDK స్థాయుల పేజీ](https://modelcontextprotocol.io/community/sdk-tiers)
  Tasks వంటి ఎక్స్‌టెన్షన్‌లు "ఏ స్థాయికీ తప్పనిసరి కావు" అని చెబుతుంది.
- **మూడు తనిఖీలు, మూడు ప్రశ్నలు.** ప్యాకేజీ రీస్టోర్ ఈ ప్రశ్నకు సమాధానమిస్తుంది: "పిన్ చేసిన
  వెర్షన్‌లు పరిష్కారమవుతున్నాయా?" [Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  విజయం ఈ ప్రశ్నకు సమాధానమిస్తుంది: "ఈ సర్వర్ ఈ ఒక్క క్లయింట్‌కు సమాధానం ఇచ్చిందా?" ఉత్తీర్ణమైన
  [అప్‌స్ట్రీమ్ అనుగుణ్యత](https://github.com/modelcontextprotocol/conformance)
  సందర్భం ఈ ప్రశ్నకు సమాధానమిస్తుంది: "ఆ సందర్భం ఆశించిన విధంగా సర్వర్ ప్రవర్తిస్తుందా?"
  Conformance v0.1.16, 2026-07-28 రివిజన్‌కు ముందు, 2026-03-27న ప్రచురించబడింది; కాబట్టి మీరు లక్ష్యంగా పెట్టుకున్న రివిజన్‌ను ఆ సందర్భం కవర్ చేస్తుందో లేదో తనిఖీ చేయండి. ఈ మూడింటిలో ఏదీ
  ఒక నిర్దిష్ట కనెక్షన్ ఏ రివిజన్‌ను ఉపయోగించిందో చెప్పదు. దాన్ని
  ట్రేస్‌
  తెలియజేస్తుంది.

## ల్యాబ్‌ను అమలు చేయండి

నుండి [`solution/python`](solution/python/README.md), పిన్ చేసిన SDKని ఇన్‌స్టాల్ చేసి
ఆధునిక సహచరంతో, ఆపై పాత సహచరంతో ప్రయత్నించండి:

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

రెండవ ఆదేశం ఉద్దేశపూర్వకంగా కోడ్ 1తో ముగుస్తుంది. ఈ
[Python పరిష్కారం](solution/python/README.md) మిగిలిన సహచరాలను జాబితా చేస్తుంది: నిశ్శబ్దంగా ఉండేది, చెత్త డేటా ఇచ్చేది, అనుమతి లోపంతో తిరస్కరించేది.
దాని వివరాలు ఉన్నాయి.

## ధృవీకరించండి

నుండి `solution/python`, అమలు చేయండి:

```powershell
python -W error -m unittest -v test_migration
```

ఇవి ఆశించండి `Ran 25 tests` మరియు `OK`. ఈ సూట్‌కు నెట్‌వర్క్ అవసరం లేదు; పరీక్షలు
నిశ్శబ్ద సహచరం కోసం వేచి ఉండేటప్పుడు నిద్రపోకుండా, 0.5-సెకన్ల టైమ్‌అవుట్‌తో ఉత్తీర్ణమవుతాయి. ఇది
ఇవీ తనిఖీ చేస్తుంది:

- కమిట్ చేసిన ముందు, తర్వాత, వెనక్కి తగ్గిన ట్రేస్‌లు వరుసగా 2025-11-25,
  2026-07-28, ఉద్దేశపూర్వక వెనక్కి తగ్గడాన్ని నిరూపిస్తాయి; కొత్త క్యాప్చర్ వాటితో సరిపోతుంది
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 ఒక `x-mcp-header` అనోటేషన్‌ను `float` పారామీటర్‌కు వర్తింపజేస్తే, మీరు సాధనాన్ని
  రిజిస్టర్ చేసే సమయంలో తిరస్కరిస్తుంది (`test_x_mcp_header_is_validated_at_registration`).
  ది [సాధనాల స్పెసిఫికేషన్](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  ఆ అనోటేషన్‌ను integer, string, boolean పారామీటర్లకే అనుమతిస్తుంది.

ఈ [Python పరిష్కార README](solution/python/README.md#verify) మొత్తం 25
పరీక్షలు ఏ విషయాన్ని నిరూపిస్తాయో వివరిస్తుంది.

## మూలాల వివరాలు

- స్పెసిఫికేషన్ 2026-07-28:
  [stdio వెనుకటి సంస్కరణలతో అనుకూలత](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [Streamable HTTP వెనుకటి సంస్కరణలతో అనుకూలత](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [వెర్షనింగ్](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [లైఫ్‌సైకిల్](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [సాధనాలు](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  మరియు [మార్పుల చిట్టా](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`, అలాగే
  `src/mcp/server/mcpserver/tools/base.py`.
  [v2.3.0 విడుదల గమనికలు](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  రిజిస్ట్రేషన్ సమయంలో జరిగే `x-mcp-header` ధృవీకరణను వివరిస్తాయి (#3620).
- TypeScript, C#, Java, Rust, Go, Ruby సోర్స్‌లు ప్రతి
  [కార్డులో జాబితా చేయబడ్డాయి](#language-deltas).
- లోని స్థిరపరచిన సహచరాలు `solution/python` వైర్ బైట్‌ల కోసం ప్రామాణిక లైబ్రరీని మాత్రమే ఉపయోగిస్తాయి; అందువల్ల
  SDKని అప్‌గ్రేడ్ చేసినా అవి పంపే డేటా మారదు.

తిరిగి వెళ్లండి: [మాడ్యూల్ అభ్యాస మార్గం](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->