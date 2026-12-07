# Servidor MCP con transporte stdio

Esta lección tiene como objetivo la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Principiante. **Estimación de planificación:** 45–90 minutos, sin incluir la configuración.
**Requisito previo:** [Tu primer servidor](../01-first-server/README.md).

**Recorrido:** [Anterior: VS Code](../04-vscode/README.md) |
[Siguiente: Streamable HTTP](../06-http-streaming/README.md).

Usa **stdio** cuando un cliente inicie un proceso de servidor local. Usa
**Streamable HTTP** para un servidor alojado por separado, con autenticación
y controles de seguridad HTTP. Ninguno de los transportes es universalmente más seguro
o más rápido; elige según los límites de tu implementación.

El transporte stdio lleva mensajes MCP a través de la entrada y salida estándar
del proceso hijo. El transporte HTTP+SSE heredado está obsoleto; eso no
significa que las respuestas SSE dentro de Streamable HTTP actual estén obsoletas.

## Descripción general

Esta lección explica cómo crear y usar servidores MCP con el transporte stdio.

## Objetivos de aprendizaje

Al finalizar esta lección, podrás:

- Crear un servidor MCP con el transporte stdio.
- Depurar un servidor MCP con Inspector.
- Usar un servidor MCP con Visual Studio Code.
- Elegir stdio para un proceso local administrado por un cliente y HTTP para un servidor alojado.


## Transporte stdio: cómo funciona

El transporte stdio es uno de los dos transportes estándar de la especificación MCP
`2026-07-28`. Así es como funciona:

- **Comunicación sencilla**: El servidor lee mensajes JSON-RPC desde la entrada estándar (`stdin`) y envía mensajes a la salida estándar (`stdout`).
- **Basado en procesos**: El cliente inicia el servidor MCP como un subproceso.
- **Formato de los mensajes**: Los mensajes son solicitudes, notificaciones o respuestas JSON-RPC individuales, delimitados por saltos de línea.
- **Registro**: El servidor PUEDE escribir cadenas UTF-8 en el error estándar (`stderr`) con fines de registro.

### Requisitos clave:
- Los mensajes DEBEN estar delimitados por saltos de línea y NO DEBEN contener saltos de línea incrustados
- El servidor NO DEBE escribir en `stdout` nada que no sea un mensaje MCP válido
- El cliente NO DEBE escribir en `stdin` del servidor nada que no sea un mensaje MCP válido

### TypeScript

