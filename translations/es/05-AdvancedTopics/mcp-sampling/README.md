# Llamar directamente a un modelo

Esta lección tiene como objetivo [especificación de MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Usa Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**, y
`azure-identity` **1.27.0**, fijado en [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avanzado · Tiempo estimado: 60–120 minutos**, sin incluir la configuración, las descargas,
ni el aprovisionamiento en la nube. Completa [Módulo 09](../../09-CaseStudy/README.md)
y prepara el [entorno de pruebas local](../README.md#run-and-validate).
Un proveedor de modelos proporciona el servicio que genera respuestas del modelo.
Responses API es la interfaz del proveedor que se utiliza aquí para solicitar la generación.

## Objetivos de aprendizaje

- Seleccionar parámetros de generación para extracción, explicación e ideación.
- Limitar el tamaño de entrada, el tamaño de salida, la latencia y el costo.
- Integrarse directamente con un proveedor en lugar de usar MCP Sampling, que está obsoleto.
- Separar los objetivos de reproducibilidad de las garantías que un servicio de modelos no ofrece.
- Mantener la aprobación humana y las credenciales del proveedor fuera de las entradas no confiables del modelo.

## Arquitectura

El [servidor de generación](../../../../05-AdvancedTopics/samples/generation_server.py) expone una `generate`
herramienta mediante el SDK oficial de MCP. Llama a una implementación configurada de un modelo de Microsoft Foundry
a través de Responses API, compatible con OpenAI. MCP transporta
la solicitud y el resultado de la herramienta; no selecciona ni ejecuta el modelo.

| Tarea | Temperatura | Número máximo de tokens de salida |
| --- | --- | --- |
| `extract` | 0.0 | 256 |
| `explain` | 0.3 | 512 |
| `brainstorm` | 0.8 | 768 |

Estos son ajustes preestablecidos de la aplicación, no campos de MCP ni parámetros de modelo compatibles universalmente
parámetros. Selecciona una implementación que admita `temperature` y la
API. Los parámetros no compatibles deben generar un error visible; no vuelvas a intentarlo silenciosamente con
otro modelo ni elimines controles. Para los modelos de razonamiento con controles
diferentes, implementa una política del proveedor probada por separado.

La temperatura cero reduce la variación, pero **no garantiza un resultado determinista
de salida**. Los cambios de versión del proveedor, la infraestructura y las operaciones no deterministas
pueden cambiar las respuestas. Fija una versión de implementación cuando sea posible,
registra las entradas de evaluación y los identificadores del proveedor, y compara las métricas
de calidad en lugar de prometer una reproducción byte por byte.

## Ejecutar con tu implementación

Invocar el modelo configurado puede generar cargos; usa una implementación autorizada
y un presupuesto.

Desde `05-AdvancedTopics`, instala los requisitos fijados, inicia sesión con
`az login`y configura el punto de conexión y **el nombre real de tu implementación**:

```powershell
$env:FOUNDRY_INFERENCE_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python samples\generation_server.py
```

El punto de conexión debe usar HTTPS y terminar en `/openai/v1/`. `DefaultAzureCredential`
obtiene un token para el servicio Foundry; no se incluye ninguna clave de API ni token de acceso de usuario
en un argumento de herramienta. Concede únicamente el rol necesario para invocar el modelo.
Ejecuta este proceso de stdio desde un host MCP o configúralo para que el host lo inicie.
No envíes indicaciones de texto libre que contengan credenciales o datos personales.

El servidor valida la longitud de la entrada y la enumeración de tareas, reenvía una implementación explícita
y un ajuste preestablecido con límites, y rechaza las respuestas incompletas o vacías del proveedor.
Los errores del proveedor se convierten en errores de la herramienta MCP, en lugar de una respuesta
inventada. Revisa la política de errores y reintentos antes de añadir reintentos automáticos a
una operación de pago.

## Probar sin acceso a la nube

```powershell
python -m pytest tests\test_providers.py -q
```

Las pruebas inyectan un proveedor simulado y comprueban los parámetros reales de la solicitud del SDK,
el manejo de respuestas incompletas y la propagación de errores. No prueban la generación en vivo de
Foundry, que requiere una implementación configurada y credenciales.
Las pruebas simuladas no determinan la disponibilidad regional, la compatibilidad del modelo ni
la autorización en vivo.

## Control humano

Los ajustes de generación no equivalen al consentimiento, y una llamada al modelo no es gratis. Mantén separados tres
aspectos:

| Aspecto | Dónde se enseña |
| --- | --- |
| **Costo**: limita los tokens, la latencia, la concurrencia y el gasto en el proveedor | [Escalado: límites de costos del proveedor](../mcp-scaling/README.md) y los ajustes preestablecidos anteriores |
| **Consentimiento**: aprueba antes de que una herramienta envíe mensajes, gaste dinero o modifique datos | [Prácticas de seguridad: evalúa una solicitud de herramienta](../../02-Security/README.md#practice-assess-a-tool-request) |
| **Información faltante**: el servidor necesita del usuario un valor no confidencial | [solicitudes de varias rondas](../../03-GettingStarted/18-multi-round-trip/README.md) |

Usa 3.18 solo para recopilar la información faltante. El servidor devuelve
`resultType: "input_required"` con una solicitud de elicitación, y el cliente
vuelve a intentar la llamada original con la respuesta del usuario. Esa respuesta es una entrada, no una
aprobación para gastar dinero, y no es MCP Sampling: en esta lección se llama directamente al
proveedor del modelo.
Usa stderr o OpenTelemetry para los registros operativos; si mantienes el registro
del protocolo, respeta el nivel por solicitud del llamante
`io.modelcontextprotocol/logLevel` y no emitas registros de protocolo si no lo ha indicado.

## Ejercicio

Añade un ajuste preestablecido probado para resumir, con un presupuesto de salida menor. Evalúalo
con las mismas entradas que `explain`y mide la latencia y la calidad de las respuestas, además de
registrar la versión de implementación. Explica por qué una temperatura más baja no garantiza
la corrección ni el determinismo.

## Nota sobre versiones heredadas

MCP Sampling está obsoleto en `2026-07-28`; las nuevas implementaciones deben llamar directamente a las API del
proveedor. Durante el mantenimiento de compatibilidad, las solicitudes de sampling
usan MRTR en lugar de `sampling/createMessage` llamadas no solicitadas. No añadas una capacidad de
sampling al ejemplo.

## Comprobación y resumen

¿Configurar la temperatura en cero garantiza siempre la misma respuesta? No.
La implementación y el proveedor aún pueden producir variaciones. MCP transporta la
solicitud de la herramienta; el proveedor configurado genera la respuesta y debe aplicar
sus propios controles de acceso y costos.

## Referencias

- [Funciones obsoletas](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Punto de conexión de Foundry compatible con OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/switching-endpoints)

## Qué sigue

**Anterior:** [enrutamiento](../mcp-routing/README.md) ·
**Siguiente:** [escalado](../mcp-scaling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->