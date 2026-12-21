# Pythoni migratsioonikaart

> See õppetund käsitleb [MCP spetsifikatsiooni versiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kasuta seda kaarti Pythoni MCP-serveri ja kliendi üleviimiseks SDK 1.x-ist
(alates 2025-11-25) versioonile MCP Python SDK 2.3.0 (2026-07-28). Python on
labori käivitatav rada. Kõik siin toodud koodinäited ja jäljed käivitati versiooniga `mcp==2.3.0`
Python 3.13. Ametlik juhend on
[Versioonile v2 üleminek](https://py.sdk.modelcontextprotocol.io/migration/).

## Server: `FastMCP` muutub `MCPServer`

Juhendi
[FastMCP nimetati ümber MCPServeriks](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
jaotises käsitletakse ümbernimetamist. Paketti `mcp.server.fastmcp` versioonis enam ei eksisteeri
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

Tööriista sees `ctx.fastmcp` on nüüd `ctx.mcp_server`. Sinu `@server.tool()`
funktsioonid muus osas ei muutu. stdio puhul `server.run()` vastab
`server/discover` ja iga päringu jaoks `_meta` versiooniga 2026-07-28 ning aktsepteerib endiselt
vanema `initialize` käepigistust vanema kliendiga. Seetõttu saab üks protsess
väljastada nii allpool olevad enne- kui ka pärast-jäljed.

## Klient: selgesõnaline kihistus asendub `Client(target)`

1.x-is lõid ise kolm kihti: transpordi, seansi ja
`initialize` käepigistuse. See kihistus töötab versioonis 2.3.0 endiselt ja suhtleb endiselt protokolliga
2025-11-25. Nii jäädvustab labor enne-jälje (`capture_before` abil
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

Versioonis 2.3.0 `Client` haldab kõiki kolme kihti ja valib protokolli väärtusega `mode`
([Kliendi vaikerežiim on mode='auto'](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | Mis saadetakse kõigepealt üle võrgu | Kui kasutada `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (vaikimisi) | `server/discover`. Pärandvormingus vastuse korral läheb üle väärtusele `initialize`. | `2026-07-28` |
| `"2026-07-28"` | Mitte midagi. Klient võtab versiooni vastu ilma päringuta. | `2026-07-28` |
| `"legacy"` | `initialize`baitihaaval nagu versioonis 1.x. | `2025-11-25` |

Kolmas veerg näitab käivitamisel väljastatud `client.protocol_version` käivitades
koodinäidet iga režiimiga. Väli `mode` ja selle dokstring asuvad real
`mcp/client/client.py` L335–342 ning `Client.__aenter__` (L452–475) haruneb selle järgi:
selle alusel: `"legacy"` kutsub `initialize`, `"auto"` kutsub `negotiate_auto`ja
fikseeritud versiooniga kutsub `adopt` ilma päringuta (L467).

### Kaks vaikeseadet, mida tasub teada

- **`mode="auto"` läheb peaaegu iga vea korral tagasi varasemale versioonile.** `negotiate_auto`
  (`mcp/client/_probe.py` L52–114) kutsub `initialize()` iga JSON-RPC
  vea korral, välja arvatud -32022, kui ühist versiooni pole (L71–81). HTTP puhul muudab
  transport lihtsa 401 JSON-RPC veaks, mistõttu puuduv luba
  ühenduse versiooni alandab. Test
  `test_sdk_auto_mode_downgrades_on_a_bare_401` salvestab selle. Labori
  `negotiate()` on rangem: õiguste viga või HTTP 401/403 ei vali
  ühtegi ajastut.
- **Fikseeritud versiooniga klient `mode` ei saada päringut.** Kui vana server ei kontrolli
  väärtust `initialize`, on esimene päring sinu päris `tools/call`päring ja vana
  server töötleb selle. SDK lükkab vastuse seejärel tagasi, sest tulemusel puudub
  väli `resultType`. Test
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` näitab,
  et päring täideti enne, kui klient sellest aru sai. Kui kõrvalmõjud on olulised, tee enne päring
  selle labori puhul `negotiate()` abil või kasuta `mode="auto"` enda autentimise
  käsitlemist.

Päringu ajalimiit `mode="auto"` on `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68). See pole `Client` argument, seega labori
`negotiate()` kasutab selle asemel `probe_timeout` ning testid määravad väärtuseks 0,5 sekundit.

## Jäädvustatud jälg

Siin on sama `get_forecast` päring sama `modern_peer.py`vastu, lähtudes
sisse kantud jälgedest. Read on kärbitud käsuga `…`.

**Enne** (`traces/before-2025-11-25.jsonl`): käepigistus, seejärel lihtsad päringud.

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**Pärast** (`traces/after-2026-07-28.jsonl`): üks päring, seejärel iga päring
sisaldab oma `_meta`ning igal tulemusel on `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

Ümbernimetatud impordid seda ei näita. Jälg näitab: puudub `initialize`, puudub
`notifications/initialized`ning igal päringul on versioon. `prove_revision()`
Funktsioon `probe_client.py` loeb jälje ja tagastab `legacy 2025-11-25` esimese
faili jaoks ning `modern 2026-07-28` teise jaoks.
`test_committed_traces_prove_old_and_new` kontrollib seda ja
`test_fresh_captures_match_the_committed_traces` annab vea, kui uus jäädvustus
erineb sisse kantud failidest.

## SDK 2.3 kontrollid `x-mcp-header` tööriista registreerimisel

2026-07-28 tööriistade leht ütleb, et `x-mcp-header` „TOHIB rakendada ainult
primitiivsete tüüpidega parameetritele (täisarv, string, tõeväärtus). Parameetrid tüübiga
number pole lubatud“
([Tööriistade määratlused](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
Alates versioonist 2.3.0 jõustab SDK selle tööriista registreerimisel, mitte kliendi
väljakutse korral. Versiooni
[2.3.0 väljalaskemärkmed](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
ütlevad `@mcp.tool()`, `add_tool`ning `Tool.from_function` tõstatavad
`InvalidSignature` (PR-i #3620). Paigaldatud SDK-s asub see tõstatamine real
`mcp/server/mcpserver/tools/base.py` L109 ning reeglid asuvad ridadel
`mcp/shared/inbound.py` L191–232.

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` tõestab seda: `float`
parameeter põhjustab dekoraatori juures vea, aga sama annotatsiooniga `str`
parameetri registreerimine õnnestub. Kui 1.x-serveril oli päiseannotatsioon `float`,
`str | None`listi- või enum-tüüpi parameetril, tekib nüüd importimisel viga. Valikulise päise puhul annavad väljalaskemärkmed
juhised
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## Muud ümbernimetamised, millega kokku puutud

Vastavalt [migratsioonijuhendile](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` on nüüd `MCPError`
  ([McpError nimetati ümber](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` on eemaldatud. Kasuta `streamable_http_client`või anna
  URL-string väärtusele `Client`
  ([streamablehttp_client eemaldatud](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` ja `httpx-sse` on asendatud järgmisega: `httpx2`
  ([httpx2 asendus](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- Kui sinu stdio töövoog sõltub serveri algatatud näidiste võtmisest, esilekutsumisest või
  juurtest, ütleb juhend, et tuleb edastada `mode="legacy"`. 2026-07-28 ühendus
  keeldub neist veaga `NoBackChannelError`.

## Ühise transkripti käivitamine

Õppetunnis [olev olekuta tuum](../../17-stateless-core/README.md) on üks
[traadiprotokolli transkript](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) mille peab iga
keele server taasesitama. Käivita
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

Oota väljundit `Ran 1 test` ja `OK`. Seda tulemust täheldati selle kaardi puhul.

Seejärel käivita selle labori testikomplekt kataloogist
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (vaata selle
[README-faili](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

Oota väljundit `Ran 20 tests` ja `OK`.

Tagasi [õppetunni ülevaatesse](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->