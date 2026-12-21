# Python మైగ్రేషన్ కార్డ్

> ఈ పాఠం లక్ష్యంగా చేసుకునేది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

SDK 1.x నుంచి Python MCP సర్వర్ మరియు క్లయింట్‌ను మార్చడానికి ఈ కార్డ్‌ను ఉపయోగించండి
(2025-11-25 మరియు అంతకు ముందు) MCP Python SDK 2.3.0కు (2026-07-28). Python అనేది
ల్యాబ్‌లో అమలు చేయగల ట్రాక్. ఇక్కడి ప్రతి స్నిపెట్ మరియు ట్రేస్‌ను దీనితో నడిపాం `mcp==2.3.0`
Python 3.13లో. అధికారిక గైడ్
[v2కు మైగ్రేట్ చేయడం](https://py.sdk.modelcontextprotocol.io/migration/).

## సర్వర్: `FastMCP` గా మారుతుంది `MCPServer`

గైడ్‌లోని
[FastMCP పేరు MCPServerగా మారింది](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
విభాగం పేరు మార్పును వివరిస్తుంది. ఇక `mcp.server.fastmcp` ప్యాకేజీ లేదు
2.3.0.

```python
# Before: SDK 1.x
from mcp.server.fastmcp import FastMCP

server = FastMCP("modern-weather")
```

```python
# After: SDK 2.3.0 (solution/python/modern_peer.py)
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

టూల్‌లో, `ctx.fastmcp` ఇప్పుడు `ctx.mcp_server`. మీ `@server.tool()`
ఫంక్షన్‌లు మిగతా విధంగా మారవు. stdioలో, `server.run()` సమాధానం ఇస్తుంది
`server/discover` మరియు ప్రతి అభ్యర్థనకు `_meta` 2026-07-28 కోసం, అలాగే ఇది ఇప్పటికీ అంగీకరిస్తుంది
ఒక `initialize` పాత క్లయింట్‌తో హ్యాండ్‌షేక్‌ను. అందుకే ఒకే ప్రాసెస్ కింది ముందు మరియు తరువాత ట్రేస్‌లను
రెండింటినీ రూపొందించగలదు.

## క్లయింట్: స్పష్టంగా వేరు చేసిన లేయర్లు ఇలా మారతాయి `Client(target)`

1.xలో, మీరు మూడు లేయర్లను స్వయంగా నిర్మించారు: ఒక ట్రాన్స్‌పోర్ట్, ఒక సెషన్, అలాగే ఒక
`initialize` హ్యాండ్‌షేక్. ఆ లేయరింగ్ 2.3.0లోనూ పనిచేస్తుంది; అది ఇప్పటికీ ఈ ప్రోటోకాల్‌లో మాట్లాడుతుంది
2025-11-25. ఈ విధంగా ల్యాబ్ ముందు ట్రేస్‌ను సంగ్రహిస్తుంది (`capture_before` లో
`probe_client.py`).

```python
# Before: explicit transport, session, and handshake
from mcp import ClientSession, StdioServerParameters, stdio_client

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        init = await session.initialize()  # always 2025-11-25 here
        result = await session.call_tool("get_forecast", {"city": "Seattle"})
```

2.3.0లో, `Client` మూడు లేయర్లనూ నిర్వహిస్తుంది మరియు ప్రోటోకాల్‌ను దీనితో ఎంచుకుంటుంది `mode`
([క్లయింట్ mode='auto'కు డిఫాల్ట్ అవుతుంది](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | మొదట వైర్‌పై ఏమి వెళ్తుంది | దీనితో పోలిస్తే `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (డిఫాల్ట్) | `server/discover`. పాత తరహా సమాధానం వస్తే, దీనికి వెనక్కి తగ్గుతుంది `initialize`. | `2026-07-28` |
| `"2026-07-28"` | ఏమీ లేదు. ప్రోబ్ చేయకుండానే క్లయింట్ ఆ వెర్షన్‌ను స్వీకరిస్తుంది. | `2026-07-28` |
| `"legacy"` | `initialize`, 1.xలో ఉన్నట్టే బైట్-టు-బైట్. | `2025-11-25` |

మూడో కాలమ్‌లో ముద్రితమయ్యేది `client.protocol_version` ప్రతి మోడ్‌తో స్నిపెట్‌ను నడిపినప్పుడు వచ్చిన
ఫీల్డ్ మరియు దాని డాక్‌స్ట్రింగ్ `mode` ఇక్కడ ఉన్నాయి
`mcp/client/client.py` L335-342లో, మరియు `Client.__aenter__` (L452-475లో) దానిపై ఆధారపడతాయి:
దీనిని `"legacy"` పిలుస్తుంది `initialize`, `"auto"` పిలుస్తుంది `negotiate_auto`, మరియు
పిన్ చేయడం పిలుస్తుంది `adopt` ప్రోబ్ లేకుండా (L467లో).

### ఆధారపడే ముందు తెలుసుకోవాల్సిన రెండు డిఫాల్ట్‌లు

- **`mode="auto"` దాదాపు ఏ లోపం వచ్చినా వెనక్కి తగ్గుతుంది.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114లో) పిలుస్తుంది `initialize()` ప్రతి JSON-RPC
  పరస్పరంగా సరిపోయే వెర్షన్ లేని -32022 మినహా లోపం (L71-81లో). HTTPపై,
  ట్రాన్స్‌పోర్ట్ సాధారణ 401ను JSON-RPC లోపంగా మారుస్తుంది; అందువల్ల టోకెన్ లేకపోతే
  కనెక్షన్ డౌన్‌గ్రేడ్ అవుతుంది. పరీక్ష
  `test_sdk_auto_mode_downgrades_on_a_bare_401` దాన్ని నమోదు చేస్తుంది. ల్యాబ్‌లోని
  `negotiate()` మరింత కఠినమైనది: అనుమతి లోపం లేదా HTTP 401/403 ఎప్పుడూ ఎంచుకోదు
  ఒక యుగాన్ని.
- **పిన్ చేసినది `mode` ప్రోబ్‌ను పంపదు.** పాత సర్వర్‌లో, అది తనిఖీ చేయకపోతే
  దీని కోసం `initialize`, మొదటి అభ్యర్థన మీ నిజమైన `tools/call`, దాన్ని పాత
  సర్వర్ అమలు చేస్తుంది. ఫలితంలో
  లేకపోవడం వల్ల SDK ఆ తర్వాత సమాధానాన్ని తిరస్కరిస్తుంది `resultType`. పరీక్ష
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` చూపిస్తుంది
  క్లయింట్ గుర్తించేలోపే కాల్ అమలైందని. సైడ్ ఎఫెక్ట్‌లు ముఖ్యం అయితే, ముందుగా ప్రోబ్ చేయండి
  దీనితో `negotiate()` ఈ ల్యాబ్‌లో, లేదా మీ స్వంత ఆథ్ `mode="auto"` నిర్వహణతో ఉపయోగించండి
  .

ప్రోబ్‌కు గడువు `mode="auto"` లో `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68). అది `Client` ఆర్గ్యుమెంట్ కాదు; అందువల్ల ల్యాబ్‌లోని
`negotiate()` దానికి బదులుగా తీసుకుంటుంది `probe_timeout` , మరియు పరీక్షలు 0.5 సెకన్లు పాస్ చేస్తాయి.

