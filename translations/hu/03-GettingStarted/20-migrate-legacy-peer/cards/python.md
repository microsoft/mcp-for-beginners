# Python-migrációs útmutató

> Ez a lecke a következőre irányul: [MCP-specifikáció, 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ezzel az útmutatóval migrálhat egy Python MCP-kiszolgálót és -klienst az SDK 1.x-ről
(2025-11-25-én vagy korábban) az MCP Python SDK 2.3.0-ra (2026-07-28). A Python a
labor futtatható változata. Az itt szereplő összes kódrészletet és nyomkövetést a következővel futtattuk: `mcp==2.3.0`
Python 3.13-on. A hivatalos útmutató címe:
[Migrálás a v2-re](https://py.sdk.modelcontextprotocol.io/migration/).

## Kiszolgáló: `FastMCP` lesz `MCPServer`

Az útmutató
[A FastMCP átnevezése MCPServerre](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
szakasza ismerteti az átnevezést. A `mcp.server.fastmcp` csomag már nem létezik a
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

Egy eszközön belül a `ctx.fastmcp` most `ctx.mcp_server`. A függvényeid egyébként nem változnak. stdio esetén a `@server.tool()`
a következővel válaszol `server.run()` és kérésenkénti
`server/discover` a 2026-07-28-as verzióhoz, és továbbra is elfogadja `_meta` a következőt:
egy `initialize` régebbi klienssel végzett kézfogást. Ezért tud egyetlen folyamat az alábbi, régi és új nyomkövetést is
előállítani.

## Kliens: a rétegek explicit megadása helyett `Client(target)`

Az 1.x-ben három réteget kellett magadnak létrehoznod: egy átvitelt, egy munkamenetet és egy
`initialize` kézfogást. Ez a rétegzés a 2.3.0-ban is működik, és továbbra is a következő protokollt használja:
2025-11-25. Így rögzíti a labor a régi nyomkövetést (`capture_before` a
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

A 2.3.0-ban a `Client` kezeli mindhárom réteget, és a protokollt a következő alapján választja ki: `mode`
([A kliens alapértelmezett módja: mode='auto'](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | Mi kerül először a vezetékre | A következővel szemben: `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (alapértelmezett) | `server/discover`. Régi válasz esetén visszaesik erre: `initialize`. | `2026-07-28` |
| `"2026-07-28"` | Semmi. A kliens próba nélkül átveszi a verziót. | `2026-07-28` |
| `"legacy"` | `initialize`, bájtról bájtra ugyanúgy, mint az 1.x-ben. | `2025-11-25` |

A harmadik oszlopban a kiírt `client.protocol_version` látható, amelyet a
részlet egyes módokkal való futtatása ad. A `mode` mező és a hozzá tartozó dokumentációs karakterlánc itt található:
`mcp/client/client.py` L335-342, a `Client.__aenter__` (L452-475) ágaztat rajta:
meghívja a `"legacy"` meghívja a `initialize`, `"auto"` meghívja a `negotiate_auto`, a
pedig rögzített verzió esetén hívja meg `adopt` próba nélkül (L467).

### Két alapértelmezés, amelyet érdemes ismerni, mielőtt számítasz rájuk

- **`mode="auto"` szinte bármilyen hiba esetén visszaesik.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) meghívja a `initialize()` minden JSON-RPC
  hibánál, kivéve ha a -32022-es hiba oka a közös verzió hiánya (L71-81). HTTP-n keresztül az
  átviteli réteg a csupasz 401-es választ JSON-RPC-hibává alakítja, így a hiányzó token
  visszaminősíti a kapcsolatot. A teszt
  `test_sdk_auto_mode_downgrades_on_a_bare_401` rögzíti ezt. A labor
  `negotiate()` szigorúbb: engedélyezési hiba vagy HTTP 401/403 esetén soha nem választ
  verziót.
- **Rögzített `mode` nem küld próbát.** Ha a régi kiszolgáló nem ellenőrzi a
  következőt: `initialize`, az első kérésed a valódi `tools/call`, és a régi
  kiszolgáló végrehajtja. Az SDK utólag elutasítja a választ, mert az eredményből hiányzik
  a `resultType`. A teszt
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` megmutatja,
  hogy a hívás lefutott, mielőtt a kliens észrevette volna. Ha számítanak a mellékhatások, először végezz próbát
  ezzel: `negotiate()` ebben a laborban, vagy használd ezt: `mode="auto"` saját hitelesítéskezeléssel
  .

A próba időkorlátja a `mode="auto"` következőben `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68). Ez nem `Client` argumentum, ezért a labor
`negotiate()` ehelyett ezt használja: `probe_timeout` , a tesztek pedig 0,5 másodpercet adnak meg.

## A rögzített nyomkövetés

Íme ugyanaz a `get_forecast` hívás ugyanazzal a `modern_peer.py`verzióval, a
véglegesített nyomkövetésekből. A sorok csonkolása ezzel történik: `…`.

**Előtte** (`traces/before-2025-11-25.jsonl`): kézfogás, majd csupasz kérések.

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**Utána** (`traces/after-2026-07-28.jsonl`): egy próba, majd minden kérés
saját `_meta`értéket tartalmaz, és minden eredményhez tartozik egy `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

Az átnevezett importokból mindez nem látszik. A nyomkövetésből igen: nincs `initialize`, nincs
`notifications/initialized`, és minden kérés tartalmaz verziót. `prove_revision()`
A `probe_client.py` beolvas egy nyomkövetést, és visszaadja `legacy 2025-11-25` az első
fájlhoz, illetve `modern 2026-07-28` a másodikhoz tartozó értéket.
`test_committed_traces_prove_old_and_new` ellenőrzi ezt, és
`test_fresh_captures_match_the_committed_traces` hibát jelez, ha egy új rögzítés
eltér a véglegesített fájloktól.

## Az SDK 2.3 ellenőrzései `x-mcp-header` eszköz regisztrálásakor

A 2026-07-28-as eszközökről szóló oldal szerint `x-mcp-header` „CSAK olyan
paraméterekre alkalmazható, amelyek primitív típusúak (egész szám, karakterlánc, logikai érték). A
number típusú paraméterek nem engedélyezettek.”
([Eszközdefiníciók](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
A 2.3.0-tól az SDK az eszköz regisztrálásakor érvényesíti ezt, nem akkor, amikor egy kliens
meghívja. A
[2.3.0-s kiadási megjegyzések](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
szerint `@mcp.tool()`, `add_tool`, és `Tool.from_function` hibát jeleznek
`InvalidSignature` (PR #3620). A telepített SDK-ban a hibajelzés itt található:
`mcp/server/mcpserver/tools/base.py` L109, a szabályok pedig itt:
`mcp/shared/inbound.py` L191-232.

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` bizonyítja ezt: a `float`
paraméter dekorátornál hibát vált ki, ugyanaz a megjegyzés pedig egy `str`
paraméter esetében sikeres regisztrációt eredményez. Ha egy 1.x-es kiszolgálóban egy fejlécmegadás szerepelt egy `float`,
`str | None`, lista- vagy enumparaméternél, az most importáláskor hibát okoz. Opcionális fejléc esetén a kiadási megjegyzések ezt javasolják:
az opcionális fejléchez
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## További átnevezések, amelyekkel találkozhatsz

A [migrációs útmutatóban](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` most ez szerepel: `MCPError`
  ([Az McpError átnevezése](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` eltávolításra került. Használd ezt: `streamable_http_client`vagy adj át egy
  URL-karakterláncot a következőnek: `Client`
  ([streamablehttp_client eltávolítva](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` és `httpx-sse` helyettük ezek használatosak: `httpx2`
  ([httpx2-váltás](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- Ha a stdio-munkafolyamatod a kiszolgáló által kezdeményezett mintavételezésre, adatkérésre vagy
  gyökerekre támaszkodik, az útmutató szerint add át a `mode="legacy"`értéket. Egy 2026-07-28-as kapcsolat
  elutasítja őket ezzel: `NoBackChannelError`.

## A közös átirat futtatása

A [állapot nélküli alaptananyag](../../17-stateless-core/README.md) egy
[protokollátiratot tartalmaz,](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) amelyet minden
nyelv kiszolgálójának vissza kell játszania. A következőből:
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

A következőket várd: `Ran 1 test` és `OK`. Ezt az eredményt ennél az útmutatónál figyeltük meg.

Ezután futtasd ennek a labornak a tesztkészletét innen:
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (a hozzá tartozó
[README-fájlban](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

A következőket várd: `Ran 20 tests` és `OK`.

Vissza a [lecke áttekintéséhez](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->