El [ejemplo de TypeScript](#typescript-stdio-server-example) usa la entrada moderna
para servir en lugar de una conexión de protocolo de enlace heredada.

### Python

El [laboratorio de Python](#step-1-create-a-basic-stdio-server) crea un `MCPServer`
(llamado `FastMCP` en el SDK 1.x), registra herramientas con decoradores e inicia el
transporte stdio con `server.run(transport="stdio")`.

### .NET

Este fragmento configura el transporte; el ejemplo completo de abajo también
define la clase `Tools`.

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;

var builder = Host.CreateApplicationBuilder(args);

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithTools<Tools>();

// The console logger writes to stdout by default; stdout carries the JSON-RPC
// messages, so send all log output to stderr instead
builder.Logging.AddConsole(options => options.LogToStandardErrorThreshold = LogLevel.Trace);

var app = builder.Build();
await app.RunAsync();
```

A diferencia de los servidores que usan el transporte HTTP+SSE heredado, los servidores stdio:

- No requieren configurar un servidor web ni puntos de conexión HTTP
- El cliente los inicia como subprocesos
- Se comunican mediante flujos stdin/stdout
- Son más sencillos de implementar y depurar

## Ejercicio: Crear un servidor stdio

Para crear nuestro servidor, debemos tener en cuenta dos cosas:

- El cliente inicia el servidor como un subproceso y se comunica con él mediante stdin/stdout, por lo que no se necesitan un servidor web ni puntos de conexión HTTP.
- stdout está reservado para los mensajes JSON-RPC, así que todos los registros deben ir a stderr.

## Laboratorio: Crear un servidor MCP stdio sencillo

En este laboratorio, crea un servidor stdio local con herramientas que un cliente MCP pueda invocar.

### Requisitos previos

- Python 3.10 o posterior
- SDK de MCP para Python: `pip install "mcp[cli]>=2.3.0,<3"`
- Conocimientos básicos de programación asíncrona

## Diferencias clave con el enfoque SSE obsoleto

Aquí, el enfoque obsoleto se refiere al transporte HTTP+SSE heredado, no al
formato de respuesta SSE que usa Streamable HTTP.

**Transporte stdio (estándar actual):**

- Modelo sencillo de subprocesos: el cliente inicia el servidor como proceso hijo
- Comunicación mediante stdin/stdout con mensajes JSON-RPC
- No requiere configurar un servidor HTTP
- No hay ningún receptor de red para el proceso del servidor local
- Depuración y desarrollo más sencillos

**Transporte HTTP+SSE** (obsoleto desde
[MCP 2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- Requería un servidor HTTP con puntos de conexión SSE
- Configuración más compleja con infraestructura de servidor web
- Consideraciones de seguridad adicionales para los puntos de conexión HTTP
- Ahora se reemplazó por Streamable HTTP para escenarios basados en la web

### Crear un servidor con el transporte stdio

Para crear nuestro servidor stdio, debemos:

1. **Importar las bibliotecas necesarias** - Necesitamos los componentes del servidor MCP y el transporte stdio
2. **Crear una instancia del servidor** - Definir el servidor con sus capacidades
3. **Definir herramientas** - Añadir la funcionalidad que queremos exponer
4. **Configurar el transporte** - Configurar la comunicación stdio
5. **Ejecutar el servidor** - Iniciar el servidor y gestionar los mensajes

Construyámoslo paso a paso:

### Paso 1: Crear un servidor stdio básico

```python
import logging

from mcp.server import MCPServer

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create the server
server = MCPServer("example-stdio-server")

@server.tool()
def get_greeting(name: str) -> str:
    """Generate a personalized greeting"""
    return f"Hello, {name}! Welcome to MCP stdio server."

if __name__ == "__main__":
    # Run the server over the stdio transport
    server.run(transport="stdio")
```

### Paso 2: Añadir más herramientas

Añade estas funciones a `server.py` antes del bloque `if __name__ == "__main__"`
. De lo contrario, el servidor se inicia antes de que se registren.

```python
@server.tool()
def calculate_sum(a: int, b: int) -> int:
    """Calculate the sum of two numbers"""
    return a + b

@server.tool()
def calculate_product(a: int, b: int) -> int:
    """Calculate the product of two numbers"""
    return a * b

@server.tool()
def get_server_info() -> dict:
    """Get information about this MCP server"""
    return {
        "server_name": "example-stdio-server",
        "version": "1.0.0",
        "transport": "stdio",
        "capabilities": ["tools"]
    }
```

### Paso 3: Ejecutar el servidor

Guarda el código como `server.py` y ejecútalo desde la línea de comandos:

```bash
python server.py
```

El servidor se iniciará y esperará la entrada de stdin. Se comunica mediante mensajes JSON-RPC a través del transporte stdio.

### Paso 4: Probar con Inspector

Puedes probar tu servidor con MCP Inspector:

1. Inicia Inspector: `npx @modelcontextprotocol/inspector@2.17.0 python server.py`
2. Selecciona la era de protocolo **moderna** y conéctate a tu servidor
3. Prueba las herramientas que has creado

## Depurar tu servidor stdio

### Usar MCP Inspector

MCP Inspector es una herramienta valiosa para depurar y probar servidores MCP. Así puedes usarlo con tu servidor stdio:

1. **Ejecuta Inspector**:
   ```bash
   npx @modelcontextprotocol/inspector@2.17.0 python server.py
   ```

2. **Selecciona el modo de protocolo moderno y conéctate**, luego prueba tu servidor:
   - Consulta las capacidades del servidor
   - Prueba herramientas con distintos parámetros
   - Supervisa los mensajes JSON-RPC
   - Depura problemas de conexión

Si tu registro npm no ofrece Inspector 2.17.0, consulta la
[alternativa de compilación desde el código fuente de la CLI](../13-mcp-inspector/README.md#installation).

### Usar VS Code

Inspector inicia su propio proceso de servidor. Una sesión de depuración independiente de VS Code
inicia otro proceso, por lo que sus puntos de interrupción no observarán el servidor de Inspector.
Usa registros en stderr o adjunta un depurador al proceso iniciado por el
cliente.

### Consejos habituales para la depuración

- Usa `stderr` para registrar información: nunca escribas en `stdout`, ya que está reservado para los mensajes MCP
- Asegúrate de que todos los mensajes JSON-RPC estén delimitados por saltos de línea
- Prueba primero con herramientas sencillas antes de añadir funcionalidades complejas
- Usa Inspector para verificar los formatos de los mensajes

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## Conecta tu servidor stdio a Claude Desktop

Una vez que hayas creado tu servidor MCP stdio, puedes conectarlo a Claude Desktop
como un host independiente si su cliente MCP admite la versión de protocolo del servidor.
Para usar VS Code con Copilot, sigue la
[lección de VS Code](../04-vscode/README.md).

### Configuración

1. **Añade una entrada de servidor MCP** a `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows) o `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac). Crea el archivo si no existe y conserva las entradas existentes.
   Sustituye la ruta del ejemplo por la ruta absoluta a tu servidor:

   ```json
   {
     "mcpServers": {
       "example-stdio-server": {
         "command": "python",
         "args": ["path/to/your/server.py"]
       }
     }
   }
   ```

   Establece `command` como el ejecutable de Python del entorno en el que
   instalaste las dependencias del servidor. En las rutas de Windows, escapa las barras invertidas
   como `\\` en JSON.

2. **Reinicia Claude**: Cierra y vuelve a abrir Claude para cargar la nueva configuración del servidor.

3. **Prueba la conexión**: Inicia una conversación con Claude e intenta usar las herramientas de tu servidor:
   - "¿Puedes saludarme con la herramienta de saludo?"
   - "Calcula la suma de 15 y 27"
   - "¿Cuál es la información del servidor?"

### Ejemplo de servidor stdio de TypeScript

La [solución de TypeScript](solution/typescript/README.md) incluida en el repositorio implementa estas cuatro herramientas. Este es su punto de entrada completo:

```typescript
#!/usr/bin/env node
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "example-stdio-server", version: "1.0.0" });
  const numbers = z.object({
    a: z.number().describe("First number"),
    b: z.number().describe("Second number"),
  });
  server.registerTool("add", { description: "Add two numbers", inputSchema: numbers },
    async ({ a, b }) => ({ content: [{ type: "text", text: `${a} + ${b} = ${a + b}` }] }));
  server.registerTool("multiply", { description: "Multiply two numbers", inputSchema: numbers },
    async ({ a, b }) => ({ content: [{ type: "text", text: `${a} * ${b} = ${a * b}` }] }));
  server.registerTool("get_greeting", {
    description: "Generate a personalized greeting",
    inputSchema: z.object({ name: z.string() }),
  }, async ({ name }) => ({
    content: [{ type: "text", text: `Hello, ${name}! Welcome to the MCP stdio server.` }],
  }));
  server.registerTool("get_server_info", { description: "Get information about this server" }, async () => ({
    content: [{ type: "text", text: JSON.stringify({
      server_name: "example-stdio-server",
      version: "1.0.0",
      transport: "stdio",
      protocol: "2026-07-28",
    }) }],
  }));
  return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