## సంగ్రహించిన ట్రేస్

ఇదే `get_forecast` అదే `modern_peer.py`కి వ్యతిరేకంగా చేసిన కాల్, దీనిలోనిది
కమిట్ చేసిన ట్రేస్‌లు. పంక్తులను దీనితో కుదించారు `…`.

**ముందు** (`traces/before-2025-11-25.jsonl`): హ్యాండ్‌షేక్, తర్వాత సాధారణ అభ్యర్థనలు.

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**తర్వాత** (`traces/after-2026-07-28.jsonl`): ఒక ప్రోబ్, ఆపై ప్రతి అభ్యర్థన
దాని స్వంత `_meta`ను కలిగి ఉంటుంది, మరియు ప్రతి ఫలితంలో ఒక `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

పేరు మార్చిన దిగుమతుల్లో ఇవేవీ కనిపించవు. ట్రేస్‌లో ఇవి స్పష్టంగా కనిపిస్తాయి: `initialize`లేదు,
`notifications/initialized`లేదు, మరియు ప్రతి అభ్యర్థనలో ఒక వెర్షన్ ఉంటుంది. `prove_revision()`
లోని `probe_client.py` ట్రేస్‌ను చదివి, దీనిని తిరిగి ఇస్తుంది `legacy 2025-11-25` మొదటి ఫైల్‌కు
మరియు `modern 2026-07-28` రెండవ ఫైల్‌కు.
`test_committed_traces_prove_old_and_new` దాన్ని తనిఖీ చేస్తుంది, మరియు
`test_fresh_captures_match_the_committed_traces` కొత్త క్యాప్చర్
కమిట్ చేసిన ఫైళ్లకు భిన్నంగా ఉంటే విఫలమవుతుంది.

## SDK 2.3 తనిఖీలు `x-mcp-header` మీరు టూల్‌ను నమోదు చేసినప్పుడు

2026-07-28 నాటి టూల్స్ పేజీ ఇలా చెబుతుంది `x-mcp-header` “వీటికి మాత్రమే వర్తింపజేయాలి
ప్రిమిటివ్ రకాలున్న పారామీటర్‌లకు (integer, string, boolean). ఈ రకమైన పారామీటర్‌లు
number అనుమతించబడవు”
([టూల్ నిర్వచనాలు](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
2.3.0 నుంచి, క్లయింట్ దాన్ని పిలిచినప్పుడు కాకుండా, మీరు టూల్‌ను నమోదు చేసినప్పుడే SDK దీన్ని అమలు చేస్తుంది. ఈ
2.3.0 విడుదల గమనికలు
[ఇలా](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
చెబుతున్నాయి `@mcp.tool()`, `add_tool`, మరియు `Tool.from_function` లేవనెత్తుతాయి
`InvalidSignature` (PR #3620). ఇన్‌స్టాల్ చేసిన SDKలో, ఆ raise ఇక్కడ ఉంది
`mcp/server/mcpserver/tools/base.py` L109లో, మరియు నియమాలు ఇక్కడ ఉన్నాయి
`mcp/shared/inbound.py` L191-232లో.

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` దీన్ని నిరూపిస్తుంది: `float`
పారామీటర్ డెకరేటర్ వద్ద లోపం లేవనెత్తుతుంది; అదే అనోటేషన్ ఉన్న `str`
పారామీటర్ నమోదు అవుతుంది. 1.x సర్వర్‌లో హెడర్ అనోటేషన్ ఉన్న `float`,
`str | None`, జాబితా లేదా enum పారామీటర్ ఉంటే, ఇప్పుడు దిగుమతి సమయంలోనే విఫలమవుతుంది. ఒక
ఐచ్ఛిక హెడర్ కోసం, విడుదల గమనికలు ఇలా సూచిస్తున్నాయి
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## మీరు ఎదుర్కొనే ఇతర పేరు మార్పులు

