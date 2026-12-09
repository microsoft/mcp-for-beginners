# Política de gateway en Python

> Esta lección está dirigida a la [especificación de MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ejecuta una pasarela de políticas, un servidor MCP y un simulador de proveedor en la interfaz de loopback y,
observa cómo un cliente host replica encabezados, amplía ámbitos, propaga una traza y reintenta de forma segura una
escritura perdida. Lee primero el [resumen de la lección](../../README.md).

## Requisitos previos y configuración

Usa Python 3.13.17. En este directorio:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

En macOS/Linux, actívalo con `source .venv/bin/activate`.
La única dependencia fijada es MCP SDK 2.3.0. El laboratorio también importa `mcp-types`, `httpx2`,
`uvicorn`, `starlette`, `pydantic`, `pyjwt` y `opentelemetry-api`, que
instala esa versión del SDK.

## Ejecutar

```powershell
python -W error client.py
```

El cliente inicia el proveedor, el servidor MCP y la pasarela en puertos de loopback libres,
ejecuta una demostración y muestra cinco líneas JSON. Compáralas
con la [salida esperada](../../README.md#run-the-lab).

Para mantener la pila en ejecución y poder enviar tus propias solicitudes, ejecuta
`python gateway.py --port 8765`. Muestra la URL de la pasarela y el emisor del laboratorio,
y se ejecuta hasta que pulses Ctrl+C. En otra terminal de este directorio, genera un
token de laboratorio para esa pasarela:

```powershell
python -c "import tokens; print(tokens.mint('alice', ['forecast:read'], audience='http://127.0.0.1:8765/mcp'))"
```

Envíalo como `Authorization: Bearer <token>` junto con los encabezados de enrutamiento que
describe la lección. La pasarela rechaza cualquier solicitud que tenga un encabezado `Origin`,
así que usa un cliente que no sea de navegador, como `curl`.

## Archivos

| Archivo | Contenido |
| --- | --- |
| `gateway.py` | La pasarela de políticas, el auxiliar `running_stack()` y el fallo de respuesta descartada. |
| `server.py` | `MCPServer` con `get_forecast` y `book_slot`, el `BookingStore` idempotente y `ProviderStub`. |
| `client.py` | `HostClient`: réplica de encabezados, ampliación acotada de permisos, contexto de traza y reintentos seguros. |
| `tokens.py` | El emisor del laboratorio: tokens HS256, jerarquía de ámbitos, consentimiento e intercambio de código con `iss`. |
| `tracing.py` | Análisis de `traceparent` de W3C, filtrado de equipaje y un registro de tramos en memoria. |
| `test_gateway.py` | 44 pruebas agrupadas por criterio. |

## Verificar

```powershell
python -W error -m unittest -v test_gateway
```

Se esperan 44 pruebas satisfactorias. Se ejecutan sin conexión y se vinculan solo a `127.0.0.1` en
puertos efímeros. `python -m pytest -q` ejecuta las mismas pruebas.

| Clase de prueba | Criterio |
| --- | --- |
| `RoutingHeaderTests` | `Mcp-Method`, `Mcp-Name` y la versión del protocolo coinciden con el cuerpo; `tools/list` sin `Mcp-Name` se acepta. |
| `McpParamTests` | Una anotación `Region` válida, anotaciones no válidas y discrepancias entre encabezado y cuerpo. |
| `AuthorizationTests` | Los fallos de emisor, audiencia, expiración y firma (401) se distinguen de los fallos de ámbito (403); los encabezados nunca autorizan. |
| `StepUpTests` | Desafío, consentimiento, unión de ámbitos, un reintento, rechazo, reintentos acotados y `iss` de RFC 9207. |
| `TraceTests` | El mismo ID de traza y los enlaces de padre a través del proveedor, mantenidos `tracestate`, y equipaje sensible descartado. |
| `DroppedResponseTests` | Una nueva solicitud con la misma clave de operación crea una reserva. |
| `DemoTests` | `client.py` muestra la salida documentada en la lección. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->