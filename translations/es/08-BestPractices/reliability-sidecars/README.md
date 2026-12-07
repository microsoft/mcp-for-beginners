# Reintentos seguros para herramientas MCP: un patrón de sidecar de confiabilidad

La ausencia de una respuesta no significa que la acción no se haya realizado. Una herramienta
de tickets de soporte puede crear el ticket `T-0001` y luego perder la conexión antes de que el cliente vea
el resultado. Si el cliente reintenta a ciegas, podría crear `T-0002`.

Esta lección muestra cómo reconocer ese resultado incierto, mantener una identidad estable
para la acción prevista y comprobar el sistema de tickets antes de intentarlo
de nuevo. El ejercicio de Python que la acompaña se ejecuta localmente con la biblioteca estándar
y SQLite.

> Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Intermedio. **Duración:** 60–120 minutos, sin incluir la configuración ni las descargas.
Esta rama opcional sigue las [prácticas recomendadas de desarrollo de MCP](../README.md);
primero completa la consulta de documentos que allí se indica. Deberías sentirte cómodo leyendo Python,
ejecutando comandos y reconociendo herramientas MCP y objetos JSON. No se necesita una cuenta en la nube
ni una clave de API de modelo.

## Objetivos de aprendizaje

Al terminar esta lección, podrás:

- Explicar por qué una respuesta perdida no demuestra que una escritura haya fallado.
- Distinguir una clave de operación de un ID de solicitud, tarea o ticket.
- Usar las pruebas proporcionadas para comparar un reintento a ciegas con uno protegido.
- Decidir cuándo conciliar un resultado y cuándo detenerse en vez de reintentar.
- Diferenciar la recuperación del protocolo para tareas, suscripciones y progreso de
  tu propia recuperación mediante sidecar.

## Por qué un tiempo de espera agotado significa «resultado desconocido»

Supongamos que el cliente llama a `create_support_ticket` con la clave de operación
`op-login-ticket-0001`. Una clave de operación es un identificador estable para una
acción prevista, que se reutiliza si esa acción debe reintentarse:

```mermaid
sequenceDiagram
    participant Client
    participant Tool as MCP tool
    participant Store as Operation store
    participant Tickets as Ticket system

    Client->>Tool: Create (op-login-ticket-0001)
    Tool->>Store: Claim key
    Store-->>Tool: Claimed
    Tool->>Tickets: Create ticket
    Tickets-->>Tool: Committed T-0001
    Tool--xClient: Reply lost
    Client->>Tool: Retry same key
    Tool->>Store: Read claim
    Tool->>Tickets: Find by key
    Tickets-->>Tool: Found T-0001
    Tool->>Store: Save verified result
    Tool-->>Client: Return T-0001
```

La conexión falla después de que se confirma el ticket, pero antes de que llegue el resultado.
El cliente solo sabe que falta la respuesta. No sabe si falta el
ticket. Reutilizar la clave de operación permite que la herramienta encuentre y devuelva
`T-0001` en vez de crear `T-0002`.

## Qué hace un sidecar de confiabilidad

Un sidecar de confiabilidad es código de aplicación que mantiene el estado de recuperación alrededor de una
herramienta. Puede ser una biblioteca, middleware, un servicio respaldado por una base de datos o simplemente
parte de la implementación de la herramienta. No tiene que ser un proceso separado
y no es una función del protocolo MCP.

El sidecar tiene cuatro funciones:

1. guardar la acción prevista antes de llamar al sistema externo;
2. permitir que solo un trabajador reclame esa acción;
3. recordar suficiente estado para recuperarse después de un fallo; y
4. comprobar el sistema externo cuando el resultado es incierto.

En MCP `2026-07-28`, MCP no tiene
una sesión a nivel de protocolo, así que la clave de operación es un argumento de herramienta corriente
respaldado por un estado duradero de la aplicación. El mismo patrón también funciona con versiones anteriores
de MCP.

