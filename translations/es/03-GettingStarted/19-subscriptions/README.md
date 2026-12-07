# Suscripciones y eventos de cambio

Esta lección está basada en [la especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aprende a enterarte de los cambios en lugar de sondear para detectarlos. Un cliente abre un
flujo `subscriptions/listen`, indica qué cambios le interesan y vuelve a obtener
los datos solo cuando el servidor informa de un cambio. También aprenderás qué hacer cuando el
flujo termina, porque los eventos que te pierdes nunca se vuelven a reproducir.

Piensa en una suscripción como una notificación de entrega. No estás comprobando
constantemente la puerta de tu casa. Esperas el mensaje y luego vas a recoger el paquete. Si tu
teléfono estaba apagado, compruebas la puerta una vez cuando vuelve a encenderse.

## Objetivos de aprendizaje

- Abrir un flujo `subscriptions/listen` con un filtro de notificaciones.
- Comprobar el filtro confirmado y el ID de suscripción.
- Volver a obtener un recurso cuando llega un evento `ResourceUpdated` y entender por qué
  el SDK primero expulsa la copia almacenada en caché.
- Distinguir un cierre ordenado de un flujo interrumpido.
- Volver a escuchar y obtener los datos de nuevo después de que termine cualquier flujo.
- Distinguir el flujo de escucha de una llamada independiente que informa del progreso,
  usando una traza de comunicación registrada.
- Reintentar una escritura cuya respuesta se perdió sin aplicarla dos veces, usando una
  clave de operación a nivel de aplicación.

## Requisitos previos

Completa [la lección sobre el cliente](../02-client/README.md) y
[las solicitudes sin estado](../17-stateless-core/README.md). El
[laboratorio sobre almacenamiento en caché](../../04-PracticalImplementation/caching/README.md) explica
`ttlMs` y `cache_mode`, que se usan en esta lección.

| Lenguaje | Entorno de ejecución | SDK fijado | Instrucciones |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Solución en Python](solution/python/README.md) |

No se requieren recursos en la nube ni credenciales de modelos. El laboratorio solo usa el transporte
stdio. Aquí no se han implementado versiones para TypeScript ni C#; su
ausencia no demuestra una limitación del SDK.

