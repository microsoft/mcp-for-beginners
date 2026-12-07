# Protocolo de contexto de modelo (MCP) para principiantes

![MCP-para-principiantes](../../translated_images/es/mcp-beginners.2ce2b317996369ff.webp) 

[![Colaboradores de GitHub](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![Problemas de GitHub](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![Solicitudes de incorporación de cambios de GitHub](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![Se aceptan solicitudes de incorporación de cambios](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![Lista destacada de MCP](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![Seguidores de GitHub](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![Bifurcaciones de GitHub](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![Estrellas de GitHub](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Discord de Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Este plan de estudios de código abierto presenta los fundamentos del Protocolo de contexto de modelo (MCP) mediante ejemplos reales en varios lenguajes: .NET (C#), Java, TypeScript, JavaScript, Rust y Python. Está diseñado para desarrolladores y se centra en técnicas prácticas para crear flujos de trabajo de IA modulares, escalables y seguros, desde el primer servidor basado en solicitudes hasta la detección, la autorización, las pruebas, la implementación, el enrutamiento y el escalado.

## Lo que aprenderás

- Explicar los hosts, clientes, servidores y capacidades de MCP.
- Explicar cómo funciona el modelo de MCP sin estado y basado en solicitudes: no hay que configurar ninguna sesión, los servidores se describen con `server/discover` y cada solicitud lleva sus propios metadatos.
- Crear y probar un servidor MCP, y conectar un cliente.
- Aplicar prácticas de seguridad a las aplicaciones MCP.
- Usar MCP en proyectos prácticos y explorar patrones avanzados.

## Inicio rápido

Necesitarás conocimientos básicos de programación, [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/) y [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/), que incluye npm.

1. Clona el repositorio y ábrelo en VS Code:

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   Para descargarlo sin traducciones, sigue las instrucciones de sparse-checkout en [Compatibilidad con varios idiomas](#multi-language-support).
2. Instala y compila el [ejemplo del primer servidor en TypeScript](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. Ejecuta `npm run inspector` como se describe en el ejemplo. Selecciona el protocolo moderno, conéctate e invoca `add` con `1` y `2`; el resultado debería ser `3`. La [guía de Inspector](./03-GettingStarted/13-mcp-inspector/README.md) explica la herramienta.

   Si el paquete de Inspector no está disponible en tu registro, sigue las [instrucciones para compilar desde el código fuente](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md) y, luego, ejecuta este comando desde el directorio del ejemplo, sustituyendo `<inspector-cli-path>` por la ruta de la CLI compilada:

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. Continúa con la [lección del primer servidor](./03-GettingStarted/01-first-server/README.md) y el [recorrido de aprendizaje](#your-learning-journey). Para usar otro lenguaje, elige un [ejemplo de calculadora](#basic-mcp-calculator-samples), como la [calculadora en Python](./03-GettingStarted/samples/python/README.md).

## Versión de MCP

Este plan de estudios está dirigido a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28). MCP usa versiones del protocolo basadas en fechas; consulta [Versionado de la especificación](https://modelcontextprotocol.io/specification/versioning) y [Novedades de MCP](./01-CoreConcepts/mcp-2026-07-28.md) para obtener más información.

La versión `2026-07-28` elimina el protocolo de enlace `initialize` y la sesión de protocolo `Mcp-Session-Id`. No se abre una sesión antes de llamar a una herramienta: cada solicitud incluye la versión del protocolo y las capacidades del cliente, y un cliente puede llamar primero a `server/discover` para averiguar qué admite un servidor. Las aplicaciones pueden seguir manteniendo su propio estado; simplemente, MCP no requiere que el protocolo lo transmita. Las lecciones que conservan deliberadamente el comportamiento anterior lo identifican como heredado.

## Estado actual

Al 4 de diciembre de 2026, las lecciones y los ejemplos oficiales de los módulos 00-12 están dirigidos a MCP `2026-07-28`. Los servidores externos, los hosts y los proveedores que se mencionan en las lecciones podrían admitir otras revisiones.

- **Comprobaciones automatizadas:** el [flujo de trabajo de validación de ejemplos](https://github.com/microsoft/mcp-for-beginners/actions/runs/47397302026) ([definición](../../.github/workflows/samples-ci.yml)) superó los 37 trabajos en `main` en la confirmación `063e064`, incluidos Rust, Java, JavaScript y TypeScript, .NET y Python. Algunos trabajos son conjuntos de pruebas compartidos que cubren varios ejemplos.
- **Lo que las comprobaciones no demuestran:** ejecutan compilaciones y pruebas sin conexión. No ejecutan todos los fragmentos de código de las lecciones ni prueban proveedores de modelos o de nube en vivo, flujos de inicio de sesión o herramientas gráficas. Consulta los requisitos previos de cada lección para ver qué pasos necesitan cuentas o recursos propios.
- **Detalles e historial:** el [registro de cambios](./changelog.md) enumera los cambios del plan de estudios por fecha. El [informe de correcciones](./REMEDIATION_REPORT.md) registra el alcance de la verificación y las deficiencias pendientes, y el [informe de auditoría](./AUDIT_REPORT.md) es la referencia histórica del 2 de diciembre.
- **Traducciones:** solo los archivos en inglés se actualizan manualmente. Las copias traducidas se generan automáticamente y podrían no incluir los cambios más recientes en inglés.

## Tu recorrido de aprendizaje

Sigue estas etapas en orden o usa la tabla del plan de estudios para elegir un tema.

1. **Comprende:** empieza con la [introducción](./00-Introduction/README.md) y los [conceptos básicos](./01-CoreConcepts/README.md).
2. **Crea:** crea un [primer servidor](./03-GettingStarted/01-first-server/README.md), un [cliente](./03-GettingStarted/02-client/README.md) y un [cliente de LLM](./03-GettingStarted/03-llm-client/README.md). Luego explora [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [HTTP transmisible](./03-GettingStarted/06-http-streaming/README.md) y el [Inspector](./03-GettingStarted/13-mcp-inspector/README.md). De forma opcional, prueba [Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) y otros [hosts de MCP](./03-GettingStarted/12-mcp-hosts/README.md).
3. **Protege:** estudia [seguridad](./02-Security/README.md), [autenticación sencilla](./03-GettingStarted/11-simple-auth/README.md), [OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md) y [Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **Aplica:** explora [pruebas](./03-GettingStarted/08-testing/README.md), [implementación](./03-GettingStarted/09-deployment/README.md), [implementación práctica](./04-PracticalImplementation/README.md), [prácticas recomendadas](./08-BestPractices/README.md) y [casos prácticos](./09-CaseStudy/README.md).
5. **Sigue avanzando:** elige entre los [temas avanzados](./05-AdvancedTopics/README.md) restantes, las [contribuciones de la comunidad](./06-CommunityContributions/README.md), las [lecciones sobre adopción temprana](./07-LessonsfromEarlyAdoption/README.md), el [taller](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), los [laboratorios de bases de datos](./11-MCPServerHandsOnLabs/README.md) y las [herramientas](./12-tooling/README.md). De forma opcional, explora el [uso avanzado del servidor](./03-GettingStarted/10-advanced/README.md), la [solicitud de información MRTR](./05-AdvancedTopics/mcp-protocol-features/README.md) y [MCP Apps](./03-GettingStarted/15-mcp-apps/README.md).

## Plan de estudios completo

Los tiempos son estimaciones aproximadas para planificar, no duraciones medidas, y no incluyen la configuración, las descargas ni el aprovisionamiento en la nube. Los índices sirven para navegar, no son lecciones adicionales con duración estimada. **Principiante** supone que no tienes experiencia con MCP; **intermedio** supone que puedes crear una herramienta local; **avanzado** supone que puedes protegerla y probarla. Cada lección enlazada indica sus propios requisitos previos.

| Módulo | Tema | Descripción | Enlace | Nivel | Tiempo estimado |
|--------|-------|-------------|------|-------|----------------|
| 00 | Introducción a MCP | Descripción general del Protocolo de contexto de modelo y su importancia en las canalizaciones de IA | [Leer más](./00-Introduction/README.md) | Principiante | 20–40 min |
| 0.1 | Glosario de MCP | Definiciones en lenguaje sencillo de hosts, clientes, servidores, detección, autorización y otros términos básicos | [Glosario](./00-Introduction/glossary.md) | Principiante | Referencia |
| 01 | Explicación de los conceptos básicos | Exploración detallada de los conceptos básicos de MCP | [Leer más](./01-CoreConcepts/README.md) | Principiante | 20–40 min |
| 1.1 | Novedades de MCP (2026-07-28) | Protocolo sin estado, marco de extensiones y funciones obsoletas en la especificación actual | [Guía](./01-CoreConcepts/mcp-2026-07-28.md) | Principiante | 20–40 min |
| 02 | Seguridad en MCP | Amenazas a la seguridad y prácticas recomendadas; las listas de comprobación empresariales son opcionales | [Leer más](./02-Security/README.md) | Principiante | 20–40 min |
| 2.1 | Autorización CIMD y DCR | Comparación del registro CIMD preferido con la alternativa DCR obsoleta mediante un servidor MCP protegido | [Ejemplo](./02-Security/samples/cimd-dcr-auth/README.md) | Avanzado | 60–120 min |
| 03 | Introducción a MCP | Configuración del entorno, servidores/clientes básicos e integración | [Leer más](./03-GettingStarted/README.md) | Principiante | Navegación |
| 3.1 | Primer servidor | Crea tu primer servidor MCP | [Guía](./03-GettingStarted/01-first-server/README.md) | Principiante | 45–90 min |
| 3.2 | Primer cliente | Desarrolla un cliente MCP básico | [Guía](./03-GettingStarted/02-client/README.md) | Principiante | 45–90 min |
| 3.3 | Cliente con LLM | Integra modelos de lenguaje grandes | [Guía](./03-GettingStarted/03-llm-client/README.md) | Principiante | 45–90 min |
| 3.4 | Integración con VS Code | Usa servidores MCP en VS Code | [Guía](./03-GettingStarted/04-vscode/README.md) | Principiante | 45–90 min |
| 3.5 | Servidor stdio | Crea servidores mediante el transporte stdio | [Guía](./03-GettingStarted/05-stdio-server/README.md) | Principiante | 45–90 min |
| 3.6 | Transmisión HTTP | Implementa la transmisión HTTP en MCP | [Guía](./03-GettingStarted/06-http-streaming/README.md) | Principiante | 45–90 min |
| 3.7 | Microsoft Foundry Toolkit | Usa Microsoft Foundry Toolkit con MCP | [Guía](./03-GettingStarted/07-aitk/README.md) | Principiante | 45–90 min |
| 3.8 | Pruebas | Prueba tu implementación de servidor MCP | [Guía](./03-GettingStarted/08-testing/README.md) | Intermedio | 45–90 min |
| 3.9 | Implementación | Implementa servidores MCP en producción | [Guía](./03-GettingStarted/09-deployment/README.md) | Intermedio | 60–120 min |
| 3.10 | Uso avanzado del servidor | Usa servidores avanzados para aprovechar funciones avanzadas y mejorar la arquitectura | [Guía](./03-GettingStarted/10-advanced/README.md) | Avanzado | 60–120 min |
| 3.11 | Autenticación sencilla | Un capítulo que te enseña autenticación desde el principio y RBAC | [Guía](./03-GettingStarted/11-simple-auth/README.md) | Intermedio | 60–120 min |
| 3.12 | Hosts de MCP | Configura Claude Desktop, Cursor, Cline y otros hosts de MCP | [Guía](./03-GettingStarted/12-mcp-hosts/README.md) | Principiante | 45–90 min |
| 3.13 | MCP Inspector | Depura y prueba servidores MCP con la herramienta Inspector | [Guía](./03-GettingStarted/13-mcp-inspector/README.md) | Principiante | 30–45 min |
| 3.14 | Preguntar a un usuario o a un modelo (movido) | Se conserva para marcadores antiguos: preguntar a un usuario en 3.18, preguntar a un modelo en 5.6 o 3.3 | [Dónde ir ahora](./03-GettingStarted/14-sampling/README.md) | Referencia | 5 min |
| 3.15 | MCP Apps | Crea MCP Apps | [Guía](./03-GettingStarted/15-mcp-apps/README.md) | Avanzado | 60–120 min |
| 3.16 | ¿Qué es Foundry Toolbox? | **Opcional: requiere la nube.** Enumera las herramientas de una caja de herramientas de Microsoft Foundry con MCP Inspector y Python; requiere Azure (recursos de pago) | [Guía](./03-GettingStarted/16-foundry-toolbox/README.md) | Intermedio | 30–45 min |
| 3.17 | Solicitudes sin estado y controladores explícitos | Detección, metadatos, cestas vinculadas al solicitante y dos réplicas tras el enrutamiento por turnos; Python, TypeScript y C#, además de implementaciones de la interacción principal en Java y Rust | [Guía](./03-GettingStarted/17-stateless-core/README.md) | Intermedio | 45–60 min |
| 3.18 | Entrada de usuario en varios turnos | Solicitud de datos, consentimiento explícito, estado de continuación protegido y reintentos seguros; el modo URL pregunta en el navegador sin exponer credenciales; Python, TypeScript, C# y un cliente Java con paridad en modo URL | [Guía](./03-GettingStarted/18-multi-round-trip/README.md) | Intermedio | 45–60 min |
| 3.19 | Suscripciones y eventos de cambio | Escuchar cambios, confirmar, filtrar, volver a escuchar tras la interrupción de un flujo y eliminar duplicados en los reintentos con una clave de operación; Python | [Guía](./03-GettingStarted/19-subscriptions/README.md) | Intermedio | 30–45 min |
| 3.20 | Migrar un homólogo de noviembre | Sondear homólogos antiguos y nuevos, recurrir al anterior solo cuando esté permitido y nunca ante un error de autorización, y demostrar qué revisión se ejecutó con un seguimiento de intercambio; laboratorio en Python con tarjetas de migración para Python, TypeScript, C#, Java y Rust | [Guía](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Avanzado | 60–75 min |
| 04 | Implementación práctica | SDK, depuración, pruebas, plantillas de indicaciones reutilizables | [Leer más](./04-PracticalImplementation/README.md) | Intermedio | 60–120 min |
| 4.1 | Paginación | Gestionar grandes conjuntos de resultados con paginación basada en cursores | [Guía](./04-PracticalImplementation/pagination/README.md) | Intermedio | 45–90 min |
| 4.2 | Almacenamiento en caché | Almacenar en caché un catálogo sin compartir los datos de un inquilino: `ttlMs`, `cacheScope`, cachés privadas por contexto de autorización e invalidación ante cambios | [Guía](./04-PracticalImplementation/caching/README.md) | Intermedio | 30–45 min |
| 05 | Temas avanzados de MCP | IA multimodal, escalabilidad, uso empresarial | [Leer más](./05-AdvancedTopics/README.md) | Avanzado | Navegación |
| 5.1 | Integración con Azure | Integración de MCP con Azure | [Guía](./05-AdvancedTopics/mcp-integration/README.md) | Avanzado | 60–120 min |
| 5.2 | Multimodalidad | Trabajar con múltiples modalidades | [Guía](./05-AdvancedTopics/mcp-multi-modality/README.md) | Avanzado | 60–120 min |
| 5.3 | Demostración de OAuth2 | Implementar autenticación OAuth2 | [Guía](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | Intermedio | 60–120 min |
| 5.4 | Contexto explícito | Usar argumentos, URI de recursos y controladores acuñados por el servidor; Roots heredado está obsoleto en MCP `2026-07-28` | [Guía](./05-AdvancedTopics/mcp-root-contexts/README.md) | Avanzado | 60–120 min |
| 5.5 | Enrutamiento | Estrategias de enrutamiento de MCP | [Guía](./05-AdvancedTopics/mcp-routing/README.md) | Avanzado | 60–120 min |
| 5.6 | Llamar a un modelo directamente | Generar directamente con un proveedor de modelos, con límites de costo y consentimiento por separado; Sampling heredado está obsoleto en MCP `2026-07-28` | [Guía](./05-AdvancedTopics/mcp-sampling/README.md) | Avanzado | 60–120 min |
| 5.7 | Escalabilidad | Escalar implementaciones de MCP | [Guía](./05-AdvancedTopics/mcp-scaling/README.md) | Avanzado | 60–120 min |
| 5.8 | Seguridad | Consideraciones avanzadas de seguridad | [Guía](./05-AdvancedTopics/mcp-security/README.md) | Avanzado | 60–120 min |
| 5.9 | Búsqueda web | Implementar capacidades de búsqueda web | [Guía](./05-AdvancedTopics/web-search-mcp/README.md) | Avanzado | 60–120 min |
| 5.10 | Transmisión en tiempo real | Crear funcionalidad de transmisión en tiempo real | [Guía](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Avanzado | 60–120 min |
| 5.11 | Búsqueda en tiempo real | Implementar búsqueda en tiempo real | [Guía](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Avanzado | 60–120 min |
| 5.12 | Autenticación de Entra ID | Autenticación con Microsoft Entra ID | [Guía](./05-AdvancedTopics/mcp-security-entra/README.md) | Intermedio | 60–120 min |
| 5.13 | Integración con Foundry | Integración con Microsoft Foundry | [Guía](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Avanzado | 60–120 min |
| 5.14 | Ingeniería de contexto | Técnicas para una ingeniería de contexto eficaz | [Guía](./05-AdvancedTopics/mcp-contextengineering/README.md) | Avanzado | 60–120 min |
| 5.15 | Transporte personalizado de MCP | Implementaciones de transporte personalizado | [Guía](./05-AdvancedTopics/mcp-transport/README.md) | Avanzado | 60–120 min |
| 5.16 | Características del protocolo | Notificaciones de progreso, cancelación y plantillas de recursos | [Guía](./05-AdvancedTopics/mcp-protocol-features/README.md) | Avanzado | 60–120 min |
| 5.17 | Razonamiento multiagente adversarial | Dos agentes defienden posturas opuestas con herramientas MCP compartidas; un agente juez los evalúa | [Guía](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Avanzado | 60–120 min |
| 5.18 | Agente hospedado con Foundry Toolbox | **Opcional: requiere la nube.** Agente hospedado en Python o .NET que usa una caja de herramientas de Foundry, con una comprobación de aprobación del lado del llamador, fijación de versiones y búsqueda de herramientas; requiere Azure (recursos de pago) | [Guía](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Avanzado | 60–90 min |
| 5.19 | Extensiones beta | **Optativa.** Comparar Skills, Server Cards y Events por etapa del ciclo de vida; ejecutar un entorno de prueba local de Events en modo de sondeo | [Guía](./05-AdvancedTopics/mcp-beta-extensions/README.md) | Avanzado | 45–60 min |
| 5.20 | Extensión Tasks | Devolver una tarea, no una promesa: habilitar, sondear, proporcionar datos de entrada, cancelar y reanudar tras un reinicio (extensión beta); Python, C# | [Guía](./05-AdvancedTopics/mcp-tasks/README.md) | Avanzado | 60–75 min |
| 5.21 | Política de puerta de enlace | Autorizar la solicitud que la puerta de enlace realmente reenvía: comprobar el enrutamiento y los encabezados `Mcp-Param-*` con respecto al cuerpo, autorizar desde el token, elevar los ámbitos, propagar el contexto de seguimiento de W3C y reintentar de forma segura las escrituras perdidas; Python, TypeScript; política de APIM opcional | [Guía](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Avanzado | 75–90 min |
| 5.22 | Autenticación empresarial (optativa) | ¿Quién emitió este token y para quién? Comparar la delegación de usuarios, las credenciales de cliente (M2M) y el intercambio ID-JAG de autorización administrada por la empresa según el emisor y la audiencia, solo con emisores locales; Python, TypeScript | [Guía](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Avanzado | 60–90 min |
| 06 | Contribuciones de la comunidad | Cómo contribuir al ecosistema MCP | [Guía](./06-CommunityContributions/README.md) | Intermedio | 20–40 min |
| 6.1 | Descubrir no es lo mismo que confiar | Validar una entrada del registro, fijar las definiciones de herramientas y mantener el descubrimiento separado de los permisos | [Guía](./06-CommunityContributions/discover-vs-trust/README.md) | Intermedio | 45–60 min |
| 07 | Perspectivas de la adopción temprana | Historias de implementaciones en el mundo real | [Guía](./07-LessonsfromEarlyAdoption/README.md) | Intermedio | 20–40 min |
| 7.1 | Servidores MCP de Microsoft | Explorar ejemplos de servidores MCP de Microsoft | [Guía](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | Intermedio | 20–40 min |
| 08 | Prácticas recomendadas para MCP | Rendimiento, tolerancia a fallos, resiliencia | [Guía](./08-BestPractices/README.md) | Intermedio | 20–40 min |
| 8.1 | Complementos de confiabilidad | Explorar patrones de confiabilidad | [Guía](./08-BestPractices/reliability-sidecars/README.md) | Intermedio | 60–120 min |
| 8.2 | Diseño de herramientas | Diseñar herramientas que un modelo pueda elegir y un cliente pueda considerar confiables: resultados estructurados, límites de esquema y definiciones fijadas | [Guía](./08-BestPractices/tool-design/README.md) | Intermedio | 60–90 min |
| 09 | Casos prácticos de MCP | Ejemplos de implementación práctica | [Guía](./09-CaseStudy/README.md) | Intermedio | 20–40 min |
| 9.1 | Caso práctico de MCP para documentación | Explorar un escenario de servidor de documentación | [Guía](./09-CaseStudy/docs-mcp/README.md) | Intermedio | 45–90 min |
| 10 | Taller práctico | Crear un servidor MCP con Microsoft Foundry Toolkit | [Taller](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | Intermedio | Navegación |
| 10.1 | Modelos y agentes | Explorar modelos y agentes | [Laboratorio 1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | Intermedio | 45–90 min |
| 10.2 | Agente de navegador | Conectar un agente de navegador | [Laboratorio 2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | Intermedio | 45–90 min |
| 10.3 | Servidor meteorológico | Crear un servidor meteorológico | [Laboratorio 3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | Intermedio | 45–90 min |
| 10.4 | Flujo de trabajo de desarrollo | Automatizar un flujo de trabajo de Git y del editor | [Laboratorio 4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | Intermedio | 45–90 min |
| 11 | Integración de bases de datos con servidores MCP | Itinerario de aprendizaje práctico e integral de 13 laboratorios para la integración con PostgreSQL | [Laboratorios](./11-MCPServerHandsOnLabs/README.md) | Avanzado | Navegación |
| 11.1 | Introducción | Descripción general de MCP con integración de bases de datos y un caso de uso de análisis minorista | [Laboratorio 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | Avanzado | 45–90 min cada uno |
| 11.2 | Arquitectura principal | Comprender la arquitectura del servidor MCP, las capas de la base de datos y los patrones de seguridad | [Laboratorio 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | Avanzado | 45–90 min cada uno |
| 11.3 | Seguridad y multitenencia | Seguridad de nivel de fila, autenticación y acceso a datos multiinquilino | [Laboratorio 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | Avanzado | 45–90 min cada uno |
| 11.4 | Configuración del entorno | Configurar el entorno de desarrollo, Docker y los recursos de Azure | [Laboratorio 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | Avanzado | 45–90 min cada uno |
| 11.5 | Diseño de bases de datos | Configuración de PostgreSQL, diseño del esquema minorista y datos de ejemplo | [Laboratorio 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | Avanzado | 45–90 min cada uno |
| 11.6 | Implementación del servidor MCP | Crear un servidor con integración de bases de datos | [Laboratorio 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | Avanzado | 45–90 min cada uno |
| 11.7 | Desarrollo de herramientas | Crear herramientas de consulta de bases de datos e introspección de esquemas | [Laboratorio 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | Avanzado | 45–90 min cada uno |
| 11.8 | Búsqueda semántica | Implementar incrustaciones vectoriales con Azure OpenAI y pgvector | [Laboratorio 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | Avanzado | 45–90 min cada uno |
| 11.9 | Pruebas y depuración | Estrategias de prueba, herramientas de depuración y enfoques de validación | [Laboratorio 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | Avanzado | 45–90 min cada uno |
| 11.10 | Integración con VS Code | Configurar la integración de MCP con VS Code y el uso de AI Chat | [Laboratorio 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | Avanzado | 45–90 min cada uno |
| 11.11 | Estrategias de implementación | Implementación con Docker, Azure Container Apps y consideraciones de escalabilidad | [Laboratorio 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | Avanzado | 45–90 min cada uno |
| 11.11a | Dos réplicas reales | **Optativa.** Ejecutar la misma llamada en dos procesos de réplica con un almacén compartido, reiniciar uno, reintentar de forma segura y correlacionar seguimientos; plantilla opcional de Azure con presupuesto limitado | [Guía](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | Avanzado | 45–60 min |
| 11.12 | Supervisión | Application Insights, registro y supervisión del rendimiento | [Laboratorio 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | Avanzado | 45–90 min cada uno |
| 11.13 | Prácticas recomendadas | Optimización del rendimiento, refuerzo de la seguridad y consejos para producción | [Laboratorio 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | Avanzado | 45–90 min cada uno |
| 12 | Herramientas | Conectar servidores MCP a aplicaciones anfitrionas | [Guía](./12-tooling/README.md) | Intermedio | 20–40 min |
| 12.1 | Aplicación Copilot | Usar servidores MCP en la aplicación Copilot | [Guía](./12-tooling/01-copilot-app/README.md) | Intermedio | 45–90 min |

## Proyectos de código de ejemplo

Elige un ejemplo de calculadora para empezar y luego explora las implementaciones prácticas.

### Ejemplos básicos de calculadoras MCP

| Lenguaje | Descripción | Enlace |
|----------|-------------|------|
| C# | Ejemplo de servidor MCP | [Ver código](./03-GettingStarted/samples/csharp/README.md) |
| Java | Calculadora MCP | [Ver código](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | Demostración de MCP | [Ver código](./03-GettingStarted/samples/javascript/README.md) |
| Python | Servidor MCP | [Ver código](./03-GettingStarted/samples/python/README.md) |
| TypeScript | Ejemplo de MCP | [Ver código](./03-GettingStarted/samples/typescript/README.md) |
| Rust | Ejemplo de MCP | [Ver código](./03-GettingStarted/samples/rust/README.md) |

### Implementaciones avanzadas de MCP

| Lenguaje | Descripción | Enlace |
|----------|-------------|------|
| C# | Ejemplo avanzado | [Ver código](./04-PracticalImplementation/samples/csharp/README.md) |
| Java con Spring | Ejemplo de aplicación en contenedor | [Ver código](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | Ejemplo avanzado | [Ver código](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | Implementación compleja | [Ver código](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | Ejemplo de contenedor | [Ver código](./04-PracticalImplementation/samples/typescript/README.md) |

## Contexto esencial

MCP es un protocolo: un conjunto compartido de reglas para intercambiar información. Un **host** de MCP es una aplicación que administra las interacciones con un modelo y crea un **cliente** de MCP para cada **servidor** de MCP al que se conecta. Cada cliente se comunica con exactamente un servidor. Los servidores exponen capacidades como herramientas, recursos y prompts. El modelo en sí no es el cliente de MCP.

## Ayuda y recursos

- Usa la [guía de estudio](./study_guide.md) para consultar un mapa visual y las rutas de aprendizaje sugeridas, el [glosario](./00-Introduction/glossary.md) para los términos desconocidos y el [registro de cambios](./changelog.md) para ver las actualizaciones del plan de estudios.
- Únete al [Discord de Microsoft Foundry](https://discord.gg/nTYy5BXMWG) para hablar sobre MCP, o visita el [Foro de desarrolladores de Microsoft Foundry](https://aka.ms/foundry/forum) para enviar comentarios sobre el producto y notificar errores.
- Explora la [documentación de MCP](https://modelcontextprotocol.io/) y la [comunidad de MCP](https://modelcontextprotocol.io/community/communication).

### Compatibilidad con varios idiomas

#### Traducciones mantenidas con [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Árabe](../ar/README.md) | [Bengalí](../bn/README.md) | [Búlgaro](../bg/README.md) | [Birmano (Myanmar)](../my/README.md) | [Chino (simplificado)](../zh-CN/README.md) | [Chino (tradicional, Hong Kong)](../zh-HK/README.md) | [Chino (tradicional, Macao)](../zh-MO/README.md) | [Chino (tradicional, Taiwán)](../zh-TW/README.md) | [Croata](../hr/README.md) | [Checo](../cs/README.md) | [Danés](../da/README.md) | [Neerlandés](../nl/README.md) | [Estonio](../et/README.md) | [Finés](../fi/README.md) | [Francés](../fr/README.md) | [Alemán](../de/README.md) | [Griego](../el/README.md) | [Hebreo](../he/README.md) | [Hindi](../hi/README.md) | [Húngaro](../hu/README.md) | [Indonesio](../id/README.md) | [Italiano](../it/README.md) | [Japonés](../ja/README.md) | [Canarés](../kn/README.md) | [Jemer](../km/README.md) | [Coreano](../ko/README.md) | [Lituano](../lt/README.md) | [Malayo](../ms/README.md) | [Malayalam](../ml/README.md) | [Maratí](../mr/README.md) | [Nepalí](../ne/README.md) | [Pidgin nigeriano](../pcm/README.md) | [Noruego](../no/README.md) | [Persa (farsi)](../fa/README.md) | [Polaco](../pl/README.md) | [Portugués (Brasil)](../pt-BR/README.md) | [Portugués (Portugal)](../pt-PT/README.md) | [Punyabí (gurmují)](../pa/README.md) | [Rumano](../ro/README.md) | [Ruso](../ru/README.md) | [Serbio (cirílico)](../sr/README.md) | [Eslovaco](../sk/README.md) | [Esloveno](../sl/README.md) | [Español](./README.md) | [Suajili](../sw/README.md) | [Sueco](../sv/README.md) | [Tagalo (filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Tailandés](../th/README.md) | [Turco](../tr/README.md) | [Ucraniano](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamita](../vi/README.md)

> **¿Prefieres clonar localmente?**
>
> Este repositorio incluye traducciones a más de 50 idiomas, lo que aumenta considerablemente el tamaño de la descarga. Para clonar sin traducciones, usa la extracción dispersa:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Así obtendrás todo lo que necesitas para completar el curso con una descarga mucho más rápida.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 Contribuir a la comunidad de aprendizaje

¡Este plan de estudios se enriquece con las contribuciones de estudiantes como tú! Ya sea que corrijas un error tipográfico, sugieras una explicación más clara o añadas un ejemplo nuevo, tus contribuciones ayudan a otros principiantes a tener éxito.

Gracias al Profesional Valorado de Microsoft [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) por contribuir ejemplos de código.

El proceso de contribución está diseñado para ser acogedor y brindar apoyo. La mayoría de las contribuciones requieren un Acuerdo de licencia de colaborador (CLA), pero las herramientas automatizadas te guiarán fácilmente durante el proceso.

## 📜 Aprendizaje de código abierto

Todo este plan de estudios está disponible bajo la [LICENCIA](../../LICENSE) MIT, lo que significa que puedes usarlo, modificarlo y compartirlo libremente. Esto respalda nuestra misión de hacer que el conocimiento de MCP sea accesible para desarrolladores de todo el mundo.
## 🤝 Pautas para contribuir

Este proyecto acepta contribuciones y sugerencias.  La mayoría de las contribuciones requieren que aceptes un
Acuerdo de licencia de colaborador (CLA), que declara que tienes derecho a otorgarnos, y efectivamente nos otorgas,
los derechos para usar tu contribución. Para más detalles, visita <https://cla.opensource.microsoft.com>.

Cuando envíes una solicitud de incorporación de cambios, un bot de CLA determinará automáticamente si necesitas proporcionar
un CLA y marcará la solicitud de incorporación de cambios adecuadamente (por ejemplo, con una comprobación de estado o un comentario). Solo tienes que seguir las instrucciones
proporcionadas por el bot. Solo tendrás que hacerlo una vez en todos los repositorios que usan nuestro CLA.

Este proyecto ha adoptado el [Código de conducta de código abierto de Microsoft](https://opensource.microsoft.com/codeofconduct/).
Para obtener más información, consulta las [preguntas frecuentes sobre el Código de conducta](https://opensource.microsoft.com/codeofconduct/faq/) o
contacta con [opencode@microsoft.com](mailto:opencode@microsoft.com) si tienes otras preguntas o comentarios.

---

*¿Listo para comenzar tu recorrido por MCP? Empieza con [Módulo 00 - Introducción a MCP](./00-Introduction/README.md) y da tus primeros pasos en el mundo del desarrollo con el Protocolo de contexto de modelo!*



## 🎒 Otros cursos
¡Nuestro equipo crea otros cursos! Échales un vistazo:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j para principiantes](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js para principiantes](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain para principiantes](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agentes
[![AZD para principiantes](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![IA en Edge para principiantes](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP para principiantes](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Agentes de IA para principiantes](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Serie de IA generativa
[![IA generativa para principiantes](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![IA generativa (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![IA generativa (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![IA generativa (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Aprendizaje básico
[![Aprendizaje automático para principiantes](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Ciencia de datos para principiantes](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![IA para principiantes](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Ciberseguridad para principiantes](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Desarrollo web para principiantes](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT para principiantes](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Desarrollo de XR para principiantes](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Serie Copilot
[![Copilot para programación en pareja con IA](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot para C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Aventura de Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->