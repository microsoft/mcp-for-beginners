# Llamar directamente a un modelo

Esta lección está dirigida a [la especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Usa Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.65.0**, y
`azure-identity` **1.27.1**, fijados en [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avanzado · Duración estimada: 60–120 minutos**, sin contar la configuración, las descargas
y el aprovisionamiento en la nube. Completa [el módulo 09](../../09-CaseStudy/README.md)
y prepara el [entorno de pruebas local](../README.md#run-and-validate).
Un proveedor de modelos ofrece el servicio que genera respuestas del modelo.
La Responses API es la interfaz del proveedor que se usa aquí para solicitar la generación.

## Objetivos de aprendizaje

- Seleccionar parámetros de generación para extracción, explicación e ideación.
- Limitar el tamaño de la entrada y la salida, la latencia y el costo.
- Integrarse directamente con un proveedor en lugar de usar MCP Sampling, obsoleto.
- Distinguir los objetivos de reproducibilidad de las garantías que un servicio de modelos no ofrece.
- Mantener la aprobación humana y las credenciales del proveedor fuera de las entradas no confiables del modelo.

## Arquitectura

El [servidor de generación](../../../../05-AdvancedTopics/samples/generation_server.py) expone una `generate`
herramienta mediante el SDK oficial de MCP. Llama a una implementación configurada de Microsoft Foundry
a través de la Responses API compatible con OpenAI. MCP transporta
la solicitud y el resultado de la herramienta; no elige ni ejecuta el modelo.

| Tarea | Nivel de razonamiento | Tokens de salida máximos |
| --- | --- | --- |
| `extract` | `none` | 256 |
| `explain` | `low` | 512 |
| `brainstorm` | `medium` | 768 |

Son preajustes de la aplicación, no campos de MCP ni parámetros compatibles en todos los
modelos. Este ejemplo usa el nivel de razonamiento de GPT-5 a través de la Responses API;
selecciona una implementación que admita ambos. Un nivel mayor puede aumentar la latencia y el
uso de tokens de `max_output_tokens` razonamiento. El
límite incluye el razonamiento y la salida visible, por lo que una respuesta puede quedar incompleta si el presupuesto es demasiado bajo.
Los parámetros no compatibles deben producir un error visible; no vuelvas a intentar silenciosamente con otro
modelo ni elimines los controles.

El nivel de razonamiento controla cuánto razona el modelo; no es un control de
aleatoriedad y **no garantiza una salida determinista**. Los cambios de versión del proveedor,
la infraestructura y las operaciones no deterministas pueden cambiar las respuestas.
Fija una versión de implementación cuando sea compatible, registra las entradas de evaluación y los identificadores del proveedor
y compara las métricas de calidad en lugar de prometer una
reproducción idéntica byte por byte.

## Ejecutar con tu implementación

Invocar el modelo configurado puede generar cargos; usa una implementación autorizada
y un presupuesto.

Desde `05-AdvancedTopics`, instala los requisitos fijados, inicia sesión con
`az login`y configura el endpoint y **el nombre real de tu implementación**:

```powershell
$env:FOUNDRY_INFERENCE_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python samples\generation_server.py
```

El endpoint debe usar HTTPS y terminar en `/openai/v1/`. `DefaultAzureCredential`
obtiene un token para el servicio de Foundry; no se incluye ninguna clave de API ni token de acceso de usuario
en un argumento de herramienta. Concede únicamente el rol necesario para invocar modelos.
Ejecuta este proceso stdio desde un host MCP o configura el host para que lo inicie.
No envíes instrucciones de formato libre que contengan credenciales o datos personales.

El servidor valida la longitud de la entrada y la enumeración de tareas, reenvía una
implementación explícita y un preajuste con límites, y rechaza las respuestas incompletas o vacías del proveedor.
Los errores del proveedor se convierten en fallos de herramientas MCP, en lugar de una respuesta
inventada. Revisa la política de errores y reintentos antes de añadir reintentos automáticos a
una operación de pago.

## Probar sin acceso a la nube

```powershell
python -m pytest tests\test_providers.py -q
```

Las pruebas inyectan un proveedor simulado y verifican los parámetros reales de la solicitud del SDK,
el manejo de respuestas incompletas y la propagación de errores. No prueban la generación en vivo de
Foundry, que requiere una implementación configurada y credenciales.
Las pruebas simuladas no demuestran la disponibilidad regional, la compatibilidad del modelo ni la
autorización en vivo.

## Control humano

La configuración de generación no constituye consentimiento, y una llamada al modelo no es gratis. Mantén separados tres
aspectos:

| Aspecto | Dónde se enseña |
| --- | --- |
| **Costo**: limitar tokens, latencia, concurrencia y gasto del proveedor | [Escalado: límites de costo del proveedor](../mcp-scaling/README.md) y los preajustes anteriores |
| **Consentimiento**: aprobar antes de que una herramienta envíe mensajes, gaste dinero o modifique datos | [Prácticas de seguridad: evaluar una solicitud de herramienta](../../02-Security/README.md#practice-assess-a-tool-request) |
| **Entrada faltante**: el servidor necesita un valor no sensible del usuario | [Solicitudes de varios intercambios 3.18](../../03-GettingStarted/18-multi-round-trip/README.md) |

Usa 3.18 solo para recopilar la entrada faltante. El servidor devuelve
`resultType: "input_required"` con una solicitud de elicitación, y el cliente
vuelve a intentar la llamada original con la respuesta del usuario. Esa respuesta es una entrada, no una
aprobación para gastar dinero, y no es MCP Sampling: en esta lección se llama directamente al
proveedor del modelo.
Usa stderr u OpenTelemetry para los registros operativos; si mantienes el registro
del protocolo, respeta el nivel de registro del llamador para cada solicitud
`io.modelcontextprotocol/logLevel` y no emitas registros del protocolo sin él.

## Ejercicio

Añade un preajuste para resúmenes, con un presupuesto de salida menor, y pruébalo. Evalúalo
con las mismas entradas que `explain`, mide la latencia y la calidad de las respuestas, y
registra la versión de implementación. Explica por qué cambiar el nivel de razonamiento no garantiza la
corrección ni el determinismo.

## Nota sobre funciones heredadas

MCP Sampling está obsoleto en `2026-07-28`; las nuevas implementaciones deben llamar
directamente a las API del proveedor. Durante el mantenimiento de compatibilidad, las solicitudes de sampling
usan MRTR en lugar de `sampling/createMessage` llamadas no solicitadas. No añadas una capacidad de
sampling al ejemplo.

## Comprobación y resumen

¿Configurar el nivel de razonamiento en `none` garantiza que se obtenga la misma respuesta cada vez?
No. La implementación y el proveedor aún pueden producir variaciones. MCP transporta la solicitud de la
herramienta; el proveedor configurado genera la respuesta y debe aplicar sus propios controles de acceso
y costos.

## Referencias

- [Funciones obsoletas](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Endpoint de Foundry compatible con OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/switching-endpoints)

## ¿Qué sigue?

**Anterior:** [enrutamiento](../mcp-routing/README.md) ·
**Siguiente:** [escalado](../mcp-scaling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->