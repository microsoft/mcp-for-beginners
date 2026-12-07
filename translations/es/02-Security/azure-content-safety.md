# Seguridad avanzada de MCP con Azure Content Safety

Esta lección está dirigida a la [especificación de MCP 2026-07-28][mcp-spec].
Aplica los [requisitos de autorización](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
y las [mejores prácticas de seguridad](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
actuales antes de añadir la inspección de contenido. El filtrado de contenido es una capa de defensa,
no una prueba de que una operación esté autorizada ni de que el resultado de una herramienta sea seguro.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Nivel:** Concepto de nivel principiante a intermedio. **Tiempo estimado:** 20 minutos,
sin incluir la configuración.

**Requisitos previos:** Completa primero la [lección de seguridad](./README.md). Un
**intento de jailbreak** busca que un sistema de IA ignore sus medidas de protección.
La inspección de contenido comprueba si hay riesgos en el texto; no decide si quien realiza la solicitud
tiene permiso. Este concepto no requiere una cuenta ni una implementación de Azure.

## Objetivos de aprendizaje

Después de leer este concepto, podrás:

- Describe cómo la inspección del contenido puede ayudar a identificar texto riesgoso.
- Explica por qué un resultado satisfactorio de la inspección no reemplaza la autorización.

Para JWT y MRTR, consulta los [términos avanzados](./README.md#terms-for-the-advanced-references).

> **Riesgo MCP de OWASP abordado**: [MCP06 - Subversión del flujo de intención](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Azure Content Safety ofrece varias herramientas poderosas que pueden mejorar la seguridad de sus implementaciones MCP. Para experiencia práctica de implementación, consulte [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/) Campamento 3: Seguridad de E/S.

## Escudos de solicitud (Prompt Shields)

Los AI Prompt Shields de Microsoft ayudan a detectar intentos directos e indirectos de inyección de prompts
mediante:

1. **Detección avanzada**: Utiliza aprendizaje automático para identificar instrucciones maliciosas incrustadas en contenido.
2. **Enfoque resaltado (Spotlighting)**: Transforma el texto de entrada para ayudar a los sistemas de IA a distinguir entre instrucciones válidas y entradas externas.
3. **Delimitadores y marcado de datos**: Marca límites entre datos confiables y no confiables.
4. **Integración con Content Safety**: Trabaja con Azure AI Content Safety para detectar intentos de jailbreak y contenido dañino.
5. **Actualizaciones continuas**: Microsoft actualiza regularmente los mecanismos de protección contra amenazas emergentes.

## Implementación de Azure Content Safety con MCP

Una aplicación puede combinar varios controles:
- Escanear las entradas antes de procesarlas
- Validar las salidas antes de devolverlas
- Usar listas negras para patrones dañinos conocidos
- Aprovechar los modelos de content safety continuamente actualizados de Azure

## Preservar los límites de solicitud y confianza

Autorice cada solicitud de forma independiente. Valide los campos `_meta` requeridos
y los encabezados HTTP `MCP-Protocol-Version`, `Mcp-Method` y `Mcp-Name` aplicables
antes de despacharla. No hay handshake de MCP ni sesión de protocolo.
Use `server/discover`, argumentos explícitos para las herramientas e identificadores de estado
vinculados al principal, tal como se describe en la [lista de verificación del módulo](./README.md#secure-the-current-request-model).

Trata los documentos recuperados y la salida de las herramientas como datos no confiables incluso después de que un
clasificador los acepte. Restringe los permisos de las herramientas, limita el acceso al sistema de archivos
y exige aprobación para las acciones sensibles. Un detector puede pasar por alto una inyección;
nunca debe conceder nuevos permisos ni reemplazar la validación de JWT/alcance.
Los reintentos de MRTR requieren una nueva autorización y comprobaciones del contenido.

## Comprueba tu comprensión

Un solicitante autorizado pide un resumen de un documento recuperado. Un servicio de
inspección de contenido no marca el documento, pero este contiene una instrucción
para enviar otros archivos a otro lugar. ¿Debería el asistente enviarlos?

**Respuesta:** No. Un detector puede no detectar un ataque, y un resultado aprobado no
otorga permiso para enviar archivos. Trata el documento como no confiable y autoriza
por separado y, cuando corresponda, solicita aprobación para la acción propuesta.

## Recursos de Azure Content Safety

Para aprender más sobre cómo implementar Azure Content Safety con sus servidores MCP, consulte estos recursos oficiales:

1. [Documentación de Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - Documentación oficial de Azure Content Safety.
2. [Documentación de Prompt Shield](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Aprende a prevenir ataques de inyección de prompts.
3. [Referencia de la API de Content Safety](https://learn.microsoft.com/rest/api/contentsafety/operation-groups) - Referencia detallada de la API para implementar Content Safety.
4. [Inicio rápido: Azure Content Safety con C#](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?pivots=programming-language-csharp) - Guía de implementación rápida con C#.
5. [Bibliotecas cliente de Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text) - Bibliotecas cliente para varios lenguajes de programación.
6. [Detección de intentos de jailbreak](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Orientación específica para detectar y prevenir intentos de jailbreak.
7. [Procedimientos recomendados de seguridad de Azure AI](https://learn.microsoft.com/azure/security/fundamentals/ai-security-best-practices) - Orientación de defensa en profundidad, incluido el filtrado de contenido y Prompt Shields.

Para una implementación más detallada, vea nuestra [Guía de implementación de Azure Content Safety](./azure-content-safety-implementation.md).

## Idea clave

La inspección del contenido ayuda a identificar texto riesgoso, pero no convierte el contenido no confiable
en una instrucción autorizada.

## Qué sigue

- Anterior: [Lección de seguridad](./README.md)
- Siguiente opcional: [Patrón de implementación de Azure Content Safety](./azure-content-safety-implementation.md)
- Volver a: [Descripción general del módulo de seguridad](./README.md)
- Continúa el recorrido principal: [Autenticación simple](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->