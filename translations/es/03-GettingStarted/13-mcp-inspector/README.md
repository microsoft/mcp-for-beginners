# Depuración con MCP Inspector

Esta lección está dirigida a [la especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Principiante. **Estimación de tiempo:** 30–45 minutos, sin incluir la configuración.
**Requisito previo:** [Tu primer servidor](../01-first-server/README.md) y
[HTTP transmisible](../06-http-streaming/README.md).

**Recorrido:** [Anterior: HTTP transmisible](../06-http-streaming/README.md) |
[Siguiente: Seguridad de MCP](../../02-Security/README.md).

> [!NOTE]
> Los ejemplos de red de esta guía usan el transporte **HTTP transmisible**
> (`--transport http`) y el endpoint `/mcp` del servidor. El transporte HTTP+SSE
> anterior (endpoint `/sse`) quedó obsoleto en la especificación MCP `2025-03-26`; usa
> `--transport sse` solo para probar servidores heredados que aún no han migrado.

**MCP Inspector** es una herramienta de depuración esencial que te permite probar e investigar tus servidores MCP de forma interactiva, sin necesidad de una aplicación host de IA completa. Piensa en ella como «Postman para MCP»: ofrece una interfaz visual para enviar solicitudes, ver respuestas y entender cómo se comporta tu servidor.

## Qué aprenderás

Conectar Inspector a un servidor, inspeccionar sus herramientas y respuestas, y usar
los detalles de los errores para solucionar problemas con una solicitud.

## ¿Por qué usar MCP Inspector?

Al crear servidores MCP, a menudo te encontrarás con estos desafíos:

- **«¿Mi servidor está siquiera en ejecución?»** - Inspector muestra el estado de la conexión
- **«¿Mis herramientas están registradas correctamente?»** - Inspector enumera todas las herramientas disponibles
- **«¿Cuál es el formato de la respuesta?»** - Inspector muestra las respuestas JSON completas
- **«¿Por qué no funciona esta herramienta?»** - Inspector muestra mensajes de error detallados

## Requisitos previos

- Node.js 26.14.0 LTS (se usa para las comprobaciones de la línea de comandos)
- npm (incluido con Node.js)
- Un servidor MCP para probar (consulta [Módulo 3.1 - Primer servidor](../01-first-server/README.md))

## Instalación

Estos comandos requieren que Inspector 2.17.0 esté disponible en tu registro npm.
Si el registro no encuentra esa versión, usa las
[instrucciones para compilar desde el código fuente](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
como alternativa solo para CLI, en lugar de sustituirla por una versión anterior.

### Opción 1: Ejecutar con npx (recomendado para pruebas rápidas)

```bash
npx @modelcontextprotocol/inspector@2.17.0
```

### Opción 2: Instalar globalmente

```bash
npm install -g @modelcontextprotocol/inspector@2.17.0
mcp-inspector
```

### Opción 3: Añadir a tu proyecto

```bash
cd your-mcp-server-project
npm install --save-dev @modelcontextprotocol/inspector@2.17.0
```

Añade a `package.json`:
```json
{
  "scripts": {
    "inspector": "mcp-inspector"
  }
}
```

---

## Conectar con tu servidor

Selecciona la era del protocolo **modern** en la interfaz. Los comandos de CLI deben incluir
`--protocol-era modern`; el valor predeterminado para un destino ad hoc puede ser legacy.
La alternativa de compilación desde el código fuente mencionada arriba cubre la CLI, no la interfaz web.

Para ver un ejemplo local completo, sigue la
[guía de TypeScript para el primer servidor](../01-first-server/solution/typescript/README.md):
instálalo y compílalo, y luego usa su comando de CLI de Inspector para enumerar la herramienta `add`.
Los comandos de abajo usan rutas de servidor de ejemplo; sustitúyelas por rutas
de tu propio servidor.

### Servidores stdio (proceso local)

Para servidores que se comunican mediante entrada/salida estándar:

Inspector inicia el servidor con un entorno mínimo, por lo que las variables de shell
no se reenvían automáticamente. Usa `-e` solo para valores no confidenciales.
Para los servidores que requieren credenciales, usa un mecanismo seguro de credenciales
adecuado a tu entorno, en lugar de poner secretos en los argumentos.

```bash
# Python server
npx @modelcontextprotocol/inspector@2.17.0 python -m your_server_module

# Node.js server
npx @modelcontextprotocol/inspector@2.17.0 node ./build/index.js

# With a non-sensitive environment variable for the server (-e is repeatable)
npx @modelcontextprotocol/inspector@2.17.0 -e LOG_LEVEL=info python server.py
```

Los argumentos de los comandos pueden aparecer en las listas de procesos y en el historial del shell. No
pongas credenciales reales en la línea de comandos.

### Servidores HTTP transmisible (red)

Para servidores que se ejecutan como servicios HTTP:

1. Inicia primero tu servidor:
   ```bash
   python server.py  # Streamable HTTP endpoint at http://localhost:8080/mcp
   ```

2. Inicia Inspector y conéctate:
   ```bash
   # Streamable HTTP server
   npx @modelcontextprotocol/inspector@2.17.0 --transport http --server-url http://localhost:8080/mcp

   # Legacy HTTP+SSE server (only exposes /sse)
   npx @modelcontextprotocol/inspector@2.17.0 --transport sse --server-url http://localhost:8080/sse
   ```

---

## Descripción general de la interfaz de Inspector

El siguiente diagrama conceptual ilustra una sesión de Inspector; no es
una captura de pantalla exacta de la interfaz actual:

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

## Probar herramientas

### Enumerar las herramientas disponibles

Un esquema de entrada describe los parámetros que acepta una herramienta.

1. Haz clic en la pestaña **Tools**
2. Inspector llama automáticamente a `tools/list`
3. Verás todas las herramientas registradas con:
   - Nombre de la herramienta
   - Descripción
   - Esquema de entrada (parámetros)

### Invocar una herramienta

1. Selecciona una herramienta de la lista
2. Rellena los parámetros obligatorios en el formulario
3. Haz clic en **Run Tool**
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

### Depurar errores de herramientas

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

Códigos de error comunes:
| Código | Significado |
|------|---------|
| -32700 | Error de análisis (JSON no válido) |
| -32600 | Solicitud no válida |
| -32601 | Método no encontrado |
| -32602 | Parámetros no válidos |
| -32603 | Error interno |

---

## Probar recursos

### Enumerar recursos

Un URI identifica un recurso; su tipo MIME describe la clase de contenido que
devuelve, como `application/json`.

1. Haz clic en la pestaña **Resources**
2. Inspector llama a `resources/list`
3. Verás:
   - URI de recursos
   - Nombres y descripciones
   - Tipos MIME

### Leer un recurso

1. Selecciona un recurso
2. Haz clic en **Read Resource**
3. Consulta el contenido devuelto

**Resultado ilustrativo:** El recurso y su contenido serán distintos en tu servidor.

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

## Probar indicaciones

### Enumerar indicaciones

1. Haz clic en la pestaña **Prompts**
2. Inspector llama a `prompts/list`
3. Consulta las plantillas de indicaciones disponibles

### Obtener una indicación

1. Selecciona una indicación
2. Rellena los argumentos obligatorios
3. Haz clic en **Get Prompt**
4. Consulta los mensajes de indicación generados

---

## Análisis del registro de mensajes

El registro de mensajes muestra los mensajes del protocolo MCP. `2026-07-28` no tiene
un intercambio `initialize`, y no es necesario que haya una solicitud previa. Todo servidor DEBE
implementar `server/discover`; un cliente PUEDE llamarlo o PUEDE enviar primero
una solicitud ordinaria, porque cada solicitud incluye su propia versión y capacidades
en `_meta`.

Las dos transcripciones siguientes son **ejemplos de dos ordenamientos válidos**, no una regla
que siga Inspector ni ningún otro cliente. Están abreviadas: omiten los metadatos obligatorios
de las solicitudes y el contenido para facilitar la lectura. Usa el
[ejemplo HTTP manual completo](../08-testing/README.md#manual-testing) para ver solicitudes sin procesar.

**Ejemplo A: este cliente realiza primero el descubrimiento.**

```
14:32:01 → {"jsonrpc":"2.0","id":1,"method":"server/discover",...}
14:32:01 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","supportedVersions":["2026-07-28"],...}}
14:32:02 → {"jsonrpc":"2.0","id":2,"method":"tools/list",...}
14:32:02 ← {"jsonrpc":"2.0","id":2,"result":{"resultType":"complete","tools":[...],...}}
14:32:05 → {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add",...}}
14:32:05 ← {"jsonrpc":"2.0","id":3,"result":{"resultType":"complete","content":[...]}}
```

**Ejemplo B: este cliente omite el descubrimiento.** `tools/list` es la primera
solicitud moderna y tiene éxito:

```text
14:40:10 → {"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
14:40:10 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","tools":[...]}}
```

El paso `first-request-without-discovery` en la
[transcripción de conexión 3.17](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) comprueba
el ejemplo B con un servidor real. Ejecútalo con
`python 03-GettingStarted/17-stateless-core/test_transcript.py -- python 03-GettingStarted/17-stateless-core/solution/python/server.py`.

### Qué debes observar

- **Pares de solicitud/respuesta**: Cada `→` debería tener un `←` correspondiente
- **Mensajes de error**: Busca `"error"` en las respuestas
- **Temporización**: Los intervalos largos pueden indicar problemas de rendimiento
- **Versión del protocolo**: El `_meta` de cada solicitud declara una versión del `supportedVersions` del servidor; una versión no compatible devuelve el error `-32022`

---

## Integración con VS Code

Puedes ejecutar Inspector directamente desde VS Code:

### Usar launch.json

Abre el [ejemplo de primer servidor en TypeScript](../01-first-server/solution/typescript/README.md) compilado
@@ como espacio de trabajo de VS Code. Las siguientes configuraciones usan su
`build/index.js`; primero, compila el ejemplo.

Primero, genera un `MCP_INSPECTOR_API_TOKEN` aleatorio nuevo en el entorno
que se usa para iniciar VS Code. Por ejemplo, en un shell con Node.js disponible:

```sh
export MCP_INSPECTOR_API_TOKEN="$(node -e 'console.log(require("crypto").randomBytes(32).toString("hex"))')"
```

Inicia VS Code desde ese entorno para que sus tareas y la configuración de inicio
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
        "@modelcontextprotocol/inspector@2.17.0",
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

### Usar tareas

Añade a `.vscode/tasks.json`:

```json
{
  "version": "2.0.0",
  "tasks": [
    {
      "label": "Start MCP Inspector",
      "type": "shell",
      "command": "npx @modelcontextprotocol/inspector@2.17.0 node ${workspaceFolder}/build/index.js",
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
la ventana propia del navegador de Inspector; su `endsPattern` espera el mensaje de servicio web
listo. Mantén privados el token y la URL local.

---

## Situaciones comunes de depuración

### Situación 1: el servidor no se conecta

**Síntomas:** Inspector muestra «Desconectado» o se queda en «Conectando...»

**Lista de comprobación:**
1. ✅ ¿El comando del servidor es correcto?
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

### Situación 2: no aparecen herramientas

**Síntomas:** La pestaña Tools muestra una lista vacía

**Posibles causas:**
1. Las herramientas no se registraron durante la inicialización del servidor
2. El servidor se bloqueó después del inicio
3. El controlador `tools/list` devuelve una matriz vacía

**Pasos de depuración:**
1. Comprueba en el registro de mensajes la respuesta `tools/list`
2. Añade registros al código de registro de herramientas
3. Verifica que estén presentes los decoradores `@mcp.tool()` (Python)

### Situación 3: la herramienta devuelve un error

**Síntomas:** La llamada a la herramienta devuelve una respuesta de error

**Enfoque de depuración:**
1. Lee atentamente el mensaje de error
2. Comprueba que los tipos de los parámetros coincidan con el esquema
3. Añade try/catch con mensajes de error detallados
4. Comprueba los registros del servidor en busca de trazas de pila

**Ejemplo de manejo de errores mejorado:**

```python
from mcp.server.mcpserver.exceptions import ToolError

@mcp.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b
```

### Situación 4: el contenido del recurso está vacío

**Síntomas:** El recurso se devuelve, pero el contenido está vacío o es nulo

**Lista de comprobación:**
1. ✅ La ruta del archivo o el URI es correcto
2. ✅ El servidor tiene permiso para leer el recurso
3. ✅ El contenido del recurso se está devolviendo correctamente

---

## Funciones avanzadas de Inspector

### Encabezados personalizados (HTTP y SSE)

Estos comandos usan un token de ejemplo. Evita pasar credenciales reales en la
línea de comandos, donde otros procesos o el historial del shell podrían exponerlas.

```bash
# Web UI, preconfigured for an SSE server
npx @modelcontextprotocol/inspector@2.17.0 \
  --transport sse \
  --server-url http://localhost:8080/sse \
  --header "Authorization: Bearer your-token"

# CLI mode against a Streamable HTTP server
npx @modelcontextprotocol/inspector@2.17.0 --cli http://localhost:8080/mcp \
  --transport http \
  --header "Authorization: Bearer your-token" \
  --protocol-era modern \
  --method tools/list
```

### Trazas de pila para errores de Inspector

```bash
MCP_DEBUG=1 npx @modelcontextprotocol/inspector@2.17.0 python server.py
```

`MCP_DEBUG` (o `DEBUG`) hace que Inspector imprima trazas de pila completas cuando falla. Para ver qué está haciendo tu servidor, consulta su salida stderr, que Inspector muestra en la interfaz web, y los mensajes del panel del historial.

### Grabar sesiones

Inspector puede exportar registros de mensajes para analizarlos más adelante:
1. Haz clic en **Export Log** en el panel de mensajes
2. Guarda el archivo JSON
3. Antes de compartirlo, elimina del registro las credenciales, los tokens, los datos personales y otra
   información confidencial.

---

## Prácticas recomendadas

1. **Prueba pronto y con frecuencia** - Usa Inspector durante el desarrollo, no solo cuando algo falla
2. **Empieza con lo sencillo** - Prueba la conectividad básica antes de las llamadas complejas a herramientas
3. **Comprueba el esquema** - Muchos errores se deben a tipos de parámetros incompatibles
4. **Lee los mensajes de error** - Los errores de MCP suelen ser descriptivos
5. **Mantén Inspector abierto** - Ayuda a detectar problemas durante el desarrollo

---

## Resumen

Inspector te ayuda a descubrir y llamar las funciones del servidor, y a investigar
las respuestas. Usa el modo de protocolo moderno para los ejemplos de esta lección.

## Comprueba lo que has aprendido

1. ¿Qué muestra Inspector al enumerar las herramientas?
2. ¿Una llamada local satisfactoria a una herramienta demuestra que una implementación remota es segura?

La lista de herramientas describe las herramientas disponibles en el servidor. Una llamada satisfactoria ayuda
a comprobar el comportamiento, pero no demuestra que una implementación remota sea segura.

## Qué sigue

Continúa con [Seguridad de MCP](../../02-Security/README.md). Después, estudia
[autenticación simple](../11-simple-auth/README.md),
[OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md) y
[seguridad de Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
Luego, vuelve a [las pruebas](../08-testing/README.md) y
[la implementación](../09-deployment/README.md).

---

## Recursos adicionales

- [Repositorio de MCP Inspector en GitHub](https://github.com/modelcontextprotocol/inspector)
- [Especificación MCP - Mensajes del protocolo](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Especificación JSON-RPC 2.0](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->