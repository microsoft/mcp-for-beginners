# Dónde se trasladó la lección 3.14: preguntar a un usuario o a un modelo

Esta lección está dirigida a [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Se eliminaron los ejemplos independientes de resúmenes para blogs y
descripciones de productos. Sampling está obsoleto según SEP-2577, incluso cuando su contenido se envía
mediante una solicitud de varios intercambios (MRTR). Las nuevas implementaciones deberían usar
las API directas de los proveedores de modelos. Consulta el [registro de funciones obsoletas](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
y el [registro de cambios de revisión](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Qué lo reemplazó

Elige la fila que corresponda a lo que quieres hacer:

| Quieres… | Ve a | Por qué |
| --- | --- | --- |
| **Preguntar a un usuario** por un valor faltante que no sea confidencial | [3.18 solicitudes de varios intercambios](../18-multi-round-trip/README.md) | El servidor devuelve un resultado `input_required` con una solicitud de elicitación, y el cliente vuelve a intentarlo con la respuesta del usuario. Los ejemplos de Python, TypeScript y C# se pueden ejecutar. |
| **Pedir a un modelo** que genere texto desde tu servidor | [5.6 Llamar directamente a un modelo](../../05-AdvancedTopics/mcp-sampling/README.md) | El servidor controla la configuración del proveedor, los límites de costos y las credenciales. Esto también reemplaza la comparación directa con los LLM que se eliminó. |
| **Pedir a un modelo** desde tu cliente o host | [3.3 Clientes de LLM](../03-llm-client/README.md) | El cliente conserva las credenciales del proveedor, la selección del modelo y la aprobación de herramientas. Los ejemplos abarcan Python, TypeScript, C#, Java y Rust. |
| **Dar contexto al servidor**, por ejemplo, qué documento usar | [3.17 núcleo sin estado](../17-stateless-core/README.md) y [5.4 contexto explícito](../../05-AdvancedTopics/mcp-root-contexts/README.md) | Usa argumentos permitidos, URI de recursos y referencias vinculadas al solicitante en lugar de una capacidad Roots. |

Mantén opaco el estado de continuación y devuélvelo sin cambios. La integridad y
la caducidad del estado no sustituyen la autorización del solicitante ni evitan escrituras duplicadas:
autoriza cada reintento y usa idempotencia duradera vinculada al solicitante para las mutaciones.
Las [comprobaciones compartidas de Python](../tests/python/README.md#protocol-and-security-checks)
conservan la cobertura de manipulación, caducidad, vinculación de solicitud/solicitante y repetición con un
dispositivo de prueba que solo usa elicitación.

Esta ruta se mantiene como nota de reemplazo para los marcadores existentes. Aquí ya no queda ninguna
tarea de Sampling ni ningún ejemplo ejecutable de Sampling.

## Qué sigue

Continúa con [MCP Apps](../15-mcp-apps/README.md) o vuelve a
[la ruta de aprendizaje](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->