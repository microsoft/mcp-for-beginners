# Python स्थलांतर कार्ड

> या धड्यात लक्ष्य आहे [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Python MCP सर्व्हर आणि क्लायंटला SDK 1.x मधून स्थलांतरित करण्यासाठी हे कार्ड वापरा
(2025-11-25 आणि त्यापूर्वीच्या आवृत्त्यांमधून) MCP Python SDK 2.3.0 मध्ये (2026-07-28). Python हा
लॅबचा चालवता येणारा ट्रॅक आहे. इथले प्रत्येक स्निपेट आणि ट्रेस यासह चालवले गेले `mcp==2.3.0`
Python 3.13 वर. अधिकृत मार्गदर्शक आहे
[v2 मध्ये स्थलांतर](https://py.sdk.modelcontextprotocol.io/migration/).

## सर्व्हर: `FastMCP` असे होते `MCPServer`

मार्गदर्शकातील
[FastMCP चे नाव बदलून MCPServer](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
हा विभाग नावबदल स्पष्ट करतो. आता `mcp.server.fastmcp` पॅकेज अस्तित्वात नाही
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

टूलमध्ये, `ctx.fastmcp` आता आहे `ctx.mcp_server`. अन्यथा तुमची `@server.tool()`
फंक्शन्स बदलत नाहीत. stdio वर, `server.run()` उत्तर देते
`server/discover` आणि प्रत्येक विनंतीसाठीचे `_meta` 2026-07-28 साठी, आणि तरीही ते स्वीकारते
एक `initialize` जुन्या क्लायंटकडून हँडशेक. म्हणूनच एक प्रक्रिया खालील आधीचे आणि नंतरचे दोन्ही ट्रेस
तयार करू शकते.

## क्लायंट: स्पष्ट स्तररचना आता होते `Client(target)`

1.x मध्ये, तुम्ही स्वतः तीन स्तर तयार करत होता: एक ट्रान्सपोर्ट, एक सेशन आणि एक
`initialize` हँडशेक. ही स्तररचना अजूनही 2.3.0 वर चालते आणि अजूनही बोलते
2025-11-25. लॅब आधीचा ट्रेस अशा प्रकारे नोंदवते (`capture_before` मध्ये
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

2.3.0 मध्ये, `Client` तिन्ही स्तरांची जबाबदारी घेतो आणि प्रोटोकॉल निवडतो `mode`
([क्लायंटचा डीफॉल्ट mode='auto' असतो](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | सुरुवातीला वायरवर काय जाते | याच्या विरुद्ध `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (डीफॉल्ट) | `server/discover`. जुन्या उत्तरावर, यावर परत येते `initialize`. | `2026-07-28` |
| `"2026-07-28"` | काहीच नाही. क्लायंट कोणतीही चाचणी न करता आवृत्ती स्वीकारतो. | `2026-07-28` |
| `"legacy"` | `initialize`, अगदी 1.x प्रमाणे बाइट-बाय-बाइट. | `2025-11-25` |

तिसऱ्या स्तंभात चालवल्यानंतर छापलेले `client.protocol_version` दाखवले आहे
प्रत्येक मोडसह स्निपेट. येथे `mode` फील्ड आणि त्याचे docstring आहेत
`mcp/client/client.py` L335-342 येथे, आणि `Client.__aenter__` (L452-475) शाखा
त्यावर: `"legacy"` कॉल करते `initialize`, `"auto"` कॉल करते `negotiate_auto`आणि
पिन केलेले कॉल करते `adopt` चाचणी न करता (L467).

### यांवर अवलंबून राहण्यापूर्वी जाणून घ्यावेत असे दोन डीफॉल्ट

- **`mode="auto"` जवळजवळ कोणत्याही त्रुटीवर फॉलबॅक करते.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) कॉल करते `initialize()` प्रत्येक JSON-RPC
  त्रुटीसाठी, परस्पर सामायिक आवृत्ती नसताना येणारी -32022 त्रुटी वगळता (L71-81). HTTP वर,
  ट्रान्सपोर्ट साध्या 401 प्रतिसादाचे JSON-RPC त्रुटीत रूपांतर करतो, त्यामुळे टोकन नसल्यास
  कनेक्शन डाउनग्रेड होते. चाचणी
  `test_sdk_auto_mode_downgrades_on_a_bare_401` याची नोंद करते. लॅबचे
  `negotiate()` अधिक कठोर आहे: परवानगीची त्रुटी किंवा HTTP 401/403 कधीही निवडत नाही
  एखादा कालखंड.
- **पिन केलेला `mode` कोणतीही चाचणी पाठवत नाही.** जुन्या सर्व्हरशी संवाद साधताना, जो तपासत नाही
  साठी `initialize`, पहिली विनंती ही तुमची प्रत्यक्ष `tools/call`असते, आणि जुना
  सर्व्हर ती चालवतो. त्यानंतर SDK उत्तर नाकारतो, कारण निकालात
  नसते `resultType`हे दाखवते
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` कॉल क्लायंटच्या लक्षात येण्यापूर्वीच चालली. दुष्परिणाम महत्त्वाचे असतील, तर आधी चाचणी करा
  मध्ये
  या लॅबमध्ये, किंवा वापरा `negotiate()` तुमच्या स्वतःच्या प्रमाणीकरणासह `mode="auto"` हाताळणी.
  मध्ये असलेला

चाचणीचा कालबाह्य वेळ `mode="auto"` आहे `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68). तो `Client` आर्ग्युमेंट नाही, त्यामुळे लॅबचा
`negotiate()` वापर करतो `probe_timeout` त्याऐवजी, आणि चाचण्यांमध्ये 0.5 सेकंद दिले आहेत.

## नोंदवलेला ट्रेस

हेच `get_forecast` त्याच `modern_peer.py`च्या विरुद्ध असलेले कॉल आहे,
कमिट केलेल्या ट्रेसमधून. ओळींची लांबी कमी करण्यासाठी `…`.

**आधी** (`traces/before-2025-11-25.jsonl`): आधी हँडशेक, मग साध्या विनंत्या.

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**नंतर** (`traces/after-2026-07-28.jsonl`): आधी एक चाचणी, मग प्रत्येक विनंती
स्वतःचा `_meta`फील्ड घेऊन जाते, आणि प्रत्येक निकालात एक `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

आयातांची नावे बदलल्याने यापैकी काहीही दिसत नाही. ट्रेसमध्ये दिसते: नाही `initialize`, नाही
`notifications/initialized`, आणि प्रत्येक विनंतीत आवृत्ती. `prove_revision()`
मधील `probe_client.py` ट्रेस वाचते आणि परत करते `legacy 2025-11-25` पहिल्या फाइलसाठी
आणि दुसऱ्यासाठी `modern 2026-07-28` याची तपासणी करते, आणि
`test_committed_traces_prove_old_and_new` नवीन कॅप्चर
`test_fresh_captures_match_the_committed_traces` कमिट केलेल्या फाइल्सपेक्षा वेगळे असल्यास अयशस्वी होते.
SDK 2.3 तपासण्या

## टूल नोंदवताना `x-mcp-header` 2026-07-28 च्या टूल्स पृष्ठावर म्हटले आहे

"फक्त यांनाच लागू केले `x-mcp-header` पाहिजे
आदिम प्रकारांचे पॅरामीटर्स (integer, string, boolean). यांसारख्या पॅरामीटर्सना
number हा प्रकार परवानगीचा नाही"
([टूलच्या व्याख्या](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
2.3.0 पासून, SDK टूल नोंदवतानाच याची अंमलबजावणी करते; क्लायंट
ते कॉल करतो तेव्हा नाही. त्या
[2.3.0 च्या रिलीज नोट्स](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
असे सांगतात `@mcp.tool()`, `add_tool`, आणि `Tool.from_function` वाढवतात
`InvalidSignature` (PR #3620). इंस्टॉल केलेल्या SDK मध्ये, raise येथे आहे
`mcp/server/mcpserver/tools/base.py` L109 येथे, आणि नियम येथे आहेत
`mcp/shared/inbound.py` L191-232.

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` हे सिद्ध करते: `float`
पॅरामीटर डेकोरेटरवर त्रुटी देतो, पण हाच अॅनोटेशन असलेला `str`
पॅरामीटर नोंदवला जातो. 1.x सर्व्हरमध्ये एखाद्या `float`,
`str | None`पॅरामीटरवर header अॅनोटेशन असल्यास, तो आता import वेळी अयशस्वी होतो. पर्यायी
header साठी, रिलीज नोट्समध्ये दिले आहे
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## तुमच्या वाट्याला येणारे इतर नावबदल

यावरून [स्थलांतर मार्गदर्शक](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` आता आहे `MCPError`
  ([McpError चे नाव बदलले](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` काढून टाकले आहे. वापरा `streamable_http_client`, किंवा
  ला URL स्ट्रिंग द्या `Client`
  ([streamablehttp_client काढून टाकले](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` आणि `httpx-sse` यांच्या जागी वापरले आहेत `httpx2`
  ([httpx2 स्वॅप](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- तुमची stdio कार्यपद्धती सर्व्हरने सुरू केलेल्या sampling, elicitation किंवा
  roots वर अवलंबून असल्यास, मार्गदर्शकानुसार द्या `mode="legacy"`. 2026-07-28 चे कनेक्शन
  त्यांना नाकारते `NoBackChannelError`.

## सामायिक ट्रान्स्क्रिप्ट चालवा

या [स्टेटलेस कोअर धड्यात](../../17-stateless-core/README.md) एक
[वायर ट्रान्स्क्रिप्ट](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) आहे, जी प्रत्येक
भाषेच्या सर्व्हरने पुन्हा चालवली पाहिजे. येथून
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

अपेक्षा करा `Ran 1 test` आणि `OK`. हा परिणाम या कार्डसाठी पाहण्यात आला.

त्यानंतर या लॅबचा चाचणी संच येथून चालवा
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (त्याचे पहा
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

अपेक्षा करा `Ran 20 tests` आणि `OK`.

परत जा [धड्याच्या आढाव्याकडे](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->