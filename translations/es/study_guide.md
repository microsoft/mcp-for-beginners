# Guía de estudio de MCP para principiantes

Sigue cinco etapas para comprender MCP y crear, proteger y aplicar
tu propia integración. Empieza por el [README principal](./README.md), usa el mapa
de lecciones a continuación para planificar tu estudio y ten a mano el
[glosario](./00-Introduction/glossary.md) para consultar los términos desconocidos.

Esta lección tiene como objetivo la [especificación de MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
La especificación y los puntos de entrada del currículo enlazados se revisaron el
3 de diciembre de 2026. La revisión objetivo de una lección no garantiza que todos los
hosts o servicios externos la admitan; sigue las notas de compatibilidad de esa lección.

## Elige tu ruta

- **¿Nuevo en MCP?:** Empieza por [Comprender](#stage-1-understand) y luego completa
  [Crear](#stage-2-build), [Proteger](#stage-3-secure) y
  [Aplicar](#stage-4-apply) antes de elegir un tema de [Profundización](#stage-5-go-further).
- **Ruta rápida opcional:** [00](./00-Introduction/README.md) ->
  [01](./01-CoreConcepts/README.md) ->
  [03.01](./03-GettingStarted/01-first-server/README.md) ->
  [03.02](./03-GettingStarted/02-client/README.md) ->
  [03.13](./03-GettingStarted/13-mcp-inspector/README.md) ->
  [02](./02-Security/README.md).
  **Tiempo estimado: 180-345 minutos (aproximadamente 3-6 horas), sin contar la configuración.** Esta ruta
  omite las lecciones de Crear; vuelve a ellas desde la [Etapa 2](#stage-2-build) antes de
  depender de clientes LLM, integraciones de host o transportes remotos.
- **Si ya creaste un servidor local:** Revisa los hitos de Comprender y Crear,
  y luego empieza por Proteger. Elige un lenguaje, no todas las implementaciones.
- **Si exploras sin acceso a la nube:** Sigue Comprender y los ejercicios de
  servidor/cliente local de Crear. Los ejercicios de proveedores de modelos, proveedores de identidad y
  despliegue tienen requisitos previos independientes; no aprovisiones servicios
  solo para leer el currículo.

## Antes de empezar

Comprender no requiere experiencia con MCP ni una cuenta en la nube. Para Crear, debes sentirte cómodo
editando un archivo y ejecutando un comando en la terminal en uno de los lenguajes admitidos.
Usa [Introducción](./03-GettingStarted/README.md) para preparar el entorno de ejecución,
el gestor de paquetes y el editor de ese lenguaje. Cada README de ejemplo incluye sus propias
dependencias y comandos.

Un [host](./00-Introduction/glossary.md#host) gestiona el acceso al modelo y los permisos;
sus [clientes](./00-Introduction/glossary.md#client) se comunican con
[servidores](./00-Introduction/glossary.md#server). El modelo puede proponer una llamada a una
[herramienta](./00-Introduction/glossary.md#tool), pero no es el cliente MCP.
Empieza con una calculadora local antes de conectar datos reales o herramientas que permitan escribir.

**Los niveles describen las habilidades de entrada:** Principiante significa no tener experiencia previa con MCP;
intermedio significa que puedes crear e inspeccionar una herramienta local; avanzado significa que
también puedes probarla y explicar sus límites de autorización.

**Todos los tiempos son estimaciones para planificar, no tiempos de finalización medidos.** Reserva
20-40 minutos para leer un concepto o caso de estudio, 45-90 minutos para una lección práctica normal y
60-120 minutos para una integración avanzada. Las excepciones se
indican a continuación. Los tiempos no incluyen la instalación del entorno de ejecución, las descargas, el aprovisionamiento en la nube
ni la resolución de problemas. Los índices de navegación y las soluciones en otros lenguajes
no son lecciones adicionales con tiempo asignado.

## Ruta de aprendizaje en cinco etapas

| Etapa | Objetivo | Sabrás que puedes avanzar cuando puedas... |
| --- | --- | --- |
| [1. Comprender](#stage-1-understand) | Explicar el protocolo y sus límites | Distinguir entre host, cliente, servidor, herramienta, recurso y prompt. |
| [2. Crear](#stage-2-build) | Ejecutar e inspeccionar un servidor y un cliente locales | Invocar una herramienta, inspeccionar sus argumentos y resultados y explicar el transporte. |
| [3. Proteger](#stage-3-secure) | Proteger el acceso antes de compartir una integración | Distinguir entre autenticación y autorización, y rechazar una operación no autorizada. |
| [4. Aplicar](#stage-4-apply) | Probar y usar la integración en un escenario real | Mostrar una prueba superada, explicar un fallo y justificar los controles de despliegue. |
| [5. Profundizar](#stage-5-go-further) | Elegir una especialización o contribuir | Completar una rama elegida y documentar sus supuestos y limitaciones. |

Cada lección tiene una **etapa principal** a continuación. Los números de carpeta se mantienen:
el orden de aprendizaje no es simplemente el orden de los directorios. Los README de los ejemplos y las soluciones
de apoyo pertenecen a la misma etapa que su lección principal. Puedes volver a las referencias y al
glosario en cualquier etapa.

## Etapa 1: Comprender

**Requisitos de entrada:** Ninguna experiencia con MCP. **Nivel:** Principiante.
Lee en este orden; usa el glosario como referencia, no como tarea de memorización.

| Orden | Lección | Tiempo estimado |
| --- | --- | --- |
| 1 | [00 Introducción](./00-Introduction/README.md) | 20-40 min |
| 2 | [01 Conceptos básicos](./01-CoreConcepts/README.md) | 20-40 min |
| 3 | [La especificación 2026-07-28](./01-CoreConcepts/mcp-2026-07-28.md) | 20-40 min |

**Punto de control:** Describe cómo un host usa un cliente para llamar a un servidor y da
un ejemplo de [recurso](./00-Introduction/glossary.md#resource),
[prompt](./00-Introduction/glossary.md#prompt) y herramienta. Explica por qué la
descripción de una herramienta no otorga permiso para ejecutarla. Continúa con Crear.

## Etapa 2: Crear

**Requisitos de entrada:** Punto de control de Comprender y un entorno de programación configurado.
**Nivel:** Principiante. Empieza por la
[configuración del entorno](./03-GettingStarted/README.md) y luego sigue el orden principal.
El cliente LLM requiere la configuración del proveedor que se describe en esa lección;
no incluyas credenciales en los archivos de código fuente.

| Orden | Lección | Tiempo estimado |
| --- | --- | --- |
| 1 | [03.01 Tu primer servidor](./03-GettingStarted/01-first-server/README.md) | 45-90 min |
| 2 | [03.02 Cliente](./03-GettingStarted/02-client/README.md) | 45-90 min |
| 3 | [03.03 Cliente con un LLM](./03-GettingStarted/03-llm-client/README.md) | 45-90 min |
| 4 | [03.04 Integración con VS Code](./03-GettingStarted/04-vscode/README.md) | 45-90 min |
| 5 | [03.05 Transporte stdio](./03-GettingStarted/05-stdio-server/README.md) | 45-90 min |
| 6 | [03.06 HTTP transmitible](./03-GettingStarted/06-http-streaming/README.md) | 45-90 min |
| 7 | [03.13 MCP Inspector](./03-GettingStarted/13-mcp-inspector/README.md) | 30-45 min |
| Opcional | [03.07 Microsoft Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) | 45-90 min |
| Opcional | [03.12 Configurar hosts MCP](./03-GettingStarted/12-mcp-hosts/README.md) | 45-90 min |
| Opcional – requiere la nube | [03.16 ¿Qué es Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md) (Azure, recursos de pago) | 30-45 min |

Para 03.02, los [ejemplos completos de cliente](./03-GettingStarted/02-client/complete_examples.md)
son material de apoyo opcional, no otro paso básico con tiempo asignado.

Las lecciones opcionales son prácticas alternativas de host/herramientas, no requisitos previos
para todas las lecciones posteriores. Sigue los requisitos de editor y cuenta que se indican.
Si no tienes una cuenta de proveedor de modelos, completa primero el trabajo con el servidor/cliente
y el transporte locales, y vuelve al ejercicio de LLM más adelante.

Para Inspector, usa la versión corregida 2.18.0 y selecciona el protocolo moderno.
Si tu registro no tiene esa versión, la
[guía de Inspector](./03-GettingStarted/13-mcp-inspector/README.md) remite a una
alternativa de CLI compilada a partir del código fuente. No la sustituyas por la versión afectada 2.17.0.

**Punto de control:** Haz una llamada a la calculadora a través de tu cliente, inspecciona el resultado
y explica la diferencia entre [stdio](./00-Introduction/glossary.md#stdio) y
[HTTP transmitible](./00-Introduction/glossary.md#streamable-http).
Practica ahora, si te resulta útil, las comprobaciones locales de [03.08 Pruebas](./03-GettingStarted/08-testing/README.md);
su etapa principal es Aplicar. Mantén los ejemplos sin autenticación en local y
luego continúa con Proteger antes de usar datos sensibles o compartir un servidor.

## Etapa 3: Proteger

**Requisitos de entrada:** Punto de control de Crear. **Nivel:** Intermedio para el trabajo práctico;
la descripción general de seguridad es accesible para principiantes. Las lecturas de apoyo tienen
sus propios niveles a continuación.
Lee la descripción general antes de añadir credenciales a tu aplicación.

| Orden | Lección | Tiempo estimado |
| --- | --- | --- |
| 1 | [02 Descripción general de seguridad](./02-Security/README.md) | 20-40 min |
| 2 | [03.11 Autenticación simple](./03-GettingStarted/11-simple-auth/README.md) | 60-120 min |
| 3 | [05 Autorización OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | 60-120 min |
| 4 | [05 Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md) | 60-120 min |

El ejercicio de Entra requiere la configuración del tenant/aplicación descrita en su
README. Si no tienes ese acceso, lee el diseño sin aprovisionar los recursos.
La autenticación básica o una demostración independiente de
[JWT](./00-Introduction/glossary.md#json-web-token-jwt) no sustituyen
el flujo de autorización HTTP de MCP.

Consulta estas lecturas de apoyo cuando sea necesario; todas pertenecen a Proteger. Las listas de
verificación para empresas son referencias opcionales, no requisitos previos para un primer servidor local.

| Lectura o ejercicio | Nivel | Tiempo estimado |
| --- | --- | --- |
| [Prácticas recomendadas de seguridad](./02-Security/mcp-security-best-practices.md) | Intermedio a avanzado | 30 min |
| [Controles de seguridad](./02-Security/mcp-security-controls.md) | Avanzado | 40 min |
| [Referencia rápida de prácticas recomendadas](./02-Security/mcp-best-practices.md) | Intermedio | 30 min |
| [Conceptos de Azure Content Safety](./02-Security/azure-content-safety.md) | Principiante a intermedio | 20 min |
| [Implementación de Azure Content Safety](./02-Security/azure-content-safety-implementation.md) (referencia de diseño) | Intermedio | 20 min |
| [Comparación entre CIMD y DCR heredado](./02-Security/samples/cimd-dcr-auth/README.md) | Avanzado | 60-120 min |

[CIMD](./00-Introduction/glossary.md#client-id-metadata-document-cimd) describe los metadatos
del cliente; [DCR](./00-Introduction/glossary.md#dynamic-client-registration-dcr)
es la alternativa de registro obsoleta.

**Punto de control:** Explica la diferencia entre [autenticación](./00-Introduction/glossary.md#authentication)
y [autorización](./00-Introduction/glossary.md#authorization), identifica
para qué servicio está destinado un token de acceso y demuestra el rechazo de una solicitud
no autorizada en tu ejercicio local. Las lecciones de OAuth y Entra están
aquí aunque se encuentren en el módulo 05. Repásalas antes de la
lección de despliegue y de cualquier integración de Profundización que dependa de la identidad.

## Etapa 4: Aplicar

**Requisitos de entrada:** Punto de control de Proteger. **Nivel:** Intermedio.
Vuelve al módulo 03 para las pruebas y el despliegue; luego aplica esas habilidades en
el módulo 04, repasa la confiabilidad en el módulo 08 y elige un caso de estudio del módulo 09.
El despliegue requiere los requisitos previos específicos de la plataforma que se indican en la lección y puede
generar cargos; un diseño de despliegue no demuestra que un entorno esté listo.

| Orden | Lección | Tiempo estimado |
| --- | --- | --- |
| 1 | [03.08 Pruebas](./03-GettingStarted/08-testing/README.md) | 45-90 min |
| 2 | [03.09 Despliegue](./03-GettingStarted/09-deployment/README.md) | 60-120 min |
| 3 | [04 Implementación práctica](./04-PracticalImplementation/README.md) | 60-120 min |
| 4 | [04 Paginación](./04-PracticalImplementation/pagination/README.md) | 45-90 min |
| Práctica opcional | [04 Almacenamiento en caché](./04-PracticalImplementation/caching/README.md) | 30-45 min |
| 5 | [08 Prácticas recomendadas](./08-BestPractices/README.md) | 20-40 min |
| Práctica opcional | [08 Sidecars de confiabilidad](./08-BestPractices/reliability-sidecars/README.md) | 60-120 min |
| Práctica opcional | [08 Diseño de herramientas](./08-BestPractices/tool-design/README.md) | 60-90 min |
| 6 | [09 Descripción general de casos de estudio](./09-CaseStudy/README.md) | 20-40 min |

Elige un caso de estudio después de la práctica básica. Son alternativas, no un
requisito para desplegar todos los servicios mencionados:

| Caso de estudio | Tiempo estimado |
| --- | --- |
| [Agentes de viajes](./09-CaseStudy/travelagentsample.md) | 20-40 min |
| [Azure DevOps y YouTube](./09-CaseStudy/UpdateADOItemsFromYT.md) | 20-40 min |
| [Recuperación de documentación, planes de estudio e integración con editores](./09-CaseStudy/docs-mcp/README.md) | 45-90 min |
| [Azure API Management](./09-CaseStudy/apimsample.md) | 20-40 min |
| [Registro de MCP de GitHub](./09-CaseStudy/README.md#7-github-mcp-registry--accelerating-agentic-integration) | 20-40 min |
| [Publicación en redes sociales](./09-CaseStudy/publora-social-publishing.md) | 20-40 min |

**Punto de control:** Ejecuta las comprobaciones para el ejemplo que elegiste, explica un
fallo esperado e identifica sus requisitos de servicios externos y permisos.
Antes de compartirlo, vuelve a Seguridad y repite las pruebas después de los cambios
de configuración. Continúa con una rama de Profundización; no necesitas completar todas las ramas.

## Etapa 5: Profundización

**Requisito de entrada:** Aplica el punto de control, además de los requisitos previos de la rama que aparecen a continuación.
Elige temas que apoyen tu objetivo en lugar de leer todas las lecciones avanzadas
en el orden del directorio. El [índice de temas avanzados](./05-AdvancedTopics/README.md)
y el [índice de ejemplos](./05-AdvancedTopics/samples/README.md) vinculan las lecturas con
sus implementaciones. OAuth y Entra siguen asignados a Seguridad.

### Amplía tu implementación

**Nivel:** Avanzado. Usa tu servidor local probado como punto de partida.
Los temas que dependen de proveedores requieren las credenciales y los recursos indicados en cada
lección; la generación directa con proveedores no es la función MCP Sampling obsoleta.
Para el ejercicio de generación directa, elige una implementación compatible
con la API Responses y la configuración del nivel de razonamiento. Consulta los
requisitos previos y los costos de la lección; las pruebas locales no requieren una cuenta en la nube.

| Lección | Requisito previo adicional o enfoque | Tiempo estimado |
| --- | --- | --- |
| [03.10 Uso avanzado del servidor](./03-GettingStarted/10-advanced/README.md) | Herramientas, recursos y prompts | 60-120 min |
| [03.14 Preguntar a un usuario o a un modelo (movida)](./03-GettingStarted/14-sampling/README.md) | Se conserva para los marcadores antiguos; dirige a 3.18 (preguntar a un usuario) y a 5.6 o 3.3 (preguntar a un modelo) | 5 min |
| [03.15 Aplicaciones MCP](./03-GettingStarted/15-mcp-apps/README.md) | Host compatible con compatibilidad con Apps | 60-120 min |
| [03.16 ¿Qué es Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md) (opcional – se requiere la nube) | Suscripción a Azure y un proyecto de Foundry con un toolbox (recursos de pago) | 30-45 min |
| [03.17 Solicitudes sin estado y controladores explícitos](./03-GettingStarted/17-stateless-core/README.md) | Primeras lecciones sobre servidores y clientes; Python, TypeScript o C# (los ports de Java y Rust cubren solo el intercambio principal); sin dependencia de la nube | 45-60 min |
| [03.18 Entrada del usuario en varios intercambios](./03-GettingStarted/18-multi-round-trip/README.md) | Solicitudes sin estado; Python, TypeScript o C#; entrada local no sensible; modo URL en Python, con un cliente Java de paridad para el modo URL | 45-60 min |
| [03.19 Suscripciones y eventos de cambio](./03-GettingStarted/19-subscriptions/README.md) | Solicitudes sin estado y laboratorio de almacenamiento en caché; solo Python; sin dependencia de la nube | 30-45 min |
| [03.20 Migrar un peer de noviembre y demostrar qué protocolo se ejecutó](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Solicitudes sin estado; laboratorio de Python, con fichas de migración para Python, TypeScript, C#, Java y Rust; sin dependencia de la nube | 60-75 min |
| [05 Integración con Azure](./05-AdvancedTopics/mcp-integration/README.md) | Configuración de Azure para el trabajo en vivo | 60-120 min |
| [05 Multimodalidad](./05-AdvancedTopics/mcp-multi-modality/README.md) | Compatibilidad del modelo/proveedor con los medios seleccionados | 60-120 min |
| [05 Apéndice de diseño de implementación de OAuth](./05-AdvancedTopics/mcp-oauth2-demo/apimoauth.md) (opcional) | [Lección de OAuth local](./05-AdvancedTopics/mcp-oauth2-demo/README.md) y [estudios de caso](./09-CaseStudy/README.md) | 60-120 min |
| [05 Contexto explícito](./05-AdvancedTopics/mcp-root-contexts/README.md) | URI de recursos y autorización | 60-120 min |
| [05 Enrutamiento](./05-AdvancedTopics/mcp-routing/README.md) | Gestión de solicitudes y esquemas de herramientas | 60-120 min |
| [05 Llamar directamente a un modelo](./05-AdvancedTopics/mcp-sampling/README.md) | Configuración explícita del proveedor del modelo, límites de costos y consentimiento | 60-120 min |
| [05 Escalado](./05-AdvancedTopics/mcp-scaling/README.md) | Aplicar las lecciones de confiabilidad e implementación | 60-120 min |
| [05 Refuerzo de seguridad](./05-AdvancedTopics/mcp-security/README.md) | Repasa primero Seguridad | 60-120 min |
| [05 Ejemplo de herramienta de búsqueda web](./05-AdvancedTopics/web-search-mcp/README.md) | Credenciales de SerpAPI para búsquedas en vivo | 60-120 min |
| [05 Transmisión en tiempo real](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | HTTP transmisible y cancelación | 60-120 min |
| [05 Búsqueda en tiempo real](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Flujo de trabajo de búsqueda y gestión de resultados | 60-120 min |
| [05 Integración con agentes de Foundry](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Configuración de Foundry para la integración en vivo | 60-120 min |
| [05 Ingeniería de contexto](./05-AdvancedTopics/mcp-contextengineering/README.md) | Contexto explícito y resultados de herramientas | 60-120 min |
| [05 Transportes personalizados](./05-AdvancedTopics/mcp-transport/README.md) | Transportes estándar y JSON-RPC | 60-120 min |
| [05 Funciones del protocolo](./05-AdvancedTopics/mcp-protocol-features/README.md) | Descubrimiento, metadatos y errores | 60-120 min |
| [05 Razonamiento multiagente adversarial](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Orquestación de agentes y acceso acotado a herramientas | 60-120 min |
| [05.18 Agente alojado con Foundry Toolbox](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) (opcional – se requiere la nube) | Lección 03.16; suscripción a Azure, un proyecto de Foundry con un toolbox y un modelo implementado (recursos de pago); solo Python o .NET | 60-90 min |
| [05.19 Extensiones beta: Skills, Server Cards y Events](./05-AdvancedTopics/mcp-beta-extensions/README.md) (optativa) | Funciones del protocolo; solo Python; dispositivo de prueba local de Events en modo de sondeo | 45-60 min |
| [05.20 Extensión Tasks: devolver una tarea, no una promesa](./05-AdvancedTopics/mcp-tasks/README.md) | Funciones del protocolo; Python o C#; almacén de tareas local | 60-75 min |
| [05.21 Política de gateway: autorizar la solicitud que realmente reenvía un gateway](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Solicitudes sin estado y conceptos básicos de OAuth; Python o TypeScript; emisor local; la política opcional de APIM no se aplica | 75-90 min |
| [05.22 Autenticación empresarial: ¿quién emitió este token y para quién?](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Conceptos básicos de OAuth y la [lección de seguridad](./02-Security/README.md); Python o TypeScript; solo emisores locales, sin inquilino de Entra u Okta | 60-90 min |

### Aprende de la comunidad

**Nivel:** Intermedio. Trae una pregunta concreta o un pequeño cambio para comentar.
Lee 06 y luego 07; usa la guía del servidor como referencia, no como aval
de todas las integraciones enumeradas.

| Lección | Tiempo estimado |
| --- | --- |
| [06 Contribuciones de la comunidad](./06-CommunityContributions/README.md) | 20-40 min |
| [06 Descubrir no es lo mismo que confiar](./06-CommunityContributions/discover-vs-trust/README.md) | 45-60 min |
| [07 Lecciones de la adopción temprana](./07-LessonsfromEarlyAdoption/README.md) | 20-40 min |
| [07 Guía de servidores MCP de Microsoft](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | 20-40 min |

### Crea un flujo de trabajo completo

**Nivel:** Intermedio. Sigue los
[requisitos previos del módulo 10](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
para Python, Git, el editor y los ejercicios seleccionados de navegador/modelo.
Completa estos laboratorios en orden:

| Laboratorio | Tiempo estimado |
| --- | --- |
| [10.1 Explorar modelos y agentes](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | 45-90 min |
| [10.2 Conectar un agente de navegador](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | 45-90 min |
| [10.3 Crear un servidor meteorológico](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | 45-90 min |
| [10.4 Automatizar un flujo de trabajo de desarrollo](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | 45-90 min |

### Añade recuperación de bases de datos

**Nivel:** Avanzado. Usa la
[descripción general del laboratorio de bases de datos y RAG](./11-MCPServerHandsOnLabs/README.md)
para elegir ejercicios sin conexión o trabajo configurado con PostgreSQL/Azure.
Aprende [RAG](./00-Introduction/glossary.md#retrieval-augmented-generation-rag)
e [incrustaciones](./00-Introduction/glossary.md#embedding) como conceptos de aplicación,
no como primitivas MCP adicionales. Sigue los laboratorios en orden; juntos crean una aplicación.

| Laboratorio | Tiempo estimado |
| --- | --- |
| [11.00 Introducción](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | 45-90 min |
| [11.01 Arquitectura](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | 45-90 min |
| [11.02 Seguridad](./11-MCPServerHandsOnLabs/02-Security/README.md) | 45-90 min |
| [11.03 Configuración](./11-MCPServerHandsOnLabs/03-Setup/README.md) | 45-90 min |
| [11.04 Base de datos](./11-MCPServerHandsOnLabs/04-Database/README.md) | 45-90 min |
| [11.05 Servidor MCP](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | 45-90 min |
| [11.06 Herramientas](./11-MCPServerHandsOnLabs/06-Tools/README.md) | 45-90 min |
| [11.07 Búsqueda semántica](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | 45-90 min |
| [11.08 Pruebas](./11-MCPServerHandsOnLabs/08-Testing/README.md) | 45-90 min |
| [11.09 VS Code](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | 45-90 min |
| [11.10 Implementación](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | 45-90 min |
| [11.10 Optativa: dos réplicas reales](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | 45-60 min |
| [11.11 Supervisión](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | 45-90 min |
| [11.12 Prácticas recomendadas](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | 45-90 min |

### Explora otro host

**Nivel:** Intermedio. Usa la
[descripción general de herramientas](./12-tooling/README.md) y comprueba la revisión del protocolo
compatible y el modelo de permisos del host antes de conectar un servidor.

| Lección | Tiempo estimado |
| --- | --- |
| [12.01 MCP en la aplicación GitHub Copilot](./12-tooling/01-copilot-app/README.md) | 45-90 min |

**Punto de control:** Explica qué añade la rama seleccionada, reproduce su ejercicio
local cuando esté disponible y distingue los dispositivos de prueba locales del
comportamiento de los proveedores en vivo. Vuelve a Pruebas y Seguridad siempre que cambies transportes,
credenciales, acceso a datos o efectos secundarios.

## Sigue aprendiendo

Usa el [glosario](./00-Introduction/glossary.md) para consultar definiciones,
la [documentación oficial de MCP](https://modelcontextprotocol.io/) para obtener orientación
sobre el protocolo y la [organización de MCP en GitHub](https://github.com/modelcontextprotocol)
para el desarrollo de SDK y especificaciones.

Para aportar una pequeña mejora, sigue las
[Contribuciones de la comunidad](./06-CommunityContributions/README.md).
El plan de estudios incluye ejemplos específicos de cada lenguaje, ilustraciones del código fuente y
traducciones generadas automáticamente; usa la lección en inglés y su README de ejemplo
como punto de partida para un cambio en el código fuente.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->