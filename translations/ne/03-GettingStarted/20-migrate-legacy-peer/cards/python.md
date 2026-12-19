# Python माइग्रेसन कार्ड

> यो पाठले लक्ष्य राख्छ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Python MCP सर्भर र क्लाइन्टलाई SDK 1.x बाट सार्न यो कार्ड प्रयोग गर्नुहोस्
(2025-11-25 र त्यसभन्दा अघिका संस्करणहरू) MCP Python SDK 2.3.0 मा (2026-07-28)। Python यसको
प्रयोगशालाको चलाउन मिल्ने ट्र्याक हो। यहाँका सबै स्निपेट र ट्रेसहरू `mcp==2.3.0`
मा Python 3.13 प्रयोग गरी चलाइएका हुन्। आधिकारिक गाइड
[v2 मा माइग्रेट गर्ने](https://py.sdk.modelcontextprotocol.io/migration/).

## सर्भर: `FastMCP` बन्छ `MCPServer`

गाइडको
[FastMCP को नाम परिवर्तन गरी MCPServer राखिएको](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
खण्डले नाम परिवर्तनबारे बताउँछ। `mcp.server.fastmcp` प्याकेज अब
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

कुनै टुलभित्र, `ctx.fastmcp` अब `ctx.mcp_server`। तपाईंका `@server.tool()`
फङ्सनहरू अन्यथा परिवर्तन हुँदैनन्। stdio मा, `server.run()` ले जवाफ दिन्छ
`server/discover` र प्रति-अनुरोध `_meta` 2026-07-28 का लागि, र यसले अझै पनि
एउटा `initialize` पुरानो क्लाइन्टसँगको ह्यान्डसेक स्वीकार गर्छ। त्यसैले एउटा प्रक्रियाले तलका पुरानो र नयाँ दुवै ट्रेसहरू
उत्पन्न गर्न सक्छ।

## क्लाइन्ट: स्पष्ट तहहरू अब `Client(target)`

1.x मा, तपाईंले तीन तह आफैँ बनाउनुभयो: एउटा ट्रान्सपोर्ट, एउटा सेसन, र एउटा
`initialize` ह्यान्डसेक। त्यो तहगत संरचना 2.3.0 मा पनि चल्छ, र यसले अझै पनि
2025-11-25 सँग संवाद गर्छ। प्रयोगशालाले पुरानो ट्रेस यसरी कैद गर्छ (`capture_before` मा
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

2.3.0 मा, `Client` ले तीनै तहको जिम्मा लिन्छ र प्रोटोकल चयन गर्छ `mode`
([क्लाइन्टको पूर्वनिर्धारित मोड 'auto' हुन्छ](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | पहिले तारमार्फत के जान्छ | यससँग `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (पूर्वनिर्धारित) | `server/discover`। पुरानो शैलीको जवाफ आएमा, यसले पछाडि फर्केर प्रयोग गर्छ `initialize`. | `2026-07-28` |
| `"2026-07-28"` | केही पनि होइन। क्लाइन्टले कुनै प्रोब नगरी संस्करण अपनाउँछ। | `2026-07-28` |
| `"legacy"` | `initialize`, 1.x मा जस्तै बाइट-बाइटमा। | `2025-11-25` |

तेस्रो स्तम्भमा चलाउँदा छापिएको `client.protocol_version` देखाइएको छ
हरेक मोडमा स्निपेट। `mode` फिल्ड र यसको docstring
`mcp/client/client.py` L335-342 मा छन्, र `Client.__aenter__` (L452-475 का) शाखाहरू
त्यसमा निर्भर छन्: `"legacy"` कल गर्छ `initialize`, `"auto"` कल गर्छ `negotiate_auto`, र
पिन गरिएकोले कल गर्छ `adopt` प्रोब नगरी (L467).

### भर पर्नुअघि जान्नुपर्ने दुई पूर्वनिर्धारित व्यवहार

- **`mode="auto"` लगभग कुनै पनि त्रुटिमा पछाडि फर्कन्छ.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) कल गर्छ `initialize()` हरेक JSON-RPC
  त्रुटिका लागि, आपसी संस्करण नमिलेको -32022 बाहेक (L71-81)। HTTP माथि,
  ट्रान्सपोर्टले खाली 401 लाई JSON-RPC त्रुटिमा रूपान्तरण गर्छ, त्यसैले टोकन नभएमा
  कनेक्सनलाई डाउनग्रेड गर्छ। परीक्षणले
  `test_sdk_auto_mode_downgrades_on_a_bare_401` यो अभिलेख गर्छ। यस प्रयोगशालाको
  `negotiate()` अझ कडा छ: अनुमति त्रुटि वा HTTP 401/403 ले कहिल्यै चयन गर्दैन
  कुनै युग।
- **पिन गरिएको `mode` ले कुनै प्रोब पठाउँदैन.** जाँच नगर्ने पुरानो सर्भरमा
  को `initialize`पहिलो अनुरोध नै तपाईंको वास्तविक `tools/call`हुन्छ, र पुरानो
  सर्भरले त्यसलाई चलाउँछ। SDK ले त्यसपछि जवाफ अस्वीकार गर्छ, किनकि नतिजामा
  छैन `resultType`। परीक्षणले
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` देखाउँछ
  क्लाइन्टले थाहा पाउनुअघि नै कल चलिसकेको थियो। साइड इफेक्टहरू महत्त्वपूर्ण छन् भने, पहिले प्रोब गर्नुहोस्
  प्रयोग गरेर `negotiate()` यस प्रयोगशालामा, वा आफ्नै प्रमाणीकरण `mode="auto"` ह्यान्डलिङसहित प्रयोग गर्नुहोस्
  ।

मा रहेको प्रोब टाइमआउट `mode="auto"` हो `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68)। यो `Client` आर्गुमेन्ट होइन, त्यसैले प्रयोगशालाको
`negotiate()` यसको सट्टा लिन्छ, र परीक्षणहरूमा 0.5 सेकेन्ड पास हुन्छ `probe_timeout` ।

## कैद गरिएको ट्रेस

यहाँ उही `get_forecast` कल उही `modern_peer.py`सँग गरिएको छ, यहाँबाट
प्रतिबद्ध ट्रेसहरू। लाइनहरूलाई `…`.

**पहिले** (`traces/before-2025-11-25.jsonl`)ले ट्रिम गरिएको छ: ह्यान्डसेक, त्यसपछि खाली अनुरोधहरू।

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**पछि** (`traces/after-2026-07-28.jsonl`): एउटा प्रोब, त्यसपछि हरेक अनुरोध
आफ्नै `_meta`बोक्छ, र हरेक नतिजामा एउटा `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

नाम परिवर्तन गरिएका इम्पोर्टहरूले योमध्ये केही देखाउँदैनन्। ट्रेसले भने देखाउँछ: कुनै `initialize`छैन, कुनै
`notifications/initialized`छैन, र हरेक अनुरोधमा संस्करण छ। `prove_revision()`
मा `probe_client.py` ले ट्रेस पढ्छ र `legacy 2025-11-25` फर्काउँछ
पहिलो फाइलका लागि र `modern 2026-07-28` दोस्रो फाइलका लागि।
`test_committed_traces_prove_old_and_new` ले त्यसको जाँच गर्छ, र
`test_fresh_captures_match_the_committed_traces` नयाँ क्याप्चर
प्रतिबद्ध फाइलहरूसँग फरक भएमा असफल हुन्छ।

## SDK 2.3 का जाँचहरू `x-mcp-header` टुल दर्ता गर्दा

2026-07-28 को टुल्स पृष्ठले भन्छ `x-mcp-header` “MUST केवल
आदिम प्रकारका प्यारामिटरहरूमा लागू गर्नुपर्छ (integer, string, boolean). भएका प्यारामिटरहरू
number प्रकारका हुन अनुमति छैन”
([टुल परिभाषाहरू](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
2.3.0 देखि, SDK ले टुल दर्ता गर्दा यो नियम लागू गर्छ, क्लाइन्टले
त्यसलाई कल गर्दा होइन।
[2.3.0 को रिलिज नोटहरू](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
भन्छन् `@mcp.tool()`, `add_tool`, र `Tool.from_function` त्रुटि निकाल्छ
`InvalidSignature` (PR #3620). स्थापित SDK मा, त्रुटि यहाँ निकालिन्छ
`mcp/server/mcpserver/tools/base.py` L109 मा, र नियमहरू
`mcp/shared/inbound.py` L191-232 मा छन्।

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` ले यो प्रमाणित गर्छ: `float`
डेकोरेटरमा प्यारामिटरले त्रुटि निकाल्छ, तर यही एनोटेसन भएको `str`
प्यारामिटर दर्ता हुन्छ। यदि 1.x सर्भरमा कुनै `float`,
`str | None`प्यारामिटर, सूची वा enum प्यारामिटरमा हेडर एनोटेसन थियो भने, अब इम्पोर्ट गर्ने बेलामै असफल हुन्छ। वैकल्पिक हेडरका लागि, रिलिज नोटहरूले
दिएका छन्
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## तपाईंले भेट्ने अन्य नाम परिवर्तनहरू

बाट [माइग्रेसन गाइड](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` अब `MCPError`
  ([McpError को नाम परिवर्तन गरी](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` हटाइएको छ। यसको सट्टा प्रयोग गर्नुहोस् `streamable_http_client`, वा एउटा
  URL स्ट्रिङ पास गर्नुहोस् `Client`
  ([streamablehttp_client हटाइएको](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` र `httpx-sse` लाई प्रतिस्थापन गरिएको छ `httpx2`
  ([httpx2 स्वाप](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- यदि तपाईंको stdio कार्यप्रवाह सर्भरले सुरु गर्ने sampling, elicitation वा
  roots मा निर्भर छ भने, गाइडले पास गर्न भन्छ `mode="legacy"`। 2026-07-28 को कनेक्सनले
  ती अनुरोध अस्वीकार गर्छ `NoBackChannelError`.

## साझा ट्रान्सक्रिप्ट चलाउनुहोस्

यस [स्टेटलेस कोर पाठ](../../17-stateless-core/README.md) मा एउटा
[वायर ट्रान्सक्रिप्ट](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) छ, जसलाई हरेक
भाषाको सर्भरले पुनः चलाउनुपर्छ।
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

अपेक्षा गर्नुहोस् `Ran 1 test` र `OK`। त्यो नतिजा यस कार्डका लागि अवलोकन गरिएको थियो।

त्यसपछि यस प्रयोगशालाको टेस्ट सुइट चलाउनुहोस्
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (यसको
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

अपेक्षा गर्नुहोस् `Ran 20 tests` र `OK`.

मा फर्कनुहोस् [पाठको अवलोकन](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->