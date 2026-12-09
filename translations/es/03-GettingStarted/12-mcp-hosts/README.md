# Configuración de clientes populares de host MCP

Esta lección se basa en la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Principiante; opcional. **Estimación de planificación:** 45–90 minutos, sin contar
la configuración. **Requisito previo:** [Tu primer servidor](../01-first-server/README.md).

**Ruta opcional:** Desde [tu primer servidor](../01-first-server/README.md);
luego vuelve a [la ruta de aprendizaje](../README.md#your-learning-path).

> [!NOTE]
> Los ejemplos HTTP en esta guía usan el transporte **Streamable HTTP**, servido en
> el endpoint `/mcp` del servidor (por ejemplo `http://localhost:8080/mcp`). El
> transporte HTTP+SSE anterior (`/sse` endpoint) fue desaprobado en la especificación MCP
> `2025-03-26`; úsalo solo para servidores heredados que aún no se han migrado.
> Los ejemplos `localhost` son solo locales. Los servidores remotos necesitan HTTPS y
> autenticación y autorización apropiadas.

Esta guía explica cómo configurar y usar servidores MCP con aplicaciones host de IA populares.
Cada host tiene su propio enfoque de configuración. Consulta su
documentación para comprobar el soporte de la revisión del protocolo del servidor y sus características.

## Lo que aprenderás

Identificar un host y sus clientes MCP, elegir una conexión local o HTTP, y
revisar los permisos que un servidor necesita antes de conectarse.

## ¿Qué es un host MCP?

Un **host MCP** es una aplicación de IA que crea un cliente MCP para cada
servidor con el que se conecta. El host es la interfaz que usas; los clientes
intercambian mensajes con los servidores, que proporcionan herramientas y datos.

```mermaid
flowchart LR
    User[👤 User] --> Host[🖥️ MCP Host]
    Host --> C1[MCP Client A] --> S1[MCP Server A]
    Host --> C2[MCP Client B] --> S2[MCP Server B]
    Host --> C3[MCP Client C] --> S3[MCP Server C]
    
    subgraph "Popular Hosts"
        H1[Claude Desktop]
        H2[VS Code]
        H3[Cursor]
        H4[Cline]
        H5[Windsurf]
    end
```

## Requisitos previos

- Un servidor MCP al que conectarse (ver [Módulo 3.1 - Primer servidor](../01-first-server/README.md))
- La aplicación host instalada en tu sistema
- Familiaridad básica con archivos de configuración JSON

---

## 1. Claude Desktop

**Claude Desktop** es la aplicación de escritorio oficial de Anthropic que admite MCP de forma nativa.

### Instalar Claude Desktop

1. Descarga Claude Desktop desde [claude.ai/download](https://claude.ai/download)
2. Instala e inicia sesión con tu cuenta de Anthropic

### Configurar Claude Desktop

Claude Desktop usa un archivo de configuración JSON para definir servidores MCP.
Las rutas y los nombres de servidor de ejemplo a continuación son marcadores; sustitúyelos por
los comandos de los servidores que hayas instalado. Revisa cada comando antes de ejecutarlo.

**Ubicación del archivo de configuración:**
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **Linux**: `~/.config/Claude/claude_desktop_config.json`

**Configuración de ejemplo:**

```json
{
  "mcpServers": {
    "calculator": {
      "command": "python",
      "args": ["-m", "mcp_calculator_server"],
      "env": {
        "PYTHONPATH": "/path/to/your/server"
      }
    },
    "weather": {
      "command": "node",
      "args": ["/path/to/weather-server/build/index.js"]
    },
    "memory": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"]
    }
  }
}
```

### Opciones de configuración

| Campo | Descripción | Ejemplo |
|-------|-------------|---------|
| `command` | El ejecutable a ejecutar | `"python"`, `"node"`, `"npx"` |
| `args` | Argumentos de línea de comandos | `["-m", "my_server"]` |
| `env` | Variables de entorno | `{"API_KEY": "xxx"}` |
| `cwd` | Directorio de trabajo | `"/path/to/server"` |

> **Servidores remotos:** `claude_desktop_config.json` inicia servidores locales (stdio)
> Para conectar Claude Desktop a un servidor Streamable HTTP remoto, abre
> **Configuración → Conectores → Agregar conector personalizado** y introduce la
> `https://.../mcp` URL. Consulta [Conectar a servidores MCP remotos](https://modelcontextprotocol.io/docs/develop/connect-remote-servers).

### Probar tu configuración

1. Guarda el archivo de configuración
2. Reinicia completamente Claude Desktop (sal y vuelve a abrir)
3. Abre una conversación nueva
4. Busca el ícono 🔌 que indica servidores conectados
5. Intenta pedirle a Claude que use una de tus herramientas

### Solución de problemas de Claude Desktop

**Servidor no aparece:**
- Comprueba la sintaxis del archivo de configuración con un validador de JSON
- Asegúrate de que la ruta del comando sea correcta
- Revisa los registros de Claude Desktop: Ayuda → Mostrar registros

**El servidor se bloquea al iniciar:**
- Prueba tu servidor manualmente en la terminal primero
- Verifica que las variables de entorno estén configuradas correctamente
- Asegúrate de que todas las dependencias estén instaladas

---

## 2. VS Code con GitHub Copilot

VS Code admite MCP a través de las extensiones GitHub Copilot Chat.

### Requisitos previos de VS Code

1. Tener instalado VS Code 1.99 o superior
2. Extensión GitHub Copilot instalada
3. Extensión GitHub Copilot Chat instalada

### Configurar VS Code

Para una nueva sesión de Copilot, sigue la [lección de VS Code](../04-vscode/README.md)
y utiliza la configuración nativa de Copilot. Los ejemplos a continuación usan el formato anterior
gestionado por el editor para el Local harness obsoleto; las entradas existentes elegibles
pueden ser reenviadas a Copilot. Consulta la [referencia de configuración](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
para los diferentes formatos y limitaciones.

**Configuración heredada de espacio de trabajo** (`.vscode/mcp.json`):

```json
{
  "servers": {
    "my-calculator": {
      "type": "stdio",
      "command": "python",
      "args": ["-m", "mcp_calculator_server"]
    },
    "my-remote-server": {
      "type": "http",
      "url": "http://localhost:8080/mcp"
    }
  }
}
```

Usa `"type": "http"` para servidores que usan el transporte Streamable HTTP, y `"type": "sse"` solo para servidores que aún usan el transporte HTTP+SSE heredado.

**Configuración heredada de usuario:** las entradas de usuario gestionadas por el editor usan el mismo
`servers` formato, por ejemplo:

```json
{
  "servers": {
    "memory": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"]
    }
  }
}
```

Consulta [Usar servidores MCP en VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) para todas las opciones.

### Usar MCP en VS Code

1. Abre una sesión de chat y selecciona **Copilot** como destino de la sesión.
2. Selecciona **Configurar herramientas** en la entrada del chat para ver las herramientas MCP y activarlas o desactivarlas
3. Usa lenguaje natural para invocar herramientas: "Calcula 25 * 48 usando la calculadora"

### Solución de problemas de VS Code

**Los servidores MCP no se cargan:**
- Revisa el panel Output → "MCP" para registros de errores
- Recarga la ventana: Ctrl+Shift+P → "Developer: Reload Window"
- Verifica que el servidor se ejecute de forma independiente primero

---

## 3. Cursor

**Cursor** es un editor de código centrado en IA con soporte MCP integrado.

### Instalar Cursor

1. Descarga Cursor desde [cursor.com](https://cursor.com)
2. Instala e inicia sesión

### Configurar Cursor

Cursor usa un formato de configuración similar al de Claude Desktop.

**Ubicación del archivo de configuración:**
- **macOS**: `~/.cursor/mcp.json`
- **Windows**: `%USERPROFILE%\.cursor\mcp.json`
- **Linux**: `~/.cursor/mcp.json`

**Configuración de ejemplo:**

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "/path/to/allowed/directory"]
    },
    "github": {
      "url": "https://api.githubcopilot.com/mcp/",
      "headers": {
        "Authorization": "Bearer ${env:GITHUB_PAT}"
      }
    }
  }
}
```

La entrada `github` usa el servidor MCP remoto oficial de GitHub ([github/github-mcp-server](https://github.com/github/github-mcp-server)); el paquete npm antiguo `@modelcontextprotocol/server-github` está archivado y sin mantenimiento. `${env:GITHUB_PAT}` lee un token de acceso personal de GitHub desde tu entorno, por lo que el token no se almacena en el archivo.

### Usar MCP en Cursor

1. Abre el chat de IA de Cursor (Ctrl+L / Cmd+L)
2. Las herramientas MCP aparecen automáticamente en las sugerencias
3. Pide a la IA que realice tareas usando los servidores conectados

---

## 4. Cline

**Cline** es un agente de codificación de código abierto que se ejecuta como una extensión de VS Code, un complemento de JetBrains y una herramienta de línea de comandos. Todos comparten el mismo soporte MCP. Las secciones siguientes usan la CLI.

### Instalar Cline

```bash
npm install -g cline
```

### Configurar Cline

Inicia sesión o configura primero un proveedor de modelo:

```bash
cline auth
```

Agrega servidores MCP con el asistente interactivo. Para un servidor stdio, todo lo que esté después de `--` es el comando y sus argumentos; los servidores remotos requieren un transporte y una URL:

```bash
# stdio server started by Cline
cline mcp install calculator -- python /path/to/server.py

# remote Streamable HTTP server
cline mcp install my-remote-server --transport http http://localhost:8080/mcp

# open the MCP settings wizard
cline mcp
```

El asistente necesita un terminal interactivo (TTY).

### Usar Cline

```bash
# Start an interactive session
cline -i

# Single task
cline "Calculate the square root of 144 using the calculator"
```

Consulta `cline --help` y [cline.bot](https://cline.bot) para todas las opciones.

---

## 5. Windsurf

**Windsurf** es otro editor de código potenciado por IA con soporte MCP.

### Configurar Windsurf

Windsurf ahora forma parte de Devin Desktop, y su configuración MCP ha cambiado. Los servidores MCP se configuran en un archivo `mcp_config.json`, ya sea para un proyecto (incluido en el repositorio) o para tu usuario. Las ubicaciones y el formato del archivo se describen en la [documentación MCP](https://docs.windsurf.com/windsurf/cascade/mcp). Admite los transportes stdio, Streamable HTTP y SSE.

---

## Comparación de tipos de transporte

Consulta la documentación actual del host para los transportes admitidos y las
versiones de protocolo. MCP define dos transportes estándar:

- **stdio** (entrada/salida estándar) conecta un host a un proceso local que inicia.
- **Streamable HTTP** puede conectar a un servidor local o remoto (punto final normalmente
  `/mcp`).

El HTTP+SSE heredado (`/sse`) está obsoleto. Algunos hosts aún lo aceptan para servidores más antiguos,
pero los nuevos servidores deberían usar Streamable HTTP.

---

## Solución de problemas común

### El servidor no se inicia

1. **Prueba el servidor manualmente primero:**
   ```bash
   # For Python
   python -m your_server_module
   
   # For Node.js
   node /path/to/server/index.js
   ```

2. **Comprueba la ruta del comando:**
   - Usa rutas absolutas cuando sea posible
   - Asegúrate de que el ejecutable esté en tu PATH

3. **Verifica las dependencias:**
   ```bash
   # Python
   pip list | grep mcp
   
   # Node.js
   npm list @modelcontextprotocol/server @modelcontextprotocol/client @modelcontextprotocol/core
   ```

### El servidor se conecta pero las herramientas no funcionan

1. **Revisa los registros del servidor** - La mayoría de los hosts tienen opciones de registro
2. **Verifica el registro de las herramientas** - Usa MCP Inspector para probar
3. **Comprueba los permisos** - Algunas herramientas necesitan acceso a archivos/red

### Variables de entorno no pasadas

- Algunos hosts sanitizan las variables de entorno
- Usa explícitamente el campo de configuración `env`
- Evita datos sensibles en los archivos de configuración (usa gestión de secretos)

---

## Mejores prácticas de seguridad

1. **Nunca incluyas claves de API** en archivos de configuración
2. **Usa variables de entorno** para datos sensibles
3. **Limita los permisos del servidor** a solo lo necesario
4. **Revisa el código del servidor** antes de otorgar acceso a tu sistema
5. **Usa listas de permitidos** para el acceso al sistema de archivos y a la red

## Verifica tu comprensión

¿Por qué revisar un servidor antes de añadirlo a un host? Las herramientas de un servidor pueden acceder
a archivos o redes usando permisos concedidos en tu máquina.

## Resumen

Un host MCP se conecta a cada servidor a través de un cliente. Elige un transporte
compatible con ambas partes y revisa los permisos del servidor antes de conectar.

---

## Próximos pasos

Vuelve a [la ruta de aprendizaje](../README.md#your-learning-path). Para material relacionado,
consulta [MCP Inspector](../13-mcp-inspector/README.md),
[tu primer servidor](../01-first-server/README.md), o
[temas avanzados](../../05-AdvancedTopics/README.md).

---

## Recursos adicionales

- [Documentación MCP de Claude Desktop](https://docs.anthropic.com/en/docs/claude-desktop/mcp)
- [Usar servidores MCP en VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)
- [Especificación MCP - Transportes](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/)
- [Documentación MCP de Cursor](https://cursor.com/docs/context/mcp)
- [Registro oficial de servidores MCP](https://github.com/modelcontextprotocol/servers)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->