## Cómo funciona una suscripción

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    C->>S: subscriptions/listen (id: listen-1, resourceSubscriptions: [board://tasks])
    S-->>C: notifications/subscriptions/acknowledged (subscriptionId: listen-1)
    C->>S: tools/call add_task
    S-->>C: notifications/resources/updated (subscriptionId: listen-1)
    S-->>C: tools/call result
    C->>S: resources/read board://tasks
    S-->>C: fresh board
    Note over S: Server shuts down or drains
    S-->>C: subscriptions/listen result (resultType: complete)
```

El cliente elige los eventos que quiere mediante estos campos de filtro. Todos son
opcionales; si omites uno, no recibirás ese evento.

| Campo de filtro | Evento que recibe el cliente |
| --- | --- |
| `toolsListChanged` | `notifications/tools/list_changed` |
| `promptsListChanged` | `notifications/prompts/list_changed` |
| `resourcesListChanged` | `notifications/resources/list_changed` |
| `resourceSubscriptions` | `notifications/resources/updated` para los URI indicados |

La [especificación de suscripciones](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
establece estas reglas:

- El servidor **no debe** enviar un tipo de notificación que el cliente no haya solicitado.
- El servidor **debe** enviar `notifications/subscriptions/acknowledged` primero.
  Su filtro es el subconjunto que el servidor acepta respetar. El cliente **debería**
  compararlo con lo que solicitó.
- Cada mensaje del flujo lleva
  `io.modelcontextprotocol/subscriptionId` en `_meta`. Su valor es el
  ID de JSON-RPC de la solicitud `subscriptions/listen`. En stdio, los clientes
  **deben** usarlo para asociar las notificaciones con su suscripción.
- Un cliente **puede** mantener varias suscripciones a la vez.
- Un servidor que termina una suscripción por su cuenta **debería** responder a la solicitud
  `subscriptions/listen` original con un resultado `complete`. Eso es un cierre ordenado.

- En stdio, después de una reconexión, el cliente **debe** volver a enviar
  `subscriptions/listen`. El servidor no conserva el estado de la suscripción.

## Ejecutar el laboratorio

Sigue el [README de la solución en Python](solution/python/README.md). El cliente
inicia el servidor como un subproceso y luego:

1. Lee el tablero vacío.
2. Escucha las actualizaciones de `board://tasks`.
3. Añade una tarea, espera el evento y vuelve a leer el tablero.
4. Llama a `import_tasks` con una función de devolución de llamada para el progreso mientras el flujo de escucha sigue
   abierto. El progreso llega con la llamada; un evento de cambio llega por el
   flujo de escucha.
5. Llama a `drain_subscriptions`, que hace que el servidor cierre ordenadamente todos los
   flujos abiertos, como podría ocurrir durante un despliegue.
6. Añade otra tarea mientras nadie escucha.
7. Vuelve a escuchar y luego lee el tablero dos veces: una desde la caché y otra
   con `cache_mode="refresh"`.

Salida esperada, con los espacios en blanco reducidos. El `revision` de un tablero es el número
de tareas:

```json
{
  "initial_board": {"revision": 0, "tasks": []},
  "first_listen": {
    "subscription_id": "listen-1",
    "honored": {"resourceSubscriptions": ["board://tasks"]}
  },
  "event": {"type": "ResourceUpdated", "uri": "board://tasks"},
  "board_after_event": {"revision": 1, "tasks": ["Draft the lesson"]},
  "import_progress": [[1.0, 2.0], [2.0, 2.0]],
  "import_event": {"type": "ResourceUpdated", "uri": "board://tasks"},
  "board_after_import": 3,
  "events_after_close": [],
  "first_stream_end": "graceful",
  "second_listen": {"subscription_id": "listen-2"},
  "cached_board_revision": 3,
  "refetched_board": {
    "revision": 4,
    "tasks": ["Draft the lesson", "Edit", "Publish", "Review the lesson"]
  }
}
```

| Salida | Qué muestra |
| --- | --- |
| `honored` | El servidor aceptó el filtro completo. Compáralo con tu solicitud. |
| `board_after_event` | El `ttlMs` del tablero es de 60 segundos, pero la lectura devolvió datos actualizados. El SDK expulsó de la caché el tablero almacenado antes de entregarte el evento. |
| `import_progress` | Pares `[done, total]` de `notifications/progress`. Pertenecen a la llamada `import_tasks`, no a la suscripción. |
| `import_event` | El lote produjo un evento de cambio en el flujo de escucha. |
| `first_stream_end` | El bucle terminó sin errores, así que el servidor cerró el flujo intencionadamente. |
| `cached_board_revision` | La cuarta tarea se añadió mientras nadie escuchaba. No llegó ningún evento, así que la caché aún contiene la revisión 3. |
| `refetched_board` | Volver a obtener los datos después de escuchar de nuevo devuelve el cambio que te perdiste. |

## Distinguir el flujo de escucha del flujo de llamada

Una suscripción y una llamada que informa del progreso son solicitudes independientes, y cada una
tiene sus propios mensajes. No las confundas:

| Qué quieres saber | Solicítalo con | Los mensajes llevan |
| --- | --- | --- |
| «Avísame cuando cambie el tablero» | `subscriptions/listen` | `_meta["io.modelcontextprotocol/subscriptionId"]`, igual al ID de la solicitud de escucha |
| «Dime cómo va esta solicitud» | Cualquier solicitud con `_meta.progressToken` | `params.progressToken`, igual al token que envió esa solicitud |

Registra el tráfico real para verlo. `--record` ejecuta el servidor detrás de
[`wire_recorder.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py), un proxy de stdio que
escribe un objeto JSON por mensaje:

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Este fragmento de una ejecución registrada muestra los dos flujos intercalados en una sola
conexión stdio, condensados en una línea por mensaje:

```text
client  id=listen-1  subscriptions/listen                      resourceSubscriptions=[board://tasks]
server               notifications/subscriptions/acknowledged  subscriptionId=listen-1
client  id=3         tools/call add_task
server               notifications/resources/updated           subscriptionId=listen-1
server  id=3         result
client  id=6         tools/call import_tasks                   progressToken=6
server               notifications/progress (1 of 2)           progressToken=6
server               notifications/progress (2 of 2)           progressToken=6
server               notifications/resources/updated           subscriptionId=listen-1
server  id=6         result
```

El verificador marca un error en la traza si a una solicitud distinta de `server/discover` le falta
la versión de protocolo `2026-07-28`, si la confirmación no tiene un ID de suscripción, si
una actualización no está asociada a la solicitud de escucha, si la llamada que informa del progreso
reutiliza el ID de escucha, si el progreso lleva un ID de suscripción o si la
llamada nunca devuelve un resultado. La última línea de una traza completa suele ser un error
para la solicitud `listen-2` abierta, `-32000 Connection closed`: el cliente cerró
la conexión sin terminar primero esa escucha.

El registrador funciona con cualquier lenguaje. Colócalo delante del comando del servidor
que inicia tu cliente:

```powershell
python wire_recorder.py --out trace.jsonl -- <your server command>
```

## Reintentar una escritura perdida sin duplicarla

Los transportes 2026-07-28 no reanudan una respuesta perdida. Si nunca
llega una respuesta, el cliente solo puede volver a enviar la solicitud, y un reintento es una **nueva
solicitud con un nuevo ID de JSON-RPC**. El protocolo no puede saber si el cliente
ya ejecutó el primer intento. En una lectura no hay problema. En una escritura, puede
aplicar el cambio dos veces.

`add_task` acepta un `operation_key` opcional de entre 8 y 128 caracteres. El
cliente crea una clave para cada cambio que quiere realizar y envía la misma clave en
cada reintento de ese cambio. El servidor registra el resultado de cada clave. Una
repetición devuelve `Already applied: <original message>` y no vuelve a escribir ni a
publicar.

Las pruebas simulan la pérdida de una respuesta: el retransmisor de registro descarta la primera
respuesta `add_task`, por lo que el cliente agota el tiempo de espera después de un segundo con
`MCPError(-32001, "Request 'tools/call' timed out")` y el SDK envía
`notifications/cancelled`. La escritura ya se había realizado. Entonces el cliente vuelve a intentarlo:

| Reintento | Tablero después | Actualizaciones en el medio de comunicación | Respuesta al reintento |
| --- | --- | --- | --- |
| Con `operation_key` | `["Ship"]` | 1 | `Already applied: Added task 1: Ship` |
| Sin clave | `["Ship", "Ship"]` | 2 | `Added task 2: Ship` |

> [!NOTE]
> El SDK de Python combina los eventos idénticos que aún no has leído, así que el
> flujo de escucha produjo un evento en **ambas** ejecuciones, aunque el servidor envió dos
> sin una clave. Trata un evento como una señal para volver a obtener los datos, no como un registro de cambios.
> Cuenta los cambios a partir de los datos o del tráfico, nunca de los eventos producidos.

Estas son prácticas de ingeniería, no reglas del protocolo:

- Reintenta los tiempos de espera agotados y las conexiones interrumpidas usando la misma clave. No
  reintentes silenciosamente los errores de autenticación o autorización. Un resultado de herramienta con
  `isError: true` significa que la llamada se ejecutó; no la reintentes a ciegas.
- La cancelación es una solicitud, no una garantía. Puede que el servidor termine la escritura
  antes de recibir `notifications/cancelled`.
- Este tablero tiene un solo usuario, así que sus claves se aplican a todo el tablero. Un servicio real limita
  las claves al usuario que llama y a la herramienta, las elimina tras un periodo de retención y
  almacena cada clave en la misma transacción que la escritura.

## Gestionar todas las formas en que puede terminar un flujo

Los eventos nunca se vuelven a reproducir, así que todos los finales llevan a la misma recuperación: vuelve a escuchar
y luego vuelve a obtener todo de lo que dependas, sin usar una copia almacenada en caché. La
diferencia está solo en cómo te enteras de que terminó el flujo.

| Cómo termina | Qué hace el SDK de Python | Qué haces tú |
| --- | --- | --- |
| Cierre ordenado: el servidor envía un resultado `complete` | El bucle `async for` termina normalmente | Vuelve a escuchar cuando estés listo y luego vuelve a obtener los datos |
| Flujo interrumpido: la conexión falla sin resultado | El bucle lanza `SubscriptionLost` | Reconéctate si es necesario, vuelve a escuchar y luego vuelve a obtener los datos |
| Tu código sale del bloque `async with` | El SDK cancela la solicitud `subscriptions/listen` | Nada, a menos que sigas necesitando los eventos |
| Más de 1.024 eventos sin leer | El SDK termina el flujo como perdido y lanza `SubscriptionLost` | Lee los eventos pronto; vuelve a escuchar y a obtener los datos |

No llames repetidamente a `listen()` en un cliente desconectado. La
[prueba de conexión interrumpida](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) muestra
la secuencia de recuperación:

1. Observa `SubscriptionLost` cuando se cierra la salida de transporte del servidor sin
   un resultado `subscriptions/listen` final.
2. Sal de los contextos de la suscripción y del cliente antiguos para que se limpien sus tareas.
3. Abre un **transporte y cliente nuevos**. Una caché de respuestas compartida aún puede contener
   un tablero que parece actualizado, pero está obsoleto; reconectarse no lo actualiza.
4. Vuelve a enviar `subscriptions/listen` y comprueba la nueva confirmación y el filtro.
5. Lee el tablero con `cache_mode="refresh"` para conciliar los cambios que te perdiste.
6. Gestiona los eventos posteriores con normalidad. El SDK expulsa la entrada correspondiente antes de
   entregarte cada evento, así que esas lecturas no necesitan `refresh`.

La prueba mantiene el tablero en memoria mientras reemplaza la conexión. Cierra
un transporte de flujo de memoria del SDK para producir EOF, en lugar de inyectar
`SubscriptionLost` o llamar a la herramienta de cierre ordenado del primer flujo.
Luego realiza un cambio mientras está desconectado, demuestra que los eventos perdidos no
se reproducen y recibe una nueva actualización tras la recuperación. Esta es una prueba determinista de
pérdida de transporte, no una prueba de fallo de TCP ni de reinicio de subproceso.

Un bucle de recuperación de producción debería informar de la desconexión, aplicar un retroceso limitado
con fluctuación aleatoria y respetar la cancelación. No reintentes silenciosamente los errores de autenticación
o autorización. Vuelve a validar el contexto de autorización antes de reutilizar
una caché compartida; la [partición de caché](../../04-PracticalImplementation/caching/README.md#share-a-cache-store-safely)
sigue siendo aplicable después de una reconexión.

> [!TIP]
> Vuelve a obtener los datos *después* de que se confirme el nuevo flujo, no antes. De lo contrario, podrías perder
> un cambio realizado entre la nueva lectura y la confirmación.

## Entender el servidor

[`server.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/server.py) usa el `Server` de bajo nivel para poder
mantener una referencia a su controlador de escucha:

- `InMemorySubscriptionBus` lleva eventos dentro de un mismo proceso. `add_task`
  publica `ResourceUpdated(uri="board://tasks")` en él después de cambiar el
  tablero.
- `ListenHandler(bus)` sirve `subscriptions/listen`. Envía la
  confirmación, filtra los eventos por flujo y etiqueta cada trama con el
  ID de suscripción. `drain_subscriptions` llama a su método `close()`, que
  inicia un cierre ordenado de todos los flujos y no espera a que terminen.
- El resultado del tablero tiene `ttlMs: 60000`. Los eventos de actualización entregados desalojan la
  copia del cliente antes de que venza, pero los eventos perdidos no pueden hacerlo. Actualiza después de volver a escuchar.

`MCPServer` crea un bus y un controlador por ti. Publica desde una herramienta con
`await ctx.notify_resource_updated(uri)` o
`await ctx.notify_tools_changed()`. Pasa `subscriptions=False` para desactivar
`subscriptions/listen`.

El tablero y el bus están en memoria: al reiniciar el subproceso de ejemplo se pierden sus
tareas. Usa almacenamiento persistente de la aplicación si necesitas recuperar el estado después de un
reinicio del servidor; reconectarse por sí solo no hace que los datos sean persistentes.

Un bus en memoria solo llega a los clientes conectados al mismo proceso. Si
ejecutas varias réplicas detrás de un balanceador de carga, pasa `MCPServer` o
`ListenHandler` un `SubscriptionBus` respaldado por un servicio compartido de publicación-suscripción
para que cada réplica vea todos los eventos.

## Verificar el comportamiento

Desde [`solution/python`](solution/python/README.md), ejecuta las 14 pruebas de
`test_subscriptions.py`. Usan clientes reales del SDK y verifican que:

- El acuse de recibo incluye un ID de suscripción y el filtro solicitado.
- Un evento de actualización desaloja el tablero en caché, por lo que la siguiente lectura llega al servidor.
- Sin una suscripción, el tablero en caché permanece desactualizado hasta que vence su TTL
  o lo actualizas.
- Un evento llega solo a los flujos cuyo filtro coincide con él.
- Un cierre ordenado termina el bucle sin error; una segunda escucha obtiene un nuevo
  ID y la nueva consulta devuelve el cambio perdido.
- Un EOF de transporte genera `SubscriptionLost`. Un nuevo cliente y transporte
  vuelven a escuchar con un ID nuevo, actualizan el tablero que sigue en caché, no reciben una reproducción
  de los eventos perdidos y reciben normalmente las actualizaciones posteriores.
- El progreso de `import_tasks` incluye el token de progreso de la llamada y ningún
  ID de suscripción, mientras que su evento de cambio llega por el flujo de escucha.
- Un reintento después de perder una respuesta usa un ID JSON-RPC nuevo. Con una clave de operación, el
  tablero contiene una tarea y el cable transporta una actualización. Sin una clave, el
  tablero contiene dos tareas y el cable transporta dos actualizaciones.
- El verificador de trazas rechaza una actualización sin correlación, un progreso que incluye un
  ID de suscripción y una solicitud que declara `2025-11-25`.
- `add_task` rechaza un título en blanco y una clave de operación de menos de ocho
  caracteres; `import_tasks` rechaza un lote vacío.
- El cliente documentado imprime el resultado mostrado anteriormente, y su traza
  stdio registrada pasa la verificación.

## Qué reemplaza esto

`subscriptions/listen` reemplaza `resources/subscribe`,
`resources/unsubscribe` y el flujo independiente de eventos HTTP GET. En HTTP,
cada solicitud de escucha obtiene su propio flujo de respuesta, y el cliente cancela cerrándolo.
En una conexión que negoció una versión anterior del protocolo, el
SDK de Python genera `ListenNotSupportedError` y te indica que uses la API anterior
`subscribe_resource()`. Consulta el
[registro de cambios del 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
y [qué cambió el 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

## Procedencia del código fuente

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/subscriptions.py`,
  `src/mcp/client/subscriptions.py`, `src/mcp/client/client.py` y
  `src/mcp/server/mcpserver/context.py`.
- El accesorio de pérdida de transporte usa
  `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/memory.py`.
- [Especificación de suscripciones](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions).

Vuelve a la [ruta de aprendizaje del módulo](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->