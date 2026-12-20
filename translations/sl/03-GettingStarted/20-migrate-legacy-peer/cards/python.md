# Kartica za migracijo Pythona

> Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

To kartico uporabite za prehod strežnika in odjemalca MCP za Python s SDK-ja 1.x
(2025-11-25 in starejših) na MCP Python SDK 2.3.0 (2026-07-28). Python je
izvedljiva različica laboratorija. Vsak izsek kode in sled sta bila tukaj izvedena z `mcp==2.3.0`
v Pythonu 3.13. Uradni vodnik je
[Migracija na v2](https://py.sdk.modelcontextprotocol.io/migration/).

## Strežnik: `FastMCP` postane `MCPServer`

Vodnikova
[FastMCP preimenovan v MCPServer](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
razdelek pojasnjuje preimenovanje. Paket `mcp.server.fastmcp` v njem ne obstaja več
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

Znotraj orodja je `ctx.fastmcp` zdaj `ctx.mcp_server`. Vaše `@server.tool()`
funkcije se sicer ne spremenijo. Pri stdio `server.run()` odgovarja
`server/discover` in za vsako zahtevo določa `_meta` za 2026-07-28, še vedno pa sprejema
stisk roke `initialize` starejšega odjemalca. Zato lahko en proces ustvari
obe spodnji sledi: pred spremembo in po njej.

## Odjemalec: izrecno plastenje postane `Client(target)`

V 1.x ste sami zgradili tri plasti: prenos, sejo in
`initialize` stisk roke. To plastenje še vedno deluje v 2.3.0 in še vedno uporablja protokol
2025-11-25. Tako laboratorij zajame sled pred spremembo (`capture_before` v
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

V 2.3.0 `Client` upravlja vse tri plasti in izbere protokol z načinom `mode`
([Odjemalec privzeto uporablja mode='auto'](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | Kaj se najprej pošlje po žici | Pri `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (privzetem) | `server/discover`. Pri starem odgovoru preide na `initialize`. | `2026-07-28` |
| `"2026-07-28"` | Nič. Odjemalec privzame različico brez preverjanja. | `2026-07-28` |
| `"legacy"` | `initialize`, bajt za bajtom, tako kot v 1.x. | `2025-11-25` |

Tretji stolpec prikazuje izpisani `client.protocol_version` pri zagonu
izseka kode z vsakim načinom. Polje `mode` in njegov docstring sta v
`mcp/client/client.py` L335-342, veja pa je v `Client.__aenter__` (L452-475) odvisna
od tega: `"legacy"` pokliče `initialize`, `"auto"` pokliče `negotiate_auto`, medtem ko
fiksni klici `adopt` ne preverjajo (L467).

### Dve privzeti nastavitvi, ki ju morate poznati, preden se zanesete nanju

- **`mode="auto"` ob skoraj vsaki napaki uporabi nadomestno možnost.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) obravnava `initialize()` vsako napako JSON-RPC
  razen napake -32022, kadar ni skupne različice (L71-81). Pri HTTP
  prenos spremeni goli odgovor 401 v napako JSON-RPC, zato manjkajoči žeton
  zniža raven povezave. Preizkus
  `test_sdk_auto_mode_downgrades_on_a_bare_401` to zabeleži. Laboratorijski
  `negotiate()` je strožji: napaka pri dovoljenjih ali HTTP 401/403 nikoli ne izbere
  obdobja.
- **Fiksirani odjemalec `mode` ne pošlje preverjanja.** Pri starem strežniku, ki ne preverja
  različice `initialize`, je prva zahteva dejanska `tools/call`, stari
  strežnik pa jo izvede. SDK nato zavrne odgovor, ker rezultat nima
  različice `resultType`. Preizkus
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` pokaže, da
  se je klic izvedel, še preden je odjemalec to zaznal. Če so pomembni stranski učinki, najprej preverite
  z `negotiate()` v tem laboratoriju ali uporabite `mode="auto"` lastno avtentikacijo
  .

Časovna omejitev preverjanja v `mode="auto"` je `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68). To ni `Client` argument, zato laboratorijski odjemalec
`negotiate()` uporabi `probe_timeout` namesto tega; preizkusi pa počakajo 0,5 sekunde.

## Zajeta sled

Tukaj je enak `get_forecast` klic proti istemu `modern_peer.py`, iz
shranjenih sledi. Vrstice so skrajšane z `…`.

**Pred spremembo** (`traces/before-2025-11-25.jsonl`): stisk roke, nato gole zahteve.

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**Po spremembi** (`traces/after-2026-07-28.jsonl`): eno preverjanje, nato vsaka zahteva
vsebuje svojo `_meta`različico, vsak rezultat pa ima `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

Preimenovani uvozi tega ne pokažejo. Sled pa: brez `initialize`, brez
`notifications/initialized`in z različico v vsaki zahtevi. `prove_revision()`
v `probe_client.py` prebere sled in vrne `legacy 2025-11-25` za
prvo datoteko in `modern 2026-07-28` za drugo.
`test_committed_traces_prove_old_and_new` to preveri,
`test_fresh_captures_match_the_committed_traces` in spodleti, če se nov zajem
razlikuje od shranjenih datotek.

## Preverjanja v SDK 2.3 `x-mcp-header` pri registraciji orodja

Na strani z orodji za 2026-07-28 piše `x-mcp-header` »MORA veljati samo za
parametre s primitivnimi tipi (integer, string, boolean). Parametri tipa
number niso dovoljeni«
([Definicije orodij](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
Od različice 2.3.0 SDK to preveri ob registraciji orodja, ne pa takrat, ko ga odjemalec
pokliče. Opombe ob izdaji
[različice 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
pravijo `@mcp.tool()`, `add_tool`, da `Tool.from_function` zahteva za združitev
`InvalidSignature` (PR #3620). V nameščenem SDK-ju je zahteva na
`mcp/server/mcpserver/tools/base.py` L109, pravila pa so v
`mcp/shared/inbound.py` L191-232.

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` to dokazuje: parameter `float`
povzroči napako pri dekoratorju, ista anotacija na parametru `str`
pa omogoči registracijo. Če je imel strežnik 1.x anotacijo glave na parametru `float`,
`str | None`, seznama ali naštevalnega tipa, zdaj ob uvozu sproži napako. Za
neobvezno glavo opombe ob izdaji navajajo
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## Druga preimenovanja, na katera boste naleteli

V [vodniku za migracijo](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` je zdaj `MCPError`
  ([McpError preimenovan](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` je odstranjen. Uporabite `streamable_http_client`ali podajte niz
  URL funkciji `Client`
  ([streamablehttp_client odstranjen](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` in `httpx-sse` sta zamenjana z `httpx2`
  ([zamenjavo httpx2](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- Če se vaš potek dela stdio zanaša na vzorčenje, pozivanje ali
  korenine, ki jih sproži strežnik, vodnik pravi, da podajte `mode="legacy"`. Povezava z datumom 2026-07-28
  jih zavrne z `NoBackChannelError`.

## Zaženite skupni prepis

Lekcija o [brezstanjski osnovni lekciji](../../17-stateless-core/README.md) ima en
[prepis komunikacije po žici](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) ki ga mora ponoviti strežnik vsakega
jezika. Iz
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

Pričakujte `Ran 1 test` in `OK`. Ta rezultat je bil opažen pri tej kartici.

Nato zaženite zbirko preizkusov tega laboratorija iz
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (in si oglejte njegov
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

Pričakujte `Ran 20 tests` in `OK`.

Vrnite se na [pregled lekcije](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->