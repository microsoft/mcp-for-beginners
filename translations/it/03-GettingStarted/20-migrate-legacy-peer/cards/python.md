# Scheda di migrazione Python

> Questa lezione è destinata alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Usa questa scheda per migrare un server e un client MCP Python da SDK 1.x
(e versioni precedenti) a MCP Python SDK 2.3.0 (2026-07-28). Python è la
traccia eseguibile del laboratorio. Ogni snippet e traccia qui è stato eseguito con `mcp==2.3.0`
su Python 3.13. La guida ufficiale è
[Migrazione alla v2](https://py.sdk.modelcontextprotocol.io/migration/).

## Server: `FastMCP` diventa `MCPServer`

La sezione della guida
[FastMCP rinominato in MCPServer](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
spiega la rinomina. Il `mcp.server.fastmcp` pacchetto non esiste più in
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

All'interno di uno strumento, `ctx.fastmcp` ora è `ctx.mcp_server`. Per il resto, le tue `@server.tool()`
funzioni non cambiano. Su stdio, `server.run()` risponde
`server/discover` e per ogni richiesta `_meta` per 2026-07-28 e continua ad accettare
un `initialize` handshake da un client meno recente. Ecco perché un singolo processo può
produrre entrambe le tracce, quella precedente e quella successiva, riportate sotto.

## Client: i livelli espliciti diventano `Client(target)`

In 1.x creavi tu tre livelli: un trasporto, una sessione e un
`initialize` handshake. Questa struttura a livelli funziona ancora con 2.3.0 e comunica ancora usando
2025-11-25. È così che il laboratorio acquisisce la traccia precedente (`capture_before` in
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

In 2.3.0, `Client` gestisce tutti e tre i livelli e sceglie il protocollo con `mode`
([Il client usa per impostazione predefinita mode='auto'](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | Cosa viene inviato per primo sul wire | Con `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (predefinito) | `server/discover`. Se riceve una risposta legacy, ripiega su `initialize`. | `2026-07-28` |
| `"2026-07-28"` | Niente. Il client adotta la versione senza inviare una sonda. | `2026-07-28` |
| `"legacy"` | `initialize`, identico byte per byte a 1.x. | `2025-11-25` |

La terza colonna mostra il valore stampato `client.protocol_version` eseguendo lo
snippet con ciascuna modalità. Il campo `mode` e la sua docstring si trovano in
`mcp/client/client.py` L335-342, mentre `Client.__aenter__` (L452-475) controlla quel campo:
chiama `"legacy"` chiama `initialize`, `"auto"` chiama `negotiate_auto`, mentre una
fissata chiama `adopt` senza inviare una sonda (L467).

### Due impostazioni predefinite da conoscere prima di farvi affidamento

- **`mode="auto"` ripiega in caso di quasi qualsiasi errore.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) chiama `initialize()` per ogni errore JSON-RPC
  tranne un -32022 senza una versione comune (L71-81). Su HTTP, il
  trasporto converte un 401 semplice in un errore JSON-RPC, quindi l'assenza di un token
  fa retrocedere la connessione. Il test
  `test_sdk_auto_mode_downgrades_on_a_bare_401` lo registra. Il
  `negotiate()` è più rigoroso: un errore di autorizzazione o un HTTP 401/403 non seleziona mai
  un'epoca.
- **Una versione `mode` fissata non invia alcuna sonda.** Con un server meno recente che non controlla
  il `initialize`, la prima richiesta è la tua vera `tools/call`, e il server
  meno recente la esegue. L'SDK poi rifiuta la risposta, perché il risultato non ha
  un `resultType`. Il test
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` mostra che la chiamata è stata eseguita prima che il client se ne accorgesse. Se gli effetti collaterali sono importanti, invia prima una sonda
  con
  in questo laboratorio, oppure usa `negotiate()` con la tua gestione `mode="auto"` dell'autenticazione.
  Il timeout della sonda in

è `mode="auto"` L68 `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` . Non è un)argomento, quindi il `Client` del laboratorio usa
`negotiate()` invece, e i test impostano 0,5 secondi. `probe_timeout` La traccia acquisita

## Ecco la stessa

chiamata con lo stesso `get_forecast` , dalle tracce salvate nel repository. Le righe sono troncate con `modern_peer.py`Prima
: un handshake, poi richieste semplici. `…`.

**Dopo** (`traces/before-2025-11-25.jsonl`): una sonda, poi ogni richiesta

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**include il proprio** (`traces/after-2026-07-28.jsonl`), e ogni risultato ha un
Le importazioni rinominate non mostrano nulla di tutto questo. La traccia sì: nessun `_meta`, nessun `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

, e una versione in ogni richiesta. `initialize`in
`notifications/initialized`legge una traccia e restituisce `prove_revision()`
per il `probe_client.py` primo file e `legacy 2025-11-25` per il secondo.
lo verifica e `modern 2026-07-28` fallisce se una nuova acquisizione
`test_committed_traces_prove_old_and_new` è diversa dai file salvati nel repository.
`test_fresh_captures_match_the_committed_traces` Controlli di SDK 2.3
quando registri uno strumento

## La pagina degli strumenti del 2026-07-28 dice `x-mcp-header` «DEVE essere applicato solo a

parametri con tipi primitivi `x-mcp-header` intero, stringa, booleano
. I parametri di (tipo number non sono consentiti»)Definizioni degli strumenti
A partire dalla versione 2.3.0, l'SDK applica questa regola quando registri lo strumento, non quando un client
([lo chiama. Le](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
note di rilascio della versione 2.3.0
dicono
[, e](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
sollevano `@mcp.tool()`, `add_tool`PR `Tool.from_function` . Nell'SDK installato, l'eccezione viene sollevata in
`InvalidSignature` (L109, e le regole si trovano in #3620)L191-232.
`mcp/server/mcpserver/tools/base.py` lo dimostra: il parametro
`mcp/shared/inbound.py` genera un'eccezione al momento del decoratore, mentre la stessa annotazione su un parametro

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` viene registrata. Se un server 1.x aveva un'annotazione header su un parametro `float`
, list o enum, ora genera un errore al momento dell'importazione. Per un header `str`
facoltativo, le note di rilascio riportano `float`,
`str | None`Altre rinomine che incontrerai
Nella
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## guida alla migrazione

ora è [McpError rinominato](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` è stato rimosso. Usa `MCPError`
  ([, oppure passa una stringa](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` URL a `streamable_http_client`rimosso
  e `Client`
  ([streamablehttp_client sono sostituiti da](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` scambio httpx2 `httpx-sse` Se il tuo flusso di lavoro stdio si basa su sampling, elicitation o `httpx2`
  ([roots avviati dal server, la guida dice di passare](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- . Una connessione 2026-07-28
  li rifiuta con `mode="legacy"`Esegui la trascrizione condivisa
  La `NoBackChannelError`.

## lezione sul core stateless

contiene una [trascrizione sul wire](../../17-stateless-core/README.md) che ogni server
[di linguaggio deve riprodurre. Da](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) Aspettati
e
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

. Questo risultato è stato osservato per questa scheda. `Ran 1 test` Poi esegui la suite di questo laboratorio da `OK`per vedere il suo

README
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (Aspettati
[e](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

Torna alla `Ran 20 tests` panoramica della lezione. `OK`.

Panoramica della lezione [Vai alla panoramica della lezione](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->