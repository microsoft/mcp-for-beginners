# Fișă de migrare Python

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Folosiți această fișă pentru a migra un server și un client MCP Python de la SDK 1.x
(și versiunile anterioare din 2025-11-25) la MCP Python SDK 2.3.0 (2026-07-28). Python este
traseul practic executabil al laboratorului. Fiecare fragment și urmă de execuție de aici a fost rulat cu `mcp==2.3.0`
pe Python 3.13. Ghidul oficial este
[Migrarea la v2](https://py.sdk.modelcontextprotocol.io/migration/).

## Server: `FastMCP` devine `MCPServer`

Secțiunea
[FastMCP a fost redenumit MCPServer](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
din ghid prezintă redenumirea. Pachetul `mcp.server.fastmcp` nu mai există în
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

Într-un instrument, `ctx.fastmcp` este acum `ctx.mcp_server`. În rest, funcțiile tale `@server.tool()`
nu se schimbă. Pentru stdio, `server.run()` răspunde
`server/discover` iar pentru fiecare solicitare `_meta` pentru 2026-07-28 și acceptă în continuare
o `initialize` negociere de la un client mai vechi. De aceea, un singur proces poate
produce ambele urme de execuție, cea de dinainte și cea de după, de mai jos.

## Client: stratificarea explicită devine `Client(target)`

În 1.x, construiai singur trei straturi: un transport, o sesiune și o
`initialize` negociere. Această stratificare funcționează în continuare în 2.3.0 și comunică în continuare folosind
2025-11-25. Așa captează laboratorul urma de execuție anterioară (`capture_before` în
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

În 2.3.0, `Client` gestionează toate cele trei straturi și alege protocolul cu `mode`
([Clientul folosește implicit mode='auto'](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | Ce este trimis mai întâi pe fir | În cazul `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (implicit) | `server/discover`. Dacă primește un răspuns de la o versiune veche, revine la `initialize`. | `2026-07-28` |
| `"2026-07-28"` | Nimic. Clientul adoptă versiunea fără o sondare. | `2026-07-28` |
| `"legacy"` | `initialize`, identic octet cu octet cu 1.x. | `2025-11-25` |

A treia coloană este valoarea `client.protocol_version` afișată la rularea
fragmentului cu fiecare mod. Câmpul `mode` și docstring-ul său se găsesc la
`mcp/client/client.py` L335-342, iar `Client.__aenter__` (L452-475) ramifică în funcție de acesta:
apelează `"legacy"` apelează `initialize`, `"auto"` apelează `negotiate_auto`, iar o
fixare apelează `adopt` fără sondare (L467).

### Două valori implicite pe care trebuie să le cunoști înainte de a te baza pe ele

- **`mode="auto"` revine la versiunea anterioară la aproape orice eroare.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) apelează `initialize()` pentru fiecare eroare JSON-RPC
  cu excepția unei erori -32022 fără o versiune comună (L71-81). Prin HTTP,
  transportul transformă un răspuns 401 simplu într-o eroare JSON-RPC, astfel că lipsa unui token
  retrogradează conexiunea. Testul
  `test_sdk_auto_mode_downgrades_on_a_bare_401` înregistrează acest comportament. Laboratorul folosește o regulă mai strictă:
  `negotiate()` o eroare de permisiune sau HTTP 401/403 nu selectează niciodată
  o versiune.
- **O versiune `mode` fixată nu trimite nicio sondare.** În cazul unui server vechi care nu verifică
  dacă există `initialize`, prima solicitare este chiar cea reală `tools/call`, iar serverul vechi
  o execută. SDK-ul respinge răspunsul ulterior, deoarece rezultatului îi lipsește
  un `resultType`. Testul
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` arată că
  apelul a fost executat înainte ca clientul să observe problema. Dacă efectele secundare contează, sondează mai întâi
  cu `negotiate()` în acest laborator sau folosește `mode="auto"` propria gestionare a autentificării
  .

Timeout-ul sondării din `mode="auto"` este `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68). Nu este un `Client` argument, așa că
`negotiate()` folosește `probe_timeout` în schimb, iar testele transmit 0,5 secunde.

## Urma de execuție capturată

Iată același apel `get_forecast` cu același `modern_peer.py`, din
urmele de execuție incluse în depozit. Liniile sunt trunchiate cu `…`.

**Înainte** (`traces/before-2025-11-25.jsonl`): o negociere, apoi solicitări simple.

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**După** (`traces/after-2026-07-28.jsonl`): o sondare, apoi fiecare solicitare
conține propriul `_meta`, iar fiecare rezultat are un `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

Importurile redenumite nu arată nimic din toate acestea. Urma de execuție arată: fără `initialize`, fără
`notifications/initialized`și o versiune la fiecare solicitare. `prove_revision()`
citește o urmă de execuție și returnează `probe_client.py` pentru `legacy 2025-11-25` primul fișier și
pentru al doilea. `modern 2026-07-28` verifică acest lucru, iar
`test_committed_traces_prove_old_and_new` eșuează dacă o nouă captură
`test_fresh_captures_match_the_committed_traces` diferă de fișierele incluse în depozit.
Verificările din SDK 2.3

## la înregistrarea unui instrument `x-mcp-header` Pagina despre instrumente pentru 2026-07-28 spune că

„TREBUIE aplicat numai parametrilor `x-mcp-header` cu tipuri primitive
integer, string, boolean (. Parametrii cu)tipul number nu sunt permiși”
Definițiile instrumentelor
([Începând cu versiunea 2.3.0, SDK-ul impune această regulă la înregistrarea instrumentului, nu când un client](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
îl apelează. Notele de lansare pentru
2.3.0
[spun](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
, iar `@mcp.tool()`, `add_tool`ridică `Tool.from_function` PR-ul
`InvalidSignature` (. În SDK-ul instalat, excepția este ridicată la #3620)L109, iar regulile sunt la
`mcp/server/mcpserver/tools/base.py` L191-232.
`mcp/shared/inbound.py` demonstrează acest lucru: parametrul

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` ridică o excepție la decorator, iar aceeași adnotare pentru un parametru `float`
se înregistrează. Dacă un server 1.x avea o adnotare de antet pentru un parametru `str`
, de tip listă sau enum, acum eșuează la import. Pentru un antet `float`,
`str | None`opțional, notele de lansare oferă
Alte redenumiri pe care le vei întâlni
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## Din

ghidul de migrare [:](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` este acum `MCPError`
  ([McpError a fost redenumit](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` a fost eliminat. Folosiți `streamable_http_client`sau transmiteți un
  șir URL către `Client`
  ([streamablehttp_client eliminat](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` și `httpx-sse` sunt înlocuite de `httpx2`
  ([înlocuirea cu httpx2](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- Dacă fluxul tău de lucru stdio se bazează pe eșantionarea, solicitarea de informații sau
  rădăcinile inițiate de server, ghidul spune să transmiți `mode="legacy"`. O conexiune din 2026-07-28
  le refuză cu `NoBackChannelError`.

## Rularea transcrierii comune

Lecția [despre nucleul fără stare](../../17-stateless-core/README.md) conține o
[transcriere pe fir](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) pe care trebuie să o redea serverul fiecărei
limbi. Din
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

Așteaptă-te la `Ran 1 test` și `OK`. Acest rezultat a fost observat pentru această fișă.

Apoi rulează suita acestui laborator din
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (pentru a-i consulta
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

Așteaptă-te la `Ran 20 tests` și `OK`.

Revino la [prezentarea generală a lecției](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->