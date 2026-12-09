# HTTP transmisible con Model Context Protocol (MCP)

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Principiante. **Estimación de planificación:** 45–90 minutos, sin contar la configuración.
**Requisito previo:** [El transporte stdio](../05-stdio-server/README.md) y
conocimientos básicos de HTTP.

**Recorrido:** [Anterior: transporte stdio](../05-stdio-server/README.md) |
[Siguiente: MCP Inspector](../13-mcp-inspector/README.md).

Esta lección presenta la transmisión en flujo con HTTP transmisible. Los ejemplos locales usan
HTTP en loopback; una implementación remota necesita HTTPS y controles de autorización
y de red adecuados. Explorarás los transportes, las notificaciones de progreso y
la migración desde el transporte HTTP+SSE anterior.

## Lo que aprenderás

- Elegir entre stdio y HTTP transmisible para una implementación.
- Explicar las notificaciones de progreso asociadas a una solicitud.
- Ejecutar un ejemplo HTTP local e identificar los controles necesarios para una implementación remota.

> [!NOTE]
> Las soluciones incluidas en el repositorio están dirigidas a la **especificación MCP `2026-07-28`**.
> Las solicitudes actuales de HTTP transmisible son solicitudes POST
> autocontenidas con los encabezados `MCP-Protocol-Version` y `Mcp-Method`, además de
> `Mcp-Name` cuando sea necesario. Consulta
> [Novedades de MCP: la especificación 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md)
> antes de usar estos ejemplos en una nueva implementación.

## Mecanismos de transporte y transmisión en flujo en MCP

Esta sección explora los distintos mecanismos de transporte disponibles en MCP y su función para habilitar capacidades de transmisión en flujo para la comunicación en tiempo real entre clientes y servidores.

### ¿Qué es un mecanismo de transporte?

Un mecanismo de transporte define cómo se intercambian datos entre el cliente y el servidor. MCP admite varios tipos de transporte para adaptarse a distintos entornos y requisitos:

- **stdio**: Entrada/salida estándar, adecuada para herramientas locales y basadas en CLI. Es sencilla, pero no es adecuada para la web ni la nube.
- **HTTP+SSE**: El transporte remoto heredado, obsoleto en MCP `2025-03-26`
    y reemplazado por HTTP transmisible. No lo uses en nuevas implementaciones.
- **HTTP transmisible**: Transporte moderno basado en HTTP con transmisión en flujo, compatible con notificaciones y con mejor escalabilidad. Recomendado para la mayoría de los escenarios de producción y en la nube.

### Tabla comparativa

Consulta la tabla comparativa siguiente para comprender las diferencias entre estos mecanismos de transporte:

| Transporte | Estado | Notificaciones | Uso habitual |
|---|---|---|---|
| stdio | Actual | Sí | Subprocesos locales |
| HTTP+SSE | Obsoleto | Sí | Implementaciones remotas heredadas |
| HTTP transmisible | Actual | Sí | Servidores remotos y en la nube |

> **Consejo:** Elegir el transporte adecuado afecta al rendimiento, la escalabilidad y la experiencia del usuario. Se recomienda **HTTP transmisible** para aplicaciones modernas, escalables y preparadas para la nube.

Los transportes estándar son stdio y HTTP transmisible. HTTP+SSE aparece solo en
ejemplos antiguos.

## Transmisión en flujo: conceptos y motivación

Comprender los conceptos fundamentales y las motivaciones detrás de la transmisión en flujo es esencial para implementar sistemas eficaces de comunicación en tiempo real.

**La transmisión en flujo** es una técnica de programación de redes que permite enviar y recibir datos en fragmentos pequeños y manejables, o como una secuencia de eventos, en lugar de esperar a que esté lista una respuesta completa. Esto resulta especialmente útil para:

- Archivos o conjuntos de datos grandes.
- Actualizaciones en tiempo real (p. ej., chats, barras de progreso).
- Cálculos de larga duración en los que se quiere mantener informado al usuario.

Esto es lo que debes saber sobre la transmisión en flujo, a grandes rasgos:

- Los datos se entregan progresivamente, no todos a la vez.
- El cliente puede procesar los datos a medida que llegan.
- Reduce la latencia percibida y mejora la experiencia del usuario.

### ¿Por qué usar la transmisión en flujo?

Estas son las razones para usar la transmisión en flujo:

