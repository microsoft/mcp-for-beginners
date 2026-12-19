# Karta migrace Pythonu

> Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tuto kartu použijte k migraci serveru a klienta MCP v Pythonu z SDK 1.x
(a starších verzí) na MCP Python SDK 2.3.0 (2026-07-28). Python je
spustitelnou variantou laboratoře. Každý zde uvedený úryvek a trasování byl spuštěn `mcp==2.3.0`
v Pythonu 3.13. Oficiální příručka je
[Migrace na v2](https://py.sdk.modelcontextprotocol.io/migration/).

## Server: `FastMCP` se mění na `MCPServer`

Sekce příručky
[FastMCP přejmenováno na MCPServer](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
uvádí toto přejmenování. Balíček `mcp.server.fastmcp` už ve verzi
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

Uvnitř nástroje `ctx.fastmcp` je nyní `ctx.mcp_server`. Vaše `@server.tool()`
funkce se jinak nemění. Při použití stdio `server.run()` odpovídá
`server/discover` a pro každý požadavek `_meta` pro 2026-07-28 a stále přijímá
handshake od `initialize` staršího klienta. Proto může jeden proces
vytvořit obě níže uvedená trasování: před změnou i po ní.

## Klient: explicitní vrstvení se mění na `Client(target)`

Ve verzi 1.x jste si tři vrstvy sestavovali sami: transport, relaci a
`initialize` handshake. Toto vrstvení funguje i ve verzi 2.3.0 a stále komunikuje pomocí
2025-11-25. Takto laboratoř pořizuje trasování před změnou (`capture_before` v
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

Ve verzi 2.3.0 `Client` spravuje všechny tři vrstvy a vybírá protokol pomocí `mode`
([Výchozí režim klienta je mode='auto'](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | Co se nejprve přenáší po síti | Při komunikaci se `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (výchozím) | `server/discover`. U starší odpovědi přejde na `initialize`. | `2026-07-28` |
| `"2026-07-28"` | Nic. Klient převezme verzi bez sondy. | `2026-07-28` |
| `"legacy"` | `initialize`, bajt po bajtu stejně jako v 1.x. | `2025-11-25` |

Třetí sloupec obsahuje vypsané `client.protocol_version` po spuštění
úryvku v každém režimu. Pole `mode` a jeho docstring jsou na řádcích
`mcp/client/client.py` L335-342 a `Client.__aenter__` (L452-475) větví
podle něj: `"legacy"` volá `initialize`, `"auto"` volá `negotiate_auto`a
při připnutí verze volá `adopt` bez sondy (L467).

### Dvě výchozí hodnoty, které je třeba znát, než se na ně spolehnete

- **`mode="auto"` při téměř jakékoli chybě přejde na záložní variantu.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) volá `initialize()` pro každou chybu JSON-RPC
  kromě chyby -32022, pokud není k dispozici žádná společná verze (L71-81). Při použití HTTP
  transport změní neobalenou odpověď 401 na chybu JSON-RPC, takže chybějící token
  způsobí přechod na nižší verzi připojení. Test
  `test_sdk_auto_mode_downgrades_on_a_bare_401` to zaznamenává. Laboratoř má
  `negotiate()` přísnější pravidlo: chyba oprávnění nebo HTTP 401/403 nikdy nevybere
  verzi.
- **Připnutý režim `mode` neodesílá žádnou sondu.** Při komunikaci se starým serverem, který nekontroluje
  verzi `initialize`je prvním požadavkem váš skutečný `tools/call`požadavek, který starý
  server zpracuje. SDK následně odmítne odpověď, protože výsledek neobsahuje
  verzi `resultType`. Test
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` ukazuje, že
  volání proběhlo dřív, než si toho klient všiml. Pokud záleží na vedlejších účincích, nejprve proveďte sondu
  pomocí `negotiate()` v této laboratoři, nebo použijte `mode="auto"` s vlastním zpracováním ověřování
  .

Časový limit sondy v `mode="auto"` je `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68). Nejde o `Client` argument, takže laboratoř místo toho
`negotiate()` používá `probe_timeout` a testy předávají 0,5 sekundy.

## Zachycené trasování

Zde je stejné `get_forecast` volání vůči stejnému `modern_peer.py`, z
uložených trasování. Řádky jsou zkrácené pomocí `…`.

**Před** (`traces/before-2025-11-25.jsonl`): handshake a poté neobalené požadavky.

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**Po** (`traces/after-2026-07-28.jsonl`): jedna sonda a poté každý požadavek
obsahuje vlastní `_meta`a každý výsledek má `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

Přejmenované importy nic z toho neukazují. Trasování ano: žádné `initialize`, žádné
`notifications/initialized`a verze u každého požadavku. `prove_revision()`
V `probe_client.py` načte trasování a vrátí `legacy 2025-11-25` pro
první soubor a `modern 2026-07-28` pro druhý.
`test_committed_traces_prove_old_and_new` ověřuje, že tomu tak je, a
`test_fresh_captures_match_the_committed_traces` selže, pokud se nový záznam
liší od uložených souborů.

## Kontroly SDK 2.3 `x-mcp-header` při registraci nástroje

Stránka nástrojů pro 2026-07-28 uvádí `x-mcp-header` „MUST se použít pouze na
parametry s primitivními typy (integer, string, boolean). Parametry typu
number nejsou povoleny“
([Definice nástrojů](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
Od verze 2.3.0 to SDK vynucuje při registraci nástroje, nikoli až ve chvíli, kdy jej klient
volá. Poznámky k
[vydání 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
uvádějí `@mcp.tool()`, `add_tool`a `Tool.from_function` vyvolávají chybu v
`InvalidSignature` (PR #3620). V nainstalovaném SDK k tomu dochází na řádku
`mcp/server/mcpserver/tools/base.py` L109 a pravidla jsou na řádcích
`mcp/shared/inbound.py` L191-232.

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` to dokazuje: u parametru `float`
dojde k chybě při použití dekorátoru, zatímco stejná anotace u parametru `str`
umožňuje registraci. Pokud server 1.x obsahoval anotaci hlavičky u parametru `float`,
`str | None`, seznamu nebo parametru typu enum, nyní při importu dojde k chybě. Pro
volitelnou hlavičku uvádějí poznámky k vydání
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## Další přejmenování, na která narazíte

Podle [příručky k migraci](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` se nyní jmenuje `MCPError`
  ([McpError bylo přejmenováno](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` bylo odebráno. Použijte `streamable_http_client`nebo předejte
  řetězec URL do `Client`
  ([streamablehttp_client odebráno](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` a `httpx-sse` jsou nahrazeny `httpx2`
  ([náhradou httpx2](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- Pokud váš pracovní postup stdio spoléhá na vzorkování, elicitation nebo
  kořeny iniciované serverem, příručka doporučuje předat `mode="legacy"`. Připojení z 2026-07-28
  je odmítá pomocí `NoBackChannelError`.

## Spuštění sdíleného přepisu

Lekce [základního bezstavového fungování](../../17-stateless-core/README.md) obsahuje jeden
[síťový přepis](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) který musí přehrát server každého
jazyka. Od
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

Očekávejte `Ran 1 test` a `OK`. Tento výsledek byl pozorován u této karty.

Poté spusťte sadu testů této laboratoře z
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (najdete její
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

Očekávejte `Ran 20 tests` a `OK`.

Zpět na [přehled lekce](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->