## Cuatro ID que resuelven problemas distintos

Estos identificadores están relacionados, pero no son intercambiables:

| Identificador | Qué identifica | ¿Sobrevive a un reintento? |
| --- | --- | --- |
| ID JSON-RPC | Una solicitud y respuesta | No; usa un ID de solicitud nuevo |
| ID de tarea MCP | Una tarea de larga duración | Sí; consérvalo para consultar el estado |
| Clave de operación | Una acción prevista | Sí; reutilízala para esa acción |
| ID de ticket | El resultado almacenado | Sí; devuélvelo después de verificarlo |

Las notificaciones de progreso y el contexto de seguimiento te ayudan a observar una solicitud.
La cancelación solicita que se detenga el trabajo. Nada de eso evita la creación de un ticket duplicado.

## Crear la protección

Crea la clave de operación antes de la primera llamada a la herramienta y guárdala junto con el
flujo de trabajo. Cada intento de crear el mismo ticket previsto usa la misma clave:

```json
{
  "operation_key": "op-login-ticket-0001",
  "title": "Cannot sign in"
}
```

Un ticket previsto distinto recibe una clave nueva. En producción, genera un valor opaco
e imposible de adivinar, en lugar de incluir datos del cliente en la clave.

Aquí tienes una definición propuesta de herramienta MCP para un adaptador alrededor del asistente.
El ejercicio de abajo llama a métodos ordinarios de Python: no registra esta
definición, no valida estos esquemas ni expone un punto de conexión MCP.

```json
{
  "name": "create_support_ticket",
  "title": "Create support ticket",
  "description": "Creates or recovers one support ticket for an operation key.",
  "inputSchema": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "properties": {
      "operation_key": {
        "type": "string",
        "minLength": 16,
        "maxLength": 128,
        "description": "Stable key reused for the same intended action."
      },
      "title": {
        "type": "string",
        "minLength": 1,
        "maxLength": 200
      }
    },
    "required": ["operation_key", "title"],
    "additionalProperties": false
  },
  "outputSchema": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "properties": {
      "ticket_id": {
        "type": "string"
      },
      "operation_key": {
        "type": "string"
      },
      "status": {
        "type": "string",
        "const": "verified"
      }
    },
    "required": ["ticket_id", "operation_key", "status"],
    "additionalProperties": false
  }
}
```

La identidad del llamador autenticado proviene del contexto del servidor, no de
la entrada de la herramienta proporcionada por el modelo. Delimita cada operación almacenada por:

- ese llamador, inquilino o cuenta de servicio;
- el nombre y la versión de la herramienta; y
- un hash de las entradas normalizadas que definen la acción externa.

El hash de entrada responde a una pregunta sencilla: «¿Este reintento solicita el mismo
ticket?». Si la clave ya corresponde a un título diferente, rechaza la llamada.
Devolver un resultado anterior para una entrada modificada ocultaría un error de contrato.

Guarda la reclamación con una única operación atómica de base de datos. «Atómica» significa que dos trabajadores
no pueden observar ambos un registro vacío y convertirse ambos en propietarios. Un bloqueo local al proceso
no basta cuando otra instancia del servidor puede recibir el reintento.

El flujo de trabajo crea la clave mientras la acción está en `planned`. Luego, el ejemplo
persiste estos estados:

- `claimed`: un trabajador reservó la operación;
- `completed`: el sistema de tickets devolvió un resultado; y
- `verified`: una lectura del sistema de tickets confirma el resultado.

Un fallo puede dejar el estado almacenado en `claimed` incluso después de que se haya
creado el ticket. Trata toda reclamación no terminal como incierta hasta que las pruebas externas
la aclaren. No supongas que `claimed` significa «no pasó nada».

## Recuperarse antes de reintentar

Cuando falla una llamada a una herramienta, determina qué se sabe antes de enviar otra escritura
externa:

