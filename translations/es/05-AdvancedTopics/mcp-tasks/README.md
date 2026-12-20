# Extensión Tasks: devolver una tarea, no una promesa

Esta lección se basa en la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Algunas llamadas a herramientas tardan más de lo que un cliente debería esperar. Con la extensión
un servidor puede responder con un `tools/call` con un identificador de tarea en lugar de
un resultado. Tu cliente guarda ese identificador, se desconecta y vuelve a preguntar más tarde.
También puede preguntar después de reiniciarse.

Piensa en una tarea como el resguardo de un guardarropa. Dejas tu abrigo y recibes un
resguardo en lugar de esperar en el mostrador. Puedes irte, volver solo con
el resguardo y preguntar si tu abrigo está listo. Sin embargo, el resguardo no demuestra que
el abrigo sea tuyo, así que el empleado aún comprueba quién eres.

> [!IMPORTANT]
> Tasks es una **extensión**, oficial de MCP, no forma parte del protocolo principal. La
> [descripción general de las extensiones](https://modelcontextprotocol.io/extensions/overview)
> la incluye como **Beta**, en camino a Core (consultada el 2026-12-04; la página
> no indica una fecha para esa etapa). Los clientes y servidores solo la usan después de
> negociar su uso. Python SDK 2.3.0 no incluye una implementación de Tasks.
> Sus únicos tipos de tareas son los tipos experimentales anteriores de 2025-11-25. Este laboratorio
> implementa por su cuenta el contrato de intercambio de la extensión, usando los enlaces
> de extensión del SDK: `Extension` y `MethodBinding` en el servidor, y `ClientExtension`
> y `ResultClaim` en el cliente.

## Objetivos de aprendizaje

- Habilitar explícitamente `io.modelcontextprotocol/tasks` para cada solicitud y demostrar que un
  servidor nunca usa Tasks con un cliente que no haya habilitado la extensión.
- Gestionar ambos formatos de resultado de una herramienta: un `CallToolResult` inmediato
  y una `CreateTaskResult` con `resultType: "task"`.
- Guardar un identificador de tarea, reiniciar el cliente y el servidor, y consultar el mismo
  identificador hasta que se complete con `tasks/get`.
- Respetar el intervalo sugerido por el servidor `pollIntervalMs`, y recurrir a un retroceso exponencial
  con fluctuación aleatoria cuando el servidor no sugiera ninguno.
- Responder a una solicitud de información durante la ejecución de una tarea con `tasks/update`.
- Leer los resultados y errores terminales, y tratar `tasks/cancel` como una solicitud
  en lugar de una garantía.
- Denegar el acceso al identificador de una tarea a otro solicitante.
- Aplicar las reglas generales de negociación de extensiones de SEP-2133 a cualquier
  extensión, no solo a Tasks.

## Requisitos previos

Completa [las solicitudes sin estado](../../03-GettingStarted/17-stateless-core/README.md),
[las solicitudes de varias interacciones](../../03-GettingStarted/18-multi-round-trip/README.md),
y [las funciones avanzadas del protocolo](../mcp-protocol-features/README.md). La
lección sobre solicitudes de varias interacciones explica `inputRequests` y `inputResponses`, que
Tasks reutiliza.

| Lenguaje | Entorno de ejecución | SDK fijado | Instrucciones |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Solución en Python](solution/python/README.md) |

No se necesitan recursos en la nube ni credenciales de modelos. La demostración usa el transporte
stdio. Las pruebas también ejecutan el servidor mediante Streamable HTTP, en
memoria, con dos clientes de demostración. Reserva entre 60 y 75 minutos.

## Cuándo usar una tarea

Varias funciones de MCP tratan sobre «esto tarda un rato». Cada una responde a una pregunta
distinta.

