# Consumir un servidor con Microsoft Foundry Toolkit para Visual Studio Code

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Principiante; opcional. **Tiempo estimado:** 45–90 minutos, sin incluir
la configuración. **Requisito previo:** [Tu primer servidor](../01-first-server/README.md).

**Ruta opcional:** Desde [tu primer servidor](../01-first-server/README.md);
luego vuelve a [la ruta de aprendizaje](../README.md#your-learning-path).

Cuando creas un agente de IA, no se trata solo de generar respuestas inteligentes, sino también de darle la capacidad de actuar. Ahí es donde entra en juego el Model Context Protocol (MCP). MCP facilita que los agentes accedan a herramientas y servicios externos de manera coherente. Piensa en ello como conectar tu agente a una caja de herramientas que *realmente* puede usar.
Esto es solo una analogía, no el producto Microsoft Foundry Toolbox; consulta
[Toolkit vs. Toolbox vs. puente](#toolkit-vs-toolbox-vs-bridge).

Supongamos que conectas un agente a tu servidor MCP de calculadora. De repente, tu agente puede realizar operaciones matemáticas con solo recibir una indicación como «¿Cuánto es 47 por 89?», sin necesidad de codificar la lógica de forma fija ni crear API personalizadas.

## Descripción general

Esta lección explica cómo conectar un servidor MCP de calculadora a un agente con
[Microsoft Foundry Toolkit para Visual Studio Code](https://aka.ms/AIToolkit),
lo que permite que tu agente realice operaciones matemáticas mediante lenguaje natural.

Microsoft Foundry Toolkit agiliza el desarrollo y las pruebas de aplicaciones de
IA generativa con modelos locales y hospedados en la nube.

*Nota*: Actualmente, Toolkit admite plantillas MCP de Python y TypeScript.

## Toolkit vs. Toolbox vs. puente

Tres nombres similares con significados distintos
([glosario](../../00-Introduction/glossary.md#foundry-toolkit)).

| Nombre | Qué es | Cuándo usarlo | Más información |
| --- | --- | --- | --- |
| **Foundry Toolkit** | Una extensión de VS Code, usada en esta lección | Desarrollas agentes y servidores MCP en tu editor | [Descripción general de Toolkit](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code) |
| **Foundry Toolbox** | Un punto de conexión MCP administrado en un proyecto de Foundry para muchas herramientas: servidores MCP, OpenAPI, A2A, búsqueda web y más | Varios agentes necesitan un punto de conexión gobernado; requiere Azure (recursos de pago) | [Descripción general de Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview) |
| **Puente MCP** | Un patrón del curso: tu código de host ofrece herramientas MCP a un agente de Foundry como herramientas de función | Quieres que tu código apruebe y ejecute cada llamada | [Lección 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md) y [llamadas a funciones](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling) |

Toolkit puede crear código inicial para un Toolbox. Una herramienta de Toolbox marcada
como `require_approval=always` no bloquea `tools/call`, así que el código de tu agente debe
[preguntar primero al usuario](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

> **Nota sobre el protocolo:** No se ha probado la compatibilidad de Toolbox con MCP 2026-07-28;
> este curso no afirma que sean compatibles. Haz un seguimiento en
> [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Objetivos de aprendizaje

Al final de esta lección, podrás:

- Usar un servidor MCP con Microsoft Foundry Toolkit.
- Configurar un agente para que pueda descubrir y utilizar las herramientas que proporciona el servidor MCP.
- Utilizar herramientas MCP mediante lenguaje natural.

## Enfoque

Este es el enfoque general que seguiremos:

- Crear un agente y definir su indicación del sistema.
- Crear un servidor MCP con herramientas de calculadora.
- Conectar Agent Builder al servidor MCP.
- Probar la invocación de herramientas del agente mediante lenguaje natural.

Muy bien, ahora que entendemos el flujo, configuremos un agente de IA para que aproveche herramientas externas mediante MCP y amplíe sus capacidades.

## Requisitos previos

- [Visual Studio Code](https://code.visualstudio.com/)
- [Microsoft Foundry Toolkit para Visual Studio Code](https://aka.ms/AIToolkit)
- Python 3.13.17 y un proyecto de Microsoft Foundry con una implementación de modelo.
  Las solicitudes al modelo pueden generar cargos.

## Ejercicio: Consumir un servidor

En este ejercicio, crearás, ejecutarás y mejorarás un agente de IA con herramientas de
un servidor MCP dentro de Visual Studio Code usando Microsoft Foundry Toolkit.

### -0- Paso previo: agregar una implementación de Microsoft Foundry GPT-5.1

Crea un recurso de Microsoft Foundry, implementa **GPT-5.1** y agrega la implementación
a **Mis modelos**. Consulta la
[programación de retirada de modelos](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
al elegir una implementación.

1. Abre **Microsoft Foundry Toolkit** desde la **Barra de actividades**.
1. En la sección **Catálogo**, selecciona **Modelos** para abrir el **Catálogo de modelos**. Al seleccionar **Modelos**, se abre el **Catálogo de modelos** en una nueva pestaña del editor.
1. Conecta tu proyecto de Microsoft Foundry y selecciona tu implementación de **GPT-5.1**.
1. Haz clic en **+ Agregar** para agregar la implementación a tu lista de **Mis modelos**.
1. En la **Barra de actividades**, confirma que la implementación aparece en la lista.

### -1- Crear un agente

**Agent (Prompt) Builder** te permite crear y personalizar tus propios agentes con tecnología de IA. En esta sección, crearás un agente y le asignarás un modelo para impulsar la conversación.

1. Abre **Microsoft Foundry Toolkit** desde la **Barra de actividades**.
1. En la sección **Herramientas**, selecciona **Agent (Prompt) Builder**. Al seleccionar **Agent (Prompt) Builder**, se abre en una nueva pestaña del editor.
1. Haz clic en el botón **+ Nuevo agente**. La extensión iniciará un asistente de configuración mediante la **Paleta de comandos**.
1. Escribe el nombre **Agente de calculadora** y presiona **Entrar**.
1. En **Agent (Prompt) Builder**, selecciona tu implementación de Foundry **GPT-5.1**.

### -2- Crear una indicación del sistema para el agente

Una vez creado el esqueleto del agente, es hora de definir su personalidad y propósito. En esta sección, usarás la característica **Generar indicación del sistema** para describir el comportamiento previsto del agente —en este caso, un agente de calculadora— y pedirle al modelo que escriba la indicación del sistema por ti.

1. En la sección **Indicaciones**, haz clic en el botón **Generar indicación del sistema**. Este botón abre el generador de indicaciones, que utiliza IA para generar una indicación del sistema para el agente.
1. En la ventana **Generar una indicación**, escribe lo siguiente: `You are a helpful and efficient math assistant. When given a problem involving basic arithmetic, you respond with the correct result.`
1. Haz clic en el botón **Generar**. Aparecerá una notificación en la esquina inferior derecha para confirmar que se está generando la indicación del sistema. Cuando termine la generación, la indicación aparecerá en el campo **Indicación del sistema** de **Agent (Prompt) Builder**.
1. Revisa la **Indicación del sistema** y modifícala si es necesario.

### -3- Crear un servidor MCP

Ahora que has definido la indicación del sistema del agente —que guía su comportamiento y sus respuestas—, es hora de equiparlo con capacidades prácticas. En esta sección, crearás un servidor MCP de calculadora con herramientas para realizar operaciones de suma, resta, multiplicación y división. Este servidor permitirá que tu agente realice operaciones matemáticas en tiempo real en respuesta a indicaciones en lenguaje natural.

![Captura de pantalla de la sección inferior de la interfaz del Agente de calculadora en Microsoft Foundry Toolkit para Visual Studio Code.](../../../../translated_images/es/aitk-add-mcp-server.9742cfddfe808353.webp)

Microsoft Foundry Toolkit incluye plantillas para crear servidores MCP. Usaremos
la plantilla de Python para el servidor MCP de calculadora.

Mantén el servidor enlazado a la interfaz de bucle invertido para este ejercicio local. No incluyas
datos confidenciales en las indicaciones ni compartas credenciales; el proveedor del modelo recibe las indicaciones.

*Nota*: Actualmente, Toolkit admite plantillas MCP de Python y TypeScript.

1. En la sección **Herramientas** de **Agent (Prompt) Builder**, haz clic en el botón **+ Servidor MCP**. La extensión iniciará un asistente de configuración mediante la **Paleta de comandos**.
1. Selecciona **+ Agregar servidor**.
1. Selecciona **Crear un nuevo servidor MCP**.
1. Selecciona **python-weather** como plantilla.
1. Selecciona **Carpeta predeterminada** para guardar la plantilla del servidor MCP.
1. Escribe el siguiente nombre para el servidor: **Calculadora**
1. Se abrirá una nueva ventana de Visual Studio Code. Selecciona **Sí, confío en los autores**.
1. En la terminal (**Terminal** > **Nueva terminal**), crea un entorno virtual: `python -m venv .venv`
1. En la terminal, activa el entorno virtual:
    1. Windows PowerShell - `.\.venv\Scripts\Activate.ps1`
    1. macOS/Linux - `source .venv/bin/activate`
1. Abre **pyproject.toml** y asegúrate de que la dependencia `mcp` esté fijada a la versión 2.x del SDK de Python que se usa en esta lección: `"mcp[cli]>=2.3.0,<3"`.
1. En la terminal, instala las dependencias: `pip install -e .[dev]`
1. En la vista **Explorador** de la **Barra de actividades**, expande el directorio **src** y selecciona **server.py** para abrir el archivo en el editor.
1. Reemplaza el código del archivo **server.py** por lo siguiente y guárdalo:

    ```python
    """Calculator tools for an MCP server."""

    from mcp.server import MCPServer
    from mcp.server.mcpserver.exceptions import ToolError

    server = MCPServer("calculator")

    @server.tool()
    def add(a: float, b: float) -> float:
        """Add two numbers together and return the result."""
        return a + b

    @server.tool()
    def subtract(a: float, b: float) -> float:
        """Subtract b from a and return the result."""
        return a - b

    @server.tool()
    def multiply(a: float, b: float) -> float:
        """Multiply two numbers together and return the result."""
        return a * b

    @server.tool()
    def divide(a: float, b: float) -> float:
        """Divide a by b, or raise ToolError if b is zero."""
        if b == 0:
            raise ToolError("Cannot divide by zero")
        return a / b
    ```

1. Abre **src/\_\_init\_\_.py**. En mcp 2.x, `host` y `port` se pasan a `server.run()` en lugar de establecerse en `server.settings`. Si la plantilla contiene `server.settings.port = port` y `server.settings.host = "127.0.0.1"`, elimina esas dos líneas y modifica la llamada `server.run(...)` en la misma rama para que el servidor use el transporte Streamable HTTP (punto de conexión `/mcp`) en lugar del transporte SSE obsoleto:

    ```python
    server.run(transport="streamable-http", host="127.0.0.1", port=port, stateless_http=True)
    ```

1. Abre **.aitk/mcp.json**. Si la entrada del servidor usa `"type": "sse"` con una URL que termina en `/sse`, cámbiala para que Agent Builder se conecte al punto de conexión Streamable HTTP (conserva el nombre del servidor y el puerto que generó la plantilla):

    ```json
    {
      "type": "http",
      "url": "http://127.0.0.1:3001/mcp"
    }
    ```

### -4- Ejecutar el agente con el servidor MCP de calculadora

Ahora que tu agente tiene herramientas, ¡es hora de usarlas! En esta sección, enviarás indicaciones al agente para comprobar y validar si utiliza la herramienta adecuada del servidor MCP de calculadora.

![Captura de pantalla del Agente de calculadora invocando herramientas MCP de calculadora en Microsoft Foundry Toolkit.](../../../../translated_images/es/aitk-agent-response-with-tools.e7c781869dc8041a.webp)

Ejecutarás el servidor MCP de calculadora en tu equipo local. **Agent
Builder** aloja un cliente MCP que se conecta a él.

1. Presiona `F5` para iniciar la depuración del servidor MCP. **Agent (Prompt) Builder** se abrirá en una nueva pestaña del editor. El estado del servidor se puede ver en la terminal.
1. En el campo **Indicación del usuario** de **Agent (Prompt) Builder**, escribe la siguiente indicación: `I bought 3 items priced at $25 each, and then used a $20 discount. How much did I pay?`
1. Haz clic en el botón **Ejecutar** para generar la respuesta del agente.
1. Revisa la salida del agente. El resultado aritmético correcto es **$55**.
1. Comprueba los detalles de las llamadas a herramientas. El modelo puede elegir herramientas distintas o responder
   sin usar ninguna. Una ejecución basada en herramientas podría seguir estos pasos:
    - El agente selecciona las herramientas **multiply** y **subtract**.
    - Se asignan los valores `a` y `b` correspondientes a la herramienta **multiply**.
    - Se asignan los valores `a` y `b` correspondientes a la herramienta **subtract**.
    - La respuesta de cada herramienta se proporciona en el **Tool Response** correspondiente.
    - La salida final del modelo se proporciona en el **Model Response** final.
1. Envía indicaciones adicionales para seguir probando el agente. Puedes modificar la indicación existente en el campo **Indicación del usuario** haciendo clic en el campo y reemplazando la indicación actual.
1. Cuando termines de probar el agente, puedes detener el servidor desde la **terminal** escribiendo **CTRL/CMD+C** para salir.

## Solución de problemas

Si falla la instalación de dependencias, comprueba la versión de Python y la salida de la
terminal y vuelve a intentarlo después de activar el entorno virtual. Si el agente
no puede conectarse, comprueba el puerto generado y la salida de la terminal del servidor.

## Tarea

Prueba a agregar otra entrada de herramienta a tu archivo **server.py** (por ejemplo: devolver la raíz cuadrada de un número). Envía indicaciones adicionales que requieran que el agente use tu nueva herramienta (o las herramientas existentes). No olvides reiniciar el servidor para cargar las herramientas recién agregadas.

## Solución

[Solución](./solution/README.md)

## Conclusiones clave

Las conclusiones de este capítulo son las siguientes:

- Microsoft Foundry Toolkit puede consumir servidores MCP y sus herramientas.
- Puedes agregar herramientas nuevas a los servidores MCP y ampliar las capacidades del agente para satisfacer requisitos cambiantes.
- Microsoft Foundry Toolkit incluye plantillas de servidores MCP para crear herramientas personalizadas.

## Comprueba lo que has aprendido

Después de agregar una herramienta a un servidor en ejecución, ¿qué debes hacer? Reiniciar el
servidor y, luego, comprobar que el host descubre e invoca la herramienta nueva.

## Recursos adicionales

- [Documentación de Microsoft Foundry Toolkit](https://aka.ms/AIToolkit/doc)

## Qué sigue

Vuelve a [la ruta de aprendizaje](../README.md#your-learning-path) para continuar el
lecciones fundamentales y etapa de seguridad.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->