console.error("MCP server serving modern stdio (2026-07-28)");
```

### Ejemplo de servidor stdio de .NET

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);

builder.Logging.AddConsole(options => options.LogToStandardErrorThreshold = LogLevel.Trace);

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithTools<Tools>();

var app = builder.Build();
await app.RunAsync();

[McpServerToolType]
public class Tools
{
    [McpServerTool, Description("Get a personalized greeting")]
    public string GetGreeting(string name)
    {
        return $"Hello, {name}! Welcome to MCP stdio server.";
    }

    [McpServerTool, Description("Calculate the sum of two numbers")]
    public int CalculateSum(int a, int b)
    {
        return a + b;
    }
}
```

## Resumen

En esta lección actualizada, aprendiste a:

- Crear servidores MCP locales con el **transporte stdio** actual
- Distinguir el transporte HTTP+SSE obsoleto de stdio y Streamable HTTP
- Crear herramientas que puedan invocar los clientes MCP
- Depurar tu servidor con MCP Inspector
- Integrar tu servidor stdio con VS Code y Claude

Stdio evita abrir un receptor HTTP para un proceso hijo local. No
sustituye la autorización, el diseño seguro de herramientas ni el transporte HTTP moderno para
implementaciones remotas.


## Ejercicio: Probar tu servidor stdio

