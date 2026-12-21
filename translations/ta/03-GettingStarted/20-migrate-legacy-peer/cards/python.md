# Python இடம்பெயர்வு வழிகாட்டி

> இந்தப் பாடம் குறிவைப்பது [MCP விவரக்குறிப்பு 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

இந்த வழிகாட்டியைப் பயன்படுத்தி Python MCP சேவையகத்தையும் கிளையண்டையும் SDK 1.x இலிருந்து
(2025-11-25 மற்றும் அதற்கு முந்தைய பதிப்புகளிலிருந்து) MCP Python SDK 2.3.0-க்கு மாற்றலாம் (2026-07-28). Python தான்
ஆய்வகத்தின் இயக்கக்கூடிய பாதை. இங்குள்ள ஒவ்வொரு குறியீட்டுத் துண்டும் தடமும் `mcp==2.3.0`
Python 3.13-இல். அதிகாரப்பூர்வ வழிகாட்டி
[v2-க்கு இடம்பெயர்தல்](https://py.sdk.modelcontextprotocol.io/migration/).

## சேவையகம்: `FastMCP` ஆகிறது `MCPServer`

வழிகாட்டியின்
[FastMCP என்பது MCPServer என மறுபெயரிடப்பட்டது](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
பகுதி இந்த மறுபெயரிடலை விளக்குகிறது. இப்போது `mcp.server.fastmcp` தொகுப்பு இல்லை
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

ஒரு கருவிக்குள், `ctx.fastmcp` இப்போது `ctx.mcp_server`. உங்கள் `@server.tool()`
செயல்பாடுகள் மற்றபடி மாறுவதில்லை. stdio-வில், `server.run()` பதிலளிப்பது
`server/discover` மற்றும் ஒவ்வொரு கோரிக்கைக்குமான `_meta` 2026-07-28-க்காக, மேலும் இது இன்னமும் ஏற்கிறது
ஒரு `initialize` பழைய கிளையண்டிலிருந்து வரும் handshake-ஐ. அதனால்தான் ஒரு செயல்முறை
கீழே உள்ள முந்தைய மற்றும் தற்போதைய தடங்கள் இரண்டையும் உருவாக்க முடியும்.

## கிளையண்ட்: வெளிப்படையான அடுக்கமைப்பு ஆகிறது `Client(target)`

1.x-இல், மூன்று அடுக்குகளை நீங்களே உருவாக்கினீர்கள்: ஒரு போக்குவரத்து அடுக்கு, ஒரு அமர்வு, மற்றும் ஒரு
`initialize` handshake. அந்த அடுக்கமைப்பு 2.3.0-இலும் இயங்குகிறது, மேலும் இது இன்னமும் பேசுவது
2025-11-25. ஆய்வகம் முந்தைய தடத்தைப் பதிவு செய்வது இப்படித்தான் (`capture_before` இல்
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

2.3.0-இல், `Client` மூன்று அடுக்குகளையும் கையாளுகிறது, மேலும் நெறிமுறையை இதைப் பயன்படுத்தித் தேர்ந்தெடுக்கிறது `mode`
([வாடிக்கையாளர் இயல்பாக mode='auto' என அமைக்கப்படும்](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | முதலில் கம்பியில் என்ன செல்கிறது | இதற்கு எதிராக `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (இயல்புநிலை) | `server/discover`. பழைய பதில் வந்தால், இதற்குத் திரும்புகிறது `initialize`. | `2026-07-28` |
| `"2026-07-28"` | ஒன்றுமில்லை. சோதனைக்காக முன்கூட்டியே கேட்காமல் கிளையண்ட் பதிப்பை ஏற்றுக்கொள்கிறது. | `2026-07-28` |
| `"legacy"` | `initialize`, 1.x போலவே பைட்டுக்கு பைட். | `2025-11-25` |

மூன்றாவது நெடுவரிசையில் அச்சிடப்பட்டது `client.protocol_version` இயக்குவதன் மூலம் கிடைத்தது
ஒவ்வொரு பயன்முறையிலும் குறியீட்டுத் துண்டு. அந்த `mode` புலமும் அதன் ஆவணச் சரமும் உள்ள இடம்
`mcp/client/client.py` L335-342, மேலும் `Client.__aenter__` (L452-475) அதன்படி கிளைகள் பிரிகின்றன
: `"legacy"` அழைக்கிறது `initialize`, `"auto"` அழைக்கிறது `negotiate_auto`, மேலும் ஒரு
நிலையான பதிப்பு அழைக்கிறது `adopt` முன்கூட்டியே கேட்காமல் (L467).

### அவற்றை நம்புவதற்கு முன் தெரிந்துகொள்ள வேண்டிய இரண்டு இயல்புநிலைகள்

- **`mode="auto"` ஏறத்தாழ எந்தப் பிழையிலும் மாற்று முறைக்குச் செல்கிறது.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) அழைக்கிறது `initialize()` ஒவ்வொரு JSON-RPC
  பிழைக்கும், பரஸ்பரமாகப் பொருந்தும் பதிப்பு இல்லாத -32022 பிழையைத் தவிர (L71-81). HTTP-யில்,
  போக்குவரத்து அடுக்கு வெறும் 401 பதிலை JSON-RPC பிழையாக மாற்றுகிறது; எனவே விடுபட்ட டோக்கன்
  இணைப்பைத் தரமிறக்குகிறது. சோதனை
  `test_sdk_auto_mode_downgrades_on_a_bare_401` அதைப் பதிவு செய்கிறது. ஆய்வகத்தின்
  `negotiate()` இன்னும் கடுமையானது: அனுமதிப் பிழை அல்லது HTTP 401/403 ஆகியவை ஒருபோதும் ஒரு பதிப்புக் காலத்தைத் தேர்ந்தெடுப்பதில்லை
  .
- **நிலையான பதிப்பைத் தேர்ந்தெடுத்த ஒன்று `mode` முன்கூட்டியே எந்தக் கேள்வியையும் அனுப்பாது.** இதற்கான ஆதரவைச் சரிபார்க்காத பழைய சேவையகத்திடம்
  என்பதை `initialize`முதல் கோரிக்கையே உங்கள் உண்மையான `tools/call`ஆகும்; பழைய
  சேவையகம் அதை இயக்கிவிடும். அதன் பிறகு பதிலில்
  இல்லாததால், SDK பதிலை நிராகரிக்கிறது `resultType`. சோதனை
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` கிளையண்ட் கவனிப்பதற்கு முன்பே அழைப்பு இயங்கியதை
  காட்டுகிறது. பக்கவிளைவுகள் முக்கியமானவை என்றால், முதலில் முன்கூட்டியே கேளுங்கள்
  பயன்படுத்தி `negotiate()` இந்த ஆய்வகத்தில், அல்லது `mode="auto"` உங்கள் சொந்த அங்கீகாரக் கையாளுதலுடன்
  பயன்படுத்துங்கள்.

இல் உள்ள முன்கூட்டிய கேள்விக்கான காலக்கெடு `mode="auto"` ஆகும் `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68). அது ஒரு `Client` வாதம் அல்ல; எனவே ஆய்வகத்தின்
`negotiate()` என்பதைப் பயன்படுத்துகிறது `probe_timeout` அதற்குப் பதிலாக, சோதனைகள் 0.5 வினாடிகளை வழங்குகின்றன.

## பதிவுசெய்யப்பட்ட தடம்

இதோ அதே `get_forecast` அதே `modern_peer.py`எதிரான அழைப்பு,
சேமிக்கப்பட்ட தடங்களிலிருந்து. வரிகள் இதைப் பயன்படுத்திச் சுருக்கப்பட்டுள்ளன `…`.

**முன்பு** (`traces/before-2025-11-25.jsonl`): ஒரு handshake, பின்னர் வெறும் கோரிக்கைகள்.

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**பிறகு** (`traces/after-2026-07-28.jsonl`): ஒரு முன்கூட்டிய கேள்வி, பின்னர் ஒவ்வொரு கோரிக்கையும்
அதனதன் `_meta`கொண்டிருக்கும்; ஒவ்வொரு முடிவிலும் ஒரு `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

மறுபெயரிடப்பட்ட இறக்குமதிகள் இவற்றில் எதையும் காட்டாது. தடம் காட்டுகிறது: `initialize`இல்லை,
`notifications/initialized`இல்லை, மேலும் ஒவ்வொரு கோரிக்கையிலும் ஒரு பதிப்பு உள்ளது. `prove_revision()`
உள்ள `probe_client.py` ஒரு தடத்தைப் படித்து, `legacy 2025-11-25` என்பதை
முதல் கோப்பிற்கும், `modern 2026-07-28` இரண்டாவது கோப்பிற்கும் திருப்பித் தருகிறது.
`test_committed_traces_prove_old_and_new` அதைச் சரிபார்க்கிறது; மேலும்
`test_fresh_captures_match_the_committed_traces` புதிய பதிவு ஒன்று
சேமிக்கப்பட்ட கோப்புகளிலிருந்து வேறுபட்டால் தோல்வியடைகிறது.

## SDK 2.3 சோதிக்கும் நிபந்தனைகள் `x-mcp-header` ஒரு கருவியைப் பதிவு செய்யும்போது

2026-07-28 கருவிகள் பக்கம் கூறுவது `x-mcp-header` “இவை மட்டுமே பயன்படுத்தப்பட வேண்டும்
அடிப்படை வகைகளைக் கொண்ட அளவுருக்களுக்கு (முழு எண், சரம், பூலியன்). இதன் வகை
எண்ணாக இருக்கும் அளவுருக்கள் அனுமதிக்கப்படுவதில்லை”
([கருவி வரையறைகள்](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
2.3.0 முதல், SDK இதை கிளையண்ட்
அழைக்கும்போது அல்ல, கருவியைப் பதிவு செய்யும்போதே அமல்படுத்துகிறது. அந்த
[2.3.0 வெளியீட்டுக் குறிப்புகள்](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
கூறுகின்றன `@mcp.tool()`, `add_tool`, மேலும் `Tool.from_function` எழுப்பும்
`InvalidSignature` (PR #3620). நிறுவப்பட்ட SDK-இல், அந்தப் பிழை எழுப்பப்படும் இடம்
`mcp/server/mcpserver/tools/base.py` L109; விதிகள் உள்ள இடம்
`mcp/shared/inbound.py` L191-232.

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` அதை நிரூபிக்கிறது: அந்த `float`
அளவுரு அலங்காரியின் இடத்திலேயே பிழையை எழுப்புகிறது; அதே குறிப்பு கொண்ட `str`
அளவுரு பதிவு செய்யப்படுகிறது. 1.x சேவையகத்தில் தலைப்பு குறிப்பு ஒரு `float`,
`str | None`பட்டியல் அல்லது enum அளவுருவில் இருந்திருந்தால், இப்போது இறக்குமதி நேரத்தில் தோல்வியடையும். ஒரு
விருப்பத் தலைப்புக்கு, வெளியீட்டுக் குறிப்புகள் தருவது
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## நீங்கள் சந்திக்கக்கூடிய பிற மறுபெயரிடல்கள்

இடம்பெயர்வு வழிகாட்டியின்படி [இடம்பெயர்வு வழிகாட்டி](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` இப்போது `MCPError`
  ([McpError மறுபெயரிடப்பட்டது](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` நீக்கப்பட்டுள்ளது. இதைப் பயன்படுத்தவும் `streamable_http_client`, அல்லது ஒரு
  URL சரத்தை `Client`
  ([streamablehttp_client நீக்கப்பட்டது](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` மற்றும் `httpx-sse` இவற்றால் மாற்றப்பட்டுள்ளன `httpx2`
  ([httpx2 மாற்றீடு](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- உங்கள் stdio பணிச்சூழல் சேவையகம் தொடங்கும் sampling, elicitation அல்லது
  roots ஆகியவற்றைச் சார்ந்திருந்தால், இதைப் பயன்படுத்துமாறு வழிகாட்டி கூறுகிறது `mode="legacy"`. 2026-07-28 இணைப்பு
  அவற்றை இதனுடன் மறுக்கிறது `NoBackChannelError`.

## பகிரப்பட்ட உரையாடல் பதிவை இயக்கவும்

இந்த [நிலையற்ற மையப் பாடத்தில்](../../17-stateless-core/README.md) ஒரு
[கம்பி உரையாடல் பதிவு](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) ஒவ்வொரு
மொழியின் சேவையகமும் மீண்டும் இயக்க வேண்டியது உள்ளது. இதிலிருந்து
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

எதிர்பார்க்கவும் `Ran 1 test` மற்றும் `OK`. இந்த வழிகாட்டிக்காக அந்த முடிவு கவனிக்கப்பட்டது.

பிறகு இந்த ஆய்வகத்தின் சோதனைத் தொகுப்பை இங்கிருந்து இயக்கவும்
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (அதன்
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

எதிர்பார்க்கவும் `Ran 20 tests` மற்றும் `OK`.

திரும்பிச் செல்லவும் [பாடத்தின் மேலோட்டத்துக்கு](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->