```mermaid
flowchart TD
    A[Tool call failed] --> B{Before the external call?}
    B -- Yes --> C[Fix the cause; retry only when appropriate]
    B -- No or unsure --> D[Check the ticket system]
    D --> E{What was found?}
    E -- One match --> F[Verify and return it]
    E -- Proven absent --> G{Is another attempt safe?}
    G -- Yes --> H[Retry with the same key]
    G -- No --> I[Stop for review]
    E -- Unknown/conflict --> I
```

Una validación que falla antes de que se llame a la API de tickets es un fallo conocido.
No reintentes la misma entrada no válida: corrígela primero. Si la corrección cambia
el ticket previsto, crea una clave nueva para esa nueva acción.

Si es posible que la solicitud haya llegado al sistema de tickets, primero reconcilia el resultado.
Reconciliar significa comparar la reclamación guardada con el registro autorizado del ticket.
Devuelve el ticket existente si se encuentra exactamente un registro coincidente.
Reintenta solo cuando se haya determinado de forma concluyente que el ticket no existe y el contrato del sistema posterior
garantice que otro intento es seguro.

«No encontrado» no siempre es concluyente. Un proveedor con búsquedas eventualmente consistentes
puede requerir una espera limitada y otra comprobación. Si no se puede buscar en el sistema,
los resultados son contradictorios o no se puede deduplicar otro
intento de forma segura, detente e informa `outcome unknown`. A veces se dice que detenerse aquí es
«fallar de forma cerrada»: el flujo de trabajo se niega a adivinar.

## Pruebas, tareas y cancelación

Una respuesta de la herramienta indica lo que informó la herramienta. Un punto de control almacenado indica lo que
registró el flujo de trabajo. Las pruebas más sólidas provienen del sistema que es propietario del
resultado: en este ejemplo, una lectura del sistema de tickets que encuentre exactamente un
ticket coincidente.

Ajusta las pruebas al riesgo. Un ID de mensaje del proveedor podría bastar para una
notificación de bajo riesgo. Los pagos, las implementaciones y las acciones destructivas podrían
requerir pruebas del estado del proveedor, del libro mayor o una revisión manual.

La extensión MCP Tasks complementa este patrón para trabajos de larga duración. Un
ID de tarea permite al cliente reanudar la consulta del estado después de una desconexión, pero no identifica
ni deduplica el ticket en sí. Cuando se usan Tasks, las identidades se conectan
así:

```text
operation key -> Task ID -> ticket ID -> verification evidence
```

La cancelación es cooperativa, no una reversión. Es posible que el ticket se cree
incluso después de que se confirme la cancelación, por lo que un resultado incierto sigue necesitando
reconciliación.

## Recuperarse de cada forma de espera

Un sidecar responde a una pregunta: ¿se realizó mi escritura? MCP 2026-07-28 ofrece al
cliente otras tres formas de esperar a que se complete el trabajo, y cada una falla de manera distinta. Ninguna
responde esa pregunta por ti:

