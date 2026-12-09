# Integrar MCP con servicios de IA empresariales

Esta lección está dirigida a [la especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Usa Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, y
`azure-ai-ml` **1.35.2**, fijados en [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avanzado · Tiempo estimado: 60–120 minutos**, sin incluir la configuración, las descargas
ni el aprovisionamiento en la nube. Completa [el módulo 09](../../09-CaseStudy/README.md)
antes de volver a esta lección. Para el entorno de pruebas local, sigue la
[configuración del módulo](../README.md#run-and-validate).
El control de acceso basado en roles (RBAC) concede permisos mediante roles asignados.
Microsoft Foundry ofrece servicios para crear aplicaciones de IA. Azure
Machine Learning (Azure ML) ofrece servicios para administrar trabajos y modelos de ML.

## Objetivos de aprendizaje

- Invocar un modelo configurado de Azure OpenAI/Foundry desde una herramienta MCP.
- Conectar un agente de Microsoft Foundry a herramientas mediante el cliente MCP oficial.
- Enviar una canalización de Azure ML configurada por un operador y exponer metadatos del modelo.
- Mantener las credenciales de la nube y la selección de recursos fuera de las entradas controladas por el modelo.

## Elegir un ejemplo

Estos archivos fuente usan SDK actuales. Sus pruebas usan proveedores simulados y
clientes MCP oficiales:

| Integración | Fuente | Límite |
| --- | --- | --- |
| Generación directa con modelo | [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | La herramienta MCP invoca una implementación configurada de la API Responses |
| Orquestación de agentes de Foundry | [foundry_bridge.py](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | El host asigna las llamadas a funciones aprobadas a MCP moderno |
| Azure Machine Learning | [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | El servidor local expone un trabajo revisado y la versión exacta del modelo registrado |

MCP transporta solicitudes, esquemas y resultados. La inferencia del modelo, el
estado de la conversación del agente y el cómputo de ML siguen siendo servicios externos al protocolo.
Ni el descubrimiento ni una anotación de herramienta otorgan permiso para usarlos.

## Configuración directa del modelo y del agente

Sigue [la generación con proveedor directo](../mcp-sampling/README.md) para el
punto de conexión compatible con OpenAI y [la integración de Foundry](../mcp-foundry-agent-integration/README.md)
para el punto de conexión del proyecto. Usa el nombre real de la implementación de tu recurso,
no un nombre de modelo copiado de un tutorial. Los tipos de puntos de conexión no son intercambiables.

`DefaultAzureCredential` usa tu identidad de desarrollo autorizada o una
identidad administrada de la implementación. Concede solo los roles que requiere cada servicio.
El token de portador del servicio del modelo no es un token de acceso MCP; no lo pases
a otro recurso.

## Configuración de Azure ML

El ejemplo de ML no acepta ninguna suscripción, modelo, ruta de sistema de archivos
ni trabajo ejecutable arbitrarios en los argumentos de la herramienta. El operador configura:

| Variable | Valor |
| --- | --- |
| `AZURE_SUBSCRIPTION_ID` | Suscripción que contiene el área de trabajo |
| `AZURE_RESOURCE_GROUP` | Grupo de recursos del área de trabajo |
| `AZURE_ML_WORKSPACE` | Área de trabajo existente |
| `AZURE_ML_JOB_FILE` | Ruta absoluta al YAML revisado del trabajo o la canalización |
| `AZURE_ML_MODEL_NAME` | Nombre de modelo registrado existente |
| `AZURE_ML_MODEL_VERSION` | Versión exacta del modelo registrado |

Desde `05-AdvancedTopics`, con los requisitos fijados instalados y una
identidad autorizada:

```powershell
python samples\ml_server.py
```

Configura tu host MCP para iniciar ese comando stdio. `model_metadata` lee
la identidad y la versión del modelo configurado. `submit_pipeline` llama a
`MLClient.jobs.create_or_update` con el trabajo cargado por `load_job`; la herramienta
devuelve el nombre, el ID y el estado del envío, en lugar de afirmar que se completó.
El YAML revisado debe hacer referencia a cómputo, entornos y entradas autorizados.

**El envío de una canalización tiene efectos secundarios y puede generar cargos.** Exige la aprobación del host
y RBAC de Azure antes de la ejecución. Las anotaciones destructivas/no idempotentes
son indicaciones, no un mecanismo de cumplimiento. No expongas este proceso local
como servicio remoto sin autenticación ni vuelvas a intentar automáticamente un
envío de resultado incierto. Implementar un nuevo punto de conexión de modelo en línea es deliberadamente
una tarea del operador, no un efecto secundario oculto dentro del descubrimiento del modelo.

## Validación y ejercicio

```powershell
python -m pytest tests\test_providers.py -q
```

Las pruebas usan tipos de modelo de SDK actuales y simulaciones para operaciones de pago o en la nube.
No prueban la generación en vivo de Foundry, la creación de agentes, el envío a Azure ML,
el acceso a modelos ni la implementación. Prueba esas operaciones con credenciales y
recursos aprovisionados; el comportamiento simulado no demuestra que los permisos reales ni la disponibilidad
del modelo estén garantizados.

Elige una integración y traza sus límites de identidad, consentimiento, retención de datos y
costos. Prueba un fallo del proveedor y una operación denegada antes de ejecutar
el ejercicio en vivo. Conserva los ID de trabajo devueltos para que un operador pueda inspeccionar o
cancelar el trabajo sin volver a enviarlo.

## Comprobación y resumen

Si `submit_pipeline` devuelve un ID de trabajo, ¿se ha completado el entrenamiento? No. El ID
confirma el envío, no su finalización; inspecciona por separado el estado del trabajo. El
host debe aprobar el efecto secundario, y las credenciales de la nube siguen siendo independientes de
la autorización de MCP.

## Referencias

- [Azure ML SDK 1.35.2](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme)
- [Llamadas a funciones de Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Compatibilidad del SDK de Azure OpenAI](https://learn.microsoft.com/azure/foundry/openai/supported-languages)

## Qué sigue

**Anterior:** [Estudio de caso del módulo 09](../../09-CaseStudy/README.md) ·
**Siguiente:** [contenido multimodal](../mcp-multi-modality/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->