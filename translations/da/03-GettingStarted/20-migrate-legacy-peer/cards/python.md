# Python-migrationskort

> Denne lektion er rettet mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Brug dette kort til at flytte en Python MCP-server og -klient fra SDK 1.x
(2025-11-25 og tidligere) til MCP Python SDK 2.3.0 (2026-07-28). Python er
laboratoriets eksekverbare spor. Alle kodestykker og spor her blev kørt med `mcp==2.3.0`
på Python 3.13. Den officielle guide er
[Migrering til v2](https://py.sdk.modelcontextprotocol.io/migration/).

## Server: `FastMCP` bliver til `MCPServer`

Guidens
[FastMCP omdøbt til MCPServer](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
afsnit beskriver omdøbningen. Pakken `mcp.server.fastmcp` findes ikke længere i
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

Inde i et værktøj er `ctx.fastmcp` nu `ctx.mcp_server`. Dine `@server.tool()`
funktioner ændres ellers ikke. På stdio `server.run()` angiver
`server/discover` og for hver anmodning `_meta` for 2026-07-28, og den accepterer stadig
et `initialize` håndtryk fra en ældre klient. Derfor kan én proces
producere både sporene før og efter nedenfor.

## Klient: eksplicit lagdeling bliver til `Client(target)`

I 1.x opbyggede du selv tre lag: en transport, en session og et
`initialize` håndtryk. Denne lagdeling fungerer stadig i 2.3.0, og den taler stadig
2025-11-25. Sådan indsamler laboratoriet sporet fra før (`capture_before` i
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

I 2.3.0 `Client` står for alle tre lag og vælger protokollen med `mode`
([Klienten bruger som standard mode='auto'](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | Hvad der først sendes over ledningen | Mod `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (standard) | `server/discover`. Ved et ældre svar falder den tilbage til `initialize`. | `2026-07-28` |
| `"2026-07-28"` | Intet. Klienten overtager versionen uden en forespørgsel. | `2026-07-28` |
| `"legacy"` | `initialize`, byte for byte som i 1.x. | `2025-11-25` |

Den tredje kolonne er den udskrevne `client.protocol_version` fra kørslen af
kodestykket med hver tilstand. Feltet `mode` og dets docstring findes på
`mcp/client/client.py` L335-342, og `Client.__aenter__` (L452-475) forgrener
på det: `"legacy"` kalder `initialize`, `"auto"` kalder `negotiate_auto`, og en
fastlåsning kalder `adopt` uden forespørgsel (L467).

### To standardindstillinger, du bør kende, før du baserer dig på dem

- **`mode="auto"` falder tilbage ved næsten enhver fejl.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) kalder `initialize()` for hver JSON-RPC
  fejl undtagen en -32022 uden en fælles version (L71-81). Over HTTP gør
  transporten en ubearbejdet 401 til en JSON-RPC-fejl, så et manglende token
  nedgraderer forbindelsen. Testen
  `test_sdk_auto_mode_downgrades_on_a_bare_401` registrerer det. Laboratoriets
  `negotiate()` er strengere: en tilladelsesfejl eller HTTP 401/403 vælger aldrig
  en æra.
- **En fastlåst `mode` sender ingen forespørgsel.** Mod en gammel server, der ikke kontrollerer
  for `initialize`, er den første anmodning din rigtige `tools/call`, og den gamle
  server udfører den. SDK'et afviser svaret bagefter, fordi resultatet ikke har
  nogen `resultType`. Testen
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` viser
  at kaldet blev udført, før klienten opdagede det. Hvis bivirkninger er vigtige, skal du først foretage en forespørgsel
  med `negotiate()` i dette laboratorium, eller bruge `mode="auto"` med din egen godkendelses
  håndtering.

Timeouten for forespørgslen i `mode="auto"` er `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68). Det er ikke et `Client` argument, så laboratoriets
`negotiate()` bruger `probe_timeout` i stedet, og testene angiver 0,5 sekunder.

## Det indfangede spor

Her er det samme `get_forecast` kald mod den samme `modern_peer.py`, fra
de indcheckede spor. Linjerne afkortes med `…`.

**Før** (`traces/before-2025-11-25.jsonl`): et håndtryk, derefter ubearbejdede anmodninger.

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**Efter** (`traces/after-2026-07-28.jsonl`): én forespørgsel, derefter hver anmodning
indeholder sin egen `_meta`, og hvert resultat har en `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

Omdøbte importer viser ikke noget af dette. Sporet gør: ingen `initialize`, ingen
`notifications/initialized`, og en version på hver anmodning. `prove_revision()`
i `probe_client.py` læser et spor og returnerer `legacy 2025-11-25` for den
første fil og `modern 2026-07-28` for den anden.
`test_committed_traces_prove_old_and_new` kontrollerer det, og
`test_fresh_captures_match_the_committed_traces` fejler, hvis en ny optagelse
afviger fra de indcheckede filer.

## SDK 2.3-kontroller `x-mcp-header` når du registrerer et værktøj

Siden om værktøjer fra 2026-07-28 siger `x-mcp-header` "MÅ KUN anvendes på
parametre med primitive typer (heltal, streng, boolesk). Parametre med
typen number er ikke tilladt"
([Værktøjsdefinitioner](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
Fra 2.3.0 håndhæver SDK'et dette, når du registrerer værktøjet, ikke når en klient
kalder det. De
[versionsnoter for 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
siger `@mcp.tool()`, `add_tool`, og `Tool.from_function` rejser
`InvalidSignature` (PR #3620). I den installerede SDK findes fejlen på
`mcp/server/mcpserver/tools/base.py` L109, og reglerne findes på
`mcp/shared/inbound.py` L191-232.

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` beviser det: parameteren `float`
udløser en fejl ved dekoratoren, og den samme annotering på en `str`
parameter registreres. Hvis en 1.x-server havde en headerannotering på en `float`,
`str | None`, liste- eller enumparameter, fejler den nu ved importtidspunktet. For en
valgfri header angiver versionsnoterne
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## Andre omdøbninger, du vil støde på

Fra [migreringsguiden](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` er nu `MCPError`
  ([McpError omdøbt](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` er fjernet. Brug `streamable_http_client`, eller angiv en
  URL-streng til `Client`
  ([streamablehttp_client fjernet](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` og `httpx-sse` erstattes af `httpx2`
  ([udskiftning af httpx2](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- Hvis din stdio-arbejdsgang er afhængig af sampling, elicitering eller
  roots, som serveren starter, siger guiden, at du skal angive `mode="legacy"`. En forbindelse fra 2026-07-28
  afviser dem med `NoBackChannelError`.

## Kør den fælles transskription

Den [lektion om den tilstandsløse kerne](../../17-stateless-core/README.md) har én
[transskription af ledningen](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) som hver
sprogs server skal afspille igen. Fra
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

Forvent `Ran 1 test` og `OK`. Dette resultat blev observeret for dette kort.

Kør derefter denne labs testsuite fra
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (se dens
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

Forvent `Ran 20 tests` og `OK`.

Vend tilbage til [lektionens oversigt](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->