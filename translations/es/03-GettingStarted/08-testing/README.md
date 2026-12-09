# Pruebas y depuración

Esta lección se basa en la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Intermedio. **Estimación de planificación:** 45–90 minutos, sin incluir la configuración.
**Requisito previo:** [Inspector](../13-mcp-inspector/README.md) y la etapa de seguridad
descrita en [la ruta de aprendizaje](../README.md#your-learning-path).

**Recorrido:**
[Anterior: Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[Siguiente: Implementación](../09-deployment/README.md).

Antes de empezar a probar tu servidor MCP, es importante entender las herramientas disponibles y las prácticas recomendadas para la depuración. Las pruebas eficaces garantizan que tu servidor se comporte como se espera y te ayudan a identificar y resolver problemas rápidamente. En la siguiente sección se describen los enfoques recomendados para validar tu implementación de MCP.

## Descripción general

En esta lección se explica cómo elegir el enfoque de pruebas adecuado y la herramienta de pruebas más eficaz.

La [barrera de conformidad upstream fijada](../../.github/conformance/README.md) ahora prueba
ambos roles: 37 escenarios de servidor obligatorios y 32 escenarios de cliente del SDK de Python
obligatorios, con controles negativos y evidencia de protocolo conservada. Un trabajo de servidor
que pasa y tiene en cuenta la línea base sigue informando de sus fallos conocidos; no es una
aprobación de conformidad limpia. La barrera del cliente no tiene una línea base de fallos, y su excepción
documentada para mocks heredados no constituye evidencia del protocolo de julio.

## Objetivos de aprendizaje

Al final de esta lección, podrás:

- Describir varios enfoques de pruebas.
- Usar distintas herramientas para probar tu código de forma eficaz.


## Pruebas de servidores MCP

MCP proporciona herramientas para ayudarte a probar y depurar tus servidores:

- **MCP Inspector**: Una herramienta de línea de comandos que se puede ejecutar como herramienta CLI y como herramienta visual.
- **Pruebas manuales**: Puedes usar una herramienta como curl para realizar solicitudes web, pero sirve cualquier herramienta que pueda usar HTTP.
- **Pruebas unitarias**: Puedes usar el marco de pruebas que prefieras para probar las funciones tanto del servidor como del cliente.

### Uso de MCP Inspector

Inspector está creado con Node.js. El comando `npx` puede descargar un paquete
si aún no está disponible localmente; npm puede almacenar en caché el paquete descargado.

[MCP Inspector](https://github.com/modelcontextprotocol/inspector) te ayuda a:

- **Descubrir las capacidades del servidor**: Detectar automáticamente los recursos, las herramientas y las indicaciones disponibles
- **Probar la ejecución de herramientas**: Probar distintos parámetros y ver las respuestas en tiempo real
- **Ver los metadatos del servidor**: Examinar información, esquemas y configuraciones del servidor

Compila el [primer servidor en TypeScript](../01-first-server/solution/typescript/README.md)
y ejecuta el siguiente comando desde su directorio:

```bash
npx @modelcontextprotocol/inspector@2.17.0 node build/index.js
```

El comando inicia Inspector y el servidor local seleccionado. Sigue el
enlace que se muestra para acceder a la interfaz web, selecciona la era moderna del protocolo y
conéctate para inspeccionar las herramientas, los recursos y las indicaciones del servidor.

La siguiente imagen muestra Inspector 0.10.2 antes de conectarse a un servidor local;
la interfaz actual puede ser distinta.

![Versión anterior de Inspector que muestra un servidor Node stdio desconectado.](../../../../translated_images/es/connect.141db0b2bd05f096.webp)

También puedes ejecutar esta herramienta en modo CLI; en ese caso, añade el atributo `--cli`. Aquí tienes un ejemplo de ejecución de la herramienta en modo "CLI", que muestra todas las herramientas del servidor:

```sh
npx @modelcontextprotocol/inspector@2.17.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Si tu registro npm no encuentra Inspector 2.17.0, consulta las
[instrucciones para compilar desde el código fuente](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
para una alternativa solo de CLI.

### Pruebas manuales

Además de ejecutar la herramienta Inspector para probar las capacidades del servidor, otro enfoque similar es ejecutar un cliente capaz de usar HTTP, como curl, por ejemplo.

Las solicitudes HTTP modernas son independientes. No hay un protocolo de enlace de inicialización ni
un ID de sesión de protocolo. Inicia el [servidor TypeScript básico con autenticación](../11-simple-auth/code/basic/typescript/README.md)
en `http://127.0.0.1:8000/mcp`, estableciendo `MCP_TOKEN` en un secreto generado
localmente en ambos terminales. El siguiente ejemplo de Bash usa curl; en PowerShell,
usa `curl.exe` y la sintaxis correspondiente para las variables de entorno.

```bash
# Discovery, including the mandatory per-request metadata.
curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: server/discover" \
  -d '{"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/list" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/call" \
  -H "Mcp-Name: get-current-time" \
  -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get-current-time","arguments":{},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'
```

Los resultados correctos del protocolo contienen `resultType: "complete"`. El descubrimiento y las listas
también incluyen metadatos de caché, como `ttlMs` y `cacheScope`. Inspector y los métodos
de conveniencia del SDK pueden normalizar y eliminar estos campos: inspecciona las respuestas sin procesar
al validar el contrato del protocolo. Las revisiones no admitidas devuelven el error
`-32022`. La falta de credenciales devuelve HTTP 401; los valores Host y Origin rechazados
devuelven 403. El ejemplo no expone una transmisión GET independiente.

Usa la [suite de protocolo automatizada para JS/TS](../tests/javascript/README.md) para
comprobar estos contratos de forma reproducible y sin credenciales de la nube.

### Pruebas unitarias

Crea pruebas unitarias para tus herramientas y recursos para asegurarte de que funcionan como se espera. Aquí tienes un ejemplo de código de prueba.
Instala los [requisitos compartidos para las pruebas de Python](../tests/python/README.md),
guarda este ejemplo como `test_example.py` y ejecútalo en el mismo entorno:

```sh
python -m pytest -q test_example.py
```

Una ejecución correcta informa de una prueba.

```python
from mcp.types import DiscoverResult
import pytest
from mcp import Client
from mcp.server import MCPServer

@pytest.fixture
def anyio_backend():
    return "asyncio"

@pytest.mark.anyio
async def test_modern_tools():
    server = MCPServer("test")

    @server.tool()
    def add(a: int, b: int) -> int:
        return a + b

    async with Client(server, mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        assert "2026-07-28" in discovery.supported_versions
        first = await client.list_tools()
        second = await client.list_tools()
        assert [tool.name for tool in first.tools] == ["add"]
        assert first.model_dump() == second.model_dump()
        result = await client.call_tool("add", {"a": 2, "b": 3})
        assert not result.is_error
        assert result.structured_content == {"result": 5}
        assert (await client.call_tool("add", {"a": "invalid", "b": 3})).is_error
```

El código anterior hace lo siguiente:

- Aprovecha el marco pytest, que permite crear pruebas como funciones y usar aserciones.
- Crea un servidor MCP con una herramienta `add`.
- Usa la instrucción `assert` para comprobar que se cumplen determinadas condiciones.

Para ver más ejemplos, consulta las [pruebas de métodos list del SDK de Python](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

Con el archivo anterior, puedes probar tu propio servidor para asegurarte de que las capacidades se creen como corresponde.

Todos los SDK principales tienen secciones de pruebas similares que puedes adaptar al entorno de ejecución que elijas.

### Tres herramientas, tres preguntas

Un resultado satisfactorio de una herramienta no responde a la pregunta de otra:

| Evidencia | Pregunta a la que responde | Qué no demuestra |
| --- | --- | --- |
| Una llamada correcta en Inspector 2.17.0 | ¿Puede este cliente conectarse a este servidor y obtener un resultado una vez? | Qué revisión del protocolo se ejecutó ni cómo gestiona el servidor las entradas incorrectas |
| Una restauración de paquetes | ¿Se instaló la versión fijada del SDK? | Que el código use la API moderna o negocie `2026-07-28` |
| Un escenario de conformidad upstream aprobado | ¿Cumple el servidor un requisito concreto de la especificación? | Que tus herramientas sean correctas o que se aprueben los escenarios que no ejecutaste |

Este repositorio ejecuta una barrera de conformidad upstream fijada en CI. La
[guía de la barrera de conformidad](../../.github/conformance/README.md) indica la versión exacta del
paquete, el commit y los escenarios, e incluye un servidor deliberadamente defectuoso
que debe hacer fallar el trabajo. Úsala como modelo para tu propio CI: fija la
suite, registra qué escenarios se ejecutaron y conserva un accesorio negativo.

## Comprueba lo que has aprendido

¿Por qué probar un argumento de herramienta no válido? Comprueba que una entrada no válida produzca un
error en lugar de confundirse con un resultado correcto.

## Resumen

Usa Inspector para la exploración interactiva, HTTP sin procesar para los detalles del protocolo y
pruebas automatizadas para comprobaciones repetibles.

## Ejemplos 

- [Calculadora en Java](../samples/java/calculator/README.md)
- [Calculadora en .NET](../samples/csharp/README.md)
- [Calculadora en JavaScript](../samples/javascript/README.md)
- [Calculadora en TypeScript](../samples/typescript/README.md)
- [Calculadora en Python](../samples/python/README.md)

## Recursos adicionales

- [SDK de Python](https://github.com/modelcontextprotocol/python-sdk)

## Qué sigue

- Siguiente: [Implementación](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->