Ahora que has creado tu servidor stdio, vamos a probarlo para asegurarnos de que funcione correctamente.

### Requisitos previos

1. Ten Node.js y npm disponibles para Inspector 2.17.0.
2. Guarda el código de tu servidor como `server.py`.

### Probar con Inspector

1. **Inicia Inspector con tu servidor**:
   ```bash
   npx @modelcontextprotocol/inspector@2.17.0 python server.py
   ```

2. **Abre la interfaz web**, selecciona el modo de protocolo moderno y conéctate.

3. **Prueba las herramientas**: 
   - Prueba la herramienta `get_greeting` con distintos nombres
   - Prueba la herramienta `calculate_sum` con varios números
   - Invoca la herramienta `get_server_info` para ver los metadatos del servidor

4. **Supervisa la comunicación**: Inspector muestra los mensajes JSON-RPC que se intercambian entre el cliente y el servidor.

### Qué deberías ver

Cuando tu servidor se inicie correctamente, deberías ver:
- Las capacidades del servidor enumeradas en Inspector
- Herramientas disponibles para probar
- Intercambios correctos de mensajes JSON-RPC
- Respuestas de las herramientas mostradas en la interfaz

### Problemas habituales y soluciones

**El servidor no se inicia:**
- Comprueba que todas las dependencias estén instaladas: `pip install "mcp[cli]>=2.3.0,<3"`
- Verifica la sintaxis y la indentación de Python
- Busca mensajes de error en la consola

**Las herramientas no aparecen:**
- Asegúrate de que los decoradores `@server.tool()` estén presentes
- Comprueba que las funciones de las herramientas estén definidas antes de `main()`
- Verifica que el servidor esté configurado correctamente

**Problemas de conexión:**
- Asegúrate de que el servidor esté usando correctamente el transporte stdio
- Comprueba que no haya otros procesos interfiriendo
- Verifica la sintaxis del comando de Inspector

## Tarea

Añade una herramienta local a tu servidor y pruébala con varias entradas. Si
decides llamar a una API externa, evita enviar datos confidenciales y trata su
respuesta como no confiable.
## Solución

[Solución](./solution/README.md) Aquí tienes una posible solución con código funcional.

## Conclusiones clave

Las conclusiones clave de este capítulo son las siguientes:

- El transporte stdio es el mecanismo recomendado para los servidores MCP locales.
- El transporte stdio permite una comunicación fluida entre servidores y clientes MCP mediante flujos estándar de entrada y salida.
- Puedes usar tanto Inspector como Visual Studio Code para utilizar servidores stdio directamente, lo que facilita la depuración y la integración.

## Comprueba tu comprensión

¿Dónde debe escribir los registros de diagnóstico un servidor stdio? Usa stderr; stdout lleva
los mensajes MCP al cliente.

## Ejemplos 

- [Calculadora de Java](../samples/java/calculator/README.md)
- [Calculadora de .NET](../../../../03-GettingStarted/samples/csharp)
- [Calculadora de JavaScript](../samples/javascript/README.md)
- [Calculadora de TypeScript](../samples/typescript/README.md)
- [Calculadora de Python](../../../../03-GettingStarted/samples/python) 

## Qué sigue

Ahora que has aprendido a crear servidores MCP con el transporte stdio, puedes explorar temas más avanzados:

- **Siguiente**: [Transmisión HTTP con MCP (Streamable HTTP)](../06-http-streaming/README.md) - Aprende sobre el otro mecanismo de transporte admitido para servidores remotos
- **Avanzado**: [Prácticas recomendadas de seguridad de MCP](../../02-Security/README.md) - Implementa seguridad en tus servidores MCP
- **Producción**: [Estrategias de implementación](../09-deployment/README.md) - Implementa tus servidores para su uso en producción

## Recursos adicionales

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [Especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - Especificación actual
- [Documentación del SDK de MCP](https://github.com/modelcontextprotocol) - Referencias del SDK para todos los lenguajes
- [Ejemplos de la comunidad](../../06-CommunityContributions/README.md) - Más ejemplos de servidores de la comunidad

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->