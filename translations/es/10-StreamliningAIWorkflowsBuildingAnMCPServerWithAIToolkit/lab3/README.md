# Laboratorio 3: Crear y depurar un servidor meteorológico

Publica una herramienta meteorológica tipada, un recurso y un prompt con MCP SDK **2.3.0**,
luego inspecciona su comportamiento mediante stdio y Streamable HTTP.
Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Nivel:** Intermedio. **Duración:** 45–90 minutos, sin contar la configuración, las descargas
y el aprovisionamiento en la nube.

## Objetivos de aprendizaje

- Declarar restricciones de entrada y salidas estructuradas de herramientas.
- Distinguir los errores de ejecución de herramientas de los errores de protocolo JSON-RPC.
- Exponer un recurso y un prompt junto con una herramienta.
- Depurar un servidor de protocolo actual sin el protocolo de enlace heredado.
- Conectar un host de escritorio compatible sin dar por sentado que hay archivos Toolkit generados.

## Requisitos previos

Completa [Laboratorio 2](../lab2/README.md). Utiliza CPython **3.13.17**, opcional
debugpy **1.8.22**, y el Inspector opcional **2.18.0** con Node.js **26.14.0 LTS**.
Todos los comandos de instalación//ejecución están en el [README del ejemplo meteorológico](code/weather_mcp/README.md).

## Examina el servidor

Una **herramienta** MCP ejecuta una operación, un **recurso** proporciona datos identificados por
un URI y un **prompt** es una plantilla de mensaje reutilizable. Un esquema describe
los campos y las restricciones que un cliente puede inspeccionar antes de llamar a una herramienta.

Abre [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/src/server.py).
`MCPServer` es la clase de servidor de alto nivel del SDK 2.x; reemplaza el nombre
`FastMCP` de la versión 1.x. La función `get_weather` acepta una ubicación no vacía
con límites y devuelve un modelo de Pydantic `Weather`. El SDK genera los esquemas de entrada
y salida y produce `structuredContent`.

La herramienta devuelve datos didácticos deterministas en lugar de un pronóstico aleatorio.
Su campo `source` indica que el resultado no corresponde al tiempo actual. Las ubicaciones vacías o que solo contienen espacios en blanco
generan errores; un error no se devuelve como una cadena exitosa.

El recurso `weather://guide` documenta esta limitación. El prompt `weather_report`
pide al modelo que la comunique. Enumera y llama los tres tipos de capacidades
con Inspector; no confundas una plantilla de prompt con una instrucción para ejecutar
una herramienta automáticamente.

## Ejecuta y conecta

Sigue la [configuración de la muestra](code/weather_mcp/README.md#install-and-run).
El punto de entrada admite `stdio`, `http` y el alias `streamable-http`.
HTTP escucha en `http://127.0.0.1:3001/mcp`, con comprobaciones explícitas de Host/Origin,
respuestas JSON y solicitudes sin estado.

En un Toolkit Agent Builder que use el protocolo actual, agrega este endpoint como un servidor
MCP Streamable HTTP personalizado y selecciona una implementación de modelo disponible. Pregunta:
`What does the Seattle weather fixture say, and is it a live forecast?`
Verifica que la respuesta indique que los datos son sintéticos.

Si no tienes una implementación aprobada, omite Agent Builder y usa
Inspector o las pruebas automatizadas siguientes. La muestra no incluye un
perfil de inicio automático para Agent Builder.

## Depura y verifica

Usa la [configuración del código fuente y los comandos CLI de Inspector](../inspector/README.md).
Descubre el servidor, enumera las herramientas/los recursos/los prompts, llama a `get_weather`, lee
`weather://guide` y recupera `weather_report` con un argumento de ubicación.
Inspecciona el contenido estructurado de la herramienta y las sugerencias de caché disponibles. La
CLI de Inspector podría omitir `resultType: "complete"` del sobre de transmisión.
Para Seattle, espera `temperature_c` 21, `condition` `Sunny` y un `source`
que identifica el resultado como un dato de prueba didáctico. Los mismos valores no son un
pronóstico para ninguna ciudad.

Las [instrucciones de depuración de la muestra](code/weather_mcp/README.md#debug-and-test)
inician debugpy solo en loopback. Establece un punto de interrupción en `get_weather`, conecta
VS Code y llámalo desde tu cliente. Que se inicie un proceso del depurador no demuestra
que se haya conectado un host visual.

Desde el entorno de validación en la raíz del módulo, ejecuta:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Estas son rutas reales del SDK, no llamadas únicamente a la función de Python. Las pruebas cubren
los metadatos actuales y los encabezados de enrutamiento, los recursos/prompts, las entradas no válidas,
el error `-32602` por recurso inexistente y las solicitudes HTTP independientes sin
inicialización ni un ID de sesión.

## Comprueba y resuelve problemas

¿Por qué exponer tanto una herramienta como un recurso? La herramienta devuelve una observación estructurada
para una ubicación; el recurso explica cómo interpretarla. El prompt es una plantilla y no llama por sí mismo a la herramienta. Una ubicación
en blanco es un
error, no un pronóstico.

Si el puerto HTTP está ocupado o Inspector no puede conectarse, detén el otro proceso de escucha
y comprueba la URL y el transporte en la
[guía de solución de problemas de la muestra](code/weather_mcp/README.md#troubleshooting).

Exploraste los tres tipos de capacidades y sus limitaciones. Vuelve a
[la lección anterior: Laboratorio 2](../lab2/README.md) o continúa con
[Laboratorio 4: Automatizar un flujo de trabajo de desarrollo](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->