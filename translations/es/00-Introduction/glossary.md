# Glosario de MCP

Usa este glosario cuando no conozcas un término y luego vuelve a la
[guía de estudio](../study_guide.md) o a la [introducción](./README.md).
Las definiciones describen MCP, no la interfaz de una aplicación anfitriona en particular.
Las tres últimas entradas nombran productos de Microsoft Foundry y un patrón de curso.

Esta lección se basa en la [especificación de MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Las referencias al protocolo que aparecen a continuación se verificaron el 3 de diciembre de 2026.

## Buscar un término

[MCP](#model-context-protocol-mcp), [anfitrión](#host), [cliente](#client),
[servidor](#server), [LLM](#large-language-model-llm), [agente](#agent),
[herramienta](#tool), [recurso](#resource), [mensaje de solicitud](#prompt),
[contexto](#context), [transporte](#transport), [stdio](#stdio),
[HTTP en streaming](#streamable-http), [SSE](#server-sent-events-sse),
[JSON-RPC](#json-rpc), [esquema](#schema), [SDK](#software-development-kit-sdk),
[descubrimiento](#discovery), [capacidad](#capability),
[metadatos de solicitud](#request-metadata), [tipo de resultado](#result-type),
[sin estado](#stateless), [solicitud de información](#elicitation),
[MRTR](#multi-round-trip-requests-mrtr), [extensión](#extension),
[tarea](#task), [autenticación](#authentication),
[autorización](#authorization), [OAuth](#oauth), [token](#access-token),
[ámbito](#scope), [PKCE](#proof-key-for-code-exchange-pkce),
[JWT](#json-web-token-jwt), [CIMD](#client-id-metadata-document-cimd),
[DCR](#dynamic-client-registration-dcr),
[inyección de instrucciones](#prompt-injection), [anotación de herramienta](#tool-annotation),
[paginación](#pagination), [RAG](#retrieval-augmented-generation-rag),
[incrustación](#embedding), [raíces](#roots), [muestreo](#sampling),
[Foundry Toolkit](#foundry-toolkit), [Foundry Toolbox](#foundry-toolbox),
[puente de MCP](#mcp-bridge)

## Model Context Protocol (MCP)

Protocolo abierto para intercambiar contexto e invocar capacidades entre
aplicaciones y servidores. MCP estandariza el límite entre cliente y servidor, no la
API que se usa para invocar un modelo. Empieza con la [introducción](./README.md).

## Anfitrión

La aplicación que coordina la interfaz de usuario, el acceso al modelo, los permisos
y los clientes de MCP. Por ejemplo, un editor puede ser un anfitrión. El anfitrión decide si
envía una llamada a herramienta propuesta por un modelo; el modelo no es en sí el cliente de MCP.

## Cliente

Componente del protocolo creado por un anfitrión para comunicarse con un servidor de MCP.
Un anfitrión puede gestionar varios clientes, cada uno asociado a un servidor diferente.
Aprende la diferencia en [conceptos básicos](../01-CoreConcepts/README.md).

## Servidor

Proceso local o servicio remoto que expone capacidades de MCP, como herramientas,
recursos y mensajes de solicitud. Un servidor de calculadora puede ofrecer una herramienta `add` sin
ejecutar un LLM. Prueba el [primer servidor](../03-GettingStarted/01-first-server/README.md).

## Modelo de lenguaje grande (LLM)

Modelo que procesa y genera lenguaje. Una aplicación puede proporcionar a un LLM
descripciones de herramientas y pedirle que proponga llamadas. La aplicación sigue controlando
la ejecución y qué resultados se comparten con el modelo.

## Agente

Flujo de trabajo de una aplicación que utiliza un modelo para ayudar a elegir acciones orientadas a un objetivo.
Un agente puede usar herramientas de MCP, pero MCP no define su ciclo de planificación ni
le concede automáticamente permiso para actuar.

## Herramienta

Operación con nombre que un cliente puede invocar con argumentos estructurados, como
`add(a, b)` o una búsqueda de documentos. Las herramientas pueden tener efectos secundarios. Un esquema de entrada
describe los argumentos válidos; no establece el permiso para ejecutarlos.

## Recurso

Datos expuestos por un servidor mediante un URI, como un documento o un esquema de base de datos.
Una plantilla de recurso describe una familia de URI con parámetros. Conocer el URI de un
recurso no concede acceso a su contenido.

## Mensaje de solicitud

En el uso habitual de la IA, entrada o instrucciones proporcionadas a un modelo. Un **mensaje de solicitud de MCP**
es una plantilla de mensaje reutilizable proporcionada por un servidor que un cliente puede recuperar,
opcionalmente con argumentos. Recuperar un mensaje de solicitud no invoca por sí mismo un modelo.
Compara [herramientas, recursos y mensajes de solicitud](../04-PracticalImplementation/README.md).

## Contexto

Información proporcionada para ayudar a un modelo o aplicación a realizar una tarea, como un
extracto de un documento o el resultado de una herramienta. El contexto no es automáticamente confiable y
no anula los permisos. Explora el
[contexto explícito](../05-AdvancedTopics/mcp-root-contexts/README.md).

## Transporte

Mecanismo que transporta los mensajes del protocolo. MCP define los enlaces stdio y HTTP en
streaming; ambos transportan la misma semántica básica de mensajes. Consulta el
[resumen de transportes](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports) oficial.

## stdio

Entrada estándar y salida estándar, que se usan para intercambiar mensajes con un
subproceso iniciado por el cliente. Envía los registros de diagnóstico al error estándar (`stderr`),
no a la salida estándar del protocolo (`stdout`). Prueba la
[lección sobre stdio](../03-GettingStarted/05-stdio-server/README.md).

## HTTP en streaming

Transporte HTTP estándar para MCP. Cada mensaje es una solicitud HTTP POST a un
punto de conexión de MCP; una respuesta puede ser JSON o un flujo SSE asociado a la solicitud. No
requiere una sesión del protocolo MCP. Prueba el
[streaming HTTP](../03-GettingStarted/06-http-streaming/README.md).

## Eventos enviados por el servidor (SSE)

Formato de respuesta HTTP para transmitir eventos desde un servidor. HTTP en streaming
puede usar el encuadre SSE; no es lo mismo que el transporte HTTP+SSE obsoleto.
Una respuesta SSE no demuestra que un modelo esté transmitiendo texto generado.

## JSON-RPC

Formato de mensajes estructurados para solicitudes, respuestas, errores y notificaciones.
MCP usa JSON-RPC 2.0. Una solicitud tiene un ID para poder asociarla a su respuesta; una
notificación no solicita una respuesta.

## Esquema

Descripción legible por máquina de una estructura de datos. Los esquemas de entrada de herramientas usan
JSON Schema para describir argumentos, como propiedades obligatorias y tipos numéricos.
La validación comprueba la estructura, no si una operación está autorizada.

## Kit de desarrollo de software (SDK)

Biblioteca y herramientas de apoyo para implementar un cliente o servidor en un
lenguaje de programación. Las versiones de paquetes SDK y las revisiones de la especificación de MCP
son identificadores distintos. Comprueba por separado las dependencias del ejemplo y la revisión del
protocolo compatible en [Primeros pasos](../03-GettingStarted/README.md).

## Descubrimiento

Búsqueda de las versiones y capacidades que anuncia un servidor mediante
`server/discover`. El descubrimiento no es autenticación, y la compatibilidad anunciada no es
permiso para invocar una herramienta. Consulta
[descubrimiento de servidores](https://modelcontextprotocol.io/specification/2026-07-28/server/discover).

## Capacidad

Declaración de que un cliente o servidor admite una funcionalidad. Los clientes incluyen sus
capacidades en cada solicitud; los servidores las anuncian mediante el descubrimiento.
Una funcionalidad opcional requiere la compatibilidad correspondiente en ambos lados.
Consulta la [arquitectura](https://modelcontextprotocol.io/specification/2026-07-28/architecture) oficial.

## Metadatos de solicitud

Información del protocolo transportada en los campos `_meta` de una solicitud, incluida su
versión y las capacidades del cliente. HTTP en streaming también replica campos seleccionados
en los encabezados. Los metadatos no prueban la identidad de quien realiza la llamada.

## Tipo de resultado

Campo `resultType` que identifica el tipo de resultado satisfactorio del protocolo,
como `complete` o `input_required`. Un error JSON-RPC es una respuesta de error independiente,
no un resultado satisfactorio. Obtén más información en la
[lección sobre las funcionalidades del protocolo](../05-AdvancedTopics/mcp-protocol-features/README.md).

## Sin estado

Cada solicitud del protocolo es autónoma, en vez de depender de una negociación
de inicialización previa o de una sesión del protocolo. Las aplicaciones pueden seguir gestionando
el estado explícitamente, por ejemplo, mediante identificadores autorizados. Sin estado no
significa que todas las operaciones se puedan repetir o que sea seguro reintentarlas.

## Solicitud de información

Forma en que un servidor puede solicitar información adicional al usuario como parte de una respuesta.
El anfitrión presenta la solicitud y recopila la información aprobada. En el protocolo
actual, esto utiliza el patrón MRTR, no una llamada de retorno no solicitada del servidor.

## Solicitudes de múltiples viajes de ida y vuelta (MRTR)

Patrón en el que un servidor devuelve `input_required`, el cliente obtiene la
información solicitada y el cliente vuelve a intentar la operación con las respuestas de entrada
y un estado de solicitud opaco. La nueva solicitud también debe estar autorizada.
Consulta la [definición oficial de MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).

## Extensión

Adición opcional a MCP que requiere compatibilidad explícita con la capacidad.
Las extensiones no están disponibles automáticamente en todos los anfitriones o servidores.
Algunos ejemplos son Tasks y MCP Apps; consulta el
[resumen de la especificación](https://modelcontextprotocol.io/specification/2026-07-28).

## Tarea

En la extensión opcional Tasks, operación de larga duración representada por un
identificador que un cliente puede usar para consultar el progreso y recuperar el resultado.
No es lo mismo que una llamada a herramienta habitual ni que un ejercicio del curso.
Lee [conceptos básicos](../01-CoreConcepts/README.md) antes de usar la extensión.

## Autenticación

Determinar quién o qué realiza una solicitud. Por ejemplo, validar una credencial
puede establecer la identidad de quien realiza la llamada. Esto es distinto de decidir
qué operación concreta puede realizar esa identidad.

## Autorización

Decidir a qué puede acceder o qué puede hacer un solicitante autenticado. Aplícala a cada
operación y recurso solicitado, no solo en el momento de la conexión.
Empieza por [seguridad de MCP](../02-Security/README.md).

## OAuth

Marco de trabajo para el acceso delegado mediante tokens de acceso. En el flujo de
autorización HTTP de MCP, el servidor MCP es un servidor de recursos protegidos y el cliente MCP
obtiene tokens de un servidor de autorización. OAuth por sí solo no es un protocolo de inicio
de sesión de usuario; OpenID Connect añade una capa de identidad.
Consulta [autorización de MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
y el [ejercicio sobre OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md).

## Token de acceso

Credencial presentada a un servicio protegido. Un servidor debe validar el
token, incluidos su emisor, audiencia prevista, caducidad y permisos aplicables.
Nunca registres tokens ni reenvíes a otro servicio, como atajo, un token destinado a
un servicio concreto.

## Ámbito

Permiso con nombre solicitado o concedido mediante un flujo de autorización.
Un ámbito limita el acceso; no sustituye las comprobaciones de los datos o la
operación concretos. Solicita solo los permisos necesarios.

## Clave de prueba para el intercambio de código (PKCE)

Protección de OAuth que vincula el intercambio de un código de autorización a un
secreto generado por el cliente, denominado verificador de código. La solicitud de autorización envía
un desafío derivado; la solicitud del token demuestra que se conoce el verificador.
La autorización de MCP utiliza el método de desafío S256.

## JSON Web Token (JWT)

Formato para representar declaraciones, que suele usarse para tokens de acceso. Un JWT firmado
no es confiable solo porque se pueda decodificar: verifica su firma, emisor,
audiencia, caducidad y permisos aplicables antes de aceptarlo.
Consulta [autenticación sencilla](../03-GettingStarted/11-simple-auth/README.md).

## Documento de metadatos del ID de cliente (CIMD)

Documento de metadatos de cliente OAuth que se recupera mediante una URL HTTPS usada como ID de cliente.
El servidor de autorización valida el documento y sus URI de redirección
registrados. El documento describe a un cliente; no concede acceso a datos.
Consulta [autorización de MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Registro dinámico de clientes (DCR)

Mecanismo de OAuth para registrar un cliente mediante programación. DCR está obsoleto
en MCP 2026-07-28; las nuevas integraciones deben usar documentos de metadatos del ID de cliente
o el registro previo, según corresponda. El
[ejemplo comparativo](../02-Security/samples/cimd-dcr-auth/README.md)
conserva una vía heredada con fines didácticos, no como opción predeterminada para nuevos proyectos.

## Inyección de instrucciones

Contenido no confiable que intenta desviar a un modelo o una aplicación de
sus instrucciones previstas. Una página recuperada o el resultado de una herramienta pueden contener
dicho contenido. Trata el texto externo como datos y aplica los permisos fuera del modelo.
Explora los [controles de seguridad](../02-Security/mcp-security-controls.md).

## Anotación de herramienta

Indicaciones en metadatos sobre una herramienta, como `readOnlyHint`, `destructiveHint` o
`idempotentHint`. Las indicaciones ayudan al cliente a explicar o gestionar llamadas; no son
mecanismos de aplicación de seguridad ni pruebas de que una herramienta sea segura.

## Paginación

Devolver una parte limitada de una lista con un cursor para la página siguiente.
Esto limita el tamaño de la respuesta y permite que los clientes recuperen el resto de forma deliberada.
Prueba la [paginación](../04-PracticalImplementation/pagination/README.md).

## Generación aumentada por recuperación (RAG)

Un patrón de aplicación que recupera información relevante y se la proporciona a
un modelo antes de generar una respuesta. MCP puede exponer herramientas de recuperación o datos,
pero no define ni garantiza la calidad de una canalización RAG.
Explora los [laboratorios de bases de datos y RAG](../11-MCPServerHandsOnLabs/README.md).

## Incrustación

Una representación numérica del contenido utilizada para operaciones como la búsqueda
por similitud. La similitud no demuestra que un resultado sea correcto ni que se tenga permiso para acceder a él.
Prueba la [búsqueda semántica](../11-MCPServerHandsOnLabs/07-Semantic-Search/README.md).

## Raíces

Una característica obsoleta de MCP para describir ubicaciones relevantes del sistema de archivos.
Las raíces eran informativas, no un límite de control de acceso. Para trabajos nuevos, pasa
rutas aprobadas mediante argumentos de herramientas, URI de recursos o configuración del servidor,
y aplica controles de acceso de forma independiente.

## Muestreo

Una característica obsoleta de MCP mediante la cual un servidor podía solicitar la generación de modelos
desde un cliente. Esto no significa que la generación normal de modelos esté obsoleta.
Para nuevas integraciones del lado del servidor, usa una API de proveedor de modelos
autorizada explícitamente; consulta [generación directa del proveedor](../05-AdvancedTopics/mcp-sampling/README.md).
El [registro oficial de obsolescencias](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
distingue las características obsoletas de las eliminadas.

## Foundry Toolkit

Microsoft Foundry Toolkit para Visual Studio Code: una extensión para crear
y probar agentes, modelos y servidores MCP en tu editor. Es una
herramienta de desarrollo, no un punto de conexión MCP, aunque puede generar código inicial
para una [Foundry Toolbox](#foundry-toolbox). No es un [puente MCP](#mcp-bridge).
Prueba la [lección de Foundry Toolkit](../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
o lee la [descripción general de Learn](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code).

## Foundry Toolbox

Un punto de conexión MCP administrado en un proyecto de Microsoft Foundry. Proporciona a los agentes un
punto de conexión para muchas herramientas, como servidores MCP, OpenAPI, A2A y búsqueda web,
y requiere Azure (recursos de pago). Una herramienta marcada como `require_approval=always`
no bloquea `tools/call`; el código del agente debe preguntarle primero al usuario.
No se ha probado la compatibilidad con MCP 2026-07-28
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
Compara [Foundry Toolkit](#foundry-toolkit) y [puente MCP](#mcp-bridge), o
lee la [descripción general de Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview).

## Puente MCP

En este curso, código de host que ofrece las herramientas de un servidor MCP a un agente de Foundry
como herramientas de función. El host comprueba una lista de permitidos, te pide aprobar cada
llamada, la ejecuta con un cliente MCP y devuelve el resultado. Es un patrón del curso,
no un producto de Microsoft, y es distinto de
[Foundry Toolbox](#foundry-toolbox) y [Foundry Toolkit](#foundry-toolkit).
Consulta la [lección 5.13](../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
y [llamadas a funciones de Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).

## Sigue aprendiendo

Vuelve a la [ruta de aprendizaje de cinco etapas](../study_guide.md#five-stage-learning-path)
o a los [conceptos básicos](../01-CoreConcepts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->