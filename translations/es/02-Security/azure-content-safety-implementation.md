# Implementación de Azure Content Safety con MCP

Esta lección está dirigida a la [especificación MCP 2026-07-28][mcp-spec].
Aplica los [requisitos de autorización](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
y las [prácticas recomendadas oficiales de seguridad](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).
Describe un patrón de integración, no una implementación ejecutable del SDK de Azure.
El ejemplo local de autorización que lo acompaña no implementa ningún recurso de Azure.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Nivel:** Referencia de diseño intermedia. **Tiempo estimado:** 20 minutos,
sin contar la configuración.

**Requisitos previos:** Lee [los conceptos de Azure Content Safety](./azure-content-safety.md)
y completa la [lección de seguridad](./README.md). **Middleware** es código que
se ejecuta como parte del procesamiento de solicitudes; un **clasificador** analiza el contenido para detectar
posibles riesgos. El resultado de un clasificador no otorga autorización. Consulta los
[términos avanzados](./README.md#terms-for-the-advanced-references) para conocer los términos de las
solicitudes OAuth. Esta página describe dónde deben realizarse las comprobaciones; no es una
implementación ejecutable del SDK de Azure. Usa la guía de inicio rápido de Azure enlazada para configurar el servicio.

## Objetivos de aprendizaje

Después de leer esta referencia de diseño, podrás:

- Coloque la inspección del contenido y la autorización en un flujo de solicitudes.
- Describa qué hacer cuando se agota el tiempo de espera de una comprobación de inspección obligatoria.

> **Riesgo MCP de OWASP Abordado**: [MCP06 - Subversión del Flujo de Intención](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Para fortalecer la seguridad de MCP contra la inyección de indicaciones, el envenenamiento de herramientas y otras vulnerabilidades específicas de IA, se recomienda encarecidamente integrar Azure Content Safety. Esta guía de implementación está alineada con el [Taller MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) Campamento 3: Seguridad de E/S.

## Integración con el Servidor MCP

Para integrar Azure Content Safety con su servidor MCP, agregue el filtro de seguridad de contenido como middleware en su canal de procesamiento de solicitudes:

1. Inicialice el filtro durante el inicio del servidor.
2. Autentique cada solicitud, valide los ámbitos y argumentos, y compruebe sus
   `Host`, `Origin`, `_meta` reservados y los encabezados HTTP reflejados.
3. Inspeccione el contenido no confiable antes de ejecutar la herramienta. Mantenga los permisos de operación
   independientes de la decisión del clasificador de contenido.
4. Inspeccione el contenido saliente antes de devolverlo, incluido el contenido obtenido
   de herramientas posteriores. Preserve el sobre `resultType` del protocolo.
5. Registre eventos de seguridad redactados y alerte sobre violaciones de políticas sin
   registrar tokens, datos personales ni contenido sensible sin procesar.
6. Si falla la inspección, detenga la acción protegida y devuelva un
   error explícito. Nunca continúe como si se hubiera superado una comprobación de seguridad.

MCP `2026-07-28` no tiene un protocolo de enlace de inicialización ni una sesión de protocolo. Usa
`server/discover` y argumentos explícitos o manejadores vinculados al principal. Para
MRTR, vuelve a autorizar e inspecciona el contenido en cada reintento; verifica el elemento protegido
`requestState` antes de usarlo. Consulta la
[lista de comprobación del modelo de solicitud](./README.md#secure-the-current-request-model).

La inspección del contenido puede ayudar a identificar texto inseguro o adversario, pero no puede
garantizar la detección del envenenamiento de herramientas, la exfiltración de datos o el contenido dañino.
Usa comprobaciones de integridad de herramientas, controles de acceso y gestión de resultados como
defensas independientes.

## Comprobar una ruta de fallo

Supongamos que el servicio de inspección agota el tiempo de espera antes de que una herramienta realice una acción
que tu política exige inspeccionar. Detén esa acción y devuelve un
error explícito en lugar de tratar el tiempo de espera agotado como un resultado satisfactorio. Reintenta solo
después de que se autorice una nueva solicitud y la inspección se complete correctamente.

## Mejores Prácticas para la Integración de Azure Content Safety

1. **Listas de bloqueo personalizadas**: Crea listas de bloqueo personalizadas específicamente para patrones de inyección de MCP
2. **Ajuste de la gravedad**: Ajusta los umbrales de gravedad según tu caso de uso específico y tu tolerancia al riesgo
3. **Cobertura integral**: Aplica comprobaciones de seguridad del contenido a todas las entradas y salidas
4. **Almacenamiento en caché**: Identifica los resultados de la inspección por contenido, versión de la política/modelo y
   límite del tenant. Respeta `ttlMs`/`cacheScope` para los resultados de MCP; no reutilices
   contenido ni decisiones de autorización almacenados en caché de otro principal.
5. **Comportamiento ante fallos**: Deniega el acceso por defecto a las operaciones que requieren inspección
   cuando el servicio agote el tiempo de espera o no esté disponible; devuelve un error explícito
6. **Comentarios de los usuarios**: Proporciona comentarios claros a los usuarios cuando se bloquee contenido por motivos de seguridad
7. **Mejora continua**: Actualiza periódicamente las listas de bloqueo y los patrones según las amenazas emergentes

Los clasificadores no previenen de forma fiable todas las inyecciones de instrucciones. Trata el
contenido aceptado como no confiable, aplica el principio de mínimo privilegio, limita el acceso al sistema de archivos después de
resolver los enlaces simbólicos y mantén la aprobación humana para las acciones sensibles.

## Recursos Adicionales

### Guía de Seguridad MCP de OWASP
- [Guía de Seguridad MCP Azure de OWASP](https://microsoft.github.io/mcp-azure-security-guide/) - Las 10 principales amenazas MCP de OWASP con implementación en Azure
- [MCP06 - Inyección de Indicación](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/) - Patrones detallados de mitigación de inyección de indicaciones
- [Taller MCP Security Summit](https://azure-samples.github.io/sherpa/) - Campamento 3 práctico: Seguridad de E/S cubre la seguridad de contenido

### Documentación de Azure
- [Resumen de Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Documentación de Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Inicio Rápido de Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text)

## Conclusión

Revise el contenido como una capa independiente y detenga las acciones protegidas cuando falle una
inspección requerida. Siga autorizando las solicitudes y restringiendo el acceso a las herramientas.

## Qué Sigue

- Anterior: [Conceptos de Azure Content Safety](./azure-content-safety.md)
- Volver a: [Lección de seguridad](./README.md)
- Continúa el recorrido principal: [Autenticación simple](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->