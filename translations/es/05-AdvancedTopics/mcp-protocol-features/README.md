# Características del protocolo en una aplicación MCP sin estado

Esta lección está dirigida a [la especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Todos los ejemplos ejecutables de Python usan **3.13.17** y el `mcp` SDK oficial
**2.3.0**. Instala [requirements-test.txt](../../../../05-AdvancedTopics/requirements-test.txt) para
`pytest` **9.2.0** y el conjunto de dependencias fijado.

**Etapa 5 · Avanzado · Duración estimada: 60–120 minutos**, sin incluir la configuración, las descargas
ni el aprovisionamiento en la nube. Completa [el módulo 09](../../09-CaseStudy/README.md),
y luego prepara el [entorno de pruebas local](../README.md#run-and-validate).
Tiempo de vida (TTL) indica durante cuánto tiempo se puede reutilizar un resultado almacenado en caché.
JSON-RPC es el formato de mensajes que se usa para solicitudes, respuestas y errores.
Los eventos enviados por el servidor (SSE) transportan eventos del servidor a través de HTTP.

## Objetivos de aprendizaje

- Descubrir las capacidades del servidor sin un protocolo de enlace de inicialización.
- Probar herramientas, recursos, plantillas de recursos y prompts.
- Informar del progreso asociado a una solicitud y limpiar el trabajo cancelado.
- Completar una solicitud de varias idas y vueltas (MRTR).
- Distinguir los errores del protocolo de los fallos de ejecución de las herramientas.
- Aplicar las indicaciones actuales de caché, las reglas de registro y los límites de las extensiones.

## Ejecuta los ejemplos reales

Desde `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

El [servidor](../../../../05-AdvancedTopics/samples/advanced_server.py) y el
[cliente](../../../../05-AdvancedTopics/samples/advanced_client.py) son el código fuente ejecutable de esta
lección. El cliente inicia un subproceso real de stdio con `sys.executable`,
usa `Client(..., mode="2026-07-28")`, y llama a las funciones de descubrimiento y listado de herramientas,
lectura de recursos, recuperación de prompts y a una herramienta que solicita información. No llama a
`initialize()` ni anuncia Roots, Sampling o Logging.

El cliente imprime `Protocol: 2026-07-28 complete`, una lista de herramientas, el recurso
y los resultados de las herramientas de resumen y observación. El comando de prueba muestra un resumen de
éxitos/y fallos. Si falla la `mcp` importación, activa el entorno de
configuración del [módulo](../README.md#run-and-validate) y vuelve a ejecutar los comandos.

## Descubrimiento y metadatos de solicitud

`server/discover` anuncia las versiones compatibles, las capacidades y la identidad del
servidor. Cada solicitud incluye de forma independiente su versión y las
capacidades del cliente en `_meta`; se recomienda identificar al cliente. El SDK
añade estos campos automáticamente. El descubrimiento no es una sesión autenticada ni una concesión de permisos. No confíes en los metadatos de identidad del cliente como prueba de quién realiza la llamada.
El cliente llama explícitamente a

valida el valor devuelto `client.session.send_discover("2026-07-28")`,
y lo adopta. En SDK 2.3.0, forzar un `DiscoverResult`modo moderno puede precargar datos de descubrimiento sintéticos; llamar simplemente a
después no demuestra que se haya realizado una consulta por cable.
`session.discover()` Adoptar el resultado real actualiza los metadatos locales sin crear una sesión de protocolo.
Los resultados ordinarios satisfactorios incluyen
. El descubrimiento,

los listados, las lecturas de recursos y los listados de plantillas de recursos también incluyen `resultType: "complete"`y
. Un TTL de cero significa que no se reutilizan datos por vigencia. Los datos privados en caché `ttlMs`
deben mantenerse limitados a la persona autorizada que los solicita, incluso si coincide el URI de un recurso. `cacheScope`Devuelve las herramientas en un orden determinista; no es necesario que sea alfabético.
MRTR
La herramienta

## requiere elegir un público destinatario sin datos sensibles:

El cliente llama a la herramienta con un tema. `prepare_brief` El servidor comprueba la capacidad de solicitud de información del cliente y devuelve un

1. con una solicitud
2. y un esquema de objeto.
   `InputRequiredResult` El cliente obtiene el público destinatario y vuelve a llamar a la misma herramienta con `elicitation/create` , usando un nuevo ID de solicitud JSON-RPC.
3. El servidor lee
   `inputResponses`, valida la respuesta y devuelve
4. el resumen completado. `ctx.input_responses`La API de alto nivel
   gestiona los reintentos mediante su función de retorno de llamada. La prueba también

usa `Client` para inspeccionar el resultado
intermedio y proporcionar la respuesta explícitamente. El ayudante heredado de `client.session.call_tool(..., allow_input_required=True)` canal de retorno de SDK 2.3.0 se
omite
`ctx.elicit()` deliberadamente en el servidor **moderno. No se realiza ningún trabajo con efectos secundarios antes de validar la respuesta.** Un valor
opaco, si está presente, debe devolverse sin cambios. Protege el estado del servidor que afecta al acceso o a la lógica de negocio mediante la vinculación a la integridad, la identidad principal, los parámetros de solicitud y la caducidad. Las acciones de un solo uso también necesitan protección contra repeticiones en el servidor. Este ejemplo de público destinatario de solo lectura no necesita estado de continuación y no considera que la solicitud de información sea autenticación ni aprobación de acciones.

Progreso y cancelación `requestState`procesa un lote sintético acotado. Cada registro completado
genera
; el resultado se devuelve solo cuando
se completa el lote. El cliente proporciona una función de retorno de llamada para recibir estas notificaciones asociadas a la solicitud.
Usa esperas que admitan cancelación, lotes acotados, plazos y limpieza. No captures

## ni suprimas la cancelación. Cancelar una solicitud MCP no revierte una escritura en un sistema posterior. Antes de reintentar una solicitud interrumpida, decide si la aplicación necesita una clave de idempotencia.

`stream_observations` Las notificaciones de cambios de larga duración corresponden a
, un flujo posterior a la respuesta POST con participación voluntaria, no a un GET independiente ni a un canal SSE para toda la sesión. `ctx.report_progress(...)`El progreso de una operación permanece en el flujo de respuesta de esa operación.
Recursos, prompts y errores
El servidor proporciona

, la plantilla `finally`
y `BaseException` . El parámetro de documento
se limita mediante una lista de permitidos en lugar de interpretarse como una ruta del sistema de archivos. Un prompt
crea una entrada sugerida para el modelo; no es una política de autorización ejecutable.

Fallo `subscriptions/listen`Gestión actual
Versión no compatible
JSON-RPC

## El encabezado de enrutamiento HTTP no coincide

JSON-RPC `lesson://catalog`Falta una capacidad obligatoria
`lesson://documents/{document}`JSON-RPC `review_evidence`Falta un recurso o los parámetros no son válidos
JSON-RPC
Método desconocido

| JSON-RPC | Error de validación de herramienta o fallo del proveedor |
| --- | --- |
| Resultado de herramienta con | En Streamable HTTP, el código de estado transmite parte de la respuesta: `-32022`Un método no compatible, como |
| eliminado, devuelve HTTP/con | . Esto es distinto de un `-32020` |
| sin cuerpo procedente de un endpoint que no admite | MCP en absoluto. `-32021` |
| Una solicitud POST de notificación aceptada devuelve | sin cuerpo. El protocolo core de julio `-32602` |
| no define ninguna notificación de cliente que un cliente HTTP deba enviar; para cancelar una solicitud | HTTP, cierra su respuesta. `-32601` |
| Cuando una llamada emite progreso antes de finalizar, el servidor confirma una/respuesta. Los servidores DEBERÍAN enviar | para que los proxies no almacenen los datos en búfer, y los comentarios SSE periódicos la mantienen activa. Una llamada que `isError: true` |

no emite nada devuelve JSON sin formato.

- y `ping`en `404` pruebas
  `-32601`.py `404` comprueban cada caso.
  Genera el
- del SDK para los fallos esperados de las herramientas; no devuelvas una cadena aparentemente satisfactoria que empiece por «Error». No expongas URL de proveedores que contengan claves, tokens o contenido bruto de excepciones. `202 Accepted` Registro y extensiones
  Escribe los registros operativos en stderr para stdio, nunca en stdout. Para la telemetría de producción, prefiere
  OpenTelemetry. El registro del protocolo está obsoleto; si
- lo mantienes, establece
  `text/event-stream` en `X-Accel-Buffering: no` cada solicitud
  y no emitas mensajes de protocolo para las llamadas que no lo soliciten.
  y

`test_http_request_contract_and_boundary` se eliminaron.
`test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json`
Las tareas de larga duración se sacaron del protocolo core y pasaron a la [extensión Tasks/test_advancedNegocia explícitamente la compatibilidad con extensiones. No copies los antiguos ejemplos experimentales](../../../../05-AdvancedTopics/tests/test_advanced.py) o

en una implementación actual. Este ejemplo acotado del protocolo core no anuncia Tasks. `ToolError` Practica
Inspecciona el resultado MRTR sin procesar en la prueba. Rechaza la solicitud de información y confirma
que no se devuelve ningún resumen. Añade una prueba de cancelación alrededor de una operación de proveedor que controles, incluida la limpieza de sus recursos, en lugar de asumir que la cancelación

## revierte una acción externa.

Verifica y repasa
¿Un resultado de
autoriza un efecto secundario? No. Solicita `io.modelcontextprotocol/logLevel` información adicional; la autorización y cualquier aprobación necesaria son aspectos independientes. **El descubrimiento describe las capacidades, y cada solicitud actual incluye sus propios** metadatos, en lugar de depender de una sesión de protocolo.
Referencias `logging/setLevel`
Registro de cambios de la revisión `ping` MRTR

Código fuente del SDK de Python en v2.3.0
[Qué sigue](https://modelcontextprotocol.io/extensions/tasks).
Anterior
`tasks/result` transporte personalizado `tasks/list` Siguiente
razonamiento multiagente adversarial

## .

Completa
el entorno de pruebas local
.
para las versiones

## y el conjunto de dependencias fijado.

MRTR `input_required` La herramienta
requiere elegir un público destinatario sin datos sensibles:
El cliente llama a la herramienta con un tema.
El servidor comprueba la capacidad de solicitud de información del cliente y devuelve un

## con una solicitud

- [y un esquema de objeto.](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [El cliente obtiene el público destinatario y vuelve a llamar a la misma herramienta con](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [, usando un nuevo ID de solicitud JSON-RPC.](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## El servidor lee

**, valida la respuesta y devuelve:** [el resumen completado.](../mcp-transport/README.md) ·
**La API de alto nivel:** [gestiona los reintentos mediante su función de retorno de llamada.](../mcp-adversarial-agents/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->