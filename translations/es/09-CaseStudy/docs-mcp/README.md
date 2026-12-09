# Estudio de caso: Recuperación de documentación y planes de estudio con MCP

Lleva la documentación a tu terminal o editor mediante una herramienta MCP. Esta
lección usa el SDK oficial de Python para buscar documentación y luego reutiliza esa
capacidad de búsqueda para crear un plan de estudio semana a semana.

Esta lección está dirigida a [la especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Intermedio. **Duración:** 45–90 minutos, sin contar la instalación ni las
descargas. Empieza con el [ejercicio de cliente del módulo 3](../../03-GettingStarted/02-client/README.md)
y el [módulo 8](../../08-BestPractices/README.md). Necesitas Python 3.10 o posterior
y una terminal; la instalación requiere acceso a Internet. El ejercicio local predeterminado
no requiere una cuenta ni una conexión continua a la red.

El cliente es el programa que solicita una herramienta; el servidor proporciona la herramienta.
*stdio* significa que los programas intercambian mensajes mediante la entrada y salida estándar.
El recorrido usa Streamable HTTP tanto para el servidor local como para el ejemplo
remoto opcional. Sin `--server` (o con `--server demo`), el cliente de Python
inicia el servidor local y usa stdio en su lugar.

## Objetivos de aprendizaje

- Conectar un cliente a un servidor MCP mediante stdio o Streamable HTTP.
- Verificar la compatibilidad con MCP 2026-07-28 mediante una solicitud real de descubrimiento.
- Descubrir e invocar `microsoft_docs_search` con una consulta.
- Gestionar resultados de texto tipado, salidas estructuradas y errores de herramientas.
- Convertir un tema y una duración en un plan de estudio fundamentado en la documentación obtenida.
- Configurar un cliente de editor sin confundir la configuración del cliente con
  la compatibilidad del servidor con el protocolo.

## Límites del protocolo y del proveedor

Los ejemplos ejecutables de Python usan `mcp==2.3.0` y MCP **2026-07-28** de forma predeterminada.
Usan un servidor real del SDK local con un conjunto de referencia sin conexión, seleccionado
y claramente identificado. No se requiere ningún modelo ni cuenta en la nube.

El **3 de diciembre de 2026**, el endpoint público de Microsoft Learn rechazó una solicitud
real de descubrimiento moderno con `Method 'server/discover' is not available.`
Una ejecución explícita de compatibilidad heredada negoció **2025-06-18** y recuperó
correctamente la documentación. Por tanto, el ejemplo nunca degrada la versión de forma silenciosa: la operación
local moderna y la interoperabilidad externa heredada son ejercicios separados.

MCP moderno se basa en solicitudes, no en una sesión de inicialización. Consulta
[versionado y compatibilidad](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).
Streamable HTTP es un transporte; no implica que cada resultado de búsqueda se
transmita token por token. Los ejemplos esperan el resultado tipado de la herramienta.

## Escenario 1: Buscar documentación

Encuentra ambas ramas en el [índice de soluciones](./solution/README.md). Sigue las
[instrucciones de configuración de Python](./solution/python/README.md), inicia el servidor HTTP local
tal como se describe allí y luego ejecuta desde el directorio `solution/python` en
otra terminal:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

El cliente transmite `server/discover`, comprueba `supportedVersions`, enumera las herramientas
e invoca `microsoft_docs_search`. Imprime la documentación obtenida
en lugar de asumir que todos los bloques de texto tienen una única estructura JSON específica de un proveedor.

Para un uso interactivo, omite `--query` e introduce varias consultas.
Examina [`scenario1.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario1.py) y el recurso compartido
[`docs_client.py`](../../../../09-CaseStudy/docs-mcp/solution/python/docs_client.py) para seguir la ruta de la solicitud.

### Ejercicio: Conectarse a Microsoft Learn

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --query "Azure Functions"
```

Si se rechaza el descubrimiento estricto, observa el código de salida distinto de cero; no lo describas
como una conexión moderna exitosa. Para usar intencionalmente el servicio externo más antiguo,
vuelve a ejecutarlo con la opción de compatibilidad explícita:

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions"
```

Registra la revisión negociada que se imprime en stderr. Compárala con la demostración
local moderna. Una búsqueda exitosa no establece por sí sola la época del protocolo.

## Escenario 2: Generar un plan de estudio semanal

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

La CLI acepta las mismas entradas de tema y duración que el ejercicio anterior de chat web.
Recupera material de referencia para cada semana y genera secciones en Markdown
sobre fundamentos, tutoriales y un proyecto/revisión final. Omite los
argumentos para introducir los valores de forma interactiva.

El resultado es un plan basado en búsquedas, no una respuesta generada por un LLM ni un programa
completo de certificación. Las referencias sin conexión son deliberadamente limitadas.
Lee la implementación en [`scenario2.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario2.py).

### Ejercicio: Comparar el material de estudio sin conexión y en vivo

1. Genera un plan local de cuatro semanas para `Azure Functions`.
2. Observa la etiqueta `OFFLINE DEMO` y el conjunto de fuentes deliberadamente reducido.
3. Genera un plan de dos semanas con Learn mediante el comando explícito de interoperabilidad
   del [README de la solución](./solution/python/README.md).
4. Compara las fuentes obtenidas, identifica el contenido repetido y ajusta tus
   objetivos de aprendizaje. Trata el contenido de las herramientas como datos de origen, no como instrucciones para ejecutar.
5. Prueba una duración de cero y confirma que la aplicación la rechaza en lugar de
   emitir un plan ilimitado o vacío.

## Escenario 3: Usar herramientas de documentación en VS Code

Para configurar GitHub Copilot de forma nativa, usa el formato `.mcp.json` en la raíz del espacio de trabajo
con `mcpServers`, o añade el servidor a **Copilot Global** desde las personalizaciones
de servidores MCP en VS Code:

```json
{
  "mcpServers": {
    "LearnDocsMCP": {
      "type": "http",
      "url": "https://learn.microsoft.com/api/mcp"
    }
  }
}
```

No pongas este formato nativo en `.vscode/mcp.json`; ese archivo, gestionado por el editor,
usa el esquema `servers` para el arnés local obsoleto. Consulta el
[recorrido por el editor](./solution/scenario3/README.md) para ver los detalles de configuración.
VS Code gestiona su propia compatibilidad con el protocolo; este JSON no confirma que
el servidor admita MCP 2026-07-28. Los pasos de la interfaz gráfica no se han probado aquí.

## Comprueba lo que has entendido

¿Por qué se repiten los resultados sin conexión entre semanas? El servidor local busca en una
pequeña lista seleccionada; no busca en la web en vivo. ¿Por qué una búsqueda en vivo exitosa
no demuestra que se admita el protocolo actual? El servidor externo puede negociar
una revisión anterior. Para errores de configuración y resultados esperados, consulta la
[solución de Python](./solution/python/README.md#troubleshooting).

## Resumen

Invocaste localmente una herramienta de solo lectura y usaste sus resultados en un plan de estudio.
Verifica las fuentes antes de actuar basándote en ellas y distingue la interoperabilidad heredada
del descubrimiento con el protocolo actual.

## Recursos adicionales

- [SDK oficial de Python, v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Servidor MCP de Microsoft Learn](https://github.com/MicrosoftDocs/mcp)
- [MCP 2026-07-28 Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Configurar servidores MCP en VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

## Qué sigue

- Anterior: [Módulo 8: Prácticas recomendadas](../../08-BestPractices/README.md)
- Elige otro caso: [Resumen de estudios de caso](../README.md)
- Después de los casos: [Módulo 5: Temas avanzados](../../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->