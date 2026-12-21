# Conceptos básicos de MCP: hosts, clientes y servidores

**Anterior:** [Introducción a MCP](../00-Introduction/README.md) ·
**Siguiente:** [La revisión del 2026-07-28](./mcp-2026-07-28.md)

Esta lección se basa en [la especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![Conceptos básicos de MCP](../../../translated_images/es/02.8203e26c6fb5a797.webp)](https://youtu.be/earDzWGtE84)

Selecciona la imagen de arriba para ver el video opcional de la lección. Puede que muestre una
revisión anterior del protocolo; consulta esta lección para conocer el modelo de solicitudes actual.

El [Protocolo de contexto de modelo (MCP)](https://github.com/modelcontextprotocol)
ofrece una forma estándar para que las aplicaciones se conecten con herramientas externas y
datos. Un modelo de lenguaje grande (LLM) puede sugerir el uso de una herramienta, pero la
aplicación decide si envía la solicitud y qué información comparte.

**Requisito previo:** Lee la [introducción](../00-Introduction/README.md). No se requiere
un entorno de programación, una cuenta ni experiencia previa con MCP para realizar el
ejercicio conceptual.

**Tiempo estimado:** 20–40 minutos, sin contar la configuración ni las descargas. Lee la
arquitectura, las primitivas del servidor, el flujo de información y las conclusiones clave; luego
completa el ejercicio. Los detalles del protocolo y el código específico de cada lenguaje son
material de referencia opcional; vuelve a consultarlos después de la primera lección sobre servidores.

## Términos que debes conocer

- **Protocolo:** reglas acordadas para intercambiar mensajes.
- **Host:** la aplicación que utilizas. Su **cliente** envía mensajes MCP a un
  **servidor**, programa que proporciona funcionalidades.
- **Transporte:** cómo se transmiten los mensajes. La entrada/salida estándar (stdio) conecta
  procesos locales; Streamable HTTP envía mensajes por HTTP.
- **JSON-RPC:** formato para solicitudes y respuestas escritas en JSON. Un
  **esquema** describe la estructura y las restricciones de datos, como las entradas de herramientas.
- **Capacidad:** funcionalidad compatible. **El descubrimiento** permite que un cliente averigüe qué admite un
  servidor; un **URI** es un identificador de un recurso.
- **Solicitud con varios intercambios (MRTR):** solicitud en la que el servidor devuelve un resultado que
  requiere una entrada, y el cliente puede volver a intentarlo con la entrada solicitada.

## Objetivos de aprendizaje clave

Al terminar esta lección, podrás:

- Comprender la arquitectura cliente-servidor de MCP.
- Identificar los roles y las responsabilidades de Hosts, Clients y Servers.
- Analizar las funciones básicas que hacen de MCP una capa de integración flexible.
- Aprender cómo fluye la información en el ecosistema MCP.
- Describir una solicitud segura de herramienta y comprobar lo aprendido con un ejemplo.

## Arquitectura de MCP: un análisis más detallado

El ecosistema MCP se basa en un modelo cliente-servidor. Esta estructura modular permite que las aplicaciones de IA interactúen de forma eficiente con herramientas, bases de datos, API y recursos contextuales. Veamos los componentes principales de esta arquitectura.

En esencia, MCP sigue una arquitectura cliente-servidor en la que una aplicación host puede conectarse a varios servidores:

```mermaid
flowchart LR
    Model["Language model (local or remote)"]
    subgraph "Host application"
        Host["Orchestration, policy, and consent"]
        C1["MCP client A"]
        C2["MCP client B"]
        C3["MCP client C"]
        Host <--> C1
        Host <--> C2
        Host <--> C3
    end
    Host <-->|"Model provider API"| Model
    C1 <-->|"MCP"| S1["Local MCP server A"]
    C2 <-->|"MCP"| S2["Local MCP server B"]
    C3 <-->|"MCP"| S3["Remote MCP server C"]
    S1 <--> D1[("Local data source A")]
    S2 <--> D2[("Local data source B")]
    S3 <-->|"Web API"| D3[("Remote service")]
```

- **Hosts MCP**: Programas como VSCode, Claude Desktop, IDE o herramientas de IA que quieren acceder a datos mediante MCP
- **Clientes MCP**: Componentes del protocolo que mantienen una relación lógica
  con un servidor; las `2026-07-28` solicitudes MCP no dependen de una única
  conexión o sesión persistente
- **Servidores MCP**: Programas ligeros que exponen funcionalidades específicas mediante el Protocolo de contexto de modelo estandarizado
- **Fuentes de datos locales**: Los archivos, las bases de datos y los servicios de tu computadora a los que los servidores MCP pueden acceder de forma segura
- **Servicios remotos**: Sistemas externos disponibles en Internet a los que los servidores MCP pueden conectarse mediante API.

La especificación MCP es un estándar en evolución que utiliza control de versiones basado en fechas
(en formato AAAA-MM-DD). La versión estable actual del protocolo es **2026-07-28**
(verificado el 3 de diciembre de 2026). Consulta la
[especificación del protocolo 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/).

> **Versión actual:** MCP `2026-07-28` hace que el protocolo no tenga estado en la
> capa de transporte al eliminar el `initialize` intercambio de enlace y los identificadores de sesión a nivel de protocolo. También formaliza un marco de extensiones y declara obsoletos
> Roots, Sampling y Logging en favor de patrones más recientes. Consulta
> para ver una explicación
> [Novedades de MCP: la especificación 2026-07-28](./mcp-2026-07-28.md)
> y orientación para la migración. Los ejemplos de código opcionales que aparecen a continuación
> corresponden a `2026-07-28`; la lección de la versión describe su comparación histórica.

### 1. Hosts

En el Protocolo de contexto de modelo (MCP, los), **Hosts** son aplicaciones de IA que constituyen la interfaz principal mediante la cual los usuarios interactúan con el protocolo. Los Hosts coordinan varios servidores MCP mediante clientes específicos, con una relación lógica de cliente por cada servidor. Algunos ejemplos de Hosts son:

- **Aplicaciones de IA**: Claude Desktop, Visual Studio Code, Claude Code
- **Entornos de desarrollo**: IDE y editores de código con integración de MCP  
- **Aplicaciones personalizadas**: Agentes y herramientas de IA creados para fines específicos

**Los Hosts** son aplicaciones que coordinan las interacciones con modelos de IA. Se encargan de:

- **Orquestar modelos de IA**: Ejecutar o interactuar con LLM para generar respuestas y coordinar flujos de trabajo de IA
- **Gestionar las relaciones con los clientes**: Crear y gestionar un cliente MCP por cada
  servidor que utilice el host
- **Controlar la interfaz de usuario**: Gestionar el flujo de la conversación, las interacciones de los usuarios y la presentación de las respuestas  
- **Aplicar la seguridad**: Controlar los permisos, las restricciones de seguridad y la autenticación
- **Gestionar el consentimiento del usuario**: Gestionar la aprobación del usuario para compartir datos y ejecutar herramientas

### 2. Clientes

**Los clientes** son componentes del protocolo que un host crea para determinados
servidores MCP. Se trata de una relación lógica uno a uno, no de un requisito de
conexión de red persistente. En MCP, `2026-07-28`cada solicitud es
autónoma y puede ser gestionada por cualquier instancia del servidor.

**Los clientes** son componentes conectores de la aplicación host. Se encargan de:

- **Comunicación del protocolo**: Enviar solicitudes JSON-RPC 2.0, como `tools/call`, `resources/read`y `prompts/get`; el mensaje de chat de un usuario no es por sí mismo una solicitud MCP
- **Descubrimiento de capacidades**: Usar `server/discover` para averiguar qué versiones del
  protocolo, capacidades y extensiones admite un servidor
- **Ejecución de herramientas**: Enviar llamadas a herramientas autorizadas por el host y devolver sus resultados al host
- **Actualizaciones en tiempo real**: Suscribirse a las notificaciones de cambios compatibles mediante `subscriptions/listen`
- **Procesamiento de respuestas**: Decodificar los resultados del protocolo; el host decide qué se comunica al modelo y a la interfaz de usuario

### 3. Servidores

**Los servidores** son programas que proporcionan contexto, herramientas y capacidades a los clientes MCP. Pueden ejecutarse localmente (en la misma máquina que el Host) o de forma remota (en plataformas externas), y son responsables de gestionar las solicitudes de los clientes y proporcionar respuestas estructuradas. Los servidores exponen funcionalidades específicas mediante el Protocolo de contexto de modelo estandarizado.

**Los servidores** son servicios que proporcionan contexto y capacidades. Se encargan de:

- **Registro de funcionalidades**: Registrar y exponer las primitivas disponibles (recursos, prompts y herramientas) a los clientes
- **Procesamiento de solicitudes**: Recibir y ejecutar llamadas a herramientas, solicitudes de recursos y solicitudes de prompts de los clientes
- **Provisión de contexto**: Proporcionar información contextual y datos para mejorar las respuestas del modelo
- **Gestión del estado**: Mantener el estado de la aplicación con identificadores explícitos que se pasan
  en las solicitudes cuando es necesario; MCP `2026-07-28` no tiene sesiones a nivel de protocolo
- **Notificaciones en tiempo real**: Enviar notificaciones de cambios solo a los clientes que se hayan suscrito mediante `subscriptions/listen`; el progreso relacionado con una solicitud permanece en el flujo de respuesta de la solicitud original

Cualquiera puede desarrollar servidores para ampliar las capacidades del modelo con funcionalidades especializadas, y estos admiten implementaciones locales y remotas.

### 4. Primitivas del servidor

Los servidores del Protocolo de contexto de modelo (MCP) proporcionan tres **primitivas** básicas que definen los componentes fundamentales para crear interacciones enriquecidas entre clientes, hosts y modelos de lenguaje. Estas primitivas especifican los tipos de información contextual y acciones disponibles mediante el protocolo.

Los servidores MCP pueden exponer cualquier combinación de las siguientes tres primitivas básicas:

#### Recursos

**Los recursos** son fuentes de datos que proporcionan información contextual a las aplicaciones de IA. Representan contenido estático o dinámico que puede mejorar la comprensión y la toma de decisiones del modelo:

- **Datos contextuales**: Información estructurada y contexto para que los consuma el modelo de IA
- **Bases de conocimiento**: Repositorios de documentos, artículos, manuales y trabajos de investigación
- **Fuentes de datos locales**: Archivos, bases de datos e información del sistema local  
- **Datos externos**: Respuestas de API, servicios web y datos de sistemas remotos
- **Contenido dinámico**: Datos en tiempo real que se actualizan según las condiciones externas

Los recursos se identifican mediante URI y admiten su descubrimiento con `resources/list` y su recuperación mediante los métodos `resources/read` :

```text
file:///documents/project-spec.md
database://production/users/schema
api://weather/current
```

Estos URI son identificadores ilustrativos, no solicitudes para acceder a esos sistemas.
Los recursos con parámetros se anuncian mediante `resources/templates/list`.
El host elige qué contenido de los recursos incluir en el contexto del modelo.

#### Prompts

**Los prompts** son plantillas reutilizables que ayudan a estructurar las interacciones con modelos de lenguaje. Proporcionan patrones de interacción estandarizados y flujos de trabajo con plantillas:

- **Interacciones basadas en plantillas**: Mensajes preestructurados e inicios de conversación
- **Plantillas de flujos de trabajo**: Secuencias estandarizadas para tareas e interacciones habituales
- **Ejemplos de pocos disparos**: Plantillas basadas en ejemplos para dar instrucciones al modelo
- **Instrucciones seleccionadas por el host**: Plantillas que el host puede incluir en el contexto del modelo; no permiten que un servidor sustituya las instrucciones del sistema del host
- **Plantillas dinámicas**: Prompts con parámetros que se adaptan a contextos específicos

Los prompts admiten la sustitución de variables y se pueden descubrir mediante `prompts/list` y recuperar con `prompts/get`:

```markdown
Generate a {{task_type}} for {{product}} targeting {{audience}} with the following requirements: {{requirements}}
```

Este texto de plantilla es ilustrativo, no es un mensaje de transmisión MCP ni una
sintaxis de interpolación obligatoria. El servidor implementa la sustitución de argumentos; el usuario
normalmente elige un prompt mediante el host.

#### Herramientas

**Las herramientas** son funciones ejecutables que un modelo puede proponer utilizar. El host aplica las comprobaciones de políticas y consentimiento; después, su cliente MCP envía la invocación al servidor. Las herramientas representan los «verbos» del ecosistema MCP:

- **Funciones ejecutables**: Operaciones discretas que los modelos pueden invocar con parámetros específicos
- **Integración con sistemas externos**: Llamadas a API, consultas a bases de datos, operaciones con archivos y cálculos
- **Identidad única**: Cada herramienta tiene un nombre, una descripción y un esquema de parámetros propios
- **E/S/estructuradas**: Las herramientas aceptan parámetros validados y devuelven respuestas estructuradas y tipadas
- **Capacidades de acción**: Permiten que los modelos realicen acciones en el mundo real y recuperen datos en tiempo real

Las herramientas se definen con JSON Schema para validar parámetros y se descubren mediante `tools/list` y se ejecutan mediante `tools/call`. Las herramientas también pueden incluir **iconos** como metadatos adicionales para mejorar la presentación en la interfaz de usuario.

**Anotaciones de herramientas**: Las herramientas admiten anotaciones de comportamiento (por ejemplo, `readOnlyHint`, `destructiveHint`) que describen el comportamiento previsto. Son indicaciones no confiables, no permisos ni pruebas de seguridad.

Esta definición conceptual de herramienta es un dato del protocolo, no una llamada de registro de un SDK:

```json
{
  "name": "search_products",
  "description": "Search the product catalog",
  "inputSchema": {
    "type": "object",
    "properties": {
      "query": { "type": "string", "minLength": 1 },
      "category": { "type": "string" },
      "max_results": { "type": "integer", "minimum": 1, "maximum": 100 }
    },
    "required": ["query"],
    "additionalProperties": false
  }
}
```

El servidor valida los argumentos y aplica en su
implementación los valores predeterminados para los argumentos omitidos; una anotación de `default` JSON Schema no completa los valores.
Al adaptar herramientas MCP para un proveedor de modelos, conserva el
`inputSchema`completo, incluidas las `$defs`referencias y las palabras clave de composición. No lo
reconstruyas solo a partir de `properties` y `required`. Si el proveedor no
admite una función del esquema, informa de esa limitación en lugar de descartar
restricciones en silencio. Mantén la validación del lado del servidor incluso si el host también valida.
Consulta las [reglas finales para los esquemas de herramientas](https://modelcontextprotocol.io/specification/2026-07-28/server/tools).

## Primitivas del cliente

En el Protocolo de contexto de modelo (MCP, los), **clientes** pueden exponer primitivas que permiten a los servidores solicitar capacidades adicionales a la aplicación host. Estas primitivas del lado del cliente permiten implementaciones de servidores más enriquecidas e interactivas, capaces de acceder a las capacidades de los modelos de IA y a las interacciones de los usuarios.

### Sampling

> **Obsoleto en MCP `2026-07-28`:** Sampling sigue disponible por
> compatibilidad, pero las nuevas implementaciones deberían integrarse directamente con la API de un
> proveedor de LLM. Puede eliminarse en la primera revisión de la especificación
> publicada el 28 de julio de 2027 o después. Consulta
> [Novedades de MCP: la especificación 2026-07-28](./mcp-2026-07-28.md).

**Sampling** permite a los servidores solicitar completados de modelos de lenguaje a la aplicación de IA del cliente. Esta primitiva permite a los servidores acceder a las capacidades de los LLM sin incorporar dependencias propias de modelos:

- **Acceso independiente del modelo**: Los servidores pueden solicitar completados sin incluir SDK de LLM ni gestionar el acceso a modelos
- **IA vinculada a la solicitud**: Un servidor puede solicitar un completado mientras gestiona una solicitud compatible del cliente, sujeto a las políticas del host
- **Interacciones recursivas con LLM**: Admite situaciones complejas en las que los servidores necesitan asistencia de IA para el procesamiento
- **Generación de contenido dinámico**: Permite que los servidores creen respuestas contextuales usando el modelo del host
- **Compatibilidad con llamadas a herramientas**: Los servidores pueden incluir `tools` y `toolChoice` parámetros para permitir que el modelo del cliente invoque herramientas durante el muestreo

En esta revisión, el muestreo compatible incorpora `sampling/createMessage` en
un `InputRequiredResult`; no es un RPC independiente del servidor al cliente.

### Roots

> **Obsoleto en MCP `2026-07-28`:** Roots sigue disponible por
> compatibilidad, pero las nuevas implementaciones deberían pasar directorios o archivos mediante
> parámetros de herramientas, URI de recursos o configuración del servidor. Las raíces podrán
> eliminarse en la primera revisión de la especificación publicada el 28 de julio de 2027 o después. Consulta
> «Novedades de MCP: la especificación del 28-07-2026»
> [Novedades de MCP: la especificación del 28-07-2026](./mcp-2026-07-28.md).

**Raíces** ofrecen a los clientes una forma estandarizada de identificar ubicaciones del sistema de archivos
que son relevantes para los servidores:

- **Indicaciones del sistema de archivos**: Identifican directorios y archivos relevantes para la solicitud
- **Autorización independiente**: No conceden acceso ni imponen un límite de seguridad
- **Capacidad por solicitud**: Los clientes anuncian la compatibilidad con Raíces en los metadatos de la solicitud
- **Identificación basada en URI**: Las raíces usan `file://` URI para identificar los directorios y archivos accesibles

En MCP `2026-07-28`, un servidor solicita `roots/list` mediante un
`InputRequiredResult` mientras procesa una solicitud compatible del cliente. El cliente
devuelve las raíces cuando reintenta la solicitud original.

### Elicitación

**La elicitación** permite a los servidores solicitar información adicional o confirmación de los usuarios a través de la interfaz del cliente:

- **Solicitudes de datos del usuario**: Los servidores pueden pedir información adicional cuando sea necesaria para ejecutar una herramienta
- **Diálogos de confirmación**: Solicitan la aprobación del usuario para operaciones delicadas o de gran impacto
- **Flujos de trabajo interactivos**: Permiten a los servidores crear interacciones paso a paso con el usuario
- **Recopilación dinámica de parámetros**: Recopila los parámetros que falten u opcionales durante la ejecución de una herramienta

La elicitación usa el método `elicitation/create` dentro de un
`InputRequiredResult` para recopilar datos del usuario mediante la interfaz del cliente.
El host debe anunciar la capacidad de elicitación pertinente. Puede rechazar
o cancelar, y el servidor no debe dar por hecho que habrá un reintento. La elicitación mediante formularios
no debe recopilar contraseñas, tokens ni otras credenciales confidenciales.

**Elicitación en modo URL**: Los servidores pueden solicitar una interacción web fuera de banda.
El host presenta el destino para que el usuario lo revise; completar esa interacción
no autoriza por sí solo la ejecución de una acción no relacionada de una herramienta. En esta
revisión, el cliente conoce el resultado al reintentar la solicitud original, no
mediante `notifications/elicitation/complete`.

### Registro

> **Obsoleto en MCP `2026-07-28`:** El registro sigue disponible por
> compatibilidad, pero las implementaciones nuevas deberían usar `stderr` con stdio y
> OpenTelemetry para la observabilidad estructurada. El registro podrá eliminarse
> en la primera revisión de la especificación publicada el 28 de julio de 2027 o después. Consulta
> [Novedades de MCP: la especificación del 28-07-2026](./mcp-2026-07-28.md).

**El registro** permite a los servidores enviar mensajes de registro estructurados a los clientes para depuración, supervisión y visibilidad operativa:

- **Compatibilidad con la depuración**: Permite a los servidores proporcionar registros detallados de ejecución para la resolución de problemas
- **Supervisión operativa**: Envía actualizaciones de estado y métricas de rendimiento a los clientes
- **Informes de errores**: Proporciona contexto detallado de los errores e información de diagnóstico
- **Registros de auditoría**: Crea registros completos de las operaciones y decisiones del servidor

El registro compatible requiere `io.modelcontextprotocol/logLevel` en la
solicitud de origen `_meta`; sin ello, el servidor no debe emitir
`notifications/message`. `logging/setLevel` se eliminó. Nunca escribas registros de diagnóstico
en stdout de un servidor stdio, que está reservado para los mensajes del protocolo.

## Flujo de información en MCP

El Protocolo de contexto de modelo (MCP) define un flujo estructurado de información entre hosts, clientes, servidores y modelos. Comprender este flujo ayuda a aclarar cómo se procesan las solicitudes de los usuarios y cómo se integran herramientas y datos externos en las respuestas del modelo.

- **El host crea un cliente**
  El host crea un cliente de protocolo para un servidor mediante stdio o HTTP transmisible, los dos transportes estándar. Los transportes personalizados requieren un acuerdo explícito; WebSocket no es un transporte MCP estándar.

- **Detección de versión y capacidades**
  El cliente puede llamar a `server/discover` para conocer las versiones y capacidades compatibles del servidor. Cada solicitud incluye su versión y las capacidades del cliente en `_meta`; ningún protocolo de enlace de inicialización establece una sesión.

- **Solicitud del usuario**  
  El usuario interactúa con el host (por ejemplo, introduce una instrucción o un comando). El host coordina la conversación con el modelo; el cliente MCP no reemplaza al host ni llama al modelo en su nombre.

- **Uso de recursos o herramientas**  
  - El cliente puede solicitar contexto o recursos adicionales al servidor (como archivos, entradas de bases de datos o artículos de una base de conocimientos) para enriquecer la comprensión del modelo.
  - Si el modelo propone una herramienta (por ejemplo, para obtener datos o realizar un cálculo), el host comprueba los permisos y las aprobaciones necesarias antes de que su cliente envíe el nombre y los argumentos al servidor.

- **Ejecución del servidor**  
  El servidor recibe la solicitud del recurso o de la herramienta, ejecuta las operaciones necesarias (como ejecutar una función, consultar una base de datos o recuperar un archivo)y devuelve los resultados al cliente en un formato estructurado.

- **Generación de la respuesta**  
  El cliente devuelve el resultado del protocolo al host. El host trata el contenido del servidor como datos no confiables y decide qué incluir en la interacción con el modelo.

- **Presentación del resultado**  
  El host presenta al usuario la respuesta del modelo y los resultados pertinentes de las herramientas o los recursos. MCP no estandariza la API del proveedor del modelo ni la interfaz de usuario del host.

Este flujo permite a MCP admitir aplicaciones de IA avanzadas, interactivas y sensibles al contexto, al conectar sin problemas los modelos con herramientas y fuentes de datos externas.

## Arquitectura y capas del protocolo

MCP consta de dos capas arquitectónicas distintas que funcionan conjuntamente para proporcionar un marco de comunicación completo:

### Capa de datos

La **capa de datos** implementa el protocolo MCP central utilizando **JSON-RPC 2.0** como base. Esta capa define la estructura de los mensajes, la semántica y los patrones de interacción:

#### Componentes principales

- **Protocolo JSON-RPC 2.0**: Toda la comunicación utiliza un formato estandarizado de mensajes JSON-RPC 2.0 para llamadas a métodos, respuestas y notificaciones
- **Versionado y detección**: Declara la versión del protocolo y las capacidades del cliente en cada solicitud; `server/discover` expone la compatibilidad del servidor
- **Primitivas del servidor**: Permite a los servidores proporcionar funcionalidades básicas mediante herramientas, recursos e instrucciones
- **Entrada del cliente**: Utiliza MRTR para la elicitación al usuario (solicitando datos adicionales); Sampling y Roots siguen siendo funciones obsoletas de compatibilidad
- **Notificaciones**: Separa las suscripciones opcionales a cambios del progreso relacionado con las solicitudes

#### Características principales

- **Negociación de la versión del protocolo**: Usa versionado basado en fechas (YYYY-MM-DD) para garantizar la compatibilidad
- **Detección de capacidades**: Los clientes pueden detectar las capacidades del servidor y declarar las propias en cada solicitud
- **Estado explícito de la aplicación**: El estado se representa mediante argumentos ordinarios, como un identificador de cesta generado por el servidor, no mediante sesiones de protocolo ocultas; un identificador nunca sustituye a la autorización

### Capa de transporte

La **capa de transporte** gestiona los canales de comunicación, el encuadre de mensajes y la autenticación entre los participantes de MCP:

#### Mecanismos de transporte compatibles

1. **Transporte STDIO**:
   - Usa JSON delimitado por saltos de línea en la entrada estándar/y la salida para la comunicación directa entre procesos
   - Adecuado para procesos locales en la misma máquina, sin un agente de escucha HTTP
   - Se usa habitualmente en implementaciones locales de servidores MCP

2. **Transporte HTTP transmisible**:
   - Usa HTTP POST para los mensajes del cliente al servidor  
   - Devuelve JSON o una respuesta de eventos enviados por el servidor (SSE) asociada a una solicitud, un flujo de eventos a través de HTTP; los clientes HTTP deben admitir ambas opciones
   - Permite la comunicación con servidores remotos a través de redes
   - Usa la especificación de autorización OAuth de MCP para servidores remotos protegidos
   - No tiene un flujo de eventos GET independiente; los cambios con suscripción explícita usan un flujo de respuesta `subscriptions/listen` POST

#### Abstracción del transporte

La capa de transporte abstrae los detalles de comunicación de la capa de datos, lo que permite usar el mismo formato de mensajes JSON-RPC 2.0 en todos los mecanismos de transporte. Esta abstracción permite que las aplicaciones cambien sin problemas entre servidores locales y remotos.

### Consideraciones de seguridad

Las implementaciones de MCP deben respetar varios principios de seguridad fundamentales para garantizar interacciones seguras y confiables en todas las operaciones del protocolo:

- **Consentimiento y control del usuario**: Los usuarios deben dar su consentimiento explícito antes de que se acceda a cualquier dato o se realicen operaciones. Deben tener un control claro sobre qué datos se comparten y qué acciones se autorizan, con interfaces intuitivas para revisar y aprobar las actividades.

- **Privacidad de los datos**: Los datos del usuario solo deben exponerse con su consentimiento explícito y deben protegerse mediante controles de acceso adecuados. Las implementaciones de MCP deben protegerse contra la transmisión no autorizada de datos y garantizar la privacidad durante todas las interacciones.

- **Seguridad de las herramientas**: Haz visibles las herramientas disponibles y sus invocaciones, permite que los usuarios las rechacen y confirma las operaciones delicadas o trascendentes. MCP no exige un diálogo de confirmación independiente para cada llamada. La autorización en el servidor sigue siendo obligatoria aunque el host haya aprobado la llamada.

Estas son responsabilidades de implementación, no garantías que se obtengan simplemente
por usar MCP. Para HTTP, valida `Origin`, vincula los agentes de escucha de desarrollo local a
la interfaz loopback y autentica las solicitudes protegidas. Consulta los
[requisitos de seguridad del transporte](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint).

## Ejemplos de código: componentes clave

Estos servidores stdio completos exponen una `add` herramienta. La aritmética mantiene el ejemplo
determinista: no se necesita una API meteorológica, credenciales ni una cuenta de proveedor de modelos.
Cada SDK gestiona el encuadre, la detección, los metadatos por solicitud y los contenedores de resultados.
Usa un cliente configurado para MCP `2026-07-28`, no un cliente que admita únicamente `initialize`.
Son implementaciones de referencia, no requisitos previos para el ejercicio
conceptual. Para una configuración guiada, ejecuta la
[primera lección sobre servidores](../03-GettingStarted/01-first-server/README.md) en su lugar;
incluye el entorno y el flujo de trabajo de pruebas.

### .NET: atributos e inyección de dependencias

Con .NET SDK 10, crea un proyecto de consola y añade los paquetes fijados:

```shell
dotnet new console -f net10.0 -n ConceptsServer
cd ConceptsServer
dotnet add package ModelContextProtocol --version 2.4.0
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

Sustituye `Program.cs` por:

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(options =>
    options.LogToStandardErrorThreshold = LogLevel.Trace);
builder.Services
    .AddMcpServer(options => options.ProtocolVersion = "2026-07-28")
    .WithStdioServerTransport()
    .WithTools<CalculatorTools>();

await builder.Build().RunAsync();

[McpServerToolType]
public sealed class CalculatorTools
{
    [McpServerTool(Name = "add"), Description("Add two numbers.")]
    public static double Add(double a, double b) => a + b;
}
```

Compila con `dotnet build`. Configura tu cliente MCP para iniciar `dotnet` con
la ruta `ConceptsServer.dll` compilada como argumento. Usa el archivo DLL compilado
en lugar de `dotnet run` para que la salida de compilación no corrompa stdout.
Los atributos describen la herramienta; el host genérico de .NET la registra y controla
el cierre del proceso del servidor. Esta abstracción de alojamiento de .NET no es el host de IA
descrito anteriormente en la lección.
La versión explícita del protocolo rechaza la inicialización heredada.

Fuentes: [Inicio rápido del SDK de C# SDK v2.4.0: guía de inicio rápido](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/samples/QuickstartWeatherServer/Program.cs)
y la [opción de versión del protocolo](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/src/ModelContextProtocol.Core/Server/McpServerOptions.cs).

### Java: funciones modernas del servidor

El SDK de Java separa el protocolo moderno en
`io.modelcontextprotocol.modern`. Una función de herramienta proporciona tanto una operación de listado
como una búsqueda por nombre; el transporte sirve el protocolo sin un protocolo de enlace de inicialización.
Con JDK 25 y Maven, crea un directorio de proyecto vacío y coloca en él

este archivo:
`pom.xml` Crea los

```xml
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>example</groupId>
  <artifactId>concepts-server</artifactId>
  <version>1.0.0</version>
  <properties>
    <maven.compiler.release>25</maven.compiler.release>
    <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
  </properties>
  <build>
    <plugins>
      <plugin>
        <groupId>org.apache.maven.plugins</groupId>
        <artifactId>maven-compiler-plugin</artifactId>
        <version>3.14.1</version>
      </plugin>
    </plugins>
  </build>
  <dependencies>
    <dependency>
      <groupId>io.modelcontextprotocol.sdk</groupId>
      <artifactId>mcp</artifactId>
      <version>2.2.0</version>
    </dependency>
  </dependencies>
</project>
```

directorios dentro del proyecto y, luego, guarda esto como `src/main/java` Compila la clase y copia sus dependencias de ejecución:
`src/main/java/AddServer.java`:

```java
import io.modelcontextprotocol.json.McpJsonDefaults;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.Implementation;
import io.modelcontextprotocol.modern.McpSchema.TextContent;
import io.modelcontextprotocol.modern.McpSchema.Tool;
import io.modelcontextprotocol.modern.server.McpRequestContext;
import io.modelcontextprotocol.modern.server.McpServer;
import io.modelcontextprotocol.modern.server.McpSyncResponse;
import io.modelcontextprotocol.modern.server.feature.McpSyncTool;
import io.modelcontextprotocol.modern.server.feature.McpSyncToolRepository;
import io.modelcontextprotocol.modern.server.feature.ToolsFeature;
import io.modelcontextprotocol.modern.server.feature.ToolsPage;
import io.modelcontextprotocol.modern.server.transport.StdioMcpTransport;
import java.util.List;
import java.util.Map;

public class AddServer {
    public static void main(String[] args) {
        var definition = Tool.builder("add", Map.of(
                "type", "object",
                "properties", Map.of("a", Map.of("type", "number"),
                                     "b", Map.of("type", "number")),
                "required", List.of("a", "b"),
                "additionalProperties", false))
                .description("Add two numbers.").build();
        var add = McpSyncTool.of(definition, (context, request) -> {
            double a = ((Number) request.arguments().get("a")).doubleValue();
            double b = ((Number) request.arguments().get("b")).doubleValue();
            return McpSyncResponse.result(CallToolResult.builder()
                    .addContent(TextContent.builder(Double.toString(a + b)).build())
                    .build());
        });
        var tools = new McpSyncToolRepository() {
            public ToolsPage list(McpRequestContext context, String cursor) {
                return ToolsPage.of(List.of(definition));
            }
            public McpSyncTool find(McpRequestContext context, String name) {
                return "add".equals(name) ? add : null;
            }
        };
        var server = McpServer.builder()
                .serverInfo(Implementation.builder("Concepts", "1.0.0").build())
                .supportedVersions(List.of("2026-07-28"))
                .feature(ToolsFeature.ofSync(tools)).build();
        var transport = new StdioMcpTransport(server, McpJsonDefaults.getMapper());
        try {
            transport.start().block();
        } finally {
            transport.closeGracefully().block();
            server.closeGracefully();
        }
    }
}
```

Configura tu cliente para iniciar

```shell
mvn -B -ntp compile dependency:copy-dependencies
```

con los argumentos `java` , y `-cp`,
`target/classes;target/dependency/*`, usando el directorio del proyecto `AddServer`como directorio de trabajo. En Linux y macOS, usa
en lugar de `:` como separador de la ruta de clases. La función valida los argumentos antes de que se ejecute el
`;` controlador. Mantén el proceso en ejecución con
hasta que se cierre stdin. `start().block()` Para un proyecto Java basado en un framework e instrucciones de compilación, usa la

solución Java de la primera lección sobre servidores
[Fuentes:](../03-GettingStarted/01-first-server/solution/java/README.md).
prueba de referencia del servidor stdio moderno [y la](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-test/src/test/java/io/modelcontextprotocol/modern/client/StdioTestServer.java)
función de herramienta validada [Python: anotaciones de tipos y decoradores](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-core/src/main/java/io/modelcontextprotocol/modern/server/feature/ToolsFeature.java).

### Usa Python 3.13.17 y el paquete oficial

, no el paquete independiente `mcp` de terceros
: `fastmcp` Ejecuta el comando de instalación con una versión reciente de pip que admita

```shell
python -m venv .venv
python -m pip --python .venv install "mcp==2.3.0"
```

, o `--python`activa
y ejecuta `.venv` Guarda esto como `python -m pip install "mcp==2.3.0"`.
Configura tu cliente para iniciar el intérprete de Python del entorno virtual `server.py`:

```python
from mcp.server import MCPServer

mcp = MCPServer("Concepts", version="1.0.0")


@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

con la ruta
absoluta. Las anotaciones de tipos generan el esquema de argumentos; `server.py` el decorador registra la función. Este servidor admite solicitudes modernas;
el SDK también admite clientes heredados, así que configura explícitamente el cliente para
al probar esta lección.
`2026-07-28` Fuente:

servidor mínimo del SDK de Python [SDK de Python v2.3.0: servidor mínimo](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/docs_src/index/tutorial001.py)
y la [implementación del servidor](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py).

### JavaScript: esquemas y una fábrica de servidores

Usa Node.js 26.14.0. En un directorio vacío, instala el paquete modular del servidor
y Zod:

```shell
npm init -y
npm install --save-exact @modelcontextprotocol/server@2.4.0 zod@4.6.7
```

Guarda esto como `server.mjs` (la extensión `.mjs` activa los módulos ES):

```javascript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer() {
  const server = new McpServer({ name: "Concepts", version: "1.0.0" });
  server.registerTool(
    "add",
    {
      description: "Add two numbers.",
      inputSchema: z.object({ a: z.number(), b: z.number() })
    },
    ({ a, b }) => ({
      content: [{ type: "text", text: String(a + b) }]
    })
  );
  return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
```

Configura tu cliente para iniciar `node` con la ruta absoluta `server.mjs` .
`registerTool` asocia un esquema validado con su implementación.
`serveStdio` selecciona el comportamiento de servicio moderno; en este SDK, conectar directamente un servidor a
`StdioServerTransport` es la opción heredada, aunque se configure una versión
. `legacy: "reject"` evita la alternativa heredada accidental.

Fuentes: [ejemplos de registro del SDK de TypeScript v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.examples.ts)
y [punto de entrada moderno de stdio](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/serveStdio.ts).

### Prueba la misma operación en distintos lenguajes

Si ya configuraste un cliente moderno, envía `server/discover`, luego `tools/list`, y llama a `add`
con `{"a": 2, "b": 3}`. El resultado debería representar `5`. Los SDK pueden envolver un
resultado primitivo de forma diferente, así que inspecciona `content` y, si está presente,
`structuredContent` en lugar de suponer que todos los SDK devuelven texto idéntico.
Envía también un argumento no numérico y confirma que se rechace en vez de producir una
suma correcta. Inspecciona las versiones compatibles que descubre y los metadatos reales de la
solicitud: que un proceso se esté ejecutando no demuestra por sí solo qué protocolo ofrece.

Los cuatro servidores en línea usan stdio y esperan la entrada del cliente; ejecutar uno en
una terminal normal no imprime una respuesta de chat. Reserva stdout exclusivamente
para mensajes MCP y usa stderr para los diagnósticos. Si el cliente no puede iniciar el
servidor, comprueba el ejecutable, la ruta absoluta del script o DLL, su directorio de
trabajo y la versión del SDK instalada. Si falla la detección, comprueba que el
cliente use `2026-07-28` en lugar del protocolo de enlace de inicialización anterior.
Inspecciona stderr del servidor en vez de dar por hecho que un proceso en ejecución está
respondiendo. Para ver una guía de cliente, consulta la
[lección sobre clientes](../03-GettingStarted/02-client/README.md).

## Seguridad y autorización

MCP incluye varios conceptos y mecanismos integrados para gestionar la seguridad y la autorización en todo el protocolo:

1. **Control de permisos de herramientas**:  
  Los clientes pueden especificar qué herramientas puede usar un modelo en cada solicitud o flujo de trabajo.
  Esto reduce la exposición accidental al modelo, pero no constituye un control de
  acceso del lado del servidor. El servidor debe autorizar de forma independiente a quien llama en cada solicitud.

2. **Autenticación**:  
  Los servidores remotos protegidos siguen la especificación de autorización OAuth de MCP.
  Valida los tokens de portador para el recurso previsto y distingue entre
  autenticación (quién está llamando) y autorización (qué puede hacer).

3. **Validación**:  
  Cada herramienta define los tipos y las restricciones esperados, y el servidor debe validar
  los argumentos antes de ejecutarlos. La validación del esquema por sí sola no evita la inyección:
  usa consultas parametrizadas a bases de datos, API seguras para subprocesos y límites
  explícitos de rutas en la implementación.

4. **Limitación de tasa**:  
  Para evitar abusos y garantizar un uso justo de los recursos del servidor, los servidores MCP pueden
  implementar límites de tasa para las llamadas a herramientas y el acceso a recursos. Los límites pueden
  aplicarse por usuario, credencial, operación o de forma global.

Al combinar estos mecanismos, MCP proporciona una base segura para integrar modelos de lenguaje con herramientas y fuentes de datos externas, y ofrece a usuarios y desarrolladores un control detallado del acceso y el uso.

## Mensajes del protocolo y flujo de comunicación

La comunicación MCP utiliza mensajes estructurados **JSON-RPC 2.0** para facilitar interacciones claras y fiables entre hosts, clientes y servidores. El protocolo define patrones de mensaje específicos para distintos tipos de operaciones:

### Tipos de mensajes principales

#### Metadatos y detección de solicitudes

- **Metadatos por solicitud**: Cada `2026-07-28` solicitud es independiente.
  La versión del protocolo y las capacidades del cliente en `_meta` son obligatorias. La
  identidad (`clientInfo`) del cliente es una recomendación (SHOULD): los ejemplos de este curso la envían por
  convención y aceptan solicitudes sin ella. Las tres son afirmaciones autodeclaradas
  del cliente, no autenticación; nunca autorices una solicitud basándote en
  ellas. El paso de `identity-is-optional` en la
  [transcripción de transferencia 3.17](../../../03-GettingStarted/17-stateless-core/wire-transcript.json)
  lo prueba.
- **`server/discover` Solicitud**: Recupera las versiones de protocolo compatibles, la
  identidad del servidor, sus capacidades y extensiones cuando el cliente las necesita.
- **Encabezados de Streamable HTTP**: Las solicitudes HTTP incluyen `MCP-Protocol-Version` y
  `Mcp-Method`; `tools/call`, `resources/read`, y `prompts/get` también incluyen
  `Mcp-Name`, que coincide con el `name` o recurso del cuerpo. El encabezado del protocolo `uri`debe coincidir con los metadatos de versión del cuerpo.
  debe coincidir con los metadatos de versión del cuerpo.

El `initialize`/`notifications/initialized` protocolo de enlace y los identificadores de sesión del nivel de protocolo pertenecen
a revisiones anteriores del protocolo y no forman parte de MCP `2026-07-28`.

#### Mensajes de detección

- **`tools/list` Solicitud**: Detecta las herramientas disponibles en el servidor
- **`resources/list` Solicitud**: Enumera los recursos disponibles (fuentes de datos)
- **`prompts/list` Solicitud**: Recupera las plantillas de instrucciones disponibles

#### Mensajes de ejecución

- **`tools/call` Solicitud**: Ejecuta una herramienta específica con los parámetros proporcionados
- **`resources/read` Solicitud**: Recupera contenido de un recurso específico
- **`prompts/get` Solicitud**: Obtiene una plantilla de instrucciones con parámetros opcionales

#### Solicitudes de entrada del lado del cliente

- **`elicitation/create`**: El servidor solicita información al usuario a través de la interfaz del
  cliente mientras procesa una solicitud de este.
- **`sampling/createMessage`**: Solicitud del servidor obsoleta para completar una solicitud de un LLM.
- **`roots/list`**: Solicitud del servidor obsoleta para obtener las raíces del sistema de archivos del cliente.

Con `2026-07-28`, las solicitudes de entrada del servidor al cliente usan el patrón de
`InputRequiredResult` varios intercambios en lugar de depender de una sesión persistente.

#### Mensajes de notificación

Las notificaciones de cambios requieren una solicitud `subscriptions/listen` compatible con
el filtro de suscripción correspondiente y un acuse de recibo. No se transmiten
a todos los clientes conectados:

- **`notifications/tools/list_changed`**: El servidor notifica al cliente los cambios en las herramientas
- **`notifications/resources/list_changed`**: El servidor notifica al cliente los cambios en los recursos  
- **`notifications/prompts/list_changed`**: El servidor notifica al cliente los cambios en las instrucciones

El progreso asociado a una solicitud `notifications/progress` requiere un token de progreso del
cliente y sigue asociado a la solicitud que lo originó, no al flujo de
suscripción a cambios. Los resultados completados y almacenables en caché de detección, enumeración y
lectura de recursos requieren `ttlMs` y `cacheScope`; usa la
vigencia anunciada y aísla las cachés privadas según el contexto de autorización, no solo por
usuario. No almacenes en caché resultados provisionales de MRTR ni resultados de reintentos que lleven
`inputResponses` o `requestState`. Consulta
[suscripciones](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
y [almacenamiento en caché](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching).

### Estructura de los mensajes

Todos los mensajes MCP siguen el formato JSON-RPC 2.0 e incluyen:

- **Mensajes de solicitud**: Incluyen `id` y `method`; las solicitudes MCP modernas también requieren `params._meta`, aunque JSON-RPC básico lo hace `params` opcional
- **Mensajes de respuesta**: Incluyen `id` y uno de los siguientes: `result` o `error`  
- **Mensajes de notificación**: Incluyen `method` y, de forma opcional, `params` (no se espera `id` ni respuesta)

Los objetos de resultado satisfactorio también requieren `resultType`: `"complete"` para un resultado final
o `"input_required"` para un resultado provisional de MRTR. Trata la ausencia de
`resultType` como `"complete"` solo en el caso de un servidor que use una revisión anterior del protocolo
; un servidor con fecha 2026-07-28 DEBE enviarlo. Un cliente DEBE considerar inválido cualquier
`resultType` valor que no reconozca. Los errores de protocolo
usan un `error`JSON-RPC; un fallo de ejecución de una herramienta puede ser, en cambio, un resultado de herramienta completado con
. No consideres satisfactorio ninguno de los dos. `isError: true`. No consideres satisfactorio ninguno de los dos.

Esta comunicación estructurada garantiza interacciones fiables, rastreables y extensibles, y admite escenarios avanzados como actualizaciones en tiempo real, encadenamiento de herramientas y gestión sólida de errores.

### Extensión Tasks

En MCP `2026-07-28`, Tasks es una extensión oficial, no una función experimental del
núcleo. Utiliza un `tasks/get`, `tasks/update`rediseñado, y se eliminó
`tasks/cancel` el ciclo de vida; `tasks/list` . La API experimental de
`2025-11-25` Tasks no es retrocompatible con esta extensión. Consulta
[Novedades de MCP: la especificación del 2026-07-28](./mcp-2026-07-28.md).

**Tasks** proporciona envoltorios de ejecución duradera para recuperar resultados diferidos y hacer
seguimiento del estado:

- **Operaciones de larga duración**: Realiza un seguimiento de cálculos costosos, automatización de flujos de trabajo y procesamiento por lotes
- **Resultados diferidos**: Consulta el estado de las tareas y recupera los resultados cuando se completen las operaciones
- **Seguimiento del estado**: Supervisa el progreso de las tareas mediante estados del ciclo de vida definidos
- **Operaciones de varios pasos**: Admite flujos de trabajo complejos que abarcan varias interacciones

Tasks envuelve solicitudes MCP estándar para habilitar patrones de ejecución asíncrona en operaciones que no pueden completarse de inmediato.

## Conclusiones principales

- **Arquitectura**: MCP utiliza una arquitectura cliente-servidor en la que los hosts administran varias conexiones de cliente a servidores
- **Participantes**: El ecosistema incluye hosts (aplicaciones de IA), clientes (conectores de protocolo)y servidores (proveedores de capacidades)
- **Mecanismos de transporte**: La comunicación admite stdio (local) y Streamable
  HTTP (remoto); `2026-07-28` elimina el flujo de eventos GET independiente
- **Elementos primitivos principales**: Los servidores exponen herramientas (funciones ejecutables), recursos (fuentes de datos)e instrucciones (plantillas)
- **Elementos primitivos del cliente**: La obtención de información admite la entrada del usuario, mientras que Sampling y
  Roots se conservan únicamente como funciones de compatibilidad obsoletas
- **Extensiones**: La extensión oficial Tasks proporciona ejecución duradera
  mediante envoltorios para operaciones de larga duración
- **Base del protocolo**: Basado en JSON-RPC 2.0 con versiones basadas en fechas
  (actual: `2026-07-28`)
- **Capacidades en tiempo real**: Admite suscripciones de cambios optativas y notificaciones de progreso asociadas a solicitudes
- **La seguridad es prioritaria**: El consentimiento explícito del usuario, la protección de la privacidad de los datos y el transporte seguro son requisitos fundamentales

## Ejercicio

Practica sin instalar nada:

1. Un usuario pide a un asistente que sume 2 y 3. Identifica el host, el cliente, el servidor, la
   herramienta, la entrada y el resultado en este escenario.
2. Menciona una acción que el host debería realizar antes de una llamada a una herramienta con consecuencias importantes.
3. Diseña una herramienta útil en tu ámbito. Escribe su nombre, los parámetros de entrada,
   el resultado esperado y una situación en la que un modelo podría sugerirla.

**Comprueba tu trabajo:** La aplicación del asistente es el host, su componente MCP
es el cliente y el programa de calculadora es el servidor. Su `add` herramienta
recibe `2` y `3` y devuelve `5`. El host debería mostrar la acción y pedir
confirmación cuando sea sensible o tenga consecuencias importantes; el servidor debe
seguir autorizando la solicitud. La respuesta de tu propia herramienta puede variar.

---

## Qué sigue

Continúa con [la revisión del 2026-07-28](./mcp-2026-07-28.md) para comprender
el modelo de solicitud actual y reconocer ejemplos antiguos. Luego crea un
[primer servidor](../03-GettingStarted/01-first-server/README.md). La
[lección de seguridad](../02-Security/README.md) sigue la secuencia introductoria
práctica.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->