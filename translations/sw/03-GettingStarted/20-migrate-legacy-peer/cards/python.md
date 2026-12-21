# Kadi ya uhamishaji wa Python

> Somo hili linalenga [vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tumia kadi hii kuhamisha seva na mteja wa Python MCP kutoka SDK 1.x
(2025-11-25 na matoleo ya awali) hadi MCP Python SDK 2.3.0 (2026-07-28). Python ndiyo
mkondo wa maabara unaoweza kuendeshwa. Kila kijisehemu cha msimbo na ufuatiliaji hapa viliendeshwa kwa kutumia `mcp==2.3.0`
kwenye Python 3.13. Mwongozo rasmi ni
[Kuhama hadi v2](https://py.sdk.modelcontextprotocol.io/migration/).

## Seva: `FastMCP` inakuwa `MCPServer`

Mwongozo una
[FastMCP imepewa jina jipya la MCPServer](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
sehemu inaeleza mabadiliko ya jina. Kifurushi `mcp.server.fastmcp` hakipo tena katika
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

Ndani ya zana, `ctx.fastmcp` sasa ni `ctx.mcp_server`. Zako `@server.tool()`
vitendaji havibadiliki vinginevyo. Kwenye stdio, `server.run()` hujibu
`server/discover` na kwa kila ombi `_meta` kwa 2026-07-28, na bado inakubali
salamu ya `initialize` kutoka kwa mteja wa zamani. Ndiyo maana mchakato mmoja unaweza
kutoa ufuatiliaji wa kabla na baada ulio hapa chini.

## Mteja: upangaji wa wazi wa tabaka unakuwa `Client(target)`

Katika 1.x, ulijenga tabaka tatu mwenyewe: usafirishaji, kipindi na
`initialize` salamu ya itifaki. Upangaji huo wa tabaka bado hufanya kazi katika 2.3.0, na bado unatumia
2025-11-25. Hivi ndivyo maabara inavyonasa ufuatiliaji wa kabla (`capture_before` katika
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

Katika 2.3.0, `Client` inasimamia tabaka zote tatu na kuchagua itifaki kwa kutumia `mode`
([Mteja hutumia mode='auto' kama chaguo-msingi](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | Kinachotumwa kwanza kupitia waya | Dhidi ya `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (chaguo-msingi) | `server/discover`. Kwa jibu la zamani, hurudi kwenye `initialize`. | `2026-07-28` |
| `"2026-07-28"` | Hakuna. Mteja hutumia toleo bila uchunguzi. | `2026-07-28` |
| `"legacy"` | `initialize`, sawa kabisa na 1.x. | `2025-11-25` |

Safu ya tatu ina `client.protocol_version` iliyochapishwa kutokana na kuendesha
kijisehemu cha msimbo kwa kila hali. Sehemu ya `mode` na mfuatano wake wa nyaraka ziko kwenye
`mcp/client/client.py` L335-342, na `Client.__aenter__` (L452-475) huweka masharti juu yake:
huitumia: `"legacy"` hupiga `initialize`, `"auto"` hupiga `negotiate_auto`, na
toleo lililowekwa hupiga `adopt` bila uchunguzi (L467).

### Chaguo-msingi mbili za kujua kabla ya kuzitegemea

- **`mode="auto"` hurudi kwenye hali ya awali karibu kwa hitilafu yoyote.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) hupiga `initialize()` kwa kila hitilafu ya JSON-RPC
  isipokuwa hitilafu ya -32022 bila toleo linalokubaliwa na pande zote (L71-81). Kupitia HTTP,
  usafirishaji hubadilisha 401 tupu kuwa hitilafu ya JSON-RPC, kwa hivyo tokeni isiyokuwepo
  hushusha kiwango cha muunganisho. Jaribio
  `test_sdk_auto_mode_downgrades_on_a_bare_401` linarekodi hilo. Maabara
  `negotiate()` ina masharti magumu zaidi: hitilafu ya ruhusa au HTTP 401/403 haichagui
  kipindi chochote.
- **Toleo lililowekwa `mode` halitumii uchunguzi.** Kwa seva ya zamani isiyokagua
  kwa `initialize`, ombi la kwanza ni `tools/call`yako halisi, na seva ya zamani
  hulitekeleza. SDK hukataa jibu baadaye, kwa sababu matokeo hayana
  kipengele cha `resultType`. Jaribio
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` linaonyesha kuwa
  wito ulitekelezwa kabla mteja hajatambua hilo. Ikiwa athari za pembeni ni muhimu, fanya uchunguzi kwanza
  kwa kutumia `negotiate()` katika maabara hii, au tumia `mode="auto"` pamoja na uthibitishaji wako mwenyewe
  na ushughulikiaji wake.

Muda wa kuisha wa uchunguzi katika `mode="auto"` ni `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68). Si `Client` kigezo, kwa hivyo
`negotiate()` ya maabara hutumia `probe_timeout` badala yake, na majaribio huweka sekunde 0.5.

## Ufuatiliaji uliorekodiwa

Huu hapa wito uleule wa `get_forecast` dhidi ya ileile `modern_peer.py`, kutoka kwenye
ufuatiliaji uliowekwa kwenye hazina. Mistari imefupishwa kwa kutumia `…`.

**Kabla** (`traces/before-2025-11-25.jsonl`): salamu ya itifaki, kisha maombi yasiyo na taarifa za ziada.

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**Baada** (`traces/after-2026-07-28.jsonl`): uchunguzi mmoja, kisha kila ombi
hubeba `_meta`yake yenyewe, na kila matokeo yana `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

Uingizaji uliobadilishiwa majina hauonyeshi lolote kati ya haya. Ufuatiliaji unaonyesha: hakuna `initialize`, hakuna
`notifications/initialized`, na toleo katika kila ombi. `prove_revision()`
katika `probe_client.py` husoma ufuatiliaji na kurudisha `legacy 2025-11-25` kwa
faili la kwanza na `modern 2026-07-28` kwa la pili.
`test_committed_traces_prove_old_and_new` hukagua hilo, na
`test_fresh_captures_match_the_committed_traces` hushindwa ikiwa nakala mpya ya ufuatiliaji
inatofautiana na faili zilizowekwa kwenye hazina.

## Ukaguzi wa SDK 2.3 `x-mcp-header` unaposajili zana

Ukurasa wa zana wa 2026-07-28 unasema `x-mcp-header` "LAZIMA zitumike tu kwa
vigezo vyenye aina za msingi (namba kamili, mfuatano wa herufi, thamani ya boolean). Vigezo vyenye
aina ya namba haviruhusiwi"
([Ufafanuzi wa zana](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
Kuanzia 2.3.0, SDK hutekeleza sharti hilo unaposajili zana, wala si mteja
anapoipiga. Maelezo ya
[toleo la 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
yanasema `@mcp.tool()`, `add_tool`, na `Tool.from_function` hutoa
`InvalidSignature` (PR #3620). Katika SDK iliyosakinishwa, sehemu ya kutoa hitilafu iko kwenye
`mcp/server/mcpserver/tools/base.py` L109, na kanuni ziko katika
`mcp/shared/inbound.py` L191-232.

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` huthibitisha hilo: `float`
kigezo husababisha hitilafu wakati wa kidekoreta, ilhali ufafanuzi uleule kwenye kigezo cha `str`
aina ya parameter husajiliwa. Ikiwa seva ya 1.x ilikuwa na ufafanuzi wa kichwa kwenye kigezo cha `float`,
`str | None`, orodha au enum, sasa hushindwa wakati wa kuingiza moduli. Kwa kichwa cha
hiari, maelezo ya toleo yanatoa
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## Mabadiliko mengine ya majina utakayokutana nayo

Kutoka kwenye [mwongozo wa uhamishaji](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` sasa ni `MCPError`
  ([McpError imepewa jina jipya](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` imeondolewa. Tumia `streamable_http_client`, au pitisha
  mfuatano wa URL kwa `Client`
  ([streamablehttp_client imeondolewa](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` na `httpx-sse` zimebadilishwa na `httpx2`
  ([ubadilishaji wa httpx2](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- Ikiwa mtiririko wako wa stdio unategemea sampuli, uombaji wa taarifa au
  mizizi inayoanzishwa na seva, mwongozo unasema upitishe `mode="legacy"`. Muunganisho wa 2026-07-28
  hukataa kwa `NoBackChannelError`.

## Endesha nakala ya mazungumzo inayoshirikiwa

Somo la [msingi usio na hali](../../17-stateless-core/README.md) lina
[nakala ya mawasiliano ya waya](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) ambayo kila seva ya
lugha lazima icheze tena. Kutoka
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

Tarajia `Ran 1 test` na `OK`. Matokeo hayo yalionekana katika kadi hii.

Kisha endesha seti ya majaribio ya maabara hii kutoka
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (tazama README yake
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

Tarajia `Ran 20 tests` na `OK`.

Rudi kwenye [muhtasari wa somo](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->