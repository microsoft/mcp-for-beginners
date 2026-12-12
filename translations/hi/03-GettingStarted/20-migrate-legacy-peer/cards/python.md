# Python माइग्रेशन कार्ड

> यह पाठ लक्षित करता है [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Python MCP सर्वर और क्लाइंट को SDK 1.x से स्थानांतरित करने के लिए इस कार्ड का उपयोग करें
(2025-11-25 और उससे पहले के संस्करण) MCP Python SDK 2.3.0 पर (2026-07-28)तक। Python ही
लैब का चलाने योग्य ट्रैक है। यहाँ के हर स्निपेट और ट्रेस को चलाया गया था `mcp==2.3.0`
Python 3.13 पर। आधिकारिक गाइड है
[v2 पर माइग्रेट करना](https://py.sdk.modelcontextprotocol.io/migration/).

## सर्वर: `FastMCP` बन जाता है `MCPServer`

गाइड का
[FastMCP का नाम बदलकर MCPServer किया गया](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
अनुभाग नाम बदलने का विवरण देता है। `mcp.server.fastmcp` पैकेज अब मौजूद नहीं है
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

किसी टूल के भीतर, `ctx.fastmcp` अब है `ctx.mcp_server`। अन्यथा आपके `@server.tool()`
फ़ंक्शन नहीं बदलते। stdio पर, `server.run()` उत्तर देता है
`server/discover` और हर अनुरोध के लिए `_meta` 2026-07-28 के लिए, और यह अब भी स्वीकार करता है
एक `initialize` पुराने क्लाइंट से हैंडशेक। इसी कारण एक प्रक्रिया नीचे दिए गए पहले और बाद के दोनों ट्रेस
बना सकती है।

## क्लाइंट: स्पष्ट लेयरिंग अब बनती है `Client(target)`

1.x में, आपने खुद तीन लेयर बनाई थीं: एक ट्रांसपोर्ट, एक सेशन और एक
`initialize` हैंडशेक। यह लेयरिंग 2.3.0 पर भी चलती है, और अब भी बोलती है
2025-11-25। इसी तरह लैब पहले वाला ट्रेस कैप्चर करती है (`capture_before` में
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

2.3.0 में, `Client` तीनों लेयर संभालता है और प्रोटोकॉल चुनता है `mode`
([क्लाइंट का डिफ़ॉल्ट mode='auto' है](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | सबसे पहले वायर पर क्या जाता है | इसके विरुद्ध `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (डिफ़ॉल्ट) | `server/discover`। पुराने उत्तर पर, यह वापस `initialize`. | `2026-07-28` |
| `"2026-07-28"` | कुछ नहीं। क्लाइंट बिना किसी जाँच के संस्करण अपना लेता है। | `2026-07-28` |
| `"legacy"` | `initialize`, बिल्कुल 1.x की तरह बाइट-दर-बाइट। | `2025-11-25` |

तीसरा कॉलम चलाने पर प्रिंट हुआ `client.protocol_version` दिखाता है
हर मोड के साथ स्निपेट। `mode` फ़ील्ड और उसका डॉकस्ट्रिंग यहाँ हैं
`mcp/client/client.py` L335-342 पर, और `Client.__aenter__` (L452-475 पर) शाखाएँ
इसके आधार पर चलती हैं: `"legacy"` कॉल करता है `initialize`, `"auto"` कॉल करता है `negotiate_auto`, और एक
पिन कॉल करता है `adopt` बिना किसी जाँच के (L467 पर).

### इन पर भरोसा करने से पहले जानने योग्य दो डिफ़ॉल्ट

- **`mode="auto"` लगभग किसी भी त्रुटि पर वापस चला जाता है.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) कॉल करता है `initialize()` हर JSON-RPC
  त्रुटि के लिए, सिवाय उस -32022 के जिसमें कोई साझा संस्करण न हो (L71-81)। HTTP पर,
  ट्रांसपोर्ट बिना विवरण वाले 401 को JSON-RPC त्रुटि में बदल देता है, इसलिए गुम टोकन
  कनेक्शन को डाउनग्रेड कर देता है। परीक्षण
  `test_sdk_auto_mode_downgrades_on_a_bare_401` इसे दर्ज करता है। लैब का
  `negotiate()` अधिक सख्त है: अनुमति त्रुटि या HTTP 401/403 कभी भी किसी संस्करण को नहीं चुनता
  ।
- **पिन किया गया `mode` कोई जाँच नहीं भेजता.** ऐसे पुराने सर्वर के सामने जो जाँच नहीं करता
  के लिए `initialize`पहला अनुरोध आपका असली `tools/call`होता है, और पुराना
  सर्वर उसे चलाता है। SDK बाद में जवाब अस्वीकार कर देता है, क्योंकि परिणाम में
  नहीं है `resultType`। परीक्षण
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` दिखाता है कि
  क्लाइंट को इसका पता चलने से पहले कॉल चल चुका था। यदि साइड इफ़ेक्ट महत्वपूर्ण हों, तो पहले जाँच करें
  के साथ `negotiate()` इस लैब में, या उपयोग करें `mode="auto"` अपने प्रमाणीकरण
  प्रबंधन के साथ।

में जाँच का टाइमआउट `mode="auto"` है `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68 पर)। यह `Client` आर्ग्युमेंट नहीं है, इसलिए लैब का
`negotiate()` इसके बजाय लेता है, `probe_timeout` और परीक्षण 0.5 सेकंड पास करते हैं।

## कैप्चर किया गया ट्रेस

यहाँ वही `get_forecast` कॉल उसी `modern_peer.py`के विरुद्ध है,
कमिट किए गए ट्रेस से। पंक्तियों को इसके साथ छोटा किया गया है `…`.

**पहले** (`traces/before-2025-11-25.jsonl`): एक हैंडशेक, फिर सादे अनुरोध।

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**बाद में** (`traces/after-2026-07-28.jsonl`): एक जाँच, फिर हर अनुरोध
अपना `_meta`साथ लेकर चलता है, और हर परिणाम में एक `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

नाम बदले गए इंपोर्ट से यह सब दिखाई नहीं देता। ट्रेस में दिखता है: न `initialize`है, न
`notifications/initialized`है, और हर अनुरोध पर एक संस्करण है। `prove_revision()`
में `probe_client.py` एक ट्रेस पढ़ता है और लौटाता है `legacy 2025-11-25` पहली फ़ाइल के लिए
और `modern 2026-07-28` दूसरी के लिए।
`test_committed_traces_prove_old_and_new` इसकी जाँच करता है, और
`test_fresh_captures_match_the_committed_traces` यदि नया कैप्चर
कमिट की गई फ़ाइलों से अलग हो तो विफल हो जाता है।

## SDK 2.3 की जाँचें `x-mcp-header` जब आप कोई टूल पंजीकृत करते हैं

2026-07-28 के टूल पृष्ठ में कहा गया है `x-mcp-header` "इन्हें केवल
आदिम प्रकार वाले पैरामीटर पर लागू किया जाना चाहिए (पूर्णांक, स्ट्रिंग, बूलियन)। जिन पैरामीटर का
प्रकार number है, वे अनुमत नहीं हैं"
([टूल परिभाषाएँ](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
2.3.0 से, SDK इसे टूल पंजीकृत करते समय लागू करता है, न कि तब जब कोई क्लाइंट
इसे कॉल करता है।
[2.3.0 रिलीज़ नोट्स](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
कहते हैं `@mcp.tool()`, `add_tool`, और `Tool.from_function` उत्पन्न करते हैं
`InvalidSignature` (PR #3620)। इंस्टॉल किए गए SDK में, यह त्रुटि यहाँ उठती है
`mcp/server/mcpserver/tools/base.py` L109 पर, और नियम यहाँ हैं
`mcp/shared/inbound.py` L191-232 पर।

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` यह सिद्ध करता है: `float`
पैरामीटर डेकोरेटर पर त्रुटि उठाता है, जबकि उसी एनोटेशन वाला `str`
पैरामीटर पंजीकृत हो जाता है। यदि 1.x सर्वर में किसी `float`,
`str | None`पैरामीटर पर हेडर एनोटेशन था, तो अब इंपोर्ट के समय ही विफलता होगी। किसी
वैकल्पिक हेडर के लिए, रिलीज़ नोट्स देते हैं
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## अन्य नाम परिवर्तन जिनका सामना होगा

से [माइग्रेशन गाइड](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` अब है `MCPError`
  ([McpError का नाम बदल दिया गया](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` हटा दिया गया है। उपयोग करें `streamable_http_client`, या एक
  URL स्ट्रिंग दें `Client`
  ([streamablehttp_client हटा दिया गया](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` और `httpx-sse` की जगह ये आए हैं `httpx2`
  ([httpx2 का बदलाव](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- यदि आपका stdio वर्कफ़्लो सर्वर द्वारा शुरू किए गए सैंपलिंग, एलिसिटेशन या
  रूट्स पर निर्भर करता है, तो गाइड के अनुसार यह पास करें `mode="legacy"`। 2026-07-28 का कनेक्शन
  इनसे इनकार करता है `NoBackChannelError`.

## साझा ट्रांसक्रिप्ट चलाएँ

इस [स्टेटलेस कोर पाठ](../../17-stateless-core/README.md) में एक
[वायर ट्रांसक्रिप्ट है](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) जिसे हर
भाषा के सर्वर को फिर से चलाना होगा। यहाँ से
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

अपेक्षा करें `Ran 1 test` और `OK`। यह परिणाम इस कार्ड के लिए देखा गया था।

फिर इस लैब का टेस्ट सूट यहाँ से चलाएँ
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (इसका
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

अपेक्षा करें `Ran 20 tests` और `OK`.

पर लौटें [पाठ के अवलोकन पर](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->