| Patrón | Mecanismo MCP | Flujo que usa | Quién lo inicia | Qué ocurre en caso de fallo | Qué hace el cliente a continuación | Laboratorio |
| --- | --- | --- | --- | --- | --- | --- |
| **Preguntar más tarde** | La extensión Tasks, `io.modelcontextprotocol/tasks`: una extensión Beta que se habilita de forma optativa, no parte del protocolo básico. Una llamada devuelve un ID de tarea que se consulta con `tasks/get`. | No se mantiene ninguno abierto. Cada consulta es su propia solicitud. | El cliente declara la extensión. El servidor decide, para cada solicitud, si devolver una tarea. | Se confirma un `tasks/cancel` mientras la tarea sigue en estado `working`. | Conserva el ID de tarea junto a la clave de operación. Después de cancelar, reconcilia antes de volver a escribir. | [Laboratorio de Tasks](../../05-AdvancedTopics/mcp-tasks/README.md#run-the-lab) |
| **Avísame cuando cambie el catálogo** | `subscriptions/listen` básico. | El flujo de respuesta de larga duración de la solicitud de escucha. | El cliente, al nombrar los tipos de notificación que quiere recibir. | El flujo termina sin resultado. Un cambio realizado mientras estaba desconectado no se reproduce. | Vuelve a escuchar con un ID de solicitud nuevo y luego vuelve a leer el registro del que dependes. | [Laboratorio de suscripciones](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Dime cómo va esta solicitud** | `notifications/progress` básico para el `progressToken` de la solicitud. | El flujo de respuesta de esa solicitud. | El cliente, al enviar un `progressToken`. El servidor decide si informa del progreso. | Se pierde la respuesta después de que se ejecutó la escritura. | Envía una solicitud nueva con un ID de solicitud nuevo y la **misma** clave de operación. | [Laboratorio de suscripciones](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Mantén separadas las dos capas:

- **Los mecanismos del protocolo** determinan qué solicitud, flujo o identificador usar a continuación.
  Una respuesta perdida no se puede reanudar: «Un flujo de respuesta interrumpido pierde la
  solicitud en curso; los clientes **DEBEN** volver a emitirla como una solicitud nueva con un
  ID de solicitud nuevo» ([registro de cambios](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes)).
  Para seguir recibiendo cambios después de que se interrumpa un flujo de escucha, abres uno nuevo,
  y un ID de tarea te permite volver a consultar el estado.
- **La recuperación local mediante sidecar** es una práctica de ingeniería: la clave de operación, la
  reclamación atómica, la reconciliación con el sistema de registro y detenerse cuando
  el resultado es desconocido. Solo esta capa evita que un reintento cree
  `T-0002`. Se ejecuta en tu código, independientemente de lo que haga el protocolo.

Los seguimientos que aparecen abajo provienen de ejecuciones reales de los laboratorios con transportes en memoria, así que
no muestran una interrupción real de la red. La
[lección sobre transmisión en tiempo real](../../05-AdvancedTopics/mcp-realtimestreaming/README.md#ask-again-later-tell-me-when-it-changes-or-tell-me-how-its-going)
muestra cada uno en su totalidad, con los comandos que los capturan y verifican.
Cada extracto muestra una línea por mensaje, con `->` para cliente a servidor, `<-`
para servidor a cliente, `XX` para una respuesta descartada por el relé de prueba y `#` para lo que
vio la aplicación cliente. Los extractos omiten `jsonrpc`, los metadatos de las solicitudes y
algunos campos de resultado; esa lección enumera todas las omisiones.

### Una confirmación de cancelación no es una reversión

De [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
donde `<taskId>` oculta un ID aleatorio:

```text
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
```

**Qué muestra:** el servidor confirmó la cancelación y la consulta siguiente aún
mostraba `working`. La
[especificación de Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation)
dice que el estado «**PUEDE** seguir siendo `working` (u otro estado no terminal)
después de la confirmación y **PUEDE** llegar finalmente a un estado terminal distinto de
`cancelled` si el trabajo finalizó antes de que la cancelación surtiera efecto». Si
ese trabajo fuera una escritura de ticket, igualmente tendrías que reconciliar.

### Un cambio que no se vio no se reproduce

De [subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
después de que se interrumpiera el flujo de escucha de la conexión `A` `listen-1`:

```text
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**Qué muestra:** el flujo nuevo tiene un ID nuevo y una confirmación nueva, pero
la escritura que se realizó mientras no había ningún flujo abierto solo aparece al leer.
Trata una notificación como una indicación para leer el sistema de registro, no como un registro
de cambios.

### Una respuesta perdida requiere la misma clave de operación

De [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
donde el relé de prueba descarta la respuesta a un `add_task` con clave:

```text
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**Qué muestra:** esta es la historia de `T-0001` en mensajes MCP reales. La escritura
se ejecutó antes de que se perdiera la respuesta. El reintento es una solicitud nueva (ID 4) con la misma
clave de operación, así que el servidor devuelve el resultado original en lugar de añadir una
segunda tarea. `-32001` es el código de tiempo de espera de la propia biblioteca SDK de Python, no un error de especificación.

## Ejecutar el ejercicio de inyección de fallos

El ejemplo usa dos archivos SQLite: uno representa el almacén de operaciones y el
otro representa el sistema externo de tickets. No hay ninguna transacción que abarque
ambos archivos. El fallo se inyecta después de que se confirma el ticket, pero antes de que el
sidecar registre la finalización.

El método directo de Python acepta `caller_id` como sustituto del contexto autenticado
del servidor. No añadas `caller_id` al esquema de entrada MCP controlado por el modelo.


Predice el resultado antes de ejecutar las pruebas:

| Ruta | Resultado después del reintento | Cantidad de tickets |
| --- | --- | --- |
| Reintento a ciegas | Crea `T-0002` después de perder la respuesta de `T-0001` | 2 |
| Reintento protegido | Busca y devuelve `T-0001` | 1 |

Instala Python 3.13 con su módulo estándar `sqlite3`. Desde la raíz del
repositorio, ejecuta:

```bash
cd 08-BestPractices/reliability-sidecars/python
python -m unittest discover -p "test_*.py" -v
```

En Windows, los mismos comandos funcionan en PowerShell; si es necesario, reemplaza
`python` por `py -3.13`. El comando termina con `Ran 6 tests` y `OK`.
Crea archivos SQLite temporales y los elimina después de las pruebas.

Si no se encuentra Python, instala Python 3.13 y vuelve a abrir la terminal. Si el
comando informa `No module named 'sqlite3'`, usa una instalación de Python que
incluya SQLite. Si no se encuentra ninguna prueba, comprueba que el directorio actual sea
`08-BestPractices/reliability-sidecars/python` y vuelve a ejecutar el comando.

Las seis pruebas muestran que:

1. un reintento a ciegas crea un duplicado;
2. la pérdida de respuesta más un reinicio recupera un ticket de una reclamación persistente;
3. un reintento verificado reutiliza el resultado guardado;
4. se rechazan una entrada modificada o evidencia externa conflictiva;
5. una reclamación existente sin evidencia externa se detiene de forma segura; y
6. las reclamaciones simultáneas admiten a un propietario sin hacer retroceder un resultado verificado.

Abre el ejemplo:

- [Implementación en Python](../../../../08-BestPractices/reliability-sidecars/python/reliability_sidecar.py)
- [Pruebas deterministas](../../../../08-BestPractices/reliability-sidecars/python/test_reliability_sidecar.py)

Sigue `test_guarded_retry_reconciles_after_response_loss` en el archivo de pruebas:
identifica dónde la primera llamada pierde su respuesta, dónde el sidecar reiniciado
reutiliza la clave y las aserciones del recuento de tickets y del estado final. Compáralo
con `test_naive_retry_repeats_a_committed_effect`. Luego explica por qué una clave nueva
para la misma acción anularía la protección.

Comprueba tu explicación: la primera llamada deja un registro persistente de `claimed`
después de crear el ticket. El sidecar reiniciado encuentra el ticket con la
misma clave, devuelve `T-0001` y registra `verified`; el recuento de tickets permanece
en uno. Una clave nueva identifica una operación distinta y no puede recuperar esa reclamación.

Ahora sigue `test_existing_claim_without_evidence_does_not_repeat_effect` y
`test_same_key_with_different_input_is_rejected`. Para cada uno, anota el
estado almacenado o la entrada modificada, la excepción que se genera y si se crea
un segundo ticket. Compara tus notas con las aserciones: una reclamación incierta
genera `OperationInProgress`, una entrada modificada genera `OperationKeyConflict`,
y ninguno de los dos casos justifica crear otro ticket. La prueba de conflicto también
comprueba que la evidencia externa no coincidente genera `ReconciliationConflict`.

Por último, bosqueja cómo tu propia operación de escritura podría buscar el registro
del destino mediante una clave de operación. Si el destino no puede establecer si
confirmó la acción, describe cómo comunicarás el resultado incierto a un
operador en lugar de hacer suposiciones.

El ejemplo omite intencionalmente las concesiones de reclamaciones obsoletas. Una política
de toma de control para producción necesita una concesión limitada, una transferencia atómica
de propiedad y otra comprobación externa antes de ejecutarse.

## Implementación opcional de la comunidad

Agent Enhancer Utilities es una implementación comunitaria de este
patrón a nivel de aplicación. Su planificador selecciona un enfoque de recuperación, mientras que su
punto de control registra los estados de reclamación y resultado incierto. La herramienta del dominio o el servidor MCP
sigue realizando y verificando la acción real. Este servicio no forma parte
de la especificación MCP y no es necesario para esta lección.

| Concepto de la lección | Componente de Agent Enhancer | Límite importante |
| --- | --- | --- |
| Plan de recuperación | `workflow-guard-planner` | No llama a la herramienta del dominio |
| Reclamación y recuperación | `workflow-checkpoint` | `external_proof` permanece `false` |
| Reproducción exacta del sidecar | `lab.invoke_tool` | Usa una clave de idempotencia separada |
| Verificar la acción real | Búsqueda/lectura de confirmación en el destino | El MCP del dominio es responsable |

Para reintentar exactamente una llamada del sidecar, `lab.invoke_tool` acepta una
`idempotency_key` externa. Esa clave identifica la invocación del sidecar; no es la
`operation_key` de negocio que se usa para el ticket.

El contrato público etiquetado y un ejemplo opcional en red están disponibles
aquí:

- [Contrato del Reliability Sidecar v1](https://github.com/artiehinz/Agent-Enhancer-Utilities/blob/v1.6.0/docs/RELIABILITY_SIDECAR_CONTRACT_V1.md)
- [Ejemplo de planificador y dominio simulado](https://github.com/artiehinz/Agent-Enhancer-Utilities/tree/v1.6.0/examples/reliability-sidecar)

Estos enlaces ilustran el patrón de aplicación. No afirman que el
servicio alojado cumpla con MCP `2026-07-28`, y el estado del punto de control nunca cuenta
como prueba externa del ticket.

## Lista de comprobación para producción

- [ ] Crea y guarda la clave de operación antes del primer intento externo.
- [ ] Vincula la clave con el llamante, la versión de la herramienta y el hash de entrada normalizada.
- [ ] Rechaza las entradas modificadas que usen una clave existente.
- [ ] Admite a un único propietario mediante una operación atómica en un almacén compartido.
- [ ] Reenvía la clave al proveedor posterior cuando admita idempotencia.
- [ ] Concilia los resultados inciertos antes de otra escritura.
- [ ] Conserva los resultados verificados y la evidencia durante todo el período de reintentos.
- [ ] Detén la operación para revisión cuando no sea posible determinar de forma segura el resultado externo.

## Resumen y próximos pasos

Un tiempo de espera deja desconocido el resultado de una escritura. Mantén estable la clave de operación,
verifica el registro del destino y detente si falta evidencia o hay
contradicciones. El ejemplo local demuestra la recuperación de la aplicación, no un
endpoint MCP ni una implementación completa para producción.

Anterior: [Prácticas recomendadas para el desarrollo de MCP](../README.md).
Siguiente: [Casos prácticos](../../09-CaseStudy/README.md).

## Referencias

- [Especificación MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28)
- [Guía de herramientas `2026-07-28` de MCP](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [Extensión Tasks de MCP](https://modelcontextprotocol.io/extensions/tasks/overview)
- [Suscripciones `2026-07-28` de MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
- [Cancelación `2026-07-28` de MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation)
- [Registro de cambios `2026-07-28` de MCP](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Especificación JSON-RPC 2.0](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->