- Los usuarios reciben información de inmediato, no solo al final
- Permite aplicaciones en tiempo real e interfaces de usuario ágiles
- Uso más eficiente de los recursos de red y de cómputo

### Ejemplo: transmisión en flujo con MCP actual y HTTP genérico

El ejemplo de Python usa MCP actual. La breve comparación con Java WebFlux
que aparece a continuación es HTTP genérico, **no es una implementación de MCP**: su endpoint GET
no implementa descubrimiento, herramientas ni metadatos de solicitud. Para implementaciones completas y actuales
de MCP en Java, usa la [guía de servidor y cliente](solution/java/README.md),
que informa del progreso durante una llamada a la herramienta `calculate`.

#### Python

**Servidor (Python, con la aplicación HTTP oficial de MCP):**

```python
"""Stateless MCP Streamable HTTP with request-scoped progress."""

import asyncio

from mcp.server import MCPServer
from mcp.server.mcpserver import Context
from mcp.server.transport_security import TransportSecuritySettings

mcp = MCPServer("File processing")
security = TransportSecuritySettings(
    enable_dns_rebinding_protection=True,
    allowed_hosts=["127.0.0.1:*", "localhost:*"],
    allowed_origins=["http://127.0.0.1:*", "http://localhost:*"],
)


@mcp.tool()
async def process_files(message: str, ctx: Context) -> dict[str, object]:
    """Simulate processing three files and stream increasing progress."""
    files = [f"file_{index}.txt" for index in range(1, 4)]
    for completed, name in enumerate(files, 1):
        await asyncio.sleep(0.05)
        await ctx.report_progress(completed, total=len(files), message=f"Processed {name}")
    return {"files": files, "message": message}


app = mcp.streamable_http_app(
    stateless_http=True, transport_security=security, host="127.0.0.1",
)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)
```

**Cliente (Python, con el cliente oficial de MCP):**

```python
"""Consume MCP progress on the POST response, without a legacy GET stream."""

import asyncio

from mcp import Client
from mcp.types import DiscoverResult


async def show_progress(progress: float, total: float | None, message: str | None) -> None:
    print(f"{progress}/{total}: {message}")


async def main() -> None:
    async with Client("http://127.0.0.1:8000/mcp", mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        result = await client.call_tool(
            "process_files", {"message": "hello"}, progress_callback=show_progress,
        )
        if result.is_error:
            raise RuntimeError(str(result.content))
        print(result.structured_content)


if __name__ == "__main__":
    asyncio.run(main())
```

El servidor envía tres notificaciones de progreso antes de devolver un resultado
completo de la herramienta. El SDK administra el flujo de respuesta POST y asocia el progreso
con la función de retorno de llamada de la llamada. No se necesita `requests` ni una dependencia de FastAPI.

#### Java

**Servidor (Java, con Spring Boot y eventos enviados por el servidor):**

```java
@RestController
public class CalculatorController {

    @GetMapping(value = "/calculate", produces = MediaType.TEXT_EVENT_STREAM_VALUE)
    public Flux<ServerSentEvent<String>> calculate(@RequestParam double a,
                                                   @RequestParam double b,
                                                   @RequestParam String op) {
        
        double result;
        switch (op) {
            case "add": result = a + b; break;
            case "sub": result = a - b; break;
            case "mul": result = a * b; break;
            case "div": result = b != 0 ? a / b : Double.NaN; break;
            default: result = Double.NaN;
        }

        return Flux.<ServerSentEvent<String>>just(
                    ServerSentEvent.<String>builder()
                        .event("info")
                        .data("Calculating: " + a + " " + op + " " + b)
                        .build(),
                    ServerSentEvent.<String>builder()
                        .event("result")
                        .data(String.valueOf(result))
                        .build()
                )
                .delayElements(Duration.ofSeconds(1));
    }
}
```

**Cliente (Java, con Spring WebFlux WebClient):**

```java
@SpringBootApplication
public class CalculatorClientApplication implements CommandLineRunner {

    private final WebClient client = WebClient.builder()
            .baseUrl("http://localhost:8080")
            .build();

    @Override
    public void run(String... args) {
        client.get()
                .uri(uriBuilder -> uriBuilder
                        .path("/calculate")
                        .queryParam("a", 7)
                        .queryParam("b", 5)
                        .queryParam("op", "mul")
                        .build())
                .accept(MediaType.TEXT_EVENT_STREAM)
                .retrieve()
                .bodyToFlux(String.class)
                .doOnNext(System.out::println)
                .blockLast();
    }
}
```

