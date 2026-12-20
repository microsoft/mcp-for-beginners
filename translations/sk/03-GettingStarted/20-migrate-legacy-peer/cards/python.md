# Migračná karta pre Python

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pomocou tejto karty migrujte server a klient MCP v Pythone z SDK 1.x
(z 25. 11. 2025 a starších) na MCP Python SDK 2.3.0 (2026-07-28). Python je
spustiteľná vetva laboratória. Každý úryvok kódu a každý záznam v tomto texte boli spustené `mcp==2.3.0`
v Pythone 3.13. Oficiálna príručka je
[Migrácia na v2](https://py.sdk.modelcontextprotocol.io/migration/).

## Server: `FastMCP` sa mení na `MCPServer`

V časti príručky
[FastMCP premenované na MCPServer](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
je uvedené toto premenovanie. Balík `mcp.server.fastmcp` už v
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

Vo vnútri nástroja je `ctx.fastmcp` teraz `ctx.mcp_server`. Vaše `@server.tool()`
funkcie sa inak nemenia. Pri stdio `server.run()` vracia
`server/discover` a pre každú požiadavku `_meta` pre 2026-07-28 a stále prijíma
handshake `initialize` od staršieho klienta. Preto môže jeden proces vytvoriť
oba záznamy, pred zmenou aj po nej, uvedené nižšie.

## Klient: explicitné vrstvenie sa mení na `Client(target)`

Vo verzii 1.x ste si sami vytvárali tri vrstvy: transport, reláciu a
`initialize` handshake. Toto vrstvenie stále funguje vo verzii 2.3.0 a stále používa
2025-11-25. Takto laboratórium zachytáva predchádzajúci záznam (`capture_before` v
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

| `mode` | Čo sa najprv odošle po sieti | Pri komunikácii s `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (predvolene) | `server/discover`. Pri odpovedi zo staršej verzie sa vráti k `initialize`. | `2026-07-28` |
| `"2026-07-28"` | Nič. Klient prevezme verziu bez sondovania. | `2026-07-28` |
| `"legacy"` | `initialize`, bajt po bajte rovnako ako vo verzii 1.x. | `2025-11-25` |

Tretí stĺpec obsahuje vypísaný `client.protocol_version` po spustení
úryvku v jednotlivých režimoch. Pole `mode` a jeho docstring sa nachádzajú na
`mcp/client/client.py` riadkoch L335-342 a `Client.__aenter__` (L452-475) vetví
podľa neho: `"legacy"` volá `initialize`, `"auto"` volá `negotiate_auto`, a
pripnutá verzia volá `adopt` bez sondovania (na riadku L467).

### Dve predvolené nastavenia, ktoré treba poznať

- **`mode="auto"` pri takmer každej chybe prejde na náhradný postup.** `negotiate_auto`
  (`mcp/client/_probe.py` na riadkoch L52-114) volá `initialize()` pri každej chybe JSON-RPC
  okrem chyby -32022, keď neexistuje spoločná verzia (na riadkoch L71-81). Pri komunikácii cez HTTP
  transport zmení obyčajnú odpoveď 401 na chybu JSON-RPC, takže chýbajúci token
  spôsobí prechod na staršiu verziu spojenia. Test
  `test_sdk_auto_mode_downgrades_on_a_bare_401` to zaznamenáva. Implementácia v laboratóriu
  `negotiate()` je prísnejšia: chyba oprávnení alebo HTTP 401/či 403 nikdy nevyberie
  éru.
- **Pripnutý klient `mode` neodosiela sondu.** Pri komunikácii so starším serverom, ktorý nekontroluje
  verziu `initialize`, je prvou požiadavkou vaša skutočná `tools/call`a starý
  server ju vykoná. SDK potom odpoveď odmietne, pretože výsledok neobsahuje
  verziu `resultType`. Test
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` ukazuje, že
  volanie sa vykonalo skôr, než si to klient všimol. Ak záleží na vedľajších účinkoch, najprv vykonajte sondu
  pomocou `negotiate()` v tomto laboratóriu alebo použite `mode="auto"` s vlastným spracovaním overovania
  totožnosti.

Časový limit sondy v `mode="auto"` je `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` na riadku L68). Nie je to `Client` argument, takže implementácia laboratória
`negotiate()` používa `probe_timeout` namiesto toho a testy nastavia 0,5 sekundy.

## Zachytený záznam

Tu je rovnaké `get_forecast` volanie voči tomu istému `modern_peer.py`, z
uložených záznamov. Riadky sú skrátené pomocou `…`.

**Predtým** (`traces/before-2025-11-25.jsonl`): handshake a potom samostatné požiadavky.

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**Potom** (`traces/after-2026-07-28.jsonl`): jedna sonda a potom každá požiadavka
obsahuje vlastnú `_meta`a každý výsledok má `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

Premenované importy nič z toho neukážu. Záznam áno: žiadne `initialize`, žiadne
`notifications/initialized`a verzia pri každej požiadavke. `prove_revision()`
v `probe_client.py` načíta záznam a vráti `legacy 2025-11-25` pre
prvý súbor a `modern 2026-07-28` pre druhý.
`test_committed_traces_prove_old_and_new` to kontroluje a
`test_fresh_captures_match_the_committed_traces` zlyhá, ak sa nové zachytenie
líši od uložených súborov.

## Kontroly SDK 2.3 `x-mcp-header` pri registrácii nástroja

Stránka nástrojov pre 2026-07-28 uvádza `x-mcp-header` „MUST sa použiť iba na
parametre s primitívnymi typmi (integer, string, boolean). Parametre typu
number nie sú povolené“
([Definície nástrojov](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
Od verzie 2.3.0 to SDK kontroluje pri registrácii nástroja, nie až vtedy, keď ho klient
zavolá. Poznámky k vydaniu
[verzie 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
uvádzajú `@mcp.tool()`, `add_tool`, a `Tool.from_function` vyvolajú
`InvalidSignature` (PR #3620). V nainštalovanom SDK sa toto vyvolanie nachádza na
`mcp/server/mcpserver/tools/base.py` riadku L109 a pravidlá sú na
`mcp/shared/inbound.py` riadkoch L191-232.

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` to dokazuje: pri `float`
parametri dôjde k chybe pri dekorátore, zatiaľ čo rovnaká anotácia pri `str`
parametri sa zaregistruje. Ak server 1.x obsahoval anotáciu hlavičky pri parametri `float`,
`str | None`, zoznamu alebo enumu, teraz import zlyhá. V prípade
voliteľnej hlavičky uvádzajú poznámky k vydaniu
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## Ďalšie premenovania, na ktoré narazíte

Podľa [migračnej príručky](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` sa teraz používa `MCPError`
  ([McpError je premenované](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` je odstránené. Použite `streamable_http_client`alebo odovzdajte
  reťazec URL do `Client`
  ([streamablehttp_client odstráneného](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` a `httpx-sse` nahrádzajú `httpx2`
  ([výmena za httpx2](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- Ak váš postup pri stdio závisí od vzorkovania, vyžiadania údajov alebo
  koreňových ciest iniciovaných serverom, príručka odporúča odovzdať `mode="legacy"`. Spojenie podľa špecifikácie 2026-07-28
  ich odmietne s chybou `NoBackChannelError`.

## Spustenie zdieľaného prepisu

Lekcia [o bezstavovom jadre](../../17-stateless-core/README.md) obsahuje jeden
[sieťový prepis](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) ktorý musí zopakovať server každého
jazyka. Z
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

Očakávajte `Ran 1 test` a `OK`. Tento výsledok bol pozorovaný pri tejto karte.

Potom spustite testovaciu sadu tohto laboratória z
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (a pozrite si jeho
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

Očakávajte `Ran 20 tests` a `OK`.

Späť na [prehľad lekcií](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->