| Mecanismo | La pregunta que responde | Cuánto dura |
| --- | --- | --- |
| Notificaciones de progreso | «¿Cómo va esta solicitud?» | Solo mientras el flujo de respuesta de la solicitud esté abierto. Consulta [las funciones avanzadas del protocolo](../mcp-protocol-features/README.md#progress-and-cancellation). |
| Suscripciones | «Avísame cuando cambie el catálogo». | Solo mientras haya un `subscriptions/listen` flujo abierto. Consulta [las suscripciones](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | «Volveré a preguntar más tarde». | El servidor conserva el estado de la tarea, por lo que sobrevive a una desconexión hasta que vence su TTL. |
| Clave de idempotencia o clave de operación | «¿Ya lo hiciste?» | Mientras tu aplicación la almacene. Es una decisión de diseño de la aplicación, no una función de MCP. |

Una clave de idempotencia impide que una llamada reintentada repita un efecto secundario. Un identificador de
trabajo que devuelve una herramienta como texto es solo contenido en un resultado normal. En ambos
casos, un cliente MCP genérico no puede consultar el resultado, y el servidor nunca
devuelve `resultType: "task"`. Con Tasks, el propio protocolo define el
identificador, el método de consulta, el intercambio de información y los estados terminales, de modo que
cualquier cliente compatible con la extensión puede seguir la tarea.

## Negociar una extensión

Las extensiones siguen las mismas reglas, independientemente de cuál se use. La página de
[versionado](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
indica:

- Los identificadores de extensión **DEBEN** seguir las reglas de nomenclatura de `_meta` claves, con un prefijo
  obligatorio. Un identificador como `tasks` no es válido por sí solo.
- Si una parte admite una extensión y la otra no, la parte que la admite
  DEBE **o bien** volver al comportamiento del protocolo principal o rechazar la
  solicitud con un error apropiado.
- Las extensiones **DEBERÍAN** documentar el comportamiento alternativo previsto.

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) añade que
el prefijo del proveedor **DEBERÍA** ser un nombre de dominio invertido, como
`io.modelcontextprotocol` o `com.example`. Las extensiones oficiales usan el prefijo
`io.modelcontextprotocol` .

En 2026-07-28 no hay negociación inicial, así que la negociación ocurre en cada solicitud.
Un cliente declara la extensión en el campo `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

El servidor anuncia el mismo identificador en `capabilities.extensions` dentro de
su `server/discover` resultado. El valor `{}` significa «compatible, sin opciones».

Este laboratorio documenta el comportamiento alternativo así:

| El cliente no declara Tasks y llama a... | El servidor... | Motivo |
| --- | --- | --- |
| `generate_report` | Ejecuta el informe de forma síncrona y devuelve un resultado completo normal. | Volver al comportamiento principal funciona, así que el servidor se degrada correctamente. |
| `generate_report` con `require_approval: true` | Devuelve el error `-32021` con `data.requiredCapabilities.extensions`. | La aprobación durante la ejecución requiere una tarea, así que el servidor debe rechazar la solicitud. |
| `tasks/get`, `tasks/update`, o `tasks/cancel` | Devuelve el error `-32021`. | La especificación de Tasks lo exige para los clientes que no declararon la extensión. |

El SDK también hace cumplir la regla del prefijo. Definir una subclase de `Extension` con un identificador
sin prefijo genera un `TypeError` en cuanto Python lee la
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

| Estado | Terminal | Qué `tasks/get` incluye |
| --- | --- | --- |
| `working` | No | `pollIntervalMs` cuando el servidor lo sugiere |
| `input_required` | No | `inputRequests`, conserva todas las solicitudes pendientes |
| `completed` | Sí | `result`, el resultado de la solicitud original, incluso si tiene `isError: true` |
| `failed` | Sí | `error`, el error JSON-RPC que puso fin a la tarea |
| `cancelled` | Sí | Nada más |

## Ejecutar el laboratorio

Configura la [solución en Python](solution/python/README.md), y luego ejecuta esto desde
`solution/python`:

```powershell
python -W error client.py
```

El cliente inicia tres procesos de servidor separados mediante stdio. Los tres usan
el mismo archivo SQLite. Verás un resultado como este:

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

| Resultado | Qué muestra |
| --- | --- |
| `protocolVersion` | El cliente y el servidor usaron 2026-07-28. |
| `withoutExtension` | Sin habilitar la extensión, la misma herramienta devolvió un resultado normal. No se creó ninguna tarea. |
| `approvalWithoutExtension` | Se rechazó con `-32021`. |
| `handle` | una llamada que no puede completarse sin una tarea. Tras habilitar la extensión, el servidor devolvió un identificador de tarea. El cliente lo guardó y se desconectó. |
| `input requested` | Un cliente nuevo, que se comunica con un proceso de servidor nuevo, consultó el identificador guardado y descubrió que la tarea necesitaba aprobación. |
| `resumed` | Tras la aprobación, la tarea se completó con el mismo texto del informe. |

### Leer el registro de intercambio

Una ejecución mediante Streamable HTTP está guardada en
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
Muestra ocho intercambios: `server/discover`, la `tools/call` que devuelve una
tarea, cuatro `tasks/get` consultas, una `tasks/update`, y el `tasks/get`.
Cada solicitud incluye `io.modelcontextprotocol/protocolVersion: 2026-07-28`
en `_meta`. Los identificadores de tarea se sustituyen por `<taskId>`. Esta es la consulta que encuentra
la tarea a la espera de información:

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

Este extracto omite algunos campos, como `createdAt`, `ttlMs`, la
del formulario de solicitud de información, `requestedSchema`y la `_meta`del servidor. Observa que el
`tasks/get` resultado usa `resultType: "complete"`. Solo el `CreateTaskResult`
de `tools/call` usa `"task"`.

Para comprobar el registro confirmado, ejecuta `python -W error wire_trace.py --check`
desde `solution/python`.

## Conocer las reglas

Estas reglas provienen de la
[especificación de Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
salvo que la tabla indique otra cosa. Las palabras clave coinciden exactamente con las de la especificación.

| Regla | Palabra clave | Dónde se ve en el laboratorio | Fuente |
| --- | --- | --- | --- |
| Un servidor devuelve `CreateTaskResult` a un cliente que no incluyó la extensión en esa solicitud | **NO DEBE** | `intercept_tool_call` primero comprueba las extensiones declaradas en la solicitud. | [Negociación de capacidades][spec-negotiation] |
| Un servidor devuelve `CreateTaskResult` a su discreción, en cada solicitud | **PUEDE** | `word_count` siempre responde de inmediato. `generate_report` devuelve una tarea. | [Negociación de capacidades][spec-negotiation] |
| Un cliente que declara la extensión está preparado para gestionar tanto `CallToolResult` como `CreateTaskResult` | **DEBE** | `TasksClientExtension` declara `resultType: "task"`. | [Negociación de capacidades][spec-negotiation] |
| Un servidor que no puede atender sin una tarea a un cliente que no declara la extensión devuelve `-32021` y nombra la extensión | **DEBE** | `require_approval` sin habilitación explícita | [Negociación de capacidades][spec-negotiation] |
| `resultType` está `"task"` en `CreateTaskResult` y nunca en ningún otro resultado | **DEBE**, **NO DEBE** | Los identificadores usan `"task"`. `tasks/*` los resultados usan `"complete"`. | [Resultados polimórficos][spec-polymorphic] |
| Un servidor devuelve `CreateTaskResult` solo después de que la tarea se haya creado de forma duradera | **NO DEBE** | La inserción en SQLite se confirma antes de devolver el identificador. | [Creación de tareas][spec-creation] |
| Los clientes respetan `pollIntervalMs`, que puede cambiar durante una tarea | **DEBERÍAN**, **PUEDE** | `TaskClient.wait` usa el intervalo más reciente: 250 ms mientras se procesa y 1000 ms mientras se espera información. | [Consulta de tareas][spec-polling] |
| Los clientes conservan los identificadores de tarea para que la consulta pueda reanudarse tras un reinicio | **DEBERÍAN** | `save_handle` y `load_handle` | [Consulta de tareas][spec-polling] |
| Para `input_required`, `inputRequests` contiene todas las solicitudes pendientes | **DEBE** | `tasks/get` devuelve `approval-1` hasta que se responda. | [Consulta de tareas][spec-polling] |
| Los clientes tratan cada entrada de `inputRequests` como la solicitud independiente equivalente | **DEBE** | La política de respuesta predeterminada, `decline_all`, rechaza cualquier cosa que una persona no haya revisado. | [Solicitudes de actualización de tareas][spec-update] |
| Cada clave de `inputRequests` es única durante toda la vida de la tarea | **DEBE** | `approval-1` se emite una sola vez. El cliente responde una sola vez a cada clave. | [Solicitudes de actualización de tareas][spec-update] |
| Un servidor reconoce `tasks/update` con un resultado vacío e ignora las claves que no estén pendientes | **DEBE**, **DEBERÍA** | Las claves desconocidas y repetidas se reconocen, pero no tienen efecto. | [solicitudes de actualización de tareas][spec-update] |
| La cancelación usa `tasks/cancel`, nunca `notifications/cancelled` | **NO DEBE** | `TaskClient.cancel` | [cancelación de tareas][spec-cancel] |
| Después de un reconocimiento de cancelación, el estado puede seguir siendo `working` y puede terminar en un estado distinto de `cancelled` | **PUEDE** | Una tarea en curso se detiene en el siguiente paso. Una tarea completada permanece `completed`. | [cancelación de tareas][spec-cancel] |
| `failed` nunca se usa para un resultado de herramienta con `isError: true`. Una tarea fallida incluye `error`, y debería incluir `statusMessage` | **NO DEBE**, **DEBE**, **DEBERÍA** | Una aprobación rechazada es `completed` con `isError`. Un error del renderizador es `failed` con `-32603`. | [errores de ejecución de tareas][spec-exec-errors] |
| En HTTP transmitible, el cliente establece `Mcp-Name` en `params.taskId` para `tasks/get`, `tasks/update`, y `tasks/cancel` | **DEBE** | Los modelos de solicitud establecen `name_param = "taskId"`, por lo que el SDK completa el encabezado. | [Encabezados de enrutamiento][spec-routing] |
| Un `taskId` no válido o desconocido devuelve `-32602` | **DEBE** para `tasks/get`, **DEBERÍA** para actualizar y cancelar | Los tres métodos devuelven `-32602` «No se pudo recuperar la tarea: no se encontró la tarea». | [Errores de protocolo][spec-protocol-errors] |
| Un cliente que no declara y envía `tasks/get`, `tasks/update`, o `tasks/cancel` obtiene `-32021` | **DEBE** | `_load` llama al `require_client_extension`. | [Errores de protocolo][spec-protocol-errors] |
| Los ID de tarea tienen suficiente entropía para que un tercero no pueda adivinarlos | **DEBE** | `secrets.token_urlsafe(32)` | [Consideraciones de seguridad][spec-security] |
| Un servidor autentica y autoriza cada solicitud de tarea | **DEBE** | Cada tarea se almacena con su propietario y solo se carga para ese propietario. | [Consideraciones de seguridad][spec-security] |
| Después del TTL, un servidor puede marcar una tarea como `failed` y eliminarla | **PUEDE** | El laboratorio elimina una tarea caducada y devuelve `-32602` «La tarea ha caducado». | [sondeo de tareas][spec-polling] |
| En HTTP, un servidor rechaza un `Mcp-Name` encabezado que no coincide con el cuerpo, con HTTP 400 y `-32020` | **DEBE** (núcleo) | `check_routing_header` | [validación del servidor HTTP transmitible](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### Práctica en este laboratorio

Estas decisiones no son requisitos de la especificación. Son prácticas de ingeniería que
hacen que el laboratorio sea más seguro o más fácil de seguir.

- **Mismo error para la tarea de otro solicitante.** La especificación requiere una
  comprobación de autorización en cada solicitud de tarea, pero no define un error para un
  solicitante incorrecto. El laboratorio devuelve el mismo error de `-32602` «No se encontró la tarea» que
  para una tarea inexistente, para que un solicitante no pueda averiguar si existe
  la tarea de otra persona.
- **Espera con fluctuación aleatoria.** Cuando el servidor sugiere un intervalo, el cliente
  espera ese tiempo más hasta un 10 % de fluctuación aleatoria, lo que distribuye la carga entre muchos
  clientes. Sin una sugerencia, aumenta la espera desde 1 segundo hasta un máximo de 30
  segundos.
- **`Mcp-Name` validación de `tasks/*`.** La tabla de encabezados del núcleo enumera
  `Mcp-Name` solo para `tools/call`, `resources/read`, y `prompts/get`, y
  el SDK comprueba solo esos métodos. Como la especificación de Tasks hace que los clientes
  envíen `Mcp-Name` para el enrutamiento, el laboratorio aplica la
  regla `tasks/*` del servidor del núcleo también a
  , para que el enrutador y el servidor nunca discrepen sobre a qué tarea corresponde una solicitud.
- **Un trabajador diferido.** El informe simulado avanza un paso cada vez que se
  carga la tarea, según el reloj. Esto hace que las pruebas sean deterministas.
  Un servidor real ejecuta el trabajo en segundo plano o en una cola.
- **Almacenamiento SQLite.** SQLite basta para demostrar que una tarea sobrevive a un
  reinicio. Una implementación con varias instancias de servidor necesita almacenamiento compartido,
  o enrutamiento por `Mcp-Name` a la instancia que contiene la tarea.
- **Una entidad local en stdio.** Stdio no tiene autenticación, así que cada tarea de
  stdio pertenece al usuario local. A través de HTTP, las tareas pertenecen al
  solicitante autenticado.
- **Tokens de demostración fijos.** Las pruebas HTTP aceptan `alice-token` y
  `bob-token`. Un servidor real valida los tokens que emite un servidor de
  autorización.

> [!WARNING]
> Un ID de tarea no demuestra que el solicitante tenga permiso para ver la tarea. La especificación
> permite que un servidor trate los ID de tarea como tokens de portador para el estado que almacena, pero
> aun así exige una comprobación de autenticación y autorización en cada solicitud
> de tarea. Vincula cada tarea al solicitante que la creó.

## Entender el servidor

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) define una clase de extensión.
`intercept_tool_call` se ejecuta antes del manejo normal de herramientas del SDK, por lo que puede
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
`MethodBinding` objetos que el SDK sirve solo en la versión del protocolo
2026-07-28. Cada método de tarea carga la tarea de la misma manera y en este orden:

1. Comprobar que `Mcp-Name` coincide con `params.taskId` en HTTP.
2. Comprobar que esta solicitud declaró la extensión.
3. Cargar la tarea solo para el solicitante que es su propietario.
4. Eliminar la tarea y devolver un error si ha vencido su TTL.
5. Avanzar el trabajo simulado hasta la hora actual.

`tasks/cancel` solo registra la intención. Una tarea en curso se detiene en el siguiente
límite de paso. Una tarea que espera una entrada no tiene trabajo en curso, así que se
cancela de inmediato. Una tarea que ya terminó conserva su estado terminal.

El laboratorio no implementa `tasks/result` ni `tasks/list`. Pertenecen a la
API experimental de tareas anterior y no existen en la extensión.

## Entender el cliente

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) ofrece dos formas de usar una tarea.

- **Transparente.** `TasksClientExtension` declara la extensión y solicita
  resultados con `resultType: "task"`. `Client.call_tool` y luego sondea la tarea
  por ti y devuelve el resultado `CallToolResult`final, para que tu código se vea igual
  que una llamada que nunca usó una tarea.
- **Explícita.** `session.call_tool(..., allow_claimed=True)` devuelve el
  identificador sin procesar. Guárdalo y, más adelante, pásalo a `TaskClient.wait`, que sondea, responde
  cada solicitud de entrada una vez y devuelve el estado terminal.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` convierte una tarea terminal en lo que `tools/call` habría
devuelto. Genera `MCPError` para `failed` y `TaskCancelledError` para
`cancelled`.

> [!NOTE]
> La demostración aprueba automáticamente la solicitud de entrada para poder ejecutarse sin
> ti. En un anfitrión real, muestra la solicitud de elicitación a una persona, igual que harías con una
> solicitud `elicitation/create` directa. Una tarea no es un canal de mayor confianza.

## Verificar el comportamiento

Desde [`solution/python`](solution/python/README.md), ejecuta las 21 pruebas de
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

La mayoría de las pruebas también comprueba un caso negativo, por lo que fallan por el motivo correcto si
el comportamiento se interrumpe.

| Prueba | Qué demuestra |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | Sin consentimiento, la llamada devuelve un resultado completo y el almacén de tareas permanece vacío. La misma llamada con consentimiento crea una tarea. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`, y `tasks/cancel` de un cliente que no la declara devuelven `-32021` e indican la extensión. La cancelación rechazada no tiene efecto. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | Se rechaza una llamada que no puede ejecutarse sin una tarea y no se crea ninguna tarea. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` anuncia la extensión en 2026-07-28. Se rechaza un identificador sin prefijo. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | Un cliente que dio su consentimiento obtiene un resultado inmediato de `word_count` y una tarea de `generate_report`. Los argumentos no válidos devuelven un error de herramienta, no una tarea. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` devuelve el resultado final de una tarea. |
| `test_task_survives_client_and_server_restart` | Un servidor nuevo y un cliente nuevo en el mismo archivo SQLite reanudan el identificador guardado hasta completarlo. El identificador guardado no contiene ningún propietario. Un almacén vacío devuelve «No se encontró la tarea». |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | Con la fluctuación aleatoria desactivada y un reloj simulado, el cliente espera exactamente los intervalos sugeridos (250 ms y luego 1000 ms mientras espera una entrada). Cada `tasks/*` solicitud incluye el ID de tarea en `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Práctica: la fluctuación aleatoria solo añade tiempo y no supera el 10 %. Sin una sugerencia, el intervalo se duplica hasta llegar a 30 segundos. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | Un `Mcp-Name` incorrecto o ausente devuelve HTTP 400 y `-32020`. El correcto devuelve la tarea. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` responde a `approval-1`, y la tarea se reanuda y se completa. Se ignoran las claves desconocidas y repetidas. |
| `test_declined_input_completes_with_tool_error_not_failed` | Una aprobación rechazada termina como `completed` con `isError: true`, no como `failed`. |
| `test_completed_task_carries_the_tool_result` | Una tarea completada contiene el resultado de la herramienta. Una tarea en curso todavía no tiene resultado. |
| `test_failed_task_carries_the_json_rpc_error` | Una tarea fallida contiene `-32603` y un mensaje de estado. `final_result` lo genera. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | Después del reconocimiento de cancelación, la tarea sigue `working`. Solo se `cancelled` después del siguiente paso. |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | Cancelar una tarea terminada la deja `completed`. Una tarea que espera una entrada se cancela de inmediato. |
| `test_different_principal_is_denied_the_handle` | Un solicitante distinto que tenga el ID de tarea correcto recibe «No se encontró la tarea» de los tres métodos de tarea. La tarea del propietario sigue completándose. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | Los ID de tarea desconocidos y caducados devuelven `-32602`, y se elimina una tarea caducada. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | La traza registrada envió 2026-07-28 en cada solicitud. Se detecta una versión degradada o la ausencia de `Mcp-Name` . |
| `test_fresh_capture_matches_the_committed_trace` | Una nueva captura coincide con la traza registrada. |
| `test_documented_client_resumes_in_new_processes` | `client.py` se ejecuta en subprocesos reales, imprime el informe mostrado anteriormente y elimina su directorio de estado. |

## Solución de problemas

| Síntoma | Causa y solución |
| --- | --- |
| `-32021` «El cliente no declaró la extensión requerida» | La solicitud no declaró `io.modelcontextprotocol/tasks`. Pasa `extensions=[TasksClientExtension()]` a `Client`. La declaración es por solicitud, así que cada solicitud de tarea debe incluirla. |
| `-32602` «No se pudo recuperar la tarea: no se encontró la tarea» | El ID es incorrecto, la tarea pertenece a otro solicitante o el servidor se inició con un archivo `--db` distinto. |
| `-32602` «No se pudo recuperar la tarea: la tarea ha caducado» | Ha vencido el TTL de 15 minutos de la tarea. Inicia una tarea nueva. |
| HTTP 400 con `-32020` | `Mcp-Name` no coincide con `params.taskId`. Envía los modelos de solicitud de tarea desde `client.py`, que establece el encabezado por ti. |
| `UnexpectedClaimedResult` | Has llamado a `session.call_tool` sobre un resultado de tarea sin `allow_claimed=True`. Usa `Client.call_tool`, o pasa `allow_claimed=True` y gestiona tú mismo el identificador. |
| `test_fresh_capture_matches_the_committed_trace` falla después de una actualización del SDK | La traza registra el nombre y la versión del cliente del SDK. Vuelve a generarla con `python -W error wire_trace.py` y revisa las diferencias. |

## Qué reemplaza esto

La especificación del 2025-11-25 tenía una utilidad experimental de
[tareas](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
en el protocolo principal. Usaba un `task` parámetro en la solicitud, un método bloqueante
`tasks/result` método `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) movió
las tareas a esta extensión y cambió el diseño:

- El servidor decide, para cada solicitud, si devuelve una tarea. El cliente solo
  declara que puede gestionar una.
- `tasks/get` devuelve el resultado final en línea, así que no hay `tasks/result`.
- No hay `tasks/list`, así que quien realiza una llamada no puede descubrir las
  tareas de otra persona.
- La entrada durante la ejecución usa `inputRequests` y `tasks/update`, las mismas estructuras
  que las solicitudes con varios intercambios.

La extensión no es compatible a nivel de protocolo con la versión experimental. No
copies ejemplos `tasks/result` ni `tasks/list` ejemplos en una implementación
actual. El servidor de este laboratorio responde a ambos métodos con `-32601` Method
no encontrado.

Este laboratorio es la continuación práctica del párrafo sobre Tasks en
[funciones avanzadas del protocolo](../mcp-protocol-features/README.md#logging-and-extensions),
que deliberadamente no anuncia Tasks. Para ver otras extensiones Beta, consulta
[Extensiones Beta](../mcp-beta-extensions/README.md).

## Limitaciones

Estas partes no se probaron. Considéralas **NO VERIFICADAS**.

- Otros lenguajes. Aquí solo se documenta la solución en Python.
- OAuth real, TLS y escuchas de red. Las pruebas HTTP usan un transporte
  ASGI en memoria y tokens de demostración fijos.
- `notifications/tasks` mediante `subscriptions/listen`. Un servidor **PUEDE** enviar
  el estado de la tarea de esta manera, pero este laboratorio solo consulta periódicamente.
- Limitación de la frecuencia del lado del servidor para los clientes que consultan más rápido que
  `pollIntervalMs`.
- Enrutamiento por `Mcp-Name` en varias instancias del servidor.
- Las `-32601` respuestas de `tasks/result` y `tasks/list` se verificaron
  con una solicitud manual, no mediante una prueba.

## Procedencia de las fuentes

- [Descripción general de la extensión Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
  y [descripción general de las extensiones](https://modelcontextprotocol.io/extensions/overview),
  que indica la etapa Beta. Las etapas se definen en
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Especificación y esquema de Tasks, fijados en el `modelcontextprotocol/ext-tasks`
  commit `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  y
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: extensión Tasks](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  y [SEP-2133: extensiones](https://modelcontextprotocol.io/seps/2133-extensions).
- Páginas principales del 2026-07-28:
  [negociación de extensiones](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [códigos de error](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  y [validación del servidor Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (paquete wheel instalado): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` gestión),
  `mcp/server/request_state.py` (`authenticated_principal`), y
  `mcp_types/_types.py` (los tipos de tarea exclusivos del 2025-11-25).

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