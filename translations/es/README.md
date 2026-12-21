# Protocolo de contexto de modelo (MCP) para principiantes

![MCP para principiantes](../../translated_images/es/mcp-beginners.2ce2b317996369ff.webp) 

[![Contribuidores de GitHub](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![Incidencias de GitHub](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![Solicitudes de incorporación de cambios de GitHub](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![Se aceptan solicitudes de incorporación de cambios](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![Lista destacada de MCP](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![Seguidores de GitHub](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![Bifurcaciones de GitHub](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![Estrellas de GitHub](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Discord de Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Este currículo de código abierto presenta los fundamentos del Protocolo de contexto de modelo (MCP) mediante ejemplos reales en distintos lenguajes, incluidos .NET (C#), Java, TypeScript, JavaScript, Rust y Python. Está diseñado para desarrolladores y se centra en técnicas prácticas para crear flujos de trabajo de IA modulares, escalables y seguros, desde el primer servidor basado en solicitudes hasta el descubrimiento, la autorización, las pruebas, la implementación, el enrutamiento y el escalado.

## Lo que aprenderás

- Explicar los hosts, clientes y servidores de MCP, así como sus capacidades.
- Explicar cómo funciona el modelo de MCP sin estado y basado en solicitudes: no hay que configurar ninguna sesión; los servidores se describen mediante `server/discover`, y cada solicitud incluye sus propios metadatos.
- Crear y probar un servidor MCP y conectar un cliente.
- Aplicar prácticas de seguridad a las aplicaciones MCP.
- Usar MCP en proyectos prácticos y explorar patrones avanzados.

## Inicio rápido

Necesitarás conocimientos básicos de programación, [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/)y [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/), que incluye npm.

1. Clona el repositorio y ábrelo en VS Code:

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   Para descargarlo sin traducciones, sigue las instrucciones de sparse-checkout en [Compatibilidad con varios idiomas](#multi-language-support).
2. Instala y compila el ejemplo [del primer servidor en TypeScript](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. Ejecuta `npm run inspector` como se describe en el ejemplo. Usa la versión corregida de Inspector 2.18.0, selecciona el protocolo moderno, conéctate e invoca `add` con `1` y `2`; el resultado debería ser `3`. La [guía de Inspector](./03-GettingStarted/13-mcp-inspector/README.md) explica la herramienta y el aviso de seguridad de la versión 2.17.0.

   Si el paquete de Inspector no está disponible en tu registro, sigue las [instrucciones para compilar desde el código fuente](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md), luego ejecuta este comando desde el directorio del ejemplo y sustituye `<inspector-cli-path>` por la ruta al CLI compilado:

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. Continúa con la lección sobre el [primer servidor](./03-GettingStarted/01-first-server/README.md) y la [ruta de aprendizaje](#your-learning-journey). Para usar otro lenguaje, elige un [ejemplo de calculadora](#basic-mcp-calculator-samples), como la [calculadora en Python](./03-GettingStarted/samples/python/README.md).

## de MCP

Este currículo está dirigido a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28). MCP usa versiones de protocolo basadas en fechas; consulta [el control de versiones de la especificación](https://modelcontextprotocol.io/specification/versioning) y [Novedades de MCP](./01-CoreConcepts/mcp-2026-07-28.md) para obtener más detalles.

La versión `2026-07-28` elimina el `initialize` protocolo de enlace y la `Mcp-Session-Id` sesión de protocolo. No es necesario abrir una sesión antes de llamar a una herramienta: cada solicitud incluye la versión del protocolo y las capacidades del cliente, y un cliente puede llamar primero a `server/discover` para descubrir qué admite un servidor. Las aplicaciones pueden seguir manteniendo su propio estado; MCP simplemente no exige que el protocolo lo transporte. Las lecciones que conservan deliberadamente el comportamiento anterior lo indican como heredado.

## Estado actual

A fecha del 4 de diciembre de 2026, las lecciones y los ejemplos oficiales de los módulos 00-12 están dirigidos a MCP `2026-07-28`. Los servidores, hosts y proveedores externos mencionados en las lecciones pueden admitir otras revisiones.

- **Comprobaciones automatizadas:** El [flujo de trabajo de validación de ejemplos](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([pasó](../../.github/workflows/samples-ci.yml)) 60 trabajos el `main` en la confirmación `7977ad14`; se omitió un trabajo condicional. Incluye Rust, Java, JavaScript y TypeScript, .NET y Python. Algunos trabajos son conjuntos de pruebas compartidos que cubren varios ejemplos. Los cambios posteriores se validan en sus propias solicitudes de incorporación de cambios.
- **Qué no demuestran las comprobaciones:** Ejecutan compilaciones y pruebas sin conexión. No ejecutan todos los fragmentos de código de las lecciones ni prueban proveedores de modelos o de nube en vivo, flujos de inicio de sesión ni herramientas gráficas. Consulta los requisitos previos de cada lección para ver qué pasos requieren tus propias cuentas o recursos.
- **Detalles e historial:** El [registro de cambios](./changelog.md) enumera los cambios del currículo por fecha. El [informe de remediación](./REMEDIATION_REPORT.md) documenta el alcance de la verificación y las brechas pendientes, mientras que el [informe de auditoría](./AUDIT_REPORT.md) es la referencia histórica del 2 de diciembre.
- **Traducciones:** Solo los archivos en inglés se actualizan manualmente. Las copias traducidas se generan automáticamente y pueden quedar rezagadas con respecto a los cambios recientes en inglés.

## Tu ruta de aprendizaje

Sigue estas etapas en orden o usa la tabla del currículo para elegir un tema.

1. **Comprender:** Empieza con la [introducción](./00-Introduction/README.md) y los [conceptos básicos](./01-CoreConcepts/README.md).
2. **Crear:** Crea un [primer servidor](./03-GettingStarted/01-first-server/README.md), [cliente](./03-GettingStarted/02-client/README.md)y un [cliente LLM](./03-GettingStarted/03-llm-client/README.md). Después, explora [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [HTTP transmisible](./03-GettingStarted/06-http-streaming/README.md)y [Inspector](./03-GettingStarted/13-mcp-inspector/README.md). Como opción, prueba [Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) y otros [hosts de MCP](./03-GettingStarted/12-mcp-hosts/README.md).
3. **Proteger:** Estudia [la seguridad](./02-Security/README.md), [la autenticación sencilla](./03-GettingStarted/11-simple-auth/README.md), [OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md)y [Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **Aplicar:** Explora [las pruebas](./03-GettingStarted/08-testing/README.md), [la implementación](./03-GettingStarted/09-deployment/README.md), [la implementación práctica](./04-PracticalImplementation/README.md), [las prácticas recomendadas](./08-BestPractices/README.md)y los [casos prácticos](./09-CaseStudy/README.md).
5. **Profundizar:** Elige entre los [temas avanzados](./05-AdvancedTopics/README.md), [las contribuciones de la comunidad](./06-CommunityContributions/README.md), [las lecciones de adopción temprana](./07-LessonsfromEarlyAdoption/README.md), [el taller](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [los laboratorios de bases de datos](./11-MCPServerHandsOnLabs/README.md)y las [herramientas](./12-tooling/README.md). Como opción, explora [el uso avanzado de servidores](./03-GettingStarted/10-advanced/README.md), [la elicitación MRTR](./05-AdvancedTopics/mcp-protocol-features/README.md)y [MCP Apps](./03-GettingStarted/15-mcp-apps/README.md).

## Currículo completo

Los tiempos son estimaciones aproximadas para planificar, no duraciones medidas, y no incluyen la configuración, las descargas ni el aprovisionamiento de recursos en la nube. Los índices sirven para navegar, no son lecciones adicionales con una duración asignada. **Principiante** supone que no tienes experiencia con MCP; **intermedio** supone que puedes crear una herramienta local; **avanzado** supone que puedes protegerla y probarla. Cada lección enlazada indica sus propios requisitos previos.

| Módulo | Tema | Descripción | Enlace | Nivel | Tiempo estimado |
|--------|-------|-------------|------|-------|----------------|
| 00 | Introducción a MCP | Descripción general del Protocolo de contexto de modelo y su importancia en las canalizaciones de IA | [Más información](./00-Introduction/README.md) | Principiante | 20–40 min |
| 0.1 | Glosario de MCP | Definiciones en lenguaje sencillo de hosts, clientes, servidores, descubrimiento, autorización y otros términos básicos | [Glosario](./00-Introduction/glossary.md) | Principiante | Referencia |
| 01 | Explicación de los conceptos básicos | Exploración detallada de los conceptos básicos de MCP | [Más información](./01-CoreConcepts/README.md) | Principiante | 20–40 min |
| 1.1 | Novedades de MCP (2026-07-28) | Protocolo sin estado, marco de extensiones y funciones obsoletas en la especificación actual | [Guía](./01-CoreConcepts/mcp-2026-07-28.md) | Principiante | 20–40 min |
| 02 | Seguridad en MCP | Amenazas de seguridad y prácticas recomendadas; las listas de comprobación empresariales son opcionales | [Más información](./02-Security/README.md) | Principiante | 20–40 min |
| 2.1 | Autorización CIMD y DCR | Compara el registro CIMD preferido con la alternativa DCR obsoleta mediante un servidor MCP protegido | [Ejemplo](./02-Security/samples/cimd-dcr-auth/README.md) | Avanzado | 60–120 min |
| 03 | Introducción a MCP | Configuración del entorno, servidores básicos/clientes, integración | [Más información](./03-GettingStarted/README.md) | Principiante | Navegación |
| 3.1 | Primer servidor | Crea tu primer servidor MCP | [Guía](./03-GettingStarted/01-first-server/README.md) | Principiante | 45–90 min |
| 3.2 | Primer cliente | Desarrolla un cliente MCP básico | [Guía](./03-GettingStarted/02-client/README.md) | Principiante | 45–90 min |
| 3.3 | Cliente con LLM | Integra modelos de lenguaje grandes | [Guía](./03-GettingStarted/03-llm-client/README.md) | Principiante | 45–90 min |
| 3.4 | Integración con VS Code | Usa servidores MCP en VS Code | [Guía](./03-GettingStarted/04-vscode/README.md) | Principiante | 45–90 min |
| 3.5 | Servidor stdio | Crea servidores mediante el transporte stdio | [Guía](./03-GettingStarted/05-stdio-server/README.md) | Principiante | 45–90 min |
| 3.6 | Transmisión HTTP | Implementa la transmisión HTTP en MCP | [Guía](./03-GettingStarted/06-http-streaming/README.md) | Principiante | 45–90 min |
| 3.7 | Microsoft Foundry Toolkit | Usa Microsoft Foundry Toolkit con MCP | [Guía](./03-GettingStarted/07-aitk/README.md) | Principiante | 45–90 min |
| 3.8 | Pruebas | Prueba la implementación de tu servidor MCP | [Guía](./03-GettingStarted/08-testing/README.md) | Intermedio | 45–90 min |
| 3.9 | Implementación | Implementa servidores MCP en producción | [Guía](./03-GettingStarted/09-deployment/README.md) | Intermedio | 60–120 min |
| 3.10 | Uso avanzado de servidores | Usa servidores avanzados para aprovechar funciones avanzadas y mejorar la arquitectura | [Guía](./03-GettingStarted/10-advanced/README.md) | Avanzado | 60–120 min |
| 3.11 | Autenticación sencilla | Un capítulo que te enseña la autenticación desde el principio y RBAC | [Guía](./03-GettingStarted/11-simple-auth/README.md) | Intermedio | 60–120 min |
| 3.12 | Hosts de MCP | Configura Claude Desktop, Cursor, Cline y otros hosts de MCP | [Guía](./03-GettingStarted/12-mcp-hosts/README.md) | Principiante | 45–90 min |
| 3.13 | MCP Inspector | Depura y prueba servidores MCP con la herramienta Inspector | [Guía](./03-GettingStarted/13-mcp-inspector/README.md) | Principiante | 30–45 min |
| 3.14 | Preguntar a un usuario o a un modelo (movido) | Se conserva para marcadores antiguos: preguntar a un usuario en 3.18, preguntar a un modelo en 5.6 o 3.3 | [Adónde ir ahora](./03-GettingStarted/14-sampling/README.md) | Referencia | 5 min |
| 3.15 | MCP Apps | Crea MCP Apps | [Guía](./03-GettingStarted/15-mcp-apps/README.md) | Avanzado | 60–120 min |
| 3.16 | ¿Qué es Foundry Toolbox? | **Opcional; requiere la nube.** Enumera las herramientas de una caja de herramientas de Microsoft Foundry con MCP Inspector y Python; requiere recursos de Azure (de pago) | [Guía](./03-GettingStarted/16-foundry-toolbox/README.md) | Intermedio | 30–45 min |
| 3.17 | Solicitudes sin estado e identificadores explícitos | Descubrimiento, metadatos, cestas vinculadas al llamador y dos réplicas detrás del enrutamiento round-robin; Python, TypeScript, C#, además de implementaciones del intercambio principal en Java y Rust | [Guía](./03-GettingStarted/17-stateless-core/README.md) | Intermedio | 45–60 min |
| 3.18 | Entrada del usuario en varios intercambios | Elicitación, consentimiento explícito, estado de continuación protegido y reintentos seguros; el modo URL solicita datos en el navegador sin exponer credenciales; Python, TypeScript, C#, además de un cliente Java con paridad del modo URL | [Guía](./03-GettingStarted/18-multi-round-trip/README.md) | Intermedio | 45–60 min |
| 3.19 | Suscripciones y eventos de cambio | Escucha los cambios, confirma su recepción, filtra, vuelve a escuchar tras una interrupción de la transmisión y deduplica los reintentos con una clave de operación; Python | [Guía](./03-GettingStarted/19-subscriptions/README.md) | Intermedio | 30–45 min |
| 3.20 | Migrar un par de noviembre | Sondea los pares antiguos y nuevos, recurre al anterior solo cuando esté permitido y nunca ante un error de autorización, y demuestra qué revisión se ejecutó con un seguimiento de la comunicación; laboratorio de Python con tarjetas de migración para Python, TypeScript, C#, Java y Rust | [Guía](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Avanzado | 60–75 min |
| 04 | Implementación práctica | SDK, depuración, pruebas, plantillas de indicaciones reutilizables | [Más información](./04-PracticalImplementation/README.md) | Intermedio | 60–120 min |
| 4.1 | Paginación | Gestiona grandes conjuntos de resultados con paginación basada en cursores | [Guía](./04-PracticalImplementation/pagination/README.md) | Intermedio | 45–90 min |
| 4.2 | Almacenamiento en caché | Almacena un catálogo en caché sin compartir los datos de un inquilino: `ttlMs`, `cacheScope`, cachés privadas para cada contexto de autorización e invalidación ante cambios | [Guía](./04-PracticalImplementation/caching/README.md) | Intermedio | 30–45 min |
| 05 | Temas avanzados de MCP | IA multimodal, escalado, uso empresarial | [Más información](./05-AdvancedTopics/README.md) | Avanzado | Navegación |
| 5.1 | Integración con Azure | Integración de MCP con Azure | [Guía](./05-AdvancedTopics/mcp-integration/README.md) | Avanzado | 60–120 min |
| 5.2 | Multimodalidad | Trabajar con varias modalidades | [Guía](./05-AdvancedTopics/mcp-multi-modality/README.md) | Avanzado | 60–120 min |
| 5.3 | Demostración de OAuth2 | Implementar la autenticación OAuth2 | [Guía](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | Intermedio | 60–120 min |
| 5.4 | Contexto explícito | Usa argumentos, URI de recursos e identificadores emitidos por el servidor; Roots heredado está obsoleto en MCP `2026-07-28` | [Guía](./05-AdvancedTopics/mcp-root-contexts/README.md) | Avanzado | 60–120 min |
| 5.5 | Enrutamiento | Estrategias de enrutamiento de MCP | [Guía](./05-AdvancedTopics/mcp-routing/README.md) | Avanzado | 60–120 min |
| 5.6 | Llamar directamente a un modelo | Genera contenido directamente con un proveedor de modelos, con límites de coste y consentimiento independiente; Sampling heredado está obsoleto en MCP `2026-07-28` | [Guía](./05-AdvancedTopics/mcp-sampling/README.md) | Avanzado | 60–120 min |
| 5.7 | Escalado | Escala implementaciones de MCP | [Guía](./05-AdvancedTopics/mcp-scaling/README.md) | Avanzado | 60–120 min |
| 5.8 | Seguridad | Consideraciones avanzadas de seguridad | [Guía](./05-AdvancedTopics/mcp-security/README.md) | Avanzado | 60–120 min |
| 5.9 | Búsqueda web | Implementar capacidades de búsqueda web | [Guía](./05-AdvancedTopics/web-search-mcp/README.md) | Avanzado | 60–120 min |
| 5.10 | Transmisión en tiempo real | Crear funcionalidades de transmisión en tiempo real | [Guía](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Avanzado | 60–120 min |
| 5.11 | Búsqueda en tiempo real | Implementar búsquedas en tiempo real | [Guía](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Avanzado | 60–120 min |
| 5.12 | Autenticación de Entra ID | Autenticación con Microsoft Entra ID | [Guía](./05-AdvancedTopics/mcp-security-entra/README.md) | Intermedio | 60–120 min |
| 5.13 | Integración con Foundry | Integración con Microsoft Foundry | [Guía](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Avanzado | 60–120 min |
| 5.14 | Ingeniería de contexto | Técnicas para una ingeniería de contexto eficaz | [Guía](./05-AdvancedTopics/mcp-contextengineering/README.md) | Avanzado | 60–120 min |
| 5.15 | Transporte personalizado de MCP | Implementaciones de transporte personalizado | [Guía](./05-AdvancedTopics/mcp-transport/README.md) | Avanzado | 60–120 min |
| 5.16 | Funciones del protocolo | Notificaciones de progreso, cancelación y plantillas de recursos | [Guía](./05-AdvancedTopics/mcp-protocol-features/README.md) | Avanzado | 60–120 min |
| 5.17 | Razonamiento multiagente adversarial | Dos agentes defienden posturas opuestas con herramientas de MCP compartidas; un agente juez evalúa el resultado | [Guía](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Avanzado | 60–120 min |
| 5.18 | Agente hospedado con Foundry Toolbox | **Opcional: se requiere la nube.** Agente hospedado en Python o .NET que usa una caja de herramientas de Foundry, con una comprobación de aprobación en el lado del llamador, fijación de versiones y búsqueda de herramientas; requiere Azure (recursos de pago) | [Guía](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Avanzado | 60–90 min |
| 5.19 | Extensiones beta | **Optativa.** Compara Skills, Server Cards y Events por etapa del ciclo de vida; ejecuta una instancia de prueba local de Events en modo de sondeo | [Guía](./05-AdvancedTopics/mcp-beta-extensions/README.md) | Avanzado | 45–60 min |
| 5.20 | Extensión Tasks | Devuelve una tarea, no una promesa: habilítala, consulta su estado, proporciona datos de entrada, cancélala y reanúdala tras un reinicio (Extensión beta); Python, C# | [Guía](./05-AdvancedTopics/mcp-tasks/README.md) | Avanzado | 60–75 min |
| 5.21 | Política de gateway | Autoriza la solicitud que realmente reenvía un gateway: comprueba el enrutamiento y los `Mcp-Param-*` encabezados frente al cuerpo, autoriza a partir del token, exige permisos de ámbito adicionales, propaga el contexto de seguimiento W3C y reintenta de forma segura las escrituras perdidas; Python, TypeScript; política de APIM opcional | [Guía](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Avanzado | 75–90 min |
| 5.22 | Autenticación empresarial (optativa) | ¿Quién emitió este token y para quién? Compara la delegación de usuario y las credenciales de cliente (M2M) y el intercambio ID-JAG de autorización administrada por la empresa, según el emisor y la audiencia, solo con emisores locales; Python, TypeScript | [Guía](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Avanzado | 60–90 min |
| 06 | Contribuciones de la comunidad | Cómo contribuir al ecosistema MCP | [Guía](./06-CommunityContributions/README.md) | Intermedio | 20–40 min |
| 6.1 | Descubrir no es lo mismo que confiar | Valida una entrada del registro, fija las definiciones de herramientas y mantén el descubrimiento separado de los permisos | [Guía](./06-CommunityContributions/discover-vs-trust/README.md) | Intermedio | 45–60 min |
| 07 | Perspectivas de la adopción temprana | Historias de implementación en el mundo real | [Guía](./07-LessonsfromEarlyAdoption/README.md) | Intermedio | 20–40 min |
| 7.1 | Servidores MCP de Microsoft | Explora ejemplos de servidores MCP de Microsoft | [Guía](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | Intermedio | 20–40 min |
| 08 | Prácticas recomendadas para MCP | Rendimiento, tolerancia a fallos y resiliencia | [Guía](./08-BestPractices/README.md) | Intermedio | 20–40 min |
| 8.1 | Sidecars de confiabilidad | Explora patrones de confiabilidad | [Guía](./08-BestPractices/reliability-sidecars/README.md) | Intermedio | 60–120 min |
| 8.2 | Diseño de herramientas | Diseña herramientas que un modelo pueda elegir y en las que un cliente pueda confiar: resultados estructurados, límites de esquema y definiciones fijadas | [Guía](./08-BestPractices/tool-design/README.md) | Intermedio | 60–90 min |
| 09 | Casos prácticos de MCP | Ejemplos de implementación práctica | [Guía](./09-CaseStudy/README.md) | Intermedio | 20–40 min |
| 9.1 | Caso práctico de MCP para documentación | Explora un escenario de servidor de documentación | [Guía](./09-CaseStudy/docs-mcp/README.md) | Intermedio | 45–90 min |
| 10 | Taller práctico | Creación de un servidor MCP con Microsoft Foundry Toolkit | [Taller](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | Intermedio | Navegación |
| 10.1 | Modelos y agentes | Explora modelos y agentes | [Laboratorio 1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | Intermedio | 45–90 min |
| 10.2 | Agente de navegador | Conecta un agente de navegador | [Laboratorio 2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | Intermedio | 45–90 min |
| 10.3 | Servidor meteorológico | Crea un servidor meteorológico | [Laboratorio 3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | Intermedio | 45–90 min |
| 10.4 | Flujo de trabajo de desarrollo | Automatiza un flujo de trabajo con Git y un editor | [Laboratorio 4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | Intermedio | 45–90 min |
| 11 | Integración de bases de datos con servidores MCP | Ruta de aprendizaje práctica integral de 13 laboratorios para la integración con PostgreSQL | [Laboratorios](./11-MCPServerHandsOnLabs/README.md) | Avanzado | Navegación |
| 11.1 | Introducción | Descripción general de MCP con integración de bases de datos y caso de uso de análisis minorista | [Laboratorio 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | Avanzado | 45–90 min cada uno |
| 11.2 | Arquitectura central | Comprensión de la arquitectura del servidor MCP, las capas de la base de datos y los patrones de seguridad | [Laboratorio 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | Avanzado | 45–90 min cada uno |
| 11.3 | Seguridad y multiinquilinato | Seguridad a nivel de fila, autenticación y acceso a datos multiinquilino | [Laboratorio 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | Avanzado | 45–90 min cada uno |
| 11.4 | Configuración del entorno | Configuración del entorno de desarrollo, Docker y recursos de Azure | [Laboratorio 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | Avanzado | 45–90 min cada uno |
| 11.5 | Diseño de bases de datos | Configuración de PostgreSQL, diseño del esquema minorista y datos de ejemplo | [Laboratorio 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | Avanzado | 45–90 min cada uno |
| 11.6 | Implementación del servidor MCP | Creación de un servidor con integración de bases de datos | [Laboratorio 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | Avanzado | 45–90 min cada uno |
| 11.7 | Desarrollo de herramientas | Creación de herramientas de consulta de bases de datos e introspección de esquemas | [Laboratorio 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | Avanzado | 45–90 min cada uno |
| 11.8 | Búsqueda semántica | Implementación de incrustaciones vectoriales con Azure OpenAI y pgvector | [Laboratorio 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | Avanzado | 45–90 min cada uno |
| 11.9 | Pruebas y depuración | Estrategias de prueba, herramientas de depuración y enfoques de validación | [Laboratorio 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | Avanzado | 45–90 min cada uno |
| 11.10 | Integración con VS Code | Configuración de la integración de MCP con VS Code y uso de AI Chat | [Laboratorio 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | Avanzado | 45–90 min cada uno |
| 11.11 | Estrategias de implementación | Implementación con Docker, Azure Container Apps y consideraciones de escalado | [Laboratorio 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | Avanzado | 45–90 min cada uno |
| 11.11a | Dos réplicas reales | **Optativa.** Ejecuta la misma llamada en dos procesos de réplica con un almacén compartido, reinicia uno, reintenta de forma segura y correlaciona los seguimientos; plantilla opcional de Azure con presupuesto limitado | [Guía](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | Avanzado | 45–60 min |
| 11.12 | Supervisión | Application Insights, registro y supervisión del rendimiento | [Laboratorio 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | Avanzado | 45–90 min cada uno |
| 11.13 | Prácticas recomendadas | Optimización del rendimiento, refuerzo de la seguridad y consejos para producción | [Laboratorio 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | Avanzado | 45–90 min cada uno |
| 12 | Herramientas | Conecta servidores MCP a aplicaciones host | [Guía](./12-tooling/README.md) | Intermedio | 20–40 min |
| 12.1 | Aplicación Copilot | Usa servidores MCP en la aplicación Copilot | [Guía](./12-tooling/01-copilot-app/README.md) | Intermedio | 45–90 min |

## Proyectos de código de ejemplo

Elige un ejemplo de calculadora para empezar y luego explora las implementaciones prácticas.

### Ejemplos básicos de calculadora MCP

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

## Conceptos esenciales

MCP es un protocolo: un conjunto compartido de reglas para intercambiar información. Un **host** es una aplicación que gestiona las interacciones con un modelo y crea un **cliente** MCP para cada **servidor** al que se conecta. Cada cliente se comunica con exactamente un servidor. Los servidores exponen capacidades como herramientas, recursos y prompts. El modelo en sí no es el cliente MCP.

## Ayuda y recursos

- Usa la [guía de estudio](./study_guide.md) para consultar un mapa visual y las rutas de aprendizaje sugeridas, el [glosario](./00-Introduction/glossary.md) para términos desconocidos y el [registro de cambios](./changelog.md) para ver las actualizaciones del plan de estudios.
- Únete al [Discord de Microsoft Foundry](https://discord.gg/nTYy5BXMWG) para hablar sobre MCP, o visita el [foro para desarrolladores de Microsoft Foundry](https://aka.ms/foundry/forum) para compartir comentarios sobre el producto y notificar errores.
- Explora la [documentación de MCP](https://modelcontextprotocol.io/) y la [comunidad de MCP](https://modelcontextprotocol.io/community/communication).

### Compatibilidad con varios idiomas

#### Traducciones mantenidas con [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Árabe](../ar/README.md) | [Bengalí](../bn/README.md) | [Búlgaro](../bg/README.md) | [Birmano (Myanmar)](../my/README.md) | [Chino (Simplificado)](../zh-CN/README.md) | [Chino (Tradicional, Hong Kong)](../zh-HK/README.md) | [Chino (Tradicional, Macao)](../zh-MO/README.md) | [Chino (Tradicional, Taiwán)](../zh-TW/README.md) | [Croata](../hr/README.md) | [Checo](../cs/README.md) | [Danés](../da/README.md) | [Neerlandés](../nl/README.md) | [Estonio](../et/README.md) | [Finés](../fi/README.md) | [Francés](../fr/README.md) | [Alemán](../de/README.md) | [Griego](../el/README.md) | [Hebreo](../he/README.md) | [Hindi](../hi/README.md) | [Húngaro](../hu/README.md) | [Indonesio](../id/README.md) | [Italiano](../it/README.md) | [Japonés](../ja/README.md) | [Canarés](../kn/README.md) | [Jemer](../km/README.md) | [Coreano](../ko/README.md) | [Lituano](../lt/README.md) | [Malayo](../ms/README.md) | [Malayalam](../ml/README.md) | [Maratí](../mr/README.md) | [Nepalí](../ne/README.md) | [Nigeriano pidgin](../pcm/README.md) | [Noruego](../no/README.md) | [Persa (Farsi)](../fa/README.md) | [Polaco](../pl/README.md) | [Portugués (Brasil)](../pt-BR/README.md) | [Portugués (Portugal)](../pt-PT/README.md) | [Punyabí (Gurmují)](../pa/README.md) | [Rumano](../ro/README.md) | [Ruso](../ru/README.md) | [Serbio (Cirílico)](../sr/README.md) | [Eslovaco](../sk/README.md) | [Esloveno](../sl/README.md) | [Español](./README.md) | [Suajili](../sw/README.md) | [Sueco](../sv/README.md) | [Tagalo (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Tailandés](../th/README.md) | [Turco](../tr/README.md) | [Ucraniano](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamita](../vi/README.md)

> **Prefiere clonar localmente?**
>
> Este repositorio incluye traducciones a más de 50 idiomas, lo que aumenta considerablemente el tamaño de la descarga. Para clonar sin las traducciones, usa una extracción dispersa:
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
> Así tendrás todo lo necesario para completar el curso y una descarga mucho más rápida.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 Colabora con la comunidad de aprendizaje

Este plan de estudios mejora gracias a las contribuciones de estudiantes como tú! Ya sea que corrijas un error tipográfico, sugieras una explicación más clara o añadas un nuevo ejemplo, tus contribuciones ayudan a otros principiantes a alcanzar el éxito.

Gracias al Microsoft Valued Professional [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) por contribuir con ejemplos de código.

El proceso de contribución está diseñado para ser acogedor y brindar apoyo. La mayoría de las contribuciones requieren un Acuerdo de licencia de colaborador (CLA), pero las herramientas automatizadas te guiarán fácilmente durante el proceso.

## 📜 Aprendizaje de código abierto

Todo este plan de estudios está disponible bajo la licencia MIT [LICENCIA](../../LICENSE), lo que significa que puedes usarlo, modificarlo y compartirlo libremente. Esto respalda nuestra misión de hacer que el conocimiento sobre MCP sea accesible para desarrolladores de todo el mundo.
## 🤝 Directrices para contribuir

Este proyecto acepta contribuciones y sugerencias. La mayoría de las contribuciones requieren que aceptes un
Acuerdo de licencia de colaborador (CLA) en el que declaras que tienes derecho a otorgarnos, y que efectivamente nos otorgas,
los derechos para usar tu contribución. Para obtener más información, visita <https://cla.opensource.microsoft.com>.

Cuando envíes una solicitud de incorporación de cambios, un bot de CLA determinará automáticamente si debes proporcionar
un CLA y añadirá la información correspondiente a la solicitud (por ejemplo, una comprobación de estado o un comentario). Solo tienes que seguir las instrucciones
que te proporcione el bot. Solo tendrás que hacerlo una vez para todos los repositorios que usen nuestro CLA.

Este proyecto ha adoptado el [Código de conducta de código abierto de Microsoft](https://opensource.microsoft.com/codeofconduct/).
Para obtener más información, consulta las [preguntas frecuentes sobre el Código de conducta](https://opensource.microsoft.com/codeofconduct/faq/) o
ponte en contacto con [opencode@microsoft.com](mailto:opencode@microsoft.com) si tienes otras preguntas o comentarios.

---

*¿Listo para comenzar tu recorrido por MCP? Empieza con [Módulo 00: Introducción a MCP](./00-Introduction/README.md) y da tus primeros pasos en el mundo del desarrollo con el Model Context Protocol!*



## 🎒 Otros cursos
Nuestro equipo ofrece otros cursos! Échales un vistazo:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j para principiantes](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js para principiantes](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain para principiantes](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agentes
[![AZD para principiantes](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![IA de Edge para principiantes](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP para principiantes](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Agentes de IA para principiantes](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Serie de IA generativa
[![IA generativa para principiantes](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![IA generativa (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![IA generativa (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![IA generativa (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Aprendizaje fundamental
[![Aprendizaje automático para principiantes](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Ciencia de datos para principiantes](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![IA para principiantes](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Ciberseguridad para principiantes](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Desarrollo web para principiantes](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT para principiantes](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Desarrollo XR para principiantes](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Serie Copilot
[![Copilot para programación en pareja con IA](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot para C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Aventura con Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->