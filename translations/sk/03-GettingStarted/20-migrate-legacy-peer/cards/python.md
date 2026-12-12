# Migračná karta pre Python

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pomocou tejto karty môžete migrovať server a klient MCP v jazyku Python z SDK 1.x
(z 25. 11. 2025 a starších verzií) na MCP Python SDK 2.3.0 (2026-07-28). Python je
spustiteľnou vetvou laboratória. Všetky úryvky a záznamy v tejto lekcii boli spustené pomocou `mcp==2.3.0`
v Pythone 3.13. Oficiálna príručka je
[Migrácia na v2](https://py.sdk.modelcontextprotocol.io/migration/).

## Server: `FastMCP` sa zmení na `MCPServer`

V príručke sa v časti
[FastMCP premenované na MCPServer](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
uvádza toto premenovanie. Balík `mcp.server.fastmcp` už vo verzii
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

V rámci nástroja `ctx.fastmcp` je teraz `ctx.mcp_server`. Vaše `@server.tool()`
funkcie sa inak nemenia. Pri použití stdio `server.run()` odpovedá
`server/discover` a pre každú požiadavku `_meta` pre 2026-07-28 a stále prijíma
staršie `initialize` potrasenie rúk od staršieho klienta. Preto jeden proces dokáže
vytvoriť oba nižšie uvedené záznamy, pred zmenou aj po nej.

## Klient: explicitné vrstvy nahrádza `Client(target)`

Vo verzii 1.x ste tri vrstvy vytvárali sami: prenos, reláciu a
`initialize` potrasenie rúk. Toto vrstvenie funguje aj vo verzii 2.3.0 a stále používa protokol
z 25. 11. 2025. Takto laboratórium vytvára záznam pred zmenou (`capture_before` v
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

Vo verzii 2.3.0 `Client` spravuje všetky tri vrstvy a vyberá protokol pomocou `mode`
([Klient predvolene používa režim mode='auto'](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | Čo sa odošle ako prvé | Pri komunikácii s `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (predvoleným) | `server/discover`. Pri odpovedi podľa staršej verzie prejde na `initialize`. | `2026-07-28` |
| `"2026-07-28"` | Nič. Klient prevezme verziu bez sondovania. | `2026-07-28` |
| `"legacy"` | `initialize`, bajt po bajte rovnako ako vo verzii 1.x. | `2025-11-25` |

Tretí stĺpec obsahuje vypísané `client.protocol_version` po spustení
úryvku v každom režime. Pole `mode` a jeho docstring sú na riadkoch
`mcp/client/client.py` L335-342 a vetvenie `Client.__aenter__` (L452-475) sa podľa neho rozhoduje:
na základe neho: `"legacy"` volá `initialize`, `"auto"` volá `negotiate_auto`, a pripnutie verzie
volá `adopt` bez sondovania (L467).

### Dve predvolené nastavenia, ktoré by ste mali poznať

- **`mode="auto"` pri takmer každej chybe prejde na záložné riešenie.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) volá `initialize()` pri každej chybe JSON-RPC
  okrem chyby -32022, keď neexistuje spoločná verzia (L71-81). Pri použití HTTP
  prenos zmení obyčajnú odpoveď 401 na chybu JSON-RPC, takže chýbajúci token
  spôsobí prechod na staršiu verziu. Test
  `test_sdk_auto_mode_downgrades_on_a_bare_401` to zaznamenáva. Laboratórna verzia
  `negotiate()` je prísnejšia: chyba oprávnení alebo HTTP 401/403 nikdy nevyberie
  staršiu verziu.
- **Pripnutá verzia `mode` neodosiela sondu.** Pri komunikácii so starým serverom, ktorý nekontroluje
  prítomnosť `initialize`je prvá požiadavka skutočným `tools/call`a starý
  server ju spracuje. SDK následne odmietne odpoveď, pretože výsledok neobsahuje
  žiadne `resultType`. Test
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` ukazuje, že
  volanie sa vykonalo ešte predtým, ako si to klient všimol. Ak záleží na vedľajších účinkoch, najprv odošlite sondu
  pomocou `negotiate()` v tomto laboratóriu alebo použite `mode="auto"` s vlastným spracovaním
  autentifikácie.

Časový limit sondy v `mode="auto"` je `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68). Nie je to `Client` argument, preto laboratórna verzia
`negotiate()` namiesto toho použije `probe_timeout` a testy nastavia hodnotu 0,5 sekundy.

## Zachytený záznam

Tu je rovnaké `get_forecast` volanie voči rovnakému `modern_peer.py`, zo
zaznamenaných súborov. Riadky sú skrátené pomocou `…`.

**Pred zmenou** (`traces/before-2025-11-25.jsonl`): potrasenie rúk a potom obyčajné požiadavky.

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**Po zmene** (`traces/after-2026-07-28.jsonl`): jedna sonda a potom každá požiadavka
obsahuje vlastnú `_meta`a každý výsledok má `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

Premenované importy nič z toho neukazujú. Záznam áno: žiadne `initialize`, žiadne
`notifications/initialized`a verzia v každej požiadavke. `prove_revision()`
v `probe_client.py` načíta záznam a vráti `legacy 2025-11-25` pre
prvý súbor a `modern 2026-07-28` pre druhý.
`test_committed_traces_prove_old_and_new` to kontroluje a
`test_fresh_captures_match_the_committed_traces` zlyhá, ak sa nový záznam
líši od zaznamenaných súborov.

## Kontroly v SDK 2.3 `x-mcp-header` pri registrácii nástroja

Stránka s nástrojmi pre 2026-07-28 uvádza, že `x-mcp-header` „MUSÍ sa používať iba pre
parametre s primitívnymi typmi (integer, string, boolean). Parametre typu
number nie sú povolené“
([Definície nástrojov](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
Od verzie 2.3.0 to SDK kontroluje pri registrácii nástroja, nie vtedy, keď ho klient
volá. Poznámky k vydaniu
[verzie 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
uvádzajú `@mcp.tool()`, `add_tool`a `Tool.from_function` vyvolajú
`InvalidSignature` (PR #3620). V nainštalovanom SDK sa toto vyvolanie nachádza na riadku
`mcp/server/mcpserver/tools/base.py` L109 a pravidlá sú na riadkoch
`mcp/shared/inbound.py` L191-232.

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` to dokazuje: parameter `float`
vyvolá chybu už pri dekorátore a rovnaká anotácia pri parametri `str`
sa zaregistruje. Ak mal server 1.x anotáciu hlavičky pri parametri `float`,
`str | None`, zoznamu alebo enum, teraz pri importe zlyhá. Pre
voliteľnú hlavičku obsahujú poznámky k vydaniu
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## Ďalšie premenovania, na ktoré narazíte

Podľa [migračnej príručky](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` sa teraz nazýva `MCPError`
  ([McpError bolo premenované](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` bolo odstránené. Použite `streamable_http_client`alebo odovzdajte reťazec URL funkcii
  URL reťazec do `Client`
  ([streamablehttp_client odstránené](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` a `httpx-sse` sú nahradené `httpx2`
  ([prechod na httpx2](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- Ak váš pracovný postup so stdio závisí od vzorkovania iniciovaného serverom, vyžiadania údajov alebo
  koreňových ciest, príručka uvádza, že treba odovzdať `mode="legacy"`. Pripojenie z 2026-07-28
  ich odmietne s chybou `NoBackChannelError`.

## Spustenie zdieľaného prepisu

V [lekcii o bezstavovom jadre](../../17-stateless-core/README.md) je jeden
[prepis komunikácie](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) ktorý musí každý server v danom
jazyku prehrať. Od
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

Očakávajte `Ran 1 test` a `OK`. Tento výsledok bol pozorovaný pri tejto karte.

Potom spustite sadu testov tohto laboratória z adresára
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (a pozrite si jeho
[súbor README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

Očakávajte `Ran 20 tests` a `OK`.

Vráťte sa na [prehľad lekcie](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->