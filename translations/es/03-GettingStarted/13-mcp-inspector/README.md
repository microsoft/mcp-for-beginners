# Depuración con MCP Inspector

Esta lección está dirigida a [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Principiante. **Tiempo estimado:** 30–45 minutos, sin contar la configuración.
**Requisito previo:** [Tu primer servidor](../01-first-server/README.md) y
[HTTP transmisible](../06-http-streaming/README.md).

**Recorrido:** [Anterior: HTTP transmisible](../06-http-streaming/README.md) |
[Siguiente: seguridad de MCP](../../02-Security/README.md).

> [!NOTE]
> Los ejemplos de red de esta guía usan el transporte **HTTP transmisible** y el
> (`--transport http`) del servidor `/mcp` El transporte HTTP+SSE anterior
> transporte (`/sse` punto de conexión) estaba obsoleto en la especificación MCP `2025-03-26`; usa
> `--transport sse` solo para probar servidores heredados que aún no se hayan migrado.

El **MCP Inspector** es una herramienta de depuración esencial que te permite probar y solucionar problemas de tus servidores MCP de forma interactiva, sin necesitar una aplicación anfitriona de IA completa. Piensa en ella como «Postman para MCP»: ofrece una interfaz visual para enviar solicitudes, ver respuestas y comprender cómo se comporta tu servidor.

## Qué aprenderás

Conectar Inspector a un servidor, inspeccionar sus herramientas y respuestas, y usar los detalles de
errores para solucionar problemas de una solicitud.

## ¿Por qué usar MCP Inspector?

Al crear servidores MCP, a menudo te encontrarás con estos problemas:

- **"¿Mi servidor está siquiera en ejecución?"** - Inspector muestra el estado de la conexión
- **"¿Están registradas correctamente mis herramientas?"** - Inspector muestra todas las herramientas disponibles
- **"¿Cuál es el formato de la respuesta?"** - Inspector muestra las respuestas JSON completas
- **"¿Por qué no funciona esta herramienta?"** - Inspector muestra mensajes de error detallados

## Requisitos previos

- Node.js 26.14.0 LTS (utilizado para comprobaciones en la línea de comandos)
- npm (se incluye con Node.js)
- Un servidor MCP para probar (consulta [Módulo 3.1 - Primer servidor](../01-first-server/README.md))

## Instalación

Inspector 2.17.0 está afectado por un [aviso de seguridad ascendente](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
Usa en su lugar la versión corregida 2.18.0.

Estos comandos requieren que Inspector 2.18.0 esté disponible en tu registro npm.
Si el registro no encuentra esa versión, usa las
[instrucciones para compilar desde el código fuente](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
como alternativa solo para la CLI, en lugar de sustituirla por una versión anterior.

### Opción 1: Ejecutar con npx (Recomendado para pruebas rápidas)

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

### Opción 2: Instalar globalmente

```bash
npm install -g @modelcontextprotocol/inspector@2.18.0
mcp-inspector
```

### Opción 3: Añadir al proyecto

```bash
cd your-mcp-server-project
npm install --save-dev @modelcontextprotocol/inspector@2.18.0
```

Añadir a `package.json`:
```json
{
  "scripts": {
    "inspector": "mcp-inspector"
  }
}
```

---

## Conexión con el servidor

Selecciona la era del protocolo **moderna** en la interfaz. Los comandos de la CLI deben incluir
`--protocol-era modern`; el valor predeterminado para un destino ad hoc puede ser heredado.
La alternativa de compilación desde el código fuente anterior cubre la CLI, no la interfaz web.

Para ver un ejemplo local completo, sigue la
[guía del primer servidor de TypeScript](../01-first-server/solution/typescript/README.md):
instálala y compílala; luego usa el comando de la CLI de Inspector para mostrar la `add`
herramienta. Los comandos siguientes usan rutas de servidor de ejemplo; sustitúyelas por las rutas
de tu propio servidor.

### Servidores stdio (Proceso local)

Para servidores que se comunican mediante la entrada estándar/y la salida estándar:

Inspector inicia el servidor con un entorno mínimo, por lo que las variables del shell
no se heredan automáticamente. Usa `-e` solo para valores no confidenciales.
Para servidores que requieren credenciales, utiliza un mecanismo seguro para gestionarlas
adecuado a tu entorno, en lugar de incluir secretos en los argumentos.

```bash
# Python server
npx @modelcontextprotocol/inspector@2.18.0 python -m your_server_module

# Node.js server
npx @modelcontextprotocol/inspector@2.18.0 node ./build/index.js

# With a non-sensitive environment variable for the server (-e is repeatable)
npx @modelcontextprotocol/inspector@2.18.0 -e LOG_LEVEL=info python server.py
```

Los argumentos de los comandos pueden aparecer en las listas de procesos y en el historial del shell. No
incluyas credenciales reales en la línea de comandos.

### Servidores HTTP transmisible (Red)

Para servidores que se ejecutan como servicios HTTP:

1. Inicia primero el servidor:
   ```bash
   python server.py  # Streamable HTTP endpoint at http://localhost:8080/mcp
   ```

2. Inicia Inspector y conéctate:
   ```bash
   # Streamable HTTP server
   npx @modelcontextprotocol/inspector@2.18.0 --transport http --server-url http://localhost:8080/mcp

   # Legacy HTTP+SSE server (only exposes /sse)
   npx @modelcontextprotocol/inspector@2.18.0 --transport sse --server-url http://localhost:8080/sse
   ```

---

## Descripción general de la interfaz de Inspector

El siguiente diagrama conceptual ilustra una sesión de Inspector; no es
una captura exacta de la interfaz actual:

```
┌─────────────────────────────────────────────────────────────┐
│  MCP Inspector                              [Connected ✅]   │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐         │
│  │   🔧 Tools  │  │ 📄 Resources│  │ 💬 Prompts  │         │
│  │    (3)      │  │    (2)      │  │    (1)      │         │
│  └─────────────┘  └─────────────┘  └─────────────┘         │
│                                                             │
│  ┌───────────────────────────────────────────────────────┐ │
│  │  📋 Message Log (example ordering)                    │ │
│  │  ─────────────────────────────────────────────────── │ │
│  │  → server/discover                                    │ │
│  │  ← supported versions and capabilities                │ │
│  │  → tools/list                                         │ │
│  │  ← tools (3 tools)                                    │ │
│  └───────────────────────────────────────────────────────┘ │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## Prueba de herramientas

### Listado de las herramientas disponibles

Un esquema de entrada describe los parámetros que acepta una herramienta.

1. Haz clic en la pestaña **Herramientas** de
2. Inspector llama automáticamente a `tools/list`
3. Verás todas las herramientas registradas con:
   - Nombre de la herramienta
   - Descripción
   - Esquema de entrada (parámetros)

### Invocación de una herramienta

1. Selecciona una herramienta de la lista
2. Completa los parámetros obligatorios del formulario
3. Haz clic en **Ejecutar herramienta**
4. Consulta la respuesta en el panel de resultados

**Ejemplo: probar una herramienta de calculadora**

Este es un resultado ilustrativo; el texto exacto depende del servidor.

```
Tool: add
Parameters:
  a: 25
  b: 17

Response:
{
  "content": [
    {
      "type": "text",
      "text": "42"
    }
  ]
}
```

### Depuración de errores de herramientas

Cuando falla una herramienta, Inspector muestra:

Lo siguiente es un error de protocolo ilustrativo. En cambio, algunos fallos de herramientas
devuelven un resultado de herramienta con `isError: true`.

```
Error Response:
{
  "error": {
    "code": -32602,
    "message": "Invalid params: 'b' is required"
  }
}
```

Códigos de error habituales:
| Código | Significado |
|------|---------|
| -32700 | Error de análisis (JSON no válido) |
| -32600 | Solicitud no válida |
| -32601 | Método no encontrado |
| -32602 | Parámetros no válidos |
| -32603 | Error interno |

---

## Prueba de recursos

### Listado de recursos

Un URI identifica un recurso; su tipo MIME describe el tipo de contenido que
devuelve, como `application/json`.

1. Haz clic en la pestaña **Recursos** de
2. Inspector llama a `resources/list`
3. Verás:
   - URI de recursos
   - Nombres y descripciones
   - Tipos MIME

### Lectura de un recurso

1. Selecciona un recurso
2. Haz clic en **Leer recurso**
3. Consulta el contenido devuelto

**Resultado ilustrativo:** El recurso y el contenido de tu servidor serán diferentes.

```
Resource: file:///config/settings.json
Content-Type: application/json

{
  "config": {
    "debug": true,
    "maxConnections": 10
  }
}
```

---

## Prueba de mensajes

### Listado de mensajes

1. Haz clic en la pestaña **Mensajes** de
2. Inspector llama a `prompts/list`
3. Consulta las plantillas de mensajes disponibles

### Obtención de un mensaje

1. Selecciona un mensaje
2. Completa los argumentos obligatorios
3. Haz clic en **Obtener mensaje**
4. Consulta los mensajes renderizados

---

## Análisis del registro de mensajes

El registro de mensajes muestra mensajes del protocolo MCP. `2026-07-28` no tiene ningún
`initialize` intercambio inicial, ni es necesario que una solicitud lo preceda. Todos los servidores DEBEN
implementarlo `server/discover`; un cliente PUEDE invocarlo o PUEDE enviar primero una solicitud
ordinaria, porque cada solicitud incluye su propia versión y sus capacidades
en `_meta`.

Las dos transcripciones siguientes son **ejemplos de dos secuencias válidas**, no una regla
que Inspector u otro cliente siga. Están abreviadas: omiten los metadatos obligatorios de la solicitud y el contenido
para facilitar la lectura. Usa el ejemplo HTTP manual completo
[manual de HTTP](../08-testing/README.md#manual-testing) para solicitudes sin procesar.

**Ejemplo A: este cliente realiza primero el descubrimiento.**

```
14:32:01 → {"jsonrpc":"2.0","id":1,"method":"server/discover",...}
14:32:01 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","supportedVersions":["2026-07-28"],...}}
14:32:02 → {"jsonrpc":"2.0","id":2,"method":"tools/list",...}
14:32:02 ← {"jsonrpc":"2.0","id":2,"result":{"resultType":"complete","tools":[...],...}}
14:32:05 → {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add",...}}
14:32:05 ← {"jsonrpc":"2.0","id":3,"result":{"resultType":"complete","content":[...]}}
```

**Ejemplo B: este cliente omite el descubrimiento.** `tools/list` es la primera solicitud moderna
y se completa correctamente:

```text
14:40:10 → {"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
14:40:10 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","tools":[...]}}
```

El `first-request-without-discovery` paso de la transcripción compartida
[de la conexión de la versión 3.17](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) comprueba
el ejemplo B con un servidor real. Ejecútalo con
`python 03-GettingStarted/17-stateless-core/test_transcript.py -- python 03-GettingStarted/17-stateless-core/solution/python/server.py`.

### Qué debes observar

- **Solicitud/pares de respuestas**: Cada `→` debe tener una coincidencia `←`
- **Mensajes de error**: Busca `"error"` en las respuestas
- **Temporización**: Las pausas largas pueden indicar problemas de rendimiento
- **Versión del protocolo**: El `_meta` de cada solicitud declara una versión del `supportedVersions`servidor; las versiones no compatibles devuelven un error `-32022`

---

## Integración con VS Code

Puedes ejecutar Inspector directamente desde VS Code:

### Uso de launch.json

Abre el ejemplo compilado de [primer servidor de TypeScript](../01-first-server/solution/typescript/README.md)
como espacio de trabajo de VS Code. Las siguientes configuraciones usan su
`build/index.js`; primero compila el ejemplo.

Primero, genera un valor aleatorio nuevo para `MCP_INSPECTOR_API_TOKEN` el entorno
que se usará para iniciar VS Code. Por ejemplo, en un shell con Node.js disponible:

```sh
export MCP_INSPECTOR_API_TOKEN="$(node -e 'console.log(require("crypto").randomBytes(32).toString("hex"))')"
```

Inicia VS Code desde ese entorno para que sus tareas y configuraciones de lanzamiento
hereden el mismo valor. No compartas el token.

Añade a `.vscode/launch.json`:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Debug with MCP Inspector",
      "type": "node",
      "request": "launch",
      "runtimeExecutable": "npx",
      "runtimeArgs": [
        "@modelcontextprotocol/inspector@2.18.0",
        "node",
        "${workspaceFolder}/build/index.js"
      ],
      "console": "integratedTerminal"
    },
    {
      "name": "Open MCP Inspector",
      "type": "chrome",
      "request": "launch",
      "url": "http://localhost:6274/?MCP_INSPECTOR_API_TOKEN=${env:MCP_INSPECTOR_API_TOKEN}",
      "preLaunchTask": "Start MCP Inspector"
    }
  ]
}
```

### Uso de tareas

Añade a `.vscode/tasks.json`:

```json
{
  "version": "2.0.0",
  "tasks": [
    {
      "label": "Start MCP Inspector",
      "type": "shell",
      "command": "npx @modelcontextprotocol/inspector@2.18.0 node ${workspaceFolder}/build/index.js",
      "options": {
        "env": {
          "MCP_INSPECTOR_API_TOKEN": "${env:MCP_INSPECTOR_API_TOKEN}",
          "MCP_AUTO_OPEN_ENABLED": "false"
        }
      },
      "isBackground": true,
      "problemMatcher": {
        "pattern": {
          "regexp": "^$"
        },
        "background": {
          "activeOnStart": true,
          "beginsPattern": "Starting MCP inspector",
          "endsPattern": "is up and running"
        }
      }
    }
  ]
}
```

La tarea y el navegador usan el mismo token proporcionado por el entorno. La tarea desactiva
la ventana del navegador propia de Inspector; su `endsPattern` espera a que el servicio web muestre el mensaje
de disponibilidad. Mantén la privacidad del token y de la URL local.

---

## Situaciones habituales de depuración

### Situación 1: el servidor no se conecta

**Síntomas:** Inspector muestra «Desconectado» o se queda bloqueado en «Conectando...»

**Lista de comprobación:**
1. ✅ ¿Es correcto el comando del servidor?
2. ✅ ¿Están instaladas todas las dependencias?
3. ✅ ¿La ruta del servidor es absoluta o relativa al directorio actual?
4. ✅ ¿Están definidas las variables de entorno necesarias?

**Pasos de depuración:**
```bash
# Test server manually first
python -c "import your_server_module; print('OK')"

# Start the server and check for import errors; stop it with Ctrl+C
python -m your_server_module

# Verify MCP SDK is installed
pip show mcp
```

### Situación 2: no aparecen las herramientas

**Síntomas:** La pestaña Herramientas muestra una lista vacía

**Causas posibles:**
1. Las herramientas no se registraron durante la inicialización del servidor
2. El servidor se bloqueó después del inicio
3. `tools/list` El controlador devuelve una matriz vacía

**Pasos de depuración:**
1. Comprueba si el registro de mensajes contiene la `tools/list` respuesta
2. Añade registros al código de registro de herramientas
3. Verifica que los `@mcp.tool()` decoradores estén presentes (Python)

### Situación 3: la herramienta devuelve un error

**Síntomas:** La llamada a la herramienta devuelve una respuesta de error

**Enfoque de depuración:**
1. Lee atentamente el mensaje de error
2. Comprueba que los tipos de parámetros coincidan con el esquema
3. Añade un bloque try/catch con mensajes de error detallados
4. Comprueba si hay seguimientos de pila en los registros del servidor

**Ejemplo de gestión de errores mejorada:**

```python
from mcp.server.mcpserver.exceptions import ToolError

@mcp.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b
```

### Situación 4: el contenido del recurso está vacío

**Síntomas:** El recurso se devuelve, pero su contenido está vacío o es nulo

**Lista de comprobación:**
1. ✅ La ruta del archivo o el URI son correctos
2. ✅ El servidor tiene permiso para leer el recurso
3. ✅ El contenido del recurso se devuelve correctamente

---

## Funciones avanzadas de Inspector

### Encabezados personalizados (HTTP y SSE)

Estos comandos usan un token de ejemplo. Evita pasar credenciales reales en la
línea de comandos, donde otros procesos o el historial del shell podrían exponerlas.

```bash
# Web UI, preconfigured for an SSE server
npx @modelcontextprotocol/inspector@2.18.0 \
  --transport sse \
  --server-url http://localhost:8080/sse \
  --header "Authorization: Bearer your-token"

# CLI mode against a Streamable HTTP server
npx @modelcontextprotocol/inspector@2.18.0 --cli http://localhost:8080/mcp \
  --transport http \
  --header "Authorization: Bearer your-token" \
  --protocol-era modern \
  --method tools/list
```

### Seguimientos de pila de errores de Inspector

```bash
MCP_DEBUG=1 npx @modelcontextprotocol/inspector@2.18.0 python server.py
```

`MCP_DEBUG` (o `DEBUG`) hace que Inspector imprima seguimientos de pila completos cuando falla. Para ver qué está haciendo tu servidor, consulta su salida stderr, que Inspector muestra en la interfaz web, y los mensajes del panel del historial.

### Grabación de sesiones

Inspector puede exportar registros de mensajes para analizarlos más adelante:
1. Haz clic en **Exportar registro** en el panel de mensajes
2. Guarda el archivo JSON
3. Antes de compartirlo, elimina las credenciales, los tokens, los datos personales y otra
   información confidencial del registro.

---

## Prácticas recomendadas

1. **Prueba pronto y con frecuencia** - Usa Inspector durante el desarrollo, no solo cuando algo falle
2. **Empieza con sencillez** - Prueba la conectividad básica antes de las llamadas complejas a herramientas
3. **Comprueba el esquema** - Muchos errores se deben a que los tipos de parámetros no coinciden
4. **Lee los mensajes de error** - Los errores de MCP suelen ser descriptivos
5. **Mantén Inspector abierto** - Te ayuda a detectar problemas mientras desarrollas

---

## Resumen

Inspector te ayuda a descubrir e invocar las funciones del servidor y a investigar
las respuestas. Usa el modo de protocolo moderno para los ejemplos de esta lección.

## Comprueba lo que has aprendido

1. ¿Qué muestra Inspector al enumerar las herramientas?
2. ¿Una llamada local correcta a una herramienta demuestra que una implementación remota es segura?

La lista de herramientas describe las herramientas disponibles en el servidor. Una llamada correcta ayuda
a comprobar el comportamiento, pero no demuestra que una implementación remota sea segura.

## Qué sigue

Continúa con [seguridad de MCP](../../02-Security/README.md). Después, realiza los ejercicios de
[autenticación sencilla](../11-simple-auth/README.md),
[OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md), y
[seguridad de Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
Después, vuelve a [las pruebas](../08-testing/README.md) y
[la implementación](../09-deployment/README.md).

---

## Recursos adicionales

- [Repositorio de MCP Inspector en GitHub](https://github.com/modelcontextprotocol/inspector)
- [Especificación MCP: mensajes del protocolo](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Especificación JSON-RPC 2.0](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->