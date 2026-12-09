# Registro de cambios: currículo MCP para principiantes

Este documento registra todos los cambios importantes realizados en el currículo de Model Context Protocol (MCP) para principiantes. Los cambios se documentan en orden cronológico inverso (los cambios más recientes primero).

## 5 de diciembre de 2026

### Resolver los hallazgos sobre la preparación para el público

- Se actualizó la sobrescritura inmutable de `cross-spawn` al commit de la versión original 7.1.1
  y se actualizaron los archivos de bloqueo de npm afectados por
  [GHSA-w3gc-668g-rf8f](https://github.com/advisories/GHSA-w3gc-668g-rf8f).
  Esto sustituye la mitigación anterior con 7.1.0 para el aviso recién publicado;
  el registro de migración fechado permanece sin cambios.
- Se eliminaron las propiedades baggage no aprobadas antes de reenviar las solicitudes al proveedor
  y se rechazó el uso de múltiples métodos de autenticación de cliente en ambos
  endpoints de tokens locales. Los casos de regresión de Python y TypeScript cubren las correcciones.
- Se actualizó la plantilla de Microsoft para informar problemas de seguridad y se ignoraron las variantes locales
  de entorno, los resultados de compilación anidados y las cachés de pytest, conservando
  las plantillas de entorno.
- Se eliminaron del control de código fuente tres archivos generados de MCP Apps. Las instrucciones
  del ejemplo ahora compilan su paquete de interfaz antes del inicio; la compilación limpia y
  la prueba de recursos basada en el SDK regeneran los archivos de salida necesarios.
- Se corrigieron los resúmenes de conformidad actuales, se actualizó la evidencia de CI de ejemplos del README
  a la ejecución más reciente de 37/37 en la rama principal y se reemplazaron dos destinos rotos de las insignias Watch
  y Star. Los resultados de auditorías anteriores con fecha permanecen sin cambios.

### Completar la puerta de conformidad del cliente/servidor

- Se añadió un controlador del SDK de Python limitado a loopback para los 32 escenarios de cliente
  exigidos por el proyecto original, sin una línea base de fallos, y se conservaron los registros de tráfico por escenario.
- Se añadió un cliente negativo que debe fallar en la comprobación exacta de metadatos ausentes.
  Las pruebas del ejecutor rechazan la falta de evidencia, los resultados positivos inesperados y los fallos no relacionados.
- Se corrigió el almacenamiento en búfer de las respuestas de suscripción en el gateway canónico de Python y se añadieron
  metadatos de identidad de réplica. Ahora pasan cuatro comprobaciones, lo que reduce su línea base de
  34 a 30; las deficiencias restantes son explícitas, no una afirmación de conformidad completa.
- La corrección posterior de Origin en loopback reduce esa línea base a 29 comprobaciones,
  cada una etiquetada `not implemented in lesson scope`. La fixture de referencia independiente
  supera 37/37 escenarios de servidor obligatorios sin línea base; su
  resultado no certifica el ejemplo de la lección de cesta.
- Se actualizaron la [documentación de la puerta de conformidad](./.github/conformance/README.md), la lección de
  pruebas, la matriz de capacidades y el informe de implementación. Esto sustituye la
  afirmación anterior sobre una puerta exclusiva para servidores; los resultados históricos permanecen en el historial de Git.

### Conservar la evidencia fechada de interoperabilidad remota

- Se añadieron [observaciones de tráfico de Microsoft Learn](./03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md):
  una sonda de descubrimiento de julio rechazada y una conexión heredada explícita e independiente
  que negoció 2025-06-18 y enumeró herramientas. Sin llamadas a herramientas ni credenciales.
- Se añadieron un observador de activación voluntaria y cinco pruebas sin conexión que rechazan la degradación silenciosa,
  distinguen los fallos de autorización e impiden que un catálogo heredado se
  describa como evidencia de julio. La CI de ejemplos también las vuelve a ejecutar cuando cambia una captura.
- Se actualizaron la matriz de capacidades y el informe de implementación, conservando las
  salvedades sobre endpoints alojados de Foundry y la observación del 3 de diciembre.

## 4 de diciembre de 2026

### Cerrar las brechas de producción del informe de decisiones

- Se añadieron laboratorios prácticos, cada uno con fixtures locales y pruebas negativas:
  - [Tareas duraderas](./05-AdvancedTopics/mcp-tasks/README.md): de activación voluntaria,
    identificadores persistentes, entrada de `tasks/update` , intención de cancelación y
    denegación de acceso a un llamador distinto.
  - [Política de gateway](./05-AdvancedTopics/mcp-gateway-policy/README.md):
    enrutamiento y encabezados `Mcp-Param-*` comparados con el cuerpo, elevación de alcance
    y contexto de trazas W3C.
  - [Curso optativo de autenticación empresarial](./05-AdvancedTopics/mcp-enterprise-auth/README.md):
    delegación de usuarios, credenciales de cliente e intercambio EMA ID-JAG, con
    tres audiencias distintas.
  - [Descubrir no es confiar](./06-CommunityContributions/discover-vs-trust/README.md):
    validación local de `server.json` , extensiones Beta etiquetadas por etapa y un
    curso optativo de Skills que compara una habilidad confiable con una modificada.
  - [Migrar un par de noviembre](./03-GettingStarted/20-migrate-legacy-peer/README.md):
    trazas antiguas y nuevas, un fallo ante la degradación silenciosa y una tarjeta de migración
    por lenguaje. Las soluciones de Python, TypeScript, C#, Rust y Java utilizan los
    mismos pares congelados con sus propios SDK, y cada una demuestra que un error de permisos
    nunca selecciona la revisión anterior.
  - [Dos réplicas reales](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md)
    y [diseño de herramientas](./08-BestPractices/tool-design/README.md).
- Se ampliaron las lecciones existentes:
  - La 3.18 incorpora un flujo de consentimiento en modo URL.
  - La 3.19 incorpora deduplicación a nivel de aplicación y un registrador de tráfico.
  - La 5.4 ahora comienza con argumentos explícitos, URI de recursos y autorización.
  - La 5.6 cambia su título a «Llamar a un modelo directamente».
  - Las frases sobre el ciclo de vida de las lecciones 3.2 y 3.13 ya no afirman que exista una primera
    solicitud universal.
- Se trasladó la lección sobre el núcleo sin estado a Java y Rust, y la lección sobre
  múltiples intercambios a Java. Los cinco lenguajes ahora reproducen una transcripción de tráfico compartida en
  la CI de ejemplos.
- Se descubrió que el `serveStdio` del SDK de TypeScript 2.4.0 deja de comprobar la versión
  del protocolo después de la primera solicitud moderna. El ejemplo de núcleo sin estado de TypeScript
  añade una comprobación etiquetada para cada solicitud que devuelve `-32022`, y la
  [tarjeta de migración de TypeScript](./03-GettingStarted/20-migrate-legacy-peer/cards/typescript.md)
  explica por qué.
- Se actualizaron los ejemplos y pruebas de C# de `ModelContextProtocol` 2.4.0 a 2.4.1.
- Se añadió un flujo de trabajo de conformidad del proyecto original fijado a
  `@modelcontextprotocol/conformance@0.2.0-alpha.12`. Ejecuta el servidor de la lección 3.17
  frente a una línea base registrada de fallos conocidos, exige que un servidor de fixture
  supere todos los escenarios obligatorios y exige que un servidor deliberadamente defectuoso
  falle en las comprobaciones de versión.
- Se actualizó `AGENTS.md`: el alcance 00–12, la matriz de SDK fechada y la
  distinción entre Inspector, restauración de paquetes y resultados de conformidad.
- Se añadieron versiones en TypeScript del
  [laboratorio de caché](./04-PracticalImplementation/caching/typescript/README.md),
  del [laboratorio de política de gateway](./05-AdvancedTopics/mcp-gateway-policy/README.md),
  y del contrato principal del
  [curso optativo de autenticación empresarial](./05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/README.md).
  Cada uno se ejecuta en la CI de ejemplos.
- Se añadieron trazas capturadas a [streaming en tiempo real](./05-AdvancedTopics/mcp-realtimestreaming/README.md)
  y [sidecars de fiabilidad](./08-BestPractices/reliability-sidecars/README.md):
  «pregúntame más tarde», «avísame cuando cambie el catálogo» y «dime cómo va esta
  solicitud», lado a lado, cada una con una traza de fallo.
- Se añadió una [matriz de capacidades](./03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md)
  que indica la evidencia o una razón UNVERIFIED para cada celda de lenguaje.

### Añadir laboratorios de suscripciones y caché

- Se añadió la [lección 3.19](./03-GettingStarted/19-subscriptions/README.md) en
  Python: un flujo de `subscriptions/listen` con filtro de recursos, el
  filtro confirmado y el ID de suscripción, la eliminación de entradas de caché ante `ResourceUpdated`,
  un cierre ordenado del servidor y la reanudación de la escucha con una nueva consulta porque los
  eventos perdidos no se reproducen. Ocho pruebas del SDK se ejecutan en CI, incluidas pruebas de EOF
  abrupto del transporte, una nueva conexión, reconciliación de caché obsoleta y actualizaciones tras la recuperación.
- Se añadió el [laboratorio de caché](./04-PracticalImplementation/caching/README.md) al
  módulo 4: indicaciones `ttlMs` y `cacheScope` , modos de caché `use`/`refresh`/`bypass` ,
  eliminación de cursores obsoletos y almacenes compartidos particionados. Las particiones de caché privadas
  incluyen la credencial validada y el contexto de autorización efectivo,
  no solo un ID de usuario. Las pruebas de regresión cubren la reducción de alcances, la rotación de tokens,
  los cambios de política y los cambios de inquilino para un mismo sujeto.
- Se corrigieron el registro de mensajes de Inspector (un ejemplo que empieza por el descubrimiento, no un
  intercambio inicial obligatorio), las notas sobre `ping` y descubrimiento de la lección del cliente, los
  requisitos de `_meta` y los elementos de refuerzo de OAuth de la lección de seguridad, y la
  redacción sobre recuperación de suscripciones y las etapas de extensión de la guía 2026-07-28.
  Las prácticas recomendadas ahora incluyen el tipo de resultado `task` de la extensión Tasks.

### Reenviar solicitudes fragmentadas a través del nuevo gateway

- Se corrigió el gateway de TypeScript de la lección 3.17, que devolvía HTTP 500 para solicitudes
  fragmentadas válidas, eliminando el encabezado transfer-encoding entrante antes de reenviar
  su cuerpo almacenado en búfer. Las pruebas entre réplicas ahora envían solicitudes fragmentadas directamente
  a través del gateway de cada lenguaje, sin el registrador de pruebas.

### Corregir la dependencia de creación de procesos de los nuevos ejemplos

- Se fijó la dependencia transitiva `cross-spawn` de ambos ejemplos nuevos de TypeScript al
  commit verificado de la versión original 7.1.0, en consonancia con los ejemplos existentes.
  Esto corrige la [inyección de comandos mediante archivos por lotes de Windows](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
  y la [inyección de argumentos de Windows](https://github.com/advisories/GHSA-m6qr-m48x-3xhh)
  sin cambiar las versiones fijadas del SDK de MCP.

### Añadir ejemplos de elicitación con múltiples intercambios

- Se añadió la [lección 3.18](./03-GettingStarted/18-multi-round-trip/README.md) en
  Python, TypeScript y C#: selección de estilo no sensible con decisiones explícitas del
  usuario, estado protegido, nuevos ID de reintento y devolución exacta del estado.
- Se añadieron comprobaciones de capacidad, aceptación/rechazo/cancelación, entrada malformada, manipulación, caducidad,
  vinculación de llamador/argumento y reproducción frente a servidores y
  clientes reales del SDK. La vista previa es de solo lectura; la protección del estado no impone un solo uso.
- Se enlazaron las nuevas lecciones de elicitación y contexto explícito desde la
  [nota sobre el reemplazo de Sampling](./03-GettingStarted/14-sampling/README.md).
  Los ejemplos de proveedor directo siguen siendo el reemplazo recomendado para la generación.

### Añadir ejemplos modernos sin estado

- Se añadió la [lección 3.17](./03-GettingStarted/17-stateless-core/README.md) en Python,
  TypeScript y C#: descubrimiento real, metadatos de solicitud independientes,
  identificadores de cesta vinculados explícitamente al llamador, documentos en una lista de permitidos y dos receptores del SDK
  detrás de un gateway de reparto por turnos.
- Se añadieron pruebas de tráfico y de clientes del SDK para la continuación entre réplicas, la propiedad,
  la coherencia de encabezados, los errores de versión y las indicaciones de caché privada. El ejemplo utiliza
  identidades didácticas de loopback y almacenamiento compartido dentro del proceso, no autenticación
  de producción ni persistencia distribuida.

### Corregir dependencias vulnerables de dotenv

- Se actualizaron las soluciones de cliente de modelo y de autenticación con alcance de Python de
  `python-dotenv==1.2.1` a `1.2.2`, la primera versión corregida para
  [CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
  El aviso se refiere al seguimiento de enlaces simbólicos durante la reescritura de `.env` ; estos
  ejemplos cargan archivos de entorno en lugar de llamar a las API de escritura afectadas.
- Las otras dos alertas de dotenv hacían referencia a manifiestos de la lección 3.14 eliminados en la
  capa de eliminación. GitHub ahora informa que las alertas 1602/1603 están corregidas después de que las eliminaciones
  llegaran a la rama predeterminada; no se descartaron manualmente.

### Eliminar ejemplos independientes de MCP no válidos

- Se eliminó el listado huérfano del cliente Rust: su ciclo de vida heredado y su ruta
  hermana inexistente se sustituyen por el ejecutable
  [cliente moderno de Rust](./03-GettingStarted/02-client/solution/rust/README.md).
- Se eliminaron el código independiente de Sampling, la tarea de producto y la comparación
  duplicada de proveedor directo de la lección 3.14. Sampling sigue obsoleto incluso
  dentro de MRTR; [qué lo reemplazó](./03-GettingStarted/14-sampling/README.md)
  enlaza a clientes de proveedor directo, generación directa y elicitación actual.
- Se actualizaron la navegación y la composición de la suite de ejemplos. La integridad de la continuación,
  la caducidad, la vinculación de solicitud/llamador y las comprobaciones de reproducción permanecen en una
  fixture de prueba exclusiva de elicitación; no se necesita ninguna carga útil obsoleta de Sampling.
- Se conservaron la [lección sobre los cambios](./01-CoreConcepts/mcp-2026-07-28.md),
  las lecciones de contexto explícito y generación directa del Módulo 05 y las entradas
  históricas siguientes. No cambiaron versiones de SDK ni se añadió ningún ejemplo nuevo al currículo.
- No se editaron los archivos de traducción. Las eliminaciones exactas, los enlaces de reemplazo,
  los límites de validación y las fuentes de regeneración se registran en el
  [registro de migración](./working/mcp-2026-07-28-migration.md#removal-ledger).

### Auditoría de migración de ejemplos de MCP 2026-07-28

Una auditoría de todos los ejemplos frente a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)
determinó que el repositorio ya usaba los SDK objetivo, por lo que la migración es pequeña. El
inventario completo y los resultados están en
[working/mcp-2026-07-28-migration.md](./working/mcp-2026-07-28-migration.md).

- **Servidor de laboratorios de bases de datos (`11-MCPServerHandsOnLabs/solution`)** ya no llama a
  la función auxiliar obsoleta de registro de protocolo del SDK. La herramienta de informes registra un recuento
  depurado de filas en stderr mediante el módulo `logging` de Python, porque la capacidad Logging
  quedó obsoleta en 2026-07-28. Las pruebas de tráfico y el texto en inglés del laboratorio
  se actualizaron en consecuencia, y la suite ahora pasa tratando las advertencias de
  obsolescencia como errores.
- **Servidor stdio de TypeScript (`03-GettingStarted/05-stdio-server/solution/typescript`)**
  la descripción del paquete ahora indica la especificación 2026-07-28 en lugar de 2025-11-25.
  El código ya usaba el punto de entrada moderno `serveStdio` de la API.
- No cambiaron las versiones de los SDK; las versiones fijadas ya coinciden con los objetivos actuales.

## 3 de diciembre de 2026

Las entradas de esta fecha se enumeran de la más reciente a la más antigua.

### Cobertura de Microsoft Foundry Toolbox (fases 1–3)

Integrado el 3 de diciembre de 2026 en tres PR encadenadas:
[#1335](https://github.com/microsoft/mcp-for-beginners/pull/1335) (fase 1),
[#1336](https://github.com/microsoft/mcp-for-beginners/pull/1336) (fase 2) y
[#1337](https://github.com/microsoft/mcp-for-beginners/pull/1337) (fase 3),
cada una basada en la anterior.

- **Se explicó la diferencia entre Foundry Toolkit, Toolbox y el puente MCP** en la lección 3.7 y
  la lección 5.13. Se añadieron entradas de glosario con enlaces cruzados para Foundry Toolkit, Foundry
  Toolbox y el puente MCP, con lo que el
  [glosario](./00-Introduction/glossary.md) alcanzó 45 términos (#1335).
- **Se añadió la lección opcional 3.16,
  [¿Qué es Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md)**,
  marcada como *Opcional: requiere la nube*. Enumera las herramientas de un toolbox con MCP
  Inspector y un cliente Python, explica que `require_approval=always`
  no bloquea una llamada en el punto de conexión e incluye pasos de limpieza. Las
  pruebas sin conexión están en `03-GettingStarted/tests/python/test_toolbox.py`; no se realizaron ejecuciones
  en vivo contra un toolbox real (#1336).
- **Se añadió la lección opcional 5.18,
  [Agente alojado con Foundry Toolbox](./05-AdvancedTopics/mcp-foundry-toolbox/README.md)**,
  marcada como *Opcional: requiere la nube*, y con ejemplos solo para Python y .NET. Un
  llamador consulta al usuario antes de usar cualquier herramienta que requiera aprobación y la deniega si nadie
  puede responder. La lección también aborda la fijación de versiones, la búsqueda de herramientas y
  el inicio de sesión en nombre del usuario, identifica las funciones en versión preliminar e incluye
  pasos de limpieza. Las pruebas de aprobación sin conexión se ejecutan en CI (pytest para Python y un
  ejecutor de pruebas básicas de .NET); no se realizaron ejecuciones en vivo contra un toolbox real
  (#1337).
- **Se clasificaron ambas lecciones como *Opcional: requiere la nube*** en el README raíz,
  la guía de estudio y las listas de lecciones de los módulos 03 y 05. Cada entrada
  indica que la lección necesita Azure (recursos de pago). El registro de validación de ejemplos
  (`.github/samples.json`) ahora incluye el ejemplo Python de la lección 3.16 y los
  proyectos .NET de la lección 5.18, y Dependabot comprueba los paquetes NuGet en
  `05-AdvancedTopics`.
- **Validación de la rama principal:** En `main` el commit `8c13e61`, la
  [ejecución de validación de ejemplos](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199705659)
  superó los 31 trabajos (un trabajo de selección y 30 trabajos de proyectos de ejemplo). Estos
  incluyen las pruebas de Python del módulo 03, que cubren la lección 3.16, y los trabajos de
  Python y .NET de la lección 5.18. La
  [ejecución de CodeQL](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199704093)
  superó los seis análisis de lenguajes. Las ejecuciones de validación de ejemplos de los dos
  commits de integración anteriores se cancelaron porque el flujo de trabajo cancela una ejecución en curso
  cuando llega un push más reciente. Las pruebas de ejemplos se ejecutan sin conexión; ninguna usó un
  toolbox en vivo, recursos de Azure ni un modelo desplegado.
- La compatibilidad de Toolbox con MCP `2026-07-28` no se ha probado en este
  curso. La incidencia de seguimiento,
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334), se
  cerró con una nota indicando que se está dando seguimiento a la validación con el equipo de Toolbox.
  Aquí no se registra ningún resultado de pruebas de compatibilidad.
- Los cambios en las fuentes en inglés requieren una retraducción automática, incluidos los nuevos
  README de lecciones y ejemplos. Las traducciones generadas y las imágenes traducidas
  no se editaron.

### Itinerario de aprendizaje para principiantes y estado actual

Integrado en las PR [#1318](https://github.com/microsoft/mcp-for-beginners/pull/1318)
a [#1332](https://github.com/microsoft/mcp-for-beginners/pull/1332), una
PR por área. Fueron principalmente cambios de documentación, pero cuatro de las PR también
modificaron código, cuadernos o pruebas (enumerados a continuación).

- **Se reorientó el README raíz** hacia un inicio rápido, objetivos de aprendizaje, un
  itinerario de cinco etapas, estimaciones de nivel y tiempo, y conocimientos básicos esenciales.
  El material sobre el estado para los mantenedores se trasladó del texto para estudiantes a este
  registro de cambios y al [informe de medidas correctivas](./REMEDIATION_REPORT.md).
- **Se añadió un glosario** de 42 términos fundamentales en
  [`00-Introduction/glossary.md`](./00-Introduction/glossary.md) y se actualizó
  la [guía de estudio](./study_guide.md) con itinerarios de aprendizaje, incluida una
  ruta rápida (00, 01, 03.01, 03.02, 03.13 y luego 02) con estimaciones de tiempo.
- **Se revisaron los 13 módulos (00-12)** para principiantes, con objetivos,
  requisitos previos y próximos pasos más claros. La PR de cada módulo enumera las
  fuentes en inglés modificadas.
- **Se modificaron código y pruebas junto con las lecciones:**
  - Las llamadas a herramientas sugeridas por el modelo ahora requieren aprobación en las soluciones de cliente LLM
    para los cinco lenguajes, y la lección de MCP Apps etiqueta sus controles
    (#1332).
  - La solución simple-auth de TypeScript gestiona los archivos de tokens en un
    módulo específico y tiene pruebas de tokens (#1332).
  - Se añadió una prueba de calculadora en Python
    (`03-GettingStarted/samples/python/test_calculator.py`, #1325) y una
    prueba de documento del laboratorio de bases de datos
    (`11-MCPServerHandsOnLabs/solution/tests/test_documents.py`, #1329).
  - Se revisaron dos cuadernos del módulo 05 (#1323) y se actualizaron el registro de validación
    de ejemplos (`.github/samples.json`) y sus pruebas (#1332).
- **Validación de la rama principal:** En `main` el commit `5fea3b7`, la
  [ejecución de validación de ejemplos](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840)
  superó los 29 trabajos (un trabajo de selección y 28 trabajos de proyectos de ejemplo), y la
  [ejecución de CodeQL](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357)
  superó los seis análisis de lenguajes. Estas cifras solo cubren esos flujos de trabajo.
  No demuestran que se ejecute cada fragmento de las lecciones y no cubren proveedores
  en vivo, herramientas gráficas ni tecnología de asistencia, la privacidad de los archivos de tokens
  en Windows ni el cierre de ninguna alerta de seguridad.
- Los cambios en las fuentes en inglés requieren una retraducción automática. No se han integrado cambios
  de traducción desde el 2 de diciembre, por lo que las copias traducidas podrían ir por detrás de estas
  actualizaciones. Las traducciones generadas y las imágenes traducidas no se editaron.

### Migración a MCP 2026-07-28, cobertura de CI y actualizaciones de dependencias

Integrado el 3 de diciembre de 2026 en las PR
[#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) a
[#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302).

- **Se migraron las lecciones y los ejemplos propios de los módulos 00-12** a MCP
  `2026-07-28`: solicitudes sin estado, `server/discover`, metadatos de solicitudes,
  `resultType`y las directrices revisadas de autorización y seguridad. PR
  de módulos: [#1293](https://github.com/microsoft/mcp-for-beginners/pull/1293) (00),
  [#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302) (01),
  [#1284](https://github.com/microsoft/mcp-for-beginners/pull/1284) (02),
  [#1289](https://github.com/microsoft/mcp-for-beginners/pull/1289) (03),
  [#1301](https://github.com/microsoft/mcp-for-beginners/pull/1301) (04),
  [#1285](https://github.com/microsoft/mcp-for-beginners/pull/1285) (05),
  [#1296](https://github.com/microsoft/mcp-for-beginners/pull/1296) (06),
  [#1298](https://github.com/microsoft/mcp-for-beginners/pull/1298) (07),
  [#1297](https://github.com/microsoft/mcp-for-beginners/pull/1297) (08),
  [#1286](https://github.com/microsoft/mcp-for-beginners/pull/1286) (09),
  [#1290](https://github.com/microsoft/mcp-for-beginners/pull/1290) (10),
  [#1283](https://github.com/microsoft/mcp-for-beginners/pull/1283) (11)y
  [#1288](https://github.com/microsoft/mcp-for-beginners/pull/1288) (12).
- **Se reemplazaron ejemplos obsoletos o no compatibles** (API inventadas, canales
  secundarios heredados y afirmaciones no respaldadas sobre estadísticas y cumplimiento) por
  ejemplos actuales ejecutables.
- **Se integraron las actualizaciones de dependencias por módulo** para los módulos 02, 03, 04 y
  10 ([#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278),
  [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279),
  [#1282](https://github.com/microsoft/mcp-for-beginners/pull/1282)y
  [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277)). La migración
  completa del módulo 04 en #1301 sustituye la actualización mínima #1282.
- **Se añadieron validación de ejemplos y cobertura de actualizaciones** en la
  [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281): un
  registro de ejemplos, validación nativa filtrada por rutas, detección de manifiestos y
  cobertura de Dependabot. También se añadió el [informe de medidas correctivas](./REMEDIATION_REPORT.md).
  Los comandos ausentes, las salidas con código distinto de cero y la detección sin pruebas provocan un fallo en lugar
  de omitirse.
- **Se integraron las actualizaciones de documentos históricos** en la
  [PR #1280](https://github.com/microsoft/mcp-for-beginners/pull/1280).
- **Se integraron actualizaciones rutinarias de dependencias:** `@modelcontextprotocol/node` 2.1.0 en
  el ejemplo de autenticación CIMD/DCR (#1304), Spring Boot starter parent 4.2.0, (#1313),
  y pydantic, httpx y python-dotenv (#1314 a #1317).
- Los parches integrados no demuestran que las alertas de seguridad de GitHub estén cerradas.
  Los mantenedores deben confirmar los estados de las alertas, el análisis de secretos y la configuración efectiva
  de CodeQL con acceso autorizado a la pestaña Security. Los detalles quedan fuera de este
  archivo público.

### Referencia histórica y navegación de medidas correctivas

- Se marcó el [informe de auditoría](./AUDIT_REPORT.md) como referencia histórica del 2 de diciembre
  sin reescribir sus recuentos originales ni los resultados de los ejemplos.
- Se enlazó el [informe de medidas correctivas](./REMEDIATION_REPORT.md) para consultar los
  cambios posteriores, la cobertura de verificación actual y los obstáculos pendientes. Este
  documento complementario se integró en la
  [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281).
- Se aclararon las responsabilidades del host, cliente, servidor y modelo en el
  README raíz y la guía de estudio. Las versiones de los SDK por sí solas no demuestran conformidad.
- Se registró la instantánea paginada de alertas de Dependabot de principios del 3 de diciembre (185
  registros devueltos, uno de ellos ya corregido) como histórica, no como el estado actual
  de las alertas. Los parches abiertos no equivalen a cierres efectivos; el análisis de secretos y la
  configuración de seguridad inaccesibles siguen sin verificarse.

## 2 de diciembre de 2026

### Auditoría de validación y aclaraciones del protocolo

- Se añadió un [informe de auditoría](./AUDIT_REPORT.md) fechado con una referencia
  de fuentes oficiales, un inventario de ejemplos, resultados observados de comandos, lagunas de cobertura y
  trabajo posterior priorizado. Es una auditoría parcial, no una certificación de seguridad
  ni una afirmación de que todos los ejemplos funcionan.
- Se corrigieron el ejemplo MRTR de `2026-07-28` , los campos obligatorios de resultado y caché,
  las eliminaciones de transportes, los requisitos de descubrimiento y las comprobaciones del emisor
  de la respuesta de autorización. Se aclararon la protección de integridad y la vinculación al llamador del estado devuelto.
- Se distinguieron los ejemplos de SDK heredados conservados deliberadamente de la disponibilidad
  actual de SDK y se corrigieron las etiquetas Tasks y SSE de la guía de estudio.
- Se prepararon correcciones independientes de dependencias por módulo y de la calculadora; su
  estado de verificación e integración se registra en el informe de auditoría y, para la
  migración posterior, en el [informe de medidas correctivas](./REMEDIATION_REPORT.md).
- También se integró el 2 de diciembre: el cliente Python ahora sigue la paginación del catálogo
  de herramientas ([#1270](https://github.com/microsoft/mcp-for-beginners/pull/1270)),
  se corrigieron enlaces rotos a recursos de seguridad avanzada
  ([#1271](https://github.com/microsoft/mcp-for-beginners/pull/1271)), los ejemplos
  de Python se alinearon con las versiones compatibles del SDK de MCP
  ([#1272](https://github.com/microsoft/mcp-for-beginners/pull/1272))y
  se integraron actualizaciones rutinarias de dependencias (#1257 a #1269 y #1273 a
  #1276).
- Los cambios en las fuentes en inglés requieren una retraducción automática. Las traducciones generadas
  y las imágenes traducidas no se editaron.

## 9 de septiembre de 2026

### Alineación con la especificación final de MCP 2026-07-28

Se actualizó el currículo en inglés a partir de las directrices de la versión candidata y de `2025-11-25`
referencia para ajustarlo a la especificación final de MCP `2026-07-28` .

- **Actualizado**: Referencias a la versión actual, enlaces a la especificación, directrices para solicitudes
  sin estado, `server/discover`, encabezados de Streamable HTTP y ciclo de vida de la extensión Tasks
  en 38 archivos de documentación en inglés.
- **Corregido**: Elicitation ahora usa `elicitation/create`, Sampling usa
  `sampling/createMessage`y `InputRequiredResult.resultType` usa
  `"input_required"`.
- **Reemplazado**: La lección inexacta sobre el estado de conversación de Root Context por una
  lección sobre Roots fiel al protocolo que abarca indicaciones informativas del sistema de archivos, el
  flujo actual de varios viajes de ida y vuelta, los límites de seguridad y las opciones de migración.
- **Aclarado**: Roots, Sampling, Logging y Dynamic Client Registration están
  obsoletos en `2026-07-28`; se documentan sus reemplazos recomendados y la primera
  fecha de eliminación posible.
- **Etiquetado**: Los ejemplos que aún dependen de MCP `2025-11-25`, HTTP+SSE,
  intercambios de inicialización o sesiones de protocolo se conservan como ejemplos heredados
  de compatibilidad, en lugar de presentarse como implementaciones actuales.
- **Guía de seguridad**: Se actualizaron las guías de seguridad independientes para usar
  autorización por solicitud y controladores explícitos del estado de la aplicación en lugar de
  los ID de sesión del protocolo eliminados. Los documentos de metadatos de ID de cliente son ahora la
  vía de registro preferida; DCR se documenta únicamente como opción de compatibilidad.
- **Material complementario**: Se actualizaron la guía de estudio, la lista de verificación para colaboradores,
  el estudio de caso de Publora y el estudio de caso de APIM. Ahora, el tutorial de APIM recomienda
  su endpoint actual de Streamable HTTP `/mcp` en lugar de `/sse`, que está obsoleto.
- **Enlaces canónicos**: Se reemplazaron las URL retiradas y preliminares de las especificaciones en el código fuente Markdown
  en inglés por enlaces `2026-07-28` versionados, conservando los enlaces explícitos
  a versiones heredadas cuando un ejemplo permanece fijado a herramientas anteriores.
- **Nombres de archivo estables**: Se cambió el nombre de la guía final de especificaciones y de dos
  guías de seguridad para eliminar los sufijos de candidato a versión y de año; luego se actualizaron todos los
  hipervínculos en inglés para que apunten a sus rutas estables.
- **Nuevo ejemplo de autorización**: Se añadió un servidor de recursos
  [MCP `2026-07-28` de TypeScript](./02-Security/samples/cimd-dcr-auth/README.md)
  probado que compara los documentos de metadatos de ID de cliente preferidos con la alternativa de Dynamic
  Client Registration, obsoleta. El ejemplo incluye detección RFC 9728, validación de JWKS,
  ámbitos por herramienta, doce pruebas y un tutorial de configuración de Auth0.
- **Alcance de la traducción**: Solo se editaron los archivos fuente en inglés; las traducciones generadas
  y las imágenes traducidas no se modificaron, ya que se traducen automáticamente.

## 29 de julio de 2026

### Nuevo material complementario del módulo 08: componentes auxiliares de fiabilidad y reintentos seguros

Se añadió una lección complementaria independiente del proveedor para herramientas MCP que producen
efectos en el mundo real, alineada con la especificación final `2026-07-28`.

- **Nuevo**: La [lección complementaria sobre componentes auxiliares de fiabilidad][reliability-sidecar]
  utiliza una historia sobre un ticket de soporte, dos diagramas de Mermaid y un flujo de
  decisiones sobre reintentos para explicar claves de operación estables, admisión atómica de duplicados,
  conciliación, evidencia y el límite de la extensión Tasks.
- **Nuevo**: Un ejercicio de inyección de fallos con Python y SQLite de la biblioteca estándar
  utiliza almacenes separados para operaciones y tickets a fin de demostrar la pérdida de una respuesta
  después de que se confirma un efecto externo. Seis pruebas deterministas cubren la duplicación
  ingenua, la recuperación controlada tras un reinicio, los conflictos de carga útil, los resultados en caché,
  las reclamaciones activas y la admisión concurrente de duplicados.
- **Actualizado**: El módulo 08 ahora enlaza a la lección complementaria, identifica el
  modelo de solicitudes sin estado de `2026-07-28` final, distingue la observabilidad de OpenTelemetry
  de la función de registro de MCP obsoleta y limita su
  ejemplo genérico de reintento a operaciones de solo lectura.
- **Opcional**: La lección relaciona sus conceptos portátiles con una implementación comunitaria
  etiquetada, sin incluir el servicio alojado ni una llamada de red como parte
  del ejercicio.

[reliability-sidecar]: ./08-BestPractices/reliability-sidecars/README.md

## 2 de julio de 2026

### Nueva lección: Candidato a versión de la especificación MCP 2026-07-28

Se añadió cobertura del próximo candidato a versión de la especificación MCP `2026-07-28` (anunciado el 21 de mayo de 2026; la versión final está prevista para el 28 de julio de 2026), resumido a partir de la [publicación del blog oficial del anuncio](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/). La referencia del plan de estudios sigue siendo la **especificación MCP 2025-11-25** hasta que se publique la nueva versión; por ello, esto se presenta como orientación sobre el futuro y no como una reescritura de las lecciones existentes.

- **Nuevo**: [01-CoreConcepts/mcp-2026-07-28.md](./01-CoreConcepts/mcp-2026-07-28.md) — una lección completa que abarca el núcleo del protocolo sin estado (eliminación del intercambio `initialize` y de `Mcp-Session-Id`), los nuevos encabezados de enrutamiento `Mcp-Method`/`Mcp-Name`, los metadatos de almacenamiento en caché `ttlMs`/`cacheScope`, W3C Trace Context en `_meta`, el marco formal de Extensions (MCP Apps y la nueva extensión Tasks), seis SEP para reforzar la autorización, la obsolescencia de Roots/Sampling/Logging y la transición al uso completo de JSON Schema 2020-12 para los esquemas de herramientas.
- **Actualizado** con avisos de orientación futura que enlazan a la nueva lección:
  - [01-CoreConcepts/README.md](./01-CoreConcepts/README.md): nota sobre la versión del protocolo, secciones Sampling/Roots/Logging/Tasks y «Qué sigue»
  - [02-Security/README.md](./02-Security/README.md): aviso sobre el refuerzo de la autorización
  - [03-GettingStarted/06-http-streaming/README.md](./03-GettingStarted/06-http-streaming/README.md): aviso sobre el transporte sin estado
  - [03-GettingStarted/14-sampling/README.md](./03-GettingStarted/14-sampling/README.md): aviso sobre la obsolescencia de Sampling
  - [05-AdvancedTopics/mcp-protocol-features/README.md](./05-AdvancedTopics/mcp-protocol-features/README.md): aviso sobre la obsolescencia de Logging y la extensión Tasks
  - [05-AdvancedTopics/mcp-transport/README.md](./05-AdvancedTopics/mcp-transport/README.md): aviso sobre el enrutamiento sin estado y de sesiones
  - [README.md](./README.md): nota «De cara al futuro» en la sección de especificaciones y una nueva entrada `1.1` en la tabla de módulos del plan de estudios
  - [study_guide.md](./study_guide.md): viñeta de orientación futura en la descripción general de conceptos básicos y una nota adicional fechada
  - [03-GettingStarted/11-simple-auth/README.md](./03-GettingStarted/11-simple-auth/README.md): aviso sobre el mapa de transporte `mcp-session-id` antes del modelo de solicitudes sin estado
  - [05-AdvancedTopics/README.md](./05-AdvancedTopics/README.md): aviso en la descripción general del módulo sobre la obsolescencia de Root Contexts/Sampling y la extensión Tasks
  - [05-AdvancedTopics/mcp-security/README.md](./05-AdvancedTopics/mcp-security/README.md): aviso sobre el refuerzo de la autorización

## 24 de junio de 2026

### Nueva lección: Uso de MCP en la aplicación Copilot

- [Sección de herramientas](./12-tooling/README.md) Se añadió la sección de herramientas.
- [MCP en la aplicación Copilot](./12-tooling/01-copilot-app/README.md)

## 16 de junio de 2026

### Alineación con la especificación MCP y validación de ejemplos

Se validó el plan de estudios con respecto a la **especificación MCP 2025-11-25** actual y los SDK oficiales más recientes; luego se corrigieron las referencias obsoletas restantes a la especificación y se confirmó que los ejemplos principales aún se compilan y ejecutan.

#### Correcciones de la versión de la especificación (2025-06-18 / 2025-03-26 → 2025-11-25)

Se actualizó el contenido en inglés que aún afirmaba que una revisión anterior de la especificación era el estándar *actual/más reciente* y se redirigieron los enlaces a las rutas canónicas de especificaciones `modelcontextprotocol.io`:
- **05-AdvancedTopics/mcp-security/README.md**: Se actualizaron el aviso «Estándar actual», la introducción, el encabezado de principios básicos de seguridad, el encabezado de requisitos obligatorios, la sección de Microsoft Entra ID, los enlaces de Referencias y recursos y el aviso final de seguridad (8 referencias) para que indiquen 2025-11-25
- **05-AdvancedTopics/mcp-transport/README.md**: Se actualizaron el enlace a la especificación en Recursos adicionales y el aviso «Estándar actual» para que indiquen 2025-11-25
- **05-AdvancedTopics/mcp-realtimesearch/README.md**: Se reemplazó el enlace obsoleto `2025-03-26` a seguridad y confianza por la página actual de prácticas recomendadas de seguridad de 2025-11-25
- **03-GettingStarted/14-sampling/README.md**: Se actualizó el enlace a la documentación oficial de sampling para que apunte a 2025-11-25
- **03-GettingStarted/05-stdio-server/README.md**: Se actualizaron la referencia en presente a la «especificación MCP actual» y el enlace a la especificación en Recursos adicionales para que apunten a 2025-11-25 (se conservaron por precisión las notas históricas sobre la obsolescencia de SSE)

#### Validación de ejemplos con los SDK actuales

- **TypeScript (03-GettingStarted/01-first-server/solution/typescript)**: `npm install` resolvió `@modelcontextprotocol/sdk@1.29.0`; `tsc --noEmit` se ejecutó correctamente, sin errores de tipos — las API existentes de `McpServer`/`StdioServerTransport` siguen siendo válidas
- **Python (03-GettingStarted/01-first-server/solution/python)**: Se validó en un `.venv` aislado con `mcp[cli]` (1.27.2); `py_compile` se ejecutó correctamente y `FastMCP.list_tools()` devolvió correctamente las herramientas `add` y `subtract`
- Se confirmó que todos los rangos de versiones de `@modelcontextprotocol/sdk` de los ejemplos (`>=1.26.0` / `^1.26.0` / `^1.27.0`) se resuelven sin problemas con el `1.29.0` actual y sin cambios incompatibles en las API

#### Alineación de versiones fijadas de dependencias (cierre de brechas de versiones)

Se actualizaron las versiones fijadas obsoletas de los SDK para que todos los ejemplos sigan la versión actual de MCP, de acuerdo con la convención de todo el repositorio:
- **03-GettingStarted/05-stdio-server/solution/typescript/package.json**: Se actualizó `@modelcontextprotocol/sdk` de `^1.8.0` → `>=1.26.0` y se actualizó la descripción obsoleta del paquete `"updated for MCP 2025-06-18"` a `"aligned with MCP Specification 2025-11-25"`
- **10-StreamliningAIWorkflows.../lab3/code/weather_mcp/pyproject.toml** y **lab4/code/github_mcp_server/pyproject.toml**: Se actualizó la versión fijada exacta de `mcp==1.23.0` → `mcp>=1.26.0`; se regeneraron ambos archivos `uv.lock` (`uv lock`) para que los archivos de bloqueo se resuelvan con el `mcp 1.27.2` actual y se mantengan sincronizados con los manifiestos

#### Análisis de brechas del plan de estudios: cobertura de las funciones de la especificación más reciente

Se verificó que el plan de estudios ya abarca todas las primitivas introducidas o ampliadas en MCP 2025-11-25, por lo que no quedan brechas de contenido:
- **Sampling**: Lección 03-GettingStarted/14-sampling y 05-AdvancedTopics/mcp-sampling
- **Elicitation (incluido el modo URL)**: Documentado en 01-CoreConcepts y 05-AdvancedTopics/mcp-protocol-features
- **Roots**: Documentado en 00-Introduction, 01-CoreConcepts y 05-AdvancedTopics/mcp-root-contexts
- **Tasks (operaciones experimentales de larga duración)**: Documentado en 01-CoreConcepts y 05-AdvancedTopics/mcp-protocol-features
- **Anotaciones de herramientas** (`readOnlyHint` / `destructiveHint`): Documentadas en 01-CoreConcepts y 05-AdvancedTopics/mcp-protocol-features

### Refuerzo de la seguridad y corrección de vulnerabilidades en dependencias

Se realizó una revisión de seguridad completa de todos los manifiestos de dependencias y del código fuente de los ejemplos; luego se corrigieron todos los avisos de npm notificados y un hallazgo a nivel de código. Tras las correcciones, `npm audit` informa **0 vulnerabilidades** en todos los directorios auditados.

#### Vulnerabilidades en dependencias de npm (transitivas): corregidas

Se auditaron los 15 archivos `package-lock.json` confirmados en el repositorio. Las vulnerabilidades se limitaban a dependencias transitivas incorporadas por la herramienta de desarrollo MCP Inspector, el cliente de OpenAI y el SDK de MCP; todas se han resuelto sin interrumpir los ejemplos:
- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/inspector** y **lab3/code/weather_mcp/inspector**: Se actualizó `@modelcontextprotocol/inspector` (`0.16.6` / `0.14.1` → `0.22.0`), lo que eliminó los avisos incluidos de `ajv`, `brace-expansion`, `diff`, `path-to-regexp` y `ws`. Se añadió una entrada `overrides` de npm que fuerza el uso de la versión corregida de `shell-quote@1.8.4` para eliminar el aviso crítico restante que incorporaba `concurrently`; se regeneraron ambos archivos de bloqueo (ahora con 0 vulnerabilidades)
- **03-GettingStarted/samples/typescript**: `npm audit fix` actualizó la dependencia transitiva `qs` (moderada) a una versión corregida
- **03-GettingStarted/samples/javascript**: `npm audit fix` actualizó la dependencia transitiva `hono` (moderada) a una versión corregida
- **03-GettingStarted/03-llm-client/solution/typescript**: `npm audit fix` actualizó la dependencia transitiva `form-data` (alta) a una versión corregida
- **03-GettingStarted/11-simple-auth/solution/typescript**: Se generó el archivo `package-lock.json` que faltaba para que el proyecto sea reproducible y auditable (0 vulnerabilidades)

#### Corrección de seguridad a nivel de código (OWASP A03: Inyección)

- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/src/server.py**: Se eliminó `shell=True` de la herramienta `open_in_vscode`. El `subprocess.run(["start", "", vscode_path, folder_path], shell=True)` anterior permitía que los metacaracteres del shell en una ruta de carpeta fueran interpretados por `cmd.exe` (vector de inyección de comandos). Ahora inicia directamente el `Code.exe` resuelto con la carpeta como argumento —sin shell—, lo que es funcionalmente equivalente y seguro

#### Auditoría de dependencias de Python

- Se auditaron todos los conjuntos de requisitos de Python con `pip-audit`. `05-AdvancedTopics` y `03-GettingStarted/samples/python` informaron **que no había vulnerabilidades conocidas** (sus rangos de `mcp` / `httpx` / `pydantic` / `python-dotenv` resuelven a versiones corregidas actuales)
- **09-CaseStudy/docs-mcp/solution/python/requirements.txt**: `pip-audit` señaló la dependencia transitiva **`werkzeug` 3.1.1** con tres avisos `safe_join` de DoS por nombres de dispositivos de Windows —`CVE-2025-66221`, `CVE-2026-21860` y `CVE-2026-27199` (todos corregidos en 3.1.6). Se agregó una restricción de seguridad explícita `werkzeug>=3.1.6` para resolver la versión corregida; se verificó que la restricción se resuelva correctamente con la pila `chainlit` / `mcp` / `semantic-kernel`

### Cambio de marca del nombre del producto

Se actualizó todo el contenido del plan de estudios para reflejar el cambio de marca de los productos de Microsoft:

#### Azure AI Foundry → Microsoft Foundry
- **SUPPORT.md**: Se actualizó el enlace a la comunidad de Discord
- **AGENTS.md**: Se actualizó la referencia al servidor de Discord
- **README.md**: Se actualizaron las referencias al ecosistema tecnológico
- **study_guide.md**: Se actualizaron las referencias a los casos de estudio
- **05-AdvancedTopics/README.md**: Se actualizaron el título y la descripción del módulo 5.13
- **05-AdvancedTopics/mcp-integration/README.md**: Se actualizaron el encabezado de sección y la descripción
- **05-AdvancedTopics/mcp-foundry-agent-integration/README.md**: Se actualizaron por completo el título y el contenido del módulo
- **05-AdvancedTopics/mcp-security-entra/README.md**: Se actualizó el enlace de referencia cruzada
- **07-LessonsfromEarlyAdoption/README.md**: Se actualizaron las referencias a los casos de estudio
- **07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md**: Se actualizaron el encabezado de la sección 9, las insignias y las capacidades
- **08-BestPractices/README.md**: Se actualizó el enlace a la comunidad de Discord
- **09-CaseStudy/docs-mcp/solution/scenario3/README.md**: Se actualizó la referencia al canal de Discord
- **09-CaseStudy/docs-mcp/solution/python/README.md**: Se actualizó la referencia a la implementación del modelo
- **11-MCPServerHandsOnLabs/00-Introduction/README.md**: Se actualizó la tabla de AI Services
- **11-MCPServerHandsOnLabs/03-Setup/README.md**: Se actualizaron las referencias a recursos

#### AI Toolkit / AITK → Extensión Microsoft Foundry Toolkit para VS Code
- **README.md**: Se actualizaron las referencias principales del plan de estudios
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md**: Se actualizaron el título del módulo, la descripción general y todos los encabezados del módulo
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md**: Se actualizaron el título, los objetivos de aprendizaje, las instrucciones de configuración y los recursos
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md**: Se actualizaron el título, los objetivos de aprendizaje, la tabla de hosts MCP y las referencias cruzadas
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md**: Se actualizaron el título, las insignias, los requisitos previos y los recursos
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md**: Se actualizaron las referencias a Agent Builder y el enlace de comentarios
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md**: Se actualizaron los requisitos previos y las referencias a la extensión

---

## 11 de abril de 2026

### Nueva lección, correcciones de documentación y actualizaciones de dependencias

#### Se agregó nuevo contenido al plan de estudios

**Módulo 05 - Temas avanzados**
- **Lección 5.17: Razonamiento multiagente adversarial con MCP** (`05-AdvancedTopics/mcp-adversarial-agents/README.md`): Nueva guía completa sobre el patrón de debate adversarial para sistemas multiagente
  - Diagrama de arquitectura Mermaid: dos agentes → servidor MCP compartido → transcripción del debate → juez → veredicto
  - Servidor de herramientas MCP compartido (`web_search` + `run_python`) implementado en Python y TypeScript
  - Indicaciones de sistema opuestas (A FAVOR / EN CONTRA / Juez) con requisitos explícitos de uso de herramientas
  - Orquestador de debate en Python, TypeScript y C# que administra las rondas y enruta los argumentos
  - Conexión de MCP `ClientSession` para que el orquestador realice llamadas reales a herramientas
  - Tabla de casos de uso (detección de alucinaciones, modelado de amenazas, revisión del diseño de API, verificación de hechos, selección de tecnología)
  - Consideraciones de seguridad: ejecución en entorno aislado, validación de llamadas a herramientas, limitación de velocidad, registro de auditoría
  - Ejercicio estructurado con tres escenarios prácticos (revisión de código, decisión de arquitectura, moderación de contenido)

#### Correcciones de documentación

**Módulo 03 - Primeros pasos**
- **05-stdio-server/README.md**: Se corrigió un ejemplo incompleto de servidor stdio de TypeScript: se agregó la instanciación del transporte faltante (`new StdioServerTransport()`) y la llamada `server.connect(transport)` para que coincida con los ejemplos de Python y .NET de la misma sección
- **14-sampling/README.md**: Se corrigió un error tipográfico: se corrigió `"Sampling is an davanced features"` → `"Sampling is an advanced feature"`

#### Actualizaciones del plan de estudios

**README.md principal**
- Se agregó la entrada 5.17 (Razonamiento multiagente adversarial con MCP) a la tabla del plan de estudios con un enlace directo a la nueva lección

**05-AdvancedTopics/README.md**
- Se agregó la fila de la lección 5.17 a la tabla de lecciones

**study_guide.md**
- Se agregó el tema Razonamiento multiagente adversarial al mapa mental y a la descripción en prosa de Temas avanzados

#### Correcciones de código y seguridad

**Módulo 05 - Agentes adversariales (`mcp-adversarial-agents`)**
- **Corrección de seguridad — inyección de comandos**: Se reemplazó la interpolación de shell `execSync` con `execFile` + `promisify` en la herramienta TypeScript `run_python`, eliminando la superficie de inyección de comandos (el código controlado por el LLM ahora se pasa como un elemento literal de argv sin intervención del shell)
- **Conexión del bucle de herramientas MCP**: Se actualizó el orquestador de debate de Python para usar el cliente `AsyncAnthropic` (en sustitución de `Anthropic` síncrono y bloqueante), pasar un `ClientSession` activo directamente a cada turno del agente, obtener las definiciones de herramientas mediante `session.list_tools()` en cada turno y despachar los bloques `tool_use` mediante `session.call_tool()` en un bucle hasta que el modelo emita una respuesta de texto final

#### Actualizaciones de dependencias

- Se actualizó `hono` a 4.12.12 en varios paquetes (03-GettingStarted, 04-PracticalImplementation, 10-StreamliningAIWorkflows)
- Se actualizó `@hono/node-server` de 1.19.11 a 1.19.13 en paquetes de TypeScript
- Se actualizó `cryptography` de 46.0.5 a 46.0.7 en paquetes de Python (laboratorios 3 y 4 de 10-StreamliningAIWorkflows)
- Se actualizó `lodash` de 4.17.23 a 4.18.1 en el inspector de 10-StreamliningAIWorkflows

#### Traducciones

- Se sincronizaron las traducciones de más de 48 idiomas con los cambios más recientes en el contenido de origen (actualización de i18n)

---

## 5 de febrero de 2026

### Validación de todo el repositorio y mejoras de navegación

#### Se agregó nuevo contenido al plan de estudios

**Módulo 03 - Primeros pasos**
- **12-mcp-hosts/README.md**: Nueva guía completa para configurar hosts MCP
  - Ejemplos de configuración para Claude Desktop, VS Code, Cursor, Cline y Windsurf
  - Plantillas de configuración JSON para todos los hosts principales
  - Tabla comparativa de tipos de transporte (stdio, SSE/HTTP, WebSocket)
  - Solución de problemas de conexión comunes
  - Prácticas recomendadas de seguridad para la configuración de hosts

- **13-mcp-inspector/README.md**: Nueva guía de depuración para MCP Inspector
  - Métodos de instalación (npx, npm global, desde el código fuente)
  - Conexión a servidores mediante stdio y HTTP/SSE
  - Flujos de trabajo para probar herramientas, recursos e indicaciones
  - Integración de VS Code con MCP Inspector
  - Escenarios de depuración comunes con soluciones

**Módulo 04 - Implementación práctica**
- **pagination/README.md**: Nueva guía de implementación de paginación
  - Patrones de paginación basados en cursores en Python, TypeScript y Java
  - Gestión de la paginación en el lado del cliente
  - Estrategias de diseño de cursores (opacos o estructurados)
  - Recomendaciones de optimización del rendimiento

**Módulo 05 - Temas avanzados**
- **mcp-protocol-features/README.md**: Análisis detallado de las nuevas funciones del protocolo
  - Implementación de notificaciones de progreso
  - Patrones de cancelación de solicitudes
  - Plantillas de recursos con patrones URI
  - Administración del ciclo de vida del servidor
  - Control del nivel de registro
  - Patrones de gestión de errores con códigos JSON-RPC

#### Correcciones de navegación (se actualizaron más de 24 archivos)

**README principales de módulos**
 Ahora enlazan tanto a la primera lección COMO al siguiente módulo

**Subarchivos de 02-Security**
- Los 5 documentos de seguridad complementarios ahora incluyen navegación «Qué sigue»:

**Archivos de 09-CaseStudy**
- Todos los archivos de casos de estudio ahora incluyen navegación secuencial:

**Laboratorios de 10-StreamliningAI**
Se agregó una sección «Qué sigue» a la descripción general del módulo 10 y al módulo 11

#### Correcciones de código y contenido

**Actualizaciones del SDK y las dependencias**
Se corrigió la versión vacía de openai a `^4.95.0`
Se actualizó el SDK de `^1.8.0` a `>=1.26.0`
Se actualizaron las versiones fijadas de mcp a `>=1.26.0`

**Correcciones de código**
Se corrigió el modelo no válido `gpt-4o-mini` a `gpt-4.1-mini`

**Correcciones de contenido**
Se corrigió el enlace roto `READMEmd` → `README.md`, se corrigió el encabezado del plan de estudios `Module 1-3` → `Module 0-3` y se corrigió una ruta que distinguía entre mayúsculas y minúsculas
Se eliminó el contenido duplicado y dañado del caso de estudio 5

**Mejoras en las instrucciones para principiantes**
Se agregaron una introducción adecuada, objetivos de aprendizaje y requisitos previos para principiantes

#### Actualizaciones del plan de estudios

**README.md principal**
- Se agregaron las entradas 3.12 (Hosts MCP), 3.13 (MCP Inspector), 4.1 (Paginación) y 5.16 (Funciones del protocolo) a la tabla del plan de estudios

**README de módulos**
Se agregaron las lecciones 12 y 13 a la lista de lecciones
Se agregó una sección de guías prácticas con un enlace a la paginación
Se agregaron las lecciones 5.15 (Transporte personalizado) y 5.16 (Funciones del protocolo)

**study_guide.md**
- Se actualizó el mapa mental con todos los temas nuevos: configuración de hosts MCP, MCP Inspector, estrategias de paginación y análisis detallado de las funciones del protocolo

## 28 de enero de 2026

### Revisión de conformidad con la especificación MCP 2025-11-25

#### Mejoras de conceptos básicos (01-CoreConcepts/)
- **Nuevo primitivo de cliente - Roots**: Se agregó documentación completa sobre el primitivo de cliente Roots, que permite a los servidores comprender los límites del sistema de archivos y los permisos de acceso
- **Anotaciones de herramientas**: Se agregó documentación sobre las anotaciones de comportamiento de herramientas (`readOnlyHint`, `destructiveHint`) para tomar mejores decisiones sobre la ejecución de herramientas
- **Llamada a herramientas en Sampling**: Se actualizó la documentación de Sampling para incluir los parámetros `tools` y `toolChoice`, que permiten invocar herramientas mediante el modelo durante las solicitudes de muestreo
- **Elicitación en modo URL**: Se agregó documentación sobre la elicitación basada en URL para las interacciones web externas iniciadas por el servidor
- **Tasks (experimental)**: Se agregó una nueva sección que documenta la función experimental Tasks para contenedores de ejecución duraderos y recuperación diferida de resultados
- **Compatibilidad con iconos**: Se indicó que las herramientas, los recursos, las plantillas de recursos y las indicaciones ahora pueden incluir iconos como metadatos adicionales

#### Actualizaciones de la documentación
- **README.md**: Se agregó una referencia a la versión de la especificación MCP 2025-11-25 y una explicación sobre el control de versiones basado en fechas
- **study_guide.md**: Se actualizó el mapa del plan de estudios para incluir Tasks y las anotaciones de herramientas en la sección de conceptos básicos; se actualizó la fecha del documento

#### Verificación de conformidad con la especificación
- **Versión del protocolo**: Se verificó que todas las referencias de la documentación correspondan a la especificación MCP 2025-11-25 actual
- **Alineación con la arquitectura**: Se confirmó la precisión de la documentación sobre la arquitectura de dos capas (capa de datos + capa de transporte)
- **Documentación de primitivas**: Se validaron las primitivas del servidor (recursos, indicaciones, herramientas) y las primitivas del cliente (Sampling, Elicitation, Logging, Roots)
- **Mecanismos de transporte**: Se verificó la precisión de la documentación sobre los transportes STDIO y HTTP transmisible
- **Guía de seguridad**: Se confirmó la alineación con la documentación actual de prácticas recomendadas de seguridad de MCP

#### Funciones clave de MCP 2025-11-25 documentadas
- **Descubrimiento de OpenID Connect**: Descubrimiento del servidor de autenticación mediante OIDC
- **Documentos de metadatos de ID de cliente OAuth**: Mecanismo recomendado para el registro de clientes
- **JSON Schema 2020-12**: Dialecto predeterminado para las definiciones de esquemas de MCP
- **Sistema de niveles de SDK**: Requisitos formalizados para la compatibilidad con funciones y el mantenimiento de los SDK
- **Estructura de gobernanza**: Se formalizaron los grupos de trabajo y los grupos de interés dentro de la gobernanza de MCP

### Actualización importante de la documentación de seguridad (02-Security/)

#### Integración del taller de la Cumbre de Seguridad de MCP (Sherpa)
- **Nuevo recurso de capacitación práctica**: Se agregó una integración completa con el [Taller de la Cumbre de Seguridad de MCP (Sherpa)](https://azure-samples.github.io/sherpa/) en toda la documentación de seguridad
- **Cobertura de la ruta de expedición**: Se documentó el recorrido completo de campamento a campamento, desde el campamento base hasta la cumbre
- **Alineación con OWASP**: Toda la guía de seguridad ahora se corresponde con los riesgos de la Guía de seguridad de Azure para MCP de OWASP

#### Integración de OWASP MCP Top 10
- **Nueva sección**: Se agregó a la sección principal Security README una tabla de los 10 principales riesgos de seguridad de MCP de OWASP con mitigaciones de Azure
- **Documentación basada en riesgos**: Se actualizó mcp-security-controls-2025.md con referencias a los riesgos de MCP de OWASP para cada dominio de seguridad
- **Arquitectura de referencia**: Se agregó un enlace a la arquitectura de referencia y los patrones de implementación de la Guía de seguridad de Azure para MCP de OWASP

#### Archivos de seguridad actualizados
- **README.md**: Se agregó una descripción general del taller Sherpa, una tabla de la ruta de expedición, un resumen de los 10 principales riesgos de MCP de OWASP y una sección de capacitación práctica
- **mcp-security-controls-2025.md**: Se actualizó el encabezado a febrero de 2026, se agregaron referencias a riesgos de OWASP (MCP01-MCP08) y se corrigió una inconsistencia en la versión de la especificación
- **mcp-security-best-practices-2025.md**: Se agregó una sección de recursos de Sherpa y OWASP, y se actualizó la marca de tiempo
- **mcp-best-practices.md**: Se agregó una sección de capacitación práctica con enlaces a Sherpa y OWASP
- **azure-content-safety-implementation.md**: Se agregó una referencia a OWASP MCP06, la alineación con el campamento 3 de Sherpa y una sección de recursos adicionales

#### Nuevos enlaces a recursos agregados
- [Taller de la Cumbre de Seguridad de MCP (Sherpa)](https://azure-samples.github.io/sherpa/)
- [Guía de seguridad de Azure para MCP de OWASP](https://microsoft.github.io/mcp-azure-security-guide/)
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/)
- Páginas individuales de riesgos de MCP de OWASP (MCP01-MCP10)

### Alineación de todo el currículo con la especificación MCP 2025-11-25

#### Módulo 03 - Introducción
- **Documentación de SDK**: Se agregó el SDK de Go a la lista oficial de SDK; se actualizaron todas las referencias a SDK para alinearlas con la especificación MCP 2025-11-25
- **Aclaración sobre el transporte**: Se actualizaron las descripciones de transporte de STDIO y HTTP Streaming con referencias explícitas a la especificación

#### Módulo 04 - Implementación práctica
- **Actualizaciones de SDK**: Se agregó el SDK de Go; se actualizó la lista de SDK con una referencia a la versión de la especificación
- **Especificación de autorización**: Se actualizó el enlace a la especificación de autorización de MCP a la versión actual 2025-11-25

#### Módulo 05 - Temas avanzados
- **Nuevas funciones**: Se agregó una nota sobre las nuevas funciones de la especificación MCP 2025-11-25 (Tasks, Tool Annotations, URL Mode Elicitation, Roots)
- **Recursos de seguridad**: Se agregaron enlaces a OWASP MCP Top 10 y al taller Sherpa en las referencias adicionales

#### Módulo 06 - Contribuciones de la comunidad
- **Lista de SDK**: Se agregaron los SDK de Swift y Rust; se actualizó el enlace a la especificación a 2025-11-25
- **Referencia a la especificación**: Se actualizó el enlace a la especificación de MCP para que apunte directamente a la URL de la especificación

#### Módulo 07 - Lecciones de la adopción temprana
- **Actualizaciones de recursos**: Se agregaron el enlace a la especificación MCP 2025-11-25 y OWASP MCP Top 10 a los recursos adicionales

#### Módulo 08 - Prácticas recomendadas
- **Versión de la especificación**: Se actualizó la referencia a la especificación MCP a 2025-11-25
- **Recursos de seguridad**: Se agregaron OWASP MCP Top 10 y el taller Sherpa a las referencias adicionales

#### Módulo 10 - Optimización de flujos de trabajo de IA
- **Actualización de insignia**: Se cambió la insignia de versión de MCP de la versión del SDK (1.9.3) a la versión de la especificación (2025-11-25)
- **Enlaces a recursos**: Se actualizó el enlace a la especificación MCP; se agregó OWASP MCP Top 10

#### Módulo 11 - Laboratorios prácticos de servidores MCP
- **Referencia a la especificación**: Se actualizó el enlace a la especificación MCP a la versión 2025-11-25
- **Recursos de seguridad**: Se agregó OWASP MCP Top 10 a los recursos oficiales

## 18 de diciembre de 2025

### Actualización de la documentación de seguridad: especificación MCP 2025-11-25

#### Prácticas recomendadas de seguridad de MCP (02-Security/mcp-best-practices.md): actualización de la versión de la especificación
- **Actualización de la versión del protocolo**: Se actualizó la referencia a la especificación MCP más reciente, 2025-11-25 (publicada el 25 de noviembre de 2025)
  - Se actualizaron todas las referencias a la versión de la especificación de 2025-06-18 a 2025-11-25
  - Se actualizaron las fechas del documento del 18 de agosto de 2025 al 18 de diciembre de 2025
  - Se verificó que todas las URL de la especificación apuntaran a la documentación actual
- **Validación del contenido**: Validación exhaustiva de las prácticas recomendadas de seguridad con respecto a los estándares más recientes
  - **Soluciones de seguridad de Microsoft**: Se verificaron la terminología y los enlaces actuales para Prompt Shields (anteriormente, «detección de riesgos de jailbreak»), Azure Content Safety, Microsoft Entra ID y Azure Key Vault
  - **Seguridad de OAuth 2.1**: Se confirmó la alineación con las prácticas recomendadas de seguridad de OAuth más recientes
  - **Estándares de OWASP**: Se validó que las referencias a OWASP Top 10 for LLMs siguieran vigentes
  - **Servicios de Azure**: Se verificaron todos los enlaces a la documentación de Microsoft Azure y las prácticas recomendadas
- **Alineación con estándares**: Se confirmó que todos los estándares de seguridad citados estuvieran vigentes
  - Marco de gestión de riesgos de IA del NIST
  - ISO 27001:2022
  - Prácticas recomendadas de seguridad de OAuth 2.1
  - Marcos de seguridad y cumplimiento de Azure
- **Recursos de implementación**: Se validaron todos los enlaces y recursos de las guías de implementación
  - Patrones de autenticación de Azure API Management
  - Guías de integración de Microsoft Entra ID
  - Administración de secretos en Azure Key Vault
  - Canalizaciones de DevSecOps y soluciones de supervisión

### Garantía de calidad de la documentación
- **Cumplimiento de la especificación**: Se aseguró que todos los requisitos de seguridad obligatorios de MCP (MUST/MUST NOT) estuvieran alineados con la especificación más reciente
- **Vigencia de los recursos**: Se verificaron todos los enlaces externos a la documentación de Microsoft, los estándares de seguridad y las guías de implementación
- **Cobertura de prácticas recomendadas**: Se confirmó una cobertura exhaustiva de autenticación, autorización, amenazas específicas de IA, seguridad de la cadena de suministro y patrones empresariales

## 6 de octubre de 2025

### Ampliación de la sección Introducción: uso avanzado de servidores y autenticación sencilla

#### Uso avanzado de servidores (03-GettingStarted/10-advanced)
- **Nuevo capítulo agregado**: Se presentó una guía exhaustiva sobre el uso avanzado de servidores MCP, que abarca arquitecturas de servidores convencionales y de bajo nivel.
  - **Servidor convencional frente a servidor de bajo nivel**: Comparación detallada y ejemplos de código en Python y TypeScript para ambos enfoques.
  - **Diseño basado en controladores**: Explicación de la administración de herramientas, recursos y avisos basada en controladores para crear implementaciones de servidores escalables y flexibles.
  - **Patrones prácticos**: Situaciones reales en las que los patrones de servidores de bajo nivel son beneficiosos para funciones y arquitecturas avanzadas.

#### Autenticación sencilla (03-GettingStarted/11-simple-auth)
- **Nuevo capítulo agregado**: Guía paso a paso para implementar autenticación sencilla en servidores MCP.
  - **Conceptos de autenticación**: Explicación clara de las diferencias entre autenticación y autorización, y del manejo de credenciales.
  - **Implementación de autenticación básica**: Patrones de autenticación basados en middleware en Python (Starlette) y TypeScript (Express), con ejemplos de código.
  - **Progresión hacia una seguridad avanzada**: Guía para comenzar con autenticación sencilla y avanzar a OAuth 2.1 y RBAC, con referencias a módulos de seguridad avanzados.

Estas incorporaciones ofrecen una guía práctica y directa para crear implementaciones de servidores MCP más sólidas, seguras y flexibles, y conectan los conceptos fundamentales con patrones avanzados para entornos de producción.

## 29 de septiembre de 2025

### Laboratorios de integración de bases de datos para servidores MCP: ruta de aprendizaje práctica integral

#### 11-MCPServerHandsOnLabs: nuevo currículo completo de integración de bases de datos
- **Ruta de aprendizaje completa de 13 laboratorios**: Se agregó un currículo práctico integral para crear servidores MCP listos para producción con integración de bases de datos PostgreSQL
  - **Implementación en el mundo real**: Caso de uso de análisis de Zava Retail que demuestra patrones de nivel empresarial
  - **Progresión de aprendizaje estructurada**:
    - **Laboratorios 00-03: Fundamentos** - Introducción, arquitectura principal, seguridad y tenencia múltiple, configuración del entorno
    - **Laboratorios 04-06: Creación del servidor MCP** - Diseño y esquema de bases de datos, implementación del servidor MCP, desarrollo de herramientas  
    - **Laboratorios 07-09: Funciones avanzadas** - Integración de búsqueda semántica, pruebas y depuración, integración con VS Code
    - **Laboratorios 10-12: Producción y prácticas recomendadas** - Estrategias de implementación, supervisión y observabilidad, prácticas recomendadas y optimización
  - **Tecnologías empresariales**: Marco FastMCP, PostgreSQL con pgvector, inserciones vectoriales de Azure OpenAI, Azure Container Apps, Application Insights
  - **Funciones avanzadas**: Seguridad a nivel de fila (RLS), búsqueda semántica, acceso a datos multiinquilino, inserciones vectoriales, supervisión en tiempo real

#### Estandarización de la terminología: conversión de módulos a laboratorios
- **Actualización integral de la documentación**: Se actualizaron sistemáticamente todos los archivos README de 11-MCPServerHandsOnLabs para usar la terminología «Laboratorio» en lugar de «Módulo»
  - **Encabezados de sección**: Se cambió «Qué abarca este módulo» por «Qué abarca este laboratorio» en los 13 laboratorios
  - **Descripción del contenido**: Se cambió «Este módulo proporciona...» por «Este laboratorio proporciona...» en toda la documentación
  - **Objetivos de aprendizaje**: Se cambió «Al finalizar este módulo...» por «Al finalizar este laboratorio...» 
  - **Enlaces de navegación**: Se convirtieron todas las referencias a «Módulo XX:» en «Laboratorio XX:» en las referencias cruzadas y la navegación
  - **Seguimiento de finalización**: Se cambió «Después de completar este módulo...» por «Después de completar este laboratorio...»
  - **Referencias técnicas conservadas**: Se mantuvieron las referencias a módulos de Python en los archivos de configuración (p. ej., `"module": "mcp_server.main"`)

#### Mejora de la guía de estudio (study_guide.md)
- **Mapa visual del currículo**: Se agregó una nueva sección «11. Laboratorios de integración de bases de datos» con una visualización integral de la estructura de los laboratorios
- **Estructura del repositorio**: Se pasó de diez a once secciones principales, con una descripción detallada de 11-MCPServerHandsOnLabs
- **Orientación sobre la ruta de aprendizaje**: Se mejoraron las instrucciones de navegación para abarcar las secciones 00-11
- **Cobertura tecnológica**: Se agregaron detalles sobre FastMCP, PostgreSQL y la integración de servicios de Azure
- **Resultados de aprendizaje**: Se hizo hincapié en el desarrollo de servidores listos para producción, los patrones de integración de bases de datos y la seguridad empresarial

#### Mejora de la estructura del README principal
- **Terminología basada en laboratorios**: Se actualizó el README.md principal de 11-MCPServerHandsOnLabs para usar de manera uniforme la estructura de «Laboratorio»
- **Organización de la ruta de aprendizaje**: Progresión clara desde los conceptos fundamentales, pasando por la implementación avanzada, hasta la implementación en producción
- **Enfoque en el mundo real**: Énfasis en el aprendizaje práctico y directo con patrones y tecnologías de nivel empresarial

### Mejoras de calidad y coherencia de la documentación
- **Énfasis en el aprendizaje práctico**: Se reforzó el enfoque práctico basado en laboratorios en toda la documentación
- **Enfoque en patrones empresariales**: Se destacaron las implementaciones listas para producción y las consideraciones de seguridad empresarial
- **Integración tecnológica**: Cobertura integral de los servicios modernos de Azure y los patrones de integración de IA
- **Progresión de aprendizaje**: Ruta clara y estructurada desde los conceptos básicos hasta la implementación en producción

## 26 de septiembre de 2025

### Mejora de los casos prácticos: integración con el registro de MCP de GitHub

#### Casos prácticos (09-CaseStudy/): enfoque en el desarrollo del ecosistema
- **README.md**: Ampliación importante con un caso práctico integral del registro de MCP de GitHub
  - **Caso práctico del registro de MCP de GitHub**: Nuevo caso práctico integral que examina el lanzamiento del registro de MCP de GitHub en septiembre de 2025
    - **Análisis del problema**: Examen detallado de los desafíos relacionados con la fragmentación del descubrimiento y la implementación de servidores MCP
    - **Arquitectura de la solución**: Enfoque de registro centralizado de GitHub con instalación de VS Code en un clic
    - **Impacto empresarial**: Mejoras cuantificables en la incorporación de desarrolladores y la productividad
    - **Valor estratégico**: Enfoque en la implementación modular de agentes y la interoperabilidad entre herramientas
    - **Desarrollo del ecosistema**: Posicionamiento como plataforma fundamental para la integración agéntica
  - **Estructura mejorada de los casos prácticos**: Se actualizaron los siete casos prácticos con un formato coherente y descripciones exhaustivas
    - Agentes de viaje de Azure AI: énfasis en la orquestación multiagente
    - Integración con Azure DevOps: enfoque en la automatización de flujos de trabajo
    - Recuperación de documentación en tiempo real: implementación de cliente de consola de Python
    - Generador interactivo de planes de estudio: aplicación web conversacional de Chainlit
    - Documentación en el editor: integración con VS Code y GitHub Copilot
    - Azure API Management: patrones de integración de API empresariales
    - Registro de MCP de GitHub: desarrollo del ecosistema y plataforma comunitaria
  - **Conclusión integral**: Se reescribió la sección de conclusiones para destacar siete casos prácticos que abarcan varias dimensiones de implementación de MCP
    - Integración empresarial, orquestación multiagente, productividad de los desarrolladores
    - Desarrollo del ecosistema, categorización de aplicaciones educativas
    - Análisis más detallado de patrones arquitectónicos, estrategias de implementación y prácticas recomendadas
    - Énfasis en MCP como protocolo maduro y listo para producción

#### Actualizaciones de la guía de estudio (study_guide.md)
- **Mapa visual del currículo**: Se actualizó el mapa mental para incluir el registro de MCP de GitHub en la sección de casos prácticos
- **Descripción de casos prácticos**: Se amplió desde descripciones genéricas a un desglose detallado de siete casos prácticos integrales
- **Estructura del repositorio**: Se actualizó la sección 10 para reflejar una cobertura integral de casos prácticos con detalles específicos de implementación
- **Integración del registro de cambios**: Se agregó una entrada del 26 de septiembre de 2025 que documenta la incorporación del registro de MCP de GitHub y las mejoras en los casos prácticos
- **Actualización de fechas**: Se actualizó la marca de tiempo del pie de página para reflejar la revisión más reciente (26 de septiembre de 2025)

### Mejoras de calidad de la documentación
- **Mejora de la coherencia**: Se estandarizaron el formato y la estructura de los siete casos prácticos
- **Cobertura integral**: Los casos prácticos ahora abarcan situaciones empresariales, de productividad de desarrolladores y de desarrollo del ecosistema
- **Posicionamiento estratégico**: Se reforzó el enfoque en MCP como plataforma fundamental para implementar sistemas agénticos
- **Integración de recursos**: Se actualizaron los recursos adicionales para incluir un enlace al registro de MCP de GitHub

## 15 de septiembre de 2025

### Ampliación de temas avanzados: transportes personalizados e ingeniería de contexto

#### Transportes personalizados de MCP (05-AdvancedTopics/mcp-transport/) - Nueva guía de implementación avanzada
- **README.md**: Guía completa de implementación de mecanismos de transporte personalizados de MCP
  - **Transporte de Azure Event Grid**: Implementación integral de transporte sin servidor basado en eventos
    - C#, con ejemplos en TypeScript y Python e integración con Azure Functions
    - Patrones de arquitectura basada en eventos para soluciones de MCP escalables
    - Receptores de webhooks y gestión de mensajes basada en inserciones
  - **Transporte de Azure Event Hubs**: Implementación de transporte de streaming de alto rendimiento
    - Capacidades de streaming en tiempo real para escenarios de baja latencia
    - Estrategias de particionamiento y gestión de puntos de control
    - Procesamiento por lotes de mensajes y optimización del rendimiento
  - **Patrones de integración empresarial**: Ejemplos de arquitectura listos para producción
    - Procesamiento distribuido de MCP en varias instancias de Azure Functions
    - Arquitecturas de transporte híbridas que combinan varios tipos de transporte
    - Estrategias de durabilidad, fiabilidad y gestión de errores de mensajes
  - **Seguridad y supervisión**: Integración con Azure Key Vault y patrones de observabilidad
    - Autenticación con identidad administrada y acceso con privilegios mínimos
    - Telemetría de Application Insights y supervisión del rendimiento
    - Disyuntores y patrones de tolerancia a errores
  - **Marcos de pruebas**: Estrategias integrales de pruebas para transportes personalizados
    - Pruebas unitarias con dobles de prueba y marcos de simulación
    - Pruebas de integración con Azure Test Containers
    - Consideraciones sobre pruebas de rendimiento y carga

#### Ingeniería de contexto (05-AdvancedTopics/mcp-contextengineering/) - Disciplina emergente
- **README.md**: Exploración integral de la ingeniería de contexto como campo emergente
  - **Principios fundamentales**: Uso compartido integral del contexto, conocimiento para decidir acciones y gestión de la ventana de contexto
  - **Alineación con el protocolo MCP**: Cómo aborda el diseño de MCP los desafíos de la ingeniería de contexto
    - Limitaciones de la ventana de contexto y estrategias de carga progresiva
    - Determinación de relevancia y recuperación dinámica del contexto
    - Gestión multimodal del contexto y consideraciones de seguridad
  - **Enfoques de implementación**: Arquitecturas de un solo hilo frente a arquitecturas multiagente
    - Técnicas de fragmentación y priorización del contexto
    - Estrategias de carga progresiva y compresión del contexto
    - Enfoques de contexto por capas y optimización de la recuperación
  - **Marco de medición**: Métricas emergentes para evaluar la eficacia del contexto
    - Consideraciones sobre eficiencia de entrada, rendimiento, calidad y experiencia del usuario
    - Enfoques experimentales para optimizar el contexto
    - Metodologías de análisis de fallos y mejora

#### Actualizaciones de navegación del plan de estudios (README.md)
- **Estructura mejorada de los módulos**: Se actualizó la tabla del plan de estudios para incluir nuevos temas avanzados
  - Se añadió Ingeniería de contexto (5.14) y Transporte personalizado (5.15) como entradas
  - Formato uniforme y enlaces de navegación en todos los módulos
  - Se actualizaron las descripciones para reflejar el alcance actual del contenido

### Mejoras en la estructura de directorios
- **Estandarización de nombres**: Se cambió el nombre de "mcp transport" a "mcp-transport" para mantener la coherencia con las demás carpetas de temas avanzados
- **Organización del contenido**: Todas las carpetas de 05-AdvancedTopics siguen ahora un patrón de nombres uniforme (mcp-[topic])

### Mejoras en la calidad de la documentación
- **Alineación con la especificación de MCP**: Todo el contenido nuevo hace referencia a la especificación actual de MCP, 2025-06-18
- **Ejemplos en varios lenguajes**: Ejemplos de código completos en C#, TypeScript y Python
- **Enfoque empresarial**: Patrones listos para producción e integración con la nube de Azure en todo el contenido
- **Documentación visual**: Diagramas de Mermaid para visualizar arquitecturas y flujos

## 18 de agosto de 2025

### Actualización integral de la documentación: estándares de MCP 2025-06-18

#### Prácticas recomendadas de seguridad de MCP (02-Security/) - Modernización completa
- **MCP-SECURITY-BEST-PRACTICES-2025.md**: Reescritura completa alineada con la especificación de MCP 2025-06-18
  - **Requisitos obligatorios**: Se añadieron requisitos explícitos MUST/y MUST NOT de la especificación oficial, con indicadores visuales claros
  - **12 prácticas fundamentales de seguridad**: La lista de 15 elementos se reorganizó en dominios de seguridad integrales
    - Seguridad de tokens y autenticación con integración de proveedores de identidad externos
    - Gestión de sesiones y seguridad del transporte con requisitos criptográficos
    - Protección contra amenazas específicas de IA con integración de Microsoft Prompt Shields
    - Control de acceso y permisos con el principio de privilegios mínimos
    - Seguridad del contenido y supervisión con integración de Azure Content Safety
    - Seguridad de la cadena de suministro con verificación integral de componentes
    - Seguridad de OAuth y prevención del diputado confundido con implementación de PKCE
    - Respuesta y recuperación ante incidentes con capacidades automatizadas
    - Cumplimiento y gobernanza alineados con la normativa
    - Controles de seguridad avanzados con arquitectura de confianza cero
    - Integración con el ecosistema de seguridad de Microsoft mediante soluciones integrales
    - Evolución continua de la seguridad con prácticas adaptables
  - **Soluciones de seguridad de Microsoft**: Guía mejorada de integración con Prompt Shields, Azure Content Safety, Entra ID y GitHub Advanced Security
  - **Recursos de implementación**: Enlaces completos a recursos organizados por documentación oficial de MCP, soluciones de seguridad de Microsoft, estándares de seguridad y guías de implementación

#### Controles de seguridad avanzados (02-Security/) - Implementación empresarial
- **MCP-SECURITY-CONTROLS-2025.md**: Revisión integral con un marco de seguridad de nivel empresarial
  - **9 dominios integrales de seguridad**: Ampliación de los controles básicos a un marco empresarial detallado
    - Autenticación y autorización avanzadas con integración de Microsoft Entra ID
    - Seguridad de tokens y controles contra el passthrough con validación integral
    - Controles de seguridad de sesiones con prevención del secuestro
    - Controles de seguridad específicos de IA con prevención de la inyección de prompts y el envenenamiento de herramientas
    - Prevención de ataques de diputado confundido con seguridad de proxy OAuth
    - Seguridad de ejecución de herramientas con aislamiento y entornos aislados
    - Controles de seguridad de la cadena de suministro con verificación de dependencias
    - Controles de supervisión y detección con integración de SIEM
    - Respuesta y recuperación ante incidentes con capacidades automatizadas
  - **Ejemplos de implementación**: Se añadieron bloques detallados de configuración YAML y ejemplos de código
  - **Integración con soluciones de Microsoft**: Cobertura integral de los servicios de seguridad de Azure, GitHub Advanced Security y la gestión de identidades empresariales

#### Seguridad de temas avanzados (05-AdvancedTopics/mcp-security/) - Implementación lista para producción
- **README.md**: Reescritura completa para la implementación de seguridad empresarial
  - **Alineación con la especificación actual**: Actualizado a la especificación de MCP 2025-06-18 con requisitos de seguridad obligatorios
  - **Autenticación mejorada**: Integración con Microsoft Entra ID y ejemplos completos de .NET y Java Spring Security
  - **Integración de seguridad de IA**: Implementación de Microsoft Prompt Shields y Azure Content Safety con ejemplos detallados en Python
  - **Mitigación avanzada de amenazas**: Ejemplos de implementación integrales para
    - Prevención de ataques de diputado confundido con PKCE y validación del consentimiento del usuario
    - Prevención del passthrough de tokens con validación de audiencia y gestión segura de tokens
    - Prevención del secuestro de sesiones con vinculación criptográfica y análisis del comportamiento
  - **Integración de seguridad empresarial**: Supervisión con Azure Application Insights, canalizaciones de detección de amenazas y seguridad de la cadena de suministro
  - **Lista de verificación de implementación**: Distinción clara entre controles de seguridad obligatorios y recomendados, con las ventajas del ecosistema de seguridad de Microsoft

### Calidad de la documentación y alineación con los estándares
- **Referencias a la especificación**: Se actualizaron todas las referencias a la especificación actual de MCP 2025-06-18
- **Ecosistema de seguridad de Microsoft**: Se mejoró la guía de integración en toda la documentación de seguridad
- **Implementación práctica**: Se añadieron ejemplos detallados de código en .NET, Java y Python con patrones empresariales
- **Organización de recursos**: Categorización integral de la documentación oficial, los estándares de seguridad y las guías de implementación
- **Indicadores visuales**: Distinción clara entre los requisitos obligatorios y las prácticas recomendadas


#### Conceptos fundamentales (01-CoreConcepts/) - Modernización completa
- **Actualización de la versión del protocolo**: Actualizado para hacer referencia a la especificación actual de MCP 2025-06-18 con versionado basado en fechas (formato YYYY-MM-DD)
- **Perfeccionamiento de la arquitectura**: Descripciones mejoradas de Hosts, Clients y Servers para reflejar los patrones actuales de arquitectura de MCP
  - Ahora se define claramente a los Hosts como aplicaciones de IA que coordinan varias conexiones de clientes MCP
  - Se describe a los Clients como conectores de protocolo que mantienen relaciones uno a uno con los servidores
  - Se amplía la descripción de Servers para incluir escenarios de implementación local y remota
- **Reestructuración de primitivas**: Revisión completa de las primitivas de servidor y cliente
  - Primitivas del servidor: Resources (fuentes de datos), Prompts (plantillas), Tools (funciones ejecutables) con explicaciones y ejemplos detallados
  - Primitivas del cliente: Sampling (completaciones de LLM), Elicitation (entrada del usuario), Logging (depuración/supervisión)
  - Actualizado con los métodos actuales de detección (`*/list`), recuperación (`*/get`)y ejecución (`*/call`) de patrones
- **Arquitectura del protocolo**: Se introdujo un modelo de arquitectura de dos capas
  - Capa de datos: base JSON-RPC 2.0 con gestión del ciclo de vida y primitivas
  - Capa de transporte: STDIO (local) y Streamable HTTP con SSE (remoto) mecanismos de transporte
- **Marco de seguridad**: Principios de seguridad integrales que incluyen el consentimiento explícito del usuario, la protección de la privacidad de los datos, la seguridad en la ejecución de herramientas y la seguridad de la capa de transporte
- **Patrones de comunicación**: Se actualizaron los mensajes del protocolo para mostrar los flujos de inicialización, detección, ejecución y notificación
- **Ejemplos de código**: Ejemplos actualizados en varios lenguajes (.NET, Java, Python, JavaScript) para reflejar los patrones actuales de los SDK de MCP

#### Seguridad (02-Security/) - Revisión integral de la seguridad  
- **Alineación con estándares**: Alineación completa con los requisitos de seguridad de la especificación de MCP 2025-06-18
- **Evolución de la autenticación**: Se documentó la evolución desde servidores OAuth personalizados hasta la delegación a proveedores de identidad externos (Microsoft Entra ID)
- **Análisis de amenazas específicas de IA**: Cobertura mejorada de los vectores de ataque modernos contra la IA
  - Escenarios detallados de ataques de inyección de prompts con ejemplos del mundo real
  - Mecanismos de envenenamiento de herramientas y patrones de ataque de "rug pull"
  - Envenenamiento de la ventana de contexto y ataques que confunden al modelo
- **Soluciones de seguridad de IA de Microsoft**: Cobertura integral del ecosistema de seguridad de Microsoft
  - AI Prompt Shields con técnicas avanzadas de detección, resaltado y delimitación
  - Patrones de integración de Azure Content Safety
  - GitHub Advanced Security para proteger la cadena de suministro
- **Mitigación avanzada de amenazas**: Controles de seguridad detallados para
  - el secuestro de sesiones, con escenarios de ataque específicos de MCP y requisitos criptográficos para los ID de sesión
  - los problemas de diputado confundido en escenarios de proxy de MCP, con requisitos explícitos de consentimiento
  - las vulnerabilidades de passthrough de tokens, con controles de validación obligatorios
- **Seguridad de la cadena de suministro**: Cobertura ampliada de la cadena de suministro de IA, incluidos modelos fundacionales, servicios de embeddings, proveedores de contexto y API de terceros
- **Seguridad fundamental**: Integración mejorada con patrones de seguridad empresarial, incluida la arquitectura de confianza cero y el ecosistema de seguridad de Microsoft
- **Organización de recursos**: Enlaces completos a recursos organizados por tipo (Documentación oficial, estándares, investigación, soluciones de Microsoft y guías de implementación)

### Mejoras en la calidad de la documentación
- **Objetivos de aprendizaje estructurados**: Objetivos de aprendizaje mejorados con resultados específicos y prácticos 
- **Referencias cruzadas**: Se añadieron enlaces entre temas relacionados de seguridad y conceptos fundamentales
- **Información actualizada**: Se actualizaron todas las fechas y los enlaces a especificaciones para ajustarlos a los estándares actuales
- **Guía de implementación**: Se añadieron directrices de implementación específicas y prácticas en ambas secciones

## 16 de julio de 2025

### Mejoras en README y navegación
- Se rediseñó por completo la navegación del plan de estudios en README.md
- Se reemplazaron las etiquetas `<details>` por un formato más accesible basado en tablas
- Se crearon opciones de diseño alternativas en la nueva carpeta "alternative_layouts"
- Se añadieron ejemplos de navegación basados en tarjetas, pestañas y acordeones
- Se actualizó la sección sobre la estructura del repositorio para incluir todos los archivos más recientes
- Se mejoró la sección "Cómo usar este plan de estudios" con recomendaciones claras
- Se actualizaron los enlaces a la especificación de MCP para que apunten a las URL correctas
- Se añadió la sección de Ingeniería de contexto (5.14) a la estructura del plan de estudios

### Actualizaciones de la guía de estudio
- Se revisó por completo la guía de estudio para alinearla con la estructura actual del repositorio
- Se añadieron secciones nuevas sobre clientes y herramientas de MCP y servidores de MCP populares
- Se actualizó el mapa visual del plan de estudios para reflejar con precisión todos los temas
- Se mejoraron las descripciones de temas avanzados para abarcar todas las áreas especializadas
- Se actualizó la sección de estudios de caso para reflejar los ejemplos reales
- Se añadió este registro de cambios integral

### Contribuciones de la comunidad (06-CommunityContributions/)
- Se añadió información detallada sobre servidores de MCP para generar imágenes
- Se añadió una sección completa sobre el uso de Claude en VSCode
- Se añadieron instrucciones de configuración y uso del cliente de terminal Cline
- Se actualizó la sección de clientes de MCP para incluir todas las opciones populares de cliente
- Se mejoraron los ejemplos de contribución con muestras de código más precisas

### Temas avanzados (05-AdvancedTopics/)
- Se organizaron todas las carpetas de temas especializados con nombres uniformes
- Se añadieron materiales y ejemplos de ingeniería de contexto
- Se añadió documentación sobre la integración de agentes de Foundry
- Se mejoró la documentación sobre la integración de seguridad de Entra ID

## 11 de junio de 2025

### Creación inicial
- Se publicó la primera versión del plan de estudios MCP para principiantes
- Se creó la estructura básica de las 10 secciones principales
- Se implementó un mapa visual del plan de estudios para facilitar la navegación
- Se añadieron proyectos de ejemplo iniciales en varios lenguajes de programación

### Primeros pasos (03-GettingStarted/)
- Se crearon los primeros ejemplos de implementación de servidores
- Se añadió orientación para desarrollar clientes
- Se incluyeron instrucciones para integrar clientes LLM
- Se añadió documentación sobre la integración con VS Code
- Se implementaron eventos enviados por el servidor (SSE) ejemplos de servidores

### Conceptos fundamentales (01-CoreConcepts/)
- Se añadió una explicación detallada de la arquitectura cliente-servidor
- Se creó documentación sobre los componentes clave del protocolo
- Se documentaron los patrones de mensajería de MCP

## 23 de mayo de 2025

### Estructura del repositorio
- Se inicializó el repositorio con una estructura básica de carpetas
- Se crearon archivos README para cada sección principal
- Se configuró la infraestructura de traducción
- Se añadieron recursos de imagen y diagramas

### Documentación
- Se creó el README.md inicial con una descripción general del plan de estudios
- Se añadió CODE_OF_CONDUCT.md y SECURITY.md
- Se configuró SUPPORT.md con indicaciones para obtener ayuda
- Se creó una estructura preliminar para la guía de estudio

## 15 de abril de 2025

### Planificación y marco
- Planificación inicial del plan de estudios MCP para principiantes
- Se definieron los objetivos de aprendizaje y el público destinatario
- Se esbozó la estructura del plan de estudios de 10 secciones
- Se desarrolló un marco conceptual para los ejemplos y estudios de caso
- Se crearon ejemplos prototipo iniciales para los conceptos clave

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->