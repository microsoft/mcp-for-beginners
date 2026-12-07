# Características del protocolo en una aplicación MCP sin estado

Esta lección está dirigida a [la especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Todos los ejemplos ejecutables de Python usan **3.13.17** y el `mcp` SDK oficial
**2.3.0**. Instala [requirements-test.txt](../../../../05-AdvancedTopics/requirements-test.txt) para
`pytest` **9.2.0** y el conjunto de dependencias fijado.

**Etapa 5 · Avanzado · Tiempo estimado: 60–120 minutos**, sin contar la configuración, las descargas
ni el aprovisionamiento en la nube. Completa [el Módulo 09](../../09-CaseStudy/README.md),
y luego prepara el [entorno de pruebas local](../README.md#run-and-validate).
El tiempo de vida (TTL) indica durante cuánto tiempo se puede reutilizar un resultado almacenado en caché.
JSON-RPC es el formato de mensajes usado para solicitudes, respuestas y errores.
Los eventos enviados por el servidor (SSE) transportan eventos del servidor mediante HTTP.

## Objetivos de aprendizaje

- Descubrir las capacidades del servidor sin un intercambio de inicialización.
- Probar herramientas, recursos, plantillas de recursos y prompts.
- Informar del progreso asociado a una solicitud y limpiar el trabajo cancelado.
- Completar una solicitud de varias rondas de ida y vuelta (MRTR).
- Distinguir los errores del protocolo de los fallos de ejecución de herramientas.
- Aplicar las sugerencias actuales de caché, las reglas de registro y los límites de las extensiones.

## Ejecuta los ejemplos reales

Desde `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

El [servidor](../../../../05-AdvancedTopics/samples/advanced_server.py) y el
[cliente](../../../../05-AdvancedTopics/samples/advanced_client.py) son el código fuente ejecutable de esta
lección. El cliente inicia un subproceso stdio real con `sys.executable`,
usa `Client(..., mode="2026-07-28")`, y llama a las funciones de descubrimiento, listado de herramientas,
lectura de recursos, recuperación de prompts y una herramienta que solicita información. No llama a
`initialize()` ni anuncia Roots, Sampling o Logging.

El cliente imprime `Protocol: 2026-07-28 complete`, una lista de herramientas, el recurso,
y los resultados de las herramientas brief y observation. El comando de prueba muestra un resumen de
aprobados/y fallidos. Si falla la `mcp` importación, activa el entorno desde
la configuración del [módulo](../README.md#run-and-validate) y vuelve a ejecutar los comandos.

## Descubrimiento y metadatos de solicitud

`server/discover` anuncia las versiones y capacidades compatibles, así como la identidad del
servidor. Cada solicitud incluye de forma independiente su versión y las capacidades del
cliente en `_meta`; se recomienda identificar al cliente. El SDK
establece estos campos. El descubrimiento no es una sesión autenticada ni concede permisos. No confíes en los metadatos de identidad del cliente como prueba de quién realiza la llamada.
No confíes en los metadatos de identidad del cliente como prueba de quién realiza la llamada.

El cliente llama explícitamente a `client.session.send_discover("2026-07-28")`,
valida el valor devuelto `DiscoverResult`, y lo adopta. En SDK 2.3.0, forzar un
modo moderno puede precargar un descubrimiento sintético; el mero hecho de llamar a
`session.discover()` después no demuestra que se haya realizado una consulta por el cable.
Adoptar el resultado real actualiza los metadatos locales sin crear una
sesión de protocolo.

Los resultados ordinarios correctos incluyen `resultType: "complete"`. El descubrimiento,
los listados, las lecturas de recursos y los listados de plantillas de recursos también incluyen `ttlMs`
y `cacheScope`. Un TTL de cero significa que no se reutilizan datos en función de su frescura. Los datos privados almacenados en caché
deben seguir estando restringidos a quien tenga autorización para acceder a ellos, aunque coincida el URI de un recurso.
Devuelve un orden determinista para las herramientas; no es necesario que sea alfabético.

## MRTR

La `prepare_brief` herramienta necesita una elección de audiencia que no sea confidencial:

1. El cliente llama a la herramienta con un tema.
2. El servidor comprueba la capacidad de elicitación del cliente y devuelve un
   `InputRequiredResult` con una `elicitation/create` solicitud y un esquema de objeto.
3. El cliente obtiene la audiencia y vuelve a llamar a la misma herramienta con
   `inputResponses`, usando un ID de solicitud JSON-RPC nuevo.
4. El servidor lee `ctx.input_responses`, valida la respuesta y devuelve
   el resumen terminado.

La `Client` gestiona los reintentos mediante su callback. La prueba también
usa `client.session.call_tool(..., allow_input_required=True)` para inspeccionar el
resultado intermedio y proporcionar la respuesta explícitamente. El helper de canal de retorno heredado de SDK 2.3.0 se
`ctx.elicit()` omite **deliberadamente** en el servidor moderno.
No se realiza ningún trabajo con efectos secundarios antes de validar la respuesta.

Un `requestState`opaco, si está presente, debe devolverse sin cambios. Protege
el estado del servidor que afecta al acceso o a la lógica de negocio vinculándolo a la integridad, el principal, los parámetros de solicitud
y la expiración. Las acciones de un solo uso también requieren protección contra repeticiones del lado del servidor. Este ejemplo de audiencia de solo lectura no necesita
estado de continuación ni trata la elicitación como autenticación o aprobación de acciones.
estado de continuación ni trata la elicitación como autenticación o aprobación de acciones.

## Progreso y cancelación

`stream_observations` procesa un lote sintético acotado. Cada
registro completado genera `ctx.report_progress(...)`; el resultado solo se devuelve cuando
se completa el lote. El cliente proporciona un callback de progreso para recibir estas
notificaciones asociadas a la solicitud.

Usa esperas que admitan la cancelación, lotes acotados, plazos límite y `finally`
limpieza. No captures `BaseException` ni suprimas la cancelación. Cancelar una
solicitud MCP no revierte una escritura realizada en un sistema posterior. Antes de reintentar una
solicitud fallida, decide si la aplicación necesita una clave de idempotencia.

Las notificaciones de cambios de larga duración pertenecen a `subscriptions/listen`, un flujo tras la respuesta POST habilitado de forma explícita,
no a un GET independiente ni a un canal SSE para toda la sesión.
El progreso de una operación permanece en el flujo de respuesta de esa operación.

## Recursos, prompts y errores

El servidor proporciona `lesson://catalog`, la plantilla
`lesson://documents/{document}`y `review_evidence`. El parámetro document
se incluye en una lista de permitidos, en lugar de interpretarse como una ruta del sistema de archivos. Un prompt
crea una entrada sugerida para el modelo; no es una política de autorización ejecutable.

| Fallo | Tratamiento actual |
| --- | --- |
| Versión no compatible | JSON-RPC `-32022`, con las versiones compatibles |
| La ruta HTTP/no coincide con el encabezado | JSON-RPC `-32020` |
| Falta una capacidad obligatoria | JSON-RPC `-32021` |
| Falta el recurso o los parámetros no son válidos | JSON-RPC `-32602` |
| Método desconocido | JSON-RPC `-32601` |
| Error de validación de herramienta/fallo del proveedor | Resultado de herramienta con `isError: true` |

En Streamable HTTP, el código de estado transmite parte de la respuesta:

- Un método no compatible, como `ping`eliminado, devuelve HTTP `404` con
  `-32601`. Esto difiere de un `404` sin más, enviado por un endpoint que no habla
  MCP en absoluto.
- Un POST de notificación aceptado devuelve `202 Accepted` sin cuerpo. El núcleo de julio
  no define ninguna notificación que un cliente HTTP tenga que enviar; para cancelar una
  solicitud HTTP, cierra su respuesta.
- Cuando una llamada emite progreso antes de terminar, el servidor confirma una
  `text/event-stream` respuesta. Los servidores DEBERÍAN enviar `X-Accel-Buffering: no` para que
  los proxies no la almacenen en búfer, y los comentarios SSE periódicos la mantengan activa. Una llamada que
  no emite nada devuelve JSON simple.

`test_http_request_contract_and_boundary` y
`test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json`
en [test/test_advanced.py](../../../../05-AdvancedTopics/tests/test_advanced.py) comprueban cada caso.

Lanza la excepción `ToolError` del SDK para los fallos de herramienta previstos; no devuelvas una cadena que parezca un éxito y empiece con «Error». No expongas
URL de proveedores que contengan claves, tokens o cargas sin procesar de excepciones.
URL de proveedores que contengan claves, tokens o cargas sin procesar de excepciones.

## Registro y extensiones

Escribe los registros operativos en stderr para stdio, nunca en stdout. Para la telemetría en producción, prefiere
OpenTelemetry. Protocol Logging está obsoleto; si lo
mantienes, establece `io.modelcontextprotocol/logLevel` en **cada** solicitud que lo pida
y no emitas ningún mensaje de protocolo para las llamadas que lo omitan. `logging/setLevel`
y `ping` se han eliminado.

Las Tasks de larga duración se trasladaron fuera del núcleo a la extensión
[Tasks](https://modelcontextprotocol.io/extensions/tasks).
Negocia explícitamente la compatibilidad con extensiones. No copies ejemplos experimentales anteriores de
`tasks/result` o `tasks/list` a una implementación actual. Este ejemplo acotado del núcleo no anuncia compatibilidad con Tasks.
a una implementación actual. Este ejemplo acotado del núcleo no anuncia compatibilidad con Tasks.

## Práctica

Inspecciona el resultado MRTR sin procesar en la prueba. Rechaza la solicitud de información y confirma
que no se devuelve ningún resumen. Añade una prueba de cancelación en torno a una operación de proveedor que controles, incluida la limpieza de sus recursos,
en lugar de asumir que la cancelación
deshace una acción externa.

## Verificación y repaso

¿Un resultado `input_required` autoriza un efecto secundario? No. Solicita
información adicional; la autorización y cualquier aprobación necesaria siguen siendo independientes.
El descubrimiento describe las capacidades, y cada solicitud actual lleva sus propios
metadatos en lugar de depender de una sesión de protocolo.

## Referencias

- [Registro de cambios de la revisión](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Código fuente del SDK de Python en v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## ¿Qué sigue?

**Anterior:** [transporte personalizado](../mcp-transport/README.md) ·
**Siguiente:** [razonamiento multiagente adversarial](../mcp-adversarial-agents/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->