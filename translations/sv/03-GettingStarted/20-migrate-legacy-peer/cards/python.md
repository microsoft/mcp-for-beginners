# Migreringsguide för Python

> Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Använd den här guiden för att flytta en Python MCP-server och klient från SDK 1.x
(2025-11-25 och tidigare) till MCP Python SDK 2.3.0 (2026-07-28). Python är
labbets körbara spår. Alla kodexempel och spår här kördes med `mcp==2.3.0`
på Python 3.13. Den officiella guiden är
[Migrera till v2](https://py.sdk.modelcontextprotocol.io/migration/).

## Server: `FastMCP` blir `MCPServer`

Guidens
[FastMCP har bytt namn till MCPServer](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
avsnitt beskriver namnbytet. Paketet `mcp.server.fastmcp` finns inte längre i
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

I ett verktyg är `ctx.fastmcp` nu `ctx.mcp_server`Dina `@server.tool()`
funktioner ändras inte på något annat sätt. På stdio `server.run()` besvarar
`server/discover` och per begäran `_meta` för 2026-07-28, och godtar fortfarande
en `initialize` handskakning från en äldre klient. Därför kan en process
skapa både spåren före och efter nedan.

## Klient: uttryckliga lager ersätts av `Client(target)`

I 1.x byggde du själv tre lager: en transport, en session och en
`initialize` handskakning. Den lagerindelningen fungerar fortfarande i 2.3.0 och använder fortfarande
2025-11-25. Så här fångar labbet spåret före (`capture_before` i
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

I 2.3.0 `Client` hanterar alla tre lagren och väljer protokoll med `mode`
([Klienten använder som standard läget mode='auto'](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | Vad som först skickas över nätet | Mot `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (standardläget) | `server/discover`. Vid ett svar från en äldre version faller den tillbaka till `initialize`. | `2026-07-28` |
| `"2026-07-28"` | Ingenting. Klienten använder versionen utan att först skicka en kontrollförfrågan. | `2026-07-28` |
| `"legacy"` | `initialize`, byte för byte som i 1.x. | `2025-11-25` |

Den tredje kolumnen är utskriften av `client.protocol_version` från körningen av
kodexemplet med varje läge. Fältet `mode` och dess docstring finns på
`mcp/client/client.py` L335-342, och `Client.__aenter__` (grenarna) baseras på det:
anropar `"legacy"` anropar `initialize`, `"auto"` anropar `negotiate_auto`och en
låst version anropar `adopt` utan kontrollförfrågan (L467).

### Två standardinställningar att känna till innan du förlitar dig på dem

- **`mode="auto"` faller tillbaka vid nästan alla fel.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) anropar `initialize()` för varje JSON-RPC-
  fel förutom ett -32022 utan någon gemensam version (L71-81). Över HTTP gör
  transporten om ett obearbetat 401-svar till ett JSON-RPC-fel, så en saknad token
  nedgraderar anslutningen. Testet
  `test_sdk_auto_mode_downgrades_on_a_bare_401` registrerar det. Labbets
  `negotiate()` är striktare: ett behörighetsfel eller HTTP 401/403 väljer aldrig
  en era.
- **En låst version `mode` skickar ingen kontrollförfrågan.** Mot en gammal server som inte kontrollerar
  för `initialize`, blir den första begäran din verkliga `tools/call`, och den gamla
  servern kör den. SDK:t avvisar svaret efteråt, eftersom resultatet saknar
  en `resultType`. Testet
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` visar att
  anropet kördes innan klienten märkte det. Om bieffekter spelar roll kan du först kontrollera
  med `negotiate()` i det här labbet, eller använda `mode="auto"` med din egen autentiserings-
  hantering.

Tidsgränsen för kontrollförfrågan i `mode="auto"` är `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68). Det är inget `Client` argument, så labbets
`negotiate()` använder `probe_timeout` i stället, och testerna anger 0,5 sekunder.

## Det insamlade spåret

Här är samma `get_forecast` anrop mot samma `modern_peer.py`, från
de incheckade spåren. Raderna kortas med `…`.

**Före** (`traces/before-2025-11-25.jsonl`): en handskakning och sedan obearbetade begäranden.

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**Efter** (`traces/after-2026-07-28.jsonl`): en kontrollförfrågan och sedan varje begäran
innehåller sin egen `_meta`, och varje resultat har en `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

De nya importnamnen visar inte något av det här. Spåret gör det: ingen `initialize`, ingen
`notifications/initialized`och en version i varje begäran. `prove_revision()`
i `probe_client.py` läser ett spår och returnerar `legacy 2025-11-25` för den
första filen och `modern 2026-07-28` för den andra.
`test_committed_traces_prove_old_and_new` kontrollerar det, och
`test_fresh_captures_match_the_committed_traces` misslyckas om en ny insamling
skiljer sig från de incheckade filerna.

## Kontroller i SDK 2.3 `x-mcp-header` när du registrerar ett verktyg

Verktygssidan för 2026-07-28 säger `x-mcp-header` ”FÅR ENDAST tillämpas på
parametrar med primitiva typer (integer, string, boolean). Parametrar med typen
number är inte tillåtna”
([Verktygsdefinitioner](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
Från och med 2.3.0 tillämpar SDK:t detta när du registrerar verktyget, inte när en klient
anropar det. Versionsinformationen för
[2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
säger `@mcp.tool()`, `add_tool`, och `Tool.from_function` höjer
`InvalidSignature` (PR #3620). I det installerade SDK:t finns höjningen på
`mcp/server/mcpserver/tools/base.py` L109, och reglerna finns på
`mcp/shared/inbound.py` L191-232.

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` bevisar det: parametern `float`
orsakar ett fel vid dekoratorn, medan samma annotering på en `str`
parameter registreras. Om en 1.x-server hade en header-annotering på en `float`,
`str | None`, list- eller enum-parameter misslyckas den nu vid import. För en
valfri header anger versionsinformationen
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## Andra namnbyten du kommer att stöta på

I [migreringsguiden](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` är nu `MCPError`
  ([McpError har bytt namn till](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` har tagits bort. Använd `streamable_http_client`eller skicka en
  URL-sträng till `Client`
  ([streamablehttp_client streamablehttp_client har tagits bort](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` och `httpx-sse` har ersatts av `httpx2`
  ([bytet till httpx2](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- Om ditt stdio-arbetsflöde är beroende av sampling, elicitation eller
  roots som initieras av servern, säger guiden att du ska skicka `mode="legacy"`. En anslutning från 2026-07-28
  avvisar dem med `NoBackChannelError`.

## Kör den gemensamma transkriptionen

Den [lektion om tillståndslös kärna](../../17-stateless-core/README.md) har en
[transkription av nätverkstrafiken](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) som varje servers
server måste spela upp igen. Från
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

Förvänta dig `Ran 1 test` och `OK`. Det resultatet observerades för den här guiden.

Kör sedan den här labbens testsvit från
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (se dess
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

Förvänta dig `Ran 20 tests` och `OK`.

Gå tillbaka till [lektionsöversikten](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->