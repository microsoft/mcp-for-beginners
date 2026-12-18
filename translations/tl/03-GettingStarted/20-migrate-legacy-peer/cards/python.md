# Gabay sa paglipat ng Python

> Tinutukoy ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gamitin ang gabay na ito upang ilipat ang isang Python MCP server at client mula sa SDK 1.x
(2025-11-25 at mas luma) patungo sa MCP Python SDK 2.3.0 (2026-07-28). Ang Python ang
maaaring patakbuhin na track ng lab. Pinatakbo ang bawat snippet at trace rito gamit ang `mcp==2.3.0`
sa Python 3.13. Ang opisyal na gabay ay
[Paglipat sa v2](https://py.sdk.modelcontextprotocol.io/migration/).

## Server: `FastMCP` ay nagiging `MCPServer`

Ang seksiyon ng gabay na
[Pinalitan ang FastMCP ng MCPServer](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
ay nagpapaliwanag sa pagpapalit ng pangalan. Wala na ang `mcp.server.fastmcp` package sa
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

Sa loob ng isang tool, `ctx.fastmcp` ay `ctx.mcp_server`. Hindi naman nagbabago ang `@server.tool()`
mga function mo. Sa stdio, `server.run()` sumasagot sa
`server/discover` at bawat kahilingan ay gumagamit ng `_meta` para sa 2026-07-28, at tumatanggap pa rin ito ng
isang `initialize` handshake mula sa mas lumang client. Kaya kayang gumawa ng iisang proseso ng
parehong mga trace na bago at pagkatapos na nasa ibaba.

## Client: nagiging tahasang layering ang `Client(target)`

Sa 1.x, ikaw mismo ang bumuo ng tatlong layer: transport, session, at
`initialize` handshake. Gumagana pa rin ang layering na iyon sa 2.3.0, at gumagamit pa rin ito ng protocol na
2025-11-25. Ganiyan kinukuha ng lab ang trace bago ang pagbabago (`capture_before` sa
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

Sa 2.3.0, `Client` ang namamahala sa tatlong layer at pumipili ng protocol gamit ang `mode`
([Nakatakda bilang default sa Client ang mode='auto'](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | Ano ang unang ipinapadala sa wire | Sa `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (default) | `server/discover`. Kapag legacy ang sagot, bumabalik ito sa `initialize`. | `2026-07-28` |
| `"2026-07-28"` | Wala. Tinatanggap ng client ang bersiyon nang walang probe. | `2026-07-28` |
| `"legacy"` | `initialize`, byte-for-byte gaya ng 1.x. | `2025-11-25` |

Ang ikatlong column ay ang naka-print na `client.protocol_version` mula sa pagpapatakbo ng
snippet sa bawat mode. Nasa `mode` field at docstring nito sa
`mcp/client/client.py` L335-342, at ang `Client.__aenter__` (L452-475) mga branch ay gumagamit dito:
dito: `"legacy"` tinatawag ang `initialize`, `"auto"` tinatawag ang `negotiate_auto`, at ang
naka-pin na bersiyon ay tumatawag sa `adopt` nang walang probe (L467).

### Dalawang default na dapat malaman bago umasa sa mga ito

- **`mode="auto"` bumabalik sa fallback sa halos anumang error.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) tumatawag sa `initialize()` para sa bawat JSON-RPC
  error maliban sa -32022 kapag walang magkatugmang bersiyon (L71-81). Sa HTTP, ginagawa ng
  transport na JSON-RPC error ang isang payak na 401, kaya ang nawawalang token
  nagpapababa ng antas ng koneksiyon. Itinatala iyon ng test
  `test_sdk_auto_mode_downgrades_on_a_bare_401` . Mas mahigpit ang
  `negotiate()` ng lab: ang error sa pahintulot o HTTP 401/403 ay hindi kailanman pumipili ng
  panahon.
- **Ang naka-pin na bersiyon ay `mode` hindi nagpapadala ng probe.** Kapag luma ang server at hindi nito sinusuri ang
  para sa `initialize`, ang unang kahilingan ay ang aktuwal mong `tools/call`, at pinapatakbo ito ng lumang
  server. Tinatanggihan ng SDK ang tugon pagkatapos, dahil walang
  ang resulta `resultType`. Ipinapakita ng test na
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` ipinapakita ng
  tumakbo ang tawag bago pa ito mapansin ng client. Kung mahalaga ang mga side effect, magsagawa muna ng probe
  gamit ang `negotiate()` sa lab na ito, o gamitin ang `mode="auto"` kasama ang sarili mong paghawak sa pagpapatotoo
  .

Ang timeout ng probe sa `mode="auto"` ay `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68). Hindi ito `Client` argumento, kaya ginagamit ng lab ang
`negotiate()` sa halip, at pumapasa ang mga test sa loob ng 0.5 segundo. `probe_timeout` sa halip, at pumapasa ang mga test sa loob ng 0.5 segundo.

## Ang nakuhang trace

Narito ang kaparehong `get_forecast` tawag sa kaparehong `modern_peer.py`, mula sa
mga naka-commit na trace. Pinaikli ang mga linya gamit ang `…`.

**Bago** (`traces/before-2025-11-25.jsonl`): isang handshake, saka mga payak na kahilingan.

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**Pagkatapos** (`traces/after-2026-07-28.jsonl`): isang probe, saka bawat kahilingan
ay may sariling `_meta`, at may `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

Wala sa mga ito ang makikita sa pinalitang mga import. Makikita ito sa trace: walang `initialize`, walang
`notifications/initialized`, at may bersiyon sa bawat kahilingan. `prove_revision()`
sa `probe_client.py` nagbabasa ng trace at nagbabalik ng `legacy 2025-11-25` para sa
unang file at `modern 2026-07-28` para sa ikalawa.
`test_committed_traces_prove_old_and_new` sinusuri iyon, at
`test_fresh_captures_match_the_committed_traces` nagpapabagsak sa test kung may bagong kuhang
naiiba sa mga naka-commit na file.

## Mga pagsusuri sa SDK 2.3 `x-mcp-header` kapag nagrerehistro ka ng tool

Ayon sa pahina ng mga tool para sa 2026-07-28, `x-mcp-header` “DAPAT lamang itong ilapat sa
mga parameter na may primitive na uri (integer, string, boolean). Ang mga parameter na may
uri na number ay hindi pinapahintulutan”
([Mga kahulugan ng tool](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
Mula sa 2.3.0, ipinapatupad ito ng SDK kapag nirerehistro mo ang tool, hindi kapag tinatawag ito ng client
. Nakasaad sa
[mga tala sa release ng 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
na `@mcp.tool()`, `add_tool`, at `Tool.from_function` nagpapataas ng error ang
`InvalidSignature` (PR #3620). Sa naka-install na SDK, nasa
`mcp/server/mcpserver/tools/base.py` L109 ang pagpapataas ng error, at nasa
`mcp/shared/inbound.py` L191-232 ang mga tuntunin.

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` pinatutunayan ito: nagpapataas ng error ang parameter sa decorator, samantalang nairerehistro ang kaparehong annotation sa isang `float`
parameter. Kung may header annotation ang isang 1.x server sa isang `str`
parameter, list, o enum, mabibigo na ito sa oras ng pag-import. Para sa isang `float`,
`str | None`opsyonal na header, ibinibigay ng mga tala sa release ang
opsyonal na header, ibinibigay ng mga tala sa release ang
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## Iba pang pagpapalit ng pangalan na makakaharap mo

Mula sa [gabay sa paglilipat](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` ay naging `MCPError`
  ([Pinalitan ang pangalan ng McpError](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` ay inalis. Gamitin ang `streamable_http_client`, o magpasa ng string na URL sa
  string na URL sa `Client`
  ([streamablehttp_client inalis](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` at `httpx-sse` ay pinalitan ng `httpx2`
  ([pagpapalit sa httpx2](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- Kung nakasalalay ang workflow mo sa stdio sa sampling, elicitation, o
  na sinisimulan ng server, sinasabi ng gabay na ipasa ang `mode="legacy"`. Tinatanggihan ng koneksiyong 2026-07-28 ang mga ito gamit ang
  . `NoBackChannelError`.

## Patakbuhin ang pinagsasaluhang transcript

Ang [pangunahing aralin tungkol sa stateless](../../17-stateless-core/README.md) ay may isang
[transcript sa wire](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) na dapat muling patakbuhin ng server ng bawat
wika. Mula sa
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

Inaasahan ang `Ran 1 test` at `OK`. Naobserbahan ang resultang iyon para sa gabay na ito.

Pagkatapos, patakbuhin ang test suite ng lab na ito mula sa
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (upang makita ang
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

Inaasahan ang `Ran 20 tests` at `OK`.

Bumalik sa [pangkalahatang-ideya ng aralin](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->