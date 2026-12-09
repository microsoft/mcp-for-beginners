# MCP en acción: estudios de casos reales

[![MCP en acción: estudios de casos reales](../../../translated_images/es/10.3262cc80b4de5071.webp)](https://youtu.be/IxshWb2Az5w)

_(Haz clic en la imagen de arriba para ver el video de esta lección)_

El Protocolo de Contexto de Modelo (MCP) está transformando la manera en que las aplicaciones de IA interactúan con datos, herramientas y servicios. Esta sección presenta estudios de casos reales que demuestran aplicaciones prácticas de MCP en distintos escenarios empresariales.

## Descripción general

En esta sección se muestran ejemplos concretos de implementaciones de MCP y se destaca cómo las organizaciones aprovechan este protocolo para resolver desafíos empresariales complejos. Al analizar estos estudios de casos, conocerás la versatilidad, la escalabilidad y los beneficios prácticos de MCP en situaciones reales.

Esta lección se basa en la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Los servidores externos pueden admitir una revisión diferente; comprueba su compatibilidad
antes de conectarte. El ejemplo de documentación local admite la revisión objetivo.

## Tu recorrido por los casos

Después del [módulo 8](../08-BestPractices/README.md), comienza con el
[caso de documentación](./docs-mcp/README.md): su ejercicio sin conexión requiere Python,
pero no una cuenta en la nube. Después, elige un caso que te interese. Los demás casos
son principalmente análisis de diseño; sus flujos de trabajo opcionales en vivo requieren
servicios externos y pueden tener costos.

| Caso | Qué practicarás | Nivel y duración |
|---|---|---|
| [Recuperación de documentación](./docs-mcp/README.md) | Ejecuta un cliente local y compara los resultados sin conexión con la documentación en vivo. | Intermedio, 45–90 minutos |
| [Agentes de viajes](./travelagentsample.md) | Sigue una solicitud a través de una aplicación y las herramientas MCP. | Intermedio, 20–40 minutos |
| [Azure DevOps y YouTube](./UpdateADOItemsFromYT.md) | Diseña una actualización aprobada y con revisión verificada. | Intermedio, 20–40 minutos |
| [API Management](./apimsample.md) | Expón una operación REST como herramienta y considera los controles de acceso. | Intermedio, 20–40 minutos |
| [Publicación en redes sociales](./publora-social-publishing.md) | Diseña medidas de protección para una herramienta que modifica datos externos. | Intermedio, 20–40 minutos |
| [Directorio MCP de GitHub](#7-github-mcp-registry--accelerating-agentic-integration) | Evalúa una integración antes de confiar en ella. | Intermedio, 20–40 minutos |

Las estimaciones no incluyen la instalación, las descargas, la configuración de la cuenta ni el
aprovisionamiento en la nube. El índice sirve para navegar, no es una lección adicional con duración estimada.
Antes de empezar, completa los ejercicios principales de servidor y cliente en el
[módulo 3](../03-GettingStarted/README.md) y repasa la
[seguridad](../02-Security/README.md). Un *host* MCP es la aplicación que
usa un cliente MCP para comunicarse con un servidor; una *herramienta* es una operación que
expone el servidor. Consulta los [conceptos básicos](../01-CoreConcepts/README.md) para repasarlos.

## Objetivos clave de aprendizaje

Al explorar estos estudios de casos, podrás:

- Comprender cómo se puede aplicar MCP para resolver problemas empresariales específicos
- Conocer diferentes patrones de integración y enfoques arquitectónicos
- Reconocer las prácticas recomendadas para implementar MCP en entornos empresariales
- Conocer los desafíos y las soluciones que se encuentran en implementaciones reales
- Identificar oportunidades para aplicar patrones similares en tus propios proyectos

## Estudios de casos destacados

### 1. [Agentes de viajes de Azure AI: implementación de referencia](./travelagentsample.md)

Sigue una solicitud de viaje a través de un orquestador de aplicaciones y herramientas MCP
hospedadas de forma independiente. El orquestador coordina los agentes; MCP proporciona el
límite entre el cliente y el servidor para las herramientas.

### 2. [Actualizar elementos de Azure DevOps con datos de YouTube](./UpdateADOItemsFromYT.md)

Planifica una actualización aprobada de un elemento de trabajo de Azure DevOps usando el
recuento de visualizaciones de YouTube. Revisa el origen, el recuento, la marca de tiempo y la revisión del elemento antes de escribir.

### 3. [Recuperación de documentación en tiempo real con MCP](./docs-mcp/README.md)

Ejecuta un cliente Python con un servidor de documentación local y seleccionado. Opcionalmente,
compara el resultado con una búsqueda en vivo de Microsoft Learn usando compatibilidad
heredada explícita.

### 4. [Generador interactivo de planes de estudio con MCP](./docs-mcp/README.md)

En el mismo caso de documentación, introduce un tema y una duración para crear secciones
semanales a partir de resultados de búsqueda. El resultado no es una respuesta generada por un LLM ni un
programa de certificación verificado.

### 5. [Documentación en el editor con un servidor MCP en VS Code](./docs-mcp/README.md)

El mismo caso de documentación incluye un recorrido opcional por VS Code. Configura
el servidor remoto, solicita una búsqueda de solo lectura y comprueba sus fuentes.

### 6. [Creación de un servidor MCP de APIM](./apimsample.md)

Elige una operación de API para exponerla como herramienta y considera los controles de acceso.
Un recorrido opcional usa Azure API Management (APIM), que puede generar costos.

### 7. [Registro MCP de GitHub: acelerar la integración agéntica](https://github.com/mcp)

El directorio MCP de GitHub te ayuda a encontrar integraciones de servidores.

#### Descripción general
Los servidores conectan aplicaciones con herramientas y datos externos. Un directorio puede ayudarte
a encontrar opciones; no garantiza que sean seguras o compatibles.

#### Descripción del problema
Los servidores varían según el publicador, los permisos, la calidad y la versión del protocolo que admiten.
Una integración desconocida requiere una revisión antes de conectarte a ella.

#### Arquitectura de la solución
Inspecciona la ficha, el código fuente del publicador y las instrucciones de configuración. Comprueba
los permisos solicitados y la compatibilidad con tu cliente antes de conectarte.

#### Beneficios potenciales
Las fichas pueden facilitar la búsqueda de detalles de configuración. Son puntos de partida
para la evaluación, no avales.

#### Valor estratégico
Registra la versión y los permisos que revisaste para que otra persona pueda
repetir la evaluación.

#### Pruébalo: evalúa una ficha

Abre el [directorio MCP de GitHub](https://github.com/mcp), elige una ficha
y anota su publicador, repositorio de origen, permisos solicitados y
versión del protocolo documentada. No la instales para este ejercicio. Si falta alguno de
esos detalles, márcalo como desconocido y consulta la documentación del publicador
antes de conectarte. Una ficha del directorio sirve para descubrir opciones, no es
una prueba de que un servidor sea seguro o admita una revisión de protocolo específica.

### 8. [Publicar en redes sociales desde un agente](./publora-social-publishing.md)

Este estudio de caso explora un **servidor MCP remoto con capacidad de escritura** —uno cuyas herramientas
pueden realizar acciones externas— mediante la publicación en redes sociales como ejemplo práctico. Considera
un borrador, la aprobación humana y la programación, sin requerir una publicación real.

Considera la autorización, la aprobación humana, los reintentos seguros y las pruebas aisladas.
Las anotaciones de las herramientas son sugerencias, no mecanismos de aplicación de permisos.

## Conclusión

Estos casos muestran distintos usos de MCP: leer documentación, conectar
API existentes y coordinar trabajos que pueden modificar datos externos. Usa estos
patrones como puntos de partida, no como certificaciones de preparación para producción.
Verifica la revisión del protocolo seleccionada, el SDK, el comportamiento del proveedor y la autorización
en el entorno donde tengas previsto ejecutar cada integración.

## Recursos adicionales

- [Repositorio de GitHub de agentes de viajes de Azure AI](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Herramienta MCP de Azure DevOps](https://github.com/microsoft/azure-devops-mcp)
- [Herramienta MCP de Playwright](https://github.com/microsoft/playwright-mcp)
- [Servidor MCP de Microsoft Docs](https://github.com/MicrosoftDocs/mcp)
- [Registro MCP de GitHub: acelerar la integración agéntica](https://github.com/mcp)
- [Ejemplos de la comunidad MCP](https://github.com/microsoft/mcp)

## Comprueba tu comprensión

Elige un caso y explica qué aplicación coordina el trabajo, qué
operación es una herramienta MCP y qué permiso necesita. Por ejemplo, en
el caso de documentación, el cliente Python llama a una herramienta de búsqueda de solo lectura; el
servidor no coordina un plan de estudio.

## Qué sigue

- Anterior: [Módulo 8: prácticas recomendadas](../08-BestPractices/README.md)
- Comenzar: [Recuperación de documentación](./docs-mcp/README.md)
- Después de los casos: [Módulo 5: temas avanzados](../05-AdvancedTopics/README.md)
- Laboratorio opcional para más adelante: [Módulo 10: flujos de trabajo de IA](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->