# Estudio de caso: Agentes de viaje de Azure AI

## Descripción general

[Agentes de viaje de Azure AI](https://github.com/Azure-Samples/azure-ai-travel-agents)
es una aplicación de referencia multiagente. Su coordinador interpreta una solicitud
de viaje y llama a herramientas especializadas mediante clientes MCP. MCP estandariza esas
interacciones con herramientas; no coordina agentes ni almacena conversaciones.

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Intermedio. **Duración:** 20–40 minutos, sin contar la configuración, las descargas
ni el aprovisionamiento en la nube. Completa primero el [caso de la documentación](./docs-mcp/README.md).
Esta investigación requiere un navegador y el código fuente enlazado; ejecutar
la aplicación es opcional.

Un *coordinador* es código de aplicación que coordina pasos. Un cliente MCP
conecta esa aplicación con un servidor, que expone operaciones denominadas herramientas.

Esta descripción sigue el
[README de la revisión c80ca461](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md),
revisado el 3 de diciembre de 2026. Aquí no se ha verificado la compatibilidad de la
aplicación externa con MCP 2026-07-28. Una descripción de arquitectura no demuestra la
compatibilidad con el protocolo ni la preparación para producción.

## Objetivos de aprendizaje

- Distinguir la coordinación de la aplicación del acceso a herramientas MCP.
- Seguir una solicitud del usuario a través de servicios especializados y de vuelta a la interfaz.
- Comparar marcos de coordinación manteniendo coherente el límite de las herramientas.
- Identificar dónde corresponden la implementación, la identidad, la inferencia de modelos y la observabilidad.

## Arquitectura

![Interfaz de la aplicación de viajes, coordinadores y servidores de herramientas MCP alojados independientemente](https://raw.githubusercontent.com/Azure-Samples/azure-ai-travel-agents/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/docs/ai-travel-agents-architecture-diagram.png)

La aplicación de origen documenta tres opciones de coordinación independientes:
**LangChain.js**, **LlamaIndex.TS** y **Microsoft Agent Framework**. Cada
coordinador coordina agentes y clientes MCP. Los servidores MCP se implementan
independientemente en Python, Node.js, Java y .NET.

Las responsabilidades documentadas de los agentes son:

| Componente | Responsabilidad |
|---|---|
| Comprensión de la consulta del cliente | Extraer las preferencias de viaje de la solicitud del usuario. |
| Recomendación de destinos | Sugerir destinos según esas preferencias. |
| Planificación del itinerario | Preparar un itinerario y un plan de viaje. |
| Echo Ping | Proporcionar un pequeño ejemplo de servidor MCP para comprobar la conectividad. |

Los contenedores permiten implementar la solución en Azure Container Apps. El README de origen
también describe la instrumentación de OpenTelemetry y el panel de Aspire. El
coordinador, el proveedor del modelo y los servidores MCP son componentes independientes: cambiar un
punto de conexión del modelo no tiene por qué modificar el esquema de entrada de una herramienta.

No supongas que todas las implementaciones incluyen Azure AI Search, que un servidor MCP
administra la conversación o que los controles de identidad están habilitados simplemente
porque la aplicación se ejecuta en Azure. Inspecciona la variante de origen seleccionada
y la configuración de implementación para comprobar esas propiedades.

## Sigue una solicitud de viaje

Considera la solicitud: «Planifica una visita de tres días a París con museos y transporte
público».

1. La interfaz envía la solicitud al coordinador de la aplicación seleccionado.
2. El componente de comprensión de consultas extrae el destino, la duración y las
   preferencias. El host conserva el estado de conversación que necesite.
3. El coordinador utiliza clientes MCP para invocar las herramientas adecuadas de destinos e
   itinerarios. Cada servidor valida sus argumentos de herramienta de forma independiente.
4. El coordinador combina los resultados de las herramientas con la salida del modelo y devuelve un plan
   a la interfaz.
5. La observabilidad registra las llamadas individuales para que los errores puedan
   distinguirse de una recomendación incompleta o no compatible.

Este es un recorrido conceptual de los componentes documentados, no una ejecución
capturada. Las recomendaciones de viaje no son reservas confirmadas. Toda extensión
que realice reservas o pagos necesita aprobación explícita y autorización del lado del servidor;
las anotaciones de herramientas son sugerencias, no mecanismos de aplicación de permisos.

## Investigación práctica

Usa las
[instrucciones de configuración y arquitectura](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md)
de origen correspondientes a la revisión elegida en lugar de copiar un script de implementación antiguo.

1. En el README enlazado, busca el diagrama de arquitectura y selecciona un
   coordinador. Identifica en el diagrama la interfaz, el coordinador y los servidores de herramientas.
2. Anota el recorrido de la solicitud sobre París desde el usuario hasta el servicio de itinerarios
   y de vuelta. Compáralo con [el recorrido conceptual anterior](#follow-a-travel-request).
3. Opcional: inspecciona la implementación elegida para seguir el esquema de una herramienta y su
   implementación. Anota sus entradas, salidas, fuentes de datos y errores.
4. Si la ejecutas en tu propio entorno, inspecciona la revisión real del protocolo.
   Para MCP 2026-07-28, envía una solicitud con la versión `2026-07-28` en
   `_meta` (por ejemplo, `server/discover` y luego comprueba `supportedVersions`),
   después enumera e invoca una herramienta de solo lectura. Un enlace `initialize` que funcione demuestra
únicamente interoperabilidad heredada, no compatibilidad con el protocolo actual.
5. Compara el mismo límite de herramienta en otra variante de coordinación. Separa
   el estado específico del marco de los mensajes del protocolo y la lógica de negocio.

La vista previa local de origen usa Docker Model Runner y un modelo grande; no forma
parte del conjunto de pruebas sin conexión de Python de este módulo. La implementación en Azure puede crear
recursos con costo. Revisa los requisitos previos, las estimaciones de costos, la configuración de identidad
y las instrucciones de limpieza antes de ejecutarla.

Si una ruta de código fuente ha cambiado, usa el README fijado anterior en lugar de asumir
que la rama más reciente es idéntica. Si un modelo local o contenedor no se inicia,
comprueba los requisitos previos y los registros de origen; el ejercicio del diagrama no
requiere una implementación.

## Comprueba lo que has aprendido

¿Qué componente coordina los agentes? El coordinador; MCP transporta
las solicitudes de herramientas entre cliente y servidor. Una recomendación no es una reserva confirmada.
Para una herramienta de reservas, exige aprobación explícita y aplica la autorización en el
servidor, no solo en el prompt.

## Patrones transferibles

Mantén la coordinación en la aplicación, expón interfaces de herramientas acotadas y
valida los datos en el límite del servidor. Usa identidad y autorización por solicitud
para las herramientas HTTP protegidas, en lugar de depender de una conexión anterior o de un
identificador de sesión. Para servidores remotos protegidos, prefiere el
[flujo de autorización MCP actual](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization);
obtén las credenciales de stdio del entorno.

Estas son recomendaciones de diseño para tu implementación, no afirmaciones de que
todas las variantes de origen ya las implementen.

## Referencias

- [Código fuente de Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Versionado de MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Azure Container Apps](https://learn.microsoft.com/en-us/azure/container-apps/)
- [Cliente de documentación MCP moderna local](./docs-mcp/solution/python/README.md)

## Qué sigue

- Anterior: [Recuperación de documentación](./docs-mcp/README.md)
- Siguiente caso opcional: [Actualizar elementos de Azure DevOps desde YouTube](./UpdateADOItemsFromYT.md)
- Volver a: [Descripción general de los casos de estudio](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->