**Notas sobre la implementación en Java:**

- Usa la pila reactiva de Spring Boot con `Flux` para la transmisión en flujo
- `ServerSentEvent` proporciona transmisión de eventos estructurados con tipos de evento
- `WebClient` con `bodyToFlux()` permite consumir datos mediante transmisión reactiva
- `delayElements()` simula el tiempo de procesamiento entre eventos
- Los eventos pueden tener tipos (`info`, `result`) para facilitar su gestión por parte del cliente

### Comparación: transmisión clásica frente a transmisión de MCP

Las diferencias entre el funcionamiento de la transmisión «clásica» y el de MCP se pueden representar así:

| Característica         | Transmisión HTTP clásica        | Transmisión de MCP (notificaciones) |
|------------------------|-------------------------------|-------------------------------------|
| Respuesta principal    | Fragmentada                    | Única, al final                     |
| Actualizaciones de progreso | Se envían como fragmentos de datos | Se envían como notificaciones       |
| Requisitos del cliente | Debe procesar el flujo          | Función de retorno de llamada de progreso por llamada |
| Caso de uso            | Archivos grandes, flujos de tokens de IA | Progreso asociado a una solicitud  |

### Recomendaciones

Elige entre un endpoint HTTP genérico, como la comparación en Java `/calculate`,
y MCP según el contrato del cliente. Un endpoint genérico puede ser adecuado para
flujos de datos sencillos; las notificaciones de progreso de MCP ayudan a informar del estado de
las llamadas de herramientas de larga duración, manteniendo separado el resultado final.

## Transmisión en flujo en MCP

En MCP, la respuesta final de la herramienta sigue siendo un resultado JSON-RPC completo.
Mientras se procesa una solicitud, su flujo de respuesta puede incluir
mensajes `notifications/progress` asociados al token de progreso de esa solicitud.

### Cómo funciona

El resultado principal sigue enviándose como una única respuesta. Sin embargo, durante el procesamiento se pueden enviar notificaciones como mensajes separados y, de ese modo, actualizar al cliente en tiempo real. El cliente debe poder gestionar y mostrar estas notificaciones.

### Ejercicio: consumir el progreso asociado a una solicitud

Inicia el [servidor local de Python](./solution/python/README.md). Este cliente
usa la herramienta `process_files` incluida en el repositorio, en lugar de dar por hecho
que un servicio externo alojado admite la especificación actual. No salen datos del loopback.

Con CPython 3.13.17 y un entorno virtual activado, instala el SDK:

```sh
python -m pip install "mcp==2.3.0"
```

Guarda esto como `progress_client.py` y ejecuta `python progress_client.py`:

```python
"""Consume MCP progress on the POST response, without a legacy GET stream."""

import asyncio

from mcp import Client
from mcp.types import DiscoverResult


async def show_progress(progress: float, total: float | None, message: str | None) -> None:
    print(f"{progress}/{total}: {message}")


async def main() -> None:
    async with Client("http://127.0.0.1:8000/mcp", mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        result = await client.call_tool(
            "process_files", {"message": "hello"}, progress_callback=show_progress,
        )
        if result.is_error:
            raise RuntimeError(str(result.content))
        print(result.structured_content)


if __name__ == "__main__":
    asyncio.run(main())
```

Espera tres actualizaciones de progreso crecientes, seguidas del resultado completo del archivo.
El script comprueba `is_error` porque una herramienta puede fallar aunque HTTP tenga éxito.
El progreso pertenece a esta respuesta POST; no se necesita una sesión de protocolo persistente,
un flujo GET independiente ni un identificador de sesión.

## ¿Qué es una notificación?

Hemos dicho «notificación», ¿qué significa en el contexto de MCP?

Una notificación es un mensaje JSON-RPC que no tiene un `id` y no
recibe respuesta. MCP usa notificaciones para el progreso, la cancelación y
otros eventos unidireccionales.

MCP `2026-07-28` no tiene un protocolo de enlace de inicialización ni
`notifications/initialized`. El SDK envía los metadatos de solicitud de forma independiente
en cada operación.

Una notificación tiene el siguiente aspecto como mensaje JSON:

