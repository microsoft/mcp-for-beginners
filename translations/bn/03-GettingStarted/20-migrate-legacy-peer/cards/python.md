# Python মাইগ্রেশন কার্ড

> এই পাঠটি লক্ষ্য করে [MCP স্পেসিফিকেশন 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Python MCP সার্ভার ও ক্লায়েন্টকে SDK 1.x থেকে স্থানান্তর করতে এই কার্ডটি ব্যবহার করুন
(2025-11-25 এবং তার আগের সংস্করণ) MCP Python SDK 2.3.0-এ (2026-07-28). Python হলো
ল্যাবের চালানো যায় এমন ট্র্যাক। এখানে প্রতিটি স্নিপেট ও ট্রেস চালানো হয়েছে `mcp==2.3.0`
Python 3.13-এ। অফিসিয়াল গাইডটি হলো
[v2-তে মাইগ্রেট করা](https://py.sdk.modelcontextprotocol.io/migration/).

## সার্ভার: `FastMCP` হয়ে যায় `MCPServer`

গাইডের
[FastMCP-এর নাম বদলে MCPServer হয়েছে](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
বিভাগে এই নাম পরিবর্তনের কথা বলা হয়েছে। `mcp.server.fastmcp` প্যাকেজটি আর নেই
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

একটি টুলের ভেতরে, `ctx.fastmcp` এখন হলো `ctx.mcp_server`। অন্যথায় আপনার `@server.tool()`
ফাংশনগুলো বদলায় না। stdio-তে, `server.run()` ফেরত দেয়
`server/discover` এবং প্রতিটি অনুরোধের জন্য `_meta` 2026-07-28-এর জন্য, এবং এটি এখনও গ্রহণ করে
একটি `initialize` পুরোনো ক্লায়েন্টের সঙ্গে হ্যান্ডশেক। তাই একটি প্রক্রিয়াই নিচের আগের ও পরের—দুই ধরনের ট্রেস তৈরি করতে পারে
।

## ক্লায়েন্ট: স্পষ্ট স্তরবিন্যাসের বদলে `Client(target)`

1.x-এ, আপনি নিজে তিনটি স্তর তৈরি করতেন: একটি ট্রান্সপোর্ট, একটি সেশন এবং একটি
`initialize` হ্যান্ডশেক। এই স্তরবিন্যাস 2.3.0-তেও চলে, এবং এটি এখনও কথা বলে
2025-11-25-এ। এভাবেই ল্যাবটি আগের ট্রেসটি ধারণ করে (`capture_before` এর মধ্যে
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

2.3.0-এ, `Client` তিনটি স্তরেরই দায়িত্বে থাকে এবং প্রোটোকল বেছে নেয় `mode`
([ক্লায়েন্টের ডিফল্ট মোড হলো mode='auto'](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | প্রথমে ওয়্যারে কী যায় | এর সঙ্গে `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (ডিফল্ট) | `server/discover`। লিগ্যাসি উত্তর এলে, ফলব্যাক করে `initialize`. | `2026-07-28` |
| `"2026-07-28"` | কিছুই নয়। ক্লায়েন্ট কোনো প্রোব ছাড়াই সংস্করণটি গ্রহণ করে। | `2026-07-28` |
| `"legacy"` | `initialize`, 1.x-এর মতোই বাইট-টু-বাইট। | `2025-11-25` |

তৃতীয় কলামে মুদ্রিত `client.protocol_version` চালিয়ে পাওয়া ফলাফলটি দেখানো হয়েছে
প্রতিটি মোডে স্নিপেটটি। `mode` ফিল্ড এবং এর ডকস্ট্রিং রয়েছে
`mcp/client/client.py` L335-342-এ, আর `Client.__aenter__` (L452-475-এ) শাখাগুলো
এর ওপর নির্ভর করে: `"legacy"` কল করে `initialize`, `"auto"` কল করে `negotiate_auto`, এবং একটি
পিন করে কল করে `adopt` কোনো প্রোব ছাড়াই (L467-এ).

### এই ডিফল্টগুলোর ওপর নির্ভর করার আগে দুটো বিষয় জেনে রাখুন

- **`mode="auto"` প্রায় যেকোনো ত্রুটিতেই ফলব্যাক করে.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) কল করে `initialize()` প্রতিটি JSON-RPC
  ত্রুটির ক্ষেত্রে—শুধু পারস্পরিক সংস্করণ না থাকলে -32022 ব্যতিক্রম (L71-81)। HTTP-তে,
  ট্রান্সপোর্ট একটি সাধারণ 401-কে JSON-RPC ত্রুটিতে রূপান্তর করে, তাই টোকেন না থাকলে
  সংযোগ ডাউনগ্রেড হয়। পরীক্ষাটি
  `test_sdk_auto_mode_downgrades_on_a_bare_401` তা নথিবদ্ধ করে। ল্যাবের
  `negotiate()` আরও কঠোর: অনুমতি-সংক্রান্ত ত্রুটি বা HTTP 401/403 কখনোই নির্বাচন করে না
  কোনো যুগ।
- **একটি পিন করা `mode` কোনো প্রোব পাঠায় না.** এমন পুরোনো সার্ভারের ক্ষেত্রে, যা যাচাই করে না
  এর জন্য `initialize`প্রথম অনুরোধটিই আপনার আসল `tools/call`এবং পুরোনো
  সার্ভার সেটি চালায়। SDK পরে উত্তরটি প্রত্যাখ্যান করে, কারণ ফলাফলে নেই
  কোনো `resultType`। পরীক্ষাটি
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` দেখায় যে
  ক্লায়েন্ট বুঝতে পারার আগেই কলটি চালানো হয়েছে। পার্শ্বপ্রতিক্রিয়া গুরুত্বপূর্ণ হলে, আগে প্রোব করুন
  এর সঙ্গে `negotiate()` এই ল্যাবে, অথবা ব্যবহার করুন `mode="auto"` নিজস্ব প্রমাণীকরণ
  ব্যবস্থাপনা সহ।

প্রোবের টাইমআউট `mode="auto"` -এ `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68)। এটি কোনো `Client` আর্গুমেন্ট নয়, তাই ল্যাবের
`negotiate()` গ্রহণ করে `probe_timeout` এর বদলে, আর পরীক্ষাগুলোতে 0.5 সেকেন্ড পাস করা হয়।

## ধারণ করা ট্রেস

এখানে একই `get_forecast` একই `modern_peer.py`-এর বিপরীতে কল,
কমিট করা ট্রেসগুলো থেকে। লাইনগুলো ছাঁটা হয়েছে `…`.

**আগে** (`traces/before-2025-11-25.jsonl`): একটি হ্যান্ডশেক, তারপর সাধারণ অনুরোধ।

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**পরে** (`traces/after-2026-07-28.jsonl`): একটি প্রোব, তারপর প্রতিটি অনুরোধ
নিজস্ব `_meta`বহন করে, আর প্রতিটি ফলাফলে থাকে একটি `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

আমদানি-নামের পরিবর্তনে এর কিছুই বোঝা যায় না। ট্রেসে তা দেখা যায়: নেই `initialize`, নেই
`notifications/initialized`, এবং প্রতিটি অনুরোধে একটি সংস্করণ। `prove_revision()`
এর মধ্যে `probe_client.py` একটি ট্রেস পড়ে এবং ফেরত দেয় `legacy 2025-11-25` এর জন্য
প্রথম ফাইলটি এবং `modern 2026-07-28` দ্বিতীয়টির জন্য।
`test_committed_traces_prove_old_and_new` এটি যাচাই করে, এবং
`test_fresh_captures_match_the_committed_traces` নতুন কোনো ক্যাপচার
কমিট করা ফাইলগুলোর থেকে আলাদা হলে ব্যর্থ হয়।

## SDK 2.3-এর যাচাই `x-mcp-header` আপনি যখন একটি টুল নিবন্ধন করেন

2026-07-28-এর টুলস পাতায় বলা হয়েছে `x-mcp-header` “শুধু প্রয়োগ করা MUST
আদিম ধরনের প্যারামিটারের ক্ষেত্রে (পূর্ণসংখ্যা, স্ট্রিং, বুলিয়ান)। যেসব প্যারামিটারের
ধরন number, সেগুলো অনুমোদিত নয়”
([টুলের সংজ্ঞা](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
2.3.0 থেকে, SDK ক্লায়েন্ট এটি কল করার সময় নয়, টুল নিবন্ধনের সময়ই এই নিয়ম প্রয়োগ করে।
এর
[2.3.0 রিলিজ নোটে](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
বলা হয়েছে `@mcp.tool()`, `add_tool`, এবং `Tool.from_function` উত্থাপন করে
`InvalidSignature` (PR #3620)। ইনস্টল করা SDK-তে, এই ত্রুটি উত্থাপন করা হয়েছে
`mcp/server/mcpserver/tools/base.py` L109-এ, আর নিয়মগুলো রয়েছে
`mcp/shared/inbound.py` L191-232-এ।

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` এটি প্রমাণ করে: `float`
প্যারামিটারটি ডেকোরেটরে ত্রুটি উত্থাপন করে, আর একই অ্যানোটেশনসহ একটি `str`
প্যারামিটার নিবন্ধিত হয়। 1.x সার্ভারে যদি একটি হেডার অ্যানোটেশন থাকে `float`,
`str | None`অ্যারেতে, লিস্টে বা enum প্যারামিটারে, তাহলে এখন ইম্পোর্টের সময়ই ব্যর্থ হবে। একটি
ঐচ্ছিক হেডারের জন্য, রিলিজ নোটে দেওয়া আছে
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## আরও যেসব নাম পরিবর্তনের মুখোমুখি হবেন

থেকে [মাইগ্রেশন গাইড](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` এখন হয়েছে `MCPError`
  ([McpError-এর নাম বদলানো হয়েছে](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` সরিয়ে ফেলা হয়েছে। ব্যবহার করুন `streamable_http_client`, অথবা একটি
  URL স্ট্রিং দিন `Client`
  ([streamablehttp_client সরানো হয়েছে](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` এবং `httpx-sse` এর বদলে এসেছে `httpx2`
  ([httpx2 অদলবদল](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- আপনার stdio কর্মপ্রবাহ যদি সার্ভার-শুরু করা স্যাম্পলিং, এলিসিটেশন বা
  রুটের ওপর নির্ভর করে, গাইডে বলা হয়েছে দিতে `mode="legacy"`। 2026-07-28 সংযোগ
  এগুলো প্রত্যাখ্যান করে `NoBackChannelError`.

## শেয়ার করা ট্রান্সক্রিপ্ট চালান

এই [স্টেটলেস কোর পাঠে](../../17-stateless-core/README.md) একটি
[ওয়্যার ট্রান্সক্রিপ্ট রয়েছে](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) যা প্রতিটি
ভাষার সার্ভারকে পুনরায় চালাতে হবে।
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

প্রত্যাশা করুন `Ran 1 test` এবং `OK`। এই কার্ডের জন্য ওই ফলাফলটি পর্যবেক্ষণ করা হয়েছে।

তারপর এই ল্যাবের টেস্ট স্যুট চালান এখান থেকে
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (এটির
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

প্রত্যাশা করুন `Ran 20 tests` এবং `OK`.

ফিরে যান [পাঠের সারসংক্ষেপে](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->