# Uso avanzado del servidor

Esta lección se basa en la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Avanzado; opcional. **Estimación de planificación:** 60–120 minutos, sin incluir
la configuración. **Requisito previo:** Crear y probar un servidor siguiendo la
[ruta de aprendizaje básica](../README.md#your-learning-path).

**Ruta opcional:** Desde [la ruta de aprendizaje](../README.md#your-learning-path);
después, vuelve a ella o explora la
[obtención de información con MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Lo que aprenderás

Compara el registro de alto nivel con los controladores de bajo nivel y valida los
argumentos de las herramientas usando Pydantic o Zod.

Los fragmentos de código siguientes ilustran partes individuales de la implementación.
Para obtener una configuración completa y ejemplos ejecutables, elige la
[guía de Python o TypeScript](./code/README.md).

El SDK de MCP expone dos tipos diferentes de servidores: el servidor normal y el servidor de bajo nivel. Normalmente, usarías el servidor habitual para añadirle funcionalidades. Sin embargo, en algunos casos, querrás recurrir al servidor de bajo nivel, por ejemplo:

- Mejor arquitectura. Es posible crear una arquitectura limpia tanto con el servidor habitual como con uno de bajo nivel, pero se puede argumentar que resulta un poco más fácil con un servidor de bajo nivel.
- Control del protocolo. Un servidor de bajo nivel expone directamente
  controladores de solicitudes tipados. Para las llamadas al modelo propiedad
  del cliente, usa los [clientes LLM de proveedor directo](../03-llm-client/README.md), no
  Sampling, que está obsoleto. Para entradas de usuario no sensibles, usa la
  [obtención de información con MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Servidor habitual frente a servidor de bajo nivel

Así es como se ve la creación de un servidor MCP con el servidor habitual

**Python**

```python
from mcp.server import MCPServer

mcp = MCPServer("Demo")

# Add an addition tool

@mcp.tool()

def add(a: int, b: int) -> int:

    """Add two numbers"""

    return a + b
```

**TypeScript**

```typescript
import { McpServer } from "@modelcontextprotocol/server";
import { z } from "zod";
const server = new McpServer({ name: "demo-server", version: "1.0.0" });
server.registerTool("add", { inputSchema: z.object({ a: z.number(), b: z.number() }) }, async ({ a, b }) => ({ content: [{ type: "text", text: String(a + b) }] }));
```

La idea es que añades explícitamente cada herramienta, recurso o mensaje que quieres que tenga el servidor. No tiene nada de malo.  

### Enfoque con servidor de bajo nivel

Con el enfoque de bajo nivel, gestionas directamente los métodos del protocolo. Para las
herramientas de este ejemplo, define dos controladores:

- Enumerar todas las herramientas. Una función se encargaría de todas las solicitudes para enumerar herramientas.
- Gestionar las llamadas a todas las herramientas. Aquí también, solo hay una función que gestiona las llamadas a las herramientas.

Parece que podría requerir menos trabajo, ¿verdad? Así que, en vez de registrar una herramienta, solo tengo que asegurarme de que aparezca al enumerar todas las herramientas y de que se llame cuando llegue una solicitud para llamar a una herramienta. 

Veamos cómo queda ahora el código:

**Python:** En SDK 2.x (`mcp>=2.3.0,<3`), pasa controladores asíncronos al
constructor `Server`. Cada uno recibe un contexto de solicitud y parámetros tipados,
y devuelve un objeto de resultado completo. El ejercicio muestra
[el controlador de enumeración](#-3--handle-tool-listing).

El [controlador de enumeración de TypeScript](#-3--handle-tool-listing) aparece en el mismo
ejercicio.

Estos controladores devuelven definiciones de herramientas. Cada herramienta tiene un nombre y un
esquema de entrada; el ejercicio de Python también incluye una descripción. Las definiciones pueden
estar en una carpeta independiente, por ejemplo:

```text
app
--| tools
----| add
----| substract
--| resources
----| products
----| schemas
--| prompts
----| product-description
```

Perfecto, podemos lograr que nuestra arquitectura tenga un aspecto bastante limpio.

¿Y qué pasa con las llamadas a herramientas? ¿Es la misma idea, un controlador para llamar a una herramienta, cualquiera que sea? Sí, exactamente; aquí está el código:

**Python:** Consulta [el controlador de llamadas](#-4--handle-calling-a-tool) del ejercicio.
Selecciona la herramienta indicada, valida sus argumentos y devuelve el resultado de la herramienta.

El [ejemplo de TypeScript](#-3--handle-tool-listing) incluye ambos controladores: busca
la herramienta indicada, valida los argumentos y llama a su función de retorno.

## Mejora del enfoque con validación

Los controladores de herramientas también deben validar los argumentos que reciben. En este ejemplo,
Python usa Pydantic y TypeScript usa Zod. La idea es:

- Mover la lógica para crear una funcionalidad (herramienta, recurso o mensaje) a su carpeta específica.
- Añadir una forma de validar una solicitud entrante que, por ejemplo, pida llamar a una herramienta.

### Crear una funcionalidad

Las funcionalidades tienen distintos campos obligatorios. El [ejercicio de herramientas](#-2--creating-a-tool)
define una herramienta `add` y su esquema de entrada. El controlador de Python valida sus
argumentos con Pydantic; el controlador de llamadas informa al cliente de cualquier
error de validación.

**TypeScript**

```typescript
// tools/tool.ts
import { z } from 'zod';
import type { CallToolResult } from "@modelcontextprotocol/server";
import { MathInputSchema } from "./schema.js";

export interface Tool {
    name: string;
    inputSchema: z.core.JSONSchema.JSONSchema;
    rawSchema: typeof MathInputSchema;
    callback: (args: z.infer<typeof MathInputSchema>) => Promise<CallToolResult>;
}
```

El [controlador de llamadas de TypeScript](#-3--handle-tool-listing) analiza los
argumentos entrantes con el esquema Zod de la herramienta antes de invocar su función de retorno. Esto
separa la validación y la lógica de la herramienta de los controladores de solicitudes del servidor.

## Ejercicio: Crear un servidor de bajo nivel

En este ejercicio, haremos lo siguiente:

1. Crear un servidor de bajo nivel que gestione la enumeración de herramientas y las llamadas a herramientas.
1. Implementar una arquitectura sobre la que puedas seguir construyendo.
1. Añadir validación para garantizar que las llamadas a tus herramientas se validen correctamente.

### -1- Crear una arquitectura

Lo primero que debemos abordar es una arquitectura que nos permita escalar a medida que añadimos más funcionalidades. Así es como se ve:

**Python**

```text
server.py
--| tools
----| __init__.py
----| add.py
----| schema.py
client.py
```

**TypeScript**

```text
server.ts
--| tools
----| add.ts
----| schema.ts
client.ts
```

Ahora hemos configurado una arquitectura que permite añadir fácilmente herramientas nuevas a una carpeta de herramientas. Si quieres, puedes seguir este patrón para añadir subdirectorios para recursos y mensajes.

### -2- Crear una herramienta

Veamos cómo crear una herramienta. Primero, hay que crearla en su subdirectorio *tool*, así:

**Python**

```python
from .schema import AddInputModel

async def add_handler(args) -> float:
    """Handler function for the add tool."""
    input_model = AddInputModel.model_validate(args)
    return float(input_model.a) + float(input_model.b)

add = {
    "name": "add",
    "description": "Adds two numbers",
    "input_schema": AddInputModel,
    "handler": add_handler
}
```

El diccionario `add` contiene el nombre, la descripción, el esquema de entrada y el controlador.

También está *schema.py*, que se usa para definir el esquema de entrada de nuestra herramienta:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

También debemos completar *__init__.py* para asegurarnos de que el directorio de herramientas se trate como un módulo. Además, debemos exponer los módulos que contiene, así:

```python
from .add import add

tools = {
  add["name"] : add
}
```

Podemos seguir añadiendo elementos a este archivo a medida que agreguemos más herramientas.

**TypeScript**

```typescript
import { Tool } from "./tool.js";
import { MathInputSchema } from "./schema.js";
import { z } from "zod";

export default {
    name: "add",
    rawSchema: MathInputSchema,
    inputSchema: z.toJSONSchema(MathInputSchema, { target: "draft-7" }),
    callback: async ({ a, b }) => {
        return {
            content: [{ type: "text", text: String(a + b) }]
        };
    }
} as Tool;
```

Aquí creamos un diccionario con las siguientes propiedades:

- name, es el nombre de la herramienta.
- rawSchema, es el esquema Zod que se usará para validar las solicitudes entrantes para llamar a esta herramienta.
- inputSchema, el esquema JSON que se anuncia a los clientes cuando enumeran las herramientas.
- callback, se usa para invocar la herramienta.

El archivo `schema.ts` define el esquema de entrada:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

El archivo `index.ts` reúne las herramientas para el servidor:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

Perfecto, sigamos ahora con la gestión de la enumeración de nuestras herramientas.

### -3- Gestionar la enumeración de herramientas

A continuación, para gestionar la enumeración de nuestras herramientas, debemos configurar un controlador de solicitudes. Esto es lo que debemos añadir al archivo del servidor:

**Python**

```python
import sys
import mcp.types as types
from mcp.server import ServerRequestContext
from tools import tools

def convert_to_json(model_cls: type) -> dict:
    return model_cls.model_json_schema()

async def handle_list_tools(
    ctx: ServerRequestContext, params: types.PaginatedRequestParams | None
) -> types.ListToolsResult:
    """List available tools."""
    vm_tools = []
    for tool in tools.values():
        # stdio servers must keep stdout for MCP messages, so log to stderr
        print(f"Registered tool: {tool['name']}", file=sys.stderr)
        vm_tools.append(
            types.Tool(
                name=tool["name"],
                description=tool["description"],
                input_schema=convert_to_json(tool["input_schema"]),
            )
        )
    return types.ListToolsResult(tools=vm_tools)
```

Aquí implementamos la función `handle_list_tools` y luego se la pasamos al servidor como `on_list_tools=handle_list_tools`. En esta función, debemos generar una lista de herramientas. Observa que cada herramienta debe tener un nombre, una descripción y un esquema de entrada (`input_schema` en Python, `inputSchema` en el protocolo). `convert_to_json` convierte el modelo de Pydantic en un esquema JSON; consulta [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) para ver su implementación.   

**TypeScript**

Usa `setRequestHandler` con la cadena de método `"tools/list"` para instalar el controlador de enumeración:

```typescript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { tools } from "./tools/index.js";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "Demo", version: "1.0.0" }, { capabilities: { tools: {} } });
  server.server.setRequestHandler("tools/list", async () => ({
    tools: tools.map(tool => ({
      name: tool.name, inputSchema: {
        ...tool.inputSchema,
        type: "object" as const,
        properties: z.record(z.string(), z.json()).parse(tool.inputSchema.properties),
      },
    })),
  }));
  server.server.setRequestHandler("tools/call", async request => {
    const tool = tools.find(tool => tool.name === request.params.name);
    if (!tool) {
      return { isError: true, content: [{ type: "text", text: `Tool ${request.params.name} not found.` }] };
    }
    const parsed = tool.rawSchema.safeParse(request.params.arguments);
    if (!parsed.success) {
      return { isError: true, content: [{ type: "text", text: `Invalid arguments: ${parsed.error.message}` }] };
    }
    const input = parsed.data;
    const result = await tool.callback(input);
      return {
        content: [{
          type: "text",
          text: `Tool ${tool.name} called with arguments: ${JSON.stringify(input)}, result: ${JSON.stringify(result)}`,
        }],
      };
  });
  return server;
}

export async function start(): Promise<void> {
  serveStdio(createServer, { legacy: "reject", onerror: console.error });
  console.error("Starting modern MCP server...");
}
```

Perfecto, ya hemos resuelto la parte de enumerar herramientas; veamos ahora cómo podemos llamar a las herramientas.

### -4- Gestionar la llamada a una herramienta

Para llamar a una herramienta, debemos configurar otro controlador de solicitudes, esta vez centrado en gestionar una solicitud que especifique qué funcionalidad llamar y con qué argumentos.

**Python**

Implementemos una función como `handle_call_tool` y pasémosla al servidor como `on_call_tool=handle_call_tool`. Dentro de esa función, debemos extraer el nombre de la herramienta y sus argumentos, y asegurarnos de que estos sean válidos para la herramienta en cuestión. Podemos validar los argumentos en esta función o más adelante, en la propia herramienta.

```python
async def handle_call_tool(
    ctx: ServerRequestContext, params: types.CallToolRequestParams
) -> types.CallToolResult:
    name = params.name
    arguments = params.arguments or {}

    # tools is a dictionary with tool names as keys
    if name not in tools:
        return types.CallToolResult(
            content=[types.TextContent(type="text", text=f"Unknown tool: {name}")],
            is_error=True,
        )

    tool = tools[name]

    try:
        result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)
    except ValueError as e:
        # Report tool failures as a result with is_error set, so the client
        # (and the LLM behind it) sees the message instead of a protocol error
        return types.CallToolResult(
            content=[types.TextContent(type="text", text=f"Error calling tool {name}: {e}")],
            is_error=True,
        )

    return types.CallToolResult(
        content=[types.TextContent(type="text", text=str(result))]
    )

server = Server("example-server", on_list_tools=handle_list_tools, on_call_tool=handle_call_tool)
```

Esto es lo que ocurre:

- El nombre de la herramienta y sus argumentos provienen de los parámetros de la solicitud, `params.name` y `params.arguments`.

- Se llama a la herramienta con `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`. La validación de los argumentos tiene lugar en la propiedad `handler`, que apunta a una función; si la validación falla, se generará una excepción. 

Y listo, ya entendemos por completo cómo enumerar y llamar herramientas usando un servidor de bajo nivel.

Consulta aquí el [ejemplo completo](./code/README.md)

## Tarea

Añade una herramienta al directorio de herramientas y a su índice. Para los recursos o mensajes,
añade también los controladores y registros correspondientes.

Usa los [ejemplos completos](./code/README.md) como punto de partida.

## Resumen

En este capítulo, vimos cómo funciona el enfoque de servidor de bajo nivel y cómo puede ayudarnos a crear una arquitectura sólida sobre la que seguir construyendo. También hablamos de la validación y viste cómo trabajar con bibliotecas de validación para crear esquemas que validen las entradas.

## Comprueba lo que sabes

¿Por qué validar los argumentos en un controlador de bajo nivel? Quien realiza la llamada puede enviar datos no válidos;
el controlador debe rechazarlos en lugar de asumir que se ajustan al esquema anunciado.

## Qué sigue

Vuelve a [la ruta de aprendizaje](../README.md#your-learning-path) o explora la
[obtención de información con MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->