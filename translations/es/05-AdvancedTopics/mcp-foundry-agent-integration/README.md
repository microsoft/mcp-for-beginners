# Conectar agentes de Microsoft Foundry al MCP actual

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Usa Python **3.13.17**, `mcp` **2.3.0**, `azure-ai-projects` **2.10.0**,
`azure-identity` **1.27.0** y `openai` **3.44.0**, fijados en
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avanzada · Duración estimada: 60–120 minutos**, sin contar la configuración, las descargas
ni el aprovisionamiento en la nube. Completa el [Módulo 09](../../09-CaseStudy/README.md)
y la [lección de Entra de la Etapa 3](../mcp-security-entra/README.md). Las pruebas
sin conexión no requieren un proyecto de Foundry; el puente en vivo sí.
El control de acceso basado en roles (RBAC) concede permisos mediante roles asignados.

## Objetivos de aprendizaje

- Detectar un servidor MCP real y poner sus herramientas a disposición de un agente de Foundry.
- Configurar un punto de conexión de proyecto y una implementación de modelo existente.
- Enrutar las llamadas a funciones del agente mediante un cliente MCP oficial con versión fijada.
- Exigir aprobación, preservar los datos de origen y mostrar los errores de las herramientas.
- Limpiar las conversaciones y las versiones del agente creadas por la aplicación.

## Por qué usar un puente en el host

Este ejemplo usa **herramientas de función de Foundry junto con el cliente MCP oficial**
para orquestar herramientas, solicitar aprobación y gestionar respuestas. No
presupone que un conector MCP nativo alojado sea compatible con la revisión de destino.

El [puente](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) crea un `PromptAgentDefinition` con
esquemas `FunctionTool` detectados en el servidor MCP. El host local ejecuta
las llamadas a funciones aprobadas mediante `Client(..., mode="2026-07-28")` y luego envía
elementos `function_call_output` a través de la API de Responses de Foundry. La
lista de permitidos contiene solo la herramienta `route_query` de solo lectura.

Microsoft Foundry es el nombre del producto; el paquete de Python sigue siendo
`azure-ai-projects`. El SDK instalado usa `agents.create_version` y
`get_openai_client()`, no threads/runs de la antigua API Persistent Agents.
Cada solicitud de Responses incluye un `AgentReference` fijado a la versión
creada. El puente no usa el punto de conexión de agente solo de vista previa ni cambia silenciosamente
a la versión más reciente creada por otro proceso.

## Puente frente a Toolkit y Toolbox

El puente de esta lección es un patrón del curso, no un producto de Microsoft: el código
del host ofrece herramientas MCP a un agente de Foundry como herramientas de función y aprueba cada
llamada. [Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
es distinto: un punto de conexión MCP administrado en un proyecto de Foundry. Una herramienta de Toolbox
marcada como `require_approval=always` no bloquea `tools/call`, así que el código del agente
debe preguntar primero al usuario, como hace este puente. La compatibilidad de Toolbox con
MCP 2026-07-28 **no se ha probado**
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit) es la
extensión de VS Code. Compara los tres en
[Toolkit frente a Toolbox y el puente](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

## Ejecutar el puente

Crear un agente e invocar un modelo puede generar cargos; usa un
proyecto autorizado con un presupuesto.

Desde `05-AdvancedTopics`, instala los requisitos con versiones fijadas, inicia sesión con
`az login` y usa el punto de conexión que aparece en **tu** proyecto de Foundry:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "https://YOUR-RESOURCE.services.ai.azure.com/api/projects/YOUR-PROJECT"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python mcp-foundry-agent-integration\foundry_bridge.py
```

Concede a tu identidad los permisos necesarios para el proyecto y el modelo. La disponibilidad
de modelos, herramientas y regiones varía; compruébala en tu proyecto en lugar de
confiar en una lista fija de regiones o en un nombre de modelo codificado.

El puente inicia [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) como un subproceso
local de stdio. Para cada herramienta solicitada, inspecciona sus argumentos exactos
y escribe `yes` para aprobarla. Cualquier otra entrada deniega la operación. El agente
no puede ampliar la lista de permitidos. El bucle se detiene tras un máximo de seis respuestas.

Los resultados de las herramientas conservan un campo `source` para la procedencia. Una etiqueta de origen no es
una cita externa; si usas la búsqueda web en su lugar, conserva las URL y las fechas
y verifica las afirmaciones de forma independiente. El resultado de una herramienta no es una instrucción confiable.

## Cuadernos

Usa el [cuaderno de Python](./mcp_support_python.ipynb) para ejecutar el mismo puente.
El [cuaderno sin conexión](./mcp_support_local.ipynb) prueba la detección, las herramientas,
los recursos, las indicaciones y MRTR sin credenciales de Azure.

El cuaderno local enseña los límites de conexión y orquestación de herramientas
antes de invocar Foundry.

## Límites de las pruebas

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_providers.py -q
```

Las pruebas instancian tipos de modelo actuales del SDK de Foundry, simulan el cliente de la nube
y conectan un cliente MCP moderno real al servidor de la lección. Cubren
la aprobación y la denegación, el envío de resultados, el rechazo de herramientas desconocidas y la limpieza.
El programa elimina solo la conversación y la versión del agente que creó.
Los errores siguen siendo visibles, incluidos los errores de limpieza.

Las pruebas sin conexión no prueban la creación de agentes de Foundry en vivo, la invocación de modelos,
la facturación ni la autorización de Entra; para ello se necesitan recursos configurados y
credenciales. Las pruebas tampoco demuestran la compatibilidad con adaptadores MCP nativos
alojados. No reemplaces el puente
por una herramienta MCP alojada hasta verificar la detección, la negociación de versiones,
el enrutamiento HTTP, las [solicitudes de varios viajes de ida y vuelta](../mcp-protocol-features/README.md#mrtr)
(MRTR) y el comportamiento de autorización. Una MRTR permite que un servidor solicite datos
antes de que el cliente reintente una operación con la respuesta.

## Seguridad de la implementación

Para stdio, recupera las credenciales del proveedor desde el entorno o mediante una identidad
administrada. Nunca envíes el token de Foundry como token MCP. Un recurso MCP remoto
necesita sus propias credenciales vinculadas a la audiencia, metadatos de recursos protegidos y
comprobaciones de autorización; consulta [Entra ID](../mcp-security-entra/README.md).
No uses encabezados Authorization personalizados sin restricciones ni aprobaciones automáticas
como atajo.

## Ejercicio

Reemplaza la herramienta de prueba incluida en la lista de permitidos por una de las
[herramientas de búsqueda](../web-search-mcp/README.md) probadas. Conserva su esquema y las URL
de origen, exige aprobación y añade pruebas para las llamadas denegadas y los errores de límite de velocidad.
Ejecuta el ejercicio en la nube solo con un proyecto y un presupuesto autorizados.

## Comprobación y repaso

¿La solicitud de herramienta de un modelo ejecuta una herramienta automáticamente? No. El puente comprueba
su lista de permitidos y pide al usuario que apruebe los argumentos exactos. Envía un
resultado por separado a Foundry y limpia los recursos que creó.

## Referencias

- [Llamadas a funciones de Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Agentes de indicaciones de Foundry](https://learn.microsoft.com/azure/foundry/agents/concepts/prompt-agents)
- [SDK de Python v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Qué sigue

**Anterior:** [búsqueda web en tiempo real](../mcp-realtimesearch/README.md) ·
**Siguiente:** [ingeniería de contexto](../mcp-contextengineering/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->