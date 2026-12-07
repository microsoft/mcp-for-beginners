# Tarjeta de migración de Python

> Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Usa esta tarjeta para migrar un servidor y un cliente MCP de Python del SDK 1.x
(2025-11-25 y anteriores) a MCP Python SDK 2.3.0 (2026-07-28). Python es la
ruta ejecutable del laboratorio. Cada fragmento y traza de aquí se ejecutó con `mcp==2.3.0`
en Python 3.13. La guía oficial es
[Migrar a v2](https://py.sdk.modelcontextprotocol.io/migration/).

## Servidor: `FastMCP` se convierte en `MCPServer`

La sección de la guía
[FastMCP se renombró a MCPServer](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
explica el cambio de nombre. El paquete `mcp.server.fastmcp` ya no existe en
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

Dentro de una herramienta, `ctx.fastmcp` ahora es `ctx.mcp_server`. Tus funciones `@server.tool()`
no cambian en ningún otro aspecto. Con stdio, `server.run()` responde
`server/discover` y `_meta` por solicitud para 2026-07-28, y sigue aceptando
un protocolo de enlace `initialize` de un cliente antiguo. Por eso un proceso puede
producir tanto las trazas de antes como las de después que aparecen a continuación.

## Cliente: el uso explícito de capas se convierte en `Client(target)`

En 1.x, construías tú mismo tres capas: un transporte, una sesión y un
protocolo de enlace `initialize`. Esa estructura por capas sigue funcionando en 2.3.0 y sigue hablando
2025-11-25. Así es como el laboratorio captura la traza anterior (`capture_before` en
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

En 2.3.0, `Client` se encarga de las tres capas y elige el protocolo con `mode`
([El cliente usa mode='auto' de forma predeterminada](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | Qué se envía primero por la conexión | Frente a `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (predeterminado) | `server/discover`. Si recibe una respuesta antigua, recurre a `initialize`. | `2026-07-28` |
| `"2026-07-28"` | Nada. El cliente adopta la versión sin sondear. | `2026-07-28` |
| `"legacy"` | `initialize`, byte por byte, como en 1.x. | `2025-11-25` |

La tercera columna muestra el `client.protocol_version` impreso al ejecutar el
fragmento con cada modo. El campo `mode` y su cadena de documentación están en
`mcp/client/client.py` L335-342, y `Client.__aenter__` (L452-475) toma distintas ramas
según su valor: `"legacy"` llama a `initialize`, `"auto"` llama a `negotiate_auto`, y
una versión fijada llama a `adopt` sin sondear (L467).

### Dos valores predeterminados que debes conocer antes de depender de ellos

- **`mode="auto"` recurre a otra opción ante casi cualquier error.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) llama a `initialize()` para todos los errores JSON-RPC
  excepto un -32022 sin una versión mutuamente compatible (L71-81). En HTTP, el
  transporte convierte un 401 sin más en un error JSON-RPC, así que la falta de un token
  rebaja la conexión. La prueba
  `test_sdk_auto_mode_downgrades_on_a_bare_401` lo registra. El
  `negotiate()` del laboratorio es más estricto: un error de permisos o un HTTP 401/403 nunca selecciona
  una era.
- **Una versión `mode` fijada no sondea.** Frente a un servidor antiguo que no comprueba
  si hay `initialize`, la primera solicitud es tu `tools/call` real, y el servidor antiguo
  la ejecuta. Después, el SDK rechaza la respuesta porque el resultado no tiene
  `resultType`. La prueba
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` muestra
  que la llamada se ejecutó antes de que el cliente se diera cuenta. Si los efectos secundarios son importantes, sondea primero
  con `negotiate()` en este laboratorio, o usa `mode="auto"` con tu propia gestión de
  autenticación.

El tiempo de espera del sondeo en `mode="auto"` es `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68). No es un argumento de `Client`, así que el
`negotiate()` del laboratorio recibe `probe_timeout` en su lugar, y las pruebas pasan 0,5 segundos.

## La traza capturada

Aquí está la misma llamada `get_forecast` contra el mismo `modern_peer.py`, tomada de
las trazas confirmadas. Las líneas se recortan con `…`.

**Antes** (`traces/before-2025-11-25.jsonl`): un protocolo de enlace, seguido de solicitudes sin formato.

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**Después** (`traces/after-2026-07-28.jsonl`): un sondeo, luego cada solicitud
lleva su propio `_meta`, y cada resultado tiene un `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

Los cambios de nombre de las importaciones no muestran nada de esto. La traza sí: no hay `initialize`, ni
`notifications/initialized`, y cada solicitud incluye una versión. `prove_revision()`
en `probe_client.py` lee una traza y devuelve `legacy 2025-11-25` para el
primer archivo y `modern 2026-07-28` para el segundo.
`test_committed_traces_prove_old_and_new` lo comprueba, y
`test_fresh_captures_match_the_committed_traces` falla si una nueva captura
difiere de los archivos confirmados.

## El SDK 2.3 comprueba `x-mcp-header` al registrar una herramienta

La página de herramientas de 2026-07-28 indica que `x-mcp-header` «MUST only be applied to
parameters with primitive types (integer, string, boolean). Parameters with
type number are not permitted»
([Definiciones de herramientas](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
A partir de 2.3.0, el SDK lo aplica al registrar la herramienta, no cuando un cliente
la invoca. Las
[notas de la versión 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
indican que `@mcp.tool()`, `add_tool` y `Tool.from_function` generan
`InvalidSignature` (PR #3620). En el SDK instalado, el error se genera en
`mcp/server/mcpserver/tools/base.py` L109, y las reglas están en
`mcp/shared/inbound.py` L191-232.

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` lo demuestra: el parámetro `float`
genera un error en el decorador, y la misma anotación en un parámetro `str`
se registra. Si un servidor 1.x tenía una anotación de encabezado en un parámetro `float`,
`str | None`, de lista o de enumeración, ahora falla en el momento de la importación. Para un encabezado
opcional, las notas de la versión indican
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## Otros cambios de nombre que encontrarás

Según la [guía de migración](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` ahora es `MCPError`
  ([McpError cambió de nombre](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` se eliminó. Usa `streamable_http_client`, o pasa una
  cadena URL a `Client`
  ([streamablehttp_client se eliminó](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` y `httpx-sse` se reemplazaron por `httpx2`
  ([intercambio de httpx2](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- Si tu flujo de trabajo con stdio depende de muestreo, elicitación o raíces iniciados por el servidor,
  la guía indica que pases `mode="legacy"`. Una conexión 2026-07-28
  los rechaza con `NoBackChannelError`.

## Ejecuta la transcripción compartida

La [lección del núcleo sin estado](../../17-stateless-core/README.md) contiene una
[transcripción de la conexión](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) que el servidor de cada
lenguaje debe reproducir. Desde
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

Se esperan `Ran 1 test` y `OK`. Ese resultado se observó para esta tarjeta.

Luego ejecuta la suite de este laboratorio desde
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (consulta su
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

Se esperan `Ran 20 tests` y `OK`.

Vuelve al [índice de lecciones](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->