# Fișă de migrare Python

> Această lecție vizează [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Folosiți această fișă pentru a migra un server și un client MCP Python de la SDK 1.x
(și versiunile anterioare, până la 2025-11-25) la MCP Python SDK 2.3.0 (2026-07-28). Python este
traseul executabil al laboratorului. Fiecare fragment de cod și urmă de aici a fost rulat cu `mcp==2.3.0`
pe Python 3.13. Ghidul oficial este
[Migrarea la v2](https://py.sdk.modelcontextprotocol.io/migration/).

## Server: `FastMCP` devine `MCPServer`

Secțiunea din ghid
[FastMCP redenumit în MCPServer](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
prezintă redenumirea. Pachetul `mcp.server.fastmcp` nu mai există în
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

În interiorul unui instrument, `ctx.fastmcp` este acum `ctx.mcp_server`. În rest, funcțiile tale `@server.tool()`
nu se schimbă. În stdio, `server.run()` răspunde
`server/discover` și pentru fiecare cerere `_meta` pentru 2026-07-28 și acceptă în continuare
o `initialize` negociere cu un client mai vechi. De aceea, un singur proces poate
produce ambele urme, cea de dinainte și cea de după, de mai jos.

## Client: stratificarea explicită devine `Client(target)`

În 1.x, construiai singur trei straturi: un transport, o sesiune și o
`initialize` negociere. Această stratificare funcționează și în 2.3.0 și continuă să folosească protocolul
2025-11-25. Așa capturează laboratorul urma de dinainte (`capture_before` în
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

În 2.3.0, `Client` gestionează toate cele trei straturi și alege protocolul folosind `mode`
([Clientul folosește implicit modul mode='auto'](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | Ce apare mai întâi pe fir | În cazul unui `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (implicit) | `server/discover`. La un răspuns de la o versiune veche, revine la `initialize`. | `2026-07-28` |
| `"2026-07-28"` | Nimic. Clientul adoptă versiunea fără a o testa. | `2026-07-28` |
| `"legacy"` | `initialize`, identic la nivel de octeți cu 1.x. | `2025-11-25` |

A treia coloană este `client.protocol_version` afișat la rularea
fragmentului cu fiecare mod. Câmpul `mode` și docstringul său se află la
`mcp/client/client.py` L335-342, iar `Client.__aenter__` (L452-475) ramifică
în funcție de acesta: `"legacy"` apelează `initialize`, `"auto"` apelează `negotiate_auto`, iar o
versiune fixată apelează `adopt` fără testare (L467).

### Două setări implicite de reținut înainte să te bazezi pe ele

- **`mode="auto"` revine la versiunea anterioară la aproape orice eroare.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) apelează `initialize()` pentru fiecare eroare JSON-RPC
  cu excepția unui -32022 fără nicio versiune comună (L71-81). Prin HTTP, transportul
  transformă un răspuns 401 simplu într-o eroare JSON-RPC, așa că un token lipsă
  retrogradează conexiunea. Testul
  `test_sdk_auto_mode_downgrades_on_a_bare_401` înregistrează acest comportament. Varianta laboratorului
  `negotiate()` este mai strictă: o eroare de permisiune sau HTTP 401/403 nu selectează niciodată
  o versiune.
- **O versiune `mode` fixată nu trimite nicio testare.** În cazul unui server vechi care nu verifică
  dacă există `initialize`, prima cerere este chiar cererea ta reală `tools/call`, iar serverul vechi
  o execută. SDK-ul respinge răspunsul ulterior, deoarece rezultatul nu are
  un `resultType`. Testul
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` arată că apelul a fost executat înainte ca clientul să observe problema. Dacă efectele secundare contează, testează mai întâi
  cu
  în acest laborator sau folosește `negotiate()` cu propria gestionare `mode="auto"` a autentificării
  .

Limita de timp pentru testare din `mode="auto"` este `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68). Nu este un `Client` argument, așa că varianta laboratorului
`negotiate()` folosește `probe_timeout` în schimb, iar testele așteaptă 0,5 secunde.

## Urma capturată

Iată același `get_forecast` apel către același `modern_peer.py`, din
urmele comise în repository. Liniile sunt trunchiate folosind `…`.

**Înainte** (`traces/before-2025-11-25.jsonl`): o negociere, apoi cereri simple.

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**După** (`traces/after-2026-07-28.jsonl`): o singură testare, apoi fiecare cerere
își poartă propria `_meta`, iar fiecare rezultat are un `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

Importurile redenumite nu arată nimic din toate acestea. Urma o face: fără `initialize`, fără
`notifications/initialized`și cu o versiune la fiecare cerere. `prove_revision()`
în `probe_client.py` citește o urmă și returnează `legacy 2025-11-25` pentru primul
fișier și `modern 2026-07-28` pentru al doilea.
`test_committed_traces_prove_old_and_new` verifică acest lucru, iar
`test_fresh_captures_match_the_committed_traces` eșuează dacă o captură nouă
diferă de fișierele comise în repository.

## Verificările SDK 2.3 `x-mcp-header` la înregistrarea unui instrument

Pagina de instrumente 2026-07-28 spune că `x-mcp-header` „TREBUIE aplicat doar
parametrilor cu tipuri primitive (întreg, șir de caractere, boolean). Parametrii de tip
number nu sunt permiși”
([Definițiile instrumentelor](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
Începând cu 2.3.0, SDK-ul impune această regulă la înregistrarea instrumentului, nu când un client
îl apelează. Notele de lansare
[pentru 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
spun `@mcp.tool()`, `add_tool`, iar `Tool.from_function` ridică
`InvalidSignature` (PR-ul #3620). În SDK-ul instalat, excepția este ridicată la
`mcp/server/mcpserver/tools/base.py` L109, iar regulile sunt la
`mcp/shared/inbound.py` L191-232.

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` demonstrează acest lucru: parametrul `float`
ridică o excepție la decorator, iar aceeași adnotare pe un parametru `str`
este acceptată la înregistrare. Dacă un server 1.x avea o adnotare de antet pe un parametru `float`,
`str | None`, de tip listă sau enum, acum eșuează la import. Pentru un antet
opțional, notele de lansare oferă
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## Alte redenumiri pe care le vei întâlni

Conform [ghidului de migrare](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` este acum `MCPError`
  ([McpError redenumit](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` a fost eliminat. Folosește `streamable_http_client`sau transmite un șir URL către
  eliminat `Client`
  ([streamablehttp_client eliminat](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` și `httpx-sse` sunt înlocuite de `httpx2`
  ([înlocuirea httpx2](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- Dacă fluxul tău de lucru stdio se bazează pe eșantionare, solicitare de informații sau
  rădăcini inițiate de server, ghidul spune să transmiți `mode="legacy"`. O conexiune din 2026-07-28
  le respinge cu `NoBackChannelError`.

## Rulează transcrierea comună

Lecția de bază [fără stare](../../17-stateless-core/README.md) conține o
[transcriere pe fir](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) pe care serverul fiecărei
limbi trebuie să o redea. Din
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

Așteaptă-te la `Ran 1 test` și `OK`. Acest rezultat a fost observat pentru această fișă.

Apoi rulează suita acestui laborator din
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (pentru a-i consulta
[README-ul](../solution/python/README.md)):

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