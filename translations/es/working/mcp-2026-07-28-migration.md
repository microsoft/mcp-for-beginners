# Inventario de migración de MCP 2026-07-28

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Fecha del inventario:** 2026-12-04.
**Línea de base:** `752147d06c4577ba597d187625e29159ffa7b783`.
**Estado:** inventario con migración de la capa 1, eliminación de la capa 2 y resultados de muestras de la capa 3;
no es un certificado de finalización de todo el repositorio.
Los resultados de la capa 1 (migración) están registrados en
[Resultados de la capa 1](#layer-1-outcomes-migration-pr). Las eliminaciones reales están registradas
en el [registro de eliminaciones](#removal-ledger) y en
[Resultados de la capa 2](#layer-2-outcomes-removal-pr). Los nuevos ejemplos ejecutables y
las brechas restantes están registrados en [Resultados de la capa 3](#layer-3-outcomes-feature-pr).

## Alcance y metodología

Antes de editar cualquier archivo del repositorio, se enumeraron las 13,887 rutas rastreadas.
Se buscaron en los archivos de texto, incluidas todas las traducciones rastreadas, los patrones correspondientes a la versión solicitada,
el ciclo de vida, Roots, Sampling, Logging, transporte, Tasks y progreso.
Los manifiestos de dependencias se inventariaron independientemente de las coincidencias de palabras clave.
El inventario encontró 77 manifiestos, 160 entradas Markdown en inglés de README o módulos de lecciones/muestras,
156 archivos en inglés que coinciden con términos del protocolo antiguos o nuevos y
2,896 archivos traducidos coincidentes en 55 directorios de idiomas.
Estas son cantidades de archivos, no cantidades de muestras defectuosas.

Las búsquedas incluyeron `2025-11-25`, `protocolVersion`, `MCP-Protocol-Version`,
`initialize`, `notifications/initialized`, `Mcp-Session-Id`, almacenes de sesiones,
enrutamiento persistente, `roots/list`, `list_roots`, `listRoots`, devoluciones de llamada de roots/notificaciones de cambios
, `sampling/createMessage`, `create_message`, `createMessage`,
`sampling_callback`, `logging/setLevel`, `set_logging_level`,
`ctx.log/debug/info/warning/error`, `send_log_message`, `notifications/message`,
`ping`, `send_ping`, suscripciones a recursos, `Last-Event-ID`, `tasks/result`,
`tasks/list`, `-32002` y progreso de cliente a servidor.
El conjunto de extensiones también incluyó cuadernos, scripts, manifiestos y archivos de bloqueo.

La mayoría de las muestras ya se migraron en cambios anteriores. La coincidencia de una palabra no
demuestra que haya un comportamiento heredado en el protocolo. Por ejemplo, las pruebas negativas comprueban que un encabezado eliminado
esté ausente; la lección de Apps tiene una herramienta ordinaria llamada `ping`; y Java
usa `initialize` para un generador de claves. Ninguno es una señal de actividad del protocolo.

## Fuentes autorizadas y diferencias con la solicitud

Leído antes de clasificar las muestras:

- [Registro de cambios final](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Registro de funciones obsoletas](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Artículo del candidato a versión](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)
- [Obsolescencias del SDK de Python](https://py.sdk.modelcontextprotocol.io/deprecated/)
- [Lección de migración existente](../01-CoreConcepts/mcp-2026-07-28.md)
- [Reglas finales de versionado](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Reglas finales de MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Extensión Tasks](https://modelcontextprotocol.io/extensions/tasks)

| Grupo de funciones solicitadas | Estado verificado y consecuencia para la implementación |
| --- | --- |
| Negociación inicial, encabezado de sesión del protocolo, señal de actividad del protocolo | Eliminados del núcleo moderno; conservar las pruebas negativas y la documentación de compatibilidad intencional, no el uso activo recomendado. |
| Capacidades Roots, Sampling, Logging | Obsoletas, no eliminadas; la primera eliminación permitida es en una revisión el 2027-07-28 o después. No introducirlas en ejemplos nuevos. |
| Reemplazo de Sampling | El registro normativo recomienda las API directas del proveedor. MRTR cambia la entrega de la carga útil de Sampling, que sigue obsoleta; no convierte Sampling en una función activa y no obsoleta. Preferir los ejemplos existentes con proveedores directos. |
| Elicitation | Usar MRTR. Los valores finales de `inputRequests` contienen `method` y `params`; no copiar la estructura obsoleta `type`/`schema` del artículo del candidato a versión. |
| Reemplazo de Roots | Usar argumentos explícitos de herramientas, URI de recursos o configuración del servidor. Una solicitud de Roots integrada es una opción de compatibilidad, no el diseño nuevo preferido. |
| Metadatos de solicitud | La versión del protocolo y las capacidades del cliente son obligatorias; la identidad del cliente es SHOULD, no MUST. Enviar la identidad en estos ejemplos. No es autenticación. |
| Descubrimiento y enrutamiento HTTP | Implementar el descubrimiento; reflejar el método y la versión del protocolo en los encabezados HTTP. `Mcp-Name` se aplica a operaciones con nombre, no indiscriminadamente a cada RPC. |
| Resultados e indicaciones de caché | Los resultados ordinarios del núcleo usan `complete`; MRTR usa `input_required`. Los resultados completados y almacenables en caché de descubrimiento/listado/lectura requieren `ttlMs` y `cacheScope`; no todos los resultados se pueden almacenar en caché. |
| Tasks | La extensión introduce `resultType: "task"`. Conservarlo en vez de forzar que cada respuesta sea `complete`. Usar get/update/cancel; las operaciones eliminadas de listado/resultados no son reemplazos. |
| Notificaciones y transmisión en continuo | Usar suscripciones a respuestas POST con consentimiento previo para los cambios. El progreso va del servidor al cliente y está asociado a una solicitud. No hay GET independiente ni reproducción/reanudación de eventos. |
| Registros | Preferir el registro del lenguaje en stderr y OpenTelemetry. El registro protocolario por solicitud sigue siendo un comportamiento de compatibilidad obsoleto, no un nuevo ejemplo de observabilidad. |
| Autorización y esquemas | Validar un emisor presente antes de canjear el código; vincular las credenciales al emisor; preferir CIMD/registro previo a DCR. Usar compatibilidad real con JSON Schema 2020-12, incluidas referencias locales y validación acotada. |
| Auditoría literal de cero coincidencias | Incompatible con las traducciones conservadas, el informe/las indicaciones históricas de migración requeridos, las pruebas negativas y las cargas útiles de compatibilidad integradas válidas. Informar las coincidencias sin procesar y clasificar cada excepción; no eliminar pruebas útiles ni reescribir la historia para fabricar un cero. |

La afirmación del registro de funciones obsoletas de que no se han eliminado funciones *según
la política del ciclo de vida* no invalida las eliminaciones incompatibles del registro de cambios.
Rige la especificación final, no el artículo histórico del candidato a versión.

## Compatibilidad con los SDK

Se consultaron las notas de la versión en lugar de inferir la compatibilidad con el protocolo a partir de una versión principal.
El mínimo de compatibilidad y el destino probado/fijado del repositorio son distintos.
Conservar los destinos actuales requeridos por [AGENTS.md](../AGENTS.md), en lugar de
degradar las muestras ya migradas a una primera versión compatible.
Ninguna muestra es LEGACY solo porque falte un compilador local o un espejo de paquetes.

| SDK | Primera compatibilidad estable confirmada por las notas de la versión | Destino existente del repositorio | Observaciones |
| --- | --- | --- | --- |
| Python | [2.0.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.0.0) | 2.3.0 | Usar `MCPServer` y el `Client` moderno; inspeccionar el tráfico real de descubrimiento. |
| SDK modular de TypeScript/JavaScript | [2.0.0 core](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol%2Fcore%402.0.0) y paquetes modulares correspondientes | 2.4.0; adaptador de Node 2.1.2 | El adaptador monolítico/heredado antiguo no es el destino. Los paquetes tienen versiones de adaptador independientes. |
| C# | [2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | 2.4.0, net10.0 | Verificar el descubrimiento/la negociación por solicitud, no solo las referencias a paquetes. |
| Java | [2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | 2.2.0 | Usar `io.modelcontextprotocol.modern`. Las notas de la versión dicen explícitamente que las extensiones modernas del cliente aún no son compatibles. |
| Spring AI | [Versión compatible verificada 2.1.0](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) | 2.1.0 | `MODERN` explícito está presente en las configuraciones del servidor. No se ha establecido de forma independiente la primera versión compatible. |
| Rust | [rmcp 3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | 3.12.1 | `serve()` por sí solo sigue seleccionando el ciclo de vida heredado; usar el ciclo de vida de descubrimiento explícito. |
| Inspector | [2.17.0 estable actual](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0) | 2.17.0 | La versión incluye correcciones de seguridad. No sustituirla por el valor predeterminado de un espejo antiguo. |

## Inventario de muestras y decisiones

Las rutas con llaves enumeran carpetas hermanas, no proyectos adicionales sin examinar.
`ok` significa que el inventario estático no identificó ningún uso prohibido activo; la ejecución
sigue **SIN VERIFICAR** hasta que se registre a continuación. Una versión de SDK compatible no implica que todas las extensiones opcionales estén implementadas.
Los manifiestos de pruebas compartidos heredan el SDK de su muestra propietaria; los ejemplos que usan únicamente SDK de nube no son SDK de servidor MCP.


| archivo/carpeta | lección | lenguaje/SDK | funciones usadas | estado (eliminado/obsoleto/correcto) | ¿el SDK es compatible con 2026-07-28? (S/N + versión) | decisión (MIGRATE / REMOVE / LEGACY / KEEP) |
| --- | --- | --- | --- | --- | --- | --- |
| `02-Security/samples/cimd-dcr-auth` | Seguridad | SDK modular de TypeScript | HTTP moderno, CIMD, comprobaciones del emisor, compatibilidad explícita con DCR | correcto | S, 2.4.0 | KEEP |
| `03-GettingStarted/01-first-server/solution/{dotnet,java,python,rust,typescript}` | Primer servidor | C#, Spring AI, Python, Rust, TypeScript | Descubrimiento, herramientas, stdio/HTTP, metadatos | correcto | S, 2.4.0 / 2.1.0 con Java 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | KEEP |
| `03-GettingStarted/02-client/solution/{dotnet,java,python,rust,server,typescript}` | Cliente | C#, Java, Python, Rust, TypeScript | Descubrimiento moderno y llamadas a la calculadora | correcto | S, 2.4.0 / 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | KEEP |
| `03-GettingStarted/02-client/client_example_{csharp.cs,java.java,python.py,typescript.ts}` | Listados de clientes | C#, Java, Python, TypeScript | Ejemplos modernos de cliente cubiertos por suites | correcto | S, las suites propietarias fijan la versión | KEEP |
| `03-GettingStarted/02-client/client_example_rust.rs` | Listado de cliente huérfano | Rust | `serve()` heredado y ruta inexistente a la calculadora hermana | eliminado | S, rmcp 3.12.1 admite el reemplazo | REMOVE: hecho en la capa 2; duplicado de la solución ejecutable de Rust |
| `03-GettingStarted/03-llm-client/solution/{dotnet,java,python,rust,typescript}` | Cliente de modelos | C#, Java, Python, Rust, TypeScript | Integración directa con proveedores y despacho de herramientas | correcto | S, los manifiestos propietarios usan destinos actuales | KEEP |
| `03-GettingStarted/04-vscode/solution` | VS Code | Configuración del host | Iniciar la calculadora local | correcto | S, servidores modernos referenciados; la compatibilidad del host es independiente | KEEP |
| `03-GettingStarted/05-stdio-server/solution/{dotnet,python}` | Stdio | C#, Python | Transporte local moderno | correcto | S, 2.4.0 / 2.3.0 | KEEP |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Stdio | TypeScript | Servidor modular actual, pero descripción de paquete obsoleta | correcto | S, 2.4.0 | MIGRATE: corregir la etiqueta de la especificación y verificar el ejecutable. **Hecho en la capa 1:** la descripción de `package.json` ahora indica 2026-07-28; se verificaron la compilación, el protocolo stdio sin procesar y el Inspector 2.17.0 (ver resultados) |
| `03-GettingStarted/06-http-streaming/solution/{dotnet,python}` | HTTP transmisible | C#, Python | Progreso asociado a solicitudes y llamadas sin estado | correcto | S, 2.4.0 / 2.3.0 | KEEP |
| `03-GettingStarted/06-http-streaming/solution/java/{calculator-client,calculator-server}` | HTTP transmisible | Java/Spring AI | Cliente moderno, servidor MODERN, progreso | correcto | S, 2.2.0 / Spring AI 2.1.0 | KEEP |
| `03-GettingStarted/06-http-streaming/solution/rust/{calculator-httpclient,calculator-httpserver}` | HTTP transmisible | Rust | Descubrimiento explícito, HTTP sin estado | correcto | S, 3.12.1 | KEEP |
| `03-GettingStarted/07-aitk/solution` | Tarea del kit de herramientas | Listado de Python | Herramienta de raíz cuadrada de la calculadora | correcto | S, solución de Python 2.3.0 referenciada | KEEP |
| `03-GettingStarted/10-advanced/code/{python,typescript}` | Servidor avanzado | Python/TypeScript | Esquemas y controladores de herramientas de bajo nivel | correcto | S, 2.3.0 / 2.4.0 | KEEP |
| `03-GettingStarted/11-simple-auth/code/basic/{python,typescript}` | Autenticación local con bearer | Python/TypeScript | Endpoint moderno protegido | correcto | S, 2.3.0 / 2.4.0 | KEEP |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/{python,typescript}` | Laboratorio de JWT | Bibliotecas JWT, sin SDK de MCP | Ejercicios de verificación de tokens | correcto | S, mediante las muestras de autenticación modernas que lo acompañan; sin dependencia MCP independiente | KEEP |
| `03-GettingStarted/11-simple-auth/solution/{python,typescript}` | Autenticación con ámbito | Python/TypeScript | Tokens de acceso JWT y herramientas modernas | correcto | S, 2.3.0 / 2.4.0 | KEEP |
| `03-GettingStarted/14-sampling/code/python` | Solicitudes de modelos controladas por el cliente | Python | MRTR que incorpora Sampling obsoleto, devolución de llamada del proveedor, comparación directa con LLM | obsoleto | S, 2.3.0; no es una excepción por SDK no compatible | REMOVE: hecho en la capa 2; se enlazaron reemplazos con proveedores directos y elicitation |
| `03-GettingStarted/14-sampling/solution/python` | Asignación de descripción del producto | Python | La misma carga útil de Sampling obsoleta mediante MRTR | obsoleto | Y, 2.3.0 | ELIMINAR: realizado en la capa 2; los puntos de aprendizaje útiles se conservaron en la nota de reemplazo |
| `03-GettingStarted/15-mcp-apps/{assignment/typescript/my-app,code/typescript/my-app,ext-apps/examples/basic-host}` | Aplicaciones MCP | TypeScript; ext-apps | Recursos de UI, host aislado, llamadas a herramientas de la aplicación | correcto | Y, core 2.4.0; ext-apps 2.0.4 | CONSERVAR; distinguir el nombre de la herramienta de la aplicación de la RPC de core eliminada |
| `03-GettingStarted/15-mcp-apps/code/typescript` | Lanzador de aplicaciones | Envoltorio de npm | Iniciar proyecto hijo | correcto | Y mediante el manifiesto hijo | CONSERVAR |
| `03-GettingStarted/16-foundry-toolbox/python` | Foundry Toolbox | SDK de Python/proveedor | Descubrimiento de Toolbox en un servicio externo | correcto | Y, MCP 2.3.0; servicio en vivo sin verificar | CONSERVAR |
| `03-GettingStarted/samples/{csharp,java/calculator,javascript,python,rust,typescript}` | Calculadoras | Los seis lenguajes principales | Herramientas, descubrimiento, transportes modernos | correcto | Y, versiones fijadas del objetivo actual | CONSERVAR |
| `03-GettingStarted/tests/{dotnet,javascript,python}` | Comprobaciones compartidas | C#, Node, Python | Comportamiento moderno positivo y aserciones negativas de métodos eliminados | correcto | Y, versiones fijadas por el ejemplo correspondiente | MIGRAR solo las pruebas acopladas a ejemplos modificados/eliminados; conservar las aserciones negativas |
| `04-PracticalImplementation/samples/csharp/{src/AppHost,src/Calculator,src/ServiceDefaults,tests}` | Implementación práctica | C#/Aspire | HTTP moderno y valores predeterminados del servicio | correcto | Y, MCP 2.4.0; los proyectos de infraestructura no tienen dependencia de MCP | CONSERVAR |
| `04-PracticalImplementation/samples/java/containerapp` | Seguridad del contenido | Java/LangChain4j | Llamadas a herramientas modernas y proveedor externo de seguridad | correcto | Y, cliente moderno configurado; el proveedor requiere credenciales | CONSERVAR |
| `04-PracticalImplementation/samples/{javascript,typescript,python}` | Servidores prácticos | JavaScript, TypeScript, Python | Herramientas/recursos/prompts modernos | correcto | Y, 2.4.0 / 2.3.0 | CONSERVAR |
| `04-PracticalImplementation/pagination` | Paginación | Python | Listado acotado y cursores | correcto | Y, conjunto de pruebas compartido de Python 2.3.0 | CONSERVAR |
| `05-AdvancedTopics/samples` y requisitos raíz | Conjunto avanzado compartido | Python | Identificadores explícitos, elicitación MRTR, progreso, proveedor directo, transporte de cola | correcto | Y, 2.3.0 | CONSERVAR; ampliar por separado la cobertura de lenguajes |
| `05-AdvancedTopics/mcp-root-contexts` | Contexto explícito | Conjunto compartido de Python | Argumentos/recursos explícitos e identificadores autorizados, no la capacidad Roots | correcto | Y, 2.3.0 | CONSERVAR: ya es un reemplazo útil |
| `05-AdvancedTopics/mcp-sampling` | Generación directa del proveedor | Conjunto compartido de Python | API Responses del proveedor, no Sampling del protocolo | correcto | Y, 2.3.0 | CONSERVAR: reemplazo recomendado por el registro |
| `05-AdvancedTopics/mcp-oauth2-demo` | OAuth | Java/Spring AI | Servidor protegido MODERNO | correcto | Y, 2.2.0 / 2.1.0 | CONSERVAR |
| `05-AdvancedTopics/web-search-mcp` | Búsqueda web | Conjunto compartido de Python | Herramientas de búsqueda y llamadas directas al proveedor | correcto | Y, 2.3.0 | CONSERVAR |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Integración de agentes | Python/cuaderno | Puente MCP local y límite de nube | correcto | Y, versión fijada compartida 2.3.0; servicio en vivo sin verificar | CONSERVAR |
| `05-AdvancedTopics/mcp-foundry-toolbox/{python,dotnet/Caller,dotnet/HostedAgent,dotnet/tests}` | Agente alojado | SDK de proveedor/agente | Aprobación de Toolbox externo y búsqueda de herramientas | correcto | Sin SDK directo de servidor MCP; protocolo externo sin verificar | CONSERVAR, mantener explícitamente las salvedades sobre la versión del servicio |
| `06-CommunityContributions/samples/python` | Contribución de CSV | Python | Herramientas modernas y entrada CSV acotada | correcto | Y, 2.3.0 | CONSERVAR |
| `07-LessonsfromEarlyAdoption/samples/python` | Escenarios de adopción temprana | Python | Herramientas modernas y pruebas aisladas del proveedor | correcto | Y, 2.3.0 | CONSERVAR |
| `08-BestPractices/samples/python` | Prácticas recomendadas | Python | Validación de herramientas, comportamiento acotado, metadatos modernos | correcto | Y, 2.3.0 | CONSERVAR |
| `08-BestPractices/reliability-sidecars/python` | Complemento lateral de fiabilidad | Python, sin dependencia de MCP | Reintentos e idempotencia a nivel de aplicación | correcto | Sin SDK de protocolo; se puede usar junto con servidores modernos | CONSERVAR |
| `09-CaseStudy/docs-mcp/solution/python` | Recuperación de documentación | Python | Herramientas modernas de documentación y planes de estudio | correcto | Y, 2.3.0 | CONSERVAR |
| `09-CaseStudy/docs-mcp/solution/scenario3` | Documentación del editor | Configuración del host | Servidor externo en VS Code | correcto | Comportamiento del host/servidor externo sin verificar | CONSERVAR |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/{lab2/code,lab3/code/weather_mcp,lab4/code/github_mcp_server}` y pyproject raíz | Laboratorios de flujos de trabajo | Python | Herramientas de navegador/clima/GitHub, descubrimiento, aprobaciones explícitas | correcto | Y, 2.3.0 | CONSERVAR |
| `11-MCPServerHandsOnLabs/solution` y requirements-test | Laboratorios de bases de datos/RAG | Python | Herramientas modernas, MRTR, llamada de registro de protocolo obsoleta | obsoleto | Y, 2.3.0 | MIGRAR la emisión de registros a stderr y actualizar las comprobaciones/documentación dependientes. **Hecho en la capa 1:** `sales_summary` registra en stderr mediante `logging`; prueba de protocolo, cinco archivos README de laboratorios y `VALIDATION.md` actualizados (consulta los resultados) |
| `00-Introduction`, `01-CoreConcepts`, `02-Security`, `03-GettingStarted`, `04-PracticalImplementation`, `05-AdvancedTopics`, `06-CommunityContributions`, `07-LessonsfromEarlyAdoption`, `08-BestPractices`, `09-CaseStudy`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit`, `11-MCPServerHandsOnLabs`, `12-tooling` prosa de lecciones en inglés | Plan de estudios | Documentación y fragmentos integrados | Explicaciones actuales más referencias históricas/a la obsolescencia | correcto | Aplicar a los fragmentos la tabla del SDK correspondiente | MIGRAR solo las recomendaciones/navegación restantes; conservar las advertencias precisas |
| `01-CoreConcepts/mcp-2026-07-28.md` | Qué ha cambiado | Comparación histórica | Ejemplos de protocolo intencionales de antes y después | correcto | No es un ejemplo ejecutable heredado | CONSERVAR; nunca eliminar |
| `AUDIT_REPORT.md`, `REMEDIATION_REPORT.md`, `changelog.md` | Evidencia histórica | Documentación | Revisiones anteriores y limitaciones registradas | correcto | No son ejemplos ejecutables | CONSERVAR el historial; añadir los resultados actuales |
| `translations/**`, `translated_images/**` | Plan de estudios generado | Copias generadas | Referencias a protocolos anteriores, incluidas lecciones en inglés ya eliminadas | referencias obsoletas/eliminadas | No inferir compatibilidad del SDK a partir de la prosa traducida | CONSERVAR sin cambios; regenerar a partir de las fuentes en inglés afectadas |

No hay ejemplos HEREDADOS confirmados con SDK no compatible en este inventario inicial.
No añadas una falsa etiqueta de heredado a un SDK compatible con versiones modernas porque la ejecución falla
en esta máquina. La falta de compatibilidad con una función corresponde a la tabla de brechas.

## Registro de eliminaciones

La capa 2 elimina los siguientes archivos de la base de la capa 1. Las rutas siguientes son
registros históricos, no enlaces a archivos que ya no existen. La lección protegida
sobre qué ha cambiado y las traducciones generadas no se modifican.

| Eliminación real o área conservada | Motivo | Qué lo reemplaza |
| --- | --- | --- |
| ELIMINAR `03-GettingStarted/02-client/client_example_rust.rs` | Ciclo de vida heredado; duplica el cliente Rust moderno y ejecutable y no tiene una entrada independiente de manifiesto/prueba; hace referencia a un servidor hermano inexistente | [Solución moderna de Rust](../03-GettingStarted/02-client/solution/rust/README.md); la lección del cliente conserva ese enlace y añade una nota de reemplazo |
| ELIMINAR `03-GettingStarted/14-sampling/code/python/{.env.example,README.md,client.py,provider.py,requirements.txt,server.py,server_direct_llm.py}` | El transporte MRTR es moderno, pero Sampling sigue obsoleto; la comparación con proveedor directo duplica la enseñanza existente sobre generación | [Clientes de modelo con proveedor directo](../03-GettingStarted/03-llm-client/README.md), [generación directa](../05-AdvancedTopics/mcp-sampling/README.md) y [elicitación MRTR](../05-AdvancedTopics/mcp-protocol-features/README.md) |
| ELIMINAR `03-GettingStarted/14-sampling/solution/README.md` y `solution/python/{.env.example,README.md,client.py,requirements.txt,server.py}` | La asignación del producto repite la misma capacidad obsoleta y depende del auxiliar del proveedor eliminado | [Nota de reemplazo de la lección](../03-GettingStarted/14-sampling/README.md); sin asignación duplicada ni enlace roto a un futuro ejemplo |
| ELIMINAR secciones de tutorial y fragmentos de `03-GettingStarted/14-sampling/README.md` | El texto anterior presentaba incorrectamente MRTR como algo que volvía vigente a Sampling | Nota breve de reemplazo en la ruta existente, con enlaces a proveedor directo/elicitación actual y a la obsolescencia normativa/registro de cambios |
| ELIMINAR `03-GettingStarted/tests/python/test_sampling.py`; reemplazar solo las comprobaciones de protección independientes de la capacidad | Las comprobaciones específicas del catálogo/proveedor del ejemplo ya no tienen un ejemplo asociado; eliminar la protección de continuación no relacionada reduciría la cobertura | [Dispositivo de prueba de solo elicitación](../../../03-GettingStarted/tests/python/mrtr_fixture.py), [regresiones de MRTR](../../../03-GettingStarted/tests/python/test_mrtr.py) y [pruebas existentes de proveedor directo](../../../03-GettingStarted/tests/python/test_llm.py); `test_auth.py` conserva la vinculación al sujeto autenticado |
| Nombres de carpetas de lecciones independientes de Roots/Sampling en el Módulo 05 | No son candidatos a eliminación: el contenido ya enseña contexto explícito/API directas | Conservar los reemplazos actuales y aclarar las notas de obsolescencia |
| Herramienta de aplicación Apps llamada `ping` | No es una RPC de core eliminada; los nombres ordinarios de `tools/call` los define la aplicación | Conservar la funcionalidad de Apps; aclarar o cambiar el nombre solo si hace falta para evitar confusiones |

Se eliminaron 15 archivos en total: el listado de Rust, 13 archivos de código/documentación
de la lección 14 y el archivo de pruebas de Sampling. La ruta de la lección queda como una nota breve.
No se cambiaron las versiones de los SDK; eliminar dos manifiestos obsoletos no es un cambio de versión.

Las reparaciones de navegación entrante cubren la raíz `README.md`, `study_guide.md`,
`03-GettingStarted/README.md`, las lecciones del cliente y del servidor avanzado, la navegación de Apps,
la documentación de pruebas compartidas de Python y la entrada actual de `changelog.md`
. Las menciones históricas de rutas en el registro de cambios/auditoría permanecen como historial, no como
enlaces activos ni instrucciones. `.github/samples.json` ya no registra ninguno de los dos
ejemplos eliminados, las comprobaciones de fragmentos de documentación ya no esperan bloques de Python
en la nota de reemplazo y las regresiones de selección de CI rechazan las raíces retiradas.

La integridad de continuación, la caducidad, la vinculación de solicitud/llamador y la repetición idéntica
siguen cubiertas mediante el SDK real de elicitación. El dispositivo de prueba no es una
nueva muestra de brecha, un sistema de aprobación de producción ni un reemplazo de la capa 3.

## Mapa del plan de estudios

Los lenguajes describen el código fuente ejecutable o los fragmentos demostrados, no las traducciones.
El Módulo 03 suele admitir Python, TypeScript, C#, Java y Rust; su calculadora de JavaScript
también es un ejemplo de primer nivel. El Módulo 05 es principalmente Python, además de
OAuth en Java y agentes alojados en Python/C#. Las omisiones de lenguajes indicadas abajo no son fallos del SDK.

| Módulo/lección | Conceptos | Lenguajes o formato |
| --- | --- | --- |
| 00 Introducción; glosario | Hosts, clientes, servidores, terminología | Conceptual |
| 01 Conceptos básicos; qué ha cambiado | Herramientas/recursos/prompts, metadatos, descubrimiento, diferencias históricas | Fragmentos de Python, JavaScript, C#, Java; diagramas de migración |
| 02 Seguridad; controles de seguridad; páginas de prácticas recomendadas y consulta rápida | Límites de autorización, inyección de prompts, confianza, ámbitos | Conceptos, ejemplo CIMD en TypeScript |
| 02 Seguridad de contenido de Azure y guía de implementación | Límite de seguridad del proveedor | Conceptos vinculados a ejemplos prácticos |
| 03.01 Primer servidor | Herramientas y transportes | Python, TypeScript, C#, Java, Rust |
| 03.02 Cliente | Descubrimiento, listado/llamada de herramientas | Python, TypeScript, C#, Java, Rust |
| 03.03 Cliente de LLM | Integración directa del proveedor controlada por el cliente | Python, TypeScript, C#, Java, Rust |
| 03.04 VS Code | Configuración del host | JSON y enlaces a servidores ejecutables |
| 03.05 Stdio | Transporte de proceso local, disciplina de stderr | Python, TypeScript, C# |
| 03.06 HTTP en streaming | HTTP sin estado, progreso limitado a la solicitud | Python, C#, Java, Rust |
| 03.07 Toolkit | Experimentos de host/modelo | Asignación de Python y guía del host |
| 03.08 Pruebas | Aserciones de protocolo y simulacros de proveedor | Conjuntos compartidos de pruebas de Python, Node, C#, Java, Rust |
| 03.09 Implementación | Implementación sin estado y autorización | Conceptual |
| 03.10 Avanzado | Herramientas de bajo nivel y validación | Python, TypeScript |
| 03.11 Autenticación simple | Tokens de acceso Bearer/JWT, ámbitos | Python, TypeScript |
| 03.12 Hosts | Configuración específica del host | JSON y guía |
| 03.13 Inspector | Descubrimiento, ejecución y depuración de herramientas | Comandos de Inspector |
| 03.14 Nota de reemplazo de Sampling | Referencias a proveedor directo y elicitación; tutorial obsoleto eliminado en la capa 2 | Solo referencia; no hay demostración ejecutable de Sampling |
| 03.15 Apps | Recurso de UI, herramientas, host aislado | Solo TypeScript |
| 03.16 Foundry Toolbox | Herramientas de Toolbox externo | Python; se requiere la nube |
| 03.17 Núcleo sin estado | Descubrimiento, metadatos, identificadores explícitos, escuchas round-robin, sugerencias de caché privadas | Python, TypeScript, C# |
| 03.18 Entrada de varios viajes de ida y vuelta | Elicitación, decisiones del usuario, estado protegido, ID de reintento, límites de repetición | Python, TypeScript, C# |
| 03 Calculadoras | Implementaciones de herramientas, errores, comprobaciones modernas de protocolo | Python, TypeScript, JavaScript, C#, Java, Rust |
| 04 Implementación práctica; paginación | Herramientas/recursos/prompts, seguridad del contenido, implementación, paginación | Python, TypeScript, JavaScript, C#, Java; paginación en Python |
| 05.01 Integración | Límites del proveedor | Python compartido |
| 05.02 Multimodal | Contenido tipado de imagen/audio/texto | Python compartido |
| 05.03 OAuth | MCP moderno protegido por OAuth | Java/Spring AI |
| 05.04 Contexto explícito | Argumentos permitidos, URI de recursos, identificadores con caducidad | Python compartido |
| 05.05 Enrutamiento | Enrutamiento de aplicaciones; guía de encabezados | Python compartido; no hay una pasarela de encabezados ejecutable |
| 05.06 Generación directa | API directa del proveedor, presupuestos, gestión de fallos | Python compartido |
| 05.07 Escalado | Réplicas y estado de la aplicación | Conceptual; sin ejemplo ejecutable de round-robin |
| 05.08 Seguridad | Autorización por operación | Enlaces y orientación de Python |
| 05.09 Búsqueda web | Herramientas respaldadas por proveedores | Python |
| 05.10 Streaming en tiempo real | Progreso/cancelación acotados | Python compartido; sin ejemplo ejecutable de suscripción |
| 05.11 Búsqueda en tiempo real | Consultas sensibles al contexto | Python compartido |
| 05.12 Entra | Identidad y autorización | Orientación; límite de la nube |
| 05.13 Integración de agentes de Foundry | Puente MCP y aislamiento de proveedores | Python/cuaderno |
| 05.14 Ingeniería de contexto | Presupuestos de contexto y recuperación | Python compartido |
| 05.15 Transporte personalizado | Cola en proceso que transporta mensajes MCP reales | Python |
| 05.16 Características del protocolo | Descubrimiento, solicitud de información MRTR, progreso, sugerencias de caché | Python compartido |
| 05.17 Agentes adversarios | Herramientas compartidas, roles de razonamiento opuestos | Python compartido |
| 05.18 Agente alojado | Descubrimiento de caja de herramientas, aprobaciones, búsqueda de herramientas | Python, C#; se requiere la nube |
| 06 Comunidad | Diseño de contribuciones y herramientas CSV acotadas | Python |
| 07 Adopción temprana; servidores de Microsoft | Compensaciones de escenarios y límites de host/servicio | Escenarios de Python y orientación conceptual |
| 08 Prácticas recomendadas; sidecars de confiabilidad | Validación, reintentos, idempotencia, cancelación | Python |
| 09 Índice de estudios de caso | Patrones de producción y advertencias | Conceptual |
| 09 Azure DevOps/YouTube | Automatización externa y aprobación de escritura | Conceptual/externo |
| 09 API Management | Pasarela de API a herramientas | Orientación externa/nube |
| 09 Docs MCP, escenarios 1-3 | Recuperación, planes de estudio, integración con editores | Python y configuración del host |
| 09 Publora | Publicación remota y autorización | Orientación sobre servicios externos |
| 09 Agentes de viajes | Orquestación de agentes | Orientación sobre muestras externas |
| 10 Práctica de laboratorio 1 | Modelos y hosts | Configuración del kit de herramientas |
| 10 Práctica de laboratorio 2 | Herramientas del navegador y cliente del modelo | Python |
| 10 Práctica de laboratorio 3 | Servidor meteorológico e Inspector | Python |
| 10 Práctica de laboratorio 4 | Automatización autorizada de GitHub/VS Code | Python |
| 11.00 Introducción | Integración de bases de datos | Solución minorista compartida en Python |
| 11.01 Arquitectura | Límites del repositorio/proveedor | Solución minorista compartida en Python |
| 11.02 Seguridad | Autorización de tiendas y tenencia | Solución minorista compartida en Python |
| 11.03 Configuración | Dependencias y servicios locales | Python, SQL, contenedores |
| 11.04 Base de datos | Esquema, seguridad de filas, vectores | SQL |
| 11.05 Servidor MCP | Ciclo de vida moderno y MRTR | Python |
| 11.06 Herramientas | Consultas minoristas acotadas | Python |
| 11.07 Búsqueda semántica | Límite de incrustaciones y recuperación | Python, PostgreSQL/pgvector |
| 11.08 Pruebas | Integración de protocolo y base de datos | Python |
| 11.09 VS Code | Configuración del host local | JSON |
| 11.10 Implementación | Límite remoto protegido | Orientación; la muestra local usa stdio |
| 11.11 Supervisión | Registros y métricas de la aplicación | Python; el registro de protocolo requiere migración |
| 11.12 Prácticas recomendadas | Autorización, gestión de errores, operaciones | Solución compartida en Python |
| 12 Herramientas; 12.01 Aplicación Copilot | Configuración del host y aprobación de herramientas | Configuración y orientación |

## Análisis de brechas

P1 abarca la corrección fundamental de servidor/cliente y el reemplazo de material didáctico retirado.
P2 abarca extensiones opcionales, profundidad operativa y paridad adicional entre lenguajes.
P3 abarca material pedagógico complementario. Las rutas propuestas no son enlaces hasta que existan.
Una búsqueda en todo el repositorio no encontró ningún ejercicio explícito y ejecutable de `subscriptions/listen`,
`tasks/get`, `tasks/update`, `traceparent` ni de JSON Schema `2020-12`.
La compatibilidad implícita del SDK no equivale a una lección que practique esa característica.

| concepto | ¿cubierto actualmente? (dónde) | brecha | muestra propuesta | módulo de destino | lenguajes | prioridad (P1/P2/P3) |
| --- | --- | --- | --- | --- | --- | --- |
| Solicitudes sin estado y controladores explícitos | [03.17](../03-GettingStarted/17-stateless-core/README.md), añadido en la capa 3 | Cerrado para tres lenguajes; la persistencia distribuida queda fuera del alcance | Almacén de aplicaciones compartido, controlador de cesta explícito, dos escuchas, sin afinidad | 03 | Python, TypeScript, C# | P1 |
| Descubrimiento y selección de versión | [03.17](../03-GettingStarted/17-stateless-core/README.md), añadido en la capa 3 | Cerrado para tres lenguajes; las versiones exactas de Python están verificadas en CI | Descubrimiento STDIO real, errores por versiones de apertura no compatibles, recuperación HTTP, clientes SDK solo modernos | 03 | Python, TypeScript, C# | P1 |
| Solicitud de información MRTR | [03.18](../03-GettingStarted/18-multi-round-trip/README.md), añadido en la capa 3 | Cerrado para tres lenguajes; las versiones exactas de Python están verificadas en CI | Entrada del usuario no sensible, aceptar/rechazar/cancelar, estado protegido, eco exacto e ID nuevos | 03 | Python, TypeScript, C# | P1 |
| Reemplazo de Roots | [03.17](../03-GettingStarted/17-stateless-core/README.md), añadido en la capa 3 | Cerrado para tres lenguajes | Claves de documento permitidas como argumentos ordinarios; sin rutas arbitrarias ni capacidad Roots | 03 | Python, TypeScript, C# | P1 |
| Reemplazo de Sampling | Clientes directos de proveedores en 03.03; generación en 05.06; [nota sobre el reemplazo](../03-GettingStarted/14-sampling/README.md) | Cerrado mediante reutilización y nuevos enlaces de entrada/contexto del usuario entre lenguajes | Sin muestra duplicada del contenido de Sampling; MRTR no reactiva Sampling obsoleto | 03 y 05 | Clientes existentes de Python, TypeScript, C#, Java, Rust | P1 |
| Suscripciones a cambios | Texto en prosa en las lecciones de protocolo/streaming | No hay flujo opcional ejecutable, acuse de recibo, etiquetado de notificaciones ni limpieza al desconectar | `mcp-subscriptions` | 05 | Python, TypeScript, C# tras verificar el código fuente | P2 |
| Extensión Tasks | Texto en prosa en las lecciones de conceptos básicos y migración | No hay ciclo de vida ejecutable de tareas duraderas: obtener/actualizar/cancelar | `mcp-tasks` con negociación explícita de extensiones y errores terminales | 05 | Python, TypeScript, C# tras verificar el código fuente; brecha de extensión del cliente moderno de Java 2.2 confirmada | P2 |
| Aplicaciones MCP | Servidor/host de TypeScript ejecutable en 03.15 | Paridad de Python/C# y matriz de hosts | Ampliar la lección existente, no crear otra copia de TypeScript | 03.15 | Python, C# solo si se verifican las API del SDK de extensiones | P2 |
| Alcance de caché y encabezados de enrutamiento | Comprobaciones de pasarela y del protocolo en [03.17](../03-GettingStarted/17-stateless-core/README.md) | Se cubre la coherencia de encabezados/las sugerencias privadas de TTL cero; el aislamiento de aciertos de caché sigue aplazado | Sin implementación de caché ni afirmaciones de reutilización de caché probada | 03/05 | Python, TypeScript, C# | P2 |
| OpenTelemetry y stderr | Registradores stderr y texto de supervisión | No hay ejercicio de propagación del contexto de traza; el ejemplo minorista aún emite registros de protocolo obsoletos | `mcp-observability`, contexto explícito de `_meta` y captura de stderr | 05 | Python, TypeScript, C# tras verificar el código fuente | P2 |
| Refuerzo de la autorización | Ejemplo CIMD de TypeScript y pruebas del emisor | Paridad adicional entre lenguajes; no se puede dar por probada la autenticación externa | Ampliar la lección de autenticación existente en vez de duplicarla | 02 | Python, C# tras verificar la compatibilidad del SDK de autenticación | P2 |
| JSON Schema 2020-12 completo | Esquemas generados ordinarios | No hay demostración específica de `$defs`/`$ref`/composición ni de salida no objeto | `mcp-json-schema` con resolución de referencias solo local y límites de validación | 05 | Python, TypeScript, C# tras verificar el código fuente | P2 |
| Migración antes/después | Lección protegida «Novedades de 01» | No hay una comparación ejecutable de migración en paralelo | Añadir una comparación anotada a la lección existente después de probar los ejemplos de reemplazo | 01 | Primero Python; no recuperar recomendaciones heredadas | P3 |

## Plan de verificación y evidencias

**Inventario completado:** análisis de todos los archivos controlados por el sistema de versiones, manifiestos del SDK, mapa de temas en inglés,
comparación con la especificación oficial y comprobaciones de compatibilidad según las notas de versión.
**Evidencia de ejecución de la capa 1:** registrada en
[Resultados de la capa 1](#layer-1-outcomes-migration-pr). Las muestras que la capa 1 no
modificó no se volvieron a ejecutar, y las afirmaciones anteriores sobre las pruebas del repositorio no son evidencia reciente.


El descubrimiento inicial del entorno encontró únicamente un iniciador de Python de Windows Store, ningún comando de
Node/npm/Java/Maven/Rust en PATH y un iniciador de .NET sin ningún SDK instalado según el informe.
El intento de inventario de Python no inició un proceso de Python
y se detuvo; el inventario completado usó PowerShell/.NET.
Intenta aprovisionar herramientas de forma aislada después de fallos concretos por herramientas ausentes, sin
cambiar la configuración compartida del equipo. No atribuyas un runtime no disponible a un
entorno aislado ni etiquetes incorrectamente la muestra como LEGACY.

Para cada muestra nueva/modificada, registra: SDK/runtime exactos, comando de compilación/prueba,
código de salida, errores de protocolo/versión, metadatos de solicitud, `resultType`, sugerencias de caché,
sus características expuestas y el resultado con Inspector 2.17.0. Falla ante advertencias de obsolescencia.
Para HTTP sin procesar, valida los encabezados requeridos y la ausencia de estado de sesión del protocolo.
Simula los límites de los proveedores únicamente en las pruebas; informa por separado las comprobaciones con proveedores reales.
Limpia todos los procesos iniciados para la verificación.

Ejecuta la validación local de destinos de enlaces y fragmentos en inglés y en las traducciones,
separando los fallos preexistentes de las traducciones de las regresiones. Los archivos de traducción
no se pueden reparar manualmente. La disponibilidad de enlaces externos es una comprobación de red aparte;
una búsqueda de Markdown que solo comprueba la sintaxis no es un verificador de enlaces.
No afirmes que no hay enlaces rotos mientras quede alguna categoría sin comprobar o con fallos.

## Resultados de la capa 1 (PR de migración)

Fecha: 2026-12-04. Rama `leestott-migrate-samples-mcp-2026-07-28`.

### Cambios realizados

| Ruta | Cambio | Motivo |
| --- | --- | --- |
| `11-MCPServerHandsOnLabs/solution/server.py` | `sales_summary` registra `sales_summary row_count=<n>` mediante Python `logging` (stderr) en lugar de `ctx.session.send_log_message` | La capacidad Logging del protocolo quedó obsoleta el 2026-07-28; el asistente del SDK generó `MCPDeprecationWarning` (4 advertencias en la ejecución de referencia) |
| `11-MCPServerHandsOnLabs/solution/tests/stdio_server.py` | Llama a `logging.basicConfig(level=logging.INFO)` en el punto de entrada del servidor de pruebas | Hace que la línea de stderr sea observable en la prueba del protocolo |
| `11-MCPServerHandsOnLabs/solution/tests/test_stdio.py` | `wire` fixture captura stderr; `test_wire_mrtr_and_stderr_logging` afirma que no hay `notifications/message` ni siquiera con `io.modelcontextprotocol/logLevel: info`, afirma que aparece la línea de stderr y afirma que el reintento no envía ninguna notificación de registro | Reemplaza la afirmación de que llega una notificación de registro del protocolo |
| `11-MCPServerHandsOnLabs/{README.md,01-Architecture,05-MCP-Server,08-Testing,11-Monitoring}/README.md` | El texto de la lección ahora indica que los registros del operador van a stderr y que no se emiten notificaciones de registro del protocolo; `08-Testing` muestra un comando `-W error` de pytest | Mantiene la coherencia entre las lecciones en inglés y el código |
| `11-MCPServerHandsOnLabs/solution/VALIDATION.md` | Filas actualizadas más una subsección «revalidación del 2026-12-04» | Registra la desviación y la evidencia |
| `03-GettingStarted/05-stdio-server/solution/typescript/package.json` | `description` indica 2026-07-28 (antes 2025-11-25) | Etiqueta obsoleta; el código ya usaba `serveStdio` con `legacy: "reject"` |
| `changelog.md` | Nueva entrada «4 de diciembre de 2026» | Convención del repositorio para cambios importantes |

### Actualizaciones de versiones del SDK

Ninguna. Todos los manifiestos ya coinciden con las versiones fijadas de destino de AGENTS.md (Python `mcp`
2.3.0, TypeScript 2.4.0 con adaptador de Node 2.1.2, C# 2.4.0 en net10.0, SDK de Java
2.2.0 con Spring AI 2.1.0, `rmcp` 3.12.1, Inspector 2.17.0). Los niveles mínimos de compatibilidad de
la tabla del SDK anterior se informan por separado y no se degradó ninguna versión.

### Puntos de entrada verificados (revisión estática; no se requieren cambios)

| Área | Evidencia | Resultado |
| --- | --- | --- |
| Clientes de TypeScript/JavaScript | `versionNegotiation` fijado en 2026-07-28 | Moderno; sin cambios |
| Servidores stdio de TypeScript/JavaScript | `serveStdio(..., { legacy: "reject" })` | Moderno; sin cambios |
| Servidores HTTP de TypeScript/JavaScript | `createMcpHandler` por solicitud de transporte | Moderno; sin cambios |
| C# | Todos los clientes establecen `McpClientOptions { ProtocolVersion = "2026-07-28" }`; los servidores HTTP usan `WithHttpTransport(o => o.Stateless = true)` | Moderno; sin cambios |
| Java | Todas las importaciones son `io.modelcontextprotocol.modern.*`; los servidores Spring AI seleccionan `MODERN` | Moderno; sin cambios |
| Servidores stdio de Rust (`01-first-server/solution/rust`, `samples/rust`) | Llaman a `.serve(stdio())`, pero sobrescriben `supported_protocol_versions()` únicamente con `[V_2026_07_28]`. En rmcp 3.12.1, `serve_server_with_ct_inner` responde a `server/discover`, acepta la primera solicitud con `_meta` en línea completa y rechaza `initialize` porque `negotiate_protocol_version` no encuentra ninguna versión que complete el protocolo de enlace. La advertencia del inventario sobre `serve()` se aplica al lado del cliente. | Moderno según la lectura del código fuente; **NO VERIFICADO mediante ejecución** (no se aprovisionó la cadena de herramientas de Rust; no se modificó ningún archivo de Rust) |
| Python `docs_client.py` | El valor predeterminado es `PROTOCOL_VERSION` con un `send_discover` real; `--legacy-server` es opcional para un endpoint externo explícito, imprime un aviso en stderr y se rechaza para la demo incluida | Opción de compatibilidad intencional; sin cambios |
| Python `ClientSession(*streams)` en `05-AdvancedTopics/samples/queue_transport.py` | Ejecutado con `python -W error`: el descubrimiento muestra 2026-07-28, `tools/list` y `tools/call` se ejecutan correctamente, código de salida 0 | Moderno; sin cambios |
| `client_example_rust.rs` huérfano, carpetas Sampling de lesson-14 | No se tocaron | Pertenecen a la capa de eliminación |

### Evidencias de validación

Los entornos de ejecución del host se aprovisionaron en una carpeta de sesión aislada; no se modificó ningún
entorno compartido. Python 3.13.17 (paquete NuGet oficial), Node 26.14.0
(SHA-256 verificado con el `SHASUMS256.txt` oficial) y npm 11.21.3.

| Comprobación | Comando (desde el directorio indicado) | Resultado |
| --- | --- | --- |
| Línea base de Labs antes de la corrección | `pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning` en `11-MCPServerHandsOnLabs/solution` | 39 aprobadas, 1 omitida, 4 `MCPDeprecationWarning` de `server.py:99` |
| El filtro detecta el código anterior | El mismo comando con el `server.py` anterior restaurado | 4 fallidas |
| Labs después de la corrección | El mismo comando | 39 aprobadas, 1 omitida, sin advertencias (ejecución final 2026-12-04 16:42 UTC) |
| Instalación y compilación de Labs (`.github/samples.json`) | `pip check`; `python -m compileall -q .` | Sin requisitos rotos; código de salida 0 |
| Compilación stdio de TypeScript | `npm ci` y luego `npm run build` en `03-GettingStarted/05-stdio-server/solution/typescript` | Código de salida 0 |
| Protocolo stdio de TypeScript | JSON-RPC sin procesar por stdio | `server/discover` devuelve `resultType: "complete"` con `supportedVersions: ["2026-07-28"]`; `tools/list` y `tools/call` se ejecutan correctamente; `ping` y `initialize` devuelven -32601; stdout contiene únicamente JSON-RPC |
| Inspector stdio de TypeScript | CLI de Inspector 2.17.0, `--protocol-era modern`, `tools/list` y `tools/call` | Se ejecuta correctamente |
| Ejemplo de transporte de cola | `python -W error queue_transport.py` en `05-AdvancedTopics/samples` | Código de salida 0 |
| Lint de Markdown | `markdownlint-cli2` en los 7 archivos Markdown modificados, comparado con la base | 351 hallazgos antes y después; ningún hallazgo nuevo (todos preexistentes, principalmente MD013/MD022/MD032 en entradas antiguas de `changelog.md`) |
| Enlaces y fragmentos locales | Script sobre los 7 archivos Markdown modificados | 80 enlaces locales comprobados, 0 ausentes, 0 fragmentos incorrectos |

### Elementos SIN VERIFICAR y bloqueos

- **Pruebas de base de datos de Labs.** Se omite una prueba porque `TEST_DATABASE_URL` no está definido. No había PostgreSQL/pgvector activo disponible.
- **Versión fijada local de `httpx2`.** `requirements-test.txt` fija la versión 2.17.0; el único índice accesible (un proxy obsoleto de paquetes de Microsoft) llega hasta la 2.16.2 y `files.pythonhosted.org` no logra completar la negociación TLS desde este host. El conjunto de pruebas local de labs se ejecutó con la versión 2.16.2. No se usaron indicadores para omitir TLS ni instalaciones globales. **Actualización de CI upstream comunicada por el coordinador:** [trabajo de labs de Linux de la capa 1](https://github.com/microsoft/mcp-for-beginners/actions/runs/47380283122/job/145206990877) instaló exactamente `mcp==2.3.0` y `httpx2==2.17.0`; `python -m pytest -q` devolvió `39 passed, 1 skipped in 3.00s` en `2026-12-04T16:51:34.6614726Z`. Esto resuelve la ejecución offline de labs con la versión exacta fijada en CI, pero no la limitación del espejo local.
- **Inspector para el servidor de labs.** No se volvió a ejecutar para este cambio; la ejecución anterior registrada está en `VALIDATION.md`. La prueba de protocolo stdio ejercita el mismo comportamiento.
- **Modo web de Inspector.** Inspector 2.17.0 usa de forma predeterminada la era del protocolo heredado, por lo que se rechazan ejecuciones ad hoc de CLI contra servidores que solo admiten la versión moderna, a menos que se pase `--protocol-era modern`. No se modificaron los scripts ni los archivos README existentes de `npm run inspector`; los usuarios seleccionan la era moderna en la interfaz de usuario. Se registra únicamente como observación.
- **Fijación de versión de stdio de TypeScript.** `serveStdio` fija la conexión a la versión de la primera solicitud. Un `protocolVersion` no válido como primera solicitud devuelve -32022, pero no se rechaza una versión diferente después de una primera solicitud válida. Esto coincide con la nota de migración de TypeScript SDK 2.4.0 y no es un defecto del ejemplo.
- **No ejecutados en la capa 1:** ejemplos de Java, C# y Rust (no se aprovisionó JDK/Maven, .NET SDK ni la cadena de herramientas de Rust, y no se modificó ese código), además de los conjuntos de pruebas de ejemplos que la capa 1 no tocó. No interprete esto como carencias de compatibilidad ni como estado LEGACY.
- **Línea base de enlaces del repositorio (comunicada por el coordinador).** Se examinaron 8,375 archivos Markdown rastreados y 36,470 candidatos de destinos locales, tras filtrar 56 falsos positivos de código en línea. Destinos locales ausentes: inglés 0, traducciones generadas 2,413 (por ejemplo, `translations/ar/01-CoreConcepts/README.md:71` a `./mcp-2026-07-28-release-candidate.md` y `translations/ar/02-Security/README.md:492` a `./mcp-security-best-practices-2025.md`). Son anteriores a este trabajo y no se pueden editar manualmente. No se comprobaron los enlaces HTTP externos (54,630 apariciones) ni 973 enlaces con fragmentos, por lo que no se afirma que haya «cero enlaces rotos» en todo el repositorio.

### Excepciones clasificadas de grep

Intencionalmente no se produce un grep con cero coincidencias literales. Las coincidencias restantes fuera
de la lección de migración protegida son:

- Afirmaciones negativas que indican que `Mcp-Session-Id` está ausente: `03-GettingStarted/tests/*`, `02-Security/samples/cimd-dcr-auth/test/server.test.ts`, `05-AdvancedTopics/tests/test_advanced.py`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/.../test_protocol.py`, `09-CaseStudy/docs-mcp/.../test_scenarios.py` y las pruebas de Java y Rust.
- `05-AdvancedTopics/tests/test_advanced.py:195`, que afirma que `ping` y `logging/setLevel` se rechazan.
- Texto histórico o explicativo de `2025-11-25` en `01-CoreConcepts/mcp-2026-07-28.md`, `01-CoreConcepts/README.md`, `08-BestPractices/README.md`, `changelog.md`, `AUDIT_REPORT.md` y `05-AdvancedTopics/mcp-foundry-toolbox/README.md`.
- `sampling_callback` y `03-GettingStarted/tests/python/test_sampling.py` de Lesson-14 estaban presentes en la capa 1; ambos se eliminan en la capa 2.
- Todo el contenido de `translations/`, que se regenera en lugar de editarse.

### Archivos en inglés que necesitan regeneración de traducción

Solo se traduce Markdown. No se modificó `translations/`.

- `11-MCPServerHandsOnLabs/README.md`
- `11-MCPServerHandsOnLabs/01-Architecture/README.md`
- `11-MCPServerHandsOnLabs/05-MCP-Server/README.md`
- `11-MCPServerHandsOnLabs/08-Testing/README.md`
- `11-MCPServerHandsOnLabs/11-Monitoring/README.md`
- `11-MCPServerHandsOnLabs/solution/VALIDATION.md`
- `changelog.md`

Los cambios que no son Markdown (`server.py`, `tests/stdio_server.py`, `tests/test_stdio.py`,
`package.json`) y este informe de trabajo no necesitan regeneración.

## Resultados de la capa 2 (PR de eliminación)

Fecha: 2026-12-04. Rama `leestott-mcp-invalid-sample-removals`.
Base: `leestott-migrate-samples-mcp-2026-07-28` en
`1b97fd49ed6dfffbc6413ac81d1bd95d509f9261`.

El [registro de eliminaciones](#removal-ledger) documenta cada eliminación real y su
reemplazo. No hubo actualización del SDK, nuevo ejemplo curricular ni edición manual de traducciones.

### Evidencias de validación de las eliminaciones

Entorno local: CPython 3.13.17 aislado; MCP 2.3.0, pytest 9.2.0,
PyJWT 2.15.1, python-dotenv 1.2.2, OpenAI **3.60.0** y httpx2 **2.16.2**.
La versión del proveedor es un sustituto de diagnóstico, no la versión 3.61.0 de OpenAI
fijada en el repositorio; consulte la limitación a continuación. No se degradó ningún manifiesto.
Node 26.14.0 ejecuta directamente el iniciador de Inspector 2.17.0 almacenado en caché, con
`MCP_CATALOG_PATH` limitado a los artefactos de la sesión, en lugar de al directorio personal del usuario.
Todos los comandos siguientes se ejecutan desde la raíz del repositorio, salvo que se indique lo contrario.

| Comprobación | Comando o evidencia | Resultado |
| --- | --- | --- |
| Regresiones específicas de continuación/autenticación | `python -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning 03-GettingStarted/tests/python/test_mrtr.py 03-GettingStarted/tests/python/test_auth.py --tb=short` | 11 aprobadas en 4.20 s; sin advertencias |
| Conjunto de pruebas de Python restante del Módulo 03 | Los mismos indicadores de advertencia con `03-GettingStarted/tests/python 03-GettingStarted/samples/python --tb=short` | 47 aprobadas en 39.72 s; stdio/HTTP del SDK real, límite del proveedor directo simulado, sin advertencias |
| Recopilación, dependencias y sintaxis | `python -m pytest -q --collect-only 03-GettingStarted/tests/python 03-GettingStarted/samples/python`; `python -m pip check`; `python -m compileall -q 03-GettingStarted` | 47 recopiladas; sin requisitos rotos; código de salida 0 |
| Selección del conjunto de pruebas y registro | `python -m unittest discover -s .github/scripts -p "test_*.py" -v`; `python .github/scripts/samples_ci.py --full --report <session-artifact>` | 51 aprobadas; se seleccionaron 30 raíces de conjuntos de pruebas ejecutables; ninguna raíz de ejemplo retirada |
| Reemplazo MRTR actual existente | `python -W error 05-AdvancedTopics/samples/advanced_client.py` | Código de salida 0; `Protocol: 2026-07-28 complete`, siete herramientas, resultados de recursos/indicaciones, `beginner brief about weather`, tres observaciones |
| Inspector, accesorio exclusivo de pruebas | `node $Inspector --cli --protocol-era modern --transport stdio --method tools/list $Python 03-GettingStarted/tests/python/mrtr_fixture.py`; repetir con `--method tools/call --tool-name list_records` | Enumera `record` y `list_records`; devuelve una lista vacía, `isError: false`; código de salida 0 |
| Inspector, servidor MRTR restante | El mismo comando `tools/list` con `05-AdvancedTopics/samples/advanced_server.py` | Siete herramientas actuales; código de salida 0. La elicitación interactiva se ejercitó con el cliente/pruebas del SDK, no con esta llamada de CLI |
| Todos los enlaces y anclas locales en inglés | `md_link_audit.py --english` de solo lectura de la sesión de la capa 1, con el informe JSON en esta sesión | 177 archivos Markdown en inglés, 1,696 enlaces locales, 0 destinos ausentes, 0 fragmentos incorrectos; no se obtuvieron 1,061 enlaces externos |
| Destinos locales de todo el repositorio | Auditoría PowerShell en línea/referencias del coordinador, después de preparar las eliminaciones | 8,372 archivos Markdown, 36,370 candidatos de destinos locales, 0 destinos ausentes en inglés; 2,468 ausentes en traducciones generadas |
| Archivos protegidos y eliminaciones | `git diff --cached --exit-code` para las traducciones, imágenes traducidas, la lección what's-changed y ambas lecciones de reemplazo del Módulo 05; comprobaciones de existencia del sistema de archivos para todas las rutas eliminadas | Contenido protegido sin cambios; destinos eliminados ausentes |

Cobertura conservada: `input_required` intermedio y resultados completos, descubrimiento,
indicaciones de caché, errores de versión no compatible, falta de capacidad de elicitación,
estado manipulado/expirado, argumentos modificados, reutilización de la herramienta incorrecta, vinculación
del sujeto autenticado, entrada aceptada/rechazada/cancelada y repetición idéntica.
Los reintentos de autorización sin procesar ahora usan IDs JSON-RPC nuevos. Las afirmaciones
existentes del protocolo sobre encabezados/métodos eliminados siguen intactas.

### Limitaciones restantes de las eliminaciones

- **El lint de Markdown no está limpio.** El `markdownlint-cli2` predeterminado en los diez
  archivos Markdown modificados informa 757 hallazgos, frente a 747 en la base de la
  capa 1. Solo aparece MD013 (longitud de línea de 80 columnas) en las líneas añadidas, principalmente
  en las tablas de inventario/evidencias requeridas; no hay nuevos incumplimientos de reglas que no sean de longitud.
  El repositorio recomienda longitudes razonables, no un límite estricto. No se reescribió
  el formato existente como parte de esta capa de eliminación.
- **Conjunto exacto de dependencias locales: SIN VERIFICAR.** El proxy de paquetes configurado
  solo ofrece OpenAI hasta la versión 3.60.0, por lo que falla la instalación del requisito
  `openai==3.61.0` sin modificar. PyPI directo no logra completar la negociación TLS con
  `files.pythonhosted.org`. La ejecución de 47 pruebas usa OpenAI 3.60.0 para diagnóstico;
  no establece la versión exacta fijada del proveedor. No se utilizó ninguna opción insegura para omitir TLS,
  cambio en la configuración de la máquina compartida ni cambio de versión fijada en el repositorio.
- **Es necesario regenerar las traducciones generadas.** Los 2,468 destinos locales
  ausentes incluyen los 2,413 de la línea base más **55 enlaces obsoletos nuevos**:
  `translations/<language>/03-GettingStarted/02-client/README.md` todavía enlaza
  a `../../../../03-GettingStarted/02-client/client_example_rust.rs`.
  El código fuente del cliente en inglés ahora apunta a la solución ejecutable. Regenere
  las 55 versiones correspondientes en lugar de editarlas a mano o conservar un sustituto de código falso.
- **Alcance de los enlaces.** La auditoría de expresiones regulares de todo el repositorio no accede a sus 54,491
  candidatos de enlaces externos ni valida sus 981 candidatos con fragmentos.
  La auditoría de inglés independiente valida los fragmentos locales de Markdown, no todas las
  anclas traducidas ni un sitio renderizado completo. Los recuentos de candidatos difieren
  de la auditoría inicial porque los falsos positivos de código en línea se filtran antes.
  Esto significa cero referencias locales rotas en inglés, no cero en todo el repositorio.
- **Entornos de ejecución de ejemplos sin cambios.** Rust, Java y C# no se ejecutaron localmente;
  no está instalado el SDK correspondiente y su código fuente no se modificó.
  Las llamadas activas al proveedor y la autorización en la nube siguen **SIN VERIFICAR** sin
credenciales. El nuevo accesorio es solo para pruebas, no una nueva lección implementable.
- **No se afirma que grep literal dé cero resultados.** Las palabras de funciones eliminadas
  permanecen en pruebas negativas, registros históricos, explicaciones de obsolescencia,
  la lección protegida what's-changed, traducciones inmutables y el nombre de la
  herramienta Apps. Se eliminaron las implementaciones activas de Sampling de la lección 14; los nombres
  no se ocultaron para fabricar un recuento de cero.

### Fuentes en inglés para regenerar la capa 2

Regenera estas fuentes en inglés modificadas en los idiomas generados que se indican
abajo; no edites a mano los archivos traducidos:

- `README.md`
- `study_guide.md`
- `changelog.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/02-client/README.md`
- `03-GettingStarted/10-advanced/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/15-mcp-apps/README.md`
- `03-GettingStarted/tests/python/README.md`

Concilia o elimina las contrapartes generadas obsoletas de estas fuentes eliminadas
mediante el flujo de trabajo de traducción:

- `03-GettingStarted/14-sampling/code/python/README.md`
- `03-GettingStarted/14-sampling/solution/README.md`
- `03-GettingStarted/14-sampling/solution/python/README.md`

Este informe de trabajo y los archivos de accesorios/configuración/pruebas que no son Markdown no
necesitan regeneración de traducciones. Los enlaces generados existentes pueden seguir obsoletos
hasta que se ejecute ese flujo de trabajo; en esta PR no se presentan falsamente como corregidos.

### Solicitud de limpieza de traducciones: bloqueada

Una solicitud de seguimiento pidió eliminar las traducciones obsoletas. Una comprobación de rutas rastreadas
encontró **165 archivos traducidos realmente huérfanos**: las tres rutas de README en inglés eliminadas
mencionadas arriba tienen contrapartes en los 55 idiomas generados.
Los 55 README raíz traducidos de la lección 14 todavía tienen una fuente en inglés (ahora
la nota de reemplazo), al igual que las 55 lecciones de cliente que contienen enlaces obsoletos a Rust.
Esos 110 archivos necesitan regenerarse, no eliminarse por completo.

El flujo de trabajo documentado de Co-op Translator no está presente en esta rama:
`.github/workflows/` contiene solo `samples-ci.yml`. La lista activa de flujos de trabajo del repositorio
tampoco tiene un flujo de traducción/limpieza. En consecuencia,
no se pudo ejecutar la limpieza automatizada. No se editaron manualmente archivos generados ni se usó
una solución alternativa con un script de eliminación. Los responsables del mantenimiento del repositorio deben restaurar
el proceso de traducción aprobado para conciliar los 165 archivos huérfanos y
regenerar las fuentes afectadas; esta PR no afirma que eso haya ocurrido.

## Resultados de la capa 3 (PR de funciones)

Fecha: 2026-12-04. Los nuevos ejemplos usan las versiones fijadas de destino existentes en el repositorio en lugar
de degradar a las versiones mínimas que admiten soporte inicial. No se editan traducciones generadas.

### Ejemplo de núcleo sin estado

Añadido [03.17](../03-GettingStarted/17-stateless-core/README.md) con servidores de Python,
TypeScript y C#, y clientes SDK. Dos escuchas HTTP independientes
comparten un almacén acotado en proceso; una tercera escucha reenvía las solicitudes por turnos.
Esto demuestra que los identificadores funcionan entre escuchas, no el almacenamiento duradero en procesos separados.
Todas las escuchas están limitadas a loopback. Las credenciales didácticas públicas no son
autenticación real, y `clientInfo` nunca proporciona el propietario.

| Implementación | Nuevas versiones fijadas | Evidencia de compilación/ejecución | Inspector 2.17.0, STDIO moderno |
| --- | --- | --- | --- |
| Python | mcp 2.3.0; uvicorn 0.54.0; httpx2 2.17.0 | Cinco pruebas aprobadas en Python 3.13.17 con `-W error`; httpx2 local era 2.16.2, por lo que la validación HTTP con la versión exacta está **SIN VERIFICAR** | `tools/list` y `tools/call create_basket` se aprobaron en el mismo entorno de diagnóstico |
| TypeScript | cliente/servidor/núcleo modular 2.4.0; adaptador node 2.1.2; zod 4.6.7; TypeScript 6.0.3 | `npm run build`; cinco pruebas aprobadas en Node 26.14.0 | `tools/list` y `tools/call create_basket` se aprobaron |
| C# | ModelContextProtocol / AspNetCore 2.4.0; net10.0 | Compilación del SDK 10.0.404: cero advertencias/errores; cinco pruebas aprobadas | `tools/list` y `tools/call create_basket` se aprobaron |

Los comandos están en el README de cada lenguaje. El controlador de pruebas común de biblioteca estándar
ejecuta implementaciones SDK reales y registra tráfico HTTP real del cliente SDK.
Verifica la detección, los metadatos en cada solicitud, los encabezados de enrutamiento coincidentes,
`complete`, las sugerencias de lista de herramientas privadas/con TTL cero, el orden estable de herramientas,
la versión no admitida (`-32022`), la falta de metadatos (`-32602`), la discrepancia del encabezado
con nombre (`-32020`), la continuación entre réplicas, la denegación al propietario incorrecto, las claves de documento no permitidas,
las adiciones idempotentes y el rechazo en el límite HTTP local.
Procesos STDIO nuevos prueban de forma independiente el rechazo de la versión de apertura.

La revisión detectó un error en la pasarela de TypeScript que la normalización de encabezados del
registrador de pruebas ocultaba. Las solicitudes fragmentadas directas reprodujeron un HTTP 500 antes
de la corrección. Ahora la pasarela elimina el encabezado entrante `Transfer-Encoding`
junto con `Content-Length` antes de reenviar su cuerpo almacenado en búfer con `fetch`.
La prueba compartida entre réplicas envía solicitudes reales fragmentadas de creación y continuación
directamente a través de las tres pasarelas, sin el registrador.

La restauración de la versión exacta de Python falló con el proxy configurado porque se detiene
en httpx2 2.16.2. Un reintento seguro contra PyPI encontró la versión 2.17.0, pero falló el protocolo de enlace TLS
con files.pythonhosted.org. No se redujeron las versiones fijadas ni se desactivó la verificación TLS.
La CI con la versión exacta se aprobó posteriormente, como se indica más abajo. Los registros de cierre de C# de Inspector incluyen la cancelación de su suscripción automática; los comandos terminan con código cero.
Esto no es una advertencia de obsolescencia ni una lección de suscripciones probada.


### Ejemplo de varios viajes de ida y vuelta

Añadido [03.18](../03-GettingStarted/18-multi-round-trip/README.md) en los mismos tres
idiomas y con las mismas versiones fijadas de SDK/tiempo de ejecución. La herramienta de solo lectura `preview_note`
solicita una opción de estilo no sensible. Python/TypeScript muestran reintentos explícitos;
C# usa el controlador de entrada del SDK. Todos los clientes esperan una decisión.

| Implementación | Protección del estado y gestión de capacidades | Evidencia de compilación/ejecución | Inspector 2.17.0 |
| --- | --- | --- | --- |
| Python | `RequestStateSecurity` del SDK, clave aleatoria, vinculación de llamador/solicitud, TTL de diez minutos; control explícito de capacidad de formulario | Cinco pruebas aprobadas con `-W error`; httpx2 local 2.16.2 significa que la validación exacta de 2.17.0 está **SIN VERIFICAR** | Detección STDIO moderna y `tools/list` aprobados |
| TypeScript | Códec firmado del SDK, clave aleatoria, vinculación de llamador/método, herramienta/tema comprobados, TTL; el SDK controla cada solicitud de entrada nueva | Compilación aprobada; cinco pruebas aprobadas | Detección STDIO moderna y `tools/list` aprobados |
| C# | Protección de datos efímera y con límite de tiempo, vinculación de llamador/método/herramienta/tema; excepción explícita de capacidad | Compilación: cero advertencias/errores; cinco pruebas aprobadas | Detección STDIO moderna y `tools/list` aprobados |

La cobertura incluye resultados sin procesar de `input_required` y `complete`, falta de capacidad de formulario/solo URL,
comprobaciones de capacidad al volver a solicitar, aceptar/rechazar/cancelar, estilo no válido,
respuesta ausente, estado modificado, vencimiento, llamador/tema diferente y
reproducción segura de la vista previa de solo lectura. Se ejercitan clientes SDK reales mediante
STDIO y HTTP, incluido el rechazo/cancelación/entrada no reconocida. El tráfico HTTP
registrado demuestra ID de reintento nuevos, eco exacto del estado, argumentos sin cambios,
`inputResponses`, capacidades de formulario, metadatos y encabezados de enrutamiento.
Las ejecuciones de Inspector demuestran únicamente la detección, **no** la finalización interactiva.

Python y C# rechazan la falta de capacidad de formulario en cada llamada a herramienta. TypeScript
controla una solicitud de entrada nueva; un resultado completo después de una respuesta existente no
necesita otra comprobación de capacidad de entrada. Ningún lenguaje trata la integridad del estado como
una garantía de uso único. Los tokens de TypeScript están firmados, no cifrados. Todas las claves
son locales al proceso; no se afirma haber probado identidad de producción, almacenamiento duradero de nonce, servicio de claves distribuido
ni proveedor externo.

### Brechas pendientes y límites de validación

- La implementación P1 y la paridad del lenguaje principal están presentes. La ejecución de dependencias exactas
  de Python sigue siendo un bloqueo del entorno local, no una brecha del SDK;
  posteriormente se aprobaron en Linux CI las versiones exactas fijadas para ambos nuevos ejemplos de Python.
  La CI de Linux de la capa 2 instaló mcp 2.3.0 por separado y aprobó 47 pruebas compartidas
  ([ejecución 47383895934](https://github.com/microsoft/mcp-for-beginners/actions/runs/47383895934));
  eso no es evidencia para estos nuevos ejemplos ni para httpx2 2.17.0.
- P2: se aplazan las suscripciones, Tasks, la propagación de OpenTelemetry, los ejercicios avanzados de JSON Schema,
  el aislamiento de aciertos de caché y la paridad adicional de idiomas para Apps/autenticación.
  No se duplican los ejemplos existentes de Apps/CIMD de TypeScript.
  La limitación de la extensión de cliente moderno de Java 2.2 sigue siendo la brecha establecida
  por separado en las notas de publicación; no se infirieron nuevas afirmaciones sobre SDK no compatibles.
- Ambas familias están registradas en el mecanismo existente de CI de ejemplos. Los cambios del controlador compartido
  seleccionan los seis ejemplos; las pruebas específicas de lección seleccionan las
  tres variantes de idioma correspondientes. La suite del selector aprueba 53 pruebas.
- Los ocho README nuevos pasan markdownlint-cli2 0.24.2 con MD013 desactivado
  porque este repositorio no impone un límite estricto de longitud de línea. Se excluye la documentación
  `node_modules` de las dependencias.
- Los destinos locales en inglés y los fragmentos de encabezado se comprueban por separado de
  las URL externas y las traducciones generadas. La auditoría de las fuentes preparadas comprobó
  185 archivos en inglés y 1.748 enlaces locales: cero destinos faltantes y cero
  fragmentos incorrectos; no se consultaron 1.087 enlaces externos. La disponibilidad HTTP externa y
  la reparación de traducciones generadas siguen **SIN VERIFICAR** aquí; sigue vigente el bloqueo
  de limpieza de la capa 2. No se afirma que no haya enlaces rotos en todo el repositorio.
- La auditoría repetida de patrones en archivos rastreados sigue encontrando explicaciones históricas,
  pruebas negativas, contenido de compatibilidad existente y traducciones generadas.
  Los servidores nuevos no implementan operaciones eliminadas; las aserciones de ausencia en el
  controlador compartido son intencionales. No se borró el inventario histórico para
  fabricar un resultado literal de cero coincidencias.

### Seguimiento de seguridad

La clasificación de problemas abiertos no encontró ningún problema abierto ordinario que informara de un defecto de seguridad.
Las alertas de Dependabot 1599/1601 identifican `python-dotenv==1.2.1` en la solución
de cliente de modelos de Python y autenticación con ámbito. Un commit aparte fija ambos en 1.2.2,
la primera versión corregida para
[GHSA-mf9w-mj56-hr94 / CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
Las seis pruebas específicas de cliente de modelos/autenticación se aprobaron con las advertencias tratadas como errores.
Estos ejemplos cargan archivos dotenv; no se encontró uso de las API de reescritura afectadas del aviso,
por lo que no se afirma que los ejemplos sean explotables.

Las comprobaciones activas de GitHub informan que 1599/1601 siguen abiertas hasta que esta corrección llegue a la rama
predeterminada y se vuelvan a analizar. Las alertas 1602/1603 ya están corregidas tras llegar a main la eliminación
de la lección 14; la 1310 ya está corregida. No se descartó manualmente ninguna alerta.

La restauración final de npm también reveló dos avisos transitivos de `cross-spawn` en
ambos archivos de bloqueo nuevos de TypeScript: crítico
[GHSA-ghv9-86vm-4v8m](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
y alto [GHSA-m6qr-m48x-3xhh](https://github.com/advisories/GHSA-m6qr-m48x-3xhh).
Ambos afectan a la versión resuelta 7.0.6 y están corregidos en 7.1.0. Los clientes de ejemplo
ejecutan binarios fijos en lugar de aceptar comandos arbitrarios; el hallazgo de la dependencia
no afirma que se haya demostrado una explotación del ejemplo.

El mirror configurado de npm no tiene la versión 7.1.0 y falló TLS con el registro directo de npm.
Siguiendo la convención existente de la lección 3.05, ambos manifiestos nuevos ahora sustituyen
`cross-spawn` por el archivo de lanzamiento ascendente de la versión 7.1.0 en el commit inmutable
`515dc55a97592a3d96745b8ed47d084baff00f1f`. La etiqueta de lanzamiento anotada se comprobó
a través de GitHub; la etiqueta no está verificada con GPG. npm generó las entradas del archivo de bloqueo y
los valores de integridad SHA-512, y `npm ci` verificó el archivo. `npm ls cross-spawn`
informa solo de 7.1.0 en cada ejemplo. Ambas compilaciones y las diez pruebas de TypeScript
se aprobaron de nuevo. Las versiones fijadas del SDK de MCP no cambian.

Una ejecución posterior de `npm audit --json` falló con HTTP 429 en el proxy de auditoría
configurado. No se intentó la auditoría duplicada del segundo ejemplo después de ese límite
de solicitudes. Por tanto, una auditoría npm completa nueva está **SIN VERIFICAR**; no se afirma que no haya vulnerabilidades.
Los rangos de los dos avisos específicos y la versión corregida en origen se
verificaron de manera independiente con GitHub.

### Evidencia de CI tras abrir la PR de funciones

[Ejecución 47389520063](https://github.com/microsoft/mcp-for-beginners/actions/runs/47389520063)
se completó correctamente en la revisión `271314b463f09e460101b68ab10130c1373491f5`,
antes del seguimiento independiente de cross-spawn. Se aprobaron los seis trabajos de los nuevos ejemplos.
El trabajo sin estado de Python `145239511138` instaló `httpx2==2.17.0` y aprobó
cinco pruebas en 5.978 s; el trabajo de MRTR `145239511018` instaló la misma versión exacta fijada y
aprobó cinco pruebas en 9.536 s. Esto resuelve la ejecución con la versión exacta para esas
fuentes de Python sin cambios, sin ocultar la limitación del mirror local.
El trabajo compartido de Python `145239515462` instaló dotenv 1.2.2 y aprobó 47 pruebas.
Los cambios posteriores de TypeScript que solo afectan a dependencias se compilaron y probaron
localmente; esta ejecución anterior de CI no constituye evidencia para sus archivos de bloqueo finales.

### Fuentes en inglés para regenerar la capa 3

- `README.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/17-stateless-core/README.md`
- `03-GettingStarted/17-stateless-core/solution/python/README.md`
- `03-GettingStarted/17-stateless-core/solution/typescript/README.md`
- `03-GettingStarted/17-stateless-core/solution/dotnet/README.md`
- `03-GettingStarted/18-multi-round-trip/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/python/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/typescript/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/dotnet/README.md`
- `study_guide.md`
- `changelog.md`

El informe de trabajo y los archivos de código/configuración/pruebas no requieren traducción.
La capa de eliminación ya se integró mediante el PR 1353; el PR de la función tiene como destino main
sin rebase ni volver a incluir esas eliminaciones.

## Separación de PR y regeneración de traducciones

1. `chore(samples): migrate to MCP spec 2026-07-28`: este inventario, las migraciones
   residuales, las pruebas/documentación dependientes y las pruebas de validación reales.
2. `chore(content): remove samples invalid under MCP 2026-07-28`: eliminaciones dentro del alcance
   aprobado, notas de reemplazo, enlaces y registros de suites; enumerar los motivos.
3. `feat(samples): add MCP 2026-07-28 samples`: primero, muestras P1; un commit por
   muestra nueva, paridad de lenguajes ejecutable y, luego, P2 solo cuando sea compatible y esté verificada.

Cada PR debe incluir sus tablas pertinentes, los cambios de versión reales (incluido
«ninguno» si las versiones fijadas ya coinciden), pruebas de ejecución, brechas sin resolver y los
archivos exactos en inglés que requieren regenerar las traducciones.
Los PR posteriores dependen de la capa anterior; no integres contenido nuevo antes de que se revise la
capa de eliminación. No integres ningún PR automáticamente.

La lista real de fuentes en inglés de la capa 1 está en
[Resultados de la capa 1](#english-files-needing-translation-regeneration); la lista de la capa 2
está en [Resultados de la capa 2](#english-sources-for-layer-2-regeneration).
La capa 3 debe agregar su propia lista `git diff --name-only`. Los
idiomas generados correspondientes son: ar, bg, bn, cs, da, de, el, en, es, et, fa, fi, fr, he, hi, hr,
hu, id, it, ja, km, kn, ko, lt, ml, mr, ms, my, ne, nl, no, pa, pcm, pl, pt-BR,
pt-PT, ro, ru, sk, sl, sr, sv, sw, ta, te, th, tl, tr, uk, ur, vi, zh-CN,
zh-HK, zh-MO, zh-TW.

También puede ser necesario regenerar las migraciones en inglés anteriores a esta instantánea:
2,896 traducciones coincidentes todavía contienen terminología del protocolo. Ese número es
una señal del inventario, no una prueba de que todas esas traducciones sean incorrectas.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->