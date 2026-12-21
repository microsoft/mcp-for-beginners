# Python-migreringskort

> Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bruk dette kortet til å flytte en Python MCP-server og -klient fra SDK 1.x
(2025-11-25 og tidligere) til MCP Python SDK 2.3.0 (2026-07-28). Python er
laboratoriets kjørbare spor. Hvert kodeutdrag og spor her ble kjørt med `mcp==2.3.0`
på Python 3.13. Den offisielle veiledningen er
[Migrering til v2](https://py.sdk.modelcontextprotocol.io/migration/).

## Server: `FastMCP` blir til `MCPServer`

Veiledningens
[FastMCP omdøpt til MCPServer](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
-delen beskriver omdøpingen. Pakken `mcp.server.fastmcp` finnes ikke lenger i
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

Inne i et verktøy `ctx.fastmcp` er nå `ctx.mcp_server`. Dine `@server.tool()`
funksjoner endres ellers ikke. Med stdio `server.run()` svarer
`server/discover` og per forespørsel `_meta` for 2026-07-28, og den godtar fortsatt
et `initialize` håndtrykk fra en eldre klient. Derfor kan én prosess
produsere både sporene før og etter nedenfor.

## Klient: eksplisitt lagdeling blir til `Client(target)`

I 1.x bygde du selv tre lag: en transport, en sesjon og et
`initialize` håndtrykk. Denne lagdelingen fungerer fortsatt på 2.3.0, og snakker fortsatt
2025-11-25. Slik henter laboratoriet sporet før (`capture_before` i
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

I 2.3.0 `Client` håndterer alle tre lagene og velger protokollen med `mode`
([Klienten bruker som standard mode='auto'](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | Hva som først sendes over ledningen | Mot `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (standard) | `server/discover`. Ved et eldre svar faller den tilbake til `initialize`. | `2026-07-28` |
| `"2026-07-28"` | Ingenting. Klienten tar i bruk versjonen uten en probe. | `2026-07-28` |
| `"legacy"` | `initialize`, byte for byte som i 1.x. | `2025-11-25` |

Den tredje kolonnen er det utskrevne `client.protocol_version` fra kjøringen av
kodeutdraget med hver modus. Feltet `mode` og dokumentasjonsstrengen står på
`mcp/client/client.py` L335-342, og `Client.__aenter__` (L452-475) forgrener seg
på det: `"legacy"` kaller `initialize`, `"auto"` kaller `negotiate_auto`, og en
pin kaller `adopt` uten probe (L467).

### To standardinnstillinger du bør kjenne til før du baserer deg på dem

- **`mode="auto"` faller tilbake ved nesten enhver feil.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) kaller `initialize()` for hver JSON-RPC
  feil unntatt en -32022 uten en felles versjon (L71-81). Over HTTP gjør
  transporten en ubearbeidet 401 om til en JSON-RPC-feil, så et manglende token
  nedgraderer tilkoblingen. Testen
  `test_sdk_auto_mode_downgrades_on_a_bare_401` registrerer dette. Laboratoriets
  `negotiate()` er strengere: en tillatelsesfeil eller HTTP 401/403 velger aldri
  en epoke.
- **En fastlåst `mode` sender ingen probe.** Mot en gammel server som ikke kontrollerer
  for `initialize`, er den første forespørselen din faktiske `tools/call`, og den gamle
  serveren kjører den. SDK-en avviser svaret etterpå fordi resultatet ikke har
  noe `resultType`. Testen
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` viser at
  kallet ble utført før klienten oppdaget det. Hvis bivirkninger er viktige, bør du først sende en probe
  med `negotiate()` i dette laboratoriet, eller bruke `mode="auto"` med egen autentiserings
  håndtering.

Probe-tidsavbruddet i `mode="auto"` er `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68). Det er ikke et `Client` argument, så laboratoriets
`negotiate()` bruker `probe_timeout` i stedet, og testene passerer med 0,5 sekunder.

## Det innsamlede sporet

Her er det samme `get_forecast` kallet mot samme `modern_peer.py`, fra
de innsendte sporene. Linjene er trimmet med `…`.

**Før** (`traces/before-2025-11-25.jsonl`): et håndtrykk, deretter bare forespørsler.

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**Etter** (`traces/after-2026-07-28.jsonl`): én probe, deretter inneholder hver forespørsel
sin egen `_meta`, og hvert resultat har en `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

Omdøpte importer viser ikke noe av dette. Sporet gjør det: ingen `initialize`, ingen
`notifications/initialized`og en versjon på hver forespørsel. `prove_revision()`
i `probe_client.py` leser et spor og returnerer `legacy 2025-11-25` for
den første filen og `modern 2026-07-28` for den andre.
`test_committed_traces_prove_old_and_new` kontrollerer dette, og
`test_fresh_captures_match_the_committed_traces` mislykkes hvis et nytt opptak
avviker fra de innsendte filene.

## Kontroller i SDK 2.3 `x-mcp-header` når du registrerer et verktøy

Verktøysiden for 2026-07-28 sier `x-mcp-header` «MÅ bare brukes på
parametere med primitive typer (heltall, streng, boolsk). Parametere med
typen number er ikke tillatt»
([Verktøydefinisjoner](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
Fra 2.3.0 håndhever SDK-en dette når du registrerer verktøyet, ikke når en klient
kaller det. Versjonsmerknadene for
[2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
sier `@mcp.tool()`, `add_tool`, og `Tool.from_function` utløser
`InvalidSignature` (PR #3620). I den installerte SDK-en er feilen på
`mcp/server/mcpserver/tools/base.py` L109, og reglene finnes på
`mcp/shared/inbound.py` L191-232.

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` beviser det: parameteren `float`
utløser en feil ved dekoratøren, mens den samme annotasjonen på en `str`
parameter registreres. Hvis en 1.x-server hadde en headerannotasjon på en `float`,
`str | None`-, liste- eller enumparameter, mislykkes den nå ved import. For en
valgfri header gir versjonsmerknadene
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## Andre omdøpinger du vil støte på

Fra [migreringsveiledningen](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` er nå `MCPError`
  ([McpError omdøpt](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` er fjernet. Bruk `streamable_http_client`, eller send en
  URL-streng til `Client`
  ([streamablehttp_client fjernet](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` og `httpx-sse` erstattes av `httpx2`
  ([httpx2-bytte](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- Hvis stdio-arbeidsflyten din er avhengig av sampling, elicitering eller
  røtter initiert av serveren, sier veiledningen at du må sende `mode="legacy"`. En tilkobling fra 2026-07-28
  avviser dem med `NoBackChannelError`.

## Kjør det delte transkriptet

Den [leksjonen om den tilstandsløse kjernen](../../17-stateless-core/README.md) har ett
[transkript på ledningen](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) som hver
språkservers må spille av på nytt. Fra
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

Forvent `Ran 1 test` og `OK`. Dette resultatet ble observert for dette kortet.

Kjør deretter testpakken i dette laboratoriet fra
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (se README-filen
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

Forvent `Ran 20 tests` og `OK`.

Gå tilbake til [leksjonsoversikten](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->