```json
{
  "jsonrpc": "2.0",
  "method": "notifications/progress",
  "params": {
    "progressToken": "request-42",
    "progress": 1,
    "total": 3,
    "message": "Processed file 1"
  }
}
```

El cliente proporciona el token de progreso en los metadatos de la solicitud inicial.
Usa las funciones de retorno de llamada de progreso del SDK en lugar de crear tokens manualmente.
El progreso no es un canal fuera de banda: pertenece a la solicitud activa.
Para los diagnósticos, usa stderr con stdio o herramientas de observabilidad estructurada como
OpenTelemetry, no la función de registro del protocolo, que está obsoleta.

## Implementación de notificaciones en MCP

Para implementar notificaciones en MCP, debes configurar tanto el lado del servidor como el del cliente para gestionar actualizaciones en tiempo real. Esto permite que tu aplicación proporcione información inmediata a los usuarios durante operaciones de larga duración.

### Lado del servidor: envío de notificaciones

Empecemos por el lado del servidor. En MCP, defines herramientas que pueden enviar notificaciones mientras procesan solicitudes. El servidor usa el objeto de contexto (normalmente `ctx`) para enviar mensajes al cliente.

#### Python

```python
from mcp.server.mcpserver import Context

@mcp.tool()
async def process_files(message: str, ctx: Context) -> dict[str, object]:
    """Simulate processing three files and stream increasing progress."""
    files = [f"file_{index}.txt" for index in range(1, 4)]
    for completed, name in enumerate(files, 1):
        await asyncio.sleep(0.05)
        await ctx.report_progress(completed, total=len(files), message=f"Processed {name}")
    return {"files": files, "message": message}
```

La herramienta `process_files` informa del progreso mientras procesa archivos.
`ctx.report_progress(...)` envía `notifications/progress`; no usa
la función de retorno de llamada de registro obsoleta.

Mantén habilitada la transmisión en flujo de la respuesta HTTP para el progreso y proporciona un
`progress_callback` al llamar a la herramienta. El servidor incluido en el repositorio se ejecuta así:

```python
# app was built with stateless_http=True and Host/Origin checks.
import uvicorn
uvicorn.run(app, host="127.0.0.1", port=8000)
```

#### .NET

```csharp
using System.ComponentModel;
using ModelContextProtocol;
using ModelContextProtocol.Server;

[McpServerToolType]
public sealed class FileTools
{
    [McpServerTool, Description("A tool that sends progress notifications")]
    public static async Task<string> ProcessFiles(
        string message,
        IProgress<ProgressNotificationValue> progress,
        CancellationToken cancellationToken)
    {
        for (int i = 1; i <= 3; i++)
        {
            progress.Report(new ProgressNotificationValue
            {
                Progress = i,
                Total = 3,
                Message = $"Processing file {i}/3..."
            });
            await Task.Delay(500, cancellationToken);
        }

        return $"Done: {message}";
    }
}
```

En este ejemplo de .NET, la herramienta `ProcessFiles` está marcada con el atributo `[McpServerTool]` y envía tres notificaciones de progreso al cliente mientras procesa cada archivo. El SDK inyecta automáticamente el parámetro `IProgress<ProgressNotificationValue>` (no aparece en el esquema de entrada de la herramienta), y cada llamada a `progress.Report(...)` envía un mensaje `notifications/progress` al cliente.

Para habilitar las notificaciones en tu servidor MCP de .NET, asegúrate de usar el transporte HTTP transmisible del paquete `ModelContextProtocol.AspNetCore`:

```csharp
var builder = WebApplication.CreateBuilder(args);
builder.Configuration["AllowedHosts"] = "localhost;127.0.0.1;[::1]";
builder.WebHost.UseUrls("http://127.0.0.1:5000");

builder.Services
    .AddMcpServer()
    .WithHttpTransport(options => options.Stateless = true)
    .WithTools<FileTools>();

var app = builder.Build();
app.Use(async (context, next) =>
{
    var origin = context.Request.Headers.Origin;
    if (origin.Count > 0 &&
        (origin.Count != 1 || !string.Equals(origin[0],
            $"{context.Request.Scheme}://{context.Request.Host}", StringComparison.OrdinalIgnoreCase)))
    {
        context.Response.StatusCode = StatusCodes.Status403Forbidden;
        return;
    }
    await next(context);
});
app.MapMcp("/mcp");
app.Run();
```

