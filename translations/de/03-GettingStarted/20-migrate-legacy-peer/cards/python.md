# Python-Migrationsübersicht

> Diese Lektion richtet sich an [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Verwende diese Übersicht, um einen Python-MCP-Server und -Client von SDK 1.x
((2025-11-25 und früher)) auf MCP Python SDK 2.3.0 umzustellen (2026-07-28). Python ist der
ausführbare Track des Labs. Alle Snippets und Traces hier wurden ausgeführt mit `mcp==2.3.0`
unter Python 3.13. Der offizielle Leitfaden ist
[Migration zu v2](https://py.sdk.modelcontextprotocol.io/migration/).

## Server: `FastMCP` wird zu `MCPServer`

Im Leitfaden wird im Abschnitt
[FastMCP umbenannt in MCPServer](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
die Umbenennung beschrieben. Das `mcp.server.fastmcp` package existiert nicht mehr in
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

Innerhalb eines Tools ist `ctx.fastmcp` jetzt `ctx.mcp_server`. Deine `@server.tool()`
Funktionen ändern sich ansonsten nicht. Bei stdio `server.run()` liefert
`server/discover` und pro Anfrage `_meta` für 2026-07-28, und akzeptiert weiterhin
einen `initialize` Handshake von einem älteren Client. Deshalb kann ein Prozess sowohl die Traces davor als auch danach
erzeugen.

## Client: Explizite Schichtung wird zu `Client(target)`

In 1.x hast du drei Schichten selbst aufgebaut: einen Transport, eine Sitzung und einen
`initialize` Handshake. Diese Schichtung funktioniert weiterhin unter 2.3.0 und spricht weiterhin
2025-11-25. So erfasst das Lab den Trace davor (`capture_before` unter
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

In 2.3.0 `Client` übernimmt alle drei Schichten und wählt das Protokoll anhand von `mode`
([Client verwendet standardmäßig mode='auto'](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | Was zuerst über die Leitung geht | Bei `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (standardmäßig) | `server/discover`. Bei einer Legacy-Antwort erfolgt ein Fallback auf `initialize`. | `2026-07-28` |
| `"2026-07-28"` | Nichts. Der Client übernimmt die Version ohne Probe. | `2026-07-28` |
| `"legacy"` | `initialize`, bytegenau wie in 1.x. | `2025-11-25` |

Die dritte Spalte zeigt das ausgegebene `client.protocol_version` beim Ausführen des
Snippets mit jedem Modus. Das `mode` Feld und seine Docstring stehen unter
`mcp/client/client.py` L335-342, und `Client.__aenter__` (L452-475) Verzweigungen
darauf: `"legacy"` ruft `initialize`, `"auto"` ruft `negotiate_auto`auf, und ein
festgelegter Modus ruft `adopt` ohne Probe (L467).

### Zwei Defaults, die du kennen solltest, bevor du dich darauf verlässt

- **`mode="auto"` fällt bei fast jedem Fehler zurück.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) ruft `initialize()` bei jedem JSON-RPC-
  Fehler auf, außer bei einem -32022 ohne gemeinsame Version (L71-81). Über HTTP wandelt der
  Transport ein einfaches 401 in einen JSON-RPC-Fehler um, sodass ein fehlendes Token
  die Verbindung herabstuft. Der Test
  `test_sdk_auto_mode_downgrades_on_a_bare_401` hält das fest. Das
  `negotiate()` ist strenger: Ein Berechtigungsfehler oder HTTP 401/403 wählt nie
  eine Ära.
- **Ein festgelegter Modus `mode` sendet keine Probe.** Bei einem alten Server, der nicht auf
  prüft `initialize`, ist die erste Anfrage dein echter `tools/call`, und der alte
  Server führt sie aus. Das SDK lehnt die Antwort danach ab, weil das Ergebnis
  keine `resultType`enthält. Der Test
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` zeigt:
  Der Aufruf wurde ausgeführt, bevor es der Client bemerkte. Wenn Seiteneffekte wichtig sind, solltest du zuerst prüfen
  mit `negotiate()` in diesem Lab oder `mode="auto"` mit eigener Authentifizierung
  vorgehen.

Das Probe-Timeout in `mode="auto"` beträgt `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68). Es ist kein `Client` Argument, daher verwendet das Lab
`negotiate()` stattdessen `probe_timeout` und die Tests setzen 0,5 Sekunden.

## Der aufgezeichnete Trace

Hier ist derselbe `get_forecast` Aufruf mit demselben `modern_peer.py`, aus
den eingecheckten Traces. Zeilen werden gekürzt mit `…`.

**Davor** (`traces/before-2025-11-25.jsonl`): ein Handshake, dann einfache Anfragen.

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**Danach** (`traces/after-2026-07-28.jsonl`): eine Probe, dann enthält jede Anfrage
ihr eigenes `_meta`, und jedes Ergebnis hat ein `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

Umbenannte Imports zeigen davon nichts. Der Trace schon: kein `initialize`, kein
`notifications/initialized`und eine Version bei jeder Anfrage. `prove_revision()`
in `probe_client.py` liest einen Trace und gibt `legacy 2025-11-25` für die
erste Datei und `modern 2026-07-28` für die zweite zurück.
`test_committed_traces_prove_old_and_new` prüft das, und
`test_fresh_captures_match_the_committed_traces` schlägt fehl, wenn eine neue Aufzeichnung
von den eingecheckten Dateien abweicht.

## SDK-2.3-Prüfungen `x-mcp-header` beim Registrieren eines Tools

Auf der Tools-Seite vom 2026-07-28 steht `x-mcp-header` „DARF nur auf
Parameter mit primitiven Typen angewendet werden (integer, string, boolean). Parameter vom
Typ number sind nicht zulässig“
([Tooldefinitionen](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
Ab 2.3.0 erzwingt das SDK dies bei der Registrierung des Tools, nicht wenn ein Client
es aufruft. Die
[Versionshinweise zu 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
sagen `@mcp.tool()`, `add_tool`, und `Tool.from_function` lösen aus
`InvalidSignature` (PR #3620). Im installierten SDK befindet sich das Auslösen unter
`mcp/server/mcpserver/tools/base.py` L109, und die Regeln stehen unter
`mcp/shared/inbound.py` L191-232.

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` belegt es: Der `float`
Parameter löst den Fehler beim Decorator aus, und dieselbe Annotation an einem `str`
Parameter wird registriert. Wenn ein 1.x-Server eine Header-Annotation an einem `float`,
`str | None`, Listen- oder Enum-Parameter hatte, schlägt er jetzt beim Import fehl. Für einen
optionalen Header enthalten die Versionshinweise
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## Weitere Umbenennungen, auf die du stoßen wirst

Im [Migrationsleitfaden](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` ist jetzt `MCPError`
  ([McpError umbenannt](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` wurde entfernt. Verwende `streamable_http_client`, oder übergib einen
  URL-String an `Client`
  ([streamablehttp_client entfernt](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` und `httpx-sse` werden ersetzt durch `httpx2`
  ([Wechsel zu httpx2](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- Wenn dein stdio-Workflow auf serverinitiierte Sampling-, Elicitation- oder
  Roots angewiesen ist, sagt der Leitfaden, dass du `mode="legacy"`übergeben sollst. Eine Verbindung vom 2026-07-28
  verweigert sie mit `NoBackChannelError`.

## Gemeinsames Transkript ausführen

Die [zustandslose Core-Lektion](../../17-stateless-core/README.md) hat ein
[Wire-Transkript](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) das jeder
Sprachserver wiedergeben muss. Ab
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

Erwarte `Ran 1 test` und `OK`. Dieses Ergebnis wurde für diese Übersicht beobachtet.

Führe dann die Testsuite dieses Labs aus, um
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (dessen
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

Erwarte `Ran 20 tests` und `OK`.

Zurück zur [Lektionsübersicht](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->