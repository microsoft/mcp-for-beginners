# Extensión Tasks: devolver una tarea, no una promesa

Esta lección se basa en la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Algunas llamadas a herramientas tardan más de lo que un cliente debería esperar. Con la
extensión Tasks, un servidor puede responder a una `tools/call` con un identificador de tarea en lugar de
un resultado. El cliente guarda ese identificador, se desconecta y vuelve a consultar más tarde.
Incluso puede volver a consultar después de reiniciarse.

Piensa en una tarea como un resguardo de guardarropa. Entregas tu abrigo y recibes un
resguardo en lugar de esperar en el mostrador. Puedes irte, volver solo con
el resguardo y preguntar si tu abrigo está listo. Sin embargo, el resguardo no demuestra que
el abrigo sea tuyo, así que el encargado sigue comprobando tu identidad.

> [!IMPORTANT]
> Tasks es una función oficial de MCP: una **extensión**, que no forma parte del protocolo básico. La
> [visión general de las extensiones](https://modelcontextprotocol.io/extensions/overview)
> la clasifica como **Beta**, en camino a formar parte del núcleo (consultado el 2026-12-04; la página
> no indica una fecha para esa etapa). Los clientes y servidores solo la usan después de
> negociarla. El SDK de Python 2.3.0 no incorpora una implementación de Tasks.
> Sus únicos tipos de tarea son los experimentales anteriores, del 2025-11-25. Este laboratorio
> implementa directamente el contrato de comunicación de la extensión mediante los puntos de extensión
> del SDK: `Extension` y `MethodBinding` en el servidor, y `ClientExtension`
> y `ResultClaim` en el cliente.

## Objetivos de aprendizaje

- Activar `io.modelcontextprotocol/tasks` para cada solicitud y demostrar que un
  servidor nunca usa Tasks con un cliente que no lo haya activado.
- Gestionar ambas formas de resultado de una misma herramienta: un `CallToolResult` inmediato y
  un `CreateTaskResult` con `resultType: "task"`.
- Guardar un identificador de tarea, reiniciar el cliente y el servidor y consultar el mismo
  identificador hasta que termine con `tasks/get`.
- Respetar el `pollIntervalMs`sugerido por el servidor y recurrir a esperas crecientes
  con variación aleatoria cuando el servidor no sugiera ninguno.
- Responder a una solicitud de entrada de una tarea en curso con `tasks/update`.
- Leer los resultados y errores finales, y tratar `tasks/cancel` como una solicitud
  en lugar de una garantía.
- Denegar el acceso a un identificador de tarea a otro solicitante.
- Aplicar las reglas generales de negociación de extensiones de SEP-2133 a cualquier
  extensión, no solo a Tasks.

## Requisitos previos

Completa [solicitudes sin estado](../../03-GettingStarted/17-stateless-core/README.md),
[solicitudes con múltiples intercambios](../../03-GettingStarted/18-multi-round-trip/README.md),
y [funciones avanzadas del protocolo](../mcp-protocol-features/README.md). La
lección sobre múltiples intercambios explica `inputRequests` y `inputResponses`, que
Tasks reutiliza.

| Lenguaje | Entorno de ejecución | Versión fijada del SDK | Instrucciones |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Solución en Python](solution/python/README.md) |

No se necesitan recursos en la nube ni credenciales de modelos. La demostración usa el
transporte stdio. Las pruebas también ejecutan el servidor mediante Streamable HTTP, en
memoria, con dos solicitantes de demostración. Calcula entre 60 y 75 minutos.

## Cuándo usar una tarea

Varias funciones de MCP abordan el caso de algo que tarda. Responden a distintas
preguntas.

