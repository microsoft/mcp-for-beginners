# Python ပြောင်းရွှေ့မှု အကျဉ်းချုပ်

> ဤသင်ခန်းစာသည် ရည်ရွယ်ထားသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ဤအကျဉ်းချုပ်ကို Python MCP server နှင့် client ကို SDK 1.x မှ ရွှေ့ပြောင်းရန် အသုံးပြုပါ
(2025-11-25 နှင့် ထိုမတိုင်မီ) သို့ MCP Python SDK 2.3.0 (2026-07-28). Python သည်
lab ၏ လက်တွေ့လုပ်ဆောင်နိုင်သော လမ်းကြောင်းဖြစ်သည်။ ဤနေရာရှိ snippet နှင့် trace အားလုံးကို `mcp==2.3.0`
ဖြင့် Python 3.13 တွင် run လုပ်ထားသည်။ တရားဝင်လမ်းညွှန်မှာ
[v2 သို့ ပြောင်းရွှေ့ခြင်း](https://py.sdk.modelcontextprotocol.io/migration/).

## Server: `FastMCP` ဖြစ်လာသည် `MCPServer`

လမ်းညွှန်၏
[FastMCP ကို MCPServer ဟု အမည်ပြောင်းထားသည်](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
ကဏ္ဍတွင် အမည်ပြောင်းလဲမှုကို ဖော်ပြထားသည်။ `mcp.server.fastmcp` package သည်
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

tool တစ်ခုအတွင်း `ctx.fastmcp` ယခု `ctx.mcp_server`ဖြစ်သည်။ သင်၏ `@server.tool()`
function များသည် အခြားအရာများတွင် မပြောင်းလဲပါ။ stdio တွင် `server.run()` က ဖြေကြားသည်
`server/discover` နှင့် request တစ်ခုချင်းစီအတွက် `_meta` သည် 2026-07-28 အတွက်ဖြစ်ပြီး၊ ၎င်းက လက်ခံနေဆဲဖြစ်သည်
တစ်ခု `initialize` client ဟောင်းတစ်ခုထံမှ handshake ကို။ ထို့ကြောင့် process တစ်ခုတည်းက
အောက်တွင်ရှိသော အရင်နှင့် နောက် trace နှစ်မျိုးလုံးကို ထုတ်ပေးနိုင်သည်။

## Client: အလွှာများကို ကိုယ်တိုင်သတ်မှတ်ခြင်းမှ `Client(target)`

1.x တွင် သင်သည် transport၊ session နှင့်
`initialize` handshake ဟူသော အလွှာသုံးခုကို ကိုယ်တိုင်တည်ဆောက်ခဲ့သည်။ ထိုအလွှာခွဲခြားပုံသည် 2.3.0 တွင်လည်း အလုပ်လုပ်နေဆဲဖြစ်ပြီး၊ ၎င်းသည် ပြောဆိုဆက်သွယ်နေဆဲဖြစ်သည်
2025-11-25 ကို။ ဤနည်းဖြင့် lab သည် အရင် trace ကို ဖမ်းယူထားသည် (`capture_before` တွင်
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

2.3.0 တွင် `Client` သည် အလွှာသုံးခုလုံးကို စီမံပြီး protocol ကို ရွေးချယ်သည် `mode`
([Client သည် ပုံမှန်အားဖြင့် mode='auto' ကို သတ်မှတ်ထားသည်](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | ပထမဆုံး wire ပေါ်သို့ ရောက်သွားသည်မှာ | နှင့် ဆက်သွယ်သောအခါ `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (ပုံမှန်) | `server/discover`ဖြစ်သည်။ legacy အဖြေတစ်ခုရလျှင် `initialize`. | `2026-07-28` |
| `"2026-07-28"` | ဘာမျှမဖြစ်ပါ။ client သည် စမ်းသပ်မေးမြန်းမှုမလုပ်ဘဲ ဗားရှင်းကို လက်ခံအသုံးပြုသည်။ | `2026-07-28` |
| `"legacy"` | `initialize`, 1.x ကဲ့သို့ byte တစ်ခုမကျန် တူညီသည်။ | `2025-11-25` |

တတိယကော်လံတွင် ပြသထားသည်မှာ `client.protocol_version` ကို run ခြင်းမှ ထုတ်ပေးသော
mode တစ်ခုစီဖြင့် snippet ကို run လုပ်ထားသည့်အခါ။ `mode` field နှင့် ၎င်း၏ docstring ကို
`mcp/client/client.py` L335-342 တွင် တွေ့နိုင်ပြီး `Client.__aenter__` (L452-475) အပေါ်တွင် branch ခွဲလုပ်ဆောင်သည်
၎င်းအပေါ်တွင်: `"legacy"` ကို ခေါ်သည် `initialize`, `"auto"` ကို ခေါ်သည် `negotiate_auto`နှင့်၊
ကို pin လုပ်ခြင်းသည် ခေါ်သည် `adopt` စမ်းသပ်မေးမြန်းမှုမရှိဘဲ (L467 တွင်).

### ယုံကြည်အားကိုးမီ သိထားသင့်သော ပုံမှန်သတ်မှတ်ချက်နှစ်ခု

- **`mode="auto"` အမှားဖြစ်သည့်အခါ အများစုတွင် fallback လုပ်သည်.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) က ခေါ်သည် `initialize()` JSON-RPC
  အမှားတိုင်းအတွက်၊ အပြန်အလှန်သုံးနိုင်သော ဗားရှင်းမရှိသည့် -32022 ကိုမူ ချန်လှပ်သည် (L71-81)။ HTTP တွင်
  transport သည် သီးခြား 401 ကို JSON-RPC အမှားအဖြစ် ပြောင်းပေးသောကြောင့် token မရှိပါက
  ချိတ်ဆက်မှုကို အဆင့်လျှော့ချသည်။ စမ်းသပ်မှု
  `test_sdk_auto_mode_downgrades_on_a_bare_401` ထိုအချက်ကို မှတ်တမ်းတင်ထားသည်။ lab ၏
  `negotiate()` သည် ပိုမိုတင်းကျပ်သည်။ ခွင့်ပြုချက်အမှား သို့မဟုတ် HTTP 401/403 တို့သည် မည်သည့်ခေတ်ကိုမျှ ရွေးချယ်ခြင်းမရှိပါ
  ခေတ်ကို။
- **သတ်မှတ်ထားသော `mode` သည် စမ်းသပ်မေးမြန်းမှု မပို့ပါ.** စစ်ဆေးမှုမလုပ်သော server ဟောင်းတစ်ခုနှင့် ဆက်သွယ်သည့်အခါ
  အတွက် `initialize`ပထမဆုံး request သည် သင်၏ တကယ့် `tools/call`ဖြစ်ပြီး၊ အဟောင်း
  server က ၎င်းကို လုပ်ဆောင်သည်။ ရလဒ်တွင်
  မရှိသောကြောင့် SDK သည် နောက်မှ အဖြေကို ပယ်ချသည် `resultType`။ စမ်းသပ်မှု
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` ပြသသည်
  client သတိပြုမိမီ ခေါ်ဆိုမှုကို လုပ်ဆောင်ပြီးကြောင်း။ ဘေးထွက်သက်ရောက်မှုများ အရေးကြီးပါက စမ်းသပ်မေးမြန်းမှုကို အရင်လုပ်ပါ
  နှင့် `negotiate()` ဤ lab တွင်၊ သို့မဟုတ် `mode="auto"` ကို သင့်ကိုယ်ပိုင် authentication ကိုင်တွယ်မှုဖြင့် အသုံးပြုပါ
  ကို။

ရှိ probe timeout `mode="auto"` သည် `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68 တွင်)။ ၎င်းသည် `Client` argument မဟုတ်သောကြောင့် lab ၏
`negotiate()` သည် အစားထိုးယူသည် `probe_timeout` ကို၊ စမ်းသပ်မှုများတွင် 0.5 စက္ကန့်ကို ပေးထားသည်။

## ဖမ်းယူထားသော trace

ဤသည်မှာ အလားတူ `get_forecast` ကို အလားတူ `modern_peer.py`နှင့် စမ်းသပ်ခေါ်ဆိုထားခြင်းဖြစ်ပြီး
commit လုပ်ထားသော trace များမှဖြစ်သည်။ စာကြောင်းများကို `…`.

**အရင်** (`traces/before-2025-11-25.jsonl`)ဖြင့် ဖြတ်တောက်ထားသည်။ handshake တစ်ခု၊ ထို့နောက် သီးခြား request များ။

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**နောက်** (`traces/after-2026-07-28.jsonl`)ဖြင့်။ probe တစ်ခု၊ ထို့နောက် request တိုင်း
၎င်း၏ ကိုယ်ပိုင် `_meta`ကို သယ်ဆောင်ပြီး၊ ရလဒ်တိုင်းတွင် `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

အမည်ပြောင်းထားသော import များတွင် ဤအရာများကို မမြင်ရပါ။ trace တွင်တော့ မြင်ရသည်- `initialize`မရှိပါ
`notifications/initialized`မရှိပါ၊ request တိုင်းတွင် ဗားရှင်းပါရှိသည်။ `prove_revision()`
တွင် `probe_client.py` သည် trace တစ်ခုကို ဖတ်ပြီး `legacy 2025-11-25` ကို ပြန်ပေးသည်
ပထမဖိုင်အတွက်၊ `modern 2026-07-28` ဒုတိယဖိုင်အတွက်။
`test_committed_traces_prove_old_and_new` သည် ထိုအချက်ကို စစ်ဆေးပြီး
`test_fresh_captures_match_the_committed_traces` capture အသစ်တစ်ခု
commit လုပ်ထားသောဖိုင်များနှင့် မတူပါက fail ဖြစ်သည်။

## SDK 2.3 တွင် စစ်ဆေးမှုများ `x-mcp-header` tool တစ်ခုကို register လုပ်သည့်အခါ

2026-07-28 tools စာမျက်နှာတွင် ဖော်ပြထားသည်မှာ `x-mcp-header` "primitive type ရှိသော
parameter များတွင်သာ မဖြစ်မနေ အသုံးပြုရမည် (integer၊ string၊ boolean)။
type number ရှိသော parameter များကို ခွင့်မပြုပါ"
([Tool သတ်မှတ်ချက်များ](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
2.3.0 မှစ၍ SDK သည် tool ကို register လုပ်သည့်အချိန်တွင် စစ်ဆေးသည်၊ client က
ခေါ်သည့်အချိန်တွင် မဟုတ်ပါ။
[2.3.0 ထုတ်ဝေမှုမှတ်စုများ](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
တွင် `@mcp.tool()`, `add_tool`နှင့် `Tool.from_function` ကို လုပ်ဆောင်သည်
`InvalidSignature` (PR #3620)။ ထည့်သွင်းထားသော SDK တွင် ထို raise ကို
`mcp/server/mcpserver/tools/base.py` L109 တွင် တွေ့နိုင်ပြီး စည်းမျဉ်းများကို
`mcp/shared/inbound.py` L191-232 တွင် တွေ့နိုင်သည်။

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` က သက်သေပြသည်။ `float`
parameter သည် decorator တွင် raise ဖြစ်ပြီး၊ အလားတူ annotation ကို `str`
parameter တစ်ခုတွင် သတ်မှတ်ပါက register လုပ်နိုင်သည်။ 1.x server တစ်ခုတွင် header annotation ကို `float`,
`str | None`၊ list သို့မဟုတ် enum parameter တွင် သုံးထားပါက ယခုအခါ import လုပ်ချိန်တွင် fail ဖြစ်မည်။
ရွေးချယ်နိုင်သော header တစ်ခုအတွက် ထုတ်ဝေမှုမှတ်စုများတွင် ဖော်ပြထားသည်မှာ
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## သင်တွေ့ကြုံရမည့် အခြားအမည်ပြောင်းလဲမှုများ

မှ [ပြောင်းရွှေ့မှုလမ်းညွှန်](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` သည် ယခု `MCPError`
  ([McpError ကို အမည်ပြောင်းထားသည်](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` ကို ဖယ်ရှားထားသည်။ အသုံးပြုပါ `streamable_http_client`၊ သို့မဟုတ်
  သို့ URL string တစ်ခု ပေးပို့ပါ `Client`
  ([streamablehttp_client ဖယ်ရှားထားသည်](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` နှင့် `httpx-sse` တို့ကို အစားထိုးထားသည် `httpx2`
  ([httpx2 ဖြင့်](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- သင်၏ stdio လုပ်ငန်းစဉ်သည် server က စတင်ဆောင်ရွက်သော sampling၊ elicitation သို့မဟုတ်
  roots ကို အားကိုးထားပါက လမ်းညွှန်အရ `mode="legacy"`ကို ပေးပို့ပါ။ 2026-07-28 ချိတ်ဆက်မှုသည်
  ၎င်းတို့ကို ငြင်းပယ်သည် `NoBackChannelError`.

## မျှဝေထားသော transcript ကို run လုပ်ပါ

ဤ [stateless core သင်ခန်းစာ](../../17-stateless-core/README.md) တွင် တစ်ခုရှိသည်
[wire transcript](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) ကို server များအားလုံးက ပြန်လည်လုပ်ဆောင်ရမည်ဖြစ်သည်။
ဘာသာစကားတိုင်း၏။
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

မျှော်လင့်ရမည့်အရာမှာ `Ran 1 test` နှင့် `OK`ဖြစ်သည်။ ထိုရလဒ်ကို ဤအကျဉ်းချုပ်အတွက် လေ့လာတွေ့ရှိခဲ့သည်။

ထို့နောက် ဤ lab ၏ test suite ကို run လုပ်ပါ
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (၎င်း၏
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

ကို ကြည့်ရန် `Ran 20 tests` မျှော်လင့်ရမည့်အရာမှာ `OK`.

သို့ ပြန်သွားပါ [သင်ခန်းစာ၏ ခြုံငုံသုံးသပ်ချက်](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->