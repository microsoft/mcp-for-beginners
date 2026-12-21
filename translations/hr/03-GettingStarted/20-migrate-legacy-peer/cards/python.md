# Kartica za migraciju Pythona

> Ova lekcija cilja [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ovu karticu upotrijebite za migraciju MCP poslužitelja i klijenta u Pythonu sa SDK-a 1.x
(25. 11. 2025. i starijih) na MCP Python SDK 2.3.0 (2026-07-28). Python je
izvediva staza laboratorijske vježbe. Svaki isječak i zapis ovdje je pokrenut s `mcp==2.3.0`
na Pythonu 3.13. Službeni vodič nalazi se na stranici
[Migracija na v2](https://py.sdk.modelcontextprotocol.io/migration/).

## Poslužitelj: `FastMCP` postaje `MCPServer`

U vodiču se u odjeljku
[FastMCP preimenovan u MCPServer](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
navodi preimenovanje. Paket `mcp.server.fastmcp` više ne postoji u verziji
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

Unutar alata, `ctx.fastmcp` sada je `ctx.mcp_server`. Inače se vaše `@server.tool()`
funkcije ne mijenjaju. Na stdio, `server.run()` odgovara
`server/discover` a za svaki zahtjev `_meta` za 2026-07-28, a i dalje prihvaća
rukovanje `initialize` s klijentom starije verzije. Zato jedan proces može
proizvesti oba zapisa u nastavku, prije i poslije migracije.

## Klijent: eksplicitno slojevit pristup postaje `Client(target)`

U verziji 1.x sami ste izgradili tri sloja: transport, sesiju i
`initialize` rukovanje. Taj slojeviti pristup i dalje funkcionira u verziji 2.3.0 i dalje podržava protokol
iz 2025-11-25. Tako laboratorijska vježba bilježi prethodni zapis (`capture_before` u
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

U verziji 2.3.0, `Client` upravlja svim trima slojevima i odabire protokol pomoću `mode`
([Klijent prema zadanim postavkama koristi mode='auto'](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | Što se prvo šalje putem žice | U komunikaciji s `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (zadani) | `server/discover`. Ako dobije odgovor starije verzije, prelazi na `initialize`. | `2026-07-28` |
| `"2026-07-28"` | Ništa. Klijent prihvaća verziju bez prethodnog ispitivanja. | `2026-07-28` |
| `"legacy"` | `initialize`, bajt po bajt kao u verziji 1.x. | `2025-11-25` |

Treći stupac prikazuje ispisani `client.protocol_version` pri pokretanju
isječka sa svakim načinom rada. Polje `mode` i njegova docstring dokumentacija nalaze se u
`mcp/client/client.py` L335-342, a grane `Client.__aenter__` (L452-475) provjeravaju ga:
poziva `"legacy"` poziva `initialize`, `"auto"` poziva `negotiate_auto`, a
fiksirana verzija poziva `adopt` bez prethodnog ispitivanja (L467).

### Dvije zadane postavke koje treba znati prije nego što se na njih oslonite

- **`mode="auto"` prelazi na drugu mogućnost kod gotovo svake pogreške.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) poziva `initialize()` za svaku pogrešku JSON-RPC-a
  osim pogreške -32022 kad nema zajedničke verzije (L71-81). Preko HTTP-a,
  transport pretvara običan 401 u pogrešku JSON-RPC-a, pa token koji nedostaje
  snižava verziju veze. Test
  `test_sdk_auto_mode_downgrades_on_a_bare_401` to bilježi. Laboratorijska vježba
  `negotiate()` stroža je: pogreška dozvole ili HTTP 401/403 nikad ne odabire
  verziju.
- **Fiksirana verzija `mode` ne šalje prethodni upit.** U komunikaciji sa starim poslužiteljem koji ne provjerava
  postojanje `initialize`, prvi zahtjev vaš je stvarni `tools/call`, a stari
  poslužitelj ga izvršava. SDK potom odbacuje odgovor jer rezultat nema
  polje `resultType`. Test
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` pokazuje
  da je poziv izvršen prije nego što je klijent to primijetio. Ako su važni popratni učinci, prvo pošaljite upit
  pomoću `negotiate()` u ovoj laboratorijskoj vježbi ili upotrijebite `mode="auto"` uz vlastitu obradu
  autentikacije.

Vremensko ograničenje upita u `mode="auto"` iznosi `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68). To nije `Client` argument, pa laboratorijska vježba
`negotiate()` umjesto toga uzima `probe_timeout` vrijednost, a testovi prosljeđuju 0,5 sekundi.

## Zabilježeni tijek

Evo istog `get_forecast` poziva prema istom `modern_peer.py`, iz
predanih zapisa. Redci su skraćeni pomoću `…`.

**Prije** (`traces/before-2025-11-25.jsonl`): rukovanje, a zatim obični zahtjevi.

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**Poslije** (`traces/after-2026-07-28.jsonl`): jedan upit, a zatim svaki zahtjev
sadrži vlastitu `_meta`, a svaki rezultat ima `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

Preimenovanja uvoznih elemenata ništa od toga ne otkrivaju. Zapis to čini: nema `initialize`, nema
`notifications/initialized`, a verzija je navedena u svakom zahtjevu. `prove_revision()`
u `probe_client.py` čita zapis i vraća `legacy 2025-11-25` za
prvu datoteku i `modern 2026-07-28` za drugu.
`test_committed_traces_prove_old_and_new` to provjerava, a
`test_fresh_captures_match_the_committed_traces` ne prolazi ako se novi zapis
razlikuje od predanih datoteka.

## Provjere u SDK-u 2.3 `x-mcp-header` pri registraciji alata

Na stranici s alatima za 2026-07-28 piše `x-mcp-header` „MORA se primjenjivati samo na
parametre s primitivnim tipovima (integer, string, boolean). Parametri tipa
number nisu dopušteni”
([Definicije alata](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
Od verzije 2.3.0 SDK to provjerava pri registraciji alata, a ne kad ga klijent
pozove. U
[napomenama uz izdanje 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
piše `@mcp.tool()`, `add_tool`, a `Tool.from_function` podižu
`InvalidSignature` (PR #3620). U instaliranom SDK-u, naredba raise nalazi se u
`mcp/server/mcpserver/tools/base.py` L109, a pravila su u
`mcp/shared/inbound.py` L191-232.

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` to dokazuje: `float`
parametar uzrokuje pogrešku pri dekoratoru, dok se ista anotacija na `str`
parametru registrira. Ako je poslužitelj verzije 1.x imao anotaciju zaglavlja na parametru `float`,
`str | None`, popisa ili enumeracije, sada dolazi do pogreške pri uvozu. Za
neobavezno zaglavlje napomene uz izdanje navode
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## Ostala preimenovanja na koja ćete naići

U [vodiču za migraciju](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` sada je `MCPError`
  ([McpError preimenovan](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` uklonjen je. Upotrijebite `streamable_http_client`ili proslijedite niz URL-a funkciji
  URL-a `Client`
  ([streamablehttp_client uklonjen](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` i `httpx-sse` zamijenjeni su s `httpx2`
  ([zamjena httpx2](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- Ako se vaš tijek rada preko stdio oslanja na uzorkovanje, dobivanje informacija ili
  korijene koje pokreće poslužitelj, vodič kaže da proslijedite `mode="legacy"`. Veza od 2026-07-28
  odbija ih s pogreškom `NoBackChannelError`.

## Pokrenite zajednički transkript

U [središnjoj lekciji bez stanja](../../17-stateless-core/README.md) nalazi se jedan
[transkript komunikacije](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) koji poslužitelj svakog
jezika mora ponovno reproducirati. Očekujte
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

Očekujte `Ran 1 test` i `OK`. Taj je rezultat zabilježen za ovu karticu.

Zatim pokrenite paket testova ove laboratorijske vježbe iz
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (da biste vidjeli njezin
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

Očekujte `Ran 20 tests` i `OK`.

Povratak na [pregled lekcije](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->