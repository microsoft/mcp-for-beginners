# Migratiekaart voor Python

> Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gebruik deze kaart om een Python MCP-server en -client te migreren van SDK 1.x
(2025-11-25 en eerder) naar MCP Python SDK 2.3.0 (2026-07-28). Python is het
uitvoerbare labtraject. Elk codefragment en elke trace hier is uitgevoerd met `mcp==2.3.0`
op Python 3.13. De officiële handleiding is
[Migreren naar v2](https://py.sdk.modelcontextprotocol.io/migration/).

## Server: `FastMCP` wordt `MCPServer`

De
[FastMCP hernoemd naar MCPServer](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
sectie van de handleiding beschrijft deze hernoeming. Het `mcp.server.fastmcp` pakket bestaat niet meer in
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

Binnen een tool is `ctx.fastmcp` nu `ctx.mcp_server`. Verder veranderen je `@server.tool()`
functies niet. Bij stdio `server.run()` antwoordt
`server/discover` en per aanvraag `_meta` voor 2026-07-28, en accepteert nog steeds
een `initialize` handshake van een oudere client. Daarom kan één proces
zowel de traces van vóór als van na de wijziging hieronder produceren.

## Client: expliciete gelaagdheid wordt `Client(target)`

In 1.x bouwde je zelf drie lagen: een transport, een sessie en een
`initialize` handshake. Die gelaagdheid werkt nog steeds in 2.3.0 en communiceert nog steeds volgens
2025-11-25. Zo legt het lab de trace van vóór de wijziging vast (`capture_before` in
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

In 2.3.0 `Client` beheert `mode`
([Client gebruikt standaard mode='auto'](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | Wat er als eerste over de verbinding gaat | Bij `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (standaard) | `server/discover`. Bij een verouderd antwoord valt het terug op `initialize`. | `2026-07-28` |
| `"2026-07-28"` | Niets. De client neemt de versie over zonder een probe. | `2026-07-28` |
| `"legacy"` | `initialize`, byte voor byte zoals in 1.x. | `2025-11-25` |

De derde kolom is de afgedrukte `client.protocol_version` van uitvoering van het
codefragment met elke modus. Het veld `mode` en de bijbehorende docstring staan op
`mcp/client/client.py` L335-342, en `Client.__aenter__` (L452-475) vertakkingen
gebaseerd op deze waarde: `"legacy"` roept aan `initialize`, `"auto"` roept aan `negotiate_auto`, en een
vastgepinde versie roept aan `adopt` zonder probe (L467).

### Twee standaardinstellingen die je moet kennen voordat je erop vertrouwt

- **`mode="auto"` valt terug bij vrijwel elke fout.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) roept aan `initialize()` voor elke JSON-RPC
  fout, behalve een -32022 zonder onderlinge versieovereenkomst (L71-81). Via HTTP zet het
  transport een kale 401 om in een JSON-RPC-fout, waardoor een ontbrekend token
  de verbinding degradeert. De test
  `test_sdk_auto_mode_downgrades_on_a_bare_401` legt dat vast. De
  `negotiate()` van het lab is strenger: een machtigingsfout of HTTP 401/403 selecteert nooit
  een tijdperk.
- **Een vastgepinde versie `mode` stuurt geen probe.** Bij een oude server die
  niet controleert op `initialize`, is het eerste verzoek je echte `tools/call`, en voert de oude
  server het uit. De SDK weigert het antwoord daarna, omdat het resultaat
  geen `resultType`bevat. De test
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` laat zien dat
  de aanroep al is uitgevoerd voordat de client dat doorhad. Als neveneffecten ertoe doen, voer dan eerst een probe uit
  met `negotiate()` in dit lab, of gebruik `mode="auto"` met je eigen authenticatie
  afhandeling.

De time-out voor de probe in `mode="auto"` is `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68). Het is geen `Client` argument, dus de
`negotiate()` van het lab gebruikt `probe_timeout` in plaats daarvan, en de tests wachten 0,5 seconde.

## De vastgelegde trace

Hier is dezelfde `get_forecast` aanroep naar dezelfde `modern_peer.py`, uit
de vastgelegde traces. Regels zijn ingekort met `…`.

**Vóór** (`traces/before-2025-11-25.jsonl`): een handshake, daarna kale verzoeken.

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**Na** (`traces/after-2026-07-28.jsonl`): één probe, daarna elk verzoek
bevat een eigen `_meta`, en elk resultaat heeft een `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

Hernoemde imports laten dit allemaal niet zien. De trace wel: geen `initialize`, geen
`notifications/initialized`, en een versie bij elk verzoek. `prove_revision()`
in `probe_client.py` leest een trace en retourneert `legacy 2025-11-25` voor het
eerste bestand en `modern 2026-07-28` voor het tweede.
`test_committed_traces_prove_old_and_new` controleert dit, en
`test_fresh_captures_match_the_committed_traces` faalt als een nieuwe vastlegging
afwijkt van de vastgelegde bestanden.

## SDK 2.3-controles `x-mcp-header` wanneer je een tool registreert

De toolpagina van 2026-07-28 zegt `x-mcp-header` "MAG alleen worden toegepast op
parameters met primitieve typen (integer, string, boolean). Parameters met
het type number zijn niet toegestaan"
([Tooldefinities](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
Vanaf 2.3.0 dwingt de SDK dit af wanneer je de tool registreert, niet wanneer een client
deze aanroept. De
[releaseopmerkingen voor 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
vermelden `@mcp.tool()`, `add_tool`, en `Tool.from_function` werpen
`InvalidSignature` (PR #3620). In de geïnstalleerde SDK staat de worp op
`mcp/server/mcpserver/tools/base.py` L109, en de regels staan op
`mcp/shared/inbound.py` L191-232.

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` bewijst het: de `float`
parameter veroorzaakt een fout bij de decorator, terwijl dezelfde annotatie bij een `str`
parameter wel wordt geregistreerd. Als een 1.x-server een headerannotatie had voor een `float`,
`str | None`, list- of enum-parameter, mislukt het nu bij het importeren. Voor een
optionele header geven de releaseopmerkingen
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## Andere hernoemingen die je tegenkomt

Volgens de [migratiehandleiding](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` is nu `MCPError`
  ([McpError hernoemd](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` is verwijderd. Gebruik `streamable_http_client`, of geef een
  URL-tekenreeks door aan `Client`
  ([streamablehttp_client verwijderd](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` en `httpx-sse` zijn vervangen door `httpx2`
  ([httpx2-wisseling](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- Als je stdio-workflow afhankelijk is van sampling, elicitation of
  roots die door de server worden gestart, zegt de handleiding dat je `mode="legacy"`moet doorgeven. Een verbinding uit 2026-07-28
  weigert ze met `NoBackChannelError`.

## De gedeelde transcriptie uitvoeren

De [les over de stateless core](../../17-stateless-core/README.md) heeft één
[transcriptie op de verbinding](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) die elke server in elke
taal opnieuw moet afspelen. Vanaf
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

Verwacht `Ran 1 test` en `OK`. Dat resultaat is voor deze kaart waargenomen.

Voer vervolgens de testsuite van dit lab uit vanuit
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (bekijk de
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

Verwacht `Ran 20 tests` en `OK`.

Ga terug naar het [lesoverzicht](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->