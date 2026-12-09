# Procesar datos en tiempo real mediante MCP

> Esta lección tiene como objetivo [la especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Los ejemplos ejecutables usan Python **3.13.17** y `mcp` **2.3.0** de
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avanzado · Tiempo estimado: 60–120 minutos**, sin contar la configuración, las descargas
ni el aprovisionamiento en la nube. Completa [el módulo 09](../../09-CaseStudy/README.md)
y prepara el [entorno de pruebas local](../README.md#run-and-validate).
Un intermediario es un servicio que recibe y distribuye eventos entre aplicaciones.
Una suscripción de Pulsar define cómo los consumidores comparten y confirman mensajes.
Los eventos enviados por el servidor (SSE) son una forma de que un servidor envíe eventos por HTTP.

## Objetivos de aprendizaje

- Distinguir la transmisión de datos del intermediario de la transmisión de respuestas de MCP.
- Procesar un lote limitado de eventos con progreso asociado a la solicitud.
- Aplicar políticas de contrapresión, cancelación, orden y repetición.
- Elegir entre un identificador de tarea, una suscripción y el progreso de una solicitud, y
  recuperarse del fallo de cada uno.
- Diseñar una integración con Kafka/o Pulsar detrás de un endpoint MCP interoperable.

## Ejecutar el ejemplo

Empieza con `stream_observations` en
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Procesa entre 1 y 10
observaciones sintéticas, informa del progreso después de cada una y devuelve un
resultado estructurado final. Los valores sintéticos son datos de prueba explícitos, no una
alternativa de producción cuando falla un intermediario.

Desde `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

La prueba hace llamadas mediante el SDK oficial, verifica el orden de las observaciones y las
tres actualizaciones de progreso, y comprueba el resultado `resultType: "complete"`.
En la salida del cliente, busca un resultado que contenga tres observaciones con valores de
secuencia `0`, `1`y `2`. Si falla la importación de Python, activa el
entorno del [módulo de configuración](../README.md#run-and-validate).
El [adaptador de cola](../../../../05-AdvancedTopics/samples/queue_transport.py) demuestra colas acotadas de
un mensaje y una limpieza determinista del transporte.

## Tres flujos distintos

| Flujo | Propósito | Duración |
| --- | --- | --- |
| Tema del intermediario | Eventos duraderos y puntos de control | Independiente de MCP |
| Respuesta de herramienta/progreso | Informar del trabajo de una operación | Esa solicitud |
| `subscriptions/listen` | Notificaciones de cambios habilitadas explícitamente | Un flujo POST |

No envíes telemetría arbitraria como notificaciones de cambio de recursos de MCP ni mantengas
una solicitud de herramienta abierta para siempre como suscripción genérica a un intermediario. Expón
consultas acotadas, instantáneas o identificadores de cursor emitidos por el servidor que sean adecuados para la
aplicación. Los identificadores deben caducar, poder revocarse y estar autorizados en cada uso.

MCP no tiene inicialización ni sesión de protocolo que abarquen toda la conexión. Si se interrumpe un
flujo de respuesta, se pierde la solicitud en curso; Streamable HTTP actual no
reanuda mediante los ID de eventos SSE ni `Last-Event-ID`. Un cursor de aplicación puede
permitir una repetición deliberada, pero no permite reanudar el transporte.

## Preguntar más tarde, avisarme cuando cambie o decirme cómo va

Cuando un cliente no puede simplemente esperar una respuesta, está planteando una de tres
preguntas. MCP 2026-07-28 responde a cada una con un mecanismo distinto, y cada
mecanismo falla de manera diferente. Elige según la pregunta que haces, no según la palabra
«transmisión»:

| Patrón | Mecanismo de MCP | Flujo utilizado | Quién lo inicia | Qué ocurre si falla | Qué hace el cliente a continuación | Práctica |
| --- | --- | --- | --- | --- | --- | --- |
| **Preguntar más tarde** | La extensión Tasks, `io.modelcontextprotocol/tasks`. Es una extensión Beta que debes habilitar explícitamente; no forma parte del protocolo básico. Una llamada devuelve un identificador de tarea; después usas `tasks/get`, `tasks/update`, y `tasks/cancel`. | No se mantiene ninguno abierto. Cada sondeo es una solicitud breve con su propia respuesta. | El cliente declara la extensión. El servidor decide, para cada solicitud, si devuelve un identificador. | El `tasks/get` de otra persona que llama obtiene `-32602`. Un `tasks/cancel` se confirma mientras la tarea aún está `working`. | Guarda el ID de la tarea en un almacenamiento duradero y sondea en `pollIntervalMs` hasta que la tarea alcance un estado terminal. | [Práctica de Tasks](../mcp-tasks/README.md#run-the-lab) |
| **Avisarme cuando cambie el catálogo** | Básico `subscriptions/listen`, con filtros como `toolsListChanged` o `resourceSubscriptions`, una confirmación y notificaciones etiquetadas con el ID de suscripción. | El propio flujo de respuesta de larga duración de la solicitud de escucha. | El cliente, al indicar los tipos de notificación que quiere recibir. | El flujo termina sin un `subscriptions/listen` resultado. No se repiten los cambios que ocurren mientras está desconectado. | Vuelve a escuchar con un ID de solicitud nuevo, espera la nueva confirmación y luego vuelve a leer aquello de lo que dependes. | [Práctica de suscripciones](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Decirme cómo va esta solicitud** | Básico `notifications/progress`, vinculado mediante el `progressToken` que la solicitud envió en `_meta`. | El flujo de respuesta de esa única solicitud. | El cliente, al enviar un `progressToken`. El servidor decide si informa del progreso. | La respuesta se pierde después de que el progreso llega a 2 de 2. Nada reanuda el flujo ni vuelve a entregar la respuesta. | Vuelve a leer para conocer el resultado o envía una solicitud nueva con un ID de solicitud nuevo. Al escribir, envía una clave de operación. | [Práctica de suscripciones, flujo de llamada](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Puedes usarlos juntos. La práctica de suscripciones mantiene abierto un flujo de escucha
mientras llama a una herramienta que informa del progreso, y el cliente distingue los dos
mediante `subscriptionId` y `progressToken`.

### Capturar y comprobar los seguimientos

Cada seguimiento de fallo que aparece a continuación procede de una ejecución real del código del servidor de las prácticas,
no de un ejemplo escrito a mano. [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) ejecuta
cada escenario en un proceso de Python separado, registra cada mensaje e introduce
un fallo. Desde `05-AdvancedTopics/mcp-realtimestreaming/traces`, ejecuta:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` vuelve a ejecutar ambas prácticas y compara una captura nueva con los
datos de prueba guardados. Imprime `Checked 3 fixtures: a fresh capture of each lab matches.`
Ejecuta el script sin `--check` para reescribir los datos de prueba después de cambiar una práctica.
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) solo lee los datos de prueba guardados, así que
no necesita conexión de red. Termina con `Ran 19 tests` y `OK`, y cada prueba lleva
el nombre de la afirmación que comprueba, como
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

Cada extracto se condensa en una línea por mensaje:

- `->` es de cliente a servidor, `<-` es de servidor a cliente y `XX` es un mensaje del servidor
  que el retransmisor de prueba descartó.
- `#` Las líneas muestran lo que vio la aplicación cliente o un paso que ejecutó la práctica.
- Los extractos omiten `jsonrpc`, la versión del protocolo `_meta` (de cada solicitud,
  la información y las capacidades del cliente), las sugerencias de caché, los TTL, las marcas de tiempo de las tareas,
  `isError: false`, el contenido `type`y el `uri` y `mimeType` de un recurso en
  los resultados de lectura. También omiten los intercambios de `server/discover` y `tools/list`
  . Conservan `progressToken` y el ID de suscripción. Los datos de prueba
  contienen todos los mensajes, y `test_readme_excerpts_come_from_the_fixtures`
  comprueba cada línea del extracto con ellos.

### Seguimiento de fallo: preguntar más tarde

Fuente: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
capturado de la [práctica de Tasks en Python](../mcp-tasks/solution/python/README.md)
mediante Streamable HTTP en memoria. Cada par de `->` y `<-` corresponde a un POST y su
respuesta HTTP. Alice y Bob son clientes separados, cada uno con su propio token bearer,
así que cada uno empieza con el ID de solicitud 1 y `server/discover`. `<taskId>`
reemplaza el ID de tarea aleatorio; los datos de prueba nunca registran el encabezado `Authorization`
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

**Qué muestra:** un identificador de tarea no es una credencial, y una confirmación de cancelación
no significa que el trabajo haya terminado. Se deniega la solicitud de Bob, y la tarea de Alice
permanece `working` hasta que un sondeo posterior muestra `cancelled`.

En una respuesta de `tasks/get` , `resultType: "complete"` describe la respuesta en sí,
y `status` describe la tarea. Estas reglas proceden de la
[especificación Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [Cancelación de tareas](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  «Si la solicitud tiene éxito, el servidor **DEBE** confirmarla con un resultado
  vacío». El estado observable de la tarea "**PUEDE** seguir siendo `working` (o algún otro
  estado no terminal) después de la confirmación». «La cancelación es
  **cooperativa**: La solicitud indica la intención y el servidor decide si
  y cuándo atenderla».»
- [Consideraciones de seguridad](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  «Los servidores **DEBEN** realizar comprobaciones de autenticación y autorización en cada solicitud relacionada con una
  tarea para garantizar que el cliente tenga permiso para acceder a una
  tarea».
- [Sondeo de tareas](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  «Los clientes **DEBERÍAN** guardar los ID de tarea en un almacenamiento duradero para que el sondeo pueda
  continuar tras un fallo o reinicio».

Para un «ID no válido o inexistente `taskId`», los
[errores de protocolo](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
de la especificación indican: «Los servidores **DEBEN** devolver este error para `tasks/get`», es decir, `-32602`. La
especificación no define un error para la tarea de otra persona. Devolver ese mismo
`-32602` es la práctica de
[esta práctica](../mcp-tasks/README.md#practice-in-this-lab), para que quien llama no pueda
averiguar si existe la tarea de otra persona. La especificación también permite que un cliente deje de
sondear una vez que invoca `tasks/cancel`. Si el resultado te importa, sigue
sondeando: el trabajo aún puede terminar como `completed`.

### Seguimiento de fallo: avisarme cuando cambie el catálogo

Fuente:
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
capturado de la [práctica de suscripciones](../../03-GettingStarted/19-subscriptions/README.md)
mediante los flujos en memoria del SDK oficial, que transportan los mismos mensajes que
stdio. `A`, `writer`, y `B` son tres conexiones de cliente a un solo servidor y
un tablero. Los ID de solicitud son los propios del SDK y no se enmascara nada.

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

**Qué muestra:** el nuevo flujo de escucha obtiene un ID nuevo y una
confirmación nueva, pero no el cambio que se perdió. El cliente solo se entera del
`Missed during disconnect` cambio al volver a leer el tablero, que pasó de
la revisión 0 a la revisión 1.

Estas reglas proceden de la página de
[suscripciones](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
:

- [Confirmación](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  «El servidor **DEBE** enviar `notifications/subscriptions/acknowledged` como primer mensaje que incluya el ID de suscripción en
  bajo `_meta` .»
  `io.modelcontextprotocol/subscriptionId`".
- [Cierre ordenado](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  Un transporte que se cierra sin el resultado de finalización «indica una
  desconexión inesperada, que el cliente **PUEDE** tratar como motivo para
  volver a conectarse». En stdio, «el cliente **DEBE** volver a enviar `subscriptions/listen` para
  restablecer sus suscripciones: el servidor no mantiene el estado de las suscripciones
  entre reconexiones».

Nada en el nuevo flujo vuelve a entregar el cambio perdido, así que volver a leer después
de la nueva confirmación es la forma en que el cliente se pone al día. La práctica se suscribe a las actualizaciones de un
recurso. Los `toolsListChanged`, `promptsListChanged`, y
`resourcesListChanged` filtros usan el mismo flujo de escucha, confirmación y
recuperación, pero este seguimiento no los pone a prueba.

### Seguimiento de fallo: decirme cómo va esta solicitud

Fuente: [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
capturado de las herramientas `import_tasks` y `add_task` de la práctica de suscripciones mediante
los mismos flujos en memoria. La conexión `C` ya tiene abierto el flujo de escucha
`listen-1` . El retransmisor descarta dos respuestas: el `import_tasks` resultado después de
ambas notificaciones de progreso y la respuesta a una solicitud con clave `add_task`. El tiempo de espera de un segundo del SDK
informa entonces `-32001`.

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

**Qué muestra:** el progreso llegó a 2 de 2, pero la respuesta nunca llegó, así que
el progreso informaba al cliente de que se estaba trabajando, no de cómo había terminado. El cliente
conoce el resultado de la importación mediante una lectura y reintenta la escritura como una nueva solicitud
(ID 4, no 3) con la misma clave de operación, que el servidor no aplica
dos veces.

Estas reglas provienen de la especificación:

- [Registro de cambios, cambio importante 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  «Las notificaciones asociadas a una solicitud, como `notifications/progress` y
  `notifications/message` siguen fluyendo por el flujo de respuesta de la
  solicitud a la que se refieren, no por el flujo de `subscriptions/listen` ».
- [Registro de cambios, cambio importante 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  «Un flujo de respuesta interrumpido pierde la solicitud en curso; los clientes **DEBEN**
  volver a emitirla como una nueva solicitud con un nuevo ID de solicitud».
- [Progreso](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  «Las notificaciones de progreso **DEBEN** cesar tras la finalización».
- [Cancelación](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  en stdio, «El cliente **DEBE** enviar una notificación `notifications/cancelled`
  que haga referencia al ID de la solicitud». En Streamable HTTP, «Cerrar el
  flujo de respuesta SSE es la señal de cancelación».

En estos flujos en memoria, al igual que en stdio, la actualización de escucha y el progreso
comparten un canal; `subscriptionId` y `progressToken` permiten distinguirlos. En
Streamable HTTP, el progreso viajaría por el flujo SSE de respuesta propio del POST de `tools/call` .
El flujo de respuesta. `-32001` es el código de tiempo de espera del SDK de Python, no un error de la especificación:
el registro de cambios deja `-32000` a `-32019` definidos por la implementación. El argumento
`operation_key` es una práctica de ingeniería del laboratorio, no una característica del protocolo;
consulta [sidecars de fiabilidad](../../08-BestPractices/reliability-sidecars/README.md).

## Conectar Kafka o Pulsar detrás de una herramienta

Mantén el servidor MCP estándar como interfaz pública y usa un consumidor de
broker internamente. Para Kafka, define la autorización por tema/partición,
la titularidad de los grupos de consumidores, la confirmación de offsets y el manejo de duplicados. Para Pulsar,
define el tipo de suscripción, las confirmaciones, las confirmaciones negativas y
la política de reentrega. No uses un tema o una suscripción proporcionados por el modelo para eludir
una lista de permitidos.

Limita las colas internas y usa contrapresión en lugar de memoria ilimitada.
Propaga los plazos y la cancelación, y cierra los consumidores durante la limpieza
del ciclo de vida. Separa la confirmación de recepción del procesamiento correcto.
Registra un punto de control seguro solo después de que se cumpla el invariante de la aplicación.
Ni MCP ni un broker garantizan automáticamente que un efecto secundario ocurra exactamente una vez.

Para IoT, usa la hora del evento y tolera las lecturas tardías. Para decisiones financieras u operativas,
no equipares la baja latencia con la corrección; define políticas para datos obsoletos y
fuera de orden. Para analítica, separa las cargas de reproducción/relleno histórico de
las solicitudes interactivas y protege las cuotas compartidas.

## Ejercicio y límites de la evidencia

Sustituye el productor de observaciones sintéticas por un broker que controles, manteniendo
la interfaz limitada de la herramienta. Prueba eventos duplicados y fuera de orden, fallos del consumidor,
un cursor caducado, la cancelación y una cola interna llena. Mide
tanto la antigüedad de los eventos de extremo a extremo como la latencia de las solicitudes.

El ejemplo local ejercita el límite de MCP; no demuestra conectividad real con
Kafka/Pulsar, reproducción duradera, despliegue en la nube, rendimiento ni una
plataforma completa de procesamiento de eventos. Prueba esos aspectos con brokers aprovisionados.

Las trazas de fallos usan transportes en memoria y un reloj simulado. No muestran
una caída real de la red, la interrupción de un flujo de respuesta de Streamable HTTP a mitad
del progreso ni el laboratorio de Tasks de C# .

## Comprobación y resumen

¿Es el flujo de progreso de una llamada a una herramienta una suscripción duradera a un broker?
No. Pertenece a esa solicitud; la reproducción duradera y los puntos de control son cuestiones independientes
de la aplicación y del broker. El ejemplo local procesa un lote limitado
de datos sintéticos, no eventos en directo.

Un servidor confirmó tu `tasks/cancel`. ¿Se ha detenido el trabajo? No
necesariamente. La cancelación es cooperativa, así que sigue consultando si el resultado
importa. Y si tu flujo de escucha se interrumpe, vuelve a escuchar y a leer: el nuevo
flujo no reproducirá lo que te perdiste.

## Qué sigue

**Anterior:** [búsqueda web](../web-search-mcp/README.md) ·
**Siguiente:** [búsqueda web en tiempo real](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->