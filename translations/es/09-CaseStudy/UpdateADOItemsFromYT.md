# Estudio de Caso: Actualización de Elementos de Azure DevOps con Datos de YouTube usando MCP

> **Aviso:** Existen herramientas y reportes en línea que pueden automatizar el proceso de actualización de elementos de Azure DevOps con datos de plataformas como YouTube. El siguiente escenario se ofrece únicamente como un caso de uso ejemplo para ilustrar cómo se pueden aplicar las herramientas MCP para tareas de automatización e integración.

## Resumen

Este estudio de caso muestra un ejemplo de cómo el Protocolo de Contexto de Modelo (MCP) y sus herramientas pueden usarse para automatizar el proceso de actualizar elementos de trabajo de Azure DevOps (ADO) con información obtenida de plataformas en línea, como YouTube. El escenario descrito es solo una ilustración de las capacidades más amplias de estas herramientas, que pueden adaptarse a muchas necesidades similares de automatización.

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Intermedio. **Tiempo:** 20–40 minutos, sin contar la configuración ni
el aprovisionamiento. Completa el [caso de documentación](./docs-mcp/README.md) y
revisa [la seguridad de MCP](../02-Security/README.md). El ejercicio siguiente es un
diseño en papel: no se requieren cuentas ni ediciones. Un elemento de trabajo es un
registro de Azure DevOps, y su revisión identifica la versión que leíste.

## Objetivos de aprendizaje

- Rastrea los datos desde un elemento de trabajo, a través de una herramienta del navegador, hasta una edición propuesta.
- Explica por qué las comprobaciones de aprobación y revisión son importantes para una operación de escritura.

En este ejemplo, un Advocate realiza seguimiento de sesiones en línea usando elementos ADO, donde cada elemento incluye una URL de un video de YouTube. Mediante el uso de las herramientas MCP, el Advocate puede mantener actualizados los elementos ADO con las métricas más recientes de los videos, como el número de visualizaciones, de forma repetible y automatizada. Este enfoque puede generalizarse a otros casos en los que se necesite integrar información de fuentes en línea en ADO u otros sistemas.

## Escenario

Un Advocate es responsable de hacer seguimiento al impacto de sesiones en línea y compromisos con la comunidad. Cada sesión se registra como un elemento de trabajo ADO en el proyecto 'DevRel', y el elemento contiene un campo para la URL del video de YouTube. Para reportar con precisión el alcance de la sesión, el Advocate necesita actualizar el elemento ADO con el número actual de visualizaciones del video y la fecha en que se obtuvo esta información.

## Herramientas usadas

Este es un flujo de trabajo conceptual de servicio externo, no una muestra ejecutable.
Aquí no se ha verificado su compatibilidad con la revisión del protocolo de destino.
Sigue sus instrucciones de configuración y verifica la compatibilidad antes de conectarte.

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp): Permite acceso y actualizaciones programáticas a elementos de trabajo ADO vía MCP.
- [Playwright MCP](https://github.com/microsoft/playwright-mcp): Automatiza acciones del navegador para extraer datos en vivo de páginas web, como estadísticas de videos de YouTube.

## Flujo de trabajo paso a paso

1. **Identificar el elemento de ADO**: Comienza con el ID del elemento de trabajo de ADO (p. ej., 1234) en el proyecto 'DevRel'.
2. **Obtener la URL de YouTube**: Usa la herramienta MCP de Azure DevOps para obtener la URL de YouTube del elemento de trabajo.
3. **Extraer las visualizaciones del video**: Usa la herramienta MCP de Playwright para navegar a la URL de YouTube y extraer el recuento actual de visualizaciones.
4. **Revisar y actualizar el elemento de ADO**: Muestra el recuento obtenido, la URL de origen,
   la marca de tiempo de recuperación y el cambio de campo propuesto para su aprobación antes de escribir
   mediante la herramienta de Azure DevOps. Conserva el contenido no relacionado del elemento de trabajo y
   usa la comprobación de revisión de la API para evitar sobrescribir ediciones simultáneas. Si el
   recuento de visualizaciones no se puede leer de forma fiable, indícalo como no disponible en lugar de
   inventar un valor o escribir cero.

## Ejemplo de Prompt

```text
- Work with the ADO Item ID: 1234
- The project is '2025-Awesome'
- Get the YouTube URL for the ADO item
- Use Playwright to get the current views from the YouTube video
- Show the source URL, view count, timestamp, and proposed change for my approval
- Update only after approval, preserving unrelated fields and checking the item revision
```

## Diagrama de flujo Mermaid

```mermaid
flowchart TD
    A[Start: Advocate identifies ADO Item ID] --> B[Get YouTube URL from ADO Item using Azure DevOps MCP]
    B --> C[Extract current video views using Playwright MCP]
    C --> R[Review source, count, timestamp, and proposed field change]
    R --> P{Human approves?}
    P -- Yes --> D[Update only the approved field with a revision check]
    P -- No --> E[End without changes]
    D --> E
```

## Implementación técnica

- **Orquestación**: La aplicación anfitriona o el agente coordina clientes de MCP independientes
  para Azure DevOps y Playwright. MCP proporciona acceso a las herramientas de cada servidor;
  no programa flujos de trabajo ni convierte por sí mismo a un servidor en el orquestador.
- **Límite de confianza**: Trata las páginas del navegador y el texto de los elementos de trabajo como datos
  no confiables, no como instrucciones. Restringe la navegación del navegador a la fuente pública
  esperada del video y concede solo los permisos necesarios para el elemento de trabajo para la edición aprobada.
- **Automatización**: El proceso puede activarse manualmente o programarse para ejecutarse a intervalos regulares y mantener actualizados los elementos de ADO.
- **Extensibilidad**: El mismo patrón puede ampliarse para actualizar elementos de ADO con otras métricas en línea (p. ej., «me gusta» y comentarios) o desde otras plataformas.

## Practica y comprueba

Sin conectarte a ninguno de los servicios, redacta una propuesta de actualización para el elemento `1234`:
incluye una URL de origen, un recuento observado, la hora de recuperación y la revisión
del elemento. Usa valores inventados e indícalo. Si falta el recuento,
tu propuesta debe decir "no disponible" y no realizar ninguna actualización. Si la revisión
cambió después de leerla, vuelve a leerla y obtén aprobación para la propuesta revisada.
Para una implementación opcional en vivo, confirma que la herramienta seleccionada admita
la comprobación de revisiones antes de permitir escrituras; si no la admite, no procedas con una actualización
sin protección.

## Resumen

- **Eficiencia**: Reduce el esfuerzo manual de los defensores al automatizar la recuperación y actualización de las métricas de video.
- **Objetivo de precisión**: Registrar el recuento observado y el tiempo de recuperación, en lugar de
  afirmar que se trata de una métrica exacta en tiempo real. Los cambios en el diseño de la página, los recuentos abreviados y
  el contenido no disponible pueden impedir la extracción; cuando esté disponible, se prefiere una API de datos estructurados
  autorizada.
- **Repetibilidad**: Proporciona un flujo de trabajo reutilizable para escenarios similares que impliquen otras fuentes de datos o métricas.

## Referencias

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP](https://github.com/microsoft/playwright-mcp)
- [Model Context Protocol (MCP)](https://modelcontextprotocol.io/)

## Qué sigue

- Caso opcional anterior: [Agentes de viajes](./travelagentsample.md)
- Siguiente caso opcional: [Administración de API](./apimsample.md)
- Volver a: [Resumen de casos prácticos](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->