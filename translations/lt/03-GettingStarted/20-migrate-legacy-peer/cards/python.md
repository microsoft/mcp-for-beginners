# Python perkėlimo kortelė

> Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naudokite šią kortelę, kad perkeltumėte Python MCP serverį ir klientą iš SDK 1.x
(ir ankstesnių versijų) į MCP Python SDK 2.3.0 (2026-07-28). Python yra
laboratorijos paleidžiama dalis. Kiekvienas čia pateiktas fragmentas ir pėdsakas buvo paleistas naudojant `mcp==2.3.0`
Python 3.13. Oficialus vadovas yra
[Perėjimas prie v2](https://py.sdk.modelcontextprotocol.io/migration/).

## Serveris: `FastMCP` tampa `MCPServer`

Vadovo
[FastMCP pervadintas į MCPServer](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
skyriuje aprašytas pervadinimas. Paketo `mcp.server.fastmcp` nebėra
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

Įrankio viduje `ctx.fastmcp` dabar yra `ctx.mcp_server`. Jūsų `@server.tool()`
funkcijos kitaip nesikeičia. Naudojant stdio, `server.run()` atsako
`server/discover` ir kiekvienai užklausai skirtą `_meta` 2026-07-28 versijai, ir jis vis dar priima
senesnio kliento `initialize` rankos paspaudimą. Todėl vienas procesas gali
sukurti abu toliau pateiktus pėdsakus: prieš ir po pakeitimo.

## Klientas: aiškus sluoksniavimas tampa `Client(target)`

1.x versijoje tris sluoksnius kūrėte patys: transportą, sesiją ir
`initialize` rankos paspaudimą. Šis sluoksniavimas vis dar veikia 2.3.0 versijoje ir vis dar kalba
2025-11-25 protokolu. Taip laboratorija užfiksuoja pėdsaką prieš pakeitimą (`capture_before` naudojant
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

2.3.0 versijoje `Client` valdo visus tris sluoksnius ir pasirenka protokolą naudodamas `mode`
([Klientas pagal numatytuosius nustatymus naudoja mode='auto'](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | Kas pirmiausia perduodama laidu | Naudojant `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (numatytąjį režimą) | `server/discover`. Gavęs seną atsakymą, pereina prie `initialize`. | `2026-07-28` |
| `"2026-07-28"` | Nieko. Klientas pasirenka versiją jos nepatikrinęs. | `2026-07-28` |
| `"legacy"` | `initialize`, baitas į baitą kaip 1.x versijoje. | `2025-11-25` |

Trečiame stulpelyje pateikta išspausdinta reikšmė `client.protocol_version` paleidus
fragmentą su kiekvienu režimu. Laukas `mode` ir jo dokumentacijos eilutė yra ties
`mcp/client/client.py` L335-342, o `Client.__aenter__` (L452-475) šakas
nuo jo: `"legacy"` iškviečia `initialize`, `"auto"` iškviečia `negotiate_auto`, o
nurodyta versija iškviečia `adopt` neatlikusi patikros (L467).

### Du numatytieji nustatymai, kuriuos reikia žinoti prieš jais pasikliaujant

- **`mode="auto"` pereina prie atsarginio varianto beveik įvykus bet kokiai klaidai.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) iškviečia `initialize()` kiekvienai JSON-RPC
  klaidai, išskyrus -32022 klaidą, kai nėra bendros versijos (L71-81). Naudojant HTTP,
  transportas paprastą 401 atsakymą paverčia JSON-RPC klaida, todėl trūkstant prieigos rakto
  ryšys pereina prie senesnio protokolo. Tai
  `test_sdk_auto_mode_downgrades_on_a_bare_401` užfiksuoja testas. Laboratorijos
  `negotiate()` taisyklė griežtesnė: leidimų klaida arba HTTP 401/403 niekada nelemia protokolo
  eros pasirinkimo.
- **Prisegtos versijos klientas `mode` neatlieka patikros.** Naudojant seną serverį, kuris netikrina
  versijos `initialize`pirmoji užklausa yra tikroji `tools/call`užklausa, o senasis
  serveris ją įvykdo. SDK atmeta atsakymą vėliau, nes rezultate nėra
  versijos `resultType`. Testas
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` parodo, kad
  iškvietimas įvykdomas klientui dar nespėjus to pastebėti. Jei svarbus šalutinis poveikis, pirmiausia atlikite patikrą
  naudodami `negotiate()` šią laboratoriją arba pasitelkite `mode="auto"` savo prieigos rakto tvarkymą
  .

Patikros skirtasis laikas `mode="auto"` yra `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68). Tai nėra `Client` argumentas, todėl laboratorijos kodas
`negotiate()` naudoja `probe_timeout` vietoj jo, o testai nurodo 0,5 sekundės.

## Užfiksuotas pėdsakas

Štai tas pats `get_forecast` iškvietimas tam pačiam `modern_peer.py`serveriui, iš
įrašytų pėdsakų. Eilutės sutrumpintos naudojant `…`.

**Prieš pakeitimą** (`traces/before-2025-11-25.jsonl`): rankos paspaudimas, tada paprastos užklausos.

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**Po pakeitimo** (`traces/after-2026-07-28.jsonl`): viena patikra, tada kiekviena užklausa
turi savo `_meta`versiją, o kiekvienas rezultatas turi `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

Importų pervadinimas viso to neparodo. Pėdsakas parodo: nėra `initialize`rankos paspaudimo, nėra
`notifications/initialized`atskirų sluoksnių, o kiekvienoje užklausoje nurodyta versija. `prove_revision()`
Ši programa `probe_client.py` nuskaito pėdsaką ir grąžina `legacy 2025-11-25` pirmajam
failui, o `modern 2026-07-28` antrajam.
`test_committed_traces_prove_old_and_new` Tai patikrina, o
`test_fresh_captures_match_the_committed_traces` nurodo klaidą, jei naujas įrašas
skiriasi nuo įrašytų failų.

## SDK 2.3 tikrina apribojimus `x-mcp-header` registruojant įrankį

2026-07-28 įrankių puslapyje nurodyta `x-mcp-header` „MUST būti taikoma tik
parametrams su primityviaisiais tipais (integer, string, boolean). Parametrai, kurių
tipas yra number, neleidžiami“
([Įrankių aprašai](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
Nuo 2.3.0 versijos SDK šį apribojimą taiko registruojant įrankį, o ne klientui
jį iškviečiant. 2.3.0 versijos
[leidimo pastabose](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
nurodyta `@mcp.tool()`, `add_tool`, o `Tool.from_function` klaidą keliantis
`InvalidSignature` (PR #3620). Įdiegtame SDK klaidą kelianti eilutė yra ties
`mcp/server/mcpserver/tools/base.py` L109, o taisyklės nurodytos ties
`mcp/shared/inbound.py` L191-232.

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` tai įrodo: `float`
parametras sukelia klaidą dekoratoriaus vykdymo metu, o tokia pati anotacija `str`
parametrui leidžia jį užregistruoti. Jei 1.x serveris turėjo antraštės anotaciją `float`,
`str | None`sąrašo arba enum tipo parametrui, dabar importuojant įvyksta klaida. Jei tai
pasirenkama antraštė, leidimo pastabose pateikiamas
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## Kiti pervadinimai, su kuriais susidursite

Remiantis [perkėlimo vadovu](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` dabar yra `MCPError`
  ([McpError pervadintas](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` pašalintas. Naudokite `streamable_http_client`arba perduokite
  URL eilutę funkcijai `Client`
  ([streamablehttp_client pašalinta](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` ir `httpx-sse` pakeisti į `httpx2`
  ([httpx2 pakaitalą](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- Jei jūsų stdio darbo eiga priklauso nuo serverio inicijuojamo atrankinio duomenų gavimo, duomenų pateikimo užklausų arba
  šakninių katalogų, vadove nurodoma perduoti `mode="legacy"`. 2026-07-28 ryšys
  atsisako juos priimti, pateikdamas `NoBackChannelError`.

## Paleiskite bendrą transkriptą

Pamoka [apie būsenos neturintį pagrindinį komponentą](../../17-stateless-core/README.md) turi vieną
[laidinį transkriptą](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) kurį turi atkurti kiekvienos
kalbos serveris. Iš
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

Tikėkitės `Ran 1 test` ir `OK`. Šis rezultatas gautas rengiant šią kortelę.

Tada paleiskite šios laboratorijos testų rinkinį iš
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (ir peržiūrėkite jo
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

Tikėkitės `Ran 20 tests` ir `OK`.

Grįžkite į [pamokų apžvalgą](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->