| Mecanismo | La pregunta que responde | Cuánto dura |
| --- | --- | --- |
| Notificaciones de progreso | «¿Cómo va esta solicitud?» | Solo mientras el flujo de respuesta de la solicitud esté abierto. Consulta [funciones avanzadas del protocolo](../mcp-protocol-features/README.md#progress-and-cancellation). |
| Suscripciones | «Avísame cuando cambie el catálogo». | Solo mientras un flujo `subscriptions/listen` esté abierto. Consulta [suscripciones](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | «Volveré a preguntar más tarde». | El servidor conserva el estado de la tarea, por lo que sobrevive a una desconexión hasta que termina su TTL. |
| Clave de idempotencia o clave de operación | «¿Ya hiciste esto?» | Mientras tu aplicación la almacene. Es una decisión de diseño de la aplicación, no una función de MCP. |

Una clave de idempotencia impide que una llamada reintentada repita un efecto secundario. Un
ID de trabajo que una herramienta devuelve como texto es solo contenido de un resultado normal. En ambos
casos, un cliente MCP genérico no puede consultar el resultado y el servidor nunca
devuelve `resultType: "task"`. Con Tasks, el propio protocolo define el
identificador, el método de consulta, el intercambio de entrada y los estados finales, de modo que
cualquier cliente compatible con la extensión puede seguir la tarea.

## Negociar una extensión

Las extensiones siguen las mismas reglas independientemente de cuál se use. La
[página de control de versiones](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
indica:

- Los identificadores de extensión **DEBEN** seguir las reglas de nomenclatura de claves de `_meta` , con un
  prefijo obligatorio. Un identificador como `tasks` por sí solo no es válido.
- Si una parte admite una extensión y la otra no, la parte que la admite
  DEBE **DEBE** volver al comportamiento del protocolo básico o rechazar la
  solicitud con un error adecuado.
- Las extensiones **DEBERÍAN** documentar su comportamiento alternativo previsto.

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) añade que
el prefijo del proveedor **DEBERÍA** ser un nombre de dominio invertido, como
`io.modelcontextprotocol` o `com.example`. Las extensiones oficiales usan el prefijo
`io.modelcontextprotocol` .

En 2026-07-28 no hay un intercambio inicial de negociación, por lo que esta ocurre en cada solicitud.
Un cliente declara la extensión en el campo de la solicitud `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

El servidor anuncia el mismo identificador bajo `capabilities.extensions` en
su resultado `server/discover` . El valor `{}` significa «admitida, sin configuración».

Este laboratorio documenta su comportamiento alternativo así:

| El cliente no declara Tasks y llama a... | El servidor... | Por qué |
| --- | --- | --- |
| `generate_report` | Ejecuta el informe de forma síncrona y devuelve un resultado completo normal. | Volver al comportamiento básico funciona, por lo que el servidor ofrece una alternativa funcional. |
| `generate_report` con `require_approval: true` | Devuelve el error `-32021` con `data.requiredCapabilities.extensions`. | La aprobación durante la ejecución requiere una tarea, por lo que el servidor debe rechazar la solicitud. |
| `tasks/get`, `tasks/update`, o `tasks/cancel` | Devuelve el error `-32021`. | La especificación de Tasks exige esto para los clientes que no declararon la extensión. |

El SDK también aplica la regla del prefijo. Definir una subclase de `Extension` con
un identificador sin prefijo provoca un `TypeError` en cuanto Python lee la
clase.

## Cómo funciona una tarea

```mermaid
sequenceDiagram
    autonumber
    participant C1 as Client, first run
    participant S as Server
    participant DB as SQLite task store
    participant C2 as Client, after restart

    C1->>S: tools/call generate_report, _meta declares io.modelcontextprotocol/tasks
    S->>DB: Insert the task and its owner, then commit
    S-->>C1: resultType task, taskId, status working, pollIntervalMs 250
    C1->>C1: Save handle.json and exit
    C2->>S: tasks/get with taskId, Mcp-Name header set to taskId
    S->>DB: Load the task for this caller only
    S-->>C2: status input_required, inputRequests approval-1
    C2->>S: tasks/update with inputResponses approval-1
    S-->>C2: Empty acknowledgment
    C2->>S: tasks/get with taskId
    S-->>C2: status completed, result holds the CallToolResult
```

Una tarea siempre se encuentra en uno de cinco estados.

| Estado | Final | Qué incluye `tasks/get` en este estado |
| --- | --- | --- |
| `working` | No | `pollIntervalMs` cuando el servidor sugiere uno |
| `input_required` | No | `inputRequests`, con todas las solicitudes pendientes |
| `completed` | Sí | `result`, el resultado de la solicitud original, incluso cuando contiene `isError: true` |
| `failed` | Sí | `error`, el error JSON-RPC que terminó la tarea |
| `cancelled` | Sí | Nada más |

## Ejecutar el laboratorio

Configura la [solución en Python](solution/python/README.md)y luego ejecuta esto desde
`solution/python`:

```powershell
python -W error client.py
```

El cliente inicia tres procesos de servidor independientes mediante stdio. Los tres usan
el mismo archivo SQLite. Verás una salida como esta:

```text
1. Call without opting in to Tasks
2. Call with Tasks, save the handle, and disconnect
3. New client and new server process resume from the saved handle
  input requested (approval-1): Publish the report on 'quarterly incidents'? -> approve
{
  "protocolVersion": "2026-07-28",
  "withoutExtension": {
    "resultType": "complete",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  },
  "approvalWithoutExtension": {
    "code": -32021,
    "message": "Client did not declare required extension 'io.modelcontextprotocol/tasks'"
  },
  "handle": {
    "resultType": "task",
    "status": "working"
  },
  "resumed": {
    "status": "completed",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  }
}
```

| Salida | Qué muestra |
| --- | --- |
| `protocolVersion` | El cliente y el servidor usaron 2026-07-28. |
| `withoutExtension` | Sin activar la extensión, la misma herramienta devolvió un resultado normal. No se creó ninguna tarea. |
| `approvalWithoutExtension` | Una llamada que no puede terminar sin una tarea se rechazó con `-32021`. |
| `handle` | Tras activar la extensión, el servidor devolvió un identificador de tarea. El cliente lo guardó y se desconectó. |
| `input requested` | Un nuevo cliente, comunicado con un nuevo proceso de servidor, consultó el identificador guardado y descubrió que la tarea necesitaba aprobación. |
| `resumed` | Tras la aprobación, la tarea terminó con el mismo texto del informe. |

### Leer la traza de comunicación

Una ejecución mediante Streamable HTTP se guarda en
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
Muestra ocho intercambios: `server/discover`, la `tools/call` que devuelve una tarea
, cuatro consultas `tasks/get` , una `tasks/update`y el `tasks/get`.
final. Cada solicitud incluye `io.modelcontextprotocol/protocolVersion: 2026-07-28`
en `_meta`. Los ID de tarea se sustituyen por `<taskId>`. Esta es la consulta que encuentra
la tarea esperando entrada:

```json
{
  "request": {
    "headers": {
      "mcp-protocol-version": "2026-07-28",
      "mcp-method": "tasks/get",
      "mcp-name": "<taskId>"
    },
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "method": "tasks/get",
      "params": {
        "taskId": "<taskId>",
        "_meta": {
          "io.modelcontextprotocol/protocolVersion": "2026-07-28",
          "io.modelcontextprotocol/clientInfo": { "name": "mcp", "version": "0.1.0" },
          "io.modelcontextprotocol/clientCapabilities": {
            "extensions": { "io.modelcontextprotocol/tasks": {} }
          }
        }
      }
    }
  },
  "response": {
    "status": 200,
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "result": {
        "resultType": "complete",
        "taskId": "<taskId>",
        "status": "input_required",
        "statusMessage": "Waiting for approval to publish.",
        "pollIntervalMs": 1000,
        "inputRequests": {
          "approval-1": {
            "method": "elicitation/create",
            "params": { "mode": "form", "message": "Publish the report on 'quarterly incidents'?" }
          }
        }
      }
    }
  }
}
```

Este fragmento omite algunos campos, como `createdAt`, `ttlMs`, el
de la solicitud de entrada `requestedSchema`y el `_meta`del servidor. Observa que el
`tasks/get` del resultado usa `resultType: "complete"`. Solo el `CreateTaskResult`
de `tools/call` usa `"task"`.

Para comprobar la traza guardada, ejecuta `python -W error wire_trace.py --check`
desde `solution/python`.

## Conocer las reglas

Estas reglas proceden de la
[especificación de Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
salvo que la tabla indique lo contrario. Las palabras clave coinciden exactamente con la especificación.

| Regla | Palabra clave | Dónde se ve en el laboratorio | Fuente |
| --- | --- | --- | --- |
| Un servidor devuelve `CreateTaskResult` a un cliente que no incluyó la extensión en esa solicitud | **MUST NOT** | `intercept_tool_call` comprueba primero las extensiones declaradas en la solicitud. | [Negociación de capacidades][spec-negotiation] |
| Un servidor devuelve `CreateTaskResult` a su discreción, para cada solicitud | **MAY** | `word_count` siempre responde inmediatamente. `generate_report` devuelve una tarea. | [Negociación de capacidades][spec-negotiation] |
| Un cliente que declara la extensión está preparado para gestionar tanto `CallToolResult` como `CreateTaskResult` | **MUST** | `TasksClientExtension` declara `resultType: "task"`. | [Negociación de capacidades][spec-negotiation] |
| Un servidor que no puede atender a un cliente que no declara la extensión sin una tarea devuelve `-32021` y menciona la extensión | **MUST** | `require_approval` sin activación | [Negociación de capacidades][spec-negotiation] |
| `resultType` es `"task"` en `CreateTaskResult` y nunca en ningún otro resultado | **MUST**, **MUST NOT** | Los identificadores usan `"task"`. `tasks/*` Los resultados usan `"complete"`. | [Resultados polimórficos][spec-polymorphic] |
| Un servidor devuelve `CreateTaskResult` solo después de que la tarea se haya creado de forma persistente | **MUST NOT** | La inserción en SQLite se confirma antes de devolver el identificador. | [Creación de tareas][spec-creation] |
| Los clientes respetan `pollIntervalMs`, que puede cambiar durante una tarea | **SHOULD**, **MAY** | `TaskClient.wait` usa el intervalo más reciente: 250 ms mientras trabaja, 1000 ms mientras espera entrada. | [Consulta de tareas][spec-polling] |
| Los clientes guardan los ID de tarea de forma persistente para que la consulta pueda reanudarse después de un reinicio | **SHOULD** | `save_handle` y `load_handle` | [Consulta de tareas][spec-polling] |
| Para `input_required`, `inputRequests` contiene todas las solicitudes pendientes | **MUST** | `tasks/get` devuelve `approval-1` hasta que se responda. | [Consulta de tareas][spec-polling] |
| Los clientes tratan cada entrada de `inputRequests` como la solicitud independiente equivalente | **MUST** | La política de respuesta predeterminada, `decline_all`, rechaza todo lo que una persona no haya revisado. | [Solicitudes de actualización de tareas][spec-update] |
| Cada clave de `inputRequests` es única durante toda la vida de la tarea | **MUST** | `approval-1` se emite una vez. El cliente responde a cada clave una vez. | [Solicitudes de actualización de tareas][spec-update] |
| Un servidor confirma `tasks/update` con un resultado vacío e ignora las claves que no estén pendientes | **DEBE**, **DEBERÍA** | Las claves desconocidas y repetidas se confirman, pero no tienen ningún efecto. | [Solicitudes de actualización de tareas][spec-update] |
| La cancelación usa `tasks/cancel`, nunca `notifications/cancelled` | **NO DEBE** | `TaskClient.cancel` | [Cancelación de tareas][spec-cancel] |
| Tras la confirmación de cancelación, el estado puede permanecer `working` y puede terminar en un estado distinto de `cancelled` | **PUEDE** | Una tarea en curso se detiene en el siguiente paso. Una tarea completada permanece `completed`. | [Cancelación de tareas][spec-cancel] |
| `failed` nunca se usa para un resultado de herramienta con `isError: true`. Una tarea fallida incluye `error`y debería incluir `statusMessage` | **NO DEBE**, **DEBE**, **DEBERÍA** | Una aprobación rechazada es `completed` con `isError`. Un error del renderizador es `failed` con `-32603`. | [Errores de ejecución de tareas][spec-exec-errors] |
| En Streamable HTTP, el cliente establece `Mcp-Name` en `params.taskId` para `tasks/get`, `tasks/update`, y `tasks/cancel` | **DEBE** | Los modelos de solicitud establecen `name_param = "taskId"`, por lo que el SDK completa el encabezado. | [Encabezados de enrutamiento][spec-routing] |
| Un `taskId` no válido o desconocido devuelve `-32602` | **DEBE** para `tasks/get`, **DEBERÍA** para actualización y cancelación | Los tres métodos devuelven `-32602` "Failed to retrieve task: Task not found". | [Errores de protocolo][spec-protocol-errors] |
| Un cliente que no declara la extensión y envía `tasks/get`, `tasks/update`, o `tasks/cancel` recibe `-32021` | **DEBE** | `_load` llama a `require_client_extension`. | [Errores de protocolo][spec-protocol-errors] |
| Los ID de tarea tienen suficiente entropía para que un tercero no pueda adivinarlos | **DEBE** | `secrets.token_urlsafe(32)` | [Consideraciones de seguridad][spec-security] |
| Un servidor autentica y autoriza cada solicitud de tarea | **DEBE** | Cada tarea se almacena con su propietario y solo se carga para ese propietario. | [Consideraciones de seguridad][spec-security] |
| Tras el TTL, un servidor puede marcar una tarea como `failed` y eliminarla | **PUEDE** | El laboratorio elimina una tarea vencida y devuelve `-32602` "Task has expired". | [Consulta de tareas][spec-polling] |
| En HTTP, un servidor rechaza un encabezado `Mcp-Name` que no coincide con el cuerpo con HTTP 400 y `-32020` | **DEBE** (principal) | `check_routing_header` | [Validación del servidor Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### Prácticas de este laboratorio

Estas decisiones no son requisitos de la especificación. Son prácticas de ingeniería que
hacen que el laboratorio sea más seguro o más fácil de seguir.

- **Mismo error para la tarea de otra persona.** La especificación exige una
  comprobación de autorización en cada solicitud de tarea, pero no define un error para
  una persona solicitante incorrecta. El laboratorio devuelve el mismo error `-32602` "Task not found" que
  para una tarea inexistente, de modo que quien hace la solicitud no puede averiguar si la tarea de otra persona
  existe.
- **Espera con retroceso y fluctuación aleatoria.** Cuando el servidor sugiere un intervalo, el cliente
  espera ese tiempo más hasta un 10 % de fluctuación aleatoria, lo que distribuye la carga entre muchos
  clientes. Sin una sugerencia, aumenta la espera de 1 segundo hasta un máximo de 30
  segundos.
- **`Mcp-Name` validación para `tasks/*`.** La tabla de encabezados principal enumera
  `Mcp-Name` solo para `tools/call`, `resources/read`, y `prompts/get`, y
  el SDK comprueba solo esos métodos. Como la especificación de Tasks indica que los clientes
  envíen `Mcp-Name` para el enrutamiento, el laboratorio aplica también la regla de validación del servidor principal
  a `tasks/*` , para que el enrutador y el servidor nunca discrepen sobre
  a qué tarea corresponde una solicitud.
- **Un trabajador perezoso.** El informe simulado avanza un paso cada vez que se
  carga la tarea, según el reloj. Esto mantiene las pruebas deterministas.
  Un servidor real ejecuta el trabajo en segundo plano o en una cola.
- **Almacenamiento SQLite.** SQLite basta para demostrar que una tarea sobrevive a un
  reinicio. Una implementación con varias instancias de servidor necesita almacenamiento compartido
  o enrutamiento por `Mcp-Name` a la instancia que contiene la tarea.
- **Un principal local en stdio.** Stdio no tiene autenticación, así que cada tarea de
  stdio pertenece al usuario local. Por HTTP, las tareas pertenecen a quien realiza la solicitud
  autenticada.
- **Tokens de demostración fijos.** Las pruebas HTTP aceptan `alice-token` y
  `bob-token`. Un servidor real valida los tokens que emite un servidor de
  autorización.

> [!WARNING]
> Un ID de tarea no demuestra que quien realiza la solicitud tenga permiso para ver la tarea. La especificación
> permite que un servidor trate los ID de tarea como tokens de portador para el estado que almacena, pero
> aun así exige autenticar y autorizar cada
> solicitud de tarea. Vincula cada tarea con quien la creó.

## Comprender el servidor

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) define una clase de extensión.
`intercept_tool_call` se ejecuta antes del manejo normal de herramientas del SDK, así que puede
elegir la forma del resultado:

```python
if not client_declared_tasks(ctx):
    if arguments.require_approval:
        # Mid-flight approval needs a task, so reject with -32021.
        require_client_extension(ctx, TASKS_EXTENSION)
    # Graceful degradation: run synchronously and return a core result.
    return await call_next(ctx)
record = self._create(principal_of(ctx), arguments)
return {"resultType": "task", **self._task_view(record)}
```

`methods()` registra `tasks/get`, `tasks/update`, y `tasks/cancel` como
`MethodBinding` objetos que el SDK sirve solo para la versión de protocolo
2026-07-28. Cada método de tarea carga la tarea de la misma manera y en este orden:

1. Comprueba que `Mcp-Name` coincida con `params.taskId` en HTTP.
2. Comprueba que esta solicitud haya declarado la extensión.
3. Carga la tarea solo para quien sea su propietario.
4. Elimina la tarea y devuelve un error si ha vencido su TTL.
5. Avanza el trabajo simulado hasta la hora actual.

`tasks/cancel` solo registra la intención. Una tarea en curso se detiene en el siguiente
límite de paso. Una tarea que espera una entrada no tiene trabajo en curso, así que se
cancela de inmediato. Una tarea que ya terminó conserva su estado terminal.

El laboratorio no implementa `tasks/result` ni `tasks/list`. Pertenecen a la
API experimental de tareas anterior y no existen en la extensión.

## Comprender el cliente

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) te ofrece dos formas de usar una tarea.

- **Transparente.** `TasksClientExtension` declara la extensión y solicita
  resultados con `resultType: "task"`. `Client.call_tool` y luego consulta la tarea
  por ti y devuelve el resultado `CallToolResult`final, para que tu código se vea igual
  que una llamada que nunca usó una tarea.
- **Explícita.** `session.call_tool(..., allow_claimed=True)` devuelve el
  identificador sin procesar. Guárdalo y más tarde pásalo a `TaskClient.wait`, que consulta la tarea, responde
  a cada solicitud de entrada una vez y devuelve el estado terminal.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` convierte una tarea terminal en lo que `tools/call` habría devuelto
. Genera `MCPError` para `failed` y `TaskCancelledError` para
`cancelled`.

> [!NOTE]
> La demostración aprueba automáticamente la solicitud de entrada para poder ejecutarse sin
> ti. En un host real, muestra la solicitud de elicitación a una persona, igual que harías con una
> solicitud `elicitation/create` directa. Una tarea no es un canal de mayor confianza.

## Verificar el comportamiento

Desde [`solution/python`](solution/python/README.md), ejecuta las 21 pruebas de
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

La mayoría de las pruebas también comprueban un caso negativo, así que fallan por el motivo correcto si
el comportamiento deja de funcionar.

| Prueba | Qué demuestra |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | Sin optar por la extensión, la llamada devuelve un resultado completo y el almacén de tareas queda vacío. La misma llamada con la extensión crea una tarea. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`, y `tasks/cancel` de un cliente que no la declara devuelven `-32021` y nombran la extensión. La cancelación rechazada no tiene efecto. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | Se rechaza una llamada que no puede ejecutarse sin una tarea y no se crea ninguna tarea. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` anuncia la extensión en 2026-07-28. Se rechaza un identificador sin prefijo. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | Un cliente que optó por la extensión obtiene un resultado inmediato de `word_count` y una tarea de `generate_report`. Los argumentos no válidos devuelven un error de herramienta, no una tarea. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` devuelve el resultado final de una tarea. |
| `test_task_survives_client_and_server_restart` | Un servidor nuevo y un cliente nuevo, con el mismo archivo SQLite, reanudan el identificador guardado hasta completar la tarea. El identificador guardado no contiene ningún propietario. Un almacén vacío devuelve "Task not found". |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | Con la fluctuación aleatoria desactivada y un reloj simulado, el cliente espera exactamente los intervalos sugeridos (250 ms y luego 1000 ms mientras espera una entrada). Cada `tasks/*` solicitud lleva el ID de tarea en `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Práctica: la fluctuación aleatoria solo añade tiempo y se mantiene por debajo del 10 %. Sin una sugerencia, el intervalo se duplica hasta llegar a 30 segundos. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | Un `Mcp-Name` incorrecto o ausente devuelve HTTP 400 y `-32020`. El correcto devuelve la tarea. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` responde a `approval-1`, y la tarea se reanuda y se completa. Las claves desconocidas y repetidas se ignoran. |
| `test_declined_input_completes_with_tool_error_not_failed` | Una aprobación rechazada termina como `completed` con `isError: true`, no como `failed`. |
| `test_completed_task_carries_the_tool_result` | Una tarea completada contiene el resultado de la herramienta. Una tarea en curso todavía no tiene resultado. |
| `test_failed_task_carries_the_json_rpc_error` | Una tarea fallida contiene `-32603` y un mensaje de estado. `final_result` lo genera. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | Tras la confirmación de cancelación, la tarea sigue `working`. Solo se `cancelled` después del siguiente paso. |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | Cancelar una tarea finalizada la deja `completed`. Una tarea que espera una entrada se cancela de inmediato. |
| `test_different_principal_is_denied_the_handle` | Quien realiza una solicitud como otra persona y tiene el ID de tarea correcto recibe "Task not found" de los tres métodos de tarea. La tarea de su propietario se completa igualmente. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | Los ID de tarea desconocidos o vencidos devuelven `-32602`, y las tareas vencidas se eliminan. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | La traza confirmada envió 2026-07-28 en cada solicitud. Se detecta una versión anterior o la ausencia de `Mcp-Name` . |
| `test_fresh_capture_matches_the_committed_trace` | Una captura nueva coincide con la traza confirmada. |
| `test_documented_client_resumes_in_new_processes` | `client.py` se ejecuta en subprocesos reales, imprime el informe mostrado antes y elimina su directorio de estado. |

## Solución de problemas

| Síntoma | Causa y solución |
| --- | --- |
| `-32021` "Client did not declare required extension" | La solicitud no declaró `io.modelcontextprotocol/tasks`. Pasa `extensions=[TasksClientExtension()]` a `Client`. La declaración se hace por solicitud, así que cada solicitud de tarea debe incluirla. |
| `-32602` "Failed to retrieve task: Task not found" | El ID es incorrecto, la tarea pertenece a otra persona o el servidor se inició con otro archivo `--db` . |
| `-32602` "Failed to retrieve task: Task has expired" | Han pasado los 15 minutos de TTL de la tarea. Inicia una tarea nueva. |
| HTTP 400 con `-32020` | `Mcp-Name` no coincide con `params.taskId`. Envía los modelos de solicitud de tarea de `client.py`, que establecen el encabezado por ti. |
| `UnexpectedClaimedResult` | Has llamado a `session.call_tool` con un resultado de tarea sin `allow_claimed=True`. Usa `Client.call_tool`, o pasa `allow_claimed=True` y gestiona tú mismo el identificador. |
| `test_fresh_capture_matches_the_committed_trace` falla tras una actualización del SDK | La traza registra el nombre y la versión del cliente del SDK. Vuelve a generarla con `python -W error wire_trace.py` y revisa las diferencias. |

## Qué reemplaza esto

La especificación del 2025-11-25 incluía una
[utilidad de tareas](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
experimental en el protocolo principal. Usaba un parámetro `task` en la solicitud, un método
`tasks/result` bloqueante y `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) trasladó
las tareas a esta extensión y cambió el diseño:

- El servidor decide, para cada solicitud, si devuelve una tarea. El cliente solo
  declara que puede gestionar una.
- `tasks/get` devuelve el resultado final en línea, así que no hay ningún `tasks/result`.
- No hay ningún `tasks/list`, por lo que una persona que llama no puede descubrir las tareas
  de otra persona que llama.
- La entrada durante la ejecución usa `inputRequests` y `tasks/update`, las mismas estructuras
  que las solicitudes con varios viajes de ida y vuelta.

La extensión no es compatible a nivel de protocolo con la versión experimental. No
copies ejemplos antiguos de `tasks/result` ni `tasks/list` en una implementación
actual. El servidor de este laboratorio responde a ambos métodos con `-32601` Método
no encontrado.

Este laboratorio es la continuación práctica del párrafo sobre Tareas en
[funciones avanzadas del protocolo](../mcp-protocol-features/README.md#logging-and-extensions),
que deliberadamente no anuncia Tareas. Para ver otras extensiones Beta, consulta
[Extensiones Beta](../mcp-beta-extensions/README.md).

## Limitaciones

Estas partes no se probaron. Considéralas **NO VERIFICADAS**.

- Otros lenguajes. Aquí solo se documenta la solución en Python.
- OAuth real, TLS y escuchas de red. Las pruebas HTTP usan un
  transporte ASGI en memoria y tokens de demostración fijos.
- `notifications/tasks` sobre `subscriptions/listen`. Un servidor **PUEDE** enviar
  el estado de la tarea de esta manera, pero este laboratorio solo consulta periódicamente.
- Limitación de la velocidad en el servidor para clientes que consultan más rápido que
  `pollIntervalMs`.
- Enrutamiento por `Mcp-Name` entre varias instancias del servidor.
- Las respuestas `-32601` para `tasks/result` y `tasks/list` se comprobaron
  con una solicitud manual, no mediante una prueba.

## Procedencia de las fuentes

- [Descripción general de la extensión Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
  y [descripción general de las extensiones](https://modelcontextprotocol.io/extensions/overview),
  que indica la etapa Beta. Las etapas se definen en
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Especificación y esquema de Tasks, fijados en la confirmación `modelcontextprotocol/ext-tasks`
  `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  y
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: Extensión Tasks](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  y [SEP-2133: Extensiones](https://modelcontextprotocol.io/seps/2133-extensions).
- Páginas del protocolo principal del 2026-07-28:
  [negociación de extensiones](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [códigos de error](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  y [validación del servidor Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (paquete wheel instalado): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (gestión de `Mcp-Name`),
  `mcp/server/request_state.py` (`authenticated_principal`), y
  `mcp_types/_types.py` (los tipos de tarea exclusivos de 2025-11-25).

Vuelve a la [ruta de aprendizaje del módulo](../README.md#lessons-and-sample-projects).

[spec-negotiation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#capability-negotiation
[spec-polymorphic]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#polymorphic-results
[spec-creation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-creation
[spec-polling]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling
[spec-update]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-update-requests
[spec-cancel]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation
[spec-exec-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-execution-errors
[spec-routing]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#streamable-http-routing-headers
[spec-protocol-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors
[spec-security]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->