దీని నుంచి [మైగ్రేషన్ గైడ్](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` ఇప్పుడు ఇలా ఉంటుంది `MCPError`
  ([McpError పేరు మార్చబడింది](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` తొలగించబడింది. దీన్ని ఉపయోగించండి `streamable_http_client`, లేదా ఒక
  URL స్ట్రింగ్‌ను దీనికి పంపండి `Client`
  ([streamablehttp_client తొలగించబడింది](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` మరియు `httpx-sse` వీటితో భర్తీ చేయబడ్డాయి `httpx2`
  ([httpx2 మార్పిడి](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- మీ stdio వర్క్‌ఫ్లో సర్వర్ ప్రారంభించే sampling, elicitation లేదా
  rootsపై ఆధారపడితే, గైడ్ ఇలా పంపాలని చెబుతుంది `mode="legacy"`. 2026-07-28 కనెక్షన్
  వాటిని దీనితో తిరస్కరిస్తుంది `NoBackChannelError`.

## భాగస్వామ్య ట్రాన్స్‌క్రిప్ట్‌ను నడపండి

ఈ [స్టేట్‌లెస్ కోర్ పాఠం](../../17-stateless-core/README.md) ఒక
[వైర్ ట్రాన్స్‌క్రిప్ట్‌ను కలిగి ఉంది](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) ప్రతి
భాషలోని సర్వర్ మళ్లీ ప్లే చేయాలి. దీని నుంచి
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

ఇలా ఆశించండి `Ran 1 test` మరియు `OK`. ఈ కార్డ్ కోసం ఆ ఫలితం గమనించబడింది.

తర్వాత, ఈ ల్యాబ్ పరీక్షల సమూహాన్ని ఇక్కడి నుంచి నడపండి
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (దాని
[READMEను చూడటానికి](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

ఇలా ఆశించండి `Ran 20 tests` మరియు `OK`.

తిరిగి వెళ్లండి [పాఠం అవలోకనానికి](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->