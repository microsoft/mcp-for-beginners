# Procesa datos en tiempo real mediante MCP

> Esta lección tiene como objetivo [especificación de MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Los ejemplos ejecutables usan Python **3.13.17** y `mcp` **2.3.0** de
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avanzado · Tiempo estimado: 60–120 minutos**, sin contar la configuración, las descargas,
y el aprovisionamiento en la nube. Completa [el Módulo 09](../../09-CaseStudy/README.md)
y prepara el [entorno de pruebas local](../README.md#run-and-validate).
Un intermediario es un servicio que recibe y distribuye eventos entre aplicaciones.
Una suscripción de Pulsar define cómo los consumidores comparten y confirman los mensajes.
Los eventos enviados por el servidor (SSE) son una forma de que un servidor envíe eventos a través de HTTP.

## Objetivos de aprendizaje

- Distinguir el flujo de datos del intermediario del flujo de respuestas de MCP.
- Procesar un lote acotado de eventos con informes de progreso específicos de la solicitud.
- Aplicar políticas de contrapresión, cancelación, orden y reproducción.
- Elegir entre un identificador de tarea, una suscripción y el progreso de una solicitud, y
  recuperarse del fallo de cada uno.
- Diseñar una integración con Kafka/o Pulsar detrás de un punto de conexión MCP interoperable.

## Ejecutar el ejemplo

Empieza con `stream_observations` en
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Procesa de 1 a 10
observaciones sintéticas, informa del progreso después de cada una y devuelve un
resultado estructurado final. Los valores sintéticos son datos de prueba explícitos, no una
alternativa de producción en caso de que falle un intermediario.

Desde `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

La prueba realiza las llamadas mediante el SDK oficial, verifica el orden de las observaciones y las
tres actualizaciones de progreso, y comprueba el resultado `resultType: "complete"`.
En la salida del cliente, busca un resultado que contenga tres observaciones con
valores de secuencia `0`, `1`, y `2`. Si falla la importación de Python, activa el
entorno desde la [configuración del módulo](../README.md#run-and-validate).
El [adaptador de cola](../../../../05-AdvancedTopics/samples/queue_transport.py) demuestra colas acotadas de
un mensaje y una limpieza determinista del transporte.

## Tres flujos distintos

| Flujo | Propósito | Duración |
| --- | --- | --- |
| Tema del intermediario | Eventos duraderos y puntos de control | Independiente de MCP |
| Respuesta de herramienta/progreso | Informar del trabajo de una operación | Esa solicitud |
| `subscriptions/listen` | Notificaciones de cambios con suscripción voluntaria | Un flujo POST |

No envíes telemetría arbitraria como notificaciones de cambio de recursos de MCP ni mantengas
una solicitud de herramienta abierta indefinidamente como una suscripción genérica al intermediario. Expón
consultas acotadas, instantáneas o identificadores de cursor generados por el servidor adecuados para la
aplicación. Los identificadores deben caducar, poder revocarse y autorizarse en cada uso.

MCP no tiene inicialización que abarque toda la conexión ni una sesión de protocolo. Una
interrupción del flujo de respuesta hace perder la solicitud en curso; el HTTP Streamable actual no
reanuda mediante los identificadores de eventos de SSE ni `Last-Event-ID`. Un cursor de aplicación puede
permitir una reproducción deliberada, pero eso no equivale a reanudar el transporte.

## Vuelve a preguntar más tarde, avísame cuando cambie o dime cómo va

Cuando un cliente no puede simplemente esperar una respuesta, está planteando una de tres
preguntas. MCP 2026-07-28 responde a cada una con un mecanismo distinto, y cada
uno falla de manera diferente. Elige según la pregunta que haces, no según la palabra
«flujo»:

| Patrón | Mecanismo de MCP | Flujo que usa | Quién lo inicia | Qué ocurre si falla | Qué hace el cliente después | Laboratorio |
| --- | --- | --- | --- | --- | --- | --- |
| **Volver a preguntar más tarde** | La extensión Tasks, `io.modelcontextprotocol/tasks`. Es una extensión Beta que se habilita de forma voluntaria, no parte del protocolo principal. Una llamada devuelve un identificador de tarea; luego se usan `tasks/get`, `tasks/update`, y `tasks/cancel`. | No se mantiene ninguno abierto. Cada sondeo es una solicitud breve con su propia respuesta. | El cliente declara la extensión. El servidor decide, para cada solicitud, si devuelve un identificador. | La llamada de otro usuario `tasks/get` recibe `-32602`. Se confirma un `tasks/cancel` mientras la tarea sigue `working`. | Guarda el ID de la tarea en un almacenamiento duradero y sondea a `pollIntervalMs` hasta que la tarea alcance un estado terminal. | [Laboratorio de Tasks](../mcp-tasks/README.md#run-the-lab) |
| **Avísame cuando cambie el catálogo** | El núcleo incluye `subscriptions/listen`, con filtros como `toolsListChanged` o `resourceSubscriptions`, una confirmación y notificaciones etiquetadas con el ID de suscripción. | El propio flujo de respuesta de larga duración de la solicitud de escucha. | El cliente, al indicar los tipos de notificación que quiere. | El flujo termina sin un `subscriptions/listen` resultado. Los cambios ocurridos mientras estaba desconectado no se reproducen. | Vuelve a escuchar con un nuevo ID de solicitud, espera la nueva confirmación y luego vuelve a leer aquello de lo que dependes. | [Laboratorio de suscripciones](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Dime cómo va esta solicitud** | El núcleo incluye `notifications/progress`, que se corresponde con el `progressToken` que la solicitud envió en `_meta`. | El flujo de respuesta de esa única solicitud. | El cliente, al enviar un `progressToken`. El servidor decide si informa del progreso. | La respuesta se pierde después de que el progreso haya llegado a 2 de 2. Nada reanuda el flujo ni vuelve a entregar la respuesta. | Vuelve a leer para conocer el resultado o envía una nueva solicitud con un nuevo ID de solicitud. Al escribir, envía una clave de operación. | [Laboratorio de suscripciones, flujo de llamadas](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Puedes usarlos conjuntamente. El laboratorio de suscripciones mantiene abierto un flujo de escucha
mientras llama a una herramienta que informa del progreso, y el cliente distingue los dos
mediante `subscriptionId` y `progressToken`.

### Capturar y comprobar los rastros

Cada rastro de fallo que aparece a continuación procede de una ejecución real del código del servidor de los laboratorios,
no de un ejemplo escrito a mano. [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) ejecuta
cada escenario en un proceso de Python independiente, registra todos los mensajes e inyecta
un fallo. Desde `05-AdvancedTopics/mcp-realtimestreaming/traces`, ejecuta:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` vuelve a ejecutar ambos laboratorios y compara una captura nueva con las
versiones de prueba. Imprime `Checked 3 fixtures: a fresh capture of each lab matches.`
Ejecuta el script sin `--check` para volver a escribir las versiones de prueba después de un cambio en un laboratorio.
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) solo lee las versiones de prueba guardadas, así que
no necesita conexión de red. Termina con `Ran 19 tests` y `OK`, y cada prueba recibe un nombre
que describe la afirmación que comprueba, como
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

Cada extracto se condensa en una línea por mensaje:

- `->` indica del cliente al servidor, `<-` indica del servidor al cliente y `XX` es un mensaje del servidor
  que el retransmisor de prueba descartó.
- `#` Las líneas muestran lo que vio la aplicación cliente o un paso que realizó el laboratorio.
- Los extractos omiten `jsonrpc`, el `_meta` (de versión del protocolo por solicitud,
  la información y las capacidades del cliente), las sugerencias de caché, los TTL, las marcas de tiempo de tareas,
  `isError: false`, el contenido `type`y el `uri` de un recurso y `mimeType` en los resultados de lectura. También omiten los intercambios
  y `server/discover` . Conservan `tools/list`
  y el ID de suscripción. Las versiones de prueba `progressToken` contienen todos los mensajes, y
  comprueba cada línea de los extractos comparándola con ellas. `test_readme_excerpts_come_from_the_fixtures`
  tienen todos los mensajes, y

### Rastro de fallo: volver a preguntar más tarde

Origen: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
capturado del [laboratorio de Tasks de Python](../mcp-tasks/solution/python/README.md)
mediante HTTP Streamable en memoria. Cada par de `->` y `<-` consta de un POST y su
respuesta HTTP. Alice y Bob son clientes distintos con sus propios tokens bearer,
así que cada uno empieza con el ID de solicitud 1; `server/discover`. `<taskId>`
reemplaza el ID de tarea aleatorio, y la versión de prueba nunca registra el encabezado `Authorization`
.

```text
alice -> {"id":2,"method":"tools/call","params":{"name":"generate_report","arguments":{"topic":"quarterly incidents"}}}
alice <- {"id":2,"result":{"resultType":"task","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
bob   -> {"id":2,"method":"tasks/get","params":{"taskId":"<taskId>"}}
bob   <- {"id":2,"error":{"code":-32602,"message":"Failed to retrieve task: Task not found"}}
bob   #  HTTP 400
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
lab   #  advance the fake clock 1000 ms: the worker reaches its next step and sees the cancel
alice -> {"id":5,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":5,"result":{"resultType":"complete","taskId":"<taskId>","status":"cancelled","statusMessage":"Cancelled at the client's request."}}
```

**Qué demuestra:** un identificador de tarea no es una credencial, y una confirmación de
cancelación no significa que el trabajo haya terminado. Se rechaza a Bob y la tarea de Alice
permanece `working` hasta que un sondeo posterior muestra `cancelled`.

En una respuesta de `tasks/get` , `resultType: "complete"` describe la respuesta en sí,
y `status` describe la tarea. Estas reglas proceden de la
[especificación de Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [Cancelación de tareas](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  «Si la operación se realiza correctamente, el servidor **DEBE** confirmar la solicitud con un resultado
  vacío». El estado observable de la tarea "**PUEDE** seguir siendo `working` (o algún
  otro estado no terminal) después de la confirmación». «La cancelación es
  **cooperativa**: : la solicitud indica la intención y el servidor decide si
  y cuándo la atenderá».
- [Consideraciones de seguridad](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  «Los servidores **DEBEN** realizar comprobaciones de autenticación y autorización en cada solicitud
  relacionada con una tarea para garantizar que el cliente tenga permiso para acceder a ella
  .»
- [Sondeo de tareas](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  «Los clientes **DEBERÍAN** guardar los ID de tarea en un almacenamiento duradero para que el sondeo pueda
  continuar tras un fallo o un reinicio».

Para un «identificador inválido o inexistente `taskId`», los errores de
[protocolo de la especificación](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
indican que «los servidores **DEBEN** devolver este error para `tasks/get`», es decir, `-32602`. La
especificación no define un error para la tarea de otro usuario. Devolver ese mismo
`-32602` error es la
[práctica](../mcp-tasks/README.md#practice-in-this-lab)del laboratorio, para que quien llama no pueda
averiguar si existe la tarea de otra persona. La especificación también permite que un cliente deje de sondear en cuanto llama a
. Si el resultado te importa, sigue `tasks/cancel`sondeando: el trabajo aún puede terminar como
Rastro de fallo: avísame cuando cambie el catálogo `completed`.

### Origen:

subscriptions-catalog-changes.json
[capturado del](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
laboratorio de suscripciones [mediante los flujos en memoria del SDK oficial, que transportan los mismos mensajes que](../../03-GettingStarted/19-subscriptions/README.md)
stdio.
, y `A`, `writer`son tres conexiones de cliente a un servidor y `B` un tablero. Los ID de solicitud son los del propio SDK, y no se oculta nada.
Qué demuestra

```text
A      -> {"id":"listen-1","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
A      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 0, \"tasks\": []}"}],"resultType":"complete"}}
A      #  server-to-client stream closed before any subscriptions/listen result
A      #  app sees SubscriptionLost: subscription 'listen-1' ended without the server's graceful close; re-listen and refetch
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
writer <- {"id":1,"result":{"content":[{"text":"Added task 1: Missed during disconnect"}],"resultType":"complete"}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      -> {"id":2,"method":"tools/call","params":{"name":"drain_subscriptions","arguments":{}}}
B      <- {"id":2,"result":{"content":[{"text":"Asked every open subscription stream to close gracefully"}],"resultType":"complete"}}
B      <- {"id":"listen-2","result":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**el nuevo flujo de escucha recibe un ID nuevo y una nueva:** confirmación, pero no el cambio que no vio. El cliente solo se entera
de él al volver a leer el tablero, que pasó de la
`Missed during disconnect` revisión 0 a la revisión 1.
Estas reglas proceden de la página de

suscripciones
[:](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
Confirmación

- [«El servidor](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  DEBE **enviar** como primer mensaje que incluya el ID de suscripción en `notifications/subscriptions/acknowledged` bajo
  Cierre ordenado `_meta` un transporte que se cierra sin el resultado de finalización «indica una
  `io.modelcontextprotocol/subscriptionId`".
- [desconexión inesperada, que el cliente](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  PUEDE
  tratar como un motivo para **reconectarse». En stdio, «el cliente** DEBE
  volver a enviar **para** restablecer sus suscripciones; el servidor no conserva el estado de suscripción `subscriptions/listen` entre reconexiones».
  Nada en el nuevo flujo vuelve a entregar el cambio perdido, así que volver a leer después
  de la nueva confirmación es la forma en que el cliente se pone al día. El laboratorio se suscribe a las actualizaciones de un

recurso. Los
filtros y
usan el mismo flujo de escucha, la confirmación y la `toolsListChanged`, `promptsListChanged`recuperación, pero este rastro no los pone a prueba.
`resourcesListChanged` Rastro de fallo: dime cómo va esta solicitud
Origen:

### progress-request-status.json

capturado del laboratorio de suscripciones, de las herramientas [y](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
mediante los mismos flujos en memoria. La conexión `import_tasks` ya tiene abierto el flujo de escucha `add_task` . El retransmisor descarta dos respuestas: el resultado después de
las dos notificaciones de progreso y la respuesta a una `C` con clave. El
`listen-1` tiempo de espera de un segundo del SDK informa entonces `import_tasks` Qué demuestra
el progreso llegó a 2 de 2, pero la respuesta nunca llegó, así que `add_task`Rastro de fallo: avísame cuando cambie el catálogo
Origen: `-32001`.

```text
C -> {"id":1,"method":"tools/call","params":{"name":"import_tasks","arguments":{"titles":["Plan","Build"]},"_meta":{"progressToken":1}}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":1,"total":2,"message":"Imported Plan"}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":2,"total":2,"message":"Imported Build"}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":1,"result":{"content":[{"text":"Imported 2 tasks"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":1,"reason":"timed out after 1s"}}
C -> {"id":2,"method":"resources/read","params":{"uri":"board://tasks"}}
C <- {"id":2,"result":{"contents":[{"text":"{\"revision\": 2, \"tasks\": [\"Plan\", \"Build\"]}"}],"resultType":"complete"}}
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**Qué demuestra:** el progreso llegó a 2 de 2, pero la respuesta nunca llegó, así que
el progreso le indicó al cliente que el trabajo estaba en curso, no cómo terminó. El cliente
conoce el resultado de la importación al leer y vuelve a intentar la escritura como una nueva solicitud
(ID 4, no 3) con la misma clave de operación, que el servidor no aplica
dos veces.

Estas reglas provienen de la especificación:

- [Registro de cambios, cambio importante 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  «Las notificaciones vinculadas a solicitudes, como `notifications/progress` y
  `notifications/message` siguen fluyendo por el flujo de respuesta de la
  solicitud a la que corresponden, no por el `subscriptions/listen` flujo».
- [Registro de cambios, cambio importante 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  «Si se interrumpe un flujo de respuesta, se pierde la solicitud en curso; los clientes **DEBEN**
  volver a emitirla como una nueva solicitud con un nuevo ID de solicitud».
- [Progreso](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  «Las notificaciones de progreso **DEBEN** detenerse al completarse».
- [Cancelación](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  en stdio, «El cliente **DEBE** enviar una `notifications/cancelled`
  notificación que haga referencia al ID de solicitud». En Streamable HTTP, «Cerrar el
  flujo de respuesta SSE es la señal de cancelación».

En estos flujos en memoria, como en stdio, la actualización de escucha y el progreso
comparten un canal; `subscriptionId` y `progressToken` mantenerlos separados. En
Streamable HTTP, el progreso viajaría por el flujo SSE de respuesta propio del `tools/call` POST.
de respuesta. `-32001` es el código de tiempo de espera del SDK de Python, no un error de la especificación:
el registro de cambios deja `-32000` a `-32019` a criterio de la implementación. El argumento
`operation_key` es una práctica de ingeniería del laboratorio, no una característica del protocolo
; consulta [los complementos de confiabilidad](../../08-BestPractices/reliability-sidecars/README.md).

## Conecta Kafka o Pulsar detrás de una herramienta

Mantén el servidor MCP estándar como interfaz pública y usa internamente un consumidor
de Kafka. Para Kafka, define la autorización de temas/y particiones,
la propiedad de los grupos de consumidores, la confirmación de desplazamientos y el manejo de duplicados. Para Pulsar,
define el tipo de suscripción, las confirmaciones, las confirmaciones negativas y la
política de reenvío. No uses un tema o una suscripción proporcionados por el modelo para eludir
una lista de permitidos.

Limita las colas internas y aplica contrapresión en lugar de usar memoria sin límites.
Propaga los plazos y la cancelación, y cierra los consumidores durante la
limpieza del ciclo de vida. Separa la confirmación de recepción del procesamiento correcto.
Registra un punto de control seguro solo después de que se cumpla el invariante de tu aplicación.
Ni MCP ni un intermediario garantizan automáticamente que un efecto secundario ocurra exactamente una vez.

Para IoT, usa la hora del evento y admite lecturas tardías. Para decisiones financieras u operativas,
no equipares una latencia baja con la corrección; define políticas para los datos obsoletos y
los eventos fuera de orden. Para análisis, separa las cargas de trabajo de reproducción/y de relleno histórico de
las solicitudes interactivas y protege las cuotas compartidas.

## Límites de las pruebas y evidencias

Sustituye el productor de observaciones sintéticas por un intermediario que controles, manteniendo
la interfaz acotada de la herramienta. Prueba eventos duplicados y fuera de orden, fallos del consumidor,
un cursor vencido, la cancelación y una cola interna llena. Mide
la antigüedad del evento de extremo a extremo, además de la latencia de la solicitud.

El ejemplo local prueba el límite de MCP; no demuestra conectividad en vivo con
Kafka/o Pulsar, reproducción duradera, despliegue en la nube, rendimiento ni una plataforma completa de
procesamiento de eventos. Prueba esas características con intermediarios aprovisionados.

Las trazas de fallos usan transportes en memoria y un reloj falso. No muestran
una interrupción de red real, la interrupción a mitad del flujo de respuesta de Streamable HTTP
durante el progreso ni el laboratorio de# Tasks de C.

## Comprobación y recapitulación

¿El flujo de progreso de una llamada a herramienta es una suscripción duradera a un intermediario?
No. Pertenece a esa solicitud; la reproducción duradera y los puntos de control son asuntos distintos de la
aplicación y del intermediario. El ejemplo local procesa un lote sintético
acotado, no eventos en vivo.

Un servidor confirmó la recepción de tu `tasks/cancel`. ¿Se detuvo el trabajo? No
necesariamente. La cancelación es cooperativa, así que sigue consultando si el resultado
es importante. Y si se interrumpe tu flujo de escucha, vuelve a escuchar y vuelve a leer: el nuevo
flujo no reproducirá lo que te perdiste.

## Qué sigue

**Anterior:** [búsqueda web](../web-search-mcp/README.md) ·
**Siguiente:** [búsqueda web en tiempo real](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->