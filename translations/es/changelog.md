# Registro de cambios: Plan de estudios de MCP para principiantes

Este documento sirve como registro de todos los cambios significativos realizados al Protocolo de contexto del modelo (MCP) para principiantes. Los cambios se documentan en orden cronológico inverso (primero los más recientes).

## 10 de diciembre de 2026

### Actualizar herramientas, ejemplos de modelos y dependencias

- Se añadió un [ejercicio opcional de búsqueda de código local](./03-GettingStarted/02-client/solution/python/code-lookup/README.md)
  que usa un repositorio desechable y un cliente y servidor stdio de Python. Explica
  los permisos de procesos, las cachés locales y la exposición de datos del modelo.
- Se actualizaron las instrucciones actuales de Inspector y los comandos ejecutables a la versión parcheada
  [Inspector 2.18.0](./03-GettingStarted/13-mcp-inspector/README.md).
  La versión anterior 2.17.0 se ve afectada por un
  [aviso de seguridad upstream](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
  Los registros históricos de validación conservan las versiones con las que se realizaron las pruebas.
- Se reemplazaron los ejemplos de modelos obsoletos en la configuración de Foundry Toolbox
  y en la [lección sobre generación directa](./05-AdvancedTopics/mcp-sampling/README.md)
  por `gpt-5.6-sol`. El ejemplo de generación usa el razonamiento de Responses API
  en lugar de temperature y explica los límites de tokens de salida.
- Se actualizaron las dependencias de OpenAI, httpx2 y Azure Identity en los ejemplos afectados.
  El módulo 10 ahora comprueba la coherencia del archivo de bloqueo y valida instalaciones congeladas `uv` y
  verificadas mediante hash `pip` en CI.
- Se fijó la versión de `httpx2` del módulo 11 en `2.17.1`, compatible con el entorno de ejecución Python 3.13 documentado, y se añadió
  para Python 3.13, y se añadió `aiohttp`, necesaria para Azure Identity asíncrono.
- Se repararon los [C# enlaces de la lección sobre el cliente](./03-GettingStarted/02-client/README.md)
  a los ejemplos oficiales de indicaciones y recursos.

## 5 de diciembre de 2026

### Abordar los hallazgos de preparación para el lanzamiento público

- Se actualizó la `cross-spawn` anulación inmutable
  a la versión upstream 7.1.1, con su confirmación de
  [GHSA-w3gc-668g-rf8f](https://github.com/advisories/GHSA-w3gc-668g-rf8f).
  Esto sustituye la mitigación anterior de la versión 7.1.0 para el aviso recién publicado;
  el registro de migración fechado permanece sin cambios.
- Se eliminaron las propiedades no aprobadas del equipaje antes de reenviar las solicitudes al proveedor,
  y se rechazaron varios métodos de autenticación del cliente en ambos extremos locales
  de tokens. Los casos de regresión de Python y TypeScript cubren estas correcciones.
- Se actualizó la plantilla de informes de seguridad de Microsoft y se ignoraron las variantes locales
  del entorno, los resultados de compilación anidados y las cachés de pytest, conservando
  las plantillas de entorno.
- Se eliminaron del control de código fuente tres archivos generados de MCP Apps. Las instrucciones del ejemplo ahora
  compilan su paquete de interfaz antes del inicio; la compilación limpia y la
  prueba de recursos basada en SDK regeneran los archivos necesarios.
- Se corrigieron los resúmenes de conformidad actuales y se actualizó la evidencia de CI de ejemplo del README
  con la ejecución 37/37 más reciente de la rama principal, y se reemplazaron dos destinos de insignias de Watch
  y Star que no funcionaban. Los resultados de auditorías fechadas anteriores permanecen sin cambios.

### Completar la puerta de conformidad del/cliente y el servidor

- Se añadió un controlador de SDK de Python limitado a loopback para los 32 escenarios de cliente upstream requeridos,
  sin una línea base de fallos, y se conservaron los registros de protocolo por escenario.
- Se añadió un cliente negativo que debe fallar en la comprobación exacta de metadatos ausentes.
  Las pruebas del ejecutor rechazan la falta de evidencia, los aciertos inesperados y los fallos no relacionados.
- Se corrigió el almacenamiento en búfer de las respuestas de suscripción en la pasarela Python canónica y se añadieron
  metadatos de identidad de réplica. Ahora pasan cuatro comprobaciones, lo que reduce su línea base de
  34 a 30; las brechas restantes son explícitas, no una afirmación de conformidad total.
- La corrección posterior del origen loopback reduce esa línea base a 29 comprobaciones,
  cada una etiquetada `not implemented in lesson scope`. La
  prueba de referencia independiente pasa los 37/37 escenarios de servidor requeridos sin línea base; su
  resultado no certifica el ejemplo de la lección de la cesta.
- Se actualizó la [documentación de la puerta de conformidad](./.github/conformance/README.md), la lección de pruebas,
  la matriz de capacidades y el informe de implementación. Esto sustituye la
  afirmación anterior de una puerta de conformidad solo para el servidor; los resultados históricos siguen en el historial de Git.

### Conservar evidencia fechada de interoperabilidad remota

- Se añadieron [observaciones de protocolo de Microsoft Learn](./03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md):
  una prueba de descubrimiento de julio rechazada y una conexión antigua independiente y explícita
  que negoció 2025-06-18 y enumeró herramientas. Sin llamadas a herramientas ni credenciales.
- Se añadió un observador optativo y cinco pruebas sin conexión que rechazan degradaciones silenciosas,
  distinguen los fallos de autorización y evitan que un catálogo antiguo se
  describa como evidencia de julio. CI de ejemplo también las vuelve a ejecutar cuando cambia una captura.
- Se actualizaron la matriz de capacidades y el informe de implementación, conservando las
  salvedades sobre los puntos de conexión alojados de Foundry y la observación del 3 de diciembre.

## 4 de diciembre de 2026

### Cerrar las brechas de producción del informe de decisiones

- Se añadieron laboratorios prácticos, cada uno con recursos locales de prueba y pruebas negativas:
  - [Tareas duraderas](./05-AdvancedTopics/mcp-tasks/README.md): optativo,
    identificadores persistidos, `tasks/update` entrada, intención de cancelación y un
    usuario distinto al que se deniega el acceso.
  - [Política de pasarela](./05-AdvancedTopics/mcp-gateway-policy/README.md):
    enrutamiento y `Mcp-Param-*` encabezados cotejados con el cuerpo, elevación de privilegios del ámbito,
    y contexto de trazas W3C.
  - [Optativa de autenticación empresarial](./05-AdvancedTopics/mcp-enterprise-auth/README.md):
    delegación de usuario, credenciales de cliente e intercambio EMA ID-JAG, con
    tres destinatarios distintos.
  - [Descubrir no es confiar](./06-CommunityContributions/discover-vs-trust/README.md):
    validación `server.json` local, extensiones Beta etiquetadas por etapa y una
    optativa sobre Skills que compara una habilidad de confianza con una modificada.
  - [Migrar un par de noviembre](./03-GettingStarted/20-migrate-legacy-peer/README.md):
    trazas antiguas y nuevas, un fallo ante una degradación silenciosa y una tarjeta de migración
    por lenguaje. Las soluciones de Python, TypeScript, C#, Rust y Java trabajan con los mismos pares congelados mediante su propio SDK, y cada una demuestra que un
    error de permisos nunca selecciona la revisión anterior.
    Dos réplicas reales
  - [y](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md)
    diseño de herramientas [Se ampliaron las lecciones existentes:](./08-BestPractices/tool-design/README.md).
- La 3.18 incorpora un flujo de consentimiento en modo URL.
  - La 3.19 incorpora deduplicación en el nivel de aplicación y un registrador de protocolo.
  - La 5.4 ahora prioriza los argumentos explícitos, los URI de recursos y la autorización.
  - La 5.6 cambia de título a «Llamar directamente a un modelo».
  - Las frases sobre el ciclo de vida en 3.2 y 3.13 ya no afirman que siempre haya una primera
  - solicitud.
    Se adaptó la lección básica sin estado a Java y Rust, y la lección de varios intercambios
- a Java. Ahora los cinco lenguajes reproducen una transcripción de protocolo compartida en
  CI de ejemplo.
  Se descubrió que
- de TypeScript SDK 2.4.0 `serveStdio` deja de comprobar la versión del protocolo
  después de la primera solicitud moderna. El ejemplo básico sin estado de TypeScript
  añade una comprobación etiquetada por solicitud que devuelve `-32022`, y la
  [tarjeta de migración de TypeScript](./03-GettingStarted/20-migrate-legacy-peer/cards/typescript.md)
  explica por qué.
- Se actualizaron los ejemplos de C# y las pruebas de `ModelContextProtocol` 2.4.0 a 2.4.1.
- Se añadió un flujo de trabajo de conformidad upstream fijado a
  `@modelcontextprotocol/conformance@0.2.0-alpha.12`. Ejecuta el servidor de la lección 3.17
  con una línea base registrada de fallos conocidos, exige que un servidor de prueba
  pase todos los escenarios requeridos y exige que un servidor deliberadamente defectuoso
  falle las comprobaciones de versión.
- Se actualizó `AGENTS.md`: el alcance 00–12, la matriz de SDK fechada y la
  distinción entre Inspector, restauración de paquetes y resultados de conformidad.
- Se añadieron adaptaciones a TypeScript del
  [laboratorio de almacenamiento en caché](./04-PracticalImplementation/caching/typescript/README.md),
  del [laboratorio de políticas de pasarela](./05-AdvancedTopics/mcp-gateway-policy/README.md),
  y del contrato básico de la
  [optativa de autenticación empresarial](./05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/README.md).
  Cada uno se ejecuta en CI de ejemplo.
- Se añadieron trazas capturadas a [la transmisión en tiempo real](./05-AdvancedTopics/mcp-realtimestreaming/README.md)
  y a los complementos de [confiabilidad](./08-BestPractices/reliability-sidecars/README.md):
  «preguntar de nuevo más tarde», «avisarme cuando cambie el catálogo» y «decirme cómo va esta
  solicitud», una junto a otra, con una traza de fallo cada una.
- Se añadió una [matriz de capacidades](./03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md)
  que especifica la evidencia o un motivo de NO VERIFICADO para cada celda de lenguaje.

### Añadir laboratorios de suscripciones y almacenamiento en caché

- Se añadió [la lección 3.19](./03-GettingStarted/19-subscriptions/README.md) en
  Python: un `subscriptions/listen` flujo con un filtro de recursos, el
  filtro confirmado y el ID de suscripción, expulsión de caché al `ResourceUpdated`,
  cerrar correctamente el servidor y volver a escuchar con una nueva consulta porque los eventos perdidos
  no se reproducen. Ocho pruebas de SDK se ejecutan en CI, incluidas EOF de transporte abrupto,
  una nueva conexión, conciliación de caché obsoleta y actualizaciones posteriores a la recuperación.
- Se añadió el [laboratorio de almacenamiento en caché](./04-PracticalImplementation/caching/README.md) al
  módulo 4: `ttlMs` y `cacheScope` sugerencias, `use`/`refresh`/`bypass` modos de
  caché, expulsión de cursores obsoletos y almacenes compartidos particionados. Las particiones privadas de caché
  incluyen la credencial validada y el contexto de autorización efectivo,
  no solo un ID de usuario. Las regresiones cubren ámbitos reducidos, rotación de tokens,
  cambios de política y cambios de inquilino para el mismo sujeto.
- Se corrigió el registro de mensajes de Inspector (un ejemplo que prioriza el descubrimiento, no un
  intercambio de protocolo obligatorio), las notas de la lección sobre el cliente `ping` y el descubrimiento, los requisitos de la
  lección de seguridad `_meta` y los elementos de refuerzo de OAuth, así como la redacción sobre la recuperación de suscripciones y las etapas de extensión de la guía
  2026-07-28.
  Ahora las prácticas recomendadas enumeran el `task` tipo de resultado de la extensión Tasks.

### Reenviar solicitudes fragmentadas a través de la nueva pasarela

- Se corrigió la pasarela TypeScript de la lección 3.17, que devolvía HTTP 500 para solicitudes fragmentadas válidas,
  eliminando el encabezado transfer-encoding entrante antes de reenviar
  su cuerpo almacenado en búfer. Ahora las pruebas entre réplicas envían solicitudes fragmentadas directamente
  a través de la pasarela de cada lenguaje, sin el registrador de pruebas.

### Parchear la dependencia que inicia procesos en los nuevos ejemplos

- Se fijó la dependencia transitiva de ambos nuevos ejemplos de TypeScript `cross-spawn` a
  la versión upstream 7.1.0 verificada, igual que en los ejemplos existentes.
  Esto corrige la [inyección de comandos en archivos por lotes de Windows](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
  y la [inyección de argumentos de Windows](https://github.com/advisories/GHSA-m6qr-m48x-3xhh)
  sin cambiar las versiones fijadas del SDK de MCP.

### Añadir ejemplos de solicitud de información de varios intercambios

- Se añadió [la lección 3.18](./03-GettingStarted/18-multi-round-trip/README.md) en
  Python, TypeScript y C#: selección de estilo no sensible con decisiones explícitas del usuario,
  estado protegido, nuevos ID de reintento y eco exacto del estado.
- Se añadieron comprobaciones de capacidades, aceptación,/rechazo,/cancelación, entrada mal formada, manipulación y caducidad,
  vinculación de argumentos de/usuario y reproducción frente a servidores y clientes de SDK reales. La vista previa es de solo lectura; la protección del estado no impone un uso único.
  Se enlazaron las nuevas lecciones de solicitud de información y de contexto explícito desde la
- nota sobre el reemplazo de Sampling
  [Los ejemplos de proveedores directos siguen siendo el reemplazo recomendado para la generación.](./03-GettingStarted/14-sampling/README.md).
  Añadir ejemplos modernos sin estado

### Se añadió

- la lección 3.17 [en Python,](./03-GettingStarted/17-stateless-core/README.md) TypeScript y C
  : descubrimiento real, metadatos de solicitud independientes,#identificadores explícitos de cesta vinculados al usuario, documentos permitidos y dos escuchas de SDK
  detrás de una pasarela de turnos rotativos.
  Se añadieron pruebas de protocolo y de cliente SDK para la continuación entre réplicas, la propiedad,
- la coherencia de encabezados, los errores de versión y las sugerencias de caché privada. El ejemplo usa
  identidades didácticas de loopback y almacenamiento compartido en proceso, no
  autenticación de producción ni persistencia distribuida.
  Parchear dependencias vulnerables de dotenv

### Se actualizaron las soluciones de cliente de modelo Python y de autenticación con ámbito desde

- a
  `python-dotenv==1.2.1` , la primera versión corregida para `1.2.2`CVE-2026-28684
  [El aviso se refiere al seguimiento de enlaces simbólicos durante la](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
  reescritura; estos `.env` ejemplos cargan archivos de entorno en lugar de llamar a las API de escritura afectadas.
  Las otras dos alertas de dotenv hacían referencia a manifiestos de la lección 3.14 eliminados en la
- capa de eliminación. GitHub ahora informa que las alertas 1602
  y 1603 se corrigieron después de que las eliminaciones/llegaran a la rama predeterminada; no se descartaron manualmente.
  Eliminar ejemplos independientes de MCP no válidos

### Se eliminó la entrada huérfana del cliente Rust: su ciclo de vida antiguo y la ruta

- inexistente a su elemento hermano se sustituyen por el
  cliente moderno de Rust
  [ejecutable](./03-GettingStarted/02-client/solution/rust/README.md).
- Se eliminaron el código de Sampling independiente de la lección 3.14, la tarea de producto y la
  comparación duplicada con el proveedor directo. Sampling sigue obsoleto incluso
  dentro de MRTR; [lo que lo reemplazó](./03-GettingStarted/14-sampling/README.md)
  enlaza a clientes de proveedores directos, generación directa y solicitud de información actual.
- Se actualizaron la navegación y la pertenencia al conjunto de ejemplos. La integridad de la continuación,
  la expiración, la solicitud/la vinculación del llamante y las comprobaciones de repetición siguen en un
  fixture de pruebas exclusivo para elicitation; no se necesita ninguna carga Sampling obsoleta.
- Se conservaron la [lección sobre qué ha cambiado](./01-CoreConcepts/mcp-2026-07-28.md),
  las lecciones de contexto explícito y generación directa del módulo 05, y las entradas
  históricas de abajo. No cambiaron las versiones de los SDK ni se añadió ningún ejemplo nuevo al plan de estudios.
- No se editaron los archivos de traducción. Las eliminaciones exactas, los enlaces de sustitución,
  los límites de validación y las fuentes de regeneración están documentados en el
  [registro de migración](./working/mcp-2026-07-28-migration.md#removal-ledger).

### Auditoría de migración de ejemplos MCP 2026-07-28

Una auditoría de todos los ejemplos según la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)
determinó que el repositorio ya usaba los SDK de destino, por lo que la migración es pequeña. El
inventario completo y los resultados se encuentran en
[el documento de trabajo/mcp-2026-07-28-migration.md](./working/mcp-2026-07-28-migration.md).

- **Servidor de laboratorios de bases de datos (`11-MCPServerHandsOnLabs/solution`)** ya no llama al
  auxiliar de registro de protocolo obsoleto del SDK. La herramienta de informes registra un
  recuento de filas saneado en stderr mediante el módulo de Python `logging` , ya que la capacidad Logging
  está obsoleta en 2026-07-28. Las pruebas de protocolo y el texto en inglés del laboratorio
  se actualizaron para reflejarlo, y ahora el conjunto de pruebas se ejecuta con las advertencias de obsolescencia
  tratadas como errores.
- **Servidor stdio de TypeScript (`03-GettingStarted/05-stdio-server/solution/typescript`)**
  La descripción del paquete ahora menciona la especificación 2026-07-28 en lugar de 2025-11-25.
  El código ya usaba el `serveStdio` punto de entrada moderno.
- No cambiaron las versiones de los SDK; las versiones fijadas existentes ya coinciden con los objetivos actuales.

## 3 de diciembre de 2026

Las entradas de esta fecha se muestran de la más reciente a la más antigua.

### Cobertura de Microsoft Foundry Toolbox (fases 1–3)

Se fusionaron el 3 de diciembre de 2026 como tres PR apiladas:
[#1335](https://github.com/microsoft/mcp-for-beginners/pull/1335) (fase 1),
[#1336](https://github.com/microsoft/mcp-for-beginners/pull/1336) (fase 2) y
[#1337](https://github.com/microsoft/mcp-for-beginners/pull/1337) (fase 3),
cada una basada en la anterior.

- **Se explicaron Foundry Toolkit, Toolbox y el puente MCP** en las lecciones 3.7 y
  5.13. Se añadieron entradas de glosario enlazadas entre sí para Foundry Toolkit, Foundry
  Toolbox y el puente MCP, lo que elevó el
  [glosario](./00-Introduction/glossary.md) a 45 términos (#1335).
- **Se añadió la lección opcional 3.16,
  [¿Qué es Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md)**,
  marcada como *Opcional: requiere la nube*. Enumera las herramientas de una toolbox con MCP
  Inspector y un cliente de Python, explica que `require_approval=always`
  no bloquea una llamada en el endpoint e incluye pasos de limpieza. Las
  pruebas sin conexión están en `03-GettingStarted/tests/python/test_toolbox.py`; no se realizaron ejecuciones en vivo
  con una toolbox real (#1336).
- **Se añadió la lección opcional 5.18,
  [Agente alojado con Foundry Toolbox](./05-AdvancedTopics/mcp-foundry-toolbox/README.md)**,
  marcada como *Opcional: requiere la nube*, y solo con ejemplos de Python y .NET. Un
  llamante pregunta al usuario antes de usar cualquier herramienta que requiera aprobación y la deniega si nadie
  puede responder. La lección también trata la fijación de versiones, la búsqueda de herramientas y
  el inicio de sesión en nombre del usuario, etiqueta las funciones Preview e incluye
  pasos de limpieza. Las pruebas de aprobación sin conexión se ejecutan en CI (con pytest para Python y un ejecutor de pruebas básicas
  de .NET); no se realizaron ejecuciones en vivo con una toolbox real
  (#1337).
- **Se incluyeron ambas lecciones como *Opcional: requiere la nube*** en el README raíz,
  la guía de estudio y las listas de lecciones de los módulos 03 y 05. Cada entrada
  indica que la lección requiere recursos de Azure (de pago). El registro de validación de ejemplos
  (`.github/samples.json`) ahora incluye el ejemplo de Python de la lección 3.16 y los proyectos .NET de
  la lección 5.18; Dependabot comprueba los paquetes NuGet en
  `05-AdvancedTopics`.
- **Validación de la rama principal:** En la `main` confirmación `8c13e61`, la
  [ejecución de validación de ejemplos](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199705659)
  superó los 31 trabajos (un trabajo de selección y 30 trabajos de proyectos de ejemplo). Estos
  incluyen las pruebas de Python del módulo 03, que cubren la lección 3.16, y los trabajos de Python y .NET
  de la lección 5.18. La
  [ejecución de CodeQL](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199704093)
  superó los seis análisis de lenguajes. Las ejecuciones de validación de ejemplos de las dos confirmaciones de fusión anteriores
  se cancelaron porque el flujo de trabajo cancela las ejecuciones en curso
  cuando llega una inserción más reciente. Las pruebas de ejemplo se ejecutan sin conexión; ninguna utilizó una
  toolbox activa, recursos de Azure ni un modelo implementado.
- No se ha probado la compatibilidad de Toolbox con MCP `2026-07-28` en este
  curso. El problema de seguimiento,
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334), se
  cerró con una nota que indica que la validación se está coordinando con el equipo de Toolbox
  . Aquí no se registra ningún resultado de pruebas de compatibilidad.
- Los cambios en el texto fuente en inglés requieren una retraducción automática, incluidos la nueva
  lección y los README de ejemplos. No se editaron las traducciones generadas
  ni las imágenes traducidas.

### Itinerario de aprendizaje para principiantes y estado actual

Fusionado en PR [#1318](https://github.com/microsoft/mcp-for-beginners/pull/1318)
a [#1332](https://github.com/microsoft/mcp-for-beginners/pull/1332), una
PR por área. En su mayoría, se trató de un cambio de documentación, aunque cuatro de las PR también
modificaron código, cuadernos o pruebas (que se indican a continuación).

- **Se reorientó el README raíz** para ofrecer un inicio rápido, objetivos de aprendizaje, un itinerario de aprendizaje de cinco etapas,
  estimaciones de nivel y duración, y los conocimientos previos esenciales.
  El material sobre el estado de mantenimiento salió del texto dirigido al alumnado y pasó a este
  registro de cambios y al [informe de remediación](./REMEDIATION_REPORT.md).
- **Se añadió un glosario** de 42 términos fundamentales en
  [`00-Introduction/glossary.md`](./00-Introduction/glossary.md) y se actualizó
  la [guía de estudio](./study_guide.md) con itinerarios de aprendizaje, incluido un
  recorrido acelerado (00, 01, 03.01, 03.02, 03.13 y luego 02) con estimaciones de duración.
- **Se revisaron los 13 módulos (00-12)** para principiantes, con objetivos,
  requisitos previos y pasos siguientes más claros. La PR de cada módulo enumera las fuentes en inglés
  modificadas.
- **Se modificaron el código y las pruebas junto con las lecciones:**
  - Las llamadas a herramientas sugeridas por el modelo ahora requieren aprobación en las soluciones de cliente LLM
    para los cinco lenguajes, y la lección MCP Apps identifica sus controles
    (#1332).
  - La solución de autenticación simple de TypeScript gestiona los archivos de tokens en un
    módulo específico e incluye pruebas de tokens (#1332).
  - Se añadió una prueba para la calculadora de Python
    (`03-GettingStarted/samples/python/test_calculator.py`, #1325) y una
    prueba de documentos del laboratorio de bases de datos
    (`11-MCPServerHandsOnLabs/solution/tests/test_documents.py`, #1329).
  - Se revisaron dos cuadernos del módulo 05 (#1323) y se actualizaron el registro de validación
    de ejemplos (`.github/samples.json`) y sus pruebas (#1332).
- **Validación de la rama principal:** En la `main` confirmación `5fea3b7`, la
  [ejecución de validación de ejemplos](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840)
  superó los 29 trabajos (un trabajo de selección y 28 trabajos de proyectos de ejemplo), y la
  [ejecución de CodeQL](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357)
  superó los seis análisis de lenguajes. Estas cifras solo corresponden a esos flujos de trabajo.
  No demuestran que se ejecuten todos los fragmentos de las lecciones ni cubren proveedores
  activos, herramientas gráficas o tecnologías de asistencia, la privacidad de los archivos de tokens en
  Windows ni el cierre de ninguna alerta de seguridad.
- Los cambios en el texto fuente en inglés requieren una retraducción automática. No se han incorporado cambios de traducción
  desde el 2 de diciembre, por lo que las copias traducidas podrían no reflejar todavía estas
  actualizaciones. No se editaron las traducciones generadas ni las imágenes traducidas.

### Migración MCP 2026-07-28, cobertura de CI y actualizaciones de dependencias

Fusionado el 3 de diciembre de 2026 en las PR
[#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) a
[#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302).

- **Se migraron las lecciones y los ejemplos propios de los módulos 00-12** a MCP
  `2026-07-28`: solicitudes sin estado, `server/discover`metadatos de solicitudes,
  `resultType`y las directrices revisadas de autorización y seguridad. Las PR de los módulos:
  PR: [#1293](https://github.com/microsoft/mcp-for-beginners/pull/1293) (00),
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
- **Se sustituyeron ejemplos obsoletos o no compatibles** (API inventadas, canales de retorno heredados
  y afirmaciones no respaldadas sobre estadísticas y cumplimiento) por ejemplos actuales ejecutables.
  Se fusionaron las actualizaciones de dependencias específicas de los módulos
- **para los módulos 02, 03, 04 y** , y
  10 ([#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278),
  [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279),
  [#1282](https://github.com/microsoft/mcp-for-beginners/pull/1282). La
  [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277))migración completa del módulo 04 en
  1301 reemplaza la actualización mínima #1282. #Se añadió cobertura de validación y actualización de ejemplos
- **en** PR
  [: un #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281)registro de ejemplos, validación nativa filtrada por rutas, detección de manifiestos y
  cobertura de Dependabot. También se añadió el
  informe de remediación [Los comandos faltantes, las salidas distintas de cero y la detección de pruebas vacía hacen que la validación falle en lugar de](./REMEDIATION_REPORT.md).
  omitirse.
  Se fusionaron las actualizaciones de documentos históricos
- **en** PR
  [Se fusionaron las actualizaciones rutinarias de dependencias #1280](https://github.com/microsoft/mcp-for-beginners/pull/1280).
- **2.1.0 en:** `@modelcontextprotocol/node` el ejemplo de autenticación DCR de CIMD
  , el padre de inicio de Spring Boot 4.2.0/y pydantic, httpx y python-dotenv (#1304)1314 a (#1313),
  Las correcciones fusionadas no demuestran que se hayan cerrado las alertas de seguridad de GitHub. (#Los responsables de mantenimiento deben confirmar el estado de las alertas, el escaneo de secretos y la configuración efectiva #1317).
- de CodeQL con acceso autorizado a la pestaña Security. Los detalles no se incluyen en este
  archivo público.
  Punto de referencia histórico y navegación de remediación
  Se marcó el

### informe de auditoría

- como punto de referencia histórico del 2 de diciembre [sin modificar sus cifras originales ni los resultados de los ejemplos.](./AUDIT_REPORT.md) Se enlazó el
  informe de remediación
- para consultar los [cambios posteriores, la cobertura de verificación actual y los obstáculos pendientes. Este](./REMEDIATION_REPORT.md) documento complementario se fusionó en la
  PR
  Se aclararon las responsabilidades del host, el cliente, el servidor y el modelo en el README raíz
  [y en la guía de estudio. Las versiones de los SDK por sí solas no demuestran conformidad. #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281).
- Se registró como histórico el primer recuento paginado de alertas de Dependabot del 3 de diciembre
  con registros devueltos, uno de ellos ya corregido
- ; no representa el estado actual de las (185
  alertas. Las correcciones abiertas no equivalen a cierres efectivos; el escaneo de secretos y los ajustes de seguridad inaccesibles) siguen sin verificarse.
  2 de diciembre de 2026
  Auditoría de validación y aclaraciones del protocolo

## Se añadió un

### informe de auditoría

- fechado con una [base de referencia de fuentes oficiales, inventario de ejemplos, resultados de comandos observados, brechas de cobertura y](./AUDIT_REPORT.md) trabajo de seguimiento priorizado. Esta es una auditoría parcial, no una autorización de seguridad
  ni una afirmación de que todos los ejemplos funcionen.
  Se corrigió el ejemplo
  MRTR, los campos obligatorios de resultado y caché,
- las eliminaciones de transporte, los requisitos de descubrimiento y las comprobaciones del emisor de la respuesta de autorización. `2026-07-28` Se aclararon la protección de integridad y la vinculación del llamante para el estado reflejado.
  Se distinguieron los ejemplos de SDK heredados conservados intencionalmente de la disponibilidad de los SDK actuales
  y se corrigieron las etiquetas de Tasks y SSE en la guía de estudio.
- Se diferenció entre los ejemplos heredados de SDK que se conservaron intencionalmente y la disponibilidad de los SDK actuales
  y se corrigieron las etiquetas Tasks y SSE de la guía de estudio.
- Se prepararon correcciones independientes de dependencias y calculadoras con alcance de módulo; su
  estado de verificación y fusión se registra en el informe de auditoría y, para la
  migración posterior, en el [informe de remediación](./REMEDIATION_REPORT.md).
- También se fusionaron el 2 de diciembre: el cliente de Python ahora sigue la
  paginación del catálogo de herramientas ([#1270](https://github.com/microsoft/mcp-for-beginners/pull/1270)),
  se corrigieron los enlaces rotos a recursos de seguridad avanzada
  ([#1271](https://github.com/microsoft/mcp-for-beginners/pull/1271)), los ejemplos de Python
  se alinearon con las versiones compatibles del SDK de MCP
  ([#1272](https://github.com/microsoft/mcp-for-beginners/pull/1272)), y
  se integraron actualizaciones rutinarias de dependencias (#1257 a #1269 y #1273 a
  #1276).
- Los cambios en el código fuente en inglés requieren una retraducción automática. No se editaron las traducciones generadas
  ni las imágenes traducidas.

## 9 de septiembre de 2026

### Alineación final con la especificación MCP 2026-07-28

Se actualizó el currículo en inglés de la guía de versión candidata y `2025-11-25`
la guía de referencia a la especificación MCP `2026-07-28` final.

- **Se actualizaron**: las referencias a la versión actual, los enlaces a la especificación, las pautas para solicitudes sin estado,
  los encabezados de Streamable HTTP `server/discover`, y el ciclo de vida de la extensión Tasks en 38 archivos de documentación en inglés.
  Se corrigió
- **Elicitation ahora usa**: , Sampling usa `elicitation/create`, y
  `sampling/createMessage`usa `InputRequiredResult.resultType` Se reemplazó
  `"input_required"`.
- **la lección inexacta sobre el estado de conversación de Root Context por una lección sobre Roots fiel al protocolo, que abarca sugerencias informativas del sistema de archivos, el flujo actual de varios intercambios, los límites de seguridad y las opciones de migración.**: Se aclaró
  que Roots, Sampling, Logging y Dynamic Client Registration están
  obsoletos en
- **, con sus reemplazos recomendados y la fecha más temprana de**: eliminación documentados.
  Se etiquetaron `2026-07-28`las muestras que aún dependen de MCP
  , HTTP+SSE,
- **intercambios de inicialización o sesiones de protocolo se conservan como ejemplos de compatibilidad heredada, en lugar de presentarse como implementaciones actuales.**: Guía de seguridad `2025-11-25`Se actualizaron las guías de seguridad independientes para usar
  autorización por solicitud y controladores explícitos del estado de la aplicación en lugar de
  los ID de sesión de protocolo eliminados. Ahora se prefieren los documentos de metadatos de ID de cliente para el registro, y DCR se documenta solo como opción de compatibilidad.
- **Material complementario**: Se actualizaron la guía de estudio, la lista de verificación para colaboradores,
  el estudio de caso de Publora y el estudio de caso de APIM. Ahora, el tutorial de APIM recomienda
  su extremo Streamable HTTP actual
  en lugar del obsoleto
- **Enlaces canónicos**: Se reemplazaron las URL retiradas y preliminares de la especificación en el código fuente Markdown en inglés por enlaces
  con versiones, conservando los
  enlaces explícitos `/mcp` a versiones heredadas cuando una muestra sigue fijada a herramientas antiguas. `/sse`.
- **Nombres de archivo estables**: Se cambió el nombre de la guía de especificación final y de dos guías de seguridad para eliminar los sufijos de versión candidata y de año; después, se actualizaron todos los
  hipervínculos en inglés para que apunten a sus rutas estables. `2026-07-28` Nueva muestra de autorización
  Se agregó un servidor de recursos MCP en
- **TypeScript**: probado,
  que compara los documentos de metadatos de ID de cliente preferidos con la alternativa obsoleta de registro dinámico de clientes. La muestra incluye detección de RFC 9728, validación de JWKS, alcances por herramienta, doce pruebas y un tutorial de configuración de Auth0.
  Alcance de la traducción
- **Solo se editaron archivos fuente en inglés; las traducciones generadas**: y las imágenes traducidas permanecen sin cambios, ya que se traducen automáticamente.
  [29 de julio de 2026 `2026-07-28` Nuevo material complementario del módulo 08: sidecars de confiabilidad y reintentos seguros](./02-Security/samples/cimd-dcr-auth/README.md)
  Se agregó una lección complementaria independiente del proveedor para herramientas MCP que producen efectos en el mundo real, alineada con la especificación
  final.
  Nuevo
- **La**: lección complementaria sobre el sidecar de confiabilidad
  usa una historia de un ticket de soporte, dos diagramas Mermaid y un flujo de decisión de reintentos para explicar claves de operación estables, admisión atómica de duplicados, conciliación, evidencia y los límites de la extensión Tasks.

## Nuevo

### Un ejercicio de inyección de fallos con Python y SQLite de biblioteca estándar

usa almacenes separados para las operaciones y los tickets a fin de demostrar una respuesta perdida después de que se confirma un efecto externo. Seis pruebas deterministas cubren la duplicación ingenua, la recuperación de reinicio con protección, los conflictos de carga útil, los resultados almacenados en caché, las reclamaciones activas y la admisión simultánea de duplicados.
Actualizado `2026-07-28` Ahora, el módulo 08 incluye un enlace a la lección complementaria, identifica el modelo de solicitudes sin estado

- **final**: , distingue la observabilidad de OpenTelemetry de la función de registro obsoleta de MCP y limita su ejemplo genérico de reintento a operaciones de solo lectura. [Opcional][reliability-sidecar]
  La lección relaciona sus conceptos portables con una implementación comunitaria etiquetada,
  sin incluir el servicio alojado ni una llamada de red como parte
  del ejercicio.
- **2 de julio de 2026**: Nueva lección: versión candidata de la especificación MCP 2026-07-28
  Se agregó información sobre la próxima
  versión candidata de la especificación MCP
  anunciada el 21 de mayo de 2026; el lanzamiento final está previsto para el 28 de julio de 2026
  , resumida a partir de la
- **publicación oficial del anuncio**: . La referencia del currículo sigue siendo la
  especificación MCP 2025-11-25 `2026-07-28` hasta que se publique la nueva versión, por lo que esto se presenta como orientación de cara al futuro, no como una reescritura de las lecciones existentes.
  Nuevo
  Una lección completa que cubre el núcleo del protocolo sin estado
- **la eliminación del**: intercambio y los nuevos
  encabezados de enrutamiento,
  metadatos de almacenamiento en caché, W3C Trace Context en

[reliability-sidecar]: ./08-BestPractices/reliability-sidecars/README.md

## , el marco formal de extensiones

### MCP Apps y la nueva extensión Tasks

, seis SEP para reforzar la autorización, la obsolescencia de Roots `2026-07-28` Sampling (Logging, y la adopción completa de JSON Schema 2020-12 para los esquemas de herramientas.)Actualizado [con avisos de previsión que enlazan con la nueva lección:](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)Nota sobre la versión del protocolo, Sampling **Roots** Logging

- **y las secciones Tasks, además de «Qué sigue»**: [Aviso sobre el refuerzo de la autorización/Aviso sobre el transporte sin estado](./01-CoreConcepts/mcp-2026-07-28.md) Aviso sobre la obsolescencia de Sampling (Aviso sobre la obsolescencia de Logging y la extensión Tasks `initialize` Aviso sobre el enrutamiento de sesiones `Mcp-Session-Id`)Nota «Mirando al futuro» en la sección de especificaciones y una nueva `Mcp-Method`/`Mcp-Name` entrada en la tabla de módulos del currículo `ttlMs`/`cacheScope` : viñeta de previsión bajo la descripción general de Core Concepts y una nota complementaria fechada `_meta`Aviso sobre el (mapa de transporte, antes del modelo de solicitudes sin estado)Aviso general del módulo sobre Root Contexts/las obsolescencias de Sampling y la extensión Tasks/Aviso sobre el refuerzo de la autorización
- **24 de junio de 2026** Nueva lección: uso de MCP en la aplicación Copilot
  - [Sección de herramientas/Se agregó una sección de herramientas.](./01-CoreConcepts/README.md)MCP en la aplicación Copilot/16 de junio de 2026/Alineación con la especificación MCP y validación de muestras/Se validó el currículo con la
  - [especificación MCP 2025-11-25/actual y los SDK oficiales más recientes; luego se corrigieron las referencias obsoletas restantes a la especificación y se confirmó que las muestras principales aún compilan y se ejecutan.](./02-Security/README.md)Correcciones de versiones de la especificación
  - [Se actualizó el contenido en inglés que aún afirmaba que una revisión anterior de la especificación era el estándar/actual/más reciente](./03-GettingStarted/06-http-streaming/README.md), y se redirigieron los enlaces a las rutas canónicas de la
  - [especificación:/Se actualizó el aviso de «Estándar actual», la introducción, el encabezado de principios básicos de seguridad, el encabezado de requisitos obligatorios, la sección de Microsoft Entra ID, los enlaces de Referencias y recursos y el aviso final de seguridad/8 referencias](./03-GettingStarted/14-sampling/README.md)a 2025-11-25
  - [Se actualizaron el enlace a la especificación en Recursos adicionales y el aviso de «Estándar actual» a 2025-11-25/Se reemplazó el enlace obsoleto/security-and-trust por la página actual de prácticas recomendadas de seguridad 2025-11-25](./05-AdvancedTopics/mcp-protocol-features/README.md)Se actualizó el enlace a la documentación oficial de Sampling a 2025-11-25
  - [Se actualizaron la referencia en presente a la «especificación MCP actual» y el enlace a la especificación en Recursos adicionales a 2025-11-25/Se conservaron intactas las notas históricas sobre la obsolescencia de SSE por motivos de precisión/Validación de muestras con los SDK actuales](./05-AdvancedTopics/mcp-transport/README.md)TypeScript/resuelto
  - [se aprobó sin errores de tipos; las API existentes](./README.md)siguen siendo válidas `1.1` Python
  - [study_guideValidado en un entorno aislado](./study_guide.md)con
  - [se aprobó y/devolvió correctamente/y las](./03-GettingStarted/11-simple-auth/README.md)herramientas `mcp-session-id` Se confirmó que todos los intervalos de versiones de las muestras
  - [se resuelven correctamente con la versión actual/sin cambios incompatibles en las API](./05-AdvancedTopics/README.md)Alineación de versiones fijadas de dependencias/cierre de brechas de versiones
  - [Se actualizaron las versiones fijadas obsoletas del SDK para que cada muestra use la versión actual de MCP, conforme a la convención de todo el repositorio:/Se actualizó/de](./05-AdvancedTopics/mcp-security/README.md)y se modificó la descripción obsoleta del paquete a

## 10-StreamliningAIWorkflows...

### lab3

- [code](./12-tooling/README.md) y
- [lab4](./12-tooling/01-copilot-app/README.md)

## code

### Se actualizó la versión exacta fijada

; se regeneraron ambos **archivos** para que los archivos de bloqueo se resuelvan con la versión actual de

#### y sigan sincronizados con los manifiestos (2025-06-18 / 2025-03-26 → 2025-11-25)

Análisis de brechas del currículo: cobertura de las funciones de la especificación más reciente *Se verificó que el currículo ya cubre todas las primitivas introducidas/o ampliadas en MCP 2025-11-25, por lo que no quedan brechas de contenido:* Sampling `modelcontextprotocol.io` Lección 03-GettingStarted
- **más 05-AdvancedTopics/Elicitation/incluido el modo URL**: Documentado en 01-CoreConcepts y 05-AdvancedTopics (Roots) Documentado en 00-Introduction, 01-CoreConcepts y 05-AdvancedTopics
- **Tasks/operaciones experimentales de larga duración/Documentado en 01-CoreConcepts y 05-AdvancedTopics**: Anotaciones de herramientas
- **: documentadas en 01-CoreConcepts y 05-AdvancedTopics/Refuerzo de seguridad y remediación de vulnerabilidades de dependencias/Se realizó una revisión de seguridad completa de todos los manifiestos de dependencias y del código fuente de las muestras; luego se remediaron todos los avisos de npm comunicados y un problema detectado en el código. Tras la remediación, los**: informes indicaron `2025-03-26` 0 vulnerabilidades
- **en todos los directorios auditados./Vulnerabilidades de dependencias de npm/transitivas**: — Corregidas
- **Se auditaron los 15/archivos/confirmados en el repositorio. Las vulnerabilidades se limitaban a dependencias transitivas incluidas por la herramienta de desarrollo MCP Inspector, el cliente de OpenAI y el SDK de MCP; todas están resueltas sin afectar las muestras:**: Preparadas (las correcciones de dependencias y calculadoras independientes con alcance de módulo; su)

#### estado de verificación y fusión se registra en el informe de auditoría y, para la

- **migración posterior, en el (informe de remediación/También se fusionaron el 2 de diciembre: el cliente de Python ahora sigue la/paginación del catálogo de herramientas/Se corrigieron los enlaces rotos a recursos de seguridad avanzada)**: `npm install` , los ejemplos de Python `@modelcontextprotocol/sdk@1.29.0`; `tsc --noEmit` se alinearon con las versiones compatibles del SDK de MCP `McpServer`/`StdioServerTransport` , y
- **se integraron actualizaciones rutinarias de dependencias (1257 a/1269 y/1273 a/Los cambios en el código fuente en inglés requieren una retraducción automática. No se editaron las traducciones generadas)**: ni las imágenes traducidas. `.venv` 9 de septiembre de 2026 `mcp[cli]` (1.27.2); `py_compile` Alineación final con la especificación MCP 2026-07-28 `FastMCP.list_tools()` Se actualizó el currículo en inglés de la guía de versión candidata y `add` la guía de referencia a la especificación MCP `subtract` final.
- Se actualizaron `@modelcontextprotocol/sdk` las referencias a la versión actual, los enlaces a la especificación, las pautas para solicitudes sin estado, (`>=1.26.0` / `^1.26.0` / `^1.27.0`) los encabezados de Streamable HTTP `1.29.0` , y el ciclo de vida de la extensión Tasks en 38 archivos de documentación en inglés.

#### Se corrigió (Elicitation ahora usa)

, Sampling usa
- **, y/usa/Se reemplazó/la lección inexacta sobre el estado de conversación de Root Context por una lección sobre Roots fiel al protocolo, que abarca sugerencias informativas del sistema de archivos, el flujo actual de varios intercambios, los límites de seguridad y las opciones de migración./Se aclaró**: que Roots, Sampling, Logging y Dynamic Client Registration están `@modelcontextprotocol/sdk` obsoletos en `^1.8.0` → `>=1.26.0` , con sus reemplazos recomendados y la fecha más temprana de `"updated for MCP 2025-06-18"` eliminación documentados. `"aligned with MCP Specification 2025-11-25"`
- **Se etiquetaron/las muestras que aún dependen de MCP/, HTTP+SSE,/weather_mcp/intercambios de inicialización o sesiones de protocolo se conservan como ejemplos de compatibilidad heredada, en lugar de presentarse como implementaciones actuales.** Guía de seguridad **Se actualizaron las guías de seguridad independientes para usar/autorización por solicitud y controladores explícitos del estado de la aplicación en lugar de/github_mcp_server/los ID de sesión de protocolo eliminados. Ahora se prefieren los documentos de metadatos de ID de cliente para el registro, y DCR se documenta solo como opción de compatibilidad.**: Material complementario `mcp==1.23.0` → `mcp>=1.26.0`Se actualizaron la guía de estudio, la lista de verificación para colaboradores, `uv.lock` el estudio de caso de Publora y el estudio de caso de APIM. Ahora, el tutorial de APIM recomienda (`uv lock`) su extremo Streamable HTTP actual `mcp 1.27.2` en lugar del obsoleto

#### Enlaces canónicos

Se reemplazaron las URL retiradas y preliminares de la especificación en el código fuente Markdown en inglés por enlaces/con versiones, conservando los
- **enlaces explícitos**: a versiones heredadas cuando una muestra sigue fijada a herramientas antiguas./Nombres de archivo estables/Se cambió el nombre de la guía de especificación final y de dos guías de seguridad para eliminar los sufijos de versión candidata y de año; después, se actualizaron todos los
- **hipervínculos en inglés para que apunten a sus rutas estables. (Nueva muestra de autorización)**: Se agregó un servidor de recursos MCP en/TypeScript
- **probado,**: que compara los documentos de metadatos de ID de cliente preferidos con la alternativa obsoleta de registro dinámico de clientes. La muestra incluye detección de RFC 9728, validación de JWKS, alcances por herramienta, doce pruebas y un tutorial de configuración de Auth0./Alcance de la traducción
- **Solo se editaron archivos fuente en inglés; las traducciones generadas (y las imágenes traducidas permanecen sin cambios, ya que se traducen automáticamente.)**: 29 de julio de 2026/Nuevo material complementario del módulo 08: sidecars de confiabilidad y reintentos seguros
- **Se agregó una lección complementaria independiente del proveedor para herramientas MCP que producen efectos en el mundo real, alineada con la especificación** (`readOnlyHint` / `destructiveHint`)final./Nuevo

### La

lección complementaria sobre el sidecar de confiabilidad `npm audit` usa una historia de un ticket de soporte, dos diagramas Mermaid y un flujo de decisión de reintentos para explicar claves de operación estables, admisión atómica de duplicados, conciliación, evidencia y los límites de la extensión Tasks. **Nuevo** Un ejercicio de inyección de fallos con Python y SQLite de biblioteca estándar

#### usa almacenes separados para las operaciones y los tickets a fin de demostrar una respuesta perdida después de que se confirma un efecto externo. Seis pruebas deterministas cubren la duplicación ingenua, la recuperación de reinicio con protección, los conflictos de carga útil, los resultados almacenados en caché, las reclamaciones activas y la admisión simultánea de duplicados. (Actualizado) Ahora, el módulo 08 incluye un enlace a la lección complementaria, identifica el modelo de solicitudes sin estado

final `package-lock.json` , distingue la observabilidad de OpenTelemetry de la función de registro obsoleta de MCP y limita su ejemplo genérico de reintento a operaciones de solo lectura.
- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/inspector** y **lab3/code/weather_mcp/inspector**: Actualizadas `@modelcontextprotocol/inspector` (`0.16.6` / `0.14.1` → `0.22.0`), lo que eliminó los `ajv`, `brace-expansion`, `diff`, `path-to-regexp` y `ws` avisos. Se añadió una entrada npm `overrides` que fuerza la versión corregida de `shell-quote@1.8.4` para eliminar el aviso crítico restante incluido en `concurrently`; se regeneraron ambos archivos de bloqueo (ahora hay 0 vulnerabilidades)
- **03-GettingStarted/samples/typescript**: `npm audit fix` actualizó la dependencia transitiva `qs` (moderada) a una versión corregida
- **03-GettingStarted/samples/javascript**: `npm audit fix` actualizó la dependencia transitiva `hono` (moderada) a una versión corregida
- **03-GettingStarted/03-llm-client/solution/typescript**: `npm audit fix` actualizó la dependencia transitiva `form-data` (alta) a una versión corregida
- **03-GettingStarted/11-simple-auth/solution/typescript**: Se generó el archivo `package-lock.json` para que el proyecto sea reproducible y auditable (0 vulnerabilidades)

#### Corrección de seguridad a nivel de código (OWASP A03: Inyección)

- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/src/server.py**: Se eliminó `shell=True` de la `open_in_vscode` herramienta. El código anterior `subprocess.run(["start", "", vscode_path, folder_path], shell=True)` permitía que los metacaracteres de shell en una ruta de carpeta fueran interpretados por `cmd.exe` (vector de inyección de comandos). Ahora inicia directamente el `Code.exe` resuelto, con la carpeta como argumento — sin shell —, lo que es funcionalmente equivalente y seguro

#### Auditoría de dependencias de Python

- Se auditaron todos los conjuntos de requisitos de Python con `pip-audit`. `05-AdvancedTopics` y `03-GettingStarted/samples/python` se informó que no había **vulnerabilidades conocidas** (sus `mcp` / `httpx` / `pydantic` / `python-dotenv` rangos se resuelven en versiones corregidas actuales)
- **09-CaseStudy/docs-mcp/solution/python/requirements.txt**: `pip-audit` marcó la dependencia transitiva **`werkzeug` 3.1.1** con tres avisos de denegación de servicio relacionados con nombres de dispositivos de Windows `safe_join` — `CVE-2025-66221`, `CVE-2026-21860`, y `CVE-2026-27199` (todos corregidos en 3.1.6). Se añadió una restricción de seguridad explícita `werkzeug>=3.1.6` para que se resuelva la versión corregida; se verificó que la restricción se resuelve correctamente con la `chainlit` / `mcp` / `semantic-kernel` pila

### Cambio de marca del producto

Se actualizó todo el contenido del plan de estudios para reflejar el cambio de marca de los productos de Microsoft:

#### Azure AI Foundry → Microsoft Foundry
- **SUPPORT.md**: Se actualizó el enlace a la comunidad de Discord
- **AGENTS.md**: Se actualizó la referencia al servidor de Discord
- **README.md**: Se actualizaron las referencias al ecosistema tecnológico
- **study_guide.md**: Se actualizaron las referencias a los casos prácticos
- **05-AdvancedTopics/README.md**: Se actualizaron el título y la descripción del módulo 5.13
- **05-AdvancedTopics/mcp-integration/README.md**: Se actualizaron el encabezado de sección y la descripción
- **05-AdvancedTopics/mcp-foundry-agent-integration/README.md**: Se actualizaron el título completo del módulo y su contenido
- **05-AdvancedTopics/mcp-security-entra/README.md**: Se actualizó el enlace de referencia cruzada
- **07-LessonsfromEarlyAdoption/README.md**: Se actualizaron las referencias a los casos prácticos
- **07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md**: Se actualizaron el encabezado de la sección 9, las insignias y las capacidades
- **08-BestPractices/README.md**: Se actualizó el enlace a la comunidad de Discord
- **09-CaseStudy/docs-mcp/solution/scenario3/README.md**: Se actualizó la referencia al canal de Discord
- **09-CaseStudy/docs-mcp/solution/python/README.md**: Se actualizó la referencia a la implementación del modelo
- **11-MCPServerHandsOnLabs/00-Introduction/README.md**: Se actualizó la tabla de servicios de IA
- **11-MCPServerHandsOnLabs/03-Setup/README.md**: Se actualizaron las referencias a recursos

#### AI Toolkit / AITK → Extensión Microsoft Foundry Toolkit para VS Code
- **README.md**: Se actualizaron las referencias principales del plan de estudios
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md**: Se actualizaron el título del módulo, la descripción general y todos los encabezados del módulo
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md**: Se actualizaron el título, los objetivos de aprendizaje, las instrucciones de configuración y los recursos
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md**: Se actualizaron el título, los objetivos de aprendizaje, la tabla de hosts MCP y las referencias cruzadas
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md**: Se actualizaron el título, las insignias, los requisitos previos y los recursos
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md**: Se actualizaron las referencias a Agent Builder y el enlace para enviar comentarios
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md**: Se actualizaron los requisitos previos y las referencias a extensiones

---

## 11 de abril de 2026

### Nueva lección, correcciones de documentación y actualizaciones de dependencias

#### Se añadió nuevo contenido al plan de estudios

**Módulo 05 - Temas avanzados**
- **Lección 5.17: Razonamiento multiagente adversarial con MCP** (`05-AdvancedTopics/mcp-adversarial-agents/README.md`): Nueva guía completa que explica el patrón de debate adversarial para sistemas multiagente
  - Diagrama de arquitectura Mermaid: dos agentes → servidor MCP compartido → transcripción del debate → juez → veredicto
  - Servidor de herramientas MCP compartido (`web_search` + `run_python`) implementado en Python y TypeScript
  - Indicaciones del sistema opuestas (A FAVOR / EN CONTRA / Juez) con requisitos explícitos para el uso de herramientas
  - Orquestador de debates en Python, TypeScript y C# que gestiona las rondas y dirige los argumentos
  - Conexión de `ClientSession` para que el orquestador realice llamadas a herramientas reales
  - Tabla de casos de uso (detección de alucinaciones, modelado de amenazas, revisión del diseño de API, verificación de datos y selección de tecnologías)
  - Consideraciones de seguridad: ejecución en un entorno aislado, validación de llamadas a herramientas, limitación de velocidad y registro de auditoría
  - Ejercicio estructurado con tres escenarios prácticos (revisión de código, decisión de arquitectura y moderación de contenido)

#### Correcciones de documentación

**Módulo 03 - Introducción**
- **05-stdio-server/README.md**: Se corrigió un ejemplo incompleto de servidor stdio de TypeScript: se añadió la instanciación de transporte que faltaba (`new StdioServerTransport()`) y `server.connect(transport)` la llamada para que coincidiera con los ejemplos de Python y .NET de la misma sección
- **14-sampling/README.md**: Se corrigió un error tipográfico: se corrigió `"Sampling is an davanced features"` → `"Sampling is an advanced feature"`

#### Actualizaciones del plan de estudios

**README.md principal**
- Se añadió la entrada 5.17 (Razonamiento multiagente adversarial con MCP) a la tabla del plan de estudios, con un enlace directo a la nueva lección

**05-AdvancedTopics/README.md**
- Se añadió la fila de la lección 5.17 a la tabla de lecciones

**study_guide.md**
- Se añadió el tema de razonamiento multiagente adversarial al mapa mental y a la descripción en prosa de Temas avanzados

#### Correcciones de código y seguridad

**Módulo 05 - Agentes adversariales (`mcp-adversarial-agents`)**
- **Corrección de seguridad: inyección de comandos**: Se reemplazó la `execSync` interpolación de shell por `execFile` + `promisify` en la herramienta de TypeScript `run_python` y se eliminó así la superficie de inyección de comandos (Ahora el código controlado por el LLM se pasa como un elemento argv literal, sin intervención del shell)
- **Conexión del bucle de herramientas MCP**: Se actualizó el orquestador de debates de Python para que use el `AsyncAnthropic` cliente (en lugar de la operación síncrona bloqueante `Anthropic`), pase un `ClientSession` directamente a cada turno del agente, obtenga las definiciones de herramientas mediante `session.list_tools()` en cada turno y distribuya los bloques `tool_use` mediante `session.call_tool()` en un bucle hasta que el modelo emita una respuesta de texto final

#### Actualizaciones de dependencias

- Se actualizó `hono` a 4.12.12 en varios paquetes (03-GettingStarted, 04-PracticalImplementation, 10-StreamliningAIWorkflows)
- Se actualizó `@hono/node-server` de 1.19.11 a 1.19.13 en paquetes de TypeScript
- Se actualizó `cryptography` de 46.0.5 a 46.0.7 en paquetes de Python (laboratorios 3 y 4 de 10-StreamliningAIWorkflows)
- Se actualizó `lodash` de 4.17.23 a 4.18.1 en el inspector de 10-StreamliningAIWorkflows

#### Traducciones

- Se sincronizaron las traducciones de más de 48 idiomas con los últimos cambios en el código fuente (actualización de i18n)

---

## 5 de febrero de 2026

### Validación en todo el repositorio y mejoras de navegación

#### Se añadió nuevo contenido al plan de estudios

**Módulo 03 - Introducción**
- **12-mcp-hosts/README.md**: Nueva guía completa para configurar hosts MCP
  - Ejemplos de configuración para Claude Desktop, VS Code, Cursor, Cline y Windsurf
  - Plantillas de configuración JSON para los principales hosts
  - Tabla comparativa de tipos de transporte (stdio, SSE/HTTP, WebSocket)
  - Solución de problemas habituales de conexión
  - Prácticas recomendadas de seguridad para la configuración del host

- **13-mcp-inspector/README.md**: Nueva guía de depuración para MCP Inspector
  - Métodos de instalación (npx, instalación global con npm, desde el código fuente)
  - Conexión a servidores mediante stdio y HTTP/SSE
  - Pruebas de flujos de trabajo de herramientas, recursos e indicaciones
  - Integración de VS Code con MCP Inspector
  - Escenarios de depuración habituales y sus soluciones

**Módulo 04 - Implementación práctica**
- **paginación/README.md**: Nueva guía de implementación de paginación
  - Patrones de paginación basados en cursores en Python, TypeScript y Java
  - Gestión de la paginación en el cliente
  - Estrategias de diseño de cursores (opacos frente a estructurados)
  - Recomendaciones para optimizar el rendimiento

**Módulo 05 - Temas avanzados**
- **mcp-protocol-features/README.md**: Nuevo análisis detallado de las funcionalidades del protocolo
  - Implementación de notificaciones de progreso
  - Patrones de cancelación de solicitudes
  - Plantillas de recursos con patrones URI
  - Gestión del ciclo de vida del servidor
  - Control del nivel de registro
  - Patrones de gestión de errores con códigos JSON-RPC

#### Correcciones de navegación (Se actualizaron más de 24 archivos)

**Archivos README de los módulos principales**
 Ahora enlazan tanto a la primera lección como al módulo siguiente

**Archivos secundarios de 02-Security**
- Los cinco documentos complementarios de seguridad ahora incluyen navegación «Qué sigue»:

**Archivos de 09-CaseStudy**
- Todos los archivos de casos prácticos ahora incluyen navegación secuencial:

**Laboratorios de 10-StreamliningAI**
Se añadió una sección «Qué sigue» a la descripción general del módulo 10 y al módulo 11

#### Correcciones de código y contenido

**Actualizaciones de SDK y dependencias**
Se corrigió la versión vacía de openai a `^4.95.0`
Se actualizó el SDK de `^1.8.0` a `>=1.26.0`
Se actualizaron las versiones fijadas de mcp a `>=1.26.0`

**Correcciones de código**
Se corrigió el modelo no válido `gpt-4o-mini` a `gpt-4.1-mini`

**Correcciones de contenido**
Se corrigió el enlace roto `READMEmd` → `README.md`, se corrigió el encabezado del plan de estudios `Module 1-3` → `Module 0-3`, se corrigió la ruta que distinguía entre mayúsculas y minúsculas
Se eliminó el contenido duplicado y dañado del caso práctico 5

**Mejoras en las orientaciones para principiantes**
Se añadieron una introducción adecuada, objetivos de aprendizaje y requisitos previos para principiantes

#### Actualizaciones del plan de estudios

**README.md principal**
- Se añadieron las entradas 3.12 (Hosts MCP), 3.13 (MCP Inspector), 4.1 (Paginación), 5.16 (Funcionalidades del protocolo) a la tabla del plan de estudios

**Archivos README de los módulos**
Se añadieron las lecciones 12 y 13 a la lista de lecciones
Se añadió una sección de guías prácticas con un enlace a la paginación
Se añadieron las lecciones 5.15 (Transporte personalizado) y 5.16 (Funcionalidades del protocolo)

**study_guide.md**
- Se actualizó el mapa mental con todos los temas nuevos: configuración de hosts MCP, MCP Inspector, estrategias de paginación y análisis detallado de las funcionalidades del protocolo

## 28 de enero de 2026

### Revisión de cumplimiento de la especificación MCP 2025-11-25

#### Ampliación de conceptos básicos (01-CoreConcepts/)
- **Nuevo primitivo del cliente: Roots**: Se añadió documentación completa sobre el primitivo Roots del cliente, que permite a los servidores comprender los límites del sistema de archivos y los permisos de acceso
- **Anotaciones de herramientas**: Se añadió documentación sobre las anotaciones de comportamiento de las herramientas (`readOnlyHint`, `destructiveHint`) para tomar mejores decisiones al ejecutar herramientas
- **Llamadas a herramientas en Sampling**: Se actualizó la documentación de Sampling para incluir `tools` y `toolChoice` parámetros para invocar herramientas controladas por el modelo durante las solicitudes de sampling
- **Elicitación en modo URL**: Se añadió documentación sobre la elicitación basada en URL para interacciones web externas iniciadas por el servidor
- **Tareas (Experimental)**: Se añadió una nueva sección que documenta la función experimental Tasks para envoltorios de ejecución duradera y recuperación diferida de resultados
- **Compatibilidad con iconos**: Se indicó que las herramientas, los recursos, las plantillas de recursos y las solicitudes ahora pueden incluir iconos como metadatos adicionales

#### Actualizaciones de la documentación
- **README.md**: Se añadió una referencia a la versión 2025-11-25 de la especificación MCP y una explicación del versionado basado en fechas
- **study_guide.md**: Se actualizó el mapa curricular para incluir Tasks y las anotaciones de herramientas en la sección Conceptos básicos; se actualizó la marca de tiempo del documento

#### Verificación del cumplimiento de la especificación
- **Versión del protocolo**: Se verificó que todas las referencias de la documentación corresponden a la versión 2025-11-25 de la especificación MCP
- **Alineación de la arquitectura**: Se confirmó la arquitectura de dos capas (Capa de datos + capa de transporte) precisión de la documentación
- **Documentación de primitivas**: Se validaron las primitivas del servidor (Recursos, solicitudes, herramientas) y primitivas del cliente (Muestreo, elicitación, registro, raíces)
- **Mecanismos de transporte**: Se verificó la precisión de la documentación de transporte STDIO y Streamable HTTP
- **Directrices de seguridad**: Se confirmó la alineación con la documentación actual de prácticas recomendadas de seguridad de MCP

#### Características clave de MCP 2025-11-25 documentadas
- **Detección de OpenID Connect**: Detección del servidor de autorización mediante OIDC
- **Documentos de metadatos de ID de cliente OAuth**: Mecanismo recomendado de registro de clientes
- **JSON Schema 2020-12**: Dialecto predeterminado para las definiciones de esquemas MCP
- **Sistema de niveles de SDK**: Se formalizaron los requisitos para la compatibilidad y el mantenimiento de funciones del SDK
- **Estructura de gobernanza**: Se formalizaron los grupos de trabajo y los grupos de interés en la gobernanza de MCP

### Actualización importante de la documentación de seguridad (02-Security/)

#### Taller de MCP Security Summit (Sherpa) Integración
- **Nuevo recurso de capacitación práctica**: Se añadió una integración completa con el [Taller de MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) en toda la documentación de seguridad
- **Cobertura de la ruta de expedición**: Se documentó la progresión completa de campamento a campamento, desde el campamento base hasta la cima
- **Alineación con OWASP**: Ahora todas las directrices de seguridad corresponden a los riesgos de la Guía de seguridad de Azure de OWASP MCP

#### Integración de OWASP MCP Top 10
- **Nueva sección**: Se añadió a la sección Security README principal una tabla de riesgos de seguridad de OWASP MCP Top 10 con mitigaciones de Azure
- **Documentación basada en riesgos**: Se actualizó mcp-security-controls-2025.md con referencias a los riesgos de OWASP MCP para cada dominio de seguridad
- **Arquitectura de referencia**: Se enlazó a la arquitectura de referencia y los patrones de implementación de la Guía de seguridad de Azure de OWASP MCP

#### Archivos de seguridad actualizados
- **README.md**: Se añadió una descripción general del taller Sherpa, una tabla de la ruta de expedición, un resumen de los riesgos de OWASP MCP Top 10 y una sección de capacitación práctica
- **mcp-security-controls-2025.md**: Se actualizó el encabezado a febrero de 2026 y se añadieron referencias a los riesgos de OWASP (MCP01-MCP08), se corrigió la inconsistencia en la versión de la especificación
- **mcp-security-best-practices-2025.md**: Se añadió una sección de recursos de Sherpa y OWASP, y se actualizó la marca de tiempo
- **mcp-best-practices.md**: Se añadió una sección de capacitación práctica con enlaces a Sherpa y OWASP
- **azure-content-safety-implementation.md**: Se añadió una referencia a OWASP MCP06, la alineación con Sherpa Camp 3 y una sección de recursos adicionales

#### Nuevos enlaces a recursos añadidos
- [Taller de MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)
- [Guía de seguridad de Azure de OWASP MCP](https://microsoft.github.io/mcp-azure-security-guide/)
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/)
- Páginas individuales de riesgos de OWASP MCP (MCP01-MCP10)

### Alineación de todo el currículo con la especificación MCP 2025-11-25

#### Módulo 03: Introducción
- **Documentación de SDK**: Se añadió Go SDK a la lista oficial de SDK; se actualizaron todas las referencias a SDK para alinearlas con la especificación MCP 2025-11-25
- **Aclaración sobre el transporte**: Se actualizaron las descripciones de transporte STDIO y HTTP Streaming con referencias explícitas a la especificación

#### Módulo 04: Implementación práctica
- **Actualizaciones de SDK**: Se añadió Go SDK; se actualizó la lista de SDK con la referencia a la versión de la especificación
- **Especificación de autorización**: Se actualizó el enlace a la especificación de autorización MCP para que apunte a la versión actual 2025-11-25

#### Módulo 05: Temas avanzados
- **Nuevas funciones**: Se añadió una nota sobre las nuevas funciones de la especificación MCP 2025-11-25 (Tasks, anotaciones de herramientas, elicitación en modo URL, raíces)
- **Recursos de seguridad**: Se añadieron enlaces a OWASP MCP Top 10 y al taller Sherpa en las referencias adicionales

#### Módulo 06: Contribuciones de la comunidad
- **Lista de SDK**: Se añadieron Swift y Rust SDK; se actualizó el enlace a la especificación a la versión 2025-11-25
- **Referencia de la especificación**: Se actualizó el enlace a la especificación MCP para que apunte directamente a la especificación

#### Módulo 07: Lecciones de la adopción temprana
- **Actualizaciones de recursos**: Se añadió el enlace a la especificación MCP 2025-11-25 y a OWASP MCP Top 10 a los recursos adicionales

#### Módulo 08: Prácticas recomendadas
- **Versión de la especificación**: Se actualizó la referencia a la especificación MCP a la versión 2025-11-25
- **Recursos de seguridad**: Se añadieron OWASP MCP Top 10 y el taller Sherpa a las referencias adicionales

#### Módulo 10: Optimización de flujos de trabajo de IA
- **Actualización de la insignia**: Se cambió la insignia de versión de MCP, de la versión del SDK (1.9.3) a la versión de la especificación (2025-11-25)
- **Enlaces a recursos**: Se actualizó el enlace a la especificación MCP; se añadió OWASP MCP Top 10

#### Módulo 11: Laboratorios prácticos de servidores MCP
- **Referencia de la especificación**: Se actualizó el enlace a la especificación MCP para que apunte a la versión 2025-11-25
- **Recursos de seguridad**: Se añadió OWASP MCP Top 10 a los recursos oficiales

## 18 de diciembre de 2025

### Actualización de la documentación de seguridad: especificación MCP 2025-11-25

#### Prácticas recomendadas de seguridad de MCP (02-Security/mcp-best-practices.md) - Actualización de la versión de la especificación
- **Actualización de la versión del protocolo**: Se actualizó para hacer referencia a la última especificación MCP 2025-11-25 (publicada el 25 de noviembre de 2025)
  - Se actualizaron todas las referencias a versiones de la especificación de 2025-06-18 a 2025-11-25
  - Se actualizaron las fechas de los documentos del 18 de agosto de 2025 al 18 de diciembre de 2025
  - Se verificó que todas las URL de la especificación apuntan a la documentación actual
- **Validación del contenido**: Validación exhaustiva de las prácticas recomendadas de seguridad frente a los estándares más recientes
  - **Soluciones de seguridad de Microsoft**: Se verificaron la terminología y los enlaces actuales de Prompt Shields (anteriormente «detección de riesgos de jailbreak»), Azure Content Safety, Microsoft Entra ID y Azure Key Vault
  - **Seguridad de OAuth 2.1**: Se confirmó la alineación con las prácticas recomendadas de seguridad de OAuth más recientes
  - **Estándares de OWASP**: Se validó que las referencias a OWASP Top 10 for LLMs siguen vigentes
  - **Servicios de Azure**: Se verificaron todos los enlaces a la documentación de Microsoft Azure y las prácticas recomendadas
- **Alineación con los estándares**: Se confirmó que todos los estándares de seguridad citados están vigentes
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
- **Cumplimiento de la especificación**: Se aseguró que todos los requisitos de seguridad obligatorios de MCP (DEBEN/NO DEBEN) estén alineados con la especificación más reciente
- **Vigencia de los recursos**: Se verificaron todos los enlaces externos a la documentación de Microsoft, los estándares de seguridad y las guías de implementación
- **Cobertura de las prácticas recomendadas**: Se confirmó una cobertura exhaustiva de la autenticación, la autorización, las amenazas específicas de la IA, la seguridad de la cadena de suministro y los patrones empresariales

## 6 de octubre de 2025

### Ampliación de la sección de introducción: uso avanzado del servidor y autenticación sencilla

#### Uso avanzado del servidor (03-GettingStarted/10-advanced)
- **Se añadió un nuevo capítulo**: Se presentó una guía completa sobre el uso avanzado de servidores MCP, que abarca tanto arquitecturas de servidor normales como de bajo nivel.
  - **Servidor normal frente a servidor de bajo nivel**: Comparación detallada y ejemplos de código en Python y TypeScript para ambos enfoques.
  - **Diseño basado en controladores**: Explicación de la administración de herramientas/recursos/y solicitudes basada en controladores para implementaciones de servidores flexibles y escalables.
  - **Patrones prácticos**: Situaciones reales en las que los patrones de servidor de bajo nivel resultan útiles para funciones y arquitecturas avanzadas.

#### Autenticación sencilla (03-GettingStarted/11-simple-auth)
- **Se añadió un nuevo capítulo**: Guía paso a paso para implementar autenticación sencilla en servidores MCP.
  - **Conceptos de autenticación**: Explicación clara de la diferencia entre autenticación y autorización, y del manejo de credenciales.
  - **Implementación de autenticación básica**: Patrones de autenticación basados en middleware en Python (Starlette) y TypeScript (Express), con ejemplos de código.
  - **Progresión hacia la seguridad avanzada**: Orientación para comenzar con la autenticación sencilla y avanzar a OAuth 2.1 y RBAC, con referencias a módulos de seguridad avanzada.

Estas incorporaciones proporcionan orientación práctica y directa para crear implementaciones de servidores MCP más sólidas, seguras y flexibles, y conectan los conceptos fundamentales con patrones avanzados de producción.

## 29 de septiembre de 2025

### Laboratorios de integración de bases de datos para servidores MCP: itinerario de aprendizaje práctico completo

#### 11-MCPServerHandsOnLabs: nuevo currículo completo de integración de bases de datos
- **Itinerario de aprendizaje completo de 13 laboratorios**: Se añadió un currículo práctico completo para crear servidores MCP listos para producción con integración de bases de datos PostgreSQL
  - **Implementación en el mundo real**: Caso de uso de análisis de Zava Retail que demuestra patrones de nivel empresarial
  - **Progresión de aprendizaje estructurada**:
    - **Laboratorios 00-03: Fundamentos** - Introducción, arquitectura básica, seguridad y multitenencia, configuración del entorno
    - **Laboratorios 04-06: Desarrollo del servidor MCP** - Diseño de bases de datos y esquemas, implementación del servidor MCP, desarrollo de herramientas  
    - **Laboratorios 07-09: Funciones avanzadas** - Integración de búsqueda semántica, pruebas y depuración, integración con VS Code
    - **Laboratorios 10-12: Producción y prácticas recomendadas** - Estrategias de implementación, supervisión y observabilidad, prácticas recomendadas y optimización
  - **Tecnologías empresariales**: Framework FastMCP, PostgreSQL con pgvector, Azure OpenAI embeddings, Azure Container Apps, Application Insights
  - **Funciones avanzadas**: Seguridad a nivel de fila (RLS), búsqueda semántica, acceso a datos multiinquilino, incrustaciones vectoriales, supervisión en tiempo real

#### Estandarización de la terminología: conversión de módulos a laboratorios
- **Actualización exhaustiva de la documentación**: Se actualizaron sistemáticamente todos los archivos README de 11-MCPServerHandsOnLabs para utilizar la terminología «Laboratorio» en lugar de «Módulo»
  - **Encabezados de sección**: Se cambió «Qué abarca este módulo» por «Qué abarca este laboratorio» en los 13 laboratorios
  - **Descripción del contenido**: Se cambió «Este módulo proporciona...» por «Este laboratorio proporciona...» en toda la documentación
  - **Objetivos de aprendizaje**: Se cambió «Al terminar este módulo...» por «Al terminar este laboratorio...» 
  - **Enlaces de navegación**: Se convirtieron todas las referencias «Módulo XX:» en «Laboratorio XX:» en las referencias cruzadas y la navegación
  - **Seguimiento de la finalización**: Se cambió «Después de completar este módulo...» por «Después de completar este laboratorio...»
  - **Se conservaron las referencias técnicas**: Se mantuvieron las referencias a módulos de Python en los archivos de configuración (p. ej., `"module": "mcp_server.main"`)

#### Mejora de la guía de estudio (study_guide.md)
- **Mapa visual del currículo**: Se añadió una nueva sección «11. Laboratorios de integración de bases de datos» con una visualización completa de la estructura de los laboratorios
- **Estructura del repositorio**: Se actualizó de diez a once secciones principales, con una descripción detallada de 11-MCPServerHandsOnLabs
- **Orientación sobre el itinerario de aprendizaje**: Se mejoraron las instrucciones de navegación para abarcar las secciones 00-11
- **Cobertura tecnológica**: Se añadieron detalles sobre la integración de FastMCP, PostgreSQL y los servicios de Azure
- **Resultados del aprendizaje**: Se hizo hincapié en el desarrollo de servidores listos para producción, los patrones de integración de bases de datos y la seguridad empresarial

#### Mejora de la estructura del README principal
- **Terminología basada en laboratorios**: Se actualizó el README.md principal de 11-MCPServerHandsOnLabs para utilizar de forma coherente la estructura de «Laboratorio»
- **Organización del itinerario de aprendizaje**: Progresión clara desde los conceptos fundamentales, pasando por la implementación avanzada, hasta la implementación en producción
- **Enfoque en el mundo real**: Énfasis en el aprendizaje práctico y directo con patrones y tecnologías de nivel empresarial

### Mejoras en la calidad y coherencia de la documentación
- **Énfasis en el aprendizaje práctico**: Se reforzó en toda la documentación el enfoque práctico basado en laboratorios
- **Enfoque en patrones empresariales**: Se destacaron las implementaciones listas para producción y las consideraciones de seguridad empresarial
- **Integración tecnológica**: Cobertura exhaustiva de los servicios modernos de Azure y los patrones de integración de IA
- **Progresión de aprendizaje**: Itinerario claro y estructurado desde los conceptos básicos hasta la implementación en producción

## 26 de septiembre de 2025

### Mejora de los casos prácticos: integración con GitHub MCP Registry

#### Casos prácticos (09-CaseStudy/) - Enfoque en el desarrollo del ecosistema
- **README.md**: Ampliación importante con un caso práctico completo de GitHub MCP Registry
  - **Caso práctico de GitHub MCP Registry**: Nuevo caso práctico completo que examina el lanzamiento de GitHub MCP Registry en septiembre de 2025
    - **Análisis del problema**: Examen detallado de los desafíos de descubrimiento e implementación de servidores MCP fragmentados
    - **Arquitectura de la solución**: Enfoque de registro centralizado de GitHub con instalación en VS Code con un solo clic
    - **Impacto empresarial**: Mejoras cuantificables en la incorporación y la productividad de desarrolladores
    - **Valor estratégico**: Énfasis en la implementación de agentes modulares y la interoperabilidad entre herramientas
    - **Desarrollo del ecosistema**: Posicionamiento como plataforma fundamental para la integración agéntica
  - **Estructura mejorada de los casos prácticos**: Se actualizaron los siete casos prácticos con formato coherente y descripciones completas
    - Agentes de viajes de Azure AI: énfasis en la orquestación multiagente
    - Integración con Azure DevOps: enfoque en la automatización de flujos de trabajo
    - Recuperación de documentación en tiempo real: implementación de cliente de consola Python
    - Generador interactivo de planes de estudio: aplicación web conversacional de Chainlit
    - In-Editor Documentation: VS Code and GitHub Copilot integration
    - Azure API Management: Enterprise API integration patterns
    - GitHub MCP Registry: Ecosystem development and community platform
  - **Conclusión exhaustiva**: Sección de conclusión reescrita que destaca siete casos prácticos que abarcan múltiples dimensiones de implementación de MCP
    - Integración empresarial, orquestación multiagente, productividad de desarrolladores
    - Desarrollo del ecosistema, categorización de aplicaciones educativas
    - Perspectivas mejoradas sobre patrones arquitectónicos, estrategias de implementación y prácticas recomendadas
    - Énfasis en MCP como protocolo maduro y listo para producción

#### Actualizaciones de la guía de estudio (study_guide.md)
- **Mapa visual del currículo**: Mapa mental actualizado para incluir GitHub MCP Registry en la sección de casos prácticos
- **Descripción de los casos prácticos**: Se pasó de descripciones genéricas a un desglose detallado de siete casos prácticos exhaustivos
- **Estructura del repositorio**: Sección 10 actualizada para reflejar la cobertura exhaustiva de casos prácticos con detalles específicos de implementación
- **Integración del registro de cambios**: Se añadió una entrada del 26 de septiembre de 2025 que documenta la incorporación de GitHub MCP Registry y las mejoras de los casos prácticos
- **Actualizaciones de fechas**: Se actualizó la marca de tiempo del pie de página para reflejar la revisión más reciente (26 de septiembre de 2025)

### Mejoras en la calidad de la documentación
- **Mejora de la coherencia**: Se estandarizaron el formato y la estructura de los casos prácticos en los siete ejemplos
- **Cobertura exhaustiva**: Los casos prácticos ahora abarcan escenarios empresariales, de productividad para desarrolladores y de desarrollo del ecosistema
- **Posicionamiento estratégico**: Mayor énfasis en MCP como plataforma fundamental para implementar sistemas agénticos
- **Integración de recursos**: Se actualizaron los recursos adicionales para incluir el enlace a GitHub MCP Registry

## 15 de septiembre de 2025

### Ampliación de temas avanzados: transportes personalizados e ingeniería de contexto

#### Transportes personalizados de MCP (05-AdvancedTopics/mcp-transport/) - Nueva guía avanzada de implementación
- **README.md**: Guía completa de implementación de mecanismos de transporte personalizados de MCP
  - **Transporte de Azure Event Grid**: Implementación integral de transporte sin servidor basado en eventos
    - Ejemplos en C#, TypeScript y Python con integración de Azure Functions
    - Patrones de arquitectura basada en eventos para soluciones MCP escalables
    - Receptores de webhook y gestión de mensajes basada en inserción
  - **Transporte de Azure Event Hubs**: Implementación de transporte de streaming de alto rendimiento
    - Capacidades de streaming en tiempo real para escenarios de baja latencia
    - Estrategias de particionamiento y gestión de puntos de control
    - Lotes de mensajes y optimización del rendimiento
  - **Patrones de integración empresarial**: Ejemplos de arquitectura listos para producción
    - Procesamiento distribuido de MCP en varias instancias de Azure Functions
    - Arquitecturas de transporte híbridas que combinan varios tipos de transporte
    - Estrategias de durabilidad, fiabilidad y gestión de errores de mensajes
  - **Seguridad y supervisión**: Integración con Azure Key Vault y patrones de observabilidad
    - Autenticación mediante identidad administrada y acceso con privilegios mínimos
    - Telemetría de Application Insights y supervisión del rendimiento
    - Disyuntores y patrones de tolerancia a errores
  - **Marcos de pruebas**: Estrategias de pruebas exhaustivas para transportes personalizados
    - Pruebas unitarias con dobles de prueba y marcos de simulación
    - Pruebas de integración con Azure Test Containers
    - Consideraciones sobre las pruebas de rendimiento y carga

#### Ingeniería de contexto (05-AdvancedTopics/mcp-contextengineering/) - Disciplina emergente de IA
- **README.md**: Exploración exhaustiva de la ingeniería de contexto como campo emergente
  - **Principios fundamentales**: Intercambio completo de contexto, conocimiento para decidir acciones y gestión de la ventana de contexto
  - **Alineación con el protocolo MCP**: Cómo el diseño de MCP aborda los desafíos de la ingeniería de contexto
    - Limitaciones de la ventana de contexto y estrategias de carga progresiva
    - Determinación de relevancia y recuperación dinámica de contexto
    - Gestión de contexto multimodal y consideraciones de seguridad
  - **Enfoques de implementación**: Arquitecturas de un solo hilo frente a arquitecturas multiagente
    - Técnicas de fragmentación y priorización del contexto
    - Estrategias de carga progresiva y compresión de contexto
    - Enfoques de contexto por capas y optimización de la recuperación
  - **Marco de medición**: Métricas emergentes para evaluar la eficacia del contexto
    - Consideraciones sobre eficiencia de entrada, rendimiento, calidad y experiencia del usuario
    - Enfoques experimentales para optimizar el contexto
    - Análisis de fallos y metodologías de mejora

#### Actualizaciones de navegación del currículo (README.md)
- **Estructura mejorada de los módulos**: Tabla del currículo actualizada para incluir los nuevos temas avanzados
  - Se añadió Ingeniería de contexto (5.14) y Transporte personalizado (5.15) entradas
  - Formato coherente y enlaces de navegación en todos los módulos
  - Descripciones actualizadas para reflejar el alcance actual del contenido

### Mejoras en la estructura de directorios
- **Estandarización de nombres**: Se cambió el nombre de "mcp transport" a "mcp-transport" para mantener la coherencia con las demás carpetas de temas avanzados
- **Organización del contenido**: Todas las carpetas de 05-AdvancedTopics siguen ahora un patrón de nombres coherente (mcp-[topic])

### Mejoras en la calidad de la documentación
- **Alineación con la especificación MCP**: Todo el contenido nuevo hace referencia a la especificación MCP vigente, 2025-06-18
- **Ejemplos multilingües**: Ejemplos de código exhaustivos en C#, TypeScript y Python
- **Enfoque empresarial**: Patrones listos para producción e integración con la nube de Azure en todo el contenido
- **Documentación visual**: Diagramas Mermaid para visualizar arquitecturas y flujos

## 18 de agosto de 2025

### Actualización exhaustiva de la documentación: estándares MCP 2025-06-18

#### Prácticas recomendadas de seguridad de MCP (02-Security/) - Modernización completa
- **MCP-SECURITY-BEST-PRACTICES-2025.md**: Reescritura completa alineada con la especificación MCP 2025-06-18
  - **Requisitos obligatorios**: Se añadieron requisitos explícitos MUST/MUST NOT de la especificación oficial, con indicadores visuales claros
  - **12 prácticas de seguridad fundamentales**: Se reorganizó la lista de 15 elementos en dominios de seguridad exhaustivos
    - Seguridad de tokens y autenticación con integración de proveedores de identidad externos
    - Gestión de sesiones y seguridad de transporte con requisitos criptográficos
    - Protección contra amenazas específicas de IA con integración de Microsoft Prompt Shields
    - Control de acceso y permisos según el principio de privilegios mínimos
    - Seguridad de contenido y supervisión con integración de Azure Content Safety
    - Seguridad de la cadena de suministro con verificación exhaustiva de componentes
    - Seguridad de OAuth y prevención del delegado confuso con implementación de PKCE
    - Respuesta y recuperación ante incidentes con capacidades automatizadas
    - Cumplimiento y gobernanza con alineación normativa
    - Controles de seguridad avanzados con arquitectura de confianza cero
    - Integración con el ecosistema de seguridad de Microsoft mediante soluciones exhaustivas
    - Evolución continua de la seguridad con prácticas adaptativas
  - **Soluciones de seguridad de Microsoft**: Orientación mejorada para la integración de Prompt Shields, Azure Content Safety, Entra ID y GitHub Advanced Security
  - **Recursos de implementación**: Enlaces a recursos exhaustivos organizados por documentación oficial de MCP, soluciones de seguridad de Microsoft, estándares de seguridad y guías de implementación

#### Controles de seguridad avanzados (02-Security/) - Implementación empresarial
- **MCP-SECURITY-CONTROLS-2025.md**: Revisión completa con un marco de seguridad de nivel empresarial
  - **9 dominios de seguridad exhaustivos**: Ampliación de controles básicos a un marco empresarial detallado
    - Autenticación y autorización avanzadas con integración de Microsoft Entra ID
    - Seguridad de tokens y controles contra la retransmisión con validación exhaustiva
    - Controles de seguridad de sesiones con prevención del secuestro
    - Controles de seguridad específicos de IA para prevenir la inyección de instrucciones y el envenenamiento de herramientas
    - Prevención de ataques de delegado confuso con seguridad para proxies de OAuth
    - Seguridad de ejecución de herramientas con aislamiento en espacios aislados
    - Controles de seguridad de la cadena de suministro con verificación de dependencias
    - Controles de supervisión y detección con integración de SIEM
    - Respuesta y recuperación ante incidentes con capacidades automatizadas
  - **Ejemplos de implementación**: Se añadieron bloques detallados de configuración YAML y ejemplos de código
  - **Integración con soluciones de Microsoft**: Cobertura exhaustiva de los servicios de seguridad de Azure, GitHub Advanced Security y la gestión de identidades empresariales

#### Seguridad de temas avanzados (05-AdvancedTopics/mcp-security/) - Implementación lista para producción
- **README.md**: Reescritura completa para la implementación de seguridad empresarial
  - **Alineación con la especificación vigente**: Actualización a la especificación MCP 2025-06-18 con requisitos de seguridad obligatorios
  - **Autenticación mejorada**: Integración de Microsoft Entra ID con ejemplos exhaustivos de .NET y Java Spring Security
  - **Integración de seguridad de IA**: Implementación de Microsoft Prompt Shields y Azure Content Safety con ejemplos detallados en Python
  - **Mitigación avanzada de amenazas**: Ejemplos de implementación exhaustivos para
    - la prevención de ataques de delegado confuso mediante PKCE y la validación del consentimiento del usuario
    - la prevención de la retransmisión de tokens mediante validación de audiencia y gestión segura de tokens
    - la prevención del secuestro de sesiones mediante vinculación criptográfica y análisis del comportamiento
  - **Integración de seguridad empresarial**: Supervisión de Azure Application Insights, canalizaciones de detección de amenazas y seguridad de la cadena de suministro
  - **Lista de comprobación de implementación**: Distinción clara entre controles de seguridad obligatorios y recomendados, con las ventajas del ecosistema de seguridad de Microsoft

### Calidad de la documentación y alineación con los estándares
- **Referencias a la especificación**: Se actualizaron todas las referencias a la especificación MCP vigente, 2025-06-18
- **Ecosistema de seguridad de Microsoft**: Orientación de integración mejorada en toda la documentación de seguridad
- **Implementación práctica**: Se añadieron ejemplos detallados de código en .NET, Java y Python con patrones empresariales
- **Organización de recursos**: Categorización exhaustiva de documentación oficial, estándares de seguridad y guías de implementación
- **Indicadores visuales**: Marcado claro de los requisitos obligatorios frente a las prácticas recomendadas


#### Conceptos fundamentales (01-CoreConcepts/) - Modernización completa
- **Actualización de la versión del protocolo**: Se actualizó la referencia a la especificación MCP vigente, 2025-06-18, con versionado basado en fechas (formato YYYY-MM-DD)
- **Perfeccionamiento de la arquitectura**: Descripciones mejoradas de Hosts, Clients y Servers para reflejar los patrones actuales de arquitectura de MCP
  - Ahora se define claramente Hosts como aplicaciones de IA que coordinan varias conexiones de clientes MCP
  - Clients se describen como conectores de protocolo que mantienen relaciones uno a uno con los servidores
  - Se amplió la descripción de Servers para incluir escenarios de implementación local y remota
- **Reestructuración de primitivas**: Revisión completa de las primitivas de servidor y cliente
  - Primitivas del servidor: Resources (fuentes de datos), Prompts (plantillas), Tools (funciones ejecutables) con explicaciones y ejemplos detallados
  - Primitivas del cliente: Sampling (completaciones de LLM), Elicitation (entrada del usuario), Logging (depuración/supervisión)
  - Actualizado con los patrones actuales de descubrimiento (`*/list`), recuperación (`*/get`)y ejecución (`*/call`) de métodos
- **Arquitectura del protocolo**: Se introdujo un modelo de arquitectura de dos capas
  - Capa de datos: base JSON-RPC 2.0 con gestión del ciclo de vida y primitivas
  - Capa de transporte: STDIO (local) y Streamable HTTP con SSE (remoto) mecanismos de transporte
- **Marco de seguridad**: Principios de seguridad exhaustivos que incluyen consentimiento explícito del usuario, protección de la privacidad de los datos, seguridad en la ejecución de herramientas y seguridad de la capa de transporte
- **Patrones de comunicación**: Se actualizaron los mensajes del protocolo para mostrar los flujos de inicialización, descubrimiento, ejecución y notificación
- **Ejemplos de código**: Ejemplos multilingües renovados (.NET, Java, Python, JavaScript) para reflejar los patrones actuales de los SDK de MCP

#### Seguridad (02-Security/) - Revisión exhaustiva de la seguridad  
- **Alineación con los estándares**: Alineación completa con los requisitos de seguridad de la especificación MCP 2025-06-18
- **Evolución de la autenticación**: Se documentó la evolución desde servidores OAuth personalizados hasta la delegación a proveedores de identidad externos (Microsoft Entra ID)
- **Análisis de amenazas específicas de IA**: Cobertura ampliada de vectores de ataque modernos contra la IA
  - Escenarios detallados de ataques de inyección de instrucciones con ejemplos del mundo real
  - Mecanismos de envenenamiento de herramientas y patrones de ataque de «rug pull»
  - Envenenamiento de la ventana de contexto y ataques de confusión del modelo
- **Soluciones de seguridad de IA de Microsoft**: Cobertura exhaustiva del ecosistema de seguridad de Microsoft
  - AI Prompt Shields con técnicas avanzadas de detección, señalización y delimitación
  - Patrones de integración de Azure Content Safety
  - GitHub Advanced Security para la protección de la cadena de suministro
- **Mitigación avanzada de amenazas**: Controles de seguridad detallados para
  - el secuestro de sesiones, con escenarios de ataque específicos de MCP y requisitos criptográficos para los identificadores de sesión
  - los problemas de delegado confuso en escenarios de proxy de MCP, con requisitos explícitos de consentimiento
  - las vulnerabilidades de retransmisión de tokens, con controles de validación obligatorios
- **Seguridad de la cadena de suministro**: Cobertura ampliada de la cadena de suministro de IA, incluidos modelos fundacionales, servicios de incrustaciones, proveedores de contexto y API de terceros
- **Seguridad fundamental**: Integración mejorada con patrones de seguridad empresarial, incluida la arquitectura de confianza cero y el ecosistema de seguridad de Microsoft
- **Organización de recursos**: Enlaces a recursos exhaustivos categorizados por tipo (Documentación oficial, estándares, investigación, soluciones de Microsoft y guías de implementación)

### Mejoras en la calidad de la documentación
- **Objetivos de aprendizaje estructurados**: Objetivos de aprendizaje mejorados con resultados específicos y prácticos 
- **Referencias cruzadas**: Se añadieron enlaces entre temas relacionados de seguridad y conceptos fundamentales
- **Información actualizada**: Se actualizaron todas las referencias de fechas y los enlaces a especificaciones para ajustarlos a los estándares vigentes
- **Orientación para la implementación**: Se añadieron pautas de implementación específicas y prácticas en ambas secciones

## 16 de julio de 2025

### Mejoras del README y la navegación
- Se rediseñó por completo la navegación del currículo en README.md
- Se reemplazaron las etiquetas `<details>` por un formato más accesible basado en tablas
- Se crearon opciones de diseño alternativas en la nueva carpeta «alternative_layouts»
- Se añadieron ejemplos de navegación con tarjetas, pestañas y acordeones
- Se actualizó la sección de estructura del repositorio para incluir todos los archivos más recientes
- Se mejoró la sección «Cómo usar este currículo» con recomendaciones claras
- Se actualizaron los enlaces a la especificación MCP para que apunten a las URL correctas
- Se añadió la sección de Ingeniería de contexto (5.14) a la estructura del currículo

### Actualizaciones de la guía de estudio
- Se revisó por completo la guía de estudio para alinearla con la estructura actual del repositorio
- Se añadieron secciones nuevas sobre clientes y herramientas MCP, y servidores MCP populares
- Se actualizó el mapa visual del currículo para reflejar con precisión todos los temas
- Se mejoraron las descripciones de los temas avanzados para abarcar todas las áreas especializadas
- Se actualizó la sección de casos prácticos para reflejar los ejemplos reales
- Se añadió este registro de cambios exhaustivo

### Contribuciones de la comunidad (06-CommunityContributions/)
- Se añadió información detallada sobre servidores MCP para la generación de imágenes
- Se añadió una sección exhaustiva sobre el uso de Claude en VSCode
- Se añadieron instrucciones de configuración y uso del cliente de terminal Cline
- Se actualizó la sección de clientes MCP para incluir todas las opciones de cliente populares
- Se mejoraron los ejemplos de contribuciones con muestras de código más precisas

### Temas avanzados (05-AdvancedTopics/)
- Se organizaron todas las carpetas de temas especializados con nombres coherentes
- Se añadieron materiales y ejemplos de ingeniería de contexto
- Se añadió documentación sobre la integración de agentes de Foundry
- Se mejoró la documentación de integración de seguridad de Entra ID

## 11 de junio de 2025

### Creación inicial
- Se publicó la primera versión del currículo MCP for Beginners
- Se creó la estructura básica para las 10 secciones principales
- Se implementó el mapa visual del currículo para facilitar la navegación
- Se añadieron proyectos de ejemplo iniciales en varios lenguajes de programación

### Primeros pasos (03-GettingStarted/)
- Se crearon los primeros ejemplos de implementación de servidores
- Se añadió orientación para desarrollar clientes
- Se incluyeron instrucciones para integrar clientes de LLM
- Se añadió documentación sobre la integración con VS Code
- Se implementaron eventos enviados por el servidor (SSE) de ejemplo

### Conceptos básicos (01-CoreConcepts/)
- Se añadió una explicación detallada de la arquitectura cliente-servidor
- Se creó documentación sobre los componentes clave del protocolo
- Se documentaron los patrones de mensajería en MCP

## 23 de mayo de 2025

### Estructura del repositorio
- Se inicializó el repositorio con una estructura básica de carpetas
- Se crearon archivos README para cada sección principal
- Se configuró la infraestructura de traducción
- Se añadieron recursos de imagen y diagramas

### Documentación
- Se creó el README.md inicial con una descripción general del currículo
- Se añadió CODE_OF_CONDUCT.md y SECURITY.md
- Se configuró SUPPORT.md con orientación para obtener ayuda
- Se creó una estructura preliminar para la guía de estudio

## 15 de abril de 2025

### Planificación y estructura
- Planificación inicial del currículo MCP for Beginners
- Se definieron los objetivos de aprendizaje y el público destinatario
- Se describió la estructura del currículo, organizada en 10 secciones
- Se desarrolló el marco conceptual para los ejemplos y estudios de caso
- Se crearon ejemplos prototipo iniciales para los conceptos clave

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->