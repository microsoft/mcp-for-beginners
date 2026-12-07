# Tareas en C# (.NET)

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esta variante usa el paquete oficial
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
en lugar de escribir la extensión a mano. Lee primero la
[descripción general de la lección](../../README.md). La [solución en Python](../python/README.md)
es el laboratorio completo. Esta es una versión más pequeña. Muestra la habilitación explícita, el
identificador de tarea, el sondeo, la cancelación y cómo vincular cada tarea con quien la
creó.

## Requisitos previos

| Herramienta o paquete | Versión |
| --- | --- |
| SDK de .NET | 10.0.404 (destino `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks es una extensión, así que se distribuye en su propio paquete. El paquete
`ModelContextProtocol` principal no la incluye.

## Archivos

| Archivo | Función |
| --- | --- |
| `TasksReport.csproj` | El proyecto y sus versiones fijadas de los paquetes. |
| `ReportTools.cs` | La herramienta lenta `generate_report`. No sabe nada sobre tareas. |
| `OwnedTaskStore.cs` | Un contenedor `IMcpTaskStore` que vincula cada tarea con quien la creó. |
| `Program.cs` | El servidor stdio. `AddReportServer` registra la herramienta y llama a `WithTasks(store)`. |
| `SelfTest.cs` | Cinco comprobaciones de aceptación con el SDK real, ejecutadas con `--self-test`. |

## Ejecutar la autoprueba

En este directorio:

```powershell
dotnet run -- --self-test
```

El código de salida es `0` únicamente cuando todas las comprobaciones pasan. Este es el resultado esperado. Los ID de tarea
cambian en cada ejecución.

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

Las primeras cuatro comprobaciones conectan a dos usuarios, Alice y Bob, mediante flujos
en memoria. Cada usuario obtiene su propia instancia del servidor, pero ambos comparten un único almacén
de tareas, como dos usuarios que iniciaron sesión en una misma implementación. La última comprobación inicia este
programa como servidor stdio en un proceso secundario.

Cada cliente fija `McpClientOptions.ProtocolVersion` en `2026-07-28`, por lo que una
ejecución falla si el servidor solo admite una revisión anterior.
No vuelve a una versión anterior.

## Ejecutar el servidor

Sin `--self-test`, el programa es un servidor MCP stdio. Indica a un host MCP
que lo use:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

Los registros se envían a stderr, porque stdout transporta los mensajes JSON-RPC.

## Cómo funciona

El servidor habilita la extensión una sola vez:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` anuncia la extensión `io.modelcontextprotocol/tasks` y
proporciona `tasks/get`, `tasks/update` y `tasks/cancel`. De forma predeterminada, cualquier herramienta
puede ejecutarse como tarea. Una llamada se convierte en tarea solo cuando la solicitud lo indica:

- `CallToolAsync` no lo indica, así que el resultado se devuelve directamente con
  `resultType: "complete"`.
- `CallToolAsTaskAsync` añade la extensión a la solicitud. El servidor devuelve
  un `CreateTaskResult` con `resultType: "task"`, un ID de tarea y un intervalo de
  sondeo, y luego ejecuta la herramienta en segundo plano.
- `GetTaskAsync(taskId)` devuelve `working` hasta que la tarea alcanza
  `completed`, `failed` o `cancelled`. Espera `PollIntervalMs` entre llamadas.
- `CancelTaskAsync(taskId)` solo indica que quieres detener la tarea. Sigue
  sondeando para ver el estado final. Una tarea que ya terminó conserva su
  estado.

## Vincular tareas con quien las solicita

`InMemoryMcpTaskStore` no lleva un registro de quién creó una tarea. Por sí solo, cualquier
cliente que conozca el ID de una tarea puede leerla o cancelarla. `OwnedTaskStore`
envuelve el almacén compartido una vez por cada usuario:

- `CreateTaskAsync` registra al usuario como propietario.
- `GetTaskAsync` devuelve `null` si la tarea pertenece a otro usuario. Luego, el SDK
  responde `-32602 Unknown task`, el mismo error que devuelve para un ID inexistente, así
  nadie puede averiguar los ID de tarea de otros usuarios.
- `SetCancelledAsync` y `ResolveInputRequestsAsync` lanzan ese mismo error
  si la tarea pertenece a otro usuario.

La denegación de la cancelación debe **lanzar una excepción**. En el SDK 2.4.1, el controlador `tasks/cancel`
ignora el `bool` que devuelve `SetCancelledAsync`. Luego cancela el
trabajo en curso si se está ejecutando en la misma instancia del servidor, y siempre
confirma la solicitud. La comprobación `different caller denied` falla si el almacén ignora
al usuario o devuelve `false` en lugar de lanzar una excepción.

## Limitaciones

- **Almacén en memoria.** Las tareas no sobreviven a un reinicio. La
  [solución en Python](../python/README.md) muestra un almacén SQLite persistente que
  reanuda una tarea desde un proceso nuevo.
- **La identidad del usuario es una cadena fija.** stdio tiene un único usuario local, así que el
  servidor usa `local:stdio`. En HTTP, obtén al usuario de la entidad
  autenticada. Esa vinculación HTTP está **SIN VERIFICAR**: este ejemplo
  no la implementa ni la prueba.
- **Actualiza ambos paquetes a la vez.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 depende exactamente de `ModelContextProtocol` 2.4.1 (`[2.4.1]`), así que fija
  ambos en la misma versión. Lee las
  [notas de la versión](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  antes de actualizar.
- **Actualiza primero los clientes.** A partir de la versión 2.4.1, los resultados de Tasks siempre incluyen
  `ttlMs`, y una duración ilimitada se envía como `"ttlMs": null`. Los clientes de Tasks
  de la versión 2.4.0 no pueden leer ese `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  Este servidor establece `DefaultTimeToLive` en 15 minutos, así que envía un número.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->