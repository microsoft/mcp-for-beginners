# កាតផ្ទេរ Python

> មេរៀននេះផ្តោតលើ [លក្ខណៈបច្ចេកទេស MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ប្រើកាតនេះដើម្បីផ្ទេរ server និង client MCP របស់ Python ពី SDK 1.x
(ចាប់ពី 2025-11-25 និងមុននេះ) ទៅកាន់ MCP Python SDK 2.3.0 (2026-07-28). Python គឺជា
ផ្លូវដែលអាចដំណើរការបានរបស់មន្ទីរពិសោធន៍។ រាល់ snippet និង trace នៅទីនេះត្រូវបានដំណើរការដោយប្រើ `mcp==2.3.0`
នៅលើ Python 3.13។ មគ្គុទ្ទេសក៍ផ្លូវការគឺ
[ការផ្ទេរទៅ v2](https://py.sdk.modelcontextprotocol.io/migration/).

## Server៖ `FastMCP` ក្លាយជា `MCPServer`

ផ្នែក
[FastMCP ប្តូរឈ្មោះជា MCPServer](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
របស់មគ្គុទ្ទេសក៍ផ្តល់ការប្តូរឈ្មោះនេះ។ កញ្ចប់ `mcp.server.fastmcp` លែងមាននៅក្នុង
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

នៅខាងក្នុង tool មួយ `ctx.fastmcp` ឥឡូវនេះគឺ `ctx.mcp_server`។ មុខងាររបស់អ្នក `@server.tool()`
មិនមានការផ្លាស់ប្តូរផ្សេងទៀតទេ។ នៅលើ stdio `server.run()` ឆ្លើយតប
`server/discover` ហើយតាមសំណើនីមួយៗ `_meta` សម្រាប់ 2026-07-28 ហើយវានៅតែទទួលយក
ការ `initialize` ចាប់ដៃពី client ចាស់ជាងនេះ។ ហេតុនេះហើយបានជាដំណើរការតែមួយអាច
បង្កើត trace ទាំងមុន និងក្រោយខាងក្រោមបាន។

## Client៖ ការរៀបស្រទាប់ដោយច្បាស់លាស់ក្លាយជា `Client(target)`

នៅក្នុង 1.x អ្នកបង្កើតស្រទាប់បីដោយខ្លួនឯង៖ transport មួយ session មួយ និង
`initialize` ការចាប់ដៃ។ ការរៀបស្រទាប់នេះនៅតែដំណើរការលើ 2.3.0 ហើយវានៅតែប្រើពិធីការ
2025-11-25។ នេះជារបៀបដែលមន្ទីរពិសោធន៍ចាប់យក trace មុន (`capture_before` នៅក្នុង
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

នៅក្នុង 2.3.0 `Client` គ្រប់គ្រងស្រទាប់ទាំងបី ហើយជ្រើសពិធីការដោយប្រើ `mode`
([Client កំណត់លំនាំដើមជា mode='auto'](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | អ្វីដែលត្រូវបានបញ្ជូនតាមខ្សែជាមុន | នៅពេលភ្ជាប់ជាមួយ `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (លំនាំដើម) | `server/discover`. នៅពេលចម្លើយចាស់ វាប្តូរទៅប្រើ `initialize`. | `2026-07-28` |
| `"2026-07-28"` | គ្មានអ្វីទេ។ Client ទទួលយកកំណែដោយគ្មានការស្ទង់សាកល្បង។ | `2026-07-28` |
| `"legacy"` | `initialize`ដូចគ្នាបេះបិទដល់កម្រិត byte នឹង 1.x។ | `2025-11-25` |

ជួរឈរទីបីបង្ហាញ `client.protocol_version` ដែលបានបោះពុម្ពពីការដំណើរការ
snippet ជាមួយ mode នីមួយៗ។ វាល `mode` និង docstring របស់វាមាននៅ
`mcp/client/client.py` L335-342 ហើយ `Client.__aenter__` (L452-475) ពិនិត្យតាម
វា៖ `"legacy"` ហៅ `initialize`, `"auto"` ហៅ `negotiate_auto`ហើយការ
ចាក់សោហៅ `adopt` ដោយគ្មានការស្ទង់សាកល្បង (L467).

### លំនាំដើមពីរយ៉ាងដែលគួរដឹងមុនពេលពឹងផ្អែកលើវា

- **`mode="auto"` ប្តូរទៅប្រើវិញនៅពេលមានកំហុសស្ទើរតែគ្រប់ប្រភេទ.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) ហៅ `initialize()` សម្រាប់ JSON-RPC
  error ទាំងអស់ លើកលែងតែ -32022 ដែលគ្មានកំណែរួមគ្នា (L71-81). លើ HTTP
  transport បម្លែង 401 ធម្មតាទៅជា JSON-RPC error ដូច្នេះ token ដែលបាត់
  ធ្វើឱ្យការតភ្ជាប់បន្ថយកំណែ។ ការធ្វើតេស្ត
  `test_sdk_auto_mode_downgrades_on_a_bare_401` កត់ត្រារឿងនេះ។
  `negotiate()` របស់មន្ទីរពិសោធន៍តឹងរ៉ឹងជាង៖ កំហុសសិទ្ធិ ឬ HTTP 401/403 មិនដែលជ្រើសរើស
  សម័យណាមួយទេ។
- **ការចាក់សោ `mode` មិនផ្ញើការស្ទង់សាកល្បងទេ.** នៅពេលភ្ជាប់ជាមួយ server ចាស់ដែលមិនពិនិត្យ
  រក `initialize`សំណើដំបូងគឺជា `tools/call`ពិតប្រាកដរបស់អ្នក ហើយ server ចាស់
  ដំណើរការវា។ បន្ទាប់មក SDK បដិសេធចម្លើយ ព្រោះលទ្ធផលគ្មាន
  ទេ `resultType`។ ការធ្វើតេស្ត
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` បង្ហាញថា
  ការហៅបានដំណើរការមុនពេល client ដឹង។ ប្រសិនបើមានផលប៉ះពាល់ពីការហៅ សូមស្ទង់សាកល្បងជាមុន
  ដោយប្រើ `negotiate()` នៅក្នុងមន្ទីរពិសោធន៍នេះ ឬប្រើ `mode="auto"` ជាមួយការគ្រប់គ្រង auth ផ្ទាល់ខ្លួនរបស់អ្នក
  ។

អស់ពេលសម្រាប់ការស្ទង់សាកល្បងនៅក្នុង `mode="auto"` គឺ `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68)។ វាមិនមែនជា `Client` អាគុយម៉ង់ទេ ដូច្នេះ
`negotiate()` របស់មន្ទីរពិសោធន៍ប្រើ `probe_timeout` ជំនួសវិញ ហើយការធ្វើតេស្តកំណត់ 0.5 វិនាទី។

## Trace ដែលបានចាប់យក

នេះជា `get_forecast` ការហៅដូចគ្នា ទៅកាន់ `modern_peer.py`ដូចគ្នា ពី
trace ដែលបាន commit។ បន្ទាត់ត្រូវបានកាត់ដោយប្រើ `…`.

**មុន** (`traces/before-2025-11-25.jsonl`)៖ ការចាប់ដៃ បន្ទាប់មកសំណើធម្មតា។

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**ក្រោយ** (`traces/after-2026-07-28.jsonl`)៖ ការស្ទង់សាកល្បងមួយ បន្ទាប់មករាល់សំណើ
មាន `_meta`ផ្ទាល់ខ្លួន ហើយរាល់លទ្ធផលមាន `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

ការប្តូរឈ្មោះ import មិនបង្ហាញអ្វីទាំងនេះទេ។ Trace បង្ហាញថា៖ គ្មាន `initialize`គ្មាន
`notifications/initialized`ហើយមានកំណែនៅលើរាល់សំណើ។ `prove_revision()`
នៅក្នុង `probe_client.py` អាន trace ហើយត្រឡប់ `legacy 2025-11-25` សម្រាប់
ឯកសារទីមួយ និង `modern 2026-07-28` សម្រាប់ឯកសារទីពីរ។
`test_committed_traces_prove_old_and_new` ពិនិត្យចំណុចនេះ ហើយ
`test_fresh_captures_match_the_committed_traces` បរាជ័យ ប្រសិនបើការចាប់យកថ្មី
ខុសពីឯកសារដែលបាន commit។

## ការត្រួតពិនិត្យរបស់ SDK 2.3 `x-mcp-header` នៅពេលអ្នកចុះឈ្មោះ tool

ទំព័រ tools 2026-07-28 ចែងថា `x-mcp-header` «ត្រូវតែអនុវត្តតែលើ
ប៉ារ៉ាម៉ែត្រដែលមានប្រភេទបឋម (ចំនួនគត់ ខ្សែអក្សរ ប៊ូលីន)ប៉ុណ្ណោះ។ ប៉ារ៉ាម៉ែត្រដែលមាន
ប្រភេទ number មិនត្រូវបានអនុញ្ញាតទេ»
([និយមន័យ Tool](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
ចាប់ពី 2.3.0 SDK អនុវត្តការត្រួតពិនិត្យនេះនៅពេលអ្នកចុះឈ្មោះ tool មិនមែននៅពេល client
ហៅវាទេ។ កំណត់ចំណាំ
[ការចេញផ្សាយ 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
ចែងថា `@mcp.tool()`, `add_tool`ហើយ `Tool.from_function` លើកកំហុស
`InvalidSignature` (PR #3620)។ នៅក្នុង SDK ដែលបានដំឡើង ការលើកកំហុសស្ថិតនៅ
`mcp/server/mcpserver/tools/base.py` L109 ហើយច្បាប់ស្ថិតនៅ
`mcp/shared/inbound.py` L191-232។

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` បញ្ជាក់ចំណុចនេះ៖ ប៉ារ៉ាម៉ែត្រ `float`
បង្កកំហុសនៅពេលប្រកាស decorator ហើយ annotation ដូចគ្នានៅលើប៉ារ៉ាម៉ែត្រ `str`
ចុះឈ្មោះបាន។ ប្រសិនបើ server 1.x មាន annotation header នៅលើប៉ារ៉ាម៉ែត្រ `float`,
`str | None`ប្រភេទ list ឬ enum ឥឡូវនេះវាបរាជ័យនៅពេល import។ ចំពោះ header
ស្រេចចិត្ត កំណត់ចំណាំការចេញផ្សាយណែនាំឱ្យប្រើ
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## ការប្តូរឈ្មោះផ្សេងទៀតដែលអ្នកនឹងជួប

យោងតាម [មគ្គុទ្ទេសក៍ផ្ទេរ](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` ឥឡូវនេះគឺ `MCPError`
  ([McpError បានប្តូរឈ្មោះ](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` ត្រូវបានដកចេញ។ ប្រើ `streamable_http_client`ជំនួសវិញ ឬបញ្ជូន
  ខ្សែអក្សរ URL ទៅកាន់ `Client`
  ([streamablehttp_client ត្រូវបានដកចេញ](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` ហើយ `httpx-sse` ត្រូវបានជំនួសដោយ `httpx2`
  ([ការប្តូរទៅ httpx2](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- ប្រសិនបើលំហូរការងារ stdio របស់អ្នកពឹងផ្អែកលើការធ្វើ sampling ការស្នើសុំបំភ្លឺ ឬ
  roots ដែល server ចាប់ផ្តើម មគ្គុទ្ទេសក៍ណែនាំឱ្យបញ្ជូន `mode="legacy"`។ ការតភ្ជាប់ 2026-07-28
  បដិសេធពួកវាដោយប្រើ `NoBackChannelError`.

## ដំណើរការ transcript រួម

មេរៀន [ស្នូលគ្មានស្ថានភាព](../../17-stateless-core/README.md) មាន
[transcript តាមខ្សែ](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) ដែល server របស់គ្រប់
ភាសាត្រូវតែចាក់ឡើងវិញ។ ចាប់ពី
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

រំពឹងថានឹងទទួលបាន `Ran 1 test` និង `OK`។ លទ្ធផលនេះត្រូវបានសង្កេតឃើញសម្រាប់កាតនេះ។

បន្ទាប់មកដំណើរការឈុតតេស្តរបស់មន្ទីរពិសោធន៍នេះពី
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (មើល README របស់វា
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

រំពឹងថានឹងទទួលបាន `Ran 20 tests` និង `OK`.

ត្រឡប់ទៅកាន់ [ទិដ្ឋភាពទូទៅនៃមេរៀន](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->