### Lado del cliente: recepción de notificaciones

El cliente debe implementar un gestor de mensajes para procesar y mostrar las notificaciones a medida que llegan.

#### Python

En el [cliente del ejercicio](#exercise-consume-request-scoped-progress),
`show_progress` gestiona el progreso de la llamada. El descubrimiento explícito por cable instala
las capacidades del servidor antes de `call_tool`; el SDK asocia las actualizaciones con
la solicitud inicial.

#### .NET

```csharp
using ModelContextProtocol;
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;

var transport = new HttpClientTransport(new()
{
    Endpoint = new Uri("http://127.0.0.1:5000/mcp")
});

await using var client = await McpClient.CreateAsync(transport,
    new McpClientOptions { ProtocolVersion = "2026-07-28" });

// Handle progress notifications as they arrive
var progress = new Progress<ProgressNotificationValue>(p =>
    Console.WriteLine($"NOTIFICATION: {p.Progress}/{p.Total} {p.Message}"));

var result = await client.CallToolAsync(
    "process_files",
    new Dictionary<string, object?> { ["message"] = "hello" },
    progress);

Console.WriteLine(result.Content.OfType<TextContentBlock>().First().Text);
```

En este ejemplo de .NET, el cliente pasa un gestor `IProgress<ProgressNotificationValue>`
a `CallToolAsync`. El SDK adjunta un token de progreso a la solicitud
y dirige los mensajes `notifications/progress` correspondientes a ese gestor.
La planificación de las funciones de retorno de llamada puede afectar al momento en que aparece la salida. Para otros tipos de notificaciones,
puedes registrar un gestor con `client.RegisterNotificationHandler(...)`.

Para HTTP transmisible, mantén habilitada la transmisión en flujo de la respuesta y proporciona una
función de retorno de llamada de progreso en la solicitud. Stdio también admite notificaciones.

## Notificaciones de progreso y escenarios

Esta sección explica el concepto de las notificaciones de progreso en MCP, por qué son importantes y cómo implementarlas con HTTP transmisible. También encontrarás una tarea práctica para reforzar lo aprendido.

Las notificaciones de progreso son mensajes en tiempo real que el servidor envía al cliente durante operaciones de larga duración. En lugar de esperar a que termine todo el proceso, el servidor mantiene al cliente informado del estado actual. Esto mejora la transparencia y la experiencia del usuario, y facilita la depuración.

**Ejemplo:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### Cómo implementar notificaciones de progreso

Así puedes implementar notificaciones de progreso en MCP:

- **En el servidor:** Usa `ctx.report_progress(progress, total, message)` a medida que
  se procesa cada elemento, antes de devolver el resultado final.
- **En el cliente:** Implementa un gestor de mensajes que escuche y muestre las notificaciones a medida que llegan. Este gestor distingue entre las notificaciones y el resultado final.

El [ejercicio](#exercise-consume-request-scoped-progress) incluye un cliente Python completo
y un enlace a su servidor.

## Consideraciones de seguridad

La seguridad debe ser una prioridad al implementar cualquier servidor, especialmente al usar transportes basados en HTTP como HTTP transmisible en MCP.

Al implementar servidores MCP con transportes basados en HTTP, la seguridad se convierte en una preocupación fundamental que exige prestar atención a múltiples vectores de ataque y mecanismos de protección.

### Descripción general

La seguridad es fundamental al exponer servidores MCP mediante HTTP. HTTP transmisible introduce nuevas superficies de ataque y requiere una configuración cuidadosa.

Estas son algunas consideraciones clave de seguridad:

- **Validación de Host y Origin**: Valida el host HTTP y cualquier encabezado `Origin`
  que exija el transporte para ayudar a defenderse contra el reenlace de DNS.
  Las comprobaciones de Origin no son autenticación; los clientes que no son navegadores pueden omitir el encabezado.
- **Vinculación a loopback**: Para el desarrollo local, vincula el servidor a una dirección loopback
  como `127.0.0.1` en lugar de a una interfaz pública.
- **Autenticación**: Implementa autenticación (p. ej., claves de API, OAuth) en las implementaciones de producción.
- **CORS**: Configura políticas de uso compartido de recursos entre orígenes (CORS) para restringir el acceso.
- **HTTPS**: Usa HTTPS en producción para cifrar el tráfico.

### Prácticas recomendadas

Además, estas son algunas prácticas recomendadas que debes seguir al implementar seguridad en tu servidor MCP de transmisión en flujo:

- Nunca confíes en solicitudes entrantes sin validarlas.
- Supervisa el acceso y los errores sin registrar credenciales ni entradas sensibles.
- Actualiza las dependencias periódicamente para corregir vulnerabilidades de seguridad.

### Desafíos

Te enfrentarás a algunos desafíos al implementar seguridad en servidores MCP de transmisión en flujo:

- Equilibrar la seguridad con la facilidad de desarrollo
- Garantizar la compatibilidad con diversos entornos de cliente

## Migración de SSE a HTTP transmisible

Para las aplicaciones que usan el transporte HTTP+SSE heredado, migra a Streamable
HTTP. Server-Sent Events (SSE) sigue siendo un formato de respuesta dentro de Streamable HTTP.

### ¿Por qué actualizar?

Usa Streamable HTTP moderno para los servidores MCP remotos. SSE aún puede codificar
el progreso en una respuesta POST; no es motivo para conservar el transporte HTTP+SSE
independiente obsoleto ni una sesión de protocolo.

### Pasos de migración

Así es como puedes migrar de HTTP+SSE a Streamable HTTP:

- **Actualiza el servidor** a la aplicación HTTP sin estado que se muestra en la solución incluida.
- **Fija la versión del cliente** en `2026-07-28` y detecta explícitamente las capacidades reales.
- **Adjunta una devolución de llamada de progreso** a cada llamada de herramienta de larga duración.
- **Prueba el contrato de comunicación**: metadatos de solicitud, encabezados de enrutamiento, resultados completos,
  errores de versión no compatible y comprobaciones de Host/Origin.

### Mantener la compatibilidad

Estos ejemplos rechazan la negociación heredada en lugar de degradarse silenciosamente.
Migra los clientes y los servidores a la vez. Si se requiere un punto de conexión
de compatibilidad independiente para producción, aíslalo y documenta su retirada; no forma parte
de estos ejemplos basados en la especificación actual.

### Desafíos

Asegúrate de abordar los siguientes desafíos durante la migración:

- Asegurarte de que todos los clientes estén actualizados
- Gestionar las diferencias en la entrega de notificaciones

### Tarea: Crea tu propia aplicación MCP de streaming

**Escenario:**
Crea un servidor y un cliente MCP en los que el servidor procese una lista de elementos (por ejemplo, archivos o documentos) y envíe una notificación por cada elemento procesado. El cliente debe mostrar cada notificación a medida que llega.

**Pasos:**

1. Implementa una herramienta del servidor que procese una lista y envíe notificaciones por cada elemento.
2. Implementa un cliente con una devolución de llamada de progreso por llamada para mostrar las actualizaciones.
3. Prueba tu implementación ejecutando tanto el servidor como el cliente y observa las notificaciones.

[Solución](./solution/README.md)

## Resumen

Streamable HTTP envía solicitudes autocontenidas y puede devolver notificaciones
de progreso mientras se procesa una solicitud. Los ejemplos locales de loopback necesitan
controles de seguridad adicionales antes de implementarse de forma remota.

## Comprueba lo que has aprendido

¿Dónde llegan las notificaciones de progreso asociadas a una solicitud? En el flujo de respuesta
de la solicitud que las produjo, antes de su respuesta final.

## Lecturas adicionales y próximos pasos

Para continuar tu recorrido con el streaming de MCP y ampliar tus conocimientos, esta sección ofrece recursos adicionales y próximos pasos sugeridos para crear aplicaciones más avanzadas.

### Lecturas adicionales

- [Microsoft: Leer flujos de respuesta HTTP en .NET](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: Server-Sent Events (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: CORS en ASP.NET Core](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: solicitudes de streaming](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### ¿Qué sigue?

- Intenta crear herramientas MCP más avanzadas que usen streaming para análisis en tiempo real, chat o edición colaborativa.
- Explora la integración del streaming de MCP con frameworks de frontend (React, Vue, etc.) para actualizaciones de la interfaz en directo.
- A continuación: [Depuración con MCP Inspector](../13-mcp-inspector/README.md).
- Opcional: [Usar Microsoft Foundry Toolkit](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->